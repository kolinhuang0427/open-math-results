# Proof: Every 3-Edge-Connected 4-Regular Loopless Graph on at Most 42 Vertices Is 3PM-Admissible

This note proves an improvement of Theorem 3.2 (p. 5) of Hao Lin and Xiumei Wang, *Three matching intersection property for matching covered graphs*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. 19:3, 2017, #16, pp. 1–7 (`doi:10.23638/dmtcs-19-3-16`, `arXiv:1611.09531v4`), answering the second bullet of §4 (*Concluding remarks*, p. 7) affirmatively by raising the bound from $n \le 18$ to $n \le 42$.

## Statement

**Theorem.** Let $G = (V, E)$ be a finite, loopless, 3-edge-connected, 4-regular graph (parallel edges allowed) on an even number $n = |V|$ of vertices with $n \le 42$. Then $G$ is matching covered and admits three pairwise distinct perfect matchings $M_1, M_2, M_3$ of $G$ such that
$$M_1 \cap M_2 \cap M_3 = \emptyset.$$

In particular, every 3-connected 4-regular simple graph on an even number $n \le 42$ of vertices is 3PM-admissible (since every 3-connected graph is 3-edge-connected by Whitney's inequality).

## Proof

For any subset $X \subseteq V$, let $\delta(X)$ denote the set of edges in $E$ with exactly one endpoint in $X$, and for a vertex $v \in V$ write $\delta(v) := \delta(\{v\})$. Since $G$ is loopless and 4-regular, $|\delta(v)| = 4$ for every $v \in V$, and $|E| = \frac{1}{2}\sum_{v \in V} |\delta(v)| = 2n$. Since $G$ is 3-edge-connected, $G$ is connected and $|\delta(X)| \ge 3$ for every nonempty proper subset $X \subsetneq V$. Because $n$ is even and $G$ is loopless and 4-regular, we have $n \ge 2$ (and in fact $n \ge 6$ if $G$ is simple).

### Case 1: $G$ is bipartite

Let $(U, W)$ be a bipartition of $G$. Counting edges between $U$ and $W$ gives $4|U| = 4|W|$, so $|U| = |W|$. Every $r$-regular bipartite loopless graph ($r \ge 1$) contains a perfect matching by Hall's marriage theorem: for any $S \subseteq U$, the number of edges leaving $S$ is $r|S|$, and each vertex in $N(S) \subseteq W$ receives at most $r$ of them, so $r|N(S)| \ge r|S|$ and hence $|N(S)| \ge |S|$.

Removing a perfect matching from a 4-regular bipartite graph leaves a 3-regular bipartite graph, and repeating four times partitions $E$ into four pairwise disjoint perfect matchings $M_1, M_2, M_3, M_4$. Thus every edge lies in a perfect matching (so $G$ is matching covered), and $M_1, M_2, M_3$ are pairwise distinct with $M_1 \cap M_2 \cap M_3 = \emptyset$. *(This holds for every even $n \ge 2$, without the restriction $n \le 42$.)*

### Case 2: $G$ is non-bipartite

Since $G$ is non-bipartite and loopless, $G$ contains an odd cycle of length at least $3$, so $n \ge 3$; as $n$ is even, we have $n \ge 4$.

#### Step 1: $\frac{1}{4}\mathbf{1}_E$ lies in the perfect matching polytope $\mathcal{P}(G)$

For every nonempty proper subset $X \subsetneq V$, summing degrees inside $X$ yields
$$4|X| = \sum_{v \in X} |\delta(v)| = 2|E(G[X])| + |\delta(X)|,$$
where $E(G[X])$ is the set of edges with both endpoints in $X$. Hence $|\delta(X)|$ is even. Combined with 3-edge-connectivity ($|\delta(X)| \ge 3$), this forces
$$|\delta(X)| \ge 4 \qquad \text{for every } \emptyset \neq X \subsetneq V.$$

Let $\mathcal{P}(G) = \operatorname{conv}\{\mathbf{1}_M : M \text{ is a perfect matching of } G\} \subseteq \mathbb{R}^E$ be the perfect matching polytope of $G$. Define $\mathbf{x} \in \mathbb{R}^E$ by $x_e = \frac{1}{4}$ for every $e \in E$. Then:
1. $x_e = \frac{1}{4} \ge 0$ for all $e \in E$;
2. $\sum_{e \in \delta(v)} x_e = 4 \cdot \frac{1}{4} = 1$ for all $v \in V$;
3. for every odd-cardinality subset $X \subseteq V$ with $|X| \ge 3$, since $n$ is even we have $X \subsetneq V$ and $X \neq \emptyset$, so $\sum_{e \in \delta(X)} x_e = \frac{|\delta(X)|}{4} \ge \frac{4}{4} = 1$.

By Edmonds' perfect matching polytope theorem (J. Edmonds, *Maximum matching and a polyhedron with 0,1-vertices*, J. Res. Nat. Bur. Standards **69B** (1965), 125–130; the characterization holds for all finite loopless graphs, including multigraphs), we conclude that $\mathbf{x} = \frac{1}{4}\mathbf{1}_E \in \mathcal{P}(G)$.

#### Step 2: Dimension bound and Carathéodory decomposition

Let $B \in \{0, 1\}^{V \times E}$ be the vertex–edge incidence matrix of $G$, defined by $B_{v,e} = 1$ if $v$ is incident with $e$ and $0$ otherwise. Because $G$ is loopless, each column of $B$ has exactly two $1$s.

We claim that $\mathrm{rank}(B) = n$. Suppose $\mathbf{y} \in \mathbb{R}^V$ satisfies $\mathbf{y}^{\mathsf{T}} B = \mathbf{0}^{\mathsf{T}}$. Then for every edge $e \in E$ with endpoints $u, v$, we have $y_u + y_v = 0$, i.e., $y_v = -y_u$. Since $G$ is non-bipartite, $G$ contains an odd cycle $v_0, v_1, \dots, v_{2r}, v_0$ ($r \ge 1$). Traversing this cycle gives $y_{v_0} = (-1)^{2r+1} y_{v_0} = -y_{v_0}$, hence $y_{v_0} = 0$. Since $G$ is connected, traversing paths from $v_0$ to any $v \in V$ gives $y_v = 0$ for all $v \in V$. Therefore $\mathbf{y} = \mathbf{0}$, so the rows of $B$ are linearly independent and $\mathrm{rank}(B) = n$.

Every vector $\mathbf{z} \in \mathcal{P}(G)$ satisfies $B\mathbf{z} = \mathbf{1}_V$, so $\mathcal{P}(G)$ is contained in the affine subspace $\mathcal{A} = \{\mathbf{z} \in \mathbb{R}^E : B\mathbf{z} = \mathbf{1}_V\}$, which has dimension
$$\dim(\mathcal{A}) = |E| - \mathrm{rank}(B) = 2n - n = n.$$

By Carathéodory's theorem (applied in $\mathcal{A}$), since $\frac{1}{4}\mathbf{1}_E \in \mathcal{P}(G) = \operatorname{conv}\{\mathbf{1}_M\}$, there exist perfect matchings $M_1, \dots, M_t$ of $G$ and positive reals $\lambda_1, \dots, \lambda_t > 0$ such that
$$t \le n + 1, \qquad \sum_{i=1}^t \lambda_i = 1, \qquad \frac{1}{4}\mathbf{1}_E = \sum_{i=1}^t \lambda_i \mathbf{1}_{M_i}. \tag{1}$$
By combining any duplicate matchings (summing their weights) and discarding any zero-weight terms (which cannot increase $t$), we ensure that $M_1, \dots, M_t$ are pairwise distinct and $\lambda_i > 0$ for all $i \in \{1, \dots, t\}$. Note that since $\lambda_i > 0$ for all $i$ and $\sum_{i : e \in M_i} \lambda_i = \frac{1}{4} > 0$, every edge $e \in E$ lies in at least one $M_i$, so $G$ is matching covered.

#### Step 3: Weight bounds

For each $i \in \{1, \dots, t\}$, the perfect matching $M_i$ has size $|M_i| = n/2 \ge 2$, so we may pick an edge $e \in M_i$. By (1) and positivity of the weights,
$$\lambda_i \le \sum_{j : e \in M_j} \lambda_j = \frac{1}{4}.$$
Summing over $i = 1, \dots, t$ gives $1 = \sum_{i=1}^t \lambda_i \le t/4$, so $t \ge 4$.

Relabeling $M_1, \dots, M_t$ so that $\lambda_1 = \max_{1 \le i \le t} \lambda_i$, we have $1 = \sum_{i=1}^t \lambda_i \le t \lambda_1 \le (n+1)\lambda_1$, and therefore
$$\frac{1}{n + 1} \le \lambda_1 \le \frac{1}{4}. \tag{2}$$

#### Step 4: Residual distribution

Since $\lambda_1 \le \frac{1}{4}$, we have $1 - \lambda_1 \ge \frac{3}{4} > 0$. Define
$$\lambda'_i := \frac{\lambda_i}{1 - \lambda_1} > 0 \qquad (i = 2, \dots, t).$$
Then $\sum_{i=2}^t \lambda'_i = 1$. For every edge $e \in M_1$, equation (1) yields
$$\sum_{i=2}^t \lambda'_i \mathbf{1}_{e \in M_i} = \frac{\bigl(\sum_{i=1}^t \lambda_i \mathbf{1}_{e \in M_i}\bigr) - \lambda_1}{1 - \lambda_1} = \frac{\frac{1}{4} - \lambda_1}{1 - \lambda_1} = 1 - \frac{3}{4(1 - \lambda_1)}.$$
By (2), $\lambda_1 \ge \frac{1}{n+1}$, so $1 - \lambda_1 \le \frac{n}{n+1}$, which implies $\frac{3}{4(1 - \lambda_1)} \ge \frac{3(n+1)}{4n}$. Hence, for every edge $e \in M_1$,
$$\sum_{i=2}^t \lambda'_i \mathbf{1}_{e \in M_i} \le 1 - \frac{3(n+1)}{4n} = \frac{n - 3}{4n}. \tag{3}$$

#### Step 5: Selecting $M_2$

Summing (3) over all $|M_1| = n/2$ edges of $M_1$ yields
$$\sum_{i=2}^t \lambda'_i |M_1 \cap M_i| = \sum_{e \in M_1} \sum_{i=2}^t \lambda'_i \mathbf{1}_{e \in M_i} \le \frac{n}{2} \cdot \frac{n - 3}{4n} = \frac{n - 3}{8}.$$
Since $n \le 42$, we have $\frac{n - 3}{8} \le \frac{39}{8} < 5$. Because $\lambda'_2, \dots, \lambda'_t > 0$ sum to $1$, not every term $|M_1 \cap M_i|$ ($2 \le i \le t$) can be at least $5$. Hence there exists $j \in \{2, \dots, t\}$ such that $|M_1 \cap M_j| < 5$; since $|M_1 \cap M_j|$ is an integer, $|M_1 \cap M_j| \le 4$.

Set $S := M_1 \cap M_j$ (so $0 \le |S| \le 4$).

#### Step 6: Selecting $M_3$

- **Subcase 6a: $S = \emptyset$.** Since $t \ge 4$, the set $\{2, \dots, t\} \setminus \{j\}$ is nonempty. Choose any $k \in \{2, \dots, t\} \setminus \{j\}$. Then $M_1, M_j, M_k$ are pairwise distinct perfect matchings of $G$ and $M_1 \cap M_j \cap M_k = S \cap M_k = \emptyset$.
- **Subcase 6b: $1 \le |S| \le 4$.** Because $S \subseteq M_1$, summing (3) over all $e \in S$ yields
  $$\sum_{i=2}^t \lambda'_i |S \cap M_i| = \sum_{e \in S} \sum_{i=2}^t \lambda'_i \mathbf{1}_{e \in M_i} \le |S| \cdot \frac{n - 3}{4n} \le 4 \cdot \frac{n - 3}{4n} = \frac{n - 3}{n} < 1.$$
  Because $\lambda'_2, \dots, \lambda'_t > 0$ sum to $1$, there exists $k \in \{2, \dots, t\}$ such that $|S \cap M_k| < 1$. As $|S \cap M_k|$ is a nonnegative integer, $|S \cap M_k| = 0$, i.e., $M_1 \cap M_j \cap M_k = \emptyset$. Moreover, $k \ge 2$ implies $M_k \neq M_1$, and since $S \neq \emptyset$ satisfies $S \cap M_j = S \neq \emptyset$ while $S \cap M_k = \emptyset$, we also have $k \neq j$, so $M_k \neq M_j$. Thus $M_1, M_j, M_k$ are pairwise distinct.

In both cases, $G$ is matching covered and admits three pairwise distinct perfect matchings with empty triple intersection. $\blacksquare$

## Verification

See [verify.py](verify.py) for pure-integer exact verification (zero floats, zero `Fraction`/`Decimal`, zero division operators) of:
1. All proof inequalities across every even $n \in \{4, 6, \dots, 42\}$ (plus confirming $n = 44$ is the exact point where $(n - 3)/8 < 5$ fails) and across boundary/interior rational values of $\lambda_1 \in [\frac{1}{n+1}, \frac{1}{4}]$;
2. The incidence-matrix rank lemma ($\mathrm{rank}(B) = n$ over $\mathbb{Q}$), 3-edge-connectivity, 4-regularity, non-bipartiteness, and explicit 3PM-admissibility witnesses on concrete test graphs: $K_{2,2,2}$ ($n = 6$), $C_8(1, 2)$ ($n = 8$), $C_{10}(1, 2)$ ($n = 10$), the 16-vertex graph of Lin–Wang Fig. 5 (where $G - M_1$ has no perfect matching), a 20-vertex 3-connected 4-regular simple graph in the first case beyond Theorem 3.2 (where $G - M_1$ has no perfect matching), and a 4-vertex loopless non-bipartite 4-regular 3-edge-connected multigraph.

## Scope and Non-Claims

- This proof settles the second bullet of §4 (*Concluding remarks*, p. 7) of Lin–Wang (*DMTCS* 19:3, 2017, #16) by improving the upper bound in Theorem 3.2 from $n \le 18$ to $n \le 42$ (and generalizing from 3-connected simple graphs to 3-edge-connected loopless multigraphs, with pairwise distinct matchings).
- It does **not** prove 3PM-admissibility for 3-connected 4-regular graphs with $n \ge 44$ vertices.
- It does **not** address the first bullet of §4 (polyhedral graphs), the third bullet of §4 (3-connected graphs with independent perfect matching polytope), or the Fan–Raspaud conjecture for bridgeless cubic graphs.
- Classical external results invoked: Hall's marriage theorem (1935), Edmonds' perfect matching polytope theorem (1965), and Carathéodory's theorem (1907).
