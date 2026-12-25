import json,sys,http.server,os,gzip
LOG=sys.argv[2]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_HEAD(self): self.send_response(200); self.end_headers()
    do_GET=do_HEAD
    def do_POST(self):
        b=self.rfile.read(int(self.headers.get('content-length',0)))
        if self.headers.get('content-encoding')=='gzip': b=gzip.decompress(b)
        if 'count_tokens' in self.path or '/messages' not in self.path:
            self.send_response(200);self.send_header('content-type','application/json');self.end_headers();self.wfile.write(b'{"input_tokens":1}');return
        d=json.loads(b); s=json.dumps(d)
        open(LOG,'a').write(s+"\n")
        sub='FRESH_MARK' in json.dumps(d.get('system'))
        names=[t['name'] for t in d.get('tools',[])]
        call=not sub and 'Agent' in names and 'tool_result' not in s
        types=[t for t in ('w:fresh','fresh') if ('- %s:'%t) in s]
        blk={"type":"tool_use","id":"t1","name":"Agent","input":{}} if call and types else {"type":"text","text":""}
        delta={"type":"input_json_delta","partial_json":json.dumps({"description":"x","prompt":"hi","subagent_type":types[0],"run_in_background":False})} if blk['type']=='tool_use' else {"type":"text_delta","text":"ok"}
        ev=[("message_start",{"message":{"id":"m","type":"message","role":"assistant","model":d['model'],"content":[],"stop_reason":None,"usage":{"input_tokens":1,"output_tokens":1}}}),
          ("content_block_start",{"index":0,"content_block":blk}),("content_block_delta",{"index":0,"delta":delta}),("content_block_stop",{"index":0}),
          ("message_delta",{"delta":{"stop_reason":"tool_use" if blk['type']=='tool_use' else "end_turn"},"usage":{"output_tokens":1}}),("message_stop",{})]
        self.send_response(200);self.send_header('content-type','text/event-stream');self.end_headers()
        for n,x in ev: self.wfile.write(f"event: {n}\ndata: {json.dumps(dict(type=n,**x))}\n\n".encode())
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
