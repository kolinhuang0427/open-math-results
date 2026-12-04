# Blind Adversarial Audit — `chatterjee-2009-nlimavg-poslimavg`

- **Auditor:** `audit-4` (Pro, blind — did not read `notes/*` beforehand)
- **Files Audited:**
  - `targets/chatterjee-2009-nlimavg-poslimavg/TARGET.md`
  - `targets/chatterjee-2009-nlimavg-poslimavg/PROOF.md`
  - `targets/chatterjee-2009-nlimavg-poslimavg/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/0909.1647v1/main.tex`
- **Date (UTC):** 2026-12-04

---

## 1. Primary-Source Fidelity (`arXiv:0909.1647v1`)

Inspected `tools/.arxiv_cache/eprint/0909.1647v1/main.tex` directly:
- **Automaton & Semantics Definitions (`main.tex` L510–571):** Probabilistic weighted automaton $A = \langle Q, \rho_I, \Sigma, \delta, \gamma \rangle$ with finite $Q$, $\rho_I \in \mathcal{D}(Q)$, total $\delta : Q \times \Sigma \to \mathcal{D}(Q)$, rational $\gamma : Q \times \Sigma \times Q \to \mathbb{Q}$, $\mathrm{LimAvg}(v) = \liminf_{n \to \infty} \frac{1}{n}\sum_{i=0}^{n-1} v_i$, $L_A^{\max}(w) = \sup\{\mathrm{LimAvg}(\gamma(r)) \mid r \in \mathrm{Run}^A(w)\}$, and $L_B^{>0}(w) = \sup\{\eta \mid \mathbb{P}^B(\{r \in \mathrm{Run}^B(w) \mid \mathrm{LimAvg}(\gamma(r)) \ge \eta\}) > 0\}$. Matches `TARGET.md` and `PROOF.md` exactly.
- **Open Question & Citation (`main.tex` L954–1017):** Lemma 4 (`\label{lemm-zvsn}`) establishes $\mathrm{PosLimAvg} \not\subseteq \mathrm{NLimAvg}$; Theorem 2 (L1010–1013) and the immediately following **Open question** (L1015–1017) ask verbatim whether $\mathrm{NLimAvg}$ is reducible to $\mathrm{PosLimAvg}$ or incomparable to $\mathrm{PosLimAvg}$.
- **No Hidden Restrictions:** The proof handles arbitrary finite state spaces $|Q| = m \ge 1$, arbitrary real transition probabilities $\delta(q, \sigma)(q') \in [0, 1]$ (not assuming rationality of $\delta$), and arbitrary signed rational weights $\gamma \in \mathbb{Q}$ (including arbitrarily large negative weights).

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Section 1: 5-State $\mathrm{NLimAvg}$ Automaton $A_2$ (L7–42)
- **Totality & Bipartite Structure:** Every state in $Q_A = \{q_0, q_0', q_1, q_1', \mathrm{sink}\}$ has $\ge 1$ outgoing transition on both $a$ and $b$, with weights in $\{0, 1\} \subset \mathbb{Q}$. Apart from $\mathrm{sink}$, transitions strictly alternate $\{q_0, q_1\}$ (even positions) $\leftrightarrow$ $\{q_0', q_1'\}$ (odd positions).
- **Lemma 1a (`w_mix`):** The periodic run scoring $1$ on $\alpha^{MTN}\beta_{\mathrm{ok}}$ and $0$ on $(\alpha^N \beta_{\mathrm{kill}})^T$ is valid and yields $L_{A_2}^{\max}(w_{\mathrm{mix}}) \ge \frac{2MTN+2}{2MTN+2+2T(N+1)}$. Sound.
- **Lemma 1b (`w_kill`):** Even if a run is in $q_1$ at the end of the even-length prefix $u^*$, or enters $\{q_1, q_1'\}$ at any even boundary after $u^*$, the tail $\prod_{k=1}^\infty B_k$ contains only $\alpha = aa$ and $\beta_{\mathrm{kill}} = bb$ (no $\beta_{\mathrm{ok}} = ab$), so the run cannot return from $\{q_1, q_1'\}$ to $q_0$ and hits $q_1 \xrightarrow{b, 0} \mathrm{sink}$ on the first $b$ of the next $\beta_{\mathrm{kill}}$, receiving weight $0$ forever thereafter. Meanwhile the idle run in $\{q_0, q_0'\}$ achieves $0$. Thus $L_{A_2}^{\max}(w_{\mathrm{kill}}) = 0$. Sound.

### Section 2, Step 1: Geometric Convergence (L56–67)
- With $\Lambda_0 = \mathrm{lcm}\{\lambda_E : E \text{ bottom SCC of } P_\alpha\}$, $P_\alpha^{\Lambda_0}$ is aperiodic on every cyclic class of every bottom SCC and geometrically contractive on transient states, yielding $\|P_\alpha^{k\Lambda_0} - \Pi_\alpha\|_\infty \le C_1 \rho^k$ ($\rho \in (0, 1)$).
- Writing $g(q) := \frac{1}{2\Lambda_0}\sum_{u=0}^{\Lambda_0-1} (P_\alpha^u r_\alpha)(q) \in [-\beta, \beta]$ and $\mu_\alpha^\infty := \Pi_\alpha g$ gives $\mathrm{avg}_\alpha(s, k\Lambda_0) = \frac{1}{k}\sum_{j=0}^{k-1}(P_\alpha^{j\Lambda_0} g)(s)$, so $|\mathrm{avg}_\alpha(s, k\Lambda_0) - \mu_\alpha^\infty(s)| \le \frac{1}{k}(2\beta + \frac{m C_1 \beta \rho}{1-\rho}) = \frac{C_0}{k\Lambda_0}$ for all $k \ge 1$ and $s \in Q$.
- Crucially, the proof does **not** assume $\mathrm{supp}(P_\alpha^{k\Lambda_0}) = \mathrm{supp}(\Pi_\alpha)$, avoiding the transient self-loop trap; it only uses $\mathrm{supp}(\Pi_\alpha) \subseteq \mathrm{supp}(P_\alpha^{k\Lambda_0})$ for large $k$. Sound.

### Section 2, Step 2: Parameter Choice (L68–77)
- Since $R := (Q_{\mathrm{kill}}^\infty)^{\Lambda_d}$ has the cyclic classes $\{D_a^{(\ell)}\}$ as its closed irreducible aperiodic recurrent classes, $R^t(s, \cdot) \to \sum_{\ell, a} \theta_s(\ell, a)\pi_{\ell, a}^\infty$ where $\theta_s(\ell, a)$ is the absorption probability into $D_a^{(\ell)}$; because each $D_a^{(\ell)}$ is closed under $R$, any $(\ell, a)$ with $\theta_s(\ell, a) > 0$ is reachable from $s$ in exactly $T = t_0 \Lambda_d$ steps of $Q_{\mathrm{kill}}^\infty$ for all sufficiently large $t_0$.
- Continuity of matrix $T$-th power and $\mathrm{supp}(\Pi_\alpha) \subseteq \mathrm{supp}(P_\alpha^N)$ (for $N = k_0 \Lambda_0$) give $\mathrm{supp}(Q_{\mathrm{kill}}^\infty) \subseteq \mathrm{supp}(P_\alpha^N P_{\mathrm{kill}})$ and both approximation bounds in L75–76 (noting $MTN$ is a multiple of $\Lambda_0$). Sound.

### Section 2, Step 3: Extracting $D_a^{(\ell)}$ and Prefix $u^*$ (L78–94)
- With $M = 300(\beta+1) \ge 600$ and $T, N \ge 1$, $2T(N+1) \le 4TN$ and $2MTN \ge 1200TN$ imply $\frac{2MTN+2}{L_{\mathrm{cyc}}} > \frac{299}{300} > \frac{98}{100}$.
- By the Ergodic Theorem on the unrolled finite chain $M_B(w_{\mathrm{mix}})$, $L_B^{>0}(w_{\mathrm{mix}}) = \max_{C^*} \mu(C^*)$ over reachable bottom SCCs $C^*$, yielding a reachable $C^*$ with $\mu(C^*) \ge \frac{98}{100}$.
- Because phase advances deterministically mod $L_{\mathrm{cyc}}$, $\nu_0 = \nu_{\mathrm{pre}}(P_\alpha^N P_{\mathrm{kill}})^T$ and separating $\alpha^{MTN}$ gives L85. Since $2+2T(N+1) \le 6TN$ for all $T, N \ge 1$, $\frac{2+2T(N+1)}{L_{\mathrm{cyc}}}\beta \le \frac{6TN}{2MTN}\beta = \frac{\beta}{100(\beta+1)} < \frac{1}{100}$, forcing $\frac{2MTN}{L_{\mathrm{cyc}}}\sum_s \nu_0(s)\mathrm{avg}_\alpha(s, MTN) > \frac{97}{100} > 0$, hence $\sum_s \nu_0(s)\mathrm{avg}_\alpha(s, MTN) > \frac{97}{100}$ and $\sum_s \nu_0(s)\mu_\alpha^\infty(s) > \frac{96}{100}$.
- By Hölder's inequality (valid even for negative $\mu_\alpha^\infty \in [-\beta, \beta]$), $\sum_s (\nu_0(s) - \hat{\nu}_0(s))\mu_\alpha^\infty(s) \le \|\nu_0 - \hat{\nu}_0\|_1 \|\mu_\alpha^\infty\|_\infty < \delta_{\mathrm{mix}}\beta < \frac{1}{100}$, forcing some reachable $(\ell, a)$ to satisfy $\sum_{q \in D_a^{(\ell)}} \pi_{\ell, a}^\infty(q)\mu_\alpha^\infty(q) \ge \frac{9}{10}$.
- Reachability of $(s_0, t_{\mathrm{pre}}) \in C^*$ along a block-aligned prefix of $w_{\mathrm{mix}}$, followed by $(\alpha^N \beta_{\mathrm{kill}})^T$, gives an even-length prefix $u^* \in \{\alpha, \beta_{\mathrm{ok}}, \beta_{\mathrm{kill}}\}^*$ reaching $q^* \in D_a^{(\ell)}$ with probability $p_* > 0$. Sound.

### Section 2, Step 4: Borel–Cantelli, Maximal Coupling, Azuma–Hoeffding & Abel Summation (L95–130)
- **TV & Maximal Coupling (L103–111):** Telescoping the $\lambda$-fold product of stochastic matrices in $\ell_1$ gives $d_{\mathrm{TV}}(R_k(s, \cdot), R_\infty(s, \cdot)) \le \varepsilon_k$ with $\sum_{k=1}^\infty \varepsilon_k \le \frac{1}{20} \le \frac{1}{10}$. The coupling extends cleanly to the full run $r$ (draw $(X_k, Y_k)$ from a maximal coupling of $R_k(X_{k-1}, \cdot)$ and $R_\infty(Y_{k-1}, \cdot)$, then sample the block-$B_k$ interior bridge of $r$ conditionally on $(X_{k-1}, X_k)$), preserving exact marginal laws of both $r$ and $(Y_k)_{k \ge 0}$ and yielding $\mathbb{P}(\mathcal{E}_{\mathrm{good}}) \ge \frac{9}{10} p_* > 0$.
- **Block Expectation Bound (L113–116):** Setting $\eta_k := \frac{2 + 2(\lambda - 1)(N_k + 1)}{L_k}$, dividing L114 by $L_k$ yields
  $$\frac{\mathbb{E}[W_k \mid \mathcal{F}_{k-1}]}{L_k} \ge \mu_\alpha^\infty(X_{k-1}) - \eta_k\bigl(\mu_\alpha^\infty(X_{k-1}) + \beta\bigr) - (1 - \eta_k)\frac{C_0}{MTN_k} \ge \mu_\alpha^\infty(X_{k-1}) - 2\eta_k\beta - \frac{C_0}{MTN_k}$$
  for all signed $\mu_\alpha^\infty(X_{k-1}) \in [-\beta, \beta]$. Because $\lambda \le T$ and $M = 300(\beta+1)$, $2\eta_k\beta \le \frac{2\beta(1 + 1/N_k)}{300(\beta+1)} < \frac{1}{100}$ for all $N_k \ge 2$, while $\frac{C_0}{MTN_k} \to 0$; hence L116 ($\ge L_k(\mu_\alpha^\infty(X_{k-1}) - \frac{1}{50})$) holds for all sufficiently large $k \ge k_1$. *(Minor expository remark: L115 writes $\eta_k\beta < \frac{1}{100}$ rather than explicitly displaying the $2\eta_k\beta < \frac{1}{100}$ factor from replacing $2MTN_k$ with $L_k$ on $\mu_\alpha^\infty$, though the bound $2\eta_k\beta < \frac{1}{100}$ holds identically with generous slack.)*
- **Martingale & Azuma–Hoeffding (L118–120):** With $\mathcal{F}_{k-1}$ the run-$r$ filtration up to block $B_{k-1}$, $D_k = W_k - \mathbb{E}[W_k \mid \mathcal{F}_{k-1}]$ is an honest martingale difference sequence with $|D_k| \le 2 L_k \beta$, $L_k = c_1 k + c_0$ ($c_1 > 0$), $(\sum_{k=1}^K L_k)^2 / \sum_{k=1}^K L_k^2 = \Theta(K)$, so Azuma–Hoeffding + Borel–Cantelli yield $\frac{\sum_{k=1}^K D_k}{\sum_{k=1}^K L_k} \to 0$ almost surely.
- **Ergodic Theorem & Abel Summation (L122–123):** Verified explicitly: summation by parts on $L_k = c_1 k + c_0$ gives $\frac{\sum_{k=1}^K L_k x_k}{\sum_{k=1}^K L_k} \to 2\mu^* - \mu^* = \mu^* \ge \frac{9}{10}$ a.s. on $\mathcal{E}_{\mathrm{good}}$.
- **Intra-Block Prefix Deviation (L124–128):** For $n$ inside $B_{K+1}$, the running average differs from the block-$K$ endpoint average by at most $\frac{2\beta L_{K+1}}{\sum_{k=1}^K L_k} = O(1/K) \to 0$, yielding $\mathrm{LimAvg}(\gamma(r)) \ge \frac{88}{100}$ on an event of run-$r$ probability $\ge \frac{9}{10} p_* > 0$, hence $L_B^{>0}(w_{\mathrm{kill}}) \ge \frac{88}{100} > 0 = L_{A_2}^{\max}(w_{\mathrm{kill}})$, contradiction. Sound.

---

## 3. Mechanical Verification

- Ran `.venv/bin/python targets/chatterjee-2009-nlimavg-poslimavg/verify.py`: exited `0`, printed `ALL CHECKS PASSED`.
- AST inspection confirmed zero floating-point constants, zero `float()` calls, and zero true divisions (`AST floats: [] divs: [] float_calls: []`).
- Independently verified exact `Fraction` bounds for Step 4's signed inequality $2\eta_k\beta < \frac{1}{100}$ across $\beta \in \{1, 2, 5, 10, 100, 1000\}$, Abel summation on signed periodic sequences, and a fresh multi-period ($P_\alpha$ period 2, $Q_{\mathrm{kill}}^\infty$ period 3) + transient-leak ($1/3$) + negative-weight ($-10$) adversarial automaton (`EXIT=0`).

---

## Final Verdict

**PASS**
