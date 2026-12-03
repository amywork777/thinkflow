import unittest
import numpy as np
from calibrate_stream import feature
class LiveTests(unittest.TestCase):
 def test_feature(self):
  t=np.arange(250)/250;x=np.tile(np.sin(2*np.pi*10*t),(8,1));f=feature(x,250);self.assertEqual(f.shape,(160,));self.assertTrue(np.isfinite(f).all())
 def test_rejection(self):
  with self.assertRaises(ValueError):feature(np.full((8,250),np.nan),250)
  with self.assertRaises(ValueError):feature(np.tile([0,2000],(8,125)),250)
if __name__=='__main__':unittest.main()
