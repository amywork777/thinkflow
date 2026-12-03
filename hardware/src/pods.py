"""Thinkflow removable hat pods, mm. Prototype fits require physical verification.
Print: PETG FDM, 0.4 nozzle / 0.2 layer. Print clip on its side as modeled.
Check: cad model dfm ID --process printing --technology fdm --material petg --build-volume 220x220x250
"""
import build123d as bd
from cad import model
POCKET=model.param('electrode_pocket',15.6,min=15.2,max=17,unit='mm')
SEAT=model.param('seat_depth',2.0,min=0.8,max=3,unit='mm')

def finish(s,label):
 s.label=label;s.color='#263c42'
 assert s.is_valid and len(s.solids())==1
 return s

def rounded_box(x,y,z,r=4):
 return bd.extrude(bd.RectangleRounded(x,y,r),z)
@model
def electrode_pod():
 # Scalp-side entrance; 15 mm purchased snap electrode rests behind a shoulder.
 s=bd.Cylinder(12,SEAT+1.8,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
 s-=bd.Cylinder(POCKET/2,SEAT,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
 s-=bd.Cylinder(5.5,9,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
 # Flexible split collet; a textile retaining loop carries the load, not scalp pressure.
 s-=bd.Pos(0,10,SEAT/2)*bd.Box(1.2,8,SEAT)
 # 8 mm webbing ears; separately sewn loops anchor pods through hat lining.
 for x in [-14,14]:
  ear=bd.Pos(x,0,0)*rounded_box(8,16,2,2)
  ear-=bd.Pos(x,0,1)*bd.Box(3,10,4)
  s+=ear
 return finish(s,'electrode_pod')
@model
def textile_clip():
 # U section extruded sideways: gap is open to the bed, no long roof bridge.
 section=bd.Polygon((0,0),(22,0),(22,6),(0,6),(0,4.4),(19,4.4),(19,1.6),(0,1.6),align=None)
 s=bd.extrude(section,8)
 return finish(s,'textile_clip_2p8mm_gap')
@model
def electronics_base():
 s=rounded_box(74,74,25,7)
 s-=bd.Pos(0,0,2)*rounded_box(70,70,25,5)
 # Recessed board shelf posts; board retained by insulating straps, not guessed hole sizes.
 for x in [-26,26]:
  for y in [-14,14]:s+=bd.Pos(x,y,2)*bd.Cylinder(3,10,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
 # Narrow slots for insulating retention ties; physical component clearance still required.
 for x in [-36,36]:
  for y in [-8,8]:s-=bd.Pos(x,y,14)*bd.Box(6,4,2)
 # Lid screw pillars outside the octagonal PCB envelope.
 for x in [-32,32]:
  for y in [-32,32]:
   post=bd.Pos(x,y,2)*bd.Cylinder(4.0,23,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
   post-=bd.Pos(x,y,4)*bd.Cylinder(1.05,24,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN));s+=post
 # Open-topped lead exit prints without a roof; lid closes it.
 s-=bd.Pos(0,-36,22)*bd.Box(25,8,10)
 # External textile strap flanges.
 for x in [-40,40]:
  ear=bd.Pos(x,0,0)*rounded_box(10,28,2,3);ear-=bd.Pos(x,0,1)*bd.Box(4,21,4);s+=ear
 return finish(s,'electronics_base')
@model
def electronics_lid():
 s=rounded_box(74,74,2,7)
 for x in [-32,32]:
  for y in [-32,32]:s-=bd.Pos(x,y,0)*bd.Cylinder(1.4,4,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
 # Two short vents, not a waterproof enclosure.
 for x in [-10,10]:s-=bd.Pos(x,0,1)*bd.Box(3,18,4)
 return finish(s,'electronics_lid')
@model
def battery_cradle():
 # Adafruit 1578 cell 36 x 29 x 4.75; 1 mm lateral clearance, loose strap retention.
 s=rounded_box(42,35,8,3)-bd.Pos(0,0,1.6)*rounded_box(38,31,9,1.5)
 for x in [-18,18]:s-=bd.Pos(x,0,6)*bd.Box(6,12,5)
 return finish(s,'battery_cradle')
if __name__=='__main__':
 electrode_pod();textile_clip();electronics_base();electronics_lid();battery_cradle()
