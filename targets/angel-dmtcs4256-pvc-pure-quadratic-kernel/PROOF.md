# Proof: A Pure Quadratic Kernel for Power Vertex Cover (PVC)

## Problem Statement and Main Results

Let an instance of **Power Vertex Cover (PVC)** parameterized by the active-vertex budget $k$ be given as $(G, w, P, k)$, where:
- $G = (V, E)$ is a finite simple undirected graph on $n = |V|$ vertices and $m = |E|$ edges,
- $w : E \to \mathbb{Z}_{>0}$ assigns a symmetric strictly positive integer demand $w(u, v) = w(v, u) \ge 1$ to every edge $(u, v) \in E$,
- $P \in \mathbb{Z}$ is the total power budget, and $k \in \mathbb{Z}_{\ge 0}$ is the cardinality parameter (maximum number of vertices receiving strictly positive power).

A **feasible power assignment** for $(G, w)$ is a function $p : V \to \mathbb{Z}_{\ge 0}$ such that $\max(p(u), p(v)) \ge w(u, v)$ for every edge $(u, v) \in E$. Its **total power** is $\omega(p) := \sum_{v \in V} p(v)$ and its **support** is $\mathrm{supp}(p) := \{v \in V : p(v) > 0\}$. The instance $(G, w, P, k)$ is a **YES-instance** iff there exists a feasible power assignment $p$ with $|\mathrm{supp}(p)| \le k$ and $\omega(p) \le P$. Denote by
$$\mathrm{OPT}_{\le k}(G, w) := \min\bigl\{\,\omega(p) : p \text{ feasible for } (G, w),\; |\mathrm{supp}(p)| \le k\,\bigr\} \in \mathbb{Z}_{\ge 0} \cup \{+\infty\}$$
the minimum total power achievable with at most $k$ active vertices, and by $\mathrm{OPT}(G, w) := \mathrm{OPT}_{\le n}(G, w)$ the unconstrained minimum total power.

We resolve affirmatively the open question in Section 6 (p. 16) of Angel, Bampis, Escoffier, and Lampis (*DMTCS* 20:2, 2018, `#10`), which asked whether PVC admits a **pure quadratic kernel** (outputting a symmetric PVC instance itself, rather than a DPVC bi-kernel as in their Theorem 10).

**Theorem 1 (Pure $O(k^2)$-Vertex, $O(k^2)$-Edge Cost-Preserving Kernel for PVC).**
There is a polynomial-time algorithm (running in $O(\min(k, n)(n + m) + m \log n)$ time) that, given any instance $(G, w, P, k)$ of **PVC**, outputs an equivalent instance $(G', w', P', k')$ of **PVC** (a simple undirected graph with symmetric strictly positive integer edge weights) such that:
1. $k' \le k$, $P' \le P$, and every edge weight in $w'$ belongs to the original weight set $w(E)$ (or equals $1$ on the trivial NO-instance);
2. for all $k \ge 1$, $|V(G')| \le k^2 + 3k$ and $|E(G')| \le k^2 + 2k$ (and for $k = 0$, $|V(G')| \le 2$ and $|E(G')| \le 1$);
3. whenever the algorithm does not output a trivial NO-instance (and $E \neq \emptyset$, $k \ge 1$), it outputs $P' = P$, $k' = \min(k, n)$, and satisfies
   $$\mathrm{OPT}_{\le k'}(G', w') = \mathrm{OPT}_{\le k}(G, w),$$
   as well as $\mathrm{OPT}(G, w) \le \mathrm{OPT}(G', w')$, so $\mathrm{OPT}(G', w') = \mathrm{OPT}(G, w)$ whenever $\mathrm{OPT}(G, w) = \mathrm{OPT}_{\le k}(G, w)$ (the promise optimization setting of Sections 5–6).

Moreover, both bounds $|V(G')| \le k^2 + 3k$ and $|E(G')| \le k^2 + 2k$ are tight for every $k \ge 1$, and invoking Theorem 1 with $k := P$ (since every active vertex contributes at least $1$ to total power) yields a pure PVC kernel with at most $P^2 + 3P$ vertices and $P^2 + 2P$ edges parameterized by $P$.

**Theorem 2 (Strict Polynomial-Bit-Size Pure Kernel for PVC).**
Combining Theorem 1 with the Frank–Tardos (1987) simultaneous Diophantine approximation algorithm compresses all edge weights and the budget $P$ in polynomial time into strictly positive integers of bit-length $O(k^6)$, yielding an equivalent pure **PVC** kernel $(G', \bar{w}, \bar{P}, k')$ with at most $k^2 + 3k$ vertices, at most $k^2 + 2k$ edges (for $k \ge 1$), and total encoding size $O(k^8)$ bits.

---

## 1. The Two-Leaf Threshold Reduction and Proof of Theorem 1

Fix the two constant-size trivial pure-PVC instances:
- $\mathcal{I}_{\mathrm{yes}} := (K_1, \emptyset, P' = 0, k' = 0)$ (one isolated vertex, no edges; optimal assignment $p \equiv 0$ has cost $0$ and support size $0$).
- $\mathcal{I}_{\mathrm{no}} := (K_2, w(e) = 1, P' = 0, k' = 0)$ (one edge of weight $1$; any feasible assignment has cost $\ge 1 > 0$ and support size $\ge 1 > 0$).

### Algorithm (Pure Quadratic Kernelization for PVC)

Given $(G = (V, E), w, P, k)$:

- **Step 0 (Boundary cases & parameter clamping):**
  - If $P < 0$, return $\mathcal{I}_{\mathrm{no}}$.
  - If $E = \emptyset$, return $\mathcal{I}_{\mathrm{yes}}$.
  - If $k = 0$ (and $E \neq \emptyset$), return $\mathcal{I}_{\mathrm{no}}$.
  - Otherwise ($P \ge 0$, $E \neq \emptyset$, $k \ge 1$), replace $k$ by $k_0 := \min(k, |V|)$. Initialize the working graph $(G_{\mathrm{cur}}, w_{\mathrm{cur}}) := (G, w)$, the set of **marked** vertices $F := \emptyset$, and the set of **auxiliary leaf vertices** $Z := \emptyset$.

- **Rule A (Two-Leaf Threshold Gadget — repeat while applicable):**
  While there exists an **unmarked non-leaf vertex** $u \in V(G_{\mathrm{cur}}) \setminus (F \cup Z)$ whose current degree satisfies $d_{G_{\mathrm{cur}}}(u) \ge k_0 + 1$:
  1. If $|F| = k_0$, return $\mathcal{I}_{\mathrm{no}}$.
  2. List the weights of all edges currently incident to $u$ in non-increasing order:
     $$w_1 \ge w_2 \ge \dots \ge w_{k_0 + 1} \ge \dots \ge w_{d(u)} \ge 1,$$
     and set the threshold $\tau_u := w_{k_0 + 1} \ge 1$.
  3. Delete from $G_{\mathrm{cur}}$ every edge $(u, v)$ currently incident to $u$ with $w_{\mathrm{cur}}(u, v) \le \tau_u$. *(Since at most $k_0$ incident edges have weight strictly greater than $\tau_u$, at most $k_0$ edges remain incident to $u$.)*
  4. Introduce **two fresh pendant leaf vertices** $z_{u, 1}, z_{u, 2} \notin V(G_{\mathrm{cur}})$ and add the two symmetric undirected edges $(u, z_{u, 1})$ and $(u, z_{u, 2})$, each of weight $\tau_u$.
  5. Update $Z \leftarrow Z \cup \{z_{u, 1}, z_{u, 2}\}$ and $F \leftarrow F \cup \{u\}$.

- **Rule B (Isolated-vertex cleanup):**
  Delete every isolated vertex (degree $0$) from $G_{\mathrm{cur}}$. (Note that no vertex in $F \cup Z$ is isolated, since every $u \in F$ is adjacent to $z_{u, 1}, z_{u, 2}$.) Let $G'$ be the resulting graph with symmetric weight function $w'$, and let $R := V(G') \setminus (F \cup Z)$ be the remaining unmarked vertices. If $V(G') = \emptyset$, return $\mathcal{I}_{\mathrm{yes}}$.

- **Rule C (Quadratic size check):**
  Let $H := G' - Z$ be the subgraph induced on $F \cup R$. If $|V(G')| > k_0^2 + 3k_0$ or $|E(H)| > k_0^2$, return $\mathcal{I}_{\mathrm{no}}$. Otherwise, return $(G', w', P, k_0)$.

---

### Proof of Correctness

**Step 0 correctness.** Clearly $(G, w, P, k)$ is a NO-instance if $P < 0$ (since every feasible $p$ has $\omega(p) \ge 0$), a YES-instance if $P \ge 0$ and $E = \emptyset$ ($p \equiv 0$ is feasible), and a NO-instance if $k = 0$ and $E \neq \emptyset$ (every edge has weight $\ge 1$, so any feasible solution needs $|\mathrm{supp}(p)| \ge 1$). For any $n$-vertex graph $G$, every assignment satisfies $|\mathrm{supp}(p)| \le n$, so clamping $k$ to $k_0 = \min(k, n)$ preserves the exact set of feasible solutions of support size at most $k$ and satisfies $k_0 \le k$.

**Well-formedness of Rule A.** Since $z_{u,1}, z_{u,2}$ are fresh vertices attached only to $u$, Rule A never creates self-loops or parallel edges, and every added edge has symmetric positive integer weight $\tau_u \in w(E) \subseteq \mathbb{Z}_{>0}$. Furthermore, every leaf $z \in Z$ has degree $1 < k_0 + 1$ (as $k_0 \ge 1$), so leaves never trigger Rule A. Each execution of Rule A adds one vertex of $V$ to $F$ and deletes at least $d(u) - k_0 \ge 1$ edges while leaving at most $k_0$ non-leaf edges incident to $u$. Because Rule A halts as soon as $|F| = k_0$ and another vertex triggers it, Rule A executes at most $k_0 + 1$ times.

**Lemma 1 (Single-Step Equivalence of Rule A).** Let $(G_1, w_1)$ be a simple undirected symmetric PVC graph, let $k_0 \ge 1$, and let $u \in V(G_1)$ have $d_{G_1}(u) \ge k_0 + 1$ with $(k_0 + 1)$-th largest incident edge weight $\tau_u \ge 1$. Let $(G_2, w_2)$ be obtained from $(G_1, w_1)$ by deleting all edges incident to $u$ of weight $\le \tau_u$ and attaching two fresh leaves $z_1, z_2$ to $u$ with symmetric edge weights $w_2(u, z_1) = w_2(u, z_2) = \tau_u$. Then:
1. Every feasible assignment $p_1$ for $(G_1, w_1)$ with $|\mathrm{supp}(p_1)| \le k_0$ satisfies $p_1(u) \ge \tau_u$, and extends (setting $p_2(z_1) = p_2(z_2) = 0$) to a feasible assignment $p_2$ for $(G_2, w_2)$ with $|\mathrm{supp}(p_2)| = |\mathrm{supp}(p_1)|$ and $\omega(p_2) = \omega(p_1)$.
2. Conversely, every feasible assignment $p_2$ for $(G_2, w_2)$ (with **any** support size) transforms into a feasible assignment $p_1$ for $(G_1, w_1)$ with $|\mathrm{supp}(p_1)| \le |\mathrm{supp}(p_2)|$ and $\omega(p_1) \le \omega(p_2)$. Moreover, if $p_2(u) < \tau_u$, the transformation achieves strict improvements $|\mathrm{supp}(p_1)| \le |\mathrm{supp}(p_2)| - 1$ and $\omega(p_1) \le \omega(p_2) - \tau_u$.
3. Consequently, $\mathrm{OPT}_{\le k_0}(G_2, w_2) = \mathrm{OPT}_{\le k_0}(G_1, w_1)$ and $\mathrm{OPT}(G_1, w_1) \le \mathrm{OPT}(G_2, w_2)$.

*Proof.*
1. Let $p_1$ be feasible for $(G_1, w_1)$ with $|\mathrm{supp}(p_1)| \le k_0$. Suppose for contradiction that $p_1(u) < \tau_u$. By definition of $\tau_u = w_{k_0 + 1}$, there exist $k_0 + 1$ distinct edges $(u, v_1), \dots, (u, v_{k_0 + 1})$ incident to $u$ in the simple graph $G_1$ each having weight $\ge \tau_u$. Since $p_1(u) < \tau_u$, none of these $k_0 + 1$ edges is covered by $u$, so we must have $p_1(v_j) \ge \tau_u \ge 1$ for all $j \in \{1, \dots, k_0 + 1\}$. Thus $\{v_1, \dots, v_{k_0 + 1}\} \subseteq \mathrm{supp}(p_1)$, contradicting $|\mathrm{supp}(p_1)| \le k_0$. Hence $p_1(u) \ge \tau_u$. Defining $p_2(v) := p_1(v)$ for $v \in V(G_1)$ and $p_2(z_1) = p_2(z_2) := 0$ covers every edge of $G_2$ (including $(u, z_1)$ and $(u, z_2)$ via $p_2(u) \ge \tau_u$), with unchanged support size and total power.

2. Let $p_2$ be any feasible assignment for $(G_2, w_2)$. We consider two cases:
   - **Case A ($p_2(u) \ge \tau_u$):** Define $p_1 := p_2|_{V(G_1)}$ (dropping $z_1, z_2$). Every edge of $G_1$ remaining in $G_2$ is covered by $p_1$, and every deleted edge $(u, v)$ has $w_1(u, v) \le \tau_u \le p_1(u)$, so it is covered by $u$. Clearly $|\mathrm{supp}(p_1)| \le |\mathrm{supp}(p_2)|$ and $\omega(p_1) \le \omega(p_2)$.
   - **Case B ($p_2(u) < \tau_u$):** Because $(u, z_1)$ and $(u, z_2)$ are covered in $G_2$ and $p_2(u) < \tau_u$, we must have $p_2(z_1) \ge \tau_u \ge 1$ and $p_2(z_2) \ge \tau_u \ge 1$. Define $p_1 : V(G_1) \to \mathbb{Z}_{\ge 0}$ by setting $p_1(u) := \tau_u$ and $p_1(v) := p_2(v)$ for all $v \in V(G_1) \setminus \{u\}$. Since $p_1(v) \ge p_2(v)$ for every $v \in V(G_1)$, every edge of $G_1 \cap G_2$ remains covered; every deleted edge $(u, v)$ has weight $\le \tau_u = p_1(u)$ and is covered by $u$. For the support size, both $z_1, z_2 \in \mathrm{supp}(p_2) \setminus V(G_1)$ are dropped while at most one vertex ($u$) enters the support, so $|\mathrm{supp}(p_1)| \le |\mathrm{supp}(p_2)| - 2 + 1 = |\mathrm{supp}(p_2)| - 1$. For total power,
     $$\omega(p_1) = \omega(p_2) + (\tau_u - p_2(u)) - p_2(z_1) - p_2(z_2) \le \omega(p_2) + \tau_u - 2\tau_u = \omega(p_2) - \tau_u.$$

3. Part 1 gives $\mathrm{OPT}_{\le k_0}(G_2, w_2) \le \mathrm{OPT}_{\le k_0}(G_1, w_1)$, while Part 2 gives both $\mathrm{OPT}_{\le k_0}(G_1, w_1) \le \mathrm{OPT}_{\le k_0}(G_2, w_2)$ and $\mathrm{OPT}(G_1, w_1) \le \mathrm{OPT}(G_2, w_2)$. $\square$

**Lemma 2 (Safety of the $|F| = k_0$ Early Rejection in Rule A).** If Rule A has marked $|F| = k_0$ vertices and another unmarked vertex $u \in V(G_{\mathrm{cur}}) \setminus (F \cup Z)$ still has $d_{G_{\mathrm{cur}}}(u) \ge k_0 + 1$, then $(G, w, P, k)$ is a NO-instance.

*Proof.* Perform one additional (conceptual) application of Rule A to $u$, obtaining an equivalent graph $G^+$ containing $k_0 + 1$ marked vertices $F^+ = F \cup \{u\}$ with pairwise disjoint triples $T_x := \{x, z_{x, 1}, z_{x, 2}\}$ ($x \in F^+$). In any feasible power assignment $p$ for $G^+$, for each $x \in F^+$ the edge $(x, z_{x, 1})$ has weight $\tau_x \ge 1$, so at least one vertex in $\{x, z_{x, 1}\} \subseteq T_x$ belongs to $\mathrm{supp}(p)$. Because the $k_0 + 1$ triples $T_x$ are pairwise disjoint, $|\mathrm{supp}(p)| \ge k_0 + 1 > k_0$. Hence $\mathrm{OPT}_{\le k_0}(G^+, w^+) = +\infty$, and by induction via Lemma 1, $\mathrm{OPT}_{\le k_0}(G, w) = +\infty$. $\square$

**Rule B correctness.** Deleting isolated vertices changes neither feasibility, support size of any optimal solution, nor total power.

**Lemma 3 (Quadratic Size Bound and Safety of Rule C).** Suppose Rule A terminates with $|F| \le k_0$ and Rule B produces $(G', w')$ on $V(G') = F \sqcup Z \sqcup R$ with $H := G' - Z$. If $\mathrm{OPT}_{\le k_0}(G', w') < +\infty$ (in particular, if $(G', w', P, k_0)$ is a YES-instance), then
$$|E(H)| \le k_0^2, \qquad |E(G')| \le k_0^2 + 2k_0, \qquad \text{and} \qquad |V(G')| \le k_0^2 + 3k_0.$$

*Proof.* Let $p'$ be a feasible assignment for $(G', w')$ with $|\mathrm{supp}(p')| \le k_0$. Normalize $p'$ into $p^*$ as follows: for each $u \in F$, if $p'(u) < \tau_u$ set $p^*(u) := \tau_u$ and $p^*(z_{u,1}) = p^*(z_{u,2}) := 0$ (which preserves feasibility and decreases $|\mathrm{supp}|$ by at least $1$, since both $z_{u,1}, z_{u,2} \in \mathrm{supp}(p')$); if $p'(u) \ge \tau_u$ set $p^*(u) := p'(u)$ and $p^*(z_{u,1}) = p^*(z_{u,2}) := 0$; for $v \in R$, set $p^*(v) := p'(v)$. Then $p^*$ is feasible for $(G', w')$ with $|\mathrm{supp}(p^*)| \le k_0$, $F \subseteq \mathrm{supp}(p^*)$, and $p^*(z) = 0$ for all $z \in Z$.

Set $S := \mathrm{supp}(p^*) \subseteq F \cup R$; then $|S| \le k_0$ and $F \subseteq S$, so $|S \cap R| = |S| - |F| \le k_0 - |F|$. Moreover, $S$ is a vertex cover of $H = G' - Z$. Observe the degree of every vertex in $H$:
- Every $u \in F$ had at most $k_0$ edges remaining in $G_{\mathrm{cur}} - Z$ immediately after Step 3 of Rule A, and subsequent Rule A iterations only delete edges from $H$, so $d_H(u) \le k_0$.
- Every $v \in R$ has no incident edges to $Z$ and did not trigger Rule A upon termination, so $d_H(v) = d_{G'}(v) \le k_0$.

Therefore every vertex $x \in S$ satisfies $d_H(x) \le k_0$. Since $S$ is a vertex cover of $H$,
$$|E(H)| \le \sum_{x \in S} d_H(x) \le |S| \cdot k_0 \le k_0^2,$$
and since $E(G') = E(H) \sqcup \{(u, z_{u,1}), (u, z_{u,2}) : u \in F\}$ with $|F| \le k_0$,
$$|E(G')| = |E(H)| + 2|F| \le k_0^2 + 2k_0.$$
For the vertex count, Rule B deleted every isolated vertex of $R$, so every vertex $v \in R \setminus S$ has degree at least $1$ in $H$. Because $S$ is a vertex cover of $H$, every $v \in R \setminus S$ is incident to at least one edge between $S$ and $R \setminus S$ in $H$, whence
$$|R \setminus S| \le |E_H(S, R \setminus S)| \le \sum_{x \in S} d_H(x) \le |S| \cdot k_0 \le k_0^2.$$
Summing the disjoint sets $F$, $Z$ ($|Z| = 2|F|$), $S \cap R$, and $R \setminus S$ yields
$$|V(G')| = |F| + 2|F| + |S \cap R| + |R \setminus S| \le 3|F| + (k_0 - |F|) + k_0^2 = k_0^2 + k_0 + 2|F| \le k_0^2 + 3k_0.$$
Thus returning $\mathcal{I}_{\mathrm{no}}$ whenever $|V(G')| > k_0^2 + 3k_0$ or $|E(H)| > k_0^2$ is sound. $\square$

**Promise-optimization preservation & parameter $P$.** By induction on Lemma 1(3), whenever Rule C outputs $(G', w', P, k_0)$, we have $\mathrm{OPT}_{\le k_0}(G', w') = \mathrm{OPT}_{\le k}(G, w)$ and $\mathrm{OPT}(G, w) \le \mathrm{OPT}(G', w')$. Hence whenever $\mathrm{OPT}(G, w) = \mathrm{OPT}_{\le k}(G, w)$,
$$\mathrm{OPT}(G, w) \le \mathrm{OPT}(G', w') \le \mathrm{OPT}_{\le k_0}(G', w') = \mathrm{OPT}_{\le k}(G, w) = \mathrm{OPT}(G, w),$$
giving $\mathrm{OPT}(G', w') = \mathrm{OPT}(G, w)$. For parameterization by total power $P \ge 0$, every active vertex has integer power $\ge 1$, so $|\mathrm{supp}(p)| \le \omega(p) \le P$; running Theorem 1 with $k := P$ produces a pure PVC kernel with at most $P^2 + 3P$ vertices and $P^2 + 2P$ edges (for $P \ge 1$).

**Running time.** Step 0 takes $O(n + m)$ time. Rule A executes at most $k_0 + 1 = O(\min(k, n))$ iterations; in each iteration, scanning vertex degrees takes $O(n + m)$ time and finding $\tau_u$ takes $O(d(u) \log d(u))$ time (and each vertex $u$ is sorted at most once, contributing $O(m \log n)$ in total). Rules B and C take $O(n + m)$ time. Total time is $O(\min(k, n)(n + m) + m \log n)$, polynomial in the input size.

**Tightness of $k^2 + 3k$ vertices and $k^2 + 2k$ edges.** For any $k \ge 1$, take $k$ disjoint stars centered at $u_1, \dots, u_k$, where each $u_i$ is incident to $k$ edges of weight $2$ and $k + 1$ edges of weight $1$ (to pairwise distinct leaves), with $P = 2k$. Rule A processes each $u_i$ with $\tau_{u_i} = 1$, keeping the $k$ weight-$2$ leaves and replacing the $k + 1$ weight-$1$ leaves by $2$ fresh weight-$1$ leaves. The resulting YES-kernel has $|V(G')| = k + 2k + k^2 = k^2 + 3k$ vertices and $|E(G')| = k^2 + 2k$ edges. This completes the proof of Theorem 1. $\blacksquare$

---

## 2. Weight Compression to Polynomial Bit-Size (Proof of Theorem 2)

To obtain a pure kernel whose total **bit-size** (including numerical edge weights and budget $P$) is bounded by a polynomial in $k$ even when the input carries arbitrarily large binary-encoded weights, we apply the classical simultaneous Diophantine approximation theorem of Frank and Tardos (1987). *(Remark on prior literature: Bentert, van Bevern, Fluschnik, and Nichterlein (2023, §5.4, Lemma 5.13) independently gave a Frank–Tardos weight-compression lemma for PVC, but their Proposition 5.14 invoked Angel et al.'s Theorem 10 as if it were already a pure-PVC vertex kernel rather than an asymmetric DPVC bi-kernel. Combining Theorem 1's pure symmetric $O(k^2)$-vertex/$O(k^2)$-edge reduction with Frank–Tardos compression — verified self-containedly below with tight $\ell_1$-norm bound $N = \max(k_0 + 2, 3)$ — yields a genuine polynomial-bit-size pure kernel for PVC.)*

**Theorem (Frank and Tardos, 1987, *Combinatorica* 7(1), Section 3, p. 51).**
Given a rational vector $y \in \mathbb{Q}^d$ and an integer $N \ge 2$, there is a polynomial-time algorithm that computes an integer vector $\bar{y} \in \mathbb{Z}^d$ such that:
1. $\|\bar{y}\|_\infty \le 2^{4 d^3} N^{d(d+2)}$, and
2. $\mathrm{sign}(b \cdot y) = \mathrm{sign}(b \cdot \bar{y})$ for every integer vector $b \in \mathbb{Z}^d$ with $\|b\|_1 \le N - 1$.

*(Here $\mathrm{sign}(z) \in \{-1, 0, +1\}$, so strict positivity, zero, and strict negativity are all preserved.)*

### Proof of Theorem 2

First execute Theorem 1 on $(G, w, P, k)$. If it returns a trivial instance ($\mathcal{I}_{\mathrm{yes}}$ or $\mathcal{I}_{\mathrm{no}}$), its bit-size is $O(1)$ and we are done. Otherwise, we have a pure PVC instance $(G', w', P, k_0)$ with $1 \le k_0 \le \min(k, n)$, $n' := |V(G')| \le k_0^2 + 3k_0$, $m' := |E(G')| \le k_0^2 + 2k_0$ ($m' \ge 1$), and $P \ge 0$.

Enumerate $E(G') = \{e_1, \dots, e_{m'}\}$, set $d := m' + 1 \le k_0^2 + 2k_0 + 1$, and form the integer vector
$$y := \bigl(w'(e_1), \dots, w'(e_{m'}), P\bigr) \in \mathbb{Z}^d.$$
Set $N := \max(k_0 + 2, 3)$ and apply the Frank–Tardos algorithm to $(y, N)$ to obtain an integer vector $\bar{y} = (\bar{w}(e_1), \dots, \bar{w}(e_{m'}), \bar{P}) \in \mathbb{Z}^d$. Output $(G', \bar{w}, \bar{P}, k_0)$.

1. **Valid pure-PVC instance:** For each $i \in [m']$, the standard basis vector $b = \mathbf{e}_i \in \mathbb{Z}^d$ has $\|b\|_1 = 1 \le N - 1$ and $\mathbf{e}_i \cdot y = w'(e_i) > 0$, so $\bar{w}(e_i) = \mathbf{e}_i \cdot \bar{y} > 0$, i.e., $\bar{w}(e_i) \in \mathbb{Z}_{\ge 1}$. Similarly, $\mathbf{e}_d \cdot y = P \ge 0$ gives $\bar{P} \ge 0$. Thus $(G', \bar{w}, \bar{P}, k_0)$ is a valid symmetric PVC instance.

2. **Exact equivalence:** Define a **combinatorial cover pattern** for $G'$ to be a pair $(\phi, \psi)$ where $\phi : E(G') \to V(G')$ assigns to each edge $e = (u, v)$ one of its endpoints $\phi(e) \in \{u, v\}$, and $\psi : V(G') \to E(G') \cup \{\bot\}$ maps each $v \in V(G')$ to some edge $\psi(v) \in \phi^{-1}(v)$ when $\phi^{-1}(v) \neq \emptyset$, and to $\bot$ when $\phi^{-1}(v) = \emptyset$. Call $(\phi, \psi)$ **valid** for weight vector $(\tilde{w}, \tilde{P})$ iff:
   - (i) $|\{v \in V(G') : \psi(v) \neq \bot\}| \le k_0$;
   - (ii) for every $v \in V(G')$ with $\psi(v) \neq \bot$ and every $e \in \phi^{-1}(v)$, $\tilde{w}(\psi(v)) - \tilde{w}(e) \ge 0$;
   - (iii) $\tilde{P} - \sum_{v \in V(G') : \psi(v) \neq \bot} \tilde{w}(\psi(v)) \ge 0$.

   We claim that for any positive weight vector $(\tilde{w}, \tilde{P})$, $(G', \tilde{w}, \tilde{P}, k_0)$ is a YES-instance iff there exists a valid cover pattern $(\phi, \psi)$ for $(\tilde{w}, \tilde{P})$:
   - *($\Rightarrow$)* Given feasible $p$ with $|\mathrm{supp}(p)| \le k_0$ and $\omega(p) \le \tilde{P}$, for each $e = (u, v) \in E(G')$ pick $\phi(e) \in \{u, v\}$ with $p(\phi(e)) \ge \tilde{w}(e)$ (so $\phi(e) \in \mathrm{supp}(p)$ since $\tilde{w}(e) \ge 1$). For each $v$ with $\phi^{-1}(v) \neq \emptyset$, let $\psi(v) \in \arg\max_{e \in \phi^{-1}(v)} \tilde{w}(e)$, and set $\psi(v) = \bot$ otherwise. Then $\{v : \psi(v) \neq \bot\} \subseteq \mathrm{supp}(p)$ has size $\le k_0$, condition (ii) holds by choice of maximum, and $\tilde{w}(\psi(v)) \le p(v)$ for every $v$ with $\psi(v) \neq \bot$, so $\sum_{\psi(v) \neq \bot} \tilde{w}(\psi(v)) \le \omega(p) \le \tilde{P}$, giving (iii).
   - *($\Leftarrow$)* Given valid $(\phi, \psi)$, set $p(v) := \tilde{w}(\psi(v))$ if $\psi(v) \neq \bot$ and $p(v) := 0$ otherwise. For every $e \in E(G')$ with $v = \phi(e)$, we have $\psi(v) \neq \bot$ and $p(v) = \tilde{w}(\psi(v)) \ge \tilde{w}(e)$ by (ii), so $p$ is feasible; by (i) and (iii), $|\mathrm{supp}(p)| \le k_0$ and $\omega(p) \le \tilde{P}$.

   Now inspect the coefficient vector $b \in \mathbb{Z}^d$ of every linear inequality in (ii) and (iii):
   - In (ii), $b = \mathbf{e}_i - \mathbf{e}_j$ (or $0$ if $i = j$) has $\|b\|_1 \le 2 \le N - 1$ (since $N \ge 3$).
   - In (iii), let $S_\psi := \{v \in V(G') : \psi(v) \neq \bot\}$ ($|S_\psi| \le k_0$ by (i)). Writing $\tilde{P} - \sum_{v \in S_\psi} \tilde{w}(\psi(v)) = b \cdot \tilde{y}$, we have $b_d = 1$ and $b_i = -|\{v \in S_\psi : \psi(v) = e_i\}|$ for $i \in [m']$, so
     $$\|b\|_1 = 1 + \sum_{i=1}^{m'} |\{v \in S_\psi : \psi(v) = e_i\}| = 1 + |S_\psi| \le 1 + k_0 \le N - 1.$$
   By Frank–Tardos, $\mathrm{sign}(b \cdot y) = \mathrm{sign}(b \cdot \bar{y})$ for every inequality in (ii) and (iii). Therefore $(\phi, \psi)$ is valid for $(w', P)$ if and only if it is valid for $(\bar{w}, \bar{P})$, so $(G', w', P, k_0)$ and $(G', \bar{w}, \bar{P}, k_0)$ are equivalent.

3. **Running time and bit-size:** Since $k_0 \le n$, we have $d \le n^2 + 2n + 1$ and $N \le n + 2$, so Frank–Tardos runs in time polynomial in the input size of $(G, w, P, k)$. Every entry of $\bar{y}$ satisfies
   $$\log_2 \bigl(1 + \|\bar{y}\|_\infty\bigr) = O\bigl(d^3 + d^2 \log N\bigr) = O(k_0^6) = O(k^6)$$
   bits. Encoding the graph $G'$ ($O(k^2 \log k)$ bits for at most $k^2 + 3k$ vertices and $k^2 + 2k$ edges) together with $d = O(k^2)$ integers of $O(k^6)$ bits each takes total bit-size $O(k^8)$, strictly polynomial in $k$. $\blacksquare$

---

## 3. Independent Computational Verification

The standalone pure-integer script [verify.py](verify.py) (run via `python3 -B -W error -u verify.py`) independently verifies the kernelization algorithm, its invariants, and the proof's lemmas:

1. **Suite 1 (Boundary Cases, Tightness, Ties, and Overlapping High-Degree Centers):** Verifies $P < 0$, $k = 0$, $E = \emptyset$, huge $k > n$ clamping, exact tightness $|V(G')| = k^2 + 3k$ and $|E(G')| = k^2 + 2k$ for $k \in \{1, 2, 3, 4\}$, all-ties stars reducing to $K_{1, 2}$, adjacent overlapping high-degree vertices (both when deleting the shared edge keeps the neighbor's degree $\ge k + 1$ and when it drops below $k + 1$), and $k + 1$ forced centers triggering NO.
2. **Suite 2 (Exhaustive Exact Brute-Force Equivalence Across 150 Weighted Graphs):** Independently computes exact $\mathrm{OPT}_{\le k}(G, w)$ and unconstrained $\mathrm{OPT}(G, w)$ across 150 deterministically generated weighted graphs ($n \in \{4..7\}$, $k \in \{0..3\}$, diverse edge densities and weight ranges), verifying simple-graph validity, symmetric positive weights in $w(E)$, quadratic vertex/edge bounds, exact equality $\mathrm{OPT}_{\le k'}(G', w') = \mathrm{OPT}_{\le k}(G, w)$, $\mathrm{OPT}(G, w) \le \mathrm{OPT}(G', w')$, promise preservation $\mathrm{OPT}(G', w') = \mathrm{OPT}(G, w)$ whenever $\mathrm{OPT}(G, w) = \mathrm{OPT}_{\le k}(G, w)$, and constructive solution lifting.
3. **Suite 3 (Case B Normalization Drop & Parameterization by Total Power $P$):** Explicitly verifies the strict drop in both cost ($\ge \tau_u$) and support size ($\ge 1$) under Case B leaf-swap normalization on non-optimal feasible solutions of $G'$, and tests exact equivalence on 40 weighted graphs parameterized by total power $P \in \{1..4\}$ (invoking Theorem 1 with $k = P$, confirming $|V(G')| \le P^2 + 3P$).
4. **Suite 4 (Large-Scale Planted PVC Kernelization):** Verifies Theorem 1 on large graphs up to $n = 200$ ($k \in \{2..6\}$) with planted $k$-vertex covers and high-degree vertices, confirming exact $|V(G')| \le k^2 + 3k$, $|E(G')| \le k^2 + 2k$, and feasible lifting back to $G$.
5. **Suite 5 (Frank–Tardos Linear-Form Condition Check):** Verifies Theorem 2's $\ell_1$-norm bound $\|b\|_1 \le \max(k + 1, 2)$ over all unit, pairwise-dominance, and budget linear forms on reduced pure-PVC instances and confirms exact YES/NO equivalence under sign-preserving compressed integer weights.

---

## 4. Scope and Non-Claims

- This settles affirmatively the Section 6 (p. 16) open question of Angel et al. (2018): PVC parameterized by $k$ (and hence also by $P$) admits a pure quadratic vertex/edge kernel ($k^2 + 3k$ vertices, $k^2 + 2k$ edges) preserving symmetric positive integer edge weights, and — after Frank–Tardos weight compression — a strict polynomial-bit-size ($O(k^8)$ bits) pure PVC kernel.
- It does not claim a linear ($O(k)$-vertex) kernel for PVC or DPVC, nor a quadratic *bit-size* kernel for arbitrarily large input weights, and does not address the Section 5 (p. 14) open question on single-exponential-time algorithms for DPVC.

---

## References

- Angel, E., Bampis, E., Escoffier, B., and Lampis, M. (2018). Parameterized Power Vertex Cover. *Discrete Mathematics and Theoretical Computer Science*, 20:2, `#10`, pp. 1–18. `doi:10.23638/DMTCS-20-2-10`.
- Bentert, M., van Bevern, R., Fluschnik, T., and Nichterlein, A. (2023). Polynomial-time data reduction for weighted problems beyond additive goal functions. *Discrete Applied Mathematics* (2023), `doi:10.1016/j.dam.2022.11.018` (preprint `arXiv:1910.00277`, 2019).
- Etscheid, M., Kratsch, S., Mnich, M., and Röglin, H. (2017). Polynomial kernels for weighted problems. *Journal of Computer and System Sciences*, 84:1–10.
- Frank, A., and Tardos, É. (1987). An application of simultaneous diophantine approximation in combinatorial optimization. *Combinatorica*, 7(1):49–65.
