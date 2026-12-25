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
    """The card's "Cases:" line names the case that failed and three more like it. All other saved cases are neighbours, which it must not spoil."""
    card=Path(path).read_text(); mine=re.findall(r'[\w-]+',(re.findall(r'^Cases:(.*)$',card,re.M) or [''])[0]); card=re.sub(r'^Cases:.*\n?','',card,flags=re.M)
    cases={p.stem:json.loads(p.read_text()) for p in sorted(CASES.glob('*.json'))}; near=[n for n in cases if n not in mine][-10:]            # {"text": what the worker gets, "must": what a good answer has}
    if len(mine)<4 or len(near)<10 or not set(mine)<=set(cases): print(f"Not enough cases yet: {len(mine)} of 4 like it, {len(near)} of 10 neighbours."); return False
    def one(j):
        n,w=j; c=cases[n]; a,x=ask(worker,c['text'],'Answer the person.\n'+(card if w else '')); v,y=ask(way.SET['reader'],f"MUST\n{c['must']}\n\nANSWER\n{a}",'Does the answer meet what it must? Reply YES or NO only.'); return n,w,v.strip().upper().startswith('YES'),x+y
    res=list(ThreadPoolExecutor(8).map(one,[(n,w) for n in mine+near for w in(0,1) for _ in range(runs)])); gain=lambda group:sum((1 if w else -1)*ok for n,w,ok,_ in res if n in group)
    up,near_change=gain(mine),gain(near); ok=up>=4 and near_change>=-3                                                                        # limits from streams/02, repair_or_general.py
    print(f"Its own kind: {up:+d} passes of {len(mine)*runs}. Neighbours: {near_change:+d} of {len(near)*runs}. {'ADD' if ok else 'LEAVE OUT'} (${sum(r[3] for r in res):.2f})"); return ok
if __name__=='__main__': try_card(sys.argv[2]) if sys.argv[1:2]==['try'] else week()
