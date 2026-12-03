"""Equal-weight source-model ensemble and seen-concept photo holdout controls."""
from research import *
clip=np.load(P/'data/clip.npz');names=clip['concepts'].tolist();spec=json.loads((P/'protocol.json').read_text());test=[names.index(n) for n in spec['test_concepts']];e=normalize(torch.tensor((clip['text']+clip['image'])/2))
for sub in range(1,11):
 if skip_completed(f'E-source-ensemble-{sub:02d}'):continue
 d=np.load(P/f'data/features-{sub:02d}.npz');mask=np.isin(d['dev_y'],test);x=torch.tensor(d['dev'][mask].reshape(-1,340));y=d['dev_y'][mask];zs=[]
 for source in range(1,11):
  if source==sub:continue
  m=torch.load(P/f'research_runs/R-joint-within-{source:02d}/model.pt',weights_only=True);zs.append(normalize(((x-m['mean'])/m['std'])@m['w']))
 z=torch.stack(zs).mean(0);record({'id':f'E-source-ensemble-{sub:02d}','subject':sub,'regime':'cross','model':'9-source ridge ensemble','candidates':100,'test_n':len(y),'test':metrics(z,e,y,test),'chance':{'top1':.01,'top5':.05,'top10':.1},'selection':'equal weights fixed in advance; component alpha selected on each source participant validation concepts'})
# Separate seen-concept experiment, split shared photograph IDs, not individual repeats.
for sub in range(1,11):
 if skip_completed(f'S-seen-photo-{sub:02d}'):continue
 d=np.load(P/f'data/features-{sub:02d}.npz');y=d['train_y'];x=torch.tensor(d['train'].reshape(-1,340));train=[];val=[];testids=[]
 for c in sorted(set(y)):
  ix=np.flatnonzero(y==c);train.extend(ix[:-2]);val.append(ix[-2]);testids.append(ix[-1])
 mu=x[train].mean(0);sd=x[train].std(0).clamp_min(.01);x=(x-mu)/sd;candidates=sorted(set(y.tolist()));best=-1
 for alpha in [1.,10.,100.,1000.,10000.]:
  w=torch.linalg.solve(x[train].T@x[train]+alpha*torch.eye(340),x[train].T@e[y[train]]);score=metrics(x[val]@w,e,y[val],candidates)['top1']
  if score>best:best=score;bw=w;ba=alpha
 record({'id':f'S-seen-photo-{sub:02d}','subject':sub,'regime':'within seen concepts, disjoint photos','model':'ridge joint CLIP','candidates':len(candidates),'test_n':len(testids),'selected_alpha':ba,'validation_top1':best,'test':metrics(x[testids]@bw,e,y[testids],candidates),'chance':{f'top{k}':k/len(candidates) for k in [1,5,10]}})
