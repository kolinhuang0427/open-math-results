# Gate 1 Check — `benabbas-fsttcs2011.41-sa-sdp-taylor` (`check-1`)

**Verdict: PASS** *(theorem and complete proof are 100% sound; 3 tiny non-blocking proof slips + 1 code nit noted below so `scout-1`/Gate 3 can patch them cleanly)*

## 1. Files & Primary Source Verified
- `TARGET.md` (53 lines), `PROOF.md` (190 lines), and `verify.py` (354 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*benabbas*` contains only this target; `austrin-2012-max-bisection-gw` in `INDEX.md` is distinct).
- Primary source fetched cleanly (`scratch/benabbas11/paper.pdf`, `LIPIcs.FSTTCS.2011.41.pdf`, 14 pp., CC-BY-NC-ND 3.0):
  - `Lemma 5.10` and `Conjecture 5.12` (§5.3, p. 52 / PDF p. 12): verbatim match with `TARGET.md:19-22` (incl. `"Set t be any even integer"`).

## 2. Line-by-Line Proof Audit — SOUND
- **Step 1 (Normalization & binomial split):** `r = (1-ζ)/(1+ζ) ∈ (3/5, 1)`, `δ = 1 - r = 2ζ/(1+ζ) ∈ (8/5 ζ, 2ζ)`, `q = √(δ/2) = √(ζ/(1+ζ)) ∈ (0, 1/2)`, `1 - q^2 = 1/(1+ζ) ∈ (4/5, 1)`, `q^2 ∈ (4/5 ζ, ζ)`, `η = 2αζ^3/(1+ζ) = αζ^2 δ ∈ [0, ζ^2 δ]`, and `D_ζ(x) = √r(F_0^{(s)}(x) + E(x))` analytic on `|x| < 1`. Every algebraic identity checked.
- **Step 2 / Lemma 1 (Mehler–Hermite–Gaussian integral):**
  - Self-contained Fourier–Gaussian derivation of Mehler's formula (1)–(2) checked (signs, Jacobian `1`, Gaussian integrals, `|x| < 1` domination via `2|xts| ≤ |x|(t^2+s^2)`).
  - Eq. (4) checked via `M_{k+j}/M_k = (k+1/2)_j`, `(2j)! = 4^j (1/2)_j j!`, and Kummer's transformation `_1F_1(k+1/2; 1/2; -z) = e^{-z} _1F_1(-k; 1/2; z)`.
  - Eq. (3) checked via Gamma integral `A^{-j-1/2}`, `1 - δ = r`, Fubini (`r(1+x) > 0` for `x ∈ (-1, 1)`), and `u = τ^2` cosine-Gaussian integral.
  - Change of variables `w = v/√r` yields `a_n^{(k)}(ζ) = (√π r^k / M_k) ∫_0^∞ w^{2k} e^{-(1-q^2)w^2} ψ_n(qw)^2 dw > 0` for all `n, k ≥ 0, ζ ∈ (0, 1)`. *(Minor slip on line 77 noted below.)*
- **Step 3 / Lemmas 2–3 (Wallis & Sonin energies):**
  - Wallis bounds `1/√(4m+1) ≤ W_m ≤ 1/√(2m+1)` hold for all `m ≥ 0` *(minor diff typo `4m+1` for `1` on line 93 noted below)*.
  - Harmonic-oscillator ODE `ψ_n'' + ω_n^2 ψ_n = 0`, ladder identity, `F_n' = -2y ψ_n^2 ≤ 0`, `E_n' = 2y(ψ_n')^2/ω_n^4 ≥ 0` on `[0, √(2n+1))`.
  - Lemma 3(1)–(3) checked completely (`2π < 16`, `18π < 64`, `2n/(2n+1) ≥ 2/3`, integration by parts + AM–GM giving `(b-a)/(32√(n+1))` for `b - a ≥ 4/√(n+1)`).
- **Step 4 / Lemmas 4–5 (Two-sided bounds):**
  - Lemma 4 (`a_n^{(k)}(ζ) ≤ A_s / √(n+1)` with `A_s = 2^{s+2} + 2(4(s+1))^s`): holds for all `0 ≤ k ≤ s, n ≥ 0` *(minor slip on line 133 at `k = 1, 2` noted below — final constant `A_s` still holds with huge room to spare!)*.
  - Lemma 5 (`c_s = 2(3/5)^s / (s! · 15728640 · 64^{2s})`): every constant verified (`192`, `3072`, `3072·80 = 245760`, `3·64·5·65536/4 = 15728640`), Case 1 (`n+1 ≥ 64/q^2`), Subcase 2a (`n` even, MVT), Subcase 2b (`n` odd, FTC on `ψ_n''` and `ψ_n'`).
- **Step 5 (Perturbation & conclusion):**
  - `s = 0` immediate from Lemma 1.
  - `s ≥ 1`: Range A (`n+1 ≤ 1/δ`) yields `S_{n,m} ≤ 4ζ^3 √(n+1)`; Range B (`n+1 > 1/δ`, noting `n ≥ 2` and `δn/2 > δ(n+1)/4`) yields `S_{n,m} ≤ 4(4s)^s ζ^2 (n+1)^{-1/2}`; bridge on `1/δ < n+1 < 64/q^2` uses `(n+1)^{-1/2} < δ(n+1)^{1/2} ≤ 2ζ(n+1)^{1/2}`; `C_s = 8 · 2^s (4s)^s A_s` and `ζ_0(s) = min(1/4, √(c_s/(2C_s))) > 0` yield `d_n ≥ (√r/2) a_n^{(s)}(ζ) > 0` for all `n ≥ 0`.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_benabbas11.py`, exact `Fraction`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_BENABBAS11_ALL_OK` (`EQ4_KUMMER_OK k=0..7 deg=12`, `LEMMA1_EXACT_OK k=0..4 n=0..14`, `WALLIS_AND_CONSTANTS_OK` incl. Lemma 4 true `M_k` tail check `k=0..6`, `D_ZETA_POS_OK s=0..4 deg=25`).
- **Finder's `verify.py`** (`lines=354`):
  - AST audit: `imports=['ast', 'builtins', 'os', "fractions:['Fraction']"]`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/benabbas-fsttcs2011.41-sa-sdp-taylor/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`MEHLER_IDENTITY=PASS degrees=19`, `LEMMA1_EXACT_MOMENTS=PASS checks=150`, `WALLIS_AND_CONSTANTS=PASS m_max=200`, `EXPLICIT_THRESHOLDS=PASS s_cases=5`, `STEP5_BINOMIAL_DECOMP=PASS s_cases=4`, `CONJ512_EXACT_POS=PASS coeffs=1296`).

## 4. Non-Blocking Nits (recommend quick polish before Gate 3)
1. **`PROOF.md:133` (Lemma 4 proof):** Claims `M_k = (√π/2)(1/2)_k ≥ √π/2`, which fails at `k = 1` (`M_1 = √π/4`, `√π/M_1 = 4`) and `k = 2` (`M_2 = 3√π/8`, `√π/M_2 = 8/3`). The stated bound `A_s = 2^{s+2} + 2(4(s+1))^s` remains completely valid for all `0 ≤ k ≤ s`: `(1/2)_k ≥ 1` holds for `k = 0` and `k ≥ 3`, while for `k = 1`, `4(4/e) < 16 = 2(4·2)^1`, and for `k = 2`, `(8/3)(8/e)^2 < 25 < 288 = 2(4·3)^2` (checked in clean-room `check_benabbas11.py`).
2. **`PROOF.md:93` (Lemma 2 proof):** Prints `(2m+1)^2(4m+5) - (2m+2)^2(4m+1) = 4m + 1 > 0`; the exact difference is `1 > 0` (inductive step still holds).
3. **`PROOF.md:77` (Lemma 1 proof):** States Tonelli applies for `x ∈ (-1, 1)` because every term is nonnegative; in fact terms are nonnegative for `x ∈ [0, 1)`, and for general `x ∈ (-1, 1)` Fubini applies by replacing `x` with `|x|` (since `1 - 2q^2|x|/(1+|x|) > 1 - q^2 > 0`).
4. `verify.py:124`: leftover unused local variable `p = deg_y.bit_length() - 1  # unused?`.

## 5. Residuals (Gate 2/3)
- Awaiting `watch-3` Gate 2 note.
