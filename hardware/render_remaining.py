"""Strictly serial final renders; never launch concurrent Blender processes."""
from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent
for variant,view in [('cap','exterior'),('cap','cutaway'),('cap','exploded'),('beanie','exterior'),('beanie','cutaway'),('beanie','exploded')]:
 print('START',variant,view,flush=True)
 with (p/'tmp'/f'{variant}-{view}-final.log').open('w') as log:
  subprocess.run(['cad','run',str(p/'render_collection.py'),variant,view],stdout=log,stderr=subprocess.STDOUT,check=True)
 print('DONE',variant,view,flush=True)
