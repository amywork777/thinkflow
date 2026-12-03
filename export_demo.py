"""Package the offline report and public artifacts; never copy recordings or checkpoints."""
import argparse
from pathlib import Path
import shutil
import subprocess

p = argparse.ArgumentParser()
p.add_argument('destination', type=Path)
a = p.parse_args()
root = Path(__file__).resolve().parent
out = a.destination.expanduser().resolve()
out.mkdir(parents=True, exist_ok=True)
files = ['demo.html', 'SUMMARY.md', 'EXPERIMENTS.md', 'experiment_results.jsonl', 'research_notes.md',
         'ATTRIBUTION.md', 'LICENSE', 'data/SOURCE.md', 'protocol.json', 'selected_neural.json', 'results/clip-provenance.json',
         'results/research-summary.json', 'results/verification.json', 'results/headline.json', 'results/architecture-search.json',
         'results/research-example.json', 'results/replay-selection.json', 'results/description.json', 'personal/README.md', 'examples/intent-vocab.synthetic.json',
         'results/intent-synthetic.json', 'results/intent-benchmark.json', 'results/intent-dataset-provenance.json']
files += subprocess.check_output(['git', 'ls-files', 'hardware'], cwd=root, text=True).splitlines()
for name in files:
    source = root / name
    dest = out / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)
for source, alias in [('results/research-summary.json', 'metrics.json'),
                      ('results/research-example.json', 'example.json'),
                      ('hardware/renders/beanie-exterior.png', 'beanie.png'),
                      ('hardware/renders/cap-exterior.png', 'cap.png')]:
    shutil.copyfile(root / source, out / alias)
(out / 'README.md').write_text('''# Thinkflow offline demo

Open **demo.html** in a browser. It embeds the headwear renders and measured result tables; no server or network is needed. The HTML was structurally checked, but an interactive browser was unavailable for screenshot testing in this session.

Read SUMMARY.md for headline metrics and limitations, metrics.json for all cohort comparisons, and EXPERIMENTS.md for individual runs and failures. example.json is one recorded laboratory inference; results/description.json contains its optional local language-model draft and constrained description.

hardware/ is a Studio-openable build123d project with STEP/STL exports, renders, BOM and geometry checks. It is a fit prototype, not a tested wearable. No visible external electronics are intended; stock boards require a generous concealed rear pocket.

Public source: https://github.com/amywork777/thinkflow

Run `./thinkflow demo` from the source checkout for the synthetic BrainFlow calibration/stream demonstration. It abstains from human-concept predictions. Physical headset acquisition remains untested. Recordings and checkpoints are deliberately excluded from this package.

This is stimulus-locked visual-concept retrieval from averaged laboratory EEG, not mind reading. See ATTRIBUTION.md and LICENSE for dataset attribution and original code/CAD licensing. Artist garment meshes retain CC BY 4.0; credits are in hardware/assets/README.md. The personal/ documentation and intent results describe a separate experimental closed-vocabulary mode; this package contains only synthetic vocabulary, never personal history or derived personal categories.
''')
print(f'Exported {len(files)} public artifacts to {out}')
