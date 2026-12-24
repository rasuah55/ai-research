import subprocess,sys,os,json,time,shutil
sys.path.insert(0,'.')
def go(n,cwd,args,env={}):
    h=f'{B}/h_{n}'; shutil.rmtree(h,ignore_errors=True); os.makedirs(h); json.dump({"hasCompletedOnboarding":True},open(h+'/.claude.json','w'))
    log=f'{B}/{n}.log'
    if os.path.exists(log): os.remove(log)
    s=subprocess.Popen([sys.executable,'-I','fake.py','18771',log]); time.sleep(.6)
    e={"HOME":h,"PATH":os.environ['PATH'],"ANTHROPIC_BASE_URL":"http://127.0.0.1:18771","ANTHROPIC_API_KEY":"sk-fake","CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC":"1","IS_SANDBOX":"1",**env}
    p=subprocess.run(['claude','-p','hello',*args],cwd=cwd,env=e,capture_output=True,text=True,timeout=100,stdin=subprocess.DEVNULL)
    s.terminate(); s.wait()
    reqs=[json.loads(l) for l in open(log)] if os.path.exists(log) else []
    main=[d for d in reqs if d.get('tools') and 'You get a person' not in json.dumps(d.get('system'))]
    sub=[d for d in reqs if 'You get a person' in json.dumps(d.get('system'))]
    m=json.dumps(main[0]['messages'])+json.dumps(main[0]['system']) if main else ''
    print(n,{k:v in m for k,v in dict(rules='Work out what the person is after',lesson='LESSON_MARK',other='OTHER_RULES',otherimport='OTHER_IMPORT',hook='Unfinished: work/t.md').items()},'model',main and main[0]['model'],'effort',main and main[0].get('output_config'),'| fresh',bool(sub),sub and (sub[0]['model'],sub[0].get('output_config'),'rules' if 'Work out what the person is after' in json.dumps(sub[0]['messages']) else 'no rules'), p.stderr[-200:] if not reqs else '')
B=os.getcwd()
E1={"CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD":"1"}
go('above_plain',B+'/par',[]); go('above_adddirs_env',B+'/par',['--add-dir',B+'/par/w','--add-dir',B+'/par/other'],E1)
go('scratch','/tmp/claude-0/s/535420951901/scratchpad/w',[])
subprocess.run("printf 'Status: done\n## Ask\nASKMARK\n## Log\nSECRET\n' > w/work/d.md",shell=True)
go('stop',B+'/w',['--add-dir',B+'/other']); s=open('stop.log').read(); print('stop: ask shown',"ASKMARK" in s,'log shown',"SECRET" in s,'requests',s.count('\n')); print(open('w/work/d.md').readline())
