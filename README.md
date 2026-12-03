# Thinkflow

Visual-concept retrieval from EEG, plus a concealed-lining beanie/cap hardware prototype. Public source: [amywork777/thinkflow](https://github.com/amywork777/thinkflow).

**This is not mind reading.** The measured task is retrieving concepts from stimulus-locked laboratory recordings of people viewing images. Consumer dry-electrode decoding, free thoughts, intent and emotions are not demonstrated.

![Ordinary beanie exterior concept](hardware/renders/beanie.png)

## Try it

```sh
git clone https://github.com/amywork777/thinkflow
cd thinkflow
./thinkflow demo
```

This one-command path creates a local environment and runs a **synthetic BrainFlow** calibration/stream test. It never labels synthetic output as human EEG and abstains from concept predictions. Nothing is uploaded. Python/uv and package-download access are needed on first setup.

For a physical board (hardware untested):

```sh
./thinkflow calibrate-stream --board cyton --port /dev/cu.YOUR_DONGLE
# Ganglion: --board ganglion, with its supported dongle/port.
```

The personal experiment presents four randomized word cues, trains on early blocks, validates and tests on later blocks, then streams 30 JSON windows. It is a separate small classifier, **not** the laboratory CLIP model. It abstains unless calibration beats 25% chance; exceeding that threshold is a development gate, not statistical validation. Continuous windows are exploratory and not cue-locked. Terminal timing and real hardware have not been validated. Sessions and weights stay in ignored local folders.

## What the research pipeline does

1. Memory-maps public THINGS-EEG2 derivative recordings for all ten participants.
2. Aligns EEG to frozen OpenAI CLIP ViT-B/32 image, text or combined embeddings using ridge or contrastive neural encoders.
3. Retrieves candidate concepts and emits provenance-tagged JSON. Similarities are not calibrated probabilities. Categories are metadata of retrieved concepts; unsupported attributes remain null.
4. Optionally verbalizes the JSON using a local Qwen language model. Unvalidated generated prose is kept separate from a constrained fallback; the LLM adds no neural evidence.

The encoder comparisons include an MLP, compact EEGNet-style and NICE-style temporal/spatial convolutions, and a temporal transformer. These are original compact implementations, **not exact ATM/NICE reproductions or pretrained EEG models**. Augmentation uses channel dropout and Gaussian noise. The eight subject-1 model/augmentation comparisons are preserved separately in `results/architecture-search.json`; the selected architecture is then evaluated across all participants. The study also includes source-subject ensembles, CLIP target centering/whitening, sparse-channel ablations, and a full-100-Hz temporal-resolution refinement using memory-bounded sufficient statistics.

## Results and evaluation

<!-- RESULTS_START -->
Completed **188 numerical experiments** across ten participants. The best observed mean test results are below; selecting the headline family after comparing test results is exploratory, not a new unbiased confirmation. Hyperparameters within each run were selected on validation.

| Evaluation | Model | Top 1 | Top 5 | Top 10 |
|---|---|---:|---:|---:|
| Within subject | NICE-style, augmented (lab17) | 8.24% | 28.40% | 43.04% |
| Across subjects | NICE-style, augmented (lab17) | 4.47% | 16.88% | 28.52% |
| Chance, 100 candidates | Random ranking | 1% | 5% | 10% |

These are **four-repeat laboratory photo averages**, with 100 held-out candidate concepts and 1,000 examples per participant. They are not single-trial wearable results. Full comparisons and participant-bootstrap intervals: [research-summary.json](results/research-summary.json). Every completed run and recorded failure: [EXPERIMENTS.md](EXPERIMENTS.md).

Top-1 descriptive participant-bootstrap 95% intervals: within 7.24%–9.21%; cross 3.78%–5.31%. These do not correct for exploratory model-family comparison.
<!-- RESULTS_END -->

The frozen [protocol](protocol.json) uses 1,254 training concepts, 100 validation concepts and 100 test concepts. Each test participant contributes 1,000 photo examples, each already averaged over four presentations. Train/test concepts are disjoint. Cross-subject fitting excludes the target person; another source person supplies validation. Additional EEG normalization is fit on training data only.

Important limits:

- This is **100-way concept retrieval**, using one representative CC0 photo per concept—not exact-stimulus image retrieval or the standard 200-image leaderboard task.
- The labeled mirror dev partition is re-split; its unlabeled final test partition is unused. The initial baseline previously explored dev concepts, so this is transparent internal evaluation, not an untouched external benchmark.
- Upstream preprocessing/whitening provenance has not been independently audited against raw recordings. Train-only transforms here do not certify the upstream pipeline.
- Four-repeat photo averages differ from the secondary 40-presentation concept averages. The latter uses experimental label grouping and is never a live-decoding claim.
- Cyton8/Ganglion4 ablations use subsets of laboratory electrodes. **They are not measured wearable accuracy.** Dry contacts, hair, movement and fewer channels are expected to hurt performance; the size of that gap is unknown here.
- The neural architecture/augmentation choice was explored on subject 1 validation concepts before applying it across folds. Cross-subject weights and checkpoint selection exclude the target, but the subject-1 neural fold is not fully untouched at the architecture-design level. Ridge comparisons do not share this architecture-selection caveat.
- Participant-bootstrap intervals describe this ten-person sample. Cross-subject training sets overlap, so those intervals are descriptive, not a population guarantee.

The original lexical baseline remains reproducible in `brain.py`: subject 1, 200 seen concepts, top-1/5/10 of 5.25% / 12.75% / 22%, versus 0.5% / 2.5% / 5% chance. Its task differs from the zero-shot study; do not compare the percentages directly.

## Reproduce the investigation

Python 3.11; dependencies are pinned in `requirements-research.lock`. Run heavy jobs **one at a time**; the scripts use CPU and one numerical thread. No global settings changes are required.

```sh
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements-research.lock
sh download.sh research
.venv/bin/python prepare_research.py
.venv/bin/python prepare_embeddings.py
.venv/bin/python run_suite.py
.venv/bin/python ensemble.py
.venv/bin/python refine_ridge.py
.venv/bin/python highres_ridge.py
.venv/bin/python summarize.py
.venv/bin/python archive_validation.py
.venv/bin/python finalize_report.py
.venv/bin/python replay_best.py
.venv/bin/python describe.py results/research-example.json --output results/description.json
.venv/bin/python make_report.py
```

The two verified archives total about 2.9 GB, with additional space for extracted EEG, cached CLIP/LLM weights and checkpoints. Images are representative CC0 concept targets. `research_runs/`, `data/`, `.cache/`, `.venv/` and `sessions/` are excluded from Git. Existing run IDs are protected against overwrite; `--resume` on `run_suite.py`, `ensemble.py`, `refine_ridge.py` or `highres_ridge.py` skips completed IDs after an interruption. Partial, unrecorded run directories require inspection before rerunning; they are never silently overwritten. Use a fresh checkout/data directory or new IDs for deliberate reruns. The numerical validation histories are publishable; raw EEG and model binaries remain local.

For one experiment: `python research.py --id MY_RUN --model nice --target joint --subject 1 --augment`. For recorded inference: `python infer_research.py --model research_runs/R-joint-within-01/model.pt --epoch YOUR_PREPROCESSED_17x100.npy`. A raw consumer capture cannot substitute for the preprocessed lab epoch.

Optional local language step:

```sh
.venv/bin/python describe.py results/research-example.json --output description.json
# After the model is cached, HF_HUB_OFFLINE=1 avoids network metadata checks.
```

The final replay uses the first eligible test trial and a validation-selected model; `results/replay-selection.json` records its evaluation-only ground truth. One correct example is not an accuracy estimate.

Default: Qwen2.5-0.5B-Instruct; `--model flan` selects FLAN-T5-small. The log preserves an omitted-candidate FLAN failure, an overconfident Qwen draft, and the revised cautious draft. The single-example check is not a factuality benchmark. Evaluation ground truth is excluded from the language-model input.

Tests: `.venv/bin/python -m unittest -v` after preparing local baseline artifacts (`python brain.py train`) and research dependencies. The final local run passed eight tests covering split separation, replay, encoder shapes/gradients, metric correctness and invalid-signal rejection. Three inference paths matched their saved held-out predictions; the synthetic demo completed and abstained on all three streamed windows. See `results/verification.json`.

## Hidden hardware, ordinary exterior

[Hardware project](hardware/README.md) · [priced BOM](hardware/BOM.md) · [checks](hardware/CHECKS.md) · [STEP](hardware/STEP) · [STL](hardware/STL) · [cap render](hardware/renders/cap.png)

The Studio-openable build123d project contains slim electrode pods, textile clips, electronics tray/lid and a battery cradle. All are concealed within removable lining; no visible wires, LEDs or exposed technology. Exterior garments are styling references, not printable hats. Five printable parts passed general PETG checks; eleven internal parts have no modeled collisions and fit inside the reference lining cavity.

The stock 61 mm-square OpenBCI board **cannot fit inside a conventional narrow cap strap**. This prototype uses a rear-panel pocket above the strap or a deep beanie fold, with a generous garment envelope. Comfortable everyday fit, real component clearance and electrode pressure still require physical testing. A truly slim cap likely needs a custom narrow PCB. No Studio settings or existing projects were changed.

## Sources and licenses

Original software and CAD: [MIT](LICENSE). EEG, concept metadata and derived artifacts retain [CC BY attribution](ATTRIBUTION.md). [data/SOURCE.md](data/SOURCE.md) preserves the mirror's license and processing description; archive SHA-256 checks are in `download.sh`. No public EEG samples or model binaries are included.

- [THINGS-EEG2 public derivative](https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts); original: Gifford, Dwivedi, Roig & Cichy (2022), [NeuroImage 264, 119754](https://doi.org/10.1016/j.neuroimage.2022.119754).
- THINGS metadata: Hebart et al. (2019), [PLoS ONE](https://doi.org/10.1371/journal.pone.0223792). THINGSplus CC0 photos: Stoinski, Perkuhn & Hebart (2024), [Behavior Research Methods](https://doi.org/10.3758/s13428-023-02110-8). Original THINGS image terms may differ; this run uses the mirror's documented CC0 subset.
- [OpenCLIP](https://github.com/mlfoundations/open_clip), [OpenAI CLIP](https://github.com/openai/CLIP), [NICE](https://github.com/eeyhsong/NICE-EEG), [ATM](https://github.com/dongyangli-del/EEG_Image_decode), [EEGNet reference](https://github.com/braindecode/braindecode). No upstream EEG model code was copied.
- [Qwen model](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) and [FLAN model](https://huggingface.co/google/flan-t5-small): Apache 2.0, cached locally.
- Inspiration: [Sabi's research description](https://mind.sabi.com/about), read before implementation. Its proprietary data, model scale and accuracy do not transfer to this project.

Capture only with consent. This is a non-medical research prototype and takes no actions based on decoded output. See [research notes](research_notes.md) for unresolved issues and next experiments.
