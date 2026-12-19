# $\mathsf{NP}$-Completeness of the $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-Free Graph Sandwich Problem

## Definitions and Notation

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, let $N_G(v) = \{u \in V : uv \in E\}$ and let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote the complement of $G$. We write:
- $K_r$ for the complete graph on $r$ vertices;
- $\mathrm{diamond}$ for the unique $4$-vertex simple graph with $5$ edges ($K_4$ minus one edge), and $\overline{\mathrm{diamond}} = K_2 + 2K_1$ for its complement (unique $4$-vertex simple graph with $1$ edge);
- $\mathrm{claw} = K_{1,3}$ for the $4$-vertex star (degree sequence $(1,1,1,3)$), and $\overline{\mathrm{claw}} = K_3 + K_1$ for its complement (degree sequence $(0,2,2,2)$).

Clearly a graph $G$ is $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-free if and only if $\overline{G}$ is $\{\mathrm{diamond}, K_3 + K_1\}$-free.

The **$\mathcal{F}$-free Graph Sandwich Problem** (decision version), denoted $\mathrm{SP}(\mathcal{F}\text{-free})$, takes as input a pair $(G_1, G_2)$ of simple graphs on a common vertex set $V$ with $E(G_1) \subseteq E(G_2)$, and asks whether there exists an $\mathcal{F}$-free graph $G = (V, E)$ with $E(G_1) \subseteq E \subseteq E(G_2)$. Let $\mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ denote the set of all such graphs $G$.

By taking complements,
$$G \in \mathcal{SW}_{\{\overline{\mathrm{diamond}}, \mathrm{claw}\}}(G_1, G_2) \iff \overline{G} \in \mathcal{SW}_{\{\mathrm{diamond}, K_3 + K_1\}}(\overline{G_2}, \overline{G_1}),$$
so the polynomial-time (indeed logspace) involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ reduces $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \mathrm{claw}\}\text{-free})$ and $\mathrm{SP}(\{\mathrm{diamond}, K_3 + K_1\}\text{-free})$ to each other.

---

## Theorem ($\mathsf{NP}$-Completeness)

**Theorem.** *The $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-free Graph Sandwich Problem (decision version) — and equivalently the $\{\mathrm{diamond}, K_3 + K_1\}$-free Graph Sandwich Problem — is $\mathsf{NP}$-complete.*

### Proof

**Membership in $\mathsf{NP}$.** Given an instance $(G_1, G_2)$ on $n = |V|$ vertices, nondeterministically guess an edge set $E$ with $E(G_1) \subseteq E \subseteq E(G_2)$, and check in $O(n^4)$ deterministic time that no $4$-vertex subset of $V$ induces $\overline{\mathrm{diamond}}$ ($1$ edge) or $\mathrm{claw}$ (degree sequence $(1,1,1,3)$) in $G = (V, E)$.

**$\mathsf{NP}$-hardness.** We reduce from **$3$-colorability of triangle-free graphs**, which is unconditionally $\mathsf{NP}$-complete (F. Maffray and M. Preissmann, *On the $\mathsf{NP}$-completeness of the $k$-colorability problem for triangle-free graphs*, *Discrete Mathematics* 162(1–3):313–317, 1996).

Given a finite simple $K_3$-free graph $H = (U, E_H)$, construct the $\mathrm{SP}(\{\mathrm{diamond}, K_3 + K_1\}\text{-free})$ instance $(G_1, G_2)$ on the vertex set
$$V := T \sqcup Z \sqcup U, \qquad T := \{0, 1, 2\}, \qquad Z := \{z_0, z_1, z_2\},$$
with required edges
$$E(G_1) := \{01, 12, 02\} \cup \{0 z_0,\; 1 z_1,\; 2 z_2\} \cup E_H$$
and forbidden non-edges
$$\textstyle\binom{V}{2} \setminus E(G_2) := \{z_i j : i, j \in \{0, 1, 2\},\; i \neq j\} \cup \{z_i u : i \in \{0, 1, 2\},\; u \in U\}.$$
*(Pairs between $T$ and $U$, pairs within $Z$, and non-edges of $H$ lie in $E(G_2) \setminus E(G_1)$.)* Clearly $E(G_1)$ and $\binom{V}{2} \setminus E(G_2)$ are disjoint, and constructing $(G_1, G_2)$ (or its complement $(\overline{G_2}, \overline{G_1})$ for $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \mathrm{claw}\}\text{-free})$) takes $O((|U| + 6)^2)$ time.

We prove that $H$ is $3$-colorable if and only if $\mathcal{SW}_{\{\mathrm{diamond}, K_3 + K_1\}}(G_1, G_2) \neq \emptyset$.

*(Forward direction: $H$ is $3$-colorable $\implies$ yes-instance.)* Let $\phi : U \to \{0, 1, 2\}$ be a proper $3$-coloring of $H$, and write $V_i := \phi^{-1}(i)$ for $i \in \{0, 1, 2\}$ (each $V_i$ is an independent set in $H$). Define $G = (V, E_G)$ by
$$E_G := E(G_1) \cup \{u \phi(u) : u \in U\}.$$
No forbidden pair is added (none of the added edges is incident to $Z$), so $E(G_1) \subseteq E_G \subseteq E(G_2)$. We determine all triangles of $G$:
- For each $i \in \{0, 1, 2\}$, $N_G(z_i) = \{i\}$, so $z_i$ lies in no triangle.
- For each $i \in \{0, 1, 2\}$, letting $\{j, k\} = \{0, 1, 2\} \setminus \{i\}$, we have $N_G(i) = \{j, k, z_i\} \cup V_i$. Inside $G[N_G(i)]$, vertex $z_i$ is isolated, and $V_i$ is independent with no edges to $\{j, k\}$ (since every $u \in V_i$ has $N_G(u) \cap T = \{i\}$). Hence the unique edge inside $G[N_G(i)]$ is $jk$, so the unique triangle of $G$ containing $i$ is $T = \{0, 1, 2\}$.
- The induced subgraph $G[U] = H$ is $K_3$-free by hypothesis.

Therefore **$T = \{0, 1, 2\}$ is the unique triangle of $G$**.
- **$G$ is $\mathrm{diamond}$-free:** any $\mathrm{diamond}$ contains two distinct triangles, which is impossible since $G$ has only one triangle $T$.
- **$G$ is $(K_3 + K_1)$-free:** the only triangle is $T$, and every vertex in $V \setminus T = Z \sqcup V_0 \sqcup V_1 \sqcup V_2$ has a neighbor in $T$ ($z_i$ and every $u \in V_i$ are adjacent to $i \in T$).

Hence $G \in \mathcal{SW}_{\{\mathrm{diamond}, K_3 + K_1\}}(G_1, G_2)$ (and $\overline{G} \in \mathcal{SW}_{\{\overline{\mathrm{diamond}}, \mathrm{claw}\}}(\overline{G_2}, \overline{G_1})$).

*(Reverse direction: yes-instance $\implies H$ is $3$-colorable.)* Suppose $G = (V, E_G)$ is a $\{\mathrm{diamond}, K_3 + K_1\}$-free graph with $E(G_1) \subseteq E_G \subseteq E(G_2)$.

1. **$G$ is $K_4$-free.** Let $K \subseteq V$ be a maximal clique of $G$ containing the triangle $T = \{0, 1, 2\}$, so $|K| \ge 3$. Since $z_0 1 \notin E(G_2)$ (hence $z_0 1 \notin E_G$), we have $z_0 \notin K$ and in fact $G$ is not complete. Pick any vertex $w \in V \setminus K$. By maximality of $K$, $w$ has at least one non-neighbor $x \in K$. Moreover, $w$ has at most one neighbor in $K$: if $y, y' \in N_G(w) \cap K$ were distinct, then $\{x, y, y', w\}$ would have the five edges $xy, xy', yy', wy, wy'$ and the single non-edge $wx$, inducing $\mathrm{diamond}$, a contradiction. If $|K| \ge 4$, then $|K \setminus N_G(w)| \ge 3$, so choosing three distinct non-neighbors $x_1, x_2, x_3 \in K \setminus N_G(w)$ yields $\{x_1, x_2, x_3, w\} \cong K_3 + K_1$, a contradiction. Thus $|K| = 3$. In fact, this same argument shows that *every* maximal clique containing any triangle of $G$ has size $3$, so $G$ is $K_4$-free.

2. **Every $u \in U$ has a unique neighbor in $T$.** Fix $u \in U$.
   - $|N_G(u) \cap T| \neq 0$, otherwise $T \cup \{u\}$ induces $K_3 + K_1$.
   - $|N_G(u) \cap T| \neq 2$, otherwise $T \cup \{u\}$ induces $\mathrm{diamond}$.
   - $|N_G(u) \cap T| \neq 3$, otherwise $T \cup \{u\}$ induces $K_4$, contradicting (1).

   Thus $|N_G(u) \cap T| = 1$, so we may define $\phi : U \to \{0, 1, 2\}$ by letting $\phi(u)$ be the unique vertex in $N_G(u) \cap T$.

3. **$\phi$ is a proper $3$-coloring of $H$.** Suppose for contradiction that $uv \in E_H$ (hence $uv \in E(G_1) \subseteq E_G$) and $\phi(u) = \phi(v) = i \in \{0, 1, 2\}$. Choose any $j \in \{0, 1, 2\} \setminus \{i\}$. Then $\{i, u, v\}$ is a triangle in $G$, while $z_j$ is non-adjacent to $i$ (forbidden edge $z_j i$) and non-adjacent to both $u$ and $v$ (forbidden edges $z_j u, z_j v$). Thus $\{i, u, v, z_j\}$ induces $K_3 + K_1$, a contradiction.

Therefore $H$ is $3$-colorable. (Notice that the reverse direction holds for arbitrary simple graphs $H$, and the edge case $U = \emptyset$ holds trivially as $H$ is $3$-colorable and $E_G = E(G_1)$ gives a valid witness.)

Since the reduction runs in polynomial time, both $\mathrm{SP}(\{\mathrm{diamond}, K_3 + K_1\}\text{-free})$ and $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \mathrm{claw}\}\text{-free})$ are $\mathsf{NP}$-complete. $\square$
