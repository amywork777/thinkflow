"""Synthetic privacy and split/abstention tests. Never reads the user's histories."""
import json,tempfile,unittest
from pathlib import Path
import numpy as np
from personal.extract import Aggregate,write_private
from personal.vocabulary import vocabulary
from personal.model import synthetic_data,train,decode
from personal.client import proposed_message
class PersonalTests(unittest.TestCase):
 def test_no_raw_text_in_derived_vocabulary(self):
  a=Aggregate();a.add('Please fix the bug for SYNTHETIC_PERSON_X in SYNTHETIC_PROJECT_Y','fixture');r=a.result()
  with tempfile.TemporaryDirectory() as tmp:
   write_private(r,Path(tmp));s=(Path(tmp)/'.thinkflow/personal_vocab.json').read_text()
   self.assertNotIn('SYNTHETIC_PERSON_X',s);self.assertNotIn('SYNTHETIC_PROJECT_Y',s);self.assertIn('fix_bug',s)
 def test_sensitive_records_excluded(self):
  a=Aggregate()
  for text in ['Explain my medical diagnosis','Summarize my bank account','Fix this password secret','Plan my prescription'] :a.add(text,'fixture')
  self.assertFalse(a.counts)
 def test_refuses_git_destination(self):
  with tempfile.TemporaryDirectory() as tmp:
   home=Path(tmp);(home/'.git').mkdir()
   with self.assertRaises(ValueError):write_private(Aggregate().result(),home)
 def test_synthetic_never_actionable(self):
  x,y,b,fs=synthetic_data();m,r=train(x,y,b,fs,True);v=vocabulary(['fix_bug','build_feature','explain','summarize','shorten','confirm_yes','decline_no','rest']);o=decode(x[0],m,v)
  self.assertGreater(r['test_accuracy'],.95);self.assertEqual((r['train_n'],r['validation_n'],r['test_n']),(72,24,24));self.assertTrue(o['abstained']);self.assertIsNone(o['intent_id']);self.assertFalse(m['enabled'])
  self.assertEqual(proposed_message(o)['messages'],[])
 def test_reject_short_calibration(self):
  x,y,b,fs=synthetic_data(blocks=3)
  with self.assertRaises(ValueError):train(x,y,b,fs,True)
 def test_invalid_epoch_abstains(self):
  x,y,b,fs=synthetic_data();m,_=train(x,y,b,fs,True);o=decode(np.full((8,256),np.nan),m,vocabulary(['rest']*8));self.assertTrue(o['abstained'])
 def test_adapter_never_authorizes_actions(self):
  out=proposed_message({'abstained':False,'synthetic':False,'instruction':'Yes.'});self.assertTrue(out['requires_human_confirmation']);self.assertFalse(out['automatic_execution_allowed'])
if __name__=='__main__':unittest.main()
