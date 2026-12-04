# Proof: $\mathrm{NLimAvg}$ is Incomparable to $\mathrm{PosLimAvg}$

**Theorem.** *There exists a $5$-state nondeterministic limit-average automaton $A_2$ over the binary alphabet $\Sigma = \{a, b\}$ (with weights in $\{0, 1\}$) whose quantitative language $L_{A_2}^{\max} : \{a, b\}^\omega \to \mathbb{R}$ is not expressible by any $\mathrm{PosLimAvg}$ automaton. Combined with Chatterjee–Doyen–Henzinger (`arXiv:0909.1647v1`, Theorem 2 & Lemma 4), $\mathrm{NLimAvg}$ and $\mathrm{PosLimAvg}$ are incomparable in expressive power.*

---

## 1. The Separating $\mathrm{NLimAvg}$ Automaton $A_2$

Let $\Sigma = \{a, b\}$, and group letters into $2$-letter blocks: $\alpha := aa$, $\beta_{\mathrm{ok}} := ab$, $\beta_{\mathrm{kill}} := bb$. Define the $5$-state $\mathrm{NLimAvg}$ automaton
$$A_2 = \langle Q_A, \rho_A, \{a, b\}, \delta_A, \gamma_A \rangle$$
with state set $Q_A = \{q_0, q_0', q_1, q_1', \mathrm{sink}\}$, initial state $q_0$ ($\rho_A(q_0) = 1$), and transition table $(q, \sigma) \mapsto \{(q', w)\}$:
- From $q_0$ (even-position idle mode):
  - on $a$: $(q_0', 0)$ and $(q_1', 1)$ (nondeterministic branch to scoring mode on an $\alpha$-block);
  - on $b$: $(q_0', 0)$.
- From $q_0'$ (odd-position idle mode):
  - on $a, b$: $(q_0, 0)$.
- From $q_1$ (even-position scoring mode):
  - on $a$: $(q_1', 1)$;
  - on $b$: $(\mathrm{sink}, 0)$.
- From $q_1'$ (odd-position scoring mode):
  - on $a$: $(q_1, 1)$ (continues $\alpha = aa$ with weight $1$);
  - on $b$: $(q_0, 1)$ (completes $\beta_{\mathrm{ok}} = ab$ with weight $1$ and returns to $q_0$).
- From $\mathrm{sink}$:
  - on $a, b$: $(\mathrm{sink}, 0)$.

All weights lie in $\{0, 1\}$. On any infinite concatenation of $2$-letter blocks from $\{\alpha, \beta_{\mathrm{ok}}, \beta_{\mathrm{kill}}\}$:
1. Along any segment $\alpha^K \beta_{\mathrm{ok}}$ ($K \ge 1$) starting from $q_0$, a run may take $q_0 \xrightarrow{a, 1} q_1' \xrightarrow{a, 1} q_1$ and remain in $\{q_1, q_1'\}$ through $\alpha^{K-1}$, then exit via $q_1 \xrightarrow{a, 1} q_1' \xrightarrow{b, 1} q_0$, collecting weight $1$ at every one of the $2K + 2$ letters and returning to $q_0$. Along $\alpha^K \beta_{\mathrm{kill}}$, staying in $\{q_0, q_0'\}$ earns $0$ on all $2K + 2$ letters and returns to $q_0$.
2. Because $A_2$ is bipartite between $\{q_0, q_1\}$ (even indices) and $\{q_0', q_1'\}$ (odd indices) apart from $\mathrm{sink}$, any run entering $\{q_1, q_1'\}$ at or after an even-aligned boundary before a block $\beta_{\mathrm{kill}} = bb$ must visit $q_1$ on the first $b$ of that $\beta_{\mathrm{kill}}$ and transition to $\mathrm{sink}$, receiving weight $0$ forever thereafter.

In particular, we have the following two exact evaluations (verified by exact Karp maximum-mean-cycle computation in [`verify.py`](verify.py)):

- **Lemma 1a (Mixed periodic word).** For any integers $M, T, N \ge 1$, let
  $$w_{\mathrm{mix}} := \bigl(\alpha^{M T N} \cdot \beta_{\mathrm{ok}} \cdot (\alpha^N \cdot \beta_{\mathrm{kill}})^T\bigr)^\omega.$$
  Then
  $$L_{A_2}^{\max}(w_{\mathrm{mix}}) \ge \frac{2 M T N + 2}{2 M T N + 2 + 2 T (N + 1)}.$$
  *Proof.* Take the periodic run that scores $1$ on every letter of each $\alpha^{MTN} \beta_{\mathrm{ok}}$ segment (weight $2MTN + 2$) and stays in $\{q_0, q_0'\}$ (weight $0$) during each $(\alpha^N \beta_{\mathrm{kill}})^T$ segment of length $2T(N+1)$. $\square$

- **Lemma 1b (Non-periodic kill word).** For any even-length finite prefix $u^* \in \{\alpha, \beta_{\mathrm{ok}}, \beta_{\mathrm{kill}}\}^*$, integers $M, T, \lambda \ge 1$, and any positive integer sequence $(N_k)_{k \ge 1}$, let
  $$w_{\mathrm{kill}} := u^* \cdot \prod_{k=1}^\infty B_k, \qquad B_k := \alpha^{M T N_k} \cdot \beta_{\mathrm{kill}} \cdot (\alpha^{N_k} \cdot \beta_{\mathrm{kill}})^{\lambda - 1}.$$
  Then $L_{A_2}^{\max}(w_{\mathrm{kill}}) = 0$.
  *Proof.* Because $u^*$ and every $B_k$ have even length, every $\beta_{\mathrm{kill}} = bb$ in the tail begins at an even position. Any run $r \in \mathrm{Run}^{A_2}(w_{\mathrm{kill}})$ either never enters $\{q_1, q_1'\}$ after $u^*$ (all weights after $u^*$ are $0$, so $\mathrm{LimAvg}(\gamma_A(r)) = 0$), or enters $\{q_1, q_1'\}$ at some position after $u^*$, in which case at the next $\beta_{\mathrm{kill}} = bb$ (finitely many steps later) it visits $q_1$ on the first $b$ and transitions to $\mathrm{sink}$, receiving weight $0$ forever thereafter, again giving $\mathrm{LimAvg}(\gamma_A(r)) = 0$. $\square$

---

## 2. Impossibility for Any $\mathrm{PosLimAvg}$ Automaton $B$

Suppose for contradiction that there exists a $\mathrm{PosLimAvg}$ automaton
$$B = \langle Q, \rho_I, \{a, b\}, \delta, \gamma \rangle$$
with $|Q| = m \ge 1$ states such that $L_B^{>0}(w) = L_{A_2}^{\max}(w)$ for all $w \in \{a, b\}^\omega$. Fix an integer $\beta \ge \max\{|\gamma(q, \sigma, q')| : q, q' \in Q, \sigma \in \{a, b\}\} + 1 \ge 1$.

For any finite word $u \in \{a, b\}^*$, let $P_u \in [0, 1]^{Q \times Q}$ denote the $1$-step Markov transition matrix on $Q$ induced by reading $u$. Define the $2$-step block transition matrices
$$P_\alpha := P_a^2, \qquad P_{\mathrm{ok}} := P_a P_b, \qquad P_{\mathrm{kill}} := P_b^2.$$
For $s \in Q$ and $L \ge 1$, let $\mathrm{avg}_\alpha(s, L)$ denote the expected per-letter weight during $\alpha^L$ (over $2L$ letters) starting from $s$:
$$\mathrm{avg}_\alpha(s, L) := \frac{1}{2L} \, \mathbb{E}_s^B\Bigl[\sum_{t=0}^{2L-1} \gamma(q_t, a, q_{t+1}) \;\Big|\; w[0..2L-1] = a^{2L}\Bigr] \in [-\beta, \beta].$$

### Step 1: Geometric Convergence to Limit Matrices $\Pi_\alpha$ and $Q_{\mathrm{kill}}^\infty$

Consider the finite Markov chain $P_\alpha$ on $Q$. Each bottom strongly connected component (bottom SCC) $E \subseteq Q$ of $P_\alpha$ has a finite period $\lambda_E \in \{1, \dots, m\}$. Let $\Lambda_0 := \mathrm{lcm}\{\lambda_E : E \text{ bottom SCC of } P_\alpha\}$. On each cyclic class of each bottom SCC, $P_\alpha^{\Lambda_0}$ is irreducible and aperiodic, while transient states leave the transient set geometrically fast. By standard finite-state Markov chain convergence, there exist constants $C_1 > 0$, $C_0 > 0$, and $\rho \in (0, 1)$ (depending only on $B$), a stochastic limit matrix $\Pi_\alpha := \lim_{k \to \infty} P_\alpha^{k \Lambda_0}$, and limit expected per-letter weights $\mu_\alpha^\infty(s) \in [-\beta, \beta]$ ($s \in Q$) such that for all integers $k \ge 1$ and all $s \in Q$:
1. $\|P_\alpha^{k \Lambda_0} - \Pi_\alpha\|_\infty \le C_1 \rho^k$, and
2. $|\mathrm{avg}_\alpha(s, k \Lambda_0) - \mu_\alpha^\infty(s)| \le \frac{C_0}{k \Lambda_0}$.

(Note carefully: we do **not** assume $\mathrm{supp}(P_\alpha^{k\Lambda_0}) = \mathrm{supp}(\Pi_\alpha)$, because transient states with self-loops retain exponentially small positive probability $P_\alpha^{k\Lambda_0}(s, s) > 0$; we only use entrywise convergence $\|P_\alpha^{k\Lambda_0} - \Pi_\alpha\|_\infty \le C_1\rho^k$, which implies $\mathrm{supp}(\Pi_\alpha) \subseteq \mathrm{supp}(P_\alpha^{k\Lambda_0})$ for all sufficiently large $k$.)

Define the fixed limit stochastic matrix
$$Q_{\mathrm{kill}}^\infty := \Pi_\alpha P_{\mathrm{kill}}.$$
Let $D^{(1)}, \dots, D^{(r)} \subseteq Q$ be all bottom SCCs of $Q_{\mathrm{kill}}^\infty$, with periods $\lambda_1, \dots, \lambda_r \in \{1, \dots, m\}$, and let $\Lambda_d := \mathrm{lcm}(\lambda_1, \dots, \lambda_r)$. Each bottom SCC $D^{(\ell)}$ decomposes into $\lambda_\ell$ cyclic classes $D_0^{(\ell)}, \dots, D_{\lambda_\ell - 1}^{(\ell)}$ under $Q_{\mathrm{kill}}^\infty$, and on each cyclic class $D_a^{(\ell)}$, the matrix $(Q_{\mathrm{kill}}^\infty)^{\lambda_\ell}|_{D_a^{(\ell)}}$ is irreducible and aperiodic with a unique stationary distribution $\pi_{\ell, a}^\infty$ supported on $D_a^{(\ell)}$.

### Step 2: Parameter Choice for $w_{\mathrm{mix}}$ ($T, M, N$)

Set $\delta_{\mathrm{mix}} := \frac{1}{100(\beta + 1)}$ and $M := 300(\beta + 1) \in \mathbb{Z}_{\ge 1}$.
1. Because $(Q_{\mathrm{kill}}^\infty)^{t \Lambda_d}$ converges as $t \to \infty$ to convex combinations of the cyclic stationary distributions $\pi_{\ell, a}^\infty$, choose $T = t_0 \Lambda_d \ge \Lambda_d$ large enough that for every $s \in Q$, there exists a probability distribution $\theta_s$ over $\{(\ell, a) : D_a^{(\ell)} \text{ is reachable from } s \text{ in } T \text{ steps of } Q_{\mathrm{kill}}^\infty\}$ satisfying
   $$\Bigl\|(Q_{\mathrm{kill}}^\infty)^T(s, \cdot) - \sum_{\ell, a} \theta_s(\ell, a) \, \pi_{\ell, a}^\infty\Bigr\|_1 < \frac{\delta_{\mathrm{mix}}}{2}.$$
2. Now choose $k_0 \ge 1$ large enough and set $N := k_0 \Lambda_0$ so that:
   - $\mathrm{supp}(\Pi_\alpha) \subseteq \mathrm{supp}(P_\alpha^N)$ (hence $\mathrm{supp}(Q_{\mathrm{kill}}^\infty) \subseteq \mathrm{supp}(P_\alpha^N P_{\mathrm{kill}})$),
   - $\|(P_\alpha^N P_{\mathrm{kill}})^T(s, \cdot) - (Q_{\mathrm{kill}}^\infty)^T(s, \cdot)\|_1 < \frac{\delta_{\mathrm{mix}}}{2}$ for every $s \in Q$, and
   - $|\mathrm{avg}_\alpha(s, M T N) - \mu_\alpha^\infty(s)| < \frac{1}{100}$ for every $s \in Q$ (since $\frac{C_0}{MTN} \to 0$).

### Step 3: Extracting a High-Reward Cyclic Class $D_a^{(\ell)}$ from $w_{\mathrm{mix}}$

Consider the periodic word $w_{\mathrm{mix}} = \bigl(\alpha^{M T N} \beta_{\mathrm{ok}} (\alpha^N \beta_{\mathrm{kill}})^T\bigr)^\omega$. By Lemma 1a and $M = 300(\beta + 1)$:
$$L_B^{>0}(w_{\mathrm{mix}}) = L_{A_2}^{\max}(w_{\mathrm{mix}}) \ge \frac{2 M T N + 2}{2 M T N + 2 + 2 T(N+1)} > \frac{98}{100}.$$
On the periodic word $w_{\mathrm{mix}}$ of period $L_{\mathrm{cyc}} = 2MTN + 2 + 2T(N+1)$, by the Ergodic Theorem for the unrolled finite Markov chain $M_B(w_{\mathrm{mix}})$, $L_B^{>0}(w_{\mathrm{mix}})$ equals the maximum of the stationary expected per-letter reward $\mu(C^*)$ over all bottom SCCs $C^*$ of $M_B(w_{\mathrm{mix}})$ reachable from $\mathrm{supp}(\rho_I)$ at phase $0$. Thus there exists a reachable bottom SCC $C^*$ with $\mu(C^*) \ge \frac{98}{100}$.

Let $\nu_0$ be the stationary distribution of $C^*$ conditioned on phase $0$ (right before $\alpha^{MTN}$), and let $\nu_{\mathrm{pre}}$ be its stationary distribution right before $(\alpha^N \beta_{\mathrm{kill}})^T$, so $\nu_0 = \nu_{\mathrm{pre}} (P_\alpha^N P_{\mathrm{kill}})^T$. Separating $\alpha^{MTN}$ from the remaining $2 + 2T(N+1)$ letters gives:
$$\frac{2 M T N}{L_{\mathrm{cyc}}} \sum_{s \in Q} \nu_0(s) \, \mathrm{avg}_\alpha(s, M T N) + \frac{2 + 2T(N+1)}{L_{\mathrm{cyc}}} \cdot \beta \ge \mu(C^*) \ge \frac{98}{100}.$$
Since $T, N \ge 1$ implies $2 + 2T(N+1) \le 6TN$, we have $\frac{2 + 2T(N+1)}{L_{\mathrm{cyc}}} \cdot \beta \le \frac{6TN}{2MTN}\beta = \frac{3\beta}{300(\beta+1)} < \frac{1}{100}$; together with $|\mathrm{avg}_\alpha(s, MTN) - \mu_\alpha^\infty(s)| < \frac{1}{100}$, we obtain
$$\sum_{s \in Q} \nu_0(s) \, \mu_\alpha^\infty(s) \ge \frac{96}{100}.$$

By Step 2, for every $s \in \mathrm{supp}(\nu_{\mathrm{pre}})$, $(P_\alpha^N P_{\mathrm{kill}})^T(s, \cdot)$ lies within $\delta_{\mathrm{mix}}$ in $\ell_1$-norm of $\sum_{\ell, a} \theta_s(\ell, a) \pi_{\ell, a}^\infty$ supported on cyclic classes $D_a^{(\ell)}$ reachable from $s$ in $T$ steps of $Q_{\mathrm{kill}}^\infty$ (hence reachable with positive probability from $s$ in $T$ steps of $P_\alpha^N P_{\mathrm{kill}}$, since $\mathrm{supp}(Q_{\mathrm{kill}}^\infty) \subseteq \mathrm{supp}(P_\alpha^N P_{\mathrm{kill}})$). Setting $\hat{\nu}_0 := \sum_{s \in Q} \nu_{\mathrm{pre}}(s) \sum_{\ell, a} \theta_s(\ell, a) \pi_{\ell, a}^\infty$, we have $\|\nu_0 - \hat{\nu}_0\|_1 < \delta_{\mathrm{mix}}$. If every such reachable $(\ell, a)$ had $\sum_{q \in D_a^{(\ell)}} \pi_{\ell, a}^\infty(q) \mu_\alpha^\infty(q) < \frac{9}{10}$, then by Hölder's inequality (using $\|\mu_\alpha^\infty\|_\infty \le \beta$),
$$\sum_{s \in Q} \nu_0(s) \, \mu_\alpha^\infty(s) \le \sum_{s \in Q} \hat{\nu}_0(s) \, \mu_\alpha^\infty(s) + \|\nu_0 - \hat{\nu}_0\|_1 \|\mu_\alpha^\infty\|_\infty < \frac{9}{10} + \delta_{\mathrm{mix}} \cdot \beta < \frac{91}{100} < \frac{96}{100},$$
a contradiction (verified exact over $\mathbb{Q}$ in [`verify.py`](verify.py) `[3]`). Thus there exist $s_0 \in \mathrm{supp}(\nu_{\mathrm{pre}})$, a cyclic class $D_a^{(\ell)}$, and a state $q^* \in D_a^{(\ell)}$ reachable from $s_0$ in $T$ steps of $P_\alpha^N P_{\mathrm{kill}}$ such that
$$\sum_{q \in D_a^{(\ell)}} \pi_{\ell, a}^\infty(q) \, \mu_\alpha^\infty(q) \ge \frac{9}{10}.$$
Since $s_0 \in \mathrm{supp}(\nu_{\mathrm{pre}})$ is reachable from $\mathrm{supp}(\rho_I)$ along a finite prefix of $w_{\mathrm{mix}}$ ending right before $(\alpha^N \beta_{\mathrm{kill}})^T$, appending $(\alpha^N \beta_{\mathrm{kill}})^T$ yields an even-length finite prefix $u^* \in \{\alpha, \beta_{\mathrm{ok}}, \beta_{\mathrm{kill}}\}^*$ such that $B$ reaches $q^* \in D_a^{(\ell)}$ after $u^*$ with positive probability $p_* > 0$.

### Step 4: Borel–Cantelli / Maximal-Coupling Contradiction on $w_{\mathrm{kill}}$

Set $\lambda := \lambda_\ell \le T$. Choose $K_1 \ge 1$ large enough that
$$\sum_{k=1}^\infty m C_1 \Bigl(\rho^{M T (K_1 + k)} + (\lambda - 1)\rho^{K_1 + k}\Bigr) \le \frac{1}{10},$$
and set $N_k := (K_1 + k) \Lambda_0$ for $k \ge 1$. Consider the non-periodic kill word
$$w_{\mathrm{kill}} := u^* \cdot \prod_{k=1}^\infty B_k, \qquad B_k := \alpha^{M T N_k} \cdot \beta_{\mathrm{kill}} \cdot (\alpha^{N_k} \cdot \beta_{\mathrm{kill}})^{\lambda - 1}.$$
By Lemma 1b, $L_{A_2}^{\max}(w_{\mathrm{kill}}) = 0$.

Now consider a run $r$ of $B$ on $w_{\mathrm{kill}}$. Let $X_0 \in Q$ be the state of $B$ right after $u^*$, and for $k \ge 1$, let $X_k \in Q$ be the state right after $B_k$. Condition on the event $\{X_0 = q^*\}$, which has probability $p_* > 0$.
- In block $B_k$, the exact block transition matrix of $B$ is $R_k := (P_\alpha^{M T N_k} P_{\mathrm{kill}}) (P_\alpha^{N_k} P_{\mathrm{kill}})^{\lambda - 1}$, whereas the limit block matrix is $R_\infty := (Q_{\mathrm{kill}}^\infty)^\lambda$.
- For any $r \ge 1$ and any $s \in Q$, $\|(P_\alpha^{r\Lambda_0} P_{\mathrm{kill}})(s, \cdot) - Q_{\mathrm{kill}}^\infty(s, \cdot)\|_1 \le \|P_\alpha^{r\Lambda_0}(s, \cdot) - \Pi_\alpha(s, \cdot)\|_1 \le m C_1 \rho^r$. By the triangle inequality and stochastic contractivity in $\ell_1$, for every $s \in Q$:
  $$d_{\mathrm{TV}}\bigl(R_k(s, \cdot), R_\infty(s, \cdot)\bigr) \le \frac{1}{2}\Bigl(m C_1 \rho^{M T (K_1 + k)} + (\lambda - 1) m C_1 \rho^{K_1 + k}\Bigr) =: \varepsilon_k.$$
- By step-by-step maximal coupling on $(X_k)_{k \ge 0}$ (with $Y_0 = q^*$) against an ideal Markov chain $(Y_k)_{k \ge 0}$ with transition matrix $R_\infty = (Q_{\mathrm{kill}}^\infty)^\lambda$:
  1. Because $D_a^{(\ell)}$ is an irreducible, aperiodic closed recurrent set of $R_\infty$, $(Y_k)_{k \ge 0}$ stays in $D_a^{(\ell)}$ forever and converges to the unique stationary distribution $\pi_{\ell, a}^\infty$.
  2. By a union bound over $k \ge 1$,
     $$\mathbb{P}\bigl(X_k = Y_k \in D_a^{(\ell)} \text{ for all } k \ge 0 \;\big|\; X_0 = q^*\bigr) \ge 1 - \sum_{k=1}^\infty \varepsilon_k \ge \frac{9}{10}.$$
  Thus the event $\mathcal{E}_{\mathrm{good}} := \{X_0 = q^* \text{ and } X_k = Y_k \in D_a^{(\ell)} \text{ for all } k \ge 0\}$ has probability at least $\frac{9}{10} p_* > 0$.

Let $L_k := 2 M T N_k + 2 + 2(\lambda - 1)(N_k + 1)$ be the length of $B_k$, and let $W_k$ be the total transition weight accumulated by $B$ during $B_k$. Conditional on $\mathcal{F}_{k-1}$ (the history up to $X_{k-1}$):
$$\mathbb{E}[W_k \mid \mathcal{F}_{k-1}] \ge 2 M T N_k \, \mathrm{avg}_\alpha(X_{k-1}, M T N_k) - \bigl(2 + 2(\lambda - 1)(N_k + 1)\bigr) \beta.$$
Since $|\mathrm{avg}_\alpha(s, MTN_k) - \mu_\alpha^\infty(s)| \le \frac{C_0}{MTN_k} \to 0$ and $\lambda \le T$ implies $\frac{2 + 2(\lambda - 1)(N_k + 1)}{L_k} \beta \le \frac{2 T (N_k + 1)}{2 M T N_k} \beta < \frac{1}{100}$ for large $k$, there exists $k_1 \ge 1$ such that for all $k \ge k_1$,
$$\mathbb{E}[W_k \mid \mathcal{F}_{k-1}] \ge L_k \bigl(\mu_\alpha^\infty(X_{k-1}) - \tfrac{1}{50}\bigr).$$

Let $D_k := W_k - \mathbb{E}[W_k \mid \mathcal{F}_{k-1}]$. Then $(D_k)_{k \ge 1}$ is a martingale difference sequence with $|D_k| \le 2 L_k \beta$. Because $N_k = (K_1 + k)\Lambda_0$ grows linearly in $k$, $L_k = \Theta(k)$ satisfies $\sum_{k=1}^K L_k = \Theta(K^2)$ and $\sum_{k=1}^K L_k^2 = \Theta(K^3)$, so $\frac{(\sum_{k=1}^K L_k)^2}{\sum_{k=1}^K L_k^2} = \Omega(K)$. By the Azuma–Hoeffding inequality, for every $\eta > 0$,
$$\mathbb{P}\!\left(\left|\sum_{k=1}^K D_k\right| > \eta \sum_{k=1}^K L_k\right) \le 2 \exp\bigl(-\Omega(\eta^2 K)\bigr),$$
which is summable in $K$. By the Borel–Cantelli lemma, $\frac{\sum_{k=1}^K D_k}{\sum_{k=1}^K L_k} \to 0$ almost surely as $K \to \infty$.

Meanwhile, on $\mathcal{E}_{\mathrm{good}}$, $X_{k-1} = Y_{k-1} \in D_a^{(\ell)}$ for all $k \ge 1$. By the Ergodic Theorem for the finite irreducible Markov chain $R_\infty|_{D_a^{(\ell)}}$, the Cesàro averages $\bar{\mu}_K := \frac{1}{K}\sum_{k=1}^K \mu_\alpha^\infty(Y_{k-1})$ converge almost surely on $\mathcal{E}_{\mathrm{good}}$ to $\sum_{q \in D_a^{(\ell)}} \pi_{\ell, a}^\infty(q)\,\mu_\alpha^\infty(q) \ge \frac{9}{10}$. Because $L_k = c_1 k + c_0$ ($c_1 > 0$) has $L_{k+1} - L_k = c_1$ bounded, Abel summation yields
$$\lim_{K \to \infty} \frac{\sum_{k=1}^K L_k \, \mu_\alpha^\infty(Y_{k-1})}{\sum_{k=1}^K L_k} = \lim_{K \to \infty} \bar{\mu}_K \ge \frac{9}{10} \quad \text{almost surely on } \mathcal{E}_{\mathrm{good}}.$$
Finally, for any index $n$ falling inside block $B_{K+1}$, the running prefix average differs from the block-$K$ endpoint average by at most $\frac{|u^*| \beta + L_{K+1} \cdot 2\beta}{\sum_{k=1}^K L_k} = O(1/K) \to 0$. Hence, on a sub-event of $\mathcal{E}_{\mathrm{good}}$ of probability at least $\frac{9}{10} p_* > 0$,
$$\mathrm{LimAvg}(\gamma(r)) \ge \frac{9}{10} - \frac{1}{50} = \frac{88}{100} > \frac{4}{5}.$$
Therefore,
$$L_B^{>0}(w_{\mathrm{kill}}) \ge \frac{88}{100} > 0 = L_{A_2}^{\max}(w_{\mathrm{kill}}),$$
contradicting $L_B^{>0} = L_{A_2}^{\max}$.

Thus $L_{A_2}^{\max} \in \mathrm{NLimAvg} \setminus \mathrm{PosLimAvg}$. Together with Lemma 4 of `arXiv:0909.1647v1` ($\mathrm{PosLimAvg} \not\subseteq \mathrm{NLimAvg}$), $\mathrm{NLimAvg}$ and $\mathrm{PosLimAvg}$ are **incomparable in expressive power**. $\blacksquare$

---

## 3. Exact Mechanical Verification

[`verify.py`](verify.py) (pure Python stdlib using `fractions.Fraction`, zero floats, zero `ast.Div`) runs with `EXIT=0` (`ALL CHECKS PASSED`):
1. Verifies exact Karp maximum-mean-cycle values of $A_2$ across 5 benchmark periodic words.
2. Evaluates exact rational Markov chains ($M_B(u^\omega)$ Tarjan SCCs + Gaussian elimination over `Fraction`) on five adversarial $\mathrm{PosLimAvg}$ candidates: $B_1$ (1-block delay), $B_2$ (random guesser), $B_3$ (leaky integrator), $B_4$ (periodic bottom SCC with negative weight $-5$ on $D_1$), and **$B_5$ (the 9-state transient-leak automaton from `check-3.md`!)**, confirming both that $B_5$ escapes periodic $w_{\mathrm{kill}}$ and that the non-periodic Borel–Cantelli word $w_{\mathrm{kill}}$ with $N_k = K_1 + k$ traps $B_5$ at $L_{B_5}^{>0}(w_{\mathrm{kill}}) = 1 > 0 = L_{A_2}^{\max}(w_{\mathrm{kill}})$ with survival probability $> \frac{9}{10}$.
3. Verifies all exact `Fraction` inequalities of Steps 2–4 for $\beta \in \{1, 2, 5, 20, 100\}$.
