#!/bin/sh
set -eu
unset PYTHONOPTIMIZE
python3 -B research/exact.py
python3 -B research/check58.py upper
python3 -B research/corner_check.py upper
