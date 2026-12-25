# Proof: Average-Bounded Recharge Games with Existentially Quantified Capacity Are $\mathsf{EXPSPACE}$-Complete

**Target:** Kim G. Larsen, Simon Laursen, and Martin Zimmermann, *Limit Your Consumption! Finding Bounds in Average-energy Games*, *QAPL 2016*, *EPTCS* **227**:1–14 (`doi:10.4204/EPTCS.227.1`, `arXiv:1510.05774v2`, `CC-BY` on VoR p. 1), **Problem 4** (Section 4.1, pp. 7 & 9–10).

Let $\mathcal{A} = (V, V_0, V_1, E, v_I)$ be a finite directed arena with no terminal vertices ($n := |V| \ge 1$), weight function $w \colon E \to -\mathbb{N} \cup \{\mathsf{R}\}$ (with $-\mathbb{N} = \{0, -1, -2, \dots\}$), and threshold $t \in \mathbb{N}$, all integers encoded in binary. Let
$$W := \max(\{0\} \cup \{|w(e)| : e \in E,\; w(e) \neq \mathsf{R}\}).$$
The input encoding length satisfies $N = \Omega(n + \log(W + 2) + \log(t + 2))$, so $W, t \le 2^{O(N)}$. Note that $\mathsf{EXPSPACE} = \mathrm{DSPACE}(2^{\mathrm{poly}(N)})$.

Recall from Lemma 3 and Remark 3 (Section 4.1, pp. 7–8) that for any fixed capacity $C \in \mathbb{N}$, Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, C, t))$ if and only if Player 0 wins the finite mean-payoff game $\mathcal{G}_C = (\mathcal{A} \times \mathcal{M}_C, \mathrm{MeanPayoff}(w', t))$ from $(v_I, C)$, where:
- $\mathcal{M}_C = (\{0, \dots, C\} \cup \{\bot\}, C, \mathrm{upd})$ with $\mathrm{upd}(\bot, e) = \bot$, and for $c \in \{0, \dots, C\}$: $\mathrm{upd}(c, e) = C$ if $w(e) = \mathsf{R}$, $\mathrm{upd}(c, e) = c + w(e)$ if $w(e) \neq \mathsf{R}$ and $c + w(e) \ge 0$, and $\mathrm{upd}(c, e) = \bot$ otherwise;
- $w'((v, c), (v', m)) = c$ for $c \in \{0, \dots, C\}$, and $w'((v, \bot), (v', \bot)) = t + 1$;
- $\mathrm{MeanPayoff}(w', t) = \{\rho' \mid \limsup_{k \to \infty} \frac{1}{k} \sum_{i=0}^{k-1} w'(\rho'_i, \rho'_{i+1}) \le t\}$.

By positional determinacy of mean-payoff games (Ehrenfeucht–Mycielski 1979), Player 0 wins $\mathcal{G}_C$ iff she has a positional winning strategy $\sigma$ in $\mathcal{G}_C$. For any vertex $u = (v, c) \in V \times \{0, \dots, C\}$, write $\mathrm{en}(u) := c$.

---

## Theorem 1 ($\mathsf{EXPSPACE}$ Membership and Double-Exponential Capacity Upper Bound)

Problem 4 is decidable in deterministic $\mathsf{EXPSPACE}$. Moreover, if there exists $C \in \mathbb{N}$ such that Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, C, t))$, then there exists such a $C$ with $C = 0$ if $W = 0$, and
$$C \;\le\; C_{\mathrm{cycle}} + 2^{n^2 W}, \qquad \text{where } C_{\mathrm{cycle}} := t + W \cdot (n t (t + 1) + 1),$$
if $W \ge 1$.

### Case 0: $W = 0$

Every non-$\mathsf{R}$ edge has weight $0$, so along every play starting with capacity $C$, every energy level equals $C$. Thus Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, C, t))$ iff $C \le t$. Since $t \in \mathbb{N}$, $C = 0$ always wins. Assume $W \ge 1$ henceforth.

### Lemma 1 (No-Large-$\mathsf{R}$-Cycle Lemma)

Let $W \ge 1$ and $C > C_{\mathrm{cycle}} = t + W(nt(t+1) + 1)$. Let $\sigma$ be a positional winning strategy for Player 0 in $\mathcal{G}_C$, and let $H_\sigma = (U, F)$ be the subgraph of $\mathcal{G}_C$ reachable from $(v_I, C)$ under $\sigma$ (retaining the unique outgoing $\sigma$-edge from each $V_0$-vertex and all outgoing edges from each $V_1$-vertex). Then:
1. $U \subseteq V \times \{0, \dots, C\}$ (no vertex $(v, \bot)$ is reachable).
2. No simple directed cycle in $H_\sigma$ contains an edge induced by an $\mathsf{R}$-edge of $\mathcal{A}$.

**Proof.**
(1) If $(v, \bot) \in U$, Player 1 can reach $(v, \bot)$ and remain in $V \times \{\bot\}$ forever, giving average weight $t + 1 > t$, contradicting that $\sigma$ wins.

(2) Suppose for contradiction that $\gamma = (u_0, u_1, \dots, u_{L-1}, u_0)$ is a simple directed cycle in $H_\sigma$ containing at least one $\mathsf{R}$-edge. Repeating $\gamma$ forever produces a play consistent with $\sigma$ whose long-run average weight is $\frac{1}{L}\sum_{j=0}^{L-1} \mathrm{en}(u_j)$, so
$$\sum_{j=0}^{L-1} (\mathrm{en}(u_j) - t) \;\le\; 0. \tag{1}$$
Partition $\{0, \dots, L-1\}$ into $H := \{j : \mathrm{en}(u_j) > t\}$ and $L_{\mathrm{low}} := \{j : \mathrm{en}(u_j) \le t\}$.
- Since $\gamma$ is simple and $U \subseteq V \times \{0, \dots, C\}$, each pair $(v, c) \in V \times \{0, \dots, t\}$ appears at most once in $\gamma$. Thus $|L_{\mathrm{low}}| \le n(t + 1)$. Since $\mathrm{en}(u_j) \ge 0$ for all $j$, every $j \in L_{\mathrm{low}}$ satisfies $\mathrm{en}(u_j) - t \ge -t$, hence
  $$\sum_{j \in L_{\mathrm{low}}} (\mathrm{en}(u_j) - t) \;\ge\; -n t (t + 1). \tag{2}$$
- Reindex $\gamma$ so that $(u_{L-1}, u_0)$ is an $\mathsf{R}$-edge, and list all $\mathsf{R}$-edge entry indices $0 = r_0 < r_1 < \dots < r_{m-1} < L$ (with $r_m := L$). For each $a \in \{0, \dots, m-1\}$, the arc $\gamma_a = (u_{r_a}, \dots, u_{r_{a+1}-1})$ starts at $\mathrm{en}(u_{r_a}) = C > C_{\mathrm{cycle}} > t$ and traverses no $\mathsf{R}$-edge internally.
- If $L_{\mathrm{low}} = \emptyset$, then every term in (1) is strictly positive, a contradiction. So pick an arc $\gamma_a$ that contains at least one index in $L_{\mathrm{low}}$.
- Set $k := \lfloor (C - t)/W \rfloor$. Since $C > t + W(nt(t+1) + 1)$, we have $k \ge nt(t+1) + 1 \ge 1$ and $k W \le C - t$. Because each internal edge of $\gamma_a$ decreases energy by at most $W$, for every $j \in \{0, 1, \dots, k - 1\}$:
  - the arc $\gamma_a$ cannot end before index $r_a + j$ (if it had hit $L_{\mathrm{low}}$ earlier, some $j' < j$ would satisfy $\mathrm{en}(u_{r_a+j'}) \le t$, contradicting $C - j' W > C - kW \ge t$), and
  - $\mathrm{en}(u_{r_a + j}) - t \ge C - t - jW \ge (k - j)W > 0$.
  Hence all $k$ indices $r_a, \dots, r_a + k - 1$ lie in $\gamma_a \cap H$. Because all remaining terms in $H$ are positive and $W \ge 1$, $k \ge 1$:
  $$\sum_{j \in H} (\mathrm{en}(u_j) - t) \;\ge\; \sum_{j=0}^{k-1} (k - j)W \;=\; \frac{W k(k + 1)}{2} \;\ge\; k \;\ge\; nt(t + 1) + 1. \tag{3}$$
Combining (2) and (3) gives $\sum_{j=0}^{L-1} (\mathrm{en}(u_j) - t) \ge 1 > 0$, contradicting (1). $\square$

### Case 1: $0 \le C \le C_{\mathrm{cycle}}$

For each $C \in \{0, \dots, C_{\mathrm{cycle}}\}$, $\mathcal{G}_C$ has $n(C + 2)$ vertices and integer weights in $\{0, \dots, \max(C, t+1)\}$. Mean-payoff games are solvable in pseudo-polynomial time (Zwick–Paterson 1996), i.e., $\mathrm{poly}(n(C+2), \max(C, t+1)) = \mathrm{poly}(n, W, t) = 2^{O(N)}$ time. Testing all $C \in \{0, \dots, C_{\mathrm{cycle}}\}$ therefore takes time $2^{O(N)}$, hence lies in $\mathsf{EXPTIME} \subseteq \mathsf{EXPSPACE}$.

### Case 2: $C > C_{\mathrm{cycle}}$

For any $R \subseteq V$, define the $\mathsf{R}$-free infinite-energy arena $\mathcal{A}^{\mathrm{nr}}_R$ on $(V \times \mathbb{N}) \cup \{v_{\mathrm{win}}, v_{\mathrm{lose}}\}$ (with $v_{\mathrm{win}}$ having a self-loop of weight $0$, $v_{\mathrm{lose}}$ having a self-loop of weight $t + 1$, and each $(v, e) \in V \times \mathbb{N}$ owned by the same player as $v$): for each outgoing edge $(v, u) \in E$,
- if $w(v, u) = \mathsf{R}$ and $u \in R$: edge $(v, e) \to v_{\mathrm{win}}$ of weight $e$;
- if $w(v, u) = \mathsf{R}$ and $u \notin R$: edge $(v, e) \to v_{\mathrm{lose}}$ of weight $e$;
- if $w(v, u) \neq \mathsf{R}$ and $e + w(v, u) < 0$: edge $(v, e) \to v_{\mathrm{lose}}$ of weight $e$;
- if $w(v, u) \neq \mathsf{R}$ and $e + w(v, u) \ge 0$: edge $(v, e) \to (u, e + w(v, u))$ of weight $e$.

Note that $\mathcal{A}^{\mathrm{nr}}_R$ does **not** depend on $C$. Moreover, every play starting from $(v, e)$ stays inside $(V \times \{0, \dots, e\}) \cup \{v_{\mathrm{win}}, v_{\mathrm{lose}}\}$, which is a finite mean-payoff game (hence positionally determined!). Define
$$W_R(e) := \{v \in V : \text{Player 0 wins } (\mathcal{A}^{\mathrm{nr}}_R, \mathrm{MeanPayoff}(w', t)) \text{ from } (v, e)\}$$
and the monotone operator $F_C(R) := W_R(C)$.

#### Lemma 2 (Exact Characterization for $C > C_{\mathrm{cycle}}$)

For every $C > C_{\mathrm{cycle}}$, Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, C, t))$ if and only if there exists a chain of subsets
$$\emptyset = R_{-1} \subseteq R_0 \subseteq R_1 \subseteq \dots \subseteq R_{n-1} \subseteq V$$
such that $v_I \in R_{n-1}$ and $R_k \subseteq W_{R_{k-1}}(C)$ for every $k \in \{0, \dots, n - 1\}$.

**Proof.**
($\Leftarrow$) Suppose such a chain exists. For each $k \in \{0, \dots, n-1\}$, pick a positional winning strategy $\sigma_k$ for Player 0 in $(\mathcal{A}^{\mathrm{nr}}_{R_{k-1}}, \mathrm{MeanPayoff}(w', t))$ winning from every $(v, C)$ with $v \in R_k$. Define a strategy $\sigma$ for Player 0 in $\mathcal{G}_C$ with phase memory $k \in \{0, \dots, n-1\}$, initialized to $k = n - 1$ at $(v_I, C)$:
- While in phase $k$, play according to $\sigma_k$ on the current vertex $(v, e)$.
- Whenever an $\mathsf{R}$-edge $(u, u')$ is traversed, since $\sigma_k$ wins from its phase-$k$ entry $(v, C)$ with $v \in R_k$, it cannot transition to $v_{\mathrm{lose}}$; hence $u' \in R_{k-1}$ (which cannot happen when $k = 0$ since $R_{-1} = \emptyset$). Decrement phase to $k - 1$ and begin playing $\sigma_{k-1}$ from $(u', C)$.

Every play consistent with $\sigma$ traverses at most $n - 1$ $\mathsf{R}$-edges. After the final $\mathsf{R}$-edge (say at step $m_0 \ge 0$), the play stays forever in some phase $k$, enters some $(u', C)$ with $u' \in R_k$, and follows $\sigma_k$ without taking another $\mathsf{R}$-edge or hitting $\bot$. Its suffix from step $m_0$ onward coincides with a play consistent with $\sigma_k$ in $\mathcal{A}^{\mathrm{nr}}_{R_{k-1}}$, so its $\limsup$ average weight is $\le t$ (unaffected by the finite prefix of length $m_0$). Hence $\sigma$ wins $\mathcal{G}_C$.

($\Rightarrow$) Suppose Player 0 wins $\mathcal{G}_C$ with $C > C_{\mathrm{cycle}}$. Fix a positional winning strategy $\sigma$ in $\mathcal{G}_C$ and let $H_\sigma = (U, F)$ be the reachable subgraph from $(v_I, C)$. By Lemma 1, $U \subseteq V \times \{0, \dots, C\}$ and no simple cycle in $H_\sigma$ contains an $\mathsf{R}$-edge.

For each $u \in U$, define $\mathrm{rk}(u)$ as the maximum number of $\mathsf{R}$-edges on any directed walk in $H_\sigma$ starting from $u$. We claim $\mathrm{rk}(u) \le n - 1$ for all $u \in U$: suppose a directed walk $\pi$ in $H_\sigma$ starting from $u$ traversed $n$ $\mathsf{R}$-edges $(u_0, u'_0), \dots, (u_{n-1}, u'_{n-1})$ entering $(u'_0, C), \dots, (u'_{n-1}, C)$. If $u'_j = v_I$ for some $j$, then since $u \in U$ is reachable from $(v_I, C)$ in $H_\sigma$, concatenating a path $(v_I, C) \leadsto u$ with the prefix of $\pi$ ending at $(u_j, e_j) \to (v_I, C)$ yields a closed walk containing that $\mathsf{R}$-edge (and hence a simple directed cycle containing it, by taking a shortest path from $(v_I, C)$ to $(u_j, e_j)$ inside the walk and appending the $\mathsf{R}$-edge), contradicting Lemma 1. Otherwise all $n$ vertices $u'_0, \dots, u'_{n-1}$ lie in $V \setminus \{v_I\}$, which has size $n - 1$; by pigeonhole principle $u'_a = u'_b$ for some $0 \le a < b \le n - 1$, and the closed walk from $(u'_a, C)$ through the $b$-th $\mathsf{R}$-edge $(u_b, u'_b) = (u_b, u'_a)$ back to $(u'_a, C)$ contains a simple directed cycle containing that $\mathsf{R}$-edge (take a shortest path from $(u'_a, C)$ to $u_b$ inside the walk and append $(u_b, u'_a)$), again contradicting Lemma 1. (In particular, for $n = 1$, no $\mathsf{R}$-edge appears in $H_\sigma$ and $\mathrm{rk}(u) = 0 = n - 1$.)

Define $R_{-1} := \emptyset$ and $R_k := \{v \in V : (v, C) \in U \text{ and } \mathrm{rk}(v, C) \le k\}$ for $k = 0, \dots, n - 1$. Clearly $R_{-1} \subseteq R_0 \subseteq \dots \subseteq R_{n-1} \subseteq V$, and $v_I \in R_{n-1}$ since $(v_I, C) \in U$. For any $k \in \{0, \dots, n-1\}$ and $v \in R_k$, follow the restriction of $\sigma$ in $\mathcal{A}^{\mathrm{nr}}_{R_{k-1}}$ starting from $(v, C)$:
- Every non-$\mathsf{R}$ edge stays in $U$ (never hitting $v_{\mathrm{lose}}$, as $U$ avoids $\bot$) and does not increase $\mathrm{rk}$.
- Whenever an $\mathsf{R}$-edge $(u, u')$ is taken from $(u, e) \in U$, we have $(u', C) \in U$ and $\mathrm{rk}(u', C) \le \mathrm{rk}(u, e) - 1 \le \mathrm{rk}(v, C) - 1 \le k - 1$, so $u' \in R_{k-1}$ (impossible for $k = 0$), and the play transitions to $v_{\mathrm{win}}$ (average $0 \le t$).
- If no $\mathsf{R}$-edge is ever taken, the play stays forever in $U$ and coincides with a play consistent with $\sigma$ in $\mathcal{G}_C$, so its $\limsup$ average weight is $\le t$.

Hence Player 0 wins $\mathcal{A}^{\mathrm{nr}}_{R_{k-1}}$ from $(v, C)$, giving $R_k \subseteq W_{R_{k-1}}(C)$. $\square$

#### Lemma 3 (Window Recurrence for $W_R(e)$)

Fix $R \subseteq V$.
1. **Base block ($0 \le e \le t$):** On the finite sub-arena $(V \times \{0, \dots, t\}) \cup \{v_{\mathrm{win}}, v_{\mathrm{lose}}\}$, Player 0 wins $(\mathcal{A}^{\mathrm{nr}}_R, \mathrm{MeanPayoff}(w', t))$ from $(v, e)$ iff Player 0 wins the safety game of avoiding $v_{\mathrm{lose}}$ from $(v, e)$.
2. **Inductive step ($e > t$):** Given $W_R(e - W), \dots, W_R(e - 1)$ (taking $W_R(e') := \emptyset$ for $e' < 0$), form the $(n + 2)$-vertex arena $G_e$ with $V_0$-vertices $V_0 \cup \{s_{\mathrm{win}}\}$, $V_1$-vertices $V_1 \cup \{s_{\mathrm{lose}}\}$, self-loops on $s_{\mathrm{win}}, s_{\mathrm{lose}}$, and for each $(v, u) \in E$:
   - if $w(v, u) = \mathsf{R}$: edge $v \to s_{\mathrm{win}}$ if $u \in R$, else $v \to s_{\mathrm{lose}}$;
   - if $w(v, u) < 0$: edge $v \to s_{\mathrm{win}}$ if $e + w(v, u) \ge 0$ and $u \in W_R(e + w(v, u))$, else $v \to s_{\mathrm{lose}}$;
   - if $w(v, u) = 0$: edge $v \to u$.
   Then $W_R(e) = \mathrm{Attr}_0(\{s_{\mathrm{win}}\}) \cap V$ in $G_e$.

**Proof.**
(1) Every edge leaving $(v', e') \in V \times \{0, \dots, t\}$ that does not go to $v_{\mathrm{lose}}$ has weight $e' \le t$ and goes to $V \times \{0, \dots, t\}$ or $v_{\mathrm{win}}$ (weight $0 \le t$). Thus avoiding $v_{\mathrm{lose}}$ guarantees $\limsup \le t$, while reaching $v_{\mathrm{lose}}$ yields $\limsup = t + 1 > t$.

(2) If $v \in \mathrm{Attr}_0(\{s_{\mathrm{win}}\})$, Player 0 follows the attractor strategy in $G_e$ to reach $s_{\mathrm{win}}$ in at most $n$ steps; the triggering edge either enters $v_{\mathrm{win}}$ (average $0 \le t$) or enters $(u, e')$ with $e' \ge 0$ and $u \in W_R(e')$, after which Player 0 switches to her winning strategy from $(u, e')$. Conversely, if $v \in V \setminus \mathrm{Attr}_0(\{s_{\mathrm{win}}\})$, Player 1 has a strategy in $G_e$ keeping the play in $(V \setminus \mathrm{Attr}_0(\{s_{\mathrm{win}}\})) \cup \{s_{\mathrm{lose}}\}$; every resulting play in $\mathcal{A}^{\mathrm{nr}}_R$ either reaches $v_{\mathrm{lose}}$ (average $t + 1 > t$), enters some $(u, e')$ with $u \notin W_R(e')$ (where Player 1 follows her winning strategy from $(u, e')$), or remains forever at constant energy $e > t$ (average $e > t$). In all cases Player 0 loses. $\square$

#### Deterministic $\mathsf{EXPSPACE}$ Algorithm and Capacity Bound

Iterate deterministically over all chains $\emptyset = R_{-1} \subseteq R_0 \subseteq \dots \subseteq R_{n-1} \subseteq V$ with $v_I \in R_{n-1}$. Each chain corresponds bijectively to a function $r \colon V \to \{0, \dots, n\}$ with $r(v_I) \le n - 1$ (via $R_k = \{v : r(v) \le k\}$), taking $O(n \log n)$ bits to enumerate.

For each chain:
1. Compute the base block $W_{R_{k-1}}(0), \dots, W_{R_{k-1}}(t)$ for each $k \in \{0, \dots, n - 1\}$ using Lemma 3(1) (backward reachability from $v_{\mathrm{lose}}$ on $n(t + 1) + 2$ vertices, using $O(n^2 (t + 1))$ bits of space).
2. Maintain the $n$-tuple of sliding windows
   $$\mathcal{S}(e) := \Big(\big(W_{R_{k-1}}(e - W + 1), \dots, W_{R_{k-1}}(e)\big)\Big)_{k=0}^{n-1} \in \big(\{0, 1\}^{n W}\big)^n,$$
   initialized at $e = t$ (padding $e' < 0$ with $\emptyset$). Notice $\mathcal{S}(e)$ occupies exactly $n^2 W = 2^{O(N)}$ bits, and by Lemma 3(2), $\mathcal{S}(e + 1)$ is a deterministic function of $\mathcal{S}(e)$ computable in $O(n + |E|)$ extra space.
3. Advance $e = t + 1, t + 2, \dots, C_{\mathrm{cycle}} + 2^{n^2 W}$ (binary counter uses $O(n^2 W + \log(t + 2)) = 2^{O(N)}$ bits). Whenever $e > C_{\mathrm{cycle}}$ and $R_k \subseteq W_{R_{k-1}}(e)$ for all $k \in \{0, \dots, n - 1\}$, **ACCEPT**.

If no chain accepts, **REJECT**.

*Correctness & capacity bound:* There are exactly $2^{n^2 W}$ possible values of $\mathcal{S}(e)$. Among the $2^{n^2 W} + 1$ indices $C_{\mathrm{cycle}} + 1, \dots, C_{\mathrm{cycle}} + 2^{n^2 W} + 1$, two must satisfy $\mathcal{S}(a) = \mathcal{S}(b)$ ($a < b$). Since $\mathcal{S}(e + 1)$ depends deterministically on $\mathcal{S}(e)$, every state $\mathcal{S}(e)$ for $e > C_{\mathrm{cycle}}$ already appears for some $e \in [C_{\mathrm{cycle}} + 1, C_{\mathrm{cycle}} + 2^{n^2 W}]$. Combined with Case 0, Case 1, and Lemma 2, the algorithm is exact, runs in deterministic $\mathsf{EXPSPACE}$, and proves that any YES-instance admits a winning capacity $C \le C_{\mathrm{cycle}} + 2^{n^2 W}$. $\square$

---

## Theorem 2 ($\mathsf{EXPSPACE}$-Hardness and Double-Exponential Capacity Lower Bound)

Problem 4 is $\mathsf{EXPSPACE}$-hard under log-space (hence polynomial-time) many-one reductions, already for fixed threshold $t = 0$ and arenas containing a single $\mathsf{R}$-edge.

### Reduction from Deterministic $2^n$-Space Turing Machines

Let $M = (Q, \{0, 1\}, \Sigma_T, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ be a single-tape deterministic Turing machine using at most $S := 2^n$ tape cells on inputs of length $n$ (pad the input if needed so $n \ge 2$, hence $S \ge 4$, and assume w.l.o.g. $q_0 \neq q_{\mathrm{acc}}$, blank symbol $B \in \Sigma_T$, $\{0, 1\} \subseteq \Sigma_T$, and $\delta \colon (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Sigma_T \to Q \times \Sigma_T \times \{-1, +1\}$ never moves the head off $\{0, \dots, S - 1\}$). Let $x = x_0 \cdots x_{n-1} \in \{0, 1\}^n$ be an input.

Let $\Lambda := \Sigma_T \cup (Q \times \Sigma_T)$ and pick a boundary sentinel $\# \notin \Lambda$. Define the deterministic 3-cell local rule $T \colon (\Lambda \cup \{\#\}) \times \Lambda \times (\Lambda \cup \{\#\}) \to \Lambda$ representing one step of $M$:
- If $c_M = (q, a)$ with $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$: $T(c_L, c_M, c_R) = (q, a)$.
- If $c_M = (q, a)$ with $q$ active and $\delta(q, a) = (q', a', d)$: $T(c_L, c_M, c_R) = (q', a')$ if ($d = -1$ and $c_L = \#$) or ($d = +1$ and $c_R = \#$); otherwise $T(c_L, c_M, c_R) = a'$.
- If $c_M = a \in \Sigma_T$: $T(c_L, c_M, c_R) = (q', a)$ if $c_L = (q, b)$ with $q$ active and $\delta(q, b) = (q', b', +1)$; else $T(c_L, c_M, c_R) = (q', a)$ if $c_R = (q, b)$ with $q$ active and $\delta(q, b) = (q', b', -1)$; else $T(c_L, c_M, c_R) = a$.

In the valid computation tableau of $M(x)$, cell $(k, i) \in \mathbb{N} \times \{0, \dots, S - 1\}$ holds:
- at $k = 0$: $(q_0, x_0)$ for $i = 0$, $x_i$ for $1 \le i \le n - 1$, and $B$ for $n \le i \le S - 1$;
- at $k \ge 1$: $T(\mathrm{cell}(k-1, i-1), \mathrm{cell}(k-1, i), \mathrm{cell}(k-1, i+1))$, taking $\mathrm{cell}(k-1, -1) = \mathrm{cell}(k-1, S) = \#$.

We construct an arena $\mathcal{A} = (V, V_0, V_1, E, v_I)$ with threshold $t = 0$ and weights in $\{-(S + 1), \dots, 0\} \cup \{\mathsf{R}\}$. Every vertex outside $\{v_I\}$ has only non-$\mathsf{R}$ outgoing edges, and the **only** directed cycle of total weight $0$ in $\mathcal{A}$ is the self-loop $(v_\bot, v_\bot)$. Thus, letting $W(e) := \{v \in V : \text{Player 0 wins } (\mathcal{A}, \mathrm{AvgRecharge}(w, e, 0)) \text{ from } (v, e)\}$ for $v \neq v_I$, any play avoiding $v_\bot$ traverses infinitely many negative-weight edges and drops below $0$, while reaching $v_\bot$ at energy $e' > 0$ yields constant average $e' > 0$ (losing), and reaching $v_\bot$ at energy $0$ yields energy $0$ forever (winning). Hence $W(e)$ is uniquely determined by well-founded induction on $(e, \text{topological rank})$:
- $v \in W(e)$ iff $\exists (v, u) \in E$ with $e + w(v, u) \ge 0$ and $u \in W(e + w(v, u))$ (for $v \in V_0 \setminus \{v_\bot, v_{\mathrm{false}}\}$);
- $v \in W(e)$ iff $\forall (v, u) \in E$: $e + w(v, u) \ge 0$ and $u \in W(e + w(v, u))$ (for $v \in V_1$).

Define the vertices and edges of $\mathcal{A}$ in topological order (writing $d \to u$ for an edge of weight $d$):

1. **$v_\bot \in V_0$:** $(0 \to v_\bot)$. Exact predicate: $e = 0$.
2. **$v_{\mathrm{false}} \in V_0$:** $(-1 \to v_{\mathrm{false}})$. Exact predicate: $\mathrm{false}$.
3. **$\mathrm{true\_all} \in V_0$:** $(-1 \to \mathrm{true\_all}),\; (0 \to v_\bot)$. Exact predicate: $\mathrm{true}$ (all $e \ge 0$).
4. **$\mathrm{ge}_S \in V_0$:** $(-S \to \mathrm{true\_all})$. Exact predicate: $e \ge S$. Also **$\mathrm{ge}_n \in V_0$:** $(-n \to \mathrm{true\_all})$, predicate: $e \ge n$.
5. **$\mathrm{lt}_{2^j} \in V_0$ ($0 \le j \le n$):** $\mathrm{lt}_1$ has $(0 \to v_\bot)$; for $j \ge 1$, $\mathrm{lt}_{2^j}$ has $(0 \to \mathrm{lt}_{2^{j-1}}),\; (-2^{j-1} \to \mathrm{lt}_{2^{j-1}})$. By induction on $j$: $0 \le e < 2^j$. Write $\mathrm{lt}_S := \mathrm{lt}_{2^n}$.
6. **$\mathrm{range}_j \in V_1$ ($0 \le j \le n - 1$):** $(0 \to \mathrm{lt}_{2^{j+1}}),\; (-2^j \to \mathrm{true\_all})$. Exact predicate: $2^j \le e < 2^{j+1}$.
7. **$\mathrm{bit}_{j, 0} \in V_0$ ($0 \le j \le n - 1$):** $(0 \to \mathrm{lt}_{2^j}),\; (-2^{j+1} \to \mathrm{bit}_{j, 0})$. By induction on $e$ (since $2^{j+1} \ge 2$): bit $j$ of $e$ is $0$.
8. **$\mathrm{bit}_{j, 1} \in V_0$ ($0 \le j \le n - 1$):** $(0 \to \mathrm{range}_j),\; (-2^{j+1} \to \mathrm{bit}_{j, 1})$. By induction on $e$: bit $j$ of $e$ is $1$.
9. **$\mathrm{eq}_r \in V_1$ ($r \in \{0, \dots, n - 1\} \cup \{S - 1\}$):** $(0 \to \mathrm{lt}_S)$ and $(0 \to \mathrm{bit}_{j, b_j})$ for all $0 \le j \le n - 1$, where $b_j$ is bit $j$ of $r$. Exact predicate: $e = r$.
10. **$\mathrm{mod}_0 \in V_0$:** $(0 \to \mathrm{lt}_1),\; (-S \to \mathrm{mod}_0)$. Exact predicate: $e \equiv 0 \pmod{S}$.
11. **$\mathrm{mod}_{\mathrm{last}} \in V_0$:** $(0 \to \mathrm{eq}_{S-1}),\; (-S \to \mathrm{mod}_{\mathrm{last}})$. Exact predicate: $e \equiv S - 1 \pmod{S}$.
12. **$\mathrm{range}_{1..S-1} \in V_1$:** $(0 \to \mathrm{lt}_S),\; (-1 \to \mathrm{true\_all})$. Predicate: $1 \le e \le S - 1$.
    **$\mathrm{mod}_{\neq 0} \in V_0$:** $(0 \to \mathrm{range}_{1..S-1}),\; (-S \to \mathrm{mod}_{\neq 0})$. Predicate: $e \not\equiv 0 \pmod{S}$.
13. **$\mathrm{not\_eq}_{S-1} \in V_0$:** $(0 \to \mathrm{bit}_{j, 0})$ for all $0 \le j \le n - 1$. Predicate: at least one of the low $n$ bits of $e$ is $0$.
    **$\mathrm{lt}_{S-1} \in V_1$:** $(0 \to \mathrm{lt}_S),\; (0 \to \mathrm{not\_eq}_{S-1})$. Predicate: $0 \le e \le S - 2$.
    **$\mathrm{mod}_{\neq \mathrm{last}} \in V_0$:** $(0 \to \mathrm{lt}_{S-1}),\; (-S \to \mathrm{mod}_{\neq \mathrm{last}})$. Predicate: $e \not\equiv S - 1 \pmod{S}$.
14. **$\mathrm{mod}_{\mathrm{mid}} \in V_1$:** $(0 \to \mathrm{mod}_{\neq 0}),\; (0 \to \mathrm{mod}_{\neq \mathrm{last}})$. Exact predicate: $1 \le e \bmod S \le S - 2$.
15. **$\mathrm{blank\_init} \in V_1$:** $(0 \to \mathrm{lt}_S),\; (0 \to \mathrm{ge}_n)$. Predicate: $n \le e \le S - 1$.
    For each $c \in \Lambda$, create **$\mathrm{init}_c \in V_0$** with outgoing edges:
    - if $c = (q_0, x_0)$: $(0 \to \mathrm{eq}_0)$;
    - if $c = a \in \{0, 1\}$: $(0 \to \mathrm{eq}_r)$ for each $1 \le r \le n - 1$ with $x_r = a$, plus $(0 \to \mathrm{blank\_init})$ if $a = B$;
    - if $c = B$ and $B \notin \{0, 1\}$: $(0 \to \mathrm{blank\_init})$;
    - if no edge was added above: $(0 \to v_{\mathrm{false}})$.
    For every $0 \le e < S$, $\mathrm{init}_c \in W(e) \iff \mathrm{cell}(0, e) = c$.
16. For each $c \in \Lambda$, create **$\mathrm{cell}_c \in V_0$** with edge $(0 \to \mathrm{init}_c)$, plus for every boundary case $\beta \in \{\mathrm{L}, \mathrm{M}, \mathrm{R}\}$ and every triple $(c_L, c_M, c_R)$ with $T(c_L, c_M, c_R) = c$ (where $c_L = \#$ iff $\beta = \mathrm{L}$, $c_R = \#$ iff $\beta = \mathrm{R}$, and all non-$\#$ entries lie in $\Lambda$), a fresh vertex **$\mathrm{chk}_{\beta, c_L, c_M, c_R} \in V_1$** with an edge $(0 \to \mathrm{chk}_{\beta, c_L, c_M, c_R})$ from $\mathrm{cell}_c$, and outgoing edges from $\mathrm{chk}_{\beta, c_L, c_M, c_R}$:
    - $(0 \to \mathrm{ge}_S)$,
    - $(0 \to \mathrm{mod}_0)$ if $\beta = \mathrm{L}$, $(0 \to \mathrm{mod}_{\mathrm{mid}})$ if $\beta = \mathrm{M}$, $(0 \to \mathrm{mod}_{\mathrm{last}})$ if $\beta = \mathrm{R}$,
    - $(-S - 1 \to \mathrm{cell}_{c_L})$ if $c_L \neq \#$,
    - $(-S \to \mathrm{cell}_{c_M})$,
    - $(-S + 1 \to \mathrm{cell}_{c_R})$ if $c_R \neq \#$.
17. **$v_{\mathrm{accept}} \in V_0$:** $(0 \to \mathrm{cell}_{(q_{\mathrm{acc}}, a)})$ for all $a \in \Sigma_T$.
18. **$v_I \in V_0$:** $(\mathsf{R} \to v_{\mathrm{accept}})$.

### Correctness

1. **No non-trivial $0$-weight cycles and no terminal vertices:** Every vertex has out-degree $\ge 1$. Items 1–18 respect the strict acyclic order except for the self-loops $(v_\bot, v_\bot)$ (weight $0$), $(v_{\mathrm{false}}, v_{\mathrm{false}})$ (weight $-1$), $(\mathrm{true\_all}, \mathrm{true\_all})$ (weight $-1$), $(\mathrm{bit}_{j, b}, \mathrm{bit}_{j, b})$ (weight $-2^{j+1} < 0$), $(\mathrm{mod}_*, \mathrm{mod}_*)$ (weight $-S < 0$), and the backward edges from $\mathrm{chk}$ to $\mathrm{cell}$ (weights $-S-1, -S, -S+1 \le -3 < 0$, since $S \ge 4$). Hence $(v_\bot, v_\bot)$ is the unique $0$-weight cycle.
2. **Tableau invariant by induction on $e = kS + i$ ($k \ge 0$, $0 \le i < S$):** For all $e \ge 0$ and $c \in \Lambda$, $\mathrm{cell}_c \in W(e) \iff \mathrm{cell}(k, i) = c$.
   - *Base ($k = 0$, $0 \le e < S$):* Every $\mathrm{chk}$ vertex fails $\mathrm{ge}_S$ at energy $e < S$, so $\mathrm{cell}_c \in W(e) \iff \mathrm{init}_c \in W(e) \iff \mathrm{cell}(0, e) = c$.
   - *Step ($k \ge 1$, $e = kS + i$):* For $e \ge S$, $\mathrm{init}_c \notin W(e)$ (every edge of $\mathrm{init}_c$ tests either $\mathrm{lt}_S$ or $v_{\mathrm{false}}$, both false for $e \ge S$). Exactly one boundary condition holds: $\mathrm{mod}_0$ if $i = 0$ ($\beta = \mathrm{L}$), $\mathrm{mod}_{\mathrm{mid}}$ if $1 \le i \le S - 2$ ($\beta = \mathrm{M}$), $\mathrm{mod}_{\mathrm{last}}$ if $i = S - 1$ ($\beta = \mathrm{R}$). In each case, every queried energy offset stays non-negative:
     - $\beta = \mathrm{L}$ ($e \ge S$): $e - S \ge 0$ and $e - S + 1 \ge 1$;
     - $\beta = \mathrm{M}$ ($e \ge S + 1$): $e - S - 1 \ge 0$, $e - S \ge 1$, $e - S + 1 \ge 2$;
     - $\beta = \mathrm{R}$ ($e \ge 2S - 1$): $e - S - 1 \ge S - 2 \ge 2$, $e - S \ge S - 1 \ge 3$.
     By induction hypothesis, the unique triple $(c_L, c_M, c_R)$ whose $\mathrm{chk}$ vertex lies in $W(e)$ consists of $(\mathrm{cell}(k-1, i-1), \mathrm{cell}(k-1, i), \mathrm{cell}(k-1, i+1))$ (with $\#$ at boundaries). Thus $\mathrm{cell}_c \in W(e) \iff T(c_L, c_M, c_R) = c \iff \mathrm{cell}(k, i) = c$.
3. **Acceptance equivalence:** From $(v_I, C)$, the unique first move is $(\mathsf{R} \to v_{\mathrm{accept}})$, arriving at $(v_{\mathrm{accept}}, C)$ with no further $\mathsf{R}$-edges reachable. Thus Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, C, 0))$ iff $v_{\mathrm{accept}} \in W(C)$ iff $C = kS + i$ with $\mathrm{cell}(k, i) = (q_{\mathrm{acc}}, a)$ for some $a \in \Sigma_T$. Therefore $\exists C \in \mathbb{N}$ s.t. Player 0 wins iff $M$ accepts $x$ (note $C \ge 1$ automatically since $q_0 \neq q_{\mathrm{acc}}$).
4. **Complexity:** $|V| = O(n + |\Lambda|^3)$ (polynomial in $|M| + |x|$, and $O(n)$ for a fixed universal $2^n$-space machine $M_U$), weights lie in $\{-(2^n + 1), \dots, 0\} \cup \{\mathsf{R}\}$ (at most $n + 2$ bits each), $t = 0$, and the construction clearly runs in log space. Hence Problem 4 is $\mathsf{EXPSPACE}$-hard.

### Corollary (Unconditional Double-Exponential Capacity Lower Bound)

Let $M_{\mathrm{cnt}}$ be the fixed constant-size deterministic TM with tape alphabet $\{0, 1, \wedge, \$\}$ (blank $0$), states $\{q_{\mathrm{inc}}, q_{\mathrm{back}}, q_{\mathrm{acc}}\}$, and transition function:
- $\delta(q_{\mathrm{inc}}, \wedge) = (q_{\mathrm{inc}}, \wedge, +1)$, $\delta(q_{\mathrm{inc}}, 1) = (q_{\mathrm{inc}}, 0, +1)$, $\delta(q_{\mathrm{inc}}, 0) = (q_{\mathrm{back}}, 1, -1)$, $\delta(q_{\mathrm{inc}}, \$) = (q_{\mathrm{acc}}, \$, -1)$;
- $\delta(q_{\mathrm{back}}, 0) = (q_{\mathrm{back}}, 0, -1)$, $\delta(q_{\mathrm{back}}, 1) = (q_{\mathrm{back}}, 1, -1)$, $\delta(q_{\mathrm{back}}, \wedge) = (q_{\mathrm{inc}}, \wedge, +1)$, and (unreachable, for totality) $\delta(q_{\mathrm{back}}, \$) = (q_{\mathrm{acc}}, \$, -1)$.

For any $n \ge 2$ ($S := 2^n \ge 4$), apply the exact construction of Theorem 2 to $M_{\mathrm{cnt}}$ with initial row-0 tape $\wedge\, 0^{S-2}\, \$$ and head at cell $0$ in state $q_{\mathrm{inc}}$ (i.e., set $\mathrm{init}_{(q_{\mathrm{inc}}, \wedge)} := \mathrm{eq}_0$, $\mathrm{init}_{\$} := \mathrm{eq}_{S-1}$, and $\mathrm{init}_0 := \mathrm{range}_{1..S-2}$, where $\mathrm{range}_{1..S-2} \in V_1$ has edges $(0 \to \mathrm{lt}_{S-1})$ and $(-1 \to \mathrm{true\_all})$, and $\mathrm{init}_c := v_{\mathrm{false}}$ for all other $c$). Cells $1, \dots, S - 2$ hold a little-endian $(S - 2)$-bit binary counter initialized to $0^{S-2}$. The machine never leaves $\{0, \dots, S - 1\}$, increments the counter once per return to cell $0$, and enters $q_{\mathrm{acc}}$ only upon reading $\$$ with all $S - 2$ bits equal to $1$ (after strictly more than $2^{S-2}$ steps). Hence the resulting $O(n)$-vertex arena (weights in $\{-(2^n + 1), \dots, 0\} \cup \{\mathsf{R}\}$, threshold $t = 0$) is a YES-instance, yet every winning capacity satisfies $C \ge S \cdot 2^{S-2} = 2^n \cdot 2^{2^n - 2}$. Thus no single-exponential upper bound on the minimal winning capacity exists.

---

## Conclusion

Combining Theorems 1 and 2, **Problem 4** is **$\mathsf{EXPSPACE}$-complete** (with hardness already at $t = 0$ and a single $\mathsf{R}$-edge). Consequently, average-bounded recharge games with existentially quantified capacity cannot be solved in $\mathsf{EXPTIME}$ unless $\mathsf{EXPTIME} = \mathsf{EXPSPACE}$, and their minimal winning capacity is unconditionally doubly exponential in the worst case ($\Omega(2^n \cdot 2^{2^n - 2})$ vs. $C_{\mathrm{cycle}} + 2^{n^2 W}$). (Non-claim: unconditional separation $\mathsf{EXPTIME} \neq \mathsf{EXPSPACE}$ is open and not claimed.)
