# SSVEP intent picker

Thinkflow's headline interaction is an **explicit visual selection task**: look at a flickering target, let the decoder suggest it, then confirm manually. It does not decode unprompted thoughts. It is a research prototype, not a foolproof or medically certified interface.

**Photosensitive epilepsy warning:** flashing stimuli can trigger seizures, migraine or discomfort. Do not use flicker with photosensitive epilepsy or a history of light-triggered seizures. Stop immediately if uncomfortable. The selected frequencies lie in a potentially provocative range. “60 Hz frame-based” describes monitor scheduling, **not seizure safety**. [Epilepsy Foundation guidance](https://www.epilepsy.com/what-is-epilepsy/seizure-triggers/photosensitivity). Flicker starts only after an explicit warning acknowledgment and start/calibration action. Rest, Escape, blur and hiding the tab stop it. A 45-second continuous-use limit forces a break. Synthetic demos can run without flicker.

## One command

```sh
./thinkflow picker --board synthetic
# Open http://127.0.0.1:8765. Leave flicker off, Start picker, then click a demo target.
```

This boots dependencies into the project venv, starts BrainFlow's synthetic board, and injects clearly labeled sine-wave signals when a demo target is clicked. Even after confirmation, synthetic JSON has `abstained: true` and no intent. The committed vocabulary is hand-authored synthetic text. No personal vocabulary is loaded in this default mode.

For a real board, explicitly map physical electrodes to **one-based EEG ordinals**, not BrainFlow matrix row numbers:

```sh
./thinkflow picker --board cyton --serial-port /dev/cu.YOUR_DONGLE \
  --channels O1:1,O2:2,Oz:3,POz:4,PO7:5,PO8:6 \
  --vocab ~/.thinkflow/personal_vocab.json
# --board ganglion supports its four EEG channels, with the appropriate dongle.
# --board ironbci selects IronBCI-32, not the other IronBCI models.
```

Two to eight selected channels work in the software. Default mapping is only `O1:1,O2:2`; verify your wiring, reference/bias and manufacturer instructions. Four-channel benchmark montage: O1/O2/Oz/POz; six adds PO7/PO8; eight adds P3/P4. The earlier beanie visualization has O1/O2/POz/PO7/PO8 but **does not have an Oz pod**: relocate a pod and measure Oz if using the four/six/eight-channel benchmark montage. Do not silently label Pz as Oz. No fit, contact or wearable accuracy is established by the render.

1. **Check electrodes.** Each channel gets plain-language advice for flat signal, large movement/contact artifacts or mains interference. Missing/stale samples pause selection. All selected channels must pass; channels are not silently dropped after calibration. These are broad heuristics, not impedance measurement or proof of neural signal.
2. **Calibrate.** Six balanced randomized blocks, each containing every target and a rest trial; approximately three minutes at the default two-second window. Look at the cued target; for rest, look away. All active targets flicker together. Blocks 1–2 fit TRCA, 3–4 select score/margin thresholds and 5–6 check the gate. A failed gate keeps real selection disabled. This small same-session gate is not independent clinical or asynchronous validation.
3. **Select.** Score and runner-up margin must exceed calibration thresholds for 1.5 seconds of continuous dwell. Overlapping windows are not independent confirmations. Low scores abstain; a failed signal/timing check stops selection. Rest is a **steady stop control and abstention state**, not an eighth flickering target whose thought is decoded. Unknown or unfocused gaze can still yield false candidates.
4. **Confirm or cancel.** Flicker stops before a separate click confirmation. Candidates expire after 15 seconds. Decoded yes/no never authorizes another action. Confirming writes local JSON only; nothing calls Claude, sends a message, or executes a command.

Real calibration, weights, metrics and vocabulary are owner-only files in `~/.thinkflow/ssvep/`, refused inside any Git working tree. The last confirmed real suggestion is `~/.thinkflow/ssvep/last_intent.json`; a downstream client must still present its own appropriate action confirmation. `personal.client.proposed_message()` can create a draft LLM message. No server request logs contain personal labels. Server binds only to `127.0.0.1`, checks Host/Origin and a per-process CSRF token, and loads no third-party scripts. Keep the local machine trusted; this is not encrypted storage. Restarting requires fresh calibration, avoiding silent reuse after electrodes or display conditions change.

## Stimulus and decoders

Seven fixed frequencies: **8.2, 9.2, 10.2, 11.2, 12.2, 13.2, 14.2 Hz**. A shorter vocabulary uses a prefix. References contain the first two harmonics; none of these target fundamentals or second harmonics collide exactly. The third harmonic is deliberately not used. Seven choices are planning, building, finding information, reviewing, continue, yes and no in the synthetic example; rest remains steady.

The default uses a time-based sinusoidal grayscale modulation of a small patch inside each button; labels remain steady. The optional 60 Hz mode samples the sinusoid at frame index / 60, giving a repeating 300-frame sequence for these frequencies. This is **not** a claim that all frequencies have integer on/off periods. It requires observed 59–61 Hz timing; other refresh rates are rejected for this mode. Timing jitter, long frames, tab hiding or blur stop the stimulus. `requestAnimationFrame` telemetry cannot prove photon timing: browser/OS/display latency and dropped/composited frames require photodiode validation. Brightness, gamma, patch size and reduced contrast differ from the public dataset and require user calibration. No refresh mode is medically safe by virtue of its rate.

- CCA: rank-aware SVD canonical correlation with sine/cosine references.
- FBCCA (default): 6/14/22 Hz lower-band edges, 40 Hz upper edge, fourth-order Butterworth filters and weights `i^-1.25 + .25`, normalized weighted squared CCA. A compact implementation, not a claim to exactly reproduce the paper's optimal filter bank.
- TRCA: regularized generalized eigenproblem from repeated target trials, class templates, then bounded circular lag matching of the projected waveform (±one target period). This phase-tolerant extension reduces sensitivity to unknown display/EEG phase; it is **not exact published ensemble TRCA**. It is used consistently in calibration and the benchmark. Accurate display-trigger timing remains unresolved.

Scores are similarities, not probabilities. The quality/score/rest/dwell gates reduce mistakes but cannot guarantee zero false selections. No public benchmark here measures the complete asynchronous UI or false-activation rate during ordinary use.

## Hardware adapters and limitations

| Adapter | Requirement | Status |
|---|---|---|
| Synthetic | Standard BrainFlow | Acquired locally; injected signal and JSON path tested |
| Cyton / Ganglion | Standard BrainFlow; serial port/dongle | Implemented; physical hardware untested |
| Cerelog ESP-EEG | Vendor `CERELOG_X8_BOARD` fork | Implemented; unavailable in standard installed BrainFlow; physical hardware untested |
| PiEEG | `PIEEG_BOARD`, Raspberry Pi SPI/periphery build | Implemented; intentionally refuses native SPI on macOS; hardware untested |
| IronBCI-32 | Standard `IRONBCI_32_BOARD`, serial port | Implemented; other IronBCI models are not silently mapped to this one |
| BrainFlow streaming | Compatible sender, master-board ID and network parameters | Implemented; real network sender untested |

Cerelog's [vendor guide](https://www.cerelog.com/eeg_researchers_guide.html) requires its [fork](https://github.com/shakimiansky/Shared_brainflow-cerelog). **ID 65 is Cerelog in that fork but IronBCI-32 in standard BrainFlow.** We resolve names and fail on missing enums rather than substitute IDs. Use a separate venv built per the vendor instructions, then `THINKFLOW_PYTHON=/path/to/vendor-venv/bin/python ./thinkflow picker --board cerelog --serial-port ...`. No automatic driver or firmware installation. The vendor reports voltage units in volts, so this adapter explicitly converts to µV; timestamps are already Unix seconds. Verify firmware/build scaling before use. Follow the vendor's battery/isolation requirements; it is an evaluation board.

[PiEEG setup](https://brainflow.readthedocs.io/en/stable/SupportedBoards.html#pieeg) requires a Raspberry Pi build with `--build-periphery`. Run the local server on that Pi (or use an SSH localhost tunnel) or send EEG through BrainFlow's streaming board. Example receiver: `--board stream --master-board 56 --ip-address 225.1.1.1 --ip-port 6677`. Streaming units default to µV; `--unit-scale` must match the sender. A Cerelog stream needs its matching vendor descriptors, not standard master ID 65. [Official BrainFlow board documentation](https://brainflow.readthedocs.io/en/stable/SupportedBoards.html).

## Public benchmark and reproducibility

[Results and all configurations](RESULTS.md) · [aggregate JSON](../results/ssvep-benchmark.json) · [480 participant/configuration runs](../results/ssvep-runs.jsonl).

The fixed pilot uses Tsinghua subjects **1–10**, seven selected targets from the original 40, and two held-out blocks (14 trials per person). Eight of these ten are experienced users. Four earlier blocks train TRCA; CCA/FBCCA do not train. Windows start 140 ms after stimulus onset. No test-based threshold tuning; this is forced-choice offline decoding without rest trials, abstention, live dwell or explicit confirmation. Configuration comparisons are exploratory. The benchmark's four training blocks differ from the shorter live calibration's two training blocks.

Original source: [Wang, Chen, Gao & Gao, 2017](https://doi.org/10.1109/TNSRE.2016.2627556), [Tsinghua download](https://bci.med.tsinghua.edu.cn/). The paper offers the data freely to the BCI community; the original Readme does **not** state an explicit redistribution license. The separate [NEMAR derivative nm000126](https://www.nemar.org/dataset/nm000126) is explicitly CC BY 4.0. This pilot uses the original research download, records hashes, and **does not redistribute or relicense EEG files**. Original Thinkflow code remains MIT. See [provenance](../results/ssvep-provenance.json).

```sh
UV_CACHE_DIR=.cache/uv uv pip install --python .venv/bin/python -r requirements-ssvep.txt
.venv/bin/python -m ssvep.benchmark download
.venv/bin/python -m ssvep.benchmark run
.venv/bin/python -m unittest -v test_ssvep
# Optional fresh-profile headless UI test, synthetic server only; no flicker:
# uv pip install --python .venv/bin/python playwright
.venv/bin/python ssvep/check_ui.py --chrome /path/to/chrome
```

Run heavy jobs one at a time. Raw EEG and archives stay in ignored `data/ssvep/`. ITR is a mathematical offline estimate under equiprobable choices and symmetric independent errors, averaged per participant; window-only ITR is optimistic. The extra-one-second estimate also excludes variable dwell and manual confirmation. Neither is observed end-to-end user throughput. Dry electrodes, hair, motion, low channel count and different displays can substantially reduce performance.
