"""Small CCA, filter-bank CCA and subject-calibrated TRCA implementations."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[key]='1'
import numpy as np
from scipy.signal import butter,sosfiltfilt,welch
from scipy.linalg import eigh

FREQUENCIES=[8.2,9.2,10.2,11.2,12.2,13.2,14.2]
MONTAGES={2:['O1','O2'],4:['O1','O2','Oz','POz'],6:['O1','O2','Oz','POz','PO7','PO8'],8:['O1','O2','Oz','POz','PO7','PO8','P3','P4']}

def quality(x,fs,names):
 x=np.asarray(x);rows=[]
 for name,y in zip(names,x):
  reason='Looks usable';ok=True;std=float(np.std(y)) if np.isfinite(y).all() else 0.;line=0.
  if not np.isfinite(y).all():ok=False;reason='Missing samples. Reconnect the board and check its data connection.'
  elif np.ptp(y)<.5 or std<.1:ok=False;reason='Signal is flat. Check the electrode lead, reference and board connection.'
  elif np.max(np.abs(y-np.median(y)))>500 or std>150:ok=False;reason='Large movement or poor contact. Sit still, part hair and gently reseat this electrode.'
  else:
   f,p=welch(y-np.mean(y),fs,nperseg=min(len(y),int(fs*2)));total=p[(f>=4)&(f<=min(65,fs/2-1))].sum()+1e-12
   line=float(p[((abs(f-50)<1.5)|(abs(f-60)<1.5))].sum()/total)
   if line>.35:ok=False;reason='Strong mains interference. Check reference/bias contact and move away from power adapters.'
  rows.append({'channel':name,'ok':ok,'rms_uv':round(std,2),'line_noise_fraction':round(line,3),'advice':reason})
 return rows

def filt(x,fs,low=6,high=40):
 x=np.asarray(x,dtype=float)
 if x.ndim!=2 or x.shape[1]<int(fs*.4) or not np.isfinite(x).all():raise ValueError('Need a finite EEG window of at least 0.4 s')
 return sosfiltfilt(butter(4,[low,min(high,fs*.45)],btype='bandpass',fs=fs,output='sos'),x-x.mean(-1,keepdims=True),axis=-1)

def basis(a):
 a=a-a.mean(-1,keepdims=True);u,s,_=np.linalg.svd(a.T,full_matrices=False)
 return u[:,s>max(s[0]*1e-8,1e-12)] if len(s) else u[:,:0]

def cca(a,b):
 qa,qb=basis(a),basis(b)
 if not qa.shape[1] or not qb.shape[1]:return 0.
 return float(np.clip(np.linalg.svd(qa.T@qb,compute_uv=False)[0],0,1))

def references(freqs,n,fs):
 t=np.arange(n)/fs
 return [np.array([fn(2*np.pi*f*h*t) for h in (1,2) for fn in (np.sin,np.cos)]) for f in freqs]

def scores(x,fs,freqs=FREQUENCIES,method='fbcca',templates=None,weights=None):
 refs=references(freqs,x.shape[-1],fs)
 if method=='cca':
  z=filt(x,fs);return np.array([cca(z,r)**2 for r in refs])
 if method=='fbcca':
  # Two harmonics avoid exact inter-target harmonic collisions in this 8.2–14.2 Hz set.
  out=np.zeros(len(freqs));norm=0.
  for i,low in enumerate((6,14,22),1):
   w=i**-1.25+.25;z=filt(x,fs,low);out+=w*np.array([cca(z,r)**2 for r in refs]);norm+=w
  return out/norm
 if method=='trca':
  if templates is None or weights is None:raise ValueError('TRCA needs at least two calibration trials per target')
  z=filt(x,fs);out=[]
  for f,template,w in zip(freqs,templates,weights):
   a=w@z;b=w@template;a-=a.mean();b-=b.mean()
   # Bounded circular lag matching handles unknown display/EEG phase. This is a
   # documented phase-tolerant TRCA variant, not exact published ensemble TRCA.
   corr=np.fft.irfft(np.fft.rfft(a)*np.conj(np.fft.rfft(b)),n=len(a));lag=min(round(fs/f),len(a)//2)
   out.append(float(max(corr[:lag+1].max(),corr[-lag:].max())/(np.linalg.norm(a)*np.linalg.norm(b)+1e-12)))
  return np.array(out)
 raise ValueError('Unknown decoder')

def fit_trca(trials,labels,fs,classes):
 templates=[];weights=[]
 for label in range(classes):
  xx=np.array([filt(x,fs) for x,y in zip(trials,labels) if y==label])
  if len(xx)<2:raise ValueError('TRCA needs two trials of every target')
  total=xx.sum(0);q=sum(x@x.T for x in xx);s=total@total.T-q
  _,w=eigh(s,q+np.eye(q.shape[0])*max(np.trace(q)/q.shape[0]*1e-5,1e-8))
  templates.append(xx.mean(0));weights.append(w[:,-1])
 return np.array(templates),np.array(weights)

def decision(s,threshold,margin):
 order=np.argsort(s);i=int(order[-1]);gap=float(s[i]-s[order[-2]])
 return i if s[i]>=threshold and gap>=margin else None,float(s[i]),gap

def calibrate(trials,labels,blocks,fs,freqs,method):
 x=np.asarray(trials);y=np.asarray(labels);b=np.asarray(blocks);groups=np.unique(b)
 if len(groups)<6:raise ValueError('Six blocks required: two train, two validation, two test')
 train=b<2;val=(b>=2)&(b<4);test=b>=4;k=len(freqs)
 templates,weights=fit_trca(x[train&(y>=0)],y[train&(y>=0)],fs,k)
 def predict(mask):return np.array([scores(e,fs,freqs,method,templates,weights) for e in x[mask]])
 vs=predict(val);vy=y[val];best=None
 # Tune on validation only, explicitly penalizing wrong or rest activations.
 for threshold in np.linspace(0,1,21):
  for margin in (0.03,.06,.1,.15,.2,.3):
   pp=[decision(s,threshold,margin)[0] for s in vs]
   wrong=sum(p is not None and p!=t for p,t in zip(pp,vy));right=sum(p is not None and p==t for p,t in zip(pp,vy))
   key=(wrong==0,right,-wrong,threshold,margin)
   if best is None or key>best[0]:best=(key,float(threshold),float(margin))
 _,threshold,margin=best;ts=predict(test);ty=y[test];pred=[decision(s,threshold,margin)[0] for s in ts];active=ty>=0
 correct=sum(p==t for p,t in zip(pred,ty) if t>=0);accepted=sum(p is not None for p,t in zip(pred,ty) if t>=0);rest=sum(p is not None for p,t in zip(pred,ty) if t<0)
 # Conservative development gate, not a certification or independent replication.
 enabled=bool(best[0][0] and best[0][1]>=k and correct/max(1,active.sum())>=.7 and rest==0)
 report={'method':method,'threshold':threshold,'margin':margin,'score_is_probability':False,'test_active_trials':int(active.sum()),'test_correct':correct,'test_accepted':accepted,'test_rest_trials':int((~active).sum()),'test_rest_false_activations':rest,'test_accuracy_with_abstentions':correct/max(1,int(active.sum())),'chance':1/k,'enabled':enabled,'split':'blocks 0–1 train, 2–3 validation, 4+ test','warning':'Small within-session gate; not proof of asynchronous reliability or seizure safety.'}
 return {'templates':templates,'weights':weights},report

class Dwell:
 def __init__(self,seconds=1.5):self.seconds=seconds;self.reset()
 def reset(self):self.target=None;self.since=None;self.last=None
 def update(self,target,now):
  if target is None:self.reset();return False
  if target!=self.target or self.last is None or now-self.last>.8:self.target=target;self.since=now
  self.last=now
  return now-self.since>=self.seconds

def itr(accuracy,classes,seconds):
 if seconds<=0:raise ValueError('Positive selection time required')
 if accuracy<=1/classes:return 0.
 p=min(1.,accuracy);bits=np.log2(classes)+p*np.log2(p)
 if p<1:bits+=(1-p)*np.log2((1-p)/(classes-1))
 return float(60*bits/seconds)
