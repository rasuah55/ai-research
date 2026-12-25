#!/usr/bin/env python3
"""The part of the way of working that no session can forget. Claude Code runs it as a hook; it reads the event from stdin.
It copies the person's words and the tools' results, decides by counting when an outside reader looks, and passes on what the reader finds.
A question answered without tools costs nothing: no model is called and nothing is added to the conversation.
By hand:  way.py points JOB | way.py done JOB NUMBER 'command' | way.py next JOB | way.py show JOB"""
import json,os,re,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
SET={'points_at':3,'look_every':10,'reader':'sonnet','judge':'opus','max_chars':300000}      # settings, not code
if (HERE/'settings.json').exists(): SET.update(json.loads((HERE/'settings.json').read_text()))
ROOT=Path(os.environ.get('WAY_ROOT') or HERE.parent/'jobs')
def job(name):
    d=ROOT/re.sub(r'[^\w-]','_',name); d.mkdir(parents=True,exist_ok=True); return d
def load(p,default): return json.loads(p.read_text()) if p.exists() else default
def rows(p): return [json.loads(l) for l in p.open()] if p.exists() else []
def add(p,**row):
    with p.open('a') as f: f.write(json.dumps({'t':time.strftime('%F %H:%M'),**row},ensure_ascii=False)+'\n')
def words(d): return '\n'.join(f"{i}. {r['text']}" for i,r in enumerate((r for r in rows(d/'words.jsonl') if r['by']=='person'),1))
def did(d): return '\n'.join(f"{r['tool']} {r['input']} -> {r['result']}" for r in rows(d/'did.jsonl')) or 'no tool was used'
def model(name,prompt,text):
    """A fresh session that has only this text: no tools, no project rules, no hooks (so it can't call itself)."""
    r=subprocess.run(['claude','-p','--model',name,'--setting-sources','','--tools','','--no-session-persistence','--system-prompt',(HERE/prompt).read_text(),'--output-format','json'],
        input=text[-SET['max_chars']:],capture_output=True,text=True,cwd='/tmp',timeout=150,env={**os.environ,'DISABLE_PROMPT_CACHING':'1'})   # read once, so don't pay for storing it
    try: o=json.loads(r.stdout); return o['result'],o.get('total_cost_usd',0)
    except Exception: return '',0
def look(d,answer,who):
    """What the outside reader finds: (kinds, note). Kinds is None if the reader failed: never taken for 'all is well'."""
    out,cost=model(who,'reader.txt',f"PERSON'S MESSAGES\n{words(d)}\n\nWHAT WAS DONE (from the tools)\n{did(d)}\n\nLATEST ANSWER\n{answer or '(still at work, no answer yet)'}\n")
    v=dict(re.findall(r'"(missed|other_question|unbacked|swayed|extra|dropped|matters)"\s*:\s*(true|false)',out))
    say=lambda k:(re.search(rf'"{k}"\s*:\s*"(.*?)"\s*[,}}]\s*("why"|$)',out,re.S) or [0,''])[1]
    small=v.get('matters')=='false'; found=[k for k,x in v.items() if x=='true' and k!='matters']; note=f"{', '.join(found)}: {say('why')} (words: {say('quote')})" if found and not small else ''          # a trifle is written down, and nobody is disturbed
    add(d/'looks.jsonl',by=who,ok=len(v)==7,found=found,small=small,note=note,cost=cost); return (set(found) if len(v)==7 else None),note
def cards(): return {p.stem:re.sub(r'^Cases:.*\n?','',p.read_text(),flags=re.M) for p in sorted((HERE.parent/'cards').glob('*.md'))}                 # first line of a card: when it helps
def points(d):
    c=cards(); shelf='\n'.join(f"{n}: {t.splitlines()[0]}" for n,t in c.items())
    out,cost=model(SET['reader'],'points.txt',f"THEIR MESSAGES\n{words(d)}"+(f"\n\nCARDS\n{shelf}" if c else '')); add(d/'looks.jsonl',by=SET['reader'],wrote='points',cost=cost); m=re.search(r'\{.*\}',out,re.S)
    try: p=json.loads(m[0])
    except Exception: return ''
    p['cards']=[n for n in p.get('cards',[]) if n in c]
    for i,x in enumerate(p.get('points',[]),1): x.update(n=i,done=False)
    (d/'points.json').write_text(json.dumps(p,ensure_ascii=False,indent=1)); return show(d)
def show(d):
    p=load(d/'points.json',{})
    if not p: return ''
    s=f"Read from the person's words by a fresh session. What they are after: {p.get('after','')}\n"+'\n'.join(f"[{'x' if x['done'] else ' '}] {x['n']}. {x['must']} (proof: {x['proof']})" for x in p['points'])
    c=cards(); s+=''.join(f"\n\nA card that may help. Skip it if it doesn't fit:\n{c[n]}" for n in p.get('cards',[]) if n in c)
    return s+(f"\nTheir words allow two readings: {p['two_readings']}" if p.get('two_readings') else '')
def tell(event,text,**more): print(json.dumps({**more,'hookSpecificOutput':{'hookEventName':event,'additionalContext':text[:9500]}} if text else more)); sys.exit()
def hook(e):
    ev=e['hook_event_name']; d=job(os.environ.get('WAY_JOB') or e['session_id']); st=load(d/'state.json',{'n':0,'since':0,'flags':0})
    save=lambda:(d/'state.json').write_text(json.dumps(st))
    if ev=='UserPromptSubmit':
        machine=os.environ.get('WAY_BY') or re.match(r'\s*(<|\[SYSTEM)',e['prompt'])           # a schedule or another session is not the person
        add(d/'words.jsonl',by='machine' if machine else 'person',text=e['prompt']); st.update(flags=0); save()
    elif ev=='SessionStart' and e.get('source') in ('compact','resume'):
        if (w:=words(d)): tell(ev,f"The person's own messages so far, word for word, from {d/'words.jsonl'}:\n{w[-7000:]}\n\n{show(d)}\nEverything the tools returned is searchable in {d/'did.jsonl'}.")
    elif ev=='PostToolBatch':
        for c in e['tool_calls']:
            r=c.get('tool_response'); r=r if isinstance(r,str) else json.dumps(r,ensure_ascii=False)
            i=json.dumps(c['tool_input'],ensure_ascii=False); add(d/'did.jsonl',tool=c['tool_name'],input=i[:300],result=r if len(r)<700 else r[:350]+' [...] '+r[-350:])
        st['n']+=1; st['since']+=1; save()
        if st['n']==SET['points_at'] and not (d/'points.json').exists(): tell(ev,points(d))
        if st['since']>=SET['look_every']:
            st['since']=0; save()
            _,x=look(d,'',SET['reader'])
            if x: tell(ev,f"An outside reader compared the person's words with the work so far and reports {x}. It can be wrong. If it is right, change only that.")
    elif ev=='Stop':
        talk=[r for r in rows(d/'words.jsonl') if r['by']=='person']
        if e.get('background_tasks') or (st['n']<SET['points_at'] and len(talk)<3): return                # plain: nothing happens
        a=e.get('last_assistant_message',''); (d/'answer.txt').write_text(a)
        if st['flags']>=2 or not talk: return
        kinds,x=look(d,a,SET['reader'] if st['flags']==0 else SET['judge'])
        if kinds is None: tell(ev,'',systemMessage='The outside check did not run, so nobody has checked this answer.')
        if st['flags']==1 and not kinds&set(st['kinds']): return                                       # the stronger reader sees something else or nothing: enough
        st.update(since=0,flags=st['flags']+bool(x),kinds=sorted(kinds)); save()
        if x and st['flags']==1: tell(ev,f"Before this goes to the person: an outside reader who saw only their words, the tool results and this answer reports {x}. If it is right, repair only that and give the whole answer again. If it is wrong, give the answer again unchanged.")
        if x and st['flags']==2:
            (d/'fresh.md').write_text(f"The person's messages, word for word:\n{words(d)}\n\n{show(d)}\n\nWhat the tools returned so far:\n{did(d)}\n\nAn earlier answer fell short here: {x}\nAnswer the person afresh. The earlier answer is left out on purpose.\n")
            tell(ev,f"A stronger reader still finds {x}. Give a fresh helper this one instruction: read {d/'fresh.md'} and do what it says. Then pass on its answer.",systemMessage=f"Outside check: still open: {x}")
def main():
    a=sys.argv[1:]
    if not a:
        try: hook(json.load(sys.stdin))
        except SystemExit: raise
        except Exception as x: add(ROOT/'errors.jsonl',error=repr(x)); print(json.dumps({'systemMessage':f'way.py failed: {x!r}. Nobody checked this one.'}))
    elif a[0]=='points': print(points(job(a[1])))
    elif a[0]=='show': print(show(job(a[1])))
    elif a[0]=='next': print(next((f"{x['n']}. {x['must']} (proof: {x['proof']}; their words: {x['words']})" for x in load(job(a[1])/'points.json',{}).get('points',[]) if not x['done']),'nothing open'))
    elif a[0]=='done':                                                                                   # a point closes only when its proof runs, and a fresh reader says the output shows it
        d=job(a[1]); p=load(d/'points.json',{}); r=subprocess.run(a[3],shell=True,capture_output=True,text=True,timeout=600)
        if r.returncode: print('Still open. The proof failed:\n'+(r.stdout+r.stderr)[-1500:]); sys.exit(1)
        x=next(x for x in p['points'] if x['n']==int(a[2]))
        out,cost=model(SET['reader'],'proof.txt',f"POINT\n{x['must']}\nTHEIR WORDS\n{x['words']}\nCOMMAND\n{a[3]}\nOUTPUT\n{r.stdout[:20000]}"); add(d/'looks.jsonl',by=SET['reader'],proof=a[3],says=out,cost=cost)
        if not out.strip().upper().startswith('YES'): print('Still open. '+(out or 'The reader did not answer.')); sys.exit(1)
        for x in p['points']:
            if x['n']==int(a[2]): x.update(done=True,shown_by=a[3],output=r.stdout[-300:])
        (d/'points.json').write_text(json.dumps(p,ensure_ascii=False,indent=1)); print(show(d))
if __name__=='__main__': main()
