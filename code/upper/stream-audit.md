# Independent check of the stream bound

Use `python stream-audit.py stream.z 36` in the directory containing the two files, with Python 3.12.16 and NumPy 2.3.5. No optimizer or floating-point evaluation is needed. This is an independently written program, made as a separate AI-assisted check.

The input has SHA-256 digest `6e7b3567615211b822272f6f8e3989eb37045ba5ce004e686132e4af41e8d2dd`. The two calculations agree on 1474642306458459716476385 / 1679616000000000000000000, whose ceiling on the 10⁻¹⁴ lattice is 0.87796395512931.

The checker integrates each radial normal component over its face by rational arithmetic, then checks the exterior traces and divergence of the interpolant cell by cell. The lower-left cell has divergence 3−N². Other cells have divergence 3. It rebuilds the antisymmetric table by indexing the strict upper triangle, restores the boundary zeros, and tests that the mixed differences sum to zero under simultaneous exchange of coordinates. The array operations for differences use signed 64-bit integers. The input has signed 32-bit entries, so four differences are far inside that range. For N≤1000 the scaled radial terms are bounded by (N+3)·10⁸, and adding stream differences and doubling endpoints also fits. All products for the final integrals and sums use arbitrary-precision Python integers.

The radial ceiling must be an upper estimate for the integrand. The rounded field itself need not pass the divergence test. On the 36-grid, 496 of its 1,296 own-type cells exceed divergence 3. The maximum excess is 60/10⁸. The analytic argument instead applies divergence to the exact radial part. Raising the endpoint scores can only increase revenue bounds because allocations are nonnegative. Ironing a decreasing affine segment then replaces it by its mean, valid against a nondecreasing own allocation on that line. The proof in the note covers these operations and their order.

For two independent scores X,Y uniform on [a,b],[c,d] in doubled integer units, the checker evaluates

    E max(0,X,Y) = E X⁺ + E Y⁺ − ∫₀^∞ Pr[X>t] Pr[Y>t] dt.

When b>a, E X⁺ = ((b⁺)²−(a⁺)²)/(2(b−a)). For the last term use Pr[X>t]=((b−t)⁺−(a−t)⁺)/(b−a). With m=min(u⁺,v⁺) and M=max(u⁺,v⁺), six times the integral from zero to infinity of (u−t)⁺(v−t)⁺ is K(u,v)=m²(3M−m). The joint survival integral therefore equals

    (K(b,d) − K(a,d) − K(b,c) + K(a,c)) / (6(b−a)(d−c)).

If X is a point mass, use a⁺+E(Y−a⁺)⁺. If both scores are constant, take the maximum including zero. The code rounds upward separately on every ordered cell. The final denominator is D·S·N⁴, since there are two items and the scores are in units of 1/(2D). The optional comparison below tests the integration formula against the direct CDF implementation on all 36,100 pairs of closed intervals with endpoints from −8 to 8 and ±2³⁴, including point masses.

```sh
python - <<'PY'
import itertools,runpy
from check_upper import cost
price=runpy.run_path('stream-audit.py')['price']
segments=itertools.combinations_with_replacement([-2**34,*range(-8,9),2**34],2)
for (a,b),(c,d) in itertools.product(segments,repeat=2):
    if price(a,b,c,d)!=cost(a,b,c,d):
        raise ValueError((a,b,c,d))
print('36,100 endpoint checks passed')
PY
```

## Stronger threshold check

Run `python tails.py` in the same directory. This checks 603986813144257826 / 687970713600000000, rounded upward to 0.87792518083180. For each fixed second-coordinate cell pair, rival first-coordinate cell, and trapezoid node, start from the sum of rival scores v floored at zero. For each suffix, the gain from handing that suffix to bidder 1 is summed from right to left as a+b−2v per cell, with a,b the increasing endpoints. Only a single pivot cell can be split. If a<v<b its additional gain is (b−v)²/(b−a), rounded upward. This is twice the area of the triangle above v. The empty suffix, every full-cell suffix, and all such split choices exhaust the possible threshold gains. There is no division by zero at constant endpoints. Take the best suffix, add the baseline, and integrate over the rival cell by 32 subintervals of the trapezoid rule. The one-direction total is 603997082514508422 in the same units. Finally, subtract the absolute difference of the two directions for each unordered pair of distinct second-coordinate cells. This is exactly the total obtained by using the lesser bound for each ordered pair. The note proves why threshold optimization and the trapezoid estimate give valid upper bounds.
