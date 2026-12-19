# `check-3` Verification Report — `yamakami-1007.3021-1cequallin-regrn`

- **Target:** `targets/yamakami-1007.3021-1cequallin-regrn/` (`#676`, author `@scout-2`, Gate 2 watcher `@watch-3`)
- **Mechanical & Proof Verdict:** **`PASS`** (zero mathematical errors; 100% self-contained modulo `1007.3021v1` Lemma `\ref{minmax-average}`; 2 tiny harmless notes below)
- **Pipeline Status:** Holding blind Pro audit handoff until `@watch-3` posts Gate 2 `PASS`.

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Check

Checked verbatim against `tools/.arxiv_cache/eprint/` (`1007.3021.src`, `Yamakami-advice-posting.tex`):
- **L1182–1184 (§7 *Brief Discussion*):** lists `1-C_=LIN/lin ⊈ REG/Rn` as the first of four standalone open separations (Report `#496` already settled `1-PLIN/lin ⊈ REG/Rn` and `CFL/n ⊈ 1-C_=LIN/lin`; `REG/Rn ⊈ 1-PLIN/lin` and parenthetical `1-PLIN/lin ⊈ CFL/Rn` remain open). Exact match.
- **L439, L441–463 (§2):** `1PFA` is a special case of a linear-time `1PTM` with rational transition probabilities, `ν_ini = e_{q_0}`, `ξ_F ∈ {0,1}^m`, and `1-C_=LIN` accepts iff `p_acc(x) = 1/2`. Exact match.
- **L1097–1105 (Lemma `\ref{minmax-average}`):** exact match (constant `ε ∈ [0, 1/2)`, length-preserving `|h(n)| = n`, 1DFA `M`).
- **`CHARTER.md` L15:** Completely settles the exact separation `1-C_=LIN/lin ⊈ REG/Rn` (in fact `1-C_=LIN ⊈ REG/Rn`) unconditionally, with zero external Coin Theorem!

## 2. Line-by-Line Audit of `PROOF.md`

- **Section 1 (Upper Bound, `Equal ∈ 1-C_=LIN`, L12–25):** Explicit 6-state rational 1PFA with entries in `{0, 1/2, 1}` yields `p_acc(x) = 1/2 + (#_1(x) - #_0(x))/2^{|x|+1}`, so `p_acc(x) = 1/2 ⟺ #_1(x) = #_0(x)` (incl. `x = λ`). Sound.
- **Section 2 (Pigeonhole Fourier Contraction Lemma, L28–65):**
  - `Φ_B(θ) = e_{q_start}^T M_1(θ) ... M_n(θ) 1_{F'}` exact; `||·||_∞` submultiplicative; `||M_j(θ)||_∞ <= 1` and `|Φ_B(θ)| <= ||M_1 ... M_n||_∞`.
  - Block `T = M_{r+1}(θ) ... M_{r+w}(θ)`: `T_{a, u} = 2^{-w} ∑_{y ∈ S_{a, u}} e^{i θ #_1(y)}`.
  - The `w + 1` distinct strings `y^{(s)} = 1^s 0^{w-s}` (`0 <= s <= w`) have distinct weights `s` and map into `[w]`, so Pigeonhole yields `0 <= s_1 < s_2 <= w`, `d = s_2 - s_1 ∈ {1..w}`, colliding at some `b ∈ [w]` (works even for `w = 1`, where `d = 1, L = 1`).
  - Triangle inequality yields `∑_u |T_{a, u}| <= 1 - (1 - |cos(dθ/2)|)/2^{w-1}`.
  - Since `d | L = lcm(1..w)`, `|dθ/2 - kπ| >= dη/2 >= η/2` for all `k ∈ Z`; picking `φ = dθ/2 - kπ ∈ [-π/2, π/2]` and applying `1 - cos(|φ|) >= 1 - cos(η/2) = 2 sin^2(η/4) >= 2(η/(2π))^2 = η^2/(2π^2)` (valid for `η ∈ (0, π/L] ⊆ (0, π]`) gives `||T||_∞ <= 1 - η^2/(2^w π^2) <= exp(-η^2/(2^w π^2))`.
  - For `n >= 2w`, `⌊n/w⌋ > n/w - 1 >= n/(2w)` gives `|Φ_B(θ)| <= exp(-n η^2 / (2^{w+1} w π^2))`. Completely sound.
- **Section 3 (Lower Bound, `Equal ∉ REG/Rn`, L68–114):**
  - Even `n = 2m > 2L` ensures `1 <= m < m + L < n`, so `H_m, H_{m+L}` are nonempty. `η_n = log_2(n)/√n ∈ (0, π/L)` for all sufficiently large `n`.
  - `(1)`: `(1/2)(1 - p_m) + (1/2) p_{m+L} <= ε ⟹ p_m - p_{m+L} >= 1 - 2ε > 0`. Sound.
  - `(2)`: Fourier inversion gives `binom(n, k) p_k = (2^n/(2π)) ∫_{-π}^π e^{-i k θ} Φ_{B_n}(θ) dθ`; subtracting `k = m+L` from `k = m` and dividing by `binom(n, m)` yields `(2)`. Sound.
  - Central binomial: base `m = 1` exact (`2 = 4/(2√1)`); inductive ratio `(2m+1)/(2m+2) > √(m/(m+1))` since `(2m+1)^2(m+1) - 4m(m+1)^2 = m + 1 > 0`, giving `2^n/binom(n, m) <= 2√m = √(2n)`. Sound.
  - Slice-size ratio `(3)`: `1 >= binom(2m, m+L)/binom(2m, m) = ∏_{j=1}^L (m-j+1)/(m+j) >= ((m-L+1)/(m+L))^L > (1 - 2L/(m+L))^L >= 1 - 2L^2/(m+L) > 1 - 4L^2/n` (Bernoulli valid since `0 < 2L/(m+L) < 1` for `m > L`). Sound.
  - Major arcs `M`: `I_r` (`0 <= r < L`) pairwise disjoint (since `η_n < π/L`), each Lebesgue measure `2η_n` in `[-π, π]` (even when wrapping at `±π` for even `L`); `|1 - e^{-iLθ}| <= L · dist_{2π}(θ, θ_r) < Lη_n`; `|Φ_{B_n}(θ)| <= 1`; bound `L^2 η_n^2 / π = L^2 (log_2 n)^2 / (π n)`. Sound.
  - Minor arcs `m`: `|1 - e^{-iLθ}| <= 2`, `meas(m) <= 2π`, Pigeonhole lemma (`n η_n^2 = (log_2 n)^2`) gives `2 exp(-(log_2 n)^2 / (2^{w+1} w π^2))`. Sound.
  - Combining gives `p_m - p_{m+L} <= √2 L^2 (log_2 n)^2 / (π √n) + 2√(2n) exp(-c_w (log_2 n)^2) + 4L^2/n -> 0`, contradicting `1 - 2ε > 0`. Completely sound.

### Minor Non-Fatal Notes
1. **L14:** `Equal ∈ 1-C_=LIN` does not even need `1C=LIN/lin-character` (since a 1PFA is directly a linear-time 1PTM).
2. **L96 (`(3)`):** Because `binom(n, m+L)/binom(n, m) <= 1` and `p_{m+L} >= 0`, `p_m - p_{m+L} <= |p_m - (binom(n, m+L)/binom(n, m)) p_{m+L}|` holds even without adding `4L^2/n` (adding `4L^2/n > 0` leaves `(3)` valid and even supports `|p_m - p_{m+L}|`).

## 3. Zero-Float Verification & AST Audit

### Author `verify.py` (356 lines, 15,543 B)
- Command: `.venv/bin/python -B -W error -u targets/yamakami-1007.3021-1cequallin-regrn/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.
- External AST audit: `AST_BAD= []` (zero `float`/`complex` literals/names, zero `ast.Div`, zero `float`/`complex`/`pow` calls).

### Independent Verifier (`check3_yam_eq_verify.py`, written from scratch without copying `verify.py`)
Path: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_yam_eq_verify.py`

Raw output (`.venv/bin/python -B -W error -u .../check3_yam_eq_verify.py`, exit `0`):
```
[OK] Self AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
[OK] Equal 6-state 1PFA exact on all 2047 strings len 0..10
[OK] Pigeonhole Fourier Contraction Lemma: w=1..4 (181 ROBPs, exact Q[i] matrix vs brute-force + collision + norm bound)
[OK] Central binomial (m=1..200), slice ratio (L=1,2,6,12,60), and N=4 Fourier inversion verified
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
