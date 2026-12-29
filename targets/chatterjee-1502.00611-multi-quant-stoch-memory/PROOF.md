# Linear Stochastic-Update Memory Bounds (and NP-Completeness for Conjunctive-Joint) in Multiple Mean-Payoff MDPs

**Target:** `chatterjee-1502.00611-multi-quant-stoch-memory`  
**Source paper:** Krishnendu Chatterjee, Zuzana Komárková (Křetínská), and Jan Křetínský, *"Unifying Two Views on Multiple Mean-Payoff Objectives in Markov Decision Processes"*, *Logical Methods in Computer Science* **13**(2:15), Jul. 3, 2017 (`doi:10.23638/LMCS-13(2:15)2017`, `lmcs:3757`, `arXiv:1502.00611v4`; precursor *LICS 2015*).  
**Open question settled (`main.tex` L3608):**
> *"We have presented upper bounds on stochastic update $\varepsilon$-witness strategies, which are constant for `(multi-qual)` and `(multi-quant-joint)`, and exponentially dependent on the dimension of reward function for `(multi-quant-conjunctive)` and `(multi-quant-conjunctive-joint)`. The question whether there are polynomially dependent upper bounds for the latter two cases stays open."*

*(Explicit non-claim: we do **not** settle `main.tex` L3598, the exact complexity `P` vs `NP`-hard of `(multi-quant-conjunctive)`.)*

---

## Summary of Results

Let $G = (S, A, \mathit{Act}, \delta, s_0)$ be a finite MDP with $n \in \mathbb{N}$ ($n \ge 1$) rational mean-payoff reward objectives $r : A \to \mathbb{Q}^n$, expectation threshold $e \in \mathbb{Q}^n$, satisfaction value threshold $v \in \mathbb{Q}^n$, probability threshold $p \in ([0,1] \cap \mathbb{Q})^n$ (and for `(multi-quant-conjunctive-joint)`, an additional joint satisfaction constraint $(\widetilde v, \widetilde p) \in \mathbb{Q}^n \times ([0,1] \cap \mathbb{Q})$). Let $\mathsf{MEC}$ be the set of maximal end components of $G$.

1. **Theorem 1 (`(multi-quant-conjunctive)`):** Every realizable instance admits, for every $\varepsilon > 0$, a stochastic-update $\varepsilon$-witness strategy with at most
   $$\min(2n + 2,\; 2^n + 1)$$
   memory elements (strictly improving Theorem 7.10's $2^n + 1$ for all $n \ge 3$, and within a factor of $\approx 2$ of the $n$-memory randomized lower bound in Example 7.12).
2. **Theorem 2 (`(multi-quant-conjunctive-joint)`):** Every realizable instance admits, for every $\varepsilon > 0$, a stochastic-update $\varepsilon$-witness strategy with at most
   $$\min(2n + 3,\; 2^{n+1} + 1)$$
   memory elements (strictly improving Theorem 7.10's $2^{n+1} + 1$ for all $n \ge 2$).
3. **Corollary 1 (`NP` membership and `NP`-completeness):** Both `(multi-quant-conjunctive)` and `(multi-quant-conjunctive-joint)` realizability lie in $\mathsf{NP}$. Combined with Theorem 6.4 (`NP`-hardness), `(multi-quant-conjunctive-joint)` is **$\mathsf{NP}$-complete**.

---

## Conventions (matching `main.tex` L665–745, L810–847, L1014–1030)

A strategy is a triple $\sigma = (\sigma_u, \sigma_n, \alpha)$ with memory set $M$, initial distribution $\alpha \in \Delta(M)$, update function $\sigma_u : A \times S \times M \to \Delta(M)$, and next-move function $\sigma_n : S \times M \to \Delta(A)$ supported on $\mathit{Act}(s)$. The induced Markov chain $G^\sigma = (S \times M \times A, P, \mu)$ has:
$$\mu(s, m, a) = \mathbf{1}_{s_0}(s)\,\alpha(m)\,\sigma_n(s, m)(a), \qquad P(s, m, a)(s', m', a') = \delta(a)(s')\,\sigma_u(a, s', m)(m')\,\sigma_n(s', m')(a').$$
Note that stochastic-update strategies allow both $\alpha$ and $\sigma_u$ to be non-Dirac. An $\varepsilon$-witness strategy satisfies $\mathbb{E}^\sigma[\underline{\mathrm{mp}}(r)_i] \ge e_i - \varepsilon$ and $\mathbb{P}^\sigma[\underline{\mathrm{mp}}(r)_i \ge v_i - \varepsilon] \ge p_i$ for all $i \in [n]$ (plus $\mathbb{P}^\sigma[\underline{\mathrm{mp}}(r) \ge \widetilde v - \varepsilon\mathbf{1}] \ge \widetilde p$ for `(multi-quant-conjunctive-joint)`).

For convenience, we recall LP $L$ (`main.tex` Fig. `\ref{fig:lp-new}`, L1014–1030) over non-negative variables $y_a$ ($a \in A$), $y_{s,N}$ ($s \in S, N \subseteq [n]$), and $x_{a,N}$ ($a \in A, N \subseteq [n]$):
1. Transient flow ($\forall s \in S$): $\mathbf{1}_{s_0}(s) + \sum_{a \in A} y_a \delta(a)(s) = \sum_{a \in \mathit{Act}(s)} y_a + \sum_{N \subseteq [n]} y_{s,N}$.
2. Almost-sure switching: $\sum_{C \in \mathsf{MEC}} \sum_{s \in C} \sum_{N \subseteq [n]} y_{s,N} = 1$.
3. Switching-to-recurrent balance ($\forall C \in \mathsf{MEC}, N \subseteq [n]$): $\sum_{s \in C} y_{s,N} = \sum_{a \in C} x_{a,N}$.
4. Recurrent flow ($\forall s \in S, N \subseteq [n]$): $\sum_{a \in A} x_{a,N} \delta(a)(s) = \sum_{a \in \mathit{Act}(s)} x_{a,N}$.
5. Expected rewards ($\forall i \in [n]$): $\sum_{a \in A, N \subseteq [n]} x_{a,N} r(a)_i \ge e_i$.
6. Commitment ($\forall C \in \mathsf{MEC}, N \subseteq [n], i \in N$): $\sum_{a \in C} x_{a,N} r(a)_i \ge \sum_{a \in C} x_{a,N} v_i$.
7. Satisfaction ($\forall i \in [n]$): $\sum_{a \in A} \sum_{N \subseteq [n]: i \in N} x_{a,N} \ge p_i$.

By Theorem 3.1, an instance of `(multi-quant-conjunctive)` is realizable if and only if LP $L$ is feasible.

---

## Lemma 1 (Localization of $y_{s,N}$ and $x_{a,N}$ to MECs)

For every feasible solution $(y, y_{\cdot,\cdot}, x_{\cdot,\cdot})$ of LP $L$:
1. $y_{s,N} = 0$ for all $s \in S \setminus \bigcup_{C \in \mathsf{MEC}} (C \cap S)$ and all $N \subseteq [n]$.
2. $x_{a,N} = 0$ for all $a \in A \setminus \bigcup_{C \in \mathsf{MEC}} (C \cap A)$ and all $N \subseteq [n]$.
3. Distinct MECs $C \neq C'$ are pairwise state-disjoint and action-disjoint.

**Proof.**
(1) Summing Eq. 1 over all $s \in S$ and using $\sum_{s \in S} \mathbf{1}_{s_0}(s) = 1$ and $\sum_{s \in S} \delta(a)(s) = 1$ gives:
$$1 + \sum_{a \in A} y_a = \sum_{a \in A} y_a + \sum_{s \in S} \sum_{N \subseteq [n]} y_{s,N} \implies \sum_{s \in S} \sum_{N \subseteq [n]} y_{s,N} = 1.$$
Subtracting Eq. 2 leaves $\sum_{s \notin \bigcup \mathsf{MEC}} \sum_{N \subseteq [n]} y_{s,N} = 0$. Since all $y_{s,N} \ge 0$, every term vanishes.

(2) By Lemma 5.1 (`main.tex` L2272–2276), for each fixed $N \subseteq [n]$, $X_N := \{s, a \mid x_{a,N} > 0, a \in \mathit{Act}(s)\}$ is a union of end components, hence $X_N \subseteq \bigcup \mathsf{MEC}$. Thus $x_{a,N} = 0$ for all $a \notin \bigcup \mathsf{MEC}$.

(3) If two end components share a state, their union is strongly connected and closed under outgoing transitions, hence is a larger end component; by maximality, distinct MECs are state-disjoint, and hence action-disjoint (as each action is enabled at a unique state). $\square$

*(Remark: Eq. 2 and Lemma 1(3) also show that $\sum_{C \in \mathsf{MEC}} \sum_{s \in C} \sum_N y_{s,N} = 1$ partitions the total switching mass across disjoint MECs, and Eq. 3 partitions the total recurrent frequency $\sum_{a \in C} x_{a,N}$ inside each MEC.)*

---

## Lemma 2 (Per-MEC Support Reduction via Basic Feasible Solutions)

Let $(y, y_{\cdot,\cdot}, x_{\cdot,\cdot})$ be a feasible solution of LP $L$. Then there exists a feasible solution $(y, y^*_{\cdot,\cdot}, x^*_{\cdot,\cdot})$ of LP $L$ (with the **same** transient variables $y_a$) such that, writing $\alpha_{C,N}^* := \sum_{s \in C} y^*_{s,N}$, $P^* := \{(C, N) \in \mathsf{MEC} \times 2^{[n]} : \alpha_{C,N}^* > 0\}$, and $m_C := |\{N \subseteq [n] : (C, N) \in P^*\}|$:
1. $|P^*| \le |\mathcal{M}^+| + 2n$, where $\mathcal{M}^+ := \{C \in \mathsf{MEC} : \sum_{s \in C, N} y_{s,N} > 0\}$.
2. $m_C \le 2n + 1$ for every $C \in \mathcal{M}^+$ (and $m_C = 0$ for $C \notin \mathcal{M}^+$).
3. Moreover, $\sum_{N} y^*_{s,N} = \sum_{N} y_{s,N}$ for every $s \in S$.

**Proof.**
Define, for each $s \in S$, $C \in \mathsf{MEC}$, and $N \subseteq [n]$:
$$\beta_s := \sum_{N \subseteq [n]} y_{s,N}, \qquad \alpha_C := \sum_{s \in C} \beta_s, \qquad \alpha_{C,N} := \sum_{s \in C} y_{s,N}.$$
Let $\mathcal{M}^+ := \{C \in \mathsf{MEC} : \alpha_C > 0\}$ and $P := \{(C, N) \in \mathcal{M}^+ \times 2^{[n]} : \alpha_{C,N} > 0\}$. By Lemma 1(1) and Eq. 2, $\sum_{C \in \mathcal{M}^+} \alpha_C = 1$, and in particular $\mathcal{M}^+ \neq \emptyset$. For every $(C, N) \in P$, Eq. 3 gives $\sum_{a \in C} x_{a,N} = \alpha_{C,N} > 0$, so we may define the normalized recurrent flow and its expected reward vector:
$$z^{(C,N)}_a := \frac{x_{a,N}}{\alpha_{C,N}} \quad (a \in C \cap A), \qquad u^{(C,N)} := \sum_{a \in C \cap A} z^{(C,N)}_a\, r(a) \in \mathbb{R}^n$$
(or $\mathbb{Q}^n$, choosing a rational feasible solution of LP $L$, which exists since all LP coefficients are rational).
Note that $z^{(C,N)}$ is non-negative, satisfies $\sum_{a \in C \cap A} z^{(C,N)}_a = 1$, solves Eq. 4 on $C$ (since Eq. 4 is homogeneous and $C$ is closed under outgoing transitions), and satisfies $u^{(C,N)}_i \ge v_i$ for all $i \in N$ (by dividing Eq. 6 by $\alpha_{C,N} > 0$).

Also define the initial weights $w^0_{C,N} := \alpha_{C,N} / \alpha_C > 0$ for $(C, N) \in P$. By Lemma 1(2)–(3), Eq. 5 and Eq. 7 rewrite as:
$$\sum_{(C,N) \in P} \alpha_C w^0_{C,N} u^{(C,N)}_i \ge e_i \quad (i \in [n]), \qquad \sum_{(C,N) \in P:\, i \in N} \alpha_C w^0_{C,N} \ge p_i \quad (i \in [n]),$$
and for each $C \in \mathcal{M}^+$, $\sum_{N:\, (C,N) \in P} w^0_{C,N} = 1$.

Now consider the following standard-form linear system over non-negative variables $w_{C,N} \ge 0$ ($(C,N) \in P$) and $2n$ non-negative slack variables $t_1, \ldots, t_{2n} \ge 0$:
$$\begin{aligned}
\sum_{N:\, (C,N) \in P} w_{C,N} &= 1 && \forall C \in \mathcal{M}^+, \\
\sum_{(C,N) \in P} \alpha_C u^{(C,N)}_i w_{C,N} - t_i &= e_i && \forall i \in [n], \\
\sum_{(C,N) \in P:\, i \in N} \alpha_C w_{C,N} - t_{n+i} &= p_i && \forall i \in [n].
\end{aligned}$$
This system has exactly $R := |\mathcal{M}^+| + 2n$ linear equalities. It is feasible, as demonstrated by setting $w = w^0$ and the corresponding non-negative slacks $t^0_i = \sum_{(C,N)\in P} \alpha_C w^0_{C,N} u^{(C,N)}_i - e_i \ge 0$ and $t^0_{n+i} = \sum_{(C,N)\in P: i\in N} \alpha_C w^0_{C,N} - p_i \ge 0$.

Since a non-empty polyhedron in the non-negative orthant $\{x \ge 0 : Ax = b\}$ contains at least one extreme point (basic feasible solution) — equivalently, while the number of strictly positive entries of $(w, t)$ exceeds $\mathrm{rank}(A) \le R$, there is a non-zero vector $d$ supported on the active coordinates with $Ad = 0$ (and with some $d_k > 0$, negating if needed), so replacing $(w, t) \leftarrow (w, t) - \theta^* d$ with $\theta^* := \min_{d_k > 0} (w, t)_k / d_k > 0$ preserves feasibility and non-negativity while strictly shrinking the support — there exists a feasible solution $(w^*, t^*)$ with at most $R = |\mathcal{M}^+| + 2n$ strictly positive entries among $(w^*, t^*)$.

Let $P^* := \{(C, N) \in P : w^*_{C,N} > 0\}$. Then $|P^*| \le |\mathcal{M}^+| + 2n$. For every $C \in \mathcal{M}^+$, the equality $\sum_{N} w^*_{C,N} = 1$ forces $m_C := |\{N : (C, N) \in P^*\}| \ge 1$. Therefore:
$$\sum_{C \in \mathcal{M}^+} (m_C - 1) = |P^*| - |\mathcal{M}^+| \le 2n.$$
Since every summand $m_C - 1$ is non-negative, we obtain $m_C - 1 \le 2n$, i.e., **$m_C \le 2n + 1$ for every $C \in \mathcal{M}^+$**.

Finally, reconstruct $(y^*, x^*)$ by setting, for all $(C, N) \in P^*$:
$$y^*_{s,N} := \beta_s\, w^*_{C,N} \quad (s \in C \cap S), \qquad x^*_{a,N} := \alpha_C\, w^*_{C,N}\, z^{(C,N)}_a \quad (a \in C \cap A),$$
and setting all other $y^*_{s,N} := 0$ and $x^*_{a,N} := 0$ (valid by Lemma 1(3), since MECs are disjoint). All variables are non-negative. We check all seven conditions of LP $L$:
- **Eq. 1 & property (3):** For $s \in C \in \mathcal{M}^+$, $\sum_N y^*_{s,N} = \beta_s \sum_N w^*_{C,N} = \beta_s = \sum_N y_{s,N}$. For $s \notin \bigcup_{C \in \mathcal{M}^+} C$, both sums are $0$ (by Lemma 1(1) and definition of $\mathcal{M}^+$). Thus Eq. 1 holds with the same $y_a$.
- **Eq. 2:** $\sum_{C, s \in C, N} y^*_{s,N} = \sum_{s \in S} \beta_s = 1$.
- **Eq. 3:** For $(C, N) \in P^*$, $\sum_{s \in C} y^*_{s,N} = (\sum_{s \in C} \beta_s) w^*_{C,N} = \alpha_C w^*_{C,N} = \alpha_C w^*_{C,N} \sum_{a \in C} z^{(C,N)}_a = \sum_{a \in C} x^*_{a,N}$. For $(C, N) \notin P^*$, both sides are $0$.
- **Eq. 4:** For each $N \subseteq [n]$ and $s \in S$, either $s \in C \in \mathcal{M}^+$ with $(C, N) \in P^*$ — in which case Eq. 4 reduces to $\alpha_C w^*_{C,N}$ times Eq. 4 for $z^{(C,N)}$ on $C$ (as distinct MECs are closed and disjoint, Lemma 1(3)) — or both sides vanish.
- **Eq. 5:** For every $i \in [n]$, $\sum_{a, N} x^*_{a,N} r(a)_i = \sum_{(C,N) \in P^*} \alpha_C w^*_{C,N} u^{(C,N)}_i = e_i + t^*_i \ge e_i$.
- **Eq. 6:** For $(C, N) \in P^*$ and $i \in N$, $\sum_{a \in C} x^*_{a,N} r(a)_i = \alpha_C w^*_{C,N} u^{(C,N)}_i \ge \alpha_C w^*_{C,N} v_i = \sum_{a \in C} x^*_{a,N} v_i$. For $(C, N) \notin P^*$, both sides are $0$.
- **Eq. 7:** For every $i \in [n]$, $\sum_{a, N: i \in N} x^*_{a,N} = \sum_{(C,N) \in P^*: i \in N} \alpha_C w^*_{C,N} = p_i + t^*_{n+i} \ge p_i$.

Moreover, $\sum_{s \in C} y^*_{s,N} = \alpha_C w^*_{C,N} > 0 \iff (C, N) \in P^*$. $\square$

*(Remark: Even sharper, if $|\mathcal{M}^+| = k$ MECs carry positive switching mass, the sum of excess slots is at most $2n$, so the global worst-case bound per MEC is $2n + 1$, achieved when all slack concentrates in a single MEC.)*

---

## Lemma 3 (Self-Contained Memoryless Pre-Switch Strategy)

Let $(y, y^*_{\cdot,\cdot}, x^*_{\cdot,\cdot})$ be a feasible solution of LP $L$ with $\beta_s := \sum_N y^*_{s,N}$, $\alpha_C := \sum_{s \in C} \beta_s$, $\mathcal{M}^+ := \{C \in \mathsf{MEC} : \alpha_C > 0\}$, and for each $C \in \mathcal{M}^+$, enumerate the active subsets $\{N : \alpha^*_{C,N} > 0\}$ as $N_{C,1}, \ldots, N_{C,m_C}$ with weights $w^*_{C,j} := \alpha^*_{C,N_{C,j}} / \alpha_C > 0$ ($\sum_{j=1}^{m_C} w^*_{C,j} = 1$) and $y^*_{s, N_{C,j}} = \beta_s w^*_{C,j}$ for all $s \in C$.

Set $K := \max_{C \in \mathcal{M}^+} m_C$ and $M := \{0, 1, \ldots, K\}$. Then there exist an initial distribution $\alpha \in \Delta(M)$, a transition distribution $\sigma_n(s, 0) \in \Delta(\mathit{Act}(s))$, and an update distribution $\sigma_u(a, s', 0) \in \Delta(M)$ such that for **any** choice of $\sigma_n(\cdot, j)$ on $j \in \{1, \ldots, K\}$ with $\sigma_u(a, s', j)(j) = 1$ (absorbing memory slots), letting $\tau := \inf\{t \ge 0 : M_t \neq 0\}$:
1. For every $C \in \mathcal{M}^+$, $s' \in C \cap S$, and $j \in \{1, \ldots, m_C\}$, $\mathbb{P}^\sigma[\tau < \infty,\; S_\tau = s',\; M_\tau = j] = y^*_{s', N_{C,j}}$.
2. Consequently, $\mathbb{P}^\sigma[\tau < \infty] = 1$.

**Proof.**
Set $d(s) := \sum_{a \in \mathit{Act}(s)} y_a + \beta_s$, $S^+ := \{s \in S : d(s) > 0\}$, and $T := \{s \in S : \beta_s > 0\} \subseteq S^+$. Let $R \subseteq S^+$ be the set of states in $S^+$ that can reach $T$ along a directed path of edges $(s, a, s')$ with $y_a > 0$ and $\delta(a)(s') > 0$ (paths of length $0$ included, so $T \subseteq R$), and let $B := S^+ \setminus R$.

First, we remove zero-switch non-reaching transient flow on $B$. If $s \in B$, $a \in \mathit{Act}(s)$ has $y_a > 0$, and $\delta(a)(s') > 0$, then Eq. 1 at $s'$ implies $d(s') \ge y_a \delta(a)(s') > 0$ (so $s' \in S^+$), and we cannot have $s' \in R$ (otherwise $s$ would reach $T$ via $a$, contradicting $s \notin R$); hence $s' \in B$. Thus $\sum_{s \in B} \delta(a)(s) = 1$ for every $a \in \mathit{Act}(B)$ with $y_a > 0$. Also $\beta_s = 0$ for all $s \in B$ (since $T \subseteq R$). Summing Eq. 1 over $s \in B$ and canceling $\sum_{a \in \mathit{Act}(B)} y_a$ from both sides yields:
$$\sum_{s \in B} \mathbf{1}_{s_0}(s) + \sum_{a \in A \setminus \mathit{Act}(B)} \sum_{s \in B} y_a \delta(a)(s) = 0.$$
Since every term is non-negative, $s_0 \notin B$, and no action $a \in A \setminus \mathit{Act}(B)$ with $y_a > 0$ transitions with positive probability into $B$. Defining $y'_a := 0$ for $a \in \mathit{Act}(B)$ and $y'_a := y_a$ otherwise therefore preserves Eq. 1 at every state $s \in S$ (both sides are $0$ on $B$, and unchanged on $S \setminus B$) and leaves $\beta_s$ untouched.

Write $c(s) := \sum_{a \in \mathit{Act}(s)} y'_a$ and $d'(s) := c(s) + \beta_s$. Notice that $d'(s) > 0 \iff s \in R$ (since $d'(s) = 0$ on $B$, and for $s \in R$ every edge $(s, a, s')$ along a path from $s$ to $T$ in $R$ stays in $R$, so $y'_a = y_a > 0$, giving $c(s) > 0$ if $s \in R \setminus T$ and $\beta_s > 0$ if $s \in T$). Let $R_0 := \{s \in R : c(s) > 0\}$. Notice also that by Eq. 1 for $y'$, $s_0 \in R$ (as $d'(s_0) \ge 1$).

Define the pre-switch components of $\sigma$:
- For $s \in R_0$ and $a \in \mathit{Act}(s)$: $\sigma_n(s, 0)(a) := y'_a / c(s)$. (For $s \notin R_0$, choose any distribution in $\Delta(\mathit{Act}(s))$; such states are never visited in memory $0$.)
- For $s' \in R$ (and any $a \in A$): $\sigma_u(a, s', 0)(0) := c(s') / d'(s')$, and if $s' \in C \in \mathcal{M}^+$ (so $\beta_{s'} \ge 0$), $\sigma_u(a, s', 0)(j) := \beta_{s'} w^*_{C,j} / d'(s')$ for $j \in \{1, \ldots, m_C\}$ (and $0$ for $j > m_C$). Note that $\sum_{m \in M} \sigma_u(a, s', 0)(m) = (c(s') + \beta_{s'}) / d'(s') = 1$ (since $\beta_{s'} = 0$ whenever $s' \notin \bigcup_{C \in \mathcal{M}^+} C$). For $s' \notin R$, define $\sigma_u(a, s', 0)$ arbitrarily (unreachable).
- Initial distribution: $\alpha(m) := \sigma_u(\cdot, s_0, 0)(m)$, i.e., $\alpha(0) = c(s_0)/d'(s_0)$ and $\alpha(j) = \beta_{s_0} w^*_{C,j} / d'(s_0)$ for $s_0 \in C \in \mathcal{M}^+$, $j \in \{1, \ldots, m_C\}$.

Now analyze the Markov chain on $R_0$ before switching out of memory $0$. Define the initial vector $p_0 \in \mathbb{Q}_{\ge 0}^{R_0}$ and substochastic matrix $P \in \mathbb{Q}_{\ge 0}^{R_0 \times R_0}$ by:
$$p_0(s) := \mathbf{1}_{s_0}(s)\,\frac{c(s)}{d'(s)}, \qquad P_{s, s'} := \left(\sum_{a \in \mathit{Act}(s)} \frac{y'_a}{c(s)}\,\delta(a)(s')\right)\frac{c(s')}{d'(s')}.$$
Note that for any $s \in R_0$ and $a \in \mathit{Act}(s)$ with $y'_a > 0$, any successor $s'$ with $\delta(a)(s') > 0$ has $d'(s') \ge y'_a \delta(a)(s') > 0$, so $s' \in R$, and satisfies $c(s')/d'(s') = 1 - \beta_{s'}/d'(s') \le 1$ (with $c(s')/d'(s') = 0$ if $s' \notin R_0$). Hence every row sum of $P$ is at most $1$.

We claim $\rho(P) < 1$. If $R_0 = \emptyset$, this holds vacuously (switching occurs at $t = 0$ with probability $1$). Otherwise, fix any $s \in R_0$. Since $c(s) > 0$, pick $a_0 \in \mathit{Act}(s)$ with $y'_{a_0} > 0$ and $u_0 \in R$ with $\delta(a_0)(u_0) > 0$. Because $u_0 \in R$, take a shortest directed path $u_0, b_0, u_1, \ldots, b_{m-1}, u_m$ in $R$ with $y'_{b_r} > 0$, $\delta(b_r)(u_{r+1}) > 0$, and $u_m \in T$ ($m \ge 0$). By minimality, $u_0, \ldots, u_{m-1} \in R_0 \setminus T$ are pairwise distinct, so $m \le |R_0|$. If $m \ge 1$, then $u_0, \ldots, u_{m-1} \in R_0$ (so $c(u_r) > 0$), giving $P_{s, u_0} > 0$ and $P_{u_r, u_{r+1}} > 0$ for every $0 \le r \le m - 2$, and hence $(P^m)_{s, u_{m-1}} > 0$ (while for $m = 0$, $(P^0)_{s, s} = 1 > 0$). At the final transition from $u_{m-1}$ (or from $s$ if $m = 0$) to $u_m \in T$, the positive mass going to $u_m$ is multiplied by $c(u_m)/d'(u_m) = 1 - \beta_{u_m}/d'(u_m) < 1$, so that row sum of $P$ is strictly less than $1$. Thus $(P^{m+1}\mathbf{1})_s < 1$ (using $P\mathbf{1} \le \mathbf{1}$). Since $P\mathbf{1} \le \mathbf{1}$ and $m + 1 \le |R_0| + 1$, we get $(P^{|R_0|+1}\mathbf{1})_s \le (P^{m+1}\mathbf{1})_s < 1$ for all $s \in R_0$, so $\|P^{|R_0|+1}\|_\infty < 1$ and $\rho(P) < 1$.

Therefore $(I - P)^{-1} = \sum_{k=0}^\infty P^k$ converges. Next, check that $c^T (I - P) = p_0^T$ on $R_0$: for every $s' \in R_0$, since $y'_a = 0$ for all $a \notin \mathit{Act}(R_0)$,
$$(c^T P)_{s'} = \frac{c(s')}{d'(s')} \sum_{s \in R_0} \sum_{a \in \mathit{Act}(s)} y'_a \delta(a)(s') = \frac{c(s')}{d'(s')} \sum_{a \in A} y'_a \delta(a)(s') = \frac{c(s')}{d'(s')}\bigl(d'(s') - \mathbf{1}_{s_0}(s')\bigr) = c(s') - p_0(s'),$$
using Eq. 1 for $y'$. Hence the expected visit vector $v_s := \sum_{k=0}^\infty \mathbb{P}^\sigma[\tau > k, S_k = s, M_k = 0] = (p_0^T (I - P)^{-1})_s$ equals $c(s)$ for every $s \in R_0$.

Finally, fix any $C \in \mathcal{M}^+$, $s' \in C \cap S$, and $j \in \{1, \ldots, m_C\}$. If $s' \notin R$, then $\beta_{s'} = 0$ so $y^*_{s', N_{C,j}} = 0$, and $s'$ is never reached at $t = 0$ or from $R_0$, so the switching probability is $0$. If $s' \in R$:
- At $t = 0$: $\mathbb{P}^\sigma[\tau = 0, S_0 = s', M_0 = j] = \mathbf{1}_{s_0}(s')\,\beta_{s'} w^*_{C,j} / d'(s')$.
- At $t \ge 1$: since $\{\tau > t-1, S_{t-1} = s, M_{t-1} = 0\} = \{M_0 = \cdots = M_{t-1} = 0, S_{t-1} = s\}$ and $\sigma_n(s, 0)$ acts independently of the past,
$$\sum_{t=1}^\infty \mathbb{P}^\sigma[\tau = t, S_t = s', M_t = j] = \sum_{s \in R_0} v_s \sum_{a \in \mathit{Act}(s)} \frac{y'_a}{c(s)}\,\delta(a)(s')\,\frac{\beta_{s'} w^*_{C,j}}{d'(s')} = \left(\sum_{a \in A} y'_a \delta(a)(s')\right)\frac{\beta_{s'} w^*_{C,j}}{d'(s')}.$$
Summing both parts and applying Eq. 1 for $y'$ gives:
$$\mathbb{P}^\sigma[\tau < \infty, S_\tau = s', M_\tau = j] = \left(\mathbf{1}_{s_0}(s') + \sum_{a \in A} y'_a \delta(a)(s')\right)\frac{\beta_{s'} w^*_{C,j}}{d'(s')} = d'(s') \cdot \frac{\beta_{s'} w^*_{C,j}}{d'(s')} = \beta_{s'} w^*_{C,j} = y^*_{s', N_{C,j}}.$$
Summing over all $C \in \mathcal{M}^+$, $s' \in C \cap S$, and $j \in \{1, \ldots, m_C\}$ gives $\mathbb{P}^\sigma[\tau < \infty] = \sum_{s' \in S} \beta_{s'} = 1$. $\square$

---

## Proof of Theorem 1 (`(multi-quant-conjunctive)`: $\min(2n+2, 2^n+1)$ memory)

Fix any realizable instance of `(multi-quant-conjunctive)` and any $\varepsilon > 0$. By Theorem 7.10, $2^n + 1$ memory elements suffice; we prove that $2n + 2$ memory elements also suffice.

By Theorem 3.1, LP $L$ has a feasible solution, and by Lemma 2 it has a feasible solution $(y, y^*, x^*)$ with support $P^*$ satisfying $m_C \le 2n + 1$ for every $C \in \mathcal{M}^+$. Enumerate the active subsets of each $C \in \mathcal{M}^+$ as $N_{C,1}, \ldots, N_{C,m_C}$, set $K := \max_{C \in \mathcal{M}^+} m_C \le 2n + 1$, and take memory set $M := \{0, 1, \ldots, K\}$ of size $|M| = K + 1 \le 2n + 2$.

Set $R_{\max} := \max(1, \max_{a \in A, i \in [n]} |r(a)_i|)$ and $\eta := \min\bigl(\tfrac{1}{2}, \frac{\varepsilon}{|A| R_{\max}}\bigr) \in (0, 1)$. For each $C \in \mathcal{M}^+$ and $j \in \{1, \ldots, m_C\}$, the normalized flow $z^{(C, N_{C,j})}_a = x^*_{a, N_{C,j}} / \alpha^*_{C, N_{C,j}}$ ($a \in C \cap A$) is a non-negative solution to Eq. 4 on the strongly connected MDP $C$ with $\sum_{a \in C \cap A} z^{(C, N_{C,j})}_a = 1$. By Lemma 5.3 (and its proof, `main.tex` L2372–2404), adding a strictly positive recurrent flow $x'_a$ on $C$ with $\sum_{a \in C \cap A} x'_a \le \frac{\eta}{1-\eta}$ yields a memoryless strategy $\zeta^\eta_{C,j}$ on $C$ whose action frequency vector is almost surely constant and equals:
$$f^{(C,j)}_a = \frac{z^{(C, N_{C,j})}_a + x'_a}{1 + \sum_{b \in C \cap A} x'_b} = (1 - \theta)\, z^{(C, N_{C,j})}_a + \theta\, \frac{x'_a}{\sum_{b \in C \cap A} x'_b}, \qquad \theta := \frac{\sum_{b \in C \cap A} x'_b}{1 + \sum_{b \in C \cap A} x'_b} \in (0, \eta].$$
Hence $|f^{(C,j)}_a - z^{(C, N_{C,j})}_a| = \theta\, \bigl|\frac{x'_a}{\sum x'_b} - z^{(C, N_{C,j})}_a\bigr| \le \theta \le \eta$ for every $a \in C \cap A$. (Because both terms lie in $[0, 1]$, their difference has absolute value at most $1$.)

Define $\sigma = (\sigma_u, \sigma_n, \alpha)$ on $M = \{0, 1, \ldots, K\}$ by using Lemma 3 on memory element $0$, and for each $j \in \{1, \ldots, K\}$:
- Set $\sigma_u(a, s', j)(j) := 1$ (memory slot $j$ is absorbing).
- For each $C \in \mathcal{M}^+$ with $m_C \ge j$ and each $s \in C \cap S$, set $\sigma_n(s, j) := \zeta^\eta_{C,j}(s)$. (Well-defined because distinct MECs are state-disjoint by Lemma 1(3), and closed under all actions in $C \cap A$ so any play entering $C \times \{j\}$ stays in $C \times \{j\}$ forever. For $s \notin \bigcup_{C: m_C \ge j} C$, define $\sigma_n(s, j)$ arbitrarily.)

Clearly $\sigma$ is a stochastic-update strategy with $|M| = K + 1 \le 2n + 2$ memory elements. Conditioned on the event $E_{C,j} := \{\tau < \infty, S_\tau \in C, M_\tau = j\}$ (which has probability $\sum_{s' \in C} y^*_{s', N_{C,j}} = \alpha^*_{C, N_{C,j}} = \alpha_C w^*_{C,j}$ by Lemma 3), the finite prefix before time $\tau$ does not affect the long-run average, so almost surely for every $i \in [n]$:
$$\underline{\mathrm{mp}}(r)_i = \sum_{a \in C \cap A} f^{(C,j)}_a r(a)_i \ge \sum_{a \in C \cap A} z^{(C, N_{C,j})}_a r(a)_i - \sum_{a \in C \cap A} |f^{(C,j)}_a - z^{(C, N_{C,j})}_a|\,|r(a)_i| \ge u^{(C, N_{C,j})}_i - |C \cap A|\,\eta\, R_{\max} \ge u^{(C, N_{C,j})}_i - \varepsilon.$$
Since $\sum_{C \in \mathcal{M}^+, j \le m_C} \mathbb{P}^\sigma[E_{C,j}] = 1$ (Lemma 3(2)):
- **Expectation (`EXP`):** For each $i \in [n]$ (using boundedness of $r$ to integrate over the almost-sure values on each $E_{C,j}$),
  $$\mathbb{E}^\sigma[\underline{\mathrm{mp}}(r)_i] \ge \sum_{(C, j)} \alpha^*_{C, N_{C,j}}\bigl(u^{(C, N_{C,j})}_i - \varepsilon\bigr) = \left(\sum_{a \in A, N} x^*_{a,N} r(a)_i\right) - \varepsilon \ge e_i - \varepsilon.$$
- **Satisfaction (`conjunctive-SAT`):** For each $i \in [n]$ and each $(C, j)$ with $i \in N_{C,j}$, Eq. 6 gives $u^{(C, N_{C,j})}_i \ge v_i$, so $\underline{\mathrm{mp}}(r)_i \ge v_i - \varepsilon$ almost surely on $E_{C,j}$. Therefore:
  $$\mathbb{P}^\sigma[\underline{\mathrm{mp}}(r)_i \ge v_i - \varepsilon] \ge \sum_{(C, j):\, i \in N_{C,j}} \alpha^*_{C, N_{C,j}} = \sum_{a \in A} \sum_{N:\, i \in N} x^*_{a,N} \ge p_i.$$
Thus $\sigma$ is a stochastic-update $\varepsilon$-witness strategy with at most $2n + 2$ memory elements. $\square$

---

## Proof of Theorem 2 (`(multi-quant-conjunctive-joint)`: $\min(2n+3, 2^{n+1}+1)$ memory)

For `(multi-quant-conjunctive-joint)`, the exact LP in `main.tex` §6.3 (L2781–2824) splits each variable by a bit $b \in \{\mathit{yes}, \mathit{no}\}$ (`y_{s,N,b}`, `x_{a,N,b}`) and adds $(\widetilde 6)$ (per-MEC, per-$(N, \mathit{yes})$ commitment $\sum_{a \in C} x_{a,N,\mathit{yes}} r(a)_i \ge \sum_{a \in C} x_{a,N,\mathit{yes}} \widetilde v_i$ for all $i \in [n]$) and $(\widetilde 7)$ (global probability bound $\sum_{a \in A, N \subseteq [n]} x_{a,N,\mathit{yes}} \ge \widetilde p$).

Exactly as in Lemma 1 and Lemma 2:
- Setting $\beta_s := \sum_{N, b} y_{s,N,b}$, $\alpha_C := \sum_{s \in C} \beta_s$, $\alpha_{C,N,b} := \sum_{s \in C} y_{s,N,b}$, and $P := \{(C, N, b) \in \mathcal{M}^+ \times 2^{[n]} \times \{\mathit{yes}, \mathit{no}\} : \alpha_{C,N,b} > 0\}$, the normalized flows $z^{(C,N,b)}_a := x_{a,N,b}/\alpha_{C,N,b}$ automatically preserve Eq. 4, Eq. 6, and $(\widetilde 6)$ (all homogeneous per $(C, N, b)$).
- The coupling LP in $w_{C,N,b} \ge 0$ and **$2n + 1$ non-negative slacks** $t_1, \ldots, t_{2n+1} \ge 0$ consists of: $|\mathcal{M}^+|$ equalities $\sum_{N, b} w_{C,N,b} = 1$, $n$ expectation equalities (Eq. 5), $n$ conjunctive satisfaction equalities (Eq. 7), and $1$ joint satisfaction equality ($(\widetilde 7)$):
  $$\sum_{(C, N, \mathit{yes}) \in P} \alpha_C w_{C, N, \mathit{yes}} - t_{2n+1} = \widetilde p.$$
- A basic feasible solution $(w^*, t^*)$ has support $|P^*| \le |\mathcal{M}^+| + 2n + 1$. Since each $C \in \mathcal{M}^+$ has $m_C := |\{(N, b) : (C, N, b) \in P^*\}| \ge 1$, we get $\sum_{C \in \mathcal{M}^+} (m_C - 1) \le 2n + 1$, hence **$m_C \le 2n + 2$ for every $C \in \mathcal{M}^+$**.
- Reconstructing $y^*_{s,N,b} := \beta_s w^*_{C,N,b}$ and $x^*_{a,N,b} := \alpha_C w^*_{C,N,b} z^{(C,N,b)}_a$ preserves all equations (1)–(7), $(\widetilde 6)$, and $(\widetilde 7)$.
- Applying Lemma 3 (with $(N, b)$ in place of $N$) and Lemma 5.3 with $\eta = \min(\tfrac{1}{2}, \frac{\varepsilon}{|A| R_{\max}})$ yields a stochastic-update strategy with $1 + \max_C m_C \le 2n + 3$ memory elements. On every event $E_{C,j}$ with $b_{C,j} = \mathit{yes}$, $(\widetilde 6)$ guarantees $u^{(C, N_{C,j}, \mathit{yes})}_i \ge \widetilde v_i$ for all $i \in [n]$ simultaneously, so almost surely $\underline{\mathrm{mp}}(r) \ge \widetilde v - \varepsilon\mathbf{1}$ on $E_{C,j}$; hence $\mathbb{P}^\sigma[\underline{\mathrm{mp}}(r) \ge \widetilde v - \varepsilon\mathbf{1}] \ge \sum_{(C,j): b_{C,j}=\mathit{yes}} \alpha^*_{C, N_{C,j}, \mathit{yes}} \ge \widetilde p$ by $(\widetilde 7)$. Combining with Theorem 7.10 gives $\min(2n+3, 2^{n+1}+1)$. $\square$

*(Remark: for $n = 2$, $2n + 3 = 7 < 9 = 2^{n+1} + 1$; for all $n \ge 3$, both bounds are strictly smaller than the paper's exponential bounds, and asymptotically $O(n)$ vs. $\Theta(2^n)$.)*

---

## Proof of Corollary 1 (`NP` membership and `NP`-completeness)

- **`(multi-quant-conjunctive)` $\in \mathsf{NP}$:** Compute $\mathsf{MEC}$ in polynomial time (Remark `\ref{rem:endcomp}`; note $|\mathsf{MEC}| \le |S|$ by Lemma 1(3)). A certificate is a subset $P^* \subseteq \mathsf{MEC} \times 2^{[n]}$ of size $|P^*| \le |\mathsf{MEC}| + 2n \le |S| + 2n$. Each pair $(C, N)$ takes $O(\log|S| + n)$ bits, so the certificate size is $O((|S| + n)(\log|S| + n))$, polynomial in the input size. Given $P^*$, the verifier restricts LP $L$ to variables $y_a$ ($a \in A$), $y_{s,N}$ ($s \in C, (C, N) \in P^*$), and $x_{a,N}$ ($a \in C, (C, N) \in P^*$), setting all other $y_{s,N}, x_{a,N}$ to $0$, and checks feasibility in polynomial time via standard linear programming (`Schrijver 1986`).
  - *Completeness (Yes $\implies$ accepting certificate):* If realizable, LP $L$ is feasible (Theorem 3.1), so Lemma 2 gives a feasible solution $(y, y^*, x^*)$ supported on some $P^*$ with $|P^*| \le |\mathcal{M}^+| + 2n \le |\mathsf{MEC}| + 2n$ and $x^*_{a,N} = 0$ for $a \notin C$ (Lemma 1(2)–(3)); this satisfies the restricted LP.
  - *Soundness (accepting certificate $\implies$ Yes):* Extending a feasible solution of the restricted LP by zeros yields a feasible solution of full LP $L$, hence realizability by Theorem 3.1.
- **`(multi-quant-conjunctive-joint)` $\in \mathsf{NP}$ and $\mathsf{NP}$-complete:** Same proof using a certificate $P^* \subseteq \mathsf{MEC} \times 2^{[n]} \times \{\mathit{yes}, \mathit{no}\}$ of size $|P^*| \le |\mathsf{MEC}| + 2n + 1 \le |S| + 2n + 1$ for the LP in §6.3. Combined with Theorem 6.4 (`NP`-hardness), `(multi-quant-conjunctive-joint)` is **$\mathsf{NP}$-complete**. $\square$

---

## Computational Verification (`verify.py`)

`verify.py` (pure-integer exact rational arithmetic `(num, den)` with doubling-subtraction `int_divmod`, zero floating-point operations, `AST_SELF_AUDIT=PASS`) performs an exact BFS/Carathéodory nullspace-elimination reduction verifying:
- `c1` (`n=3`, 1 MEC, 8 active subsets) $\to$ 6 active pairs, $\max m_C = 6 \le 7$, memory $7 \le 8$;
- `c2` (`n=4`, 1 MEC, 16 active subsets) $\to$ 8 active pairs, $\max m_C = 8 \le 9$, memory $9 \le 10$;
- `c3` (`n=3`, 2 MECs, 16 active pairs) $\to$ 4 active pairs ($\le 8$), $\max m_C = 2 \le 7$, memory $3 \le 8$;
- `c4_cj` (conjunctive-joint, `n=3`, 1 MEC, 16 active $(N, b)$ pairs) $\to$ 8 active pairs, $\max m_C = 8 \le 8$, memory $9 \le 9$;
- `c5_cj` (conjunctive-joint, `n=3`, 2 MECs, 32 active triples) $\to$ 5 active triples ($\le 9$), $\max m_C = 3 \le 8$, memory $4 \le 9$;
- `mem_lt_exp_3to20`: $2n + 2 < 2^n + 1$ and $2n + 3 < 2^{n+1} + 1$ for all $3 \le n \le 20$;
- `transient_eq`: exact rational check of Eq. 1, $v^T(I - Q) = q_0^T$, and switching probability identities on a 4-state, 2-MEC MDP with a transient cycle.

Exact output:
```
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=5052 | LMCS3757_OK c1=(8, 6, 6, 7) c2=(16, 8, 8, 9) c3=(16, 4, 2, 3) c4_cj=(16, 8, 8, 9) c5_cj=(32, 5, 3, 4) mem_lt_exp_3to20=PASS transient_eq=PASS
```
