Local prototype: trained contrastive EEG encoder, concept JSON, offline replay, and untested BrainFlow/LSL acquisition.

Top-1: 5.25% vs 0.5% chance; top-5: 12.75% vs 2.5%; top-10: 22% vs 5%. Shuffled-label top-1: 0.5%. 400 test examples, 200 seen concepts, subject 1, four-repeat averages. Three tests pass.

Limitations: lexical rather than pretrained CLIP embeddings; category attributes are metadata; no free-thought, cross-person or consumer-headset validation. No LLM call was made. No publication or remote repository. See README.md for source licensing, reproducibility and split caveats.
