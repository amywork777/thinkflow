"""Predeclared SSVEP pilot: subjects 1–10, seven fixed targets, all six blocks.
TRCA: first four blocks train, last two test. CCA/FBCCA: same last two test.
No test-based threshold tuning; forced-choice offline metrics, not live dwell accuracy.
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import argparse,json,hashlib,urllib.request,time
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from ssvep.core import FREQUENCIES,MONTAGES,fit_trca,scores,itr
P=Path(__file__).resolve().parents[1];D=P/'data/ssvep';BASE='https://bci.med.tsinghua.edu.cn/upload/yijun/'

def fetch(name):
 D.mkdir(parents=True,exist_ok=True);p=D/name
 if not p.exists():
  with urllib.request.urlopen(BASE+name,timeout=120) as src,p.with_suffix(p.suffix+'.part').open('wb') as out:
   while b:=src.read(1024*1024):out.write(b)
  p.with_suffix(p.suffix+'.part').replace(p)
 with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
 return {'file':name,'source':BASE+name,'sha256':digest,'bytes':p.stat().st_size}

def download(subjects):
 import py7zr
 manifest=[fetch(n) for n in ('Readme.txt','Freq_Phase.mat','64-channels.loc')]
 for sid in subjects:
  print('Download/extract subject',sid,flush=True);manifest.append(fetch(f'S{sid}.mat.7z'))
  if not (D/f'S{sid}.mat').exists():
   with py7zr.SevenZipFile(D/f'S{sid}.mat.7z') as z:
    names=z.getnames();assert names==[f'S{sid}.mat'],names;z.extract(path=D,targets=names)
 (P/'results/ssvep-provenance.json').write_text(json.dumps({'dataset':'Wang et al. Tsinghua SSVEP Benchmark','paper':'https://doi.org/10.1109/TNSRE.2016.2627556','license_review':'Original paper explicitly offers dataset freely to the BCI community; original Readme has no explicit license text. NEMAR derivative nm000126 is CC BY 4.0. This evaluation downloads original files for research, redistributes neither EEG nor archives, and does not relicense them as MIT.','license_reference':'https://www.nemar.org/dataset/nm000126','files':manifest},indent=2))

def run(subjects):
 fs=250;freq=loadmat(D/'Freq_Phase.mat')['freqs'].ravel();ids=[int(np.flatnonzero(np.isclose(freq,f))[0]) for f in FREQUENCIES]
 names=[line.split()[-1] for line in (D/'64-channels.loc').read_text().splitlines() if line.strip()];assert len(names)==64
 rows=[];started=time.time()
 for sid in subjects:
  print('Evaluate subject',sid,flush=True);raw=loadmat(D/f'S{sid}.mat')['data'];assert raw.shape==(64,1500,40,6)
  for channels,montage in MONTAGES.items():
   ci=[names.index(n) for n in montage]
   for window in (.5,1.,2.,3.):
    start=round((.5+.14)*fs);end=start+round(window*fs)
    trials=np.array([raw[ci,start:end,target,block] for block in range(6) for target in ids]);labels=np.tile(np.arange(7),6);blocks=np.repeat(np.arange(6),7)
    templates,weights=fit_trca(trials[blocks<4],labels[blocks<4],fs,7)
    for method in ('cca','fbcca','trca'):
     predictions=[int(scores(x,fs,FREQUENCIES,method,templates,weights).argmax()) for x in trials[blocks>=4]];truth=labels[blocks>=4];acc=float(np.mean(predictions==truth))
     row={'subject':sid,'method':method,'channels':channels,'montage':montage,'window_s':window,'n_test':len(truth),'correct':int(np.sum(predictions==truth)),'accuracy':acc,'chance':1/7,'itr_window_only_bits_min':itr(acc,7,window),'itr_plus_1s_overhead_bits_min':itr(acc,7,window+1.),'predictions':predictions,'truth':truth.tolist()};rows.append(row)
     with (P/'results/ssvep-runs.jsonl').open('a') as out:out.write(json.dumps(row)+'\n')
  del raw
 groups=[]
 for method in ('cca','fbcca','trca'):
  for channels in MONTAGES:
   for window in (.5,1.,2.,3.):
    rr=[r for r in rows if (r['method'],r['channels'],r['window_s'])==(method,channels,window)]
    groups.append({'method':method,'channels':channels,'window_s':window,'participants':len(rr),'accuracy':float(np.mean([r['accuracy'] for r in rr])),'itr_window_only_bits_min':float(np.mean([r['itr_window_only_bits_min'] for r in rr])),'itr_plus_1s_overhead_bits_min':float(np.mean([r['itr_plus_1s_overhead_bits_min'] for r in rr]))})
 result={'decoder_implementation':'Compact CCA/FBCCA; TRCA uses bounded circular lag matching, not published ensemble TRCA.','protocol':'Predeclared subjects 1–10; seven targets 8.2–14.2 Hz; first 4 blocks TRCA training, final 2 blocks test for all methods; fixed +140ms latency after 500ms pre-stimulus','subjects':subjects,'frequencies':FREQUENCIES,'chance':1/7,'test_trials_per_participant':14,'seconds':time.time()-started,'groups':groups,'limits':['First ten participants only; includes eight experienced users','Seven-target subset of a 40-target lab task, not all 40 targets','No idle/rest data; no asynchronous false-activation or dwell/confirmation benchmark','No consumer dry-electrode or browser rendering validation','ITR assumes independent equiprobable selections and symmetric errors; window-only is optimistic; +1s still excludes variable human confirmation/dwell','TRCA is calibrated within subject, not cross-subject zero-shot; headline across configurations is exploratory']}
 (P/'results/ssvep-benchmark.json').write_text(json.dumps(result,indent=2))
 with (P/'EXPERIMENTS.md').open('a') as f:f.write('\n## SSVEP-001 — seven-target laboratory pilot\n\n'+result['protocol']+'\n\n48 configurations × '+str(len(subjects))+' participants; individual metrics and predictions in `results/ssvep-runs.jsonl`, aggregates in `results/ssvep-benchmark.json`. All windows/channel sets retained; no benchmark test threshold optimization.\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['download','run']);p.add_argument('--subjects',type=int,nargs='+',default=list(range(1,11)));a=p.parse_args();download(a.subjects) if a.command=='download' else run(a.subjects)
