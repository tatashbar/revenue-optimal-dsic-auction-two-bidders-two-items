# Independent revenue check for the deterministic auction

Run `python vertical.py` in the directory containing the script (tested with Python 3.12.16 and SymPy 1.14.0). All inputs are in the script. SymPy integrates polynomials over rational coefficients. The decimal printout is for orientation. The check tests the exact fraction. This is an independently written program, made as a separate AI-assisted check, with no external peer review.

## Conditional revenue

Write t for the rival's larger coordinate, r for the smaller, and z=t+r. The triangle 0≤r≤t≤1 has multiplicity two for orientations and another factor two for bidders. The conditional uniform prior gives each demand polygon its ordinary area. For integration only, cap singleton prices P,B at 1. A price above 1 cannot yield positive singleton utility, and the cap can affect ties only on null sets. For 0≤P,B≤1 and max(P,B)≤C≤P+B, the no-sale set is the P by B rectangle minus a right triangle of leg P+B−C. The two singleton areas are (1−P)(C−P) and (1−B)(C−B). For example, a buyer who values the first item above P and the second below C−P prefers the first to empty and to the bundle. The second singleton gives nonpositive utility since C−P≤B. The converse holds apart from ties. Charge C on every nonempty outcome and subtract each singleton's discount C−P or C−B on its rectangle. This gives the polynomial integrated by the script.

## Vertical slices

The script uses q, c, d, A, b=A+c, b0, e=1−q, K=κ, t0=K+q, k=t−q, and C0=5/6+3k²/4. The pertinent inequalities are 0<q<c<K<d<t0<A<e<b0<1<b<2d, d+q<1, C0(t0)=t0+c and C0(A)<b. The following domains share only boundaries, which do not change the integral.

* **Free.** For 0≤t≤d, take 0≤r≤min(t,b−t). Split at t=b0/2 and b/2 and then at r=b0−t whenever inside. P=B=A and C=max(b0,z), between A and b<2A.
* **Constrained.** For d≤t≤A, take 0≤r≤b−t. The larger of C0 and t+c is M=C0 up to t0 and M=t+c afterwards, because C0−k is decreasing on c≤k≤A−q and equals d at K. Both are at most b, so split at r=M−t, between c and b−t. Then C=max(M,z), P=A, and B=C−k is between d and A. The discount P+B−C is A−k>0.
* **Base 1.** For A≤t≤1, 0≤r≤c the pivot term is t−A, so P=t, B=d, C=t+c. Here P+B−C=q.
* **Base 2.** The remainder is r≥c and z≥b. Its pivot term is z−b, so C=z. Before capping at 1, P equals z−c for r≤d and t+q otherwise. Likewise B equals z−c for t≤d and r+q otherwise. These prices are at most z and at least t and r respectively. Capping preserves those lower bounds, hence P+B≥C. For b/2≤t≤d use r from b−t to t. For t≥d, the portion r≤d starts at max(c,b−t), with a change at A. Split at r=1+c−t only for t≥e, when P reaches 1 within this portion. The portion d≤r≤t uses t=e and r=e as clipping lines. These are the eight strips in the last group of the script.

The script computes a polynomial antiderivative in r, substitutes the two bounds, then integrates the resulting polynomial in t. The total agrees as a rational number with the independent interpolation calculation. Feasibility and DSIC at exceptional profiles require the analytic tie proof in the note.

## Independent check of the final price modification

Run `python patch-direct.py` alongside `vertical.py`. It returns the preceding result plus 421627497535341829207 / 300000000000000000000000000, giving about 0.87697648249641475692. The low-rival change is integrated using the original and modified demand areas on A≤t≤A+W, 0≤r≤L.

For the other change, change variables directly in the two-dimensional integral over rival reports. For one physical item use u for its rival value and now t=π(z) for the inverse of the revised price floor on the affected range. Thus z=t+c−e(t), dz/dt=1+E/W and A≤t≤A+W. Put p=max(A,z−c), with a switch at t=A+EW/(E+W). The singleton price changes only when p−q≤u≤t. The other rival value is z−u, at most d because u≥p−q and at least c−E>L. Also u≥A−q>L. The modified low-rival bundle formula is therefore inactive. For u≤d the menu has both rival values at most d and bundle price z. For u>d the bundle price is max(z,u+c), since G(u−q) is below z up to u=κ+q and below u+c afterwards. Here the latter check need only go up to A+W.

Read the four strips in the script in order, with endpoints p−q, t−q, z−c, p, t. Their order follows from 0≤e(t)<q and t≥A. The old singleton price on this range is max(p,u), and the new price is min(t,u+q). The other singleton's price cancels in this revenue difference by expansion of the demand formula. The two singleton changes thus add even when their regions overlap. The script integrates polynomial differences with respect to u and then t, including the Jacobian. The factor four covers the two bidders and, for this second calculation, the two physical items.
