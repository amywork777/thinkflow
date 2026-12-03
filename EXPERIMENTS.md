# Thinkflow experiment log

## B001 — lexical baseline (completed)
Subject 1; 200 seen concepts; 1200/400/400 train/validation/test examples. Four-repeat averages. Seed 42. Top-1 5.25% (chance 0.5%), top-5 12.75% (2.5%), top-10 22% (5%). Shuffled-label top-1 0.5%. No zero-shot claim. macOS BLAS emitted spurious warnings with finite outputs; explicit einsum reproduced metrics without warnings. Three tests passed.

## Investigation protocol
Run heavy jobs sequentially. Use validation only for model selection. Record all attempted runs, including failures. Keep final held-out concept results separate from exploratory seen-concept results. Cross-subject evaluation must exclude the target participant from training and normalization. Report participant-level results, candidate counts, repeat averaging and chance. Never compare different candidate pools as equivalent.
