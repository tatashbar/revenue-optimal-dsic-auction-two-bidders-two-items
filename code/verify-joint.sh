#!/bin/sh
set -eu
unset PYTHONOPTIMIZE
python3 -B joint/check_diagonal.py
python3 -B joint/audit_gap.py
python3 -B joint/check_switch.py
