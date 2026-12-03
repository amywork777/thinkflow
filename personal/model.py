"""Small per-user closed-set decoder; no claim of free-thought recognition."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
import numpy as np
from scipy.signal import butter,sosfiltfilt,welch
from scipy.special import softmax
from scipy.stats import binomtest
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import balanced_accuracy_score,confusion_matrix
from personal.vocabulary import validate,fingerprint

def features(epoch,sfreq):
 x=np.asarray(epoch,dtype=float)
 if x.ndim!=2 or x.shape[1]<sfreq or not np.isfinite(x).all():raise ValueError('Invalid or short EEG epoch')
 if sfreq<80 or np.max(np.abs(x))>500 or np.std(x)<.01:raise ValueError('Signal quality or sampling rate outside prototype limits')
 x=sosfiltfilt(butter(4,[4,30],fs=sfreq,btype='band',output='sos'),x,axis=-1)
 f,p=welch(x,fs=sfreq,nperseg=min(int(sfreq),x.shape[-1]),axis=-1)
 power=np.stack([p[:,(f>=a)&(f<b)].mean(-1) for a,b in [(4,8),(8,13),(13,30)]],axis=-1)
 return np.log(power+1e-12).ravel()

def train(epochs,labels,blocks,sfreq,synthetic=False):
 y=np.asarray(labels,dtype=int);blocks=np.asarray(blocks);unique=np.unique(blocks);classes=np.unique(y)
 if len(unique)<15 or not np.array_equal(classes,np.arange(len(classes))):raise ValueError('Need >=15 balanced blocks and contiguous class IDs')
 x=np.stack([features(e,sfreq) for e in epochs]);n=len(unique);a=int(n*.6);b=int(n*.8)
 masks=[np.isin(blocks,g) for g in [unique[:a],unique[a:b],unique[b:]]]
 if any(set(y[m])!=set(classes) for m in masks):raise ValueError('Each partition must contain every class')
 tr,va,te=masks;sc=StandardScaler().fit(x[tr]);z=sc.transform(x);best=None;history=[]
 for c in [.01,.1,1.,10.]:
  clf=LogisticRegression(C=c,max_iter=500,random_state=42).fit(z[tr],y[tr]);score=balanced_accuracy_score(y[va],clf.predict(z[va]));history.append({'C':c,'validation_balanced_accuracy':float(score)})
  if best is None or score>best[0]:best=(score,clf,c)
 val,clf,c=best;pred=clf.predict(z[te]);correct=int((pred==y[te]).sum());chance=1/len(classes);p=float(binomtest(correct,int(te.sum()),chance,alternative='greater').pvalue)
 vp=clf.predict_proba(z[va]);vc=vp.argmax(1)==y[va];threshold=max(.55,float(np.quantile(vp.max(1)[vc],.1))) if vc.any() else .9
 enabled=bool(not synthetic and val>chance and p<=.05)
 report={'task':'prompted closed-set imagined intent; pilot only','synthetic':bool(synthetic),'classes':len(classes),'chance':chance,'train_n':int(tr.sum()),'validation_n':int(va.sum()),'test_n':int(te.sum()),'split':'chronological complete blocks; no window or trial overlap','validation_balanced_accuracy':float(val),'test_balanced_accuracy':float(balanced_accuracy_score(y[te],pred)),'test_accuracy':correct/int(te.sum()),'binomial_p_vs_chance':p,'confusion_matrix':confusion_matrix(y[te],pred,labels=classes).tolist(),'selected_C':c,'score_threshold':threshold,'threshold_calibration':'validation correct-example 10th percentile, minimum .55; scores not calibrated probabilities','enabled':enabled,'search':history,'limits':'Statistical pilot gate is not validation of spontaneous intent, unseen tasks, session transfer or hardware. Synthetic data can never enable commands.'}
 model={'coef':clf.coef_,'intercept':clf.intercept_,'mean':sc.mean_,'scale':sc.scale_,'classes':classes,'sfreq':np.array(sfreq),'channels':np.array(epochs.shape[1]),'threshold':np.array(threshold),'enabled':np.array(enabled),'synthetic':np.array(synthetic)}
 return model,report

def decode(epoch,model,vocab):
 result={'schema_version':'thinkflow.intent.v1','task':'experimental_closed_set_intent','intent_id':None,'instruction':None,'abstained':True,'requires_human_confirmation':True,'synthetic':bool(model['synthetic']),'score_is_probability':False,'not_mind_reading':True}
 try:
  validate(vocab)
  if len(vocab['intents'])!=len(model['classes']) or ('vocab_sha256' in model and str(model['vocab_sha256'])!=fingerprint(vocab)):raise ValueError('Vocabulary changed; recalibrate')
  if epoch.shape[0]!=int(model['channels']):raise ValueError('Channel mismatch')
  x=(features(epoch,float(model['sfreq']))-model['mean'])/model['scale'];logits=model['coef']@x+model['intercept']
  if len(logits)==1:logits=np.array([0.,logits[0]])
  score=softmax(logits);idx=int(score.argmax());intent=vocab['intents'][idx]
 except (ValueError,IndexError):return {**result,'reason':'invalid signal or vocabulary mismatch'}
 result['top_score']=float(score[idx])
 if bool(model['synthetic']):return {**result,'reason':'synthetic plumbing test; never actionable'}
 if not bool(model['enabled']):return {**result,'reason':'calibration pilot gate did not pass'}
 if score[idx]<float(model['threshold']):return {**result,'reason':'below validation-selected score threshold'}
 if intent['id']=='rest':return {**result,'reason':'rest / no command'}
 return {**result,'intent_id':intent['id'],'instruction':intent['prompt'],'abstained':False,'reason':'candidate within calibrated vocabulary; requires confirmation'}

def synthetic_data(classes=8,blocks=15,seed=42):
 rng=np.random.default_rng(seed);fs=128;t=np.arange(256)/fs;xx=[];yy=[];bb=[]
 for block in range(blocks):
  for label in rng.permutation(classes):
   x=rng.normal(0,1,(8,256));x[label%8]+=12*np.sin(2*np.pi*10*t+rng.uniform(0,6.28));xx.append(x);yy.append(label);bb.append(block)
 return np.array(xx),np.array(yy),np.array(bb),fs
