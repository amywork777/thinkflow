"""Run after modeling to refresh requested printable files and styling GLBs."""
from pathlib import Path
from pods import electrode_pod,textile_clip,electronics_base,electronics_lid,battery_cradle
from headwear import beanie,cap,concealed_layout
P=Path(__file__).resolve().parents[1]
if __name__=='__main__':
 for function in [electrode_pod,textile_clip,electronics_base,electronics_lid,battery_cradle]:
  h=function();h.export(P/'STEP'/f'{function.__name__}.step');h.export(P/'STL'/f'{function.__name__}.stl');print(function.__name__,h.id,flush=True)
 for function in [beanie,cap,concealed_layout]:
  h=function();h.export(P/'GLB'/f'{function.__name__}.glb');h.export(P/'STEP'/f'{function.__name__}.step');print(function.__name__,h.id,flush=True)
