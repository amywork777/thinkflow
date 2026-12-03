"""Licensed garment meshes + Studio pods. Run one variant/view at a time with cad run.
Geometry is a nominal montage visualization, not a validated head fit or custom PCB design.
"""
import sys,math,json
from pathlib import Path
import time
while (Path(__file__).parent/'tmp/.pause').exists() and '--review' not in sys.argv:time.sleep(1)
import bpy,bmesh
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view
from cad.blender import load
from gltf_credit import assembly
P=Path(__file__).parent
variant=sys.argv[1] if len(sys.argv)>1 else 'cap';view=sys.argv[2] if len(sys.argv)>2 else 'exterior';draft='--draft' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True);scene=bpy.context.scene

def material(name,color,metal=0,rough=.5):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True;bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough;return m
shellmat=material('Warm graphite housing',(.035,.047,.052),.1,.38);gold=material('Gold contact',(.58,.34,.09),.8,.25);pcbmat=material('Teal solder mask',(.018,.13,.12),.15,.35);chipmat=material('IC package',(.012,.018,.023),.05,.3);silver=material('Battery foil',(.55,.59,.61),.7,.3);wiremat=material('Insulated flex leads',(.72,.36,.10),.25,.45)

def box(name,loc,size,mat,r=.002):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(mat)
 if r:
  b=o.modifiers.new('Soft edges','BEVEL');b.width=r;b.segments=4;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o

def line(name,points,r,mat):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
 for b,p in zip(s.bezier_points,points):b.co=p;b.handle_left_type='AUTO';b.handle_right_type='AUTO'
 o=bpy.data.objects.new(name,c);scene.collection.objects.link(o);c.materials.append(mat);return o

def sphere(name,pos,r,mat):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=r,location=pos);o=bpy.context.object;o.name=name;o.data.materials.append(mat)
 for f in o.data.polygons:f.use_smooth=True
 return o

m=load(P/'assets'/f'{variant}.glb');garments=[o for o in m.objects.values() if o.type=='MESH']
pts=[o.matrix_world@v.co for o in garments for v in o.data.vertices];lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)));scale=.215/(hi.x-lo.x)
upper=[p for p in pts if p.z>lo.z+.45*(hi.z-lo.z)];cx=(min(p.x for p in upper)+max(p.x for p in upper))/2;cy=(min(p.y for p in upper)+max(p.y for p in upper))/2 if variant=='cap' else (lo.y+hi.y)/2
transform=Matrix.Rotation(math.pi if variant=='cap' else 0,4,'Z')@Matrix.Scale(scale,4)@Matrix.Translation((-cx,-cy,-lo.z))
for o in garments:
 o.data.transform(transform@o.matrix_world);o.parent=None;o.matrix_world=Matrix.Identity(4);o.name=variant+'_licensed_textile'
 for f in o.data.polygons:f.use_smooth=True
 # Keep the downloaded PBR maps, including actual knit/seam normal detail.
 for mat in o.data.materials:
  bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.85
  base=bs.inputs['Base Color']
  if base.is_linked:
   old=base.links[0].from_socket;mix=mat.node_tree.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[2].default_value=(.40,.40,.40,1);mat.node_tree.links.new(old,mix.inputs[1]);mat.node_tree.links.new(mix.outputs[0],base)
  else:base.default_value=(.024,.05,.075,1) if variant=='cap' else (.1,.12,.13,1)
  if not bs.inputs['Normal'].is_linked:
   noise=mat.node_tree.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=350;bump=mat.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.00018;bump.inputs['Strength'].default_value=.25;mat.node_tree.links.new(noise.outputs['Fac'],bump.inputs['Height']);mat.node_tree.links.new(bump.outputs[0],bs.inputs['Normal'])
 if view=='cutaway':
  bm=bmesh.new();bm.from_mesh(o.data)
  # Remove the rear-right sector to reveal the interior; retain most fabric silhouette.
  bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=1e-6,plane_co=(.015,0,0),plane_no=(1,-1,0),clear_outer=True,clear_inner=False);bm.to_mesh(o.data);bm.free()
 if view=='exploded':o.location.z=.26

# Version-pinned MNE standard 10-20/10-10 coordinates, mm -> m; translation aligns nominal head.
lines=(P/'assets/standard_1020.elc').read_text().splitlines();pi=lines.index('Positions');li=lines.index('Labels');coords=[list(map(float,l.split())) for l in lines[pi+1:li] if l.strip()];names=[l.strip() for l in lines[li+1:] if l.strip()];montage=dict(zip(names,coords));active=['Pz','P3','P4','POz','PO7','PO8','O1','O2'];positions={n:Vector((montage[n][0]*.0009,montage[n][1]*.0009+.010,montage[n][2]*.0009+.030)) for n in active+['Fpz','AFz']}
tech=[];pod_model=load(P/'GLB/electrode_pod.glb');templates=[o for o in pod_model.objects.values() if o.type=='MESH'];pod=templates[0];pod.data.transform(pod.matrix_world);pod.parent=None;pod.matrix_world=Matrix.Identity(4);pod.hide_render=True;pod.hide_viewport=True
for n,pos in positions.items():
 normal=(pos-Vector((0,.010,.025))).normalized();offset=Vector((0,0,.085)) if view=='exploded' else Vector()
 if n in active:
  o=bpy.data.objects.new('pod_'+n,pod.data.copy());scene.collection.objects.link(o);o.data.materials.clear();o.data.materials.append(shellmat);o.location=pos+offset;o.rotation_euler=normal.to_track_quat('Z','Y').to_euler();tech.append(o)
  contact=sphere('dry_contact_'+n,pos-normal*.001+offset,.0065,gold);contact.scale.z=.45;contact.rotation_euler=normal.to_track_quat('Z','Y').to_euler();tech.append(contact)
 else:
  o=sphere('flat_reference_'+n,pos+offset,.007,gold);o.scale.z=.25;o.rotation_euler=normal.to_track_quat('Z','Y').to_euler();tech.append(o)
 # Routes follow the lining via the crown then rear band. Not a fabricated flex circuit.
 route=[pos+normal*.004+offset,Vector((pos.x*.8,-.045,.133))+offset,Vector((pos.x*.5,-.075,.102))+offset,Vector((pos.x*.2,-.075,.074))+offset]
 tech.append(line('flex_lead_'+n,route,.00065,wiremat))
# Stock-board envelope, honest full scale; rear panel ABOVE strap, not an impossible thin strap PCB.
boardoff=Vector((.12,0,0)) if view=='exploded' else Vector()
case=box('rear_pocket_case',Vector((0,-.077,.049))+boardoff,(.074,.025,.074),shellmat,.006);tech.append(case)
if view!='exterior':case.hide_render=True
board=box('61mm_stock_board_envelope',Vector((0,-.077,.053))+boardoff,(.0612,.0016,.0612),pcbmat,.003);tech.append(board)
for x,z,w,h in [(-.014,.06,.014,.014),(.014,.06,.014,.014),(0,.039,.022,.012)]:tech.append(box('representative_IC',Vector((x,-.081,z))+boardoff,(w,.004,h),chipmat,.001))
for i in range(8):tech.append(box('channel_connector',Vector((-.026+i*.0074,-.082,.078))+boardoff,(.003,.005,.004),gold,.0004))
batpos=Vector((0,-.069,.025))+(Vector((.19,0,0)) if view=='exploded' else Vector());tech.append(box('battery_36x29x4p75',batpos,(.036,.00475,.029),silver,.002))
tech.append(line('battery_leads',[batpos,batpos+Vector((.021,-.004,.01)),Vector((.017,-.077,.035))+boardoff],.0008,wiremat))
# Removable textile band, schematic lining support, intentionally distinct from garment.
bandmat=material('Inner lining',(.12,.15,.16),0,.93)
pts=[(.09*math.cos(t),.085*math.sin(t),(.069 if variant=='beanie' else .029)+( .085 if view=='exploded' else 0)) for t in [i*2*math.pi/64 for i in range(65)]]
tech.append(line('removable_lining_band',pts,.003,bandmat))
if view=='exterior':
 # Exterior is opaque; show all actual hardware so protrusions cannot be hidden by this script.
 pass
# Render a posed GLB for Studio; original files retained separately with provenance.
if not draft:
 for o in list(bpy.context.selected_objects):o.select_set(False)
 for o in garments+tech:
  if not o.hide_render:o.select_set(True)
 bpy.ops.export_scene.gltf(filepath=str(P/'GLB'/f'{variant}-{view}.glb'),export_format='GLB',use_selection=True,export_apply=True)
 assembly(P/'GLB'/f'{variant}-{view}.glb',variant)

# Quiet editorial studio. Rear views reveal the pocket; front exterior shows a normal hat.
scene.render.resolution_x=1800;scene.render.resolution_y=1500;scene.render.resolution_percentage=60 if draft else 100
scene.render.threads_mode='FIXED';scene.render.threads=2
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=12 if draft else 32;scene.cycles.use_denoising=True
center=Vector((.015,0,.115 if variant=='beanie' else .075))
if view=='exploded':center=Vector((.045,0,.25))
aim=bpy.data.objects.new('aim',None);aim.location=center;scene.collection.objects.link(aim)
cam=bpy.data.objects.new('camera',bpy.data.cameras.new('camera'));scene.collection.objects.link(cam);cam.data.type='ORTHO';cam.data.ortho_scale=.52 if view!='exploded' else .78
cam.location=center+Vector((.44,.65,.32) if view=='exterior' else (.48,-.65,.34));cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();scene.camera=cam
for name,offset,power,size in [('Key',(-.3,.2,.65),12,.45),('Fill',(.4,-.5,.3),7,.4),('Rim',(-.1,-.4,.5),10,.35)]:
 o=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA'));scene.collection.objects.link(o);o.location=center+Vector(offset);o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
scene.world=bpy.data.worlds.new('Studio');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.82,.85,.87,1);scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.35
floor=material('Warm paper',(.76,.77,.73),0,.9);box('floor',(0,0,-.012),(200,200,.002),floor,0);scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
# Camera-facing text and leaders are scene geometry, not a retouched product photograph.
ink=material('Caption ink',(.025,.055,.06),0,1);bs=ink.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=(.025,.055,.06,1);bs.inputs['Emission Strength'].default_value=1
ink.node_tree.nodes.clear();em=ink.node_tree.nodes.new('ShaderNodeEmission');em.inputs['Color'].default_value=(.005,.012,.015,1);out=ink.node_tree.nodes.new('ShaderNodeOutputMaterial');ink.node_tree.links.new(em.outputs[0],out.inputs['Surface'])
fontpath='/System/Library/Fonts/Supplemental/Arial Bold.ttf';font=bpy.data.fonts.load(fontpath) if Path(fontpath).exists() else None
W=cam.data.ortho_scale;H=W*1500/1800

def screen(x,y):return cam.matrix_world@Vector(((x-.5)*W,(y-.5)*H,-.30))
bpy.context.view_layer.update()
def text(label,x,y,size=.010):
 c=bpy.data.curves.new(label,'FONT');c.body=label;c.size=size;c.space_character=1.08
 if font:c.font=font
 o=bpy.data.objects.new('label_'+label,c);scene.collection.objects.link(o);o.location=screen(x,y);o.rotation_euler=cam.rotation_euler;c.materials.append(ink)
 return o
text('thinkflow / '+variant,.055,.92,.016 if view!='exploded' else .020)
text({'exterior':'Ordinary outside.','cutaway':'Inside the lining.','exploded':'A removable system.'}[view],.055,.875,.010 if view!='exploded' else .013)
text('CONCEPT ASSEMBLY  /  PHYSICAL FIT & DECODING UNVALIDATED',.055,.045,.006 if view!='exploded' else .0075)
anchors={}
def callout(label,point,x,y):
 text(label,x,y,.0075 if view!='exploded' else .010);v=world_to_camera_view(scene,cam,Vector(point));start=screen(x,y-.012);end=screen(v.x,v.y);line('leader_'+label,[start,screen(x+.025,y-.025),end],.00025,ink);anchors[label]=list(point)
if view=='cutaway':
 callout('01  Dry EEG pods\nPz · P3/P4 · POz\nPO7/PO8 · O1/O2',positions['P4'],.055,.73)
 callout('02  Flexible leads\nInside removable lining',(.025,-.068,.11),.69,.75)
 callout('03  Stock board\n'+('Rear pocket ABOVE strap' if variant=='cap' else 'Rear pocket inside fold'),(0,-.082,.06),.67,.28)
 callout('04  Battery\nRemoved for charging',batpos,.055,.27)
 text('Front lining: Fpz reference + AFz bias (not visible)',.055,.095,.005)
if view=='exploded':
 callout('01  Licensed textile shell\nLifted for illustration',(.04,0,.32 if variant=='cap' else .38),.055,.78)
 callout('02  Pods + lining harness\nNominal 10-10 montage',positions['P4']+Vector((0,0,.085)),.055,.43)
 callout('03  Board envelope\n61.2 mm square',Vector((0,-.081,.06))+boardoff,.70,.32)
 callout('04  Battery + soft pocket',batpos,.70,.18)
# Tiny channel IDs help distinguish nominal positions without presenting a scalp fitting template.
if view=='cutaway':
 for n in active:
  p=positions[n];q=world_to_camera_view(scene,cam,p);text(n,q.x+.008,q.y+.005,.0055)
scene.render.filepath=str(P/'renders'/f'{variant}-{view}{"-draft" if draft else ""}.png');bpy.ops.render.render(write_still=True)
if not draft:
 (P/'tmp'/f'{variant}-{view}-layout.json').write_text(json.dumps({'nominal_channel_positions_m':{k:list(v) for k,v in positions.items()},'board_mm':[61.2,61.2,1.6],'case_mm':[74,74,25],'garment_uniform_scale':scale,'callout_anchors':anchors,'not_a_head_fit_validation':True},indent=2))
 bpy.ops.wm.save_as_mainfile(filepath=str(P/'tmp'/f'{variant}-{view}.blend'))
