#!/bin/sh
set -eu
python3 -B step/check.py
python3 -B step/edge_check.py upper
python3 -B step/test_threshold.py upper
