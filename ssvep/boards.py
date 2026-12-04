"""Explicit electrode-to-EEG-row mapping. Never guess hardware channel positions."""
import time,platform
import numpy as np
from ssvep.core import FREQUENCIES
PROFILES={'synthetic':'SYNTHETIC_BOARD','cyton':'CYTON_BOARD','ganglion':'GANGLION_BOARD','cerelog':'CERELOG_X8_BOARD','pieeg':'PIEEG_BOARD','ironbci':'IRONBCI_32_BOARD','stream':'STREAMING_BOARD'}

class Source:
 def __init__(self,args):
  from brainflow.board_shim import BoardShim,BoardIds,BrainFlowInputParams
  if args.board not in PROFILES:raise ValueError('Unsupported board')
  enum=PROFILES[args.board]
  if not hasattr(BoardIds,enum):raise ValueError(f'{enum} is absent from this BrainFlow build. Cerelog requires its vendor fork in a separate environment; see ssvep/README.md. Never substitute numeric ID 65: it means IronBCI in standard BrainFlow.')
  if args.board=='pieeg' and platform.system()!='Linux':raise ValueError('PiEEG SPI acquisition runs on Raspberry Pi with a periphery-enabled BrainFlow build; use the streaming adapter on this Mac.')
  bid=int(getattr(BoardIds,enum));params=BrainFlowInputParams();params.serial_port=args.serial_port;params.ip_address=args.ip_address;params.ip_port=args.ip_port
  if args.board in ('cyton','ganglion','cerelog','ironbci') and not args.serial_port:raise ValueError('Supply --serial-port for this board')
  master=bid
  if args.board=='stream':
   if args.master_board is None or not args.ip_address or not args.ip_port:raise ValueError('Streaming needs --master-board, --ip-address and --ip-port')
   params.master_board=args.master_board;master=args.master_board
  self.board=BoardShim(bid,params);self.fs=BoardShim.get_sampling_rate(master);all_rows=BoardShim.get_eeg_channels(master);self.timestamp=BoardShim.get_timestamp_channel(master)
  pairs=[p.split(':') for p in args.channels.split(',')];allowed={'O1','O2','Oz','POz','PO7','PO8','Pz','P3','P4','PO3','PO4'}
  if not 2<=len(pairs)<=8 or any(len(p)!=2 for p in pairs):raise ValueError('Map 2–8 channels, e.g. O1:1,O2:2 (EEG ordinals, not raw BrainFlow rows)')
  self.names=[p[0] for p in pairs];indices=[int(p[1])-1 for p in pairs]
  if len(set(self.names))!=len(pairs) or len(set(indices))!=len(pairs) or not set(self.names)<=allowed or min(indices)<0 or max(indices)>=len(all_rows):raise ValueError('Use unique posterior electrode labels and valid one-based EEG ordinals')
  self.rows=[all_rows[i] for i in indices];self.synthetic=args.board=='synthetic';self.target=None;self.rng=np.random.default_rng(21);self.started=False;self.scale=1e6 if args.board=='cerelog' else args.unit_scale
 def start(self):
  self.board.prepare_session()
  try:self.board.start_stream();self.started=True
  except Exception:self.board.release_session();raise
 def close(self):
  if self.board.is_prepared():
   try:
    if self.started:self.board.stop_stream()
   finally:self.board.release_session()
 def epoch(self,seconds):
  n=round(seconds*self.fs);data=self.board.get_current_board_data(n)
  if data.shape[1]<n:raise ValueError('Waiting for a full EEG window')
  stamps=data[self.timestamp]
  if not np.isfinite(stamps).all() or np.any(np.diff(stamps)<=0) or (not self.synthetic and np.max(np.diff(stamps))>2.5/self.fs) or time.time()-stamps[-1]>1:raise ValueError('EEG samples are stale or missing. Check the connection; selection is paused.')
  x=data[self.rows].copy()*self.scale
  if self.synthetic:
   # Explicit injected signal: native BrainFlow synthetic EEG is not an SSVEP simulator.
   x=self.rng.normal(0,2,x.shape)
   if self.target is not None:
    t=np.arange(n)/self.fs;f=FREQUENCIES[self.target];x+=8*np.sin(2*np.pi*f*t)+3*np.sin(4*np.pi*f*t)
  return x
