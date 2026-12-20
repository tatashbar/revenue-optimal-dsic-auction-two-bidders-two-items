# A Revenue-Optimal DSIC Auction for Two Bidders and Two Items with Independent Uniform Values: An Exact Limit Construction and Certified Revenue Bounds

**Work in progress.** This text is still being revised. The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.0, 20 December 2026. Not yet peer reviewed.
DOI: [10.5281/zenodo.25440374](https://doi.org/10.5281/zenodo.25440374) (all versions). Version 1.0: [10.5281/zenodo.25440375](https://doi.org/10.5281/zenodo.25440375).

## What this is

A paper (`paper/revenue_optimal_dsic_auction.pdf`, with its LaTeX source `paper/revenue_optimal_dsic_auction.tex`, one file with the reference list inside; the paper has no figures), and in `code/` the programs, input data and certificates that recompute its numbers, with the captured output of a complete run (`code/replay.txt`). `code/README.md` describes the folders `grid/`, `lower/`, `upper/`, `audit/`, `fang/` and `butler/`. `code/fang/fangrepo/` and parts of `code/butler/` are material of other authors under their own licences (`THIRD_PARTY.md`). `CHANGES.md` records the versions.

## The question

A seller has two goods and two bidders. Each bidder's value for each good is an independent draw, uniform between zero and one, and the seller may keep a good unsold. The auction must make truth telling a dominant strategy: reporting the true values must be best for each bidder against every report of the other. What is the largest expected revenue such an auction can earn, and which auction earns it? We study dominant-strategy incentive compatible (DSIC) auctions, possibly randomized, in which no bidder pays more than the value of what it receives. We prove that an optimal auction exists and specify one by an exact limit construction: a measurable (Borel) auction defined at every pair of reports through nested projections and limits. Its revenue, the optimal revenue, is the limit of a decreasing sequence of optimal values of finite linear programs on finer and finer grids, with an explicit error bound; the grids needed even for three correct decimals are far too large to compute. The construction is exact but not explicit: we have no finite stopping rule for the allocation at an arbitrary pair of reports and no closed form for the optimal prices. A deterministic menu with three prices earns more than 0.87697648305164; this is a lower bound, and the menu is not claimed to be optimal. A rational vector field, together with the monotonicity of each bidder's allocation in its own value, shows that no such auction earns more than 0.87791803797181. The optimal revenue therefore lies in an interval of width below 0.000942. The exact result does not rely on either numerical bound. The paper has not yet been peer reviewed.

The main results:

- The optimal revenue V exists and equals the limit of a decreasing sequence of optimal values of finite linear programs on grids of size 4^m, with error at most 22 * 2^-m + 2 * 4^-m; one optimal auction is specified at every pair of reports by a limit construction.
- A deterministic three-price menu earns more than 0.87697648305164247250 (lower bound; not claimed optimal).
- No DSIC auction earns more than 154619366160837650896 / 176120502681600000000, which is below 0.87791803797181 (upper bound).

## Results and their status

The four numbered statements share one counter (Theorem 1, Lemmas 2 and 3, Corollary 4), as in the first version of the text. Section numbers are those of the paper.

1. **Theorem 1 (exact limit representation), Sections 2 to 4.** An optimal auction exists among all measurable, possibly randomized DSIC and individually rational auctions; the Borel auction of Section 4 attains it, and its revenue is V = 2 - sum over m of (G_{4^m} - G_{4^{m+1}}), where G_n is the value of a finite linear program. The stopping rule for the revenue is effective in principle only: three correct decimals need grids with about 8 * 10^36 variables. There is no finite stopping rule for the allocation at an arbitrary report and no closed form for the prices. *Proved; the proof uses no computer-assisted inequality.*
2. **Lemmas 2 and 3 and Corollary 4.** Capacity after the transfer to all reports, nested projections, and uniqueness of the marginals of minimal norm. *Proved.*
3. **Small grid values (Section 4.4).** G_1 = 2, G_2 = 25/16, G_3 = 109/81, G_4 = 1257/1024. *Computer-assisted: exact finite certificates checked by `code/grid/check.py`; not used in the formula for V.*
4. **Deterministic lower bound (Sections 5 and 6).** Feasible and DSIC at all reports; revenue above 0.87697648305164247250. *Feasibility and incentives proved; the revenue is an exact rational integral computed by `code/lower/profile.py` (computer-assisted) and separately by `code/lower/profile-direct.py`.*
5. **Upper bound (Section 7).** OPT is at most 154619366160837650896 / 176120502681600000000 < 0.87791803797181; the bound also covers randomized DSIC auctions with individual rationality in expectation. *The inequalities are proved; the number is an exact integer computation (computer-assisted) by `code/upper/path.py` with `code/upper/path.cpp`, checked by the alternative recursion `code/upper/path-audit.cpp`.*
6. **Appendices A and B.** An independent integration of the revenue of Fang's auction (0.8765143484197...), an obstruction for polynomial corrections, and replays of the certificates of Fang, Butler and the author's earlier text. *The integration is computed in rational arithmetic with outward rounding; the obstruction is proved; the replays are computed checks of other work.*

Section 9 of the paper lists every statement with how it was checked.

## What is known and is used as such

The lower bound changes the menu construction of Fang (2026). The upper certificate combines the radial score and stream idea of Fang (2026), the rectangular flux representation of Butler (2026) and monotonicity along value lines. Jiang, Parkes and Wang (2026) use the same grid linear programs, prove that their optima do not increase under refinement and lift grid duals to a continuous upper bound; the transfer to all reports and the attaining auction are not in their work. The screening and field methods draw on Rochet (1987) and Giannakopoulos and Koutsoupias (2018). The author's earlier text (Atashbar 2026a, https://github.com/tatashbar/bic-dsic-gap-two-bidders-two-uniform-items) shows that Bayesian auctions earn strictly more than DSIC auctions in this model; with the present upper bound the Bayesian advantage exceeds 0.0156825703028. Section 8 of the paper records the related work and its scope.

## Limits

The results concern two additive bidders, two goods and four independent values uniform on [0,1], with withholding allowed and incentives that average only the mechanism's lottery. The auction of Theorem 1 is a mathematical rule defined by limits, not a practical procedure; universal truthfulness conditional on the random seed is not asserted. The lower bound is the revenue of one family of deterministic menus. The upper bound rests on one stored integer array (`code/upper/stream.z`), found by floating-point optimization and validated only by exact checks. The optimal revenue is known to lie in an interval of width below 0.000942. The replays of Appendix B rely in part on the analytic inequalities and programs of the cited authors; no Lean build was run.

## How to check

From the folder `code/`, with Python 3 (the recorded run used CPython 3.12.16) and a C++17 compiler (`g++`):

    cd code
    sha256sum -c SHA256SUMS
    sh verify.sh

The default run uses only the Python standard library and compiles the two recursions `upper/path.cpp` and `upper/path-audit.cpp` as temporary shared libraries. The two joint upper lines should both read `64 154619366160837650896 176120502681600000000 87791803797181`, and the last line `Requested checks passed.` Keep assertions enabled (never `-O`). For the full run, install numpy, sympy and mpmath (`code/requirements.txt`; scipy is only for optional search scripts) and use

    sh verify.sh full

`code/replay.txt` holds the captured output of a complete run.

**Steps that execute third-party code.** The default run calls `fang/audit.py`, which imports a program (`mechanism.py`) of Fang's repository snapshot in `code/fang/fangrepo/` to compare menus. The full run calls `butler/reconstruct.py`, which imports Butler's checker `butler/verify_all_certificates.py`, and runs scripts of the author's earlier repository in `butler/atashbar/`. See `THIRD_PARTY.md`.

To typeset the paper, run pdfLaTeX three times on `paper/revenue_optimal_dsic_auction.tex` (no BibTeX is needed).

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of two AI systems, Astra 6.3 (OpenAI) and Claude Fable 5.2 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the results, their proofs, the programs and the first version of the text were obtained with Astra; separate checks, made with Claude Fable 5.2, went through the proofs, reran the programs of the repository that need no compiler and no third-party code, recomputed the two bounds with separately written programs and compared the cited results with their sources, and led to corrections (credit to Jiang, Parkes and Wang (2026) for the grid linear programs, their monotonicity under refinement and their upper bound was added; the opening claim was restated as the existence of an optimal auction with a limit construction; the class of auctions was named in Theorem 1; the stopping rule for the revenue is called effective in principle only; and statements on other work were corrected against the sources). The author has read the statements of the results and followed the overall structure of the proofs, but has not checked every argument line by line. The line-by-line verification was delegated to a second AI system, Claude Fable 5.2, which checked the arguments in separate readings and corrected them where needed. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in the paper.

The views expressed are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text and saved outputs of the author: CC BY 4.0. Programs of the author: MIT. See `LICENSE`. Third-party material keeps its own licence: `code/fang/fangrepo/` (Jiarui Fang; CC BY 4.0 and MIT) and the Butler files in `code/butler/` (Joe Butler; MIT); see `THIRD_PARTY.md`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
