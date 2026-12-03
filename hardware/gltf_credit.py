"""Retain CC-BY credits inside redistributed GLB files as well as the README."""
import json,struct,hashlib
from pathlib import Path
P=Path(__file__).parent

def stamp(path,credits):
 raw=Path(path).read_bytes();assert raw[:4]==b'glTF';n,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a
 document=json.loads(raw[20:20+n]);document.setdefault('asset',{}).setdefault('extras',{})['thinkflow_attribution']=credits
 data=json.dumps(document,separators=(',',':')).encode();data+=b' '*((-len(data))%4);rest=raw[20+n:];Path(path).write_bytes(struct.pack('<4sII',b'glTF',2,20+len(data)+len(rest))+struct.pack('<II',len(data),0x4e4f534a)+data+rest)

def assembly(path,variant):
 rows=json.loads((P/'assets/manifest.json').read_text());credit=[{k:r[k] for k in ('author','license','source','title','changes')} for r in rows if r['file']==variant+'.glb'];stamp(path,{'garment':credit,'original_hardware_and_scene':'Thinkflow, MIT; third-party garment remains CC BY 4.0','notice':'Concept visualization; no artist endorsement or validated head fit'})

if __name__=='__main__':
 rows=json.loads((P/'assets/manifest.json').read_text())
 for r in rows:
  p=P/'assets'/r['file'];stamp(p,{k:r[k] for k in ('author','license','source','title','changes')});r['derived_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 (P/'assets/manifest.json').write_text(json.dumps(rows,indent=2))
 for variant in ['cap','beanie']:
  for view in ['exterior','cutaway','exploded']:
   p=P/'GLB'/f'{variant}-{view}.glb'
   if p.exists():assembly(p,variant)
