"""Replay a fixed first test example using a validation-selected participant-1 model."""
import json
from pathlib import Path
import subprocess
import sys
import csv
import numpy as np

P = Path(__file__).parent
rows = [json.loads(line) for line in (P / 'experiment_results.jsonl').read_text().splitlines()]
eligible = [r for r in rows if r.get('subject') == 1 and r.get('regime') == 'within'
            and r.get('candidates') == 100 and 'validation_top1' in r
            and r['id'].startswith(('R-', 'F-', 'W-', 'H-'))]
best = max(eligible, key=lambda r: r['validation_top1'])
concepts = set(json.loads((P / 'protocol.json').read_text())['test_concepts'])
with open(P / 'data/dev_labels.csv') as f:
    eligible_trials = [r for r in csv.DictReader(f) if int(r['subject']) == 1 and r['concept'] in concepts]
example = min(eligible_trials, key=lambda r: int(r['trial']))
trial = int(example['trial'])
np.save(P / 'data/replay_epoch.npy', np.load(P / 'data/dev_eeg.npy', mmap_mode='r')[0, trial])
provenance = {'model_run': best['id'], 'selection': 'highest participant-1 validation top1 among completed cohort methods; earliest run breaks ties; no test metric used',
              'validation_top1': best['validation_top1'],
              'subject': 1, 'trial': trial,
              'example': 'participant 1 first test-eligible dev trial in recorded order, fixed before final model selection; not chosen for correctness'}
subprocess.run([sys.executable, 'infer_research.py', '--model', f"research_runs/{best['id']}/model.pt",
                '--epoch', 'data/replay_epoch.npy', '--output', 'results/research-example.json'], cwd=P, check=True)
with open(P / 'data/concepts.csv') as f:
    truth = next(r['word'] for r in csv.DictReader(f) if r['concept'] == example['concept'])
prediction = json.loads((P / 'results/research-example.json').read_text())
provenance.update(evaluation_ground_truth=truth, top1_correct=prediction['concepts'][0]['concept'] == truth,
                  ground_truth_policy='evaluation annotation only; not supplied to encoder or language model; one example is not an accuracy estimate')
(P / 'results/replay-selection.json').write_text(json.dumps(provenance, indent=2))
print(json.dumps(provenance, indent=2))
