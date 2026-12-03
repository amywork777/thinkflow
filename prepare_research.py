"""Memory-bounded preprocessing of public derivative; saves per-subject features."""
import os
os.environ['OMP_NUM_THREADS']='1'
from pathlib import Path
import csv,json,hashlib
import numpy as np
P=Path(__file__).parent

def feat(a):
 a=a.astype('float32');a-=a[...,:20].mean(-1,keepdims=True)
 return a[...,20:80].reshape(-1,17,20,3).mean(-1)
if __name__=='__main__':
 rows=list(csv.DictReader(open(P/'data/train_images.csv')));print(rows[:2],flush=True)
 concepts=list(csv.DictReader(open(P/'data/concepts.csv')));names=[r['concept'] for r in concepts];lookup={n:i for i,n in enumerate(names)}
 labels=list(csv.DictReader(open(P/'data/dev_labels.csv')))
 train=np.load(P/'data/train_eeg.npy',mmap_mode='r');dev=np.load(P/'data/dev_eeg.npy',mmap_mode='r');print(train.shape,flush=True)
 # Training photos preserve shared order across participants; dev is independently shuffled.
 ty=np.array([lookup[r['concept']] for r in rows]);assert len(ty)==train.shape[1]
 dnames=sorted({r['concept'] for r in labels});rng=np.random.default_rng(2026);perm=rng.permutation(dnames)
 spec={'seed':2026,'validation_concepts':sorted(perm[:100].tolist()),'test_concepts':sorted(perm[100:].tolist()),'training_concepts':sorted(set(r['concept'] for r in rows)),'policy':'freeze before CLIP results; test concepts never trained; validation concepts only select hyperparameters'}
 assert not set(spec['training_concepts'])&set(dnames)
 (P/'protocol.json').write_text(json.dumps(spec,indent=2))
 for sub in range(10):
  x=np.concatenate([feat(train[sub,i:i+128].astype('float32').mean(1)) for i in range(0,len(ty),128)])
  lr=[r for r in labels if int(r['subject'])==sub+1];dy=np.array([lookup[r['concept']] for r in lr]);dx=feat(dev[sub,[int(r['trial']) for r in lr]])
  np.savez(P/f'data/features-{sub+1:02d}.npz',train=x,train_y=ty,dev=dx,dev_y=dy)
  print('Prepared participant',sub+1,flush=True)
