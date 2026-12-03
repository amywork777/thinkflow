"""Replay a trained research encoder on a preprocessed 17x100 epoch."""
from research import *
from brain import decode
from prepare_research import feat
import csv
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--model',required=True);p.add_argument('--epoch',required=True);p.add_argument('--output',default='results/research-example.json');a=p.parse_args()
 m=torch.load(a.model,weights_only=True);clip=np.load(P/'data/clip.npz');names=clip['concepts'].tolist();spec=json.loads((P/'protocol.json').read_text());candidates=[names.index(n) for n in spec['test_concepts']]
 raw=np.load(a.epoch)
 if raw.shape!=(17,100) or not np.isfinite(raw).all():raise ValueError('Expected one finite 17x100 preprocessed epoch')
 if m.get('feature_kind')=='full100hz':
  raw=raw.astype('float32');raw-=raw[:,:20].mean(-1,keepdims=True);f=raw[:,20:100][None]
 else:f=feat(raw)
 if 'channels' in m:f=f[:,m['channels'],:]
 x=(torch.tensor(f.reshape(1,-1))-m['mean'])/m['std']
 if 'w' in m:z=x@m['w']
 else:
  model=Encoder(m['kind']);model.load_state_dict(m['state']);model.eval()
  with torch.inference_mode():z=model(x)
 e=m['embedding'] if 'embedding' in m else torch.tensor(clip[m['target']] if m['target']!='joint' else (clip['image']+clip['text'])/2)
 scores=(normalize(z)@normalize(e[candidates]).T)[0].numpy();rows0=list(csv.DictReader(open(P/'data/concepts.csv')));rows=[rows0[i] for i in candidates]
 r=decode(scores,rows);r['candidate_count']=len(candidates);r['model_path']=str(a.model);r['embedding']='frozen CLIP ViT-B/32 '+m['target'];Path(a.output).write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
