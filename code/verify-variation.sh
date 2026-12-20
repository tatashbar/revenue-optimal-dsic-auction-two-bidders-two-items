#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B gap/bans.py
python3 -B gap/bans_audit.py
python3 -B gap/exact.py
echo 'Variation checks passed.'
