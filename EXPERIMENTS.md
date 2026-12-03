# Thinkflow experiment log

## B001 — lexical baseline (completed)
Subject 1; 200 seen concepts; 1200/400/400 train/validation/test examples. Four-repeat averages. Seed 42. Top-1 5.25% (chance 0.5%), top-5 12.75% (2.5%), top-10 22% (5%). Shuffled-label top-1 0.5%. No zero-shot claim. macOS BLAS emitted spurious warnings with finite outputs; explicit einsum reproduced metrics without warnings. Three tests passed.

## Investigation protocol
Run heavy jobs sequentially. Use validation only for model selection. Record all attempted runs, including failures. Keep final held-out concept results separate from exploratory seen-concept results. Cross-subject evaluation must exclude the target participant from training and normalization. Report participant-level results, candidate counts, repeat averaging and chance. Never compare different candidate pools as equivalent.

## P001 — expanded data preparation (completed)
Verified data-001.tar SHA-256 e86e488562d3f846a2a1d63f01a4d079093437da005c1b463ff0e6d8acf32dec. Prepared all 10 participants: 12,540 training photos × 4 repeats each, and 2,000 dev photo averages each. The mirror's unlabeled final test partition is unused. Froze protocol.json before embedding experiments: 1,254 train concepts, 100 validation concepts, 100 final test concepts (seed 2026). Evaluation is 100-way concept retrieval, not the standard 200-image benchmark. The baseline's 200 concepts have already been explored, so this split is internal held-out evaluation, not an untouched external benchmark. Representative CC0 photos are concept targets, not exact viewed stimuli.

## Publication
Public history deliberately excludes EEG samples and binary model artifacts following automatic approval review. These remain local and reproducible from the licensed download. No tweets or other posts.

## Preregistered sequential suite
- R: ridge alignment; text, image and equal image/text targets; within and cross-subject; all 10 participants. Alpha grid 1,10,100,1000,10000 chosen only by validation.
- N: MLP, EEGNet-style depthwise convolution, NICE-style temporal/spatial convolution, temporal transformer; with/without channel dropout + Gaussian noise. 20 epochs, subject 1, joint targets. Epoch chosen on validation. Architecture selected by validation, then F runs across all subjects and both regimes.
- E: equal-weight ensemble of nine source-subject ridge models; excludes target subject. No weight fitting on test.
- S: separate seen-concept, held-out-photo evaluation on 1,254 candidates. Distinct task and chance level.
These compact binned encoders are architecture experiments, not reproductions of published ATM/NICE results. All experiments use 4-repeat averages. Test results are logged transparently, not used for selection.

## R-text-within-01
```json
{
  "id": "R-text-within-01",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06199999898672104,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.054999999701976776,
    "top5": 0.2199999988079071,
    "top10": 0.3529999852180481
  },
  "shuffled": {
    "top1": 0.007000000216066837,
    "top5": 0.04699999839067459,
    "top10": 0.1080000028014183
  },
  "seconds": 0.04012584686279297,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-02
```json
{
  "id": "R-text-within-02",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 2,
  "training_subjects": [
    2
  ],
  "validation_subject": 2,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06300000101327896,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.050999999046325684,
    "top5": 0.20900000631809235,
    "top10": 0.33799999952316284
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.04699999839067459,
    "top10": 0.0949999988079071
  },
  "seconds": 0.032852888107299805,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-03
```json
{
  "id": "R-text-within-03",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 3,
  "training_subjects": [
    3
  ],
  "validation_subject": 3,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06300000101327896,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.0560000017285347,
    "top5": 0.210999995470047,
    "top10": 0.35499998927116394
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.05999999865889549,
    "top10": 0.10400000214576721
  },
  "seconds": 0.05111980438232422,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-04
```json
{
  "id": "R-text-within-04",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 4,
  "training_subjects": [
    4
  ],
  "validation_subject": 4,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07699999958276749,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.06700000166893005,
    "top5": 0.2370000034570694,
    "top10": 0.39500001072883606
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.04899999871850014,
    "top10": 0.10499999672174454
  },
  "seconds": 0.03217005729675293,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-05
```json
{
  "id": "R-text-within-05",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 5,
  "training_subjects": [
    5
  ],
  "validation_subject": 5,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05299999937415123,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.05900000035762787,
    "top5": 0.18700000643730164,
    "top10": 0.3059999942779541
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.052000001072883606,
    "top10": 0.11699999868869781
  },
  "seconds": 0.05166792869567871,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-06
```json
{
  "id": "R-text-within-06",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 6,
  "training_subjects": [
    6
  ],
  "validation_subject": 6,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.0689999982714653,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.07900000363588333,
    "top5": 0.2630000114440918,
    "top10": 0.39399999380111694
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.03799999877810478,
    "top10": 0.0860000029206276
  },
  "seconds": 0.05643296241760254,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-07
```json
{
  "id": "R-text-within-07",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 7,
  "training_subjects": [
    7
  ],
  "validation_subject": 7,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05400000140070915,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.05900000035762787,
    "top5": 0.2329999953508377,
    "top10": 0.3580000102519989
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.06199999898672104,
    "top10": 0.11999999731779099
  },
  "seconds": 0.04054093360900879,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-08
```json
{
  "id": "R-text-within-08",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 8,
  "training_subjects": [
    8
  ],
  "validation_subject": 8,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07599999755620956,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.08100000023841858,
    "top5": 0.25600001215934753,
    "top10": 0.382999986410141
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.04100000113248825,
    "top10": 0.0949999988079071
  },
  "seconds": 0.0327150821685791,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-09
```json
{
  "id": "R-text-within-09",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 9,
  "training_subjects": [
    9
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06599999964237213,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.05400000140070915,
    "top5": 0.20200000703334808,
    "top10": 0.31700000166893005
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.04399999976158142,
    "top10": 0.10000000149011612
  },
  "seconds": 0.04500102996826172,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-within-10
```json
{
  "id": "R-text-within-10",
  "model": "ridge",
  "target": "text",
  "regime": "within",
  "subject": 10,
  "training_subjects": [
    10
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07999999821186066,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.08900000154972076,
    "top5": 0.28600001335144043,
    "top10": 0.4259999990463257
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.0560000017285347,
    "top10": 0.10700000077486038
  },
  "seconds": 0.03226804733276367,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-01
```json
{
  "id": "R-text-cross-01",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 1,
  "training_subjects": [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.03200000151991844,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.03700000047683716,
    "top5": 0.13300000131130219,
    "top10": 0.24199999868869781
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.041999999433755875,
    "top10": 0.09700000286102295
  },
  "seconds": 0.0877842903137207,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-02
```json
{
  "id": "R-text-cross-02",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 2,
  "training_subjects": [
    1,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.035999998450279236,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.03500000014901161,
    "top5": 0.12700000405311584,
    "top10": 0.23100000619888306
  },
  "shuffled": {
    "top1": 0.007000000216066837,
    "top5": 0.05400000140070915,
    "top10": 0.10300000011920929
  },
  "seconds": 0.14907312393188477,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-03
```json
{
  "id": "R-text-cross-03",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 3,
  "training_subjects": [
    1,
    2,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.039000000804662704,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.027000000700354576,
    "top5": 0.11900000274181366,
    "top10": 0.2160000056028366
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.05299999937415123,
    "top10": 0.10400000214576721
  },
  "seconds": 0.10425710678100586,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-04
```json
{
  "id": "R-text-cross-04",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 4,
  "training_subjects": [
    1,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.03400000184774399,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.03799999877810478,
    "top5": 0.13699999451637268,
    "top10": 0.23600000143051147
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04600000008940697,
    "top10": 0.0989999994635582
  },
  "seconds": 0.12386727333068848,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-05
```json
{
  "id": "R-text-cross-05",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 5,
  "training_subjects": [
    1,
    2,
    3,
    4,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.035999998450279236,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.024000000208616257,
    "top5": 0.11699999868869781,
    "top10": 0.19200000166893005
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.04800000041723251,
    "top10": 0.10300000011920929
  },
  "seconds": 0.08980774879455566,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-06
```json
{
  "id": "R-text-cross-06",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 6,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.03400000184774399,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.032999999821186066,
    "top5": 0.11999999731779099,
    "top10": 0.2150000035762787
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04399999976158142,
    "top10": 0.09700000286102295
  },
  "seconds": 0.08850216865539551,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-07
```json
{
  "id": "R-text-cross-07",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 7,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.03799999877810478,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.029999999329447746,
    "top5": 0.11699999868869781,
    "top10": 0.20100000500679016
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.05000000074505806,
    "top10": 0.09700000286102295
  },
  "seconds": 0.14713287353515625,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-08
```json
{
  "id": "R-text-cross-08",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 8,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04100000113248825,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.027000000700354576,
    "top5": 0.12800000607967377,
    "top10": 0.2329999953508377
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.0430000014603138,
    "top10": 0.09600000083446503
  },
  "seconds": 0.10356307029724121,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-09
```json
{
  "id": "R-text-cross-09",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 9,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.035999998450279236,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.027000000700354576,
    "top5": 0.11599999666213989,
    "top10": 0.21799999475479126
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.050999999046325684,
    "top10": 0.11400000005960464
  },
  "seconds": 0.08974599838256836,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-text-cross-10
```json
{
  "id": "R-text-cross-10",
  "model": "ridge",
  "target": "text",
  "regime": "cross",
  "subject": 10,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.028999999165534973,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.04100000113248825,
    "top5": 0.17399999499320984,
    "top10": 0.29499998688697815
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.057999998331069946,
    "top10": 0.10899999737739563
  },
  "seconds": 0.08992671966552734,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-01
```json
{
  "id": "R-image-within-01",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05400000140070915,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.05000000074505806,
    "top5": 0.19499999284744263,
    "top10": 0.3310000002384186
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.05000000074505806,
    "top10": 0.0820000022649765
  },
  "seconds": 0.041520118713378906,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-02
```json
{
  "id": "R-image-within-02",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 2,
  "training_subjects": [
    2
  ],
  "validation_subject": 2,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06499999761581421,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.052000001072883606,
    "top5": 0.1899999976158142,
    "top10": 0.30300000309944153
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.05299999937415123,
    "top10": 0.1080000028014183
  },
  "seconds": 0.0446629524230957,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-03
```json
{
  "id": "R-image-within-03",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 3,
  "training_subjects": [
    3
  ],
  "validation_subject": 3,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06199999898672104,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.05900000035762787,
    "top5": 0.20600000023841858,
    "top10": 0.328000009059906
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.05400000140070915,
    "top10": 0.09300000220537186
  },
  "seconds": 0.04744386672973633,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-04
```json
{
  "id": "R-image-within-04",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 4,
  "training_subjects": [
    4
  ],
  "validation_subject": 4,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07000000029802322,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.06599999964237213,
    "top5": 0.2160000056028366,
    "top10": 0.3540000021457672
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04899999871850014,
    "top10": 0.10300000011920929
  },
  "seconds": 0.03473997116088867,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-05
```json
{
  "id": "R-image-within-05",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 5,
  "training_subjects": [
    5
  ],
  "validation_subject": 5,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05700000002980232,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.0430000014603138,
    "top5": 0.18299999833106995,
    "top10": 0.30300000309944153
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.052000001072883606,
    "top10": 0.10199999809265137
  },
  "seconds": 0.033351898193359375,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-06
```json
{
  "id": "R-image-within-06",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 6,
  "training_subjects": [
    6
  ],
  "validation_subject": 6,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06700000166893005,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.061000000685453415,
    "top5": 0.2160000056028366,
    "top10": 0.33399999141693115
  },
  "shuffled": {
    "top1": 0.004999999888241291,
    "top5": 0.04399999976158142,
    "top10": 0.0989999994635582
  },
  "seconds": 0.03269600868225098,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-07
```json
{
  "id": "R-image-within-07",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 7,
  "training_subjects": [
    7
  ],
  "validation_subject": 7,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06400000303983688,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.052000001072883606,
    "top5": 0.20600000023841858,
    "top10": 0.328000009059906
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.05700000002980232,
    "top10": 0.10000000149011612
  },
  "seconds": 0.05006814002990723,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-08
```json
{
  "id": "R-image-within-08",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 8,
  "training_subjects": [
    8
  ],
  "validation_subject": 8,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07500000298023224,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.08699999749660492,
    "top5": 0.2540000081062317,
    "top10": 0.375
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.04899999871850014,
    "top10": 0.08500000089406967
  },
  "seconds": 0.05118608474731445,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-09
```json
{
  "id": "R-image-within-09",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 9,
  "training_subjects": [
    9
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06700000166893005,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.039000000804662704,
    "top5": 0.18400000035762787,
    "top10": 0.296999990940094
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.052000001072883606,
    "top10": 0.08299999684095383
  },
  "seconds": 0.040213823318481445,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-within-10
```json
{
  "id": "R-image-within-10",
  "model": "ridge",
  "target": "image",
  "regime": "within",
  "subject": 10,
  "training_subjects": [
    10
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07100000232458115,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.08100000023841858,
    "top5": 0.25200000405311584,
    "top10": 0.3869999945163727
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.05000000074505806,
    "top10": 0.09099999815225601
  },
  "seconds": 0.034230947494506836,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-01
```json
{
  "id": "R-image-cross-01",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 1,
  "training_subjects": [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05000000074505806,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.035999998450279236,
    "top5": 0.13199999928474426,
    "top10": 0.21899999678134918
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.04800000041723251,
    "top10": 0.09700000286102295
  },
  "seconds": 0.0883188247680664,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-02
```json
{
  "id": "R-image-cross-02",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 2,
  "training_subjects": [
    1,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04800000041723251,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.029999999329447746,
    "top5": 0.12300000339746475,
    "top10": 0.23800000548362732
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.06400000303983688,
    "top10": 0.11800000071525574
  },
  "seconds": 0.08857512474060059,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-03
```json
{
  "id": "R-image-cross-03",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 3,
  "training_subjects": [
    1,
    2,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05299999937415123,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.03099999949336052,
    "top5": 0.12200000137090683,
    "top10": 0.2070000022649765
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.050999999046325684,
    "top10": 0.09799999743700027
  },
  "seconds": 0.1645052433013916,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-04
```json
{
  "id": "R-image-cross-04",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 4,
  "training_subjects": [
    1,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04399999976158142,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.04699999839067459,
    "top5": 0.14300000667572021,
    "top10": 0.2460000067949295
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.05400000140070915,
    "top10": 0.1080000028014183
  },
  "seconds": 0.12248897552490234,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-05
```json
{
  "id": "R-image-cross-05",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 5,
  "training_subjects": [
    1,
    2,
    3,
    4,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.050999999046325684,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.024000000208616257,
    "top5": 0.11100000143051147,
    "top10": 0.1860000044107437
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.05299999937415123,
    "top10": 0.09799999743700027
  },
  "seconds": 0.08888602256774902,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-06
```json
{
  "id": "R-image-cross-06",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 6,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04899999871850014,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.03799999877810478,
    "top5": 0.12399999797344208,
    "top10": 0.20999999344348907
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.052000001072883606,
    "top10": 0.09300000220537186
  },
  "seconds": 0.08862495422363281,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-07
```json
{
  "id": "R-image-cross-07",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 7,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05000000074505806,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.03099999949336052,
    "top5": 0.10400000214576721,
    "top10": 0.20800000429153442
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.05299999937415123,
    "top10": 0.10499999672174454
  },
  "seconds": 0.18352890014648438,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-08
```json
{
  "id": "R-image-cross-08",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 8,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.050999999046325684,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.03999999910593033,
    "top5": 0.15299999713897705,
    "top10": 0.2529999911785126
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.04699999839067459,
    "top10": 0.09799999743700027
  },
  "seconds": 0.10239911079406738,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-09
```json
{
  "id": "R-image-cross-09",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 9,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05000000074505806,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.023000000044703484,
    "top5": 0.11100000143051147,
    "top10": 0.19099999964237213
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.04500000178813934,
    "top10": 0.08799999952316284
  },
  "seconds": 0.09096407890319824,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-image-cross-10
```json
{
  "id": "R-image-cross-10",
  "model": "ridge",
  "target": "image",
  "regime": "cross",
  "subject": 10,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.024000000208616257,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.04699999839067459,
    "top5": 0.15199999511241913,
    "top10": 0.2460000067949295
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04899999871850014,
    "top10": 0.10000000149011612
  },
  "seconds": 0.08816885948181152,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-01
```json
{
  "id": "R-joint-within-01",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07000000029802322,
  "selected": {
    "alpha": 10.0
  },
  "test": {
    "top1": 0.061000000685453415,
    "top5": 0.23499999940395355,
    "top10": 0.37599998712539673
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.04800000041723251,
    "top10": 0.0989999994635582
  },
  "seconds": 0.03254508972167969,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-02
```json
{
  "id": "R-joint-within-02",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 2,
  "training_subjects": [
    2
  ],
  "validation_subject": 2,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.0689999982714653,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.06300000101327896,
    "top5": 0.24400000274181366,
    "top10": 0.35600000619888306
  },
  "shuffled": {
    "top1": 0.007000000216066837,
    "top5": 0.04500000178813934,
    "top10": 0.09700000286102295
  },
  "seconds": 0.05165576934814453,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-03
```json
{
  "id": "R-joint-within-03",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 3,
  "training_subjects": [
    3
  ],
  "validation_subject": 3,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.0820000022649765,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.0820000022649765,
    "top5": 0.25699999928474426,
    "top10": 0.3930000066757202
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04399999976158142,
    "top10": 0.10100000351667404
  },
  "seconds": 0.05566596984863281,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-04
```json
{
  "id": "R-joint-within-04",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 4,
  "training_subjects": [
    4
  ],
  "validation_subject": 4,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08299999684095383,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.06800000369548798,
    "top5": 0.2680000066757202,
    "top10": 0.43700000643730164
  },
  "shuffled": {
    "top1": 0.004000000189989805,
    "top5": 0.04500000178813934,
    "top10": 0.10899999737739563
  },
  "seconds": 0.06058788299560547,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-05
```json
{
  "id": "R-joint-within-05",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 5,
  "training_subjects": [
    5
  ],
  "validation_subject": 5,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06400000303983688,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.06300000101327896,
    "top5": 0.2290000021457672,
    "top10": 0.33899998664855957
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.054999999701976776,
    "top10": 0.10100000351667404
  },
  "seconds": 0.03765702247619629,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-06
```json
{
  "id": "R-joint-within-06",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 6,
  "training_subjects": [
    6
  ],
  "validation_subject": 6,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08500000089406967,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.08500000089406967,
    "top5": 0.26600000262260437,
    "top10": 0.4169999957084656
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.04800000041723251,
    "top10": 0.09200000017881393
  },
  "seconds": 0.053591012954711914,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-07
```json
{
  "id": "R-joint-within-07",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 7,
  "training_subjects": [
    7
  ],
  "validation_subject": 7,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07000000029802322,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.07199999690055847,
    "top5": 0.2549999952316284,
    "top10": 0.4059999883174896
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.057999998331069946,
    "top10": 0.10999999940395355
  },
  "seconds": 0.03278613090515137,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-08
```json
{
  "id": "R-joint-within-08",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 8,
  "training_subjects": [
    8
  ],
  "validation_subject": 8,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.10400000214576721,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.10400000214576721,
    "top5": 0.3009999990463257,
    "top10": 0.4390000104904175
  },
  "shuffled": {
    "top1": 0.013000000268220901,
    "top5": 0.039000000804662704,
    "top10": 0.08100000023841858
  },
  "seconds": 0.04876708984375,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-09
```json
{
  "id": "R-joint-within-09",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 9,
  "training_subjects": [
    9
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08100000023841858,
  "selected": {
    "alpha": 100.0
  },
  "test": {
    "top1": 0.06300000101327896,
    "top5": 0.24400000274181366,
    "top10": 0.3720000088214874
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.04899999871850014,
    "top10": 0.08500000089406967
  },
  "seconds": 0.06742405891418457,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-within-10
```json
{
  "id": "R-joint-within-10",
  "model": "ridge",
  "target": "joint",
  "regime": "within",
  "subject": 10,
  "training_subjects": [
    10
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.09399999678134918,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.09099999815225601,
    "top5": 0.3019999861717224,
    "top10": 0.4779999852180481
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.05299999937415123,
    "top10": 0.09399999678134918
  },
  "seconds": 0.05288505554199219,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-01
```json
{
  "id": "R-joint-cross-01",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 1,
  "training_subjects": [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04600000008940697,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.035999998450279236,
    "top5": 0.12700000405311584,
    "top10": 0.22499999403953552
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.05000000074505806,
    "top10": 0.08900000154972076
  },
  "seconds": 0.08231091499328613,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-02
```json
{
  "id": "R-joint-cross-02",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 2,
  "training_subjects": [
    1,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.054999999701976776,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.04600000008940697,
    "top5": 0.1420000046491623,
    "top10": 0.2590000033378601
  },
  "shuffled": {
    "top1": 0.004999999888241291,
    "top5": 0.05000000074505806,
    "top10": 0.11299999803304672
  },
  "seconds": 0.09846282005310059,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-03
```json
{
  "id": "R-joint-cross-03",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 3,
  "training_subjects": [
    1,
    2,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.04899999871850014,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.03200000151991844,
    "top5": 0.1340000033378601,
    "top10": 0.22200000286102295
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.0560000017285347,
    "top10": 0.09799999743700027
  },
  "seconds": 0.10087704658508301,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-04
```json
{
  "id": "R-joint-cross-04",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 4,
  "training_subjects": [
    1,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.052000001072883606,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.04600000008940697,
    "top5": 0.17000000178813934,
    "top10": 0.289000004529953
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.050999999046325684,
    "top10": 0.09700000286102295
  },
  "seconds": 0.13814401626586914,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-05
```json
{
  "id": "R-joint-cross-05",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 5,
  "training_subjects": [
    1,
    2,
    3,
    4,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05700000002980232,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.027000000700354576,
    "top5": 0.11500000208616257,
    "top10": 0.20399999618530273
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.04800000041723251,
    "top10": 0.10199999809265137
  },
  "seconds": 0.29306983947753906,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-06
```json
{
  "id": "R-joint-cross-06",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 6,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05299999937415123,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.032999999821186066,
    "top5": 0.1289999932050705,
    "top10": 0.21299999952316284
  },
  "shuffled": {
    "top1": 0.007000000216066837,
    "top5": 0.05000000074505806,
    "top10": 0.08799999952316284
  },
  "seconds": 0.09369206428527832,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-07
```json
{
  "id": "R-joint-cross-07",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 7,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.054999999701976776,
  "selected": {
    "alpha": 10000.0
  },
  "test": {
    "top1": 0.03799999877810478,
    "top5": 0.13300000131130219,
    "top10": 0.22100000083446503
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.05900000035762787,
    "top10": 0.10700000077486038
  },
  "seconds": 0.09994792938232422,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-08
```json
{
  "id": "R-joint-cross-08",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 8,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05299999937415123,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.04100000113248825,
    "top5": 0.17399999499320984,
    "top10": 0.27399998903274536
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04100000113248825,
    "top10": 0.09300000220537186
  },
  "seconds": 0.09917306900024414,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-09
```json
{
  "id": "R-joint-cross-09",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 9,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.054999999701976776,
  "selected": {
    "alpha": 1.0
  },
  "test": {
    "top1": 0.024000000208616257,
    "top5": 0.12399999797344208,
    "top10": 0.22200000286102295
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.04899999871850014,
    "top10": 0.08299999684095383
  },
  "seconds": 0.12059307098388672,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## R-joint-cross-10
```json
{
  "id": "R-joint-cross-10",
  "model": "ridge",
  "target": "joint",
  "regime": "cross",
  "subject": 10,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": false,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.03500000014901161,
  "selected": {
    "alpha": 1000.0
  },
  "test": {
    "top1": 0.04800000041723251,
    "top5": 0.1850000023841858,
    "top10": 0.3050000071525574
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.052000001072883606,
    "top10": 0.09600000083446503
  },
  "seconds": 0.09137105941772461,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-mlp-s01-aug0
```json
{
  "id": "N-mlp-s01-aug0",
  "model": "mlp",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07900000363588333,
  "selected": {
    "epoch": 17
  },
  "test": {
    "top1": 0.08699999749660492,
    "top5": 0.2840000092983246,
    "top10": 0.41499999165534973
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.050999999046325684,
    "top10": 0.10400000214576721
  },
  "seconds": 3.6136181354522705,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-mlp-s01-aug1
```json
{
  "id": "N-mlp-s01-aug1",
  "model": "mlp",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07800000160932541,
  "selected": {
    "epoch": 6
  },
  "test": {
    "top1": 0.07599999755620956,
    "top5": 0.2770000100135803,
    "top10": 0.41999998688697815
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.041999999433755875,
    "top10": 0.09300000220537186
  },
  "seconds": 4.482345104217529,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-eegnet-s01-aug0
```json
{
  "id": "N-eegnet-s01-aug0",
  "model": "eegnet",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07699999958276749,
  "selected": {
    "epoch": 12
  },
  "test": {
    "top1": 0.06199999898672104,
    "top5": 0.23899999260902405,
    "top10": 0.38100001215934753
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.052000001072883606,
    "top10": 0.10300000011920929
  },
  "seconds": 11.078832149505615,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-eegnet-s01-aug1
```json
{
  "id": "N-eegnet-s01-aug1",
  "model": "eegnet",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06599999964237213,
  "selected": {
    "epoch": 11
  },
  "test": {
    "top1": 0.061000000685453415,
    "top5": 0.23199999332427979,
    "top10": 0.37400001287460327
  },
  "shuffled": {
    "top1": 0.013000000268220901,
    "top5": 0.05400000140070915,
    "top10": 0.10199999809265137
  },
  "seconds": 13.011673927307129,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-nice-s01-aug0
```json
{
  "id": "N-nice-s01-aug0",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08100000023841858,
  "selected": {
    "epoch": 4
  },
  "test": {
    "top1": 0.06800000369548798,
    "top5": 0.23800000548362732,
    "top10": 0.38999998569488525
  },
  "shuffled": {
    "top1": 0.017999999225139618,
    "top5": 0.05299999937415123,
    "top10": 0.10700000077486038
  },
  "seconds": 29.509944915771484,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-nice-s01-aug1
```json
{
  "id": "N-nice-s01-aug1",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08299999684095383,
  "selected": {
    "epoch": 7
  },
  "test": {
    "top1": 0.07199999690055847,
    "top5": 0.2529999911785126,
    "top10": 0.4000000059604645
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.05999999865889549,
    "top10": 0.10199999809265137
  },
  "seconds": 32.327651023864746,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-transformer-s01-aug0
```json
{
  "id": "N-transformer-s01-aug0",
  "model": "transformer",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": false,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07900000363588333,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.07199999690055847,
    "top5": 0.27000001072883606,
    "top10": 0.41999998688697815
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.054999999701976776,
    "top10": 0.1120000034570694
  },
  "seconds": 29.046770811080933,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## N-transformer-s01-aug1
```json
{
  "id": "N-transformer-s01-aug1",
  "model": "transformer",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07900000363588333,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.07000000029802322,
    "top5": 0.2639999985694885,
    "top10": 0.4169999957084656
  },
  "shuffled": {
    "top1": 0.013000000268220901,
    "top5": 0.05400000140070915,
    "top10": 0.10700000077486038
  },
  "seconds": 31.893537044525146,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-01
```json
{
  "id": "F-nice-within-01",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 1,
  "training_subjects": [
    1
  ],
  "validation_subject": 1,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08299999684095383,
  "selected": {
    "epoch": 7
  },
  "test": {
    "top1": 0.07199999690055847,
    "top5": 0.2529999911785126,
    "top10": 0.4000000059604645
  },
  "shuffled": {
    "top1": 0.014000000432133675,
    "top5": 0.05999999865889549,
    "top10": 0.10199999809265137
  },
  "seconds": 31.31551480293274,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-02
```json
{
  "id": "F-nice-within-02",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 2,
  "training_subjects": [
    2
  ],
  "validation_subject": 2,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08299999684095383,
  "selected": {
    "epoch": 18
  },
  "test": {
    "top1": 0.05999999865889549,
    "top5": 0.25999999046325684,
    "top10": 0.3970000147819519
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.04500000178813934,
    "top10": 0.09799999743700027
  },
  "seconds": 30.56476902961731,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-03
```json
{
  "id": "F-nice-within-03",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 3,
  "training_subjects": [
    3
  ],
  "validation_subject": 3,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08399999886751175,
  "selected": {
    "epoch": 18
  },
  "test": {
    "top1": 0.10000000149011612,
    "top5": 0.2849999964237213,
    "top10": 0.4390000104904175
  },
  "shuffled": {
    "top1": 0.010999999940395355,
    "top5": 0.052000001072883606,
    "top10": 0.1080000028014183
  },
  "seconds": 31.479583978652954,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## Additional prespecified refinements
W searches CLIP target centering/whitening (powers 0, 0.25, 0.5; eigenvalue floor 0.001), modality (text/image/equal blend) and ridge alpha (10/100/1000/10000) using validation only. Fit whitening on training-concept embeddings only. Repeat all subjects and regimes with lab17, proposed Cyton8 and Ganglion4 channel subsets. Sparse results are laboratory channel-ablation controls, NOT wearable accuracy. A secondary metric averages ten labeled photos per test concept (40 presentations); that grouping is experimental information, unavailable in unconstrained live use, so it is never the headline accuracy.

## F-nice-within-04
```json
{
  "id": "F-nice-within-04",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 4,
  "training_subjects": [
    4
  ],
  "validation_subject": 4,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.0989999994635582,
  "selected": {
    "epoch": 15
  },
  "test": {
    "top1": 0.08399999886751175,
    "top5": 0.29600000381469727,
    "top10": 0.4490000009536743
  },
  "shuffled": {
    "top1": 0.008999999612569809,
    "top5": 0.04699999839067459,
    "top10": 0.09600000083446503
  },
  "seconds": 31.545021057128906,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-05
```json
{
  "id": "F-nice-within-05",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 5,
  "training_subjects": [
    5
  ],
  "validation_subject": 5,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.08100000023841858,
  "selected": {
    "epoch": 6
  },
  "test": {
    "top1": 0.05999999865889549,
    "top5": 0.22499999403953552,
    "top10": 0.3490000069141388
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.050999999046325684,
    "top10": 0.10199999809265137
  },
  "seconds": 31.757467031478882,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-06
```json
{
  "id": "F-nice-within-06",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 6,
  "training_subjects": [
    6
  ],
  "validation_subject": 6,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.10199999809265137,
  "selected": {
    "epoch": 19
  },
  "test": {
    "top1": 0.0989999994635582,
    "top5": 0.29499998688697815,
    "top10": 0.460999995470047
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.04500000178813934,
    "top10": 0.10599999874830246
  },
  "seconds": 33.0990309715271,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-07
```json
{
  "id": "F-nice-within-07",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 7,
  "training_subjects": [
    7
  ],
  "validation_subject": 7,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.09000000357627869,
  "selected": {
    "epoch": 20
  },
  "test": {
    "top1": 0.08699999749660492,
    "top5": 0.29899999499320984,
    "top10": 0.4449999928474426
  },
  "shuffled": {
    "top1": 0.014999999664723873,
    "top5": 0.06800000369548798,
    "top10": 0.10100000351667404
  },
  "seconds": 32.4619779586792,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-08
```json
{
  "id": "F-nice-within-08",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 8,
  "training_subjects": [
    8
  ],
  "validation_subject": 8,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.12099999934434891,
  "selected": {
    "epoch": 15
  },
  "test": {
    "top1": 0.09600000083446503,
    "top5": 0.33000001311302185,
    "top10": 0.4819999933242798
  },
  "shuffled": {
    "top1": 0.009999999776482582,
    "top5": 0.04800000041723251,
    "top10": 0.09399999678134918
  },
  "seconds": 32.566330909729004,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## Hardware build / verification
Training was paused between complete runs to keep CAD/rendering sequential. Initial hidden layout failed with eight overlapping part pairs; corrected rear enclosure placement and textile tab orientation. Initial base DFM warned about 0.4056 mm gaps near pillars; enlarged pillars closed them. Five printable parts then passed general PETG checks; exact internal interference check passed with 11 parts. Reduced cap lining containment passed, including a displaced-part negative check. Physical wear/print/electrode fit remains untested. No existing Studio project or settings changed.

## L001 — one-command synthetic smoke test (failed, dependency)
BrainFlow 5.24.0 on Python 3.11 fell back to pkg_resources while locating its native library; setuptools 84 no longer provides that module. No hardware was connected and no predictions were produced. Pin setuptools <81 for the live environment and include that dependency in bootstrap validation; rerun follows.

## L002 — synthetic calibration/stream smoke test (passed)
After pinning setuptools <81, `./thinkflow demo --windows 3` completed on BrainFlow's synthetic board at 250 Hz. It collected randomized cues, fitted the separate personal classifier, reported the tiny synthetic holdout, and streamed three JSON windows. All windows correctly abstained from human-concept output. Synthetic accuracy is not an EEG research metric. Eight baseline/research/live feature tests passed. No physical device was connected.

## D001 — recorded CLIP replay (passed)
Replayed subject 1's first test-eligible dev trial (index 0, chosen by order, not correctness) through R-joint-within-01. Produced 100-candidate JSON with uncalibrated cosine scores. Ground truth is excluded from the LLM input. Category remains metadata-derived and unsupported fields remain null.

## T001 — FLAN-T5-small local description (ran; quality failed)
Model downloaded and ran locally on three retrieved candidates (towel, salad, eggplant), with no ground truth. Draft: "a salad, salad, eggplant, and a salad." It omitted towel and repeated salad. Saved as results/description-flan.json. The user-facing constrained fallback preserves all candidates and uncertainty; no claim of faithful LLM generation. Test a small instruction-tuned Qwen model next, retaining unvalidated draft provenance.

## T002 — Qwen2.5-0.5B-Instruct local description (ran; uncertainty failed)
First Qwen draft preserved all three names but said the images "contain" them, overstating uncertain retrieval. Saved separately as results/description-qwen-first.json. Tightened the prompt to require an explicit uncertainty phrase; the constrained fallback remains the default regardless of generated fluency. Both language models run locally and see no evaluation ground truth.

## T003 — Qwen revised uncertainty prompt (passed this single example)
An initial rerun stalled on Hugging Face metadata network retries in the restricted shell; stopped only that process and retried with `HF_HUB_OFFLINE=1` using cached weights. Final draft: "Possible visual candidates include a towel, a salad, and an eggplant. However, the EEG is uncertain." All candidates and uncertainty were retained. This one-example check is not a factuality benchmark; the output is still labeled an unvalidated LLM draft and the deterministic fallback stays available. Training resumed after rendering and language inference finished.

## F-nice-within-09
```json
{
  "id": "F-nice-within-09",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 9,
  "training_subjects": [
    9
  ],
  "validation_subject": 9,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07500000298023224,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.06499999761581421,
    "top5": 0.25,
    "top10": 0.3709999918937683
  },
  "shuffled": {
    "top1": 0.006000000052154064,
    "top5": 0.039000000804662704,
    "top10": 0.0949999988079071
  },
  "seconds": 30.08214807510376,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-within-10
```json
{
  "id": "F-nice-within-10",
  "model": "nice",
  "target": "joint",
  "regime": "within",
  "subject": 10,
  "training_subjects": [
    10
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 12540,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.1120000034570694,
  "selected": {
    "epoch": 20
  },
  "test": {
    "top1": 0.10100000351667404,
    "top5": 0.34700000286102295,
    "top10": 0.5109999775886536
  },
  "shuffled": {
    "top1": 0.012000000104308128,
    "top5": 0.05000000074505806,
    "top10": 0.10000000149011612
  },
  "seconds": 32.920166969299316,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## Prespecified full-resolution refinement
H retains 0–790 ms at 100 Hz (17×80 features), instead of 30 ms bins. It reuses each W run's validation-selected CLIP geometry and selects ridge alpha over 10/100/1000/10000/100000 on validation. All ten within/cross-subject folds; no test-based parameter choice. Accumulate sufficient statistics in 256-photo batches to avoid a large pooled tensor in memory. This tests whether aggressive temporal binning limited retrieval.

## F-nice-cross-01
```json
{
  "id": "F-nice-cross-01",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 1,
  "training_subjects": [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.054999999701976776,
  "selected": {
    "epoch": 3
  },
  "test": {
    "top1": 0.039000000804662704,
    "top5": 0.15600000321865082,
    "top10": 0.2669999897480011
  },
  "shuffled": {
    "top1": 0.004999999888241291,
    "top5": 0.04800000041723251,
    "top10": 0.10000000149011612
  },
  "seconds": 246.50401306152344,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## Hardware revision — contact projection
Manual stack-up review found that the original 5.2 mm electrode seat could recess nominal 5 mm comb tips. Revised the default seat to 2.0 mm and shell height to 3.8 mm, retaining a 1.8 mm shoulder. Seat depth is now a Studio parameter. Expected tip projection is about 3 mm, subject to the purchased electrode's base thickness; physical fit remains mandatory. Rebuild/DFM/interference/containment checks follow at the next completed training boundary. No exterior render change is needed because the smaller pods remain concealed.

## F-nice-cross-02
```json
{
  "id": "F-nice-cross-02",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 2,
  "training_subjects": [
    1,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.07400000095367432,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.04699999839067459,
    "top5": 0.17900000512599945,
    "top10": 0.31200000643730164
  },
  "shuffled": {
    "top1": 0.017000000923871994,
    "top5": 0.06199999898672104,
    "top10": 0.10400000214576721
  },
  "seconds": 242.27156591415405,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## Hardware contact-projection recheck (passed)
Rebuilt/exported the 3.8 mm pod with 2.0 mm adjustable seat. PETG check: minimum wall 1.8 mm, material volume 1,462.03 mm³, OK. Exact internal interference: 11 parts, no overlapping pair. Reduced cap cavity containment and planted displaced-pod check passed again. Exterior styling renders remain valid because only concealed geometry shrank.

## P002 — CPU thread benchmark (two threads failed to improve speed)
Synthetic NICE-style training batches, 256 examples, 20 timed batches after warmup: one thread 0.02278 s/batch; two threads 0.03314 s/batch. Kept one thread for all research runs. This is a runtime measurement, not EEG accuracy, and no experiment parameters changed.

## F-nice-cross-03
```json
{
  "id": "F-nice-cross-03",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 3,
  "training_subjects": [
    1,
    2,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05999999865889549,
  "selected": {
    "epoch": 4
  },
  "test": {
    "top1": 0.03400000184774399,
    "top5": 0.14800000190734863,
    "top10": 0.2540000081062317
  },
  "shuffled": {
    "top1": 0.017999999225139618,
    "top5": 0.06499999761581421,
    "top10": 0.11400000005960464
  },
  "seconds": 240.86659908294678,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-cross-04
```json
{
  "id": "F-nice-cross-04",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 4,
  "training_subjects": [
    1,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.05999999865889549,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.05700000002980232,
    "top5": 0.2029999941587448,
    "top10": 0.32199999690055847
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04800000041723251,
    "top10": 0.10400000214576721
  },
  "seconds": 248.5532569885254,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-cross-05
```json
{
  "id": "F-nice-cross-05",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 5,
  "training_subjects": [
    1,
    2,
    3,
    4,
    6,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.06199999898672104,
  "selected": {
    "epoch": 5
  },
  "test": {
    "top1": 0.03400000184774399,
    "top5": 0.1469999998807907,
    "top10": 0.25099998712539673
  },
  "shuffled": {
    "top1": 0.004999999888241291,
    "top5": 0.04100000113248825,
    "top10": 0.08900000154972076
  },
  "seconds": 242.8084421157837,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```

## F-nice-cross-06
```json
{
  "id": "F-nice-cross-06",
  "model": "nice",
  "target": "joint",
  "regime": "cross",
  "subject": 6,
  "training_subjects": [
    1,
    2,
    3,
    4,
    5,
    7,
    8,
    9
  ],
  "validation_subject": 10,
  "seed": 42,
  "augment": true,
  "training_n": 100320,
  "test_n": 1000,
  "candidates": 100,
  "chance": {
    "top1": 0.01,
    "top5": 0.05,
    "top10": 0.1
  },
  "validation_top1": 0.0689999982714653,
  "selected": {
    "epoch": 4
  },
  "test": {
    "top1": 0.03400000184774399,
    "top5": 0.13300000131130219,
    "top10": 0.24500000476837158
  },
  "shuffled": {
    "top1": 0.00800000037997961,
    "top5": 0.04600000008940697,
    "top10": 0.10899999737739563
  },
  "seconds": 243.1339509487152,
  "input": "four-repeat averaged, 17 posterior channels, 30ms temporal bins",
  "protocol": "concept zero-shot; fixed 100 validation/100 test concepts; source-only selection for cross-subject"
}
```
