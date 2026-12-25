# Proof: The Simulation and Bisimulation Metric Kernels for Concurrent Games Are `coNP`-Hard

## Target Problem

From Krishnendu Chatterjee, Luca de Alfaro, Rupak Majumdar, and Vishwanath Raman, *Algorithms for Game Metrics*, *Logical Methods in Computer Science* **6**(3:13):1–27, 2010 (`arXiv:0809.4326`, `doi:10.2168/lmcs-6(3:13)2010`, Section "Open Problems", `discussion.tex:72–76`):

> "While we have shown polynomial time algorithms for the kernel of the simulation and bisimulation metrics for MDPs and turn-based games, the existence of a polynomial time algorithm for the kernel of both the simulation and bisimulation metrics for concurrent games is an open problem."

## Main Theorem

**Theorem.** Deciding whether $s' \preceq_1 t$ (i.e., $[s' \preceq_1 t] = 0$) and deciding whether $s' \simeq_g t$ (i.e., $[s' \simeq_g t] = 0$) in a finite two-player concurrent game structure $G$ are both **`coNP`-hard** (via a polynomial-time many-one reduction from `3-UNSAT`). The same holds for the $\alpha$-discounted kernels $\preceq_1^\alpha$, $\simeq_g^\alpha$ and the discounted total-reward kernels for every $\alpha \in (0, 1)$, and even when all observation variables are Boolean ($\{0,1\}$-valued, or $\{\theta_1, \theta_2\}$-valued for any fixed non-singleton interval $[\theta_1, \theta_2] \subset \mathbb{R}$), with transition probabilities given explicitly in unary or binary.

Consequently, there is **no polynomial-time algorithm** for computing the kernel of either the simulation metric or the bisimulation metric for concurrent games unless $\mathrm{P} = \mathrm{NP}$ (equivalently $\mathrm{P} = \mathrm{coNP}$).

> **Remark on scope.** We prove `coNP`-hardness (not `coNP`-completeness). Even for our depth-$2$ gadget, refuting $s' \preceq_1 t$ asks for $(k, w)$ satisfying a system of bilinear inequalities over polytopes, which lies in $\exists\mathbb{R}$.

---

## Definitions (Matching `definitions.tex`, `metrics.tex`, `average.tex`)

Let $[\theta_1, \theta_2] \subset \mathbb{R}$ be the fixed non-singleton valuation interval ($\theta_1 < \theta_2$; typically $[0, 1]$). Given a concurrent game structure $G = \langle S, [\cdot], \mathrm{Moves}, \Gamma_1, \Gamma_2, \delta \rangle$:

- $\mathcal{F} = [\theta_1, \theta_2]^S$, $p(s, t) = \max_{v \in \mathcal{V}} |[v](s) - [v](t)|$, and for a directed pseudo-metric $d$, $C(d) = \{k \in \mathcal{F} : k(u) - k(v) \le d(u, v) \text{ for all } u, v \in S\}$.
- $\mathrm{Pre}_1(k)(s) = \sup_{y_1 \in \Delta(\Gamma_1(s))} \inf_{y_2 \in \Delta(\Gamma_2(s))} \sum_{u \in S} \delta(s, y_1, y_2)(u)\,k(u)$. Because $\Gamma_2(s)$ is finite and $\delta(s, y_1, y_2)(u)$ is linear in $y_2$, the inner infimum is attained at a pure move $c \in \Gamma_2(s)$:
  $$V_s(k) := \mathrm{Pre}_1(k)(s) = \max_{y_1 \in \Delta(\Gamma_1(s))} \min_{c \in \Gamma_2(s)} \mathbb{E}_s^{y_1, c}(k).$$
- $H_{\preceq_1}(d)(s, t) = \max\bigl(p(s, t),\, \sup_{k \in C(d)} (V_s(k) - V_t(k))\bigr)$, with least fixpoint $[\preceq_1]$; $H_{\simeq_1}(d)(s, t) = \max(H_{\preceq_1}(d)(s, t), H_{\preceq_1}(d)(t, s))$, with least fixpoint $[\simeq_g]$.
- $s \preceq_1 t \iff [s \preceq_1 t] = 0$, and $s \simeq_g t \iff [s \simeq_g t] = 0$.

---

## Reduction from `3-UNSAT`

Let $\varphi$ be a `3-CNF` formula over $n \ge 1$ variables $x_1, \ldots, x_n$ with $m \ge 1$ clauses $C_1, \ldots, C_m$, where each clause $C_r = (\ell_{r,1} \vee \ell_{r,2} \vee \ell_{r,3})$ is a disjunction of $3$ literals (repeated literals within a clause are allowed).

### 1. States, Observations, and Absorbing Outcomes

Let $U = \{u_0, u_1, \ldots, u_n, u_{\mathrm{sink}}\}$ ($|U| = n + 2$) and set
$$S = U \cup \{s', t\} \qquad (|S| = n + 4).$$
Introduce $n + 3$ observation variables $\mathcal{V} = \{v_u : u \in U\} \cup \{v_{\mathrm{top}}\}$, taking values in $\{\theta_1, \theta_2\}$:
- $[v_u](w) = \theta_2$ if $w = u$, and $\theta_1$ otherwise (for each $u \in U$);
- $[v_{\mathrm{top}}](w) = \theta_2$ if $w \in \{s', t\}$, and $\theta_1$ otherwise.

Thus $p(s', t) = p(t, s') = 0$, $p(w, w) = 0$ for all $w \in S$, and $p(w, w') = \theta_2 - \theta_1$ for every other pair $(w, w')$.

Each $u \in U$ is absorbing: $|\Gamma_1(u)| = |\Gamma_2(u)| = 1$ with deterministic self-loop $\delta(u, \cdot, \cdot)(u) = 1$.

### 2. Moves and Transitions at $t$ and $s'$

Define the uniform distribution $p \in \Delta(U)$ by $p(u) = \frac{1}{n+2}$ for all $u \in U$, and set the positive constants:
$$S_{\mathrm{sc}} = \frac{1}{8(n+2)}, \qquad \eta = \frac{1}{100(n+1)}, \qquad \delta = \frac{1}{10(n+1)}.$$
For any valuation $k \in \mathcal{F}$, abbreviate
$$\tilde{k}_i := k(u_i) - k(u_{\mathrm{sink}}) \quad (i = 0, 1, \ldots, n).$$
For any literal $\ell$, define the linear form $L(\ell)$ by $L(x_i) = \tilde{k}_i$ and $L(\neg x_i) = \tilde{k}_0 - \tilde{k}_i$.

At state $t$:
- Player $2$ has $2n$ moves: $\Gamma_2(t) = \{1, \ldots, n, \bar{1}, \ldots, \bar{n}\}$.
- Player $1$ has $3n + 1 + m$ moves:
  $$\Gamma_1(t) = \{a_i^-, a_i^+, b_i : 1 \le i \le n\} \cup \{a_{\mathrm{bool}}\} \cup \{a_{C_r} : 1 \le r \le m\}.$$

For each $(a, c) \in \Gamma_1(t) \times \Gamma_2(t)$, we specify a zero-sum vector $\alpha_{a,c} \in \mathbb{Q}^U$ ($\sum_{u \in U} \alpha_{a,c,u} = 0$) by writing the inner product $\alpha_{a,c} \cdot k$ in terms of $\tilde{k}_0, \ldots, \tilde{k}_n$ (where the coefficient of $u_{\mathrm{sink}}$ is uniquely determined as $-\sum_{i=0}^n \alpha_{a,c,u_i}$), and set the transition distribution to:
$$\mu_{a,c}(u) := \delta(t, a, c)(u) = p(u) + S_{\mathrm{sc}} \cdot \alpha_{a,c,u} \qquad (u \in U).$$

The five families of rows are:
1. **$a_i^-$ ($1 \le i \le n$), independent of $c$:**
   $$\alpha_{a_i^-, c} \cdot k = -\tilde{k}_i - \eta \tilde{k}_0.$$
2. **$a_i^+$ ($1 \le i \le n$), independent of $c$:**
   $$\alpha_{a_i^+, c} \cdot k = \tilde{k}_i - (1 + \eta) \tilde{k}_0.$$
3. **$b_i$ ($1 \le i \le n$):**
   $$\alpha_{b_i, c} \cdot k = \Bigl(\frac{1}{n+1} - \mathbf{1}_{c \in \{i, \bar{i}\}}\Bigr)\tilde{k}_0.$$
4. **$a_{\mathrm{bool}}$:**
   $$\alpha_{a_{\mathrm{bool}}, c} \cdot k = \begin{cases} (1 - \delta)\tilde{k}_0 - \tilde{k}_i & \text{if } c = i \in \{1,\ldots,n\}, \\ \tilde{k}_i - \delta \tilde{k}_0 & \text{if } c = \bar{i} \in \{\bar{1},\ldots,\bar{n}\}. \end{cases}$$
5. **$a_{C_r}$ ($1 \le r \le m$), independent of $c$:** for $C_r = (\ell_{r,1} \vee \ell_{r,2} \vee \ell_{r,3})$,
   $$\alpha_{a_{C_r}, c} \cdot k = \frac{13}{20}\tilde{k}_0 - \bigl(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3})\bigr).$$

*(Note on repeated literals: $\alpha_{a_{C_r}, c}$ is defined as the literal sum of the individual coefficient vectors.)*

At state $s'$:
- $\Gamma_2(s') = \Gamma_2(t)$ and $\Gamma_1(s') = \Gamma_1(t) \cup \{a^*\}$ (with a fresh move $a^*$).
- For all $a \in \Gamma_1(t)$ and $c \in \Gamma_2(s')$, $\delta(s', a, c) = \delta(t, a, c) = \mu_{a,c}$.
- For all $c \in \Gamma_2(s')$, $\delta(s', a^*, c) = p$ (the uniform distribution on $U$).

---

## Lemma 1 (Well-Definedness and Polynomial Size)

For every $(a, c) \in \Gamma_1(t) \times \Gamma_2(t)$, $\mu_{a,c}$ is a valid probability distribution on $U$ with exact rational entries over the common denominator $D = 800(n+1)(n+2)$, and the entire game $G$ has size polynomial in $n + m$ (even in unary).

*Proof.* By definition $\sum_{u \in U} \alpha_{a,c,u} = 0$, so $\sum_{u \in U} \mu_{a,c}(u) = \sum_{u \in U} p(u) = 1$. It remains to verify $\|\alpha_{a,c}\|_1 = \sum_{u \in U} |\alpha_{a,c,u}| \le 8$, because then $|\alpha_{a,c,u}| \le 8$ implies $S_{\mathrm{sc}} |\alpha_{a,c,u}| \le \frac{1}{n+2} = p(u)$, hence $\mu_{a,c}(u) \ge 0$ for all $u \in U$:
1. Row $a_i^-$: nonzero entries are $-1$ (at $u_i$), $-\eta$ (at $u_0$), and $1 + \eta$ (at $u_{\mathrm{sink}}$), so $\|\alpha\|_1 = 2 + 2\eta \le 2 + \frac{1}{100} < 8$.
2. Row $a_i^+$: nonzero entries are $1$ (at $u_i$), $-(1+\eta)$ (at $u_0$), and $\eta$ (at $u_{\mathrm{sink}}$), so $\|\alpha\|_1 = 2 + 2\eta < 8$.
3. Row $b_i$: nonzero entries are $\pm\bigl(\frac{1}{n+1} - \mathbf{1}_{c \in \{i,\bar{i}\}}\bigr)$ at $u_0, u_{\mathrm{sink}}$, so $\|\alpha\|_1 \le 2\max\bigl(\frac{1}{n+1}, 1 - \frac{1}{n+1}\bigr) < 2 < 8$.
4. Row $a_{\mathrm{bool}}$: since $0 < \delta = \frac{1}{10(n+1)} < 1$, for $c = i$ the entries are $1-\delta$ ($u_0$), $-1$ ($u_i$), $\delta$ ($u_{\mathrm{sink}}$) with $\|\alpha\|_1 = 2$; for $c = \bar{i}$ the entries are $1$ ($u_i$), $-\delta$ ($u_0$), $-(1-\delta)$ ($u_{\mathrm{sink}}$) with $\|\alpha\|_1 = 2 < 8$.
5. Row $a_{C_r}$: the term $\frac{13}{20}\tilde{k}_0$ contributes $\ell_1$-norm $2 \cdot \frac{13}{20} = \frac{13}{10}$, and each literal term $-L(\ell_{r,q})$ contributes $\ell_1$-norm $2$ (for $x_i$: $-1$ at $u_i$, $+1$ at $u_{\mathrm{sink}}$; for $\neg x_i$: $-1$ at $u_0$, $+1$ at $u_i$). By the triangle inequality, $\|\alpha\|_1 \le \frac{13}{10} + 3 \cdot 2 = \frac{73}{10} < 8$.

Clearing denominators with $D = 800(n+1)(n+2)$ gives $p(u) = \frac{800(n+1)}{D}$ and scales $\eta, \delta, \frac{1}{n+1}, \frac{13}{20}, 1$ to the exact integers $1, 10, 100, 65(n+1), 100(n+1)$ over $D$. Thus every transition probability is an integer in $\{0, \ldots, D\}$ divided by $D$. Finally, $|S| = n+4$, $|\mathcal{V}| = n+3$, $|\Gamma_1(s')| = 3n+2+m$, $|\Gamma_2(s')| = 2n$, and the transition table has $O(n(n+m)(n+2)) = O(n^2(n+m))$ entries of bit-length $O(\log n)$. $\square$

---

## Lemma 2 (Exact Fixpoint Characterization)

For every valuation $k \in \mathcal{F}$,
$$V_{s'}(k) = \max\bigl(V_t(k),\, p \cdot k\bigr).$$
Moreover, $[t \preceq_1 s'] = 0$ unconditionally, and
$$[s' \preceq_1 t] = [s' \simeq_g t] = \sup_{k|_U \in [\theta_1, \theta_2]^U} \max\bigl(0,\, p \cdot k - V_t(k)\bigr).$$
In particular, the following are equivalent:
1. $s' \preceq_1 t$,
2. $s' \simeq_g t$,
3. for every $k|_U \in [\theta_1, \theta_2]^U$, $V_t(k) \ge p \cdot k$.

*Proof.* First, restricting player $1$ at $s'$ to $\Gamma_1(t)$ gives $V_{s'}(k) \ge V_t(k)$, and playing the pure move $a^*$ gives $\min_{c \in \Gamma_2(s')} \mathbb{E}_{s'}^{a^*, c}(k) = p \cdot k$, so $V_{s'}(k) \ge \max(V_t(k), p \cdot k)$. Conversely, any $y_1 \in \Delta(\Gamma_1(s'))$ decomposes as $y_1 = \lambda e_{a^*} + (1 - \lambda) z_1$ with $\lambda \in [0, 1]$ and $z_1 \in \Delta(\Gamma_1(t))$ (taking arbitrary $z_1$ if $\lambda = 1$). Then for every $c \in \Gamma_2(t)$,
$$\mathbb{E}_{s'}^{y_1, c}(k) = \lambda (p \cdot k) + (1 - \lambda)\mathbb{E}_t^{z_1, c}(k),$$
so taking $\min_{c \in \Gamma_2(t)}$ yields
$$\min_{c} \mathbb{E}_{s'}^{y_1, c}(k) = \lambda (p \cdot k) + (1 - \lambda) \min_c \mathbb{E}_t^{z_1, c}(k) \le \lambda (p \cdot k) + (1 - \lambda) V_t(k) \le \max\bigl(V_t(k),\, p \cdot k\bigr).$$
Taking the maximum over $y_1$ proves $V_{s'}(k) = \max(V_t(k), p \cdot k)$.

Next, compute Picard iterates starting from $d^0 = \mathbf{0}$:
- $C(d^0)$ consists only of constant valuations, on which $\mathrm{Pre}_1$ is constant, so $d^1 = H_{\preceq_1}(d^0) = p$.
- Let $\gamma := \sup_{k|_U \in [\theta_1, \theta_2]^U} \max(0, p \cdot k - V_t(k)) \in [0, \theta_2 - \theta_1]$. Notice that $C(d^1) = \{k \in \mathcal{F} : k(s') = k(t)\}$, whose restriction to $U$ is all of $[\theta_1, \theta_2]^U$. Since $V_{s'}(k)$ and $V_t(k)$ depend only on $k|_U$, and $V_t(k) - V_{s'}(k) \le 0$ while $V_{s'}(k) - V_t(k) = \max(0, p \cdot k - V_t(k))$, the iterate $d^2 = H_{\preceq_1}(d^1)$ satisfies:
  - $d^2(x, x) = 0$ for all $x \in S$,
  - $d^2(t, s') = 0$,
  - $d^2(s', t) = \gamma$,
  - $d^2(x, y) = \theta_2 - \theta_1 = p(x, y)$ for all other pairs $(x, y)$.
- For $H_{\preceq_1}(d^2)$: every pair with $p(x, y) = \theta_2 - \theta_1$ stays at $\theta_2 - \theta_1$ (since $V_x(k) - V_y(k) \le \theta_2 - \theta_1$), $d(x, x) = 0$, and $d(t, s') = 0$. For $(s', t)$, every $k|_U \in [\theta_1, \theta_2]^U$ extends to $C(d^2)$ by setting $k(s') = k(t) = \theta_1$ (since $d^2(s', u) = d^2(u, s') = d^2(t, u) = d^2(u, t) = \theta_2 - \theta_1$ for all $u \in U$), so $\{k|_U : k \in C(d^2)\} = [\theta_1, \theta_2]^U$ and therefore $H_{\preceq_1}(d^2)(s', t) = \gamma = d^2(s', t)$.

Thus $d^2 = [\preceq_1]$ is the exact least fixpoint. By the identical argument for $H_{\simeq_1}$, $d^2_{\mathrm{bis}}$ agrees with $d^2$ except $d^2_{\mathrm{bis}}(t, s') = \gamma$, and is the exact least symmetrical fixpoint $[\simeq_g]$. (For any discount factor $\alpha \in (0, 1)$, $d^{\alpha, 2}(s', t) = \alpha \gamma$ and $d^{\alpha, 2}_{\mathrm{bis}}(s', t) = d^{\alpha, 2}_{\mathrm{bis}}(t, s') = \alpha \gamma$ are likewise the exact least fixpoints, so $[s' \preceq_1 t]^\alpha = 0 \iff [s' \simeq_g t]^\alpha = 0 \iff \gamma = 0$; for the discounted total-reward operator $H_{\tpriosim_1}^\alpha(d)(s,t) = p(s,t) + \alpha \sup_{k \in C(d)}(\mathrm{Pre}_1(k)(s) - \mathrm{Pre}_1(k)(t))$ of `average.tex:275–281`, the same $d^2$ Picard calculation directly gives $[s' \tpriosim_1 t]^\alpha = [s' \tpriobis_g t]^\alpha = \alpha \gamma$, so their kernels also coincide with $\gamma = 0$.) $\square$

---

## Lemma 3 (Correctness of the Reduction)

$$\varphi \text{ is unsatisfiable} \iff \forall k|_U \in [\theta_1, \theta_2]^U,\; V_t(k) \ge p \cdot k.$$

Notice that for every $y_1 \in \Delta(\Gamma_1(t))$ and $c \in \Gamma_2(t)$,
$$\mathbb{E}_t^{y_1, c}(k) - p \cdot k = S_{\mathrm{sc}} \sum_{a \in \Gamma_1(t)} y_1(a) (\alpha_{a,c} \cdot k),$$
with $S_{\mathrm{sc}} > 0$.

### Direction 1: $\varphi$ satisfiable $\implies \exists k|_U \in [\theta_1, \theta_2]^U,\; V_t(k) < p \cdot k$

Let $x = (x_1, \ldots, x_n) \in \{0, 1\}^n$ satisfy $\varphi$. Define $k|_U \in [\theta_1, \theta_2]^U$ by
$$k(u_{\mathrm{sink}}) = \theta_1, \qquad k(u_0) = \theta_2, \qquad k(u_i) = \theta_1 + x_i(\theta_2 - \theta_1) \quad (1 \le i \le n).$$
Then $\tilde{k}_0 = \theta_2 - \theta_1 > 0$ and $\tilde{k}_i = x_i \tilde{k}_0$ for all $1 \le i \le n$. Define the distribution $w \in \Delta(\Gamma_2(t))$ by
$$w_i = \frac{x_i}{n}, \qquad w_{\bar{i}} = \frac{1 - x_i}{n} \qquad (1 \le i \le n).$$
Clearly $w_c \ge 0$ and $\sum_{c \in \Gamma_2(t)} w_c = \sum_{i=1}^n \frac{x_i + (1 - x_i)}{n} = 1$.

Evaluate $\frac{1}{\tilde{k}_0} \sum_{c \in \Gamma_2(t)} w_c (\alpha_{a,c} \cdot k)$ for every action $a \in \Gamma_1(t)$:
1. $a = a_i^-$: $-x_i - \eta \le -\eta < 0$.
2. $a = a_i^+$: $x_i - (1 + \eta) \le -\eta < 0$.
3. $a = b_i$: $\frac{1}{n+1} - (w_i + w_{\bar{i}}) = \frac{1}{n+1} - \frac{1}{n} = -\frac{1}{n(n+1)} < 0$.
4. $a = a_{\mathrm{bool}}$: $\sum_{i=1}^n \bigl[w_i (1 - x_i) + w_{\bar{i}} x_i\bigr] - \delta = 0 - \delta = -\delta < 0$.
5. $a = a_{C_r}$: since $x \models C_r$, at least one literal $\ell_{r,q}$ has truth value $1$ and the others are $\ge 0$, so $\frac{1}{\tilde{k}_0}(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3})) \ge 1$, giving $\frac{13}{20} - \frac{1}{\tilde{k}_0}\sum_{q=1}^3 L(\ell_{r,q}) \le \frac{13}{20} - 1 = -\frac{7}{20} < 0$.

Therefore, setting $\varepsilon := \min(\eta, \frac{1}{n(n+1)}, \delta, \frac{7}{20}) > 0$, we have $\sum_c w_c (\alpha_{a,c} \cdot k) \le -\varepsilon \tilde{k}_0 < 0$ for every $a \in \Gamma_1(t)$. Hence for every mixed move $y_1 \in \Delta(\Gamma_1(t))$,
$$\min_{c \in \Gamma_2(t)} \mathbb{E}_t^{y_1, c}(k) - p \cdot k \le \sum_{c \in \Gamma_2(t)} w_c \bigl(\mathbb{E}_t^{y_1, c}(k) - p \cdot k\bigr) = S_{\mathrm{sc}} \sum_{a \in \Gamma_1(t)} y_1(a) \sum_{c \in \Gamma_2(t)} w_c (\alpha_{a,c} \cdot k) \le -S_{\mathrm{sc}} \varepsilon \tilde{k}_0 < 0.$$
Taking the maximum over $y_1$ yields $V_t(k) \le p \cdot k - S_{\mathrm{sc}} \varepsilon \tilde{k}_0 < p \cdot k$. (In fact, $[s' \preceq_1 t] = [s' \simeq_g t] \ge S_{\mathrm{sc}} \varepsilon (\theta_2 - \theta_1) > 0$.)

### Direction 2: $\varphi$ unsatisfiable $\implies \forall k|_U \in [\theta_1, \theta_2]^U,\; V_t(k) \ge p \cdot k$

Fix any $k|_U \in [\theta_1, \theta_2]^U$. We construct an explicit Player $1$ mixed move $y_1 \in \Delta(\Gamma_1(t))$ such that $\sum_{a \in \Gamma_1(t)} y_1(a)(\alpha_{a,c} \cdot k) \ge 0$ for **every** pure move $c \in \Gamma_2(t)$; this immediately implies $V_t(k) - p \cdot k \ge S_{\mathrm{sc}} \min_c \sum_a y_1(a)(\alpha_{a,c} \cdot k) \ge 0$.

- **Case 1:** There exists $i \in \{1, \ldots, n\}$ with $\tilde{k}_i \le -\eta \tilde{k}_0$. Play the pure move $y_1 = e_{a_i^-}$. For every $c \in \Gamma_2(t)$, $\alpha_{a_i^-, c} \cdot k = -\tilde{k}_i - \eta \tilde{k}_0 \ge 0$.
- **Case 2:** There exists $i \in \{1, \ldots, n\}$ with $\tilde{k}_i \ge (1 + \eta) \tilde{k}_0$. Play the pure move $y_1 = e_{a_i^+}$. For every $c \in \Gamma_2(t)$, $\alpha_{a_i^+, c} \cdot k = \tilde{k}_i - (1 + \eta) \tilde{k}_0 \ge 0$.
- **Case 3:** Neither Case 1 nor Case 2 holds. Then for all $i \in \{1, \ldots, n\}$,
  $$-\eta \tilde{k}_0 < \tilde{k}_i < (1 + \eta) \tilde{k}_0.$$
  In particular (using $n \ge 1$), $-\eta \tilde{k}_0 < (1 + \eta) \tilde{k}_0$, i.e., $(1 + 2\eta)\tilde{k}_0 > 0$, which forces **$\tilde{k}_0 > 0$**. Moreover, for every $i \in \{1, \ldots, n\}$, both $\tilde{k}_i > -\eta \tilde{k}_0$ and $\tilde{k}_0 - \tilde{k}_i > -\eta \tilde{k}_0$, so $L(\ell) > -\eta \tilde{k}_0$ for every literal $\ell$.

  - **Subcase 3a:** There exists $j \in \{1, \ldots, n\}$ with $\frac{1}{5}\tilde{k}_0 \le \tilde{k}_j \le \frac{4}{5}\tilde{k}_0$. Play the mixed move $y_1$ assigning weight $\frac{5}{6}$ to $a_{\mathrm{bool}}$ and $\frac{1}{6}$ to $b_j$. Check $6 \sum_a y_1(a)(\alpha_{a,c} \cdot k)$ for every pure $c \in \Gamma_2(t)$:
    - If $c = j$: $5\bigl((1 - \delta)\tilde{k}_0 - \tilde{k}_j\bigr) + \bigl(\frac{1}{n+1} - 1\bigr)\tilde{k}_0 \ge 5\bigl(\frac{1}{5} - \delta\bigr)\tilde{k}_0 + \bigl(\frac{1}{n+1} - 1\bigr)\tilde{k}_0 = \bigl(\frac{1}{n+1} - \frac{5}{10(n+1)}\bigr)\tilde{k}_0 = \frac{1}{2(n+1)}\tilde{k}_0 > 0$.
    - If $c = \bar{j}$: $5\bigl(\tilde{k}_j - \delta\tilde{k}_0\bigr) + \bigl(\frac{1}{n+1} - 1\bigr)\tilde{k}_0 \ge 5\bigl(\frac{1}{5} - \delta\bigr)\tilde{k}_0 + \bigl(\frac{1}{n+1} - 1\bigr)\tilde{k}_0 = \frac{1}{2(n+1)}\tilde{k}_0 > 0$.
    - If $c \in \{i, \bar{i}\}$ for $i \ne j$: the $a_{\mathrm{bool}}$ term equals $L(\ell) - \delta\tilde{k}_0$ for a literal $\ell \in \{\neg x_i, x_i\}$, so it is $> (-\eta - \delta)\tilde{k}_0$, while the $b_j$ term equals $\frac{1}{n+1}\tilde{k}_0$. Hence
      $$6 \sum_a y_1(a)(\alpha_{a,c} \cdot k) > \Bigl(-5\eta - 5\delta + \frac{1}{n+1}\Bigr)\tilde{k}_0 = \frac{-5 - 50 + 100}{100(n+1)}\tilde{k}_0 = \frac{45}{100(n+1)}\tilde{k}_0 > 0.$$
  - **Subcase 3b:** For every $i \in \{1, \ldots, n\}$, either $\tilde{k}_i > \frac{4}{5}\tilde{k}_0$ or $\tilde{k}_i < \frac{1}{5}\tilde{k}_0$. Define the Boolean assignment $x \in \{0, 1\}^n$ by setting $x_i = 1$ if $\tilde{k}_i > \frac{4}{5}\tilde{k}_0$ and $x_i = 0$ if $\tilde{k}_i < \frac{1}{5}\tilde{k}_0$. Because $\varphi$ is unsatisfiable, there exists a clause $C_r = (\ell_{r,1} \vee \ell_{r,2} \vee \ell_{r,3})$ falsified by $x$. Each falsified literal $\ell_{r,q}$ satisfies $L(\ell_{r,q}) < \frac{1}{5}\tilde{k}_0$ (if $\ell_{r,q} = x_i$ with $x_i = 0$, then $\tilde{k}_i < \frac{1}{5}\tilde{k}_0$; if $\ell_{r,q} = \neg x_i$ with $x_i = 1$, then $\tilde{k}_i > \frac{4}{5}\tilde{k}_0 \implies \tilde{k}_0 - \tilde{k}_i < \frac{1}{5}\tilde{k}_0$). Play the pure move $y_1 = e_{a_{C_r}}$. For every $c \in \Gamma_2(t)$,
    $$\alpha_{a_{C_r}, c} \cdot k = \frac{13}{20}\tilde{k}_0 - \bigl(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3})\bigr) > \Bigl(\frac{13}{20} - \frac{3}{5}\Bigr)\tilde{k}_0 = \frac{1}{20}\tilde{k}_0 > 0.$$

In every case $V_t(k) \ge p \cdot k$. Note that neither direction invokes the minimax theorem — both use only elementary finite-sum inequalities. $\square$

---

## Proof of Main Theorem

Combining Lemmas 1, 2, and 3: given a `3-CNF` formula $\varphi$ ($n \ge 1, m \ge 1$), the polynomial-time construction produces a concurrent game structure $G$ with distinguished states $s', t$ such that
$$\varphi \in \mathrm{UNSAT} \iff s' \preceq_1 t \iff s' \simeq_g t$$
(and likewise for the $\alpha$-discounted and discounted total-reward kernels for all $\alpha \in (0, 1)$). Since `3-UNSAT` is `coNP`-complete, both kernel decision problems are `coNP`-hard. $\square$

---

## Computational Verification

[`verify.py`](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/verify.py) (pure integer arithmetic, zero floats/complex/`ast.Div`, AST-audited, Python 3.9 compatible) constructs the exact integer game representation over $D = 800(n+1)(n+2)$ and verifies:
1. All structural invariants ($\sum \alpha = 0$, $\|\alpha\|_1 \le p_{\mathrm{num}}$, $\mu_{a,c} \ge 0$, $\sum \mu_{a,c} = D$, exact one-hot observation distances $p(s',t)=0$ and $p=1$ elsewhere) on $12$ `3-SAT` instances ($6$ SAT, $6$ UNSAT, $n \in \{1,2,3,4\}$, including repeated literals, XOR, and pigeonhole-style formulas).
2. All symbolic integer inequalities for $n \in \{1, 2, 3, 4, 10, 50, 1000\}$.
3. Exact SAT witnesses $(k, w)$ beating all rows of $M_1(t)$ (including all satisfying assignments for $n \le 3$, and verifying the exact minimum gap $-1$ in numerator units for `sat_n1_pos`).
4. Explicit UNSAT Player-$1$ strategies $y_1$ from Lemma 3 beating all pure columns $c \in M_2(t)$ (and verifying the $V_{s'}(k) = V_t(k)$ convex-combination bound) across corners, threshold boundaries ($\tilde{k}_i \in \{-\eta\tilde{k}_0, (1+\eta)\tilde{k}_0, \frac{1}{5}\tilde{k}_0, \frac{4}{5}\tilde{k}_0\}$, $\tilde{k}_0 \le 0$), and interior fractional grids.
