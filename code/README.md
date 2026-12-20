# Programs and certificates

This folder holds the programs, input data and certificates of the paper *A Revenue-Optimal DSIC Auction for Two Bidders and Two Items with Independent Uniform Values: An Exact Limit Construction and Certified Revenue Bounds* (`../paper/revenue_optimal_dsic_auction.pdf`). Section numbers below are those of the paper. The two bidders have four independent uniform values in [0,1], additive values and quasilinear preferences. The seller may withhold either item. Incentive comparisons fix the opponent's report and average only the mechanism's lottery.

## What the programs check

1. Sections 2 to 4 of the paper define a Borel optimal auction at every profile and prove equality with a convergent rational series. That proof uses no program. The programs in `grid/` check the small finite certificates (grid sizes one to four) and evaluate the finite transfer of Section 4.4.
2. Sections 5 and 6 give an executable deterministic lower bound. The rational interpolation earns 0.87697648305164247250... and is strictly improvable (Section 14). The programs in `lower/` compute its revenue exactly and test the menu at many reports.
3. Section 7 proves the upper bound 154619366160837650896 / 176120502681600000000 from the integer array `upper/stream.z` and a monotonicity argument. The programs in `upper/` recompute it in integer arithmetic.
4. Sections 9 to 17 (new in version 1.1) give structural results on optimal auctions. Most of them use no program. The programs in `phase/` compute the exact integer bounds behind Theorem 8 and the localized sale constraint of Section 11 from `upper/stream.z`, and `lower/check_lottery.py` checks the lottery variation of Section 14.
5. Sections 18 to 20 (new in version 1.2) give necessary conditions on a hypothetical deterministic optimum at the boundary cases of Theorem 21. Most of them use no program. The programs in `boundary/` check the rational constants and evaluate the integer certificate of Proposition 25 from the witness `boundary/pure.z`; the certificate excludes an early switch to separate menus only and is not a bound on the optimal revenue.

## How to run

Run from this folder (`code/`). The replay recorded in `replay.txt` used x86-64 Linux, CPython 3.12.16, GNU g++ 14.2.0, a POSIX shell and GNU coreutils. A writable directory is needed to compile temporary shared libraries. Run one replay at a time. No solver or network is needed for the default checks.

~~~sh
sha256sum -c SHA256SUMS
sh verify.sh
~~~

The default run uses the Python standard library and a C++17 compiler. It checks the small finite certificates, evaluates the finite transfer, recomputes the deterministic revenue, exercises nonlocal deviations, recomputes three upper certificates, cross-checks two path recursions, tests tiny arrays by enumeration, and runs the independent Fang calculations. The two joint upper lines should both be

~~~
64 154619366160837650896 176120502681600000000 87791803797181
~~~

**Third-party code.** The default run calls `fang/audit.py fangrepo`, which imports `mechanism.py` from Fang's repository snapshot (`fang/fangrepo/certificate/reserve_parameter/`) to compare menus; `fang/upper.py fangrepo` reads data files of the snapshot. The full run calls `butler/reconstruct.py`, which imports Butler's checker `butler/verify_all_certificates.py`, and runs scripts in `butler/atashbar/` that come from the author's earlier repository. See `../THIRD_PARTY.md`.

For the expanded run use a Python environment with the packages in `requirements.txt`. SciPy is only needed for optional discovery.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
sh verify.sh full
~~~

The expanded run includes a second exact integration of the interpolated menu, more field checks, Butler's target calculation and reconstruction, and the Bayesian checks of the author's earlier text with an additional hull test. See `replay.txt` for captured output. Runtimes can vary. The final line should say "Requested checks passed." Assertions remain on except for the separate Butler run, which uses explicit error checks and also passed without -O. The much longer upstream Fang driver and the memory-intensive stream computation of the earlier text are separate commands below.

### Checks of the structural results (version 1.1)

Run from this folder:

~~~sh
sh verify-structural.sh
~~~

It runs `lower/check_lower.py`, `lower/check_lottery.py`, `phase/passive.py`, `phase/forced.py` and `phase/passive_independent.py upper/stream.z`. The first four Python steps use only the Python standard library; `phase/passive_independent.py` needs NumPy (the reference run used CPython 3.12.16 and NumPy 2.3.5). The two exclusion computations must both print `2471232742860947496173 / 2817928042905600000000`, the localized sale test must print `851475717617948881703` for the deleted score saving, and the last line is `Structural checks passed.` The reference output is `structural-replay.txt`. None of these programs imports code from `fang/fangrepo/` or `butler/`. `lower/check_lottery.py` imports the package's module `profile`, a name the Python standard library also uses, so it must be run from inside `lower/` and without Python's isolated mode (`-I`, `-P` or `PYTHONSAFEPATH`); `verify-structural.sh` does this.

### Checks of the boundary results (version 1.2)

Run from this folder:

~~~sh
sh verify-boundary.sh
~~~

It runs `boundary/constants.py`, `boundary/pure.py` and `boundary/pure_audit.py`, which use only the Python standard library (Python 3.11 or 3.12; about two minutes in all; on Windows the output has CR LF line ends). The witness `boundary/pure.z` (9,241,307 bytes) holds two streams of 35 x 35 x 36 x 36 signed 32-bit little-endian integers, compressed by zlib. The two integer checkers must both print the numerators `14722832959041787726772` and `14734029931794726089849` and the total `29456862890836513816621 / 33592320000000000000000`, and the last line is `Boundary checks passed.` The reference output is `boundary-replay.txt`. In that output, the two lines labelled "twice the lower bound on the gain per unit" give the endpoint differences of Section 18 (gain minus the cost bound, doubled). None of these programs imports code from `fang/fangrepo/` or `butler/`.

## Try the auctions

From this folder, evaluate the deterministic lower menu of Section 5 with rational inputs. Each returned triple gives the two item indicators and the price, in bidder order.

~~~sh
(cd lower && python3 -B - <<'PY'
from auction import auction
print(auction(('0.56','0.46'), ('0.678','0.1')))
PY
)
~~~

The following evaluates the *first finite smoothed projection* of Section 4.4. It returns marginal probabilities and expected payments, then realizes them with two given draws. Independent continuous uniforms on [0,1) are required for the lottery. The fixed draws below illustrate just one outcome.

~~~sh
(cd grid && python3 -B - <<'PY'
from transfer import build, realize
v, z = ('0.56','0.46'), ('0.678','0.1')
rule = build('grid4.json', L='1/2')
rows = rule(v,z)
print(rows)
print(realize(v,z,rows,('0.2','0.7')))
PY
)
~~~

The small grid files carry certificates for both the LP optimum and a projection at floor 5/6. The grid of size four gives the first nonconstant grid of the stated series. The auxiliary grids of sizes two and three illustrate the definitions. Run `grid/check.py` inside `grid` before using a stored witness. See `grid/README.md` for the exact small solver. For general levels the revenue floor changes as stated in Section 4.1. The paper gives finite rational enumeration rules for all levels. No numerical extrapolation is used.

## Contents and other replays

| Path | Purpose |
|---|---|
| grid/ | Small certificates, exact checker, finite transfer by polygon clipping, optional discovery scripts |
| lower/ | Menu constants, evaluation, exact integration and alternative strip proofs in vertical-audit.md and profile-direct.md |
| upper/ | The input stream.z, integer verifiers and two C++ recursions. See stream-audit.md and path-README.md |
| audit/ | Alternative proof of the grid upper bound, failed ray rule, proof audit and Lean inspection |
| fang/ | Independent integration, comparison code, mathematical replay log, attribution in AUDIT.md and NOTICE.md, and the pinned source snapshot fangrepo/ |
| butler/ | Track 2 input and original checker, independent reconstruction, original Lean project and upstream logs; NOTICE.md |
| phase/ | Exact integer checks of Section 11: the exclusion bound computed in two ways (`passive.py`, `passive_independent.py`) and the localized sale test (`forced.py`) |
| boundary/ | Section 18: rational constants (`constants.py`) and the integer certificate of Proposition 25 computed in two ways (`pure.py`, `pure_audit.py`) from the witness `pure.z` |
| butler/atashbar/ | Certificates and verification scripts of the author's earlier text on the Bayesian and DSIC claims |

The folder includes the inputs used in the numerical proofs. The SHA-256 digest of upper/stream.z is 6e7b3567615211b822272f6f8e3989eb37045ba5ce004e686132e4af41e8d2dd. The signed field was found with floating-point optimization. Its validity follows from exact checks on the frozen array and the proof in Section 7. To repeat the search in a fresh scratch copy of upper, with no iron36.npy present, use

~~~sh
g++ -O3 -std=c++17 -fPIC -shared iron.cpp -o iron.so
OPENBLAS_NUM_THREADS=1 python3 iron.py 36
python3 encode.py 36
~~~

The encoder writes stream.z. Search trajectories can vary with hardware and libraries. Keep the original data for verification. The discovery scripts lower/discover.py and grid/recover4.py likewise propose parameters or witnesses only.

The following separate upstream replays were run. Both execute code that is not part of this paper's programs: the first runs Fang's own driver, the second a program of the author's earlier repository. The first can take many minutes and the second uses several GB of RAM. Run them from this folder in the Python environment above. The second writes stream_bound.json in programs_B, so use a scratch copy to keep the tree unchanged.

~~~sh
(cd fang/fangrepo && python3 -E -s -B -X utf8 verification/reproduce_all.py --checks math)
(cd butler/atashbar/programs_B && python3 -B stream_check.py cert 60000)
~~~

The first result is recorded in fang/math.log. Fang's own compiled manuscript PDF is the only file in that upstream digest manifest omitted here. Its TeX source is present. The method-specific caveats are in fang/AUDIT.md. Butler's independent integral and Lean data checks are explained in butler/README.md. The flow table of the earlier text was not regenerated. The max-flow argument in Appendix B replaces that step. Original software and data retain their respective licences and attribution files.

Lean and Lake were unavailable locally. Upstream axiom reports and source inspection are identified separately from local arithmetic. Commands, external revisions, lockfiles or source identifiers for the formalization checks are recorded in butler/README.md and audit/audit.md. No part of the exact limit proof requires an upstream Lean claim.
