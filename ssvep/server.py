"""Loopback-only picker. No cloud calls; private vocabulary never logged."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import argparse,json,secrets,time
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
import numpy as np
from personal.vocabulary import validate,fingerprint
from personal.cli import private_dir
from ssvep.boards import Source,PROFILES
from ssvep.core import FREQUENCIES,quality,scores,decision,calibrate,Dwell
P=Path(__file__).parent

class Picker:
 def __init__(self,source,vocab,args):
  self.source=source;self.vocab=validate(vocab);self.intents=[i for i in vocab['intents'] if i['id']!='rest'];self.freqs=FREQUENCIES[:len(self.intents)];self.args=args;self.model=None;self.report=None;self.dwell=Dwell();self.pending=None;self.active=False;self.since=0.;self.trial=None;self.schedule=[];self.index=0;self.trials=[];self.labels=[];self.blocks=[];self.calibrating=False;self.refresh_mode=None
 def stop(self):
  self.active=False;self.dwell.reset();self.pending=None;self.source.target=None
  self.trial=None;self.calibrating=False
 def timing(self,d):
  fps=float(d.get('fps',0));gap=float(d.get('max_gap_ms',10000));mode=d.get('refresh_mode')
  return mode in ('time','frames60') and np.isfinite(fps) and np.isfinite(gap) and 50<=fps<=240 and gap<1800/fps and (mode!='frames60' or 59<=fps<=61)
 def dispatch(self,path,d):
  now=time.monotonic()
  if path=='/stop':self.stop();return {'state':'rest','abstained':True}
  if path=='/quality':
   x=self.source.epoch(self.args.window);q=quality(x,self.source.fs,self.source.names);return {'electrodes':q,'ready':all(r['ok'] for r in q),'note':'Signal heuristics, not an impedance measurement.'}
  if path=='/calibrate':
   self.stop();self.model=None;self.report=None;self.calibrating=True;self.refresh_mode=d.get('refresh_mode');self.trials=[];self.labels=[];self.blocks=[];self.index=0;rng=np.random.default_rng(42)
   self.schedule=[(b,int(y)) for b in range(6) for y in rng.permutation(np.arange(-1,len(self.freqs)))];return {'trials':len(self.schedule)}
  if path=='/begin':
   if not self.calibrating:raise ValueError('Start calibration first')
   b,y=self.schedule[self.index];self.trial=(b,y,now);self.source.target=y if self.source.synthetic and y>=0 else None
   return {'target':y,'block':b+1,'index':self.index+1,'total':len(self.schedule),'seconds':self.args.window+.25}
  if path=='/trial':
   if self.trial is None:raise ValueError('No trial running')
   b,y,start=self.trial
   if now-start<self.args.window+.25 or float(d.get('stimulus_duration_ms',0))<1000*(self.args.window+.25):raise ValueError('Trial too short; retry calibration')
   if not self.timing(d) or d.get('refresh_mode')!=self.refresh_mode:raise ValueError('Display timing changed or dropped frames. Stop, close busy apps and recalibrate.')
   x=self.source.epoch(self.args.window);q=quality(x,self.source.fs,self.source.names)
   if not all(r['ok'] for r in q):raise ValueError('Electrode quality failed. Stop and check the electrode status before recalibrating.')
   self.trials.append(x);self.labels.append(y);self.blocks.append(b);self.index+=1;self.trial=None;self.source.target=None
   if self.index<len(self.schedule):return {'done':False}
   self.model,self.report=calibrate(self.trials,self.labels,self.blocks,self.source.fs,self.freqs,self.args.method)
   if self.source.synthetic:self.report['enabled']=False
   self.report.update({'synthetic':self.source.synthetic,'vocab_sha256':fingerprint(self.vocab),'channel_map':self.args.channels,'fs':self.source.fs,'window_s':self.args.window,'refresh_mode':self.refresh_mode})
   out=private_dir()/'ssvep'/time.strftime('%Y%m%d-%H%M%S');out.mkdir(parents=True)
   np.savez_compressed(out/'calibration.npz',epochs=self.trials,labels=self.labels,blocks=self.blocks,**self.model)
   (out/'metrics.json').write_text(json.dumps(self.report,indent=2));(out/'vocab.json').write_text(json.dumps(self.vocab,indent=2));self.calibrating=False
   return {'done':True,'report':self.report}
  if path=='/start':
   if not self.source.synthetic and (not self.report or not self.report['enabled']):raise ValueError('Calibration has not passed. Refit electrodes and recalibrate; no selections are enabled.')
   if self.report and d.get('refresh_mode')!=self.refresh_mode:raise ValueError('Display mode changed. Recalibrate first.')
   self.stop();self.active=True;self.since=now;return {'state':'selecting'}
  if path=='/demo-target':
   if not self.source.synthetic:raise ValueError('Demo injection is disabled on real boards')
   y=d.get('target');self.source.target=int(y) if y is not None and 0<=int(y)<len(self.freqs) else None;return {'synthetic':True}
  if path=='/decode':
   if self.pending:
    if now>self.pending['expires']:self.stop();return {'state':'rest','abstained':True,'reason':'Confirmation expired'}
    return {'state':'confirm','candidate':self.pending['public']}
   if not self.active:return {'state':'rest','abstained':True}
   if not self.timing(d):self.stop();return {'state':'rest','abstained':True,'reason':'Display timing unstable. Flicker stopped; close busy apps and retry.'}
   if now-self.since<self.args.window+.25:return {'state':'selecting','abstained':True,'reason':'Collecting a fresh window'}
   x=self.source.epoch(self.args.window);q=quality(x,self.source.fs,self.source.names)
   if not all(r['ok'] for r in q):self.stop();return {'state':'rest','abstained':True,'reason':'Fix electrode contact before continuing','electrodes':q}
   method=self.args.method if self.model is not None else 'fbcca';s=scores(x,self.source.fs,self.freqs,method,**(self.model or {}));threshold=self.report['threshold'] if self.report else .35;margin=self.report['margin'] if self.report else .1
   target,score,gap=decision(s,threshold,margin)
   ready=self.dwell.update(target,now);out={'state':'selecting','abstained':True,'candidate_index':target,'score':score,'margin':gap,'score_is_probability':False,'dwell_progress':min(1,(now-self.dwell.since)/self.dwell.seconds) if target is not None else 0}
   if ready:
    candidate={'nonce':secrets.token_urlsafe(16),'intent':self.intents[target],'score':score,'synthetic':self.source.synthetic};self.pending={'public':candidate,'expires':now+15};self.active=False;out={'state':'confirm','candidate':candidate}
   return out
  if path=='/confirm':
   if not self.pending or now>self.pending['expires'] or not secrets.compare_digest(str(d.get('nonce','')),self.pending['public']['nonce']):raise ValueError('No current candidate to confirm')
   intent=self.pending['public']['intent'];result={'schema_version':'thinkflow.intent.v1','task':'ssvep_visual_target_selection','intent_id':intent['id'] if not self.source.synthetic else None,'instruction':intent['prompt'] if not self.source.synthetic else None,'synthetic':self.source.synthetic,'abstained':self.source.synthetic,'human_confirmed':True,'requires_human_confirmation':True,'automatic_execution_allowed':False,'score_is_probability':False,'not_mind_reading':True}
   if not self.source.synthetic:(private_dir()/'ssvep'/'last_intent.json').write_text(json.dumps(result,indent=2))
   self.stop();return result
  raise ValueError('Unknown action')

def main():
 p=argparse.ArgumentParser();p.add_argument('--board',choices=PROFILES,default='synthetic');p.add_argument('--serial-port',default='');p.add_argument('--ip-address',default='');p.add_argument('--ip-port',type=int,default=0);p.add_argument('--master-board',type=int);p.add_argument('--unit-scale',type=float,default=1.);p.add_argument('--channels',default='O1:1,O2:2');p.add_argument('--window',type=float,default=2.);p.add_argument('--method',choices=['cca','fbcca','trca'],default='fbcca');p.add_argument('--port',type=int,default=8765);p.add_argument('--vocab');a=p.parse_args()
 if not .5<=a.window<=3 or not np.isfinite(a.unit_scale) or a.unit_scale<=0:p.error('Window must be 0.5–3 seconds; unit scale must be positive')
 if a.board!='synthetic' and not a.vocab:a.vocab=str(Path.home()/'.thinkflow/personal_vocab.json')
 vocab=json.loads(Path(a.vocab).expanduser().read_text()) if a.vocab else json.loads((P.parent/'examples/ssvep-vocab.synthetic.json').read_text())
 source=Source(a);picker=Picker(source,vocab,a);token=secrets.token_urlsafe(32);origin=f'http://127.0.0.1:{a.port}'
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*args):pass # Do not log private labels, payloads or session tokens.
  def reply(self,status,body,kind='application/json'):
   raw=json.dumps(body).encode() if kind=='application/json' else body;self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; frame-ancestors 'none'");self.end_headers();self.wfile.write(raw)
  def host_ok(self):return self.headers.get('Host')==f'127.0.0.1:{a.port}'
  def do_GET(self):
   if not self.host_ok():return self.reply(403,{'error':'Loopback host only'})
   if self.path=='/':return self.reply(200,(P/'index.html').read_bytes().replace(b'__TOKEN__',token.encode()),'text/html; charset=utf-8')
   if self.path=='/app.js':return self.reply(200,(P/'app.js').read_bytes(),'application/javascript')
   if self.path=='/config':return self.reply(200,{'intents':picker.intents,'frequencies':picker.freqs,'synthetic':source.synthetic,'channels':source.names,'method':a.method,'window':a.window})
   self.reply(404,{'error':'Not found'})
  def do_POST(self):
   if not self.host_ok() or self.headers.get('Origin')!=origin or not secrets.compare_digest(self.headers.get('X-Thinkflow-Token',''),token):return self.reply(403,{'error':'Local UI token and same origin required'})
   try:
    length=int(self.headers.get('Content-Length',0))
    if not 0<length<8192:raise ValueError('Invalid request size')
    data=json.loads(self.rfile.read(length));result=picker.dispatch(self.path,data);self.reply(200,result)
   except Exception as e:
    picker.stop();self.reply(400,{'error':str(e) if isinstance(e,ValueError) else 'Board or processing error. Pause and check the connection.'})
 server=HTTPServer(('127.0.0.1',a.port),Handler)
 try:
  source.start();print(f'Thinkflow picker: {origin}\nFlicker is OFF until explicitly enabled. Synthetic mode never emits an actionable intent.' if source.synthetic else f'Thinkflow picker: {origin}\nFlicker is OFF. Read the photosensitivity warning before starting.',flush=True);server.serve_forever()
 except KeyboardInterrupt:pass
 finally:source.close();server.server_close()
if __name__=='__main__':main()
