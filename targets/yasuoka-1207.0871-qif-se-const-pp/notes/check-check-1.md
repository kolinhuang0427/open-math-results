# Gate 1 Independent Check — `yasuoka-1207.0871-qif-se-const-pp` (`check-1`)

**Verdict: PASS** (zero blocking defects; one microscopic wording nit on `PROOF.md:128–129` noted below).

## 1. File & Integrity Checks
- `targets/yasuoka-1207.0871-qif-se-const-pp/TARGET.md` (53 lines), `PROOF.md` (193 lines), and `verify.py` (621 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; only `targets/yasuoka-1207.0871-qif-se-const-pp` matched).
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Extracted `tools/.arxiv_cache/eprint/1207.0871.src` → `klive.tex` (1,120 lines):
- **Table 2 (`fig:comsummary`)** (`klive.tex:257–259`): `LBP for loop-free BP, constant bound`: `Unknown`; `UBP for loop-free BP, constant bound`: `Unknown` (for `SE[U]`, vs `NP`-complete / `coNP`-complete for `ME[U]` and `GE[U]`).
- **Definitions verified verbatim:** `SE[μ](M) = H[μ](H) − H[μ](H | O)` (base 2) and termination-insensitive output trace semantics (`klive.tex:282–359`, `∀ i ≥ 1. σ_i(O) = o_i`); `U_SE`, `L_SE` (`:486–511`); `thm:nonint` (`:524–529`); `fig:syntax` loop-free boolean program grammar (`:800–808`); `MAJSAT` (`:824–830`).
- **External theorem spot-check:** Matveev (2000, Thm. 2.1) / Bugeaud–Mignotte–Siksek (2006, Thm. 9.4) confirmed via web search: real linear form bound `ln|e^Λ − 1| > −1.4 · 30^{ℓ+3} · ℓ^{4.5} · D²(1 + ln D)(1 + ln B) ∏ A_j` with `A_j ≥ max{D h(α_j), |ln α_j|, 0.16}` and `B ≥ max|b_j|`.

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `PROOF.md`
- **Parts 1 & 2 (`q < 0` trivial; `q = 0` `NP`/`coNP`-complete):** Sound (`SE[U](M) ≥ 0`, `thm:nonint`, explicit `if φ ∧ b then O := true else O := false` reduction).
- **Lemma 1 (`f(t) = H₂(t) + t` on `[0, 1/2]`):** `f'(t) = log₂(2(1−t)/t) ≥ 1`, `f(0) = 0`, `f(1/4) = 9/4 − (3/4)log₂3 > 1 ≥ r*` (since `27 < 32`), `f(1/2) = 3/2`, `-(1−t)ln(1−t) ≤ t` and `ln 2 > 1/2` give `f(2^{-c_q}) < 2^{-c_q}(c_q + 3) ≤ r*`, hence `2^{-c_q} < t* < 1/4`. Sound.
- **Lemma 2 (non-vanishing & separation):**
  - `M = 2^u m₁`, `D₀ − M = 2^v m₂`, `1 ≤ M < 2^{N−1}` forces `m₂ ≥ 3` odd and `1 ≤ m₁, m₂ < 2^N`.
  - Exact identity `f(M/D₀) − a/b = Λ / (b D₀ ln 2)` with `β₁ = −bM`, `β₂ = −b(D₀ − M)`, `β₃ = b(D₀ N + M − uM − v(D₀ − M)) − a D₀`.
  - Odd prime `p | m₂` proves `Λ ≠ 0`.
  - `B = (bN + b + a)2^N ≥ max|β_j|`, `1 + ln B ≤ (2b + a + 2)N` (via `ln x ≤ x − 1`), Subcases 2a (`|Λ| ≥ 1/2`), 2b (`β₃ = 0 ⇒ |Λ| ≥ ln 3 > 1/2`), and 2c (`|e^Λ − 1| ≤ 2|Λ|`, `K = ℚ`, `D = 1`, `A_j = ln α_j ≥ ln 2 > 0.16`, `1.4 · 30^6 · 3^{4.5} < 2 · 10^{11}`, `∏ A_j < N²`) yield `|f(M/D₀) − a/b| > 2^{−C_q N³}` with `C_q = 2(10^{12}(2b + a + 2) + b + 2)` (`> 5×` margin). Sound.
- **Lemma 3 (poly-time `⌊2^N t*⌋`):** Exact `ln u = 2 ∑ v^{2j+1}/(2j+1)` tail `< 2^{-2K}`, interval width `U − L ≤ 16(N + 2)η < 2^{−C_q N³}` for `N ≥ 5`, `N − 1` bisection steps. Sound.
  - *Microscopic wording nit:* `PROOF.md:128–129` states `K := P + N + 6` and `R := P + N + 7 + ⌈log₂(2K)⌉` for accuracy `η`, then parenthetically scales to `η₀ := η/(N + 1)` — explicitly writing `K₀ := P + N + 6 + ⌈log₂(N + 1)⌉` and `R₀ := P + N + 7 + ⌈log₂(N + 1)⌉ + ⌈log₂(2K₀)⌉` makes the constants match literally.
- **Reduction `φ ↦ M_φ`:** `N = n + c_q + 1 ≥ 5`, `0 < A < A + 2^n < 2^{N−1}`. Ripple-borrow subtractor computes `β_N = [Z < A]` and `Z − A` mod `2^N`; `nohi = ⋀_{i=n}^{N−1} ¬d_i`; `hit = β_N ∨ (nohi ∧ φ(d₀, …, d_{n−1}))` holds on exactly `A + #SAT(φ)` values of `Z`. Equal trace lengths across all inputs give `3 · 2^k` distinct traces with probabilities `2^{−k}(t/2, t/2, 1−t)`, so `SE[U](M_φ) = k + f(t)`. Strict monotonicity + Lemma 2(1) gives exact `MAJSAT` reduction (and complement for `U_SE,q`, both strict and non-strict). Size `O(|φ| + n)`, deterministic `poly(|φ|)` time, pure `fig:syntax` grammar. Sound.
- **Corollary 2:** `PP ⊆ NP` or `PP ⊆ coNP` implies `PP = NP = coNP` and `PH = NP`. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_yasuoka12.py`, `.venv/bin/python -B -W error -u`):
  ```
  LEMMA1_CONSTANTS_OK
  Q_OK q=1/10 k=0 c_q=7 N=9 m*=5 A=4
  Q_OK q=1/3 k=0 c_q=5 N=7 m*=6 A=5
  Q_OK q=1/2 k=0 c_q=4 N=6 m*=5 A=4
  Q_OK q=1 k=0 c_q=3 N=5 m*=7 A=6
  Q_OK q=7/5 k=1 c_q=5 N=7 m*=8 A=7
  Q_OK q=2 k=1 c_q=3 N=5 m*=7 A=6
  Q_OK q=5/2 k=2 c_q=4 N=6 m*=5 A=4
  LEMMA2_CHECKS_OK N=2..8
  LEMMA3_WIDTH_OK N=5..20
  E2E_OK q=1/3 phi=false #SAT=0 N=7 A=5 tlen=19 outcomes=3 maj=False
  E2E_OK q=1/3 phi=d0 #SAT=1 N=7 A=5 tlen=19 outcomes=3 maj=False
  E2E_OK q=1/3 phi=true #SAT=2 N=7 A=5 tlen=19 outcomes=3 maj=True
  E2E_OK q=4/3 phi=false #SAT=0 N=7 A=5 tlen=20 outcomes=6 maj=False
  E2E_OK q=4/3 phi=d0 #SAT=1 N=7 A=5 tlen=20 outcomes=6 maj=False
  E2E_OK q=4/3 phi=true #SAT=2 N=7 A=5 tlen=20 outcomes=6 maj=True
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/yasuoka-1207.0871-qif-se-const-pp/verify.py`):
  - `lines=621 imports=['fractions', 'math'] floats=0 divs=0 fdivs=10`
  - Output: `PASS bisection_cases=27 lemma2_pairs=1013 subtractor_evals=896 e2e_bp_runs=6272 q0_checks=16` (exit `0`).

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#666`, Gate 2 (`watch-2`) should check the non-OA *TCS* `538:167–182` (2014) extension, `OCv2` 3 citers (`10.1007/978-3-642-54792-8_6`, `10.1145/3485518`, `1306.6657v1`), and `S2`/`OA` (`429`).
