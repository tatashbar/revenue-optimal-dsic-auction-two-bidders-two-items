#!/bin/sh
# From the extracted directory run sh verify.sh or sh verify.sh full.
set -eu
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 -c 'import sys; print(sys.version); assert __debug__'
(cd grid && python3 -B check.py)
python3 -B grid/transfer.py
(
cd lower
python3 -B check_lower.py
python3 -B check_patch.py
python3 -B profile.py
python3 -B menu_test.py
python3 -B auction.py
python3 -B direct_patch.py
)
python3 -B audit/check_ray.py
(
cd upper
python3 -B check_upper.py
python3 -B threshold.py
for name in path path-audit; do
    g++ -O3 -std=c++17 -fPIC -shared "$name.cpp" -o "$name.so"
    python3 -B "$name.py" 64
done
python3 -B path-small.py
rm path.so path-audit.so
)
(
cd fang
python3 -I -B independent.py
python3 -B audit.py fangrepo
python3 -I -B upper.py fangrepo
)
if [ "${1:-}" = full ]; then
    (cd lower && python3 -B vertical.py && python3 -B patch-direct.py && python3 -B profile-direct.py)
    (
    cd upper
    python3 -B stream-audit.py stream.z 36
    python3 -B second.py stream.z
    python3 -B tails.py
    python3 -B second_threshold.py stream.z
    python3 -B diagnose.py
    )
    (
    cd butler
    sha256sum -c SHA256SUMS
    python3 -O -B reconstruct.py
    cd atashbar
    python3 -B programs_A/verify_lower.py programs_A/cert_lower_env32.json
    python3 -B hulls.py
    python3 -B programs_A/verify_rt1.py programs_A/cert_upper_rt1_N64.json
    )
fi
echo 'Requested checks passed.'
