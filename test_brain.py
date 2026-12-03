import unittest,json
import numpy as np
from brain import features,infer,ROOT
class Checks(unittest.TestCase):
 def test_reject_bad_epoch(self):
  with self.assertRaises(ValueError):features(np.zeros((4,100)))
  with self.assertRaises(ValueError):features(np.full((17,100),np.nan))
 def test_no_split_leakage(self):
  s=np.load(ROOT/'results/split.npz')
  for a,b in [('train','test'),('train','validation'),('validation','test')]:self.assertFalse(set(s[a])&set(s[b]))
 def test_replay(self):
  r=infer(ROOT/'results/example_epoch.npy'); saved=json.loads((ROOT/'results/example.json').read_text())
  self.assertEqual(r['concepts'],saved['concepts']);self.assertFalse(r['calibrated']);self.assertIsNone(r['attributes']['intent'])
if __name__=='__main__':unittest.main()
