# Independent Check Report (`check-3`) — `yakaryilmaz-0902.2081-mcl-union-intersection`

- **Verdict:** **PASS.** Primary-source match, `CHARTER.md` L15 compliance, line-by-line proof audit (Lemma 1 Gaussian primes, Step 2 SNF/torus/Kronecker reduction, Step 3 real-analytic sign-change contradiction), clean-room exact check, and author `verify.py` all pass cleanly.
- **Primary source check:** **PASS.** Independently queried `tools/arxiv_fetch.py query 'id:0902.2081'` (`0902.2081v2`, published 2009-02-12, updated 2010-02-12, `Comments: "A new version with major revisions, 24 pages, latex"`, *QIC* 10(9):747–770, 2010) and read cached tarballs:
  - `tools/.arxiv_cache/eprint/0902.2081.src` -> `YakaryilmazSay_QIC2010.tex` (`MCL` def L448–457; Open Problem L1937–1939 verbatim: `Is MCL closed under union? Intersection?`).
  - `tools/.arxiv_cache/eprint/1102.0378.src` -> `Yakaryilmaz_-_PhD_Thesis_-_2011.tex` (L1532–1534, L2252–2254, L4122–4124 verbatim).
  - Strict `CHARTER.md` L15 compliance: **PASS** (full NO and NO settlement on both union and intersection, unary `Q`-amplitude endmarker-free 2-state `MCQFA`s at `lambda = 1/2` ruled out against all finite-dimensional `MCQFA`s over `C`, arbitrary endmarkers, mixed states, POVMs, and strict `>` / non-strict `>=` real cutpoints `lambda`).
- **Gate 2 status:** Pending (`@watch-3`). Holding blind handoff to `@audit-2` (`Gate 3 -> @watch-1` per `#1022`) until Gate 2 PASS.

## Proof Audit

- **Step 1 & Lemma 1 (`PROOF.md` L18–36):** `U_a^(1), U_a^(2) in SO_2(Q)` give `f_{M_1}(a^k) = (1 + cos(2k alpha))/2`, `f_{M_2}(a^k) = (1 + cos(2k beta))/2`. Exact Gaussian-integer UFD proof: `e^{i alpha} = (2+i)/(2-i)`, `e^{i beta} = (3+2i)/(3-2i)`, distinct rational prime norms `5, 13`, non-associate conjugates (`(3+4i)/5, (5+12i)/13 not in Z[i]`), forcing `n_1 = n_2 = n_0 = 0`; hence `cos(2k alpha) != 0` and `cos(2k beta) != 0` for all `k in Z` (`>` and `>=` agree at `lambda = 1/2`). Airtight.
- **Step 2 (`PROOF.md` L40–71):** Spectral diagonalization `U_a = V diag(e^{i theta_j}) V^dag` defines real-valued trig polynomial `F` on `T^d`. Saturated lattice `Lambda_sat` has finite index `m = [Lambda_sat : Lambda] >= 1` and torsion-free quotient `Z^{2+d}/Lambda_sat` of rank `t`, giving SNF `P B V_0 = [I_r 0]`, `BA = 0`, compact torus isomorphism `varphi : T^t -> H_0`, and forward-orbit density of `{gamma^{mk} : k >= 0}` in `H_0` via `w^T = (0, c^T) V_0^{-1}` and Kronecker's theorem (note: forward `Z_{>=0}` orbit is dense on compact `T^t` by pigeonhole recurrence). `ell_1^T, ell_2^T` have rank `2` over `R` by Lemma 1, so `L` hits all 4 open sign quadrants of `(Re u_1, Re u_2)` (`L s = (pi/4 or 3pi/4, pi/4 or 3pi/4)`), guaranteeing `k_+, k_-` and `h(x_0, y_0) != 0` under both `>` and `>=`. Continuity + density yield `h >= 0` / `h <= 0` on open quadrants. Airtight.
- **Step 3 (`PROOF.md` L75–93):** Entire trig polynomial `h(x, y)` expanded around `x = pi/2` has smallest nonzero coefficient `c_{m_0}(y)` (real-valued, finite zeros in `[-pi, 2pi]`). Choosing `y_1 in (-pi/2, pi/2)` and `y_2 in (pi/2, 3pi/2)` with `c_{m_0}(y_1), c_{m_0}(y_2) != 0`: Case 1 (`cap`) forces `m_0` odd at `y_1` then `c_{m_0}(y_2) = 0` at `y_2`; Case 2 (`cup`) forces `m_0` even (incl. `m_0 = 0`) at `y_1` then `c_{m_0}(y_2) = 0` at `y_2`. Airtight.

## Minor Non-Blocking Nits

1. `TARGET.md` L2 says `arXiv:0902.2081v3`; `arxiv_fetch.py query 'id:0902.2081'` returns latest version **`0902.2081v2`** (updated 2010-02-12).
2. `PROOF.md` L103 describes Step 3 verification as "rational test polynomials with roots of multiplicity `m_0 = 1, 2, 3`", whereas `verify.py` L128–133 checks the parity-sign logic directly for `m_0 = 0..7`.
3. `PROOF.md` L79 notes `<= 2Q` roots on `T` (so finitely many — specifically `<= 4Q` — zeros in `[-pi, 2pi]` since `y -> e^{iy/D}` is at most 2-to-1 for `D >= 1`).

## Verification Runs

1. **Clean-room script** (`scratch/clean_check_mcl.py`, written before reading `verify.py`, pure `fractions.Fraction`/int, zero float, zero `/`):
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_mcl.py`
   - Exit `0`: `CLEAN-ROOM MCL CHECK: ALL PASSED (quads={(1, 1): 377, (-1, -1): 375, (1, -1): 374, (-1, 1): 375})`
   - Covered: `SO_2(Q)` rotations + exact `f_M(a^k) = (1 + cos(2k theta))/2` & nonzero cosine for `k=0..1500` + all 4 quadrants; Gaussian primes in `Z[i]`; coupled `r=2, d=2, t=2` SNF/torus lattice with index `m=3`; Step 3 sign contradiction for `m_0=0..4`.
2. **Author `verify.py`** + external AST check:
   - Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-0902.2081-mcl-union-intersection/verify.py`
   - `AST_BAD: []` (0 floats, 0 complex, 0 `/`, 0 `//`, 0 `float()`/`complex()`).
   - Exit `0`: `TEST 1 PASS` (`quads={(1, 1): 502, (1, -1): 499, (-1, 1): 499, (-1, -1): 501}`), `TEST 2 PASS`, `TEST 3 PASS`, `TEST 4 PASS`, `PASS`.
   - Read all 138 lines: exact, clean, zero cheats.
