"""Refresh human-readable results from completed experiments, without manual metric entry."""
import json
from pathlib import Path

P = Path(__file__).parent
groups = json.loads((P / 'results/research-summary.json').read_text())
runs = [json.loads(line) for line in (P / 'experiment_results.jsonl').read_text().splitlines()]
completed = [r for r in runs if 'test' in r]
assert len({r['id'] for r in completed}) == len(completed), 'Duplicate completed run IDs'
selected = json.loads((P / 'selected_neural.json').read_text())['model']
expected = {f'R-{target}-{regime}-{sub:02d}' for target in ['text', 'image', 'joint'] for regime in ['within', 'cross'] for sub in range(1, 11)}
expected |= {f'N-{model}-s01-aug{aug}' for model in ['mlp', 'eegnet', 'nice', 'transformer'] for aug in [0, 1]}
expected |= {f'F-{selected}-{regime}-{sub:02d}' for regime in ['within', 'cross'] for sub in range(1, 11)}
expected |= {f'{prefix}-{sub:02d}' for prefix in ['E-source-ensemble', 'S-seen-photo'] for sub in range(1, 11)}
expected |= {f'W-{montage}-{regime}-{sub:02d}' for montage in ['lab17', 'cyton8', 'ganglion4'] for regime in ['within', 'cross'] for sub in range(1, 11)}
expected |= {f'H-full100hz-{regime}-{sub:02d}' for regime in ['within', 'cross'] for sub in range(1, 11)}
missing = expected - {r['id'] for r in completed}
assert not missing, f'Unfinished planned experiments: {sorted(missing)}'
assert all(g['participants'] == 10 for g in groups), 'Incomplete participant comparison'
best = {}
for regime in ['within', 'cross']:
    eligible = [g for g in groups if g['regime'] == regime and g['candidates'] == 100]
    best[regime] = max(eligible, key=lambda g: g['mean']['top1'])

lines = [f'Completed **{len(completed)} numerical experiments** across ten participants. The best observed mean test results are below; selecting the headline family after comparing test results is exploratory, not a new unbiased confirmation. Hyperparameters within each run were selected on validation.', '', '| Evaluation | Model | Top 1 | Top 5 | Top 10 |', '|---|---|---:|---:|---:|']
for regime, g in best.items():
    label = 'Within subject' if regime == 'within' else 'Across subjects'
    model_label = 'NICE-style, augmented' if g['model'] == 'nice' else g['model']
    lines.append(f"| {label} | {model_label} ({g['montage']}) | " + ' | '.join(f"{g['mean'][k]:.2%}" for k in ['top1', 'top5', 'top10']) + ' |')
lines += ['| Chance, 100 candidates | Random ranking | 1% | 5% | 10% |', '', 'These are **four-repeat laboratory photo averages**, with 100 held-out candidate concepts and 1,000 examples per participant. They are not single-trial wearable results. Full comparisons and participant-bootstrap intervals: [research-summary.json](results/research-summary.json). Every completed run and recorded failure: [EXPERIMENTS.md](EXPERIMENTS.md).']
lines += ['', 'Top-1 descriptive participant-bootstrap 95% intervals: ' + '; '.join(regime + ' ' + '–'.join(f'{v:.2%}' for v in g['participant_bootstrap_95ci']['top1']) for regime, g in best.items()) + '. These do not correct for exploratory model-family comparison.']
block = '\n'.join(lines)
readme = P / 'README.md'
text = readme.read_text()
before, rest = text.split('<!-- RESULTS_START -->', 1)
_, after = rest.split('<!-- RESULTS_END -->', 1)
readme.write_text(before + '<!-- RESULTS_START -->\n' + block + '\n<!-- RESULTS_END -->' + after)
(P / 'results/headline.json').write_text(json.dumps({'selection': 'best observed mean test top1, exploratory family comparison', 'completed_experiments': len(completed), 'best': best}, indent=2))
(P / 'SUMMARY.md').write_text('# Thinkflow investigation\n\nPublic source: https://github.com/amywork777/thinkflow\n\n' + block + '\n\nThe offline demo is `demo.html`. Studio-openable hardware, STEP/STL exports, concealed beanie/cap renders and the priced BOM are in `hardware/`. Five printable parts pass general PETG geometry checks; no physical fit, electrical or wearable-accuracy validation has been performed. Stock boards need a generous concealed rear pocket, not a narrow cap strap.\n\nThe synthetic one-command calibration/stream path was exercised; physical BrainFlow and LSL paths remain untested. A local Qwen verbalizer was exercised, with unvalidated prose separate from a constrained description. No model can establish free thoughts, intent or emotions from these results.\n\nEvaluation limits: re-split public dev data, prior baseline exploration, unaudited upstream whitening, one training seed, representative rather than exact stimulus photos, and overlapping cross-subject training sets. Neural architecture selection used subject 1 validation data. Sparse-channel tests reuse lab EEG and do not measure consumer dry electrodes. All code/CAD is MIT; dataset attribution remains CC BY. No EEG samples or model binaries were published.\n')
print(block)
