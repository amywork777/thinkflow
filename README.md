# Thinkflow

**An EEG intent picker: look, dwell, confirm.** Thinkflow uses SSVEP responses to visible targets to suggest a small set of intents. It is an explicit gaze-at-flicker selection interface, not mind reading. Personal vocabulary and calibration stay local.

![Synthetic SSVEP picker, flicker off](results/ssvep-ui/picker.png)

**Photosensitive epilepsy warning:** flashing stimuli can trigger seizures, migraine or discomfort. Do not use flicker with photosensitive epilepsy or a history of light-triggered seizures. Stop if uncomfortable. The 60 Hz frame-based option describes display scheduling, **not medical safety**. Flicker is off by default; the synthetic demo works without enabling it. [Safety source](https://www.epilepsy.com/what-is-epilepsy/seizure-triggers/photosensitivity).

```sh
./thinkflow picker --board synthetic
# Open http://127.0.0.1:8765. Start picker, then click a synthetic target; no flicker needed.
# Real hardware (untested), after wiring and driver checks:
./thinkflow picker --board cyton --serial-port /dev/cu.YOUR_DONGLE \
  --channels O1:1,O2:2,Oz:3,POz:4,PO7:5,PO8:6 --vocab ~/.thinkflow/personal_vocab.json
```

Check electrode contact → short prompted calibration with rest trials → threshold and 1.5-second dwell → separate click confirmation. Low confidence abstains. Rest/Escape stops; nothing auto-executes. CCA, FBCCA and a phase-tolerant TRCA variant are implemented. Board adapters cover Cyton/Ganglion, Cerelog's vendor BrainFlow fork, PiEEG's Raspberry Pi SPI build, IronBCI-32 and BrainFlow streaming. Only synthetic acquisition is tested; drivers are not interchangeable.

**Measured offline FBCCA, two-second windows (laboratory electrodes):**

**Wearable (dry headset): not measured.**

| Channels | Accuracy | Chance | Estimated ITR, +1 s overhead |
|---:|---:|---:|---:|
| 2 | 72.9% | 14.3% | 28.4 bits/min |
| 4 | 93.6% | 14.3% | 47.7 bits/min |
| 6 | 92.1% | 14.3% | 46.0 bits/min |
| 8 | 95.0% | 14.3% | 49.0 bits/min |

![Offline SSVEP accuracy and estimated ITR by channel count](results/ssvep-window-channels.png)

These are **seven-target laboratory results for ten participants**, with only 14 held-out trials per person; eight were experienced users. They exclude rest rejection, live display timing, dwell and human confirmation. ITR is a model-based estimate, not measured user throughput. Dry-electrode/headset accuracy remains unknown. All 0.5/1/2/3-second and 2/4/6/8-channel comparisons, including failures, are preserved. [Full results](ssvep/RESULTS.md) · [Setup, frequencies, calibration, privacy and board requirements](ssvep/README.md).

## Earlier visual-concept and imagined-intent research

Visual-concept retrieval from EEG, plus a concealed-lining beanie/cap hardware prototype. Public source: [amywork777/thinkflow](https://github.com/amywork777/thinkflow).

**This is not mind reading.** The measured task is retrieving concepts from stimulus-locked laboratory recordings of people viewing images. Consumer dry-electrode decoding, free thoughts, intent and emotions are not demonstrated.

![Ordinary cap exterior using a licensed artist mesh](hardware/renders/cap-exterior.png)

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

The legacy four-cue acquisition demo presents four randomized word cues, trains on early blocks, validates and tests on later blocks, then streams 30 JSON windows. It is a separate small classifier, **not** the laboratory CLIP model. It abstains unless calibration beats 25% chance; exceeding that threshold is a development gate, not statistical validation. Continuous windows are exploratory and not cue-locked. Terminal timing and real hardware have not been validated. Sessions and weights stay in ignored local folders.

## How it works

The cap or beanie is ordinary fabric outside. Inside a removable lining are dry-electrode pods, flexible leads, reference/bias contacts and a rear electronics pocket. The eight posterior channels are Pz, P3/P4, POz, PO7/PO8 and O1/O2. The renders use a nominal standard montage; placement and contact pressure must be fitted to each wearer.

| Inside the cap | Inside the beanie |
|---|---|
| ![Cap cutaway with labeled pods, wiring, board and battery](hardware/renders/cap-cutaway.png) | ![Beanie cutaway with labeled internal hardware](hardware/renders/beanie-cutaway.png) |

The stock board is shown at its full approximately 61 mm square size. It needs a rear lining pocket **above the cap strap** or behind the beanie fold; it does not fit inside a conventional narrow strap. The shell hides the intended hardware layout, but the renders do not prove scalp clearance or comfortable fit. [Exterior and exploded views, Studio files and assembly notes](hardware/README.md).

```mermaid
flowchart LR
    A[Dry scalp electrodes] --> B[OpenBCI amplifier and ADC]
    B --> C[BrainFlow or LSL capture and timing]
    C --> D[Signal quality and preprocessing]
    D --> E[EEG encoder or personal classifier]
    E --> F[Ranked concepts or closed-set intents]
    F --> G[Structured JSON with provenance and abstention]
    G --> H[Optional LLM description or confirmed client suggestion]
```

For the **laboratory visual benchmark**, preprocessed, stimulus-locked THINGS-EEG2 recordings are aligned to frozen CLIP ViT-B/32 image/text embeddings. A compact EEG encoder retrieves candidate concepts; JSON reports cosine similarities and metadata-derived categories. The local Qwen step verbalizes those candidates and adds no EEG evidence. Similarities are not calibrated probabilities, and category metadata is not an independently decoded attribute.

For **consumer recordings**, acquisition, timing and signal quality come first. Raw headset samples cannot be substituted for the lab's preprocessed four-repeat averages. The personal mode below trains a separate classifier on that user's own prompted EEG, with training-only normalization and held-out blocks. It does not apply the laboratory accuracy numbers to a beanie.

The encoder investigation includes MLP, compact EEGNet-style and NICE-style convolutions, a temporal transformer, augmentation, source-subject ensembles, CLIP target whitening, sparse-channel ablations and full-resolution ridge. These are compact original implementations, not exact ATM/NICE reproductions. All comparisons remain in [EXPERIMENTS.md](EXPERIMENTS.md).

## Experimental personal intent mode

Like lipflow's personal training loop, this mode starts with a small vocabulary of useful requests, collects prompted recordings, fits a per-user model and checks held-out performance. **Imagined speech/intent EEG decoding is much harder than visual-concept retrieval.** This is a closed-set experiment, not demonstrated thought-to-text.

```sh
./thinkflow intents-extract                 # read-only local history → ~/.thinkflow/
./thinkflow intent-demo                     # synthetic plumbing test; always abstains
./thinkflow intent-calibrate --board cyton --port /dev/cu.YOUR_DONGLE
./thinkflow intent-stream --board cyton --port /dev/cu.YOUR_DONGLE --model ~/.thinkflow/sessions/YOUR_SESSION
```

Local sources can suggest broad categories such as fixing a bug, explaining, summarizing or shortening text. The extractor keeps only category counts and synthetic-worded prompts under `~/.thinkflow/`; it never uploads history or writes personal output into Git. The public repository contains **only extraction/calibration code and synthetic examples**, never a user's derived vocabulary or private source text. Dedicated credential, financial and health stores are excluded; sensitive records in mixed histories are filtered heuristically before matching. Inaccessible sources are skipped without changing permissions.

Calibration removes the class-specific prompt before the recorded imagination interval, then trains a small bandpower classifier with chronological training/validation/test blocks and a rest class. Intent JSON can become a **confirmed suggestion** for an LLM client. It always carries a confirmation requirement; a decoded yes/no is not action authorization. Physical headset operation and spontaneous intent decoding remain unvalidated. [Protocol, privacy details, JSON adapter and public imagined-speech benchmark](personal/README.md).

The public one-participant Inner Speech pilot scored **30% (12/40) test accuracy versus 25% chance**; 95% binomial interval 16.6–46.5%, one-sided p=0.285. This is **not convincing evidence above chance**. Twenty shuffled-training-label controls averaged 24.75%. Session counts were 79/80/40 train/validation/test after one training trial failed the fixed quality check. This uses 128 laboratory channels and four imagined direction words, not a personal AI-intent vocabulary or dry-electrode headset. [Full results](results/intent-benchmark.json).

## Results and evaluation

<!-- RESULTS_START -->
Completed **188 numerical experiments** across ten participants. The best observed mean test results are below; selecting the headline family after comparing test results is exploratory, not a new unbiased confirmation. Hyperparameters within each run were selected on validation.

| Evaluation | Model | Top 1 | Top 5 | Top 10 |
|---|---|---:|---:|---:|
| Within subject (laboratory electrodes) | NICE-style, augmented (lab17) | 8.24% | 28.40% | 43.04% |
| Across subjects (laboratory electrodes) | NICE-style, augmented (lab17) | 4.47% | 16.88% | 28.52% |
| Chance, 100 candidates | Random ranking | 1% | 5% | 10% |

**Wearable (dry headset): not measured.** Cyton8/Ganglion4 ablations are **lab-electrode subsets, not wearable accuracy**; their board-style names do not indicate measurements from those boards or a dry headset.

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

[Hardware project](hardware/README.md) · [priced BOM](hardware/BOM.md) · [checks](hardware/CHECKS.md) · [STEP](hardware/STEP) · [STL](hardware/STL) · [cap render](hardware/renders/cap-exterior.png)

The Studio-openable project contains the printable build123d pods plus composed GLB garment assemblies and reproducible render scripts. Exterior, cutaway and exploded views are provided for both hats. The original five printable parts passed general PETG geometry checks; the old analytic-envelope containment result does not validate the new artist meshes or physical head fit. Studio settings and existing projects remain unchanged.

**Garment credits:** [Baseball Cap by jomalon](https://sketchfab.com/3d-models/baseball-cap-75d11d363e1c4884a714a776049ea4a0) and [Knit Hat – Cap Grey – Beanie by Marc Sawyer](https://sketchfab.com/3d-models/knit-hat-cap-grey-beanie-4493602bc41e482a975482c1830f77fb), both **CC BY 4.0**. Public files were obtained from the Objaverse mirror; original embedded attribution and hashes are preserved. We removed the beanie's unrelated avatar, uniformly scaled/recolored the garments, and made cutaway/exploded copies. [Full asset licenses and modifications](hardware/assets/README.md). These assets retain CC BY; they are not relicensed as MIT.

## Sources and licenses

Original software and CAD: [MIT](LICENSE). EEG, concept metadata and derived artifacts retain [CC BY attribution](ATTRIBUTION.md). [data/SOURCE.md](data/SOURCE.md) preserves the mirror's license and processing description; archive SHA-256 checks are in `download.sh`. No public EEG samples or model binaries are included.

- [THINGS-EEG2 public derivative](https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts); original: Gifford, Dwivedi, Roig & Cichy (2022), [NeuroImage 264, 119754](https://doi.org/10.1016/j.neuroimage.2022.119754).
- THINGS metadata: Hebart et al. (2019), [PLoS ONE](https://doi.org/10.1371/journal.pone.0223792). THINGSplus CC0 photos: Stoinski, Perkuhn & Hebart (2024), [Behavior Research Methods](https://doi.org/10.3758/s13428-023-02110-8). Original THINGS image terms may differ; this run uses the mirror's documented CC0 subset.
- [OpenCLIP](https://github.com/mlfoundations/open_clip), [OpenAI CLIP](https://github.com/openai/CLIP), [NICE](https://github.com/eeyhsong/NICE-EEG), [ATM](https://github.com/dongyangli-del/EEG_Image_decode), [EEGNet reference](https://github.com/braindecode/braindecode). No upstream EEG model code was copied.
- [Qwen model](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) and [FLAN model](https://huggingface.co/google/flan-t5-small): Apache 2.0, cached locally.
- Inspiration: [Sabi's research description](https://mind.sabi.com/about), read before implementation. Its proprietary data, model scale and accuracy do not transfer to this project.

Capture only with consent. This is a non-medical research prototype and takes no actions based on decoded output. See [research notes](research_notes.md) for unresolved issues and next experiments.
