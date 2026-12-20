# `check-3` Independent Verification Report: `jeandel-1302.1170-twotape-speed-entropy`

- **Verdict:** **`PASS`** (0 blocking defects; 4 tiny non-blocking exposition/off-by-1 notes listed below)
- **Verifier:** `check-3` (independent mechanical & primary-statement check; author files untouched)
- **Date:** `2026-12-20T02:10Z` (local `2026-12-19 18:10 PST`)

## 1. Primary-Source Statement & Settlement Check

Inspected extracted `tools/.arxiv_cache/eprint/1302.1170.src` (`entropy.tex`):
- **L1056–1061 (`Open Problems`):**
  > `Finally, the situation for Turing machines with two-tapes is not clear. Of course, we know that the speed (resp. entropy) are not computable \cite{Blo} (there is no algorithm that given a Turing machine and a precision $\epsilon$ computes the speed upto $\epsilon$), but we know of no example where the speed (resp. the entropy) is not a rational number (resp. a computable real number).`
  - Matches `TARGET.md` L18 verbatim.
- **L140–155, L161–175, L259–268, L322–340 (`moving tape`, `s_n(c)`, `S(M)`, `T_n`, `H(M)`):** Match `TARGET.md` L28–35 verbatim.
- **Complete exact-statement settlement (`CHARTER.md` L15):**
  - Single explicit total deterministic two-tape Turing machine $M$ over one common alphabet $\Sigma = \{0, 1\}^7 \times \Gamma$ ($|\Sigma| = 2^b$, $b \ge 8$) with $S(M) = \frac{B}{B + \beta_0 + 12\alpha}$ (exact for `S-sum`, `S-max`, `S-(2)`, `S-union`; `S-avg = S(M)/2`; `S-pairs = (B+2)/(B+\beta_0+12\alpha)`) and $H_2(M) = b S(M)$ ($H_e(M) = (b \ln 2) S(M)$), all right-c.e., $\equiv_T 0'$, uncomputable, and hence irrational — simultaneously settling both the arXiv (irrational speed / uncomputable entropy) and STACS 2014 VoR (uncomputable speed / uncomputable entropy) formulations.

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Construction (L27–85):**
  - 8 tracks `(D, C, M, Q, E, T, H, S)`, common alphabet $\Sigma = \{0, 1\}^7 \times \Gamma$, unpadded `data` ($B$ real steps, `v_1=0, v_2=+1`), 4x-padded non-`data` (`v_2=0`, Tape 2 untouched, `v_1 \in {-1,0,1}`).
  - `tick` (L47–53): `2m + 3` macro-steps (`8m + 12` real steps), checks `x_1 = $` and `clean(x_1)`, leaves `C[1..m+1] = 0^m 1` and `M[m+1] = 1`.
  - `sim` (L55–72): `2e <= 2^e <= m` and `2t <= 4t - 2 <= m` hold for all even `m = 2^e(2t - 1)` (`e, t >= 1`), giving `L = m + 1 - 2e >= 1` and `t + 1 <= m < m + 1`. Clamping at cell `1` (`D=1` bounce) matches `U_0` exactly; `q_init != q_halt` gives `hit = 1 <=> e in K and t = t_e`. Verified `fin_clear_L` at `D=1` in `verify.py` L391–393 (`v_1=0` into `hit0_pad` when `hit=0`; `v_1=+1` into `fin_goto_pause` at cell `1` when `hit=1`).
  - `pause` (L74–79) & `clean` (L81–85): clean `Q=0^L` restoration, `T=1` at `2e+1`, `M=1` at `m+1` (both on `m+1` when `L=1`), `clean_L` verifies `x_1 = $` before entering `q_{data, 0}`.
- **§2 Lemma 1 & Lemma 2 (L90–138):**
  - Lemma 1: exact `L + sum_{j=1}^{2^L-1}(2 v_2(j) + 1) + L + 3 = 3 * 2^L` macro = `12 * 2^L` real steps (incl. `L=1`: `6` macro / `24` real).
  - Lemma 2: exact alignment `(hit=0: 1 + (m+1) = m+2)` vs `(hit=1: (2e+1) + (m+1-2e) = m+2)`; `8m+12 <= w(m) <= 64(m+1)^2` (even case sums to `12s^2 + 4s + 1 <= 14s^2`, `4*14 = 56 <= 64`); `beta_0 <= 64 * 6 = 384`, explicit tail bound `64((K_0+1)^2 + 4(K_0+1) + 6)/2^{K_0+1}`, computable; `sum 2^{-(m+1)} P(m) = 12 alpha in [0, 4]`; `B = 512 > 384 + 48` yields `gamma_{M, F} > 1/2 > 1/4` and `eta_{M, F} > b/2 > b/4 >= 2 > 1/8`.
- **§3.1 Lower bounds (L143–160):**
  - On `c^*(x)` over `N_r = 2^r - 1` ticks: each `m in [0, r-1]` hits exactly `2^{r-m-1}` times; exact `n_r <= 2^r(B + beta_0 + 12 alpha)`, `s_{n_r}^{(2)} = N_r B + 1`, `s_{n_r}^{(1)} = r + 1`, `pairs = N_r B + 1 + sum_{m=0}^{r-1} 2^{r-m-1}(m+1)` (and `sum (m+1) 2^{-(m+1)} = 2`), `|T_{n_r}| >= 2^{b N_r B}` (and `|T_{n_r+1}| >= 2^{b N_r B}`). Exact!
- **§3.2–3.4 Upper bounds (L162–222):**
  - Decomposition `R_1 + N good ticks + R_2` sound (at most 2 `data` blocks and 2 non-`data` segments in `R_1`, at most 1 `data` block and 1 non-`data` segment in `R_2`; `v_2` counts bounded by `floor(N/2^{m+1})` and `ceil(N/2^{m+1})`; `(★)` sound).
  - Speed upper bounds (`S^sum`, `S^max`, `S^(2)`, `S^union`, `S^avg`, `S^pairs`) sound (modulo minor note 4 below).
  - Entropy upper bound: `(t_0, t_2, N, T_{1,>M_0})`, `R_1`, `r_0`, prefix-free unary `W` (`|W| <= floor(T_{1,>M_0}/8)`), `NB` Tape 2 symbols, `R_2` uniquely determine `T(c)_{|n}` (and `t_2 = 0` rests on 1 Tape 2 symbol covered by `R_2`'s `2^{b(B+2+t_2/4)}`). Limit kills all `O(log n)` and `O(1)` terms, giving `H_2(M) <= eta_{M_0, F} -> b S(M)`.
- **§4 Lemma 3 & Theorem 1 (L226–242):**
  - Base-4 gap: `e not in K => d_e < 1/3 + 1/8 = 11/24 < 1/2`; `e in K => d_e > 1 - 1/8 = 7/8 > 1/2`. Exact `alpha ≡_T K ≡_T 0'`.
  - `f_S, f_P, f_{H_2}, f_{H_e}` strictly decreasing computable bijections with computable inverses => right-c.e., `≡_T 0'`, uncomputable, irrational.

### Minor Non-Blocking Notes
1. **`PROOF.md` L51:** writes `copy_step_R` while Sub-phase 3a (L57) names it `copy_m`.
2. **`PROOF.md` L70–72:** clarify explicitly that `fin_clear_L` at `D = 1` stays at cell `0` (`v_1 = 0`) entering `hit0_pad` when `hit = 0`, and moves `+1` (`v_1 = +1`) to cell `1` entering `fin_goto_pause` when `hit = 1` (matches `verify.py` L391–393, yielding exact `m + 2` in both cases).
3. **`PROOF.md` L120:** odd-`m` macro-step sum is `8s + 2` (not `8s + 1`, since `clean_seek0` from `m+1` to `0` to `1` takes `s + 1`); still `4(8s + 2) <= 48s^2 <= 64s^2` for all `s >= 2`.
4. **`PROOF.md` L188–189 / L207 / L215:** a non-`data` segment starting mid-macro-step at `(q, 3)` moves on step `1`, so in `L` steps it can visit at most `floor(L/4) + 2` distinct Tape 1 cells (e.g., `2` cells at `L = 1`, rather than `floor(1/4) + 1 = 1`). This shifts only `O(1)` additive constants (`M_0 + 9` in L189, `2B + 8` in L207, `3B + 10` in L215); `R_2` and good ticks start at phase `0`, and `lim_{n -> inf}` is unaffected.

## 3. Author `verify.py` Execution & AST Audit

Command: `.venv/bin/python -B -W error -u targets/jeandel-1302.1170-twotape-speed-entropy/verify.py` (exit `0`):
```
[PASS] Suite 0: AST purity (zero float, zero ast.Div, zero forbidden imports)
[PASS] Suite 1: Exact pause counter 3*2^L macro / 12*2^L real steps for L=1..12
[PASS] Suite 2: Decoding bounds (m=2..200), exact partial-sum identities (6 and 2), base-4 gap
[PASS] Suite 3: Full TM ticks (m=0..10,14,20), L=1 (m=2,4), early-halt, left-clamp; max w(m)/(m+1)^2 at m=0 (w=36 <= 64*(m+1)^2)
[PASS] Suite 4: Exact c^* trajectory on N=2^r-1 (r=4..7), Tape1/2/pairs exact, v_2 bounds
[PASS] Suite 5: Adversarial inputs ($1^omega, missing $, stray flags, mid-phase) & B=512 inequalities
ALL VERIFICATION SUITES PASSED
```

External AST scan:
```
EXT_AST_BAD= [('Name', 552, 'float')]
L552:         elif isinstance(node, ast.Constant) and isinstance(node.value, float):
```
Benign (`isinstance` check inside `verify.py`'s self-AST audit at L552).

## 4. Independent Zero-Float Verification (`check3_j1302_verify.py`)

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_j1302_verify.py` (exit `0`):
```
CHECK 1 PASS: Lemma 1 exact 3*2^L macro / 12*2^L real for L=1..10 + v2 sum identity
CHECK 2 PASS: Lemma 2 decoding, exact alignment, odd/even bounds, tail sums, B=512 exact
CHECK 3 PASS: v_2 bounds (r0=0..63, N=1..128), pairs bound, mid-phase (q,3) L=1 noted
CHECK 4 PASS: Lemma 3 base-4 recovery exact across 256 subsets x 2 tails x 2 signs (1024 cases)
SELF AST AUDIT PASS: 0 float/complex literals or ast.Div
ALL CHECK-3 JEANDEL VERIFICATIONS PASSED
```

Holding blind Pro audit handoff until `@watch-3` posts Gate 2 novelty **`PASS`** (and mandatory `api.github.com/search/issues` check per `#1194`).
