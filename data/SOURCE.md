---
license: cc-by-4.0
pretty_name: "THINGS-EEG2 training EEG with THINGSplus CC0 photos, re-split by concept"
tags:
- neuroscience
- eeg
- vision
---

# THINGS-EEG2 training EEG with THINGSplus CC0 photos, re-split by concept

This repository is a mirror for reproducible builds: it holds the files produced once from the published originals listed below by the processing described here, so that later builds get exactly the same bytes (`SHA256SUMS` gives the SHA-256 of each file). Please cite and credit the original authors.

## Contents

Uncompressed tar files (`data-*.tar`) that unpack to:

- `train_eeg.npy`: float16 `[10 subjects, n, 4 repeats, 17 channels, 100 samples]`, the preprocessed THINGS-EEG2
  training recordings of the 1,254 train concepts; `train_images.csv` gives each row's concept and photo number;
- `dev_eeg.npy`, `test_eeg.npy`: float16 `[10, n, 17, 100]`, each photo's four repeats averaged, for 200 dev and
  200 test concepts, in an order set by a hash of each trial's bytes; `dev_labels.csv` gives the dev concepts
  (the test concepts are not included);
- `concepts.csv`: concept, split, word, THINGS category and definition; `images/<concept>.jpg`: one THINGSplus
  CC0 photo per concept, unchanged; `channels.json`: channel names and sample times.

Total: 2.90 GB. Check a download with `sha256sum -c SHA256SUMS`.

| file | bytes | sha256 |
|---|---|---|
| `data-000.tar` | 1,189,478,400 | `b653d7eaa635f309d7fc1adb2eb69ca0752516fea95307aaa71ac43d5578dad3` |
| `data-001.tar` | 1,705,656,320 | `e86e488562d3f846a2a1d63f01a4d079093437da005c1b463ff0e6d8acf32dec` |

## Source

- **THINGS-EEG2**: A. T. Gifford, K. Dwivedi, G. Roig and R. M. Cichy, "A large and rich EEG dataset for modeling
  human visual object recognition", *NeuroImage* 264, 119754 (2022), https://doi.org/10.1016/j.neuroimage.2022.119754.
  Data: https://osf.io/3jk45/ (preprocessed EEG, CC BY 4.0).
- **THINGSplus**: L. M. Stoinski, J. Perkuhn and M. N. Hebart, "THINGSplus: New norms and metadata for the THINGS
  database of 1854 object concepts and 26,107 natural object images", *Behavior Research Methods* 56, 1583-1603
  (2024), https://doi.org/10.3758/s13428-023-02110-8. CC0 photos: https://osf.io/jum2f/ (CC0 1.0).
- **THINGS concept metadata**: M. N. Hebart et al., "THINGS: A database of 1,854 object concepts and more than
  26,000 naturalistic object images", *PLoS ONE* 14(10), e0223792 (2019), https://osf.io/jum2f/ (CC BY).

## Licence

The EEG data and concept metadata are under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/); the photos are CC0 1.0 (public domain
dedication). These derived files are shared under CC BY 4.0, the photos remaining CC0.

**Attribution:** THINGS-EEG2 by Gifford et al. (CC BY 4.0); THINGSplus CC0 photos by Stoinski, Perkuhn and Hebart (CC0); THINGS metadata by Hebart et al. (CC BY). Re-split, averaged and stored as float16.

No endorsement by the original authors is implied.
