"""Optional reproducible download of public CC-BY source meshes, kept in ignored tmp/."""
from pathlib import Path
import hashlib,json,urllib.request
P=Path(__file__).parent
paths={'cap':'glbs/000-153/75d11d363e1c4884a714a776049ea4a0.glb','beanie':'glbs/000-042/4493602bc41e482a975482c1830f77fb.glb'}
manifest=json.loads((P/'assets/manifest.json').read_text());P.joinpath('tmp').mkdir(exist_ok=True)
for variant,remote in paths.items():
 dest=P/'tmp'/f'artist-{variant}.glb'
 with urllib.request.urlopen('https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+remote,timeout=90) as src:dest.write_bytes(src.read())
 expected=next(r['original_sha256'] for r in manifest if r['file']==variant+'.glb');assert hashlib.sha256(dest.read_bytes()).hexdigest()==expected
 print('Verified licensed source:',variant)
