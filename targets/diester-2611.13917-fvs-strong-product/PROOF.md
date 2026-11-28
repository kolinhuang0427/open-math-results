# Proof: Intractability of $\mathrm{Feedback Vertex Set}$ on $G \boxtimes P_\ell$ for Odd $\ell$ When $\mathrm{FVS}$ Is Tractable on $G$ (`arXiv:2611.13917v1` Question 7.3)

We resolve Question 7.3 of Diester, Kühn, Rapp, Schneider, and Ueckerdt (`arXiv:2611.13917v1`, Section 7, `arxiv.tex` lines 1160–1163) in the negative: **even on natural hereditary graph classes $\mathcal{G}$ for which $\mathrm{Feedback Vertex Set}$ ($\mathrm{FVS}$) is solvable in polynomial time, $\mathrm{FVS}$ on $\{G \boxtimes P_\ell \mid G \in \mathcal{G}\}$ is $\mathrm{NP}$-complete for odd $\ell$** (explicitly established for $\ell = 3$ and $\ell = 7$ on **planar subcubic graphs**, and for $\ell = 9$ on **subcubic graphs**).

Recall from `obs:ell_weighted_forest` (`arxiv.tex` L518–525) that for any graph $G$ and odd $\ell = 2k + 1$ ($k \ge 1$), the maximum size of an induced forest in $G \boxtimes P_\ell$ equals the maximum $\ell$-weight
$$w_{2k+1}(T) := (k + 1)|V(T)| + k\, i(T)$$
over all induced forests $T$ of $G$, where $i(T)$ is the number of isolated vertices of $T$. Equivalently, each non-isolated vertex of $T$ contributes $k + 1$ and each isolated vertex contributes $2k + 1 = \ell$. Since $|V(G \boxtimes P_\ell)| = \ell |V(G)|$, minimizing a feedback vertex set $F$ of $G \boxtimes P_\ell$ is polynomial-time equivalent to maximizing $w_\ell(T)$ over induced forests $T$ of $G$.

By Ueno, Kajimoto, and Gotoh (*Discrete Mathematics* 72 (1988), 355–360), $\mathrm{Feedback Vertex Set}$ is solvable in polynomial time on the class $\mathcal{G}_{\mathrm{sub}}$ of all subcubic graphs ($\Delta(G) \le 3$), and hence also on the class $\mathcal{G}_{\mathrm{pl\text{-}sub}} \subset \mathcal{G}_{\mathrm{sub}}$ of planar subcubic graphs. By contrast, $\mathrm{Maximum Independent Set}$ ($\alpha(H)$) is $\mathrm{NP}$-hard on $2$-connected planar cubic ($3$-regular) graphs (Garey and Johnson 1979, Problem `[GT20]`; Mohar, *J. Combin. Theory Ser. B* 82 (2001), 102–117). Every $2$-connected cubic graph is bridgeless, and therefore has a perfect matching by Petersen's Theorem, computable in polynomial time via Edmonds' blossom algorithm. For every fixed odd $\ell$, $\mathrm{Feedback Vertex Set}$ on $G \boxtimes P_\ell$ clearly lies in $\mathrm{NP}$ (checking acyclicity of $(G \boxtimes P_\ell) - F$ takes polynomial time).

---

## 1. Theorem 1 ($\ell = 3$, Planar Subcubic Graphs)

**Theorem 1.** *$\mathrm{Feedback Vertex Set}$ on $\{G \boxtimes P_3 \mid G \in \mathcal{G}_{\mathrm{pl\text{-}sub}}\}$ (equivalently, $3$-weighted $\mathrm{FVS}$ on planar subcubic graphs) is $\mathrm{NP}$-complete.*

### Construction ($B_3$ bridge)
Given a $3$-regular planar graph $H = (V(H), E(H))$ with $n = |V(H)|$ vertices and $m = \frac{3}{2}n$ edges, construct $G_H$ by replacing every edge $e = uv \in E(H)$ with a $5$-vertex gadget $B_3(e)$ having internal vertices $\{a_e, b_e, c_e, d_e, e_e\}$ and edges
$$u a_e,\quad a_e b_e,\quad b_e c_e,\quad c_e d_e,\quad b_e d_e,\quad d_e e_e,\quad e_e v.$$
- **Degree bound:** Each $v \in V(H)$ retains degree $3$; within $B_3(e)$, $\deg(a_e) = \deg(c_e) = \deg(e_e) = 2$ and $\deg(b_e) = \deg(d_e) = 3$. Hence $\Delta(G_H) = 3$.
- **Planarity:** Adding the edge $uv$ to $B_3(e)$ gives the outer cycle $u - a_e - b_e - c_e - d_e - e_e - v - u$ with a single non-crossing internal chord $b_e d_e$. Thus $B_3(e)$ embeds inside a small neighborhood of edge $uv$ in any planar embedding of $H$, so $G_H \in \mathcal{G}_{\mathrm{pl\text{-}sub}}$.

### Exact Reduction Formula
We prove that
$$\max_{T \text{ induced forest of } G_H} w_3(T) = 9m + \frac{1}{2}n + \alpha(H) = 14n + \alpha(H).$$

**Lower bound ($\ge 14n + \alpha(H)$).**
Let $I \subseteq V(H)$ be a maximum independent set of $H$ ($|I| = \alpha(H)$), and set $S := V(H) \setminus I$. Define $T \subseteq V(G_H)$ by taking $T \cap V(H) = S$ and, for each $e = uv \in E(H)$:
- if $u \notin S, v \notin S$: take $\{a_e, c_e, d_e, e_e\}$ ($a_e$ isolated, path $c_e\text{-}d_e\text{-}e_e$; weight $3 + 6 = 9$);
- if $u \notin S, v \in S$: take $\{a_e, c_e, d_e, e_e\}$ ($a_e$ isolated, path $c_e\text{-}d_e\text{-}e_e\text{-}v$; internal weight $3 + 6 = 9$);
- if $u \in S, v \notin S$: take $\{a_e, b_e, c_e, e_e\}$ ($e_e$ isolated, path $u\text{-}a_e\text{-}b_e\text{-}c_e$; internal weight $3 + 6 = 9$);
- if $u \in S, v \in S$: take $\{a_e, c_e, d_e, e_e\}$ (components $\{u, a_e\}$ and $\{c_e, d_e, e_e, v\}$; internal weight $2 + 6 = 8$).

In every case $a_e$ and $e_e$ lie in distinct connected components of $T \cap V(B_3(e))$, so no cycle can pass through any bridge; every component of $T$ is either an isolated vertex in $B_3(e)$, a path $c_e\text{-}d_e\text{-}e_e$, or a star/spider rooted at a single vertex $s \in S$ (with every $s \in S$ having degree $3$ in $T$, weight $2$). Hence $T$ is an induced forest with
$$w_3(T) = 9m + 2|S| - |E_H(S)|.$$
Since $H$ is $3$-regular and $I = V(H) \setminus S$ has $|E_H(I)| = 0$, we have $|S| = n - \alpha(H)$ and $|E_H(S)| = m - 3\alpha(H) = \frac{3}{2}n - 3\alpha(H)$, yielding
$$w_3(T) = 9m + 2(n - \alpha(H)) - \left(\frac{3}{2}n - 3\alpha(H)\right) = 9m + \frac{1}{2}n + \alpha(H) = 14n + \alpha(H).$$

**Upper bound ($\le 14n + \alpha(H)$).**
Let $T$ be any induced forest of $G_H$, and set $S := T \cap V(H)$. For each $u \in V(H)$, write $u_e = 1$ if $u \in S$ and $0$ otherwise; if $u$ is isolated in $T$, all three of its neighbor ports in incident bridges must lie outside $T$, so
$$\mathbf{1}[u \text{ isolated in } T] \le \sum_{e \ni u} \mathbf{1}[u \in S \text{ and } p_u(e) \notin T],$$
where $p_u(e) \in \{a_e, e_e\}$ is the port of $B_3(e)$ adjacent to $u$. Defining the charged bridge score
$$\tilde{w}_3(e) := w_3\text{-contrib}\bigl(T \cap V(B_3(e))\bigr) + \mathbf{1}[u \in S,\, a_e \notin T] + \mathbf{1}[v \in S,\, e_e \notin T],$$
where $w_3\text{-contrib}(T \cap V(B_3(e))) = 2|T \cap V(B_3(e))| + |\{x \in T \cap V(B_3(e)) : \deg_T(x) = 0\}|$ (counting edges to $u, v$), we obtain
$$w_3(T) \le 2|S| + \sum_{e = uv \in E(H)} \tilde{w}_3(e).$$
We check $\tilde{w}_3(e) \le 9 - u_e v_e$ for every induced forest $T_e := T \cap V(B_3(e))$:
1. **If $(u_e, v_e) = (0, 0)$:** no penalty terms occur; $|T_e| \le 4$ (at most $2$ vertices from the triangle $\{b_e, c_e, d_e\}$ plus $a_e, e_e$). If $b_e$ or $d_e$ is in $T_e$ alongside its adjacent port ($a_e$ or $e_e$), at most one vertex of $T_e$ can be isolated, giving weight $\le 2|T_e| + 1 \le 9$; if neither is adjacent to an in-$T_e$ port, any isolated vertex among $\{a_e, e_e\}$ forbids its neighbor ($b_e$ or $d_e$), so having both $a_e, e_e$ isolated leaves only $\{a_e, c_e, e_e\}$ ($|T_e| \le 3$, weight $\le 9$), while having at most $1$ isolated vertex among $\{a_e, e_e\}$ and at most $1$ in $\{b_e, c_e, d_e\}$ gives $\le 2|T_e| + 2 \le 10$ only if $|T_e| = 4$ with $2$ isolated vertices — impossible because any $4$-vertex forest in $B_3$ contains $\{a_e, e_e\}$ and $2$ adjacent vertices of $\{b_e, c_e, d_e\}$ (containing $b_e$ or $d_e$), forcing at least $3$ non-isolated vertices. Thus $\tilde{w}_3(e) \le 9$.
2. **If $(u_e, v_e) = (0, 1)$** (symmetrically $(1, 0)$):
   - If $e_e \in T_e$, then $e_e$ is non-isolated (adjacent to $v \in S$), so at most $a_e$ and one of $\{b_e, c_e, d_e\}$ can be isolated ($\le 2$ isolated if $|T_e| \le 3 \implies \le 8$; or $a_e$ isolated and path $c_e\text{-}d_e\text{-}e_e$ of weight $9$; if $b_e \in T_e$ touches $a_e$ then at most $0$ or $1$ isolated $\implies \le 9$). Thus $\tilde{w}_3(e) \le 9$.
   - If $e_e \notin T_e$, then $T_e \subseteq \{a_e, b_e, c_e, d_e\}$ has $|T_e| \le 3$ (removing $\ge 1$ vertex of the triangle). Even with $|T_e| = 3$, if $a_e$ is isolated then $b_e \notin T_e$, leaving at most $\{a_e, c_e, d_e\}$ ($a_e$ isolated, edge $c_e d_e \implies w_3 = 7$); otherwise $\le 1$ isolated gives $\le 7$. Hence $\tilde{w}_3(e) \le 7 + 1 = 8 \le 9$.
3. **If $(u_e, v_e) = (1, 1)$:**
   - If $a_e, e_e \in T_e$, neither $a_e$ nor $e_e$ is isolated, and at most $c_e$ can be isolated ($b_e, d_e \notin T_e \implies |T_e| \le 3$ and $w_3 \le 2 + 2 + 3 = 7$). Otherwise at most $0$ vertices of $T_e$ are isolated, so $w_3 \le 2|T_e| \le 8$. Thus $\tilde{w}_3(e) \le 8$.
   - If exactly one of $a_e, e_e$ is outside $T_e$ (say $a_e \notin T_e, e_e \in T_e$; symmetrically $a_e \in T_e, e_e \notin T_e$), then $e_e$ is non-isolated (adjacent to $v \in S$) and $T_e \cap \{b_e, c_e, d_e\}$ is an acyclic subset of the triangle $K_3$, so it has size at most $2$: if it has size $2$, its two vertices are adjacent (hence $0$ vertices of $T_e$ are isolated and $w_3 = 2 \cdot 3 = 6$); if it has size $\le 1$, then $|T_e| \le 2$ with $e_e$ non-isolated, so at most $1$ vertex is isolated and $w_3 \le 3 + 2 = 5$. Thus $w_3 \le 6$ and $\tilde{w}_3(e) \le 6 + 1 = 7 \le 8$.
   - If $a_e, e_e \notin T_e$, then $T_e \subseteq \{b_e, c_e, d_e\}$ has $|T_e| \le 2$, so $w_3 \le 4$ and $\tilde{w}_3(e) \le 4 + 2 = 6 \le 8$.

Therefore
$$w_3(T) \le 9m + 2|S| - |E_H(S)|.$$
Writing $X := V(H) \setminus S$, since $H$ is $3$-regular we have $|S| = n - |X|$ and $|E_H(S)| = \frac{3}{2}n - 3|X| + |E_H(X)|$, so
$$2|S| - |E_H(S)| = \frac{1}{2}n + |X| - |E_H(X)|.$$
Deleting one endpoint of any edge in $E_H(X)$ reduces $|X|$ by $1$ and $|E_H(X)|$ by at least $1$, never decreasing $|X| - |E_H(X)|$; continuing until no edges remain produces an independent set $I' \subseteq X$ with $|X| - |E_H(X)| \le |I'| \le \alpha(H)$. Hence $w_3(T) \le 9m + \frac{1}{2}n + \alpha(H) = 14n + \alpha(H)$. $\square$

---

## 2. Theorem 2 ($\ell = 7$, Planar Subcubic Graphs)

**Theorem 2.** *$\mathrm{Feedback Vertex Set}$ on $\{G \boxtimes P_7 \mid G \in \mathcal{G}_{\mathrm{pl\text{-}sub}}\}$ (equivalently, $7$-weighted $\mathrm{FVS}$ on planar subcubic graphs) is $\mathrm{NP}$-complete.*

### Construction ($B_7$ bridge)
Given a $3$-regular planar graph $H$, replace each edge $e = uv \in E(H)$ with the $8$-vertex planar subcubic gadget $B_7(e)$ (`0-2K3-1`) on vertices $\{a_e, p_e, q_e, r_e, x_e, y_e, z_e, e_e\}$ with edges:
$$u a_e,\quad a_e p_e,\quad p_e q_e,\quad q_e r_e,\quad p_e r_e,\quad q_e x_e,\quad r_e z_e,\quad x_e y_e,\quad y_e z_e,\quad x_e z_e,\quad y_e e_e,\quad e_e v.$$
- **Degree bound:** Each $v \in V(H)$ has degree $3$; within $B_7(e)$, $\deg(a_e) = \deg(e_e) = 2$ and $\deg(p_e)=\deg(q_e)=\deg(r_e)=\deg(x_e)=\deg(y_e)=\deg(z_e)=3$. Hence $\Delta(G_H) = 3$.
- **Planarity:** Adding edge $uv$ gives the planar embedding with outer cycle $u - a_e - p_e - r_e - z_e - y_e - e_e - v - u$, internal path $p_e - q_e - x_e - y_e$, and non-crossing chords $q_e r_e$ and $x_e z_e$. Hence $G_H \in \mathcal{G}_{\mathrm{pl\text{-}sub}}$.

### Exact Reduction Formula ($w_7(T) = 4|V(T)| + 3\,i(T)$)
We prove that
$$\max_{T \text{ induced forest of } G_H} w_7(T) = 28m + \alpha(H) = 42n + \alpha(H).$$

**Lower bound ($\ge 42n + \alpha(H)$).**
Let $I \subseteq V(H)$ be a maximum independent set of size $\alpha(H)$, and set $S := I$ ($|S| = \alpha(H)$, $|E_H(S)| = 0$). For each edge $e = uv \in E(H)$ (at most one endpoint is in $S$):
- if $u \notin S, v \notin S$: take $\{a_e, r_e, x_e, e_e\}$ (all $4$ vertices isolated, weight $4 \times 7 = 28$);
- if $u \notin S, v \in S$: take $\{a_e, q_e, r_e, x_e, y_e, e_e\}$ ($a_e$ isolated ($7$) plus tree $q_e\text{-}r_e$, $q_e\text{-}x_e\text{-}y_e\text{-}e_e\text{-}v$ of $5$ vertices in $B_7(e)$, weight $7 + 5 \times 4 = 27$);
- if $u \in S, v \notin S$: take $\{a_e, p_e, q_e, x_e, z_e, e_e\}$ ($e_e$ isolated ($7$) plus tree $u\text{-}a_e\text{-}p_e\text{-}q_e\text{-}x_e\text{-}z_e$ of $5$ vertices in $B_7(e)$, weight $7 + 5 \times 4 = 27$).
(For completeness, for any subset $S \subseteq V(H)$ even with edges $u, v \in S$, taking $\{a_e, p_e, r_e, x_e, y_e, e_e\}$ gives disjoint paths $u\text{-}a_e\text{-}p_e\text{-}r_e$ and $x_e\text{-}y_e\text{-}e_e\text{-}v$ of internal weight $6 \times 4 = 24$.)
Since $H$ is $3$-regular, each $v \in S = I$ has degree $3$ in $T$ (weight $4$) and $3$ incident bridges of weight $27 = 28 - 1$, contributing net $4 - 3(1) = +1$, while edges with neither endpoint in $S$ contribute $28$. Hence $w_7(T) = 28m + \alpha(H) = 42n + \alpha(H)$.

**Upper bound ($\le 42n + \alpha(H)$).**
Let $T$ be any induced forest of $G_H$, and set $S := T \cap V(H)$. For each bridge $B_7(e)$ ($e = uv$), define the charged score
$$\tilde{w}_7(e) := w_7\text{-contrib}\bigl(T \cap V(B_7(e))\bigr) + 3 \cdot \mathbf{1}[u \in S,\, a_e \notin T] + 3 \cdot \mathbf{1}[v \in S,\, e_e \notin T].$$
Since $3 \cdot \mathbf{1}[u \text{ isolated in } T] \le 3 \sum_{e \ni u} \mathbf{1}[u \in S,\, p_u(e) \notin T]$, we have
$$w_7(T) \le 4|S| + \sum_{e = uv \in E(H)} \tilde{w}_7(e).$$
Exhaustive inspection of all $2^8 = 256$ subsets of $V(B_7(e))$ (verified in `verify.py`) yields:
- for $(u_e, v_e) = (0, 0)$: $w_7\text{-contrib} \le 28$, so $\tilde{w}_7(e) \le 28$;
- for $(u_e, v_e) = (0, 1)$ (symmetrically $(1, 0)$): if $e_e \in T$, $w_7\text{-contrib} \le 27$; if $e_e \notin T$, $w_7\text{-contrib} \le 23$ and $\tilde{w}_7(e) \le 23 + 3 = 26 \le 27$;
- for $(u_e, v_e) = (1, 1)$: if $a_e, e_e \in T$, $w_7\text{-contrib} \le 24$; if one port is missing, $w_7\text{-contrib} \le 20$ so $\tilde{w}_7(e) \le 20 + 3 = 23 \le 24$; if both $a_e, e_e \notin T$, $w_7\text{-contrib} \le 16$ so $\tilde{w}_7(e) \le 16 + 6 = 22 \le 24$.

Hence in every case $\tilde{w}_7(e) \le 28 - u_e - v_e - 2 u_e v_e$, so
$$w_7(T) \le 4|S| + \sum_{e = uv \in E(H)} (28 - u_e - v_e - 2 u_e v_e) = 28m + |S| - 2|E_H(S)| \le 28m + \alpha(H) = 42n + \alpha(H),$$
since deleting one endpoint of any edge in $E_H(S)$ increases $|S| - 2|E_H(S)|$ by at least $-1 + 2 = +1$ until an independent set remains. $\square$

---

## 3. Theorem 3 ($\ell = 9$, Subcubic Graphs)

**Theorem 3.** *$\mathrm{Feedback Vertex Set}$ on $\{G \boxtimes P_9 \mid G \in \mathcal{G}_{\mathrm{sub}}\}$ (equivalently, $9$-weighted $\mathrm{FVS}$ on subcubic graphs) is $\mathrm{NP}$-complete.*

### Construction
Let $H = (V(H), E(H))$ be a $2$-connected planar $3$-regular graph ($n = |V(H)|$, $m = \frac{3}{2}n$; $\mathrm{Maximum Independent Set}$ is $\mathrm{NP}$-complete on $2$-connected planar cubic graphs, Mohar 2001). Because $H$ is $2$-connected, it is bridgeless, so by Petersen's Theorem $H$ has a perfect matching $M$ ($|M| = n/2$, $|E(H) \setminus M| = n$), computable in polynomial time via Edmonds' blossom algorithm. Construct $G_H \in \mathcal{G}_{\mathrm{sub}}$ ($\Delta(G_H) = 3$) as follows:
- Replace every matching edge $e = uv \in M$ by the $8$-vertex `Cube-bridge` $B_9^{\mathrm{cube}}(e)$ on $\{a_e, p_e, q_e, r_e, x_e, y_e, z_e, e_e\}$ with edges $u a_e$, $e_e v$, $a_e p_e$, $p_e q_e$, $p_e r_e$, $q_e x_e$, $r_e x_e$, $q_e y_e$, $r_e y_e$, $x_e z_e$, $y_e z_e$, $z_e e_e$ (degree $\le 3$ everywhere).
- Replace every non-matching edge $e = uv \in E(H) \setminus M$ by the $8$-vertex gadget $B_7(e)$ from Section 2.

### Exact Reduction Formula ($w_9(T) = 5|V(T)| + 4\,i(T)$)
We prove that
$$\max_{T \text{ induced forest of } G_H} w_9(T) = 37|M| + 36|E(H) \setminus M| + \alpha(H) = \frac{109}{2}n + \alpha(H)$$
(note $n$ is even since $H$ is $3$-regular).

**Lower bound ($\ge \frac{109}{2}n + \alpha(H)$).**
Take $S = I$ to be a maximum independent set of $H$ ($|S| = \alpha(H)$, $|E_H(S)| = 0$).
- On each $e = uv \in M$ (at most one endpoint in $S$):
  - if $u \notin S, v \notin S$: take $\{a_e, p_e, x_e, y_e, e_e\}$ ($a_e\text{-}p_e$ edge, $x_e, y_e, e_e$ isolated; weight $2(5) + 3(9) = 37$);
  - if $u \notin S, v \in S$: take $\{a_e, q_e, r_e, z_e, e_e\}$ ($a_e, q_e, r_e$ isolated, $z_e\text{-}e_e\text{-}v$ path; internal weight $3(9) + 2(5) = 37$);
  - if $u \in S, v \notin S$: symmetrically take $\{a_e, p_e, x_e, y_e, e_e\}$ ($u\text{-}a_e\text{-}p_e$ path, $x_e, y_e, e_e$ isolated; internal weight $2(5) + 3(9) = 37$).
- On each $e = uv \in E(H) \setminus M$ (at most one endpoint in $S$):
  - if $u \notin S, v \notin S$: take $\{a_e, r_e, x_e, e_e\}$ ($4$ isolated vertices; weight $4 \times 9 = 36$);
  - if $u \notin S, v \in S$: take $\{a_e, q_e, r_e, x_e, y_e, e_e\}$ ($a_e$ isolated plus $5$-vertex tree attached to $v$; internal weight $9 + 5 \times 5 = 34$);
  - if $u \in S, v \notin S$: symmetrically take $\{a_e, p_e, q_e, x_e, z_e, e_e\}$ ($e_e$ isolated plus $5$-vertex path $u\text{-}a_e\text{-}p_e\text{-}q_e\text{-}x_e\text{-}z_e$; internal weight $34$).

Every bridge keeps its two ports disconnected ($a_e, e_e$ in different components), so $T$ is an induced forest with each $v \in S$ non-isolated (weight $5$), contributing $5 - 0 - 2 - 2 = +1$ net per vertex of $S$, giving $w_9(T) = 37|M| + 36(m - |M|) + \alpha(H) = \frac{109}{2}n + \alpha(H)$.

**Upper bound ($\le \frac{109}{2}n + \alpha(H)$).**
Let $T$ be any induced forest of $G_H$ and $S := T \cap V(H)$. Every vertex $u \in S$ has exactly **two** incident non-matching bridges in $E(H) \setminus M$; if $u$ is isolated in $T$, **both** of its ports in those two $B_7$ bridges must lie outside $T$, so
$$4 \cdot \mathbf{1}[u \text{ isolated in } T] \le 2 \sum_{e \in (E(H) \setminus M),\, e \ni u} \mathbf{1}[u \in S,\, p_u(e) \notin T].$$
Thus we charge $+2$ per missing port on $B_7$ bridges ONLY (and $+0$ on `Cube-bridge`s):
$$w_9(T) \le 5|S| + \sum_{e \in M} w_9\text{-contrib}(T_e) + \sum_{e \in E(H) \setminus M} \tilde{w}_9(e),$$
where $\tilde{w}_9(e) := w_9\text{-contrib}(T_e) + 2 \cdot \mathbf{1}[u \in S,\, a_e \notin T] + 2 \cdot \mathbf{1}[v \in S,\, e_e \notin T]$.
Exhaustive evaluation of all $2^8 = 256$ subsets (verified in `verify.py`) gives:
- On $B_9^{\mathrm{cube}}(e)$ ($e \in M$): $\max w_9\text{-contrib} = 37$ for $(0,0)$ and $(0,1)/(1,0)$, and $33$ for $(1,1)$, so $w_9\text{-contrib}(T_e) \le 37 - 4 u_e v_e$ unconditionally.
- On $B_7(e)$ ($e \in E(H) \setminus M$):
  - for $(0, 0)$: $\tilde{w}_9(e) \le 36$;
  - for $(0, 1)/(1, 0)$: if attached port $\in T$, $w_9\text{-contrib} \le 34$; if attached port $\notin T$, $w_9\text{-contrib} \le 29$, so $\tilde{w}_9(e) \le 29 + 2 = 31 \le 34$;
  - for $(1, 1)$: if both ports $\in T$, $w_9\text{-contrib} \le 30$; if one port missing, $w_9\text{-contrib} \le 25$, so $\tilde{w}_9(e) \le 25 + 2 = 27 \le 30$; if both ports missing, $w_9\text{-contrib} \le 20$, so $\tilde{w}_9(e) \le 20 + 4 = 24 \le 30$.
  Hence $\tilde{w}_9(e) \le 36 - 2 u_e - 2 v_e - 2 u_e v_e$ unconditionally.

Summing over all $m$ edges gives
$$w_9(T) \le 37|M| + 36|E(H) \setminus M| + |S| - 4|E_M(S)| - 2|E_{E(H)\setminus M}(S)| \le \frac{109}{2}n + \alpha(H),$$
since deleting one endpoint of any edge in $E_H(S)$ increases $|S| - 4|E_M(S)| - 2|E_{E(H)\setminus M}(S)|$ by at least $-1 + 2 = +1$ until an independent set remains. $\square$
