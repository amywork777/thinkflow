#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p data
curl -fL --retry 3 https://huggingface.co/datasets/Emulated-Inc/things-eeg-zero-shot-concepts/resolve/main/data-000.tar -o data/data-000.tar
printf '%s\n' 'b653d7eaa635f309d7fc1adb2eb69ca0752516fea95307aaa71ac43d5578dad3  data/data-000.tar' | shasum -a 256 -c -
tar -xf data/data-000.tar -C data channels.json concepts.csv dev_eeg.npy dev_labels.csv
