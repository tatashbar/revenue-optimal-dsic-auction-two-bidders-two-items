# Changes

## Version 1.2 (20 December 2026)

Not yet peer reviewed.

- **Text.** Version 1.2 adds Sections 18 to 20: Theorem 22, Propositions 23 to 25 and 27 and Lemma 26 on the boundary cases of Theorem 21 (for a deterministic auction that attains the unrestricted optimum with prices at least the rival's values: the lowest single-good price is exactly 1/2, and a switch to separate prices at a threshold strictly between 5/6 and 1), Propositions 28 to 35 on which price assumptions can be removed, and an audit of these proofs. These are necessary conditions; no existence of such an auction is claimed, except for Propositions 28 and 29, which need only optimality among deterministic auctions. Equations (28) to (33) are new. In the abstract one sentence was added and the clause that each bidder must sometimes gain and sometimes lose when the rival's values rise was moved out (it remains in the introduction). Nothing of versions 1.0 and 1.1 was renumbered; "How this work was carried out" is now Section 21. In Section 17 two sentences were reworded to point to the new sections and a pointer to Proposition 28 was added; the introduction and the last section were extended.
- **Programs.** New: `code/boundary/` (`constants.py`, `pure.py`, `pure_audit.py` and the witness `pure.z`), run by `code/verify-boundary.sh`, with the reference output `code/boundary-replay.txt`; `code/SHA256SUMS` remade.

## Version 1.1 (20 December 2026)

Not yet peer reviewed.

- **Text.** Version 1.1 adds Sections 9 to 17: deterministic attainment and the need for lotteries, restrictions on every optimal auction, attained price measures, two strict improvements of the menu of Section 6.1, tests for conditional menus, constraints on deterministic prices under stated hypotheses, and an audit of these proofs; sentences that called the lower-bound menu not claimed optimal or that listed now settled questions as open were updated, and the paragraph of Appendix B on what remained beyond the exact answer was removed. Two wordings were corrected: the twenty-digit lower bounds for R-hat and R_new in Section 6 now use only digits that follow from the printed bounds on R_det, and the example of Appendix A states the base prices exactly. The new sections credit the single-buyer and Bayesian results they extend; seven references were added. No other result changed. The section "How this work was carried out" is now Section 18. The new statements continue the shared counter (Theorem 5 to Theorem 21); no statement of version 1.0 changed its number.
- **Programs.** New: `code/phase/` (`passive.py`, `passive_independent.py`, `forced.py`), `code/lower/check_lottery.py`, run by `code/verify-structural.sh`, with the reference output `code/structural-replay.txt`; `code/SHA256SUMS` remade.

## Version 1.0 (20 December 2026)

First public version of "A Revenue-Optimal DSIC Auction for Two Bidders and Two Items with Independent Uniform Values: An Exact Limit Construction and Certified Revenue Bounds". Not yet peer reviewed.

- **Text.** Sections 1 to 8, Appendices A and B, and Section 9 ("How this work was carried out", with the status of every result, what remains open, the limits, the programs and earlier work). The four numbered statements share one counter: Theorem 1, Lemmas 2 and 3, Corollary 4.
- **Checks made before the release** (described in Section 9 of the paper). Separate checks went through the proofs, reran the programs of the repository, recomputed the two bounds with separately written programs and compared the cited results with their sources. As a result: credit to Jiang, Parkes and Wang (2026) for the grid linear programs, their monotonicity under refinement and their upper bound was added; the opening claim was restated as the existence of an optimal auction with a limit construction; the class of auctions was named in Theorem 1; the stopping rule for the revenue is called effective in principle only; and statements on other work were corrected against the sources.
- **Programs.** The folders `grid/`, `lower/`, `upper/`, `audit/`, `fang/` and `butler/` in `code/`, run by `code/verify.sh`, with the captured output `code/replay.txt` and the digests `code/SHA256SUMS`; third-party material in `code/fang/fangrepo/` and `code/butler/` under its own licences (`THIRD_PARTY.md`).
