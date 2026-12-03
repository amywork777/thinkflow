"""Sequential, validation-selected CLIP alignment experiments on all participants."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import argparse,json,time,traceback,copy
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
P=Path(__file__).parent;torch.set_num_threads(1)

def normalize(x):return F.normalize(x,dim=-1)
def metrics(z,e,y,candidates):
 s=normalize(z)@normalize(e[candidates]).T;r=s.argsort(dim=-1,descending=True);truth=torch.tensor([candidates.index(int(v)) for v in y])
 return {f'top{k}':float((r[:,:k]==truth[:,None]).any(-1).float().mean()) for k in [1,5,10]}
def record(row):
 with open(P/'experiment_results.jsonl','a') as f:f.write(json.dumps(row)+'\n')
 with open(P/'EXPERIMENTS.md','a') as f:f.write('\n## '+row['id']+'\n```json\n'+json.dumps(row,indent=2)+'\n```\n')
 print(json.dumps(row),flush=True)
def skip_completed(ident):
 """Protect recorded results; --resume skips only successful, completed runs."""
 import sys
 log=P/'experiment_results.jsonl'
 done=log.exists() and any(json.loads(line).get('id')==ident and 'test' in json.loads(line) for line in log.read_text().splitlines())
 if not done:return False
 if '--resume' not in sys.argv:raise FileExistsError(f'{ident} already completed; use --resume or a fresh output directory')
 print('Resume: keeping completed',ident,flush=True);return True
class Encoder(nn.Module):
 def __init__(self,kind):
  super().__init__();self.kind=kind
  if kind=='mlp':self.net=nn.Sequential(nn.Flatten(),nn.Linear(340,256),nn.GELU(),nn.Dropout(.25),nn.Linear(256,512))
  elif kind=='eegnet':
   self.net=nn.Sequential(nn.Unflatten(1,(1,17,20)),nn.Conv2d(1,8,(1,5),padding=(0,2)),nn.BatchNorm2d(8),nn.Conv2d(8,16,(17,1),groups=8),nn.BatchNorm2d(16),nn.ELU(),nn.AvgPool2d((1,2)),nn.Dropout(.25),nn.Flatten(),nn.Linear(160,512))
  elif kind=='nice':
   self.net=nn.Sequential(nn.Unflatten(1,(1,17,20)),nn.Conv2d(1,24,(1,5),padding=(0,2)),nn.AvgPool2d((1,2)),nn.BatchNorm2d(24),nn.ELU(),nn.Conv2d(24,24,(17,1)),nn.Flatten(),nn.Dropout(.25),nn.Linear(240,512))
  elif kind=='transformer':
   self.project=nn.Linear(17,48);self.position=nn.Parameter(torch.randn(1,20,48)*.02)
   self.transformer=nn.TransformerEncoder(nn.TransformerEncoderLayer(48,4,96,.2,batch_first=True),2,enable_nested_tensor=False);self.out=nn.Linear(48*20,512)
 def forward(self,x):
  if self.kind=='transformer':return self.out(self.transformer(self.project(x.reshape(-1,17,20).transpose(1,2))+self.position).flatten(1))
  return self.net(x)
def run(args):
 torch.manual_seed(args.seed);rng=np.random.default_rng(args.seed)
 clip=np.load(P/'data/clip.npz');names=clip['concepts'].tolist();spec=json.loads((P/'protocol.json').read_text());val=[names.index(n) for n in spec['validation_concepts']];test=[names.index(n) for n in spec['test_concepts']];trainc=[names.index(n) for n in spec['training_concepts']]
 e=torch.tensor(clip[args.target] if args.target!='joint' else (clip['text']+clip['image'])/2,dtype=torch.float32);e=normalize(e)
 sources=[s for s in range(1,11) if s!=args.subject] if args.regime=='cross' else [args.subject]
 # Cross-subject selection uses a source validation participant, never target EEG.
 valsub=sources[-1] if args.regime=='cross' else args.subject
 fit_sources=sources[:-1] if args.regime=='cross' else sources
 if args.regime=='cross':
  assert args.subject not in fit_sources and valsub!=args.subject and valsub not in fit_sources
 blocks=[];ys=[]
 for sub in fit_sources:
  d=np.load(P/f'data/features-{sub:02d}.npz');blocks.append(d['train'].reshape(-1,340));ys.append(d['train_y'])
 x=torch.tensor(np.concatenate(blocks));y=torch.tensor(np.concatenate(ys));mu=x.mean(0);sd=x.std(0).clamp_min(.01);x=(x-mu)/sd
 dv=np.load(P/f'data/features-{valsub:02d}.npz');mask=np.isin(dv['dev_y'],val);vx=(torch.tensor(dv['dev'][mask].reshape(-1,340))-mu)/sd;vy=dv['dev_y'][mask]
 dest=P/'research_runs'/args.id;dest.mkdir(parents=True,exist_ok=False)
 best=-1;selected={};start=time.time()
 if args.model=='ridge':
  xtx=x.T@x;xty=x.T@e[y]
  for alpha in [1.,10.,100.,1000.,10000.]:
   w=torch.linalg.solve(xtx+alpha*torch.eye(340),xty);score=metrics(vx@w,e,vy,val)['top1']
   if score>best:best=score;bw=w.clone();selected={'alpha':alpha}
  def predict(a):return a@bw
  torch.save({'w':bw,'mean':mu,'std':sd,'target':args.target},dest/'model.pt')
 else:
  model=Encoder(args.model);opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.01);target=e[trainc];lookup={c:i for i,c in enumerate(trainc)};labels=torch.tensor([lookup[int(c)] for c in y]);history=[]
  for epoch in range(args.epochs):
   model.train();loss_sum=0
   for ids in torch.randperm(len(x)).split(256):
    batch=x[ids].clone()
    if args.augment:
     batch=batch.reshape(-1,17,20);batch+=torch.randn_like(batch)*.05;batch*=torch.rand(len(ids),17,1).gt(.05);batch=batch.flatten(1)
    logits=normalize(model(batch))@target.T/.07;loss=F.cross_entropy(logits,labels[ids]);opt.zero_grad();loss.backward();nn.utils.clip_grad_norm_(model.parameters(),1);opt.step();loss_sum+=float(loss.detach())*len(ids)
   model.eval()
   with torch.inference_mode():score=metrics(model(vx),e,vy,val)['top1']
   history.append({'epoch':epoch+1,'loss':loss_sum/len(x),'validation_top1':score})
   if score>best:best=score;state=copy.deepcopy(model.state_dict());selected={'epoch':epoch+1}
   print(args.id,epoch+1,history[-1],flush=True)
  model.load_state_dict(state);model.eval()
  def predict(a):
   with torch.inference_mode():return torch.cat([model(b) for b in a.split(512)])
  torch.save({'state':state,'mean':mu,'std':sd,'kind':args.model,'target':args.target},dest/'model.pt');(dest/'history.json').write_text(json.dumps(history))
 # Final metrics only after selecting the model on validation.
 dt=np.load(P/f'data/features-{args.subject:02d}.npz');mask=np.isin(dt['dev_y'],test);tx=(torch.tensor(dt['dev'][mask].reshape(-1,340))-mu)/sd;ty=dt['dev_y'][mask];z=predict(tx)
 assert torch.isfinite(z).all()
 result=metrics(z,e,ty,test);shuffled=metrics(z,e,rng.permutation(ty),test)
 np.savez(dest/'predictions.npz',z=z.numpy(),y=ty,candidates=test)
 row={'id':args.id,'model':args.model,'target':args.target,'regime':args.regime,'subject':args.subject,'training_subjects':fit_sources,'validation_subject':valsub,'seed':args.seed,'augment':args.augment,'training_n':len(x),'test_n':len(ty),'candidates':len(test),'chance':{'top1':.01,'top5':.05,'top10':.1},'validation_top1':best,'selected':selected,'test':result,'shuffled':shuffled,'seconds':time.time()-start,'input':'four-repeat averaged, 17 posterior channels, 30ms temporal bins','protocol':'concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject'}
 record(row)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--id',required=True);p.add_argument('--model',choices=['ridge','mlp','eegnet','nice','transformer'],default='ridge');p.add_argument('--target',choices=['text','image','joint'],default='joint');p.add_argument('--regime',choices=['within','cross'],default='within');p.add_argument('--subject',type=int,default=1);p.add_argument('--seed',type=int,default=42);p.add_argument('--epochs',type=int,default=15);p.add_argument('--augment',action='store_true');a=p.parse_args()
 if (P/'.pause-research').exists():
  print('Paused between experiments for sequential CAD/render work.',flush=True)
  while (P/'.pause-research').exists():time.sleep(1)
 try:run(a)
 except Exception as exc:
  record({'id':a.id,'status':'failed','error':str(exc),'configuration':vars(a)});raise
