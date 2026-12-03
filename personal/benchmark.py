"""Small public Inner Speech benchmark. Session 1 train, 2 validation, 3 test; subject 01.
Original dataset CC0, Nieto et al. 2022 / OpenNeuro ds003626. No personal histories used.
"""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
import argparse,codecs,hashlib,io,json,pickle,urllib.request
from pathlib import Path
import numpy as np
from personal.model import features
P=Path(__file__).resolve().parents[1];DATA=P/'data/public_inner';REPO='raei/Nieto-2022-ThinkingOutLoudOpenAccessEEGBasedBCIDatasetInnerSpeech'

def read_json(url):
 with urllib.request.urlopen(url,timeout=60) as f:return json.load(f)

def download():
 DATA.mkdir(parents=True,exist_ok=True);revision=read_json('https://huggingface.co/api/datasets/'+REPO)['sha'];manifest=[]
 for ses in [1,2,3]:
  folder=f'derivatives/sub-01/ses-{ses:02d}'
  files=read_json(f'https://huggingface.co/api/datasets/{REPO}/tree/{revision}/{folder}')
  for row in files:
   if not row['path'].endswith(('_eeg-epo.fif','_events.dat')):continue
   name=Path(row['path']).name;dest=DATA/name;url=f'https://huggingface.co/datasets/{REPO}/resolve/{revision}/{row["path"]}';expected=row.get('lfs',{}).get('oid')
   if not dest.exists():
    print('Downloading public EEG:',name,flush=True)
    with urllib.request.urlopen(url,timeout=120) as src,dest.with_suffix(dest.suffix+'.part').open('wb') as out:
     while block:=src.read(1024*1024):out.write(block)
    dest.with_suffix(dest.suffix+'.part').replace(dest)
   digest=hashlib.file_digest(dest.open('rb'),'sha256').hexdigest()
   assert dest.stat().st_size==row['size']
   if expected:assert digest==expected
   manifest.append({'file':name,'url':url,'sha256':digest,'bytes':dest.stat().st_size})
 result={'dataset':'Inner Speech / OpenNeuro ds003626','source':'https://openneuro.org/datasets/ds003626','paper':'https://doi.org/10.1038/s41597-022-01147-2','license':'CC0-1.0','authors':['Nicolas Nieto','Victoria Peterson','Hugo Rufiner','Juan Kamienkowski','Ruben Spies'],'mirror_revision':revision,'files':manifest}
 (P/'results/intent-dataset-provenance.json').write_text(json.dumps(result,indent=2))

class NumericEvents(pickle.Unpickler):
 def find_class(self,module,name):
  allowed={('numpy.core.multiarray','_reconstruct'):np._core.multiarray._reconstruct,('numpy','ndarray'):np.ndarray,('numpy','dtype'):np.dtype,('_codecs','encode'):codecs.encode}
  if (module,name) not in allowed:raise ValueError('Unexpected metadata object')
  return allowed[module,name]

def run():
 import mne
 from sklearn.preprocessing import StandardScaler
 from sklearn.linear_model import LogisticRegression
 from sklearn.metrics import balanced_accuracy_score,confusion_matrix
 from scipy.stats import binomtest
 xs=[];ys=[];rejected=[]
 for ses in [1,2,3]:
  prefix=f'sub-01_ses-{ses:02d}';raw=(DATA/(prefix+'_events.dat')).read_bytes();assert len(raw)<1000000
  events=NumericEvents(io.BytesIO(raw),encoding='latin1').load();assert isinstance(events,np.ndarray) and events.ndim==2 and events.shape[1]==4 and events.dtype.kind in 'iu'
  epochs=mne.read_epochs(DATA/(prefix+'_eeg-epo.fif'),preload=False,verbose='ERROR');assert len(epochs.events)==len(events)
  # Events: time, direction 0..3, condition (0 overt, 1 inner, 2 visual), session.
  ids=np.flatnonzero(events[:,2]==1);x=[];y=[];bad=0
  for i in ids:
   epoch=epochs[int(i)].copy().load_data().crop(tmin=1.,tmax=3.5).get_data(picks='eeg',copy=True)[0]*1e6
   try:x.append(features(epoch,epochs.info['sfreq']));y.append(int(events[i,1]))
   except ValueError:bad+=1
  xs.append(np.array(x));ys.append(np.array(y));rejected.append(bad)
  assert set(y)=={0,1,2,3}
  print('Session',ses,'inner trials',len(y),'quality rejected',bad,flush=True)
 sc=StandardScaler().fit(xs[0]);z=[sc.transform(x) for x in xs];best=None;search=[]
 for c in [.01,.1,1.,10.]:
  clf=LogisticRegression(C=c,max_iter=1000,random_state=42).fit(z[0],ys[0]);v=float(balanced_accuracy_score(ys[1],clf.predict(z[1])));search.append({'C':c,'validation_balanced_accuracy':v})
  if best is None or v>best[0]:best=(v,clf,c)
 val,clf,c=best;pred=clf.predict(z[2]);correct=int((pred==ys[2]).sum());test=binomtest(correct,len(pred),.25);ci=test.proportion_ci();rng=np.random.default_rng(42);null=[]
 for _ in range(20):
  m=LogisticRegression(C=c,max_iter=1000,random_state=42).fit(z[0],rng.permutation(ys[0]));null.append(float(balanced_accuracy_score(ys[2],m.predict(z[2]))))
 report={'dataset':'Inner Speech ds003626; public CC0 derivative','subject':'sub-01','classes':['up','down','right','left'],'condition':'inner speech only (event metadata condition 1)','channels':int(xs[0].shape[1]/3),'epoch':'1–3.5 seconds after trial tag; one non-overlapping example per trial','split':{'train':'ses-01','validation':'ses-02','test':'ses-03'},'n':[len(y) for y in ys],'quality_rejected':rejected,'model':'same log-bandpower + train-only scaler + logistic regression family as personal mode','selected_C':c,'search':search,'validation_balanced_accuracy':val,'test_accuracy':correct/len(pred),'test_binomial_p_greater_than_chance':float(binomtest(correct,len(pred),.25,alternative='greater').pvalue),'test_balanced_accuracy':float(balanced_accuracy_score(ys[2],pred)),'chance':.25,'test_binomial_95ci':[ci.low,ci.high],'confusion_matrix':confusion_matrix(ys[2],pred,labels=[0,1,2,3]).tolist(),'shuffled_training_labels_mean_balanced_accuracy':float(np.mean(null)),'shuffled_training_labels_runs':null,'limits':['One participant pilot, not a cohort result','Laboratory 128-channel data; not consumer dry electrodes','Direction-word imagery is not personalized AI intent','Released preprocessing is not independently reproduced; per-session upstream artifact transforms may use held-out-session unlabeled data','No test-driven hyperparameter adjustment; no transfer claim to personal vocabulary']}
 (P/'results/intent-benchmark.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
 with (P/'EXPERIMENTS.md').open('a') as f:f.write('\n## I001 — public inner-speech session-held-out pilot\n```json\n'+json.dumps(report,indent=2)+'\n```\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['download','run']);a=p.parse_args();download() if a.command=='download' else run()
