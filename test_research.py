import unittest,json
from pathlib import Path
import torch
from research import Encoder,metrics
class ResearchTests(unittest.TestCase):
 def test_shapes_gradients(self):
  for name in ['mlp','eegnet','nice','transformer']:
   model=Encoder(name);x=torch.randn(3,340);z=model(x);self.assertEqual(z.shape,(3,512));z.square().mean().backward();self.assertTrue(torch.isfinite(z).all())
 def test_split(self):
  p=json.loads(Path('protocol.json').read_text());a,b,c=[set(p[k]) for k in ['training_concepts','validation_concepts','test_concepts']];self.assertFalse(a&b or a&c or b&c);self.assertEqual(len(b),100);self.assertEqual(len(c),100)
 def test_metric(self):
  e=torch.eye(12);m=metrics(e,e,list(range(12)),list(range(12)));self.assertEqual(m['top1'],1.)
if __name__=='__main__':unittest.main()
