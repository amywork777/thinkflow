"""Render concealed headwear exterior; run sequentially with cad run render.py beanie|cap."""
import sys,math
from pathlib import Path
import bpy
from mathutils import Vector
from cad.blender import load
P=Path(__file__).parent;variant=sys.argv[1] if len(sys.argv)>1 else 'beanie'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;model=load(P/'GLB'/f'{variant}.glb')
# Procedural fabric surface; geometric pods are omitted from exterior styling views.
for obj in model.nodes:
 if getattr(obj,'type',None)!='MESH':continue
 for mat in obj.data.materials:
  if mat is None:continue
  mat.use_nodes=True;n=mat.node_tree.nodes;l=mat.node_tree.links;bs=n.get('Principled BSDF')
  if bs:
   bs.inputs['Roughness'].default_value=.92
   noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=230 if variant=='beanie' else 450;noise.inputs['Detail'].default_value=2
   bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.3;bump.inputs['Distance'].default_value=.00045;l.new(noise.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs['Normal'],bs.inputs['Normal'])
scene.render.resolution_x=1600;scene.render.resolution_y=1200;scene.render.resolution_percentage=100
scene.render.threads_mode='FIXED';scene.render.threads=2
center=model.center;aim=bpy.data.objects.new('aim',None);aim.location=center;scene.collection.objects.link(aim)
camera=bpy.data.objects.new('camera',bpy.data.cameras.new('camera'));scene.collection.objects.link(camera);camera.data.lens=65
camera.location=center+Vector((.40,-.62,.30));camera.constraints.new('TRACK_TO').target=aim;scene.camera=camera
for name,pos,power,size in [('key',(.25,-.35,.55),35,.45),('fill',(-.35,-.1,.25),12,.5),('rim',(.15,.4,.35),30,.3)]:
 lamp=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA'));lamp.location=Vector(pos);lamp.data.energy=power;lamp.data.shape='DISK';lamp.data.size=size;lamp.constraints.new('TRACK_TO').target=aim;scene.collection.objects.link(lamp)
scene.world=bpy.data.worlds.new('world');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.76,.79,.81,1);scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.35
bpy.ops.mesh.primitive_plane_add(size=3,location=(0,0,model.box[0].z-.001));floor=bpy.context.object;mat=bpy.data.materials.new('studio_floor');mat.diffuse_color=(.75,.77,.79,1);floor.data.materials.append(mat)
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=32;scene.cycles.use_denoising=True
scene.render.filepath=str(P/'renders'/f'{variant}.png');bpy.ops.render.render(write_still=True)
