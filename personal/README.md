# Experimental personal intent calibration

This borrows lipflow's useful structure—personal vocabulary, prompted recordings, per-user fitting and held-out checks—without assuming EEG can match lip-reading performance. Imagined speech/intent decoding is much harder than stimulus-locked visual retrieval. A small closed vocabulary is a realistic **experimental scope**, not a demonstrated reliable interface.

## Local vocabulary, no private publication

```sh
./thinkflow intents-extract
```

The extractor reads allowlisted local sources: Claude/Codex user turns, supported Wispr/lipflow transcription records, search-engine queries in local browser history, shell executable verbs, note/calendar titles, locally available sent mail and sent iMessages. It never executes shell history or follows instructions found in records. It has no network client and performs no uploads. It skips dedicated credential stores and filters sensitive financial, health and credential-related records before intent matching. This is a conservative heuristic filter, not a semantic classifier of every sensitive topic; do not point it at additional sensitive stores.

Only fixed category counts and fixed **synthetic-worded** prompts survive processing. No raw text, names, contacts, URLs, filenames, embeddings or reversible snippets are saved. Source counts are normalized before selecting five task categories, so one large history does not dominate. Yes/no and rest are added as controls. Category frequencies are proxies for activity, not knowledge of private thoughts. Reads are bounded; file histories use a modification-time cutoff, while databases use recent-row limits rather than a guaranteed common date range.

Personal outputs go to `~/.thinkflow/personal_vocab.json` and `~/.thinkflow/category_summary.json`, with owner-only file permissions and a local `*` gitignore. Writes inside any Git working tree are refused. Unavailable or unsupported sources are skipped without changing OS permissions. **Never copy personal outputs into this public repository.** The committed `examples/intent-vocab.synthetic.json` is hand-authored synthetic data only.

Review/edit the local vocabulary before calibration. Use 3–8 unique intents, including `rest`. Changing the vocabulary after training invalidates that model and requires recalibration.

## Capture and fit

```sh
./thinkflow intent-calibrate --board cyton --port /dev/cu.YOUR_DONGLE
# Or --board ganglion; use the corresponding supported dongle/port.
```

The default is 20 randomized balanced blocks (about 17 minutes for eight classes): read a prompt for two seconds, remove it for one second, then imagine it for three seconds with a common fixation cue. Only the final 2.5 seconds of the imagination interval enter the classifier. The rest class asks for no rehearsed command. BrainFlow markers and monotonic timing are retained locally; terminal display latency has not been measured.

The classifier uses 4–30 Hz filtering, log theta/alpha/beta power, a training-only scaler and regularized logistic regression. Complete chronological blocks split 60/20/20 into training/validation/test. Validation chooses regularization and the score threshold. A separate test-versus-chance gate can enable candidate suggestions; it does not certify spontaneous intent decoding. All data, labels, metrics, weights and vocabulary stay under `~/.thinkflow/sessions/`.

Eye motion, subtle speech-muscle activity, visual cue memory, fatigue and session drift can dominate EEG. Cue removal reduces one confound but does not eliminate it. Physical-headset capture is implemented and **untested**; do not interpret the synthetic test or public lab benchmark as personal accuracy. The posterior visual montage is not established as the best montage for imagined speech.

## Stream and hand off a suggestion

```sh
./thinkflow intent-stream --board cyton --port /dev/cu.YOUR_DONGLE \
  --model ~/.thinkflow/sessions/YOUR_SESSION
```

Use the same device, channels, reference and montage as calibration. Continuous windows differ from prompted test trials, so treat streaming as exploratory. JSON includes `intent_id`, a short instruction, abstention, an uncalibrated score and `requires_human_confirmation: true`. Low-quality signals, a failed calibration gate, low scores and rest all abstain. Synthetic input always abstains.

`personal.client.proposed_message()` converts an eligible JSON candidate into a draft `messages` array usable by a Claude/OpenAI-style client. It makes **no network call and executes nothing**. A client must show and obtain confirmation for the suggestion; a decoded “yes” is never authorization for another action. Unknown intentions are outside the vocabulary and are not guaranteed to be rejected.

## Reproduce the software test

```sh
./thinkflow intent-demo --report results/intent-synthetic.json
.venv/bin/python -m unittest -v test_personal
```

The synthetic generator places conspicuous class-dependent sine waves on channels. Its accuracy measures software plumbing only. The report includes chronological test metrics, a shuffled-label control and an always-abstaining JSON example. No personal history or human EEG enters this test.

## Public imagined-speech benchmark

[Inner Speech / OpenNeuro ds003626](https://openneuro.org/datasets/ds003626), by Nieto, Peterson, Rufiner, Kamienkowski and Spies, is released under **CC0**; [original license metadata](https://github.com/OpenNeuroDatasets/ds003626/blob/master/dataset_description.json), [paper](https://doi.org/10.1038/s41597-022-01147-2). The optional downloader uses a public mirror pinned by commit and verifies file sizes and SHA-256. EEG stays in ignored `data/public_inner/`; only provenance and aggregate metrics are public.

```sh
uv pip install --python .venv/bin/python -r requirements-intent-benchmark.txt
.venv/bin/python -m personal.benchmark download
.venv/bin/python -m personal.benchmark run
```

The predeclared pilot uses subject 01, inner-speech condition only, four direction words (25% chance), all 128 EEG channels and 1–3.5 seconds of each trial. Train session 1, validate session 2, test session 3; one example per trial and no overlapping windows. It uses the same feature/classifier family as personal mode. It is a one-person laboratory pilot, not a cohort benchmark, dry-electrode validation, or evidence that an AI-intent vocabulary transfers. Released upstream preprocessing is not independently reproduced; any per-session artifact transform may use unlabeled held-out-session data. “Session” here means dataset recording sessions, not a claim of separate-day testing.

### Measured pilot result

The public one-participant Inner Speech pilot scored **30% (12/40) test accuracy versus 25% chance**; 95% binomial interval 16.6–46.5%, one-sided p=0.285. This is **not convincing evidence above chance**. Twenty shuffled-training-label controls averaged 24.75%. Session counts were 79/80/40 train/validation/test after one training trial failed the fixed quality check. This uses 128 laboratory channels and four imagined direction words, not a personal AI-intent vocabulary or dry-electrode headset. [Full results](../results/intent-benchmark.json).

The synthetic software test separately scored 100% on artificial class-dependent sine waves (12.5% chance); its shuffled-label control scored 25% on only 24 test examples. Synthetic models always abstain. Neither number estimates human performance.
