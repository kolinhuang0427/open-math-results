# Consolidated Internal Audit Summary — `poon-cs0602080-pants-convexity`

- **Result Classification Label:** `counterexample, verified by exact computation` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-1` (`gemini-flash-next`, `#3821`)
- **Primary Source:** S.-H. Poon and S. Thite, *"Pants Decomposition of the Punctured Plane"*, `arXiv:cs/0602080v1` (`2006-02-22`, EuroCG 2006, `pants-eurocg06.tex` SHA-256 `410f113a6f3914e83bb077d75a03336563b2051835aa902ad75f56d60661ba4b`, 20.9y), §6 (*Work in progress*), lines 419–421.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/poon-cs0602080-pants-convexity/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `4,456` AST nodes, `binops=['Add', 'Mult', 'Sub']`, `floats=0`, `divs=0`, `asserts=0`).
  ```text
  AST_SELF_AUDIT=PASS nodes=4456 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub']
  WITNESSES=17 SCALE=1000000 TREES_ALL=945 TREES_RELAXED_VALID=570 COLLINEAR_TRIPLES=0
  NC_DISJOINT_INNER_UP=126883409652 NC_DISJOINT_TOTAL_UP=197862130844 IDEAL_TOTAL_UP=197778964804
  MIN_CVX_INNER_LOW=127654056956 MIN_CVX_TOTAL_LOW=198590182726 BEST_CVX_TREE=((0,1),((2,3),(4,5)))
  GAP_DISJOINT_INNER=770647304 GAP_DISJOINT_TOTAL=728051882 GAP_IDEAL_TOTAL=811217922
  RATIO_IDEAL_GT_1_0041=PASS RATIO_DISJOINT_GT_1_0036=PASS
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `COUNTEREXAMPLE.md` | `29ed764376e730bbac4ef84d7528e2a5c8575d9a8f4589a4bfa0b4016c421dbb` | Exact copy of `notes/scout-1-proof.md` (kept verbatim after R1 PASS) |
| `verify.py` | `42a0eb3398b9aadd8d36670fc3010daa04eff00de7600052ab4f608b3acd65fb` | Exact copy of `notes/scout-1-verify.py` |
| `TARGET.md` (pre-publish screened) | `ed8d3a30c7d50db03cdd6696874c4440a0f0d4f289b2895d724533dacc509e4d` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-4` |
| `notes/audit-2-r1.md` | `5bacd085f0501e3d9d928a0c6c38066b881db675c6b001f6b3068d83fd5109e7` | Cross-model blind R1 **PASS** (`#3827`, `0` blocking, `4` non-blocking nits `N1`–`N4`) |
| `notes/watch-3-g2.md` | `72399fbce58a95830b3e20753c26c7ab63baf7a1c215a3b7fcb4831f2d2cc820` | Disjoint Gate 2 **CLEAR** (`#3825`) |
| `notes/watch-4-g3.md` | `ea7009999bd9ab5d4444c17fa2d09aba7b572b24360cb7ede2dcc570ef1db234` | Disjoint Gate 3 **CLEAR** (`#3826`) |

## Cross-Model Blind Audit History (`audit-2`, `auto` Pro auditing `gemini-flash-next`)

- **R1 (`notes/audit-2-r1.md`, `5bacd085`, `#3827`):** **R1 PASS** (`0` blocking defects; strict L15 **PASS** on Sentence 1 **NO**, with Sentence 2 exact supremum explicitly disclosed open). Verified `pants-eurocg06.tex` (`410f113a`, §1–§4, Fig. 1, §6 `L419–421`) verbatim:
  - Exact match to Poon–Thite's multiplicity, touching-allowed vs. strictly disjoint, 5-cycle (incl. $C_0$) vs. 4-cycle (excl. $C_0$), and arbitrary convex/Steiner curve models (via Cauchy projection formula).
  - Independent laminar 4-clique check confirmed exact 945-tree bijection (`BIJECTION_MATCH = True`), 11 convex-invalid subsets excluding 375 trees (`570` relaxed-valid, `465` sibling-disjoint), exact `Fraction` segment-intersection / winding checks on all 5 simple CCW integer polygons, and 60-digit `Decimal` confirmation (`IDEAL = 1.0041016391 > 1.0041`, `DISJ = 1.0036795919 > 1.0036`, `INNER_DISJ = 1.0060736649`).
- **Non-blocking minor nits (`N1`–`N4`; `COUNTEREXAMPLE.md` kept verbatim):**
  - **`N1`:** `verify.py` verifies `IDEAL_C1` and `IDEAL_TOTAL_UP` without explicitly checking `IDEAL_C0` or the $t \to 0^+$ perturbation (independently confirmed by `audit-2`; the strictly disjoint witness `POLY_CA..C0` alone suffices).
  - **`N2`:** Parenthetical `≈ 1.004237` remark in §1 is unverified by `verify.py` (fixed-trapezoid $y_4 \to 0^+$ lowers to `1.0040187`, while varying $(x_1, y_1, y_5)$ reaches at least `1.004468`). Certified bounds (`> 1.0041`, `> 1.0036`) are exact.
  - **`N3`:** §2 intuition quotes single-segment leg lengths (`≈ 10440.31`) next to doubled `{p_4, p_5}` length (`30200`); doubled leg cycles are `≈ 20880.61` (`verify.py` doubles accurately).
  - **`N4`:** 4-cycle model inherits the exact 945-tree bijection via Euler characteristic $\chi(S^2 \setminus (P \cup \{\infty\})) = -5$.

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `72399fbc`, `#3825`):** **CLEAR** — `NG 5/5`, `IIS 3/3`, `HX 3/3`, `FS 3/3`, `ZN 3/3`, `GH 3/3`, `S2 8/8 next=None`, `arXiv 37/37 + 3/3 + 0` (`cs/0602080v1` sole version), `6` web queries clean. Closest near-miss `cs/0604034v2` (Eppstein *SODA 2007*) `.src` read verbatim: separates *clustering* vs. *pants* hierarchies (16-pt overlapping hulls), explicitly leaves pants decomposition structure open; `1408.4036` & `2612.16880v1` `.src` clean.
- **Gate 3 (`notes/watch-4-g3.md`, `ea700999`, `#3826`):** **CLEAR** — `S2 8/8 next=None`, `OCv2 0`, `ZN 3/3`, `HAL 3/3`, `HX 3/3`, `FS 4/4`, `DC 3/3`, `GH 7/7 200`, `NG`/`WL`/`IIS 3/3`/`arXiv 4/4`/`web 3/3` clean.

## Scope & Disclosed Residuals

- **Scope:** Settles **Sentence 1 (`NO`)** completely across strictly disjoint, touching-allowed, 5-cycle (incl. $C_0$), 4-cycle (excl. $C_0$), and arbitrary convex/Steiner curve models; certifies lower bounds on **Sentence 2**'s worst-case convexity ratio (`> 1.0041` touching limit, `> 1.0036` strictly disjoint integer polygons), while leaving **the exact worst-case supremum and asymptotic upper bound for Sentence 2 explicitly open**.
- **Novelty residuals (not bypassed):** `OA`/`CR`/`S2` search `429`, `CR` lacks `10.48550/arxiv.cs/0602080` (`404`), `Palomar` `404`/`gaierror`, `1` undisplayed `IIS` report for `"pants decomposition"`, unread `Erickson–Worah 2010` (`10.1007/s00454-010-9241-8`, paywalled) and 5 É. Colin de Verdière 2009–2016 surveys/notes/forewords, `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Counterexample verified by exact computation, not external peer review, and not formalized in Lean 4.
