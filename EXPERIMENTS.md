# Thinkflow experiment log

## B001 — lexical baseline (completed)
Subject 1; 200 seen concepts; 1200/400/400 train/validation/test examples. Four-repeat averages. Seed 42. Top-1 5.25% (chance 0.5%), top-5 12.75% (2.5%), top-10 22% (5%). Shuffled-label top-1 0.5%. No zero-shot claim. macOS BLAS emitted spurious warnings with finite outputs; explicit einsum reproduced metrics without warnings. Three tests passed.

## Investigation protocol
Run heavy jobs sequentially. Use validation only for model selection. Record all attempted runs, including failures. Keep final held-out concept results separate from exploratory seen-concept results. Cross-subject evaluation must exclude the target participant from training and normalization. Report participant-level results, candidate counts, repeat averaging and chance. Never compare different candidate pools as equivalent.

## P001 — expanded data preparation (completed)
Verified data-001.tar SHA-256 e86e488562d3f846a2a1d63f01a4d079093437da005c1b463ff0e6d8acf32dec. Prepared all 10 participants: 12,540 training photos × 4 repeats each, and 2,000 dev photo averages each. The mirror's unlabeled final test partition is unused. Froze protocol.json before embedding experiments: 1,254 train concepts, 100 validation concepts, 100 final test concepts (seed 2026). Evaluation is 100-way concept retrieval, not the standard 200-image benchmark. The baseline's 200 concepts have already been explored, so this split is internal held-out evaluation, not an untouched external benchmark. Representative CC0 photos are concept targets, not exact viewed stimuli.

## Publication
Public history deliberately excludes EEG samples and binary model artifacts following automatic approval review. These remain local and reproducible from the licensed download. No tweets or other posts.
