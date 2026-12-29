# Proof: `3-STRONG ORIENTATION` is NP-Complete (with Uniform Companion Reproof for Fixed $k \ge 4$)

See [TARGET.md](TARGET.md) for the exact problem statement, source reference, and prior-art attribution, and [verify.py](verify.py) for exact pure-integer verification of finite instances, invariants, and mutation tests.

## Main Theorem

**Theorem.** *The decision problem `3-STRONG ORIENTATION` is $\mathsf{NP}$-complete. Moreover, the same crux-and-gadget reduction framework yields a self-contained uniform $\mathsf{NP}$-completeness proof of `k-STRONG ORIENTATION` for every fixed integer $k \ge 3$.*

*(Prior art and complete $k \ge 1$ dichotomy: $k = 1$ is trivially in $\mathsf{P}$; $k = 2$ was proved $\mathsf{NP}$-complete by Chvátal and Thomassen, *J. Combin. Theory Ser. B* **24**(1):61–75, 1978, `doi:10.1016/0095-8956(78)90078-3`; and every fixed $k \ge 4$ was already proved $\mathsf{NP}$-complete — even on chordal graphs — by Fomin, Matamala, and Rapaport, *J. Graph Theory* **45**(4):255–269, 2004, `doi:10.1002/jgt.10160`, `ALCOMFT-TR-02-17` [independently cited by Eggemann–Noble, *Discrete Appl. Math.* 2012, `arXiv:1004.2478:L106`]. Gehér, Kölbl, Mendoza-Cadena, and Szabo [`arXiv:2402.06259v2`, July 2025, lines 367–368, 414] misattributed the $d \ge 4$ hardness to Chvátal–Thomassen 1978 while confirming that $d = 3$ remained unresolved. Our novel contribution is Case 3 settling **`3-STRONG ORIENTATION` ($k = 3$)** via a cyclic-tournament and $(t+1)$-subset-code gadget, closing the final open integer in the $k \ge 1$ dichotomy; Cases 1–2 [$k \ge 4$] are included as a self-contained uniform companion reproof directly realizing Bensmail–Duvignau–Kirgizov's Section 3 [p. 40] crux-modification conjecture.)*

---

## 1. Membership in $\mathsf{NP}$

Given a simple undirected graph $G = (V, E)$ and a candidate orientation $\overrightarrow{G}$ of $G$ (a subset of ordered pairs containing exactly one of $(u, v), (v, u)$ for each $uv \in E$, encoded in $O(|V| + |E|)$ bits), we run breadth-first search from every vertex $u \in V$ in $\overrightarrow{G}$ in total time $O(|V|(|V| + |E|))$ and accept if and only if $\operatorname{dist}(\overrightarrow{G}, u, v) \le k$ for every ordered pair $(u, v)$ of distinct vertices. Hence `k-STRONG ORIENTATION` $\in \mathsf{NP}$.

*(Remark: for $|V| \le 1$, $\overrightarrow{G}$ is vacuously $k$-strong; for $|V| = 2$, no oriented graph is $k$-strong.)*

---

## 2. Reduction Overview

Fix an integer $k \ge 3$. Write $k = 2x + r$ with $x = \lfloor k/2 \rfloor \ge 1$ and $r \in \{0, 1\}$, and set $d_1 = x = \lfloor k/2 \rfloor$ and $d_2 = x + r = \lceil k/2 \rceil$, so $d_1 + d_2 = k$, $d_1 \ge 1$, and $d_2 \ge 2$.

We give a polynomial-time many-one reduction from `2-VERTEX-COLOURING OF 3-UNIFORM HYPERGRAPHS` (NP-complete by Lovász, *Coverings and coloring of hypergraphs*, 1973; cited as `[5]` in Bensmail–Duvignau–Kirgizov 2016):

> Given a 3-uniform hypergraph $H = (X, \mathcal{E})$, does there exist a coloring $c : X \to \{\text{blue}, \text{red}\}$ such that every hyperedge $E \in \mathcal{E}$ contains at least one blue vertex and at least one red vertex?

**Preprocessing.** Deduplicate any identical hyperedges and remove any isolated vertex (belonging to no hyperedge), since isolated vertices may be colored arbitrarily. If $\mathcal{E} = \emptyset$, then $H$ is trivially 2-colorable; output the triangle $K_3$, whose directed 3-cycle orientation has strong diameter $2 < 3 \le k$. Thus assume $H = (X, \mathcal{E})$ has $X = \{x_1, \dots, x_n\}$ and $\mathcal{E} = \{E_1, \dots, E_m\}$ with $m \ge 1$, each $E_j$ consisting of 3 distinct vertices, and every $x_i$ appearing in $n_i \ge 1$ hyperedges (hence $n \ge 3$ and $n \le \sum_{i=1}^n n_i = 3m$).

The constructed simple undirected graph $G_H$ has three parts:
1. The **crux graph** $G^c_H$ of Bensmail–Duvignau–Kirgizov (2016, Proof of Theorem 5, pp. 34–36), together with its set $\mathcal{R}$ of unordered **representative pairs** $\{u, v\} \subseteq V(G^c_H)$.
2. For each representative pair $\{u, v\} \in \mathcal{R}$, a brand-new internally vertex-disjoint path $Q_{u,v}$ of length $k$ joining $u$ and $v$. (In the backward direction, $Q_{u,v}$ can supply a $k$-dipath in at most one direction, forcing $G^c_H$ to supply the other; in the forward direction, $Q_{u,v}$ is oriented opposite to the $k$-dipath supplied by $\overrightarrow{G^c_H}$.)
3. A **gadget layer** attached to every vertex $w$ in
   $$R_0 := V(G^c_H) \cup \bigcup_{\{u,v\} \in \mathcal{R}} V_{\mathrm{int}}(Q_{u,v}),$$
   which (a) creates no path of length $\le k$ between any representative pair $\{u, v\} \in \mathcal{R}$, and (b) admits a fixed orientation making $\operatorname{dist}(\overrightarrow{G_H}, a, b) \le k$ for every ordered pair $(a, b)$ of distinct vertices except the two directions between each $\{u, v\} \in \mathcal{R}$.

*(Key difference from the Section 3 sketch in the source paper: attaching gadgets to the internal vertices of each $Q_{u,v}$ as well as $V(G^c_H)$ decouples the direction choice of $Q_{u,v}$ from the shared vertex gadgets $G_u, G_v$, while removing the level-$x$ clique for even $k \ge 4$ simplifies the distance analysis, and adding a pair of cyclic-tournament hubs handles the tight case $k = 3$ where $x = 1$.)*

---

## 3. The Crux Graph $G^c_H$ and Good Orientations

Construct $G^c_H$ as follows. (Whenever we say *join $\{a, b\}$ by a path of length $\ell$*, we introduce $\ell - 1$ new internal vertices of degree $2$ forming a path $a P b$ of length $\ell$; all such internal vertices are distinct across all paths.)

- **Vertices:**
  - For each $x_i \in X$: vertices $u_i$, $u'_i$, and one vertex $v_{i,j}$ for each $j \in \{1, \dots, m\}$ such that $x_i \in E_j$.
  - For each $E_j = \{x_{i_1}, x_{i_2}, x_{i_3}\} \in \mathcal{E}$ (fixing an arbitrary ordering $(i_1, i_2, i_3)$ of the three indices):
    - If $k$ is **even**: add two vertices $a_j, a'_j$, and set $s(v_{i_t, j}) := a_j$ and $s'(v_{i_t, j}) := a'_j$ for $t \in \{1, 2, 3\}$.
    - If $k$ is **odd**: add two vertex-disjoint triangles (3-cycles) $a_j b_j c_j a_j$ and $a'_j b'_j c'_j a'_j$, and set $(s(v_{i_1,j}), s(v_{i_2,j}), s(v_{i_3,j})) := (a_j, b_j, c_j)$ and $(s'(v_{i_1,j}), s'(v_{i_2,j}), s'(v_{i_3,j})) := (a'_j, b'_j, c'_j)$.
- **Paths:**
  - For each $x_i \in X$: join $\{u_i, u'_i\}$ by a path $u_i P u'_i$ of length $d_1 = \lfloor k/2 \rfloor \ge 1$.
  - For each incidence $x_i \in E_j$: join $\{u'_i, v_{i,j}\}$ by a path $u'_i P v_{i,j}$ of length $d_2 = \lceil k/2 \rceil \ge 2$, join $\{v_{i,j}, s(v_{i,j})\}$ by a path $v_{i,j} P s(v_{i,j})$ of length $d_1$, and join $\{v_{i,j}, s'(v_{i,j})\}$ by a path $v_{i,j} P s'(v_{i,j})$ of length $d_1$.

Observe that $G^c_H$ is simple: every path has length $\ge 1$, and no pair of distinct named vertices is joined by more than one path (in particular, $s(v_{i,j}) \ne s'(v_{i,j})$ and the triangle edges connect pairs among $\{a_j, b_j, c_j\}$ or $\{a'_j, b'_j, c'_j\}$ disjoint from all $v_{i,j}$).

Define the **representative pairs** $\mathcal{R}$ as the set of unordered pairs of distinct vertices of $G^c_H$ of the following three types:
1. $\{u_i, v_{i,j}\}$ for every $x_i \in E_j$ ($3m$ pairs).
2. $\{u'_i, s(v_{i,j})\}$ for every $x_i \in E_j$ ($3m$ pairs).
3. $\{v_{i_1,j}, v_{i_2,j}\}$ for every $E_j \in \mathcal{E}$ and distinct $x_{i_1}, x_{i_2} \in E_j$ ($3m$ pairs).

Thus $|\mathcal{R}| = 9m \ge 9$, and all pairs in $\mathcal{R}$ are distinct (since the vertex families $\{u_i\}$, $\{u'_i\}$, $\{v_{i,j}\}$, and $\{s(v_{i,j})\}$ are pairwise disjoint, and the hyperedge index $j$ is uniquely determined by $v_{i,j}$).

Call an orientation $\overrightarrow{G^c_H}$ of $G^c_H$ **good** if for every representative pair $\{u, v\} \in \mathcal{R}$, $\overrightarrow{G^c_H}$ contains a dipath of length at most $k$ from $u$ to $v$ **or** from $v$ to $u$.

### Lemma 1 (Short Paths in $G^c_H$ for Representative Pairs)

*For every representative pair $\{u, v\} \in \mathcal{R}$:*
1. *If $\{u, v\} = \{u_i, v_{i,j}\}$ (Type 1), the unique simple path in $G^c_H$ of length at most $k$ joining $u_i$ and $v_{i,j}$ is $u_i P u'_i P v_{i,j}$, of length $d_1 + d_2 = k$.*
2. *If $\{u, v\} = \{u'_i, s(v_{i,j})\}$ (Type 2), the unique simple path in $G^c_H$ of length at most $k$ joining $u'_i$ and $s(v_{i,j})$ is $u'_i P v_{i,j} P s(v_{i,j})$, of length $d_2 + d_1 = k$.*
3. *If $\{u, v\} = \{v_{i_1,j}, v_{i_2,j}\}$ (Type 3, $i_1 \ne i_2$), there are exactly two simple paths in $G^c_H$ of length at most $k$ joining $v_{i_1,j}$ and $v_{i_2,j}$: the $s$-side path (length $k$) passing through $s(v_{i_1,j})$ and $s(v_{i_2,j})$ (which coincide when $k$ is even and are adjacent in the triangle $a_j b_j c_j$ when $k$ is odd), and the analogous $s'$-side path (length $k$) passing through $s'(v_{i_1,j})$ and $s'(v_{i_2,j})$.*

*In particular, no two vertices forming a representative pair are adjacent in $G^c_H$ (since $k \ge 3$).*

**Proof.**
Note that the degree-2 internal vertices of each added path cannot be bypassed or exited midway.
1. Since $u_i$ has degree $1$ in $G^c_H$, any simple path from $u_i$ begins with $u_i P u'_i$ (length $d_1$). The remaining length budget is $k - d_1 = d_2$. Every other path leaving $u'_i$ is a path $u'_i P v_{i,j'}$ of length $d_2$ (with $x_i \in E_{j'}$), which in at most $d_2$ edges reaches no named vertex other than $v_{i,j'}$. Thus $v_{i,j}$ is reached uniquely via $u'_i P v_{i,j}$.
2. Leaving $u'_i$ along $u'_i P u_i$ ends at the degree-1 vertex $u_i$, so any simple path from $u'_i$ to $s(v_{i,j})$ begins with $u'_i P v_{i,j'}$ (length $d_2$) for some $j'$ with $x_i \in E_{j'}$. The remaining budget is $k - d_2 = d_1$. Every other path leaving $v_{i,j'}$ has length $d_1$ and ends at $s(v_{i,j'})$ or $s'(v_{i,j'})$. Since hyperedge gadgets are disjoint for distinct $j'$ and $s(v_{i,j}) \ne s'(v_{i,j})$, only $j' = j$ and the path $v_{i,j} P s(v_{i,j})$ reach $s(v_{i,j})$.
3. Let $P$ be a simple path of length $\le k$ from $v_{i_1,j}$ to $v_{i_2,j}$.
   - If $P$ begins along $v_{i_1,j} P u'_{i_1}$ (length $d_2$), the remaining budget is $d_1$. Every other branch from $u'_{i_1}$ is either $u'_{i_1} P u_{i_1}$ (length $d_1$, dead end $u_{i_1}$) or $u'_{i_1} P v_{i_1, j'}$ ($j' \ne j$, length $d_2 \ge d_1$), which reaches at best $v_{i_1, j'} \ne v_{i_2, j}$ (since $i_1 \ne i_2$). Thus this branch cannot reach $v_{i_2, j}$.
   - Otherwise, $P$ begins along $v_{i_1, j} P s(v_{i_1, j})$ or $v_{i_1, j} P s'(v_{i_1, j})$ (length $d_1$). By symmetry, consider $s(v_{i_1, j})$; the remaining budget is $d_2$.
     - If $k$ is even ($d_2 = d_1 = k/2$), then $s(v_{i_1,j}) = a_j$, whose other branches are paths of length $k/2$ to $v_{i_2,j}$ and $v_{i_3,j}$; only $a_j P v_{i_2,j}$ reaches $v_{i_2,j}$.
     - If $k$ is odd ($d_2 = d_1 + 1$), the edges leaving $s(v_{i_1,j})$ other than backtracking go to the two other triangle vertices $s(v_{i_2,j})$ and $s(v_{i_3,j})$, leaving budget $d_1$. From $s(v_{i_3,j})$, taking the triangle edge to $s(v_{i_2,j})$ leaves budget $d_1 - 1 < d_1$ (too short to traverse $s(v_{i_2,j}) P v_{i_2,j}$ of length $d_1$), and taking $s(v_{i_3,j}) P v_{i_3,j}$ (length $d_1$) ends at $v_{i_3,j} \ne v_{i_2,j}$. From $s(v_{i_2,j})$, taking the triangle edge to $s(v_{i_3,j})$ leaves budget $d_1 - 1$ (too short to reach any $v_{i_r,j}$), so the only continuation reaching $v_{i_2,j}$ is $s(v_{i_2,j}) P v_{i_2,j}$ (length $d_1$).
   Hence exactly two simple paths of length $\le k$ join $v_{i_1,j}$ and $v_{i_2,j}$, both of length $k$. $\square$

### Lemma 2 (Crux Equivalence)

*$G^c_H$ admits a good orientation if and only if $H$ is 2-colorable.*

**Proof.**
($\Rightarrow$) Let $\overrightarrow{G^c_H}$ be a good orientation of $G^c_H$. First, fix any $x_i \in X$ and choose some $j_0$ with $x_i \in E_{j_0}$ (exists as $n_i \ge 1$). By Lemma 1(1), $u_i P u'_i P v_{i,j_0}$ is the unique path of length $\le k$ between $u_i$ and $v_{i,j_0}$, so it is a dipath in one of the two directions.
- If it is oriented $\overrightarrow{u_i P u'_i P v_{i,j_0}}$, then $\overrightarrow{u_i P u'_i}$ is a dipath (of length $d_1 \ge 1$). For every $j$ with $x_i \in E_j$, Lemma 1(1) forces $u_i P u'_i P v_{i,j}$ to be oriented from $u_i$ to $v_{i,j}$ (so $\overrightarrow{u'_i P v_{i,j}}$ is a dipath of length $d_2 \ge 2$), and then Lemma 1(2) forces $u'_i P v_{i,j} P s(v_{i,j})$ to be oriented from $u'_i$ to $s(v_{i,j})$, so $\overrightarrow{v_{i,j} P s(v_{i,j})}$ is a dipath for every $j$ with $x_i \in E_j$. Color $x_i$ **blue**.
- Symmetrically, if it is oriented $\overrightarrow{v_{i,j_0} P u'_i P u_i}$, then $\overrightarrow{s(v_{i,j}) P v_{i,j}}$ is a dipath for every $j$ with $x_i \in E_j$. Color $x_i$ **red**.

We show this 2-coloring is proper. Suppose for contradiction some hyperedge $E_j = \{x_{i_1}, x_{i_2}, x_{i_3}\}$ is monochromatic, say all blue (the all-red case is symmetric by reversing all arcs). Then for every $t \in \{1, 2, 3\}$, the path $v_{i_t,j} P s(v_{i_t,j})$ is directed away from $v_{i_t,j}$ (toward $s(v_{i_t,j})$). Thus for no distinct $t, t' \in \{1, 2, 3\}$ can the $s$-side path between $v_{i_t,j}$ and $v_{i_{t'},j}$ be a dipath in either direction. By Lemma 1(3), since $\overrightarrow{G^c_H}$ is good, for all three pairs $\{v_{i_t,j}, v_{i_{t'},j}\}$ the $s'$-side path must be a dipath in at least one direction. In particular, each of the three paths $v_{i_t,j} P s'(v_{i_t,j})$ ($t = 1, 2, 3$) is a dipath directed either toward $s'(v_{i_t,j})$ or away from $s'(v_{i_t,j})$. By the pigeonhole principle, two distinct indices $t, t' \in \{1, 2, 3\}$ share the same direction (both toward or both away from their $s'$-endpoints). Then the $s'$-side path between $v_{i_t,j}$ and $v_{i_{t'},j}$ cannot be a dipath in either direction (regardless of how the triangle $a'_j b'_j c'_j$ is oriented when $k$ is odd), contradicting that $\overrightarrow{G^c_H}$ is good.

($\Leftarrow$) Let $c : X \to \{\text{blue}, \text{red}\}$ be a proper 2-coloring of $H$.
- For each blue $x_i$, orient $\overrightarrow{u_i P u'_i}$ and, for every $j$ with $x_i \in E_j$, orient $\overrightarrow{u'_i P v_{i,j}}$ and $\overrightarrow{v_{i,j} P s(v_{i,j})}$.
- For each red $x_i$, orient $\overrightarrow{u'_i P u_i}$ and, for every $j$ with $x_i \in E_j$, orient $\overrightarrow{v_{i,j} P u'_i}$ and $\overrightarrow{s(v_{i,j}) P v_{i,j}}$.
This creates $k$-dipaths for all Type 1 and Type 2 representative pairs.
- For each hyperedge $E_j \in \mathcal{E}$, since $c$ is proper, two vertices of $E_j$ share one color and the third has the opposite color. Label them $x_p, x_q, x_w$ so that $c(x_p) = c(x_q) \ne c(x_w)$.
  - Assume first that $c(x_p) = c(x_q) = \text{blue}$ and $c(x_w) = \text{red}$. On the $s$-side, we already have $\overrightarrow{v_{p,j} P s(v_{p,j})}$, $\overrightarrow{v_{q,j} P s(v_{q,j})}$, and $\overrightarrow{s(v_{w,j}) P v_{w,j}}$. If $k$ is odd, orient the $s$-triangle as $\overrightarrow{s(v_{p,j}) s(v_{w,j})}$, $\overrightarrow{s(v_{q,j}) s(v_{w,j})}$, and $\overrightarrow{s(v_{p,j}) s(v_{q,j})}$. This yields $k$-dipaths from $v_{p,j}$ to $v_{w,j}$ and from $v_{q,j}$ to $v_{w,j}$. On the $s'$-side, orient $\overrightarrow{v_{p,j} P s'(v_{p,j})}$, $\overrightarrow{s'(v_{q,j}) P v_{q,j}}$, and $\overrightarrow{v_{w,j} P s'(v_{w,j})}$; if $k$ is odd, orient the $s'$-triangle as the 3-cycle $\overrightarrow{s'(v_{p,j}) s'(v_{q,j}) s'(v_{w,j}) s'(v_{p,j})}$. This yields a $k$-dipath from $v_{p,j}$ to $v_{q,j}$.
  - If instead $c(x_p) = c(x_q) = \text{red}$ and $c(x_w) = \text{blue}$, perform the exact reversal of all $s$-triangle and $s'$-side orientations above (yielding $k$-dipaths $v_{w,j} \leadsto v_{p,j}$, $v_{w,j} \leadsto v_{q,j}$, and $v_{q,j} \leadsto v_{p,j}$).
Thus all Type 3 pairs are also satisfied, so $\overrightarrow{G^c_H}$ is good. $\square$

---

## 4. Full Construction of $G_H$

Starting from $G^c_H$ and its representative set $\mathcal{R}$ ($|\mathcal{R}| = 9m \ge 9$):

1. **Companion paths $Q_{u,v}$.** For every representative pair $\{u, v\} \in \mathcal{R}$, join $\{u, v\}$ by a brand-new path $Q_{u,v}$ of length $k$ (with $k - 1 \ge 2$ new internal vertices $V_{\mathrm{int}}(Q_{u,v})$). Define the set of **gadget roots**
   $$R_0 := V(G^c_H) \cup \bigcup_{\{u,v\} \in \mathcal{R}} V_{\mathrm{int}}(Q_{u,v}), \qquad M := |R_0|.$$
   Note that $Q_{u,v}$ is distinct from all edges of $G^c_H$ since by Lemma 1 no representative pair is adjacent in $G^c_H$. Also, since $|\mathcal{R}| \ge 9$ and $k - 1 \ge 2$, there are $9m(k - 1) \ge 18$ internal vertices in $\bigcup V_{\mathrm{int}}(Q_{u,v})$, and each such internal vertex $q$ satisfies $\{q, w\} \notin \mathcal{R}$ for every $w \in R_0 \setminus \{q\}$. In particular:
   > **(P)** *Every root $u \in R_0$ has at least one non-representative partner $w \in R_0 \setminus \{u\}$ with $\{u, w\} \notin \mathcal{R}$.*

2. **Individual root gadgets $G_w$.** Remember $x = \lfloor k/2 \rfloor \ge 1$. For every root $w \in R_0$, introduce $2x$ new vertices $s_w^1, \dots, s_w^x, p_w^1, \dots, p_w^x$ (the *gadget* $G_w$, with *level $i$* consisting of $\{s_w^i, p_w^i\}$), and add the edges:
   - $w s_w^1$ and $w p_w^1$;
   - $p_w^i s_w^i$ for each $i \in \{1, \dots, x\}$;
   - all $4$ edges between level $i$ and level $i + 1$ ($s_w^i s_w^{i+1}, p_w^i p_w^{i+1}, p_w^i s_w^{i+1}, p_w^{i+1} s_w^i$) for each $i \in \{1, \dots, x - 1\}$.

3. **Inter-gadget connections** (three cases depending on $k$):
   - **Case 1: $k = 2x$ is even ($x \ge 2$, i.e. $k \ge 4$).**
     For every unordered pair $\{u, v\} \subseteq R_0$ with $u \ne v$ and $\{u, v\} \notin \mathcal{R}$, introduce a new shortcut vertex $e_{u,v}$ and add edges joining $e_{u,v}$ to:
     - $s_w^x$ and $p_w^x$ for *every* $w \in R_0$; and
     - $s_u^{x-1}, p_u^{x-1}, s_v^{x-1}, p_v^{x-1}$.
     *(Notice there is no clique on level $x$; every inter-gadget edge touches some $e_{u,v}$.)*
   - **Case 2: $k = 2x + 1$ is odd with $k \ge 5$ ($x \ge 2$).**
     Introduce two new hub vertices $z, z_2$ and edge $z z_2$. Join both $z$ and $z_2$ to $s_w^x$ and $p_w^x$ for every $w \in R_0$. For every unordered pair $\{u, v\} \subseteq R_0$ with $u \ne v$ and $\{u, v\} \notin \mathcal{R}$, add the two shortcut edges $s_u^x p_v^x$ and $s_v^x p_u^x$.
   - **Case 3: $k = 3$ ($x = 1$).**
     Start from Case 2 (hubs $z, z_2$ with edge $z z_2$, joined to $s_w^1, p_w^1$ for all $w \in R_0$, and shortcut edges $s_u^1 p_v^1, s_v^1 p_u^1$ for all non-representative pairs $\{u, v\}$). In addition, let $t \ge 2$ be the smallest integer such that $\binom{2t+1}{t+1} \ge M$, and set $K := 2t + 1$.
     - Add two sets of $K$ new hub vertices $Z^s = \{z_0^s, \dots, z_{K-1}^s\}$ and $Z^p = \{z_0^p, \dots, z_{K-1}^p\}$.
     - Turn $Z^s$ into a clique and $Z^p$ into a clique, and join every vertex of $Z^s \cup Z^p$ to both $z$ and $z_2$.
     - Assign to each root $w \in R_0$ a distinct $(t+1)$-element subset $A(w) \subseteq \{0, \dots, K - 1\}$.
     - For every $w \in R_0$ and every $h \in \{0, \dots, K - 1\}$, add the edges $s_w^1 z_h^s$ and $p_w^1 z_h^p$.

Let $V_{\mathrm{gad}} := V(G_H) \setminus R_0$ be all vertices introduced in Steps 2 and 3, and let $G_{\mathrm{gad}}$ be the subgraph of $G_H$ consisting of vertex set $R_0 \cup V_{\mathrm{gad}}$ and all edges introduced in Steps 2 and 3. Clearly $G_H$ is a simple undirected graph: all newly introduced vertex sets are pairwise disjoint, and every edge is added at most once (in Case 3, $s_w^1$ attaches to $Z^s$ while $p_w^1$ attaches to $Z^p$, and shortcut edges connect only $s_u^1$ to $p_v^1$ for $u \ne v$).

**Polynomial size.** We have $n \le 3m$, $|V(G^c_H)| = O(km)$, $|\mathcal{R}| = 9m$, so $M = |R_0| = O(km)$ and $|V_{\mathrm{gad}}| = O(kM + M^2)$ for even $k \ge 4$, $O(kM)$ for odd $k \ge 5$, and for $k = 3$: since $\binom{2t+3}{t+2}/\binom{2t+1}{t+1} = \frac{2(2t+3)}{t+2} \ge 2$ for all $t \ge 0$ and $\binom{5}{3} = 10 \ge 4$, we have $\binom{2t+1}{t+1} \ge 2^t$ for all $t \ge 2$, hence $K = 2t + 1 = O(\log M)$; moreover, the $M$ distinct $(t+1)$-subsets $A(w) \subseteq \{0, \dots, 2t\}$ are enumerated lexicographically in $O(M \log M)$ time by stopping after the first $M$ combinations (and indeed $\binom{2t+1}{t+1} < 4M$ by minimality of $t$, since $M \ge 18 > \binom{5}{3} = 10$ forces $t \ge 3$ and $\binom{2t+1}{t+1} = \frac{2(2t+1)}{t+1}\binom{2t-1}{t} < 4\binom{2t-1}{t} < 4M$). Thus $G_H$ is constructed in polynomial time in $|X| + |\mathcal{E}|$ (for every fixed $k \ge 3$; indeed, even jointly in $k + |X| + |\mathcal{E}|$).

---

## 5. Soundness (Backward Direction)

### Lemma 3 (Gadget Distance Lemma)

*For any two distinct roots $w_1, w_2 \in R_0$, every path in $G_{\mathrm{gad}}$ from $w_1$ to $w_2$ has length at least $k$, and if $\{w_1, w_2\} \in \mathcal{R}$ then it has length at least $k + 1$.*

**Proof.**
Let $P$ be a simple path in $G_{\mathrm{gad}}$ from $w_1$ to $w_2$. Let $a \in G_{w_1}$ be the vertex just before the first edge of $P$ leaving $\{w_1\} \cup G_{w_1}$, and let $b \in G_{w_2}$ be the vertex just after the last edge of $P$ entering $\{w_2\} \cup G_{w_2}$. Since the vertex sets $\{w_1\} \cup G_{w_1}$ and $\{w_2\} \cup G_{w_2}$ are disjoint, the subpath $P_{w_1 \to a}$ (inside $\{w_1\} \cup G_{w_1}$), the subpath $P_{a \to b}$ (of length at least $1$, starting with the first exit edge and ending with the last entry edge, which coincide if there is a direct edge between $G_{w_1}$ and $G_{w_2}$), and the subpath $P_{b \to w_2}$ (inside $\{w_2\} \cup G_{w_2}$) are edge-disjoint. Thus $\operatorname{len}(P) \ge \operatorname{dist}_{G_{w_1}^+}(w_1, a) + \operatorname{len}(P_{a \to b}) + \operatorname{dist}_{G_{w_2}^+}(b, w_2)$, where $G_w^+ := G_{\mathrm{gad}}[\{w\} \cup G_w]$ and $\operatorname{len}(P_{a \to b}) \ge 1$.

- **Case 1: $k = 2x$ even ($x \ge 2$).** Only vertices at levels $x - 1$ and $x$ of $G_w$ have edges leaving $\{w\} \cup G_w$. Thus $\operatorname{dist}(w_1, a) \ge x - 1$ and $\operatorname{dist}(b, w_2) \ge x - 1$. Since there are no edges directly between $G_{w_1}$ and $G_{w_2}$, the subpath $P_{a \to b}$ visits at least one vertex outside $\bigcup_w G_w$, namely some shortcut vertex $e_{u,v}$, so $\operatorname{len}(P_{a \to b}) \ge 2$. Therefore $\operatorname{len}(P) \ge (x - 1) + 2 + (x - 1) = 2x = k$.
  If $\operatorname{len}(P) = k$, equality forces: $\operatorname{dist}(w_1, a) = x - 1$ (so $a$ is at level $x - 1$ of $G_{w_1}$), $\operatorname{dist}(b, w_2) = x - 1$ (so $b$ is at level $x - 1$ of $G_{w_2}$), and $\operatorname{len}(P_{a \to b}) = 2$, so $a$ and $b$ share a common shortcut neighbor $e_{u,v}$. By construction, $e_{u,v}$ is adjacent to level $x - 1$ only of $G_u$ and $G_v$, forcing $\{w_1, w_2\} = \{u, v\} \notin \mathcal{R}$.

- **Case 2 & Case 3: $k = 2x + 1$ odd ($x \ge 1$).** Only level-$x$ vertices of $G_w$ have edges leaving $\{w\} \cup G_w$. Thus $\operatorname{dist}(w_1, a) = x$ and $\operatorname{dist}(b, w_2) = x$, so $\operatorname{len}(P) \ge x + 1 + x = 2x + 1 = k$.
  If $\operatorname{len}(P) = k$, equality forces $\operatorname{len}(P_{a \to b}) = 1$, i.e. $ab$ is a direct edge between level $x$ of $G_{w_1}$ and level $x$ of $G_{w_2}$. By construction (in both Case 2 and Case 3), such an edge exists only when $\{w_1, w_2\} \notin \mathcal{R}$. $\square$

### Corollary 4 (No External Short Paths for Representative Pairs)

*For every representative pair $\{u, v\} \in \mathcal{R}$, every simple path $P$ in $G_H$ of length at most $k$ from $u$ to $v$ is either contained entirely in $G^c_H$ or equal to $Q_{u,v}$.*

**Proof.**
Suppose $P$ is a simple path in $G_H$ from $u$ to $v$ with $\operatorname{len}(P) \le k$.
- If $P$ contains a vertex of $V_{\mathrm{gad}}$, let $P'$ be a maximal subpath of $P$ whose internal vertices all lie in $V_{\mathrm{gad}}$ (non-empty since $P$ enters $V_{\mathrm{gad}}$ and its endpoints $u, v$ lie in $R_0$). Then the endpoints $w_1, w_2$ of $P'$ lie in $R_0$, are distinct (since $P$ is simple), and $P'$ lies entirely in $G_{\mathrm{gad}}$. By Lemma 3, $\operatorname{len}(P') \ge k$. Since $\operatorname{len}(P) \le k$, we must have $P = P'$, hence $\{w_1, w_2\} = \{u, v\} \in \mathcal{R}$, so Lemma 3 gives $\operatorname{len}(P) = \operatorname{len}(P') \ge k + 1$, a contradiction.
- Otherwise, $P$ lies in $G^c_H \cup \bigcup_{\{a,b\} \in \mathcal{R}} Q_{a,b}$. If $P$ uses no edge of any $Q_{a,b}$, then $P \subseteq G^c_H$. If $P$ uses an edge of some $Q_{a,b}$, then because every internal vertex of $Q_{a,b}$ has degree $2$ in $G^c_H \cup \bigcup Q_{c,d}$ and $u, v \in V(G^c_H)$ are not internal vertices of $Q_{a,b}$, the simple path $P$ must traverse all $k$ edges of $Q_{a,b}$. Since $\operatorname{len}(P) \le k$, we must have $P = Q_{a,b}$, hence $\{a, b\} = \{u, v\}$ and $P = Q_{u,v}$. $\square$

### Proof of ($\Rightarrow$) ($G_H$ has a $k$-strong orientation $\implies$ $H$ is 2-colorable)

Let $\overrightarrow{G_H}$ be a $k$-strong orientation of $G_H$, and let $\overrightarrow{G^c_H}$ be its restriction to $G^c_H$. For every representative pair $\{u, v\} \in \mathcal{R}$, $\overrightarrow{G_H}$ contains a dipath $D_1$ of length $\le k$ from $u$ to $v$ and a dipath $D_2$ of length $\le k$ from $v$ to $u$ (both simple). By Corollary 4, each of $D_1, D_2$ is either contained in $\overrightarrow{G^c_H}$ or equal to an orientation of $Q_{u,v}$. Since $\overrightarrow{G_H}$ has no symmetric arcs and $Q_{u,v}$ is a path of length $k \ge 3$, $Q_{u,v}$ cannot be oriented simultaneously from $u$ to $v$ and from $v$ to $u$. Thus at least one of $D_1, D_2$ lies entirely in $\overrightarrow{G^c_H}$. Hence $\overrightarrow{G^c_H}$ is a good orientation of $G^c_H$, and by Lemma 2, $H$ is 2-colorable. $\square$

---

## 6. Completeness (Forward Direction)

Suppose $H$ is 2-colorable. By Lemma 2, $G^c_H$ admits a good orientation $\overrightarrow{G^c_H}$. Extend $\overrightarrow{G^c_H}$ to an orientation $\overrightarrow{G_H}$ of $G_H$ as follows:

1. **Companion paths $Q_{u,v}$.** For each $\{u, v\} \in \mathcal{R}$, since $\overrightarrow{G^c_H}$ is good, at least one direction (say from $v$ to $u$) has a dipath of length $\le k$ in $\overrightarrow{G^c_H}$. Orient $Q_{u,v}$ as a $k$-dipath in the opposite direction, from $u$ to $v$. Thus $\operatorname{dist}_s(\overrightarrow{G_H}, u, v) \le k$ for every $\{u, v\} \in \mathcal{R}$.

2. **Individual root gadgets $G_w$.** For every $w \in R_0$:
   - orient $\overrightarrow{w s_w^1}$ and $\overrightarrow{p_w^1 w}$;
   - for each $i \in \{1, \dots, x\}$, orient $\overrightarrow{p_w^i s_w^i}$;
   - for each $i \in \{1, \dots, x - 1\}$, orient $\overrightarrow{s_w^i s_w^{i+1}}$, $\overrightarrow{p_w^{i+1} p_w^i}$, $\overrightarrow{p_w^i s_w^{i+1}}$, and $\overrightarrow{p_w^{i+1} s_w^i}$.

   Note the following internal reachability bounds inside each $G_w$ (valid for all $x \ge 1$):
   - From $w$ to $s_w^i$: $i$ steps ($w \to s_w^1 \to \dots \to s_w^i$).
   - From $p_w^j$ to $w$: $j$ steps ($p_w^j \to \dots \to p_w^1 \to w$).
   - For any $a \in \{s_w^i, p_w^i\}$ with $1 \le i \le x - 1$, from $a$ to $s_w^x$: $x - i$ steps (via $a \to s_w^{i+1} \to \dots \to s_w^x$). Also $s_w^x \to s_w^x$ ($0$ steps) and $p_w^x \to s_w^x$ ($1$ step).
   - For any $b \in \{s_w^j, p_w^j\}$ with $1 \le j \le x$ (when $x \ge 2$), from $p_w^x$ to $b$: at most $x - 1$ steps! Explicitly:
     - to $p_w^j$: $x - j \le x - 1$ steps ($p_w^x \to \dots \to p_w^j$);
     - to $s_w^j$ with $j \ge 2$: $x - j + 1 \le x - 1$ steps ($p_w^x \to \dots \to p_w^j \to s_w^j$);
     - to $s_w^1$: $x - 1$ steps ($p_w^x \to \dots \to p_w^2 \to s_w^1$, using $\overrightarrow{p_w^2 s_w^1}$).

3. **Inter-gadget connections:**
   - **Case 1: $k = 2x$ even ($x \ge 2$).** For every shortcut vertex $e = e_{u,v}$ ($\{u, v\} \notin \mathcal{R}$), orient:
     - $\overrightarrow{s_w^x e}$ and $\overrightarrow{e p_w^x}$ for every $w \in R_0$;
     - $\overrightarrow{s_u^{x-1} e}$, $\overrightarrow{e p_u^{x-1}}$, $\overrightarrow{s_v^{x-1} e}$, and $\overrightarrow{e p_v^{x-1}}$.

     We verify $\operatorname{dist}(\overrightarrow{G_H}, a, b) \le 2x = k$ for every ordered pair $(a, b)$ of distinct vertices not in $\mathcal{R}$ (with $u, v \in R_0$ possibly equal, and writing $E$ for the set of all shortcut vertices; by property **(P)**, every root $u$ has a partner $w_u \in R_0 \setminus \{u\}$ with $e_{u, w_u} \in E$, so in particular $E \ne \emptyset$):
     - **$u \to v$ ($u \ne v$, $\{u, v\} \notin \mathcal{R}$):** $u \to s_u^1 \to \dots \to s_u^{x-1} \to e_{u,v} \to p_v^{x-1} \to \dots \to p_v^1 \to v$, length $(x - 1) + 1 + 1 + (x - 1) = 2x = k$.
     - **$u \to b$ ($b \in G_v$):** $u \to s_u^1 \to \dots \to s_u^{x-1} \to e_{u, w_u} \to p_v^x \leadsto b$, length $(x - 1) + 1 + 1 + (x - 1) = 2x = k$ (using the bound $\operatorname{dist}(p_v^x, b) \le x - 1$).
     - **$a \to v$ ($a \in G_u$):**
       - if $a \in \{s_u^i, p_u^i\}$ with $i \le x - 1$: $a \leadsto s_u^x \to e_{v, w_v} \to p_v^{x-1} \to \dots \to p_v^1 \to v$, length $(x - i) + 1 + 1 + (x - 1) \le 2x = k$.
       - if $a \in \{s_u^x, p_u^x\}$: $a \leadsto s_u^x \to e_{v, w_v} \to p_v^{x-1} \to \dots \to p_v^1 \to v$, length $\le 1 + 1 + 1 + (x - 1) = x + 2 \le 2x = k$ (as $x \ge 2$).
     - **$a \to b$ ($a \in G_u, b \in G_v$):** pick any $e \in E$.
       - if $a \in \{s_u^i, p_u^i\}$ with $i \le x - 1$: $a \leadsto s_u^x \to e \to p_v^x \leadsto b$, length $\le (x - 1) + 2 + (x - 1) = 2x = k$.
       - if $a \in \{s_u^x, p_u^x\}$: $a \leadsto s_u^x \to e \to p_v^x \leadsto b$, length $\le 1 + 2 + (x - 1) = x + 2 \le 2x = k$.
     - **$e \to v$ and $e \to b$ ($e \in E, b \in G_v$):** $e \to p_v^x \to \dots \to p_v^1 \to v$ has length $x + 1 \le 2x = k$, and $e \to p_v^x \leadsto b$ has length $\le 1 + (x - 1) = x < k$.
     - **$u \to e$ and $a \to e$ ($e \in E, a \in G_u$):** $u \to s_u^1 \to \dots \to s_u^x \to e$ has length $x + 1 \le 2x = k$, and $a \leadsto s_u^x \to e$ has length $\le (x - 1) + 1 = x < k$.
     - **$e_1 \to e_2$ ($e_1, e_2 \in E$):** pick any $w \in R_0$; $e_1 \to p_w^x \to s_w^x \to e_2$ has length $3 < 4 \le k$.

   - **Case 2: $k = 2x + 1$ odd with $k \ge 5$ ($x \ge 2$).** Orient:
     - $\overrightarrow{z_2 z}$;
     - for every $w \in R_0$: $\overrightarrow{s_w^x z}$, $\overrightarrow{z p_w^x}$, $\overrightarrow{p_w^x z_2}$, $\overrightarrow{z_2 s_w^x}$;
     - for every non-representative pair $\{u, v\}$ ($u \ne v$): $\overrightarrow{s_u^x p_v^x}$ and $\overrightarrow{s_v^x p_u^x}$.

     Verify $\operatorname{dist}(\overrightarrow{G_H}, a, b) \le 2x + 1 = k$ for all distinct $(a, b)$ not in $\mathcal{R}$:
     - **$u \to v$ ($u \ne v$, $\{u, v\} \notin \mathcal{R}$):** $u \to s_u^1 \to \dots \to s_u^x \to p_v^x \to \dots \to p_v^1 \to v$, length $x + 1 + x = 2x + 1 = k$.
     - **$u \to b$ ($b \in G_v$):** $u \to s_u^1 \to \dots \to s_u^x \to z \to p_v^x \leadsto b$, length $\le x + 2 + (x - 1) = 2x + 1 = k$.
     - **$a \to v$ ($a \in G_u$):**
       - if $a$ is at level $i \le x - 1$: $a \leadsto s_u^x \to z \to p_v^x \to \dots \to p_v^1 \to v$, length $\le (x - 1) + 2 + x = 2x + 1 = k$.
       - if $a = s_u^x$: $s_u^x \to z \to p_v^x \to \dots \to p_v^1 \to v$, length $2 + x \le 2x + 1 = k$.
       - if $a = p_u^x$: $p_u^x \to z_2 \to z \to p_v^x \to \dots \to p_v^1 \to v$, length $3 + x \le 2x + 1 = k$ (since $x \ge 2$).
     - **$a \to b$ ($a \in G_u, b \in G_v$):**
       - if $a$ is at level $i \le x - 1$ or $a = s_u^x$: $a \leadsto s_u^x \to z \to p_v^x \leadsto b$, length $\le (x - 1) + 2 + (x - 1) = 2x < k$.
       - if $a = p_u^x$: $p_u^x \to z_2 \to z \to p_v^x \leadsto b$, length $\le 3 + (x - 1) = x + 2 \le 2x + 1 = k$.
     - **Pairs involving $z, z_2$** (using any $w \in R_0$ where needed, and $x \ge 2$):
       - $z_2 \to z$ (len $1$); $z \to p_w^x \to z_2$ (len $2$);
       - $u \to s_u^1 \to \dots \to s_u^x \to z$ (len $x + 1 < k$); $z \to p_u^x \to \dots \to p_u^1 \to u$ (len $x + 1 < k$);
       - $u \to s_u^1 \to \dots \to s_u^x \to z \to p_u^x \to z_2$ (len $x + 3 \le 2x + 1 = k$, since $x \ge 2$); $z_2 \to z \to p_u^x \to \dots \to p_u^1 \to u$ (len $x + 2 \le 2x + 1 = k$);
       - $a \to z$ ($a \in G_u$): $\le \max(x, 2) < k$ (for $p_u^x$: $p_u^x \to z_2 \to z$, len $2$); $z \to b$ ($b \in G_v$): $\le 1 + (x - 1) = x < k$;
       - $a \to z_2$ ($a \in G_u$): $a \leadsto z \to p_u^x \to z_2$, length $\le x + 2 \le 2x + 1 = k$ (for $p_u^x$: len $1$); $z_2 \to b$ ($b \in G_v$): $z_2 \to z \to p_v^x \leadsto b$, length $\le 2 + (x - 1) = x + 1 < k$.

   - **Case 3: $k = 3$ ($x = 1$).** Start with the Case 2 orientation on $z, z_2$, all $s_w^1, p_w^1$, and all non-representative edges $s_u^1 p_v^1, s_v^1 p_u^1$. Orient the added hub vertices ($K = 2t + 1$, $t \ge 2$) as follows:
     - For every $h \in \{0, \dots, K - 1\}$: $\overrightarrow{z_h^s z}$, $\overrightarrow{z z_h^p}$, $\overrightarrow{z_h^p z_2}$, and $\overrightarrow{z_2 z_h^s}$.
     - On $Z^s$ and on $Z^p$: orient each clique as the regular cyclic tournament $T_K$, where $\overrightarrow{z_h^s z_{h'}^s}$ and $\overrightarrow{z_h^p z_{h'}^p}$ whenever $(h' - h) \bmod K \in \{1, \dots, t\}$.
     - For every $w \in R_0$ and $h \in \{0, \dots, K - 1\}$:
       - if $h \in A(w)$, orient $\overrightarrow{s_w^1 z_h^s}$ and $\overrightarrow{z_h^p p_w^1}$;
       - if $h \notin A(w)$, orient $\overrightarrow{z_h^s s_w^1}$ and $\overrightarrow{p_w^1 z_h^p}$.

     **Two tiny facts about $T_K$ ($K = 2t + 1, t \ge 2$):**
     - *(F1) $\operatorname{diam}(T_K) = 2$:* every vertex has in-degree $t$ and out-degree $t$. If $h' \to h$ is an arc, the $t$ out-neighbors of $h$ and the $t$ in-neighbors of $h'$ lie in the remaining $K - 2 = 2t - 1$ vertices; since $t + t = 2t > 2t - 1$, there exists $h''$ with $h \to h'' \to h'$.
     - *(F2) Code coverage:* for any $w \in R_0$ and any $h \notin A(w)$, the $t$ in-neighbors of $h$ in $T_K$ and the $t + 1$ elements of $A(w)$ both lie in $\{0, \dots, K - 1\} \setminus \{h\}$ (size $2t$); since $t + (t + 1) = 2t + 1 > 2t$, there exists $h' \in A(w)$ with $h' \to h$. Symmetrically, there exists $h'' \in A(w)$ with $h \to h''$.
     - *(F3) Distinct codes:* for any distinct $u, v \in R_0$, since $A(u)$ and $A(v)$ are distinct $(t + 1)$-element subsets, there exist $h_1 \in A(u) \setminus A(v)$ and $h_2 \in A(v) \setminus A(u)$.

     Verify $\operatorname{dist}(\overrightarrow{G_H}, a, b) \le 3$ for all distinct $(a, b)$ not in $\mathcal{R}$ (with $u, v \in R_0$, $h, h' \in \{0, \dots, K - 1\}$, and $w_u \in R_0 \setminus \{u\}$ denoting a non-representative partner of $u$ from property **(P)**):
     - **$u \to v$ ($u \ne v$, $\{u, v\} \notin \mathcal{R}$):** $u \to s_u^1 \to p_v^1 \to v$ (len $3$).
     - **$u \to s_v^1$:** for $u = v$, len $1$; for $u \ne v$, pick $h_1 \in A(u) \setminus A(v)$ by (F3): $u \to s_u^1 \to z_{h_1}^s \to s_v^1$ (len $3$).
     - **$u \to p_v^1$:** $u \to s_u^1 \to z \to p_v^1$ (len $3$).
     - **$s_u^1 \to v$:** $s_u^1 \to z \to p_v^1 \to v$ (len $3$).
     - **$p_u^1 \to v$:** for $u = v$, len $1$; for $u \ne v$, pick $h_2 \in A(v) \setminus A(u)$ by (F3): $p_u^1 \to z_{h_2}^p \to p_v^1 \to v$ (len $3$).
     - **$s_u^1 \to s_v^1$ ($u \ne v$):** $s_u^1 \to z_{h_1}^s \to s_v^1$ (len $2$, by (F3)).
     - **$p_u^1 \to p_v^1$ ($u \ne v$):** $p_u^1 \to z_{h_2}^p \to p_v^1$ (len $2$, by (F3)).
     - **$s_u^1 \to p_v^1$:** $s_u^1 \to z \to p_v^1$ (len $2$).
     - **$p_u^1 \to s_v^1$:** $p_u^1 \to z_2 \to s_v^1$ (len $2$).
     - **Between $R_0 \cup \bigcup G_w$ and $\{z, z_2\}$:**
       - $u \to s_u^1 \to z$ (len $2$); $u \to s_u^1 \to p_{w_u}^1 \to z_2$ (len $3$);
       - $z \to p_u^1 \to u$ (len $2$); $z_2 \to z \to p_u^1 \to u$ (len $3$);
       - $s_u^1 \to z$ (len $1$); $p_u^1 \to z_2 \to z$ (len $2$); $z \to p_u^1$ (len $1$); $z \to p_u^1 \to s_u^1$ (len $2$);
       - $s_u^1 \to p_{w_u}^1 \to z_2$ (len $2$); $p_u^1 \to z_2$ (len $1$); $z_2 \to s_u^1$ (len $1$); $z_2 \to z \to p_u^1$ (len $2$).
     - **Between $R_0 \cup \bigcup G_w$ and $Z^s \cup Z^p$:**
       - $u \to z_h^s$: if $h \in A(u)$, $u \to s_u^1 \to z_h^s$ (len $2$); if $h \notin A(u)$, by (F2) pick $h' \in A(u)$ with $h' \to h$: $u \to s_u^1 \to z_{h'}^s \to z_h^s$ (len $3$). This also gives $\operatorname{dist}(s_u^1, z_h^s) \le 2$.
       - $z_h^p \to u$: if $h \in A(u)$, $z_h^p \to p_u^1 \to u$ (len $2$); if $h \notin A(u)$, by (F2) pick $h'' \in A(u)$ with $h \to h''$: $z_h^p \to z_{h''}^p \to p_u^1 \to u$ (len $3$). This also gives $\operatorname{dist}(z_h^p, p_u^1) \le 2$.
       - $u \to s_u^1 \to z \to z_h^p$ (len $3$; also $\operatorname{dist}(s_u^1, z_h^p) \le 2$).
       - $z_h^s \to z \to p_u^1 \to u$ (len $3$; also $\operatorname{dist}(z_h^s, p_u^1) \le 2$).
       - $p_u^1 \to z_2 \to z_h^s$ (len $2$); $z_h^p \to z_2 \to s_u^1$ (len $2$).
       - $z_h^s \to s_u^1$: pick any $h^* \notin A(u)$ (exists since $|A(u)| = t + 1 < 2t + 1$); by (F1), $\operatorname{dist}_{T_K}(h, h^*) \le 2$, so $z_h^s \leadsto z_{h^*}^s \to s_u^1$ has length $\le 3$.
       - $p_u^1 \to z_h^p$: pick any $h^* \notin A(u)$; by (F1), $\operatorname{dist}_{T_K}(h^*, h) \le 2$, so $p_u^1 \to z_{h^*}^p \leadsto z_h^p$ has length $\le 3$.
     - **Within $Z^s \cup Z^p \cup \{z, z_2\}$:**
       - $z_2 \to z$ (len $1$); $z \to z_0^p \to z_2$ (len $2$);
       - $z_h^s \to z_{h'}^s$ and $z_h^p \to z_{h'}^p$: length $\le 2$ by (F1);
       - $z_h^s \to z \to z_{h'}^p$ (len $2$); $z_h^p \to z_2 \to z_{h'}^s$ (len $2$);
       - $z_h^s \to z$ (len $1$); $z \to z_0^p \to z_2 \to z_h^s$ (len $3$);
       - $z \to z_h^p$ (len $1$); $z_h^p \to z_2 \to z$ (len $2$);
       - $z_h^s \to z \to z_0^p \to z_2$ (len $3$); $z_2 \to z_h^s$ (len $1$);
       - $z_2 \to z \to z_h^p$ (len $2$); $z_h^p \to z_2$ (len $1$).

In all three cases ($k = 3$, even $k \ge 4$, and odd $k \ge 5$), every ordered pair of distinct vertices of $\overrightarrow{G_H}$ has directed distance at most $k$. Hence $\overrightarrow{G_H}$ is a $k$-strong orientation of $G_H$. $\square$

---

## 7. Conclusion

We have shown that for every fixed integer $k \ge 3$, `k-STRONG ORIENTATION` lies in $\mathsf{NP}$ and $H$ is 2-colorable if and only if $G_H$ admits a $k$-strong orientation, with $G_H$ constructible in polynomial time. In particular, Case 3 proves that **`3-STRONG ORIENTATION` is $\mathsf{NP}$-complete**, completing the full $k \ge 1$ complexity dichotomy alongside $k = 1$ ($\mathsf{P}$), $k = 2$ (Chvátal–Thomassen 1978), and $k \ge 4$ (Fomin–Matamala–Rapaport 2004, uniformly reproved here via Cases 1–2 in Bensmail–Duvignau–Kirgizov's crux framework). $\blacksquare$

---

## Scope and Non-Claims

- **Novel settlement vs. prior art:** The novel open case settled here is **`3-STRONG ORIENTATION` ($k = 3$)** (oriented strong diameter $\le 3$, no symmetric arcs) on general simple undirected graphs, completing the full dichotomy for all fixed integers $k \ge 1$. For every fixed $k \ge 4$, $\mathsf{NP}$-completeness (even on chordal graphs) is prior art due to Fomin, Matamala, and Rapaport (*J. Graph Theory* **45**(4):255–269, 2004, `doi:10.1002/jgt.10160`); Cases 1–2 ($k \ge 4$) are included as a self-contained uniform companion reproof directly confirming Bensmail–Duvignau–Kirgizov's Section 3 (p. 40) crux-modification scheme. (We also note that Chvátal–Thomassen 1978 proved only $k = 2$, and `arXiv:2402.06259v2` misattributed $d \ge 4$ to Chvátal–Thomassen while confirming $d = 3$ remained open.)
- It does not settle hardness for restricted graph classes (planar, chordal, split, bipartite, bounded-degree, bounded-treewidth), nor the case where $k$ is part of the input, nor fine-grained/$\mathsf{ETH}$ bounds, nor extremal oriented-diameter bounds $f(d)$.
- Note that "`k-strong`" here refers strictly to strong diameter $\le k$, distinct from $k$-vertex-connected orientations (Durand de Gevigney, 2020).
- All finite numerical/combinatorial checks in [verify.py](verify.py) are exact pure-integer checks (zero floats; `divmod` used instead of `/` and `//`, explicitly disclosed in [verify.py](verify.py)).
