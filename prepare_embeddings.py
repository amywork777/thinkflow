"""Cache frozen OpenAI CLIP ViT-B/32 concept image and text targets."""
import os
os.environ['HF_HOME']=str(__import__('pathlib').Path(__file__).parent/'.cache/hf')
os.environ['OMP_NUM_THREADS']='1'
import csv,json,hashlib
from pathlib import Path
import numpy as np
import torch,open_clip
from PIL import Image
p=Path(__file__).parent
torch.set_num_threads(1)
model,_,transform=open_clip.create_model_and_transforms('ViT-B-32',pretrained='openai',device='cpu',cache_dir=str(p/'.cache/clip'))
model.eval();tokenizer=open_clip.get_tokenizer('ViT-B-32')
rows=list(csv.DictReader(open(p/'data/concepts.csv')))
texts=[];images=[]
with torch.inference_mode():
 for start in range(0,len(rows),16):
  batch=rows[start:start+16]
  t=tokenizer(['a photo of a '+r['word'] for r in batch]);texts.append(model.encode_text(t,normalize=True).numpy())
  x=torch.stack([transform(Image.open(p/'data/images'/f"{r['concept']}.jpg").convert('RGB')) for r in batch]);images.append(model.encode_image(x,normalize=True).numpy())
  print(f'{start+len(batch)}/{len(rows)}',flush=True)
np.savez(p/'data/clip.npz',text=np.concatenate(texts),image=np.concatenate(images),concepts=np.array([r['concept'] for r in rows]))
(p/'data/clip_provenance.json').write_text(json.dumps({'model':'ViT-B-32','pretrained':'openai','library':open_clip.__version__,'torch':torch.__version__,'prompt':'a photo of a {word}','image_target':'one CC0 representative per concept; NOT the exact stimulus photograph','sha256':hashlib.sha256((p/'data/clip.npz').read_bytes()).hexdigest()},indent=2))
