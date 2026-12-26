# Proof: Exact Competitive Ratio $5/3$ for Greedy Max Strategies on Simple Graphs

We settle the question from Section 7 (p. 35:14) of Hefetz, Kupferman, Lellouche, and Vardi (*MFCS 2018*, `doi:10.4230/LIPIcs.MFCS.2018.35`): on connected simple weighted graphs $G = \langle V, E, w \rangle$ with non-negative edge weights $w : E \to [0, \infty)$, the worst-case competitive ratio of greedy strategies for **max** is **exactly $\frac{5}{3}$** (strictly better than $2$).

The proof replaces the strategy in Theorem 7 (p. 35:10) by a simpler, completely self-contained greedy-prefix strategy $\pi'_{\min}$ and exploits simplicity (absence of loops and parallel edges) in the critical single-edge case $s_1 = 1$, which eliminates the $+\frac{1}{2} d_1$ rounding term at $s_1 = 1$ and sharpens the universal ratio from $2$ to $\frac{5}{3}$.

---

## Theorem 1 (Upper Bound $\frac{5}{3}$ on Simple Graphs)

Let $G = \langle V, E, w \rangle$ be a connected simple undirected graph on $n = |V| \ge 2$ vertices with edge weights $w : E \to [0, \infty)$, and let $g_{\max} \in \Pi_{\max}$ be **any** greedy strategy for **max**. Then
$$\operatorname{val}_{\max}(\pi^*_{\max}) \le \frac{5}{3}\,\operatorname{val}_{\max}(g_{\max}).$$
Moreover, if $d_1 := \max_{e \in E} w(e) > 0$, then
$$\operatorname{val}_{\max}(\pi^*_{\max}) \le \min\!\left(\frac{5}{3},\; \frac{3}{2} + \frac{d_1}{w(\mathrm{MST}(G))}\right)\operatorname{val}_{\max}(g_{\max}).$$

### Proof

If $w(e) = 0$ for all $e \in E$, then $\operatorname{val}_{\max}(\pi^*_{\max}) = \operatorname{val}_{\max}(g_{\max}) = 0$ and the first inequality holds trivially. Assume henceforth that $d_1 := \max_{e \in E} w(e) > 0$.

#### Step 1: Decompose a worst-case greedy play

Let $\pi_{\min} \in \Pi_{\min}$ be a strategy attaining $\operatorname{val}_{\max}(g_{\max}) = w(g_{\max}, \pi_{\min})$, and let
$$e_1, e_2, \dots, e_{n-1}$$
be the sequence of edges chosen in order during the play $T(g_{\max}, \pi_{\min})$: odd-indexed edges are chosen by **max** (following $g_{\max}$) and even-indexed edges by **min** (following $\pi_{\min}$). Define:
- $E_{\mathrm{odd}} := \{e_1, e_3, \dots, e_{2p - 1}\}$, where $p := \lceil (n - 1)/2 \rceil$ is the number of moves of **max**;
- $E_{\mathrm{even}} := \{e_2, e_4, \dots, e_{2r}\}$, where $r := \lfloor (n - 1)/2 \rfloor$ is the number of moves of **min**.

Note that $p = r$ if $n - 1$ is even, and $p = r + 1$ if $n - 1$ is odd. Also $E_{\mathrm{odd}} \sqcup E_{\mathrm{even}}$ is a spanning tree of $G$ with $\operatorname{val}_{\max}(g_{\max}) = w(E_{\mathrm{odd}}) + w(E_{\mathrm{even}})$.

Because $g_{\max}$ always selects a maximum-weight legal edge and the set of legal edges $M(F)$ can only shrink as edges are added, the weights of **max**'s moves are non-increasing:
$$w(e_1) \ge w(e_3) \ge \dots \ge w(e_{2p - 1}) \ge 0.$$
Group the edges of $E_{\mathrm{odd}}$ by equal weight: let $d_1 > d_2 > \dots > d_k \ge 0$ be the distinct weights appearing in $E_{\mathrm{odd}}$, and let $t_i \ge 1$ be the multiplicity of $d_i$ in $E_{\mathrm{odd}}$ for each $1 \le i \le k$. Notice $d_1 = \max_{e \in E} w(e) > 0$, because $M(\emptyset) = E$ (as $G$ is simple and thus loop-free) and $g_{\max}$ chooses $e_1$ on turn 1.

Let $k' \in \{1, \dots, k\}$ be the largest index with $d_{k'} > 0$, and set $d_{k'+1} := 0$. Thus
$$d_1 > d_2 > \dots > d_{k'} > d_{k'+1} = 0.$$
For each $i \in \{1, \dots, k\}$, define the prefix counts
$$s_i := \sum_{q=1}^i t_q, \qquad t'_i := 2 s_i.$$
(Note $s_k = p$, and $1 \le s_1 < s_2 < \dots < s_{k'} \le p$.) For each $i \in \{1, \dots, k'\}$ with $s_i \le r$, define the prefix of **min**'s moves
$$A_i := \{e_2, e_4, \dots, e_{2 s_i}\} \subseteq E_{\mathrm{even}},$$
which has size $|A_i| = s_i$, and let $F^{\mathrm{grd}}_i := \{e_1, e_2, \dots, e_{t'_i}\}$ be the forest obtained after **min**'s $s_i$-th move in $T(g_{\max}, \pi_{\min})$. Let $E_{t'_i} \subseteq E$ be the set of all edges of $G$ whose two endpoints lie in the same connected component of $(V, F^{\mathrm{grd}}_i)$.

We record two standard facts for every $i \in \{1, \dots, k'\}$ with $s_i \le r$:

1. **Rank bound:** If $(V, F^{\mathrm{grd}}_i)$ has connected components $V_1, \dots, V_c$, then since $F^{\mathrm{grd}}_i$ is a forest with $t'_i$ edges, $\sum_{\ell=1}^c (|V_\ell| - 1) = t'_i$. Every forest $E' \subseteq E$ intersects each induced subgraph $G[V_\ell]$ in at most $|V_\ell| - 1$ edges, so
   $$|E' \cap E_{t'_i}| \le \sum_{\ell=1}^c (|V_\ell| - 1) = t'_i = 2 s_i.$$
2. **Weight threshold:** Suppose $e \in E$ satisfies $w(e) > d_{i+1}$. If $i < k$, then $s_i < p$, so turn $t'_i + 1$ exists in $T(g_{\max}, \pi_{\min})$ and **max** picks $e_{t'_i + 1}$ of weight $d_{i+1}$ from $M(F^{\mathrm{grd}}_i)$. Since $g_{\max}$ is greedy and $w(e) > d_{i+1}$, we must have $e \notin M(F^{\mathrm{grd}}_i)$, meaning either $e \in F^{\mathrm{grd}}_i$ or $F^{\mathrm{grd}}_i \cup \{e\}$ contains a cycle; in both cases both endpoints of $e$ lie in the same connected component of $(V, F^{\mathrm{grd}}_i)$, so $e \in E_{t'_i}$. If $i = k$ (which only happens with $s_i \le r$ when $n - 1$ is even and $s_k = r$), then $E_{t'_k} = E$ because $F^{\mathrm{grd}}_k$ is a spanning tree. Thus in all cases with $s_i \le r$,
   $$\{e \in E : w(e) > d_{i+1}\} \subseteq E_{t'_i}.$$

#### Step 2: Define the counter-strategy $\pi'_{\min}$

Define $\pi'_{\min} \in \Pi_{\min}$ as follows. Given any odd-size forest $F \in \mathcal{F}_G^{\mathrm{odd}}$ with $M(F) \neq \emptyset$:
- If $M(F) \cap E_{\mathrm{even}} \neq \emptyset$, let $\pi'_{\min}(F)$ be the edge $e_{2q} \in M(F) \cap E_{\mathrm{even}}$ with the **smallest** index $2q$.
- Otherwise, let $\pi'_{\min}(F)$ be an arbitrary edge in $M(F)$.

Clearly $\pi'_{\min}$ is a valid strategy for **min**. Let $\pi^*_{\max} \in \Pi_{\max}$ be an optimal strategy for **max**, and let $E' = \{e'_1, e'_2, \dots, e'_{n-1}\}$ be the edge set of $T(\pi^*_{\max}, \pi'_{\min})$. For each $m \in \{0, 1, \dots, r - 1\}$, write $F'_{2m+1} := \{e'_1, \dots, e'_{2m+1}\}$ for the forest immediately before **min**'s $(m+1)$-st move $e'_{2m+2} = \pi'_{\min}(F'_{2m+1})$.

Note that $\operatorname{val}_{\max}(\pi^*_{\max}) \le w(E')$, so it suffices to prove
$$w(E') \le \frac{5}{3}\,\operatorname{val}_{\max}(g_{\max}) \qquad \text{and} \qquad w(E') \le \left(\frac{3}{2} + \frac{d_1}{w(\mathrm{MST}(G))}\right)\operatorname{val}_{\max}(g_{\max}).$$

#### Step 3: Prefix intersection bounds using simplicity

For each $i \in \{1, \dots, k'\}$, define
$$B_i := \{e \in E' \setminus E_{\mathrm{even}} : w(e) > d_{i+1}\},$$
and define the integer upper bound
$$U_i := \begin{cases} 1 & \text{if } s_i = 1, \\ \lceil 3 s_i / 2 \rceil & \text{if } s_i \ge 2. \end{cases}$$

**Claim.** For every $i \in \{1, \dots, k'\}$, we have $|B_i| \le U_i$.

*Proof of Claim.* We consider two cases depending on whether $s_i \le r$.

- **Case 1: $s_i \le r$.** By Step 1(2), $B_i \subseteq (E' \setminus E_{\mathrm{even}}) \cap E_{t'_i}$. Moreover, $A_i = \{e_2, \dots, e_{2s_i}\} \subseteq F^{\mathrm{grd}}_i \subseteq E_{t'_i}$ and $A_i \subseteq E_{\mathrm{even}}$. Writing $c_i := |E' \cap E_{t'_i} \cap E_{\mathrm{even}}|$, Step 1(1) gives
  $$|B_i| \le |E' \cap E_{t'_i}| - c_i \le 2 s_i - c_i.$$
  - *Subcase 1a: $s_i = 1$ (hence $i = 1$, $A_1 = \{e_2\}$, $r \ge 1$).* We claim $e_2 \in E'$, so $c_1 \ge 1$ and $|B_1| \le 2 - 1 = 1 = U_1$. Indeed, if $e'_1 = e_2$, then $e_2 \in E'$. If $e'_1 \neq e_2$, then because $G$ is **simple** (no self-loops and no parallel edges), the two distinct edges $e'_1$ and $e_2$ form an acyclic subgraph, so $e_2 \in M(F'_1) \cap E_{\mathrm{even}}$. Being the smallest-index edge in $E_{\mathrm{even}}$, $e_2$ is necessarily selected by $\pi'_{\min}(F'_1) = e'_2$, hence $e_2 \in E'$.
  - *Subcase 1b: $s_i \ge 2$.* Let $q_i := \lfloor s_i / 2 \rfloor$. Then $1 \le q_i \le s_i \le r$. For every $m \in \{0, 1, \dots, q_i - 1\}$, we have
    $$|F'_{2m+1}| = 2m + 1 \le 2(q_i - 1) + 1 = 2 q_i - 1 \le s_i - 1 < s_i = |A_i|.$$
    Since both $F'_{2m+1}$ and $A_i$ are forests (independent sets in the cycle matroid of $G$), the independent set exchange property yields an edge $e \in A_i \setminus F'_{2m+1}$ such that $F'_{2m+1} \cup \{e\}$ is acyclic, i.e., $e \in M(F'_{2m+1}) \cap A_i$. Because $A_i$ is a prefix of $E_{\mathrm{even}}$ and $\pi'_{\min}$ selects the smallest-index legal edge in $E_{\mathrm{even}}$, the chosen edge $e'_{2m+2} = \pi'_{\min}(F'_{2m+1})$ belongs to $A_i$. Since $e'_2, e'_4, \dots, e'_{2 q_i}$ are pairwise distinct and lie in $A_i \subseteq E_{t'_i} \cap E_{\mathrm{even}}$, we obtain $c_i \ge q_i = \lfloor s_i / 2 \rfloor$. Therefore
    $$|B_i| \le 2 s_i - \lfloor s_i / 2 \rfloor = \lceil 3 s_i / 2 \rceil = U_i.$$

- **Case 2: $s_i > r$.** Since $s_i \le p \le r + 1$, this occurs only when $n - 1$ is odd ($p = r + 1$), $k' = k$, and $i = k$ (so $s_k = p = r + 1$, $n - 1 = 2 s_k - 1$, and $|E_{\mathrm{even}}| = r = s_k - 1$). Here $|B_k| \le |E' \setminus E_{\mathrm{even}}| = (2 s_k - 1) - |E' \cap E_{\mathrm{even}}|$.
  - *Subcase 2a: $s_k = 1$ (i.e., $n = 2$).* Then $|E'| = 1$, so $|B_1| \le 1 = U_1$.
  - *Subcase 2b: $s_k = 2$ (i.e., $n = 4$).* Then $r = 1$ and $E_{\mathrm{even}} = \{e_2\}$. By the exact same simplicity argument as Subcase 1a, either $e'_1 = e_2$ or $\pi'_{\min}(F'_1) = e'_2 = e_2$, so $e_2 \in E'$ and $|E' \cap E_{\mathrm{even}}| \ge 1$. Hence $|B_k| \le 3 - 1 = 2 < 3 = U_k$.
  - *Subcase 2c: $s_k \ge 3$.* Let $q := \lfloor (s_k - 1)/2 \rfloor$. Then $1 \le q \le s_k - 1 = r$. For every $m \in \{0, 1, \dots, q - 1\}$,
    $$|F'_{2m+1}| = 2m + 1 \le 2q - 1 \le s_k - 2 < s_k - 1 = |E_{\mathrm{even}}|.$$
    By independent set exchange between $F'_{2m+1}$ and $E_{\mathrm{even}}$, we have $M(F'_{2m+1}) \cap E_{\mathrm{even}} \neq \emptyset$, so $\pi'_{\min}$ chooses an edge of $E_{\mathrm{even}}$ on each of its first $q$ moves. Hence $|E' \cap E_{\mathrm{even}}| \ge q = \lfloor (s_k - 1)/2 \rfloor$, and
    $$|B_k| \le 2 s_k - 1 - \lfloor (s_k - 1)/2 \rfloor \le \lceil 3 s_k / 2 \rceil = U_k.$$
    (Check: if $s_k = 2\ell$, the middle expression is $4\ell - 1 - (\ell - 1) = 3\ell = \lceil 3 s_k / 2 \rceil$; if $s_k = 2\ell + 1$, it is $4\ell + 1 - \ell = 3\ell + 1 < 3\ell + 2 = \lceil 3 s_k / 2 \rceil$.)

This completes the proof of the Claim. $\square$

#### Step 4: Abel summation and rounding bound

Let $W_{\mathrm{odd}} := w(E_{\mathrm{odd}}) = \sum_{\ell=1}^{k'} d_\ell t_\ell$. Every edge $e \in E' \setminus E_{\mathrm{even}}$ with $w(e) > 0$ satisfies $d_{u+1} < w(e) \le d_u$ for a unique $u \in \{1, \dots, k'\}$ (since $d_1 = \max_{e' \in E} w(e')$ and $d_{k'+1} = 0$), so $e \in B_i$ precisely for $i \in \{u, \dots, k'\}$, and $\sum_{i=u}^{k'} (d_i - d_{i+1}) = d_u - d_{k'+1} = d_u \ge w(e)$. Edges with $w(e) = 0$ contribute $0$. Summing over $e \in E' \setminus E_{\mathrm{even}}$ and applying the Claim (since $d_i - d_{i+1} > 0$ for all $1 \le i \le k'$) gives:
$$w(E' \setminus E_{\mathrm{even}}) \le \sum_{i=1}^{k'} (d_i - d_{i+1}) |B_i| \le \sum_{i=1}^{k'} (d_i - d_{i+1}) U_i.$$

Write $U_i = \frac{3}{2} s_i + \delta_i$, where
$$\delta_i = \begin{cases} -\frac{1}{2} & \text{if } s_i = 1, \\ 0 & \text{if } s_i \text{ is even}, \\ +\frac{1}{2} & \text{if } s_i \ge 3 \text{ is odd}. \end{cases}$$
Because $s_i = \sum_{\ell=1}^i t_\ell$ and $d_{k'+1} = 0$, swapping the order of summation yields
$$\sum_{i=1}^{k'} (d_i - d_{i+1}) s_i = \sum_{\ell=1}^{k'} t_\ell \sum_{i=\ell}^{k'} (d_i - d_{i+1}) = \sum_{\ell=1}^{k'} d_\ell t_\ell = W_{\mathrm{odd}}.$$
Hence
$$w(E' \setminus E_{\mathrm{even}}) \le \frac{3}{2} W_{\mathrm{odd}} + \Delta, \qquad \Delta := \sum_{i=1}^{k'} (d_i - d_{i+1}) \delta_i.$$

We bound $\Delta$ in two ways:

1. **Bound $\Delta \le \frac{1}{6} W_{\mathrm{odd}}$:**
   - If $s_{k'} \le 2$, then $s_i \le 2$ and thus $\delta_i \le 0$ for every $i \in \{1, \dots, k'\}$. Since $d_i - d_{i+1} > 0$, we have $\Delta \le 0 \le \frac{1}{6} W_{\mathrm{odd}}$.
   - If $s_{k'} \ge 3$, let $j \in \{1, \dots, k'\}$ be the smallest index with $s_j \ge 3$. For all $i < j$ we have $\delta_i \le 0$, and for all $i \ge j$ we have $\delta_i \le \frac{1}{2}$. Therefore
     $$\Delta \le \sum_{i=j}^{k'} (d_i - d_{i+1}) \cdot \frac{1}{2} = \frac{1}{2}(d_j - d_{k'+1}) = \frac{1}{2} d_j.$$
     Since $d_\ell \ge d_j > 0$ for all $\ell \in \{1, \dots, j\}$ and $\sum_{\ell=1}^j t_\ell = s_j \ge 3$, we have
     $$W_{\mathrm{odd}} = \sum_{\ell=1}^{k'} d_\ell t_\ell \ge \sum_{\ell=1}^j d_\ell t_\ell \ge d_j \sum_{\ell=1}^j t_\ell = d_j s_j \ge 3 d_j,$$
     so $\Delta \le \frac{1}{2} d_j \le \frac{1}{6} W_{\mathrm{odd}}$.

   In both cases, $w(E' \setminus E_{\mathrm{even}}) \le \left(\frac{3}{2} + \frac{1}{6}\right) W_{\mathrm{odd}} = \frac{5}{3} W_{\mathrm{odd}}$.

2. **Bound $\Delta \le \frac{d_1}{w(\mathrm{MST}(G))} W_{\mathrm{odd}}$:** Since $\delta_i \le \frac{1}{2}$ for all $i$ and $d_i - d_{i+1} > 0$, we have $\Delta \le \frac{1}{2} \sum_{i=1}^{k'} (d_i - d_{i+1}) = \frac{1}{2} d_1$. By the proof of Theorem 4 (p. 35:8), $W_{\mathrm{odd}} \ge \frac{1}{2} w(\mathrm{MST}(G))$ (indeed, before **max**'s $(m+1)$-st move, the $2m$ chosen edges cannot span the $2m+1$ heaviest edges of $\mathrm{MST}(G)$, so $w(e_{2m+1})$ is at least the $(2m+1)$-st heaviest MST edge weight). Since $w(\mathrm{MST}(G)) \ge d_1 > 0$, we obtain $\Delta \le \frac{1}{2} d_1 \le \frac{d_1}{w(\mathrm{MST}(G))} W_{\mathrm{odd}}$.

Finally, since $E' \cap E_{\mathrm{even}} \subseteq E_{\mathrm{even}}$ and all edge weights are non-negative, $w(E' \cap E_{\mathrm{even}}) \le w(E_{\mathrm{even}})$. Letting $\alpha := \min\!\bigl(\frac{5}{3},\, \frac{3}{2} + \frac{d_1}{w(\mathrm{MST}(G))}\bigr) \ge \frac{3}{2} > 1$, we conclude:
$$\operatorname{val}_{\max}(\pi^*_{\max}) \le w(E') = w(E' \cap E_{\mathrm{even}}) + w(E' \setminus E_{\mathrm{even}}) \le w(E_{\mathrm{even}}) + \alpha W_{\mathrm{odd}} \le \alpha\bigl(w(E_{\mathrm{even}}) + W_{\mathrm{odd}}\bigr) = \alpha\,\operatorname{val}_{\max}(g_{\max}). \qquad \square$$

*(Remark: The same proof works verbatim for multigraphs if $U_1$ is set to $2$ when $s_1 = 1$ and noting $|B_k| \le |E'| = 3 = U_k$ directly in Subcase 2b, giving $\Delta \le \frac{1}{2} d_1 \le \frac{d_1}{w(\mathrm{MST}(G))} W_{\mathrm{odd}}$ and recovering Theorem 7 of the paper cleanly without needing a case-by-case restriction on the prefix index in $\pi'_{\min}$.)*

---

## Proposition 2 (Exact Tightness: $G_3$ Achieves $\frac{5}{3}$)

Consider the graph $G_3 = \langle V, E, w \rangle$ (Theorem 8, p. 35:11, at $n = 3$) defined by:
- $V = \{v_0, v_1, v_2, v_3, u_1, u_2, u_3\}$ ($7$ vertices);
- $E_1 = \{v_0 v_1, v_1 v_2, v_2 v_3\}$ (weight $1$ each);
- $T_1 = \{v_0 u_1, u_1 u_2, u_2 u_3\}$ (weight $1$ each);
- $T_0 = \{u_1 u_3, u_3 v_0, v_0 u_2\}$ (weight $0$ each);
- $E = E_1 \cup T_1 \cup T_0$ ($9$ edges).

Then $G_3$ is connected and **simple** (the edges $T_1 \cup T_0$ are the $6$ distinct edges of $K_4$ on $\{v_0, u_1, u_2, u_3\}$, and $E_1$ is a path on $\{v_0, v_1, v_2, v_3\}$ intersecting $K_4$ only at $v_0$), with $w : E \to \{0, 1\}$, $w(\mathrm{MST}(G_3)) = 6$, $\operatorname{val}_{\max}(\pi^*_{\max}) = 5$, and $\operatorname{val}_{\max}(g_{\max}) = 3$ for the greedy strategy $g_{\max}$ that prioritizes $E_1$ before $T_1$. Hence the competitive ratio is exactly $\frac{5}{3}$.

### Proof

Every edge of $E_1$ is a bridge of $G_3$, so every spanning tree of $G_3$ consists of all $3$ edges of $E_1$ (total weight $3$) together with a spanning tree of $K_4$ on $\{v_0, u_1, u_2, u_3\}$ (whose edges lie in $T_1 \cup T_0$). The game has $7 - 1 = 6$ turns ($3$ moves per player).

- **Upper bound on greedy strategy ($\operatorname{val}_{\max}(g_{\max}) \le 3$):** Let $g_{\max}$ be a greedy strategy that prefers edges of $E_1$ over $T_1$. On turns 1, 3, and 5, **max** claims the three edges of $E_1$ (each of weight $1$). On turns 2, 4, and 6, **min** responds by claiming the three edges of the spanning tree $T_0$ of $K_4$ (each of weight $0$, all legal because $E_1$ contains no edges inside $K_4$). The resulting spanning tree is $E_1 \cup T_0$, of weight $3$. (In fact $\operatorname{val}_{\max}(g_{\max}) = 3$, since $E_1$ is contained in every spanning tree.)
- **Lower bound on optimal strategy ($\operatorname{val}_{\max}(\pi^*_{\max}) \ge 5$):** Let **max** pick edges of $T_1$ whenever a legal edge of $T_1$ exists (and an arbitrary legal edge otherwise). Since $|T_1| = 3$ and **max** moves at turns 1, 3, and 5, Lemma 2 (p. 35:6) guarantees that the resulting spanning tree contains at least $\lceil 3/2 \rceil = 2$ edges of $T_1$ (at turn 1, $0 < 3$; at turn 3, $2 < 3$; so by independent set exchange **max** claims a legal edge of $T_1$ on both turns 1 and 3). Since every spanning tree also contains all $3$ bridges of $E_1$, the resulting spanning tree has weight at least $3 + 2 = 5$. (In fact $\operatorname{val}_{\max}(\pi^*_{\max}) = 5$, because **min** can claim a legal edge of $T_0$ on turn 2, after which $K_4$ has rank $3$ with at least one edge of $T_0$, so at most $2$ edges of $T_1$ can be included.)

Thus $\operatorname{val}_{\max}(\pi^*_{\max}) / \operatorname{val}_{\max}(g_{\max}) = \frac{5}{3}$, matching Theorem 1. $\square$

---

## Corollary 3 (Strictly Positive Pairwise-Distinct Weights)

Even if edge weights are restricted to be strictly positive and pairwise distinct (so that the greedy strategy $g_{\max}$ is **unique**), the supremum of $\operatorname{val}_{\max}(\pi^*_{\max}) / \operatorname{val}_{\max}(g_{\max})$ over all connected simple weighted graphs is still exactly $\frac{5}{3}$.

### Proof

For any integer $t \ge 6$, let $M = t^2$ and $\varepsilon = t$, and define strictly positive pairwise-distinct weights on $G_3$ by:
- $E_1$: $M,\; M - \varepsilon,\; M - 2\varepsilon$;
- $T_1$: $M - 3\varepsilon,\; M - 4\varepsilon,\; M - 5\varepsilon$;
- $T_0$: $1,\; 2,\; 3$.

Since $t \ge 6$, we have $M - 5\varepsilon = t(t - 5) \ge 6 > 3$, so all $9$ weights are strictly ordered: $M > M - \varepsilon > M - 2\varepsilon > M - 3\varepsilon > M - 4\varepsilon > M - 5\varepsilon > 3 > 2 > 1 > 0$.
- The unique greedy strategy $g_{\max}$ must pick the three edges of $E_1$ on turns 1, 3, and 5 (as all three remain legal and strictly outweigh every edge of $T_1 \cup T_0$), while **min** picks the three edges of $T_0$ on turns 2, 4, and 6, yielding $\operatorname{val}_{\max}(g_{\max}) = (3M - 3\varepsilon) + 6$.
- As in Proposition 2, **max** can guarantee at least $2$ edges of $T_1$ (by Lemma 2, contributing at least $(M - 4\varepsilon) + (M - 5\varepsilon) = 2M - 9\varepsilon$), all $3$ bridges of $E_1$ must appear (contributing $3M - 3\varepsilon$), and the remaining edge lies in $T_0$ (weight $\ge 1$), so $\operatorname{val}_{\max}(\pi^*_{\max}) \ge 5M - 12\varepsilon + 1$.

Combining with Theorem 1 gives
$$\frac{5t^2 - 12t + 1}{3t^2 - 3t + 6} \le \frac{\operatorname{val}_{\max}(\pi^*_{\max})}{\operatorname{val}_{\max}(g_{\max})} \le \frac{5}{3}$$
for all integers $t \ge 6$. Letting $t \to \infty$ yields $\lim_{t \to \infty} \frac{\operatorname{val}_{\max}(\pi^*_{\max})}{\operatorname{val}_{\max}(g_{\max})} = \frac{5}{3}$. $\square$
