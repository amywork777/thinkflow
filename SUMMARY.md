# Thinkflow investigation

Public source: https://github.com/amywork777/thinkflow


## SSVEP intent picker

The headline mode is now explicit visual target selection with local CCA/FBCCA/TRCA, quality checks, a short calibration, abstention, dwell, and separate manual confirmation. Run `./thinkflow picker --board synthetic`; the default demo does not flicker and never emits actionable intent. Real flicker has a photosensitive-epilepsy warning and requires explicit opt-in. No mode is medically certified or foolproof.

Across ten predeclared Tsinghua participants and seven targets (14.3% chance), two-second FBCCA accuracy was 72.9% / 93.6% / 92.1% / 95.0% for 2 / 4 / 6 / 8 channels. Estimated ITR with one extra second was 28.4 / 47.7 / 46.0 / 49.0 bits/min. All 480 participant/configuration results and 48 aggregate configurations are retained in results/ssvep-*. Full protocol: ssvep/README.md. These are lab forced-choice results, not wearable, rest-rejection or end-to-end UI accuracy; ITR excludes variable dwell/confirmation. Eight participants had prior SSVEP experience.

All 24 unit tests pass; a fresh-profile headless synthetic UI check passed without enabling flicker. Real boards, physical electrode fit and photodiode timing remain untested. Cerelog requires a separate vendor BrainFlow fork; PiEEG requires Raspberry Pi SPI support. Public examples and screenshots are synthetic. No private vocabulary is included.

## Earlier visual-concept investigation

Completed **188 visual-concept experiments** across ten participants. The best observed mean test results are below; selecting the headline family after comparing test results is exploratory, not a new unbiased confirmation. Hyperparameters within each run were selected on validation.

| Evaluation | Model | Top 1 | Top 5 | Top 10 |
|---|---|---:|---:|---:|
| Within subject | NICE-style, augmented (lab17) | 8.24% | 28.40% | 43.04% |
| Across subjects | NICE-style, augmented (lab17) | 4.47% | 16.88% | 28.52% |
| Chance, 100 candidates | Random ranking | 1% | 5% | 10% |

These are **four-repeat laboratory photo averages**, with 100 held-out candidate concepts and 1,000 examples per participant. They are not single-trial wearable results. Full comparisons and participant-bootstrap intervals: [research-summary.json](results/research-summary.json). Every completed run and recorded failure: [EXPERIMENTS.md](EXPERIMENTS.md).

Top-1 descriptive participant-bootstrap 95% intervals: within 7.24%–9.21%; cross 3.78%–5.31%. These do not correct for exploratory model-family comparison.

The offline demo is `demo.html`. Studio-openable hardware, STEP/STL exports, concealed beanie/cap renders and the priced BOM are in `hardware/`. Five printable parts pass general PETG geometry checks; no physical fit, electrical or wearable-accuracy validation has been performed. Stock boards need a generous concealed rear pocket, not a narrow cap strap.

The synthetic one-command calibration/stream path was exercised; physical BrainFlow and LSL paths remain untested. A local Qwen verbalizer was exercised, with unvalidated prose separate from a constrained description. No model can establish free thoughts, intent or emotions from these results.

Evaluation limits: re-split public dev data, prior baseline exploration, unaudited upstream whitening, one training seed, representative rather than exact stimulus photos, and overlapping cross-subject training sets. Neural architecture selection used subject 1 validation data. Sparse-channel tests reuse lab EEG and do not measure consumer dry electrodes. Original code/CAD is MIT; artist garment meshes and visual dataset attribution remain CC BY. No EEG samples or model binaries were published.

## Personal intent extension

The public one-participant Inner Speech pilot scored **30% (12/40) test accuracy versus 25% chance**; 95% binomial interval 16.6–46.5%, one-sided p=0.285. This is **not convincing evidence above chance**. Twenty shuffled-training-label controls averaged 24.75%. Session counts were 79/80/40 train/validation/test after one training trial failed the fixed quality check. This uses 128 laboratory channels and four imagined direction words, not a personal AI-intent vocabulary or dry-electrode headset. [Full results](results/intent-benchmark.json).

The local-only extractor, prompted per-user calibration, abstaining JSON and draft-only client adapter are implemented. All 15 repository tests passed. Personal data and derived vocabulary stay outside Git under `~/.thinkflow/`; public examples are synthetic. Six attributed artist-mesh renders and Studio-openable assemblies are in `hardware/`. Physical fit and consumer capture remain untested.
