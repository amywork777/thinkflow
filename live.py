"""Untested hardware acquisition. Saves raw data, never pretends it matches lab EEG."""
import argparse,json,time
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--source',choices=['lsl','brainflow'],required=True);p.add_argument('--board-id',type=int,default=-1);p.add_argument('--serial-port',default='');p.add_argument('--seconds',type=float,default=10);p.add_argument('--output',default='capture.npz');a=p.parse_args()
if not 0<a.seconds<=300: p.error('seconds must be in (0,300]')
if a.source=='lsl':
 from pylsl import resolve_byprop,StreamInlet
 streams=resolve_byprop('type','EEG',timeout=10)
 if len(streams)!=1: raise RuntimeError('Require exactly one EEG stream; disambiguate streams before capture')
 inlet=StreamInlet(streams[0]);samples=[];timestamps=[];end=time.monotonic()+a.seconds
 while time.monotonic()<end:
  sample,t=inlet.pull_sample(timeout=.5)
  if sample is not None:samples.append(sample);timestamps.append(t)
 data=np.asarray(samples).T;meta={'source':'lsl','stream_xml':streams[0].as_xml(),'sampling_rate':streams[0].nominal_srate()}
else:
 from brainflow.board_shim import BoardShim,BrainFlowInputParams
 params=BrainFlowInputParams();params.serial_port=a.serial_port;b=BoardShim(a.board_id,params);b.prepare_session()
 try:
  b.start_stream();time.sleep(a.seconds);raw=b.get_board_data();data=raw[BoardShim.get_eeg_channels(a.board_id)];timestamps=raw[BoardShim.get_timestamp_channel(a.board_id)];meta={'source':'brainflow','board_id':a.board_id,'sampling_rate':BoardShim.get_sampling_rate(a.board_id),'units':'microvolts'}
 finally:b.release_session()
np.savez(a.output,eeg=data,timestamps=timestamps,metadata=json.dumps(meta))
print('Raw capture saved. Decoder requires stimulus markers, matching montage, reference, preprocessing and participant calibration. Do not feed raw capture to brain.py.')
