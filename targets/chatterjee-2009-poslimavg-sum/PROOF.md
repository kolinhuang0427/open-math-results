# Disproof: $\mathrm{POSLIMAVG}$ Is Not Closed Under Sum

- **Target:** `chatterjee-2009-poslimavg-sum` (`arXiv:0909.1647v1` §4.3 Open Question; *IST-2012-52-v1+1* §4.3)
- **Answer:** **NO** — $\mathrm{POSLIMAVG}$ is **not** closed under pointwise sum $(L_1 + L_2)(w) = L_1(w) + L_2(w)$.
- **Witness:** Over $\Sigma = \{a, b\}$, let $L_a, L_b \in \mathrm{DLIMAVG} \subseteq \mathrm{POSLIMAVG}$ be the deterministic limit-average languages assigning to $w \in \{a, b\}^\omega$ the long-run $\liminf$ frequencies of $a$ and $b$, respectively:
  $$L_a(w) := \liminf_{n \to \infty} \frac{\#_a(w_{<n})}{n}, \qquad L_b(w) := \liminf_{n \to \infty} \frac{\#_b(w_{<n})}{n}.$$
  Their pointwise sum $L_+(w) := L_a(w) + L_b(w)$ is **not** expressible by any $\mathrm{POSLIMAVG}$ automaton.

---

## 1. Preliminaries & Properties of the Witness $L_+$

Each of $L_a$ and $L_b$ is recognized by a $1$-state deterministic $\mathrm{LimAvg}$-automaton (hence in $\mathrm{DLIMAVG} \subseteq \mathrm{POSLIMAVG}$): for $L_a$, $\gamma(q_0, a, q_0) = 1$ and $\gamma(q_0, b, q_0) = 0$; symmetrically for $L_b$.

For every $w \in \Sigma^\omega$:
1. **Ultimately periodic words:** If $w = u \cdot v^\omega$ with $u \in \Sigma^*$, $v \in \Sigma^+$, then $\frac{\#_a(w_{<n})}{n} \to \frac{\#_a(v)}{|v|}$ and $\frac{\#_b(w_{<n})}{n} \to \frac{\#_b(v)}{|v|}$, so
   $$L_+(u \cdot v^\omega) = \frac{\#_a(v) + \#_b(v)}{|v|} = 1.$$
   In particular, $L_+(u \cdot a^\omega) = 1$, $L_+(u \cdot b^\omega) = 1$, and $L_+((a^j b^j)^\omega) = 1$ for all $j \ge 1$.
2. **Oscillating words:** If $w = w_0 \cdot a^{n_1} b^{n_2} a^{n_3} b^{n_4} \cdots$ has prefix length $M_0 = |w_0| \ge 1$ and block endpoints $M_r = M_{r-1} + n_r$ satisfying $n_r \ge M_{r-1}^2$ for all $r \ge 1$, then at $M_{2k-1}$ the fraction of $b$'s is $\le \frac{M_{2k-2}}{M_{2k-1}} \le \frac{1}{M_{2k-2}} \to 0$, and at $M_{2k}$ the fraction of $a$'s is $\le \frac{M_{2k-1}}{M_{2k}} \le \frac{1}{M_{2k-1}} \to 0$. Hence $L_a(w) = L_b(w) = 0$ and $L_+(w) = 0$.

---

## 2. Structural Analysis of Any Putative $\mathrm{POSLIMAVG}$ Automaton for $L_+$

Assume toward contradiction that there exists a probabilistic weighted automaton
$$A = \langle Q, \rho_I, \Sigma, \delta, \gamma \rangle$$
with finite state set $Q$, $\Sigma = \{a, b\}$, and weight function $\gamma : Q \times \Sigma \times Q \to \mathbb{Q}$ such that $L_A^{>0}(w) = L_+(w)$ for all $w \in \Sigma^\omega$.

Let $Q_{\mathrm{reach}} \subseteq Q$ be the set of states reachable with positive probability from $\operatorname{supp}(\rho_I)$ over finite words in $\Sigma^*$. Since $Q_{\mathrm{reach}}$ is closed under $\delta(\cdot, a)$ and $\delta(\cdot, b)$, we restrict $A$ to $Q := Q_{\mathrm{reach}}$ without changing $\mathbb{P}^A$ or $L_A^{>0}$. Let $m := |Q| \ge 1$ and $\beta := 1 + \max_{q, \sigma, q'} |\gamma(q, \sigma, q')|$.

Let $P_a, P_b \in \mathbb{R}^{Q \times Q}$ denote the Markov transition matrices $(P_\sigma)_{x,y} := \delta(x, \sigma)(y)$ for $\sigma \in \{a, b\}$, defining finite Markov chains $M_a$ and $M_b$ on $Q$. Let $\mathcal{B}_a$ and $\mathcal{B}_b$ denote the collections of bottom strongly connected components (BSCCs, i.e., closed recurrent sets) of $M_a$ and $M_b$, respectively. For any $C \in \mathcal{B}_\sigma$, let $\pi_C$ be its unique stationary distribution and define its stationary expected step weight
$$\mu_\sigma(C) := \sum_{x \in C} \pi_C(x) \bar{\gamma}_\sigma(x), \qquad \bar{\gamma}_\sigma(x) := \sum_{y \in C} (P_\sigma)_{x,y} \gamma(x, \sigma, y).$$

### Lemma 1 (Upper bound on all reachable $a$- and $b$-BSCCs)
*For every $C \in \mathcal{B}_a$, $\mu_a(C) \le 1$; and for every $C \in \mathcal{B}_b$, $\mu_b(C) \le 1$.*

**Proof.** Let $C \in \mathcal{B}_a$ and pick $q \in C$. Since $Q = Q_{\mathrm{reach}}$, there is a finite word $w_q \in \Sigma^*$ and a finite run $r_0$ over $w_q$ ending at $q$ with $\mathbb{P}^A(r_0) > 0$. On $w = w_q \cdot a^\omega$, conditioned on the prefix $r_0$, the suffix trajectory evolves inside the finite irreducible Markov chain $M_a|_C$. By the Strong Law of Large Numbers (Ergodic Theorem) for finite irreducible Markov chains, almost every trajectory in $C$ satisfies
$$\lim_{N \to \infty} \frac{1}{N} \sum_{t=|w_q|}^{|w_q|+N-1} \gamma(X_t, a, X_{t+1}) = \mu_a(C).$$
Since $\mathrm{LimAvg}$ is invariant under modifying finitely many initial terms, $\mathrm{LimAvg}(\gamma(r)) = \mu_a(C)$ holds with probability at least $\mathbb{P}^A(r_0) > 0$ on $w_q \cdot a^\omega$. Thus $\mu_a(C) \le L_A^{>0}(w_q \cdot a^\omega) = L_+(w_q \cdot a^\omega) = 1$. The proof for $\mathcal{B}_b$ is identical using $w_q \cdot b^\omega$. $\square$

### Lemma 2 (Uniform Poisson potential & expectation bound)
*Let $C \in \mathcal{B}_\sigma$ ($\sigma \in \{a, b\}$). There exists a potential function $g_C : C \to \mathbb{R}$ solving the Poisson equation $g_C - P_\sigma|_C g_C = \bar{\gamma}_\sigma|_C - \mu_\sigma(C) \mathbf{1}$. Setting $M_g := \max_{C \in \mathcal{B}_a \cup \mathcal{B}_b} \|g_C\|_\infty$, for every $q \in C$ and every $N \ge 1$,*
$$\mathbb{E}_q\!\left[\sum_{t=0}^{N-1} \bigl(\gamma(X_t, \sigma, X_{t+1}) - \mu_\sigma(C)\bigr)\right] = g_C(q) - \mathbb{E}_q[g_C(X_N)] \in [-2 M_g, 2 M_g].$$
*Consequently, there is a constant $C_0 = C_0(A) \ge 0$ such that for every $u \in Q$ and every $j \ge 1$,*
$$\mathbb{E}_u\!\left[\sum_{t=0}^{j-1} \gamma_t\right] \le j + C_0$$
*under both $M_a$ and $M_b$.*

**Proof.** On any finite irreducible Markov chain $P_C$ with stationary distribution $\pi_C$, the matrix $I - P_C + \mathbf{1}\pi_C^T$ is invertible (its nullspace in $\mathbb{R}^C$ is trivial because $(I - P_C)v = -\mathbf{1}(\pi_C^T v)$ implies $\pi_C^T(I - P_C)v = 0 = -\pi_C^T v$, so $P_C v = v$, hence $v$ is constant and $\pi_C^T v = 0 \implies v = 0$). Taking $g_C := (I - P_C + \mathbf{1}\pi_C^T)^{-1}(\bar{\gamma}_\sigma|_C - \mu_\sigma(C)\mathbf{1})$ gives $(I - P_C)g_C = \bar{\gamma}_\sigma|_C - \mu_\sigma(C)\mathbf{1}$, because $\pi_C^T(\bar{\gamma}_\sigma|_C - \mu_\sigma(C)\mathbf{1}) = 0$. Summing $\mathbb{E}_q[\gamma(X_t, \sigma, X_{t+1}) - \mu_\sigma(C)] = \mathbb{E}_q[g_C(X_t) - g_C(X_{t+1})]$ over $t = 0, \dots, N-1$ telescopes to $g_C(q) - \mathbb{E}_q[g_C(X_N)]$.

For the global bound in $M_\sigma$, let $R_\sigma := \bigcup_{C \in \mathcal{B}_\sigma} C$ and $\tau_\sigma := \inf\{t \ge 0 : X_t \in R_\sigma\}$. Because every state in $Q$ reaches $R_\sigma$ in at most $m$ steps with positive probability, $\sup_{u \in Q} \mathbb{E}_u[\tau_\sigma] \le T_{\max}$ for a finite constant $T_{\max} = T_{\max}(A)$. Using $\gamma_t \le \beta \le 1 + (\beta - 1)$ for $t < \min(\tau_\sigma, j)$, and Lemma 1 ($\mu_\sigma(C) \le 1$) plus the telescoping bound $+2M_g$ after $\tau_\sigma$ whenever $\tau_\sigma < j$, we obtain $\mathbb{E}_u[\sum_{t=0}^{j-1} \gamma_t] \le j + T_{\max} \beta + 2 M_g =: j + C_0$. $\square$

---

## 3. Periodicity, Pure States, and Non-Emptiness of $G^*$

Let $d \ge 1$ be the least common multiple of the periods of all nontrivial strongly connected components of $M_a$ and $M_b$. In any finite Markov chain $M_\sigma$ on $m$ states, the $d$-step periodic limits
$$P_a^\infty := \lim_{K \to \infty} P_a^{Kd}, \qquad P_b^\infty := \lim_{K \to \infty} P_b^{Kd}$$
exist, and there exist constants $C_1 > 0$, $\lambda \in (0, 1)$, and $c_{\min} > 0$ depending only on $A$ such that for all $K \ge 1$ and all $x, y \in Q$:
1. $|(P_\sigma^{Kd})_{x,y} - (P_\sigma^\infty)_{x,y}| \le C_1 \lambda^K$;
2. If $(P_\sigma^\infty)_{x,y} > 0$, then $(P_\sigma^\infty)_{x,y} \ge c_{\min}$ (and $(P_\sigma^\infty)_{x,y} > 0 \implies y \in R_\sigma$).

Let $\delta_0 := \min\bigl(\{1\} \cup \{1 - \mu_\sigma(C) : \sigma \in \{a,b\},\; C \in \mathcal{B}_\sigma,\; \mu_\sigma(C) < 1\}\bigr) > 0$, and let
$$S_\sigma^{(1)} := \bigcup \{C \in \mathcal{B}_\sigma : \mu_\sigma(C) = 1\} \qquad (\sigma \in \{a, b\}).$$

Define a state $u \in Q$ to be:
- **$a$-pure** if $\operatorname{supp}(P_a^\infty(u, \cdot)) \subseteq S_a^{(1)}$;
- **$b$-pure** if $\operatorname{supp}(P_b^\infty(u, \cdot)) \subseteq S_b^{(1)}$;
- **pure** (written $u \in G$) if $u$ is $a$-pure and every $v \in \operatorname{supp}(P_a^\infty(u, \cdot))$ is $b$-pure.

Let $Q_\infty := P_a^\infty P_b^\infty$, and define $G^* \subseteq G$ to be the largest subset of $G$ closed under $Q_\infty$:
$$G^* := \bigl\{u \in G \;\big|\; \forall t \ge 1,\; \operatorname{supp}(Q_\infty^t(u, \cdot)) \subseteq G\bigr\}.$$
(Equivalently, $G^*$ is obtained from $G$ by iteratively removing states $u$ for which $\operatorname{supp}(Q_\infty(u, \cdot)) \not\subseteq G_{\mathrm{cur}}$; hence any state $u \in Q \setminus G^*$ reaches $Q \setminus G$ in at most $m$ steps of $Q_\infty$ with probability at least $c_{\min}^{2m}$.)

### Lemma 3 (Periodic witness forces $G^* \neq \emptyset$)
*Assume $L_A^{>0} = L_+$. Then $G^* \neq \emptyset$.*

**Proof.** Fix $K \ge 1$ sufficiently large (to be specified below) and set $j := K d$. Consider the periodic word $w_j = (a^j b^j)^\omega$. The execution of $A$ on $w_j$ is a finite Markov chain $M_{w_j}$ on $Q \times \{0, 1, \dots, 2j-1\}$ advancing phase $i \mapsto (i+1) \bmod 2j$ deterministically at each step, with initial distribution $\rho_I \times \mathbf{1}_{i=0}$. Since $M_{w_j}$ is finite, almost every run enters one of finitely many reachable BSCCs of $M_{w_j}$, and by the Ergodic Theorem on each BSCC $C$, $\mathrm{LimAvg}(\gamma(r)) = \mu(C)$ almost surely conditioned on entering $C$. Therefore $L_A^{>0}(w_j)$ equals the maximum of $\mu(C)$ over all reachable BSCCs $C$ of $M_{w_j}$. Since $L_+(w_j) = 1$, there exists a reachable BSCC $C^{(j)}$ of $M_{w_j}$ with $\mu(C^{(j)}) = 1$.

Let $\pi^{(j)}$ be the stationary distribution of $C^{(j)}$. Since phase advances cyclically modulo $2j$, $\pi_0^{(j)}(u) := 2j \cdot \pi^{(j)}(u, 0)$ defines a probability distribution supported on $U_j := \{u \in Q : (u, 0) \in C^{(j)}\}$ invariant under $Q_j := P_a^j P_b^j$ ($\pi_0^{(j)} Q_j = \pi_0^{(j)}$), and
$$2j = 2j \cdot \mu(C^{(j)}) = \sum_{u \in U_j} \pi_0^{(j)}(u) \, \mathbb{E}_u\!\left[\sum_{t=0}^{2j-1} \gamma_t\right].$$

Now compare $\mathbb{E}_u[\sum_{t=0}^{2j-1} \gamma_t]$ for $u \in G$ vs $u \notin G$:
- By Lemma 2, every $u \in Q$ satisfies $\mathbb{E}_u[\sum_{t=0}^{2j-1} \gamma_t] \le 2j + 2 C_0$.
- Suppose $u \notin G$. Choose $K$ large enough that $C_1 \lambda^{\lfloor K/2 \rfloor} \le \frac{c_{\min}}{4}$ and $C_1 \lambda^K \le \frac{c_{\min}^2}{4m}$.
  - If $u$ is not $a$-pure, then under $P_a^{\lfloor K/2 \rfloor d}(u, \cdot)$ (for $K \ge 2$), with probability at least $c_{\min} - C_1 \lambda^{\lfloor K/2 \rfloor} \ge \frac{c_{\min}}{2}$ the chain is already inside some $a$-BSCC $C_a$ with $\mu_a(C_a) \le 1 - \delta_0$ at step $\lfloor K/2 \rfloor d$. By Lemma 2 on the remaining $\lceil K/2 \rceil d$ steps in $C_a$ and on the first $\lfloor K/2 \rfloor d$ steps, $\mathbb{E}_u[\sum_{t=0}^{j-1} \gamma_t] \le j - \frac{c_{\min} \delta_0}{4} j + 2 C_0$, and adding the $b^j$ phase (bounded by $j + C_0$ via Lemma 2) gives $\mathbb{E}_u[\sum_{t=0}^{2j-1} \gamma_t] \le 2j - \frac{c_{\min} \delta_0}{4} j + 3 C_0$.
  - If $u$ is $a$-pure but some $v \in \operatorname{supp}(P_a^\infty(u, \cdot))$ is not $b$-pure, then $(P_a^j)_{u,v} \ge c_{\min} - C_1 \lambda^K \ge \frac{c_{\min}}{2}$, and from $v$ the $b^j$-phase loses at least $\frac{c_{\min}\delta_0}{4} j - 2 C_0$ in expectation while all other states lose at most $-C_0$. Thus $\mathbb{E}_u[\sum_{t=0}^{2j-1} \gamma_t] \le 2j - \frac{c_{\min}^2 \delta_0}{8} j + 3 C_0$.

Let $c_1 := \frac{c_{\min}^2 \delta_0}{8} > 0$. Combining the two bounds in the stationary average equation $2j = \sum_{u \in U_j} \pi_0^{(j)}(u) \mathbb{E}_u[\sum_{t=0}^{2j-1}\gamma_t]$ yields
$$2j \le (2j + 2 C_0) - c_1 j \cdot \pi_0^{(j)}(U_j \setminus G) + C_0 \implies \pi_0^{(j)}(U_j \setminus G) \le \frac{3 C_0}{c_1 j}.$$
Next, let $\|M\|_\infty := \max_x \sum_y |M_{x,y}|$ denote the induced operator $\infty$-norm. Since entries of $Q_j - Q_\infty$ have magnitude at most $2 m C_1 \lambda^K$, we have $\|Q_j - Q_\infty\|_\infty \le 2 m^2 C_1 \lambda^K$; choose $K$ large enough that $\|Q_j - Q_\infty\|_\infty \le \frac{1}{2m} c_{\min}^{2m}$, which implies $\|Q_j^r - Q_\infty^r\|_\infty \le r \|Q_j - Q_\infty\|_\infty \le \frac{1}{2} c_{\min}^{2m}$ for all $1 \le r \le m$. Then every $u \in U_j \setminus G^*$ satisfies $(Q_j^r)(u, Q \setminus G) \ge \frac{1}{2} c_{\min}^{2m}$ for some $0 \le r \le m$: indeed, for $u \in U_j \setminus G$ take $r = 0$ (so $(Q_j^0)(u, Q \setminus G) = 1 \ge \frac{1}{2} c_{\min}^{2m}$), and for $u \in G \setminus G^*$ there exists $1 \le r \le m$ with $(Q_\infty^r)(u, Q \setminus G) \ge c_{\min}^{2m}$, giving $(Q_j^r)(u, Q \setminus G) \ge \frac{1}{2} c_{\min}^{2m}$. Hence $\sum_{r=0}^m (Q_j^r)(u, Q \setminus G) \ge \frac{1}{2} c_{\min}^{2m}$ for all $u \in U_j \setminus G^*$. Averaging over $\pi_0^{(j)}$ and using $\pi_0^{(j)} Q_j^r = \pi_0^{(j)}$ gives
$$(m + 1) \cdot \pi_0^{(j)}(U_j \setminus G) = \sum_{r=0}^m (\pi_0^{(j)} Q_j^r)(U_j \setminus G) \ge \frac{1}{2} c_{\min}^{2m} \cdot \pi_0^{(j)}(U_j \setminus G^*).$$
Therefore,
$$\pi_0^{(j)}(U_j \setminus G^*) \le \frac{6 (m + 1) C_0}{c_1 c_{\min}^{2m} j}.$$
Choosing $j = K d > \frac{6 (m + 1) C_0}{c_1 c_{\min}^{2m}}$ makes $\pi_0^{(j)}(U_j \setminus G^*) < 1$, forcing $U_j \cap G^* \neq \emptyset$, so $G^* \neq \emptyset$. $\square$

---

## 4. Constructing the Contradictory Non-Periodic Word $w^*$

Pick $u_0 \in G^*$. Since $G^* \subseteq Q = Q_{\mathrm{reach}}$, there exists a finite word $w_{\mathrm{init}} \in \Sigma^*$ reaching $u_0$ with probability $p_{\mathrm{init}} > 0$.

### Lemma 4 (Exact period-$d$ support preservation once inside a BSCC)
*For any $\sigma \in \{a, b\}$, any $u \in Q$, any $z \in C \in \mathcal{B}_\sigma$, any multiple $n = K d$ of $d$, and any $0 \le s \le n$: if $u$ reaches $z$ in $s$ steps under $M_\sigma$ and $z$ reaches $v \in C$ in $n - s$ steps under $M_\sigma$, then $v \in \operatorname{supp}(P_\sigma^\infty(u, \cdot))$.*

**Proof.** Since $C$ is a finite irreducible BSCC of period $p \mid d$, for all $K' \ge K$ the step count $K' d - s = (n - s) + (K' - K) d$ lies in the same residue class modulo $p$ as $n - s$. Because $(P_\sigma|_C^{n-s})_{z,v} > 0$, the cyclic limit theorem for finite irreducible Markov chains gives
$$\lim_{K' \to \infty} (P_\sigma|_C^{K' d - s})_{z, v} = p \cdot \pi_C(v) > 0.$$
Since $(P_\sigma^{K' d})_{u, v} \ge (P_\sigma^s)_{u, z} (P_\sigma|_C^{K' d - s})_{z, v}$ for all $K' \ge K$, letting $K' \to \infty$ yields $(P_\sigma^\infty)_{u, v} \ge (P_\sigma^s)_{u, z} \cdot p \cdot \pi_C(v) > 0$, so $v \in \operatorname{supp}(P_\sigma^\infty(u, \cdot))$. $\square$

### Martingale Concentration Inside 1-Average BSCCs
For each $C \in \mathcal{B}_\sigma$ with $\mu_\sigma(C) = 1$, let $g_C$ be the Poisson potential of Lemma 2 and set $B_1 := 2 \beta + 2 M_g$. Along any trajectory $X_0, X_1, \dots$ inside $C$, define the Doob martingale differences
$$D_t := \bigl(\gamma(X_t, \sigma, X_{t+1}) - \bar{\gamma}_\sigma(X_t)\bigr) + \bigl(g_C(X_{t+1}) - (P_\sigma|_C g_C)(X_t)\bigr).$$
Then $\mathbb{E}[D_t \mid X_0, \dots, X_t] = 0$, $|D_t| \le B_1$, and by Lemma 2, for every $\ell \ge 1$:
$$\sum_{t=0}^{\ell-1} \bigl(\gamma(X_t, \sigma, X_{t+1}) - 1\bigr) = g_C(X_0) - g_C(X_\ell) + \sum_{t=0}^{\ell-1} D_t \ge -2 M_g + \sum_{t=0}^{\ell-1} D_t.$$
By the Azuma–Hoeffding inequality, for any $\ell \ge 1$ and $r \ge 1$,
$$\mathbb{P}\!\left(\sum_{t=0}^{\ell-1} D_t \le -\frac{\ell}{r}\right) \le \exp\!\left(-\frac{\ell}{2 r^2 B_1^2}\right).$$

### Defining $w^*$ and Proving $L_A^{>0}(w^*) \ge 1 > 0 = L_+(w^*)$

Because every $a$-pure state hits $S_a^{(1)}$ a.s. in $M_a$ and every $b$-pure state hits $S_b^{(1)}$ a.s. in $M_b$, there exist finite-Markov-chain hitting-tail constants $C_h \ge 1$, $\eta_h \in (0, 1)$ depending only on $A$ such that $\mathbb{P}_x(\tau_\sigma > t) \le C_h \eta_h^t$ for all $\sigma$-pure $x$. Set $T_r := \lceil \frac{(r+3)\ln 2 + \ln C_h}{\ln(1/\eta_h)} \rceil \ge 1$ so $C_h \eta_h^{T_r} \le 2^{-r-3}$.

Choose $k_0 \ge 2$ large enough that for every integer $r \ge k_0$ and every integer $M \ge 2^r$:
$$T_r + \lceil 4 r^2 B_1^2 (\ln(M^2 + d) + (r+3)\ln 2) \rceil \le \frac{M}{r(\beta + 1)}$$
(valid since $T_r = O(r)$ and the second term is $O(r^2 \ln M)$, whereas $\frac{M}{r(\beta+1)} \ge \frac{2^r}{r(\beta+1)}$).

Set $K_{\mathrm{stab}} := m$. For any $u \in G^*$, pick any $z_1 \in C_a \in \mathcal{B}_a$ reachable from $u$ in $s_1 \le m \le K_{\mathrm{stab}} d$ steps under $M_a$, and pick any $v \in C_a$ reachable from $z_1$ in $K_{\mathrm{stab}} d - s_1$ steps under $M_a$. Then $(P_a^{K_{\mathrm{stab}} d})_{u, v} > 0$, and applying Lemma 4 in the forward direction gives $v \in \operatorname{supp}(P_a^\infty(u, \cdot))$. Repeating from $v$ under $M_b$ (picking $z_2 \in C_b \in \mathcal{B}_b$ reachable in $s_2 \le m \le K_{\mathrm{stab}} d$ steps and $u' \in C_b$ reachable from $z_2$ in $K_{\mathrm{stab}} d - s_2$ steps) gives $(P_b^{K_{\mathrm{stab}} d})_{v, u'} > 0$ and $u' \in \operatorname{supp}(P_b^\infty(v, \cdot))$; hence $(Q_{K_{\mathrm{stab}} d})_{u, u'} > 0$ and $u' \in \operatorname{supp}(Q_\infty(u, \cdot)) \subseteq G^*$. Starting from $w_{\mathrm{init}}$ (which reaches $u_0 \in G^*$ with probability $p_{\mathrm{init}} > 0$), append $(a^{K_{\mathrm{stab}} d} b^{K_{\mathrm{stab}} d})^R$ for sufficiently large $R$ along such transitions inside $G^*$ to obtain a finite prefix $w_0'$ of length $M_0 \ge 2^{k_0 + 1}$ that reaches some $u_0' \in G^*$ with probability $p_0' > 0$.

For each $k = 1, 2, 3, \dots$ inductively, let $M_{2k-2}$ be the current prefix length (note $M_0 \ge 2^{k_0 + 1}$ and inductively $M_{2k-2} \ge 2^{k + k_0}$, $M_{2k-1} \ge 2^{k + k_0 + 1}$):
1. Choose $n_{2k-1}$ to be the smallest multiple of $d$ with $n_{2k-1} \ge M_{2k-2}^2$ (so $M_{2k-2}^2 \le n_{2k-1} \le M_{2k-2}^2 + d$, and $n_{2k-1} > M_{2k-2} > T_{k+k_0}$), and set $M_{2k-1} := M_{2k-2} + n_{2k-1}$.
2. Choose $n_{2k}$ to be the smallest multiple of $d$ with $n_{2k} \ge M_{2k-1}^2$ (so $M_{2k-1}^2 \le n_{2k} \le M_{2k-1}^2 + d$, and $n_{2k} > M_{2k-1} > T_{k+k_0}$), and set $M_{2k} := M_{2k-1} + n_{2k}$.

Define
$$w^* := w_0' \cdot a^{n_1} b^{n_2} a^{n_3} b^{n_4} \cdots.$$
By Section 1(2) (since $M_0 \ge 2^{k_0+1} \ge 1$ and $n_r \ge M_{r-1}^2$ for all $r \ge 1$), $L_+(w^*) = 0$.

Now consider the infinite run of $A$ on $w^*$ conditioned on reaching $u_0' \in G^*$ at step $M_0$ (probability $p_0' > 0$). For each $k \ge 1$, set $r_k := k + k_0$, $L_k^{(a)} := \lceil 4 r_k^2 B_1^2 (\ln(n_{2k-1}) + (r_k+3)\ln 2) \rceil$, and $L_k^{(b)} := \lceil 4 r_k^2 B_1^2 (\ln(n_{2k}) + (r_k+3)\ln 2) \rceil$. Define the "good" event $\mathcal{E}_k$ on block $k$ (given $X_{M_{2k-2}} \in G^*$) as the intersection of:
1. During the $a^{n_{2k-1}}$ phase (`[M_{2k-2}, M_{2k-1}]`), $\tau_a \le T_{r_k}$ (so the run enters $S_a^{(1)}$ at some $M_{2k-2} + s$ with $0 \le s \le T_{r_k} \le n_{2k-1}$; failure probability $\le 2^{-r_k-3}$). By Lemma 4, this forces $X_{M_{2k-1}} \in \operatorname{supp}(P_a^\infty(X_{M_{2k-2}}, \cdot))$, which is $b$-pure because $X_{M_{2k-2}} \in G^* \subseteq G$.
2. During the same $a^{n_{2k-1}}$ phase, for every $\ell \in [L_k^{(a)}, n_{2k-1} - s]$, the post-entry sum $\sum_{t=M_{2k-2}+s}^{M_{2k-2}+s+\ell-1} (\gamma_t - 1)$ is at least $-2 M_g - \frac{\ell}{r_k}$. By Azuma–Hoeffding and a union bound over all $\ell \le n_{2k-1}$, failure probability is at most $n_{2k-1} \exp(-\frac{L_k^{(a)}}{2 r_k^2 B_1^2}) \le 2^{-r_k-3}$.
3. Symmetrically during the $b^{n_{2k}}$ phase (`[M_{2k-1}, M_{2k}]`): $\tau_b \le T_{r_k}$ (so $0 \le s' \le T_{r_k} \le n_{2k}$, forcing $X_{M_{2k}} \in \operatorname{supp}(P_b^\infty(X_{M_{2k-1}}, \cdot)) \subseteq G^*$ since $G^*$ is closed under $Q_\infty$; failure probability $\le 2^{-r_k-3}$), and every post-entry prefix of length $\ell \in [L_k^{(b)}, n_{2k} - s']$ has sum $\ge \ell(1 - \frac{1}{r_k}) - 2 M_g$ (failure probability $\le 2^{-r_k-3}$).

By the union bound over all $k \ge 1$,
$$\mathbb{P}^A\!\left(\text{prefix } w_0' \text{ reaches } u_0' \text{ and } \bigcap_{k=1}^\infty \mathcal{E}_k\right) \ge p_0' \cdot \left(1 - \sum_{k=1}^\infty 4 \cdot 2^{-(k+k_0)-3}\right) \ge p_0' \cdot \left(1 - \frac{1}{2^{k_0 + 1}}\right) \ge \frac{p_0'}{2} > 0.$$

On every run in this positive-probability event, consider any index $N \in [M_{q-1}, M_q]$ in phase $q \ge 2$ (`k = ceil(q/2)`, `r = k + k_0`, `L_q = L_k^{(a)}` or `L_k^{(b)}`), and let $s_q \le T_r$ be the phase-$q$ hitting delay:
- For any completed phase $j < q$ (`k_j = ceil(j/2)`, `r_j = k_j + k_0`), since $s_j + L_j \le \frac{M_{j-1}}{r_j(\beta+1)} < M_{j-1} < n_j$ by the $k_0$ condition (`M_{j-1} >= 2^{r_j}`), we have $n_j - s_j \ge L_j$, so the $n_j$ steps yield sum at least $n_j - \frac{n_j}{r_j} - T_{r_j}(\beta + 1) - 2 M_g$.
- All steps in $[0, M_{q-2})$ (total count $M_{q-2} \le \sqrt{n_{q-1}} \le \sqrt{M_{q-1}}$) contribute deficit at most $M_{q-2}(\beta + 1)$, and phase $q - 1$ (`r' = ceil((q-1)/2) + k_0`) adds deficit at most $\frac{n_{q-1}}{r'} + T_{r'}(\beta+1) + 2 M_g$.
- In phase $q$: if $N - M_{q-1} \le s_q + L_q$, the trailing $N - M_{q-1} \le \frac{M_{q-1}}{r(\beta+1)}$ steps add deficit $\le \frac{M_{q-1}}{r}$; if $N - M_{q-1} > s_q + L_q$, they add deficit $\le \frac{N - M_{q-1}}{r} + T_r(\beta+1) + 2 M_g$.

Dividing by $N \ge M_{q-1} \ge n_{q-1}$, the total deficit $N - \sum_{t=0}^{N-1} \gamma_t$ satisfies
$$\frac{N - \sum_{t=0}^{N-1} \gamma_t}{N} \le \frac{M_{q-2}(\beta + 1) + T_{r'}(\beta+1) + T_r(\beta+1) + 4 M_g}{M_{q-1}} + \frac{2}{\min(r', r)} \xrightarrow{q \to \infty} 0.$$
Hence $\mathrm{LimAvg}(\gamma(r)) \ge 1$ on an event of probability $\ge \frac{p_0'}{2} > 0$, so
$$L_A^{>0}(w^*) \ge 1 > 0 = L_+(w^*),$$
a contradiction. Therefore no $\mathrm{POSLIMAVG}$ automaton computes $L_+ = L_a + L_b$, and $\mathrm{POSLIMAVG}$ is **not** closed under sum. $\blacksquare$
