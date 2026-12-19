# $\mathsf{NP}$-Completeness of the $\{I_4, \mathrm{claw}\}$-Free Graph Sandwich Problem

## Definitions and Notation

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, let $N_G(v) = \{u \in V : uv \in E\}$ and let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote the complement of $G$. We write:
- $K_r$ for the complete graph on $r$ vertices and $I_r = \overline{K_r}$ for the edgeless graph on $r$ vertices;
- $\mathrm{claw} = K_{1,3}$ for the star on $4$ vertices (one vertex of degree $3$ adjacent to three pairwise non-adjacent vertices);
- $\overline{\mathrm{claw}} = K_3 + K_1$ for the disjoint union of a triangle and an isolated vertex (the unique $4$-vertex simple graph with degree sequence $(0, 2, 2, 2)$).

Clearly a graph $G$ is $\{I_4, \mathrm{claw}\}$-free if and only if $\overline{G}$ is $\{K_4, K_3 + K_1\}$-free.

The **$\mathcal{F}$-free Graph Sandwich Problem** (decision version), denoted $\mathrm{SP}(\mathcal{F}\text{-free})$, takes as input a pair $(G_1, G_2)$ of simple graphs on a common vertex set $V$ with $E(G_1) \subseteq E(G_2)$, and asks whether there exists an $\mathcal{F}$-free graph $G = (V, E)$ with $E(G_1) \subseteq E \subseteq E(G_2)$. Let $\mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ denote the set of all such graphs $G$.

By taking complements,
$$G \in \mathcal{SW}_{\{I_4, \mathrm{claw}\}}(G_1, G_2) \iff \overline{G} \in \mathcal{SW}_{\{K_4, K_3 + K_1\}}(\overline{G_2}, \overline{G_1}),$$
so the polynomial-time (indeed logspace) involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ reduces $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$ and $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$ to each other.

---

## Theorem ($\mathsf{NP}$-Completeness)

**Theorem.** *The $\{I_4, \mathrm{claw}\}$-free Graph Sandwich Problem (decision version) — and equivalently the $\{K_4, K_3 + K_1\}$-free Graph Sandwich Problem — is $\mathsf{NP}$-complete.*

### Proof

**Membership in $\mathsf{NP}$.** Given an instance $(G_1, G_2)$ on $n = |V|$ vertices, nondeterministically guess an edge set $E$ with $E(G_1) \subseteq E \subseteq E(G_2)$, and check in $O(n^4)$ deterministic time that no $4$-vertex subset of $V$ induces $I_4$ (degree sequence $(0,0,0,0)$) or $\mathrm{claw}$ (degree sequence $(1,1,1,3)$) in $G = (V, E)$.

**$\mathsf{NP}$-hardness.** We reduce from the approximate graph coloring promise problem $\mathrm{PCSP}(K_3, K_5)$: given a finite simple graph $H = (U, E_H)$ promised to be either $3$-colorable or not $5$-colorable, decide which case holds. By Barto, Bulín, Krokhin, and Opršal (*Algebraic approach to promise constraint satisfaction*, *J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`; `arXiv:1811.00970v3`, Theorem `thm:hardness-k-vs-2k-1` with $k = 3$), $\mathrm{PCSP}(K_3, K_5)$ is unconditionally $\mathsf{NP}$-hard.

Given a finite simple graph $H = (U, E_H)$, construct the $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$ instance $(G_1, G_2)$ on the vertex set
$$V := T \sqcup D_0 \sqcup U, \qquad T := \{0, 1, 2\}, \qquad D_0 := \{d_0, d_1, d_2\},$$
with required edges
$$E(G_1) := \{01, 12, 02\} \cup \{d_i j : i, j \in \{0, 1, 2\},\; i \neq j\} \cup E_H$$
and forbidden non-edges
$$\textstyle\binom{V}{2} \setminus E(G_2) := \{d_0 0,\; d_1 1,\; d_2 2,\; d_0 d_1,\; d_1 d_2,\; d_0 d_2\}.$$
All remaining pairs of distinct vertices (all pairs between $T \cup D_0$ and $U$, and all non-edges of $H$) lie in $E(G_2) \setminus E(G_1)$. Note that $E(G_1)$ and $\binom{V}{2} \setminus E(G_2)$ are clearly disjoint, and constructing $(G_1, G_2)$ (or its complement $(\overline{G_2}, \overline{G_1})$ for $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$) takes $O((|U| + 6)^2)$ time. (In the edge case $U = \emptyset$, $H$ is $3$-colorable and $G_1$ itself is easily seen to be $\{K_4, K_3 + K_1\}$-free as a special case of completeness below.)

*(Completeness.)* Suppose $H$ is $3$-colorable, with proper $3$-coloring $\phi : U \to \{0, 1, 2\}$. For each $i \in \{0, 1, 2\}$, let $V_i := \phi^{-1}(i)$, so $V_i$ is an independent set in $H$ and $U = V_0 \sqcup V_1 \sqcup V_2$. Define the graph $G = (V, E_G)$ by
$$E_G := \{01, 12, 02\} \cup \{d_i j : i \neq j\} \cup \{u i : i \in \{0,1,2\},\; u \in V_i\} \cup \{u d_i : i \in \{0,1,2\},\; u \in V_i\} \cup \{uv : u \in V_i,\; v \in V_j,\; i \neq j\}.$$
Note that $E_H \subseteq \{uv : u \in V_i, v \in V_j, i \neq j\}$ because $\phi$ is a proper coloring of $H$, and none of the forbidden pairs $d_i i$ or $d_i d_j$ ($i \neq j$) belongs to $E_G$. Thus $E(G_1) \subseteq E_G \subseteq E(G_2)$.

We show that $G$ is $\{K_4, K_3 + K_1\}$-free by classifying all triangles of $G$. For any $i \in \{0, 1, 2\}$, let $\{j, k\} = \{0, 1, 2\} \setminus \{i\}$:
- **Neighborhood of $d_i$:** $N_G(d_i) = \{j, k\} \cup V_i$. Since $V_i$ is independent and has no edges to $\{j, k\}$ (vertices of $V_i$ are adjacent in $T$ only to $i$), the unique edge inside $G[N_G(d_i)]$ is $jk$. Thus the **unique** triangle of $G$ containing $d_i$ is $T_i := \{d_i, j, k\}$, and $d_i$ lies in no $K_4$.
- **Neighborhood of $i$:** $N_G(i) = \{j, k, d_j, d_k\} \cup V_i$. Inside $G[N_G(i)]$, the set $V_i$ is isolated (independent, no edges to $\{j, k\}$ because vertices of $V_i$ hit only $i$ in $T$, and no edges to $\{d_j, d_k\}$ because vertices of $V_i$ hit only $d_i$ in $D_0$). On $\{j, k, d_j, d_k\}$, the only edges are $jk$, $j d_k$, and $k d_j$ (since $d_j j, d_k k, d_j d_k \notin E_G$), forming the $4$-vertex path $d_k - j - k - d_j$, which is $K_3$-free. Thus $i$ lies in no $K_4$, and the triangles containing $i$ are precisely $T = \{0, 1, 2\}$, $T_j = \{d_j, i, k\}$, and $T_k = \{d_k, i, j\}$.
- **Inside $G[U]$:** $G[U]$ is complete $3$-partite with parts $V_0, V_1, V_2$, so it is $K_4$-free, and its triangles are precisely the triples $\{u_0, u_1, u_2\}$ with $u_0 \in V_0$, $u_1 \in V_1$, $u_2 \in V_2$.

Consequently, $G$ is **$K_4$-free**, and the complete list of triangles of $G$ is:
1. $T = \{0, 1, 2\}$;
2. $T_i = \{d_i, j, k\}$ for each $i \in \{0, 1, 2\}$ (where $\{j, k\} = \{0, 1, 2\} \setminus \{i\}$);
3. $\{u_0, u_1, u_2\}$ with $u_0 \in V_0, u_1 \in V_1, u_2 \in V_2$.

To verify that $G$ is **$(K_3 + K_1)$-free**, we check that every triangle $K$ of $G$ dominates $V$ (i.e., every $w \in V \setminus K$ has at least one neighbor in $K$):
1. For $K = T = \{0, 1, 2\}$: each $d_i$ is adjacent to the two vertices of $T \setminus \{i\}$; each $u \in V_i$ is adjacent to $i \in T$.
2. For $K = T_i = \{d_i, j, k\}$: vertex $i$ is adjacent to $j, k$; vertex $d_j$ is adjacent to $k$; vertex $d_k$ is adjacent to $j$; each $u \in V_i$ is adjacent to $d_i$; each $u \in V_j$ is adjacent to $j$; each $u \in V_k$ is adjacent to $k$.
3. For $K = \{u_0, u_1, u_2\}$ ($u_r \in V_r$): for each $r \in \{0, 1, 2\}$, both $r$ and $d_r$ are adjacent to $u_r$; and each $v \in V_r \setminus \{u_r\}$ is adjacent to $u_s$ for both $s \in \{0, 1, 2\} \setminus \{r\}$.

Hence $G$ is $\{K_4, K_3 + K_1\}$-free, so $(G_1, G_2)$ is a yes-instance of $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$ (and $(\overline{G_2}, \overline{G_1})$ is a yes-instance of $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$).

*(Soundness.)* Suppose $(G_1, G_2)$ is a yes-instance of $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$, and fix a $\{K_4, K_3 + K_1\}$-free graph $G = (V, E_G)$ with $E(G_1) \subseteq E_G \subseteq E(G_2)$. Note that in $G$:
- $T = \{0, 1, 2\}$ is a triangle;
- for each $i \in \{0, 1, 2\}$, $T_i = \{d_i\} \cup (T \setminus \{i\})$ is a triangle;
- $d_i i \notin E_G$ for all $i \in \{0, 1, 2\}$, and $d_i d_j \notin E_G$ for all distinct $i, j \in \{0, 1, 2\}$.

For each vertex $u \in U$, let $A(u) := N_G(u) \cap D_0 \subseteq \{d_0, d_1, d_2\}$. Define five subsets of $U$ (with indices of $d$ taken modulo $3$):
- $C_0 := \{u \in U : A(u) = \emptyset\}$;
- $C_4 := \{u \in U : A(u) = \{d_0, d_1, d_2\}\}$;
- $C_{i+1} := \{u \in U : d_i \in A(u) \text{ and } d_{i-1 \bmod 3} \notin A(u)\}$ for each $i \in \{0, 1, 2\}$.

These five sets cover $U$: if $u \in U$ satisfies neither $A(u) = \emptyset$ nor $A(u) = \{d_0, d_1, d_2\}$, then walking cyclically around $(d_0, d_1, d_2)$ there exists at least one index $i \in \{0, 1, 2\}$ with $d_i \in A(u)$ and $d_{i-1 \bmod 3} \notin A(u)$, so $u \in C_{i+1}$.

We prove that every $C_c$ ($c \in \{0, 1, 2, 3, 4\}$) is an **independent set** in $G$:

1. **$C_0$ is independent.** First consider any $u \in C_0$. We claim $|N_G(u) \cap T| = 2$:
   - $|N_G(u) \cap T| \neq 0$, otherwise $T \cup \{u\}$ induces $K_3 + K_1$;
   - $|N_G(u) \cap T| \neq 3$, otherwise $T \cup \{u\}$ induces $K_4$;
   - $|N_G(u) \cap T| \neq 1$: if $N_G(u) \cap T = \{i\}$, then $u$ is non-adjacent to $T \setminus \{i\}$ and also to $d_i$ (since $A(u) = \emptyset$), so $T_i \cup \{u\}$ induces $K_3 + K_1$, a contradiction.

   Now suppose for contradiction that $uv \in E_G$ for distinct $u, v \in C_0$.
   - If $N_G(u) \cap T = N_G(v) \cap T = \{j, k\}$, then $\{j, k, u, v\}$ induces $K_4$ (since $jk, uv \in E_G$ and both $u, v$ are adjacent to $j, k$), a contradiction.
   - Otherwise, $N_G(u) \cap T$ and $N_G(v) \cap T$ are two distinct $2$-element subsets of $T = \{0, 1, 2\}$, so they intersect in a unique vertex $i \in T$. Then $\{i, u, v\}$ is a triangle in $G$, while $d_i$ is non-adjacent to $i$ (forbidden edge $d_i i$) and non-adjacent to both $u$ and $v$ (since $A(u) = A(v) = \emptyset$). Thus $\{i, u, v, d_i\}$ induces $K_3 + K_1$, a contradiction.

2. **$C_4$ is independent.** First consider any $u \in C_4$. We claim $|N_G(u) \cap T| = 1$:
   - $|N_G(u) \cap T| \neq 0$, otherwise $T \cup \{u\}$ induces $K_3 + K_1$;
   - $|N_G(u) \cap T| < 2$: if two distinct vertices $j, k \in T$ lie in $N_G(u)$, let $i$ be the unique vertex in $T \setminus \{j, k\}$; then $d_i$ is adjacent to $j, k$ (required edges) and to $u$ (since $A(u) = D_0$), so $\{j, k, d_i, u\}$ induces $K_4$, a contradiction.

   Now suppose for contradiction that $uv \in E_G$ for distinct $u, v \in C_4$.
   - If $N_G(u) \cap T = N_G(v) \cap T = \{i\}$, choose any $j \in T \setminus \{i\}$. Then $d_j$ is adjacent to $i$ (required edge) and to both $u, v$ (since $A(u) = A(v) = D_0$), so $\{i, d_j, u, v\}$ induces $K_4$, a contradiction.
   - Otherwise, $N_G(u) \cap T = \{i\}$ and $N_G(v) \cap T = \{j\}$ for distinct $i, j \in T$. Let $k$ be the unique vertex in $T \setminus \{i, j\}$. Then $\{d_k, u, v\}$ is a triangle (since $d_k$ hits both $u, v$ and $uv \in E_G$), while $k$ is non-adjacent to $d_k$ (forbidden edge $d_k k$) and non-adjacent to both $u$ and $v$ (since $N_G(u) \cap T = \{i\}$ and $N_G(v) \cap T = \{j\}$). Thus $\{d_k, u, v, k\}$ induces $K_3 + K_1$, a contradiction.

3. **$C_{i+1}$ is independent for each $i \in \{0, 1, 2\}$.** Suppose for contradiction that $uv \in E_G$ for distinct $u, v \in C_{i+1}$. Then $\{d_i, u, v\}$ is a triangle (since $d_i \in A(u) \cap A(v)$ and $uv \in E_G$), while $d_{i-1 \bmod 3}$ is non-adjacent to $d_i$ (forbidden edge) and non-adjacent to both $u$ and $v$ (by definition of $C_{i+1}$). Thus $\{d_i, u, v, d_{i-1 \bmod 3}\}$ induces $K_3 + K_1$, a contradiction.

Assigning each vertex $u \in U$ the least index $c \in \{0, 1, 2, 3, 4\}$ such that $u \in C_c$ gives a proper $5$-coloring of $G[U]$. Because $E_H \subseteq E_G$, the same assignment is a proper $5$-coloring of $H$. Contrapositively, if $H$ is not $5$-colorable, then $(G_1, G_2)$ is a no-instance of $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$ and $(\overline{G_2}, \overline{G_1})$ is a no-instance of $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$.

Since the reduction runs in polynomial time, both $\mathrm{SP}(\{K_4, K_3 + K_1\}\text{-free})$ and $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$ are $\mathsf{NP}$-complete. $\square$
