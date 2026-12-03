"""Local capture -> per-user train/validation/test -> abstaining intent JSON."""
import argparse,json,os,time
from pathlib import Path
import numpy as np
from personal.model import train,decode,synthetic_data
from personal.vocabulary import vocabulary,validate,fingerprint

def private_dir():
 p=(Path.home()/'.thinkflow').resolve()
 if any((a/'.git').exists() for a in [p,*p.parents]):raise ValueError('Personal storage must be outside Git')
 os.umask(0o077);p.mkdir(mode=0o700,exist_ok=True);(p/'.gitignore').write_text('*\n');return p

def board_for(args):
 from brainflow.board_shim import BoardShim,BrainFlowInputParams
 p=BrainFlowInputParams();p.serial_port=args.port;bid=0 if args.board=='cyton' else 1;b=BoardShim(bid,p)
 return b,BoardShim.get_eeg_channels(bid),BoardShim.get_sampling_rate(bid)

def capture(args):
 if args.blocks<15:raise ValueError('At least 15 blocks are required')
 vocab=validate(json.loads(Path(args.vocab).expanduser().read_text()))
 out=private_dir()/'sessions'/time.strftime('%Y%m%d-%H%M%S');out.mkdir(parents=True);board,channels,fs=board_for(args);epochs=[];labels=[];blocks=[];timing=[];rng=np.random.default_rng(42)
 try:
  board.prepare_session();board.start_stream();time.sleep(2)
  for block in range(args.blocks):
   for label in rng.permutation(len(vocab['intents'])):
    cue=vocab['intents'][label]['prompt'];print('\033[2J\033[H'+f'Block {block+1}/{args.blocks}\nRead: {cue}',flush=True);time.sleep(2)
    print('\033[2J\033[H+\nWait.',flush=True);time.sleep(1)
    print('\033[2J\033[H+\nImagine now. Keep jaw and eyes still.',flush=True);board.get_board_data();start=time.monotonic();board.insert_marker(int(label)+1);time.sleep(3);data=board.get_board_data();end=time.monotonic()
    if data.shape[1]<int(2.5*fs):raise ValueError('Insufficient samples; session incomplete')
    epochs.append(data[channels,-int(2.5*fs):]);labels.append(label);blocks.append(block);timing.append({'block':block,'class':int(label),'start_monotonic':start,'end_monotonic':end});time.sleep(.5)
 finally:
  if board.is_prepared():board.stop_stream();board.release_session()
 np.savez_compressed(out/'epochs.npz',epochs=np.array(epochs),labels=labels,blocks=blocks,sfreq=fs)
 model,report=train(np.array(epochs),labels,blocks,fs);model['vocab_sha256']=np.array(fingerprint(vocab));np.savez(out/'model.npz',**model)
 (out/'vocab.json').write_text(json.dumps(vocab,indent=2));(out/'metrics.json').write_text(json.dumps(report,indent=2));(out/'timing.json').write_text(json.dumps(timing,indent=2));print('Saved personal calibration locally:',out);print(json.dumps(report,indent=2))

def stream(args):
 directory=Path(args.model).expanduser();model=dict(np.load(directory/'model.npz',allow_pickle=False));vocab=json.loads((directory/'vocab.json').read_text());board,channels,fs=board_for(args)
 if fs!=int(model['sfreq']) or len(channels)!=int(model['channels']):raise ValueError('Use the same board, channel order and montage as calibration')
 try:
  board.prepare_session();board.start_stream();time.sleep(2)
  for _ in range(args.windows):
   board.get_board_data();time.sleep(2.5);data=board.get_board_data();print(json.dumps(decode(data[channels,-int(fs*2.5):],model,vocab)),flush=True)
 finally:
  if board.is_prepared():board.stop_stream();board.release_session()

def demo(args):
 ids=['fix_bug','build_feature','explain','summarize','shorten','confirm_yes','decline_no','rest'];vocab=vocabulary(ids);x,y,b,fs=synthetic_data();model,report=train(x,y,b,fs,True);output=decode(x[-1],model,vocab)
 assert output['abstained'] and output['intent_id'] is None
 # Negative control: random labels independent of the injected signal.
 rng=np.random.default_rng(91);shuffled=y.copy()
 for block in np.unique(b):shuffled[b==block]=rng.permutation(shuffled[b==block])
 _,negative=train(x,shuffled,b,fs,True)
 result={'synthetic_only':True,'positive_control':report,'shuffled_label_control':negative,'example_output':output,'warning':'Artificial class-dependent sine waves prove software plumbing, not EEG intent decoding.'}
 if args.report:
  Path(args.report).write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))

def main():
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True)
 d=sub.add_parser('demo');d.add_argument('--report')
 for name in ['calibrate','stream']:
  q=sub.add_parser(name);q.add_argument('--board',choices=['cyton','ganglion'],default='cyton');q.add_argument('--port',required=True)
  if name=='calibrate':q.add_argument('--vocab',default='~/.thinkflow/personal_vocab.json');q.add_argument('--blocks',type=int,default=20)
  else:q.add_argument('--model',required=True);q.add_argument('--windows',type=int,default=10)
 a=p.parse_args();{'demo':demo,'calibrate':capture,'stream':stream}[a.command](a)
if __name__=='__main__':main()
