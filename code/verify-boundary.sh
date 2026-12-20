#!/bin/sh
set -eu
cd "$(dirname "$0")/boundary"
python3 -B constants.py
python3 -B pure.py
python3 -B pure_audit.py
echo 'Boundary checks passed.'
