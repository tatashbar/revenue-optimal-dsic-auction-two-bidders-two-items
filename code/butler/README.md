# Independent audit of the two separate results in Butler's Track 2

Audited 19 December 2026. Run from this directory on CPython 3.12.16 with NumPy 2.3.5.

```sh
sha256sum -c SHA256SUMS
python3 -O -B reconstruct.py
```

The second command verifies the stronger rational upper bound twice and reconstructs the numerical content of the weaker formal separation. Only the target function in the original Python verifier is called. Omitted data for other auction models are unnecessary. Its top-level command to check all models is **not** the replay command here.

## Sources and scope

Joe Butler, [v5.0.0](https://github.com/joe-butler-23/auction-bic-dsic-certificates/releases/tag/v5.0.0) released 26 November 2026, [source revision](https://github.com/joe-butler-23/auction-bic-dsic-certificates/tree/5472caf9d3d82526accc6ba0e33ede9ce9c72d38), with the same initial commit date (789e00b85e). The NPZ file, original checker, and lean subdirectory are unmodified copies from this revision, distributed under LICENSE-Butler. Repository SHA-256 hashes matched during retrieval. Only main was returned, with no GitHub issues or pull requests found. Track 1 studies unit demand under a shifted square of a uniform variable and has no such additive conclusion.

Both Track 2 calculations use total revenue for two additive bidders, four independent U[0,1] draws, marginal capacities, and truthful-in-expectation comparisons. DSIC transfers can have either sign. With fixed opponent, replacing payment by payment plus truthful utility at zero preserves all utility comparisons, raises revenue and maintains IR. Indeed own utility is nondecreasing, and the supporting-plane inequality at the origin then gives nonnegative normalized transfers. The normalized rule is bounded, so nonintegrable negative payments cannot help. For completed Lebesgue measurability the zero-type utility on almost all opponent slices is the limit of averages over shrinking corner squares by continuity in own type, and hence is measurable in the completion.

## Independent integral and two modifications

For own type x and opponent z let u be normalized truthful utility, q its almost everywhere gradient. On the own square, coordinate-wise integration by parts gives expected payment equal to the sum of integrals of u over both upper faces minus three times its area integral. Any field w with matching normal traces across cells, lower coordinate traces at most 0, upper traces at least 1 and divergence at most 3 thus gives an upper bound by the integral of q dot w. Indeed the difference is the sum of nonnegative boundary terms and the integral of u times (3 minus divergence). This is slice-wise, with no regularity required in z. Taking the largest of the two virtual scores and zero per item pointwise uses exactly the allocation capacity bound.

Let the opponent cell be (k,l) and the own cell be (i,j), all indices zero based. The first component interpolates from F[k,l,i,j] to F[k,l,i+1,j], divided by D=100000. Swap i,j and k,l for the second good. Swap the bidders' cell pairs for the rival. For M=10 the checker tests the trace and divergence inequalities as integers, then sums **all ordered** pairs of cells. The two scores on one item within a pair are independent uniforms on the intervals between their two endpoints, possibly constant. Integrate one minus the product of their CDFs above zero. On an interval of length h with one-sided endpoint CDF values f,g and r,s the contribution is

    h [1 - (2fr + fs + gr + 2gs)/6].

The breakpoints include 0 and all positive endpoints. This convention handles atoms and equalities. Multiply by 2 for the items and divide by D and M^4. The resulting rational equals the original polygon integral exactly, bounded above by 0.881755613079467687272357.

Two further checks illustrate the residual slack. In all 10,000 cells the divergence deficit s is at least 1/10000. In component j subtract half the integral of s along the j coordinate from the current coordinate to 1, keeping all other coordinates fixed. The new divergence is exactly 3. Right traces stay at 1 and left traces can only decrease. This gives 0.88145459644092 as an upper bound. Wherever a component is decreasing in its own coordinate on a cell, replace it *after integration by parts* by its mean there. The allocation probability is nondecreasing along this axis by two-report IC. Its covariance with the decreasing component is nonpositive, as follows by averaging the products of paired differences. This replacement can only raise the integral against each feasible allocation. The final maximum integral after replacement bounds revenue by 0.88144890968883. Neither modification claims a matching feasible auction.

## Separation data and its continuous interpretation

The independent checker loads integer literals from lean/AuctionSep/CertData.lean. For each bidder divide the square into 36 squares, splitting each by its descending diagonal. Enumerate the 72 closed triangles in (i,j,k) lexicographic order, k=0 below the diagonal and k=1 above, choosing the first containing any boundary report. Each has area 1/72. A[a,b]/18 gives the first-good allocation to own triangle a against rival triangle b. Transpose bidder roles for the rival. Exchange the item coordinates of both reports for the second good. Nonnegativity and the two capacity constraints are checked for every ordered triangle pair. The tie convention does not affect interim means. For the second good one may use the transposed indices of the selected triangles at boundaries.

Let R be the first row sum of the own triangle and S the analogous row sum of its transposed triangle. The interim probabilities are R/1296 and S/1296. At a grid vertex (u/6,v/6) a tariff t/7776 gives scaled utility uR+vS-t. The script sets t using the triangle's right-angle vertex and the certified utility table. It checks equality on all three triangle vertices, weak dominance over every alternative at every vertex, nonnegative utility and t nonnegative. Affinity gives these comparisons at every point, including all ties. Thus truthful reporting maximizes interim utility. For a given report use the ratio of tariff to interim expected reported value, defined as zero when the denominator vanishes, to charge that fraction of the reported value of the realized bundle. The ratio is in [0,1] by the checked inequalities and preserves interim payments for every report. This ensures outcome-wise truthful IR and nonnegative payments, without converting the interim comparisons to dominant strategies. Total revenue is 2 times 248420 divided by 72 times 7776, or 62105/69984.

For the coarser DSIC data the field is own type minus the interpolated a1 and a2 arrays divided by 1920, with zero array values appended at the upper faces of the four-grid. The arrays are nonnegative and the divergence test is the same as before. For a fixed pair of cells the max of two affine scores and zero is convex along each of the two active coordinates. Applying the secant bound separately to each on four equal subdivisions gives tensor weights (1,2,2,2,1)/8 for each variable. The summed numerator 111565296 divided by 4^4 times 8^2 times 4 times 1920 gives 2324277/2621440. The independent CDF computation on this same field gives a tighter upper bound of 0.88483179816205. The formal separation and the finer ten-grid certificate are distinct results.

## Lean source audit and build limits

The source statement AuctionSep.main_theorem_equal_ex_post_ir uses Problem.lean. IsFeasible includes joint integrability of allocation and transfer maps. IsBIC includes slice integrability for every own report. IsDSIC quantifies over all reports and both true types. The formal DSIC bound allows ex-post or interim IR. The arithmetic reconstruction above uses ex-post IR.

EqualExPostIR imports Solution, which imports Problem, BICWitness and DSICBound. The last two use CertData and MeasureLemmas. The local source scan found no proof tokens sorry, admit, native_decide or new axiom declarations outside comments. The original logs dated 24 November report standard axioms propext, Classical.choice and Quot.sound and a nanoda check of 43,445 declarations. These are upstream log claims. The local build attempt failed because lake and Lean were unavailable. No successful kernel replay is claimed. To retry with Lean 4.36.0 and the included Mathlib lockfile (fc4f59e577feb1a4956671bc04ac18aaaf8cd842) in a network-enabled development environment, use

```sh
cd lean
lake exe cache get
lake build AuctionSep.EqualExPostIR
lake env leanchecker --fresh AuctionSep.EqualExPostIR
printf 'import AuctionSep.EqualExPostIR\n#print axioms AuctionSep.main_theorem_equal_ex_post_ir\n' | lake env lean --stdin
```
