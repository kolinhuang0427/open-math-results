# $\mathsf{NP}$-Completeness of Fixed-$b$ Digraph Bandwidth for Every $b \ge 2$

**Target:** `jain-fsttcs2019.18-digraph-bandwidth`  
**Primary Source:** Pallavi Jain, Lawqueen Kanesh, William Lochet, Saket Saurabh, and Roohani Sharma, *Exact and Approximate Digraph Bandwidth*, 39th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (*FSTTCS 2019*), *LIPIcs* **150**, Article 18, pp. 18:1–18:15, `doi:10.4230/LIPIcs.FSTTCS.2019.18`.

---

## 1. Problem Statement and Scope

### Exact Definitions (`LIPIcs.FSTTCS.2019.18`, §1–§2, pp. 18:2, 18:6)

Let $D = (V, E)$ be a directed graph on $n = |V|$ vertices (with no self-loops). An *ordering* of $D$ is a bijection $\sigma : V(D) \to [n] := \{1, 2, \dots, n\}$. Given an ordering $\sigma$, an arc $(u, v) \in E(D)$ is *forward* in $\sigma$ if $\sigma(u) < \sigma(v)$ and *backward* otherwise. For an integer $b \ge 0$, $\sigma$ is a **$b$-ordering** of $D$ if every forward arc $(u, v) \in E(D)$ satisfies $\sigma(v) - \sigma(u) \le b$. Equivalently (since backward arcs satisfy $\sigma(v) - \sigma(u) < 0 \le b$),
$$\sigma \text{ is a } b\text{-ordering of } D \iff \sigma(v) - \sigma(u) \le b \quad \text{for every } (u, v) \in E(D).$$
The *digraph bandwidth* of $D$, denoted $\mathrm{dbw}(D)$, is the minimum integer $b \ge 0$ for which $D$ admits a $b$-ordering. For each fixed integer $b \ge 0$, the decision problem **$b$-Digraph Bandwidth** asks, given a digraph $D$, whether $\mathrm{dbw}(D) \le b$ (i.e., whether $D$ admits a $b$-ordering).

An *oriented graph* is a simple digraph with no self-loops and no antiparallel arcs (i.e., at most one of $(u, v)$ and $(v, u)$ belongs to $E(D)$ for every pair $u, v$).

### Open Question Settled (`LIPIcs.FSTTCS.2019.18`, §7 Conclusion, p. 18:13)

> *"Another interesting question is the complexity of the Digraph Bandwidth problem, when $b$ is fixed. Recall that, in the undirected case, Bandwidth can be solved in time $O(n^{b+1})$ [26]. When $b = 0$, the problem is equivalent to checking if the input is a dag, which can be done in linear time. For $b = 1$, we are able to design an $O(n^2)$ time algorithm. For $b = 2$, the problem seems to be extremely complex, and in fact, we will be surprised if the problem turns out to be polynomial time solvable. Overall, finding the complexity of Digraph Bandwidth, for a fixed $b \ge 2$, is an interesting open problem."*

**Scope disclosure:** Section 7 of `LIPIcs.FSTTCS.2019.18` also asks a separate exponential-time question: *"Does Digraph Bandwidth admit an algorithm with running time $2^{O(n)}$ on general digraphs?"* (when $b$ is part of the input). That $2^{O(n)}$ question is **not** addressed here and remains open. This document completely settles the fixed-$b$ complexity problem for **every** fixed integer $b \ge 2$.

---

## 2. Main Theorem

**Theorem 1.** *For every fixed integer $b \ge 2$, $b$-Digraph Bandwidth is $\mathsf{NP}$-complete, even when restricted to strongly connected oriented graphs.*

**Corollary 2 (Complete Fixed-$b$ Dichotomy).** *Assuming $\mathsf{P} \neq \mathsf{NP}$, $b$-Digraph Bandwidth is solvable in polynomial time for $b \in \{0, 1\}$ (in $O(|V| + |E|)$ time for $b = 0$ via acyclicity testing and $O(|V|^2)$ time for $b = 1$, as noted in `LIPIcs.FSTTCS.2019.18`, §7) and is $\mathsf{NP}$-complete for every fixed integer $b \ge 2$, even on strongly connected oriented graphs.*

*(Remark on the sharp transition at $b = 2$: In our reduction below, each bin spine of length $B'$ creates $(b - 1) B'$ interior slots between consecutive spine vertices, and item cycles require forward step capacity at least $2$ to step across spine vertices. Both mechanisms vanish at $b = 1$, reflecting the sharp transition from polynomial-time solvability at $b = 1$ to $\mathsf{NP}$-completeness at $b = 2$ — in stark contrast to undirected Bandwidth, which is solvable in $O(n^{b+1})$ time for every fixed $b$ by Saxe's algorithm.)*

---

## 3. Preliminary Rigidity Lemma: Circulant Regular Tournaments

For any integer $b \ge 1$, let $T_{2b+1}$ denote the **circulant regular tournament** on $2b + 1$ vertices $\{w_0, w_1, \dots, w_{2b}\}$ with arc set
$$E(T_{2b+1}) := \bigl\{\,(w_r,\, w_{(r+s) \bmod (2b+1)}) : 0 \le r \le 2b,\; 1 \le s \le b\,\bigr\}.$$
For every pair of distinct indices $r, r' \in \{0, \dots, 2b\}$, the nonzero residue $d := (r' - r) \bmod (2b+1) \in \{1, \dots, 2b\}$ and its complement $(r - r') \bmod (2b+1) = 2b + 1 - d$ satisfy that **exactly one** lies in $\{1, \dots, b\}$. Thus $T_{2b+1}$ is a tournament (an oriented graph with no self-loops and no antiparallel arcs) in which every vertex has out-degree $b$ and in-degree $b$. It is also strongly connected, as it contains the directed Hamiltonian cycle $w_0 \to w_1 \to \dots \to w_{2b} \to w_0$.

**Lemma 1 (Exact Rigidity of $T_{2b+1}$).** *Let $b \ge 1$ be an integer, let $D$ be any digraph on $n$ vertices containing a subgraph $T$ isomorphic to $T_{2b+1}$ on vertices $w_0, \dots, w_{2b}$, and let $\sigma : V(D) \to [n]$ be any $b$-ordering of $D$. Then there exist integers $p \in [1, n - 2b]$ and $c \in \{0, 1, \dots, 2b\}$ such that*
$$\sigma\bigl(w_{(c+r) \bmod (2b+1)}\bigr) = p + r \qquad \text{for every } r \in \{0, 1, \dots, 2b\}.$$
*In particular, $\sigma(V(T)) = [p, p + 2b]$ is a contiguous block of $2b + 1$ consecutive integers (no vertex of $V(D) \setminus V(T)$ can be placed between two vertices of $T$).*

*Proof.* Let $c \in \{0, \dots, 2b\}$ be the unique index minimizing $\sigma(w_c)$, and set $p := \sigma(w_c)$. Because the cyclic shift $w_r \mapsto w_{(r+1) \bmod (2b+1)}$ is an automorphism of $T$, by relabeling $w'_r := w_{(c+r) \bmod (2b+1)}$ we may assume without loss of generality that $c = 0$, so that $\sigma(w_0) = p < \sigma(w_r)$ for all $r \in \{1, \dots, 2b\}$.

1. **Positions of $A := \{w_1, \dots, w_b\}$.** Every $x \in [b]$ satisfies $(w_0, w_x) \in E(T) \subseteq E(D)$ and $\sigma(w_x) > p = \sigma(w_0)$. Since $\sigma$ is a $b$-ordering, $p + 1 \le \sigma(w_x) \le p + b$ for every $x \in [b]$. Because $\sigma$ is injective and $|A| = b = |[p+1, p+b]|$, we have $\sigma(A) = [p + 1, p + b]$. Hence there is a bijection $\pi : [b] \to [b]$ such that
   $$\sigma(w_x) = p + \pi(x) \qquad \text{for all } x \in [b].$$

2. **Positions of $U := \{w_{b+1}, \dots, w_{2b}\}$.** Since $\sigma(w_0) = p$, $\sigma(A) = [p+1, p+b]$, and $\sigma$ is injective, every vertex $u \in U$ satisfies $\sigma(u) \ge p + b + 1$.

3. **Forcing $\pi = \mathrm{id}$.** Fix any $x \in [b]$. The out-neighbors of $w_x$ in $T$ are $\{w_{(x+s) \bmod (2b+1)} : 1 \le s \le b\}$. Because $1 \le x \le b$ and $1 \le s \le b$, we have $2 \le x + s \le 2b$, so no wrap-around modulo $2b + 1$ occurs. Therefore the out-neighbors of $w_x$ lying in $U$ are precisely
   $$U_x := N^+_T(w_x) \cap U = \{w_{b+1}, w_{b+2}, \dots, w_{b+x}\}, \qquad |U_x| = x.$$
   For every $u \in U_x$, the arc $(w_x, u) \in E(D)$ forces $\sigma(u) \le \sigma(w_x) + b = p + b + \pi(x)$. Combined with $\sigma(u) \ge p + b + 1$, the restriction of $\sigma$ to $U_x$ is an injection
   $$\sigma|_{U_x} : U_x \hookrightarrow [p + b + 1,\; p + b + \pi(x)].$$
   Comparing cardinalities yields $x = |U_x| \le \pi(x)$ for every $x \in [b]$. Since $\pi$ is a bijection on $[b]$,
   $$\sum_{x=1}^b \bigl(\pi(x) - x\bigr) = \sum_{x=1}^b \pi(x) - \sum_{x=1}^b x = 0.$$
   As every summand $\pi(x) - x$ is non-negative, we conclude $\pi(x) = x$ for every $x \in [b]$; that is, $\sigma(w_x) = p + x$ for all $x \in [b]$.

4. **Determining $\sigma$ on $U$.** Substituting $\pi(x) = x$ back into Step 3 gives $\sigma(U_x) \subseteq [p + b + 1, p + b + x]$ for every $x \in [b]$. Since $|U_x| = x = |[p + b + 1, p + b + x]|$ and $\sigma$ is injective, $\sigma(U_x) = [p + b + 1, p + b + x]$ for every $x \in [b]$. Because $U_1 = \{w_{b+1}\}$ and $U_x \setminus U_{x-1} = \{w_{b+x}\}$ for $2 \le x \le b$, induction on $x$ yields $\sigma(w_{b+x}) = p + b + x$ for all $x \in [b]$.

Combining $\sigma(w_0) = p$, $\sigma(w_x) = p + x$, and $\sigma(w_{b+x}) = p + b + x$ ($x \in [b]$) gives $\sigma(w_r) = p + r$ for all $r \in \{0, \dots, 2b\}$ (and $\sigma(w_{2b}) = p + 2b \le n$ gives $p \in [1, n - 2b]$). $\square$

---

## 4. Reduction from 3-PARTITION

### Membership in $\mathsf{NP}$

For any fixed integer $b \ge 2$, a candidate $b$-ordering $\sigma : V(D) \to [n]$ has size $O(n \log n)$ and can be verified in $O(|V(D)| + |E(D)|)$ time by checking that $\sigma$ is a bijection onto $[n]$ and that $\sigma(v) - \sigma(u) \le b$ for every $(u, v) \in E(D)$. Hence $b$-Digraph Bandwidth belongs to $\mathsf{NP}$.

### Source Problem: 3-PARTITION

We reduce from **3-PARTITION**, which is strongly $\mathsf{NP}$-complete (Garey and Johnson, *Complexity results for multiprocessor scheduling under resource constraints*, SIAM J. Comput. 4 (1975), 397–411; *Computers and Intractability*, 1979, problem `[SP15]`, pp. 96–105, 224):

- **Input:** Positive integers $m \ge 1$, $B \ge 1$, and $3m$ positive integers $a_1, \dots, a_{3m}$ satisfying
  $$\sum_{i=1}^{3m} a_i = m B \qquad \text{and} \qquad \frac{B}{4} < a_i < \frac{B}{2} \quad \text{for all } i \in [3m],$$
  with $B$ encoded in unary (equivalently, bounded by a polynomial in $m$).
- **Question:** Does there exist a partition of $[3m]$ into $m$ pairwise disjoint subsets $S_1, \dots, S_m$ such that $\sum_{i \in S_j} a_i = B$ for every $j \in [m]$?

*(Because $B/4 < a_i < B/2$, any subset summing to $B$ automatically has cardinality $3$: at most $2$ elements sum to strictly less than $B$, and at least $4$ elements sum to strictly more than $B$.)*

### Construction of $D_b(a_1, \dots, a_{3m}; B)$

Fix an integer $b \ge 2$ and an instance $(m, B; a_1, \dots, a_{3m})$ of 3-PARTITION. First scale all numerical parameters by $3$:
$$B' := 3 B, \qquad a'_i := 3 a_i \quad (i \in [3m]).$$
Clearly $B' \ge 3$ (in particular $B' \ge 2$), $a'_i \ge 3$ for all $i \in [3m]$, $\sum_{i=1}^{3m} a'_i = m B'$, and $(m, B; a_1, \dots, a_{3m})$ is a YES-instance of 3-PARTITION if and only if $[3m]$ partitions into $m$ subsets $S_1, \dots, S_m$ with $\sum_{i \in S_j} a'_i = B'$ for every $j \in [m]$.

Construct a digraph $D_b = (V, E)$ from four disjoint families of vertices and arcs as follows:

1. **Rigid Walls $W_0, W_1, \dots, W_m$.** Create $m + 1$ pairwise vertex-disjoint copies of the circulant regular tournament $T_{2b+1}$. Label the vertices of wall $W_j$ ($0 \le j \le m$) as $w_{j, 0}, w_{j, 1}, \dots, w_{j, 2b}$, with internal arcs
   $$(w_{j, r},\; w_{j, (r+s) \bmod (2b+1)}) \qquad (0 \le r \le 2b,\; 1 \le s \le b).$$

2. **Wall Ordering Locks.** For every $j \in [m]$, add all $(2b + 1)^2$ arcs from $W_j$ to $W_{j-1}$:
   $$(u, v) \qquad \text{for all } u \in W_j,\; v \in W_{j-1}.$$

3. **Bin Spines and Bin Locks.** For every $j \in [m]$, create $B' - 1 \ge 2$ new interior spine vertices $S^{\mathrm{int}}_j := \{s_{j, 1}, \dots, s_{j, B'-1}\}$, set $s_{j, 0} := w_{j-1, 2b} \in W_{j-1}$ and $s_{j, B'} := w_{j, 0} \in W_j$, and add:
   - the directed *spine path* of length $B'$:
     $$s_{j, 0} \to s_{j, 1} \to s_{j, 2} \to \dots \to s_{j, B'-1} \to s_{j, B'};$$
   - the *left bin lock arcs* from each interior vertex $s_{j, t}$ ($t \in [B'-1]$) to $W_{j-1}$, omitting the single reverse of $(s_{j, 0}, s_{j, 1})$:
     $$(s_{j, t}, v) \qquad \text{for all } v \in W_{j-1} \text{ except } (t = 1 \text{ and } v = w_{j-1, 2b});$$
   - the *right bin lock arcs* from $W_j$ to each interior vertex $s_{j, t}$ ($t \in [B'-1]$), omitting the single reverse of $(s_{j, B'-1}, s_{j, B'})$:
     $$(v, s_{j, t}) \qquad \text{for all } v \in W_j \text{ except } (t = B' - 1 \text{ and } v = w_{j, 0}).$$

4. **Item Cycles and Item Locks.** For every $i \in [3m]$, set $L_i := (b - 1) a'_i$. Since $b \ge 2$ and $a'_i \ge 3$, we have $L_i \ge 3$. Create a new directed cycle $C_i$ of length $L_i$ on vertices $v_{i, 1}, v_{i, 2}, \dots, v_{i, L_i}$ with arcs
   $$v_{i, 1} \to v_{i, 2} \to \dots \to v_{i, L_i} \to v_{i, 1}.$$
   For every $i \in [3m]$ and every vertex $v \in V(C_i)$, add all arcs
   $$(v, u) \quad \text{for all } u \in W_0 \qquad \text{and} \qquad (u, v) \quad \text{for all } u \in W_m.$$

### Structural Properties and Polynomial Size

**Proposition 3.** *For every fixed $b \ge 2$ and every 3-PARTITION instance $(m, B; a_1, \dots, a_{3m})$, the digraph $D_b$ satisfies:*
1. *$D_b$ is a simple **oriented graph** (zero self-loops, zero parallel arcs, zero antiparallel arcs).*
2. *$D_b$ is **strongly connected**.*
3. *Its vertex and arc counts are*
   $$|V(D_b)| = m(b B' + 2b) + 2b + 1,$$
   $$|E(D_b)| = (2b + 1)\bigl(m(3b + 1) + b\bigr) + b m B' + 2m\bigl((2b + 1)(b B' - 1) - 1\bigr),$$
   *so for fixed $b \ge 2$, $D_b$ is constructible in time $O(m B)$, which is polynomial in the unary input size of 3-PARTITION.*

*Proof.*
1. **Orientedness:** Every wall $W_j$ is a copy of the tournament $T_{2b+1}$, which has no self-loops and no antiparallel arcs. Between distinct walls, arcs exist only from $W_j$ to $W_{j-1}$ (never from $W_{j-1}$ to $W_j$, because $B' \ge 3 > 1$ ensures no spine arc joins $W_{j-1}$ directly to $W_j$). Within $S^{\mathrm{int}}_j$, the only arcs are $(s_{j, t}, s_{j, t+1})$ for $1 \le t \le B'-2$ (strictly increasing in $t$), and no arcs join $S^{\mathrm{int}}_j$ to $S^{\mathrm{int}}_{j'}$ for $j \neq j'$. Between $S^{\mathrm{int}}_j$ and $W_{j-1}$, the only arc from $W_{j-1}$ to $S^{\mathrm{int}}_j$ is $(w_{j-1, 2b}, s_{j, 1})$, whose reverse $(s_{j, 1}, w_{j-1, 2b})$ is explicitly omitted; symmetrically, between $S^{\mathrm{int}}_j$ and $W_j$, the only arc from $S^{\mathrm{int}}_j$ to $W_j$ is $(s_{j, B'-1}, w_{j, 0})$, whose reverse $(w_{j, 0}, s_{j, B'-1})$ is explicitly omitted; and $W_{j-1} \cap W_j = \emptyset$. Each item cycle $C_i$ has length $L_i \ge 3$, so it has no self-loops and no antiparallel arcs; distinct item cycles have no arcs between them, and no arcs join item cycles to $S^{\mathrm{int}}_j$. Finally, because $m \ge 1$, the walls $W_0$ and $W_m$ are disjoint; arcs between $V(C_i)$ and $W_0$ go strictly from $V(C_i)$ to $W_0$, and arcs between $V(C_i)$ and $W_m$ go strictly from $W_m$ to $V(C_i)$. Hence no self-loops, parallel arcs, or antiparallel pairs occur anywhere in $D_b$.

2. **Strong connectivity:** Each wall $W_j$ is strongly connected (it contains a Hamiltonian cycle). For each $j \in [m]$, the spine path $w_{j-1, 2b} = s_{j, 0} \to s_{j, 1} \to \dots \to s_{j, B'-1} \to w_{j, 0}$ connects $W_{j-1}$ through every vertex of $S^{\mathrm{int}}_j$ to $W_j$, while the wall lock arc $(w_{j, 0}, w_{j-1, 0})$ returns from $W_j$ to $W_{j-1}$. Thus all walls and all interior spine vertices lie in a single strongly connected component $K$. For every $i \in [3m]$ and every $v \in V(C_i)$, the arcs $(w_{m, 0}, v)$ and $(v, w_{0, 0})$ link $v$ both from and to $K$. Hence $D_b$ is strongly connected.

3. **Size counts:** Using $\sum_{i=1}^{3m} L_i = (b - 1) \sum_{i=1}^{3m} a'_i = (b - 1) m B'$,
   $$|V(D_b)| = (m + 1)(2b + 1) + m(B' - 1) + (b - 1) m B' = m(b B' + 2b) + 2b + 1.$$
   Summing the disjoint arc sets gives:
   - walls: $(m + 1) b(2b + 1)$;
   - wall ordering locks: $m (2b + 1)^2$;
   - bin spine paths: $m B'$;
   - bin lock arcs: $m\bigl(2(2b + 1)(B' - 1) - 2\bigr)$;
   - item cycles: $(b - 1) m B'$;
   - item lock arcs: $2(2b + 1)(b - 1) m B'$.

   Combining walls + wall locks $= (2b + 1)\bigl(m(3b + 1) + b\bigr)$, spines + item cycles $= b m B'$, and bin locks + item locks $= 2m\bigl((2b + 1)(b B' - 1) - 1\bigr)$ gives the stated formula. Since $b$ is fixed and $B' = 3B$, $|V(D_b)| + |E(D_b)| = O(m B)$. $\square$

---

## 5. Proof of Correctness

We prove that $D_b$ admits a $b$-ordering if and only if $(m, B; a_1, \dots, a_{3m})$ is a YES-instance of 3-PARTITION.

### 5.1 Completeness ($\mathrm{dbw}(D_b) \le b \implies$ YES-instance)

Suppose $\sigma : V(D_b) \to [n]$ is a $b$-ordering of $D_b$, where $n := |V(D_b)|$.

**Lemma 2 (Wall Ordering).** *For every $j \in \{0, \dots, m\}$, $\sigma(W_j) = [p_j, p_j + 2b]$ for some integer $p_j$, and*
$$p_0 + 2b < p_1,\qquad p_1 + 2b < p_2,\qquad \dots,\qquad p_{m-1} + 2b < p_m.$$

*Proof.* By Lemma 1 applied to each wall $W_j \cong T_{2b+1}$, $\sigma(W_j) = [p_j, p_j + 2b]$ for some integer $p_j$. Because the walls are pairwise vertex-disjoint and $\sigma$ is injective, the closed intervals $[p_j, p_j + 2b]$ are pairwise disjoint. Fix $j \in [m]$ and suppose for contradiction that $p_j + 2b < p_{j-1}$, i.e., $p_{j-1} \ge p_j + 2b + 1$. Let $u \in W_j$ be the vertex with $\sigma(u) = p_j$ and $v \in W_{j-1}$ be the vertex with $\sigma(v) = p_{j-1} + 2b$. Since $(u, v) \in E(D_b)$ (wall ordering lock),
$$\sigma(v) - \sigma(u) = (p_{j-1} + 2b) - p_j \ge (p_j + 2b + 1) + 2b - p_j = 4b + 1 > b,$$
contradicting that $\sigma$ is a $b$-ordering. Therefore $p_{j-1} + 2b < p_j$ for every $j \in [m]$. $\square$

For each $j \in [m]$, define the $j$-th **bin interval** of positions strictly between $\sigma(W_{j-1})$ and $\sigma(W_j)$:
$$I_j := \bigl\{x \in [n] : p_{j-1} + 2b < x < p_j\bigr\}, \qquad |I_j| = p_j - (p_{j-1} + 2b) - 1.$$

**Lemma 3 (Bin Spine Trapping and Capacity Bound).** *For every $j \in [m]$:*
1. *Every interior spine vertex $s_{j, t} \in S^{\mathrm{int}}_j$ ($t \in [B'-1]$) satisfies $\sigma(s_{j, t}) \in I_j$.*
2. *The bin interval satisfies $|I_j| \le b B' - 1$, and consequently at most $(b - 1) B'$ vertices of $V(D_b) \setminus S^{\mathrm{int}}_j$ map into $I_j$ under $\sigma$.*

*Proof.* Fix $j \in [m]$.

1. Let $t \in [B' - 1]$ and write $u := s_{j, t}$.
   - Suppose for contradiction that $\sigma(u) < p_{j-1}$, so $\sigma(u) \le p_{j-1} - 1$. By construction, $N^+_{D_b}(u) \cap W_{j-1}$ contains all of $W_{j-1}$ with at most one exception ($w_{j-1, 2b}$ when $t = 1$). Since $\sigma(W_{j-1}) = [p_{j-1}, p_{j-1} + 2b]$, the image $\sigma(N^+_{D_b}(u) \cap W_{j-1})$ misses at most one element of $[p_{j-1}, p_{j-1} + 2b]$, and hence contains a vertex $v \in W_{j-1}$ with $\sigma(v) \ge p_{j-1} + 2b - 1$. Then $(u, v) \in E(D_b)$ satisfies
     $$\sigma(v) - \sigma(u) \ge (p_{j-1} + 2b - 1) - (p_{j-1} - 1) = 2b > b,$$
     a contradiction. Since $u \notin W_{j-1}$, it follows that $\sigma(u) > p_{j-1} + 2b$.
   - Symmetrically, suppose $\sigma(u) > p_j + 2b$, so $\sigma(u) \ge p_j + 2b + 1$. Because $N^-_{D_b}(u) \cap W_j$ misses at most one vertex of $W_j$ ($w_{j, 0}$ when $t = B' - 1$), it contains a vertex $v \in W_j$ with $\sigma(v) \le p_j + 1$. Then $(v, u) \in E(D_b)$ satisfies
     $$\sigma(u) - \sigma(v) \ge (p_j + 2b + 1) - (p_j + 1) = 2b > b,$$
     a contradiction. Since $u \notin W_j$, it follows that $\sigma(u) < p_j$.

   Hence $\sigma(s_{j, t}) \in I_j$ for all $t \in [B' - 1]$.

2. Recall that $s_{j, 0} = w_{j-1, 2b} \in W_{j-1}$ and $s_{j, B'} = w_{j, 0} \in W_j$. Regardless of which cyclic shifts $W_{j-1}$ and $W_j$ assume in $\sigma$, we have
   $$\sigma(s_{j, 0}) \le p_{j-1} + 2b \qquad \text{and} \qquad \sigma(s_{j, B'}) \ge p_j.$$
   For each $t \in [B']$, the spine arc $(s_{j, t-1}, s_{j, t}) \in E(D_b)$ gives $\sigma(s_{j, t}) - \sigma(s_{j, t-1}) \le b$ (holding whether the arc is forward or backward). Summing over $t = 1, \dots, B'$ gives the telescoping bound
   $$p_j - (p_{j-1} + 2b) \le \sigma(s_{j, B'}) - \sigma(s_{j, 0}) = \sum_{t=1}^{B'} \bigl(\sigma(s_{j, t}) - \sigma(s_{j, t-1})\bigr) \le b B'.$$
   Therefore $|I_j| = p_j - (p_{j-1} + 2b) - 1 \le b B' - 1$. Because $\sigma$ is injective and all $B' - 1$ vertices of $S^{\mathrm{int}}_j$ map into $I_j$ by Part 1, the number of vertices of $V(D_b) \setminus S^{\mathrm{int}}_j$ mapped into $I_j$ is at most
   $$|I_j| - (B' - 1) \le (b B' - 1) - (B' - 1) = (b - 1) B'. \qquad \square$$

**Lemma 4 (Item Trapping, Indivisibility, and Partition Extraction).** *In $\sigma$:*
1. *Every item vertex $v \in \bigcup_{i=1}^{3m} V(C_i)$ satisfies $\sigma(v) \in \bigsqcup_{j=1}^m I_j$.*
2. *For every $i \in [3m]$, there exists a unique bin index $j(i) \in [m]$ such that $\sigma(V(C_i)) \subseteq I_{j(i)}$.*
3. *Defining $S_j := \{i \in [3m] : j(i) = j\}$ for $j \in [m]$ yields a partition of $[3m]$ with $\sum_{i \in S_j} a_i = B$ for every $j \in [m]$.*

*Proof.*
1. Let $v \in V(C_i)$. If $\sigma(v) < p_0$, let $w \in W_0$ satisfy $\sigma(w) = p_0 + 2b$; since $(v, w) \in E(D_b)$, $\sigma(w) - \sigma(v) \ge (p_0 + 2b) - (p_0 - 1) = 2b + 1 > b$, contradiction. Since $v \notin W_0$, $\sigma(v) > p_0 + 2b$. Symmetrically, if $\sigma(v) > p_m + 2b$, let $w \in W_m$ satisfy $\sigma(w) = p_m$; since $(w, v) \in E(D_b)$, $\sigma(v) - \sigma(w) \ge (p_m + 2b + 1) - p_m = 2b + 1 > b$, contradiction. Since $v \notin W_m$, $\sigma(v) < p_m$. Because $v \notin \bigcup_{j=0}^m W_j$, $\sigma(v)$ lies in $[p_0 + 2b + 1, p_m - 1] \setminus \bigcup_{j=1}^{m-1} [p_j, p_j + 2b] = \bigsqcup_{j=1}^m I_j$.

2. Fix $i \in [3m]$ and suppose for contradiction that $\sigma(V(C_i))$ meets at least two distinct bin intervals. Let $j_1 := \min\{j \in [m] : \sigma(V(C_i)) \cap I_j \neq \emptyset\}$, so $1 \le j_1 \le m - 1$. Partition $V(C_i)$ into the nonempty sets
   $$X := \{v \in V(C_i) : \sigma(v) \in I_{j_1}\}, \qquad Y := V(C_i) \setminus X \subseteq \Bigl\{v \in V(C_i) : \sigma(v) \in \bigcup_{j = j_1 + 1}^m I_j\Bigr\}.$$
   Because $C_i$ is a directed cycle, there exists an arc $(u, v) \in E(C_i)$ with $u \in X$ and $v \in Y$. By definition of $I_{j_1}$ and Lemma 2, $\sigma(u) \le p_{j_1} - 1$ while $\sigma(v) \ge p_{j_1} + 2b + 1$. Thus
   $$\sigma(v) - \sigma(u) \ge (p_{j_1} + 2b + 1) - (p_{j_1} - 1) = 2b + 2 > b,$$
   contradicting that $\sigma$ is a $b$-ordering. Hence $\sigma(V(C_i)) \subseteq I_{j(i)}$ for a unique $j(i) \in [m]$.

3. By Part 2, $S_1, \dots, S_m$ partition $[3m]$ into pairwise disjoint subsets. For each $j \in [m]$, the vertex sets $\{V(C_i) : i \in S_j\}$ are pairwise disjoint, disjoint from $S^{\mathrm{int}}_j$, and map into $I_j$. Applying Lemma 3(2) yields
   $$(b - 1) \sum_{i \in S_j} a'_i = \sum_{i \in S_j} |V(C_i)| \le (b - 1) B' \qquad \text{for every } j \in [m].$$
   Since $b \ge 2$, we have $b - 1 \ge 1$, so dividing by $b - 1$ gives $\sum_{i \in S_j} a'_i \le B'$ for every $j \in [m]$. Summing over $j = 1, \dots, m$,
   $$m B' = \sum_{i=1}^{3m} a'_i = \sum_{j=1}^m \sum_{i \in S_j} a'_i \le \sum_{j=1}^m B' = m B'.$$
   Therefore equality holds for every $j \in [m]$: $\sum_{i \in S_j} a'_i = B'$, and dividing by $3$ yields $\sum_{i \in S_j} a_i = B$ for every $j \in [m]$. $\square$

---

### 5.2 Soundness (YES-instance $\implies \mathrm{dbw}(D_b) \le b$)

**Lemma 5 (Explicit $b$-Ordering Construction).** *If $[3m]$ admits a partition $S_1, \dots, S_m$ with $\sum_{i \in S_j} a_i = B$ for every $j \in [m]$, then $D_b$ admits a $b$-ordering $\sigma$ (with exact digraph bandwidth $b$).*

*Proof.* For each $j \in [m]$, we have $\sum_{i \in S_j} L_i = (b - 1) \sum_{i \in S_j} a'_i = (b - 1) B'$. Fix any ordering of the elements of $S_j$, and concatenate the vertex sequences $(v_{i, 1}, v_{i, 2}, \dots, v_{i, L_i})$ of the cycles $\{C_i : i \in S_j\}$ into a single sequence of length $(b - 1) B'$:
$$(x_{j, 1},\; x_{j, 2},\; \dots,\; x_{j, (b-1)B'}).$$
Split this sequence into $B'$ consecutive sub-blocks of length $b - 1$:
$$X_{j, t} := \bigl(x_{j, (t-1)(b-1) + 1},\; \dots,\; x_{j, t(b-1)}\bigr) \qquad (t \in [B']).$$
Define the bin-$j$ block $\mathcal{B}_j$ by interleaving these $B'$ sub-blocks with the $B' - 1$ interior spine vertices:
$$\mathcal{B}_j := \bigl(X_{j, 1},\; s_{j, 1},\; X_{j, 2},\; s_{j, 2},\; \dots,\; X_{j, B'-1},\; s_{j, B'-1},\; X_{j, B'}\bigr).$$
Finally, define $\sigma : V(D_b) \to [n]$ by placing all $2m + 1$ disjoint blocks left-to-right:
$$W_0,\; \mathcal{B}_1,\; W_1,\; \mathcal{B}_2,\; W_2,\; \dots,\; \mathcal{B}_m,\; W_m,$$
where each wall $W_j$ ($0 \le j \le m$) is ordered canonically as $(w_{j, 0}, w_{j, 1}, \dots, w_{j, 2b})$. Since $S_1, \dots, S_m$ partitions $[3m]$, every vertex of $D_b$ appears exactly once, so $\sigma$ is a bijection onto $[n]$.

We verify $\sigma(v) - \sigma(u) \le b$ for every arc class in $E(D_b)$:
1. **Wall tournament arcs** $(w_{j, r}, w_{j, (r+s) \bmod (2b+1)})$ ($0 \le r \le 2b$, $1 \le s \le b$):
   - If $r + s \le 2b$, then $\sigma(w_{j, r+s}) - \sigma(w_{j, r}) = s \le b$.
   - If $r + s \ge 2b + 1$, then $(r + s) \bmod (2b + 1) = r + s - (2b + 1) < r$ (since $s \le b < 2b + 1$), so the arc is backward.
2. **Wall ordering locks** $(u, v) \in W_j \times W_{j-1}$ ($j \in [m]$): $W_{j-1}$ precedes $W_j$, so every such arc is backward.
3. **Bin spine arcs** $(s_{j, t-1}, s_{j, t})$ ($j \in [m]$, $t \in [B']$):
   - For $t = 1$, $s_{j, 0} = w_{j-1, 2b}$ is the last vertex of $W_{j-1}$, separated from $s_{j, 1}$ by the $b - 1$ vertices of $X_{j, 1}$, so $\sigma(s_{j, 1}) - \sigma(s_{j, 0}) = (b - 1) + 1 = b$.
   - For $2 \le t \le B' - 1$, $s_{j, t-1}$ and $s_{j, t}$ are separated by the $b - 1$ vertices of $X_{j, t}$, so $\sigma(s_{j, t}) - \sigma(s_{j, t-1}) = (b - 1) + 1 = b$.
   - For $t = B'$, $s_{j, B'-1}$ is separated from $s_{j, B'} = w_{j, 0}$ (the first vertex of $W_j$) by the $b - 1$ vertices of $X_{j, B'}$, so $\sigma(s_{j, B'}) - \sigma(s_{j, B'-1}) = (b - 1) + 1 = b$.
4. **Bin lock arcs** $(s_{j, t}, v)$ ($v \in W_{j-1}$) and $(v, s_{j, t})$ ($v \in W_j$): since $W_{j-1}$ precedes $\mathcal{B}_j$ and $\mathcal{B}_j$ precedes $W_j$, every such arc is backward.
5. **Item cycle arcs** in $C_i$ ($i \in S_j$):
   - Closing arc $(v_{i, L_i}, v_{i, 1})$: since $v_{i, 1}, \dots, v_{i, L_i}$ appear in strictly increasing order in $\sigma$, $\sigma(v_{i, 1}) < \sigma(v_{i, L_i})$, so the closing arc is backward.
   - Forward arc $(v_{i, r}, v_{i, r+1})$ ($1 \le r \le L_i - 1$): the vertices $v_{i, r}$ and $v_{i, r+1}$ are consecutive entries $x_{j, q}, x_{j, q+1}$ in the bin-$j$ item sequence. Either both lie in the same sub-block $X_{j, t}$, giving $\sigma(v_{i, r+1}) - \sigma(v_{i, r}) = 1 \le b$; or $x_{j, q}$ ends $X_{j, t}$ and $x_{j, q+1}$ begins $X_{j, t+1}$, separated only by the single spine vertex $s_{j, t}$, giving $\sigma(v_{i, r+1}) - \sigma(v_{i, r}) = 2 \le b$ (using $b \ge 2$).
6. **Item lock arcs** $(v, u)$ ($v \in V(C_i), u \in W_0$) and $(u, v)$ ($u \in W_m, v \in V(C_i)$): since $W_0$ precedes every $\mathcal{B}_j$ and every $\mathcal{B}_j$ precedes $W_m$, every such arc is backward.

Hence $\sigma$ is a $b$-ordering of $D_b$ (and achieves exact digraph bandwidth $b$). $\square$

---

### Proof of Theorem 1

By Section 4, $b$-Digraph Bandwidth is in $\mathsf{NP}$. For any fixed integer $b \ge 2$, Proposition 3 gives a polynomial-time reduction from unary (strongly $\mathsf{NP}$-complete) 3-PARTITION to strongly connected oriented graphs $D_b$. By Lemmas 4 and 5, $(m, B; a_1, \dots, a_{3m})$ is a YES-instance of 3-PARTITION if and only if $D_b$ admits a $b$-ordering. Thus $b$-Digraph Bandwidth is $\mathsf{NP}$-complete even on strongly connected oriented graphs. $\square$

---

## 6. Independent Computational Verification

The standalone exact-integer script [verify.py](verify.py) (zero floats, zero `/` division operators, audited by its own AST check) independently validates every component of the proof:

1. **Exhaustive rigidity of $T_{2b+1}$ (Lemma 1):** Enumerates all $(2b + 1)!$ permutations for $b \in \{1, 2, 3\}$ and confirms that the $b$-orderings of $T_{2b+1}$ are **precisely** the $2b + 1$ cyclic shifts; further enumerates all $(2b + 2)!$ permutations of $T_{2b+1} \sqcup \{x\}$ for $b \in \{1, 2, 3\}$ (`24`, `720`, and `40,320` permutations) and confirms zero gaps (the extra vertex $x$ can never sit strictly inside $T_{2b+1}$).
2. **Exact structural verification (Proposition 3):** Checks zero self-loops, zero antiparallel arcs, strong connectivity, and exact closed-form $|V(D_b)|$ and $|E(D_b)|$ counts across $b \in \{2, 3, 4, 5\}$ on both compact test instances and full scaled-by-$3$ 3-PARTITION instances (including $m = 1, 2, 3$ with $B/4 < a_i < B/2$).
3. **Constructive witness verification (Lemma 5):** Builds the explicit Lemma 5 ordering $\sigma$ on YES instances across $b \in \{2, 3, 4, 5\}$ and verifies bijectivity, $\sigma(v) - \sigma(u) \le b$ on every arc, and tight maximum forward stretch equal to $b$.
4. **Proof-agnostic exact $b$-bandwidth solver on YES and NO instances:** Cross-checks a general exact backtracking $b$-ordering solver against brute-force $n!$ enumeration on small digraphs, then runs it (with zero knowledge of walls, bins, or cycles) on exact-capacity YES and NO instances for $b = 2, 3, 4$ — confirming `True` on every YES instance and `False` on every tight NO instance (where $\sum L_i = m(b-1)B'$ matches total bin capacity to the exact vertex).

Run command:
```bash
.venv/bin/python -B -W error -u targets/jain-fsttcs2019.18-digraph-bandwidth/verify.py
```
