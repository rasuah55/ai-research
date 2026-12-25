#!/usr/bin/env python3
"""python3 run.py JOB [MAX_DOLLARS] [MODEL]   carries a long job on: one open point at a time, each in a fresh session. A schedule can call it again at any time.
Nothing is remembered between sessions except the job's folder. Stops when nothing is open, the money is used up, or one point failed twice."""
import json,os,subprocess,sys
from pathlib import Path
import way
name,limit,model=sys.argv[1],float((sys.argv+['5'])[2]) if len(sys.argv)>2 else 5.0,sys.argv[3] if len(sys.argv)>3 else 'opus'
d=way.job(name); lock=d/'running'; spent=sum(r['cost'] for r in way.rows(d/'runs.jsonl')); me=Path(way.__file__)
try: lock.open('x').write(str(os.getpid()))
except FileExistsError:
    if Path('/proc',lock.read_text()).exists(): sys.exit('already running')
    lock.write_text(str(os.getpid()))                                                  # the last run died in the middle: carry on
try:
    if not (d/'points.json').exists(): way.points(d)
    while True:
        x=next((x for x in way.load(d/'points.json',{}).get('points',[]) if not x['done']),None)
        tries=sum(r['point']==x['n'] for r in way.rows(d/'runs.jsonl')) if x else 0
        why='every point is shown to be done' if not x else f"the agreed ${limit} is used up" if spent>=limit else f"point {x['n']} failed twice: {x['must']}" if tries>=2 else ''
        if why: (d/'news.md').write_text(f"{name}: stopped, because {why}. ${spent:.2f} spent.\n"); print((d/'news.md').read_text()); break
        text=f"The person's messages, word for word:\n{way.words(d)}\n\n{way.show(d)}\n\nWork on point {x['n']} only. Earlier results are on disk; what the tools returned is searchable in {d/'did.jsonl'}.\nWhen it is done, run: python3 {me} done {name} {x['n']} 'a command whose output shows it'"
        if tries: text+=f"\nA first try failed. Its last words: {way.rows(d/'runs.jsonl')[-1]['said'][-600:]}\nTry another way."
        r=subprocess.run(['claude','-p','--model',model,'--output-format','json','--permission-mode','acceptEdits','--allowedTools',f'Bash(python3 {me} done:*)','--max-budget-usd',f'{limit-spent:.2f}'],input=text,capture_output=True,text=True,env={**os.environ,'WAY_JOB':name,'WAY_BY':'runner'})
        try: o=json.loads(r.stdout)
        except Exception: o={'result':r.stderr[-500:] or 'no answer'}
        c=o.get('total_cost_usd',0); spent+=c; way.add(d/'runs.jsonl',point=x['n'],cost=c,said=o.get('result') or o.get('subtype',''))
finally: lock.unlink(missing_ok=True)
