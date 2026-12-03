"""Sequential driver; no multiprocessing, no background training."""
import subprocess,sys,json
from pathlib import Path
P=Path(__file__).parent

def run(*args):
 if '--resume' in sys.argv:
  run_id=str(args[args.index('--id')+1])
  log=P/'experiment_results.jsonl'
  completed=[json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
  if any(r.get('id')==run_id and 'test' in r for r in completed):
   print('Resume: keeping completed',run_id,flush=True);return
 subprocess.run([sys.executable,str(P/'research.py'),*map(str,args)],check=True,cwd=P)
if __name__=='__main__':
 for target in ['text','image','joint']:
  for regime in ['within','cross']:
   for sub in range(1,11):
    run('--id',f'R-{target}-{regime}-{sub:02d}','--target',target,'--regime',regime,'--subject',sub)
 # Architecture and augmentation search predeclared on subject 1.
 for model in ['mlp','eegnet','nice','transformer']:
  for aug in [False,True]:
   run('--id',f'N-{model}-s01-aug{int(aug)}','--model',model,'--epochs',20,*(['--augment'] if aug else []))
 rows=[json.loads(l) for l in (P/'experiment_results.jsonl').read_text().splitlines()]
 candidates=[r for r in rows if r['id'].startswith('N-') and 'validation_top1' in r]
 best=max(candidates,key=lambda r:r['validation_top1'])
 (P/'selected_neural.json').write_text(json.dumps({'selection_rule':'max subject-1 validation top1; no test selection','run':best['id'],'model':best['model'],'augment':best['augment']},indent=2))
 for regime in ['within','cross']:
  for sub in range(1,11):
   run('--id',f'F-{best["model"]}-{regime}-{sub:02d}','--model',best['model'],'--epochs',20,'--regime',regime,'--subject',sub,*(['--augment'] if best['augment'] else []))
