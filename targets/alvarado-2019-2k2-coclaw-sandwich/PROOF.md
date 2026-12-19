# $\mathsf{NP}$-Completeness of the $\{2K_2, K_3 + K_1\}$-Free Graph Sandwich Problem

## Definitions and Notation

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, let $N_G(v) = \{u \in V : uv \in E\}$ and let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote the complement of $G$. We write:
- $K_r$ for the complete graph on $r$ vertices, and $C_r$ for the cycle on $r$ vertices;
- $2K_2$ for the disjoint union of two edges (the unique $4$-vertex simple graph with degree sequence $(1,1,1,1)$), whose complement is $\overline{2K_2} = C_4$;
- $K_3 + K_1$ for the disjoint union of a triangle and an isolated vertex (degree sequence $(0,2,2,2)$), whose complement is $\overline{K_3 + K_1} = K_{1,3} = \mathrm{claw}$ (degree sequence $(1,1,1,3)$).

Clearly a graph $G$ is $\{2K_2, K_3 + K_1\}$-free if and only if $\overline{G}$ is $\{C_4, \mathrm{claw}\}$-free.

The **$\mathcal{F}$-free Graph Sandwich Problem** (decision version), denoted $\mathrm{SP}(\mathcal{F}\text{-free})$, takes as input a pair $(G_1, G_2)$ of simple graphs on a common vertex set $V$ with $E(G_1) \subseteq E(G_2)$, and asks whether there exists an $\mathcal{F}$-free graph $G = (V, E)$ with $E(G_1) \subseteq E \subseteq E(G_2)$. Let $\mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ denote the set of all such graphs $G$. By complementation,
$$G \in \mathcal{SW}_{\{2K_2, K_3 + K_1\}}(G_1, G_2) \iff \overline{G} \in \mathcal{SW}_{\{C_4, \mathrm{claw}\}}(\overline{G_2}, \overline{G_1}),$$
so the polynomial-time (indeed logspace) involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ reduces $\mathrm{SP}(\{2K_2, K_3 + K_1\}\text{-free})$ and $\mathrm{SP}(\{C_4, \mathrm{claw}\}\text{-free})$ to each other.

---

## Lemma ($3$-Colorability of $\{2K_2, K_3\}$-Free Graphs)

**Lemma.** *Every finite $\{2K_2, K_3\}$-free graph $F = (V, E)$ is $3$-colorable, i.e., $\chi(F) \le 3$.*

### Proof of Lemma

Since a graph is $3$-colorable if and only if each of its connected components is $3$-colorable, assume without loss of generality that $F$ is connected. (If $V = \emptyset$, the claim is trivial.)

If $F$ is bipartite, then $\chi(F) \le 2 \le 3$. Otherwise, $F$ contains an odd cycle; let $C = (v_0, v_1, \dots, v_{2k})$ be a shortest odd cycle in $F$, so $C$ is an induced cycle.
- Since $F$ is $K_3$-free, $2k + 1 \ge 5$.
- Since $F$ is $2K_2$-free, $2k + 1 \le 5$: if $2k + 1 \ge 7$, then $\{v_0, v_1, v_3, v_4\}$ induces $2K_2$ (as $C$ is induced and the cyclic distances between $\{0,1\}$ and $\{3,4\}$ are all at least $2$), a contradiction.

Hence $C = (v_0, v_1, v_2, v_3, v_4)$ is an induced $C_5$ (all indices below are taken modulo $5$).

1. **Every vertex in $V \setminus V(C)$ has at least one neighbor in $V(C)$.** Suppose not. Because $F$ is connected, choosing a shortest path from such a vertex to $V(C)$ yields an edge $xy \in E$ such that $N_F(x) \cap V(C) = \emptyset$ and $N_F(y) \cap V(C) \neq \emptyset$. By $K_3$-freeness, $N_F(y) \cap V(C)$ is an independent set of $C_5$, so relabeling $C$ cyclically, either $N_F(y) \cap V(C) = \{v_0\}$ or $N_F(y) \cap V(C) = \{v_0, v_2\}$.
   - If $N_F(y) \cap V(C) = \{v_0\}$, then $\{x, y, v_2, v_3\}$ induces $2K_2$ (edges $xy$ and $v_2 v_3$; no other edges).
   - If $N_F(y) \cap V(C) = \{v_0, v_2\}$, then $\{x, y, v_3, v_4\}$ induces $2K_2$ (edges $xy$ and $v_3 v_4$; no other edges).
   Both cases contradict $2K_2$-freeness.

2. **Every vertex in $V$ has exactly two (non-adjacent) neighbors on $C$.** Fix $u \in V$. By (1) and $K_3$-freeness, $N_F(u) \cap V(C)$ is a nonempty independent set of $C_5$, so it has size $1$ or $2$. If $N_F(u) \cap V(C) = \{v_i\}$ for some $i \in \mathbb{Z}_5$, then $\{u, v_i, v_{i+2}, v_{i+3}\}$ induces $2K_2$ (edges $uv_i$ and $v_{i+2} v_{i+3}$; no other edges because $v_i$ is non-adjacent to $v_{i+2}, v_{i+3}$ and $u$ hits only $v_i$ on $C$), contradicting $2K_2$-freeness. Hence $V$ partitions into the five sets
   $$I_i := \{u \in V : N_F(u) \cap V(C) = \{v_{i-1}, v_{i+1}\}\} \qquad (i \in \mathbb{Z}_5),$$
   with $v_i \in I_i$ for each $i \in \mathbb{Z}_5$.

3. **Explicit $3$-coloring.** Define
   $$C_0 := I_0 \cup I_2, \qquad C_1 := I_1 \cup I_3, \qquad C_2 := I_4.$$
   Clearly $C_0, C_1, C_2$ partition $V$. Moreover:
   - every vertex of $C_0 = I_0 \cup I_2$ is adjacent to $v_1$, so $C_0 \subseteq N_F(v_1)$;
   - every vertex of $C_1 = I_1 \cup I_3$ is adjacent to $v_2$, so $C_1 \subseteq N_F(v_2)$;
   - every vertex of $C_2 = I_4$ is adjacent to $v_0$, so $C_2 \subseteq N_F(v_0)$.

   Because $F$ is $K_3$-free, the neighborhood $N_F(w)$ of every vertex $w \in V$ is an independent set. Hence $C_0, C_1, C_2$ are three independent sets partitioning $V$, so $\chi(F) \le 3$. $\square$

---

## Theorem ($\mathsf{NP}$-Completeness)

**Theorem.** *The $\{2K_2, K_3 + K_1\}$-free Graph Sandwich Problem (decision version) — and equivalently the $\{C_4, \mathrm{claw}\}$-free Graph Sandwich Problem — is $\mathsf{NP}$-complete.*

### Proof

**Membership in $\mathsf{NP}$.** Given $(G_1, G_2)$ on $n = |V|$ vertices, nondeterministically guess $E$ with $E(G_1) \subseteq E \subseteq E(G_2)$ and verify in $O(n^4)$ deterministic time that no $4$-vertex subset of $V$ induces $2K_2$ (degree sequence $(1,1,1,1)$) or $K_3 + K_1$ (degree sequence $(0,2,2,2)$) in $G = (V, E)$.

**$\mathsf{NP}$-hardness.** We reduce from the promise graph homomorphism problem $\mathrm{PCSP}(C_5, K_3)$: given a finite simple graph $H = (U, E_H)$ promised to satisfy either $H \to C_5$ (a graph homomorphism to the $5$-cycle $C_5$) or $H \not\to K_3$ (i.e., $H$ is not $3$-colorable), decide which case holds. $\mathrm{PCSP}(C_5, K_3)$ is unconditionally $\mathsf{NP}$-hard: proved by Barto, Bulín, Krokhin, and Opršal (*Algebraic approach to promise constraint satisfaction*, *J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`; `arXiv:1811.00970v3`, Lemma `C_5,K_3` and L1610) and also a special case of Krokhin, Opršal, Wrochna, and Živný (*Topology and adjunction in promise constraint satisfaction*, *SIAM J. Comput.* 52(1):38–79, 2023, DOI `10.1137/20M1378223`; `arXiv:2003.11351v3`, Corollary `thm:square-free`, since $K_3$ is square-free and $C_5 \to K_3$).

Given a finite simple graph $H = (U, E_H)$, construct the $\mathrm{SP}(\{2K_2, K_3 + K_1\}\text{-free})$ instance $(G_1, G_2)$ on the vertex set
$$V := \{0, 1, 2\} \sqcup U,$$
with required edges
$$E(G_1) := \{01, 12, 02\} \cup E_H$$
and forbidden non-edges
$$\textstyle\binom{V}{2} \setminus E(G_2) := \{0u : u \in U\}.$$
All other pairs of distinct vertices (all pairs between $\{1, 2\}$ and $U$, and all non-edges of $H$) lie in $E(G_2) \setminus E(G_1)$. Clearly $E(G_1)$ and $\{0u : u \in U\}$ are disjoint, and constructing $(G_1, G_2)$ (or its complement $(\overline{G_2}, \overline{G_1})$ for $\mathrm{SP}(\{C_4, \mathrm{claw}\}\text{-free})$) takes $O((|U| + 3)^2)$ time.

*(Completeness.)* Suppose there exists a graph homomorphism $h : H \to C_5$, where $V(C_5) = \mathbb{Z}_5$ with edges $\{i, i+1 \bmod 5\}$. Define $G = (V, E_G)$ by
$$E_G := \{01, 12, 02\} \cup \{1u, 2u : u \in U\} \cup \{uv \in \textstyle\binom{U}{2} : h(u) - h(v) \in \{1, 4\} \bmod 5\}.$$
Because $h$ is a homomorphism, every edge $uv \in E_H$ satisfies $h(u) - h(v) \in \{1, 4\} \bmod 5$, so $E(G_1) \subseteq E_G$; and $0u \notin E_G$ for all $u \in U$, so $E_G \subseteq E(G_2)$. Notice that vertices $1$ and $2$ are **universal** in $G$ (adjacent to every other vertex of $V$), and $G[U]$ is a blow-up of $C_5$.

- **$G$ is $2K_2$-free:** Let $e_1 = xy$ and $e_2 = wz$ be any two vertex-disjoint edges of $G$.
  - If $\{x, y, w, z\} \cap \{1, 2\} \neq \emptyset$, say $x \in \{1, 2\}$, then $x$ is universal in $G$, so $xw, xz \in E_G$, and $\{x, y, w, z\}$ does not induce $2K_2$.
  - Otherwise $\{x, y, w, z\} \subseteq \{0\} \cup U$. Since $0$ has no neighbor in $U$, in fact $\{x, y, w, z\} \subseteq U$. Thus $h(x)h(y)$ and $h(w)h(z)$ are edges of $C_5$. Check the relative position of two edges in $C_5$:
    - if they are equal, say $\{i, i+1\}$, then $\{h(x), h(y)\} = \{h(w), h(z)\} = \{i, i+1\}$, so $x$ is adjacent to one of $w, z$;
    - if they share a vertex, say $\{i, i+1\}$ and $\{i, i-1\}$, then the vertex mapping to $i$ in $\{x, y\}$ is adjacent to the vertex mapping to $i-1$ in $\{w, z\}$;
    - if they are disjoint, say $\{i, i+1\}$ and $\{i+2, i+3\}$, then the vertex mapping to $i+1$ is adjacent to the vertex mapping to $i+2$.
    In every case there is an edge between $\{x, y\}$ and $\{w, z\}$, so $\{x, y, w, z\}$ does not induce $2K_2$.

- **$G$ is $(K_3 + K_1)$-free:** Let $K \subseteq V$ be any triangle of $G$, and let $w \in V \setminus K$. We claim $K \cap \{1, 2\} \neq \emptyset$: otherwise $K \subseteq \{0\} \cup U$, and since $0$ is isolated in $G[\{0\} \cup U]$, we would have $K \subseteq U$, impossible because $h$ maps any triangle in $G[U]$ to a triangle in $C_5$, which does not exist. Since $K$ contains a universal vertex of $G$ (namely $1$ or $2$), $w$ is adjacent to at least one vertex of $K$.

Hence $G \in \mathcal{SW}_{\{2K_2, K_3 + K_1\}}(G_1, G_2)$ (and $\overline{G} \in \mathcal{SW}_{\{C_4, \mathrm{claw}\}}(\overline{G_2}, \overline{G_1})$).

*(Soundness.)* Suppose there exists a $\{2K_2, K_3 + K_1\}$-free graph $G = (V, E_G)$ with $E(G_1) \subseteq E_G \subseteq E(G_2)$. Consider the induced subgraph $G[U]$:
- $G[U]$ is **$2K_2$-free**, because $2K_2$-freeness is hereditary.
- $G[U]$ is **$K_3$-free**: if $\{u, v, w\} \subseteq U$ formed a triangle in $G[U]$, then since $0u, 0v, 0w \notin E(G_2)$ (hence not in $E_G$), the set $\{u, v, w, 0\}$ would induce $K_3 + K_1$ in $G$, a contradiction.

By the Lemma, $\chi(G[U]) \le 3$. Because $E_H \subseteq E(G_1) \subseteq E_G$, $H$ is a spanning subgraph of $G[U]$, so $\chi(H) \le \chi(G[U]) \le 3$, i.e., $H \to K_3$. Contrapositively, if $H \not\to K_3$, then $(G_1, G_2)$ and $(\overline{G_2}, \overline{G_1})$ are no-instances.

Since the reduction runs in polynomial time, both $\mathrm{SP}(\{2K_2, K_3 + K_1\}\text{-free})$ and $\mathrm{SP}(\{C_4, \mathrm{claw}\}\text{-free})$ are $\mathsf{NP}$-complete. $\square$
