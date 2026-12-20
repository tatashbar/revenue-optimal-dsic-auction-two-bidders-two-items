# Fang benchmark audit, 19 December 2026

## Reproduce the new independent calculations

Run these commands inside this directory with CPython 3.12.16 and assertions enabled. They use only the standard library. No network access or upstream checkout is needed.

```sh
python -I -B independent.py
python -B audit.py
python -I -B upper.py
python -I -B ../lower/direct_patch.py
```

* **Revenue proof.** The first command integrates the seed and transformed mechanisms on the actual own-type square. It certifies all quadrature moments and all accepted strip orderings using rational arithmetic. It bounds discarded strips by their area times a uniform payment bound. See the technical note for the reduction to these computations. The transformed value is in [0.8765143484197072913641092909, 0.8765143484197072913641092910]. The upper endpoint here bounds only this mechanism. The calculation imports no published face moments.
* **Adversarial cross-check.** The second command reconstructs each menu, intersects every option's dominance half-planes with the actual square, checks total area one and compares the resulting payment integral to the conditional formula. It compares unclipped menu prices with the clipped formula and includes actual lottery cells. The 1,650 cases cover both reserve choices, axes, price clipping, fee and inverse knots, and randomized rational reports. The comparison uses the same rational surrogate for the single-buyer price on both sides. The integration proof separately bounds that surrogate error. This test cannot prove the continuum claims.
* **Upper arithmetic.** The third command assembles the seven terms from the extracted components and checks the final rational enclosure. The lower and upper endpoints of the displayed interval enclose Fang's rational certificate value. They do not enclose the optimum. This arithmetic check assumes each input bound. The separate upstream replay performs the numerical work behind those bounds.
* **Independent verification of the reciprocal prices.** The fourth command evaluates both deterministic variants from their raw prices. It does not import the other integration programs or use their formulas for the gain. The conditional revenue cubic is expanded, and all price comparisons are partitioned directly. Outside the range d < t < T, all comparisons are affine, so the program cuts at all vertical lines and all intersections of the other lines in the ordered opposing square. On d < t < T the only nonlinear boundary is z = G(t−q). It lies strictly below z = h(A), where P = A, B = C−t+q, C = max(z,G(t−q)). The program uses only those two polynomial pieces below h(A) and the line arrangement above h(A). Interpolating in the low coordinate and multiplying by the width gives degree at most three in the interpolation variable and eight in the high coordinate. Both open quadrature rules are checked on monomials. The resulting exact revenues and increment agree with the independent gain calculation. For an additional stress test keep the triangular height E = 0.0106 and vary only its width. The gain is 4E(αW − βW²), where α = L(−D − E/3) and β = q(c−L)/2 − qE/8 + E²/40 > 0. The code tests W = α/(2β) by the direct integral and checks the gain exactly. It earns more than the original triangular width, with revenue between 0.87697648286052138404 and 0.87697648286052138405. This last test concerns triangular schedules only.

## Reproduce the published computations

The source is Jiarui Fang's [pinned GitHub revision](https://github.com/Baymax-ray/two-bidder-two-item-dsic-certificates/tree/fb8a1222446c0543bd9f875b142ccbc32c3c1833). Selected numeric data in components.json are from the indicated paths, with field names and original file checksums. They are redistributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), rearranged for the separate checker. The source repository also contains the software license and manuscript. The archive includes the source snapshot under fangrepo, except for the upstream compiled PDF. Original licensing and attribution are preserved.

With a local checkout available in a subdirectory called fangrepo, run the following. The external software requires NumPy. This audit used CPython 3.12.16 and NumPy 2.3.5. The author's recorded environment is Python 3.10.16 and NumPy 2.0.1. Preserve LF file endings and leave optimization off.

```sh
python -B audit.py fangrepo
python -I -B upper.py fangrepo
cd fangrepo
python -E -s -B -X utf8 verification/reproduce_all.py --checks math
```

The first two commands also compare program inputs with the author's source and data. A fresh checkout can be obtained with the following commands, from the folder containing this audit.

```sh
git clone https://github.com/Baymax-ray/two-bidder-two-item-dsic-certificates.git fangrepo
git -C fangrepo checkout --detach fb8a1222446c0543bd9f875b142ccbc32c3c1833
```

Individual published entry points from the repository root are

```sh
python -E -s -B -X utf8 certificate/coordinated_primal_dual/verify_coordinated.py
python -E -s -B -X utf8 certificate/v5_primal_dual/verify_v5.py
python -E -s -B -X utf8 certificate/reserve_parameter/verify_reserve.py
python -E -s -B -X utf8 certificate/reserve_parameter/check_implementation.py
```

Use the staged V5 wrapper for the face computation. Invoking its internal face integrator directly in the flat archive misses a predecessor path. The wrapper restores the original directory layout in a temporary location and passed that check.

## What was verified

* The 478 non-PDF entries in the release SHA256SUMS matched their listed hashes. SHA256SUMS itself had SHA-256 3805905d5beceb77cab13d540b158201455c5623d930cf4dd940be05d6692937. The upstream compiled manuscript was omitted. The TeX source was inspected. No clean build or release-file consistency claim is made for the upstream manuscript.
* The parameter certificate passed. It returned the original revenue enclosure [0.876514341027067549900397423113, 0.876514355424052828335888359874] and the upper enclosure for the entire fixed-seed reserve family, 0.876514355426451214417070256420. Neither upper endpoint is an unrestricted revenue ceiling. The author's implementation checks passed for 328 profiles, 1,968 deviations and 16 witness vertices.
* All thirteen V5 mathematical entry points and final exact assembly passed. They cover the source face integrals, the second face computation, master and paired box certificates, support replacement and the depth 20/20/26 integration remainder. The intermediate V5 reserve is 1/100. The final separate reserve package changes it to 83/10000. The upper certificate is unchanged. The V5 log excerpt retains the reported status and exact upper value.
* The polygon cross-check also compared all six source menu branches with the reconstructed rows and passed. The upper component checksum comparison and arithmetic passed.
* The complete upstream math driver returned MATHEMATICAL_REPRODUCTION_PASS, including the 46-entry coordinated predecessor package and both full upper traversals. See math.log. The same V5 and reserve tasks also passed separately.

The published upper certificate applies to the unrestricted randomized model with utility averaged over the mechanism’s lottery at each fixed report profile. It assumes the analytic support and incentive identities in the manuscript. In particular, the opposing-excess tree relies on IEEE binary64 operations with outward nextafter steps. Replaying the same tree and the author's audit does not constitute a second independently coded exhaustive tree or a formal proof of those identities. The new lower certificate does not depend on any of the upper calculations.
