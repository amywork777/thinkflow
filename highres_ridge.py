"""Full 100 Hz ERP ridge refinement with streamed sufficient statistics (<1 subject in RAM)."""
from research import *
import csv
clip=np.load(P/'data/clip.npz');names=clip['concepts'].tolist();spec=json.loads((P/'protocol.json').read_text());val=[names.index(n) for n in spec['validation_concepts']];test=[names.index(n) for n in spec['test_concepts']]
train=np.load(P/'data/train_eeg.npy',mmap_mode='r');dev=np.load(P/'data/dev_eeg.npy',mmap_mode='r');trrows=list(csv.DictReader(open(P/'data/train_images.csv')));y=np.array([names.index(r['concept']) for r in trrows]);labels=list(csv.DictReader(open(P/'data/dev_labels.csv')))
def high(a):
 a=a.astype('float32');a-=a[...,:20].mean(-1,keepdims=True);return a[...,20:100].reshape(len(a),1360)
def subject_dev(sub,classes):
 rr=[r for r in labels if int(r['subject'])==sub and names.index(r['concept']) in classes];return torch.tensor(high(dev[sub-1,[int(r['trial']) for r in rr]])),np.array([names.index(r['concept']) for r in rr])
for regime in ['within','cross']:
 for sub in range(1,11):
  if skip_completed(f'H-full100hz-{regime}-{sub:02d}'):continue
  ident=f'H-full100hz-{regime}-{sub:02d}';start=time.time();m=torch.load(P/f'research_runs/W-lab17-{regime}-{sub:02d}/model.pt',weights_only=True);e=m['embedding'];sources=[s for s in range(1,11) if s!=sub] if regime=='cross' else [sub];vsub=sources[-1] if regime=='cross' else sub;fit=sources[:-1] if regime=='cross' else sources
  n=0;sx=torch.zeros(1360);sy=torch.zeros(512);xx=torch.zeros(1360,1360);xy=torch.zeros(1360,512)
  for src in fit:
   # Batch products avoid holding a full pooled cohort or the 4-repeat tensor in RAM.
   for i in range(0,len(y),256):
    x=torch.tensor(high(train[src-1,i:i+256].astype('float32').mean(1)));t=e[y[i:i+len(x)]];n+=len(x);sx+=x.sum(0);sy+=t.sum(0);xx+=x.T@x;xy+=x.T@t
  mu=sx/n;sd=((xx.diag()-n*mu.square())/(n-1)).clamp_min(.0001).sqrt();gram=(xx-n*torch.outer(mu,mu))/(sd[:,None]*sd[None,:]);cross=(xy-torch.outer(mu,sy))/sd[:,None];vx,vy=subject_dev(vsub,val);vx=(vx-mu)/sd;best=-1;search=[]
  for alpha in [10.,100.,1000.,10000.,100000.]:
   w=torch.linalg.solve(gram+alpha*torch.eye(1360),cross);score=metrics(vx@w,e,vy,val)['top1'];search.append({'alpha':alpha,'validation_top1':score})
   if score>best:best=score;bw=w.clone();ba=alpha
  tx,ty=subject_dev(sub,test);z=((tx-mu)/sd)@bw;assert torch.isfinite(z).all()
  dest=P/'research_runs'/ident;dest.mkdir(parents=True,exist_ok=False);torch.save({'w':bw,'mean':mu,'std':sd,'embedding':e,'target':m['target'],'feature_kind':'full100hz'},dest/'model.pt');np.savez(dest/'predictions.npz',z=z.numpy(),y=ty,candidates=test);(dest/'search.json').write_text(json.dumps(search))
  record({'id':ident,'model':'full100Hz ridge with validation-selected CLIP geometry','regime':regime,'subject':sub,'montage':'lab17','training_subjects':fit,'validation_subject':vsub,'training_n':n,'validation_top1':best,'selected_alpha':ba,'embedding_selected_by':f'W-lab17-{regime}-{sub:02d}','test':metrics(z,e,ty,test),'shuffled':metrics(z,e,np.random.default_rng(42).permutation(ty),test),'candidates':100,'test_n':len(ty),'chance':{'top1':.01,'top5':.05,'top10':.1},'seconds':time.time()-start,'input':'four-repeat average, 0–790ms at 100Hz; baseline -200 to -10ms','memory':'streamed 256-photo sufficient-statistic batches'})
