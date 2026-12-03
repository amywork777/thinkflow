#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p data
curl -fL --retry 3 https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts/resolve/main/data-000.tar -o data/data-000.tar
printf '%s\n' 'b653d7eaa635f309d7fc1adb2eb69ca0752516fea95307aaa71ac43d5578dad3  data/data-000.tar' | shasum -a 256 -c -
tar -xf data/data-000.tar -C data channels.json concepts.csv dev_eeg.npy dev_labels.csv
# For the extended investigation, opt in to the all-subject training archive.
if [ "${1:-}" = research ]; then
 curl -fL --retry 3 https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts/resolve/main/data-001.tar -o data/data-001.tar
 printf '%s\n' 'e86e488562d3f846a2a1d63f01a4d079093437da005c1b463ff0e6d8acf32dec  data/data-001.tar' | shasum -a 256 -c -
 tar -xf data/data-001.tar -C data
 tar -xf data/data-000.tar -C data images
fi
