"""Publish only numerical validation histories, never EEG/model binaries."""
import shutil
from pathlib import Path
p=Path(__file__).parent;out=p/'results/validation-histories';out.mkdir(exist_ok=True)
for run in (p/'research_runs').iterdir():
 for filename in ['history.json','search.json']:
  src=run/filename
  if src.exists():shutil.copyfile(src,out/f'{run.name}-{filename}')
