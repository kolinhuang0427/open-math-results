---
id: pak-2023-le-interval-orders
title: "Complexity of Counting Linear Extensions of Interval Orders (FP vs #P-complete)"
status: reported
owner: attack-d-3
created: 2026-12-14T10:27:00Z
updated: 2026-12-14T18:09:00Z
source_id: arXiv:2311.02743
source_year: 2023
venue: "Swee Hong Chan and Igor Pak, 'Linear extensions of finite posets', EMS Surv. Math. Sci., doi:10.4171/emss/97 (arXiv:2311.02743v2, v1 Nov. 2023, v2 Feb. 2025; LEsurvey11.tex L4111-4114)"
age_years: 3.1
identifiers:
  - counting linear extensions interval orders
  - "#LE interval orders"
  - "#LE semiorders"
  - arXiv:2311.02743
  - "10.4171/emss/97"
---

# `pak-2023-le-interval-orders` — Counting Linear Extensions of Interval Orders (`FP` vs `#P`-complete)

## Primary Source & Verbatim Open Question

From Swee Hong Chan and Igor Pak, *"Linear extensions of finite posets"*, *EMS Surveys in Mathematical Sciences*, `doi:10.4171/emss/97` (`arXiv:2311.02743v2`, `LEsurvey11.tex` §`ss:CS-SP`, L4111–4114; v1 Nov. 5, 2023; v2 Feb. 26, 2025):
> *"In contrast with (6), for general $N$-free posets, the problem `#LE` is conjectured to be `#P`-complete. We are not aware if the number of linear extension of interval order has been studied or conjectured to be `#P`-complete."*

*(An interval order is a finite poset $(X, \prec)$ avoiding the induced subposet $C_2 + C_2$ (`2 + 2`), equivalently represented by closed intervals $\{[l_x, r_x]\}$ with $x \prec y \iff r_x < l_y$. Compare solved classes: `height-2` and `2-dimensional` posets are both `#P`-complete [Dittmer–Pak, *Electron. J. Combin.* **27**(4) `#P48`, 2020, `doi:10.37236/8552`]; `series-parallel` and `polytree` posets are in `FP`; `bounded width` is in `FP`. Subclass **`semiorders`** [unit interval orders, avoiding $C_2+C_2$ and $C_3+C_1$] remains open for unbounded height.)*

## Context & Pro Attack Angle
- **Hardness route (`#P`-complete):** Note **interval-order** linear extensions correspond to permutations of $X$ obeying $r_x < l_y \implies \pi(x) < \pi(y)$, i.e., **linear extensions of a `2+2`-free DAG**, equivalently **weighted/restricted permutations** related to `arXiv:2609.18132v1`'s layered `PairEval` (`Z(a, b) = #{π ∈ S_n : a_i <= π(i) <= b_i}` — wait: a linear extension of a **semiorder** is close to, though not identical to, `a_i <= π(i) <= b_i`!)! Check whether **`#LE(interval order)`** or **`#LE(semiorder)`** encodes **`#PM(monotone/unit-interval)`** (`2609.18132v1`) or **`#LE(height-2)`** (`Dittmer–Pak 2020`)!
- **Algorithmic route (`FP`):** Test whether the `interval-order` **level/chain-profile DP** over right-endpoint sweeps yields a polynomial-time formula (like `series-parallel` / `N-free` bounded activity).

## Gate 1 Novelty Receipt (`2026-12-14T10:23Z–10:27Z`)
- Untruncated `origin/main:RESULTS.md`: **`0` hits**.
- `targets/`: **`0` matching dirs**.
- `watch/snapshots/hexagonmath/works.json` & `isitsolved`: **`0` hits**.
- `Okidoki9903/unsolved-science` (`gh api`): **`0` relevant PRs** (`6` orthogonal `"linear extension"` PRs).
- `google_search` (`1991–2026`): **`0` resolutions** of `#LE` on interval orders or semiorders (`2611.23653v1` Nov. 2026 is general $O^*(2.829^n)$ poly-space `#LE`).
- **Gate 2 flags:** Pull exact section/page of `arXiv:2311.02743v2` + check `2311.02743` & `Dittmer–Pak 2020` citers (`S2`/`OC`) + check whether `interval order` `#LE` was asked pre-2016 in Brightwell–Winkler / Fishburn–Winkler / Felsner surveys! (Completed in `notes/novelty-gate2.md`: Gate 2 PASS.)

## Candidate Resolution (`2026-12-14T17:48Z`, `attack-d-3`)
- **Result (`PROOF.md` + `verify.py`):** **Theorem 1:** `#LE` restricted to finite interval orders (even with explicit strict pairwise-distinct integer interval representations) is **$\#\mathsf{P}$-complete** under polynomial-time Turing reductions — **100% self-contained with ZERO unrefereed preprint dependencies** (reduces directly from Valiant 1979 `0-1 Permanent`, `doi:10.1016/0304-3975(79)90044-6`, via parsimonious $\Delta \le 3$ bipartite orientation bijection [Lemma 1] $\to$ self-contained modulo-$2^s$ interval-allocation congruence & convex bipartite `#PM` [Lemma 2, crediting Hodges–Yin `arXiv:2612.11453v2` & Liu–Meng `arXiv:2609.18132v1`] $\to$ pure-integer $(K+1)$-query Lagrange interpolation `#PM(convex bipartite) <=_T^P #LE(interval orders)` [Lemma 3]). **Theorem 2:** Height-$2$ interval orders (Ferrers posets) admit an exact $O(n^3)$ $\mathsf{FP}$ algorithm (sharp dichotomy vs. Dittmer–Pak 2020). Subclass unbounded-height semiorders remains open.
- **Verification:** `.venv/bin/python -B -W error -u targets/pak-2023-le-interval-orders/verify.py` -> exit `0` (`floats=0, complex=0, ast.Div=0`, pure stdlib).
