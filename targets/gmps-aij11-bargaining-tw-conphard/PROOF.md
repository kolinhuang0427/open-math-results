# Proof: `In-BargainingSet` is `coNP`-Hard on Treewidth-2 Graph Games and MC-Nets

## 1. Exact Definitions (from `arXiv:0810.3136v3` / *AIJ 2011*)

- **Graph game (`GG`):** A tuple $\mathcal{G} = \langle (N, E), w \rangle$, where $(N, E)$ is a simple undirected graph with player set $N$ and integer edge weights $w : E \to \mathbb{Z}$ (binary-encoded). For every coalition $S \subseteq N$,
  $$v(S) := \sum_{\substack{e \in E \\ e \subseteq S}} w(e).$$
  In particular, $v(\emptyset) = 0$ and $v(\{p\}) = 0$ for every $p \in N$.
- **Marginal contribution network (`MC-net`):** A finite set $M$ of rules $\phi_r \to w_r$ ($w_r \in \mathbb{Z}$), where each $\phi_r$ is a conjunction of literals over $N$, and $v_M(S)$ sums $w_r$ over all rules satisfied by the characteristic vector of $S$. Its *agent graph* $AG(M)$ has vertex set $N$ with an edge between any two players co-occurring in a rule; its *incidence graph* $IG(M)$ is the bipartite graph on $N \sqcup M$ connecting each player to the rules containing it.
- **Imputation:** A payoff vector $x \in \mathbb{R}^N$ satisfying *efficiency* $x(N) = v(N)$ and *individual rationality* $x_p \ge v(\{p\})$ for all $p \in N$, where $x(S) := \sum_{p \in S} x_p$. The *excess* of a coalition $S \subseteq N$ at $x$ is $e(S, x) := v(S) - x(S)$.
- **Objection, counterobjection, and bargaining set (`0810.3136v3` §6, ll. 1284–1298):**
  Let $x \in X(\mathcal{G})$ be an imputation and let $p, q \in N$ be distinct players.
  - A pair $(y, S)$ with $S \subseteq N$, $p \in S$, $q \notin S$, $y \in \mathbb{R}^S$, $y(S) = v(S)$, and $y_k > x_k$ for all $k \in S$ is an *objection of $p$ against $q$ to $x$*.
  - A pair $(z, T')$ with $T' \subseteq N$, $q \in T'$, $p \notin T'$, $z \in \mathbb{R}^{T'}$, $z(T') = v(T')$, $z_k \ge y_k$ for all $k \in T' \cap S$, and $z_k \ge x_k$ for all $k \in T' \setminus S$ is a *counterobjection to $(y, S)$*.
  - An objection is *justified* if it admits no counterobjection. The *bargaining set* $\mathcal{M}(\mathcal{G})$ is the set of imputations $x \in X(\mathcal{G})$ admitting no justified objection.
  - **Equivalence via excesses:** Writing $\delta_k := y_k - x_k$, $(y, S)$ is an objection of $p$ against $q$ iff $p \in S$, $q \notin S$, $\delta_k > 0$ for all $k \in S$, and $\sum_{k \in S} \delta_k = e(S, x)$ (which in particular requires $e(S, x) > 0$). Given $(y, S)$, a coalition $T'$ with $q \in T'$ and $p \notin T'$ supports a counterobjection $(z, T')$ iff
    $$e(T', x) \;\ge\; \sum_{k \in T' \cap S} \delta_k$$
    (if so, set $z_k := y_k$ for $k \in T' \cap S$, $z_k := x_k$ for $k \in T' \setminus S$, and add the nonnegative slack $e(T', x) - \sum_{k \in T' \cap S} \delta_k$ to $z_q$ to achieve $z(T') = v(T')$).

---

## 2. Construction (Reduction from `SUBSET SUM`)

Recall that `SUBSET SUM` (given positive integers $w_1, \dots, w_n \in \mathbb{Z}_{\ge 1}$ and target $T \in \mathbb{Z}$, decide whether there exists $A \subseteq [n]$ with $\sum_{t \in A} w_t = T$) is $\mathsf{NP}$-complete. Set $W := \sum_{t=1}^n w_t$. If $T = 0$ (YES), $T = W$ (YES), or $T < 0$ or $T > W$ (NO), output a fixed constant-size YES or NO instance on $K_3$. *(Explicitly, on $K_3 = \{a, b, c\}$ with $w(a,b) = w(a,c) = w(b,c) = 1$, the imputation $(1, 1, 1)$ is in $\mathcal{M}$ — since $e(S, x) \le -1$ for all $|S| \le 2$ — giving a `SUBSET SUM` NO instance, while $(0, 3, 0)$ is not in $\mathcal{M}$ — since $((\tfrac{1}{2}, \tfrac{1}{2}), \{a, c\})$ is a justified objection of $a$ against $b$ as $y_a = \tfrac{1}{2} > 0 = x_a$, $y_c = \tfrac{1}{2} > 0 = x_c$, $e(\{b, c\}, x) = -2 < 0$, and $e(\{b\}, x) = -3 < 0$ — giving a YES instance.)*

Otherwise, $1 \le T < W$ (hence $n \ge 2$ and $W \ge 2$). Construct the graph game $G = \langle (N, E), w \rangle$ on $n + 3$ players
$$N := \{i,\; j,\; u_0,\; u_1,\; \dots,\; u_n\}$$
with underlying graph $K_{2, n+1} + \{i, j\}$ ($2n + 3$ edges) and integer weights:
$$\begin{aligned}
w(i, u_0) &:= 2T + 1, \\
w(j, u_0) &:= -(W + 4T + 2), \\
w(i, u_t) &:= -w_t, \qquad w(j, u_t) := w_t \qquad (t = 1, \dots, n), \\
w(i, j)   &:= 2W + T + 3.
\end{aligned}$$
Define the payoff vector $x \in \mathbb{Z}_{\ge 0}^N$ by
$$x_i := 1, \qquad x_j := W - T + 1, \qquad x_{u_0} := 0, \qquad x_{u_t} := 0 \;\; (t = 1, \dots, n).$$

**Size and imputation check:**
1. Every edge weight and payoff has magnitude at most $\max(W + 4T + 2,\, 2W + T + 3) \le 5W - 2$ (since $T \le W - 1$ gives $W + 4T + 2 \le 5W - 2$ and $2W + T + 3 \le 3W + 2 \le 5W - 2$ for $W \ge 2$), and $|N| = n + 3$, $|E| = 2n + 3$. Thus $(G, x)$ is constructed in deterministic logspace (hence polynomial time) in the binary encoding length of $(w_1, \dots, w_n, T)$.
2. **Individual rationality:** $v(\{p\}) = 0 \le x_p$ for all $p \in N$ (since $x_i = 1$, $x_j = W - T + 1 \ge 2$, and $x_p = 0$ otherwise).
3. **Efficiency:**
   $$v(N) = w(i, j) + w(i, u_0) + w(j, u_0) + \sum_{t=1}^n (-w_t + w_t) = (2W + T + 3) + (2T + 1) - (W + 4T + 2) = W - T + 2 = x_i + x_j = x(N).$$
   Hence $x \in X(G)$.

---

## 3. Main Theorem

**Theorem 1.** *With $(G, x)$ as above (for $1 \le T < W$), $x \notin \mathcal{M}(G)$ if and only if there exists $A \subseteq [n]$ with $\sum_{t \in A} w_t = T$. Moreover, $\mathrm{tw}(G) = \mathrm{pw}(G) = 2$. Therefore, `In-BargainingSet` is $\mathsf{coNP}$-hard on planar, series-parallel, treewidth-$2$, pathwidth-$2$ graph games (even when the input vector is guaranteed to be an integer imputation supported on $2$ players).*

### Proof

**Treewidth and pathwidth.** The graph $(N, E) = K_{2, n+1} + \{i, j\}$ contains the triangle $\{i, j, u_0\}$, so $\mathrm{tw}(G) \ge 2$. Conversely, the path of $n + 1$ bags $B_t := \{i, j, u_t\}$ ($t = 0, 1, \dots, n$) connected as $B_0 - B_1 - \dots - B_n$ has maximum bag size $3$, covers every vertex on a connected subpath ($\{i, j\}$ appears in every bag, $u_t$ only in $B_t$), and covers every edge ($\{i, j\} \subseteq B_0$, and $\{i, u_t\}, \{j, u_t\} \subseteq B_t$). Hence $\mathrm{tw}(G) = \mathrm{pw}(G) = 2$. (It is a 2-tree, hence planar, $K_4$-free, and series-parallel.)

**Eliminating all pairs $(p, q) \neq (i, j)$.** Let $(y, S)$ be any objection of a player $p$ against a distinct player $q$ to $x$ (so $p \in S$, $q \notin S$, $\delta_k := y_k - x_k > 0$, $\sum_{k \in S} \delta_k = e(S, x) > 0$).

- **Case 1: $q \in \{u_0, u_1, \dots, u_n\}$.** We have $x_q = 0 = v(\{q\})$, so $e(\{q\}, x) = 0$. Since $q \notin S$, the coalition $T' = \{q\}$ (with $z_q = 0$) satisfies $T' \cap S = \emptyset$ and $e(T', x) = 0$, hence counterobjects to $(y, S)$.

- **Case 2: $q = i$ (and $p \neq i$).** Since $i \notin S$:
  - If $j \notin S$, then $S \subseteq \{u_0, \dots, u_n\}$ is an independent set, so $v(S) = 0$ and $e(S, x) \le 0$, impossible.
  - Thus $j \in S$, which gives
    $$e(S, x) = -(W + 4T + 2)\,\mathbf{1}_{u_0 \in S} + \sum_{t \in S \cap [n]} w_t - (W - T + 1) \;\le\; T - 1 - (W + 4T + 2)\,\mathbf{1}_{u_0 \in S}.$$
  - Since $e(S, x) > 0$ and $T - 1 < W + 4T + 2$, we must have $u_0 \notin S$ (and in particular $p \neq u_0$).
  - Hence $T' := \{i, u_0\}$ satisfies $i \in T'$, $p \notin T'$, $T' \cap S = \emptyset$, and $e(T', x) = (2T + 1) - 1 = 2T \ge 0$. Thus $T'$ (with $z_i = 1, z_{u_0} = 2T$) counterobjects to $(y, S)$.

- **Case 3: $q = j$ and $p \in \{u_0, u_1, \dots, u_n\}$.** Since $j \notin S$:
  - If $i \notin S$, then $S$ is an independent set, so $v(S) = 0$ and $e(S, x) \le 0$, impossible.
  - Thus $i \in S$, so
    $$e(S, x) = (2T + 1)\,\mathbf{1}_{u_0 \in S} - \sum_{t \in S \cap [n]} w_t - 1 \;\le\; 2T.$$
    In particular, $\delta_i = y_i - x_i \le e(S, x) \le 2T$.
  - Since $p \notin \{i, j\}$, the coalition $T' := \{j, i\}$ satisfies $j \in T'$ and $p \notin T'$, with excess
    $$e(\{i, j\}, x) = w(i, j) - x_i - x_j = (2W + T + 3) - 1 - (W - T + 1) = W + 2T + 1 > 2T.$$
  - Since $T' \cap S = \{i\}$ and $e(T', x) > 2T \ge \delta_i$, $T'$ (with $z_j = x_j$, $z_i = x_i + e(\{i, j\}, x) > y_i$) counterobjects to $(y, S)$.

**Analyzing the unique remaining pair $(p, q) = (i, j)$.** Let $(y, S)$ be an objection of $i$ against $j$ ($i \in S$, $j \notin S$). Write $A := S \cap [n] \subseteq [n]$ (identifying $t \in [n]$ with $u_t$). Because $j \notin S$,
$$e(S, x) = (2T + 1)\,\mathbf{1}_{u_0 \in S} - \sum_{t \in A} w_t - 1.$$
Since $e(S, x) > 0$, we must have $u_0 \in S$, i.e., $S = \{i, u_0\} \cup \{u_t : t \in A\}$, and
$$e(S, x) = 2T - \sum_{t \in A} w_t.$$

Now consider any coalition $T' \subseteq N$ with $j \in T'$ and $i \notin T'$, and write $B := \{t \in [n] : u_t \in T'\}$. Its excess minus the required transfer on $T' \cap S$ is
$$F(T') := e(T', x) - \sum_{k \in T' \cap S} \delta_k = \sum_{t \in B \setminus A} w_t + \sum_{t \in B \cap A} (w_t - \delta_t) - (W + 4T + 2 + \delta_{u_0})\,\mathbf{1}_{u_0 \in T'} - (W - T + 1).$$
Player $j$ has no counterobjection to $(y, S)$ if and only if $\max_{T' \ni j,\, T' \not\ni i} F(T') < 0$. Because $W + 4T + 2 + \delta_{u_0} > 0$ and $w_t > 0$ for all $t$, the maximum of $F(T')$ is attained by taking $u_0 \notin T'$, including every $t \notin A$, and including $t \in A$ whenever $w_t - \delta_t > 0$:
$$\max_{\substack{T' \ni j \\ T' \not\ni i}} F(T') = \sum_{t \notin A} w_t + \sum_{t \in A} \max(0, w_t - \delta_t) - (W - T + 1).$$
Using $W = \sum_{t \notin A} w_t + \sum_{t \in A} w_t$ and $w_t - \max(0, w_t - \delta_t) = \min(\delta_t, w_t)$, this equals
$$(T - 1) - \sum_{t \in A} \min(\delta_t, w_t).$$
Therefore, $(y, S)$ is a justified objection of $i$ against $j$ if and only if
$$\sum_{t \in A} \min(\delta_t, w_t) \;>\; T - 1.$$

- **($\Rightarrow$) Suppose $x \notin \mathcal{M}(G)$.** By Cases 1–3, there exists a justified objection $(y, S)$ of $i$ against $j$, with $A = \{t \in [n] : u_t \in S\}$ and $\delta_k = y_k - x_k > 0$ satisfying $\delta_i + \delta_{u_0} + \sum_{t \in A} \delta_t = e(S, x) = 2T - \sum_{t \in A} w_t$ and $\sum_{t \in A} \min(\delta_t, w_t) > T - 1$. Then:
  1. $\sum_{t \in A} w_t \ge \sum_{t \in A} \min(\delta_t, w_t) > T - 1$. Since $w_t, T \in \mathbb{Z}$, $\sum_{t \in A} w_t \ge T$.
  2. $2T - \sum_{t \in A} w_t = \delta_i + \delta_{u_0} + \sum_{t \in A} \delta_t > \sum_{t \in A} \delta_t \ge \sum_{t \in A} \min(\delta_t, w_t) > T - 1$, so $\sum_{t \in A} w_t < T + 1$. Since $w_t, T \in \mathbb{Z}$, $\sum_{t \in A} w_t \le T$.

  Hence $\sum_{t \in A} w_t = T$, so $(w_1, \dots, w_n, T)$ is a YES-instance of `SUBSET SUM`.

- **($\Leftarrow$) Suppose $\sum_{t \in A} w_t = T$ for some $A \subseteq [n]$.** Since $T \ge 1$, $A$ is nonempty. Let $S := \{i, u_0\} \cup \{u_t : t \in A\}$, so $e(S, x) = 2T - T = T$. Define $y \in \mathbb{Q}^S$ by $y_k := x_k + \delta_k$, where
  $$\delta_i := \frac{1}{4}, \qquad \delta_{u_0} := \frac{1}{4}, \qquad \delta_{u_t} := \frac{2T - 1}{2T}\, w_t \quad (t \in A).$$
  Since $T \ge 1$ and $w_t \ge 1$, we have $\delta_k > 0$ for all $k \in S$ and $0 < \delta_{u_t} < w_t$ for all $t \in A$. Moreover,
  $$\sum_{k \in S} \delta_k = \frac{1}{4} + \frac{1}{4} + \frac{2T - 1}{2T} \sum_{t \in A} w_t = \frac{1}{2} + \left(T - \frac{1}{2}\right) = T = e(S, x),$$
  so $y(S) = v(S)$ and $(y, S)$ is an objection of $i$ against $j$. Finally,
  $$\sum_{t \in A} \min(\delta_{u_t}, w_t) = \sum_{t \in A} \delta_{u_t} = T - \frac{1}{2} > T - 1,$$
  so $\max_{T' \ni j,\, T' \not\ni i} F(T') = -\frac{1}{2} < 0$. Thus no counterobjection exists, $(y, S)$ is justified, and $x \notin \mathcal{M}(G)$. $\square$

---

## 4. Corollary for MC-Nets (`AG` and `IG`) & Variant Robustness

**Corollary 1.** *`In-BargainingSet` is $\mathsf{coNP}$-hard on marginal contribution networks whose agent graph has treewidth $2$ (`MCN(AG)`) and on marginal contribution networks whose incidence graph has treewidth $2$ (`MCN(IG)`), settling all three `open` cells in Row 3 of Table 3 of Greco–Malizia–Palopoli–Scarcello (*AIJ* 2011).*

*Proof.* Given $(G, x)$ from Theorem 1 (or the $K_3$ base cases), form the positive-literal MC-net $M_G$ having one binary rule $r_e : (a \land b) \to w(e)$ for each edge $e = \{a, b\} \in E$. Clearly $v_{M_G}(S) = v_G(S)$ for all $S \subseteq N$, so $x \in \mathcal{M}(M_G) \iff x \in \mathcal{M}(G)$. The agent graph $AG(M_G)$ equals $(N, E)$, so $\mathrm{tw}(AG(M_G)) = \mathrm{pw}(AG(M_G)) = 2$ (and for $K_3$, $\mathrm{tw} = 2$). For the incidence graph $IG(M_G)$, take the path of bags $B_t = \{i, j, u_t\}$ ($t = 0, \dots, n$), attach a leaf bag $\{i, j, r_{\{i,j\}}\}$ to $B_0$, and for each $t \in \{0, \dots, n\}$ attach the two leaf bags $\{i, u_t, r_{\{i,u_t\}}\}$ and $\{j, u_t, r_{\{j,u_t\}}\}$ to $B_t$. Every bag has size $3$, every edge of $IG(M_G)$ lies in a bag, and every vertex induces a connected subtree (each rule vertex $r_e$ lies in a single leaf bag; $u_t$ lies in $B_t$ and its two leaves; $i, j$ lie in a connected star-of-bags around the path $B_0 - \dots - B_n$). Thus $\mathrm{tw}(IG(M_G)) = 2$ (since $IG(M_G)$ contains the subdivided $K_3$ cycle $i - r_{\{i,j\}} - j - r_{\{j,u_0\}} - u_0 - r_{\{i,u_0\}} - i$, so $\mathrm{tw} \ge 2$). (For the $K_3$ base cases, use root bag $\{a, b, c\}$ with three leaf bags $\{a, b, r_{\{a,b\}}\}, \{a, c, r_{\{a,c\}}\}, \{b, c, r_{\{b,c\}}\}$.) $\square$

**Remark 1 (Robustness across all standard bargaining-set variants).**
The proof of Theorem 1 goes through verbatim under any combination of:
1. $y(S) \le v(S)$ instead of $y(S) = v(S)$ (in ($\Rightarrow$), $2T - \sum_{t \in A} w_t = e(S, x) \ge \sum_{k \in S} \delta_k > T - 1$ still forces $\sum_{t \in A} w_t \le T$; in ($\Leftarrow$), our witness achieves equality $y(S) = v(S)$).
2. $z(T') \le v(T')$ instead of $z(T') = v(T')$ (in ($\Leftarrow$), $\max F(T') = -\frac{1}{2} < 0$ still rules out any $z$ with $z(T') \le v(T')$; in ($\Rightarrow$), all counterobjections achieve equality $z(T') = v(T')$).
3. Weak objections ($y_k \ge x_k$ for all $k \in S$ and $y_p > x_p$) instead of strict objections ($y_k > x_k$ for all $k \in S$): in Cases 2–3, $e(S, x) \ge \delta_p > 0$ still holds; in ($\Rightarrow$) for $(i, j)$, $\delta_i > 0$ and $\delta_k \ge 0$ still give $2T - \sum_{t \in A} w_t \ge \delta_i + \sum_{t \in A} \delta_t > \sum_{t \in A} \min(\delta_t, w_t) > T - 1$; in ($\Leftarrow$), our witness satisfies $\delta_k > 0$ strictly for all $k \in S$.
4. Strict counterobjection payoff $z_q > x_q$ for $q \in \{i, j\}$: in Case 2 ($e(\{i, u_0\}, x) = 2T \ge 2$) and Case 3 ($e(\{i, j\}, x) = W + 2T + 1 > 2T + 1$), $z_q$ can already be raised strictly above $x_q$ (setting $z_i = x_i + 1, z_{u_0} = 2T - 1$ and $z_j = x_j + 1, z_i = x_i + W + 2T$, respectively). If $z_j > x_j$ is also required against $(i, j)$ in Case 4, replacing $(w_t, T)$ by $(2w_t, 2T)$ (so $W' = 2W$, $T' = 2T$, $x_j' = 2W - 2T + 1$, $w'(i, j) = 4W + 2T + 3$) yields $\max F(T') = (2T - 1) - \sum_{t \in A} \min(\delta_{u_t}, 2w_t)$; then $\max F(T') \le 0$ forces $\sum_{t \in A} 2w_t \ge 2T - 1$ (hence $\ge 2T$ by evenness) and $4T - \sum_{t \in A} 2w_t > 2T - 1$ (hence $\le 2T$ by evenness), so $\sum_{t \in A} w_t = T$, while the explicit witness still satisfies $\max F(T') = -\frac{1}{2} < 0$. (For $q \notin \{i, j\}$ in Case 1, $x_q = v(\{q\}) = 0$, matching `0810.3136v3` Property (1).)
