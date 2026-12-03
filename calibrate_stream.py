"""Small personal cue experiment, not a free-thought decoder. BrainFlow hardware untested."""
import argparse,json,time,sys
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfiltfilt,resample
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from brainflow.board_shim import BoardShim,BrainFlowInputParams

def feature(raw,rate):
 if raw.ndim!=2 or raw.shape[1]<20 or not np.isfinite(raw).all():raise ValueError('Missing/nonfinite EEG window')
 if np.max(np.ptp(raw,axis=1))>1000:raise ValueError('Artifact: >1000 microvolt peak-to-peak')
 # Separate consumer calibration pipeline; never applies laboratory whitening.
 x=sosfiltfilt(butter(3,[1,35],fs=rate,btype='bandpass',output='sos'),raw,axis=1)
 x=resample(x,100,axis=1);x-=x.mean(axis=1,keepdims=True)
 return x.reshape(len(x),20,5).mean(-1).flatten()
def main():
 p=argparse.ArgumentParser();p.add_argument('--board',choices=['cyton','ganglion']);p.add_argument('--board-id',type=int,default=0,help='advanced BrainFlow override');p.add_argument('--serial-port','--port',dest='serial_port',default='');p.add_argument('--synthetic',action='store_true');p.add_argument('--quick',action='store_true');p.add_argument('--windows',type=int,default=30);p.add_argument('--output',default='sessions');a=p.parse_args()
 if a.quick and not a.synthetic:p.error('--quick is only for synthetic smoke tests')
 if not 1<=a.windows<=600:p.error('--windows must be 1..600')
 board_id=-1 if a.synthetic else ({'cyton':0,'ganglion':1}[a.board] if a.board else a.board_id)
 if not a.synthetic and board_id not in [0,1]:p.error('This calibration prototype supports Cyton 0 or Ganglion 1 only')
 labels=['apple','car','dog','chair'];repeats=3 if a.quick else 20;duration=.25 if a.quick else 1.0
 folder=Path(a.output)/time.strftime('%Y%m%d-%H%M%S');folder.mkdir(parents=True,exist_ok=False)
 params=BrainFlowInputParams();params.serial_port=a.serial_port;b=BoardShim(board_id,params);b.prepare_session();channels=BoardShim.get_eeg_channels(board_id);rate=BoardShim.get_sampling_rate(board_id)
 if a.synthetic:channels=channels[:8]
 x=[];y=[];blocks=[];raws=[];rng=np.random.default_rng(42)
 try:
  b.start_stream();time.sleep(.5)
  print('SYNTHETIC PIPELINE TEST — no human EEG' if a.synthetic else 'Cue calibration: sit still and read each displayed word. Keep battery disconnected from charger.',flush=True)
  for block in range(repeats):
   for label in rng.permutation(4):
    print('LOOK: '+labels[label],flush=True);b.insert_marker(float(label+1));time.sleep(duration)
    window=b.get_current_board_data(int(rate*duration))[channels]
    try:f=feature(window,rate)
    except ValueError as exc:print('Discarded:',exc,flush=True);continue
    x.append(f);y.append(label);blocks.append(block);raws.append(window)
    if not a.quick:print('+',flush=True);time.sleep(.3)
  x=np.asarray(x);y=np.asarray(y);blocks=np.asarray(blocks)
  train=blocks<(1 if a.quick else 12);val=(blocks>=(1 if a.quick else 12))&(blocks<(2 if a.quick else 16));test=blocks>=(2 if a.quick else 16)
  if any(len(np.unique(y[m]))!=4 for m in [train,val,test]):raise ValueError('Insufficient clean trials in each split; redo electrode contact and calibration')
  scaler=StandardScaler().fit(x[train]);xs=scaler.transform(x);best=-1
  for c in [.01,.1,1.]:
   m=LogisticRegression(C=c,max_iter=1000,random_state=42).fit(xs[train],y[train]);score=m.score(xs[val],y[val])
   if score>best:best=score;model=m;chosen=c
  accuracy=model.score(xs[test],y[test]);gate=best>.25 and accuracy>.25 and not a.synthetic
  report={'synthetic':a.synthetic,'task':'four displayed word cues, same words repeated; NOT image or thought generalization','validation_accuracy':best,'held_out_accuracy':accuracy,'chance':.25,'test_trials':int(test.sum()),'selected_C':chosen,'prediction_enabled':gate,'montage':'cyton8' if len(channels)==8 else 'ganglion4','rate':rate,'timing':'terminal display plus software markers, no photodiode timing validation','warning':'Small calibration test; no generalization or medical claim'}
  (folder/'metrics.json').write_text(json.dumps(report,indent=2));np.savez(folder/'calibration.npz',features=x,labels=y,blocks=blocks,raw=np.stack(raws));np.savez(folder/'classifier.npz',mean=scaler.mean_,scale=scaler.scale_,coef=model.coef_,intercept=model.intercept_,classes=model.classes_)
  print(json.dumps(report,indent=2),flush=True)
  with open(folder/'stream.jsonl','w') as f:
   for _ in range(a.windows):
    time.sleep(duration);window=b.get_current_board_data(int(rate*duration))[channels]
    try:
     vector=feature(window,rate);prob=model.predict_proba(scaler.transform(vector[None]))[0];rank=np.argsort(-prob)[:3]
     result={'synthetic':a.synthetic,'quality':'finite window within amplitude limit','concepts':[{'concept':labels[i],'uncalibrated_score':float(prob[i])} for i in rank] if gate else [],'abstained':not gate,'reason':'continuous windows are exploratory and not cue-locked' if gate else 'synthetic test or calibration did not beat chance','not_mind_reading':True}
    except ValueError as exc:result={'abstained':True,'reason':str(exc),'concepts':[]}
    line=json.dumps(result);print(line,flush=True);f.write(line+'\n');f.flush()
 finally:b.release_session()
 print('Saved locally:',folder)
if __name__=='__main__':main()
