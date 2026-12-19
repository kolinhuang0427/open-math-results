# Polynomial-Time Exact Algorithm for Strong Metric Dimension on Bipartite Graphs of Diameter at Most $3$

**Resolves:** Bhaskar DasGupta and Nasim Mobasheri, *"On optimal approximability results for computing the strong metric dimension"*, `arXiv:1408.1390v2` [`cs.CC`] (Oct 20, 2016) / *Discrete Applied Mathematics* **221**:18–24 (2017, `doi:10.1016/j.dam.2016.12.021`), §Conclusion, Open Question 1 (`L1012`) — and answers Open Question 2 (`L1015`) with a sharp, non-trivial polynomial-time class.

---

## 1. Definitions (Matching `1408.1390v2` Verbatim)

Let $G = (V, E)$ be a finite, simple, undirected, connected graph with $|V| = n$, shortest-path metric $d_G$, open neighborhood $N_G(u) = \{w \in V : \{u, w\} \in E\}$, and diameter $\mathrm{diam}(G) = \max_{u, v \in V} d_G(u, v)$.

- A vertex $x \in V$ **strongly resolves** an unordered pair of distinct vertices $\{u, v\} \subseteq V$ if either $v$ lies on a shortest $x$–$u$ path (i.e., $d_G(x, u) = d_G(x, v) + d_G(v, u)$) or $u$ lies on a shortest $x$–$v$ path (i.e., $d_G(x, v) = d_G(x, u) + d_G(u, v)$). (Note that $x = u$ and $x = v$ both strongly resolve $\{u, v\}$.)
- A set $S \subseteq V$ is a **strong resolving set** of $G$ if every pair of distinct vertices $\{u, v\} \subseteq V$ is strongly resolved by some $x \in S$. The **strong metric dimension** $\mathrm{sdim}(G)$ is the minimum cardinality of a strong resolving set of $G$.
- Two distinct vertices $u, v \in V$ are **mutually maximally distant (MMD)** if:
  $$\forall z \in N_G(u),\; d_G(z, v) \le d_G(u, v) \qquad \text{and} \qquad \forall w \in N_G(v),\; d_G(w, u) \le d_G(u, v).$$
- The **strong resolving graph** $G_{\mathrm{SR}} = (V, E_{\mathrm{SR}})$ has $\{u, v\} \in E_{\mathrm{SR}}$ iff $u$ and $v$ are MMD in $G$.
- Two distinct vertices $u, v \in V$ are **false twins** if $N_G(u) = N_G(v)$ (note this implies $\{u, v\} \notin E$). Let $\mathcal{C}$ denote the partition of $V$ into equivalence classes under $u \sim v \iff N_G(u) = N_G(v)$.

---

## 2. Self-Contained Preliminaries

**Lemma 1 (Oellermann–Peters-Fransen Equivalence).** *For every finite connected graph $G = (V, E)$, a subset $S \subseteq V$ is a strong resolving set of $G$ if and only if $S$ is a vertex cover of $G_{\mathrm{SR}}$. Consequently, $\mathrm{sdim}(G) = \tau(G_{\mathrm{SR}})$, where $\tau(\cdot)$ denotes the minimum vertex cover size.*

*Proof.* ($\Rightarrow$) Suppose $\{u, v\} \in E_{\mathrm{SR}}$ and let $x \in V \setminus \{u, v\}$. Suppose for contradiction that $d_G(x, u) = d_G(x, v) + d_G(v, u)$. Since $x \neq v$, pick the neighbor $z \in N_G(v)$ lying on a shortest $v$–$x$ path, so $d_G(x, z) = d_G(x, v) - 1$. By the triangle inequality,
$$d_G(z, u) \ge d_G(x, u) - d_G(x, z) = (d_G(x, v) + d_G(v, u)) - (d_G(x, v) - 1) = d_G(v, u) + 1 > d_G(v, u),$$
contradicting that $v$ is maximally distant from $u$. By symmetry, $d_G(x, v) \neq d_G(x, u) + d_G(u, v)$. Thus only $u$ and $v$ strongly resolve $\{u, v\}$, so $S \cap \{u, v\} \neq \emptyset$.

($\Leftarrow$) Let $S$ be a vertex cover of $G_{\mathrm{SR}}$ and let $\{u, v\} \subseteq V$ be any pair of distinct vertices. Starting from $(u_0, v_0) = (u, v)$, repeatedly perform either step:
- if there exists $z \in N_G(u_t)$ with $d_G(z, v_t) > d_G(u_t, v_t)$, set $(u_{t+1}, v_{t+1}) = (z, v_t)$;
- otherwise, if there exists $w \in N_G(v_t)$ with $d_G(w, u_t) > d_G(u_t, v_t)$, set $(u_{t+1}, v_{t+1}) = (u_t, w)$.

Because $d_G(u_t, v_t)$ increases strictly by $1$ at every step and $V$ is finite, the process terminates at some pair $(u', v')$ with $d_G(u', v') = d_G(u', u) + d_G(u, v) + d_G(v, v')$ (by induction: at the first step $d_G(z, v_t) = d_G(u_t, v_t) + 1$ since $|d_G(z, v_t) - d_G(u_t, v_t)| \le 1$, so concatenating a shortest $u'$–$u$ path, a shortest $u$–$v$ path, and a shortest $v$–$v'$ path achieves length $d_G(u', v')$, hence is a shortest path!). Moreover, $(u', v')$ admits no extending step, so $\{u', v'\} \in E_{\mathrm{SR}}$. Since $S$ is a vertex cover of $G_{\mathrm{SR}}$, either $u' \in S$ or $v' \in S$. If $u' \in S$, then $d_G(u', v) = d_G(u', u) + d_G(u, v)$, so $u'$ strongly resolves $\{u, v\}$; symmetrically if $v' \in S$, then $d_G(v', u) = d_G(v', v) + d_G(v, u)$, so $v'$ strongly resolves $\{u, v\}$. $\square$

---

## 3. Exact Structure of $G_{\mathrm{SR}}$ for Bipartite Graphs with $\mathrm{diam}(G) \le 3$

**Lemma 2 (MMD Characterization).** *Let $G = (A \sqcup B, E)$ be a connected bipartite graph with $|V(G)| \ge 3$ and $\mathrm{diam}(G) \le 3$. For every pair of distinct vertices $u, v \in V(G)$:*
1. *If $u, v$ lie in the same partite set (both in $A$, or both in $B$), then $\{u, v\} \in E_{\mathrm{SR}}$ if and only if $N_G(u) = N_G(v)$ (i.e., $u$ and $v$ are false twins).*
2. *If $u \in A$ and $v \in B$, then $\{u, v\} \in E_{\mathrm{SR}}$ if and only if $\{u, v\} \notin E$ (i.e., $d_G(u, v) = 3$).*

*Proof.* Note first that since $G$ is bipartite, every path between two vertices in the same partite set has even length and every path between two vertices in opposite partite sets has odd length. Since $\mathrm{diam}(G) \le 3$:
- for distinct vertices in the same partite set, their distance is **always $2$**;
- for vertices in opposite partite sets, their distance is **$1$** if adjacent and **$3$** if non-adjacent.

*(1)* Suppose $u, v \in A$ are distinct (the case $u, v \in B$ is symmetric), so $d_G(u, v) = 2$. Every neighbor $z \in N_G(u)$ lies in $B$, so $d_G(z, v) \in \{1, 3\}$. Thus $d_G(z, v) \le 2$ holds iff $d_G(z, v) = 1$, i.e., iff $z \in N_G(v)$. Consequently,
$$(\forall z \in N_G(u),\; d_G(z, v) \le 2) \iff N_G(u) \subseteq N_G(v).$$
Symmetrically, $(\forall w \in N_G(v),\; d_G(w, u) \le 2) \iff N_G(v) \subseteq N_G(u)$. Therefore $\{u, v\} \in E_{\mathrm{SR}} \iff N_G(u) = N_G(v)$.

*(2)* Suppose $u \in A$ and $v \in B$.
- If $\{u, v\} \notin E$, then $d_G(u, v) = 3 = \mathrm{diam}(G)$. Since no distance in $G$ exceeds $3$, the MMD inequalities hold vacuously for all neighbors of $u$ and $v$, so $\{u, v\} \in E_{\mathrm{SR}}$.
- If $\{u, v\} \in E$, then $d_G(u, v) = 1$. Because $G$ is connected and $|V(G)| \ge 3$, we cannot have $\deg_G(u) = \deg_G(v) = 1$ (otherwise $\{u, v\}$ would be an isolated $K_2$ component). Without loss of generality, $\deg_G(u) \ge 2$, so there exists $z \in N_G(u) \setminus \{v\}$. Then $z \in B$ and $z \neq v$, so $d_G(z, v) = 2 > 1 = d_G(u, v)$. Hence $u$ is not maximally distant from $v$, and $\{u, v\} \notin E_{\mathrm{SR}}$. $\square$

*(Remark: No false-twin class crosses between $A$ and $B$, because connectedness and $|V(G)| \ge 3$ ensure every vertex has a nonempty neighborhood contained wholly in the opposite partite set.)*

Thus the twin-class partition splits as $\mathcal{C} = \mathcal{C}_A \sqcup \mathcal{C}_B$, where $\mathcal{C}_A$ partitions $A$ and $\mathcal{C}_B$ partitions $B$. Define the **bipartite non-edge quotient graph** $H = (\mathcal{C}_A \sqcup \mathcal{C}_B, E_H)$ by setting $\{C_1, C_2\} \in E_H$ (for $C_1 \in \mathcal{C}_A, C_2 \in \mathcal{C}_B$) iff there is no edge in $G$ between $C_1$ and $C_2$ (equivalently, $\{u, v\} \notin E$ for all $u \in C_1, v \in C_2$, since all vertices in a twin class share the exact same neighborhood).

Note that this covers the diameter-$2$ case ($\mathrm{diam}(G) \le 2$) automatically: a connected bipartite graph with $|V| \ge 3$ has $\mathrm{diam}(G) = 2$ iff it is a complete bipartite graph $K_{a,b}$, in which case $\mathcal{C}_A = \{A\}$, $\mathcal{C}_B = \{B\}$, $E_H = \emptyset$, and $\nu(H) = 0$.

---

## 4. Exact Polynomial-Time Formula and Main Theorem

**Theorem 1 (Exact Formula & Polynomial-Time Algorithm).** *Let $G = (A \sqcup B, E)$ be a connected bipartite graph on $n = |V(G)|$ vertices with $\mathrm{diam}(G) \le 3$. Then:*
- *if $n = 1$, $\mathrm{sdim}(G) = 0$;*
- *if $n = 2$ ($G \cong K_2$), $\mathrm{sdim}(G) = 1$;*
- *if $n \ge 3$, letting $\mathcal{C} = \mathcal{C}_A \sqcup \mathcal{C}_B$ be the false-twin partition of $G$ and $H$ be the bipartite non-edge quotient graph defined above,*
  $$\mathrm{sdim}(G) \;=\; \sum_{C \in \mathcal{C}} (|C| - 1) \;+\; \tau(H) \;=\; n - |\mathcal{C}| + \nu(H),$$
  *where $\nu(H)$ is the maximum matching size in $H$. Moreover, $\mathrm{sdim}(G)$ (and a minimum strong resolving set of $G$) can be computed exactly in $O(n^{2.5})$ time.*

*Proof.* For $n = 1$, the empty set vacuously resolves all $0$ pairs. For $n = 2$ ($G \cong K_2$), any singleton strongly resolves the unique pair, while $\emptyset$ does not, so $\mathrm{sdim}(K_2) = 1$.

Now assume $n \ge 3$. By Lemma 1, $\mathrm{sdim}(G) = \tau(G_{\mathrm{SR}})$. By Lemma 2, $G_{\mathrm{SR}}$ is precisely the graph obtained from $H$ by replacing each class $C \in \mathcal{C}$ with a clique $K_{|C|}$ and replacing each edge $\{C_1, C_2\} \in E_H$ with the complete bipartite graph between $C_1$ and $C_2$ (no other edges exist in $G_{\mathrm{SR}}$).

We show $\tau(G_{\mathrm{SR}}) = (n - |\mathcal{C}|) + \tau(H)$:
- *($\ge$)* Let $S \subseteq V(G)$ be any vertex cover of $G_{\mathrm{SR}}$. For each class $C \in \mathcal{C}$, since $G_{\mathrm{SR}}[C]$ is a clique, at most one vertex of $C$ lies outside $S$; hence $|S \cap C| \ge |C| - 1$. Define $S_H := \{C \in \mathcal{C} : C \subseteq S\}$. Then $|S \cap C| = |C|$ for $C \in S_H$ and $|S \cap C| = |C| - 1$ for $C \in \mathcal{C} \setminus S_H$, so
  $$|S| = \sum_{C \in \mathcal{C}} (|C| - 1) + |S_H| = (n - |\mathcal{C}|) + |S_H|.$$
  For every edge $\{C_1, C_2\} \in E_H$, if neither $C_1$ nor $C_2$ belonged to $S_H$, there would exist $u \in C_1 \setminus S$ and $v \in C_2 \setminus S$, leaving the edge $\{u, v\} \in E_{\mathrm{SR}}$ uncovered by $S$, a contradiction. Thus $S_H$ is a vertex cover of $H$, so $|S_H| \ge \tau(H)$ and $|S| \ge (n - |\mathcal{C}|) + \tau(H)$.
- *($\le$)* Conversely, let $S_H \subseteq \mathcal{C}$ be a minimum vertex cover of $H$. For each class $C \in \mathcal{C} \setminus S_H$, choose an arbitrary representative $r_C \in C$, and set
  $$S := \bigcup_{C \in S_H} C \;\cup\; \bigcup_{C \in \mathcal{C} \setminus S_H} (C \setminus \{r_C\}).$$
  Then $|S| = \sum_{C \in \mathcal{C}} (|C| - 1) + |S_H| = (n - |\mathcal{C}|) + \tau(H)$. Every intra-class edge in $G_{\mathrm{SR}}[C]$ is covered because $|C \setminus S| \le 1$, and every inter-class edge between $C_1$ and $C_2$ (with $\{C_1, C_2\} \in E_H$) is covered because either $C_1 \in S_H$ (so $C_1 \subseteq S$) or $C_2 \in S_H$ (so $C_2 \subseteq S$). Hence $S$ is a vertex cover of $G_{\mathrm{SR}}$.

Because $H$ is bipartite, König's theorem gives $\tau(H) = \nu(H)$ (and constructs a minimum vertex cover $S_H$ from any maximum matching in linear time).

*Running time:* Given a connected bipartite graph $G = (A \sqcup B, E)$ with $\mathrm{diam}(G) \le 3$ (on $n$ vertices and $m$ edges), partitioning $A$ and $B$ into false-twin classes via sorted adjacency lists (or radix sorting neighborhood bitvectors) takes $O(n^2)$ time; constructing the bipartite non-edge quotient graph $H$ takes $O(|\mathcal{C}|^2) = O(n^2)$ time; and Hopcroft–Karp finds a maximum matching of $H$ in $O(|E_H|\sqrt{|\mathcal{C}|}) = O(n^{2.5})$ time (since $|\mathcal{C}| \le n$ and $|E_H| \le |\mathcal{C}_A||\mathcal{C}_B| \le n^2 / 4$), followed by $O(|\mathcal{C}| + |E_H|) = O(n^2)$ time to extract the König minimum vertex cover $S_H$ and lift it to a minimum strong resolving set $S \subseteq V(G)$. If verifying connectedness, bipartiteness, and $\mathrm{diam}(G) \le 3$ is included as part of the algorithm, all-pairs BFS validates the input in $O(n(n + m)) = O(n^3)$ time. $\square$

---

## 5. Complete Resolution of Open Question 1 (`L1012`) & Sharp Diameter Dichotomy

**Corollary 2.** *Assuming $\mathsf{P} \neq \mathsf{NP}$ (let alone the Unique Games Conjecture), computing $\mathrm{sdim}(G)$ is **not** $(2 - \varepsilon)$-inapproximable on bipartite graphs of diameter at most $3$ (indeed, it is in $\mathsf{P}$). Combined with DasGupta & Mobasheri (`arXiv:1408.1390v2`, Theorem 1.1(b)(ii)), the complexity of `Strong Metric Dimension` on connected bipartite graphs obeys a sharp diameter dichotomy:*
- *$\mathrm{diam}(G) \le 3$: solvable **exactly** in polynomial time ($O(n^{2.5})$ given the promise; $O(n^3)$ including validation);*
- *$\mathrm{diam}(G) \ge 4$: $\mathsf{NP}$-complete, $(10\sqrt{5} - 21 - \varepsilon)$-inapproximable unless $\mathsf{P} = \mathsf{NP}$, and $(2 - \varepsilon)$-inapproximable under the Unique Games Conjecture (already for $\mathrm{diam}(G) \le 4$).*

**Remarks on scope:**
1. This answers `arXiv:1408.1390v2` Open Question 1 (`L1012`) decisively in the **negative** (stronger: exact polynomial-time algorithm), and answers Open Question 2 (`L1015`) affirmatively with a natural, non-trivial class (which includes all complete bipartite graphs, double stars, $C_6$, $Q_3$, and bipartite graphs obtained from arbitrary bipartite graphs by adding all-to-some adjacency ensuring $\mathrm{diam} \le 3$).
2. It does **not** address `L1018` (existence of a linear kernel for general `SMD`), nor non-bipartite graphs of diameter $3$ (note: non-bipartite diameter-$2$ graphs are already UGC $(2 - \varepsilon)$-inapproximable by `1408.1390v2` Theorem 1.1(b)(i)).
3. The running time $O(n^{2.5})$ for the promised input problem follows from Hopcroft–Karp on $H$ (since $|V(H)| = |\mathcal{C}| \le n$ and $|E_H| \le |\mathcal{C}_A||\mathcal{C}_B| \le n^2 / 4$); if verifying the promise $\mathrm{diam}(G) \le 3$ is counted as part of the algorithm, all-pairs BFS takes $O(n(n + m)) \le O(n^3)$ time (still strongly polynomial; matrix multiplication could further reduce it to $O(n^\omega)$).
