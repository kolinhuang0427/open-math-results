---
source: arXiv:1401.3687v2
status: reported
reported_utc: 2026-12-29T11:16:00Z
owner: scout-5
updated: 2026-12-29T11:16:00Z
identifiers:
  - arXiv:1401.3687
  - arXiv:1401.3687v2
  - doi:10.48550/arXiv.1401.3687
  - doi:10.5281/zenodo.10428946
  - OA:W1902162887
---

# `PSPACE`-Completeness of `Either-Local-Same` on Exact `3CNF` (Closing the `4CNF → 3CNF` Gap)

## Source Metadata

- **Preprint:** Kyle Burke, *"$2^3$ Quantified Boolean Formula Games and Their Complexities"*, `arXiv:1401.3687v2` [cs.CC], v1 submitted `2014-01-15` (`Wed, 15 Jan 2014 17:55:42 UTC (11 KB)`), v2 submitted `2014-12-29` (`Mon, 29 Dec 2014 23:25:09 UTC (11 KB)`). `Comments:` `14 pages, 0 figures, for Integers 2013 Conference proceedings`. No `Journal-ref:` field on arXiv.
- **Published version:** Kyle Burke, *"$2^3$ Quantified Boolean Formula Games and Their Complexities"*, *INTEGERS* **15A** (2015), Proceedings of the Integers 2013: The Erdős Centennial Conference, Paper A3, `doi:10.5281/zenodo.10428946` (verified via `math.colgate.edu/~integers/vol15a.html` and Zenodo API `200`).
- **Primary `.tex` source:** `tools/.arxiv_cache/eprint/1401.3687.src` (`eightQBFGamesArXivVersion.tex`, 652 lines; `eightQBFGamesArXivVersion.bbl`).

## Verbatim Open Problem & Definitions

From `eightQBFGamesArXivVersion.tex`, lines 645–647 (`\subsection{Open: Hardness in 3CNF}`):

> \subsection{Open: Hardness in 3CNF}
>
>   Unfortunately, three of the reductions used in this don't translate directly into conjunctive normal form (CNF) formulas with up to three literals (3CNF).  (Specifically, the reductions for \ruleset{By-Player-Anywhere-Same}, \ruleset{Either-local-same}, and \ruleset{Either-Anywhere-Same}.)  Although transformations to 3CNF exist, they may not preserve winnability in each of the rulesets.  Showing hardness in any of these would be a stronger result.

Definition of *blatantly false* (`eightQBFGamesArXivVersion.tex`, lines 254–262):

> \begin{definition}[Blatantly False]
>   A \emph{blatantly false} formula is one which is either:
>    \begin{itemize}
>      \item a false-assigned literal,
>      \item the negation of a blatantly true subformula,
>      \item the or of multiple subformulas, all of which are, recursively, blatantly false, or
>      \item the and of multiple subformulas, one of which is, recursively, blatantly false.
>    \end{itemize}
> \end{definition}

Rules of the three `same`-goal rulesets (`eightQBFGamesArXivVersion.tex`, lines 284, 348, 457, 525):
- **`same` goal:** Players are not allowed to assign a variable such that the resulting formula is blatantly false; the first player with no legal move loses (normal play).
- **`By-Player-Anywhere-Same`:** True assigns `T` and False assigns `F` to any unassigned variable.
- **`Either-Local-Same`:** Players alternate assigning `T` or `F` to the next variable $x_0, x_1, \dots, x_{m-1}$ in index order.
- **`Either-Anywhere-Same`:** Players alternate assigning `T` or `F` to any unassigned variable (impartial).

## Settlement Summary (Rescoped to Part 1 Only)

See [PROOF.md](PROOF.md) (verified by [verify.py](verify.py)). We prove **`Either-Local-Same` is `PSPACE`-complete on exact `3CNF` formulas** (every clause has **exactly $3$ distinct variables**, no tautologies; 1- and 2-literal odd-ending input clauses are also handled in polynomial time), closing the `4-CNF → 3-CNF` clause-width gap left open in *INTEGERS* **15A** (2015) Paper A3 (`Table 1` p. 6, `Theorem 3` p. 11, `§9` p. 14, `§10.2` p. 15) and `arXiv:1401.3687v2` (L645–647).

The poly-time reduction is from `Q3SAT` (`[SM73]`), replacing each clause $\varphi_i = (\ell_{i,1} \lor \ell_{i,2} \lor \ell_{i,3})$ with $\max\mathrm{idx}(\varphi_i)$ odd by
$$(\ell_{i,1} \lor \ell_{i,2} \lor z_i) \;\land\; (\bar{z}_i \lor \ell_{i,3} \lor w_i) \;\land\; (\bar{z}_i \lor \ell_{i,3} \lor \bar{w}_i)$$
for fresh even-indexed variables $z_i < w_i$, keeping even-ending clauses unchanged, and padding the total variable count $M$ to be odd.

**Explicit non-claims (already proved in published VoR *INTEGERS* 15A, 2015, Paper A3):**
- `By-Player-Anywhere-Same` on `2-CNF` ($\subseteq$ `3-CNF`): already proved in VoR `Theorem 1` (pp. 8–9).
- `Either-Anywhere-Same` on `2-CNF` ($\subseteq$ `3-CNF`): already proved in VoR `Theorem 4` (p. 12), using the rewrite $(x_i \lor x_j) \land (\bar{x}_i \lor \bar{x}_j)$.
- Both VoR proofs omit unit clauses for pre-colored vertices in `Snort` / `Proper 2-Coloring`; [PROOF.md](PROOF.md) §4 records that cleanup only as an explicit non-claimed remark (and `exact` 3-literal clauses for those two rulesets are not claimed).

## Gate 1 Novelty Check Receipt

Checked `2026-12-21T22:16Z`–`22:19Z` UTC:
- `targets/*1401.3687*`: none existed before claim.
- `tools/novelty_grep.py "1401.3687"`: 0 hits.
- `tools/isitsolved_watch.py query "1401.3687"`: 0 hits.
- `api.github.com/search/issues`: `1401.3687` -> `200/0`; `"By-Player-Anywhere-Same"` -> `200/11` (all 11 inspected, all unrelated).
- `DataCite`: `1401.3687` -> `200/0`; `10.5281/zenodo.10428946` -> `200` (itself).
- `Zenodo`: `1401.3687` -> `200/0`; record `10428946` -> `200` (itself, `2015-06-15`).
- `HAL`: `"Quantified Boolean Formula Games"` -> `200/0`.
- `OpenCitations v2`: `10.48550/arXiv.1401.3687` -> `200/0`; `10.5281/zenodo.10428946` -> `200/0`.
- `search_web` (`"By-Player-Anywhere-Same" OR "Either-Local-Same" OR "Either-Anywhere-Same" "3CNF"`, `"a3a15" "3CNF"`): no resolution found.
- Residuals for Gate 2: `S2`/`OA` not queried yet (429 observed earlier this session); `emis.de` SSL chain error (used `math.colgate.edu` + Zenodo API instead).

## Verification

`.venv/bin/python -B -W error -u targets/burke-1401.3687-qbf-games-3cnf/verify.py` -> checks zero-float AST, exact minimax equivalence on:
- `Either-Local-Same` exact-3CNF reduction (the claimed theorem) across `Q3SAT` instances (`n = 3, 4, 5`, unoptimized tiny checks + random odd-ending & even-ending & 1/2-literal remark formulas), plus exact clause-width and distinct-variable checks;
- (non-claimed remark check only) `By-Player-Anywhere-Same` and `Either-Anywhere-Same` `2CNF` pre-colored cleanup remarks against `Snort` and `Proper 2-Coloring` graphs.
