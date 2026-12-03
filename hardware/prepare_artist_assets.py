"""Extract only licensed garments from downloaded artist GLBs; retain attribution manifest."""
import bpy,json,hashlib,struct
from pathlib import Path
from mathutils import Matrix
from cad.blender import load
P=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True);manifest=[]
for variant in ['cap','beanie']:
 source=P/'tmp'/f'artist-{variant}.glb';raw=source.read_bytes();n=struct.unpack_from('<I',raw,12)[0];j=json.loads(raw[20:20+n]);credit=j['asset']['extras'];m=load(source)
 allobjs=[o for o in m.objects.values() if o.type=='MESH'];objs=[o for o in allobjs if variant=='cap' or any(x.name.startswith(('band_FRONT','FABRIC_1_FRONT')) for x in o.data.materials)]
 assert objs
 for o in allobjs:
  if o not in objs:bpy.data.objects.remove(o,do_unlink=True)
 pts=[o.matrix_world@v.co for o in objs for v in o.data.vertices];lo=[min(v[i] for v in pts) for i in range(3)];hi=[max(v[i] for v in pts) for i in range(3)];print(variant,lo,hi,'meshes',[o.name for o in objs],flush=True)
 for o in list(bpy.context.selected_objects):o.select_set(False)
 for o in objs:o.select_set(True)
 dest=P/'assets'/f'{variant}.glb';bpy.ops.export_scene.gltf(filepath=str(dest),export_format='GLB',use_selection=True,export_animations=False)
 manifest.append({'file':dest.name,**credit,'download_mirror':'https://huggingface.co/datasets/allenai/objaverse','original_sha256':hashlib.sha256(raw).hexdigest(),'derived_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'changes':'Garment-only export; removed avatar geometry from beanie. Scene uniformly scales, recolors and cuts/explodes copies. No geometric garment fabrication claim.'})
 for o in objs:bpy.data.objects.remove(o,do_unlink=True)
(P/'assets/manifest.json').write_text(json.dumps(manifest,indent=2))
