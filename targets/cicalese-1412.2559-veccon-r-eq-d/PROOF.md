# Settlement of Cicalese–Milanič–Rizzi (`arXiv:1412.2559v1`, Section 6 Question 1): `VecCon` with $r(v) = d(v)$ Is $\mathsf{NP}$-Complete and $\mathsf{APX}$-Hard

## 1. Primary Source Statement and Main Result

**Primary Source:** Ferdinando Cicalese, Martin Milanič, and Romeo Rizzi, *"On the complexity of the vector connectivity problem"*, `arXiv:1412.2559v1` [cs.DS] (2014-12-08), `on-the-complexity-of-vector-connectivity.tex`, Section 6 (*Conclusion*, `\label{sec:concl}`, L941–945), **Question 1** (journal version: *Theor. Comput. Sci.* **591** (2015), 60–71, `doi:10.1016/j.tcs.2015.04.032`).

**Verbatim Primary Statement (`arXiv:1412.2559v1`, Section 6, L945):**

> 1. Recall that if in {\sc VecCon} each path is restricted to be of length exactly $1$, we get the {\sc Vector Domination} problem. If we set $r(v) = d(v)$ in the {\sc Vector Domination} problem, we get the {\sc Vertex Cover} problem. This motivates the following question: What is the computational complexity of {\sc VecCon} on input instances such that $r(v) = d(v)$ for every vertex $v\in V$?

**Definitions (`arXiv:1412.2559v1`, §1.1, L118–132):**
For a simple undirected graph $G = (V, E)$, let $d_G(v)$ denote the degree of $v \in V$, $N_G(v)$ its open neighborhood, and $N_G(X) := (\bigcup_{v \in X} N_G(v)) \setminus X$ for $X \subseteq V$. Given $S \subseteq V$ and $v \in V \setminus S$, a *$v$–$S$ fan of order $k$* is a collection of $k$ paths $P_1, \dots, P_k$ in $G$ connecting $v$ to vertices in $S$ that are pairwise vertex-disjoint except at $v$, i.e., $V(P_i) \cap V(P_j) = \{v\}$ for all $1 \le i < j \le k$. A set $S \subseteq V$ is a *vector connectivity set* for $(G, r)$ if every $v \in V \setminus S$ admits a $v$–$S$ fan of order $r(v)$. The minimum cardinality of a vector connectivity set for $(G, r)$ is denoted by $\kappa(G, r)$. When $r(v) = d_G(v)$ for every $v \in V$, we denote the decision problem (given a simple undirected graph $G$ and an integer $k$, is $\kappa(G, d_G) \le k$?) and the corresponding minimization problem by `VecCon(r = d)`.

### Main Theorem

> **Theorem.** The decision version of `VecCon(r = d)` is **$\mathsf{NP}$-complete**, and its optimization version is **$\mathsf{APX}$-hard** (hence admits no PTAS unless $\mathsf{P} = \mathsf{NP}$).

---

## 2. Membership in $\mathsf{NP}$

Given a simple graph $G = (V, E)$, integer $k$, and certificate $S \subseteq V$ with $|S| \le k$, we verify feasibility in polynomial time. For each $v \in V \setminus S$, construct the unit-capacity directed flow network $N_v$ obtained by:
- splitting every vertex $u \in V \setminus \{v\}$ into an in-vertex $u_{\mathrm{in}}$ and an out-vertex $u_{\mathrm{out}}$ joined by the arc $(u_{\mathrm{in}}, u_{\mathrm{out}})$ of capacity $1$;
- adding arcs $(u_{\mathrm{out}}, w_{\mathrm{in}})$ and $(w_{\mathrm{out}}, u_{\mathrm{in}})$ of capacity $1$ for every edge $uw \in E$ with $u, w \neq v$;
- adding a source $\sigma$ with arcs $(\sigma, u_{\mathrm{in}})$ of capacity $1$ for all $u \in N_G(v)$, and a sink $\tau$ with arcs $(s_{\mathrm{out}}, \tau)$ of capacity $1$ for all $s \in S$.

By standard flow decomposition and Menger's theorem, the maximum integral $\sigma$–$\tau$ flow in $N_v$ equals the maximum order of a $v$–$S$ fan in $G$. Checking whether this flow equals $d_G(v)$ takes $O(d_G(v) \cdot |E|) \le O(|V||E|)$ time per vertex via augmenting paths, so feasibility of $S$ is verifiable in $O(|V|^2 |E|)$ time. Hence `VecCon(r = d)` $\in \mathsf{NP}$.

---

## 3. Polynomial-Time Reduction from Cubic Vertex Cover

We reduce from **Vertex Cover on simple cubic ($3$-regular) graphs**, which is $\mathsf{NP}$-complete (Garey, Johnson, and Stockmeyer, *Theor. Comput. Sci.* 1(3):237–267, 1976; Mohar, *Discrete Math.* 231(1–3):327–336, 2001) and $\mathsf{APX}$-complete (Alimonti and Kann, *Theor. Comput. Sci.* 237(1–2):123–134, 2000; cf. `arXiv:1412.2559v1` Theorem 2, L415). Let $\tau(G)$ denote the minimum vertex cover size of $G$.

### 3.1 Construction of $G^*$

Let $G = (V, E)$ be a simple cubic graph with $n := |V|$ vertices and $m := |E| = \frac{3}{2} n$ edges (note any nonempty simple cubic graph has $n \ge 4$ and $m \ge 6$; for the empty graph $n = 0$, $\tau = \kappa = 0$). For each $x \in V$, let $\delta_G(x) \subseteq E$ denote the set of the $3$ distinct edges incident to $x$. Set
$$L := n + 2m + 1.$$
Construct the undirected graph $G^* = (V^*, E^*)$ as follows.

**Vertices ($V^*$):** Take the disjoint union of six vertex groups:
1. the original vertices $V$;
2. for each edge $e = xy \in E$: two endpoint-buffer vertices $w_{x, e}, w_{y, e}$, two triangle-tip vertices $z_{x, e}, z_{y, e}$, one midpoint vertex $w_e$, and one hub vertex $p_e$;
3. for each edge $e \in E$: $L$ private pendant leaves $\ell_{e, 1}, \dots, \ell_{e, L}$.

Let $P := \{p_e : e \in E\}$. The total number of vertices is
$$|V^*| = n + 6m + mL = n + 6m + m(n + 2m + 1) = O(n^2).$$

**Edges ($E^*$):**
1. *At each original vertex $x \in V$* (with incident edges $\delta_G(x) = \{e, f, g\}$):
   - join $x$ to each of $w_{x, e}, w_{x, f}, w_{x, g}$ and to each of $p_e, p_f, p_g$;
   - form a triangle on $\{w_{x, e}, w_{x, f}, w_{x, g}\}$;
   - for every ordered pair of *distinct* edges $e_1 \neq e_2$ in $\delta_G(x)$, join $w_{x, e_1}$ to $p_{e_2}$ (so $w_{x, e}$ is adjacent to $p_f$ and $p_g$, but **not** to $p_e$).
2. *On each edge $e = xy \in E$*:
   - join $w_e$ to $w_{x, e}, z_{x, e}, z_{y, e}, w_{y, e}$;
   - join $z_{x, e}$ to $w_{x, e}$ and $p_e$, and join $z_{y, e}$ to $w_{y, e}$ and $p_e$;
   - join $p_e$ to each of its $L$ pendant leaves $\ell_{e, 1}, \dots, \ell_{e, L}$.

### 3.2 Simplicity, Size, and Exact Degrees of $G^*$

We verify directly that $G^*$ is simple (no self-loops and no parallel edges) and record the exact open neighborhood and degree of every vertex:
- Every edge either connects two distinct vertex groups, or connects $w_{x, e_1}$ to $w_{x, e_2}$ for distinct $e_1, e_2 \in \delta_G(x)$. Because each vertex $w_{x, e}$ is uniquely indexed by the incident pair $(x, e)$ and $G$ is simple (every edge $e = xy$ has $x \neq y$, and every $x \in V$ has $3$ distinct incident edges $e, f, g$), no edge is created twice and no self-loop occurs.
- Exact neighborhoods and degrees in $G^*$:
  1. For $x \in V$ with $\delta_G(x) = \{e, f, g\}$:
     $$N_{G^*}(x) = \{w_{x,e}, w_{x,f}, w_{x,g}, p_e, p_f, p_g\}, \qquad d_{G^*}(x) = 6.$$
  2. For $w_{x, e}$ ($e \in \delta_G(x) = \{e, f, g\}$):
     $$N_{G^*}(w_{x,e}) = \{x, w_{x,f}, w_{x,g}, p_f, p_g, z_{x,e}, w_e\}, \qquad d_{G^*}(w_{x,e}) = 7.$$
  3. For $w_e$ ($e = xy \in E$):
     $$N_{G^*}(w_e) = \{w_{x,e}, z_{x,e}, z_{y,e}, w_{y,e}\}, \qquad d_{G^*}(w_e) = 4.$$
  4. For $z_{x, e}$ ($e \in \delta_G(x)$):
     $$N_{G^*}(z_{x,e}) = \{w_{x,e}, w_e, p_e\}, \qquad d_{G^*}(z_{x,e}) = 3.$$
  5. For $p_e$ ($e = xy \in E$, with $\delta_G(x) = \{e, f, g\}$ and $\delta_G(y) = \{e, f', g'\}$):
     $$N_{G^*}(p_e) = \{z_{x,e}, z_{y,e}, x, y, w_{x,f}, w_{x,g}, w_{y,f'}, w_{y,g'}, \ell_{e,1}, \dots, \ell_{e,L}\}, \qquad d_{G^*}(p_e) = 8 + L.$$
     (All $8 + L$ vertices are distinct because $x \neq y$, $f \neq g$, $f' \neq g'$, and the six groups are disjoint.)
  6. For $\ell_{e, i}$ ($e \in E, 1 \le i \le L$):
     $$N_{G^*}(\ell_{e,i}) = \{p_e\}, \qquad d_{G^*}(\ell_{e,i}) = 1.$$

Summing degrees gives $2|E^*| = 6n + (14 + 4 + 6 + 8 + L)m + mL = 36m + 2mL$ (using $6n = 4m$), so $|E^*| = 18m + mL = O(n^2)$. Thus $G^*$ is constructible in $O(n^2)$ time.

---

## 4. Exact Identity $\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$

### Lemma 1 (Upper Bound: Vertex Cover $\implies$ Vector Connectivity Set)
For every vertex cover $C \subseteq V$ of $G$, there exists a vector connectivity set $S(C) \subseteq V^*$ for $(G^*, d_{G^*})$ of size $|S(C)| = |C| + 2|E(G)|$. Consequently,
$$\kappa(G^*, d_{G^*}) \le \tau(G) + 2|E(G)|.$$

**Proof.** Fix any vertex cover $C \subseteq V$ of $G$. For each edge $e = xy \in E$, since $C$ covers $e$, at least one of $x, y$ belongs to $C$. Choose one vertex $z^*_e \in \{z_{x, e}, z_{y, e}\}$ as follows:
- if $x \in C$ and $y \notin C$, set $z^*_e := z_{y, e}$;
- if $x \notin C$ and $y \in C$, set $z^*_e := z_{x, e}$;
- if both $x \in C$ and $y \in C$, set $z^*_e := z_{x, e}$ (picking one fixed endpoint $x$ of $e$).

Define
$$S := S(C) := C \cup \{z^*_e : e \in E\} \cup P.$$
Because $C \subseteq V$, $\{z^*_e : e \in E\}$, and $P$ are pairwise disjoint, $|S| = |C| + 2m$. Moreover, by construction, for every edge $e = xy \in E$ we have:
- exactly one of $z_{x, e}, z_{y, e}$ lies in $S$;
- if $z_{x, e} \notin S$, then $x \in S$ and $z_{y, e} \in S$ (and symmetrically if $z_{y, e} \notin S$, then $y \in S$ and $z_{x, e} \in S$);
- if $x \notin S$, then $z_{x, e} \in S$, $y \in S$, and $z_{y, e} \notin S$.

We exhibit an explicit $v$–$S$ fan of order $d_{G^*}(v)$ for every vertex $v \in V^* \setminus S$. (Since $P \subseteq S$, $v$ belongs to one of the five remaining vertex types.)

1. **Pendant leaf $v = \ell_{e, i}$ ($d_{G^*}(v) = 1$):**
   The single path $(\ell_{e, i}, p_e)$ reaches $p_e \in S$.

2. **Original vertex $v = x \in V \setminus S$ ($d_{G^*}(v) = 6$, $\delta_G(x) = \{e, f, g\}$):**
   Since $x \notin S$, we have $z_{x, e}, z_{x, f}, z_{x, g} \in S$. The $6$ paths are:
   $$(x, p_e),\quad (x, p_f),\quad (x, p_g),\quad (x, w_{x,e}, z_{x,e}),\quad (x, w_{x,f}, z_{x,f}),\quad (x, w_{x,g}, z_{x,g}).$$
   Their non-$x$ vertices $\{p_e\}, \{p_f\}, \{p_g\}, \{w_{x,e}, z_{x,e}\}, \{w_{x,f}, z_{x,f}\}, \{w_{x,g}, z_{x,g}\}$ are pairwise disjoint, and all $6$ endpoints lie in $S$.

3. **Triangle tip $v = z_{x, e} \notin S$ ($d_{G^*}(v) = 3$, $e = xy$):**
   Since $z_{x, e} \notin S$, we have $x \in S$ and $z_{y, e} \in S$. The $3$ paths are:
   $$(z_{x, e}, p_e),\qquad (z_{x, e}, w_{x, e}, x),\qquad (z_{x, e}, w_e, z_{y, e}).$$
   Their non-$v$ vertex sets $\{p_e\}$, $\{w_{x, e}, x\}$, $\{w_e, z_{y, e}\}$ are pairwise disjoint, and all $3$ endpoints lie in $S$.

4. **Midpoint $v = w_e$ ($d_{G^*}(v) = 4$, $e = xy$):**
   Relabeling the endpoints of $e$ if necessary, assume $z_{x, e} \in S$ and $z_{y, e} \notin S$, which implies $y \in S$. Choose any edge $f \in \delta_G(x) \setminus \{e\}$ (which exists since $d_G(x) = 3$, and satisfies $f \neq e$). The $4$ paths are:
   $$(w_e, z_{x, e}),\qquad (w_e, z_{y, e}, p_e),\qquad (w_e, w_{y, e}, y),\qquad (w_e, w_{x, e}, p_f).$$
   Because $x \neq y$ and $f \neq e$, their non-$w_e$ vertex sets $\{z_{x, e}\}$, $\{z_{y, e}, p_e\}$, $\{w_{y, e}, y\}$, $\{w_{x, e}, p_f\}$ are pairwise disjoint, and all $4$ endpoints lie in $S$.

5. **Endpoint buffer $v = w_{x, e}$ ($d_{G^*}(v) = 7$, $e = xy$, $\delta_G(x) = \{e, f, g\}$ with $f = x x_1$ and $g = x x_2$):**
   Note $e, f, g$ are three distinct edges and $y, x_1, x_2$ are three distinct vertices. First define $4$ paths leaving through $p_f, p_g, w_{x, f}, w_{x, g}$:
   - $P_1 := (w_{x, e}, p_f)$ (endpoint $p_f \in S$);
   - $P_2 := (w_{x, e}, p_g)$ (endpoint $p_g \in S$);
   - $P_3 := (w_{x, e}, w_{x, f}, z_{x, f})$ if $z_{x, f} \in S$, and otherwise (when $z_{x_1, f} \in S$) $P_3 := (w_{x, e}, w_{x, f}, w_f, z_{x_1, f})$;
   - $P_4 := (w_{x, e}, w_{x, g}, z_{x, g})$ if $z_{x, g} \in S$, and otherwise (when $z_{x_2, g} \in S$) $P_4 := (w_{x, e}, w_{x, g}, w_g, z_{x_2, g})$.

   Notice that the non-$v$ vertices of $P_1, P_2, P_3, P_4$ lie entirely in $\{p_f, p_g\} \cup \{w_{x,f}, w_f, z_{x,f}, z_{x_1,f}\} \cup \{w_{x,g}, w_g, z_{x,g}, z_{x_2,g}\}$, which are pairwise disjoint across $P_1, P_2, P_3, P_4$ and completely disjoint from $\{x, y, p_e, w_e, w_{y,e}, z_{x,e}, z_{y,e}\}$ (since $e, f, g$ are distinct edges and vertex groups are disjoint). Now define the remaining $3$ paths $P_5, P_6, P_7$ inside $\{x, y, p_e, w_e, w_{y,e}, z_{x,e}, z_{y,e}\}$:
   - *Subcase 5a ($x \in S$ and $z_{x, e} \notin S$, hence $z_{y, e} \in S$):*
     $$P_5 := (w_{x, e}, x),\qquad P_6 := (w_{x, e}, z_{x, e}, p_e),\qquad P_7 := (w_{x, e}, w_e, z_{y, e}).$$
   - *Subcase 5b ($x \in S$ and $z_{x, e} \in S$, hence $z_{y, e} \notin S$):*
     $$P_5 := (w_{x, e}, x),\qquad P_6 := (w_{x, e}, z_{x, e}),\qquad P_7 := (w_{x, e}, w_e, z_{y, e}, p_e).$$
   - *Subcase 5c ($x \notin S$, hence $z_{x, e} \in S$, $y \in S$, and $z_{y, e} \notin S$):*
     $$P_5 := (w_{x, e}, z_{x, e}),\qquad P_6 := (w_{x, e}, x, p_e),\qquad P_7 := (w_{x, e}, w_e, w_{y, e}, y).$$

   In every subcase, $P_1, \dots, P_7$ are valid paths in $G^*$ from $w_{x, e}$ to $S$ whose non-$w_{x, e}$ vertex sets are pairwise disjoint.

Therefore every $v \in V^* \setminus S$ admits a $v$–$S$ fan of order $d_{G^*}(v)$, so $S(C)$ is a vector connectivity set for $(G^*, d_{G^*})$. Taking a minimum vertex cover $C$ of $G$ gives $\kappa(G^*, d_{G^*}) \le \tau(G) + 2|E(G)|$. $\blacksquare$

---

### Lemma 2 (Cut Necessity — Self-Contained)
Let $H = (V_H, E_H)$ be any simple graph and $S \subseteq V_H$ a vector connectivity set for $(H, d_H)$. If a nonempty subset $U \subseteq V_H$ contains a vertex $v \in U$ with $|N_H(U)| < d_H(v)$, then $S \cap U \neq \emptyset$.

**Proof.** Suppose for contradiction that $S \cap U = \emptyset$. Then $v \notin S$, so there exist $d_H(v)$ paths $P_1, \dots, P_{d_H(v)}$ from $v \in U$ to $S \subseteq V_H \setminus U$ that are pairwise vertex-disjoint except at $v$. Each path $P_i$ begins inside $U$ and terminates outside $U$, so the first vertex $u_i$ of $P_i$ outside $U$ lies in $N_H(U)$. Since $u_i \neq v$ and the paths are pairwise vertex-disjoint outside $\{v\}$, the vertices $u_1, \dots, u_{d_H(v)}$ are $d_H(v)$ pairwise distinct elements of $N_H(U)$, contradicting $|N_H(U)| < d_H(v)$. $\blacksquare$

---

### Lemma 3 (Lower Bound & Polynomial-Time Extraction)
Let $S \subseteq V^*$ be any vector connectivity set for $(G^*, d_{G^*})$. Then in $O(n + m)$ time one can compute a vertex cover $C \subseteq V$ of $G$ satisfying
$$|C| \le |S| - 2|E(G)|.$$
In particular, $\kappa(G^*, d_{G^*}) \ge \tau(G) + 2|E(G)|$.

**Proof.** If $|S| \ge n + 2m$, output $C := V$; then $C$ is a vertex cover of $G$ with $|C| = n \le |S| - 2m$.

Now assume $|S| < n + 2m$.

1. **All hubs $P$ are forced into $S$:** For every $e \in E$, we have $d_{G^*}(p_e) = 8 + L = n + 2m + 9 > |S|$. If $p_e \notin S$, then any $p_e$–$S$ fan of order $d_{G^*}(p_e)$ would terminate at $d_{G^*}(p_e)$ pairwise distinct vertices of $S$, implying $|S| \ge d_{G^*}(p_e)$, a contradiction. Hence $P \subseteq S$.

2. **All edge triples $X_e, Z_e, Y_e$ must be hit by $T := S \setminus P$:** For each edge $e = xy \in E$ (with $\delta_G(x) = \{e, f, g\}$ and $\delta_G(y) = \{e, f', g'\}$), define the three subsets of $V^* \setminus P$:
   $$X_e := \{x, w_{x, e}, z_{x, e}\}, \qquad Z_e := \{z_{x, e}, w_e, z_{y, e}\}, \qquad Y_e := \{z_{y, e}, w_{y, e}, y\}.$$
   Computing their exact open neighborhoods from §3.2:
   - $N_{G^*}(X_e) = \{w_{x, f}, w_{x, g}, w_e, p_e, p_f, p_g\}$, so $|N_{G^*}(X_e)| = 6 < 7 = d_{G^*}(w_{x, e})$;
   - $N_{G^*}(Z_e) = \{w_{x, e}, w_{y, e}, p_e\}$, so $|N_{G^*}(Z_e)| = 3 < 4 = d_{G^*}(w_e)$;
   - $N_{G^*}(Y_e) = \{w_{y, f'}, w_{y, g'}, w_e, p_e, p_{f'}, p_{g'}\}$, so $|N_{G^*}(Y_e)| = 6 < 7 = d_{G^*}(w_{y, e})$.
   By Lemma 2, $S$ intersects each of $X_e$, $Z_e$, and $Y_e$. Because $P$ is disjoint from $X_e \cup Z_e \cup Y_e$, the set $T := S \setminus P$ also intersects each of $X_e$, $Z_e$, and $Y_e$ for every $e \in E$.

3. **Disjoint-block vertex cover extraction:** For each edge $e = xy \in E$, let
   $$W_e := \{w_{x, e},\; z_{x, e},\; w_e,\; z_{y, e},\; w_{y, e}\} \subseteq V^* \setminus P.$$
   The sets $V$ and $\{W_e : e \in E\}$ are pairwise disjoint subsets of $V^* \setminus P$, so setting $T_V := T \cap V$,
   $$|T| \ge |T_V| + \sum_{e \in E} |T \cap W_e|.$$
   Let $U := \{e = xy \in E : x \notin T_V \text{ and } y \notin T_V\}$ be the set of edges of $G$ uncovered by $T_V$, and set $u := |U|$.
   - For every $e \in E \setminus U$: since $Z_e \subseteq W_e$ and $T \cap Z_e \neq \emptyset$, we have $|T \cap W_e| \ge 1$.
   - For every $e = xy \in U$: since $x, y \notin T_V$, hitting $X_e$ forces $T \cap \{w_{x, e}, z_{x, e}\} \neq \emptyset$, and hitting $Y_e$ forces $T \cap \{z_{y, e}, w_{y, e}\} \neq \emptyset$. Because $\{w_{x, e}, z_{x, e}\}$ and $\{z_{y, e}, w_{y, e}\}$ are disjoint subsets of $W_e$, we have $|T \cap W_e| \ge 2$.

   Form $C \subseteq V$ from $T_V$ by adding one arbitrary endpoint of each edge $e \in U$ (computable in $O(n + m)$ time). Then $C$ is a vertex cover of $G$ with $|C| \le |T_V| + u$, and
   $$|S| = |P| + |T| \ge m + |T_V| + \sum_{e \in E \setminus U} 1 + \sum_{e \in U} 2 = m + |T_V| + (m - u) + 2u = (|T_V| + u) + 2m \ge |C| + 2m.$$
   Thus $|C| \le |S| - 2m$. Taking $S$ minimum gives $\kappa(G^*, d_{G^*}) = |S| \ge |C| + 2m \ge \tau(G) + 2m$. $\blacksquare$

---

## 5. Proof of the Main Theorem ($\mathsf{NP}$-Completeness and $\mathsf{APX}$-Hardness)

Combining Lemmas 1 and 3 yields the exact identity
$$\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$$
for every simple cubic graph $G$.

1. **$\mathsf{NP}$-completeness:** We established `VecCon(r = d)` $\in \mathsf{NP}$ in Section 2. Given an instance $(G, k)$ of Cubic Vertex Cover ($G$ simple cubic), map $(G, k) \mapsto (G^*, k + 2|E(G)|)$ in $O(n^2)$ time. By the exact identity above, $\tau(G) \le k \iff \kappa(G^*, d_{G^*}) \le k + 2|E(G)|$. Hence `VecCon(r = d)` is $\mathsf{NP}$-complete.

2. **$\mathsf{APX}$-hardness:** Since every vertex in a cubic graph $G$ covers $3$ edges, any vertex cover $C$ satisfies $3|C| \ge |E(G)|$, so $\tau(G) \ge |E(G)|/3$, i.e., $|E(G)| \le 3\,\tau(G)$. Therefore
   $$\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)| \le \tau(G) + 6\,\tau(G) = 7\,\tau(G).$$
   Moreover, for any feasible vector connectivity set $S$ of $(G^*, d_{G^*})$, Lemma 3 constructs in polynomial time a vertex cover $C$ of $G$ with $|C| \le |S| - 2|E(G)|$, whence
   $$|C| - \tau(G) \le (|S| - 2|E(G)|) - \tau(G) = |S| - (\tau(G) + 2|E(G)|) = |S| - \kappa(G^*, d_{G^*}).$$
   Thus $G \mapsto G^*$ is a polynomial-time $L$-reduction from Cubic Vertex Cover to `VecCon(r = d)` with parameters $\alpha = 7$ and $\beta = 1$. Since Cubic Vertex Cover is $\mathsf{APX}$-complete (Alimonti–Kann 2000), `VecCon(r = d)` is $\mathsf{APX}$-hard and admits no PTAS unless $\mathsf{P} = \mathsf{NP}$. $\blacksquare$

---

## 6. Exact Mechanical Verification (`verify.py`)

The companion script `verify.py` (zero floating-point arithmetic, self-checked by AST inspection; run via `.venv/bin/python -B -W error -u targets/cicalese-1412.2559-veccon-r-eq-d/verify.py`) independently verifies the reduction on $8$ diverse simple cubic graphs ($K_4$, triangular prism $Y_3$, $K_{3,3}$, cube $Q_3$, Wagner graph $V_8$, Petersen graph $P_{10}$, a bridged $10$-vertex cubic graph, and disconnected $K_4 \sqcup K_4$):
1. Simplicity, exact $|V^*| = n + 6m + mL$, $|E^*| = 18m + mL$, exact degrees of all $6$ vertex types, and exact neighborhood deficiency (plus minimality) of every triple $X_e, Z_e, Y_e$.
2. Feasibility of $S(C)$ for both optimal vertex covers $C$ and full $C = V(G)$ (exercising Subcases 5a, 5b, 5c), verified **both** by checking our explicit constructive fans path-by-path **and** by an independent vertex-capacitated Edmonds–Karp max-flow solver directly on $G^*$.
3. Exact hitting-set lower bound $\tau(G) + m$ across all $8$ graphs, direct max-flow verification of Lemma 2 cut obstructions (dropping any $p_e$, dropping $X_e/Z_e/Y_e$, and $18$ maximal suboptimal adversary sets on $K_4^*$), and $L$-reduction extraction $|C(S)| - \tau(G) \le |S| - \kappa(G^*, d_{G^*})$ with $\kappa \le 7\tau$.
