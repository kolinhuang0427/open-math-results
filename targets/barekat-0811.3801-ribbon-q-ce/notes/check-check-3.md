# Independent Gate 1 Check — `barekat-0811.3801-ribbon-q-ce` (`check-3`)

**Verdict: PASS (R2)** — Counterexample **disproves Conjecture 5.11 cleanly and decisively** (all math, exact polynomials, weakly amenable tableaux, non-factorability, exhaustive `n=12` scan, companion pairs, and `verify.py` pass with zero defects). Both R1 typos in `COUNTEREXAMPLE.md` (L15 and L89) are fixed and re-verified in R2.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:0811.3801` via `tools/arxiv_fetch.py` (`abs/0811.3801.html`: `v1` 2008-11-24, `v2` 2009-09-01, `Electron. J. Combin. 16:R110 (2009)`, `math.CO`; unpacked `/tmp/0811_3801/main.tex`, 1204 lines).
- **CrossRef `10.37236/199`:** verified (`Barekat`, `Van Willigenburg`, vol `16`, `2009-08-31`, `is-referenced-by-count: 2`).
- **Environment numbering:** Section 5 (`L947`) has 10 numbered `theorem`-counter environments before `L1086` (`thm 5.1`, `rem 5.2`, `prop 5.3`, `prop 5.4`, `ex 5.5`, `rem 5.6`, `prop 5.7`, `ex 5.8`, `thm 5.9`, `ex 5.10`), so `L1086–1092` is **Conjecture 5.11**.
- **Verbatim match:** `TARGET.md` L26–102 matches `main.tex` L1084, L1086–1092, L227, L246, L262–268, L331–343, L351–353, L394–406, and L484 verbatim (including `L1084` *"confirmed for ribbons with up to 13 cells"*). `TARGET.md` L62 accurately flags the `main.tex` L284 example typo (`312 \bullet 2` vs `312 \bullet 11`).
- **CHARTER L15:** Full `iff` conjecture completely disproved at `n = 12` (smaller than the paper's claimed check up to `13`).

## 2. Counterexample & Proof Audit (`COUNTEREXAMPLE.md`)
- **Primary pair:** `alpha = (1, 5, 1, 2, 3)` and `beta = (1, 3, 2, 1, 1, 1, 3)` (`n = 12`), valid ribbons `(8,8,4,4,3)/(7,3,3,2,0)` and `(6,6,4,3,3,3,3)/(5,3,2,2,2,2,0)`. `D = (1, 3)`, `alpha = D \odot (D^t)^\circ \odot D`, `beta = D \cdot (D^t)^\circ \cdot D`, and `3 \bullet D = (1, 4, 1, 3, 3)` with `r_{3 \bullet D} != r_alpha`.
- **Minor defect #1 (`COUNTEREXAMPLE.md` L15):** The word printed for `beta` reversed `(3, 1, 1, 1, 2, 3, 1)` is `\odot\odot\,\cdot\,\cdot\,\cdot\,\odot\,\cdot\,\odot\odot\,\cdot`, which has only **3** `\cdot`s (length `10`); it is missing one `\cdot` and should be **`\odot\odot\,\cdot\,\cdot\,\cdot\,\cdot\,\odot\,\cdot\,\odot\odot\,\cdot`** (length `11`, matching `(1,1,0,0,0,0,1,0,1,1,0)`).
- **Equality proof (`L25–49`):** **SOUND.** Scaling `Q_k = 2^{k-1} q_k`, `4096 r_alpha = 4096 r_beta` matches all 9 integer terms and all 9 reduced fractions at `L41`; `Omega` injects into `Q[q_1, q_3, ...]` by `prop:qbasis`.
- **Non-factorability / violation of Conjecture 5.11 (`L51–77`):** **SOUND.** Block subwords for `d = 2, 3, 4, 6` match `L65–68` exactly (using `transpose = reverse(flip)` on bottom-left-to-top-right words, cross-checked directly against skew-diagram transpose/rotation). Note: the argument even holds under *any* parenthesization of `\bullet`/`\circ` (independent of `prop:assoc`), since any product of `>= 2` factors of size `>= 2` yields an outermost `u \bullet v` or `u \circ v` with `|u|, |v| >= 2`.
- **Minor defect #2 (`COUNTEREXAMPLE.md` L89):** Footnote says *"for `k = 1, 2`, `D_k = D_k^t`, so the pair collapses into a single `{id, ^t, ^o, (^t)^o}`-orbit"*. Actually, for **`k = 1`**: `D_1 = (1, 1) \neq (2) = D_1^t`! Because `(D_1^t)^\circ = (2) = D_1^t`, the pair is `3 \bullet (1,1) = (1,4,1)` vs `111 \bullet (1,1) = (1,1,2,1,1)`, which are NOT in the same 4-element orbit (`b_in_orbit_a=False`) — instead they satisfy Conjecture 5.11 since `111 = 3^t`. Only **`k = 2`** (`D_2 = (1, 2) = D_2^t`) collapses into a single orbit (`a = (1,4,2,2)`, `b = (1,2,2,1,1,2)`).

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_barekat.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `POLY_EQ_PASS: 9 terms matched across eq:Qrib, eq:Qtr, eq:Qribmult; r_{3.D} != r_alpha`
  - `TABLEAUX_PASS: m=1 (2), m=2 (13 terms), m=3 (91 terms); 3.D differs at m=2`
  - `ORBIT_AND_FACTOR_PASS: two disjoint 4-element orbits, 0 circ/bullet factorizations`
  - `EXHAUSTIVE_N12_PASS: scanned 2048 ribbons, class size = 8` (2 distinct primes/points mod `2^61-1` + exact confirmation)
  - `COMPANIONS_PASS: 5 pairs verified (exact eq, non-orbit, non-factorable)`
  - `k=1,2` check: `k=1: D=(1,1) Dt=(2,) same_D=False a=(1,4,1) b=(1,1,2,1,1) b_in_orbit_a=False eq_r=True`; `k=2: D=(1,2) Dt=(1,2) same_D=True a=(1,4,2,2) b=(1,2,2,1,1,2) b_in_orbit_a=True`.
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/barekat-0811.3801-ribbon-q-ce/verify.py`):** exit `0`:
  - `CHECK 0 PASS` .. `CHECK 5 PASS`, final line `PASS`.
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []` (pure Python integer arithmetic, zero imports, zero floats/div/pow).

## R2 Verification (`PASS`)
- `COUNTEREXAMPLE.md` L15 verified: `\odot\odot\,\cdot\,\cdot\,\cdot\,\cdot\,\odot\,\cdot\,\odot\odot\,\cdot` (length `11`, matches `(1,1,0,0,0,0,1,0,1,1,0)`).
- `COUNTEREXAMPLE.md` L89 verified: `k=1` correctly distinguishes `D_1 = (1,1) != (2) = D_1^t` and `((1,4,1),(1,1,2,1,1)) = (3 \bullet D_1, 111 \bullet D_1)` (allowed by Conjecture 5.11 since `111 = 3^t`); `k=2` correctly states `D_2 = (1,2) = D_2^t` collapsing to one orbit.
- `verify.py` unchanged (exit `0`, `CHECK 0..5 PASS`, `PASS`, `IMPORTS: []`, `AST_BAD: []`).
- **Gate 1 Verdict: `PASS`.**
