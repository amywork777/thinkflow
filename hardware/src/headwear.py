"""Concealed-electronics styling concepts. Garments are references, not printable parts.
No claim of anthropometric fit: stock 61 mm boards require a rear lining pocket.
"""
import math
import build123d as bd
from cad import model
from pods import electrode_pod,electronics_base,electronics_lid,battery_cradle
ACTIVE={'Pz':(0,35,92),'P3':(-42,35,80),'P4':(42,35,80),'POz':(0,67,74),'PO7':(-65,65,43),'PO8':(65,65,43),'O1':(-32,81,40),'O2':(32,81,40)}
def cloth(cap=False):
 # Generous rear volume / slouch conceals components; size is a styling assumption.
 outer=bd.loft([bd.Plane.XY.offset(z)*bd.Ellipse(rx,ry) for z,rx,ry in ([(0,100,115),(45,103,118),(90,86,101),(120,35,45),(130,2,2)] if cap else [(0,100,115),(45,103,118),(95,86,101),(145,35,45),(155,2,2)])])
 inner=bd.loft([bd.Plane.XY.offset(z)*bd.Ellipse(rx,ry) for z,rx,ry in ([(-1,97,112),(45,100,115),(87,83,98),(117,32,42),(127,1,1)] if cap else [(-1,97,112),(45,100,115),(95,83,98),(142,32,42),(152,1,1)])])
 shell=bd.Pos(0,22,0)*(outer-inner);shell.label='opaque_fabric_reference';shell.color='#64786b' if cap else '#343948'
 parts=[shell]
 cuff=bd.Pos(0,22,0)*bd.extrude(bd.Ellipse(102 if cap else 107,117 if cap else 122)-bd.Ellipse(99,114),20 if cap else 42);cuff.label='fabric_sweatband' if cap else 'folded_knit_cuff';cuff.color=shell.color;parts.append(cuff)
 if cap:
  brim=bd.Pos(0,-83,0)*bd.extrude(bd.Ellipse(81,63),3)
  brim-=bd.Pos(0,22,0)*bd.extrude(bd.Ellipse(97,112),10);brim.label='ordinary_fabric_bill';brim.color=shell.color;parts.append(brim)
 return parts

def hidden_parts():
 parts=[]
 for name,xyz in ACTIVE.items():
  v=bd.Vector(xyz).normalized();pos=v*89+bd.Vector(0,0,15)
  s=bd.Plane(origin=pos,z_dir=v).location*bd.Rot(0,0,90 if name in ['Pz'] else 0)*electrode_pod().shape;s.label='inside_lining_'+name;parts.append(s)
 # Back-panel pocket, above adjustment strap; NOT a claim it fits in a narrow strap.
 loc=bd.Pos(0,90,37)*bd.Rot(-90,0,0)
 s=loc*electronics_base().shape;s.label='concealed_rear_board_pod';parts.append(s)
 s=loc*bd.Pos(0,0,25)*electronics_lid().shape;s.label='concealed_rear_lid';parts.append(s)
 s=loc*bd.Pos(0,0,2)*battery_cradle().shape;s.label='internal_battery_cradle';parts.append(s)
 return parts
@model
def beanie():return bd.Compound(children=cloth(False),label='thinkflow_beanie_exterior')
@model
def cap():return bd.Compound(children=cloth(True),label='thinkflow_cap_exterior')
@model
def concealed_layout():
 # Cutaway deliberately removes fabric; separate from normal-looking exterior renders.
 return bd.Compound(children=hidden_parts(),label='concealed_hardware_cutaway')
if __name__=='__main__':beanie();cap();concealed_layout()
