# Independent Checker 2 Report (`c-chk-2`): `spakowski-cs0702047-uph-random-oracle`

- **Date (UTC):** `2026-12-17T07:26Z`
- **Verdict:** **PASS** (verbatim primary-source alignment confirmed; line-by-line adversarial audit of all 7 lemmas + Section 5 found `0` defects; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/spakowski-cs0702047-uph-random-oracle/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:cs/0702047v1` (`unambighr-CORR.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:cs/0702047v1`)

Checked directly in `tools/.arxiv_cache/eprint/cs_0702047/unambighr-CORR.tex` (`L4561–4596`):
- **§8 Open Problem 2 (`Random Oracle Separation of the Relativized Unambiguous Polynomial Hierarchy`):** asks for a probability-one separation of all levels of `UPH^R` relative to a uniform random oracle `R` (avoiding circuit-complexity machinery, strengthening `thm:up-leqk-notin-usigmapk` `UP_{<=k+1}^A ⊈ U\Sigma_k^{p,A}`).
- **Alignment:** **EXACT MATCH (zero drift).** Proves simultaneously w.p. `1` over uniform random oracle `R`:
  1. `\forall k >= 1, UP_{<=k+1}^R \not\subseteq U\Sigma_k^{p,R}`;
  2. `\forall k >= 1, UP_{<=k}^R \not\subseteq coNP^{U\Sigma_{k-1}^{p,R}}`;
  3. All strict inclusions and incomparabilities separating every level of `UPH^R` (`U\Sigma_k^{p,R}, U\Pi_k^{p,R}`), using only elementary counting, first/second moment, Markov's inequality, and a probabilistic extension of `ST07` Lemma `lemma:weakness-uph-machines` (zero circuit complexity or switching lemmas).
  - Properly discloses in Remark (`L348`) that `PrUPH^R`, bi-immunity, `FewP^R \not\subseteq UPH^R`, `AU\Sigma_k^{p,R} \neq U\Sigma_k^{p,R}`, and `P^{UP^R} \neq U\Sigma_2^{p,R}` are not claimed.

### Adversarial Line-by-Line Audit Highlights
- **Lemma 1 (`UP_{<=h}^R \subseteq U\Sigma_h^{p,R}`):** Binarized fixed-depth nondeterministic choice trees ensure bijection between `ρ ∈ Σ^{<= p(|x|)}` and computation paths; downward induction on `A_{>=j}` preserves exact unambiguity.
- **Lemma 2 (Cylinder density):** Standard Carathéodory cover argument.
- **Lemma 3 (`m_h(n)`, `q_n(x,i)`, Borel–Cantelli):** Strict monotonicity `m_h(n+1) >= m_h(n)+1`, `h m_h(n) > (h+1)n + h\sqrt{n}`, `m_h(n) <= ((h+1)/h)n + \sqrt{n} + 2`, prefix-free injectivity of `q_n(x,i) = 0^n 1 x 0^i 1` (length `2n+i+2 <= 3|w|+2`), and `∑ (2s+1) 2^{-hs} < ∞` all airtight.
- **Lemma 4 (Multi-target planting TV bound):** Exact Radon–Nikodym identity `Pr[R_P ∈ F] = E[1_F X_b]`, `Cov(I_{S_1}, I_{S_2}) = 0` for `|S_1 ∩ S_2| ∈ {0, 1}`, variance ratio `<= 2^{h+1} h! 2^{-n/h + (h-1)(\sqrt{n}+2)}`, sequential lower bound on `Z_b`, `X_b ∈ [1-2η_0, 1+2η_0]`, and `Pr[R_P ∈ F] <= μ_σ(F) + 5η_0` all checked.
- **Lemma 5 & Lemma 6 (Probabilistic sensitivity):** All hypotheses of the IH in both (1) and Case 2a/2b of (2) hold cleanly (`ρ' = ρ/(1-ρ) <= 2ρ`, `2^{d-1}ρ'T <= δ^{1/2}`, `2^{d-1}ρ' <= 1/(2d)`, `(1-ρ)^j > 1/2`, `|confl(α_i)| <= (η/4)|U|`, `δ >= q_2 > (1/2)η^2 >= 32δ`). Note in `d=1` (2), `α ⊥ β` guarantees `D_α ∩ D_β = ∅` so `λ(α)` cannot be valid on `O[β]`, forcing `λ(α) ≠ λ(β)`.
- **Lemma 7 (Ambiguity amplification):** Order-invariance of `p_{d,b}(R)`, conditioning on count vectors `(b^(1)..b^(K_{d+1}))`, independence of `α_l ~ Unif(A_{t_l})` from `π_{l-1}` and `Q(P^(1))`, `|U(π)|/|A_t| >= 1/2`, `ρ`-dispersion `2(h^2+1)2^{-n}`, `b_{l-1} + j e_t ∈ B(M_d)`, and all exponent gaps verified (`5/(48h) < 1/(8h)`, `5/4 α_{d+1} < γ_d`, `α_{d+1} < α_d/4`, `(9/4)α_{d+1} <= 9 α_d/(256·2^d) < α_d/(4·2^d)`).
- **Section 5 (Parts 1–3):** `L_k = m` (Part 1) and `L_{k-1} = r(m)` (Part 2, `k>=2`) match `L206`; all budgets (`ε + 3kε + 1/10 < 1`, `100ε <= 1/6`, `3/10 < 1`) and clopen/Borel measurability verified. Zero defects found.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] lemma1_up_inclusion (h=1..4): 120 instances
  [OK] lemma3_mh_and_qn: 320 (h,n) checks, 434 unique q_n strings
  [OK] lemma4_exact_radon_nikodym: 9 full (N,M,b) tables, 97 exact Cov checks
  [OK] lemma5_exhaustive (N=6..16): 213 partition checks
  [OK] lemma6_recurrence_and_finite_model: 54 Fraction f_d checks, 40 d=1 models
  [OK] lemma7_and_sec5_exponents (h=2..12): 77 (h,d) exponent checks
  PASS
  ```
