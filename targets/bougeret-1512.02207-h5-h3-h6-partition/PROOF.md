# Proof: Every $(K_4, K_4^-, \text{butterfly})$-free graph with $\Delta(G) \le 4$ is partitionable

## Statement

We prove the following theorem, which resolves both remaining open cases ($h_5 \cap h_3$ and $h_5 \cap h_6$) of the conjecture in Section 4 (`Table~\ref{tab:intersection}`, `p3k3.tex` L732–735, L753, L755) of Bougeret and Ochem, *"The complexity of partitioning into disjoint cliques and a triangle-free graph"* (`arXiv:1512.02207v1`, *Discrete Applied Mathematics* **217** (2017), 438–445, `doi:10.1016/j.dam.2016.10.004`), and also proves the stronger commented-out conjecture (`p3k3.tex` L737–739) without even requiring $C_4$-freeness.

**Theorem.** Let $G = (V, E)$ be a finite simple $(K_4, K_4^-, \text{butterfly})$-free graph with maximum degree $\Delta(G) \le 4$. Then $V$ admits a partition $V = B \cup R$ ($B \cap R = \emptyset$) such that $G[B]$ is $P_3$-free (a disjoint union of cliques; in fact $\Delta(G[B]) \le 1$, so every connected component of $G[B]$ is $K_1$ or $K_2$) and $G[R]$ is $K_3$-free (triangle-free). Hence $G$ is partitionable.

*(Remark on non-emptiness: if $G$ has at least one triangle $T_1$, the constructed sets satisfy $|B| = m \ge 1$ and $|R| \ge 2m \ge 2$; if $G$ is triangle-free and nonempty, taking $B = \{v\}$ for any $v \in V$ and $R = V \setminus \{v\}$ gives nonempty $B$ with $G[B] \cong K_1$ and $K_3$-free $G[R]$.)*

### Corollary (Table 1 of `arXiv:1512.02207v1`)

From Theorem~\ref{main} (`p3k3.tex` L156–169):
- $h_5$: $(K_4^-, \text{butterfly}, C_6, \dots, C_t)$-free graphs with $\Delta \le 4$.
- $h_3$: planar $(K_4, C_4, \text{gem}, C_7, \dots, C_t, \text{odd hole of length} \ge 7)$-free graphs with $\Delta \le 7$.
- $h_6$: $(K_4, K_4^-, C_4, \dots, C_t, \text{butterfly})$-free graphs.

Every graph in $h_5 \cap h_3$ is $(K_4, K_4^-, C_4, \text{butterfly})$-free with $\Delta \le 4$ (taking $K_4$-free and $C_4$-free from $h_3$, and $K_4^-$-free, butterfly-free, $\Delta \le 4$ from $h_5$).
Every graph in $h_5 \cap h_6$ is $(K_4, K_4^-, C_4, \text{butterfly})$-free with $\Delta \le 4$ (taking $K_4$-free, $K_4^-$-free, $C_4$-free, butterfly-free from $h_6$, and $\Delta \le 4$ from $h_5$).
(Note that here "forbidden" means forbidden as an induced subgraph, as in `p3k3.tex`; for $K_4$, $K_4^-$, and butterfly, forbidding induced subgraphs suffices directly as checked in Step 1 below.)
Therefore both $h_5 \cap h_3$ and $h_5 \cap h_6$ are subclasses of partitionable graphs, settling all remaining entries of Table~\ref{tab:intersection} affirmatively (YES).

---

## Proof

Here $K_4^-$ denotes the diamond ($K_4$ minus one edge, $4$ vertices and $5$ edges) and $\text{butterfly}$ denotes two triangles sharing exactly one vertex ($5$ vertices and $6$ edges, as depicted in `smallGraphs.pdf` of `arXiv:1512.02207v1`). All forbidden subgraphs are induced subgraphs.

**Step 1: All triangles of $G$ are pairwise vertex-disjoint.**

Let $\mathcal{T} = \{T_1, \dots, T_m\}$ be the collection of all vertex sets of triangles ($3$-cliques) in $G$. Suppose for contradiction that two distinct triangles $T_i, T_j \in \mathcal{T}$ satisfy $T_i \cap T_j \neq \emptyset$. Since $T_i \neq T_j$ and $|T_i| = |T_j| = 3$, either $|T_i \cap T_j| = 2$ or $|T_i \cap T_j| = 1$.

- *Case 1a: $|T_i \cap T_j| = 2$.* Let $T_i = \{a, b, c\}$ and $T_j = \{a, b, d\}$ with $a, b, c, d$ pairwise distinct. Then $G[\{a, b, c, d\}]$ contains the five edges $ab, ac, bc, ad, bd$. If $cd \notin E$, then $G[\{a, b, c, d\}] \cong K_4^-$; if $cd \in E$, then $G[\{a, b, c, d\}] \cong K_4$. Both contradict that $G$ is $(K_4, K_4^-)$-free.

- *Case 1b: $|T_i \cap T_j| = 1$.* Let $T_i = \{a, b, c\}$ and $T_j = \{a, d, e\}$ with $a, b, c, d, e$ pairwise distinct. If there is any edge between $\{b, c\}$ and $\{d, e\}$, say $bd \in E$ by symmetry, then $T' = \{a, b, d\}$ is a triangle of $G$ distinct from $T_i$ with $|T' \cap T_i| = 2$, contradicting Case 1a. Otherwise there are no edges between $\{b, c\}$ and $\{d, e\}$, so $G[\{a, b, c, d, e\}]$ has exact edge set $\{ab, ac, bc, ad, ae, de\}$, which is an induced butterfly, contradicting that $G$ is butterfly-free.

Hence $T_1, \dots, T_m$ are pairwise vertex-disjoint.

**Step 2: Reduce to the inter-triangle graph $H'$ of maximum degree at most $2$.**

If $m = 0$, then $G$ is triangle-free, so $B = \emptyset$ and $R = V$ (or $B = \{v\}$, $R = V \setminus \{v\}$ for any $v \in V$ if $V \neq \emptyset$) gives a valid partition. Assume now that $m \ge 1$.

Let $U = \bigcup_{i=1}^m T_i$ (so $|U| = 3m$), and define the spanning subgraph $H' = (U, E')$ of $G[U]$ by removing all edges lying inside the triangles $T_1, \dots, T_m$:
$$E' = \{uv \in E : u \in T_i,\; v \in T_j \text{ for some } i \neq j\}.$$
For every vertex $u \in U$, let $T_i$ be the unique triangle containing $u$. The two vertices in $T_i \setminus \{u\}$ are neighbors of $u$ in $G$ whose edges to $u$ do not belong to $E'$. Since $\Delta(G) \le 4$, we obtain
$$\deg_{H'}(u) \le \deg_G(u) - 2 \le 4 - 2 = 2.$$
Thus $H'$ is a finite simple graph with $\Delta(H') \le 2$. Consequently, every connected component $C$ of $H'$ is either a path $P_\ell$ ($\ell \ge 1$) or a cycle $C_\ell$ ($\ell \ge 3$). *(In fact $H'$ is also triangle-free, so every cycle has length $\ell \ge 4$, though this is not even needed below.)*

**Step 3: Partition $U$ into connected parts of sizes in $\{1, 2, 3\}$.**

Partition each connected component $C$ of $H'$ into parts as follows. Order the vertices of $C$ consecutively along the path or cycle as $v_0, v_1, \dots, v_{\ell-1}$, so that $v_r v_{r+1} \in E'$ for every $0 \le r \le \ell - 2$ (and additionally $v_{\ell-1} v_0 \in E'$ if $C$ is a cycle):
- If $\ell = 1$: take the single part $\{v_0\}$.
- If $\ell = 2k$ ($k \ge 1$): take the $k$ pairs $\{v_0, v_1\}, \{v_2, v_3\}, \dots, \{v_{2k-2}, v_{2k-1}\}$.
- If $\ell = 2k + 1$ ($k \ge 1$): take the triple $\{v_0, v_1, v_2\}$ together with (when $k \ge 2$) the $k - 1$ pairs $\{v_3, v_4\}, \{v_5, v_6\}, \dots, \{v_{2k-1}, v_{2k}\}$.

Let $\mathcal{Q} = \{Q_1, \dots, Q_s\}$ be the union of these parts over all connected components of $H'$. Then:
1. $\mathcal{Q}$ is a partition of $U$ with $1 \le |Q_j| \le 3$ for every $j \in \{1, \dots, s\}$.
2. Whenever $|Q_j| \ge 2$, the induced subgraph $H'[Q_j]$ is connected (either $K_2$ for $|Q_j| = 2$, or $P_3$ or $C_3$ for $|Q_j| = 3$), because its vertices are consecutive in $C$. In particular, every vertex $u \in Q_j$ has at least one neighbor in $Q_j$ in $H'$.
3. Whenever $|Q_j| = 1$, say $Q_j = \{u\}$, the component $C$ has $\ell = 1$, so $\deg_{H'}(u) = 0$.

**Step 4: Find a transversal hitting each $Q_j$ at most once via Hall's Marriage Theorem.**

Construct a simple bipartite graph $F$ with bipartition $(\mathcal{T}, \mathcal{Q})$ by placing an edge between $T_i \in \mathcal{T}$ and $Q_j \in \mathcal{Q}$ if and only if $T_i \cap Q_j \neq \emptyset$.

We verify Hall's condition. Let $\mathcal{S} \subseteq \mathcal{T}$ be arbitrary, and put $W = \bigcup_{T \in \mathcal{S}} T \subseteq U$. Since the triangles in $\mathcal{T}$ are pairwise disjoint and each has size $3$, we have $|W| = 3|\mathcal{S}|$. On the other hand, since $\mathcal{Q}$ partitions $U$, every vertex $w \in W$ belongs to a unique part $Q_j \in \mathcal{Q}$; letting $T \in \mathcal{S}$ be the triangle containing $w$, we have $w \in T \cap Q_j \neq \emptyset$, so $Q_j \in N_F(\mathcal{S})$. Therefore $W \subseteq \bigcup_{Q \in N_F(\mathcal{S})} Q$. Using $|Q| \le 3$ for all $Q \in \mathcal{Q}$, we obtain
$$3|\mathcal{S}| = |W| \le \sum_{Q \in N_F(\mathcal{S})} |Q| \le 3|N_F(\mathcal{S})|.$$
Dividing by $3$ gives $|N_F(\mathcal{S})| \ge |\mathcal{S}|$ for every $\mathcal{S} \subseteq \mathcal{T}$.

By Hall's Marriage Theorem, $F$ has a matching saturating $\mathcal{T}$: there exists an injective map $\varphi : \{1, \dots, m\} \to \{1, \dots, s\}$ such that $T_i \cap Q_{\varphi(i)} \neq \emptyset$ for every $i \in \{1, \dots, m\}$.

**Step 5: Define $(B, R)$ and verify both properties.**

For each $i \in \{1, \dots, m\}$, choose one vertex $b_i \in T_i \cap Q_{\varphi(i)}$. Set
$$B = \{b_1, \dots, b_m\} \quad \text{and} \quad R = V \setminus B.$$
Since $T_1, \dots, T_m$ are pairwise disjoint, $b_1, \dots, b_m$ are distinct and $|B \cap T_i| = 1$ for every $i \in \{1, \dots, m\}$. Since $\varphi$ is injective and $Q_1, \dots, Q_s$ are pairwise disjoint, $|B \cap Q_j| \le 1$ for every $j \in \{1, \dots, s\}$.

1. **$G[B]$ is $P_3$-free (in fact $\Delta(G[B]) \le 1$).**
   Let $b_i \in B$. Any neighbor $b_{i'}$ of $b_i$ in $G[B]$ satisfies $i' \neq i$, so $b_i \in T_i$ and $b_{i'} \in T_{i'}$ belong to distinct triangles, meaning $b_i b_{i'} \in E'$. Hence $\deg_{G[B]}(b_i) = \deg_{H'[B]}(b_i)$. Let $Q = Q_{\varphi(i)}$ be the unique part of $\mathcal{Q}$ containing $b_i$.
   - If $|Q| = 1$, then $\deg_{H'}(b_i) = 0$ by Property 3 of Step 3, so $\deg_{G[B]}(b_i) = 0 \le 1$.
   - If $|Q| \ge 2$, then by Property 2 of Step 3, $b_i$ has at least one neighbor $w \in Q$ in $H'$. Since $w \neq b_i$ and $|B \cap Q| \le 1$, we have $w \notin B$. Thus at least one neighbor of $b_i$ in $H'$ lies outside $B$, so
     $$\deg_{G[B]}(b_i) = \deg_{H'[B]}(b_i) \le \deg_{H'}(b_i) - 1 \le 2 - 1 = 1.$$
   Therefore $\Delta(G[B]) \le 1$. Every connected component of $G[B]$ is isomorphic to $K_1$ or $K_2$, so $G[B]$ is a disjoint union of cliques (and in particular contains no $P_3$, induced or non-induced).

2. **$G[R]$ is $K_3$-free.**
   Every triangle in $G$ equals $T_i$ for some $i \in \{1, \dots, m\}$. Because $b_i \in T_i \cap B$ and $R = V \setminus B$, we have $T_i \not\subseteq R$ for every $i$. Hence $G[R]$ contains no triangle.

Thus $(B, R)$ is a partition of $V$ into a disjoint union of cliques and a triangle-free graph, so $G$ is partitionable. $\blacksquare$

---

## Remarks

1. **Algorithmic consequence.** The proof yields a polynomial-time algorithm to compute a valid partition $(B, R)$ of any $(K_4, K_4^-, \text{butterfly})$-free graph with $\Delta(G) \le 4$: enumerate all triangles in $O(n)$ time (since each vertex lies in at most one triangle, or simply scan neighborhoods of size $\le 4$), decompose the $\Delta \le 2$ graph $H'$ into paths and cycles and form $\mathcal{Q}$ in $O(n)$ time, and compute a maximum bipartite matching in $F$ (e.g., via Hopcroft–Karp in $O(m \sqrt{m})$ time, as $|E(F)| \le 3m$).
2. **Strength beyond $3$-colorability.** Unlike $p_1$ and $p_2$ in `arXiv:1512.02207v1`, this class contains non-$3$-colorable graphs—for instance, the $4$-triangle graph `4tri_C4C8` verified in `verify.py` (inter-triangle graph $H' = C_4 \cup C_8$, which is $(K_4, K_4^-, \text{butterfly})$-free with $\Delta = 4$ and $\chi = 4$). It is nevertheless partitionable via our Hall-matching construction (yielding a $(B, R)$ with $\Delta(G[B]) \le 1$ and $G[R]$ triangle-free, though not necessarily bipartite).
3. **Note on `arXiv:1512.02207v1` Table 1.** Since $H'$ does not even need to be $C_4$-free (nor even triangle-free, given the proof of Step 3–5), the theorem settles both $h_5 \cap h_3$ and $h_5 \cap h_6$, as well as the commented-out conjecture (`p3k3.tex` L737–739) for $(K_4, K_4^-, C_4, \text{butterfly})$-free graphs with $\Delta \le 4$, and even generalizes it by dropping $C_4$-freeness.
