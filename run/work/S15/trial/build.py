import re,os,sys
t=open('/home/user/ai-research/run/work/S14/whole.md').read()
out=sys.argv[1]
def sec(h):
    s=t.split('## `'+h+'`',1)[1]
    return re.split(r'\n## `',s)[0]
def w(p,s):
    p=out+'/'+p; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)
c=sec('CLAUDE.md'); w('CLAUDE.md','\n'.join(re.sub(r'^> ?','',l) for l in c.strip().split('\n'))+'\n')
w('lessons.md','When LESSON_MARK → x. (d, c)\n')
for h in ('.claude/agents/fresh.md','.claude/settings.json','.claude/look.py'):
    w(h,re.search(r'```\w*\n(.*?)\n```',sec(h),re.S).group(1)+'\n')
