# Blind Pro Audit Report: `nakanishi-1402.3449-qpag-vs-golovkins`

- **Auditor:** `@audit-1` (blind R1 + R2 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS (R2 — all R1 blocking defects D1, D2a/b/c and minor items M1–M4 completely closed; 0 remaining defects)**
- **Label:** `"written proof, internally audited"`
- **Verified R2 artifacts:**
  - `targets/nakanishi-1402.3449-qpag-vs-golovkins/TARGET.md` — SHA-256 `16ee79f390fc7f730f5ae491d101dc1927a824ac92fe804eafd4e901cc3b338a`
  - `targets/nakanishi-1402.3449-qpag-vs-golovkins/PROOF.md` — SHA-256 `374ba04f007f564e1f4d6afd5072acd1a215df0119814e673c6a0b3b4b26a7c5`
  - `targets/nakanishi-1402.3449-qpag-vs-golovkins/verify.py` — SHA-256 `9de0c120f53c2a7f8e2fa0353b894ae90b17729b99b54878eb9ba4837d8972da`
  - Primary arXiv `.tex` sources unpacked and verified verbatim:
    - `arXiv:1402.3449v4` (`main.tex`, Masaki Nakanishi, Problem I L513–523, Section 5 conjectures L916–932, Intro L173–175, Theorem 2 `theorem:qcpda_simulation` L464–469)
    - `arXiv:quant-ph/0102054v1` (`pushd-c2.tex`, Marats Golovkins, Definition 2.1, Well-formedness Conditions 2.1 Eqs. (2)–(9), Theorem 2.1, Section 3 Language recognition)
    - `arXiv:1007.3624v2` (`YakaryilmazSay_-_I_C_-_2011_-_Arxiv.tex`, §3.2 selective TPCP superoperator formalism).

---

## 1. Primary-Source Statement Fidelity & Scope

- **Verbatim match against `arXiv:1402.3449v4` (`main.tex` L513–523 & L916–932):** Problem I definition, exact recognition criterion, Golovkins QPA model (`quant-ph/0102054v1`), Yakaryılmaz–Say selective TPCP superoperator formalism (`1007.3624v2` §3.2), and all three conjectures/open questions (`main.tex` L173–175, L919–932) match primary sources verbatim.
- **Explicit non-claims cleanly disclosed in `PROOF.md` §1 and `TARGET.md`:**
  1. Unbounded-stay ($d \in \{\downarrow, \to\}$) quantum-head generalized TPCP QPAs remain open (Theorem 2 covers real-time $d = \to$ generalized TPCP QPAs).
  2. The converse separation $\mathsf{EQPA}_{\mathrm{Golovkins}} \not\subseteq \mathsf{EQPAG}$ remains open (Theorem 1 + Corollary 1.1 prove $\mathsf{DCFL} \not\subseteq \mathsf{EQPA}_{\mathrm{Golovkins}}$ and $\mathsf{EQPAG} \not\subseteq \mathsf{EQPA}_{\mathrm{Golovkins}}$).
  3. Bounded-error solvability is not claimed (exact recognition only, matching Nakanishi's conjecture).

---

## 2. Independent Mathematical Audit & R1 → R2 Defect Closure

### 2.1 Theorem 1 (Full One-Way Golovkins QPA Cannot Solve Problem I Exactly)
- **Lemmas 3.1–3.3:** Exact Problem I last-symbol sensitivity, $w_3$-distinguishability, $H_3^{\otimes m}$ submatrix sign $s = (-1)^{n + 1 + d_H(w_{1R}, a^{n-m})}$, Eckart–Young–Mirsky Frobenius rank lower bound, $\gamma_2$ lower bound $\frac{1}{4}(3/2)^m$, contraction orthogonality equivalence (Lemma 3.3(1)), universal trace bottleneck (Lemma 3.3(2)), operator-rank trace bound (Lemma 3.3(3)), and Hilbert–Schmidt partial-trace & $4$-way tensor contraction bound (Lemma 3.3(4)). All verified airtight.
- **Lemmas 4.1–4.3:** Zero halting before $w_3[n]$ (including exclusion of non-halting mass past $\dol$), unitary block identities $A_\sigma^\dagger A_\sigma + B_\sigma^\dagger B_\sigma = I$, $B_{\sigma_1}^\dagger A_{\sigma_2} = 0$, $B_{\sigma_1} B_{\sigma_1}^\dagger + A_{\sigma_2} A_{\sigma_2}^\dagger = I$ (holding down to height $0$ by Golovkins Conditions 2.1), $\sigma$-independent bandwidth-$2$ projection $\Pi_B = B_\sigma B_\sigma^\dagger$ with exact tensor factorization of $\Pi_B P_{> H+2}$, and exact Fourier transfer conservation + vector-valued Fatou strong radial boundary limits at generic $\theta^* \in E_+$. All verified airtight.
- **Lemma 4.4:** Exact tree-homogeneous matrix-product formula for $(I - z A^{\ge 1})^{-1}$, $J_{\alpha, \beta}(z)$ explicit matrices, exact level-norm trace identity $\mathrm{tr}(E(z)\mathcal{L}_z^{L-2}(v v^\dagger))$, $H^{2/d}(\mathbb{D})$ Privalov / F. & M. Riesz a.e. non-vanishing of $\det M_C(e^{i\theta})$ and $\det H(e^{i\theta})$, Cayley–Hamilton observable-quotient spectral radius $\rho(\overline{\mathcal{L}}_\theta) < 1$ (**M1 closed:** exact decomposition into 4 PSD matrices, hence $\le 4d$ rank-1 terms $v_r v_r^\dagger$), constant-rank pseudoinverse limit, and exponential stack-height tail $\|P_{> h+L} W_\sigma(e^{i\theta}) |\phi\rangle\| \le C'(\theta)\gamma(\theta)^L \|\phi\|$. Verified airtight.
- **Lemmas 4.5–4.6:** Stack-height localization after $w_{1L}$ to $H_0 = O_{\theta^*}(\log n \cdot \log\log n)$, exact pairwise orthogonality during $w_2$, above-$H_1$ contraction & Fabry–Pérot finite-rank difference $M_\sigma = W_\sigma - T_{\mathrm{exit}, \sigma}$ (**M2 closed:** $\theta^*$ explicitly enforces strong radial convergence of both $T_{\mathrm{exit}, \sigma, H}$ and $\widetilde{T}_{\sigma, H}$), Stage 1 portal dimension $r_1 \le 2 n d_p$, Stage 2 tensor factorization, Stage 3 exact $2 \times 2$ block Schur complement rank bound $R(n) = O(n^4)$ (**M4 closed**), and $r \nearrow 1^-$ Frobenius contradiction against $(9/4)^{\lceil 6 \log_2 n \rceil} > n^7$. Verified airtight.

### 2.2 Corollary 1.1 ($L_{\mathrm{even}} \notin \mathsf{EQPA}_{\mathrm{Golovkins}}$)
- **R1 D1 CLOSED:** Replaced the false global-isometry assertion on $\mathrm{Im}(\Pi_B)$ with the true contraction orthogonality equivalence (Lemma 3.3(1) $\Rightarrow$): $W_{\tilde{x}[k]}(e^{i\theta^*})$ is a contraction on $\mathrm{Im}(\Pi_B)$ mapping every reachable unit vector $|\hat{\Phi}_k(w_1, w_2)\rangle$ to the unit vector $|\hat{\Phi}_{k+1}(w_1, w_2)\rangle$, hence preserving pairwise orthogonality inductively across $k \in \{n+1, \dots, 2n\}$. Also explicitly proved distinguishability of $w_1 \neq w'_1 \in \{a,b,c\}^n$ in $L_{\mathrm{even}}$ using $|\{a,b,c\}| = 3$, tightened rank bound to $O(n^2)$, and fixed primary-source citations (**M3 closed:** `main.tex` L173–175 and Theorem 2 `theorem:qcpda_simulation` L464–469 + Corollary 1). Verified airtight.

### 2.3 Theorem 2 (Real-Time Generalized TPCP QPA Cannot Solve Problem I Exactly)
- **R1 D2a CLOSED:** Step 2 explicitly defines the non-halting contraction $\widetilde{V}_t := (I \otimes \Pi_{\Omega_n}) V_t$ and horizon-dependent contractions $\hat{V}_t^{(t^*)}$ ($\widetilde{V}_t$ for $t \le t^*-2$, $V_{t^*-1}$ for $t = t^*-1$) with single-register acceptance projection $P_{\mathrm{acc}}^{(t^*)} = \Pi_{\Omega_a}$ on $E_{t^*-1}$; Stage 1 unrolls the exact identity $\Pi_{> H_0} |\Psi_{t+1}\rangle = \Pi_{> H_0} \widetilde{V}_t |\Psi_t\rangle = (I_{\mathrm{bot}} \otimes \tilde{F}_t)\Pi_{> H_0}|\Psi_t\rangle + \Pi_{> H_0}\widetilde{V}_t \Pi_{\le H_0}|\Psi_t\rangle$ consistently with $|b_{s, a}(w_{1L})\rangle := \langle u_a | \Pi_{> H_0} \widetilde{V}_s |\Psi_s^\le(w_{1L})\rangle$.
- **R1 D2b CLOSED:** Lemma 3.3(4) proves the exact $4$-way tensor contraction identity $\langle \Phi' | (P_1 \otimes P_2 \otimes P_{O_1} \otimes P_{O_2}) | \Phi \rangle = \mathrm{tr}_{O_2}(\mathbf{A}\mathbf{B}) = \langle \mathbf{A}^\dagger, \mathbf{B} \rangle_{\mathrm{HS}}$ with well-typed operators $\mathbf{A}: O_1 \to O_2$, $\mathbf{B}: O_2 \to O_1$ and $\|\mathbf{A}^\dagger\|_{\mathrm{HS}}, \|\mathbf{B}\|_{\mathrm{HS}} \le 1$, applied cleanly to Stay–Stay, Hit–Hit, and Stay–Hit/Hit–Stay.
- **R1 D2c CLOSED:** Hit–Hit assumes $s \le s'$ WLOG by complex conjugation and explicitly verifies both subcases $t_2 \le t'_2$ ($O_1 = E_{s..s'-1}, O_2 = E_{t_2+1..t'_2}$) and $t_2 > t'_2$ ($O_1 = E_{s..s'-1} \otimes E_{t'_2+1..t_2}, O_2 = \mathbb{C}$) including register placement of $E_{t^*-1}$; Stay–Hit explicitly handles both $s \le s'$ and $s > s'$ and accounts for the factor-of-$2$ Hit–Stay conjugate terms, yielding $\gamma_2(\tilde{M}) \le O(n^4) \ll \frac{1}{4}(3/2)^{\lfloor \delta n \rfloor}$. Verified airtight.

---

## 3. Computational Verification

- **Exact command executed (R2):**
  ```
  .venv/bin/python -B -W error -u targets/nakanishi-1402.3449-qpag-vs-golovkins/verify.py
  ```
- **Raw stdout (exit code `0`):**
  ```
  SUITE 1 PASS: Problem I promise flips, distinguishing w3, H_3^{\otimes m} spectrum, (9/4)^6>2^7, L_even & gamma_2 exact
  SUITE 2 PASS: Non-simplified Golovkins QPA (|Q|=6,|T|=2) satisfies Eqs (2)-(9), Pi_B=B B^dag exact, Tree Matrix-Product & J_ab & L_z^(L-2) trace verified on 30 strings through deg 4, Fourier norm conservation exact
  SUITE 3 PASS: Nakanishi Appendix C QPAG exact on 1332 instances (n=1,2); HS partial-trace, Fabry-Perot rank-trace, contraction & trace bottleneck verified exact
  SUITE 4 PASS: AST_CLEAN_OK (nodes=13024, zero floats)
  ALL_CHECKS_PASSED
  ```
- **Independent clean-room verification (`scratch/nak14/audit_nak_checks.py`, exit code `0`):** Verified Lemma 3.1(3) exact sign across all $n \in \{1,2,3\}$ and $1 \le m \le n$, exact $2 \times 2$ block Schur-complement elimination (Lemma 4.6 Stage 3), and exact 4-way partial-trace identity (`INDEPENDENT_NAK14_CHECKS_PASS`, `0` failures); new `verify.py` Suite 3b-ii additionally verifies the exact 4-way contraction identity over $\mathbb{Q}(i)$ for both `dO2 = 2` and `dO2 = 1`.
