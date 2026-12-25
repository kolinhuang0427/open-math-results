# Affirmative Resolution: An $\mathbf{NP}$-Complete Monotone Graph Property $P$ with $\mathrm{MAX}(P)$ $\mathbf{NP}$-Complete

**Target:** Nesrine Abbas, Joseph Culberson, and Lorna Stewart, *"Recognizing Maximal Unfrozen Graphs with respect to Independent Sets is CO-NP-complete"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**), Vol. **7**, 2005, pp. 141–154 (`doi:10.46298/dmtcs.345`), Section 5, p. 151:

> *"We ask, is there an NP-complete property $P$ such that $\mathrm{MAX}(P)$ is NP-complete?"*

---

## 1. Definitions and Construction

Following Section 1 (p. 141) and Section 2 (p. 143) of Abbas–Culberson–Stewart (2005), let $\Omega$ be the set of all finite simple undirected graphs $G = (V, E)$ (without loops or multiple edges). A subset $P \subseteq \Omega$ closed under graph isomorphism is a *graph property*; $P$ is *non-trivial* if $P \neq \emptyset$ and $P \neq \Omega$; $P$ is *monotone* (with respect to edge deletion) if whenever $G \subseteq G'$ are two graphs on the same vertex set and $G' \in P$, then $G \in P$. For a non-trivial monotone property $P$,
$$\mathrm{MAX}(P) := \{G \in P : \forall e \in E_G^c,\; G + e \notin P\},$$
where $E_G^c$ is the set of all non-edges of $G$ (pairs $\{u, v\} \subseteq V_G$ with $u \neq v$ and $\{u, v\} \notin E_G$).

Define
$$P_0 := \bigl\{G = (V, E) \in \Omega : G \text{ is } 3\text{-colorable and } |E| \le 2|V|\bigr\}.$$

Here a graph $G = (V, E)$ is *$3$-colorable* if there exists a map $c : V \to \{1, 2, 3\}$ such that $c(u) \neq c(v)$ for every $\{u, v\} \in E$.

---

## 2. Main Theorem

**Theorem 1.** *$P_0$ is a non-trivial, isomorphism-closed, monotone graph property (with respect to edge deletion) such that both $P_0$ and $\mathrm{MAX}(P_0)$ are $\mathbf{NP}$-complete.*

We break the proof into three elementary lemmas.

### Lemma 1 (Basic properties of $P_0$)
$P_0$ is isomorphism-closed, non-trivial, and monotone with respect to edge deletion.

*Proof.*
- **Isomorphism-closed:** Both $3$-colorability and the counts $|V|, |E|$ are isomorphism invariants.
- **Non-trivial:** The single-vertex edgeless graph $K_1$ has $|V| = 1, |E| = 0 \le 2$ and is $3$-colorable, so $K_1 \in P_0$. The complete graph $K_5$ is not $3$-colorable (any map $V(K_5) \to \{1, 2, 3\}$ collides on some pair of vertices by pigeonhole), so $K_5 \notin P_0$.
- **Monotone (edge deletion):** Let $G \subseteq G'$ be simple graphs on the same vertex set $V$ with $G' \in P_0$. Then any proper $3$-coloring of $G'$ is also a proper $3$-coloring of $G$ (every edge of $G$ is an edge of $G'$), and $|E(G)| \le |E(G')| \le 2|V|$. Thus $G \in P_0$. $\square$

### Lemma 2 (Exact characterization of edge-maximal $3$-colorable graphs)
A simple graph $G = (V, E)$ on $n = |V|$ vertices is *edge-maximal $3$-colorable* (i.e., $G$ is $3$-colorable, and $G + e$ is not $3$-colorable for every $e \in E_G^c$) if and only if:
- for $n \le 2$: $G \cong K_n$;
- for $n \ge 3$: $G$ is a complete $3$-partite graph $K_{r, s, t}$ for some integers $r, s, t \ge 1$ with $r + s + t = n$.

Equivalently, for every $n \ge 0$, $G$ is edge-maximal $3$-colorable if and only if the complement graph $\overline{G}$ is a disjoint union of exactly $\min(n, 3)$ cliques. In particular, edge-maximal $3$-colorability is decidable deterministically in $O(n^2)$ time.

*Proof.*
- **Case $n \le 2$:** Every simple graph on $n \le 2$ vertices is $3$-colorable, and $K_n$ is the unique graph with $E_G^c = \emptyset$ (any missing edge can be added while remaining $3$-colorable). Clearly $\overline{K_n}$ consists of $n = \min(n, 3)$ isolated vertices (each a clique of size $1$), and any graph on $n \le 2$ vertices with a non-edge has $\overline{G}$ connected ($1$ component, so at $n = 2$ it has $1 \neq 2$ components).
- **Case $n \ge 3$:**
  - *($\Leftarrow$)* Suppose $G \cong K_{r, s, t}$ with vertex partition $V = V_1 \sqcup V_2 \sqcup V_3$ where $|V_1| = r \ge 1$, $|V_2| = s \ge 1$, $|V_3| = t \ge 1$, and $E(G) = \{\{u, v\} : u, v \text{ lie in distinct parts}\}$. Then coloring every vertex of $V_i$ with color $i$ shows $G$ is $3$-colorable. For any non-edge $e = \{u, v\} \in E_G^c$, the vertices $u$ and $v$ must belong to the same part $V_i$. Because the other two parts $V_j, V_k$ ($j, k$ distinct from $i$ and each other) are nonempty, pick $x \in V_j$ and $y \in V_k$. Then $\{u, v, x, y\}$ induces a $K_4$ in $G + e$, so $G + e$ is not $3$-colorable. Thus $G$ is edge-maximal $3$-colorable.
  - *($\Rightarrow$)* Suppose $G$ is edge-maximal $3$-colorable, and fix a proper $3$-coloring $c : V \to \{1, 2, 3\}$ with color classes $V_i := c^{-1}(i)$ ($i = 1, 2, 3$). For any two vertices $u \in V_i$ and $v \in V_j$ with $i \neq j$, if $\{u, v\} \notin E(G)$, then $c$ remains a proper $3$-coloring of $G + \{u, v\}$, contradicting edge-maximality. Thus every pair in distinct color classes is adjacent in $G$. Finally, suppose for contradiction that some color class $V_k$ is empty. Since $n = |V_1| + |V_2| + |V_3| \ge 3$ and at most two color classes are nonempty, by pigeonhole some class $V_i$ has $|V_i| \ge 2$. Pick distinct $u, v \in V_i$; since $V_i$ is an independent set, $e := \{u, v\} \in E_G^c$. Recoloring $v$ from $i$ to $k$ (keeping all other vertices unchanged) yields a proper $3$-coloring of $G + e$, because $V_k$ was empty (so $v$ shares color $k$ with no neighbor) and $u, v$ now have distinct colors $i \neq k$, contradicting edge-maximality. Hence $|V_1|, |V_2|, |V_3| \ge 1$, so $G \cong K_{|V_1|, |V_2|, |V_3|}$.
- **Complement characterization & polynomial-time test:** For $n \ge 3$, $G$ is a complete $3$-partite graph with three nonempty parts iff $E(\overline{G})$ partitions $V$ into exactly $3$ nonempty cliques with no edges between distinct cliques, i.e., iff every connected component of $\overline{G}$ is a clique and $\overline{G}$ has exactly $3$ connected components. (For $n \le 2$, $G \cong K_n$ iff $\overline{G}$ has exactly $n = \min(n, 3)$ connected components, each necessarily a $K_1$ clique.) Checking all connected components of $\overline{G}$ and verifying that every pair of vertices in the same component is adjacent in $\overline{G}$ takes $O(n^2)$ time. $\square$

### Lemma 3 (Self-contained padding reduction from `3-COLORABILITY`)
There is a polynomial-time computable function $f : \Omega \to \Omega$ such that for every finite simple graph $G = (V, E)$:
1. $|E(f(G))| = 2|V(f(G))|$, and
2. $f(G)$ is $3$-colorable if and only if $G$ is $3$-colorable.

*Proof.* Let $n := |V(G)|$, $m := |E(G)|$, and $\Delta := 2n - m \in \mathbb{Z}$. Let $K_{3,3,3}$ denote the complete $3$-partite graph with three parts of size $3$ (so $|V(K_{3,3,3})| = 9$, $|E(K_{3,3,3})| = 27$, and $|E(K_{3,3,3})| - 2|V(K_{3,3,3})| = +9$), and let $K_1$ denote a single isolated vertex ($|V(K_1)| = 1$, $|E(K_1)| = 0$, and $|E(K_1)| - 2|V(K_1)| = -2$). Choose non-negative integers $a, b \ge 0$ as follows:
- If $\Delta > 0$: set $a := \Delta$ and $b := 4\Delta$.
- If $\Delta \le 0$ and $\Delta$ is even: set $a := 0$ and $b := -\Delta / 2$.
- If $\Delta \le 0$ and $\Delta$ is odd: set $a := 1$ and $b := (9 - \Delta) / 2$ (a positive integer since $\Delta \le -1$ is odd).

Define $f(G)$ to be the vertex-disjoint union
$$f(G) := G \sqcup a K_{3,3,3} \sqcup b K_1.$$
Clearly $f(G)$ is a finite simple graph. In every case, $9a - 2b = \Delta$:
- $\Delta > 0$: $9\Delta - 2(4\Delta) = \Delta$;
- $\Delta \le 0$ even: $0 - 2(-\Delta/2) = \Delta$;
- $\Delta \le 0$ odd: $9 - (9 - \Delta) = \Delta$.

Hence
$$|E(f(G))| - 2|V(f(G))| = (m - 2n) + a(27 - 18) + b(0 - 2) = -\Delta + 9a - 2b = 0,$$
so $|E(f(G))| = 2|V(f(G))|$. Since $K_{3,3,3}$ and $K_1$ are both $3$-colorable and a disjoint union is $3$-colorable iff each component is $3$-colorable, $f(G)$ is $3$-colorable iff $G$ is $3$-colorable. Finally, since $m \le n(n - 1)/2$, we have $|\Delta| \le n^2 + 2n$, so $a, b = O(n^2)$ and $|V(f(G))| = n + 9a + b = O(n^2)$; thus $f$ is computable in polynomial time. $\square$

*(Remark: one may alternatively reduce from `3-COLORABILITY` of $4$-regular graphs via the identity map, since every $4$-regular graph satisfies $|E| = 2|V|$; Lemma 3 keeps the proof completely self-contained from standard `3-COLORABILITY`.)*

---

### Proof of Theorem 1

By Lemma 1, $P_0$ is a non-trivial, isomorphism-closed, edge-deletion-monotone graph property.

1. **$P_0$ is $\mathbf{NP}$-complete:**
   - *Membership in $\mathbf{NP}$:* Given $G = (V, E)$, verify $|E| \le 2|V|$ in polynomial time, nondeterministically guess a coloring $c : V \to \{1, 2, 3\}$, and verify $c(u) \neq c(v)$ for every $\{u, v\} \in E$.
   - *$\mathbf{NP}$-hardness:* By Lemma 3, for every simple graph $G$, $|E(f(G))| = 2|V(f(G))| \le 2|V(f(G))|$, so $f(G) \in P_0 \iff f(G)$ is $3$-colorable $\iff G$ is $3$-colorable. Since `3-COLORABILITY` is $\mathbf{NP}$-complete, $P_0$ is $\mathbf{NP}$-complete.

2. **$\mathrm{MAX}(P_0)$ is $\mathbf{NP}$-complete:**
   - *Membership in $\mathbf{NP}$:* Given a simple graph $G = (V, E)$ with $n = |V|$ and $m = |E|$:
     - If $m > 2n$: **reject** (since $G \notin P_0$, hence $G \notin \mathrm{MAX}(P_0)$).
     - If $m = 2n$: nondeterministically guess $c : V \to \{1, 2, 3\}$ and **accept iff** $c$ is a proper $3$-coloring of $G$. This is exact: if $G$ is not $3$-colorable then $G \notin P_0$; if $G$ is $3$-colorable then $G \in P_0$, and for every non-edge $e \in E_G^c$ we have $|E(G + e)| = 2n + 1 > 2n$, so $G + e \notin P_0$ (and if $E_G^c = \emptyset$, maximality holds vacuously; in fact this occurs only for $n = 0$, since $n(n-1)/2 = 2n$ gives $n \in \{0, 5\}$ and $K_5$ is not $3$-colorable).
     - If $m < 2n$: run the $O(n^2)$ deterministic test of Lemma 2 and **accept iff** $\overline{G}$ is a disjoint union of exactly $\min(n, 3)$ cliques. This is exact: because $m + 1 \le 2n$, every non-edge $e \in E_G^c$ satisfies $|E(G + e)| = m + 1 \le 2n$, so $G + e \notin P_0 \iff G + e$ is not $3$-colorable. Thus $G \in \mathrm{MAX}(P_0)$ iff $G$ is edge-maximal $3$-colorable, which by Lemma 2 holds iff $\overline{G}$ is a disjoint union of $\min(n, 3)$ cliques.
     Clearly this nondeterministic algorithm runs in polynomial time.
   - *$\mathbf{NP}$-hardness:* Using the exact same polynomial-time reduction $f$ from Lemma 3, every graph $f(G)$ satisfies $|E(f(G))| = 2|V(f(G))|$, so by the Case $m = 2n$ equivalence above,
     $$f(G) \in \mathrm{MAX}(P_0) \iff f(G) \text{ is } 3\text{-colorable} \iff G \text{ is } 3\text{-colorable}.$$
     Since `3-COLORABILITY` is $\mathbf{NP}$-complete, $\mathrm{MAX}(P_0)$ is $\mathbf{NP}$-complete. $\square$

---

## 3. Scope and Non-Claims

- **Settled:** Gives an exact affirmative answer to Section 5, p. 151 of Abbas, Culberson, and Stewart (*DMTCS* **7**, 2005): $P_0$ is a non-trivial, isomorphism-closed, edge-deletion-monotone graph property with both $P_0$ and $\mathrm{MAX}(P_0)$ $\mathbf{NP}$-complete.
- **Not claimed:** $P_0$ is **not** vertex-hereditary (induced-subgraph-closed) and is **not** of the unfrozen form $U(Q)$; the existence of a vertex-hereditary or unfrozen $\mathbf{NP}$-complete property $P$ with $\mathrm{MAX}(P)$ $\mathbf{NP}$-complete is not claimed. Nor do we address the separate $\mathbf{DP}$-completeness question (p. 142, studied by Cao, Culberson, and Stewart, *MFCS 2009*, `doi:10.1007/978-3-642-03816-7_18`) or the general classification question at the end of Section 5 (p. 151). Finite exact checks are performed by [verify.py](verify.py); this is an internally audited written proof, not external peer review and not formalized in Lean 4.
