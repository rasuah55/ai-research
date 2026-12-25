import subprocess,json,os,tempfile
def ask(system,text,schema,model,effort='medium'):
    d=tempfile.mkdtemp(dir='/tmp/s36/test')
    p=subprocess.run(['claude','-p','--safe-mode','--tools','','--no-session-persistence','--model',model,'--effort',effort,'--system-prompt',system,'--json-schema',json.dumps(schema),'--output-format','json'],input=text,cwd=d,capture_output=True,encoding='utf-8',timeout=400)
    os.rmdir(d)
    try: j=json.loads(p.stdout)
    except Exception: return None,0,p.stdout[-300:]+p.stderr[-300:]
    return j.get('structured_output'),j.get('total_cost_usd',0),j.get('result','')[:200] if not j.get('structured_output') else ''
