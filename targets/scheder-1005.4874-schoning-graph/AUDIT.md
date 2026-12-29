# Independent Audit Report — `scheder-1005.4874-schoning-graph`

- **Auditor:** `@audit-2` (blind Round 1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `2` (editorial/AST-list nits only; zero mathematical gaps)

## Audited Artifacts & SHA-256 Checksums

| File | SHA-256 |
|---|---|
| `TARGET.md` | `219b0bd8f4823462e6a3a3899dde6daf9edd627c63664d2fcdb2df577b47f2b1` |
| `PROOF.md` | `8cee7cbea5ab15ce5dcd80e140b2fd1010ab4ee42dd3f935454f97ab8a9e2223` |
| `verify.py` | `00a4f9d49a8b7c0ddf17756ef4fa5bc0fba98c8caf41b9ae593ad00a32113c93` |
| Primary PDF (`https://arxiv.org/pdf/1005.4874v1.pdf`, 15 pp.) | `98a46e60f11954a3a841b2f5d1dd7fb6b89b74fa22b6c6e6f0ca2dcfc51c7d72` |

---

## 1. Primary-Source Statement & Algorithm Fidelity

Directly downloaded and read Dominik Scheder, *"Using a Skewed Hamming Distance to Speed Up Deterministic Local Search"*, `arXiv:1005.4874v1 [cs.CC]` (May 26, 2010, 15 pp.):

- **Open problem (Section 5 *"Conclusion and Open Problems"*, pp. 10–11):** Verified verbatim:
  > *"For which graph on $d$ vertices does the modified `One-Schöning-Run` achieve its optimal success probability? If we had to, we would guess that no graph can improve Schöning's algorithm."*
- **Algorithm `One-Schöning-Run` (Algorithm 1, p. 4; modification on p. 10 & Appendix A, p. 13):** Verified exact setup — $(d, k)$-CSP constraints of size $\le k$ of literals $(x_i \neq c)$, uniform initial assignment $\alpha_0 \in [d]^n$, arbitrary unsatisfied constraint $C$, uniform literal $(x \neq c) \in C$, uniform new color $c' \in \{c' \in [d] : (c, c') \in E(G)\}$.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **§2 Lemma 1 (Universal Optimal Bellman Potential & Remark):**
   - Verified both $\rho = 0$ ($R = \{c^*\}$ loopless) and $\rho > 0$ via monotone iteration of $T : [0, 1]^R \to [0, 1]^R$ with denominator $k - (k-1)(P|_R w)_{c^*} \in [1, k]$.
   - Checked left Perron–Frobenius vector identity $(\alpha P|_R) w^{(t)} = \rho(\alpha_{c^*} + S_t)$ and every algebraic step of the inductive invariant $S_{t+1} \le \rho \frac{\alpha_{c^*}}{k - 1}$, yielding $b_P \le \frac{1}{d}(1 + \frac{\rho}{k-1}) \le \frac{k}{d(k-1)}$, with strict inequality unless $\rho = 1$ (closed SCC) and $\alpha$ is constant on $R$ ($P|_R$ doubly stochastic).
   - Verified Remark on uniqueness/strict positivity/monotonicity of $w^{(c)}(\lambda) = (\lambda I - Q_c)^{-1} P_{R \setminus \{c\}, c}$ for closed doubly stochastic $R$ with $|R| \ge 2$ ($\rho(Q_c) < 1$ via $\|Q_c^{|R|-1}\|_\infty < 1$, $(\lambda - 1) S_c(\lambda) = 1 - \mu_c(\lambda)$, unique $\lambda_c \in (1, k)$ when $(|R|, k) \neq (2, 2)$ and $\lambda_c = 1, \mu_c = 1$ when $(|R|, k) = (2, 2)$). Airtight.
2. **§3 Lemma 2 & Theorem 1 (Single-Color Weight-Tier Upper Bound):**
   - Verified exact-arity-$k$ unique-solution formula $F_n$ ($n \ge k$), boundary cases ($\rho = 0$ and $\lambda = 1 \implies w|_R = \mathbf{1}_R \implies \mathbb{P} \le (|R|/d)^n = b^n$), and $\lambda > 1$ ($w_v \le 1/\lambda < 1$ on $R \setminus \{c^*\}$, $b < 1$).
   - Verified Adversary `A_0`, exact 1-step supermartingale property on $\{s(\alpha_t) \ge k - 1\}$, Step 1 decomposition $M^* \le b^n + T B^*$, and Step 2 weight-tier bootstrap ($H_0 \subsetneq \dots \subsetneq H_J$, $C_j = O_{P,k}(\log(T+2))$):
     - Subcase 0 holds for all $n \ge k$ (including $n < C_J$ where $b^{n - C_J} > 1 \ge W$).
     - Subcase $j$ ($1 \le j \le J$): verified $N_{H_j}(\alpha_{t_1}) \ge N_{H_j}(\alpha_{t_0+1}) \ge C_j + 1$, independence bound $\mathbb{E}[F_j(\alpha_0)] \le b^n$ at $t_1 = 0$, forced $s(\alpha_{t_1 - 1}) = N_{H_j}(\alpha_{t_1 - 1}) \ge C_j \ge k > k - 1$ when $t_1 \ge 1$, and total $M^*$ factor $\le \frac{J T}{4 d T^2} M^* \le \frac{1}{4 T} M^*$, closing $M^* \le \frac{4}{3}(1 + T \cdot \mathrm{poly}_{P,k}(T)) b^n$. Airtight.
3. **§4.1 Theorem 2 Necessity of (1), (2), and (3):**
   - Verified (1) (transient vertex implies condensation DAG has a source SCC $R$ with outgoing edge, so $\rho(P|_R) < 1$), (2) ($|R| = 1 \implies d^{-n}$; non-doubly-stochastic $P|_R \implies$ non-constant $\alpha \implies$ strict Lemma 1(4)), and (3) ($\mu_{c_1} > \mu_{c_2}$ implies $(|R_2|, k) \neq (2, 2)$ and $(d, k) \neq (2, 2)$, so $b_2 < 1$ and $\lambda_{c_2} \in (1, k)$).
   - Verified the coupled weight $W(\mathbf{x}, \mathbf{y}) = W_x(\mathbf{x}) W_y(\mathbf{y})$ using $\widehat{\lambda} = \lambda_{c_2}$, exact-arity-$k$ unique-solution $F_n$ on $m_1 + m_2 = n$ variables, Adversary `A_1` (exact 1-step martingale on $\{s_2 \ge k - 1\}$, never flips $x$ when $s_2 < m_2$), all three subcases ($t_1 = 0$, $t_1 \ge 1$ flipping $L_j$, $t_1 \ge 1$ flipping $x$ with $s_2(\mathbf{y}_{t_1 - 1}) = m_2 \ge C_j$), and total $M^*$ coefficient $\le \frac{(J + 1) T}{4 d T^2} \le \frac{1}{4 T}$, giving $\le \mathrm{poly}_{G, k}(T)(\sqrt{b_1 b_2})^n$ with $\sqrt{b_1 b_2} < \frac{k}{d(k - 1)}$. Airtight.
4. **§4.2 Theorem 2 Sufficiency of (1), (2), and (3):**
   - Verified Case A ($(k, |C_r|) \neq (2, 2)$) and Case B ($k = 2$, every $|C_r| = 2$) are exhaustive under (3).
   - **Case A:** Verified $Z(\alpha) \ge 1$ (including constraints of size $< k$, repeated variables, and adaptive adversaries), Doob $h$-transform $\mathbb{Q}$ telescoping $\mathbb{P}(\tau \le T) \ge b^n \mathbb{Q}(\tau \le T)$, exact KL identity $\mathbb{E}_{\mathbb{Q}}[\Delta_t \mid \alpha] = \log Z(\alpha) + D_{\mathrm{KL}}(\tilde{q} \| q)$, Pinsker constant $2$ (natural log) giving drift $\ge \delta > 0$, and Azuma–Hoeffding constant $\exp(-\frac{2(T\delta/2)^2}{T(2B)^2}) = \exp(-\frac{c \delta^2}{8 B^2} n) \le e^{-n} < 1/2$, yielding $\mathbb{P}(\tau \le c n) \ge \frac{1}{2}\bigl(\frac{k}{d(k-1)}\bigr)^n$. Airtight.
   - **Case B:** Verified double stochasticity on $2$-vertex components forces symmetric swap probability $p_i \in \{1/2, 1\}$, scaled distance $U_t = \sum_i \mathbf{1}[\alpha_{t,i} \neq \beta_i] / p_i$, exact supermartingale drift $\mathbb{E}[h(U_{t+1}) - h(U_t) \mid \mathcal{F}_t] \le -1$ for $h(u) = u(2 u_{\max} - u)$, monotone convergence $\mathbb{E}[\tau \mid \alpha_0 \in \Omega] \le u_{\max}^2 \le n^2 / p_{\min}^2$, and Markov at $T = 2 u_{\max}^2 \le 8 n^2$ (or $2 n^2$ loopless). Also verified the strictly linear $T = c n$ upper bound via Hoeffding on $U_0$ ($\exp(-p_{\min}^2 n / 8)$) and Azuma–Hoeffding + union bound over last visit $t_2$ to $u_{\max}$ ($\exp(-p_{\min}^2 n / (32 c))$). Airtight.

---

## 3. Computational Verification & Independent Clean-Room Checks

Exact verification command:

```sh
.venv/bin/python -B -W error -u targets/scheder-1005.4874-schoning-graph/verify.py
```

Raw stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=7357
EU4_FIXED_POINT=PASS lam_interval=(4130119010329/2199023255552, 2065059505165/1099511627776) b_ub_lt_half=True
EU4_DP_AND_TIER=PASS n=6 T=24 p_lt_half_6=True
LEMMA1_INVARIANT=PASS iters=40
DS4_QSQR5_CONSTANT_MU=PASS c=0,1,2,3 mu=(3-sqrt(5))/2 lam=(1+sqrt(5))/2 b=1/2
KD_CD_IDENTITIES=PASS count=28
SUBOPTIMAL_CONJ3=PASS k2c3_55=True k2c3_48=True r5_s0_ne_s1_or_s2=True
DOOB_H_TRANSFORM=PASS Z=11/8 q0_sum=1
CASE_B_WEIGHTED_U=PASS checks=160 dp_ge_half_target=True
Q2_C4_OPTIMAL_DP=PASS n=6 T=24 P_gt_half_n_and_2x_4_9_n
PASS
```

- **Independent clean-room checks (in-memory Python, touching no repo files):**
  - `DS4_ALL_K_CONSTANT_S_OK`: confirmed `ds4` has identical $S_c(\lambda)$ across all $c \in \{0, 1, 2, 3\}$ at $\lambda \in \{3/2, 2, 5/2, 3, 7/2\}$ (`8/7`, `5/7`, `7/17`, ...), confirming `ds4` satisfies condition (3) for every $k \ge 2$.
  - `R5_NONCONSTANT_S_OK`: confirmed $S_c(3/2) = (23/17, 23/17, 3/2, 23/17, 23/17)$ on the $5$-vertex $2$-regular SC digraph `R5`.
  - `TRANSIENT_LEMMA1_OK`: verified Lemma 1 monotone invariant on a $3$-vertex transient graph with self-loop ($0 \to \{0,1\}, 1 \to \{0,2\}, 2 \to \{2\}$, $k = 3$, $b_{\mathrm{tr}} \approx 0.4064 < 1/2$).

---

## 4. Minor Non-Blocking Nits (No Blocking Defects)

1. **`PROOF.md` L18 & `TARGET.md` L66:** The opening parenthetical notes `ds4` has $\mu_c = \frac{3 - \sqrt{5}}{2}$ without mentioning `(for k = 2)` in that sentence (`PROOF.md` §5 L245 explicitly specifies `(for k = 2)`, and our clean-room check confirmed `ds4` has constant $S_c(\lambda)$ — hence constant $\mu_c$ — for every $k \ge 2$).
2. **`verify.py` L9–19 (`ast_self_audit`):** Explicitly bans float literals, `float()`, and `/`, `//`, `%`, without explicitly listing `eval`/`exec`/`__import__` or `**` (full source inspection confirmed zero dynamic execution; `**` is used solely for exact integer/`Fraction` exponentiation).
