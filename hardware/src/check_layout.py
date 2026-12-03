"""Geometric containment check; deliberately does not claim head/skin fit."""
import build123d as bd
from cad import model
from headwear import hidden_parts
@model
def checked_layout():
 envelope=bd.Pos(0,22,0)*bd.loft([bd.Plane.XY.offset(z)*bd.Ellipse(rx,ry) for z,rx,ry in [(-1,97,112),(45,100,115),(87,83,98),(117,32,42),(127,1,1)]])
 parts=hidden_parts()
 # Planted fault: a translated pod must fail the containment predicate.
 assert ((bd.Pos(1000,0,0)*parts[0])-envelope).volume>.01
 for part in parts:
  outside=part-envelope
  assert outside.volume<.01,f'{part.label}: {outside.volume:.3f} mm3 outside fabric envelope'
 return bd.Compound(children=parts,label='contained_layout')
if __name__=='__main__':checked_layout()
