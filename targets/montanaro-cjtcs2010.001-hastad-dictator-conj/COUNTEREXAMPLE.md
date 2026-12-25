# Disproof of Conjecture 6.10 (Montanaro & Osborne, *CJTCS* 2010, Art. 1)

## 1. Statement & Exact Setup

In Montanaro & Osborne, *"Quantum boolean functions"*, *Chicago Journal of Theoretical Computer Science* 2010, Article 1 (`doi:10.4086/cjtcs.2010.001`, `CC-BY 3.0`, pp. 15–16; identical in `arXiv:0810.2435v5`, `qboolean_arxiv_resubmit.tex:951–1045`), **Definition 6.8** defines the quantum Håstad dictator test on an arbitrary `n`-qubit unitary operator `f` with parameter `0 ≤ δ ≤ 1`:

1. Prepare `|Φ⟩_{AA'} |Φ⟩_{BB'} = |φ⟩_{AA'}^{⊗ n} |φ⟩_{BB'}^{⊗ n}`, where `|φ⟩ = (1/√2)(|00⟩ + |11⟩)`.
2. Form `|f⟩|f⟩ = (f_A ⊗ I_{A'} ⊗ f_B ⊗ I_{B'}) |Φ⟩|Φ⟩`.
3. Measure the `δ`-swap observable
   $$\mathrm{sw}_\delta = \frac{1}{2^n}\Bigl(T(\delta)_{AA':BB'} + \sqrt{T(\delta)}\,\mathrm{swap}\,\sqrt{T(\delta)}_{AA':BB'}\Bigr)^{\otimes n},$$
   where
   $$T(\delta) = \sum_{s,t \in \{0,1,2,3\}} (1-\delta)^{\frac{|s|+|t|}{2}} |s,t\rangle\langle s,t|,$$
   with `|s⟩ = (χ_s ⊗ I)|φ⟩` (orthonormal Bell basis for single-qubit Paulis `χ_0 = I, χ_1 = X, χ_2 = Y, χ_3 = Z`) and Hamming weight `|0| = 0`, `|1| = |2| = |3| = 1`.
4. Accept with probability `P[accept] = ⟨f|⟨f| SW_δ |f⟩|f⟩`.

*(Validity check: `0 ≤ T(δ) ≤ I` and `Π_sym = (I + SWAP)/2` is an orthogonal projector, so `√T Π_sym √T` is positive semidefinite and bounded above by `T ≤ I`; hence `0 ≤ SW_δ ≤ I` is a valid POVM effect.)*

**Conjecture 6.10 (`\label{con:dictator}`, VoR p. 16):**
> Suppose that a unitary operator `f` passes the quantum Håstad dictator test with `δ = (3/4)ε` with probability `1 - ε`. Then `f` is `ε`-close, up to a phase, to `I` or a dictator. (Assume `ε ≤ 0.01`.)

Throughout the paper (p. 5, `cj10-01-1.tex:280`), the operator inner product is the normalized Hilbert–Schmidt inner product `⟨M, N⟩ = 2^{-n} tr(M† N)`, and `ε`-closeness in the immediately preceding Proposition 6.9 (`cj10-01-1.tex:878–879, 1028–1031`) means `|⟨f, V⟩|^2 ≥ 1 - ε` (equivalently `|⟨f, V⟩| ≥ √(1-ε)`). Our counterexamples fail `ε`-closeness under **all** standard metrics (`|⟨f, V⟩|^2`, `|⟨f, V⟩|`, normalized HS distance `||f - V||_HS`, operator-norm distance `||f - V||_∞`, and normalized trace-norm distance `2^{-n}||f - V||_1`) with a constant gap independent of `ε`.

A **dictator** (on `n` qubits) is a unitary operator acting non-trivially on at most one qubit, i.e., `V = U_j ⊗ I_{-j}` for some `j ∈ [n]` and single-qubit unitary `U_j` (in particular, `I` is the special case `U_j = I_j`).

---

## 2. Key Lemma: Exact Acceptance Probability of Diagonal Product Unitaries

**Lemma 1.** Let `n ≥ 1`, let `p_1, …, p_n ∈ [0, 1]`, and for each `j ∈ [n]` let
$$U_j = \sqrt{1-p_j}\,I + i\sqrt{p_j}\,Z = \operatorname{diag}\!\bigl(\sqrt{1-p_j}+i\sqrt{p_j},\; \sqrt{1-p_j}-i\sqrt{p_j}\bigr).$$
Set `f = U_1 ⊗ ··· ⊗ U_n` and `t = √(1-δ)`. Then:
1. `f` is unitary (`f† f = I_{2^n}`).
2. `P[accept] = ⟨f|⟨f| SW_δ |f⟩|f⟩ = ∏_{j=1}^n (1 - p_j(1 - t))^2`.
3. For every `φ ∈ ℝ`, every `j ∈ [n]`, and every `2×2` matrix `W` with `||W||_HS = sqrt((1/2) tr(W† W)) ≤ 1`:
   $$|\langle f, e^{i\phi}(W_j \otimes I_{-j})\rangle|^2 \le \prod_{k \ne j} (1 - p_k).$$
   In particular, `|⟨f, e^{iφ} I⟩|^2 = ∏_{k=1}^n (1 - p_k)`.

**Proof.**
1. For each `j`, `U_j† U_j = (√(1-p_j) I - i√p_j Z)(√(1-p_j) I + i√p_j Z) = ((1-p_j) + p_j) I = I` since `Z† = Z` and `Z^2 = I`. Tensor products of unitaries are unitary.
2. Since `|s⟩ = (χ_s ⊗ I)|φ⟩` with `χ_0 = I, χ_3 = Z`, we have `|f⟩ = ⨂_{j=1}^n |ψ_j⟩` where `|ψ_j⟩ = α_j |0⟩ + β_j |3⟩`, `α_j = √(1-p_j)`, `β_j = i√p_j` (`|α_j|^2 = 1-p_j`, `|β_j|^2 = p_j`). Because `SW_δ` is a tensor product of single-site operators `M_δ := (1/2)(T(δ) + √T(δ) SWAP √T(δ))`, the expectation factorizes as `P[accept] = ∏_{j=1}^n ⟨ψ_j, ψ_j| M_δ |ψ_j, ψ_j⟩`. On the 4-dimensional subspace spanned by `{|0,0⟩, |0,3⟩, |3,0⟩, |3,3⟩}`:
   - `T(δ)` acts diagonally with eigenvalues `(1, t, t, t^2)` (since `(|s|+|t|)/2 ∈ {0, 1/2, 1/2, 1}` and `(1-δ)^{1/2} = t`).
   - `√T(δ) SWAP √T(δ)` acts by `|0,0⟩ ↦ |0,0⟩`, `|0,3⟩ ↦ t|3,0⟩`, `|3,0⟩ ↦ t|0,3⟩`, `|3,3⟩ ↦ t^2|3,3⟩`.
   - Since `|ψ_j⟩|ψ_j⟩ = α_j^2|0,0⟩ + α_j β_j|0,3⟩ + β_j α_j|3,0⟩ + β_j^2|3,3⟩` is `SWAP`-invariant, both operators yield the same expectation:
     $$|\alpha_j|^4 + 2t|\alpha_j|^2|\beta_j|^2 + t^2|\beta_j|^4 = (|\alpha_j|^2 + t|\beta_j|^2)^2 = (1 - p_j + p_j t)^2 = (1 - p_j(1-t))^2.$$
   Averaging gives `⟨ψ_j, ψ_j| M_δ |ψ_j, ψ_j⟩ = (1 - p_j(1-t))^2`.
3. By multiplicativity of normalized trace on tensor products:
   $$\langle f, e^{i\phi}(W_j \otimes I_{-j})\rangle = e^{i\phi} \langle U_j, W\rangle \prod_{k \ne j} \langle U_k, I\rangle.$$
   Since `tr(Z) = 0`, we have `⟨U_k, I⟩ = (1/2) tr(U_k†) = √(1-p_k)`. By Cauchy–Schwarz, `|⟨U_j, W⟩| ≤ ||U_j||_HS ||W||_HS ≤ 1`. Squaring gives the claim; setting `W = I` gives `|⟨f, e^{iφ} I⟩|^2 = ∏_{k=1}^n (1-p_k)`. `∎`

*(Note: Setting `p_1 = 1, p_2 = ··· = p_n = 0` recovers `f = i Z_1` with `P[accept] = t^2 = 1 - δ`, matching Proposition 6.9 eq. (6.28).)*

---

## 3. Conceptual Reason Conjecture 6.10 Fails

Unlike classical Boolean functions (whose `Z_j` Fourier weight is either `0` or `1`), a non-stabilizer single-qubit unitary `U_j = √(1-p_j) I + i√p_j Z` splits its Fourier mass continuously between weight `0` and weight `1`. Because `x ↦ t^x` is strictly convex for `t = √(1-δ) ∈ (0,1)`, spreading average Pauli weight `∑ p_j = 1` across `n ≥ 2` qubits **strictly beats** concentrating weight `1` on a single dictator qubit:
$$\prod_{j=1}^n (1 - p_j(1-t))^2 \approx 1 - 2(1-t)\sum_{j=1}^n p_j \approx 1 - \frac{3}{4}\epsilon\sum_{j=1}^n p_j,$$
even with `∏ (1-p_k)` bounded far away from `1`!

---

## 4. Three Explicit Counterexample Families

### Family 1 (Primary): Balanced 2-qubit unitary with `P[accept] = 1 - ε` *exactly*

Let `n = 2`, take any `ε ∈ (0, 0.01]`, set `δ = (3/4)ε`, `t = √(1-δ)`, `u = √(1-ε)`, and set
$$p_1 = 1, \qquad p_2 = p := \frac{1 - u/t}{1 - t}.$$
So `f = (i Z_1) ⊗ (√(1-p) I_2 + i√p Z_2)` (equivalently, dropping the irrelevant global phase `i`, `f = Z_1 ⊗ (√(1-p) I_2 + i√p Z_2)`).

**Check `p ∈ (1/3, 1/2)` for all `ε ∈ (0, 0.01]`:**
- Since `4t^2 - 3u^2 = 4(1 - (3/4)ε) - 3(1 - ε) = 1`, we have `t > u > 0` and `t < 1`, so `p > 0`.
- First, `p > 1/3 ⇔ 3(t - u) > t(1 - t) ⇔ t^2 + 2t > 3u`. Since both sides are positive for `t ∈ (0, 1)`, squaring gives `t^4 + 4t^3 + 4t^2 > 9u^2 = 12t^2 - 3`, equivalently
  $$t^4 + 4t^3 - 8t^2 + 3 = (t-1)^2 (t^2 + 6t + 3) > 0,$$
  which holds strictly for **all** `t ∈ (0, 1)`.
- Second, `p < 1/2 ⇔ 2(t - u) < t(1 - t) ⇔ t^2 + t < 2u`. Since both sides are positive for `t ∈ (2/3, 1)`, squaring gives `t^4 + 2t^3 + t^2 < 4u^2 = (16t^2 - 4)/3`, equivalently
  $$3t^4 + 6t^3 - 13t^2 + 4 = (t-1)(3t^3 + 9t^2 - 4t - 4) < 0.$$
  For `t ∈ [0.9, 1)`, `t - 1 < 0` and (using `-4t > -4`) `3t^3 + 9t^2 - 4t - 4 > 3(0.9)^3 + 9(0.9)^2 - 4 - 4 = 1.477 > 0`. Since `ε ≤ 0.01 ⇒ t^2 = 1 - (3/4)ε ≥ 0.9925 > 0.81 = 0.9^2`, we have `t ∈ (0.9, 1)`.
- Hence `p ∈ (1/3, 1/2)` for **every** `ε ∈ (0, 0.01]`!

**Acceptance probability:** By Lemma 1(2):
$$P[\mathrm{accept}] = t^2 (1 - p(1-t))^2 = t^2 (u/t)^2 = u^2 = 1 - \epsilon \quad\text{EXACTLY.}$$

**Balancedness:** `tr(f) = tr(Z_1) tr(U_2) = 0`.

**Non-closeness to `I` or any dictator:** By Lemma 1(3), for every `φ ∈ ℝ` and every `V ∈ {I_4} ∪ {W_1 ⊗ I_2, I_1 ⊗ W_2 : ||W_j||_HS ≤ 1}`:
- `|⟨f, e^{iφ} V⟩|^2 ≤ 1 - p < 2/3 ≪ 0.99 ≤ 1 - ε` (and `⟨f, e^{iφ} I_4⟩ = ⟨f, e^{iφ}(I_1 ⊗ W_2)⟩ = 0`).
- `1 - |⟨f, e^{iφ} V⟩| ≥ 1 - √(1-p) > 1 - 9/10 = 1/10 ≫ ε` (since `1 - p < 2/3 < 81/100`).
- `||f - e^{iφ} V||_HS^2 = ||f||_HS^2 + ||V||_HS^2 - 2 Re(e^{iφ}⟨f, V⟩) ≥ 2(1 - √(1-p)) > 1/5 ≫ ε` (assuming `||V||_HS = 1`, e.g., any unitary `V`).
- `||f - e^{iφ} V||_∞ ≥ ||f - e^{iφ} V||_HS > √(1/5) > 0.44 ≫ ε`.
- Since `||f - e^{iφ} V||_∞ ≤ ||f||_∞ + ||V||_∞ = 2` for unitary `V`, `||f - e^{iφ} V||_HS^2 ≤ ||f - e^{iφ} V||_∞ · (1/4)||f - e^{iφ} V||_1 ≤ 2 · (1/4)||f - e^{iφ} V||_1`, so `(1/4)||f - e^{iφ} V||_1 ≥ 1 - √(1-p) > 1/10 ≫ ε`.

**Explicit rational witness (`m = 4000`):** Using the rational parametrization of `4t^2 - 3u^2 = 1` with `k = 2999/4000`, `s = 2(4k-3)/(4k^2-3) = 8000/3005999`:
- `u = 1 - s = 2997999/3005999`, `t = 1 - ks = 3000001/3005999` (`4t^2 - 3u^2 = 1` identically).
- `ε = 1 - u^2 = 48031984000/9036029988001 ≈ 0.0053156 ≤ 0.01`.
- `δ = (3/4)ε = 36023988000/9036029988001 = 1 - t^2`.
- `p = (1 - u/t)/(1 - t) = 3009004999/8997002999 ≈ 0.334445 ∈ (1/3, 1/2)`.
- `P[accept] = 1 - ε` identically (checked directly as a `16`-state Bell-basis quadratic form in [verify.py](verify.py)).

*(Variant: if one reads "passes with probability `1 - ε`" as `≥ 1 - ε`, then fixing `p = 1/4` gives `P[accept] = t^2(1 - (1-t)/4)^2 > 1 - ε` for all `ε ∈ (0, 0.01]`, with `max |⟨f, e^{iφ} V⟩|^2 = 3/4`.)*

---

### Family 2: 2-qubit Clifford gate `S ⊗ S` (strictly beats an exact dictator)

Let `n = 2`, `p_1 = p_2 = 1/2`, so `U = (I - iZ)/√2 = e^{-iπZ/4} = e^{-iπ/4} S` (where `S = diag(1, i)` is the standard phase gate; equivalently, `U' = (I + iZ)/√2 = e^{iπ/4} S†` gives the exact same squared Pauli weights, acceptance probability, and overlap bounds) and `f = U ⊗ U = -i(S ⊗ S)`. Note that Lemma 1 applies identically to `U = (I - iZ)/√2` since `|β_j|^2 = |-i/√2|^2 = 1/2`.

- By Lemma 1(2), for every `ε ∈ (0, 1]` with `δ = (3/4)ε` and `t = √(1-δ) ∈ [1/2, 1)`:
  $$P[\mathrm{accept}] = \left(\frac{1+t}{2}\right)^4.$$
  Since `(1+t)^2 - 4t = (1-t)^2 > 0`, we have `((1+t)/2)^2 > t`, and squaring gives:
  $$P[\mathrm{accept}] = \left(\frac{1+t}{2}\right)^4 > t^2 = 1 - \delta = 1 - \frac{3}{4}\epsilon > 1 - \epsilon.$$
- By Lemma 1(3), for every `φ ∈ ℝ` and every `I` or dictator `W_j ⊗ I_{-j}` (`||W_j||_HS ≤ 1`):
  $$|\langle f, e^{i\phi} V\rangle|^2 \le \frac{1}{2} \ll 1 - \epsilon, \qquad |\langle f, e^{i\phi} I_4\rangle|^2 = \frac{1}{4}.$$

---

### Family 3: `n`-qubit product `U_n^{⊗ n}` (`n ≥ 2`, `p_j = 1/n`)

Let `n ≥ 2` and `p_1 = ··· = p_n = 1/n`. By Lemma 1(2), for every `ε ∈ (0, 1]` (`t = √(1 - (3/4)ε) ∈ [1/2, 1)`):
$$P[\mathrm{accept}] = \left(1 - \frac{1-t}{n}\right)^{2n}.$$
By strict convexity of `x ↦ x^n` on `(0, ∞)` (equivalently, weighted AM–GM on `(n-1)` copies of `1` and one copy of `t`):
$$1 - \frac{1-t}{n} = \frac{(n-1)\cdot 1 + t}{n} > t^{1/n} \implies \left(1 - \frac{1-t}{n}\right)^{2n} > t^2 = 1 - \delta = 1 - \frac{3}{4}\epsilon > 1 - \epsilon.$$
Meanwhile, by Lemma 1(3), `max |⟨f, e^{iφ} V⟩|^2 = (1 - 1/n)^{n-1} → e^{-1} ≈ 0.3679` (and `|⟨f, e^{iφ} I⟩|^2 = (1 - 1/n)^n → e^{-1}`).

*(Note: Setting `p_1 = ··· = p_n = p` for `p ∈ (1/n, 1)` also achieves `P[accept] = 1 - ε` identically for a unique `p` by IVT — since at `p = 1` we have `(1 - (3/4)ε)^n < 1 - ε` for all `n ≥ 2` and `ε ∈ (0, 8/9)`, in particular all `ε ∈ (0, 0.01]` — with even smaller overlap `(1-p)^{n-1}`.)*

---

## 5. Honest Scope Remark

Definition 6.8, Proposition 6.9, and Conjecture 6.10 in Montanaro & Osborne (2010) all explicitly state *"a unitary operator `f`"* — not a quantum boolean function (`f^2 = I`). All three counterexample families above are non-involution unitaries (`f^2 ≠ I`). Determining whether Conjecture 6.10 holds when restricted to **involutions** (`f^2 = I`, `f† = f`) — i.e., genuine quantum boolean functions in the sense of Definition 2.1 — remains open here.

## 6. Verification

Run `.venv/bin/python -B -W error -u targets/montanaro-cjtcs2010.001-hastad-dictator-conj/verify.py` (100% pure integer pair arithmetic, zero floats/`Fraction`/`Decimal`/division operators, AST-self-audited). It verifies:
- Direct `16`-state Bell-basis action of `SW_δ` (with symbolic `t = √(1-δ)` and `r^2 = t`) on `I_4`, `Z_1 ⊗ I_2`, `Z_1 ⊗ Z_2`, Family 1 (`m = 4000`, `2500`, `3000`, `10000`), and Family 2 (`S ⊗ S`).
- Exact unitarity, balancedness (`tr(f) = 0`), non-involution (`f^2 ≠ I_4`), exact `P[accept] = 1 - ε`, and all five distance lower bounds (`|⟨f,V⟩|^2`, `1-|⟨f,V⟩|`, `||f-V||_HS^2`, `||f-V||_∞`, `(1/4)||f-V||_1`).
- Family 3 (`n = 2..8`) strict dominance `P[accept] > t^2 = 1 - (3/4)ε > 1 - ε` via exact integer polynomial inequality `((n-1) + t)^2n > n^{2n} t^2` and overlap upper bounds `(1-1/n)^{n-1}`.
- Exact positivity check of the algebraic inequalities for Family 1 (`p ∈ (1/3, 1/2)`) and Family 2 (`(1+t)^2 - 4t = (1-t)^2 > 0`).
