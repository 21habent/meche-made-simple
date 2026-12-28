#!/bin/bash
# Runs all three steps.
set -e
cd "$(dirname "$0")"
python3 1_voice.py
python3 2_animate.py
bash 3_combine.sh
