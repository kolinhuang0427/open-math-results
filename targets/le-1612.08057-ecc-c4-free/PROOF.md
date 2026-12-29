# Proof: `NP`-Completeness of `EDGE CLIQUE COVER` on $(K_4, C_4)$-Free Graphs and `COMPLETE WIDTH` on $(4K_1, 2K_2)$-Free Graphs

**Target:** `arXiv:1612.08057v1` (Van Bang Le, Sheng-Lung Peng, *On the complete width and edge clique cover problems*, *Journal of Combinatorial Optimization* **36**(2):532–548, `doi:10.1007/s10878-016-0106-9`; *COCOON 2015*, pp. 537–547, `doi:10.1007/978-3-319-21398-9_42`), `revised-joco.tex` L953:

> *"So, an obvious open question is: What is the computational complexity of \textsc{complete width} on $2K_2$-free graphs? Equivalently, what is the computational complexity of \textsc{edge clique cover} on $C_4$-free graphs?"*

**Answer:** Both problems are **`NP`-complete** — in fact, \textsc{edge clique cover} remains `NP`-complete on **$(K_4, C_4)$-free** graphs, and equivalently (by `Proposition~\ref{prop:cow-ecc}`, $\mathrm{cow}(G') = \theta_{\mathrm{e}}(\overline{G'})$) \textsc{complete width} remains `NP`-complete on **$(4K_1, 2K_2)$-free** graphs.

*(Explicit non-claim: The separate question on \textsc{complete width} for trees at `revised-joco.tex` L955 is not claimed here.)*

---

## Theorem

1. \textsc{edge clique cover} is `NP`-complete when restricted to $(K_4, C_4)$-free graphs.
2. \textsc{complete width} is `NP`-complete when restricted to $(4K_1, 2K_2)$-free graphs.

### Membership in `NP`
Given a graph $H = (V, E)$ and an integer $k$, a certificate for $\theta_{\mathrm{e}}(H) \le k$ is a list of $k$ subsets $Q_1, \dots, Q_k \subseteq V$. One verifies in $O(k|V|^2)$ time that every $Q_i$ induces a clique in $H$ and every edge $uv \in E$ is contained in at least one $Q_i$. For \textsc{complete width}, $\mathrm{cow}(G') = \theta_{\mathrm{e}}(\overline{G'})$ (`Proposition~\ref{prop:cow-ecc}`), so the same certificate works on $\overline{G'}$ (as $k$ independent sets of $G'$ covering all non-edges of $G'$).

Moreover, (2) follows immediately from (1) by taking the graph complement $G' := \overline{H}$ in $O(|V(H)|^2)$ time: $H$ is $(K_4, C_4)$-free iff $\overline{H}$ is $(4K_1, \overline{C_4})$-free, and $\overline{C_4} \cong 2K_2$.

---

## 1. Step 1: `VERTEX COVER` on Simple Cubic Graphs of Girth $\ge 5$

We start from \textsc{vertex cover} on simple cubic ($3$-regular) graphs, which is `NP`-complete (Garey, Johnson, and Stockmeyer, 1976, *Theoret. Comput. Sci.* **1**(3):237–267, `doi:10.1016/0304-3975(76)90059-1`).

Let $\mathrm{Pet}$ denote the Petersen graph on vertex set $\{0, 1, \dots, 9\}$ with edges:
- outer $5$-cycle: $(i, (i+1) \bmod 5)$ for $0 \le i \le 4$;
- inner $5$-star: $(5+i, 5+(i+2) \bmod 5)$ for $0 \le i \le 4$;
- spokes: $(i, 5+i)$ for $0 \le i \le 4$.

Recall (and verified exhaustively in `verify.py`) that $\mathrm{Pet}$ is simple, $3$-regular, and has girth $5$. Let $\mathrm{Pet}^- := \mathrm{Pet} - (0, 1)$ be obtained by deleting the single edge $(0, 1)$. Define the $12$-vertex edge gadget $J$ on $V(\mathrm{Pet}^-) \sqcup \{x, y\}$ with edge set
$$E(J) := E(\mathrm{Pet}^-) \cup \{(x, y),\; (x, 0),\; (y, 1)\}.$$

**Lemma 1 (Edge gadget properties).**
1. In $J$, $\deg_J(x) = \deg_J(y) = 2$, every vertex in $V(\mathrm{Pet}^-)$ has degree $3$, and $\mathrm{dist}_{\mathrm{Pet}^-}(0, 1) = 4$.
2. For each pair $(b_u, b_v) \in \{0, 1\}^2$, let $f(b_u, b_v)$ denote the minimum size of a subset $C \subseteq V(J)$ covering all edges of $E(J)$, subject to $x \in C$ if $b_u = 0$ and $y \in C$ if $b_v = 0$. Then:
   $$f(0, 0) = 8, \qquad f(0, 1) = f(1, 0) = f(1, 1) = 7.$$

*Proof.* (1) Deleting $(0, 1)$ lowers the degrees of $0$ and $1$ from $3$ to $2$; adding $(x, 0)$ and $(y, 1)$ restores them to $3$, while $x$ and $y$ have degree $2$ inside $J$. Since $\mathrm{Pet}$ has girth $5$, every path between $0$ and $1$ in $\mathrm{Pet} - (0, 1)$ has length at least $5 - 1 = 4$ (and $0 - 4 - 3 - 2 - 1$ has length $4$).

(2) First observe that $\alpha(\mathrm{Pet}) = 4$ and $\mathrm{vc}(\mathrm{Pet}) = 6$: since $\mathrm{Pet}$ is $3$-regular on $10$ vertices, any independent set $I$ satisfies $3|I| \le 3(10 - |I|)$, so $|I| \le 5$; equality $|I| = 5$ would force $\mathrm{Pet}$ to be bipartite, impossible because $0-1-2-3-4-0$ is a $5$-cycle. Hence $\alpha(\mathrm{Pet}) \le 4$. Conversely, $I_0 := \{0, 2, 8, 9\}$ is an independent set of size $4$, so $C_0 := V(\mathrm{Pet}) \setminus I_0 = \{1, 3, 4, 5, 6, 7\}$ is a vertex cover of $\mathrm{Pet}$ of size $6$ with $0 \notin C_0$ and $1 \in C_0$. Applying the automorphism of $\mathrm{Pet}$ given by $(0\;1)(2\;4)(5\;6)(7\;9)(8)$ yields a vertex cover $C_1 := \{0, 2, 3, 5, 6, 9\}$ of size $6$ with $0 \in C_1$ and $1 \notin C_1$.

*Upper bounds:*
- $C_0 \cup \{x\}$ has size $7$, covers $E(\mathrm{Pet}^-)$ (since $C_0$ covers $\mathrm{Pet}$), covers $(x, y)$ and $(x, 0)$ via $x$, covers $(y, 1)$ via $1 \in C_0$, and contains $x$. Thus $f(0, 1) \le 7$.
- $C_1 \cup \{y\}$ has size $7$, covers $E(\mathrm{Pet}^-)$, covers $(x, y)$ and $(y, 1)$ via $y$, covers $(x, 0)$ via $0 \in C_1$, and contains $y$. Thus $f(1, 0) \le 7$ and $f(1, 1) \le f(1, 0) \le 7$.
- $C_0 \cup \{x, y\}$ has size $8$, covers $E(J)$, and contains both $x$ and $y$. Thus $f(0, 0) \le 8$.

*Lower bounds:* We first show $\mathrm{vc}(\mathrm{Pet}^-) = 6$. Suppose for contradiction that $\mathrm{Pet}^-$ has a vertex cover of size $\le 5$; its complement $I$ is an independent set of size $\ge 5$ in $\mathrm{Pet}^-$. Since $\alpha(\mathrm{Pet}) = 4$, $I$ cannot be independent in $\mathrm{Pet}$, so $\{0, 1\} \subseteq I$. Then $I \setminus \{0, 1\}$ is an independent set of size $\ge 3$ in $\mathrm{Pet} - (N_{\mathrm{Pet}}[0] \cup N_{\mathrm{Pet}}[1]) = \mathrm{Pet}[\{3, 7, 8, 9\}]$. Yet the edges $(3, 8)$ and $(7, 9)$ form a matching of size $2$ on $\{3, 7, 8, 9\}$, so $\alpha(\mathrm{Pet}[\{3, 7, 8, 9\}]) = 2$, contradiction. Thus $\mathrm{vc}(\mathrm{Pet}^-) = 6$.

Now let $C \subseteq V(J)$ cover $E(J)$, and set $C_P := C \cap V(\mathrm{Pet}^-)$ and $C_{xy} := C \cap \{x, y\}$. Then $|C_P| \ge \mathrm{vc}(\mathrm{Pet}^-) = 6$, and $|C_{xy}| \ge 1$ to cover $(x, y)$, giving $|C| = |C_P| + |C_{xy}| \ge 7$; hence $f(0, 1), f(1, 0), f(1, 1) \ge 7$. When $b_u = b_v = 0$, we are forced to have $C_{xy} = \{x, y\}$, so $|C| \ge 6 + 2 = 8$; hence $f(0, 0) \ge 8$. $\square$

**Construction of $G$.** Given a simple cubic graph $G_0 = (V_0, E_0)$:
Replace every edge $e = uv \in E_0$ by a fresh copy $J_e$ of the gadget $J$, adding the two edges $(u, x_e)$ and $(y_e, v)$ (fixing an arbitrary orientation $u \to v$ of $e$). Call the resulting graph $G = (V, E)$.

- **Size:** $|V| = |V_0| + 12|E_0| = 19|V_0|$ and $|E| = 19|E_0| = \frac{57}{2}|V_0|$ (computable in $O(|V_0|)$ time).
- **Simple and $3$-regular:** Every $u \in V_0$ retains degree $3$ (each incident edge $e$ contributes one edge $(u, x_e)$ or $(v, y_e)$); every $x_e, y_e$ gains degree $+1$ from $(u, x_e)$ or $(y_e, v)$ to reach degree $3$; every vertex of $\mathrm{Pet}^-_e$ has degree $3$.
- **Girth $\ge 5$:** Consider any simple cycle $K$ of $G$.
  - If $K$ lies wholly inside some $\mathrm{Pet}^-_e$, then $|K| \ge 5$ since $\mathrm{girth}(\mathrm{Pet}) = 5$.
  - If $K$ enters some $\mathrm{Pet}^-_e$ and leaves it, it must traverse a path inside $\mathrm{Pet}^-_e$ between the only two portal vertices $0_e$ and $1_e$ (length $\ge \mathrm{dist}_{\mathrm{Pet}^-}(0, 1) = 4$), plus the two edges $(x_e, 0_e)$ and $(y_e, 1_e)$, so $|K| \ge 4 + 2 = 6$.
  - If $K$ avoids all $\mathrm{Pet}^-_e$, then $K$ is obtained from a simple cycle of $G_0$ (length $\ge 3$) by replacing each edge with the length-$3$ path $u - x_e - y_e - v$, so $|K| \ge 9$.
  Thus $\mathrm{girth}(G) \ge 5$ (no $C_3$, no $C_4$).
- **Exact vertex cover shift:** For every $S_0 \subseteq V_0$, the minimum extension of $S_0$ to a vertex cover of $G$ optimizes independently over each gadget $J_e$ ($e = uv \in E_0$), contributing $f(\mathbf{1}_{u \in S_0}, \mathbf{1}_{v \in S_0}) = 7 + \mathbf{1}_{u \notin S_0 \land v \notin S_0}$ by Lemma 1(2).
  - If $S_0$ is a vertex cover of $G_0$, every edge has at least one endpoint in $S_0$, so $\mathrm{vc}(G) \le |S_0| + 7|E_0|$.
  - Conversely, let $S$ be any vertex cover of $G$ and set $S_0 := S \cap V_0$. For each uncovered edge $e = uv \in E_0$ (i.e., $u, v \notin S_0$), $S \cap V(J_e)$ contributes $8 = 7 + 1$ (instead of $7$); adding $u$ to $S_0$ and replacing $S \cap V(J_e)$ by an optimal cover of size $7$ for $(1, \mathbf{1}_{v \in S_0})$ yields a vertex cover of $G$ of size $\le |S|$ with strictly fewer uncovered edges in $E_0$. Repeating produces a vertex cover $S'_0$ of $G_0$ with $|S'_0| + 7|E_0| \le |S|$.
  Hence $\mathrm{vc}(G) = \mathrm{vc}(G_0) + 7|E_0|$.

---

## 2. Step 2: Reduction to `EDGE CLIQUE COVER` on $(K_4, C_4)$-Free Graphs

Given a simple $3$-regular graph $G = (V, E)$ of girth $\ge 5$ ($n := |V|$, $m := |E| = 3n/2$), build a graph $H$ as follows:

1. For each vertex $u \in V$, create a vertex-disjoint gadget $W_u$ consisting of:
   - a **center** vertex $z_u$;
   - a **rim** $6$-cycle $v_{u,0} - v_{u,1} - v_{u,2} - v_{u,3} - v_{u,4} - v_{u,5} - v_{u,0}$, with rim edges $e_{u,r} := \{v_{u,r}, v_{u,(r+1)\bmod 6}\}$ ($0 \le r \le 5$), all joined to $z_u$ (forming a $6$-wheel with spokes $s_{u,r} := \{z_u, v_{u,r}\}$ and wheel triangles $T_{u,r} := \{z_u, v_{u,r}, v_{u,(r+1)\bmod 6}\}$);
   - two private **tip** vertices $w_{u,1}, w_{u,3}$, where $w_{u,j}$ ($j \in \{1, 3\}$) is adjacent only to $v_{u,j}$ and $v_{u,j+1}$ (forming private tip triangles $R_{u,j} := \{w_{u,j}, v_{u,j}, v_{u,j+1}\}$).
   Notice that the three **odd** rim edges $e_{u,0}, e_{u,2}, e_{u,4}$ are pairwise vertex-disjoint.
2. Since $\deg_G(u) = 3$, assign the three edges of $G$ incident to $u$ bijectively to the three odd rim edges $e_{u,0}, e_{u,2}, e_{u,4}$.
3. For each edge $e = uv \in E$, **identify** the assigned odd rim edge $e_{u,r_u} = (v_{u,r_u}, v_{u,r_u+1})$ of $W_u$ with the assigned odd rim edge $e_{v,r_v} = (v_{v,r_v}, v_{v,r_v+1})$ of $W_v$ (identifying $v_{u,r_u} = v_{v,r_v}$ and $v_{u,r_u+1} = v_{v,r_v+1}$). Call the set of $m$ resulting identified edges $E_{\mathrm{shared}}$.

*(Size: $|V(H)| = 9n - 2m = 6n$ and $|E(H)| = 16n - m = \frac{29}{2}n$; clearly constructible in $O(n)$ time. Notice that every rim vertex belongs to **exactly two** wheels — because the three odd rim edges $e_{u,0}, e_{u,2}, e_{u,4}$ partition all $6$ rim vertices of $W_u$ into three disjoint pairs, and each pair is glued to exactly one other wheel! Also, each edge $e \in E(H) \setminus E_{\mathrm{shared}}$ belongs to a unique wheel $W_u$, while each $e \in E_{\mathrm{shared}}$ belongs to exactly two wheels $W_u, W_v$ with $uv \in E$.)*

### Lemma 2 ($H$ is $(K_4, C_4)$-free, and its triangles are exactly $\{T_{u,r}, R_{u,1}, R_{u,3}\}$)

*Proof.* First observe that every vertex of $H$ is one of three types: a **tip** $w_{u,j}$ (degree $2$, whose two neighbors are adjacent), a **center** $z_u$ (whose neighborhood is the $6$ rim vertices of $W_u$), or a **rim vertex** (which belongs to exactly two wheels $W_u, W_v$ with $uv \in E$, namely as an endpoint of their unique shared edge $e = uv \in E_{\mathrm{shared}}$).

Also observe that **two distinct wheels $W_u, W_v$ intersect if and only if $uv \in E$, in which case $V(W_u) \cap V(W_v)$ is precisely the two endpoints of the shared edge $e = uv \in E_{\mathrm{shared}}$.** (Why can no third identification merge two rim vertices of $W_u$ or force an unintended intersection? Because for every $u$, the three odd rim edges $e_{u,0}, e_{u,2}, e_{u,4}$ are pairwise vertex-disjoint, so every equivalence class of identified rim vertices has size **exactly $2$**, consisting of one endpoint from $W_u$ and one endpoint from $W_v$ for a unique edge $uv \in E$!)

Consequently, the subgraph induced by the rim vertices of $W_u$ is an **induced $C_6$** (if two non-adjacent rim vertices $x, y$ of $W_u$ were adjacent in $H$ via some other wheel $W_v$, then both $x$ and $y$ would belong to $V(W_u) \cap V(W_v)$, forcing $V(W_u) \cap V(W_v)$ to be a single edge $xy$ — contradicting that $x, y$ are non-adjacent in $W_u$!).

**1. Triangles and $K_4$-freeness.** Let $K$ be any triangle in $H$:
- If $K$ contains a tip $w_{u,j}$, then $K$ must be $\{w_{u,j}, v_{u,j}, v_{u,j+1}\} = R_{u,j}$.
- If $K$ contains a center $z_u$, then the other two vertices lie in $N_H(z_u)$ (the rim of $W_u$, which induces $C_6$), so they must be adjacent on the rim, making $K = T_{u,r}$ for some $0 \le r \le 5$.
- Could $K = \{a, b, c\}$ consist solely of rim vertices? Assign each edge $ab, bc, ca$ to a wheel containing it, say $W_{u_1}, W_{u_2}, W_{u_3}$.
  - They cannot all be the same wheel $W_u$ (the rim of $W_u$ is an induced $C_6$, triangle-free).
  - If two edges lie in $W_u$ and one in $W_v$ ($v \ne u$), say $ab, bc \in E(W_u)$ and $ca \in E(W_v)$, then $a, c \in V(W_u) \cap V(W_v)$, so $ca$ is the shared edge of $W_u, W_v$ and lies in $E(W_u)$ as well — putting $a, b, c$ all in $W_u$, contradiction.
  - If $u_1, u_2, u_3$ are pairwise distinct, then $a \in V(W_{u_1}) \cap V(W_{u_3})$, $b \in V(W_{u_1}) \cap V(W_{u_2})$, and $c \in V(W_{u_2}) \cap V(W_{u_3})$, so $u_1 - u_2 - u_3 - u_1$ is a triangle in $G$, contradicting $\mathrm{girth}(G) \ge 5$.

Thus the triangles of $H$ are precisely $\{T_{u,r} : u \in V, 0 \le r \le 5\} \cup \{R_{u,1}, R_{u,3} : u \in V\}$. Since no $4$-vertex clique exists among these (every tip has degree $2$, and every center's neighborhood induces the triangle-free graph $C_6$), $H$ is **$K_4$-free**.

**2. $C_4$-freeness.** Suppose for contradiction that $H$ contains an induced $4$-cycle $C = (a, b, c, d)$ (edges $ab, bc, cd, da$; non-edges $ac, bd$):
- $C$ cannot contain any tip $w_{u,j}$ (its two neighbors are adjacent).
- Suppose $C$ contains a center $z_u$, say $a = z_u$. Then $b, d$ are two non-adjacent rim vertices of $W_u$. The vertex $c \notin N_H[z_u]$ is a common neighbor of $b$ and $d$:
  - $c$ cannot be a tip (already ruled out).
  - $c$ cannot be a center $z_v$ ($v \ne u$), because then $b, d \in V(W_u) \cap V(W_v)$, forcing $bd \in E_{\mathrm{shared}} \subseteq E(H)$, contradiction.
  - So $c$ is a rim vertex outside $W_u$. The edge $bc$ lies in some wheel $W_v$ ($v \ne u$, since $c \notin W_u$), and $cd$ lies in some wheel $W_{v'}$ ($v' \ne u$). Then $b \in V(W_u) \cap V(W_v)$ and $d \in V(W_u) \cap V(W_{v'})$, so $uv, uv' \in E$. If $v = v'$, then $b, d \in V(W_u) \cap V(W_v)$ forces $bd \in E(H)$, contradiction. If $v \ne v'$, then $c \in V(W_v) \cap V(W_{v'})$ forces $vv' \in E$, so $u - v - v' - u$ is a triangle in $G$, contradicting $\mathrm{girth}(G) \ge 5$.
- Otherwise, $a, b, c, d$ are all rim vertices. Assign the four edges $ab, bc, cd, da$ to wheels $W_{u_1}, W_{u_2}, W_{u_3}, W_{u_4}$ containing them. Note that each consecutive pair shares a rim vertex, so consecutive indices in the cyclic order $(u_1, u_2, u_3, u_4)$ are either equal or adjacent in $G$. Let $U := \{u_1, u_2, u_3, u_4\} \subseteq V$.
  - $|U| = 1$: all four vertices lie in one wheel's rim (an induced $C_6$), impossible.
  - $|U| = 2$, say $U = \{u, v\}$ with $uv \in E$: then $a, b, c, d \in V(W_u) \cup V(W_v)$, where $V(W_u) \cap V(W_v) = \{p, q\}$ with $pq \in E_{\mathrm{shared}}$ and no edges join $W_u \setminus W_v$ to $W_v \setminus W_u$. A $4$-cycle in $W_u \cup W_v$ cannot lie entirely in $W_u$ or $W_v$ (rims are induced $C_6$'s), cannot split $2 + 2$ across $(W_u \setminus W_v, W_v \setminus W_u)$ (no edges between them), and cannot put $p, q$ together with one vertex from each side ($pq$ is a chord!). The remaining possibility is $3$ vertices in $W_u$ and $1$ vertex $x \in W_v \setminus W_u$ (or symmetric), forcing $x$'s two neighbors in $C$ to be $p$ and $q$, which are adjacent (chord $pq$!), contradiction.
  - $|U| = 3$, say $U = \{u, v, w\}$: up to cyclic shift and relabeling, the sequence $(u_1, u_2, u_3, u_4)$ is either $(u, u, v, w)$ or $(u, v, u, w)$. In the first case, consecutive distinct entries give all three edges $uv, vw, wu$, forming a $C_3$ in $G$ and contradicting $\mathrm{girth}(G) \ge 5$. In the second case ($ab, cd \in E(W_u)$, $bc \in E(W_v)$, $da \in E(W_w)$), we have $b, c \in V(W_u) \cap V(W_v)$ and $d, a \in V(W_u) \cap V(W_w)$, so both $bc$ and $da$ are shared edges belonging to $E(W_u)$ as well — placing all four vertices $a, b, c, d$ in the rim of $W_u$, contradicting that it induces $C_6$.
  - $|U| = 4$: $(u_1, u_2, u_3, u_4)$ is a $4$-cycle in $G$, contradicting $\mathrm{girth}(G) \ge 5$.

Hence $H$ is **$(K_4, C_4)$-free**. $\square$

### Lemma 3 (Exact equivalence $\theta_{\mathrm{e}}(H) = 5|V(G)| + \mathrm{vc}(G)$)

*Proof.* First, for any vertex $u \in V$ and any subset $S \subseteq \{e_{u,0}, e_{u,2}, e_{u,4}\}$ of its three odd rim edges, let $h(S)$ be the minimum number of cliques inside $W_u$ (each a $K_2$ or one of the $8$ triangles of $W_u$) that cover all $13$ non-shared edges of $W_u$ (the $6$ spokes, the $3$ even rim edges $e_{u,1}, e_{u,3}, e_{u,5}$, and the $4$ tip edges incident to $w_{u,1}, w_{u,3}$) together with every edge in $S$. We claim:
$$h(\emptyset) = 5, \qquad h(S) = 6 \quad \text{for every nonempty } S \subseteq \{e_{u,0}, e_{u,2}, e_{u,4}\}.$$

- *Upper bounds:*
  - For $S = \emptyset$: $\{R_{u,1}, R_{u,3}, T_{u,1}, T_{u,3}, T_{u,5}\}$ has size $5$ and covers the $4$ tip edges, all $3$ even rim edges $e_{u,1}, e_{u,3}, e_{u,5}$, and all $6$ spokes (since $T_{u,1}$ covers $s_{u,1}, s_{u,2}$, $T_{u,3}$ covers $s_{u,3}, s_{u,4}$, and $T_{u,5}$ covers $s_{u,5}, s_{u,0}$). Hence $h(\emptyset) \le 5$.
  - For any $S \subseteq \{e_{u,0}, e_{u,2}, e_{u,4}\}$: $\{R_{u,1}, R_{u,3}, T_{u,0}, T_{u,2}, T_{u,4}, e_{u,5}\}$ (where $e_{u,5}$ is a $K_2$) has size $6$ and covers the $4$ tip edges, all $3$ even rim edges, all $6$ spokes, **and all three odd rim edges** $e_{u,0}, e_{u,2}, e_{u,4}$. Hence $h(S) \le 6$.
- *Lower bounds:*
  - Let $\mathcal{C}_u$ be any minimum cover of the $13$ non-shared edges of $W_u$ plus $S$. For each $j \in \{1, 3\}$, the two tip edges $\{w_{u,j}, v_{u,j}\}$ and $\{w_{u,j}, v_{u,j+1}\}$ belong to no triangle other than $R_{u,j}$. If $R_{u,j} \notin \mathcal{C}_u$, then $\mathcal{C}_u$ must contain both tip edges as separate $K_2$'s; replacing those two $K_2$'s by $R_{u,j}$ strictly reduces $|\mathcal{C}_u|$ while covering $e_{u,j}$ as well. Hence $R_{u,1}, R_{u,3} \in \mathcal{C}_u$.
  - Let $\mathcal{C}'_u := \mathcal{C}_u \setminus \{R_{u,1}, R_{u,3}\}$. Then $\mathcal{C}'_u$ must cover all $6$ spokes, the even rim edge $e_{u,5}$, and all edges of $S$, using only triangles from $\{T_{u,0}, \dots, T_{u,5}\}$ and $K_2$'s.
  - Each clique in $\mathcal{C}'_u$ covers at most $2$ spokes (only $T_{u,r}$ covers $2$ spokes; every $K_2$ covers at most $1$). Thus $|\mathcal{C}'_u| \ge 3$, proving $h(\emptyset) \ge 2 + 3 = 5$.
  - Moreover, if $|\mathcal{C}'_u| = 3$, then $\mathcal{C}'_u$ must consist of $3$ spoke-disjoint wheel triangles partitioning the $6$ spokes into $3$ adjacent pairs. On the $6$-cycle, there are exactly two such partitions: $\{T_{u,0}, T_{u,2}, T_{u,4}\}$ and $\{T_{u,1}, T_{u,3}, T_{u,5}\}$. The first leaves $e_{u,5}$ uncovered; the second leaves all three odd rim edges $e_{u,0}, e_{u,2}, e_{u,4}$ uncovered, which is impossible when $S \ne \emptyset$. Thus $|\mathcal{C}'_u| \ge 4$ whenever $S \ne \emptyset$, giving $h(S) \ge 2 + 4 = 6$.

Now prove $\theta_{\mathrm{e}}(H) = 5n + \mathrm{vc}(G)$:
- **($\le$):** Given a vertex cover $U \subseteq V$ of $G$, take for each $u \in U$ the size-$6$ cover $\{R_{u,1}, R_{u,3}, T_{u,0}, T_{u,2}, T_{u,4}, e_{u,5}\}$ of $W_u$ (covering all non-shared edges of $W_u$ and all $3$ incident shared edges), and for each $u \notin U$ the size-$5$ cover $\{R_{u,1}, R_{u,3}, T_{u,1}, T_{u,3}, T_{u,5}\}$ (covering all non-shared edges of $W_u$). Since every $e = uv \in E_{\mathrm{shared}}$ has at least one endpoint in $U$, every edge of $H$ is covered. Total size: $6|U| + 5(n - |U|) = 5n + |U|$. Thus $\theta_{\mathrm{e}}(H) \le 5n + \mathrm{vc}(G)$.
- **($\ge$):** Let $\mathcal{C}$ be any edge clique cover of $H$. By Lemma 2, every clique in $\mathcal{C}$ is either a $K_2$ or one of the $8n$ triangles $\{T_{u,r}, R_{u,1}, R_{u,3}\}$, each belonging to a unique wheel $W_u$. Partition $\mathcal{C}$ into $\mathcal{C}_{\mathrm{shared}}$ (all $K_2$'s equal to some $e \in E_{\mathrm{shared}}$) and pairwise disjoint sets $\mathcal{C}_u$ ($u \in V$, all remaining cliques of $\mathcal{C}$ lying inside $W_u$).
  - For each $e = uv \in E_{\mathrm{shared}}$: if $e \in \mathcal{C}_{\mathrm{shared}}$, delete $e$ from $\mathcal{C}_{\mathrm{shared}}$ and replace $\mathcal{C}_u$ by the size-$6$ cover $\{R_{u,1}, R_{u,3}, T_{u,0}, T_{u,2}, T_{u,4}, e_{u,5}\}$ (which covers all $13$ non-shared edges of $W_u$ and all $3$ odd rim edges of $W_u$; since the original $|\mathcal{C}_u| \ge h(\emptyset) = 5$, this increases $|\mathcal{C}_u|$ by at most $1$ — and by $0$ if already replaced for a previous edge incident to $u$ — while decreasing $|\mathcal{C}_{\mathrm{shared}}|$ by $1$, so total size does not increase!).
  - After processing all edges in $\mathcal{C}_{\mathrm{shared}}$, we obtain an edge clique cover $\mathcal{C}' = \bigsqcup_{u \in V} \mathcal{C}'_u$ of $H$ with $|\mathcal{C}'| \le |\mathcal{C}|$ and $\mathcal{C}'_{\mathrm{shared}} = \emptyset$.
  - For each $u \in V$, let $S_u \subseteq \{e_{u,0}, e_{u,2}, e_{u,4}\}$ be the set of shared edges covered by $\mathcal{C}'_u$. Since every $e = uv \in E_{\mathrm{shared}}$ must be covered by $\mathcal{C}'_u$ or $\mathcal{C}'_v$, the set $U := \{u \in V \mid S_u \ne \emptyset\}$ is a **vertex cover** of $G$. Moreover, $|\mathcal{C}'_u| \ge h(S_u) = 5 + \mathbf{1}_{u \in U}$ for every $u \in V$. Hence
    $$|\mathcal{C}| \ge |\mathcal{C}'| = \sum_{u \in V} |\mathcal{C}'_u| \ge \sum_{u \in V} (5 + \mathbf{1}_{u \in U}) = 5n + |U| \ge 5n + \mathrm{vc}(G). \quad\square$$

Combining Steps 1 and 2: given a simple cubic graph $G_0 = (V_0, E_0)$ and integer $k$, construct $G$ on $n = 19|V_0|$ vertices and $H$ on $6n = 114|V_0|$ vertices in polynomial time. Then $H$ is $(K_4, C_4)$-free and
$$\theta_{\mathrm{e}}(H) \le 5n + 7|E_0| + k \iff \mathrm{vc}(G_0) \le k.$$
Taking the complement $\overline{H}$ gives a $(4K_1, 2K_2)$-free graph with $\mathrm{cow}(\overline{H}) = \theta_{\mathrm{e}}(H) \le 5n + 7|E_0| + k \iff \mathrm{vc}(G_0) \le k$. $\blacksquare$

---

## References

- V. B. Le, S.-L. Peng, *On the complete width and edge clique cover problems*, `arXiv:1612.08057v1` (2016); *Journal of Combinatorial Optimization* **36**(2):532–548, `doi:10.1007/s10878-016-0106-9`. Conference version: *COCOON 2015*, *LNCS*, pp. 537–547, `doi:10.1007/978-3-319-21398-9_42`.
- M. R. Garey, D. S. Johnson, L. Stockmeyer, *Some simplified NP-complete graph problems*, *Theoretical Computer Science* **1**(3):237–267 (1976), `doi:10.1016/0304-3975(76)90059-1`.
