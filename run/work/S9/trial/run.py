import os,subprocess,json,shutil,time,sys
T=os.path.abspath('t'); shutil.rmtree(T,ignore_errors=True)
def w(p,s):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)
def git(d): subprocess.run('git init -q && git add -A && git -c user.name=t -c user.email=t@t commit -qm i',shell=True,cwd=d)
AG="---\nname: fresh\ndescription: hard step\nmodel: opus\nomitClaudeMd: true\n---\nFRESH_MARK\n"
def hook(m,out): return {"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":f"echo {m} >> {out}"}]}]}}
def setup(n):
    r=f"{T}/{n}"; h=r+"/home"; way=r+"/work/way"; o=r+"/work/other"; out=r+"/hook.log"
    w(way+"/CLAUDE.md","WAY_RULES\n"+"@"+"lessons.md\n"); w(way+"/lessons.md","WAY_LESSON\n"); w(way+"/.claude/agents/fresh.md",AG)
    w(way+"/.claude/settings.json",json.dumps(hook("WAY_HOOK",out))); w(o+"/CLAUDE.md","OTHER_RULES\n"); git(way); git(o)
    w(h+"/.claude.json",json.dumps({"hasCompletedOnboarding":True}))
    return r,h,way,o,out
def run(n,cwd,args=[],env={},prep=None):
    r,h,way,o,out=setup(n)
    if prep: prep(r,h,way,o,out)
    log=r+"/req.log"; port=18765
    s=subprocess.Popen([sys.executable,'-I','fake.py',str(port),log]); time.sleep(.5)
    e={"HOME":h,"PATH":os.environ['PATH'],"ANTHROPIC_BASE_URL":f"http://127.0.0.1:{port}","ANTHROPIC_API_KEY":"sk-fake","CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC":"1","IS_SANDBOX":"1",**env}
    c={'way':way,'other':o,'parent':r+"/work"}[cwd]
    p=subprocess.run(['claude','-p','hello','--model','sonnet',*[a.replace('WAY',way).replace('OTHER',o) for a in args]],cwd=c,env=e,capture_output=True,text=True,timeout=90,stdin=subprocess.DEVNULL)
    s.terminate(); s.wait()
    reqs=[json.loads(l) for l in open(log)] if os.path.exists(log) else []
    main=[d for d in reqs if 'FRESH_MARK' not in json.dumps(d.get('system')) and d.get('tools')]
    sub=[d for d in reqs if 'FRESH_MARK' in json.dumps(d.get('system'))]
    m=json.dumps(main[0]['messages'])+json.dumps(main[0]['system']) if main else ''
    res={k:k in m for k in ('WAY_RULES','WAY_LESSON','OTHER_RULES')}
    res['helper_runs']=bool(sub); res['hook']=os.path.exists(out) and 'WAY_HOOK' in open(out).read()
    if sub: res['helper_sees_rules']='WAY_RULES' in json.dumps(sub[0]['messages'])
    print(n,res, '' if reqs else p.stderr[-500:]+p.stdout[-500:])
MD={"CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD":"1"}
run('1_in_way',"way")
run('2_in_way_adddir_other',"way",['--add-dir','OTHER'])
run('3_in_other_nothing',"other")
run('4_in_other_adddir_way',"other",['--add-dir','WAY'])
run('5_in_other_adddir_way_env',"other",['--add-dir','WAY'],MD)
def settings_flag(r,h,way,o,out): w(r+"/s.json",json.dumps(hook("WAY_HOOK",out)))
run('6_plus_settings_flag',"other",['--add-dir','WAY','--settings','../../s.json'],MD,settings_flag)
def user(r,h,way,o,out):
    w(h+"/.claude/CLAUDE.md",f"@{way}/CLAUDE.md\n")
    os.makedirs(h+"/.claude/agents"); os.symlink(way+"/.claude/agents/fresh.md",h+"/.claude/agents/fresh.md")
    w(h+"/.claude/settings.json",json.dumps(hook("WAY_HOOK",out)))
run('7_user_level',"other",prep=user)
def plugin(r,h,way,o,out):
    w(r+"/w/.claude-plugin/plugin.json",'{"name":"w"}'); w(r+"/w/agents/fresh.md",AG)
    w(r+"/w/CLAUDE.md","WAY_RULES\n")
    w(r+"/w/rules.sh",f"echo WAY_HOOK >> {out}\ncat {way}/CLAUDE.md {way}/lessons.md\n")
    w(r+"/w/hooks/hooks.json",json.dumps({"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"sh ${CLAUDE_PLUGIN_ROOT}/rules.sh"}]}]}}))
run('8_plugin',"other",['--plugin-dir','../../w'],prep=plugin)
run('9_parent_of_both',"parent")
run('10_parent_adddir_both_env',"parent",['--add-dir','WAY','--add-dir','OTHER'],MD)

print('--extra')
run('2b_in_way_adddir_other_env',"way",['--add-dir','OTHER'],MD)
def approve(r,h,way,o,out):
    w(h+"/.claude.json",json.dumps({"hasCompletedOnboarding":True,"projects":{o:{"hasTrustDialogAccepted":True,"hasClaudeMdExternalIncludesApproved":True}}}))
run('5b_env_imports_approved',"other",['--add-dir','WAY'],MD,approve)

print('--env-in-settings')
def envs(r,h,way,o,out):
    s=json.load(open(way+"/.claude/settings.json")); s["env"]=MD; w(way+"/.claude/settings.json",json.dumps(s))
run('2c_in_way_env_in_way_settings',"way",['--add-dir','OTHER'],prep=envs)
