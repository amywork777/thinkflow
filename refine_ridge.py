"""Validation-only target geometry search and sparse montage ablations."""
from research import *
clip=np.load(P/'data/clip.npz');names=clip['concepts'].tolist();spec=json.loads((P/'protocol.json').read_text());val=[names.index(n) for n in spec['validation_concepts']];test=[names.index(n) for n in spec['test_concepts']];trainc=[names.index(n) for n in spec['training_concepts']]
montages=json.loads((P/'hardware/montages.json').read_text());channels=montages['lab17']
for montage in ['lab17','cyton8','ganglion4']:
 for regime in ['within','cross']:
  for sub in range(1,11):
   if skip_completed(f'W-{montage}-{regime}-{sub:02d}'):continue
   sources=[s for s in range(1,11) if s!=sub] if regime=='cross' else [sub];vsub=sources[-1] if regime=='cross' else sub;fit=sources[:-1] if regime=='cross' else sources
   ix=[channels.index(n) for n in montages[montage]];blocks=[];ys=[]
   for src in fit:
    d=np.load(P/f'data/features-{src:02d}.npz');blocks.append(d['train'][:,ix].reshape(len(d['train']),-1));ys.append(d['train_y'])
   x=torch.tensor(np.concatenate(blocks));y=np.concatenate(ys);mu=x.mean(0);sd=x.std(0).clamp_min(.01);x=(x-mu)/sd
   d=np.load(P/f'data/features-{vsub:02d}.npz');mask=np.isin(d['dev_y'],val);vx=(torch.tensor(d['dev'][mask][:,ix].reshape(mask.sum(),-1))-mu)/sd;vy=d['dev_y'][mask]
   gram=x.T@x;eye=torch.eye(x.shape[1]);best=-1;start=time.time();trials=[]
   for target in ['text','image','joint']:
    raw=normalize(torch.tensor(clip[target] if target!='joint' else (clip['text']+clip['image'])/2));center=raw[trainc].mean(0);raw-=center
    eigen,vectors=torch.linalg.eigh(raw[trainc].T@raw[trainc]/len(trainc))
    for power in [0.,.25,.5]:
     transform=(vectors*(eigen.clamp_min(.001)**(-power)))@vectors.T;e=normalize(raw@transform);xty=x.T@e[y]
     for alpha in [10.,100.,1000.,10000.]:
      w=torch.linalg.solve(gram+alpha*eye,xty);score=metrics(vx@w,e,vy,val)['top1'];trials.append({'target':target,'power':power,'alpha':alpha,'validation_top1':score})
      if score>best:best=score;bw=w.clone();be=e.clone();sel=trials[-1].copy();bc=center.clone();bt=transform.clone()
   d=np.load(P/f'data/features-{sub:02d}.npz');mask=np.isin(d['dev_y'],test);tx=(torch.tensor(d['dev'][mask][:,ix].reshape(mask.sum(),-1))-mu)/sd;ty=d['dev_y'][mask];z=tx@bw
   # Secondary multi-photo average: grouping is provided by experimental labels, not inferred online.
   grouped=torch.stack([z[torch.tensor(ty==c)].mean(0) for c in test])
   ident=f'W-{montage}-{regime}-{sub:02d}';dest=P/'research_runs'/ident;dest.mkdir(parents=True,exist_ok=False)
   torch.save({'w':bw,'mean':mu,'std':sd,'embedding':be,'center':bc,'transform':bt,'target':sel['target'],'channels':ix},dest/'model.pt');np.savez(dest/'predictions.npz',z=z.numpy(),y=ty,candidates=test);(dest/'search.json').write_text(json.dumps(trials))
   record({'id':ident,'model':'ridge centered/whitened CLIP','regime':regime,'subject':sub,'montage':montage,'training_subjects':fit,'validation_subject':vsub,'validation_top1':best,'selected':sel,'test':metrics(z,be,ty,test),'concept_averaged_40_presentations':metrics(grouped,be,test,test),'averaging_caveat':'10 labeled photos x4 repeats; experimental grouping supplied, not live inference','candidates':100,'test_n':len(ty),'chance':{'top1':.01,'top5':.05,'top10':.1},'seconds':time.time()-start,'search_count':len(trials),'caveat':'Same lab EEG with channel subsets, NOT consumer headset performance'})
