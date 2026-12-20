# Changes

## Version 1.0 (20 December 2026)

First public version of "A Revenue-Optimal DSIC Auction for Two Bidders and Two Items with Independent Uniform Values: An Exact Limit Construction and Certified Revenue Bounds". Not yet peer reviewed.

- **Text.** Sections 1 to 8, Appendices A and B, and Section 9 ("How this work was carried out", with the status of every result, what remains open, the limits, the programs and earlier work). The four numbered statements share one counter: Theorem 1, Lemmas 2 and 3, Corollary 4.
- **Checks made before the release** (described in Section 9 of the paper). Separate checks went through the proofs, reran the programs of the repository, recomputed the two bounds with separately written programs and compared the cited results with their sources. As a result: credit to Jiang, Parkes and Wang (2026) for the grid linear programs, their monotonicity under refinement and their upper bound was added; the opening claim was restated as the existence of an optimal auction with a limit construction; the class of auctions was named in Theorem 1; the stopping rule for the revenue is called effective in principle only; and statements on other work were corrected against the sources.
- **Programs.** The folders `grid/`, `lower/`, `upper/`, `audit/`, `fang/` and `butler/` in `code/`, run by `code/verify.sh`, with the captured output `code/replay.txt` and the digests `code/SHA256SUMS`; third-party material in `code/fang/fangrepo/` and `code/butler/` under its own licences (`THIRD_PARTY.md`).
