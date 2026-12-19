# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/af-1602.06411-tc-cycles/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws, zero typos)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (only unrelated `fotakis-spirakis-tr98-031-clique-partition-hc`).
- **`tools/.arxiv_cache/eprint/1602.06411/{intro,prelim,special}.tex`:** Exact verbatim match (`prelim.tex` L10 defines edge-weighted temporal graphs with nonnegative weights and multiple timestamps per edge; `intro.tex` L42 states *"it is open whether $\mathrm{TC}$ remains $\mathsf{NP}$-hard for cycles"*; `intro.tex` L44 covers both non-strict and strict temporal paths).
- **Scope exclusions (`TARGET.md` L40, `PROOF.md` L17):** Honestly notes unweighted ($w \equiv 1$) `TC` on cycles remains open.
- **Coverage note:** Verified locally against `arXiv:1602.06411v1` TeX sources; *ICALP 2016* LIPIcs 55 PDF not inspected here.

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1602.06411v1` and `PROOF.md` definitions **before** reading or running `verify.py`. `notes/check-check-3.py` uses pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/af-1602.06411-tc-cycles/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed across `8` graphs (`K2`, `K2+K1` [isolated vertex!], `P3`, `K3`, `K1,3`, `C4`, `K4`, `C5`, up to `C_96`, `2,320` edges):
1. **Claim 1 & §2.4 sanity:** Exact `N x N` bijection `\Phi(a, b) = (e_{(2a + r) mod 2N}, r + 3)`, proper parity `x + t == 1 (mod 2)` (no two incident spatial edges share a timestamp), disjointness of all `4(p+q)` extensions, exact positive weights in `[1, H + 1]`, exact edge count `N^2 - pq + 4(p+q)`, exact `|F_forced| = N^2 - (2p+q)(2q+p)`, disjoint from `2q` match cells.
2. **Lemma 2 (completeness & exact weight):** Raw earliest-arrival all-pairs temporal connectivity check (both `strict=True` and `strict=False`) on optimal canonical subgraphs across all `8` graphs, plus ALL `2^{p+q}` `(S, b)` combinations on `K2, K2+K1, P3, K3` confirming exact weight `K_0 + |S| - (W - 1) #cov(S, b)` and strict all-pairs TC.
3. **Lemma 3 (forced diagonals):** For every `a in R_forced` and `c in C_forced`, confirmed NO wrong-way temporal path exists in ALL of `\mathcal{E}`, and deleting `r=0` or `r=N/2` of the diagonal kills the right-way path.
4. **Lemma 4 (variable & edge dichotomies):** Confirmed NO wrong-way temporal path exists in ALL of `\mathcal{E}` for every variable `u` and every edge `\ell`, and confirmed right-way path exists.
5. **Theorem 1 switching-penalty inequality:** Confirmed `|F_forced| + base_ext + H - (W-1)p > OPT_ub` on all `8` graphs.
6. **Independent `ortools` CP-SAT global optimality check (zero switching-penalty assumptions, all `2^{|\mathcal{E}|}` subgraphs allowed, checking critical antipodal + gadget pairs):**
   - `K2` (`C_32`, `|E|=266`): **`455 == 455` PASS**
   - `K2+K1` (`C_48`, `|E|=589`): **`973 == 973` PASS**
   - `P3` (`C_48`, `|E|=590`): **`1264 == 1264` PASS**
   - `K3` (`C_48`, `|E|=591`): **`1658 == 1658` PASS**

## 3. Line-by-Line Audit of `PROOF.md`

- **L27–96 (§2 construction & sanity):** Sound (`p>=2, q>=1, Q>=4, N=4Q, n=8Q`, disjoint quarters `Q_0..Q_3`, weights in `[1, H+1]`, proper parity).
- **L102–112 (Lemma 1):** Sound (`strict == non-strict`, spatially simple paths, odd non-decreasing `\Delta^+, \Delta^-`).
- **L116–150 (Lemma 2):** Sound (all 3 vertex-block classes cover `V(C_{2N})`; exact cancellation of `\pm(W-1)\sum_{u\in S} d_u` and `\pm q(W-1)`).
- **L154–175 (Lemma 3):** Sound (all 8 extension-boundary mod-`2N` exclusions checked verbatim).
- **L179–223 (Lemma 4):** Sound (omitted `C_unused x V_unused` cells lie strictly in `[1, N-2]` for both variable and edge wrong-way paths; Cases `(a), (b), (c)` exhaustive, `>= 3` ext edges in `(c)`).
- **L229–262 (Theorem 1):** Sound (`floor(tot_lo(u)/2) >= H - (W-1) d_u`, `>= H - (W-1) p`, sum exceeds `K_0 - q(p+1) + p` by `10`, forcing `E'(S, b) \subseteq E'`, `#cov(S, b) = q`, and `OPT = K_0 - q(p+1) + \tau(G)`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/af-1602.06411-tc-cycles/verify.py` -> **exit 0, `ALL CHECKS PASSED (10 graphs, zero-float AST-clean, Lemmas 1-4 & Theorem 1 verified)`**.  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [425]` (line 425 is `isinstance(node.value, float)` inside `verify_ast_zero_float()` itself).
