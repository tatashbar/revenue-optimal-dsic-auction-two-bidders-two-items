# Source and proof audit for related claims

Review date 19 December 2026. Dates below are the earliest records located and latest versions inspected. An arXiv date means the recorded submission date. A Git commit timestamp does not establish when the repository first became public. The chronology makes no claim of priority.

## Source register

| Source | Earliest record and latest version checked | Content and scope |
|---|---|---|
| [Zihang Yin, *Optimal Multi-Item Auctions and the Cost of Dominant Strategies*](https://arxiv.org/abs/2612.20462v1) | 13 Dec 2026, v1 | Theorem 1 gives an optimal Bayesian mechanism for independent uniform unit-interval additive values with at least two bidders and goods. If κ is the minimizing probability law in the theorem, revenue here is 2(1−∫t² dκ). The theorem optimizes under interim IR and exhibits a mechanism with nonnegative payments and IR on each draw. Theorem 2 gives strict ordering of Bayesian optimum, DSIC supremum and separate sales with reserves of 1/2 under either participation convention. The DSIC optimizer is not identified. |
| [Genta Okada and Sho Mikami, *Revenue-optimal auctions for two additive bidders with two uniformly valued items*](https://arxiv.org/abs/2611.38727v2) | [v1](https://arxiv.org/abs/2611.38727v1) 28 Nov 2026, v2 3 Dec 2026 | On [c,c+1], Theorem 1 of v2 assumes both goods sold almost surely. At any c≥0, splitting is penalized by 1/3 relative to either bundle allocation, with optimum 2c+637/810. Theorem 2 permits withholding when c≥91/15, with a no-sale score of 2c+e where e=(√(4c²+6)−2c)/3. Revenue is 2c+637/810+e³/12+3e⁵/40. Both allow randomized and asymmetric competitors, use pointwise marginal feasibility and measure conditional utility over internal randomness. The latter formula's stated range for computing the auction's revenue, c≥5/4, also excludes c=0. |
| [Okada–Mikami Lean repository](https://github.com/silsilatun/optimal_auction_lean/tree/576557034fe537da0505dbb16c69b743a5622005) | Initial 019b1f47fd5a, head 576557034fe5, both 28 Nov 2026 | The checked source states the **v1** sufficient shift of about 7.93635. It does not certify the new v2 threshold. One branch, main. No releases or issues returned by the GitHub API. |
| [Jiang, Parkes and Wang, EconCS benchmark](https://github.com/aieconcs/econcs-bench/blob/5fe2cb4b4f2d98d6bfdf731ae3e6f5e099c8d434/revenue-optimal-dsic-auction/PROBLEM.md) | 18 Jun 2026 e74fb06ea0b3, clarification 25 Oct 0350a99ac9e1, last path update 9 Nov 5fe2cb4b4f2d. Main head checked f7ce5437e562, 11 Dec | Seeks a proved computation or explicit characterization for **some** continuous product law with multiple bidders and items. Allows additive or unit-demand values, randomized assignments and specifies nonnegative payments. The status says partial and cites the binary case below. A shifted uniform solution bears on that broader challenge even though it does not solve the unshifted instance. One branch, main. No releases or further auction-specific issue identified. |
| [Boyu Liu, Zhengyang Liu and Zihe Wang](https://arxiv.org/abs/2610.11051v2) | 8 Oct 2026, v2 23 Nov 2026 | *Optimal Multi-Item Auctions with I.I.D. Values*, Theorem A gives a deterministic optimum against randomized DSIC, ex-post IR competitors for any bidder and item counts with two-point marginals. A finer grid has more support points. |
| [Yanchen Jiang, David C. Parkes and Tonghan Wang](https://arxiv.org/abs/2606.10112v1) | 8 Jun 2026, v1 | *Duality for Optimal Multi-Item, Multi-Bidder Auction Design*, Theorem 12 gives a continuous upper bound from a grid flow for uniform values. Theorem 14 gives a mesh correction for more general laws. See the checks below. |
| [Hiroyuki Adachi](https://doi.org/10.1016/j.geb.2026.104084) | Crossref DOI created 13 Nov 2026, [institutional announcement](https://www.econ.niigata-u.ac.jp/topics/public/detail/id/154) 19 Nov, GEB 161 (Jan 2027), 104084 | The [publisher preview](https://www.sciencedirect.com/science/article/abs/pii/S0899825626001806) links Theorem 3 on ray monotonicity to a virtual VCG rule and expressly mentions this instance. The full publisher text was inaccessible. The test below concerns the rule specialized by Yin, Appendix F. It rules out that proposed allocation for this problem, without adjudicating any additional hypotheses outside the preview. |

The [Okada author page](https://sites.google.com/view/gentaokada) points to the same arXiv paper. [Yin on RePEc](https://ideas.repec.org/p/arx/papers/2612.20462.html) and [Okada–Mikami on RePEc](https://ideas.repec.org/p/arx/papers/2611.38727.html) are listings of these papers. Searches for Yin and Mikami did not identify reliable personal research pages with different versions. Searches of recent web records, GitHub, Hexagon Math, SSRN, arXiv, RePEc and Zenodo, including follow-ups for proofs, withdrawals, corrections and counterexamples, did not identify a later solution to the unrestricted unshifted question among these leads. Search indexing can miss material. The papers' general optimality statements above are attributed claims. The specific checks below delimit what was reconstructed here.

## Other precedents for passing from grids to mechanisms

- [Gonczarowski and Weinberg](https://arxiv.org/abs/1808.02458v4), first submitted 7 Aug 2018, v4 9 Apr 2021. Appendix A, Theorem 11 promises approximately DSIC learned auctions. Open Problems 2–3 there ask about the value and repair of approximate DSIC more generally over product laws. A result for the present uniform instance does not settle those questions in their full generality.
- [Guo, Huang, Tang and Zhang](https://arxiv.org/abs/1911.11936v2), 27 Nov 2019, v2 26 Jul 2020, pp. 8–9, explain the obstacle to passing from single-bidder discretization to exact DSIC for several bidders.
- [Wang, Jiang and Parkes, GemNet](https://arxiv.org/abs/2406.07428v3), 11 Jun 2024, v3 5 Nov 2024. Theorems 4–6 use margins to certify menu compatibility across the domain. They guarantee incentives for suitably constructed menus, without an optimality theorem for this law.

## A repair to the uniform lifting argument

The identity immediately after Theorem 12 of Jiang, Parkes and Wang attributes an exact shift of virtual values to (24)–(25). Independent spreading at the ends of a flow edge in (24) does not give that identity. In their notation, write w for the upper grid corner of v, Δ for the mesh and α for incoming mass divided by grid mass. Substituting the uniform cell mean in (34) gives, in each coordinate,

    Φ(v) = Φ_grid(w) − (w−v) + α(w) [v−(w−Δ/2)].

For example, consider one coordinate with half the mass at each of 1/2 and 1, sending the top mass to 1/2 and both masses from 1/2 to the sink. At v=1/8 the last term is −1/8. The same issue occurs with other coordinates and bidders held at their grid values.

Here is a direct proof of the uniform bound (33). Draw one independent offset δ in [0,Δ) per bidder-coordinate and keep the entire offset vector fixed over all reports. On the upper grid use allocations x(w−δ) and charge pᵢ(w−δ)+δᵢ·xᵢ(w−δ). The payoff of grid type t from grid report s is exactly that of type t−δᵢ from report s−δᵢ with the rival's shifted report. Thus this grid mechanism is feasible, DSIC and IR. Apply the given finite-grid dual flow to the adjusted payments. Indeed each edge t→s adds a nonnegative IC slack, with edges to the sink adding IR slacks. Conservation cancels the grid payments and leaves the grid virtual welfare. Subtract the adjustment δᵢ·xᵢ from both sides and maximize virtual welfare pointwise over feasible allocations, with each score now Φ_grid,ij(w)−δᵢⱼ. Average over the offsets. Uniformity recovers the continuous law and precisely (33). This synchronizes offsets across each incentive comparison. It gives an upper bound and does not require a continuous implementation of a discrete primal solution.

The vanishing correction in the proof of Theorem 14 uses a fixed positive leakage floor. Conservation alone would not suffice. On k equally likely grid points, send all accumulated mass at every grid point to its immediate predecessor, bottom to sink. The expected normalized incoming mass is (k−1)/2. Multiplication by Δ=1/k leaves a limit of 1/2. The example does not challenge the bound with the correction included. Neither an upper certificate alone nor shrinking its correction furnishes a matching feasible continuum mechanism.

## Testing the inference from ray monotonicity to global incentives

**Counterexample and quantitative refinement.** The starting two-report comparison is due to Yin, Appendix F. Here it is derived directly, then extended to sets of positive volume. Suppress the rival z. A DSIC utility obeys

    u(v) − u(0) = ∫₀¹ v·x(tv) dt

by the envelope identity for a one-dimensional convex function. Substituting w=tv in the uniform integral and integrating t from ‖w‖∞ to 1 gives

    E p = E[φ(v)·x(v)] − u(0),        φ(v) = (3 − ‖v‖∞⁻²) v / 2.

Set φ(0)=0. The integral for the utility difference has a nonnegative integrand, and the score singularity is integrable in two dimensions. Thus assigning each good to a highest positive score gives a relaxed upper bound. Each score with a nonzero corresponding bid increases along rays. For fixed z=(1/5,9/10), direct calculation gives

| Report | First score | Second score |
|---|---:|---:|
| z | 143/810 | 143/180 |
| r=(2/5,4/5) | 23/80 | 23/40 |
| s=(1/2,1/5) | −1/4 | −1/10 |

The rule gives r only the first good and s neither. DSIC would require 1/2 ≤ p(r,z)−p(s,z) ≤ 2/5. No payment or tie rule repairs these strict comparisons.

For a uniform bound on the error, in hundredths of a unit set

    A = [38,46] × [75,85] / 100,
    B = [52,57] × [0,40] / 100,
    W = [8,17] × [90,100] / 100.

For r∈A, s∈B and z∈W, one has s₁−r₁≥3/50. Each winning score exceeds every competing score, including withholding, by at least 3/50 on both profiles. To check this, the factor (3−1/t²)/2 is increasing in t, positive throughout A and W, and negative throughout B. On A and W the second coordinate is maximal. The least first score on A is 0.38×11/18, while the largest first score on W is at most 0.17. The least first score on W exceeds 0.07. Its least second score exceeds 0.79 and the largest second score on A is below 0.69.

Let L be pointwise loss relative to the relaxed maximum. Weak monotonicity at the two reports and ‖r−s‖∞≤1 imply

    ‖x(r,z)−(1,0)‖₁ + ‖x(s,z)‖₁ ≥ 3/50.

Since each unit of the indicated displacement costs at least 3/50 in score, L(r,z)+L(s,z)≥(3/50)². Average independently over A and B and integrate over W. The integral of L over (A∪B)×W is at least (3/50)² min(|A|,|B|)|W|. Swapping bidders and swapping goods give four disjoint copies, as only the W bidder has a coordinate at least 0.90, and that coordinate fixes the good permutation. By IR the total revenue deficit from the ray bound is at least

    4 (3/50)² (0.008)(0.009) = 81/78125000.

Run `python3 check_ray.py` with standard Python (tested under CPython 3.12.16) to verify the rational endpoints, disjointness and volumes. This refinement rules out even asymptotic attainment of the ray bound. It is not an improvement over the best numerical revenue bound.

The argument has the same two-report structure as the last step of Yin's Theorem 2. There, Lemma 1 supplies sets for the **Bayesian** optimal scores and (6) bounds revenue loss below by score loss. Given those ingredients, the weak-monotonicity and integration step proves a strict uniform gap over DSIC competitors. The two score systems are different. The proof above uses no Bayesian optimality assumption.

## Lean audit and reproducible build instructions

Source inspection only. Neither Lean nor Lake was installed. Both commands below for the main targets stopped at `lake: command not found`. The project workspace had roughly 1.3 GiB free before downloads, insufficient to prepare the two toolchains and their Mathlib builds. No transitive axiom list was recomputed. No proof here depends on a successful build.

**Yin.** The [arXiv v1 source](https://arxiv.org/src/2612.20462v1) contains `anc/UniformAuctionVerified.lean`. The SHA-256 of that Lean file was `6a54b5257fd396a98ad4babbc02e0d2fe344b733c28d41f9597677d8af53823e`. Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The manifest fixes transitive versions. In `UniformAuction`, inspected `DirectMechanism`, `UniformResult.independent_uniform_optimal`, `Economics.DSIC`, `ExPostIR`, `attainable`, `bayesian` and `Economics.Discount.strict_order`. Transfers are integrable globally and conditioned on each report. DSIC fixes opponents' reports and integrates the seller's seed. ExPostIR checks each seed. The optimality theorem takes literal counts (2,2). In `strict_order` counts (0,0) represent two buyers and two goods, and `post=true` requires ex-post IR. The optimum in the first theorem is over BIC competitors, while the second compares suprema. There are 205 `#print axioms` calls, including both declarations. A text scan found no explicit proof placeholder, new axiom or native decision tactic. The author's guide reports only `propext`, `Classical.choice` and `Quot.sound`.

With Elan and Git installed, from a fresh directory run

```sh
curl -fsSL https://arxiv.org/src/2612.20462v1 -o yin.tar.gz
tar -xzf yin.tar.gz anc
cd anc
lake exe cache get
lake env lean -j 6 -DwarningAsError=true UniformAuctionVerified.lean
```

**Okada and Mikami.** Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`, MathEconLib `3b1ed649219d36f3d2a4a0806195240cce0b87b1`. The fixed commit's source tree matched the fetched default branch. Inspected Model, Main, Threshold, Optimality and the top-level entry file. `ShiftedAuction.mstar_optimality` invokes `reserve_of_first_slices` with `reserve_floor`, conditional integration and field certificates. `MainTheorem` compares the reserve mechanism against all regular, feasible, DSIC, ex-post IR competitors with measurable rules and integrable expected transfers. Its hypothesis is `criticalShift ≤ c`, where u=√((80/11)²+26 log(800/543)), H=u+3/(2u) and criticalShift=H−3/(H+√(H²−9/2)). This is **not** 91/15. The declaration `mustSell_candidate_revenue` calculates the no-reserve revenue. That calculation alone does not establish complete-sale optimality. The entry point invokes `collectAxioms` and rejects dependencies outside the same three standard axioms. No explicit proof placeholder, new axiom declaration or native decision tactic was found in the project Lean sources. This static check does not inspect every dependency.

```sh
git clone https://github.com/silsilatun/optimal_auction_lean.git
cd optimal_auction_lean
git checkout --detach 576557034fe537da0505dbb16c69b743a5622005
python3 verify.py --prepare
lake build +ShiftedAuction:olean
python3 verify.py
```

The last command is the repository's independent clean rebuild and dependency check. It was not run here.
