"""No human data or flicker. Signal, abstention, timing and confirmation regressions."""
import unittest,json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np
from ssvep.core import FREQUENCIES,quality,scores,fit_trca,calibrate,Dwell,itr
from ssvep.server import Picker

def signal(label,fs=250,seconds=2,channels=2,seed=0):
 r=np.random.default_rng(seed);t=np.arange(round(fs*seconds))/fs;x=r.normal(0,1,(channels,len(t)))
 if label>=0:x+=8*np.sin(2*np.pi*FREQUENCIES[label]*t)+3*np.sin(4*np.pi*FREQUENCIES[label]*t)
 return x
class FakeSource:
 synthetic=True;fs=250;names=['O1','O2'];target=None
 def epoch(self,seconds):return signal(-1 if self.target is None else self.target,seconds=seconds)
class Checks(unittest.TestCase):
 def test_all_targets_cca_fbcca(self):
  for method in ['cca','fbcca']:
   for i in range(7):self.assertEqual(int(scores(signal(i),250,method=method).argmax()),i)
 def test_quality_fixes(self):
  for x in [np.zeros((2,500)),np.full((2,500),np.nan),signal(0)*100]:self.assertFalse(all(q['ok'] for q in quality(x,250,['O1','O2'])))
  self.assertTrue(all(q['ok'] for q in quality(signal(0),250,['O1','O2'])))
 def test_trca_and_calibration(self):
  labels=np.tile(np.arange(-1,7),6);blocks=np.repeat(np.arange(6),8);x=np.array([signal(y,seed=i) for i,y in enumerate(labels)])
  for method in ['cca','fbcca','trca']:
   model,report=calibrate(x,labels,blocks,250,FREQUENCIES,method);self.assertTrue(report['enabled']);self.assertEqual(report['test_rest_false_activations'],0)
   self.assertEqual(model['templates'].shape,(7,2,500))
 def test_dwell_reset_and_gap(self):
  d=Dwell(1);self.assertFalse(d.update(1,0));self.assertFalse(d.update(1,.5));self.assertTrue(d.update(1,1));self.assertFalse(d.update(None,1.1));self.assertFalse(d.update(1,2));self.assertFalse(d.update(1,4))
 def test_itr_limits(self):
  self.assertEqual(itr(1/7,7,2),0);self.assertAlmostEqual(itr(1,7,2),30*np.log2(7))
 def picker(self):
  return Picker(FakeSource(),json.loads(Path('examples/ssvep-vocab.synthetic.json').read_text()),SimpleNamespace(window=2.,method='fbcca',channels='O1:1,O2:2'))
 def test_confirmation_requires_candidate_and_nonce(self):
  p=self.picker()
  with self.assertRaises(ValueError):p.dispatch('/confirm',{'nonce':'fake'})
  p.pending={'public':{'nonce':'valid','intent':p.intents[0]},'expires':float('inf')}
  with self.assertRaises(ValueError):p.dispatch('/confirm',{'nonce':'invalid'})
  result=p.dispatch('/confirm',{'nonce':'valid'});self.assertTrue(result['abstained']);self.assertIsNone(result['intent_id']);self.assertFalse(result['automatic_execution_allowed'])
 def test_timing_and_real_calibration_gates(self):
  p=self.picker();self.assertFalse(p.timing({'fps':120,'max_gap_ms':9,'refresh_mode':'frames60'}));self.assertFalse(p.timing({'fps':60,'max_gap_ms':40,'refresh_mode':'time'}))
  p.source=SimpleNamespace(synthetic=False,target=None)
  with self.assertRaises(ValueError):p.dispatch('/start',{})
 def test_stop_clears_pending(self):
  p=self.picker();p.pending={'public':{},'expires':float('inf')};p.active=True;p.stop();self.assertFalse(p.active);self.assertIsNone(p.pending)
 def test_no_flicker_without_explicit_start(self):
  p=self.picker();self.assertEqual(p.dispatch('/decode',{})['state'],'rest')
if __name__=='__main__':unittest.main()
