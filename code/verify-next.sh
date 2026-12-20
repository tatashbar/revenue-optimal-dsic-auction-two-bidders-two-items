#!/bin/sh
set -eu
python3 -B next/charge_check.py
python3 -B next/atom_check.py
python3 -B next/check.py
