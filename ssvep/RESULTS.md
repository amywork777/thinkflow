# SSVEP held-out laboratory results

Ten predeclared participants (S1–S10), seven targets, 14 held-out trials each; chance **14.29%**. No idle-state, threshold, dwell, manual confirmation or wearable evaluation is included. Four training blocks for TRCA. Includes eight experienced users. Every configuration is retained; the best observed result is exploratory.

![Offline FBCCA window/channel comparison](../results/ssvep-window-channels.png)

Each cell is **accuracy % / ITR bits/min**, with one additional second per selection. ITR averages per-participant estimates and excludes variable dwell and confirmation. Window-only ITR and all per-person predictions are in the JSON artifacts.

| Window | Channels | CCA | FBCCA | Phase-tolerant TRCA |
|---:|---:|---:|---:|---:|
| 0.5 s | 2 | 35.0 / 12.0 | 37.1 / 14.0 | 28.6 / 6.5 |
| 0.5 s | 4 | 45.0 / 18.7 | 53.6 / 28.9 | 61.4 / 39.6 |
| 0.5 s | 6 | 45.0 / 20.8 | 51.4 / 26.1 | 67.9 / 49.9 |
| 0.5 s | 8 | 40.7 / 17.2 | 40.0 / 15.7 | 67.1 / 52.1 |
| 1 s | 2 | 58.6 / 28.3 | 61.4 / 33.2 | 50.0 / 22.1 |
| 1 s | 4 | 78.6 / 49.0 | 82.1 / 52.8 | 93.6 / 72.0 |
| 1 s | 6 | 82.1 / 54.5 | 86.4 / 60.2 | 95.7 / 75.3 |
| 1 s | 8 | 75.7 / 46.9 | 82.1 / 53.5 | 95.7 / 75.1 |
| 2 s | 2 | 67.9 / 24.9 | 72.9 / 28.4 | 64.3 / 24.6 |
| 2 s | 4 | 87.1 / 41.9 | 93.6 / 47.7 | 96.4 / 52.4 |
| 2 s | 6 | 90.0 / 43.9 | 92.1 / 46.0 | 97.1 / 52.9 |
| 2 s | 8 | 87.9 / 42.5 | 95.0 / 49.0 | 98.6 / 54.2 |
| 3 s | 2 | 75.0 / 22.8 | 77.9 / 24.6 | 70.7 / 21.4 |
| 3 s | 4 | 95.7 / 38.0 | 97.9 / 39.8 | 97.1 / 39.7 |
| 3 s | 6 | 97.1 / 38.8 | 99.3 / 41.3 | 99.3 / 41.3 |
| 3 s | 8 | 97.9 / 39.6 | 99.3 / 41.3 | 100.0 / 42.1 |

Default FBCCA at 2 seconds: 72.9% with two channels and 95.0% with eight. Best observed accuracy: 100% for eight-channel TRCA at three seconds, on only 140 held-out trials across ten people. This selected best cell is not a guarantee or an independently replicated estimate. End-to-end human throughput has not been measured.

[Protocol, licensing and limitations](README.md) · [480 runs](../results/ssvep-runs.jsonl) · [aggregate JSON](../results/ssvep-benchmark.json).
