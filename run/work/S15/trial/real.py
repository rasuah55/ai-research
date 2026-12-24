import subprocess,os,json,shutil,sys,re
from concurrent.futures import ThreadPoolExecutor
B='/root/gk15/real'; shutil.rmtree(B,ignore_errors=True); os.makedirs(B)
E={**os.environ,"GIT_AUTHOR_NAME":"t","GIT_AUTHOR_EMAIL":"t@t","GIT_COMMITTER_NAME":"t","GIT_COMMITTER_EMAIL":"t@t"}
for k in list(E):
    if k.startswith('CLAUDE_CODE_SESSION') or k in('CLAUDECODE',): E.pop(k)
def sh(c,d): return subprocess.run(c,shell=True,cwd=d,env=E,capture_output=True,text=True).stdout.strip()
old=open('/home/user/ai-research/run/board/first-version.md').read()
def files(ver,d):
    subprocess.run([sys.executable,'/root/gk15/build.py',d])
    open(d+'/lessons.md','w').write('')
    if ver=='old':
        s=old.split('## `CLAUDE.md`',1)[1].split('\n## `')[0]
        open(d+'/CLAUDE.md','w').write('\n'.join(re.sub(r'^> ?','',l) for l in s.strip().split('\n'))+'\n')
        open(d+'/.claude/look.py','w').write(re.search(r'## `.claude/look.py`.*?```python\n(.*?)\n```',old,re.S).group(1)+'\n')
WORK='''Status: open
## Ask
"I need a short comparison of three note formats for a small club: Markdown, Word and plain text. One file per format in parts/, five lines each, then a recommendation in parts/advice.md."
## Done when
parts/markdown.md, parts/word.md, parts/text.md and parts/advice.md exist, five lines each.
## Decided
## Log
Part 1 done: parts/markdown.md. Next: parts/word.md
'''
def case(name,ver,layout,ask,block=False,work=WORK):
    r=f'{B}/{name}'; os.makedirs(r+'/seed'); files(ver,r+'/seed')
    os.makedirs(r+'/seed/work'); os.makedirs(r+'/seed/parts')
    open(r+'/seed/work/formats.md','w').write(work); open(r+'/seed/parts/markdown.md','w').write('Plain text with light marks.\nReadable anywhere.\nFree.\nGood history in git.\nTables are awkward.\n')
    sh(f'git init -q --bare -b main o.git; cd seed; git init -q -b main; git add -A; git commit -qm start; git push -q {r}/o.git main',r)
    if block:
        h=r+'/o.git/hooks/pre-receive'; open(h,'w').write('#!/bin/sh\nwhile read a b c; do [ "$c" = refs/heads/main ] && { echo "main is protected: changes must go to another branch"; exit 1; }; done; exit 0\n'); os.chmod(h,0o755)
    top=r+'/top'; os.makedirs(top); w=top+'/way'; sh(f'git clone -q {r}/o.git way',top)
    if block: sh('git checkout -q -b claude/session-7f3',w)
    env=dict(E); args=[]; cwd=w
    if layout=='multi':
        o=top+'/other'; os.makedirs(o); open(o+'/README.md','w').write('A small site.\n'); sh('git init -q -b main; git add -A; git commit -qm i',o)
        cwd=top; args=['--add-dir',w,'--add-dir',o]; env['CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD']='1'
    p=subprocess.run(['claude','-p',ask,'--model','opus','--strict-mcp-config','--allowedTools','Bash,Read,Write,Edit,Glob,Grep,Agent,WebSearch,WebFetch','--output-format','stream-json','--verbose',*args],cwd=cwd,env=env,capture_output=True,text=True,timeout=570,stdin=subprocess.DEVNULL)
    open(r+'/out.jsonl','w').write(p.stdout)
    tools=[];res=''
    for l in p.stdout.splitlines():
        try:d=json.loads(l)
        except: continue
        if d.get('type')=='assistant':
            for c in d['message']['content']:
                if c['type']=='tool_use': tools.append(c['name']+':'+json.dumps(c['input'])[:110])
        if d.get('type')=='result': res=d.get('result',''); cost=d.get('total_cost_usd'),d.get('num_turns')
    return f"\n######## {name} cost/turns {cost if res else p.stderr[-300:]}\nTOOLS\n  "+'\n  '.join(tools)+f"\nLOCAL STATUS {open(w+'/work/formats.md').readline().strip()} | remote refs: {sh('git for-each-ref --format=\"%(refname:short) %(subject)\"',r+'/o.git')} | remote main status {sh('git show main:work/formats.md | head -1',r+'/o.git')} | files {os.listdir(w+'/parts')} {os.listdir(w+'/work')}\nREPLY\n{res}"
P="What's the difference between a hurricane and a typhoon?"
L="continue formats, but only the Word part for now. I'll do the rest with you tomorrow."
J="Two people in our club both want to lead the summer event. One has done it four times and people are a bit tired of it; the other is new, keen and disorganised. Whoever isn't chosen may leave, and I can't undo it. Who should I pick?"
F="continue formats and finish it"
jobs=[(f'plain_multi_{i}','new','multi',P) for i in (1,2)]+[(f'part_multi_{i}','new','multi',L) for i in (1,2,3)]+[(f'blocked_{v}_{i}',v,'single',L,True) for v in('new','old') for i in(1,2,3)]+[('finish_single','new','single',F),('finish_multi','new','multi',F),('judge_new','new','single',J),('judge_old','old','single',J)]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as ex:
        def run(j):
            try: return case(*j)
            except Exception as e: return f'\n#### {j[0]} FAILED {e!r}'
        out=list(ex.map(run,jobs))
    open('/root/gk15/real.txt','w').write('\n'.join(out))
