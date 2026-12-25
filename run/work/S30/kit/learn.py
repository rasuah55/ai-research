#!/usr/bin/env python3
"""python3 learn.py          once a week: finds, in the person's own messages, where work fell short, and has a stronger reader look at one unflagged job in ten.
python3 learn.py try CARD   does a card help? Replays every saved case with and without it. Nothing joins the shelf any other way."""
import hashlib,json,re,sys,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import way
BASE=way.HERE.parent; LAPSES=BASE/'lapses.jsonl'; CASES=BASE/'cases'; READ=BASE/'read_so_far.json'
def ask(model,text,system):
    f=way.HERE/f'.{hashlib.md5(system.encode()).hexdigest()[:8]}.tmp'; f.write_text(system); return way.model(model,f.name,text)
def week():
    for c in (BASE/'cards').glob('*.md'):                                                                      # a card has to earn its place again
        if time.time()-c.stat().st_mtime>90*86400:
            if try_card(c): c.touch()
            else: (BASE/'cards'/'out').mkdir(exist_ok=True); c.rename(BASE/'cards'/'out'/c.name)
    seen=way.load(READ,{}); text=[]; new=[]
    for d in sorted(p for p in way.ROOT.glob('*') if (p/'words.jsonl').exists()):
        w=[r for r in way.rows(d/'words.jsonl') if r['by']=='person']
        if len(w)>seen.get(d.name,0): text.append(f"JOB {d.name}\n{way.words(d)}"); new.append(d); seen[d.name]=len(w)
    if not new: return print('Nothing new.')
    out,cost=way.model(way.SET['reader'],'learn.txt','\n\n'.join(text)); m=re.search(r'\[.*\]',out,re.S)
    if not m: return print('The weekly reading failed; nothing was marked as read.')
    all_words='\n'.join(text); found=[x for x in json.loads(m[0]) if x['quote'] in all_words]                    # a quote that isn't theirs doesn't count
    for x in found: way.add(LAPSES,**x)
    kept=[x['meant'] for x in found if x.get('meant') and x['meant'] in all_words]                              # their words, kept as they are; CLAUDE.md includes this file
    if kept:
        with (BASE/'kept.md').open('a') as f: f.writelines(f'- "{k}"\n' for k in kept)
    flagged={d for d in new if any(r.get('found') for r in way.rows(d/'looks.jsonl'))}; missed=0; rest=[d for d in new if d not in flagged and (d/'answer.txt').exists()]
    sample=[d for d in rest if int(hashlib.md5(d.name.encode()).hexdigest(),16)%10==0]
    for d in sample: missed+=bool(way.look(d,(d/'answer.txt').read_text(),way.SET['judge'])[1])
    READ.write_text(json.dumps(seen)); print(f"{len(new)} jobs. They had to correct {len(found)}. Kept in kept.md: {kept or 'nothing'}. The outside reader flagged {len(flagged)}. Of {len(sample)} unflagged ones looked at again, {missed} had something. ${cost:.3f}")
def try_card(path,runs=3,worker='sonnet'):
    card=Path(path).read_text(); cases=[(p.stem,json.loads(p.read_text())) for p in sorted(CASES.glob('*.json'))]        # {"text": what the worker gets, "must": what a good answer has}
    def one(j):
        (n,c),w=j; a,x=ask(worker,c['text'],'Answer the person.\n'+(card if w else '')); v,y=ask(way.SET['reader'],f"MUST\n{c['must']}\n\nANSWER\n{a}",'Does the answer meet what it must? Reply YES or NO only.'); return n,w,v.strip().upper().startswith('YES'),x+y
    jobs=[(c,w) for c in cases for w in(0,1) for _ in range(runs)]; res=list(ThreadPoolExecutor(8).map(one,jobs)); good={(n,w):sum(k for a,b,k,_ in res if (a,b)==(n,w)) for n,_ in cases for w in(0,1)}
    up=[n for n,_ in cases if good[n,1]>=good[n,0]+2]; down=[n for n,_ in cases if good[n,1]<good[n,0]]
    ok=bool(up) and not down and len(cases)>=14
    print(f"helped: {up}\nharmed: {down}\n{'ADD, and try again in three months' if ok else 'LEAVE OUT'} ({len(cases)} cases, 14 needed; ${sum(r[3] for r in res):.2f})"); return ok
if __name__=='__main__': try_card(sys.argv[2]) if sys.argv[1:2]==['try'] else week()
