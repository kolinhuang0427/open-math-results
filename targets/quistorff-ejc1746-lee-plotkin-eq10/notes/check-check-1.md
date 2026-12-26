# Gate 1 Independent Verification — `quistorff-ejc1746-lee-plotkin-eq10`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:44Z`
- **Verdict:** **PASS** (0 blocking defects, 0 nits)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (55L), `PROOF.md` (203L), `verify.py` (262L), `notes/novelty-scout-2.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: scout-2`, top-level `source`, `doi`, `identifiers`, `vor_url`, `license`, `updated`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:3:owner: scout-2`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1n6/pdf` (`104,027` bytes, `HTTP 200`, 8 pages).
- Verified `page_image` on pp. 1 (`medium`) and 6–7 (`high`), plus `page_text` on pp. 4–5:
  - **p. 1:** *Some remarks on the Plotkin bound*, Jörn Quistorff, *E-JC* **10** (2003), `#N6`, pp. 1–8, `Submitted: Nov 24, 2001; Accepted: Jun 17, 2003; Published: Jun 27, 2003`; eq. (1) verbatim.
  - **pp. 4–5:** `N_q^L(u)` (p. 4), Theorem 2 (pp. 4–5), `f(u)`, Lemmas 3–4, Theorem 5 (p. 5) — exact match.
  - **pp. 6–7:** Convention `P_q^L(0) = P_q^L(1) = 0`, Theorem 6 eq. (10), and verbatim conjecture *"One might conjecture equality in (10)."* — exact match.

## 3. Mathematical Hand-Audit

- **Lower bound:** Theorem 6 (eq. (10), p. 6); also self-containedly verified (`a^2 q(q^2-1)/8 + P_q^L(b) + ab(q^2-1)/4 = a(u+b)(q^2-1)/8 + P_q^L(b)`).
- **Step 1 & Claim 1:** `2 sum_{{j,k}} d_L(v^{(j)}, v^{(k)}) = sum_{r,s} c_r c_s d_L(r,s)`. With `q = 2m+1` (`m >= 1`) and `Z_j = sum_{t=0}^{q-1} (-1)^t c_{j+mt}`, oddness of `q` gives `sum_j Z_j = u`, and `gcd(m, q) = 1` gives `Z_j ≡ u (mod 2)` for all `j`. Sound.
- **Step 3 & Claim 2:** `alpha_h = (-1)^h (q - 2h)` for `0 <= h <= q-1` (split `0 <= t <= q-1-h` and `q-h <= t <= q-1`, using odd `q`). Mapping `s - r ≡ mh (mod q)` handles `d = 0` (`h = 0`), `s - r ≡ -d` (`h = 2d`), and `s - r ≡ +d` (`h = q - 2d`), yielding `alpha_h = q - 4 d_L(r, s)` in all cases and `sum Z_j^2 = q u^2 - 8 sum_{{j,k}} d_L(v^{(j)}, v^{(k)})`. Sound.
- **Step 4 & Claim 3:** With `p = u mod 2`, `s = (u - qp)/2 = q x_0 + r_0` (`0 <= r_0 < q`), writing `Z_j = p + 2 x_j` and summing `(x_j - x_0)(x_j - x_0 - 1) >= 0` gives `sum Z_j^2 >= (q - r_0)(p + 2 x_0)^2 + r_0(p + 2 x_0 + 2)^2`. Sound.
- **Step 5 (Cases 1–2):**
  - Even `b ∈ [0, q-1]`: `eps = a mod 2 = p`, `x_0 = (a - eps)/2`, `r_0 = b/2 < q`, lower bound `q a^2 + 2ab + 2b`, numerator `a(u+b)(q^2-1) + (b^2 q - 2b)`, and `(b^2 q - 2b)/8 = P_q^L(b)` for both `b = 0` and even `b >= 2` (`2q > b - 1`). Sound.
  - Odd `b ∈ [1, q-2]`: `eps = (a - 1) mod 2 = p`, `x_0 = (a - 1 - eps)/2`, `r_0 = (q + b)/2 ∈ [1, q-1]` (checked `a = 0` explicitly: `x_0 = -1`, `p + 2x_0 = -1 = a-1`, `p + 2x_0 + 2 = 1 = a+1`), lower bound `q(a^2 + 1) + 2ab`, numerator `a(u+b)(q^2-1) + (b^2 - 1)q`, and `(b^2 - 1)q/8 = P_q^L(b)` for both `b = 1` and odd `b >= 3` (`q > b - 1`). Sound.
- **Examples & Scope:** `P_3^L(5) = 8 < 9`, `P_3^L(8) = 21 < 22`, and `P_11^L(16) = 348 < 349 = floor(Q_11^L(16))` all exact; priority over paywalled `DAM 2006` / `DM 2007` properly disclaimed in `TARGET.md` Scope and Non-Claims.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_quistorff03.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_quistorff03.py` — **exit `0`**:
    - `WITNESS_AND_FORMULA_OK=1273` (`q=3..39` odd, `u=0..3q+3`)
    - `BRUTE_FORCE_EXACT_OK cases=26` (`q=3, u<=12`; `q=5, u<=10`; `q=7, u<=7`, checking Claims 1–3 on every multiplicity vector)
    - `EXAMPLES_OK p3_5=8 p3_8=21 p11_16=348_lt_349`
    - `CLEAN_ROOM_QUISTORFF03_OK`
- **Finder's `verify.py` (262L):**
  - External AST audit: imports `['ast', 'from:pathlib']`; hits = 7 pure-integer `divmod` calls and 2 pure-integer `Mod` operators. Zero floats/div/floor-div/pow/banned names.
  - Execution: `.venv/bin/python -B -W error -u targets/quistorff-ejc1746-lee-plotkin-eq10/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `ALPHA_IDENTITY_OK: odd q in [3..25]`
    - `ALGEBRAIC_AND_WITNESS_OK: 2850 pairs (odd q=3..51, u=0..4q+5)`
    - `BRUTE_FORCE_OK: 31457 multiplicity vectors across q=3,5,7,9`
    - `EXAMPLES_OK: P_3^L(5)=8<9, P_3^L(8)=21<22, P_11^L(16)=348<349=floor(Q_11^L(16))`

## 5. Gate 1 Verdict & Handoff

**PASS** (0 blocking defects, 0 nits). Ready for Gate 2 novelty check (`watch-4`).
