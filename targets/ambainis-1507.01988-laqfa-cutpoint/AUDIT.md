# Blind Adversarial Audit: `ambainis-1507.01988-laqfa-cutpoint`

- **Auditor:** `audit-r2-2` (Pro, independent blind audit lane)
- **Date (UTC):** `2026-12-12T07:00:18Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Blind protocol:** Read ONLY the primary source `tools/.arxiv_cache/eprint/1507.01988/Automata_and_Quantum_Computing-v28.tex` (`arXiv:1507.01988v2`), `TARGET.md`, `PROOF.md`, and `verify.py`. No files in `notes/` were opened or inspected.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

- **Exact statement:** Checked verbatim against `Automata_and_Quantum_Computing-v28.tex` Section 4.4 (`\subsection{Unbounded-error, nondeterminism, and alternation}`, line 822):
  > *"For LaQFAs, it is still an open problem whether they can recognize every stochastic language with a cutpoint."*
  Matches `TARGET.md` L34 and `PROOF.md` L7 word-for-word.
- **Model definitions:** Checked against `Automata_and_Quantum_Computing-v28.tex`:
  - Endmarkers $\cent, \dollar$, $\tilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$, $\tilde{w} = \cent w \dollar$ (lines 318–322).
  - Strict cutpoint $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) > \lambda\}$, nonstrict cutpoint $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) \ge \lambda\}$, unbounded error $\mathsf{uS} = \mathsf{S} \cup \mathsf{coS}$, exclusive stochastic $\mathsf{S}^{\neq}$ / $\mathsf{S}^{=}$ (lines 336–344, 414–421).
  - Default transition values: $\mathbb{R}$ for 1PFAs and $\mathbb{C}$ for 1QFAs (lines 357–368).
  - 1PFA: 5-tuple $(Q, \Sigma, \{A_\sigma \mid \sigma \in \tilde{\Sigma}\}, q_1, Q_a)$ with column-stochastic $A_\sigma$ ($\sum_j A_\sigma[j, i] = 1$), $v_i = A_{\tilde{w}_i} v_{i-1}$, initial vector $e_0$, $f_{\mathcal{P}}(w) = \sum_{q_i \in Q_a} v_{|\tilde{w}|}[i]$ (lines 398–407).
  - LaQFA: each $T_\sigma = (U_1, M_1, \dots, U_m, M_m)$ of unitaries and measurements independent of measurement outcomes, with final standard-basis acceptance measurement on $Q_a$ (lines 426–450, 518). The construction uses the strictest $m = 1$ form $T_\sigma = (U_\sigma, M_{\mathrm{std}})$ with fixed standard-basis projective measurement $M_{\mathrm{std}}$ (also compliant with the original [ABGKMT06] definition).
- **`CHARTER.md` L15:** Full exact settlement of the open question (**YES** for all stochastic languages $L \in \mathsf{S}$, and likewise $\mathsf{coS}, \mathsf{S}^{\neq}, \mathsf{S}^=$, with no restricted alphabet, state-count, or language-class hypotheses). No partial-case or constant-improvement drift.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Zero-sum multiplicative embedding $\iota : \mathbb{R}^{s \times s} \to T_0 \mathcal{A}_p$, $s = p - 2 \ge 1$):**
   - Verified block dimensions $(s, 1, 1)$, $\iota(B)\mathbf{1}_p = 0$, $\mathbf{1}_p^T \iota(B) = 0$ (hence $\iota(B) J_p = J_p \iota(B) = 0$), and exact block product $\iota(B_1)\iota(B_2) = \iota(B_1 B_2)$ (zero middle column of $\iota(B_1)$ and zero bottom row of $\iota(B_2)$ eliminate all cross-terms). **Airtight.**
2. **Lemma 2 (Open unistochastic neighborhood of $\frac{1}{p} J_p$ for odd prime $p$):**
   - Verified $F_{jk} = p^{-1/2}\omega^{jk} \in U(p)$, $\Phi(F) = \frac{1}{p} J_p$, and the differential formula
     $$d\Phi_F(iXF)_{jk} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} i(X_{j, j+r} - X_{j-r, j})\omega^{rk}$$
     for $X \in \mathcal{H}_p$ (every sign, conjugate, index shift $r = \ell - j$, and Hermiticity substitution $\overline{X_{j, j-r}} = X_{j-r, j}$ checked independently).
   - Verified row-wise DFT properties (a)–(c) for $Z \in T_0 \mathcal{A}_p$.
   - Verified well-definedness, Hermiticity, and $\mathbb{R}$-linearity of $X(Z)$: because $p$ is an odd prime, $\mathbb{Z}_p \setminus \{0\} = R \sqcup (-R)$ disjointly ($R = \{1, \dots, (p-1)/2\}$) and $t \mapsto tr \pmod p$ is a single $p$-cycle for every $r \in R$, so every off-diagonal pair $(a, b)$ is assigned exactly once with $X_{b,a} = \overline{X_{a,b}}$ and $X_{j,j} = 0$.
   - Verified recurrence $(\star)$ $X_{j, j+r} - X_{j-r, j} = -i \widehat{Z}_{j, r}$ in all three cases: $r = 0$ (uses (a)), $r \in R$ split into $1 \le t \le p-1$ and wrap-around $t = 0$ (uses (b) and primality bijection $u \mapsto ur$), and $r = -r' \in -R$ (uses Hermiticity, case $r'$, $-\overline{(-i)} = -i$, and (c)).
   - Verified $\Psi(Z) = \Phi(e^{i X(Z)} F) - \frac{1}{p} J_p$ maps $T_0 \mathcal{A}_p \to T_0 \mathcal{A}_p$ smoothly with $\Psi(0) = 0$ and $d\Psi_0 = \mathrm{id}_{T_0 \mathcal{A}_p}$, so the Inverse Function Theorem yields an open $\|\cdot\|_\infty$-ball of radius $\varepsilon(p) > 0$ around $0$ inside $\operatorname{im}(\Psi)$. **Airtight.**
3. **Main Theorem & boundary cases:**
   - Checked $k = 1$ ($p = 3$, zero padding, $e_0 \neq e_1$), arbitrary $\lambda \in \mathbb{R}$ (including $\lambda \notin [0,1]$ and degenerate $Z_\dollar = 0$ when $Q_a^{\mathcal{P}} = \emptyset, \lambda = 0$ or $Q_a^{\mathcal{P}} = Q_{\mathcal{P}}, \lambda = 1$), finite $\Sigma$ (including $\Sigma = \emptyset$), and $w = \varepsilon$ ($\tilde{w} = \cent \dollar$ has length $2 \ge 1$, so padded products $A'_{\tilde{w}}$ are always nonempty).
   - Verified readout identity $\hat{v}^T \iota(A'_{\tilde{w}}) e_0 = f_{\mathcal{P}}(w) - \lambda$ using $\mathbf{1}_p^T \iota(A'_{\tilde{w}}) = 0$ and column-stochasticity $\mathbf{1}_k^T A_{\tilde{w}} e_0 = 1$.
   - Verified induction for $D_{\tilde{w}} = \beta \alpha^{|w|+1}(e_0 - e_1)\hat{v}^T \iota(A'_{\tilde{w}}) + \frac{1}{p} J_p$ and density-matrix decoherence $T_\sigma(\sum_i x_i |q_i\rangle\langle q_i|) = \sum_j (D_\sigma x)_j |q_j\rangle\langle q_j|$, giving exact acceptance probability $f_{\mathcal{M}}(w) = \frac{1}{p} + \beta \alpha^{|w|+1}(f_{\mathcal{P}}(w) - \lambda)$.
   - Verified the reverse inclusion (LaQFAs with strict/nonstrict cutpoint $\subseteq \mathsf{S}$ / $\mathsf{coS}$ via LaQFA $\subseteq$ 1QFA $\subseteq$ GFA + Turakainen 1969, `Automata_and_Quantum_Computing-v28.tex` Thm 4.3 & §4.4).
   - Verified the no-$\cent$ remark (`PROOF.md` L19) for $p \ge k + 3$ and $\hat{v} = (v^T, -\mathbf{1}_k^T v, 0_{p-k-3}^T, 0, 0)^T$ including $w = \varepsilon$: exact. **Airtight.**
4. **Remark (Algebraic amplitudes $\mathbb{A}$):**
   - Verified the real polynomial system $\widetilde{\Phi}(U, D) = 0$ has $p^2 + (p-1)^2 + (2p-1) = 2p^2$ real equations with coefficients in $\mathbb{A} \cap \mathbb{R}$ (note $F_{0,k} = F_{j,0} = p^{-1/2} \in \mathbb{A} \cap \mathbb{R}$).
   - Verified (1) + (2) + $D \in \mathcal{A}_p$ implies $\Phi(U) = D$ on all $p^2$ entries.
   - Verified $\ker d_U \widetilde{\Phi}(F, \frac{1}{p} J_p) = \{0\}$: (1) cuts out $T_F U(p)$ ($\dim p^2$); (2) restricts to $K = \ker(d\Phi_F|_{T_F U(p)})$ of $\dim 2p - 1$; $(a, b) \mapsto i D_L F + i F D_R$ maps into $K$ with 1-dim kernel $\{(c\mathbf{1}_p, -c\mathbf{1}_p)\}$ (since all $F_{jk} \neq 0$), so its image equals $K$; (3) forces $a_j = -b_k = a_0$, hence $0$.
   - Verified algebraicity of $U_\sigma$ near $F$: for $D_\sigma \in \mathcal{A}_p \cap (\mathbb{A} \cap \mathbb{R})^{p \times p}$ sufficiently close to $\frac{1}{p} J_p$ (achievable via small $\alpha, \beta \in \mathbb{Q}_{>0}$), the Implicit Function Theorem gives a unique nonsingular real solution $U_\sigma$ near $F$ (hence an isolated point of the zero locus of a polynomial system over the real closed field $\mathbb{A} \cap \mathbb{R}$, so by model completeness of RCF / Zariski dimension $0$ over $\overline{\mathbb{Q}}$, every coordinate of $U_\sigma$ lies in $\mathbb{A} \cap \mathbb{R}$, hence $U_\sigma \in \mathbb{A}^{p \times p}$). **Airtight.**

---

## 3. Verification & Independent Adversarial Checks

- **Author `verify.py`:**
  - AST audit: only `from fractions import Fraction`; zero `float` literals, zero `float()`/`Decimal`/`math`/`numpy`/`scipy`/`round`/`isclose` calls; all four `/` divisions have `Fraction` operands (`c / p`, `(a[0]+b[k]) / p`, `(a[j]+b[0]) / p`, `x / pv`).
  - Execution under `.venv/bin/python -B -W error -u targets/ambainis-1507.01988-laqfa-cutpoint/verify.py`: exit code `0`, output `PASS` (exact Lemma 1, exact $\mathbb{Q}(\zeta_p, i)$ Lemma 2 on all $(p-1)^2$ basis vectors for $p \in \{3, 5, 7\}$, exact `Fraction` Theorem 1 simulations for $\{a,b\}^* a$ and $\{w : |w|_a > |w|_b\}$, and exact phase-fixing rank $2p - 1$ for $p \in \{3, 5, 7\}$).
- **Independent adversarial checks (auditor scratch):**
  - Exact SymPy computation of the full $18 \times 18$ real Jacobian $d_U \widetilde{\Phi}(F_3, \frac{1}{3} J_3)$: $\det = \frac{64\sqrt{3}}{2187} \neq 0$; numerical SVD of the full $50 \times 50$ Jacobian at $p = 5$ confirms full rank $50$ ($\sigma_{\min} \approx 5.09 \times 10^{-2}$).
  - Composite $n = 4$ check: $\operatorname{rank}(d\Phi_{F_4}) = 8 < (4-1)^2 = 9$, confirming why primality of $p$ is mathematically necessary.
  - Concrete Newton solve of $\widetilde{\Phi}(U_\sigma, D_\sigma) = 0$ for $L_1 = \{a,b\}^* a$ ($k = 2, p = 5, \alpha = \beta = 0.02$) and full $5 \times 5$ quantum density-matrix LaQFA simulation ($\rho \mapsto \mathrm{diag}(U_\sigma \rho U_\sigma^\dagger)$): matches $\frac{1}{5} + \beta \alpha^{|w|+1}(f_{\mathcal{P}}(w) - \frac{1}{2})$ to $< 10^{-14}$.
  - Exact `Fraction` boundary tests: $k = 1, p = 3$ with $\lambda \in \{-5, 0, \frac{1}{2}, 1, 5\}$ and $Q_a \in \{\emptyset, \{q_0\}\}$, plus the no-$\cent$ remark (`PROOF.md` L19) for $k \in \{1, 2\}, p = 5$ including $w = \varepsilon$: all PASS.

---

## 4. Non-Blocking Minor Editorial Notes

1. `TARGET.md` L25/L29 cites `lines 295–405, 518` and `line 365` of `Automata_and_Quantum_Computing-v28.tex`; more precisely the relevant definitions span lines `316–371`, `398–407`, `426–450`, and `518` (with the $\mathbb{R}$/$\mathbb{C}$ convention on lines `366–368`).
2. `PROOF.md` L149 cites the "Inverse Function Theorem" for the parametrized system $\widetilde{\Phi}(U, D) = 0$; the direct form is the Implicit Function Theorem (equivalently the Inverse Function Theorem applied to $(U, D) \mapsto (\widetilde{\Phi}(U, D), D)$), and shrinking $D_\sigma$ sufficiently close to $\frac{1}{p} J_p$ ensures $\det d_U \widetilde{\Phi}(U_\sigma, D_\sigma) \neq 0$ by continuity.

---

## 5. What Is Not Established

- **Rational amplitudes ($\mathbb{Q}$ / $\mathbb{Q}(i)$):** Not established whether every rational-1PFA stochastic language is recognized by a *rational*-amplitude LaQFA (the proof establishes $\mathbb{C}$ and algebraic $\mathbb{A}$ amplitudes only).
- **Emptiness / isolated-cutpoint decidability (`Automata_and_Quantum_Computing-v28.tex` line 880):** Not established whether Problems 4 & 5 are decidable for *rational*-transition LaQFAs (nor is a full effective-computability writeup for algebraic-transition Problems 4 & 5 given), nor whether Problems 6 & 7 (isolated cutpoint) are decidable for LaQFAs or other intermediate QFA models.
- **No-right-endmarker LaQFAs:** The construction uses standard LaQFA endmarkers $\cent, \dollar$ (and notes $\cent$ can be omitted when $\dollar$ is kept); recognition without $\dollar$ is not claimed.
- **Bounded-error inclusions (line 775):** Strictness of $\mathrm{KWQFA} \le \mathrm{NaQFA} \le \mathrm{BiQFA}$ is untouched.
- **Formalization / peer review:** Proof is an internally audited written proof (using the analytic Inverse/Implicit Function Theorem) with exact algebraic/cyclotomic verification of all algebraic lemmas and Jacobians in `verify.py`; it is not yet Lean-checked or externally peer-reviewed.
