# Gate 1 Independent Check — `bes-1310.8182-cod-cardinality-mult` (`check-1`)

**Verdict: PASS** (zero blocking defects; zero nits).

## 1. File & Integrity Checks
- `targets/bes-1310.8182-cod-cardinality-mult/TARGET.md` (38 lines), `PROOF.md` (180 lines), and `verify.py` (670 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; only `targets/bes-1310.8182-cod-cardinality-mult` matched).
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/1310.8182` to scratch and read `MSOcard-rev-final301013.tex` (855 lines):
- **Exact open problem** (`MSOcard-rev-final301013.tex:829–831`, `\section{Open problems}`, para. 1):
  > *"As discussed in Remark~\ref{rem:FO}, one can deduce from Theorem~\ref{thm:indeci} that for every cardinality relation $R$ such that $cod(R)$ is not FO-definable in $(\N,+,V_2)$, the function $\times$ is FO-definable in $(\N,+,V_2,cod(R))$, which yields undecidability of the theory. ... In this particular case, and more generally when $R$ is unary, we can actually prove that $(\N,+,cod(R))$ already suffices to FO-define $\times$ and get undecidability. We do not know whether this still holds for any cardinality relation $R$."*
- **Supporting definitions & theorems verified verbatim:** `Theorem~\ref{thm:caract}` (`:310–324`), `Remark~\ref{rem:FO}` (`:543–559`, including `cod(X) = ∑_{i∈X} 2^i`, `V_2`, and `EqNonZeroBits = cod(EqCard)`).

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `PROOF.md`
- **Step 1 (Lemma 1 + non-constant slice `U`):** Induction on `n` partitions `ℕ^n` into `[a, ∞)^n` and hyperplanes `H_{i,c}` (`0 ≤ c < a`), proving ultimate periodicity in all coordinates implies recognizability. By `Thm: caract` `(1) ⇔ (2)`, some coordinate `i₀` is not ultimately periodic, yielding a slice `U` non-constant on `{1, 2, …}` and `M ≥ 2` with `U ∩ {1, …, M} ∉ {∅, {1, …, M}}`. `Û(x)` hardcodes `w_j = 2^{c_j} − 1`. Sound.
- **Step 2 (Hamming Connectivity Lemma):** Every bit identity and bound verified directly:
  - `(F1)`: `Y ⊆ Z`, `|Y| = k`, carry-free ⇒ `1 + k ↔ 1 + p + k` (`0 ≤ k ≤ z`).
  - `(F2)`: `Y = (Z \ U) ∪ {j}` (`j ∈ O`, `|U| = a ≤ z_j`) ⇒ `x + y = 2^{b+1} + ∑_{{0..j−1}\U} 2^i`, giving `j + 1 − a ↔ z + 2 − a` in `[1, b] × [2, b+1]`.
  - `(F3)`: `Y = (Z \ ({q} ∪ U)) ∪ {j}` (`j < q < b`, `q ∈ Z`, `|U| = a ≤ z_j`) ⇒ `x + y = ∑_{q}^b 2^i + ∑_{{0..j−1}\U} 2^i`, giving `b + 1 − q + j − a ↔ z + 1 − a` in `[2, b]²`.
  - Cases 1 (`z = 0`), 2 (`z ≥ 1`, no `j ∈ O` with `j+1 ∈ Z`), and 3 (`j₀ = max{j ∈ O : j+1 ∈ Z}`, `z = z₀ + t`): `I₀ = {t, …, z+1}`, upper `{p+1, …, b}`, lower `{1, …, z+1}`, all three subcases for `z+2 ∈ K`, and `k = i_k + 1 − z_{i_k}` filling `{z+2, …, p}`. Every inequality verified tight and exact. Sound.
- **Step 3 (`Pow₂`):** `Ψ(x) := x > 0 ∧ ∀y < x (Û(x+y) ↔ Û(2y+1))` holds for all `x ∈ Pow₂` and fails for all non-powers-of-2 `x ≥ 2^M` by Lemma 2; excluding finitely many false positives in `{1, …, 2^M − 1}` defines `Pow₂`. Sound.
- **Step 4 (`EqNonZeroBits`):** Carry-free shift `q − p` with `q ≥ p > max(x, y)` shifts `s₂` by arbitrary `k ∈ ℕ`; surjectivity of `s₂` ensures any distinct `s₂(x) < s₂(y)` satisfying `Eq_{i₀}(x, y)` forces ultimate periodicity of `I(R)` in coordinate `i₀` (threshold `s₂(x)`, period `s₂(y) − s₂(x)`), contradiction. Sound.
- **Step 5 (`Bit`, `V₂`, `ExpPow2`, `Exp`):** Every formula verified on boundary cases (`x = 0`, `p = 1`, `r = 0`, `a = 0`, `s₂(a) = 1`, `s₂(a) ≥ 2`); `Consec` and `prefix` force unique matching of `t_k` with `p_k` and `e_{l+1} = 2e_l` / `log₂ t_k = p₁ + … + p_k`. Sound.
- **Step 6 (`|`, `Lcm`, `Sq`, `Mul`):** `z` encodes `{0, a, 2a, …, b}` for `a, b ≥ 1`; `lcm(x, x+1) = x² + x` for `x ≥ 1`; `2c + a² + b² = (a+b)²`. Gives `FO(ℕ, +, cod(R))` definability of `×` and undecidability. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_bes13.py`, `.venv/bin/python -B -W error -u`):
  ```
  HAMMING_CONN_EXHAUSTIVE_OK b=2..9 tested=1012
  F1_F2_F3_IDENTITIES_OK b=2..7
  POW2_PSI_OK
  EQ_NONZERO_BITS_OK
  STEPS_5_6_ALL_OK
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/bes-1310.8182-cod-cardinality-mult/verify.py`):
  - `lines=670 imports=['ast', 'builtins'] floats=0 divs=0 fdivs=7`
  - Output: `AST_CLEAN lines=670` / `ALL_CHECKS_PASSED` (exit `0`).

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#676`, Gate 2 (`watch-3`) should check `DataCite`, `arXiv` siblings `au:Bes`, `S2`, VoR PDF `lmcs.episciences.org`, and the 4 `OCv2` citers (esp. `Starchak 2023` `10.1007/978-3-031-30829-1_9` and `Hieronymi–Schulz 2022` `10.1145/3519935.3519958`).
