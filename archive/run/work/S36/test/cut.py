# Candidate cut points from open Claude Code logs: just before a typed message of the person.
import json,re,random,hashlib,collections
SYN=re.compile(r'^\s*(<|Caveat:|\[Request interrupted|This session is being continued|\[Image|/|Base directory|You are |Human:|\[REDACTED)')
def typed(m): 
    c=m.get('content') or ''
    return m['role']=='user' and isinstance(c,str) and c.strip() and not SYN.match(c)
def short(x,n): 
    x=x if isinstance(x,str) else json.dumps(x,ensure_ascii=False); return x if len(x)<=n else x[:n*2//3]+' …[cut]… '+x[-n//3:]
out=[];seen=set()
for src in ('pet','a99','til','zhi'):
    for l in open(f'/tmp/s36/data/{src}.jsonl',errors='replace'):
        try:d=json.loads(l)
        except Exception:continue
        if 'claude-opus' not in str(d.get('model')): continue
        ms=d['messages'];ui=[i for i,m in enumerate(ms) if typed(m)]
        for a,b in zip(ui,ui[1:]):
            seg=ms[a+1:b]
            txt=[m['content'] for m in seg if m['role']=='assistant' and m.get('content')]
            tools=[t for m in seg for t in (m.get('tool_uses') or [])]
            last=[m for m in seg if m['role']=='assistant']
            if not txt or not last or not last[-1].get('content'): continue   # must end with a reply
            if any('interrupted' in str(m.get('content'))[:40] for m in seg): continue
            if len(txt[-1])<120: continue
            nxt=ms[b]['content'].strip()
            if len(nxt)>3000: continue
            words=[ms[i]['content'] for i in ui if i<=a]
            if sum(ord(c)>0x2e80 for c in nxt+txt[-1])>20: continue
            h=hashlib.sha1((nxt+txt[-1]).encode()).hexdigest()[:12]
            if h in seen: continue
            seen.add(h)
            out.append(dict(id=h,src=src,sess=hashlib.sha1(d['session_id'].encode()).hexdigest()[:10],model=d['model'],turn=len(words),nsteps=len(tools),
              words=words,replies=[ms[i]['content'] for i in range(a) if ms[i]['role']=='assistant' and ms[i].get('content')][-3:],
              said=txt[:-1],reply=txt[-1],tools=[dict(t=t.get('tool'),i=short(t.get('input'),500),o=short(t.get('output') or '',900),s=t.get('status')) for t in tools],next=nxt))
json.dump(out,open('cand.json','w'),ensure_ascii=False)
print(len(out),collections.Counter(o['src'] for o in out),collections.Counter(o['model'] for o in out),len({o['sess'] for o in out}))
random.seed(1)
for o in random.sample(out,25): print(o['src'],o['turn'],o['nsteps'],len(o['reply']),'|',o['next'][:160].replace('\n',' '))
