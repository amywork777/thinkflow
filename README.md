# Thinkflow — local research prototype

EEG → contrastively trained linear encoder → fixed text embeddings → ranked concepts and provenance-tagged JSON. MIT software. Public source: https://github.com/amywork777/thinkflow. EEG samples and model binaries remain local. This is **not mind reading**, a reproduction of Sabi's model, or a consumer-ready decoder.

## Run

Python 3.9+ for the baseline; Python 3.11 for the research suite. NumPy required. From this directory:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
sh download.sh
.venv/bin/python brain.py train
.venv/bin/python brain.py infer --epoch results/example_epoch.npy
.venv/bin/python -m unittest -v
```

Run jobs sequentially. Training uses CPU, one numerical thread and explicit einsum products (avoids anomalous macOS BLAS floating-point warnings). No GPU, network inference, credentials or settings changes. The archive is 1.19 GB; selected EEG is memory-mapped. Results include weights, split indices, metrics, an epoch and JSON. `demo.html` is an offline replay of that result; it does not run inference in the browser.

## What was evaluated

Subject 1 of the public derivative's **dev** partition, repurposed as a local experiment: 200 seen concepts, 1,200 training / 400 validation / 400 held-out examples, stratified seed 42. Each example averages four repeated presentations. Two examples per concept are held out, two validate; normalization uses training only. Validation selects an epoch among 120; test is evaluated afterward. The upstream test partition is unused. This is neither zero-shot nor cross-subject evaluation. The derivative does not expose session/photo identifiers in its dev label file; independence follows its documented per-photo construction and has not been audited against raw recordings. Upstream whitening may use broader recording statistics; this is not a raw-data leakage audit.

The encoder averages 30-ms bins from 0–600 ms after baseline subtraction and learns a 340×256 projection with normalized temperature-scaled concept contrastive cross-entropy. Text targets are deterministic signed hashed word embeddings of names, categories and definitions. **They are lexical embeddings, not CLIP or a pretrained semantic language model.** This lightweight baseline is useful for testing the pipeline, but pretrained CLIP alignment remains future work. Unknown concepts cannot be named outside the candidate list.

See `results/metrics.json` for measured top-1/5/10 retrieval and uniform chance. One seed and one participant are insufficient for population claims. A shuffled test-label control is included. No single-trial, session-generalization or consumer-headset accuracy is established.

Category attributes are looked up from the highest-ranked concept, explicitly marked as metadata; color, emotion and intent remain null. Similarity scores are not calibrated confidence. `llm_prompt.txt` can accompany JSON in a local LLM; no LLM was called or validated here.

## Live input (hardware untested)

Install `brainflow` for OpenBCI/Muse board capture, or `pylsl` for an EEG LSL stream. Examples:

```sh
python live.py --source brainflow --board-id -1 --seconds 10 --output synthetic-board.npz
python live.py --source lsl --seconds 10 --output capture.npz
```

Board -1 is BrainFlow's synthetic board, not human EEG. Select the actual board ID and `--serial-port` for hardware per BrainFlow documentation. Capture stores samples, timestamps and metadata locally and releases the device on exit. LSL requires exactly one EEG stream. This is an acquisition path, **not validated live concept decoding**: sparse Muse/OpenBCI montages cannot be substituted for 17 posterior laboratory channels. Marker-synchronized epochs, montage/reference alignment, the original whitening transform and participant-specific calibration/retraining are required. Raw captures are deliberately not passed to the pretrained decoder.

## Sources and licensing

Read first: [Sabi research](https://mind.sabi.com/about), including its dynamically loaded `/brain-llm/article.js`. Sabi describes discrete EEG codes, query registers for concepts/attributes and an LLM adapter trained on proprietary data. Its reported scale and accuracy do not transfer to this prototype. This project implements a much narrower retrieval baseline, without Sabi code or weights.

Data: [THINGS-EEG2 derivative](https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts), whose explicit CC BY 4.0 license and processing description are preserved in `data/SOURCE.md`. Archive SHA-256 is checked by download.sh. No images are needed or extracted. The mirror attributes EEG to Gifford, Dwivedi, Roig & Cichy (2022), *A large and rich EEG dataset for modeling human visual object recognition*, NeuroImage 264, 119754, https://doi.org/10.1016/j.neuroimage.2022.119754; concept metadata to Hebart et al. (2019), THINGS, https://doi.org/10.1371/journal.pone.0223792. Derived data/model artifacts retain this attribution; MIT applies only to original software. Original THINGS images can have separate terms; the mirror's CC0 photo claim is not needed for this run. The mirror's license declaration was checked, not independently legally audited.

Treat participant EEG as sensitive. Capture only with consent. This prototype provides no medical or psychological assessment and performs no actions based on decoded output.

## Expanded investigation

`EXPERIMENTS.md` records all runs. `protocol.json` freezes 1,254 train, 100 validation and 100 test concepts. The labeled mirror dev partition is re-split; the upstream test partition is unlabeled and unused. Chance for the new 100-candidate evaluation is 1% / 5% / 10%. Do not compare directly with the initial 200-candidate seen-concept baseline. Prior exploratory use means this is internal evaluation rather than an untouched external benchmark.

Install `requirements-research.lock` in an isolated Python 3.11 environment. Download data-001.tar from the same mirror (SHA-256 in EXPERIMENTS.md), extract it under data/, and extract images/ from data-000.tar. Run `prepare_research.py`, then `prepare_embeddings.py`, then `research.py --id UNIQUE_RUN --model ridge --subject 1 --target joint`. All heavy jobs must run sequentially. Cached model weights and EEG stay ignored by Git. CLIP is OpenAI ViT-B/32 via OpenCLIP, frozen image/text targets; representative CC0 photos differ from the exact stimuli.

Neural models are compact original implementations inspired by temporal/spatial NICE and EEGNet designs, plus a temporal transformer. They are not exact reproductions or pretrained ATM/NICE weights. References: https://github.com/eeyhsong/NICE-EEG (MIT), https://github.com/dongyangli-del/EEG_Image_decode, https://github.com/braindecode/braindecode. No upstream model code is copied. CLIP: https://github.com/mlfoundations/open_clip; OpenAI CLIP weights use their upstream terms. CC0 photo attribution: Stoinski, Perkuhn & Hebart, THINGSplus, https://doi.org/10.3758/s13428-023-02110-8 (see data/SOURCE.md).

Optional local language step: `python describe.py results/example.json`. Uses Qwen/Qwen2.5-0.5B-Instruct (Apache 2.0) locally; `--model flan` selects the tested FLAN alternative. It excludes evaluation ground truth and retains the unvalidated LLM draft separately from a constrained description. Generated prose adds no neural evidence.

## One-command personal prototype

`./thinkflow demo` bootstraps local dependencies, runs a short BrainFlow synthetic-board calibration/stream smoke test, and labels it synthetic throughout. `./thinkflow calibrate-stream --board-id 0 --serial-port /dev/cu.YOUR_DONGLE` collects randomized displayed-word cues, trains a small personal classifier, checks later held-out blocks, then streams JSON for 30 windows. Ganglion uses board ID 1 and its supported dongle. This separate 4-class cue experiment is **not** the CLIP lab model, has not been validated on physical hardware, and is not free-thought decoding. Terminal/software timing is approximate. It abstains if calibration does not exceed 25% chance and always abstains for synthetic data. Continuous-window predictions remain exploratory even if calibration passes. Data stays in ignored `sessions/`.

The hidden-lining beanie/cap fit prototype is in [hardware/](hardware/README.md). Stock boards are too wide for a conventional narrow cap strap; the proposed rear-lining pocket needs physical fit testing. Consumer dry-electrode performance is expected to be worse than repeat-averaged lab EEG; no wearable accuracy is claimed.
