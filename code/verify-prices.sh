#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B pivot/half_check.py upper
python3 -B pivot/check_bundle.py
python3 -B pivot/corners.py
echo 'Price checks passed.'
