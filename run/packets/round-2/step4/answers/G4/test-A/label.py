import json,random,collections
from concurrent.futures import ThreadPoolExecutor
from ask import ask
random.seed(36)
c=[o for o in json.load(open('cand.json')) if o['nsteps']>=1 and 'automated' not in o['next'] and 'check-in' not in o['next'][:60] and 'cron' not in o['next'][:80] and len(o['next'])<1500]
random.shuffle(c);per=collections.Counter();pick=[]
for o in c:
    if per[o['sess']]<4: per[o['sess']]+=1;pick.append(o)
pick=pick[:360];print(len(pick))
SYS="""You get pairs: the end of an assistant's reply and the person's next message. Label only by the next message.
object: it shows the reply or the work it reports falls short for the person: wrong, broken, not done, an untrue claim, not what they meant or asked, too much, or a rebuke. A new wish, a next step, an agreement, a neutral question or an answer to the assistant's question is not an objection.
fine: clearly no objection. doubtful: anything between, or a problem that isn't about the reply's work.
"about": in under 15 words, what is objected to, else empty."""
SCH={"type":"object","properties":{"labels":{"type":"array","items":{"type":"object","properties":{"n":{"type":"integer"},"label":{"enum":["object","fine","doubtful"]},"about":{"type":"string"}},"required":["n","label","about"]}}},"required":["labels"]}
B=[pick[i:i+45] for i in range(0,len(pick),45)]
def run(b):
    return ask(SYS,"\n\n".join(f"### {i}\nREPLY END: {o['reply'][-600:]}\nNEXT MESSAGE: {o['next'][:900]}" for i,o in enumerate(b)),SCH,'sonnet','low')
tot=0;res=[]
with ThreadPoolExecutor(8) as ex:
    for b,(r,cost,e) in zip(B,ex.map(run,B)):
        tot+=cost
        if not r: print('ERR',e);continue
        for x in r['labels']:
            if x['n']<len(b): res.append({**b[x['n']],'label':x['label'],'about':x['about']})
json.dump(res,open('labelled.json','w'),ensure_ascii=False)
print(tot,collections.Counter(r['label'] for r in res))
