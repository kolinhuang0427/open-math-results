# Exact Minimum Size of Maximal Nontraceable Graphs for $n \in \{34, 35, 36, 37, 44, 45\}$

## Main Result

Let $g(p)$ denote the minimum number of edges of a simple, finite maximal nontraceable (MNT) graph of order $p$, as in Burger and Singleton (*DMTCS* 15:1, 2013, pp. 75–92; `doi:10.46298/dmtcs.627`). Confirming the suspicion stated in Section 5 (p. 92) for $6$ of the $8$ exceptional orders $K = \{34, 35, 36, 37, 44, 45, 52, 53\}$:

**Theorem 1.** *There exist simple, connected, cubic $xy$–MNT graphs $F_{32}, F_{34}, F_{42}$ of orders $32, 34$, and $42$, respectively, each with $x = 0$, $y = 1$, $xy \in E(F_n)$, and $N_{F_n}(0) \cap N_{F_n}(1) = \emptyset$. Consequently, $g(p) = \lceil (3p - 2)/2 \rceil$ for all $p \in \{34, 35, 36, 37, 44, 45\}$, namely:*
$$g(34) = 50, \qquad g(35) = 52, \qquad g(36) = 53, \qquad g(37) = 55, \qquad g(44) = 65, \qquad g(45) = 67.$$

*Non-claim.* This proof does **not** settle $p \in \{52, 53\}$ (nor the existence or non-existence of a cubic $xy$–MNT graph of order $50$ with disjoint neighborhoods $N(x) \cap N(y) = \emptyset$). Those two values of $K$ remain open.

## 1. Preliminaries and Published Theorems Used

All definitions follow Burger and Singleton (2013, Sections 1–3, pp. 75–81, 84):

1. **MNT and $xy$–MNT graphs (pp. 75–76).** A simple finite graph $G$ is *traceable* if it has a Hamilton path, and *maximal nontraceable* (*MNT*) if $G$ is not traceable and $G + e$ is traceable for every non-edge $e \in E(\overline{G})$. For distinct vertices $x, y \in V(F)$, a graph $F$ is *$xy$–traceable* if $F$ contains a Hamilton path with endvertices $x$ and $y$, and *$xy$–maximal nontraceable* (*$xy$–MNT*) if $F$ is not $xy$–traceable and $F + e$ is $xy$–traceable for every non-edge $e \in E(\overline{F})$. (Note that $F$ itself may be traceable or even Hamiltonian, as in Remark 3.6(b), p. 85.) By Lemma 3.1(a) (p. 79), every $xy$–MNT graph satisfies $xy \in E(F)$.
2. **Lower bound (Theorem 2.3, p. 76; originally Frick–Singleton, *E-JC* 12(1) R32, 2005).** If $G$ is an MNT graph of order $p \ge 10$, then
   $$e(G) \ge \frac{3p - 2}{2},$$
   and hence, because $e(G)$ is an integer, $g(p) \ge \lceil (3p - 2)/2 \rceil$.
3. **Lifting construction (Construction 1 and Theorem 3.4, p. 81).** Given an $xy$–MNT graph $F$ and complete graphs $H_x \cong K_a$, $H_y \cong K_b$ ($a, b \ge 1$) on pairwise disjoint vertex sets, let $[F, H_x, H_y]$ denote the graph formed by joining every vertex of $H_x$ to $x$ and every vertex of $H_y$ to $y$. **Theorem 3.4** states verbatim: *"Suppose $F$ is an $xy$–MNT graph and neither $x$ nor $y$ is a universal vertex of $F$. If $N_F(x) \cap N_F(y) = \emptyset$, then $G = [F, H_x, H_y]$ is MNT."* No triangle-free or girth assumption is required beyond $N_F(x) \cap N_F(y) = \emptyset$.

For any simple cubic graph $F$ of even order $n \ge 6$ with $x, y$ satisfying $N_F(x) \cap N_F(y) = \emptyset$, neither $x$ nor $y$ is universal (each has degree $3 < n - 1$), and $e(F) = 3n/2$:
- Taking $H_x \cong K_1$ and $H_y \cong K_1$ gives $G_1 = [F, K_1, K_1]$ of order $p = n + 2$ and size
  $$e(G_1) = \frac{3n}{2} + 2 = \frac{3(n+2) - 2}{2} = \left\lceil \frac{3p - 2}{2} \right\rceil,$$
  with degree multiset $(1, 1, 3^{n-2}, 4, 4)$.
- Taking $H_x \cong K_1$ and $H_y \cong K_2$ gives $G_2 = [F, K_1, K_2]$ of order $p = n + 3$ and size
  $$e(G_2) = \frac{3n}{2} + 4 = \frac{3(n+3) - 1}{2} = \left\lceil \frac{3p - 2}{2} \right\rceil$$
  (since $3(n+3) - 2 = 3n + 7$ is odd for even $n$), with degree multiset $(1, 2, 2, 3^{n-2}, 4, 5)$.

## 2. Two Elementary Lemmas Used in Verification

**Lemma 1 ($\mathbb{Z}_2$-involution reduction).** *Let $n$ be even and let $\sigma : \{0, \dots, n-1\} \to \{0, \dots, n-1\}$ be the fixed-point-free involution defined by $\sigma(2k) = 2k+1$ and $\sigma(2k+1) = 2k$. Suppose $F$ is a simple graph on $\{0, \dots, n-1\}$ invariant under $\sigma$ (meaning $uv \in E(F) \iff \sigma(u)\sigma(v) \in E(F)$). If $uv \notin E(F)$ and $P = (v_0, v_1, \dots, v_{n-1})$ is a Hamilton path from $0$ to $1$ in $F + uv$, then*
$$P' = (\sigma(v_{n-1}), \sigma(v_{n-2}), \dots, \sigma(v_0))$$
*is a Hamilton path from $0$ to $1$ in $F + \sigma(u)\sigma(v)$.*

*Proof.* Since $\sigma$ is a bijection swapping $0$ and $1$, $P'$ visits every vertex in $\{0, \dots, n-1\}$ exactly once, starts at $\sigma(v_{n-1}) = \sigma(1) = 0$, and ends at $\sigma(v_0) = \sigma(0) = 1$. For each $0 \le i < n - 1$, let $a = v_{n-1-i}$ and $b = v_{n-2-i}$. Since $P$ is a path in $F + uv$, either $ab \in E(F)$ — in which case $\sigma(a)\sigma(b) \in E(F)$ by $\sigma$-invariance — or $\{a, b\} = \{u, v\}$ — in which case $\{\sigma(a), \sigma(b)\} = \{\sigma(u), \sigma(v)\}$. In either case, consecutive vertices of $P'$ are adjacent in $F + \sigma(u)\sigma(v)$. $\square$

**Lemma 2 (Soundness and completeness of the exact DFS).** *Let $F$ be a simple graph on $n \ge 3$ vertices with distinct $x, y \in V(F)$. Consider the backtracking DFS `exact_xy_ham_path(adj, x, y)` in [`verify.py`](verify.py) (with no step limit and no heuristic cutoffs), which maintains the current path prefix $(v_0, \dots, v_{t-1})$ with $v_0 = x$, current endpoint $u = v_{t-1}$, visited set $V_{\mathrm{vis}} = \{v_0, \dots, v_{t-1}\}$, and unvisited set $U = V(F) \setminus V_{\mathrm{vis}}$. At $t = n - 1$, it accepts iff $uy \in E(F)$. At $t < n - 1$, it prunes only when at least one of the following holds, and if a unique vertex $v \in U \setminus \{y\}$ is marked `forced`, it branches only on $v$:*
1. *Some $v \in U \setminus \{y\}$ has fewer than $2$ neighbors in $U \cup \{u\}$.*
2. *Target $y$ has $0$ neighbors in $U \cup \{u\}$, or has exactly $1$ neighbor in $U \cup \{u\}$ and that neighbor is $u$.*
3. *Two distinct vertices $v_1, v_2 \in U \setminus \{y\}$ each have exactly $2$ neighbors in $U \cup \{u\}$, one of which is $u$.*
4. *Some vertex of $U$ is unreachable from $u$ in the induced subgraph $F[U \cup \{u\}]$.*

*Then the DFS returns a witness tuple iff $F$ has a Hamilton path from $x$ to $y$; in particular, returning `None` proves $F$ is $xy$–nontraceable.*

*Proof.* Every returned tuple is formed by extending a simple prefix starting at $x$ by unvisited adjacent vertices and closing with $y$ at length $n - 1$, so soundness is immediate. For completeness, suppose the prefix extends to a Hamilton path $Q = (v_0, \dots, v_{t-1}, v_t, \dots, v_{n-1})$ with $v_0 = x$, $v_{n-1} = y$, and $\{v_t, \dots, v_{n-1}\} = U$. Because $t < n - 1$, $v_t \ne y$.
- Each $v \in U \setminus \{y\}$ is an internal vertex of $Q$, so its predecessor and successor in $Q$ are two distinct vertices in $(U \cup \{u\}) \setminus \{v\}$; hence (1) cannot hold.
- Target $y = v_{n-1}$ has predecessor $v_{n-2} \in U \setminus \{u\}$ (since $n - 2 \ge t > t - 1$), so $y$ has at least one neighbor in $U \setminus \{u\}$, and (2) cannot hold.
- If $v \in U \setminus \{y\}$ has exactly $2$ neighbors in $U \cup \{u\}$ and one of them is $u$, then both neighbors must be used by $Q$ as the predecessor and successor of $v$; thus $u$ and $v$ must be consecutive in $Q$, forcing $v = v_t$. Therefore at most one such vertex exists (ruling out (3)), and branching exclusively on it preserves $Q$.
- Finally, $(v_{t-1}, v_t, \dots, v_{n-1})$ is a walk in $F[U \cup \{u\}]$ from $u$ visiting every vertex of $U$, so (4) cannot hold.

Since the DFS explores all remaining choices in $U \setminus \{y\}$ adjacent to $u$ and terminates (each recursive call strictly increases $|V_{\mathrm{vis}}|$ up to $n$), returning `None` proves that no $x$–$y$ Hamilton path exists. $\square$

## 3. Explicit Cubic $xy$–MNT Witnesses $F_{32}$, $F_{34}$, $F_{42}$

Each graph below has vertex set $\{0, \dots, n-1\}$, distinguished edge $xy = 01$, and $\mathbb{Z}_2$-symmetry under $\sigma(2k) = 2k+1$, $\sigma(2k+1) = 2k$. Full explicit $0$–$1$ Hamilton path witnesses for every $\mathbb{Z}_2$-orbit representative of $E(\overline{F_n})$ are embedded as plain integer tuples in [`verify.py`](verify.py).

### 3.1 Witness $F_{32}$ ($n = 32$, $e = 48$, triangle-free, $448$ non-edges in $229$ $\mathbb{Z}_2$-orbits)

Here $N_{F_{32}}(0) = \{1, 13, 24\}$ and $N_{F_{32}}(1) = \{0, 12, 25\}$, so $N_{F_{32}}(0) \cap N_{F_{32}}(1) = \emptyset$. Moreover $F_{32}$ has $0$ triangles.

| Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors |
|---:|---|---:|---|---:|---|---:|---|
| 0 | 1, 13, 24 | 8 | 5, 9, 29 | 16 | 6, 11, 28 | 24 | 0, 18, 25 |
| 1 | 0, 12, 25 | 9 | 4, 8, 28 | 17 | 7, 10, 29 | 25 | 1, 19, 24 |
| 2 | 19, 26, 31 | 10 | 17, 23, 27 | 18 | 3, 23, 24 | 26 | 2, 11, 13 |
| 3 | 18, 27, 30 | 11 | 16, 22, 26 | 19 | 2, 22, 25 | 27 | 3, 10, 12 |
| 4 | 7, 9, 15 | 12 | 1, 13, 27 | 20 | 15, 23, 30 | 28 | 9, 16, 31 |
| 5 | 6, 8, 14 | 13 | 0, 12, 26 | 21 | 14, 22, 31 | 29 | 8, 17, 30 |
| 6 | 5, 7, 16 | 14 | 5, 15, 21 | 22 | 11, 19, 21 | 30 | 3, 20, 29 |
| 7 | 4, 6, 17 | 15 | 4, 14, 20 | 23 | 10, 18, 20 | 31 | 2, 21, 28 |

### 3.2 Witness $F_{34}$ ($n = 34$, $e = 51$, $2$ triangles, $510$ non-edges in $263$ $\mathbb{Z}_2$-orbits)

Here $N_{F_{34}}(0) = \{1, 3, 11\}$ and $N_{F_{34}}(1) = \{0, 2, 10\}$, so $N_{F_{34}}(0) \cap N_{F_{34}}(1) = \emptyset$. The only two triangles are $(0, 3, 11)$ and $(1, 2, 10)$, which are permitted by Theorem 3.4.

| Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors |
|---:|---|---:|---|---:|---|---:|---|
| 0 | 1, 3, 11 | 9 | 4, 15, 31 | 18 | 5, 10, 25 | 27 | 4, 6, 16 |
| 1 | 0, 2, 10 | 10 | 1, 2, 18 | 19 | 4, 11, 24 | 28 | 7, 22, 30 |
| 2 | 1, 10, 23 | 11 | 0, 3, 19 | 20 | 7, 12, 33 | 29 | 6, 23, 31 |
| 3 | 0, 11, 22 | 12 | 14, 20, 30 | 21 | 6, 13, 32 | 30 | 8, 12, 28 |
| 4 | 9, 19, 27 | 13 | 15, 21, 31 | 22 | 3, 28, 32 | 31 | 9, 13, 29 |
| 5 | 8, 18, 26 | 14 | 8, 12, 17 | 23 | 2, 29, 33 | 32 | 21, 22, 24 |
| 6 | 21, 27, 29 | 15 | 9, 13, 16 | 24 | 17, 19, 32 | 33 | 20, 23, 25 |
| 7 | 20, 26, 28 | 16 | 15, 25, 27 | 25 | 16, 18, 33 | | |
| 8 | 5, 14, 30 | 17 | 14, 24, 26 | 26 | 5, 7, 17 | | |

### 3.3 Witness $F_{42}$ ($n = 42$, $e = 63$, $2$ triangles, $798$ non-edges in $409$ $\mathbb{Z}_2$-orbits)

Here $N_{F_{42}}(0) = \{1, 18, 22\}$ and $N_{F_{42}}(1) = \{0, 19, 23\}$, so $N_{F_{42}}(0) \cap N_{F_{42}}(1) = \emptyset$. The only two triangles are $(0, 18, 22)$ and $(1, 19, 23)$, which are permitted by Theorem 3.4.

| Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors | Vertex | Neighbors |
|---:|---|---:|---|---:|---|---:|---|
| 0 | 1, 18, 22 | 11 | 8, 32, 37 | 22 | 0, 18, 25 | 33 | 6, 10, 14 |
| 1 | 0, 19, 23 | 12 | 6, 16, 40 | 23 | 1, 19, 24 | 34 | 2, 8, 38 |
| 2 | 14, 28, 34 | 13 | 7, 17, 41 | 24 | 4, 23, 31 | 35 | 3, 9, 39 |
| 3 | 15, 29, 35 | 14 | 2, 31, 33 | 25 | 5, 22, 30 | 36 | 10, 18, 21 |
| 4 | 6, 24, 28 | 15 | 3, 30, 32 | 26 | 16, 29, 30 | 37 | 11, 19, 20 |
| 5 | 7, 25, 29 | 16 | 12, 26, 38 | 27 | 17, 28, 31 | 38 | 16, 20, 34 |
| 6 | 4, 12, 33 | 17 | 13, 27, 39 | 28 | 2, 4, 27 | 39 | 17, 21, 35 |
| 7 | 5, 13, 32 | 18 | 0, 22, 36 | 29 | 3, 5, 26 | 40 | 9, 12, 21 |
| 8 | 11, 34, 41 | 19 | 1, 23, 37 | 30 | 15, 25, 26 | 41 | 8, 13, 20 |
| 9 | 10, 35, 40 | 20 | 37, 38, 41 | 31 | 14, 24, 27 | | |
| 10 | 9, 33, 36 | 21 | 36, 39, 40 | 32 | 7, 11, 15 | | |

## 4. Proof of Theorem 1 and Exact Verification Receipt

Running the standalone pure-integer script [`verify.py`](verify.py) (SHA-256 `766ec2d7e8951992333783f168cad72560ca8f54a42fe31c2be225e6a946af30`, `1406` lines, `121103` bytes, `42568` AST nodes) checks every required condition deterministically with zero external libraries, zero division or exponentiation, zero floats, and `signal.alarm(30)`:

1. **Self-audit & sanity check:** `ast_self_audit()` verifies imports are strictly a subset of `{ast, signal, sys}`, zero `ImportFrom`/aliases, zero `/`, `//`, `**`, float/complex constants, or banned builtins/randomness, exactly one `open(__file__)` call, and `signal.alarm(30)`. As a sanity check against Burger–Singleton Remark 3.5(e) (p. 84), the exact DFS verifies all $15/15$ edges of the Petersen graph $F_{10}$ are $xy$–MNT with disjoint neighborhoods.
2. **Structural properties:** For each $n \in \{32, 34, 42\}$, `verify.py` confirms $F_n$ is simple, undirected, $3$-regular ($2e(F_n) = 3n$), connected, $\sigma$-invariant, contains edge $01$, satisfies $N_{F_n}(0) \cap N_{F_n}(1) = \emptyset$ and $\deg(0) = \deg(1) = 3 < n - 1$, and has triangle count $0$ ($F_{32}$), $2$ ($F_{34}$), $2$ ($F_{42}$).
3. **Exact $0$–$1$-nontraceability:** By Lemma 2, `exact_xy_ham_path(adj, 0, 1)` returning `None` proves each $F_n$ is $01$–nontraceable (visiting `4202` nodes for $F_{32}$, `1891` for $F_{34}$, and `11353` for $F_{42}$). As a negative control, the exact same DFS succeeds in finding valid $0$–$1$ Hamilton paths when each of the first three non-edges is added to $F_n$.
4. **Full non-edge coverage:** For each $n \in \{32, 34, 42\}$, `verify.py` checks every embedded orbit representative $(u, v)$ and its explicit $0$–$1$ Hamilton path $P$ in $F_n + uv$, and by Lemma 1 checks the reversed $\sigma$-image path $P'$ in $F_n + \sigma(u)\sigma(v)$. It asserts exact coverage of all $n(n-1)/2 - 3n/2$ non-edges: $448$ ($229$ orbits, $10$ $\sigma$-fixed non-edges) for $F_{32}$, $510$ ($263$ orbits, $16$ $\sigma$-fixed) for $F_{34}$, and $798$ ($409$ orbits, $20$ $\sigma$-fixed) for $F_{42}$.
5. **Theorem 3.4 lifts:** For each $F_n$ and $h_y \in \{1, 2\}$, `verify.py` explicitly constructs $[F_n, K_1, K_{h_y}]$, checks simplicity, connectedness, exact vertex/edge counts, exact degree multisets $(1, 1, 3^{n-2}, 4, 4)$ and $(1, 2, 2, 3^{n-2}, 4, 5)$, and $2e(G) - (3|V(G)| - 2) \in \{0, 1\}$.

Therefore, by Theorem 3.4, all six lifted graphs are MNT and achieve the Theorem 2.3 lower bound $\lceil (3p - 2)/2 \rceil$:
- $[F_{32}, K_1, K_1]$ and $[F_{32}, K_1, K_2]$ prove $g(34) = 50$ and $g(35) = 52$.
- $[F_{34}, K_1, K_1]$ and $[F_{34}, K_1, K_2]$ prove $g(36) = 53$ and $g(37) = 55$.
- $[F_{42}, K_1, K_1]$ and $[F_{42}, K_1, K_2]$ prove $g(44) = 65$ and $g(45) = 67$. $\square$

### Exact Verifier Run Receipt

Command: `.venv/bin/python -u -B -W error verify.py` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
- `RC = [0, 0]`, `DET = True`, elapsed `0.256 s` / `0.258 s`.
- Raw stdout:
```text
AST_SELF_AUDIT=PASS imports=ast,signal,sys nodes=42568 div=0 fdiv=0 pow=0
SANITY_PETERSEN=PASS edges=15 all_xy_mnt=True
WITNESS_32=PASS e=48 tris=0 nontr_nodes=4202 orbits=229 nonedges=448 lifts=(34:50,35:52)
WITNESS_34=PASS e=51 tris=2 nontr_nodes=1891 orbits=263 nonedges=510 lifts=(36:53,37:55)
WITNESS_42=PASS e=63 tris=2 nontr_nodes=11353 orbits=409 nonedges=798 lifts=(44:65,45:67)
ALL_CHECKS_PASSED
```
