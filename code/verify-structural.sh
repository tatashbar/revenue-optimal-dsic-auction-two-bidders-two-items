#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
(cd lower && python3 -B check_lower.py && python3 -B check_lottery.py)
python3 -B phase/passive.py
python3 -B phase/forced.py
python3 -B phase/passive_independent.py upper/stream.z
echo 'Structural checks passed.'
