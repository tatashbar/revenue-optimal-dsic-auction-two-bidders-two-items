#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B new/margins.py
python3 -B new/low_atom.py upper
python3 -B new/check.py
python3 -B new/audit.py
python3 -B new/check2.py new
echo 'Contact checks passed.'
