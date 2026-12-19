# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/fp-1306.2079-proper-mlcm-p/`  
**Verdict:** **PASS (v2 re-check)** (zero-avoidable-vertex-crossing patch verified cleanly in both `PROOF.md` L102 and `verify.py` L331–334 & L525!)  
**Date (UTC):** 2026-12-13  

## 1. v2 Verification of Avoidable-VC Fix (`mlcm_arxiv.tex` L164–165)

- **`PROOF.md` L102:** Confirmed updated to initialize $G_1(u, v)$ by increasing $\mathrm{key}_{u, v}(w)$, breaking ties within each $\{v, w\}$-bundle by reversing $\sigma_{u, \{v, w\}}$ between $(u, v)$ and $(u, w)$ (explicitly stating the invariant $\mathrm{vc}_u(\pi) = \sum_{i < j} c_{i,j,u}$, zero avoidable vertex crossings, all $P$-crossings strictly inside braids $B_e$).
- **`verify.py` L331–334 & L499–525:** Confirmed `g1.sort(key=lambda li: (port_key(emb, u, v, (w := next_at(lines[li], u, v))), li if v < w else -li))` and explicit `assert actual_vc == disj_vc`. Re-ran `.venv/bin/python -B -W error -u targets/fp-1306.2079-proper-mlcm-p/verify.py` -> **exit 0, `PASS`** (`491` planar + `80` genus-1 `K_5` + `45` brute-force checks, `AST: floats: [] div_ops: 0 float/Decimal: []`).

## 2. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1306.2079`, `pupyrev`, `fink`, `mlcm`, `metro`).
- **`mlcm_arxiv.tex` L1334–1350:** Exact verbatim match to Open Problem 3 (`Proper-MLCM` / `Proper-MLCM-P` in general).
- **`mlcm_arxiv.tex` L149–220 & L746–795:** Definitions of edge/vertex crossings, periphery condition, properness, and Cases `(f0)–(f4)` match. (Note `PROOF.md` L74 properly includes Case `(f3)` for fixed `x`, unlike `mlcm_arxiv.tex` L780–784 which dropped `(f3)` before fixing `x`.)
- **Scope exclusions (`TARGET.md` L50–51, `PROOF.md` L9):** Honestly excludes `Proper-MLCM`, non-orientable embeddings, non-simple lines, and Open Problems 1–2.
- **Coverage note:** Verified locally against `arXiv:1306.2079v3` (`mlcm_arxiv.tex`); *GD 2013* LNCS 8242 PDF not inspected here.

## 3. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `mlcm_arxiv.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/fp-1306.2079-proper-mlcm-p/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Case `(f3)` fixed-`x` necessity & exact realization:** `{(0,0):0, (0,1):1, (1,0):0, (1,1):0}` (`LB == ec == ec+vc == Phi`, `vc == disj == 0`).
- **Avoidable-VC counterexample on L102:** Confirmed `ec=0, vc=1` (arbitrary `G_1`) vs `ec=1, vc=0` (key-sorted + rev-tie).
- **Random `Proper-MLCM-P` suites (`160/160`, key-sorted + rev-tie, exact Edmonds–Karp `s-t` min-cut, full adjacent-transposition braid verification, periphery & `x^*` preservation):**
  - `K_4`: `40/40` (`LB == ec + vc == Phi`, **`vc == disj`**).
  - `Grid2x3`: `40/40` (`LB == ec + vc == Phi`, **`vc == disj`**).
  - `Grid3x3`: `40/40` (`LB == ec + vc == Phi`, **`vc == disj`**).
  - Non-planar genus-1 orientable `K_5`: `40/40` (`LB == ec + vc == Phi`, **`vc == disj`**).
- **Raw all-periphery-layouts brute force on `K_4`:** `15/15` (`OPT == LB == ec + vc == Phi`, **`vc == disj`**).

## 4. Line-by-Line Audit of `PROOF.md`

- **L15–36 (Model & canonical CCW/CW encoding):** Sound. Sign checks verified on `CW = [N, E, S, W]`.
- **L42–60 (Observation 1 & Lemma 1 Parity Lemma):** Sound (`2t - 1` transitions, endpoint bits `f_0, f_t`, verified on `t = 1` and `t >= 2`).
- **L62–89 (Cases `(f0), (f4), (f2), (f3)` & Corollary 2 `s-t` min-cut):** Sound. All four cases (`i_t0`, `j_t0`, `i_tt`, `j_tt`), submodularity, and directed arc directions (`S=1, T=0`) verified exact; Case `(f1)` excluded by properness.
- **L97–128 (Braid layout & Lemma 3):** Lemma 3 all 10 cases verified exact (incl. `(A, B_1)`, `(B_1, B_2)`, `(A, M)` `-2`, `(B_1/B_2, M)` `0`). Initialization at L102 needs the 2-sentence key-sorted + reverse-tie fix above.
- **L130–150 (Moves 1 & 2, termination, exactness, runtime):** Sound (`\Delta \Phi \le -2` Move 2, `\Delta \Phi \le -1` Move 1, adjacent-transposition preservation, strongly polynomial `O((|V|+|E|)^2 |L|^4)` runtime, and with key-sorted init zero avoidable vertex crossings preserved!).

## 5. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/fp-1306.2079-proper-mlcm-p/verify.py` -> **exit 0, `PASS`** (`491` planar + `80` genus-1 `K_5` + `45` brute-force checks).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`. (Inspected L322–332 only: uses arbitrary `G_1` order; recommend updating to key-sorted + reverse-tie + `assert vc == disj_total`.)
