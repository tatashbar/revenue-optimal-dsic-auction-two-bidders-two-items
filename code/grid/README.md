# Exact finite grid checks

The solver and verifier use CPython 3.12.16 and its standard library only. From this directory run

```sh
python3 check.py
python3 solve.py 1 2 3
python3 check.py
```

The first command checks all stored witnesses. The second regenerates the small cases. To solve a different size, pass its integer side length as an argument. The code prioritizes exact arithmetic over speed. Cost grows rapidly with side length. The finite examples serve as checks on the definitions, and no step of the convergence proof relies on their values.

For each side length n, the program computes maximum uniform-grid revenue and the minimum expected sum of the two bidders' squared allocations and squared utilities subject to revenue at least 5/6. Here squared allocation means the sum of squares of its coordinates. This threshold is the separate-sale guarantee used at coarse scales. It can be replaced by another rational threshold in the solver and checker. The small sizes include auxiliary grids outside the subsequence used in the theorem.

The solver identifies variables under bidder and item permutations. Averaging an arbitrary feasible auction over these symmetries preserves revenue and weakly reduces its squared norm by convexity. Thus the reduced problem gives the exact unrestricted value of each finite objective. The model stores grid indices from 1 to n. Utilities and allocations are in actual units, so the revenue numerator equals n^5 times the average payment. The quadratic objective checked for stationarity is half of n^4 times the displayed expected squared norm.

For the linear objective, solve.py uses a rational simplex dictionary with Bland's rule. For projection it uses an active set of linearly independent inequality normals and solves for the Lagrange multipliers of the minimum-norm point. Each JSON witness contains the shared variable ordering, both feasible primal vectors, and the nonzero multipliers with their corresponding rows. Each row represents an inequality a·y ≤ b. All fractional quantities are strings of integer ratios or integers.

The independent check.py reconstructs the full constraints for both bidders before identifying symmetric variables. It checks primal feasibility, nonnegativity of all dual multipliers, membership and tightness of the listed rows, and that the weighted sum of their normals equals the gradient of the maximized objective. The objectives are linear revenue and the negative half squared norm, both concave. These identities prove global optimality by the supporting-plane inequality. The checker imports no solver code.

The n=4 certificate was also produced with the optional recover4.py discovery script, using Python 3.12.16 and scipy==1.17.0. The script uses floating point only to propose rational primal and dual candidates for the revenue maximum. The minimum-norm step uses the same exact arithmetic as solve.py. Run python3 check.py grid4.json to check all claims with exact arithmetic. The LP can have different witnesses with identical revenue.
