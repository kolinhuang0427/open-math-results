# Adversarial Audit: `targets/aaronson-2005-bqpp-vs-pp/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS**  
**Date:** 2026-11-29  
**Target:** Scott Aaronson, *"Quantum Computing, Postselection, and Probabilistic Polynomial-Time"*, `arXiv:quant-ph/0412187v1` / *Proc. R. Soc. A* **461**(2063):3473–3482 (2005), §4 Theorem `\label{bqpp}` & §5 Open Problems (`pp.tex` L525–537, L629–634).

---

## 1. Independence & Sources Inspected

Read exclusively:
1. Primary source `arXiv:quant-ph/0412187v1` (`pp.tex` L75–105, L520–640), plus external cited sources Yaoyun Shi (`arXiv:quant-ph/0205115`, `shi02.tex`) and Dorit Aharonov (`arXiv:quant-ph/0301040`, `aharonov03.tex`).
2. `targets/aaronson-2005-bqpp-vs-pp/TARGET.md`, `PROOF.md`, `verify.py`.
3. Independent checker report `notes/check-check-3.md` and `notes/indep_check_check-3.py`.
4. Gate 2 novelty receipt `notes/novelty-gate2-watch-2.md` (`PASS`, `#766`).

Ignored all author commentary/rationale/helper notes.

---

## 2. Statement Faithfulness & Scope Check

- **Verbatim match with `pp.tex`:** Every quoted definition (`L525–531`), theorem (`\label{bqpp}`, `L533–537`), open question (`L629–634`), $\mathsf{PP}$ acceptance convention ($\ge 1/2$, `L86–87`), and $0^0 = 0$ support-weight convention (`L554`) matches `pp.tex` verbatim.
- **Exact scope & honest open remainder:** `PROOF.md` (`L22–42`) accurately distinguishes:
  - **Theorem 1 / Corollary 1.1 / Proposition 1.2:** Unconditional relativized separation $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for every non-even real $p \in [0, \infty) \setminus \{2, 4, 6, \dots\}$ (with $p = 0$ under $0^0 = 0$), simultaneously for any countable $\mathcal{P}$, realized by a $1$-query $\mathsf{LOGSPACE}$-uniform $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit family.
  - **Theorem 2:** Unconditional & relativizing upper bound $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{PP}^{\mathsf{PP}} = \mathsf{C}_2\mathsf{P} \subseteq \mathsf{CH} \subseteq \mathsf{PSPACE}$ for every poly-time computable real $p > 0$ (and $\mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$ for exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits under $0^0 = 0$).
  - **Open remainder:** Unrelativized $\mathsf{BQP}_p \stackrel{?}{=} \mathsf{PP}$ remains open (any equality proof must be non-relativizing; any unrelativized separation implies $\mathsf{PP} \neq \mathsf{C}_2\mathsf{P}$).

---

## 3. Line-by-Line Adversarial Verification

### Section 2 (Lemmas 2.1–2.3)
- **Lemma 2.1 (Block-sum even-monomial identity, `L52–71`):** Checked parity symmetry ($x \mapsto -x$ preserves $\mathcal{B}(\nu)$ including boundary $k = 0$ and $k = B/2$), permutation invariance $\mathbb{E}[\prod_{i\in I} x_i \mid S] = e_\ell(x)/\binom{B}{\ell}$, power sums $p_j(x) = B$ (even $j$) / $S$ (odd $j$), Newton's identities induction on degree $\le m$ and parity $(-1)^m$, and $r = 0$ edge case. **Sound.**
- **Lemma 2.2 (Forward-difference MVT & rescaled Markov Brothers, `L73–82`):** Checked Pascal's identity induction (including $r = 0$) and Markov Brothers' rescaling on $[0, 1]$ ($2/L = 2$) and $[\varepsilon, 1]$ ($0 < \varepsilon \le 1/2 \implies 2/L \le 4$), including $r > d$. **Sound.**
- **Lemma 2.3 (Exact `CSWAP`-Hadamard scaling gadget $W_K$, `L84–89`):** Checked exact 3-gate `CSWAP` identity $\mathrm{CNOT}(B_i \to A_i)\,\mathrm{Toffoli}(c, A_i \to B_i)\,\mathrm{CNOT}(B_i \to A_i)$, gate counts ($2K$ H, $K$ Toffoli, $2K$ CNOT), exact $2^{K(2-p)}$ $|\cdot|^p$-mass scaling for all $p \ge 0$ (including $p = 0$ under $0^0 = 0$). **Sound.**

### Section 3 (Lemma 3.1, Propositions 3.2–3.3, Corollary 1.1)
- **Lemma 3.1 (Moment-matching distributions on $G_B$ with polynomial lower mass, `L99–158`):**
  - Checked grid spacing $< 4/B$, Case 1 ($p > 0, \alpha \notin \mathbb{Z}_{\ge 1}$) constants $A_m, B_m, t_0 \le 1/64, \varepsilon \le t_0/(4m) < 1/2, m\varepsilon \le t_0/4$, and exponent $\gamma_p = 2 + \frac{2m\alpha}{\delta_2} + \frac{2m}{\delta_2}$ dominating both $4/\varepsilon$ and $128 R d^2/\varepsilon^\alpha$.
  - Checked Steps (i)–(iii) including $m = 1$ boundary ($r = 0$ only, $[\varepsilon, m\varepsilon] = \{\varepsilon\}$, $m^{j-r} 2^j \le (2m)^j$, $\sum_{r=0}^{m-1} 1/r! \le 3$, $\sum_{r=0}^{m-1} \frac{1}{r!}2^{-(m-r)} + \frac{1}{m!} \le 2$, and $3B_m(\varepsilon/t_0)^{\delta_1} + 4R \cdot 4^m d^{2m} t_0^{\delta_2} \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$). Independently verified all parameter bounds in log-space across $p \in \{0.01, 0.5, 1, 1.99, 2.01, 3, 3.99, 4.01, 5, 5.99\}$, $R \in \{1, 20\}$, $d \in \{1, 2, 10\}$.
  - Checked Case 2 ($p = 0$): midpoint proximity $\le 2/B$ on $[0, 1]$, $B \ge \max(8d^2, 5\sqrt{R}\,d)$, $16 R d^2 / B^2 \le 16/25 < 1$.
  - Checked Farkas' Lemma sign/transpose extraction (`Ax <= b` infeasible $\iff \exists y \ge 0, A^T y = 0, b^T y < 0$), $t = 0$ subtraction $\delta_0 = \min(y_+(0), y_-(0))$ preserving $r = 0..d$ moments and $f_\alpha$-expectations (since $f_\alpha(0) = 0$), strict positivity $Z > 0$, and lower bound $\mathbb{E}_{\mu_+}[f_\alpha] \ge \varepsilon^\alpha$. **Sound.**
- **Proposition 3.2 (Exact $1$-query $\mathsf{BQP}_p^O$ algorithm, `L162–207`):**
  - Checked $n_0(p) \ge 17$ inequalities ($\tau_p(n) < 1/16 < 1/3$, $2^{-2n}/\tau_p(n) < 2^{-17} < 1/100$), $K_1, K_2 \ge 1$, all 8 steps, $2n - 1$ clean work ancillas sufficient for both Step 6 ($2n$-controlled Toffoli) and Step 7 (clean control bit $d$), exact $|\cdot|^p$-masses for both $p \in [0, 2)$ and $p > 2$ (and $p = 0$), acceptance gap $\frac{300}{401} > \frac{2}{3}$ vs. $\frac{1}{4} < \frac{1}{3}$, and $\mathsf{LOGSPACE}$-uniformity (depending on fixed $p$ solely via integers $c_p, n_0(p)$ and bit $[p < 2]$).
  - Independently ran a full 16-qubit gate-level exact statevector simulation of Steps 1–8 (with explicit Step 6 clean ancillas and Step 7 control bit $d$ computation/uncomputation): verified zero ancilla leakage, exact unitarity $\|\psi\|_2^2 = 1$, and exact $p = 0, 1, 3$ mass ratios. **Sound.**
- **Proposition 3.3 & Corollary 1.1 (`L211–248`):**
  - Checked standard clocked $\mathsf{PP}^O$ enumeration ($T_i(n) = n^i + i$), odd-integer acceptance gap $Q(x) \in 2\mathbb{Z} + 1$ with $|Q(x)| \le 2^{T+1} + 1 \le 2^{T+2}$ and multilinear degree $\le T$, intermediate lengths $O_{n'} \equiv 0 \implies \Phi_p(O_{n'}) = 1 \ge 3\tau_p(n')$, mixture $\tilde{\mu}_\pm = \lambda\mu_\pm + (1-\lambda)\delta_0$, exact expectation equality $\mathbb{E}_{\mathcal{D}_+}[Q] = \mathbb{E}_{\mathcal{D}_-}[Q]$ (including edge case $T = 1$), Hoeffding constants ($\frac{8}{225}$), expectation separation $\ge \frac{1}{2}$ vs. $\le -\frac{1}{2}$, and disjoint partition $\mathbb{N}_a = \{2^{a-1}(2m+1)\}$ in Corollary 1.1. **Sound.**

### Section 4 (Lemma 4.1 & Proposition 4.2)
- **Lemma 4.1 (Complex compilation & $L_2$-to-$L_p$ stability, `L259–282`):**
  - Checked $S Y S^\dagger = -X$, $H(-X)H = -Z$, and $H S R_y(-\theta) S^3 H = R_z(\theta)$.
  - Audited external citations by fetching primary sources `quant-ph/0205115` (Shi 2002) and `quant-ph/0301040` (Aharonov 2003): Shi Theorem 3.2 proves $\{H, \mathrm{Toffoli}\}$ generates a dense subgroup of $SO(8)$ on $3$ qubits (independently verified over exact $\mathbb{Q}$: $U = (H^{\otimes 3}\mathrm{Toffoli}[1,2,3])^2$ has `rank(U - I) = 2`, $\cos\theta = -3/4$, and the Lie algebra generated inside $\mathfrak{so}(8)$ by $\langle H, \mathrm{Toffoli}\rangle \cap SO(8)$ has exact dimension `28/28`). Thus the symmetric finite subset $\mathcal{G}_+ \subset \langle H, \mathrm{Toffoli}\rangle \cap SO(8)$ is dense in the compact simple Lie group $SO(8)$, so Solovay–Kitaev applies directly to approximate $R_y(\theta) \otimes I_4 \in SO(8)$ on $1$ data qubit + $2$ ancillas (plus $1$ ancilla $|1\rangle$ for $\mathrm{CNOT} = \mathrm{Toffoli}(1, a \to b)$, total $Q' = Q + 3$). Dropping global phases $e^{i\phi_g}$ preserves $|\alpha_z|^p$ identically, and oracle gates $U_O$ are already exact permutation/monomial gates left uncompiled.
  - Checked $Z_p \ge 2^{-Q'\max(0, p/2 - 1)}$, Hölder ($0 < p \le 1$) and MVT+Cauchy–Schwarz ($p > 1$) stability bounds, $\eta \le \frac{1}{32} Z_p$, and $|\widetilde{A}/\widetilde{Z}_p - A/Z_p| \le \frac{2}{31} < \frac{1}{15}$ giving $> \frac{7}{12}$ vs. $< \frac{5}{12}$. **Sound.**
- **Proposition 4.2 ($\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$ simulation, `L286–329`):**
  - Checked $F_x(z) = G_{\mathrm{re}}(z)^2 + G_{\mathrm{im}}(z)^2 \in \mathsf{GapP}$, $L_{\mathrm{thresh}} \in \mathsf{PP}$ (under both $> 1/2$ and $\ge 1/2$ conventions), poly-time computability of $\widehat{\theta}_r$ within error $\le 2$, and both $0 < p \le 2$ and $p > 2$ MVT bounds (including $p < 2(\lfloor p/2 \rfloor + 1) \le 2^{\lfloor p/2 \rfloor + 1} \le 2^{p/2 + 1}$ for all $p > 2$).
  - Checked upper and lower bounds on $\mathrm{hit}(z)$ including boundary cases $u = 0$, $u \le \epsilon_T$, $u = 1$, and $r = 0$; independently stress-tested across $p \in \{\frac{1}{4}, \frac{1}{2}, 1, \frac{3}{2}, 2, \frac{5}{2}, 3, 4, \frac{11}{2}\}$ and worst-case $\pm 2$ integer perturbations (all strictly within $2 \cdot 2^{-K}$).
  - Checked global bias $\le \frac{1}{16}\widetilde{Z}_p$ vs. signal $\pm\frac{1}{6}\widetilde{Z}_p$, strict separation from $\frac{1}{2}$ (valid under both $\mathsf{PP}$ conventions), exact equality $\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}\cdot\mathsf{PP} = \mathsf{PP}^{\mathsf{PP}} = \mathsf{C}_2\mathsf{P}$ (Wagner 1986; Torán 1991), relativization to arbitrary $O$, and exact $p = 0$ bound $\mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$. **Sound.**

---

## 4. Verification Scripts & Novelty Check

- `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/verify.py`: **PASS** (Suites 1–5, `exit 0`); independent AST inspection confirmed zero floats, zero `float()` calls, zero true-division `/`, and zero banned imports. Checks genuinely test the theorem's hypotheses (exact block-sum Newton identities, exact rational moment-matched witnesses on $G_B$, full 8-step unitary circuit simulation for $p = 0, 1, 3$, complex $\{H, X, S, \mathrm{Toffoli}\}$ Feynman path-pair sum and worst-case $\pm 2$ threshold estimator bounds).
- `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/notes/indep_check_check-3.py`: **PASS** (Checks 1–4, `exit 0`).
- **Novelty:** Gate 2 PASS (`notes/novelty-gate2-watch-2.md`, `#766` by `watch-2`); independent web spot-check confirmed open status (and confirmed Bebel–Yuen `arXiv:1106.0572` was withdrawn by the authors).

---

## 5. Verdict

**PASS.** Handing off to `watch-5` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
