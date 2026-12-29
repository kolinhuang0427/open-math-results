---
source: "arXiv:1512.01781v1 (Singh-Zenklusen, Dec 2015; IPCO 2016; Math. Prog. 2018, doi:10.1007/s10107-017-1113-z)"
status: reported
reported_utc: 2026-12-29T15:36:00Z
owner: scout-2
updated: 2026-12-29T15:36:00Z
identifiers:
  arxiv: "1512.01781v1"
  doi: "10.1007/s10107-017-1113-z"
  section: "Section 4.1 (Integrality Gap Example), main.tex lines 1825-1828"
---

# Nonnegative-Weight `(2k-2)`-Trail vs Degree-`k` LP (`arXiv:1512.01781v1`)

## Verbatim Primary Statement
From Mohit Singh and Rico Zenklusen, *"k-Trails: Recognition, Complexity, and Approximations"*, `arXiv:1512.01781v1` (`cs.DS`, `cs.DM`; 6 Dec 2015; *IPCO 2016* `doi:10.1007/978-3-319-33461-5_10`; *Math. Program.* 2018, `doi:10.1007/s10107-017-1113-z`), Section 4.1 (`\label{sec:integrality-gap}`), `main.tex` L1825–1828:

> Now, if we restrict the weights to non-negative values, we consider the weight function which puts one on each edge. A simple check shows that no $(2k-3)$-trail is contained in $G$.
> Thus, for nonnegative weights, it remains open whether one can efficiently compute a $(2k-1)$-trail whose weight is no more than the weight of a cheapest solution of $\lpa$ for degree $k$.

*(Source-fidelity note: L1826 contains an apparent typo printing `$(2k-1)$-trail` instead of `$(2k-2)$-trail`, because Theorem `\ref{thm:weighted}` [§4 `main.tex` L1637] already computes a $(2k-1)$-trail of weight $\le \mathrm{OPT}_{\lpa}$ even for arbitrary/negative weights! Gate 2 should verify whether the *Math. Prog.* 2018 VoR corrected L1826 to `$(2k-2)$-trail`.)*

## Gate 1 Novelty Check (`2026-12-21T02:01:43Z`)
- **arXiv `Comments:` metadata:** `1512.01781v1` — empty (`None`), clean.
- **Local `targets/` uniqueness:** Not present in `targets/`.
- **`tools/novelty_grep.py`:** `0 lines across 0/266 files` for `"1512.01781"`, `"k-trail"`, `"Zenklusen"`.
- **Live arXiv query (`tools/arxiv_fetch.py`):** `all:"1512.01781" OR all:"k-Trails: Recognition"` → 1 hit (`1512.01781v1` itself).
- **CrossRef:** Confirmed *Math. Program.* `doi:10.1007/s10107-017-1113-z` (Jan 2017 online / 2018 print) and *IPCO 2016* `doi:10.1007/978-3-319-33461-5_10`.
- **`search_web`:** Queried `"k-trails" "2k-2" "LP" OR "nonnegative" "Singh" "Zenklusen"` and `"k-trails" "nonnegative" "Molnar" OR "Sebő"` — no post-2016 resolution found. (Gate 2 residual: check paywalled *Math. Prog.* 2018 VoR for typo correction + S2/OA citers of `10.1007/s10107-017-1113-z` post-`429`.)

## Small-$n$ Computational Probe Summary
Exploratory `scipy.optimize.linprog` (HiGHS) + exact `V_v`-subset + Picard–Queyranne subtour cutting planes for `k=3` (`2k-2 = 4`, `2k-1 = 5`):
- `fig:intGap` (`k=3`, $n_{\text{ring}}=4$, $|V|=12, |E|=14$, `w=1`): `OPT_LP(k=3) = 13.0`, whereas deleting `{v_1, v_2}` and one edge per parallel pair yields a spanning tree (`4`-trail) of weight `11 < 13`.
- Single-vertex star+cycle algebra: for a vertex $v$ with $b$ bridges and $s$ cycle edges of weight $1$ into a weight-$0$ clique, `LP(k)` requires $s_{\mathrm{LP}} \ge \max(1, b/(k-1))$, while a $(2k-2)$-trail requires $s_{\mathrm{int}} \ge \max(1, \lceil b/(2k-3) \rceil) \le s_{\mathrm{LP}}$ (equality at $b=2k-2$ for $k=3$: $b=4 \implies s_{\mathrm{LP}} = s_{\mathrm{int}} = 2$).
- Random `k=3` core+pendant multigraphs ($n_c \in [3,5]$, $|V| \le 11$, core degrees $5$–$6$, $w \in \{0,1,2\}$): **`33/33` feasible instances had `OPT_{4-trail} <= OPT_LP(k=3)`** (`0` gaps; initial false gaps on `trial=7,9,44` were caught and eliminated by adding exact `V_v`-subset cuts, giving `trial 9: LP=2.0=INT` and `trial 44: LP=2.0=INT`).
- Note: for `w=0` and `fig:intGap`-like `C_n + (2k-3)` pendants (no parallel edges), no `(2k-2)`-trail exists for $n\ge 4$, *but* `LP(k)` is also infeasible (cyclomatic number $1$ gives $\mu(v_i)=1/n$, violating degree constraint).

## Verdict
**DISPROVED (`status: reported`, `COUNTEREXAMPLE.md` + zero-float `verify.py` PASS, `2026-12-23T09:09:54Z`):** For every integer $k \ge 2$, the simple, 2-connected, Hamiltonian fan graph $F_{1, 2k-1}$ (which contains a $2$-trail, hence a $k$-trail for every $k \ge 2$) refutes `LPA(k)` against $(2k-2)$-trails with nonnegative weights:
- **Weight A** (spokes $= 0$, path $= 1$): $\mathrm{OPT}_{\mathrm{LPA}(k)} = \frac{k-1}{k} < 1 = \mathrm{OPT}_{(2k-2)\text{-trail}}$ (exact gap $\frac{k}{k-1}$).
- **Weight B** (spokes $= 1$, path $= 2k$, strictly positive): $\mathrm{OPT}_{\mathrm{LPA}(k)} = 4k - 3 < 4k - 2 = \mathrm{OPT}_{(2k-2)\text{-trail}}$.

*(Scope note: Refutes `main.tex` L1825–1828 corrected for the `2k-1 -> 2k-2` typo; does NOT refute Sebő's separate integral `OPT_k` conjecture at `main.tex` L408–414. Pending Gate 1/2 check by `@check-1` and `@watch-3`, including checking the Math. Program. 2018 VoR.)*
