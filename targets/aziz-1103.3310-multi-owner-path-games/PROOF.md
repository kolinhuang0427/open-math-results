# Complete Proof: Intractability of Multi-Owner Path Coalitional Games (`arXiv:1103.3310v2` L677)

We resolve the multi-owner open question of Aziz and Sørensen (`arXiv:1103.3310v2`, `intercept.tex` L677) completely in the negative for all four variants (`EPCG`, `VPCG`, `EPCG^D`, `VPCG^D`) and their cost-based generalizations (`C-EPCG`, `C-VPCG`, `C-EPCG^D`, `C-VPCG^D`).

---

## 1. Model and Exact Definitions

Let $G = (V \cup \{s, t\}, E)$ be a finite graph (undirected or directed; $s \neq t$ are distinct terminals) and let $N$ be a finite set of players.

- **Multi-edge ownership ($\omega : E \to N$ surjective):** For $S \subseteq N$, let $E(S) = \{e \in E : \omega(e) \in S\}$.
  - **Multi-owner `EPCG`:** $(N, v)$ with $v(S) = 1$ iff $(V \cup \{s, t\}, E(S))$ contains an $s$-$t$ path, else $0$.
  - **Multi-owner `EPCG^D`:** $(N, v^D)$ with $v^D(S) = 1 - v(N \setminus S)$, i.e., $v^D(S) = 1$ iff $E(S)$ intersects every $s$-$t$ path (an $s$-$t$ edge cut).
- **Multi-vertex ownership ($\omega : V \to N$ surjective; $s, t$ unowned):** For $S \subseteq N$, let $V(S) = \{u \in V : \omega(u) \in S\}$.
  - **Multi-owner `VPCG`:** $(N, v)$ with $v(S) = 1$ iff $G[V(S) \cup \{s, t\}]$ contains an $s$-$t$ path, else $0$.
  - **Multi-owner `VPCG^D`:** $(N, v^D)$ with $v^D(S) = 1 - v(N \setminus S)$, i.e., $v^D(S) = 1$ iff $V(S)$ intersects every $s$-$t$ path (an $s$-$t$ vertex cut).

All four games are monotonic simple games. In all our constructions below, $v(\varnothing) = 0$, $v(N) = 1$, $v(\{i\}) = 0$ for every $i \in N$ (so the nucleolus uniquely exists by Schmeidler 1969, cited in `1103.3310v2` L238), and no player is a vetoer ($v(N \setminus \{i\}) = 1$ for all $i \in N$), so the core is empty and the least-core parameter satisfies $\epsilon^* > 0$.

For any simple game $(N, v)$ with $v(\varnothing) = 0$, $v(N) = 1$, let $\mathcal{W} = \{S \subseteq N : v(S) = 1\}$ be its winning coalitions and $\mathcal{W}_{\min} \subseteq \mathcal{W}$ its minimal winning coalitions. In Eq. (`\ref{LC-LP}`) of `1103.3310v2` (L219–229):
$$\epsilon^*(N, v) = \min_{\substack{x \ge 0,\; \sum_{i \in N} x_i = 1}} \max_{S \in \mathcal{W}_{\min}} (1 - x(S)) = 1 - \lambda^*(N, v),$$
where
$$\lambda^*(N, v) := \max_{\substack{x \ge 0,\; \sum_{i \in N} x_i = 1}} \min_{S \in \mathcal{W}_{\min}} x(S).$$
(For losing coalitions $S \notin \mathcal{W}$, $x(S) \ge 0 \ge 0 - \epsilon$ holds automatically whenever $x \ge 0$ and $\epsilon \ge 0$.)

**Remark (Pre-least-core equivalence).** Dropping the constraint $x_i \ge 0$ does not change $\lambda^*(N, v)$ or the set of optimal payoffs when $(N, v)$ is a monotonic simple game with no vetoer. Indeed, suppose $x \in \mathbb{R}^{|N|}$ has $\sum_{i \in N} x_i = 1$ and $N^- = \{i : x_i < 0\} \neq \varnothing$. Set $t = \sum_{i \in N^-} (-x_i) > 0$, $N^+ = N \setminus N^-$, so $\sum_{i \in N^+} x_i = 1 + t$. Define $x'_i = x_i / (1 + t)$ for $i \in N^+$ and $x'_i = 0$ for $i \in N^-$. Then $x' \ge 0$ and $\sum_{i \in N} x'_i = 1$. Let $S_0 \in \mathcal{W}$ minimize $x(S \cap N^+)$ over all winning coalitions $S \in \mathcal{W}$. Because $v(S_0) = 1$, monotonicity gives $v(S_0 \cup N^-) = 1$, with
$$x(S_0 \cup N^-) = x(S_0 \cap N^+) - t.$$
Observe that $x(S_0 \cap N^+) < 1 + t$: otherwise every winning coalition $S$ satisfies $x(S \cap N^+) = 1 + t$, meaning no winning coalition avoids any player $j$ with $x_j > 0$, making $j$ a vetoer (contradiction, since $\sum_{i \in N^+} x_i = 1 + t > 0$ implies such a $j$ exists). Therefore,
$$x'(S_0) - x(S_0 \cup N^-) = \frac{x(S_0 \cap N^+)}{1 + t} - x(S_0 \cap N^+) + t = t\left(1 - \frac{x(S_0 \cap N^+)}{1 + t}\right) > 0.$$
Since for every $S \in \mathcal{W}$, $x'(S) = x(S \cap N^+)/(1+t) \ge x(S_0 \cap N^+)/(1+t) = x'(S_0)$, we obtain $\min_{S \in \mathcal{W}} x(S) \le x(S_0 \cup N^-) < x'(S_0) = \min_{S \in \mathcal{W}} x'(S)$. Hence every optimal solution of the unrestricted pre-least-core LP automatically satisfies $x_i \ge 0$ for all $i \in N$ (and since $\epsilon^* = 1 - \lambda^* > 0$, also $e(x^*, S) = x^*(S) \ge 0 > -\epsilon^*$ for all losing $S$).

**Dual of $\lambda^*(N, v)$.** By LP strong duality (finite LP over $p \in \Delta(\mathcal{W}_{\min})$):
$$\lambda^*(N, v) = \min_{p \in \Delta(\mathcal{W}_{\min})} \max_{i \in N} \Pr_{S \sim p}[i \in S]. \tag{1}$$
Note also that the dual LP has $|N| + 1$ nontrivial constraints ($\sum_S p_S = 1$ and $\sum_{S \ni i} p_S \le \lambda$ for each $i \in N$) plus $p_S \ge 0$, so by Carathéodory's theorem / basic feasible solutions, the optimum is attained by a rational distribution $p^*$ supported on at most $|N| + 1$ minimal winning coalitions, with bit-length polynomial in $|N|$ (by Cramer's rule and Hadamard's bound on a $(|N|+1) \times (|N|+1)$ matrix with entries in $\{0, 1, -1\}$).

---

## 2. Core Reduction Lemma (Abstract Simple Game)

Let $\phi$ be a `3-SAT` instance on Boolean variables $x_1, \dots, x_n$ ($n \ge 1$) and clauses $C_1, \dots, C_m$ ($m \ge 1$), where each clause $C_j$ is a disjunction of $3$ distinct literals on $3$ distinct variables (non-trivial clauses; unit/2-literal clauses can be handled by padding/duplicating a literal — using edge/vertex subdivision in `EPCG^D`/`VPCG^D` to preserve bipartiteness when needed — and tautological clauses containing both $x_i$ and $\bar{x}_i$ are eliminated in polynomial time).

Introduce a fresh selector variable $y$, and define the player set
$$N_\phi = \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n, y, \bar{y}\}, \qquad |N_\phi| = 2(n + 1).$$
Define the monotone simple game $(N_\phi, v_\phi)$ by declaring $S \subseteq N_\phi$ winning ($v_\phi(S) = 1$) if and only if:
1. $S \cap \{x_i, \bar{x}_i\} \neq \varnothing$ for every $i \in \{1, \dots, n\}$;
2. $S \cap \{y, \bar{y}\} \neq \varnothing$; and
3. $S \cap (C_j \cup \{y\}) \neq \varnothing$ for every $j \in \{1, \dots, m\}$ (identifying each clause $C_j$ with its set of $3$ literal players).

### Lemma 1 (Exact Least-Core Threshold Characterization)
For $(N_\phi, v_\phi)$:
1. $v_\phi(\varnothing) = 0$, $v_\phi(\{a\}) = 0$ for all $a \in N_\phi$, $v_\phi(N_\phi) = 1$, and no player is a vetoer ($v_\phi(N_\phi \setminus \{a\}) = 1$ for all $a \in N_\phi$).
2. $\lambda^*(N_\phi, v_\phi) \ge 1/2$ always (equivalently $\epsilon^*(N_\phi, v_\phi) \le 1/2$).
3. $\phi$ is satisfiable $\iff \lambda^*(N_\phi, v_\phi) = 1/2 \iff \epsilon^*(N_\phi, v_\phi) = 1/2$.

**Proof.**
1. Clearly $v_\phi(\varnothing) = 0$ and $v_\phi(N_\phi) = 1$. Since $n \ge 1$, every winning coalition contains at least one player from $\{x_1, \bar{x}_1\}$ and one from $\{y, \bar{y}\}$, so $|S| \ge 2$ for every $S \in \mathcal{W}$, hence $v_\phi(\{a\}) = 0$ for all $a$. For non-veto:
   - Removing $a \in \{x_i, \bar{x}_i\}$ leaves the opposite literal $\bar{a}$, plus $y$ (which satisfies condition 2 and all clauses in condition 3), so $v_\phi(N_\phi \setminus \{a\}) = 1$.
   - Removing $\bar{y}$ leaves $y$ (satisfying conditions 2 and 3) and all $x_i, \bar{x}_i$.
   - Removing $y$ leaves $\bar{y}$ (satisfying condition 2), all $x_i, \bar{x}_i$ (satisfying condition 1), and all literals in each nonempty $C_j$ (satisfying condition 3).
2. Consider the uniform payoff vector $x_0(a) = \frac{1}{2(n+1)}$ for all $a \in N_\phi$. Clearly $x_0 \ge 0$ and $\sum_{a \in N_\phi} x_0(a) = 1$. Every winning coalition $S$ intersects all $n+1$ pairwise disjoint pairs $\{x_1, \bar{x}_1\}, \dots, \{x_n, \bar{x}_n\}, \{y, \bar{y}\}$, so $|S| \ge n+1$, and thus $x_0(S) \ge \frac{n+1}{2(n+1)} = \frac{1}{2}$. Hence $\lambda^*(N_\phi, v_\phi) \ge 1/2$ and $\epsilon^*(N_\phi, v_\phi) \le 1/2$.
3. **($\Rightarrow$)** Suppose $\alpha : \{x_1, \dots, x_n\} \to \{0, 1\}$ satisfies $\phi$. Define two coalitions:
   - $S_1 = \{\bar{y}\} \cup \{x_i : \alpha(x_i) = 1\} \cup \{\bar{x}_i : \alpha(x_i) = 0\}$;
   - $S_2 = \{y\} \cup \{x_i : \alpha(x_i) = 0\} \cup \{\bar{x}_i : \alpha(x_i) = 1\}$.
   Both $S_1$ and $S_2$ are winning: $S_1$ satisfies (1)–(2) and hits a true literal in each $C_j$ (since $\alpha \models \phi$); $S_2$ satisfies (1)–(2) and hits $y \in C_j \cup \{y\}$ for every $j$. Moreover $S_1 \cap S_2 = \varnothing$ and $S_1 \cup S_2 = N_\phi$. Setting $p(S_1) = p(S_2) = 1/2$ in the dual LP (1) gives $\Pr_{S \sim p}[a \in S] = 1/2$ for every $a \in N_\phi$. (Even if $S_1$ or $S_2$ is replaced by a minimal winning subset $S'_r \subseteq S_r$, every probability can only decrease.) By weak duality, $\lambda^*(N_\phi, v_\phi) \le 1/2$. Combined with (2), $\lambda^*(N_\phi, v_\phi) = 1/2$ and $\epsilon^*(N_\phi, v_\phi) = 1/2$.

   **($\Leftarrow$)** Suppose $\lambda^*(N_\phi, v_\phi) = 1/2$. By strong duality (1), there exists a probability distribution $p$ over winning coalitions $\mathcal{W}$ such that $\Pr_{S \sim p}[a \in S] \le 1/2$ for every $a \in N_\phi$. For each pair $\{w, \bar{w}\}$ with $w \in \{x_1, \dots, x_n, y\}$, condition (1)–(2) gives $\mathbf{1}[w \in S] + \mathbf{1}[\bar{w} \in S] \ge 1$ for every $S \in \mathcal{W}$. Taking expectations under $p$:
   $$1 \le \Pr[w \in S] + \Pr[\bar{w} \in S] \le \frac{1}{2} + \frac{1}{2} = 1.$$
   Therefore, equality holds throughout: $\Pr[w \in S] = \Pr[\bar{w} \in S] = 1/2$, and every $S \in \operatorname{supp}(p)$ satisfies $|S \cap \{w, \bar{w}\}| = 1$. Since $\Pr[\bar{y} \in S] = 1/2 > 0$, there exists a winning coalition $S^* \in \operatorname{supp}(p)$ containing $\bar{y}$. Then $y \notin S^*$, and for each $i \in \{1, \dots, n\}$ exactly one of $x_i, \bar{x}_i$ lies in $S^*$. Define $\alpha(x_i) = 1$ iff $x_i \in S^*$. For every clause $C_j$, condition (3) gives $S^* \cap (C_j \cup \{y\}) \neq \varnothing$; since $y \notin S^*$, some literal $\ell \in C_j$ belongs to $S^*$, so $\alpha(\ell) = 1$ and $\alpha$ satisfies $C_j$. Hence $\phi$ is satisfiable. $\square$

### Lemma 2 (Bypass Gadget — Forcing Every Least-Core Payoff to Encode $\lambda^*$)
Let $(N, v)$ be any monotonic simple game with $v(\varnothing) = 0$, $v(N) = 1$, $v(\{i\}) = 0$ for all $i \in N$, and no vetoer (so $0 < \lambda^*(N, v) < 1$). Let $z_1, z_2 \notin N$ be two fresh players, and define $(N', v')$ on $N' = N \cup \{z_1, z_2\}$ by
$$v'(S) = 1 \iff \{z_1, z_2\} \subseteq S \;\text{ or }\; v(S \cap N) = 1.$$
Then:
1. $(N', v')$ is a monotonic simple game with $v'(\varnothing) = 0$, $v'(N') = 1$, $v'(\{i\}) = 0$ for all $i \in N'$, and no vetoer (hence empty core, $\epsilon^* > 0$, unique nucleolus lying in the least core, and pre-least-core = least-core).
2. $\lambda^*(N', v') = \dfrac{\lambda^*(N, v)}{1 + \lambda^*(N, v)}$ and $\epsilon^*(N', v') = \dfrac{1}{1 + \lambda^*(N, v)}$.
3. **Every** least-core payoff vector $x^*$ of $(N', v')$ satisfies
   $$x^*_{z_1} + x^*_{z_2} = \frac{\lambda^*(N, v)}{1 + \lambda^*(N, v)}.$$

**Proof.**
1. Immediate from the definition: $\{z_1, z_2\}$ has size $2$, so all singletons lose; removing $z_1$ or $z_2$ leaves $N$ winning; removing $a \in N$ leaves $\{z_1, z_2\}$ winning.
2. & 3. Write $\lambda_0 = \lambda^*(N, v) \in (0, 1)$. For any $x \ge 0$ with $\sum_{i \in N'} x_i = 1$, set $s = x_{z_1} + x_{z_2} \in [0, 1]$, so $\sum_{i \in N} x_i = 1 - s$. The minimal winning coalitions of $(N', v')$ are $\{z_1, z_2\}$ together with $\mathcal{W}_{\min}(N, v)$. Therefore:
$$\min_{S \in \mathcal{W}_{\min}(N', v')} x(S) = \min\!\left(s,\; \min_{S \in \mathcal{W}_{\min}(N, v)} x(S)\right) \le \min\!\big(s,\; (1 - s)\lambda_0\big),$$
where the inequality holds by homogeneity of $\min_S x(S)$ in $x|_N$ (if $s = 1$, both sides are $0$; if $s < 1$, apply the definition of $\lambda_0$ to $x|_N / (1 - s)$). Now $f(s) = s$ is strictly increasing and $g(s) = (1 - s)\lambda_0$ is strictly decreasing on $[0, 1]$ (since $\lambda_0 > 0$). Their unique intersection is $s^* = \frac{\lambda_0}{1 + \lambda_0} \in (0, 1/2)$, so $\min(s, (1 - s)\lambda_0) \le s^*$ with equality **if and only if** $s = s^*$. Equality is attained by setting $x_{z_1} = s^*$, $x_{z_2} = 0$, and $x|_N = (1 - s^*)\hat{x}$ for any optimal least-core payoff $\hat{x}$ of $(N, v)$. Hence $\lambda^*(N', v') = s^*$, $\epsilon^*(N', v') = 1 - s^* = \frac{1}{1 + \lambda_0}$, and every least-core payoff $x^*$ satisfies $x^*_{z_1} + x^*_{z_2} = s^*$. $\square$

Applying Lemma 2 to $(N_\phi, v_\phi)$ yields $(N'_\phi, v'_\phi)$ with:
- $\phi$ satisfiable $\iff \lambda^*(N'_\phi, v'_\phi) = 1/3 \iff \epsilon^*(N'_\phi, v'_\phi) = 2/3 \iff x^*_{z_1} + x^*_{z_2} = 1/3$ (for every least-core payoff $x^*$, and in particular for the nucleolus $\nu^*$);
- $\phi$ unsatisfiable $\iff \lambda^*(N'_\phi, v'_\phi) > 1/3 \iff \epsilon^*(N'_\phi, v'_\phi) < 2/3 \iff x^*_{z_1} + x^*_{z_2} > 1/3$ (strictly).

### Lemma 3 (Junction-Padded Variant for `VPCG`)
Let $(N_\phi, v_\phi)$ be as above, and let $k \ge 0$ be any integer. Add $2k$ fresh junction players $P = \{p_1^{(0)}, p_1^{(1)}, \dots, p_k^{(0)}, p_k^{(1)}\}$, set $\widetilde{N}_\phi = N_\phi \cup P$, and define $\widetilde{v}_\phi(S) = 1$ iff $v_\phi(S \cap N_\phi) = 1$ AND $S \cap \{p_r^{(0)}, p_r^{(1)}\} \neq \varnothing$ for every $r \in \{1, \dots, k\}$. Then:
1. $v(\varnothing) = 0$, $v(\{a\}) = 0$ for all $a \in \widetilde{N}_\phi$, $v(\widetilde{N}_\phi) = 1$, and no player is a vetoer.
2. $\lambda^*(\widetilde{N}_\phi, \widetilde{v}_\phi) \ge 1/2$ always (uniform payoff $x_0(a) = \frac{1}{2(n+1+k)}$ hits $n+1+k$ pairwise disjoint required pairs).
3. $\phi$ is satisfiable $\iff \lambda^*(\widetilde{N}_\phi, \widetilde{v}_\phi) = 1/2 \iff \epsilon^*(\widetilde{N}_\phi, \widetilde{v}_\phi) = 1/2$.

**Proof.** Identical to Lemma 1: for ($\Rightarrow$), put all $p_r^{(0)}$ into $S_1$ and all $p_r^{(1)}$ into $S_2$, keeping $S_1 \cap S_2 = \varnothing$ and $S_1 \cup S_2 = \widetilde{N}_\phi$. For ($\Leftarrow$), restricting any winning coalition $S \in \operatorname{supp}(p)$ to $N_\phi$ preserves conditions (1)–(3) and $\Pr[a \in S] \le 1/2$ for all $a \in N_\phi$, so the exact same argument produces a satisfying assignment $\alpha$ for $\phi$. $\square$

### Lemma 4 ($\epsilon$-Core Verification Game)
For a `3-SAT` instance $\phi$ on $n \ge 2$ variables $x_1, \dots, x_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$ (each of $3$ distinct literals on $3$ distinct variables), set $L_\phi = \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$ ($|L_\phi| = 2n$) and define $v^{\mathrm{ver}}_\phi(S) = 1$ iff $S \cap \{x_i, \bar{x}_i\} \neq \varnothing$ for all $i \in \{1, \dots, n\}$ and $S \cap C_j \neq \varnothing$ for all $j \in \{1, \dots, m\}$. Then:
1. $v^{\mathrm{ver}}_\phi(\varnothing) = 0$, $v^{\mathrm{ver}}_\phi(\{a\}) = 0$ for all $a$, $v^{\mathrm{ver}}_\phi(L_\phi) = 1$, and no player is a vetoer (each clause has $3$ distinct literals).
2. $\min\{|S| : v^{\mathrm{ver}}_\phi(S) = 1\} = n$ if $\phi$ is satisfiable, and $\ge n + 1$ if $\phi$ is unsatisfiable.
3. Let $x_{\mathrm{ver}}(a) = \frac{1}{2n}$ for all $a \in L_\phi$ and $\epsilon_{\mathrm{ver}} = \frac{n - 1}{2n} > 0$. Then $x_{\mathrm{ver}}$ lies in the $\epsilon_{\mathrm{ver}}$-core of $(L_\phi, v^{\mathrm{ver}}_\phi)$ iff $\phi$ is **unsatisfiable**.

**Proof.** Every winning coalition contains at least one player from each disjoint pair $\{x_i, \bar{x}_i\}$, so $|S| \ge n$. Equality $|S| = n$ holds iff $|S \cap \{x_i, \bar{x}_i\}| = 1$ for all $i$ (defining $\alpha(x_i) = 1 \iff x_i \in S$) and $S \cap C_j \neq \varnothing$ for all $j$ (meaning $\alpha \models C_j$). Thus $\min_{S \in \mathcal{W}} x_{\mathrm{ver}}(S) \ge \frac{n+1}{2n} = 1 - \epsilon_{\mathrm{ver}}$ iff $\phi$ is unsatisfiable. (Adding junction players $P$ with $x_{\mathrm{ver}}(p) = 0$ for all $p \in P$ preserves the exact same equivalence for `VPCG`.) $\square$

---

## 3. Graph Realizations for All Four Variants

All graphs below are constructed in $O(n + m)$ time, are **simple, connected, undirected, and bipartite** (and orienting every edge from $s$ toward $t$ produces a **DAG** with the exact same $s$-$t$ paths, $s$-$t$ cuts, and characteristic functions). Moreover, the realizations for `EPCG`, `EPCG^D`, and `VPCG^D` are **planar two-terminal series-parallel** graphs.

### 3.1 Multi-edge `EPCG` (Simple, Bipartite, Planar, Series-Parallel)
- **For $(N_\phi, v_\phi)$:** Create junction vertices $u_0, u_1, \dots, u_{n+1} = v_0, v_1, \dots, v_m$ with $s = u_0$, $t = v_m$.
  - For $i = 1, \dots, n$, connect $u_{i-1}$ to $u_i$ by two parallel $2$-edge paths $u_{i-1} - a_i - u_i$ (both edges owned by $x_i$) and $u_{i-1} - \bar{a}_i - u_i$ (both edges owned by $\bar{x}_i$).
  - Between $u_n$ and $u_{n+1}$, add two parallel $2$-edge paths owned by $y$ and $\bar{y}$.
  - For $j = 1, \dots, m$, connect $v_{j-1}$ to $v_j$ by four parallel $2$-edge paths $v_{j-1} - b_{j,\ell} - v_j$ (both edges owned by $\ell$), one for each $\ell \in C_j \cup \{y\}$.
  - **Correctness:** Every junction vertex $u_0, \dots, u_{n+1}, v_1, \dots, v_m$ is a cut vertex separating $s$ from $t$ in series, so a subset $E(S)$ contains an $s$-$t$ path iff $S$ contains at least one branch owner in each variable gadget ($i=1,\dots,n$), in the $y$-gadget, and in each clause gadget ($j=1,\dots,m$). Thus the multi-edge `EPCG` equals $(N_\phi, v_\phi)$ identically!
  - **Properties:** No parallel edges or self-loops (every branch has length $2$); all junctions lie at even distance from $s$ and all internal branch vertices at odd distance, so it is bipartite; it is a series composition of parallel compositions of $2$-edge paths, hence two-terminal series-parallel (and planar).
- **For $(N'_\phi, v'_\phi)$:** Add one fresh vertex $w_z$ and the $2$-edge bypass path $s - w_z - t$ with edge $(s, w_z)$ owned by $z_1$ and edge $(w_z, t)$ owned by $z_2$. Still simple, bipartite, planar, and two-terminal series-parallel (parallel composition with a $2$-edge path); characteristic function equals $(N'_\phi, v'_\phi)$ identically.
- **For $(L_\phi, v^{\mathrm{ver}}_\phi)$:** Omit the $y$-gadget and omit the $y$-branch in each clause gadget (3 branches per clause). Characteristic function equals $(L_\phi, v^{\mathrm{ver}}_\phi)$ identically.

### 3.2 Multi-edge `EPCG^D` (Simple, Bipartite, Planar, Series-Parallel)
Recall that $S \subseteq N$ is winning in `EPCG^D` iff $E(S)$ intersects every $s$-$t$ path.
- **For $(N_\phi, v_\phi)$:** Take terminals $s, t$ and connect them in **parallel** by:
  - For each $w \in \{x_1, \dots, x_n, y\}$, a $2$-edge path $s - a_w - t$ with edges owned by $w$ and $\bar{w}$.
  - For each clause $C_j = \{\ell_1, \ell_2, \ell_3\}$, a $4$-edge path $s - c_{j,1} - c_{j,2} - c_{j,3} - t$ with edges owned in order by $\ell_1, \ell_2, \ell_3, y$.
  - **Correctness:** An edge set $E(S)$ disconnects $s$ and $t$ iff it contains at least one edge from every parallel path, i.e., $S$ hits $\{x_i, \bar{x}_i\}$ for all $i$, $\{y, \bar{y}\}$, and $C_j \cup \{y\}$ for all $j$. Thus the game equals $(N_\phi, v_\phi)$ identically!
  - **Properties:** Every parallel path has even length ($2$ or $4$), so the graph is simple, connected, bipartite ($s$ and $t$ both even), planar, and two-terminal series-parallel.
- **For $(N'_\phi, v'_\phi)$:** Add a new source $s'$ and connect $s'$ to $s$ by two parallel $2$-edge paths $s' - a_{z_1} - s$ (both edges owned by $z_1$) and $s' - a_{z_2} - s$ (both edges owned by $z_2$). An edge set $E(S)$ disconnects $s'$ from $t$ iff either it disconnects $s'$ from $s$ ($\{z_1, z_2\} \subseteq S$) or it disconnects $s$ from $t$ ($v_\phi(S \cap N_\phi) = 1$). Still simple, connected, bipartite ($s'$ and $s$ both even), planar, and two-terminal series-parallel (series composition with terminals $(s', t)$).
- **For $(L_\phi, v^{\mathrm{ver}}_\phi)$:** Omit the $y$-path and replace each $4$-edge clause path by a $3$-edge path (all parallel paths have length $2$ or $3$; subdivide each edge once into a $2$-edge path of the same owner to maintain bipartiteness — lengths $4$ and $6$, both even!). Characteristic function equals $(L_\phi, v^{\mathrm{ver}}_\phi)$ identically.

### 3.3 Multi-vertex `VPCG^D` (Simple, Bipartite, Planar, Series-Parallel)
Recall that $s, t$ are unowned, $\omega : V \to N$, and $S \subseteq N$ is winning in `VPCG^D` iff $V(S)$ intersects every $s$-$t$ path.
- **For $(N_\phi, v_\phi)$:** Place in **parallel** between $s$ and $t$:
  - For each $w \in \{x_1, \dots, x_n, y\}$, a $3$-edge path $s - u_w - u_{\bar{w}} - t$ with internal vertices owned by $w$ and $\bar{w}$.
  - For each clause $C_j = \{\ell_1, \ell_2, \ell_3\}$, a $5$-edge path $s - c_{j,1} - c_{j,2} - c_{j,3} - c_{j,4} - t$ with internal vertices owned by $\ell_1, \ell_2, \ell_3, y$.
  - Every vertex in $V$ is owned by a player in $N_\phi$. A subset $V(S)$ separates $s$ from $t$ iff it contains at least one internal vertex from every parallel path, giving $(N_\phi, v_\phi)$ identically! Every $s$-$t$ path has odd length ($3$ or $5$), so the graph is simple, connected, bipartite, planar, and two-terminal series-parallel.
- **For $(N'_\phi, v'_\phi)$:** Create **two disjoint copies** $H_1, H_2$ of the above graph (using the same player set $N_\phi$ for internal vertices, with $H_r$ having start vertex $w_{z_r}$ owned by $z_r$ and end vertex $t$, for $r \in \{1, 2\}$), and add edges $(s, w_{z_1})$ and $(s, w_{z_2})$.
  - **Correctness:** An $s$-$t$ path enters either $H_1$ through $w_{z_1}$ or $H_2$ through $w_{z_2}$. Thus $V(S)$ disconnects $s$ and $t$ iff for each $r \in \{1, 2\}$, either $z_r \in S$ or $S \cap N_\phi$ hits every parallel path of $H_r$ (i.e., $v_\phi(S \cap N_\phi) = 1$). Equivalently, $\{z_1, z_2\} \subseteq S$ OR $v_\phi(S \cap N_\phi) = 1$ — exactly $(N'_\phi, v'_\phi)$!
  - **Properties:** Parallel composition of two series compositions $(s - w_{z_r}) \cdot H_r$, hence simple, connected, planar, two-terminal series-parallel, and bipartite ($s$ at depth $0$, $w_{z_r}$ at depth $1$, internal paths of length $3$ or $5$ ending at $t$ at depth $4$ or $6$, both even!).
- **For $(L_\phi, v^{\mathrm{ver}}_\phi)$:** Omit the $y$-path and use $4$-edge clause paths $s - c_{j,1} - c_{j,2} - c_{j,3} - t$. To preserve bipartiteness (variable paths length $3$, clause paths length $4$), duplicate one vertex owner on each variable path ($s - u_w - u_{\bar{w}} - u'_w - t$, length $4$, same owner set $\{w, \bar{w}\}$). Characteristic function equals $(L_\phi, v^{\mathrm{ver}}_\phi)$ identically.

### 3.4 Multi-vertex `VPCG` (Simple, Bipartite)
Recall that $s, t$ are unowned, $\omega : V \to N$, and $S \subseteq N$ is winning in `VPCG` iff $G[V(S) \cup \{s, t\}]$ contains an $s$-$t$ path.
- **For $(\widetilde{N}_\phi, \widetilde{v}_\phi)$ with $k = n + m$:**
  - Arrange $n + m + 1$ gadget layers $B_1, \dots, B_{n+m+1}$: $B_1, \dots, B_n$ have two vertices owned by $x_i, \bar{x}_i$; $B_{n+1}$ has two vertices owned by $y, \bar{y}$; $B_{n+1+j}$ ($1 \le j \le m$) has four vertices owned by the players in $C_j \cup \{y\}$.
  - Between consecutive layers $B_r$ and $B_{r+1}$ ($r = 1, \dots, k$), insert a $2$-vertex junction layer $J_r = \{q_r^{(0)}, q_r^{(1)}\}$ owned by fresh players $p_r^{(0)}, p_r^{(1)}$.
  - Add complete bipartite connections between $s$ and $B_1$, between $B_r$ and $J_r$, between $J_r$ and $B_{r+1}$ (for $r = 1, \dots, k$), and between $B_{n+m+1}$ and $t$.
  - **Correctness:** Every layer $B_r$ ($1 \le r \le n+m+1$) and every junction layer $J_r$ ($1 \le r \le k$) separates $s$ from $t$, so any $s$-$t$ path in $G[V(S) \cup \{s, t\}]$ guarantees that $S$ hits every $B_r$ and every $J_r$, i.e., $\widetilde{v}_\phi(S) = 1$. Conversely, if $\widetilde{v}_\phi(S) = 1$, picking one vertex of $V(S)$ from each $B_r$ and each $J_r$ in sequence forms a valid $s$-$t$ path in $G[V(S) \cup \{s, t\}]$ (since consecutive layers are completely connected). Hence the multi-vertex `VPCG` equals $(\widetilde{N}_\phi, \widetilde{v}_\phi)$ identically!
  - **Properties:** Simple, connected, undirected, and bipartite ($s$ at depth $0$, $B_r$ at odd depths $2r - 1$, $J_r$ at even depths $2r$, $t$ at even depth $2(n+m+1)$).
- **For the bypass extension of $(\widetilde{N}_\phi, \widetilde{v}_\phi)$ (Lemma 2):** Add the $4$-edge bypass path $s - w_{z_1} - w_{z_2} - w'_{z_1} - t$ with $w_{z_1}, w'_{z_1}$ owned by $z_1$ and $w_{z_2}$ owned by $z_2$. Still simple, connected, and bipartite (bypass length $4$ is even, matching depth of $t$); equals Lemma 2 applied to $(\widetilde{N}_\phi, \widetilde{v}_\phi)$ identically!
- **For the $\epsilon$-core verification game (Lemma 4 with $k = n + m - 1$):** Omit the $y$-layer and the $y$-vertex in each clause layer ($n + m$ gadget layers, $k = n + m - 1$ junction layers). Set $x_{\mathrm{ver}}(a) = \frac{1}{2n}$ for $a \in L_\phi$, $x_{\mathrm{ver}}(p) = 0$ for $p \in P$, and $\epsilon_{\mathrm{ver}} = \frac{n-1}{2n}$.

*(Orienting every edge from lower layer/depth to higher layer/depth in all four constructions yields DAGs with the exact same winning coalitions.)*

---

## 4. Main Theorems

**Theorem 1 (Least-core value complexity).** For all four multi-owner path coalitional games (`EPCG`, `VPCG`, `EPCG^D`, `VPCG^D`) — undirected or directed acyclic, and for `EPCG`, `EPCG^D`, `VPCG^D` even on simple, connected, bipartite, planar, two-terminal series-parallel graphs — deciding whether $\epsilon^* \ge 1/2$ is $\mathsf{NP}$-complete, and computing $\epsilon^*$ is $\mathsf{NP}$-hard.

*Proof.* Hardness follows immediately from Lemmas 1 and 3 and Section 3: $\phi \in \text{3-SAT} \iff \epsilon^* = 1/2 \iff \epsilon^* \ge 1/2$ (since $\epsilon^* \le 1/2$ always). For membership in $\mathsf{NP}$, given rational $\tau \in [0, 1]$, we have $\epsilon^* \ge \tau \iff \lambda^* \le 1 - \tau$. By dual LP (1) and Carathéodory's theorem, $\lambda^* \le 1 - \tau$ iff there exist at most $|N| + 1$ winning coalitions $S_1, \dots, S_q \subseteq N$ and rational weights $p_1, \dots, p_q \ge 0$ of polynomial bit-length with $\sum_{r=1}^q p_r = 1$ and $\sum_{r : i \in S_r} p_r \le 1 - \tau$ for all $i \in N$. Checking $v(S_r) = 1$ takes polynomial time by BFS/DFS (testing $s$-$t$ connectivity on $E(S_r)$ / $G[V(S_r) \cup \{s, t\}]$ for `EPCG`/`VPCG`, or disconnection on the complement for `EPCG^D`/`VPCG^D`), and checking the linear inequalities takes polynomial time. $\square$

**Theorem 2 (Least-core payoff and nucleolus computation).** Under the same graph restrictions as Theorem 1, computing *any* least-core payoff vector $x^*$ (even without returning $\epsilon^*$) — and hence computing the nucleolus $\nu^*$ — is $\mathsf{NP}$-hard for all four multi-owner variants (and equally under the unrestricted pre-least-core).

*Proof.* Given a `3-SAT` instance $\phi$, construct the bypass game graph from Section 3 (representing Lemma 2 applied to $(N_\phi, v_\phi)$ or $(\widetilde{N}_\phi, \widetilde{v}_\phi)$) in $O(n + m)$ time. Since $v'(\{i\}) = 0$ for all $i \in N'$ and no player is a vetoer, the core is empty, $\epsilon^* > 0$, the least core equals the pre-least-core, and the unique nucleolus $\nu^*$ lies in the least core. Given *any* least-core payoff vector $x^*$ (or the nucleolus $\nu^*$), Lemma 2(3) and Lemmas 1/3 guarantee that
$$x^*_{z_1} + x^*_{z_2} = \frac{\lambda_0}{1 + \lambda_0} = \begin{cases} 1/3 & \text{if } \phi \text{ is satisfiable,} \\ > 1/3 & \text{if } \phi \text{ is unsatisfiable.} \end{cases}$$
Testing the exact equality $x^*_{z_1} + x^*_{z_2} = 1/3$ decides $\phi$ in polynomial time. $\square$

*(In particular, for multi-owner `EPCG` on simple undirected bipartite planar series-parallel graphs, computing the nucleolus is $\mathsf{NP}$-hard — showing that Theorem `\ref{th:epcg-nucleolus-sp}` of `arXiv:1103.3310v2` does not extend to multi-ownership unless $\mathsf{P} = \mathsf{NP}$.)*

**Theorem 3 (Least-core and $\epsilon$-core verification).** Under the same graph restrictions as Theorem 1:
1. Deciding whether a given payoff vector $x$ belongs to the **least core** is $\mathsf{NP}$-hard.
2. Deciding whether a given pair $(x, \epsilon)$ satisfies $x \in \epsilon\text{-core}$ is $\mathsf{coNP}$-complete.

*Proof.*
1. For the game $(N_\phi, v_\phi)$ (or $(\widetilde{N}_\phi, \widetilde{v}_\phi)$), consider the uniform payoff vector $x_0(a) = 1 / |N|$ (or $1/|\widetilde{N}|$). By Lemmas 1(2) and 3(2), $x_0$ always achieves minimum winning payoff $1/2$ (i.e., belongs to the $(1/2)$-core). Therefore, $x_0$ belongs to the least core iff $\epsilon^* = 1/2$ iff $\phi$ is satisfiable.
2. Membership in $\mathsf{coNP}$: check $x \ge 0$ and $\sum_{i \in N} x_i = 1$ (if not, reject); for $\epsilon \ge 0$, every losing coalition satisfies $x(S) \ge 0 \ge -\epsilon$ automatically, so $x \notin \epsilon\text{-core}$ iff there exists $S \subseteq N$ with $v(S) = 1$ (checkable in polynomial time by BFS/DFS) and $x(S) < 1 - \epsilon$. Hardness follows immediately from Lemma 4 and Section 3: $(x_{\mathrm{ver}}, \epsilon_{\mathrm{ver}})$ lies in the $\epsilon_{\mathrm{ver}}$-core iff $\phi$ is unsatisfiable. $\square$

**Corollary 4 (Cost-based generalizations).** By setting reward $r = 1$ and all costs $c_i = 0$ (`intercept.tex` L163), Theorems 1–3 hold identically for multi-owner `C-EPCG`, `C-VPCG`, `C-EPCG^D`, and `C-VPCG^D`.

**Remark (Core non-emptiness remains in $\mathsf{P}$).** For completeness, checking whether the core is non-empty remains in polynomial time under multi-ownership for all four unweighted games, because a monotonic simple game has a non-empty core iff there exists a vetoer $i \in N$ with $v(N \setminus \{i\}) = 0$, testable via $|N|$ calls to BFS/DFS.
