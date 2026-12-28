# NP-Completeness of Graph-, Cost-, and Submodular-Constrained Binary Identification Problems

## 1. Primary Source and Main Theorem

**Primary source:** Amin Karbasi and Morteza Zadimoghaddam, *"Constrained Binary Identification Problem"*, in *30th International Symposium on Theoretical Aspects of Computer Science (STACS 2013)*, LIPIcs Vol. 20, pp. 550–561, DOI `10.4230/LIPIcs.STACS.2013.550` (published 2013-02-27; Dagstuhl VoR PDF, 12 pages, 597,263 bytes, SHA-256 `e2fd20dcb606d736c6cea66f686106170c2ded2df7ecd77bdf486065f1f8227e`).

**Verbatim open problem (Section 6, *Conclusion*, p. 560):**
> *"In this work we considered the problem of binary identification problem (BIP) under the general notion of graph, cost and submodular constraints. We also provided novel polynomial time approximation algorithms with provable analytical guarantees. Even though we believe that the three variants of BIP we considered are all NP-hard, we did not provide any rigorous proof. This is an interesting future direction we would like to pursue."*

### Definitions (from §§1, 3, 4, 5, pp. 550–558)

Given a finite ground set $N = \{1, \dots, n\}$ and a probability distribution $P = (p_1, \dots, p_n)$ with $p_i \ge 0$ and $\sum_{i=1}^n p_i = 1$ (encoded as rational numbers $p_i = w_i / W$ with nonnegative integers $w_i$ and $W = \sum_i w_i > 0$), a deterministic adaptive policy chooses membership queries $Q \subseteq N$ to a noiseless oracle returning $\mathbf{1}\{t^* \in Q\}$ for a random target $t^* \sim P$, terminating once the consistent version space
$$V = \Bigl(\bigcap_{k : t^* \in Q_k} Q_k\Bigr) \cap \Bigl(\bigcap_{k : t^* \notin Q_k} (N \setminus Q_k)\Bigr)$$
reaches size $1$. Such a policy is a rooted binary decision tree $T$ whose internal nodes $u$ carry queries $Q_u \subseteq N$ and whose leaves correspond to the singletons of $N$ (with every element $i \in \mathrm{supp}(P)$ uniquely identified; all distributions constructed below are strictly positive, $p_i > 0$). Let $L(u) \subseteq N$ be the version space at node $u$, and $P(S) := \sum_{i \in S} p_i$.

1. **Graph-Constrained BIP (§3, p. 553):** Input: a simple undirected connected graph $G = (N, E)$, distribution $P$, and rational threshold $\tau$. A query $Q \subseteq N$ is *admissible* iff the induced subgraph $G|Q$ is connected (nonempty; already-eliminated vertices $N \setminus V$ may be included in $Q$ as virtual connectors, exactly as defined in §3 p. 553 and used in Algorithm 1 and p. 554). Each query costs $1$. Question: does there exist an admissible decision tree $T$ with expected number of queries $\sum_{u \text{ internal}} P(L(u)) = \sum_{i \in N} p_i \ell_T(i) \le \tau$, where $\ell_T(i)$ is the depth of leaf $i$?
2. **Cost-Function-Constrained BIP (§4, pp. 554–555):** Input: $n$, distribution $P$, a non-decreasing cost function $C : \{1, \dots, n\} \to \mathbb{Q}_{\ge 0}$, and rational threshold $\tau$ (all integers encoded in binary). Querying a subset $S \subseteq N$ costs $C(|S|)$ (with $C(0) := 0$ if $\emptyset$ is permitted; per Footnote 1, p. 555, an algorithm may query either $S$ or $N \setminus S$ to test membership in $S$, and pays $C$ of the queried set's cardinality). Question: by Definition 4 (p. 555), does there exist a decision tree $T$ with expected search cost $\sum_{u \text{ internal}} P(L(u)) \, C(|Q_u|) \le \tau$?
3. **Submodular-Constrained BIP (§5, p. 558):** Input: $n$, distribution $P$, a non-decreasing submodular function $C_{\mathrm{sub}} : 2^N \to \mathbb{Q}_{\ge 0}$ (given by a polynomial-time explicit formula or value oracle), and rational threshold $\tau$. Querying $S \subseteq N$ costs $C_{\mathrm{sub}}(S)$. Question: does there exist a decision tree $T$ with expected search cost $\sum_{u \text{ internal}} P(L(u)) \, C_{\mathrm{sub}}(Q_u) \le \tau$?

**Main Theorem.** *All three variants of Constrained BIP in Karbasi and Zadimoghaddam (STACS 2013) are NP-complete (hence their optimization versions are NP-hard):*
1. *(Theorem A)* **Graph-Constrained BIP** is **strongly NP-complete**, even when $P$ is strictly positive and dyadic ($p_v = w_v / W$ with $w_v$ powers of $2$ and $W = O(n^2)$).
2. *(Theorem B)* **Cost-Function-Constrained BIP** is **NP-complete** (under standard binary encoding of probabilities, costs, and threshold), even when $P$ is strictly positive and $C$ takes only two consecutive positive integer values: $C(1) = M$ and $C(k) = M + 1$ for all $2 \le k \le n$.
3. *(Theorem C)* **Submodular-Constrained BIP** is **strongly NP-complete**, even when $P$ is the uniform distribution ($p_v = 1/n$) and $C_{\mathrm{sub}}$ is given by an explicit polynomial-time formula with $C_{\mathrm{sub}}(\emptyset) = 0$ and polynomial-magnitude positive integer values on nonempty sets.

### Membership in NP and Non-Redundancy

In all three variants, for any instance with nonnegative query costs (and strictly positive costs on all nonempty queries in our constructions), discarding any redundant query $Q_u$ with $L(u) \cap Q_u \in \{\emptyset, L(u)\}$ cannot increase expected cost. Thus any yes-instance admits a full binary decision tree $T$ with exactly $n$ leaves (labeled bijectively by $N$) and $n - 1$ internal nodes, where each internal node $u$ stores an explicit query $Q_u \subseteq N$ partitioning $L(u)$ into two nonempty sets $L(u_L) = L(u) \cap Q_u$ and $L(u_R) = L(u) \setminus Q_u$ (total description $O(n^2)$ bits). In polynomial time a verifier checks that $T$ is a valid full binary tree with leaves $N$, that each $Q_u$ induces the child partition, that $G|Q_u$ is connected (for Variant 1, via BFS), and that $\sum_u P(L(u)) \, \mathrm{cost}(Q_u) \le \tau$ in exact rational arithmetic. Hence all three decision problems lie in NP (for Variant 3, whenever $C_{\mathrm{sub}}$ is polynomial-time evaluable).

Furthermore, in Variants 2 and 3, because $C$ and $C_{\mathrm{sub}}$ are non-decreasing, if an internal node $u$ splits active set $X = L(u)$ into two nonempty sets $A$ and $B = X \setminus A$, any query $Q \subseteq N$ achieving this partition satisfies either $A \subseteq Q$ (cost $\ge \mathrm{cost}(A)$) or $B \subseteq Q$ (cost $\ge \mathrm{cost}(B)$). Thus the minimum cost of effecting the split $(A, B)$ is exactly $\min(\mathrm{cost}(A), \mathrm{cost}(B))$ (namely $C(\min(|A|, |B|))$ in Variant 2 and $\min(C_{\mathrm{sub}}(A), C_{\mathrm{sub}}(B))$ in Variant 3), whether or not queries are allowed to include already-eliminated elements.

### Standard Elementary Lemma (Gibbs / Kraft Equality for Dyadic Distributions)

**Lemma 1 (Dyadic depth rigidity).** *Let $N$ be finite with positive integers $d_i \ge 1$ satisfying $\sum_{i \in N} 2^{-d_i} = 1$. For any binary decision tree $T$ identifying all $i \in N$ with leaf depths $\ell_i \ge 1$,*
$$\sum_{i \in N} 2^{-d_i} \ell_i \ge \sum_{i \in N} 2^{-d_i} d_i,$$
*with equality if and only if $\ell_i = d_i$ for every $i \in N$. When equality holds, $T$ is full and every internal node $u$ of $T$ satisfies $\sum_{i \in L(u)} 2^{-d_i} = 2^{-\mathrm{depth}_T(u)}$; in particular, the root query $Q$ satisfies $\sum_{i \in Q} 2^{-d_i} = 1/2$.*

*Proof.* By Kraft's inequality, $\sum_{i \in N} 2^{-\ell_i} \le 1$, with equality iff $T$ is full (every internal node has two children, and in a full binary tree induction on height gives $\sum_{i \in L(u)} 2^{-(\ell_i - \mathrm{depth}_T(u))} = 1$). Using $\ln x \le x - 1$ for $x > 0$ (equality iff $x = 1$) with $x_i = 2^{d_i - \ell_i}$:
$$(\ln 2) \sum_{i \in N} 2^{-d_i} (d_i - \ell_i) = \sum_{i \in N} 2^{-d_i} \ln(2^{d_i - \ell_i}) \le \sum_{i \in N} 2^{-d_i} (2^{d_i - \ell_i} - 1) = \sum_{i \in N} 2^{-\ell_i} - 1 \le 0.$$
Equality forces both $2^{d_i - \ell_i} = 1$ (so $\ell_i = d_i$) for all $i$ and $\sum_i 2^{-\ell_i} = 1$ (so $T$ is full), yielding $\sum_{i \in L(u)} 2^{-d_i} = 2^{-\mathrm{depth}_T(u)}$ for every node $u$. Since the root has depth $0$ and $|N| \ge 2$, its YES-child $u_L$ has depth $1$ and $L(u_L) = Q$ (assuming no redundant split), so $\sum_{i \in Q} 2^{-d_i} = 1/2$. $\square$

---

## 2. Theorem A: Graph-Constrained BIP is Strongly NP-Complete

We reduce from **Vertex Cover** (Karp 1972): given a simple undirected graph $H_0 = (V_0, E_0)$ and integer $k_0$, decide whether there exists $C_0 \subseteq V_0$ with $|C_0| \le k_0$ meeting every edge of $E_0$. Let $n_0 = |V_0|$ and $e_0 = |E_0|$. Trivial instances ($e_0 = 0$, $k_0 \le 0$, or $k_0 \ge n_0$) are mapped in $O(1)$ time to a fixed constant-size yes- or no-instance (e.g., $K_2$ with $P = (1/2, 1/2)$ and $\tau = 1$ or $\tau = 0$). Assume henceforth that $n_0 \ge 2$, $e_0 \ge 1$, and $1 \le k_0 \le n_0 - 1$.

### Step 1: Normalization of $(H_0, k_0)$

1. Let $s := \max(0, n_0 - 2k_0) \ge 0$. Form $H_1 = (V_1, E_1)$ as the disjoint union of $H_0$ with $s$ copies of the triangle $K_3$, and set $k_1 := k_0 + 2s$. Since every vertex cover of $K_3$ uses at least $2$ vertices (and $2$ suffice), $H_0$ has a vertex cover of size $\le k_0$ iff $H_1$ has one of size $\le k_1$. Moreover, $n_1 := |V_1| = n_0 + 3s$ satisfies $2k_1 - n_1 = 2k_0 - n_0 + s \ge 0$ and $k_1 = k_0 + 2s \le (n_0 - 1) + 2s \le n_1 - 1$.
2. Let $A \ge 2$ be the smallest integer with $k := 2^{A-1} - 1 \ge k_1$. Set $t := k - k_1 \ge 0$. Form $H_2 = (V_2, E_2)$ as the disjoint union of $H_1$ with $t$ copies of $K_2$. Then $|V_2| = n_1 + 2t \le 2k_1 + 2t = 2k = 2^A - 2$. Add $2k - |V_2|$ isolated vertices to obtain a vertex set $X$ of size $m := |X| = 2^A - 2$. Since each $K_2$ requires at least $1$ vertex (and $1$ suffices), and $k < m$ (so any vertex cover of size $\le k$ can be augmented to size exactly $k$), $H_0$ has a vertex cover of size $\le k_0$ iff $(X, E_2)$ has a vertex cover of size **exactly** $k = 2^{A-1} - 1$.
3. Let $e_2 := |E_2| = e_0 + 3s + t \ge 1$. Let $B \ge 1$ be the smallest integer with $2^B \ge e_2$, and set $\ell := 2^B$. Fix an arbitrary edge $e^* \in E_2$. Construct a set $Y$ of $\ell = 2^B$ vertices: one vertex $y_e$ for each $e \in E_2$, plus $\ell - e_2$ duplicate vertices $y_1^*, \dots, y_{\ell - e_2}^*$ associated with $e^*$. Denote by $\phi(y) \in E_2$ the edge of $E_2$ associated with $y \in Y$. Then a subset $C \subseteq X$ satisfies $C \cap \phi(y) \neq \emptyset$ for all $y \in Y$ iff $C$ is a vertex cover of $(X, E_2)$.

### Step 2: Construction of $(G, P, \tau)$

Define $U := 2^{B+1}$. Set the ground set $N := \{h_1, g_1, r_1, h_2, g_2, r_2, d\} \sqcup X \sqcup Y$, so $n = 2^A + 2^B + 5$. Define the simple undirected graph $G = (N, E)$ with edges:
- $g_1 r_1$, $r_1 h_1$, and $h_1 x$ for every $x \in X$;
- $g_2 r_2$, $r_2 h_2$, and $h_2 x$ for every $x \in X$;
- for every $y \in Y$ with $\phi(y) = \{u, v\} \subseteq X$, the three edges $y u$, $y v$, and $y d$.

(There are no other edges; in particular, $X$ and $Y$ are independent sets, and $G$ is simple and connected since every vertex in $X$ is adjacent to $h_1$ and $h_2$, every $y \in Y$ connects to $X$, $d$ connects to $Y \neq \emptyset$, and $g_i - r_i - h_i$ connects to $h_i$.)

Assign strictly positive integer weights $w : N \to \mathbb{Z}_{>0}$, all exact powers of $2$:
$$w(h_1) = w(h_2) = 2^A U = 2^{A+B+1}, \qquad w(g_1) = w(g_2) = 2^{A-1} U = 2^{A+B},$$
$$w(r_1) = w(r_2) = w(d) = 2^B, \qquad w(x) = U = 2^{B+1} \;\; (x \in X), \qquad w(y) = 1 \;\; (y \in Y).$$
The total weight is
$$W = \sum_{v \in N} w(v) = \bigl(2 \cdot 2^A + 2 \cdot 2^{A-1} + (2^A - 2)\bigr) U + (3 \cdot 2^B + 2^B) = (2^{A+2} - 2) U + 2 U = 2^{A+2} U = 2^{A+B+3}.$$
Set $p_v := w(v) / W = 2^{-d_v}$ where $d_v := A + B + 3 - \log_2 w(v)$, and set
$$\tau := \frac{H_{\mathrm{int}}}{W}, \qquad H_{\mathrm{int}} := \sum_{v \in N} w(v) d_v.$$

**Size and strong polynomiality.** By minimality of $A$ and $B$, $2^{A-1} < 2(k_1 + 1) \le 4n_0$ and $2^B \le 2 e_2 = O(n_0 + e_0)$. Hence $n = O(n_0 + e_0)$ and $W = 2^{A+B+3} = O(n_0 (n_0 + e_0)) = O(n^2)$ (and $H_{\mathrm{int}} \le (A + B + 3) W$), so the entire instance is computable in polynomial time with unary-bounded integer weights and threshold.

### Step 3: Correctness

First note a helper routine `Bisect(S, u_hub)`: given an active set $S \subseteq N$ of size $2^q$ ($q \ge 0$) and an already-eliminated vertex $u_{\mathrm{hub}} \in N \setminus S$ adjacent in $G$ to every vertex in $S$, we can identify the target in $S$ using exactly $q$ admissible queries per element of $S$. For $q = 0$, $0$ queries suffice. For $q \ge 1$, partition $S = S_1 \sqcup S_2$ with $|S_1| = |S_2| = 2^{q-1}$ and query $Q = S_1 \cup \{u_{\mathrm{hub}}\}$. Then $G|Q$ is connected (a star or supergraph of a star centered at $u_{\mathrm{hub}}$), $S \cap Q = S_1$, $S \setminus Q = S_2$, and $u_{\mathrm{hub}}$ remains eliminated in both recursive calls.

**($\Rightarrow$)** Suppose $H_0$ has a vertex cover of size $\le k_0$, so $(X, E_2)$ has a vertex cover $C \subseteq X$ of size $k = 2^{A-1} - 1$. Build a decision tree $T$ as follows:

1. **Root (depth $0 \to 1$):** Query $Q := \{g_1, r_1, h_1\} \cup C \cup Y$. Since $g_1 - r_1 - h_1$, $h_1$ is adjacent to every $x \in C$, and every $y \in Y$ has a neighbor in $C \neq \emptyset$ (as $C$ is a vertex cover), $G|Q$ is connected. Its two branches are $V_{\mathrm{yes}} = Q$ and $V_{\mathrm{no}} = \{g_2, r_2, h_2, d\} \cup (X \setminus C)$.
2. **YES-branch ($V_{\mathrm{yes}}$):**
   - Depth $1$: query $\{h_1\}$ (singleton, connected). YES identifies $h_1$ at depth $2 = d_{h_1}$. NO leaves $\{g_1, r_1\} \cup C \cup Y$ (with $h_1$ eliminated).
   - Depth $2$: query $\{g_1\}$. YES identifies $g_1$ at depth $3 = d_{g_1}$. NO leaves $\{r_1\} \cup C \cup Y$.
   - Partition $C$ (size $2^{A-1} - 1$) into disjoint subsets $S_{A-2}, S_{A-3}, \dots, S_0$ with $|S_j| = 2^j$. For $j = A - 2, A - 3, \dots, 0$ in order (at depth $A + 1 - j$), query $S_j \cup \{h_1\}$ (connected since $h_1$ is adjacent to all of $X$; $h_1$ is eliminated). On YES, call `Bisect(S_j, h_1)`, placing every $x \in S_j$ at depth $(A + 2 - j) + j = A + 2 = d_x$. On NO, proceed to $j - 1$.
   - After $j = 0$ (depth $A + 2$), the remaining active set is $\{r_1\} \cup Y$. Query $\{r_1\}$. YES identifies $r_1$ at depth $A + 3 = d_{r_1}$. NO leaves $Y$ (size $2^B$). Since $d \notin Q$ is already eliminated and adjacent to every vertex of $Y$, call `Bisect(Y, d)`, placing every $y \in Y$ at depth $(A + 3) + B = d_y$.
3. **NO-branch ($V_{\mathrm{no}}$):**
   - Depth $1$: query $\{h_2\}$ (identifies $h_2$ at depth $2 = d_{h_2}$; $h_2$ eliminated on NO).
   - Depth $2$: query $\{g_2\}$ (identifies $g_2$ at depth $3 = d_{g_2}$), leaving $\{r_2, d\} \cup (X \setminus C)$.
   - Note $|X \setminus C| = (2^A - 2) - (2^{A-1} - 1) = 2^{A-1} - 1$. Partition $X \setminus C$ into disjoint sets of sizes $2^{A-2}, \dots, 2^0$ and peel them identically using the eliminated hub $h_2$, placing every $x \in X \setminus C$ at depth $A + 2 = d_x$.
   - At depth $A + 2$, the remaining active set is $\{r_2, d\}$. Query $\{r_2\}$, identifying both $r_2$ and $d$ at depth $A + 3 = d_{r_2} = d_d$.

Every vertex $v \in N$ ends at depth $\ell_T(v) = d_v$, so the expected cost is $\sum_v p_v d_v = H_{\mathrm{int}} / W = \tau$.

**($\Leftarrow$)** Suppose an admissible decision tree $T$ has expected cost $\le \tau$. By Lemma 1, the root query $Q \subseteq N$ satisfies $G|Q$ connected and $w(Q) = W / 2 = 2^{A+1} U$. Consider $Q \cap \{h_1, h_2\}$:

- **Case 1: $\{h_1, h_2\} \subseteq Q$.** Since $h_1 h_2 \notin E$ and removing $X$ separates $h_1$ from $h_2$, connectivity of $G|Q$ gives $Q \cap X \neq \emptyset$. Then $w(Q) \ge w(h_1) + w(h_2) + U = (2^{A+1} + 1) U > W/2$, contradiction.
- **Case 2: $Q \cap \{h_1, h_2\} = \emptyset$.** Every connected component of $G - \{h_1, h_2\}$ is contained in $\{g_1, r_1\}$ (weight $2^{A-1} U + 2^B$), in $\{g_2, r_2\}$ (weight $2^{A-1} U + 2^B$), or in $X \cup Y \cup \{d\}$ (weight $(2^A - 2) U + 2^B + 2^B = (2^A - 1) U$). Since $A \ge 2$, each is strictly less than $2^{A+1} U = W/2$, contradiction.
- **Case 3: Exactly one $h_i \in Q$ ($i \in \{1, 2\}$).** Let $j = 3 - i$. Since $h_j \notin Q$ separates $\{g_j, r_j\}$ from $h_i$, we have $Q \cap \{g_j, r_j\} = \emptyset$, so $Q \subseteq \{g_i, r_i, h_i\} \cup X \cup Y \cup \{d\}$.
  - If $g_i \notin Q$, then $w(Q) \le 2^A U + 2^B + (2^A - 2) U + 2^B + 2^B = (2^{A+1} - 1) U + 2^B < 2^{A+1} U = W/2$, contradiction. Thus $g_i \in Q$.
  - Since $g_i$'s sole neighbor is $r_i$ and $h_i \in Q$, connectivity forces $r_i \in Q$.
  - Reducing $w(Q) = 2^{A+1} U$ modulo $U = 2^{B+1}$ (using $U \mid w(h_i), w(g_i), w(x)$) gives
    $$2^B + |Q \cap Y| + 2^B \cdot \mathbf{1}[d \in Q] \equiv 0 \pmod{2^{B+1}}.$$
    - If $d \in Q$, then $|Q \cap Y| \equiv 0 \pmod{2^{B+1}}$. Since $0 \le |Q \cap Y| \le |Y| = 2^B < 2^{B+1}$, this forces $Q \cap Y = \emptyset$. Because $N_G(d) = Y$ and $h_i \in Q \setminus \{d\}$, $d$ is isolated in $G|Q$, contradicting connectivity.
    - Therefore $d \notin Q$, so $|Q \cap Y| \equiv 2^B \pmod{2^{B+1}}$. Since $0 \le |Q \cap Y| \le 2^B$, we get $|Q \cap Y| = 2^B$, i.e., $Y \subseteq Q$.
  - Subtracting $w(h_i) + w(g_i) + w(r_i) + w(Y) = (2^A + 2^{A-1}) U + 2^B + 2^B = (2^A + 2^{A-1} + 1) U$ from $w(Q) = 2^{A+1} U$ yields $w(Q \cap X) = (2^{A-1} - 1) U$, so $|C| = 2^{A-1} - 1 = k$ for $C := Q \cap X$.
  - For every $y \in Y \subseteq Q$, we have $N_G(y) = \phi(y) \cup \{d\}$. Since $d \notin Q$ and $h_i \in Q \setminus \{y\}$, connectivity of $G|Q$ forces $N_G(y) \cap Q \neq \emptyset$, so $\phi(y) \cap C \neq \emptyset$. Hence $C$ is a vertex cover of $(X, E_2)$ of size $k$, and $H_0$ has a vertex cover of size $\le k_0$. $\square$

---

## 3. Theorem B: Cost-Function-Constrained BIP is NP-Complete

We reduce from **3-SAT** to Cost-Function-Constrained BIP with the consecutive two-valued non-decreasing cost function $C(1) = M$ and $C(k) = M + 1$ for all $2 \le k \le N$ ($M \in \mathbb{Z}_{>0}$). Our reduction proceeds through an intermediate tree-profile problem, using a quadratic-to-linear potential identity (inspired conceptually by the prescribed-leaf-profile quadratic-potential framework of Chandran and Gajjala, `arXiv:2611.04444`, Nov 2026, Lemma A.1, adapted here to symmetric branch-count costs and paired with a compact self-contained NAND/crossover register machine).

### Step 1: Two-Valued Tree Costs and `B/C`-Interval Profiles

Fix a full binary tree $T$ on $N \ge 2$ leaves with positive integer weights $w_1, \dots, w_N$ ($W_{\mathrm{tot}} = \sum_i w_i$, $p_i = w_i / W_{\mathrm{tot}}$), and let $C(1) = M$, $C(k) = M + 1$ for $k \ge 2$. Classify every internal vertex $u$ of $T$ into one of three types:
- a **branch** if both children of $u$ are internal ($\min(|L(u_L)|, |L(u_R)|) \ge 2$, split cost $M + 1$);
- a **peel** if one child of $u$ is a leaf and one is internal ($\min = 1$, split cost $M$);
- a **cherry** if both children of $u$ are leaves ($\min = 1$, split cost $M$).

For any vertex $v$ of $T$, let $d_T(v)$ be its depth ($d_T(\mathrm{root}) = 0$) and let $z_T(v)$ be its **branch coordinate**, defined as the number of strict ancestors of $v$ in $T$ that are branch vertices. Thus $z_T(\mathrm{root}) = 0$; a branch vertex of coordinate $z$ has two internal children of coordinate $z + 1$; a peel vertex of coordinate $z$ has one leaf child and one internal child, both of coordinate $z$; and a cherry vertex of coordinate $z$ has two leaf children, both of coordinate $z$. Summing split costs over all internal nodes gives
$$\mathrm{cost}(T) := W_{\mathrm{tot}} \sum_{u \text{ internal}} P(L(u)) \, C\bigl(\min(|L(u_L)|, |L(u_R)|)\bigr) = M \sum_{i=1}^N w_i d_T(i) + \sum_{i=1}^N w_i z_T(i). \tag{1}$$

**Definition (`B/C`-Interval Profile).** A *`B/C`-interval profile* $\Pi$ of height $H \ge 1$ consists of a sequence of steps $(\mathrm{op}_t, \mathcal{J}_{t+1})$ for $t = 0, 1, \dots, H - 1$ with $\mathrm{op}_t \in \{\mathrm{B}, \mathrm{C}\}$ such that, defining $I_0 := 1$ and $I_{t+1} := I_t + 1$ if $\mathrm{op}_t = \mathrm{B}$, $I_{t+1} := I_t - 1$ if $\mathrm{op}_t = \mathrm{C}$:
1. $I_t \ge 1$ for all $0 \le t \le H - 1$, and $I_H = 0$ (hence $\mathrm{op}_{H-1} = \mathrm{C}$ and $I_{H-1} = 1$).
2. Set $n_{t+1} := 2 I_t - I_{t+1}$ (so $n_{t+1} = I_t - 1$ if $\mathrm{op}_t = \mathrm{B}$, and $n_{t+1} = I_t + 1$ if $\mathrm{op}_t = \mathrm{C}$), and $N := \sum_{t=1}^H n_t$.
3. Each $\mathcal{J}_t = ([\ell_{t,1}, r_{t,1}], \dots, [\ell_{t, n_t}, r_{t, n_t}])$ is a list of $n_t$ integer intervals of width $r_{t,k} - \ell_{t,k} \in \{0, 1\}$ with $\ell_{t,1} \le \dots \le \ell_{t,n_t}$ and $r_{t,1} \le \dots \le r_{t,n_t}$ and $\ell_{t,k} \ge 0$.

A *valid `B/C`-execution* of $\Pi$ is a sequence of finite multisets $X_0, \dots, X_H$ of integers with $X_0 = \{0\}$ (so $|X_t| = I_t$, $X_H = \emptyset$) and emitted leaf multisets $L_1, \dots, L_H$ such that for each $t = 0, \dots, H - 1$, some element $z_t^* \in X_t$ is chosen with:
- if $\mathrm{op}_t = \mathrm{B}$: $L_{t+1} = X_t \setminus \{z_t^*\}$ and $X_{t+1} = (X_t \setminus \{z_t^*\}) \uplus \{z_t^* + 1, z_t^* + 1\}$;
- if $\mathrm{op}_t = \mathrm{C}$: $L_{t+1} = X_t \uplus \{z_t^*\}$ and $X_{t+1} = X_t \setminus \{z_t^*\}$.

(Multiset removal $X \setminus \{z^*\}$ deletes one copy of $z^*$.) The execution *satisfies* $\Pi$ if for every $t \in \{1, \dots, H\}$, sorting $L_t$ in nondecreasing order as $z_{t,1} \le \dots \le z_{t,n_t}$ gives $z_{t,k} \in [\ell_{t,k}, r_{t,k}]$ for all $1 \le k \le n_t$. We say $\Pi$ is *satisfiable* if such an execution exists.

Notice that if a full binary tree $T$ has exactly $n_t$ leaves at each depth $t \in \{1, \dots, H\}$ (and hence $I_t$ internal nodes at each depth $t$), and at depth $t$ has $b_t$ branches, $p_t$ peels, and $c_t$ cherries, then $b_t + p_t + c_t = I_t$ and $2 b_t + p_t = I_{t+1}$, so
$$b_t = c_t + I_{t+1} - I_t \ge \max(0, I_{t+1} - I_t) =: b_t^* = \mathbf{1}[\mathrm{op}_t = \mathrm{B}]. \tag{2}$$
When $b_t = b_t^*$ for all $t$: if $\mathrm{op}_t = \mathrm{B}$ then $(b_t, p_t, c_t) = (1, I_t - 1, 0)$, and if $\mathrm{op}_t = \mathrm{C}$ then $(b_t, p_t, c_t) = (0, I_t - 1, 1)$. Thus the level-by-level internal and leaf coordinate multisets $(X_t, L_t)$ of $T$ form a valid `B/C`-execution of $\Pi$ (and conversely, every valid `B/C`-execution can be realized by a full binary tree $T$ by selecting one depth-$t$ internal node of coordinate $z_t^*$ as the unique branch or cherry and making the other $I_t - 1$ internal nodes peels).

### Step 2: Quadratic-to-Linear Potential Identity and Reduction to Variant 2

**Lemma 2.1 (Potential identity).** *For any `B/C`-interval profile $\Pi$, let $S_{\mathrm{const}, 0} := 0$ and $S_{\mathrm{const}, t} := 2 S_{\mathrm{const}, t-1} + 2 b_{t-1}^*$ for $1 \le t \le H$. Define*
$$C_{\mathrm{const}} := \sum_{t : b_t^* = 1} 2^{H-t-1}(4 S_{\mathrm{const}, t} + 2), \qquad \alpha_s := -2^{H-s+1} \bigl|\{t \in \{s, \dots, H-1\} : b_t^* = 1\}\bigr| - 2^{H-s+2} b_{s-1}^* \;\; (1 \le s \le H).$$
*Then every valid `B/C`-execution $(X_t, L_t)$ of $\Pi$ (with $LS_t := \sum_{z \in L_t} z$ and $LQ_t := \sum_{z \in L_t} z^2$) satisfies*
$$\sum_{t=1}^H 2^{H-t} LQ_t = C_{\mathrm{const}} + \sum_{s=1}^H \alpha_s LS_s. \tag{3}$$

*Proof.* Put $S_t := \sum_{z \in X_t} z$ and $Q_t := \sum_{z \in X_t} z^2$. Then $S_0 = Q_0 = S_H = Q_H = 0$. For each $0 \le t \le H - 1$:
- If $b_t^* = 1$ ($\mathrm{op}_t = \mathrm{B}$): $LS_{t+1} = S_t - z_t^*$ (so $z_t^* = S_t - LS_{t+1}$), $S_{t+1} = S_t - z_t^* + 2(z_t^* + 1) = 2 S_t + 2 - LS_{t+1}$, and $Q_{t+1} + LQ_{t+1} - 2 Q_t = 2(z_t^* + 1)^2 - 2(z_t^*)^2 = 4 z_t^* + 2 = 4 S_t - 4 LS_{t+1} + 2$.
- If $b_t^* = 0$ ($\mathrm{op}_t = \mathrm{C}$): $S_{t+1} + LS_{t+1} = 2 S_t$ and $Q_{t+1} + LQ_{t+1} - 2 Q_t = 0$.

In both cases $S_t = 2 S_{t-1} + 2 b_{t-1}^* - LS_t$; induction on $t$ yields $S_t = S_{\mathrm{const}, t} - \sum_{s=1}^t 2^{t-s} LS_s$. Multiplying the $Q$-recurrence by $2^{H-t-1}$ and summing over $t = 0, \dots, H - 1$, the left side telescopes to $Q_H - 2^H Q_0 + \sum_{t=1}^H 2^{H-t} LQ_t = \sum_{t=1}^H 2^{H-t} LQ_t$, while the right side equals
$$\sum_{t : b_t^* = 1} \Bigl(2^{H-t-1}(4 S_{\mathrm{const}, t} + 2) - \sum_{s=1}^t 2^{H-s+1} LS_s - 2^{H-t+1} LS_{t+1}\Bigr).$$
Collecting the coefficient of each $LS_s$ ($1 \le s \le H$; note $s = t + 1$ gives $-2^{H-s+2}$ when $b_{s-1}^* = 1$) gives (3). $\square$

**Lemma 2.2 (`B/C`-Interval Profile $\le_p$ Variant 2).** *Given a `B/C`-interval profile $\Pi$ of height $H$ with $N \ge 2$ leaves and $R_{\max} := \max_{t, k} r_{t, k}$, one can construct in time $\mathrm{poly}(H, N, \log(R_{\max} + 2))$ an instance of Cost-Function-Constrained BIP on $N$ elements with strictly positive weights $w_{t,k} > 0$, cost function $C(1) = M$ and $C(k) = M + 1$ ($2 \le k \le N$), and rational threshold $\tau = K / W_{\mathrm{tot}}$ that is a yes-instance iff $\Pi$ is satisfiable.*

*Proof.* For each $1 \le t \le H$ and $1 \le k \le n_t$, define
$$u_{t,k} := \alpha_t - 2^{H-t}(\ell_{t,k} + r_{t,k}), \qquad K_z := -C_{\mathrm{const}} - \sum_{t=1}^H \sum_{k=1}^{n_t} 2^{H-t} \ell_{t,k} r_{t,k}.$$
Since $\ell_{t,k} + r_{t,k}$ is nondecreasing in $k$, we have $u_{t,1} \ge u_{t,2} \ge \dots \ge u_{t,n_t}$. Let $U_{\max} := \max_{t,k} |u_{t,k}|$, and set
$$W_0 := 2 N^2 (U_{\max} + 1) + |K_z| + 1, \qquad w_{t,k} := W_0 \cdot 2^{H-t} + u_{t,k}, \qquad W_{\mathrm{tot}} := \sum_{t,k} w_{t,k},$$
$$B^* := \sum_{t=0}^{H-1} 2^{H-t} b_t^*, \qquad M := 4 N W_{\mathrm{tot}} + 1, \qquad K := M \sum_{t,k} w_{t,k} t + W_0 B^* + K_z.$$
Set $p_{t,k} := w_{t,k} / W_{\mathrm{tot}}$, $C(1) := M$, $C(k) := M + 1$ ($2 \le k \le N$), and $\tau := K / W_{\mathrm{tot}}$.

*Positivity and polynomial bit-length:* Clearly $w_{t,k} \ge W_0 - U_{\max} > 0$, $C$ is non-decreasing, and $S_{\mathrm{const}, t} \le 2^{t+1}$, so $C_{\mathrm{const}} \le H 2^{2H+2}$, $|\alpha_s| \le (H + 2) 2^{H+1}$, $U_{\max} \le (H + 2 R_{\max} + 2) 2^{H+1}$, and $|K_z| \le H 2^{2H+2} + N R_{\max}^2 2^H$. Hence every integer has $O(H + \log(N + R_{\max}))$ bits, computable in polynomial time. Note also that induction on $t$ gives $I_t 2^{-t} + \sum_{s=1}^t n_s 2^{-s} = 1$, so at $t = H$ we get $\sum_{t,k} 2^{-t} = 1$ and $\sum_{t,k} 2^{H-t} = 2^H$; thus $W_{\mathrm{tot}} = W_0 2^H + \sum u_{t,k} \ge W_0 2^H - N U_{\max} > \frac{1}{2} W_0 2^H$.

*Equivalence:* Note $\mathrm{cost}(T) \le K$ iff expected cost $\le \tau$.

- *($\Rightarrow$)* Let $(X_t, L_t)$ satisfy $\Pi$, realized by a full binary tree $T$ with $n_t$ leaves at depth $t$ and $b_t = b_t^*$ branches at depth $t$. At each depth $t$, sort the leaves' branch coordinates as $z_{t,1} \le \dots \le z_{t,n_t}$ and assign symbol $(t, k)$ to the $k$-th leaf. Every internal branch node at depth $t$ contributes $+1$ to $z_T(s, k)$ for all leaves $(s, k)$ in its subtree, whose $2^{H-s}$ weights sum to $2^{H-t}$ (since $T$ is full). Thus $\sum_{t,k} 2^{H-t} z_{t,k} = \sum_{t=0}^{H-1} 2^{H-t} b_t^* = B^*$. By (1) and Lemma 2.1,
  $$\mathrm{cost}(T) - K = \sum_{t,k} u_{t,k} z_{t,k} - K_z = \sum_{t=1}^H \sum_{k=1}^{n_t} 2^{H-t} (z_{t,k} - \ell_{t,k})(z_{t,k} - r_{t,k}) = 0,$$
  because $z_{t,k} \in [\ell_{t,k}, r_{t,k}]$ with $r_{t,k} - \ell_{t,k} \le 1$.

- *($\Leftarrow$)* Let $T$ be a full binary tree on the $N$ symbols with $\mathrm{cost}(T) \le K$. Put $d_{t,k} := d_T(t, k)$ and $\tilde{z}_{t,k} := z_T(t, k)$; note $1 \le d_{t,k} \le N - 1$ and $0 \le \tilde{z}_{t,k} \le N - 1$.
  1. *Forced depths:* Note that $N = \sum_{t=0}^{H-1} (2 I_t - I_{t+1}) = I_0 - I_H + \sum_{t=0}^{H-1} I_t = 1 + \sum_{t=0}^{H-1} I_t \ge H + 1$, so $H \le N - 1$. If $d_{t,k} \neq t$ for some $(t, k)$, then by Lemma 1 the integer $\sum_{t,k} 2^{H-t} (d_{t,k} - t)$ is at least $1$, so
     $$\sum_{t,k} w_{t,k} (d_{t,k} - t) \ge W_0 - N(N-1) U_{\max} \ge 1.$$
     Since $B^* \le H \cdot 2^H < 2 N W_{\mathrm{tot}} / W_0$ (as $W_{\mathrm{tot}} > \frac{1}{2} W_0 2^H$) and $|K_z| < W_0 < W_{\mathrm{tot}}$, we have $W_0 B^* + K_z < (2N + 1) W_{\mathrm{tot}} < M$, while $\sum w_{t,k} \tilde{z}_{t,k} \ge 0$, yielding $\mathrm{cost}(T) \ge M \sum w_{t,k} t + M > K$, contradiction. Hence $d_{t,k} = t$ for all $(t, k)$, so $T$ has exactly $n_t$ leaves and $I_t$ internal nodes at every depth $t$.
  2. *Forced branch counts:* As above, $\sum_{t,k} 2^{H-t} \tilde{z}_{t,k} = \sum_{t=0}^{H-1} 2^{H-t} b_t$. By (2), $b_t \ge b_t^*$ for all $t$. If $b_t > b_t^*$ for some $t \le H - 1$, then $\sum_{t=0}^{H-1} 2^{H-t} b_t \ge B^* + 2^{H-t} \ge B^* + 2$, so
     $$\mathrm{cost}(T) - K \ge 2 W_0 + \sum_{t,k} u_{t,k} \tilde{z}_{t,k} - K_z \ge 2 W_0 - N(N-1) U_{\max} - |K_z| > 0,$$
     contradiction. Thus $b_t = b_t^*$ for all $t$, and the branch coordinates of $T$ form a valid `B/C`-execution $(X_t, L_t)$ of $\Pi$.
  3. *Interval satisfaction:* At each depth $t$, let $z_{t,1} \le \dots \le z_{t,n_t}$ be the sorted elements of $L_t$. Since $u_{t,1} \ge \dots \ge u_{t,n_t}$, the rearrangement inequality gives $\sum_k u_{t,k} \tilde{z}_{t,k} \ge \sum_k u_{t,k} z_{t,k}$. By Lemma 2.1,
     $$0 \ge \mathrm{cost}(T) - K \ge \sum_{t,k} u_{t,k} z_{t,k} - K_z = \sum_{t=1}^H \sum_{k=1}^{n_t} 2^{H-t} (z_{t,k} - \ell_{t,k})(z_{t,k} - r_{t,k}).$$
     Since $z_{t,k}, \ell_{t,k}, r_{t,k} \in \mathbb{Z}$ and $r_{t,k} - \ell_{t,k} \in \{0, 1\}$, every summand is $\ge 0$ and vanishes iff $z_{t,k} \in [\ell_{t,k}, r_{t,k}]$. Hence $(X_t, L_t)$ satisfies $\Pi$. $\square$

### Step 3: Bystander Isolation and 9 Primitive Local Gadgets

**Lemma 2.3 (Bystander isolation).** *Consider a single step $(\mathrm{op}, \mathcal{J})$ with $\mathcal{J} = \mathcal{L} \mathbin{\Vert} \mathcal{J}_{\mathrm{loc}} \mathbin{\Vert} \mathcal{R}$ (concatenation of lists of nondecreasing width-$\le 1$ intervals) applied to a multiset $X = L \uplus M \uplus R$, where $|L| = |\mathcal{L}|$, $|R| = |\mathcal{R}|$, and $|M| = k \ge 1$. Suppose integers $a \le b < c$ satisfy:*
1. *Every element of $L$ and every endpoint of $\mathcal{L}$ is $\le a - 1$; moreover $\mathrm{sort}(L)$ satisfies $\mathcal{L}$.*
2. *Every element of $R$ and every endpoint of $\mathcal{R}$ is $\ge c$; moreover $\mathrm{sort}(R)$ satisfies $\mathcal{R}$.*
3. *Every element of $M$ and every endpoint of $\mathcal{J}_{\mathrm{loc}}$ lies in $[a, b]$.*

*Then a choice $z^* \in X$ yields a sorted leaf multiset satisfying $\mathcal{J}$ iff $z^* \in M$ and the local leaf multiset ($M \setminus \{z^*\}$ for $\mathrm{op} = \mathrm{B}$; $M \uplus \{z^*\}$ for $\mathrm{op} = \mathrm{C}$) satisfies $\mathcal{J}_{\mathrm{loc}}$. In that case, the next state is $X' = L \uplus M' \uplus R$ where $M'$ is the local successor state, with $L$ and $R$ unchanged.*

*Proof.* First suppose $z^* \in M$. Then the emitted leaves partition into $L$ (all $\le a - 1$), the local leaves (all in $[a, b]$), and $R$ (all $\ge c$). Because $a - 1 < a \le b < c$, sorting the emitted leaves is simply the concatenation of $\mathrm{sort}(L)$, the sorted local leaves, and $\mathrm{sort}(R)$, so $\mathcal{J}$ is satisfied iff the local leaves satisfy $\mathcal{J}_{\mathrm{loc}}$, and $L, R$ are untouched.

Conversely, suppose $z^* \notin M$:
- If $\mathrm{op} = \mathrm{B}$ and $z^* \in L$, then $|\mathcal{L}| \ge |L| \ge 1$, and the emitted leaves contain only $|L| - 1$ elements $\le a - 1$; thus the $|L|$-th smallest leaf lies in $M \cup R$ and is $\ge a > \max \mathcal{L}_{|L|}$, contradiction. If $\mathrm{op} = \mathrm{B}$ and $z^* \in R$, then $|R| \ge 1$ and the emitted leaves contain $|L| + k$ elements $\le b$; thus the $(|L| + k)$-th smallest leaf (which lands in $\mathcal{R}_1$, since $|\mathcal{J}_{\mathrm{loc}}| = k - 1$) is $\le b < c \le \min \mathcal{R}_1$, contradiction.
- If $\mathrm{op} = \mathrm{C}$ and $z^* \in L$, then $|\mathcal{J}_{\mathrm{loc}}| = k + 1 \ge 2$, and the emitted leaves contain $|L| + 1$ elements $\le a - 1$; thus the $(|L| + 1)$-th smallest leaf (landing in $(\mathcal{J}_{\mathrm{loc}})_1$) is $\le a - 1 < a \le \min (\mathcal{J}_{\mathrm{loc}})_1$, contradiction. If $\mathrm{op} = \mathrm{C}$ and $z^* \in R$, then the emitted leaves contain $|R| + 1$ elements $\ge c$; thus the $(|L| + k + 1)$-th smallest leaf (landing in $(\mathcal{J}_{\mathrm{loc}})_{k+1}$) is $\ge c > b \ge \max (\mathcal{J}_{\mathrm{loc}})_{k+1}$, contradiction. $\square$

Below we list nine local gadgets (written relative to base $0$; adding $\delta \in \mathbb{Z}_{\ge 0}$ shifts all intervals and coordinates by $\delta$). A *known register* at base $r$ represents the singleton $\{r\}$ (interval $[r, r]$); a *bit register* at base $r$ storing $b \in \{0, 1\}$ represents $\{r + b\}$ (interval $[r, r + 1]$). For each gadget we specify the bounding window $[0, b_{\max}]$ containing all local leaf intervals and all local elements appearing at the start of every step (even on adversarial branches prior to elimination!), so Lemma 2.3 applies whenever the nearest left bystander interval ends at $\le \delta - 1$ and the nearest right bystander interval starts at $\ge \delta + b_{\max} + 1$.

**Lemma 2.4 (Nine primitive gadgets).** *Let $\mathrm{Reach}(G, M_0)$ denote the set of all multisets reachable from local starting multiset $M_0$ by following a local gadget's steps while satisfying every step's leaf intervals. Each gadget below is nondecreasing in both interval endpoints, has width $\le 1$, stays inside $[0, b_{\max}]$ before every step, and achieves the exact relation stated:*

1. **`Inc` ($b_{\max} = 2$):** $\mathrm{B}: ()$; $\;\mathrm{C}: [1,2]^3$. For $b \in \{0, 1\}$, $\mathrm{Reach}(\{b\}) = \{\{1+b\}\}$.
   *Check:* $\mathrm{B}$ sends $\{b\} \to \{1+b, 1+b\} \subseteq [0, 2]$; $\mathrm{C}$ duplicates $1+b$ (leaves $(1+b)^3 \in [1,2]^3$) and yields $\{1+b\}$.
2. **`IncK` ($b_{\max} = 1$):** $\mathrm{B}: ()$; $\;\mathrm{C}: [1,1]^3$. $\mathrm{Reach}(\{0\}) = \{\{1\}\}$. *(Same, with $b = 0$.)*
3. **`Del` ($b_{\max} = 1$):** $\mathrm{C}: [0,1]^2$. For $b \in \{0, 1\}$, $\mathrm{Reach}(\{b\}) = \{\emptyset\}$.
4. **`Assert1` ($b_{\max} = 1$):** $\mathrm{C}: [1,1]^2$. $\mathrm{Reach}(\{0\}) = \emptyset$; $\mathrm{Reach}(\{1\}) = \{\emptyset\}$.
5. **`Copy` ($b_{\max} = 5$):** $\mathrm{B}: ()$; $\;\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,2],[2,3]^3$; $\;\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,2],[3,4]^3$. For $b \in \{0, 1\}$, $\mathrm{Reach}(\{b\}) = \{\{1+b, 3+b\}\}$.
   *Check:*
   - $b = 0$: $\{0\} \xrightarrow{\mathrm{B}} \{1,1\} \xrightarrow{\mathrm{B}} \{1,2,2\}$ (leaf $1$) $\xrightarrow{\mathrm{C}} \{1,2\}$ (killing $1$ gives leaves $1,1,2,2$, failing slot $2$ $[2,3]$) $\xrightarrow{\mathrm{B}} \{\{1,3,3\}, \{2,2,2\}\}$ (leaves $1, 2 \in [1,2]$) $\xrightarrow{\mathrm{C}} \{1,3\}$ ($\{2,2,2\}$ has no element in $[3,4]$; killing $1$ in $\{1,3,3\}$ gives $1,1,3,3$, failing slot $2$ $[3,4]$).
   - $b = 1$: $\{1\} \xrightarrow{\mathrm{B}} \{2,2\} \xrightarrow{\mathrm{B}} \{2,3,3\}$ (leaf $2$) $\xrightarrow{\mathrm{C}} \{\{2,3\}, \{3,3\}\}$ $\xrightarrow{\mathrm{B}} \{2,4,4\}$ ($\{3,3\}$ emits leaf $3 \notin [1,2]$; picking $2$ in $\{2,3\}$ emits leaf $3 \notin [1,2]$; picking $3$ emits leaf $2$ and gives $\{2,4,4\}$) $\xrightarrow{\mathrm{C}} \{2,4\}$ (killing $2$ gives $2,2,4,4$, failing slot $2$ $[3,4]$).
   *(Every intermediate element is $\le 4 \le 5$.)*
6. **`CopyK` ($b_{\max} = 4$):** $\mathrm{B}: ()$; $\;\mathrm{B}: [1,1]$; $\;\mathrm{C}: [1,1],[2,2]^3$; $\;\mathrm{B}: [1,1]$; $\;\mathrm{C}: [1,1],[3,3]^3$. $\mathrm{Reach}(\{0\}) = \{\{1, 3\}\}$.
   *Check:* $\{0\} \to \{1,1\} \to \{1,2,2\}$ (leaf $1$) $\to \{1,2\}$ (must kill $2$) $\to \{1,3,3\}$ (must leave $1$) $\to \{1,3\}$ (must kill $3$). *(All elements $\le 3 \le 4$.)*
7. **`Choose` ($b_{\max} = 4$):** $\mathrm{B}: ()$; $\;\mathrm{B}: [1,1]$; $\;\mathrm{C}: [1,1],[2,2]^3$; $\;\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,2],[2,3]^3$; $\;\mathrm{C}: [1,2],[2,3]^2$. $\mathrm{Reach}(\{0\}) = \{\{1\}, \{2\}\}$.
   *Check:* First 3 steps force $\{1, 2\}$. Step 4 ($\mathrm{B}$): picking $1$ emits $2 \in [1,2]$ and yields $\{2,2,2\}$; picking $2$ emits $1 \in [1,2]$ and yields $\{1,3,3\}$. Step 5 ($\mathrm{C}$): $\{2,2,2\} \to \{2,2\}$; $\{1,3,3\} \to \{1,3\}$ (killing $1$ gives $1,1,3,3$, failing slot $2$ $[2,3]$). Step 6 ($\mathrm{C}$): $\{2,2\} \to \{2\}$; $\{1,3\} \to \{1\}$ (killing $1$ gives $1,1,3$, failing slot $2$). *(All elements $\le 3 \le 4$.)*
8. **`Pass` ($b_{\max} = 4$):** $\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,1]^3,[1,2]$; $\;\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,2],[2,2]^3$; $\;\mathrm{B}: [1,2]$; $\;\mathrm{C}: [1,2],[3,3]^3$. For $b \in \{0, 1\}$, $\mathrm{Reach}(\{0, 1+b\}) = \{\{1+b, 3\}\}$.
   *Check:*
   - $b = 0$: $\{0,1\} \xrightarrow{\mathrm{B}} \{1,1,1\}$ (must pick $0$, leaving $1$; picking $1$ leaves $0 \notin [1,2]$) $\xrightarrow{\mathrm{C}} \{1,1\} \xrightarrow{\mathrm{B}} \{1,2,2\} \xrightarrow{\mathrm{C}} \{1,2\}$ (killing $1$ gives $1,1,2,2$, failing slot $2$ $[2,2]$) $\xrightarrow{\mathrm{B}} \{\{1,3,3\}, \{2,2,2\}\} \xrightarrow{\mathrm{C}} \{1,3\}$ ($\{2,2,2\}$ fails $[3,3]$; killing $1$ gives $1,1,3,3$, failing slot $2$).
   - $b = 1$: $\{0,2\} \xrightarrow{\mathrm{B}} \{1,1,2\}$ (must pick $0$, leaving $2$) $\xrightarrow{\mathrm{C}} \{1,2\}$ (killing $2$ gives $1,1,2,2$, failing slot $3$ $[1,1]$) $\xrightarrow{\mathrm{B}} \{\{2,2,2\}, \{1,3,3\}\}$ $\xrightarrow{\mathrm{C}} \{2,2\}$ ($\{1,3,3\}$ has $3 \notin [2,2]$) $\xrightarrow{\mathrm{B}} \{2,3,3\} \xrightarrow{\mathrm{C}} \{2,3\}$ (killing $2$ gives $2,2,3,3$, failing slot $2$).
   *(All elements $\le 3 \le 4$.)*
9. **`CheckNAND` ($b_{\max} = 6$):** 13 steps on $M_0 = \{a, 2+b, 4+c\}$ ($a, b, c \in \{0, 1\}$):
   - $s_1$: $\mathrm{B}: [0,1],[4,5]$; $\quad s_2$: $\mathrm{C}: [0,1],[3,4]^3,[4,5]$;
   - $s_3$: $\mathrm{B}: [3,4],[4,5]$; $\quad s_4$: $\mathrm{C}: [1,2]^3,[3,4],[4,5]$;
   - $s_5$: $\mathrm{B}: [3,4],[4,5]$; $\quad s_6$: $\mathrm{C}: [2,3]^3,[3,4],[4,5]$;
   - $s_7$: $\mathrm{B}: [3,4],[4,5]$; $\quad s_8$: $\mathrm{C}: [3,4]^3,[4,4],[4,5]$;
   - $s_9$: $\mathrm{B}: [3,4],[4,5]$; $\quad s_{10}$: $\mathrm{C}: [3,4],[4,4],[4,5]^2,[5,5]$;
   - $s_{11}$: $\mathrm{C}: [3,4],[4,5]^2,[5,5]$; $\quad s_{12}$: $\mathrm{C}: [3,4],[4,5]^2$; $\quad s_{13}$: $\mathrm{C}: [3,4],[4,5]$.

   We claim $\mathrm{Reach}(\{a, 2+b, 4+c\}) = \{\emptyset\}$ iff $a = \mathrm{NAND}(b, c) := 1 - bc$ (and $\emptyset$ otherwise), with all elements in $[0, 5]$ before every $\mathrm{B}$-step and in $[0, 6]$ before every $\mathrm{C}$-step. Indeed, every $\mathrm{B}$-step produces elements $\le 1 + \max M \le 6$, and every $\mathrm{C}$-step forces all surviving elements into $[0, 5]$ (since every leaf interval lies in $[0, 5]$ and $X \subseteq L$ in a $\mathrm{C}$-step). Writing $\mathcal{R}_k$ for the reachable set after step $s_k$ (each verified directly from the 3-element multiset transitions and independently exhaustively checked by `verify.py`):
   - **Alignment ($s_1$–$s_6$):** In $s_1$, since $a \le 1 < 2 + b \le 3 < 4 + c$, the sole choice whose remaining leaves fit $[0,1],[4,5]$ is branching $2 + b$, giving $\{a, 3+b, 3+b, 4+c\}$. In $s_2$ ($[0,1],[3,4]^3,[4,5]$), killing $a$ violates slot $2$, killing $3 + b$ always yields $\{a, 3+b, 4+c\}$, and killing $4 + c$ passes slot $4$ iff $c = 0$ (yielding $\{a, 3+b, 3+b\}$, which equals $\{a, 3, 3\}$ when $b = c = 0$ and coincides with $\{a, 4, 4\}$ when $b = 1, c = 0$). In $s_3$ ($[3,4],[4,5]$), $\{a, 3, 3\}$ lacks any element in $[4, 5]$ and dies; on $\{a, 3+b, 4+c\}$, since $a \le 1$, we must branch $a$, yielding $\{1+a, 1+a, 3+b, 4+c\}$. In $s_4$ ($[1,2]^3,[3,4],[4,5]$), slot $3$ forces killing $1 + a$ (as $3 + b \ge 3$), giving $\mathcal{R}_4 = \{\{1+a, 3+b, 4+c\}\}$ for all $(a, b, c)$. In $s_5$ ($[3,4],[4,5]$), since $1 + a \le 2$, we must branch $1 + a$, yielding $\{2+a, 2+a, 3+b, 4+c\}$. Applying $s_6$ ($[2,3]^3,[3,4],[4,5]$) allows killing $2 + a$ always, killing $3 + b$ iff $b = 0$, and killing $4 + c$ iff $b = c = 0$:
     - $(0,0,0)$: $\mathcal{R}_4 = \{\{1,3,4\}\} \xrightarrow{s_5} \{\{2,2,3,4\}\} \xrightarrow{s_6} \{\{2,2,3\}, \{2,2,4\}, \{2,3,4\}\}$.
     - $(0,0,1)$: $\{1,3,5\} \xrightarrow{s_5} \{\{2,2,3,5\}\} \xrightarrow{s_6} \{\{2,2,5\}, \{2,3,5\}\}$.
     - $(0,1,0)$: $\{1,4,4\} \xrightarrow{s_5} \{\{2,2,4,4\}\} \xrightarrow{s_6} \{\{2,4,4\}\}$.
     - $(0,1,1)$: $\{1,4,5\} \xrightarrow{s_5} \{\{2,2,4,5\}\} \xrightarrow{s_6} \{\{2,4,5\}\}$.
     - $(1,0,0)$: $\{2,3,4\} \xrightarrow{s_5} \{\{3,3,3,4\}\} \xrightarrow{s_6} \{\{3,3,3\}, \{3,3,4\}\}$.
     - $(1,0,1)$: $\{2,3,5\} \xrightarrow{s_5} \{\{3,3,3,5\}\} \xrightarrow{s_6} \{\{3,3,5\}\}$.
     - $(1,1,0)$: $\{2,4,4\} \xrightarrow{s_5} \{\{3,3,4,4\}\} \xrightarrow{s_6} \{\{3,4,4\}\}$.
     - $(1,1,1)$: $\{2,4,5\} \xrightarrow{s_5} \{\{3,3,4,5\}\} \xrightarrow{s_6} \{\{3,4,5\}\}$.
   - **Evaluation ($s_7$–$s_{13}$):** First verify the 4 **rejecting** triples:
     - $(0,0,0)$: from $\mathcal{R}_6$, $\{2,2,3\}$ has no leaf in $[4,5]$; $\{2,2,4\}$ only yields leaves $(2,2)$ or $(2,4) \notin [3,4]\times[4,5]$; $\{2,3,4\}$ must branch $2$ to $\{3,3,3,4\}$; in $s_8$, slot $4$ is $[4,4]$ and slot $5$ is $[4,5]$, forcing $\{3,3,3,4\}$ to kill $4 \to \mathcal{R}_8 = \{\{3,3,3\}\}$, which has no leaf in $[4,5]$ at $s_9$, so $\mathcal{R}_9 = \emptyset$.
     - $(0,0,1)$: $\{2,2,5\}$ fails $s_7$ (no leaf in $[3,4]$); $\{2,3,5\}$ must branch $2 \to \{3,3,3,5\}$, which has no $4$ and so fails $s_8$ slot $4$ $[4,4]$ ($\mathcal{R}_8 = \emptyset$).
     - $(0,1,0)$: $\{2,4,4\} \xrightarrow{s_7} \{3,3,4,4\} \xrightarrow{s_8} \mathcal{R}_8 = \{\{3,3,4\}, \{3,4,4\}\}$. In $s_9$ ($[3,4],[4,5]$): from $\{3,3,4\}$, branching $4$ leaves $(3,3)$ (fails slot $2$), while branching $3$ leaves $(3,4)$ and gives $\{3,4,4,4\}$, which has no $5$ and dies at $s_{10}$ slot $5$ $[5,5]$; from $\{3,4,4\}$, branching $3$ gives $\{4,4,4,4\}$ (dies at $s_{10}$, no $5$) and branching $4$ leaves $(3,4)$ and gives $\{3,4,5,5\}$. At $s_{10}$ ($[3,4],[4,4],[4,5]^2,[5,5]$), $\{3,4,5,5\}$ kills $5 \to \{3,4,5\}$ or $4 \to \{3,5,5\}$ (killing $3$ gives $3,3,4,5,5$, failing slot $2$), so $\mathcal{R}_{10} = \{\{3,4,5\}, \{3,5,5\}\}$. At $s_{11}$ ($[3,4],[4,5]^2,[5,5]$), killing $3$ violates slot $2$ in both multisets; killing $5$ in $\{3,4,5\}$ gives $\{3,4\}$, and killing $4$ in $\{3,4,5\}$ or $5$ in $\{3,5,5\}$ gives $\{3,5\}$, so $\mathcal{R}_{11} = \{\{3,4\}, \{3,5\}\}$. At $s_{12}$ ($[3,4],[4,5]^2$), killing $3$ violates slot $2$ in both, forcing $\mathcal{R}_{12} = \{\{3\}\}$, which fails $s_{13}$ ($[3,4],[4,5]$) since leaves $(3,3)$ miss slot $2$. Hence $\mathcal{R}_{13} = \emptyset$.
     - $(1,1,1)$: $\{3,4,5\} \xrightarrow{s_7} \{4,4,4,5\}$ (branching $4$ leaves $(3,5)$, giving $\{3,5,5,5\}$, which has no $4$ and dies at $s_8$ slot $4$ $[4,4]$; branching $5$ leaves $(3,4)$ and gives $\{3,4,6,6\}$, dying at $s_8$ since $6 > 5$). At $s_8$, $\{4,4,4,5\}$ must kill $4 \to \mathcal{R}_8 = \{\{4,4,5\}\}$ (killing $5$ gives $4,4,4,5,5$, failing slot $4$ $[4,4]$). At $s_9$: branching $4$ leaves $(4,5)$ and gives $\{4,5,5,5\}$; branching $5$ leaves $(4,4)$ and gives $\{4,4,6,6\}$ (dies at $s_{10}$ since $6 > 5$). At $s_{10}$, $\{4,5,5,5\}$ must kill $4 \to \mathcal{R}_{10} = \{\{5,5,5\}\}$ (killing $5$ gives $4,5,5,5,5$, failing slot $2$ $[4,4]$). Then $\{5,5,5\}$ fails $s_{11}$ slot $1$ $[3,4]$! Hence $\mathcal{R}_{13} = \emptyset$.
   - Now verify the 4 **accepting** triples (each admits an explicit surviving witness from $\mathcal{R}_6$ to $\emptyset$; write `br` for branch and `ch` for cherry):
     - $(0,1,1)$: $\{2,4,5\} \xrightarrow{s_7:\,\mathrm{br}\,2} \{3,3,4,5\}$ (leaves $4,5$) $\xrightarrow{s_8:\,\mathrm{ch}\,3} \{3,4,5\}$ (leaves $3,3,3,4,5$) $\xrightarrow{s_9:\,\mathrm{br}\,3} \{4,4,4,5\}$ (leaves $4,5$) $\xrightarrow{s_{10}:\,\mathrm{ch}\,4} \{4,4,5\}$ (leaves $4,4,4,4,5$) $\xrightarrow{s_{11}:\,\mathrm{ch}\,4} \{4,5\}$ (leaves $4,4,4,5$) $\xrightarrow{s_{12}:\,\mathrm{ch}\,5} \{4\}$ (leaves $4,5,5$) $\xrightarrow{s_{13}:\,\mathrm{ch}\,4} \emptyset$ (leaves $4,4$).
     - $(1,0,0)$: $\{3,3,4\} \xrightarrow{s_7:\,\mathrm{br}\,3} \{3,4,4,4\}$ (leaves $3,4$) $\xrightarrow{s_8:\,\mathrm{ch}\,3} \{4,4,4\}$ (leaves $3,3,4,4,4$) $\xrightarrow{s_9:\,\mathrm{br}\,4} \{4,4,5,5\}$ (leaves $4,4$) $\xrightarrow{s_{10}:\,\mathrm{ch}\,5} \{4,4,5\}$ (leaves $4,4,5,5,5$) $\xrightarrow{s_{11}:\,\mathrm{ch}\,4} \{4,5\} \xrightarrow{s_{12}:\,\mathrm{ch}\,5} \{4\} \xrightarrow{s_{13}:\,\mathrm{ch}\,4} \emptyset$.
     - $(1,0,1)$: $\{3,3,5\} \xrightarrow{s_7:\,\mathrm{br}\,3} \{3,4,4,5\}$ (leaves $3,5$) $\xrightarrow{s_8:\,\mathrm{ch}\,4} \{3,4,5\}$ (leaves $3,4,4,4,5$), then follow the $(0,1,1)$ witness from $\{3,4,5\}$ at $s_9$ to $\emptyset$.
     - $(1,1,0)$: $\{3,4,4\} \xrightarrow{s_7:\,\mathrm{br}\,3} \{4,4,4,4\}$ (leaves $4,4$) $\xrightarrow{s_8:\,\mathrm{ch}\,4} \{4,4,4\}$ (leaves $4,4,4,4,4$), then follow the $(1,0,0)$ witness from $\{4,4,4\}$ at $s_9$ to $\emptyset$. $\square$

### Step 4: Compiling 3-SAT into a `B/C`-Interval Profile

Maintain a list of registers $(r_0, \tau_0), (r_1, \tau_1), \dots, (r_{p-1}, \tau_{p-1})$ where $r_j \in \mathbb{Z}_{\ge 0}$ is the base, $\tau_j \in \{\mathrm{known}, \mathrm{bit}\}$, and the register interval is $I_j := [r_j, r_j + \mathbf{1}[\tau_j = \mathrm{bit}]]$. Start with $p = 1$, $(r_0, \tau_0) = (0, \mathrm{known})$ (a permanent reserve known register at index $0$, matching $X_0 = \{0\}$). Maintain the spacing invariant $r_{j} \ge r_{j-1} + 2$ for all $1 \le j \le p - 1$ (so every consecutive pair of register intervals is strictly disjoint: $\max I_{j-1} \le r_j - 1$).

**Gap-opening helper `EnsureGapAfter(idx, target)`:** Given `idx` $< p - 1$ with $r_{\mathrm{idx}+1} < \mathrm{target}$, define $T_{\mathrm{idx}+1} := \mathrm{target}$ and, for $j = \mathrm{idx} + 2, \dots, p - 1$, $T_j := \max(r_j, T_{j-1} + s_{j-1})$ where $s_{j-1} = 4$ if $\tau_{j-1} = \mathrm{bit}$ and $s_{j-1} = 3$ if $\tau_{j-1} = \mathrm{known}$. Then, in reverse order $j = p - 1, p - 2, \dots, \mathrm{idx} + 1$, apply `Inc` (if bit) or `IncK` (if known) $T_j - r_j$ times to register $j$. By Lemma 2.3 (with $b_{\max} + 1 = 3$ for `Inc` and $2$ for `IncK`), every application is strictly isolated since $r_{j+1} = T_{j+1} \ge T_j + s_j > (T_j - 1) + (b_{\max} + 1)$ and $\max I_{j-1} \le r_j - 1$. Afterward, $r_{\mathrm{idx}+1} = \mathrm{target}$ and $r_j - r_{j-1} \ge 2$ is preserved. Note by induction on $j$ that since $r_j - r_{j-1} \ge 2$ and $s_{j-1} \le 4$, we have $T_j - r_j \le (T_{j-1} - r_{j-1}) + 2 \le (\mathrm{target} - r_{\mathrm{idx}+1}) + 2p$.

**Derived macro-operations** (each invoking `EnsureGapAfter` on its rightmost operated register with $\mathrm{target} = r_{\mathrm{left}} + b_{\max} + 1$, preserving the spacing invariant $r_j - r_{j-1} \ge 2$):
- `Copy(i)`: requires gap $6$ after $i$, applies `Copy` to replace bit $x$ at $r_i$ by two identical bits $(x, x)$ at $r_i + 1, r_i + 3$ (and `CopyK(i)` with gap $5$ replaces known $r_i$ by knowns at $r_i + 1, r_i + 3$).
- `Choose(i)`: requires gap $5$ after known $i$, replaces it by a bit at $r_i + 1$ accepting both values in $\{0, 1\}$.
- `PassRight(i)` (known $i$, bit $i + 1$): repeatedly apply `IncK(i)` until $r_{i+1} - r_i = 1$ (valid by Lemma 2.3 since `IncK` has $b_{\max} = 1$, so whenever $r_{i+1} \ge r_i + 2$ the right bystander starts at $\ge r_i + b_{\max} + 1$; call `EnsureGapAfter` first when $r_{i+1} \ge r_i + 3$, and apply `IncK` directly when $r_{i+1} = r_i + 2$). Then, letting $r_i$ denote the updated base after the `IncK` loop (when $r_{i+1} = r_i + 1$), call `EnsureGapAfter(i + 1, r_i + 5)` (which modifies only indices $\ge i + 2$, preserving $r_j \ge r_{j-1} + 2$ there while $\max I_i = r_i < r_i + 1 = \min I_{i+1}$ maintains strict separation of all bystander intervals) and apply `Pass` to turn $(\text{known } r_i, \text{bit } r_i + 1)$ into $(\text{bit } r_i + 1, \text{known } r_i + 3)$.
- `InsertFreeBit(pos)` ($1 \le \mathrm{pos} \le p$): run `CopyK(0)`, then `PassRight(1), PassRight(2), ..., PassRight(pos - 1)`, then `Choose(pos)`. Inserts a freely chosen bit $b \in \{0, 1\}$ at index `pos`, leaving all other registers' values untouched.
- `AlignBitGap2(i)` (bits $i, i + 1$): repeatedly apply `Inc(i)` until $r_{i+1} - r_i = 2$ (calling `EnsureGapAfter` when $r_{i+1} \ge r_i + 4$, and applying `Inc` directly when $r_{i+1} = r_i + 3$, which is isolated by Lemma 2.3 since `Inc` has $b_{\max} = 2 < 3$).
- `CheckNAND(i)` (bits $i, i+1, i+2$): run `AlignBitGap2(i + 1)`, then `AlignBitGap2(i)` (giving bases $r_i, r_i + 2, r_i + 4$), call `EnsureGapAfter(i + 2, r_i + 7)`, and apply `CheckNAND` (deleting all 3 registers iff the 3 bits satisfy $a = 1 - bc$).
- `NAND(i)` (bits $b, c$ at $i, i+1$): run `InsertFreeBit(i)` (giving $a, b, c$), `Copy(i)` (giving $a, a, b, c$), and `CheckNAND(i + 1)` (leaving a single bit $a = \mathrm{NAND}(b, c)$ at $i$).
- `NOT(i)`: run `Copy(i)` then `NAND(i)`.
- `XOR(i)` (bits $x, y$ at $i, i+1$): `Copy(i+1)`, `Copy(i)` $\to (x, x, y, y)$; `NAND(i+1)` $\to (x, u, y)$; `Copy(i+1)` $\to (x, u, u, y)$; `NAND(i)`, `NAND(i+1)` $\to (v, w)$; `NAND(i)` $\to x \oplus y$. (Here $u = \neg(x \wedge y)$, $v = \neg(x \wedge u)$, $w = \neg(u \wedge y)$, $\neg(v \wedge w) = (x \wedge \neg(x \wedge y)) \vee (y \wedge \neg(x \wedge y)) = x \oplus y$.)
- `Swap(i)` (bits $x, y$ at $i, i+1$): `Copy(i+1)`, `Copy(i)` $\to (x, x, y, y)$; `XOR(i+1)` $\to (x, x \oplus y, y)$; `Copy(i+1)` $\to (x, x \oplus y, x \oplus y, y)$; `XOR(i)`, `XOR(i+1)` $\to (y, x)$. (Uses $x \oplus (x \oplus y) = y$ and $(x \oplus y) \oplus y = x$.)
- `Delete(i)` / `Assert1(i)`: call `EnsureGapAfter(i, r_i + 3)` and apply `Del` / `Assert1`.

**3-SAT compilation.** Given a 3-SAT formula $\varphi$ on $n_0 \ge 1$ variables $x_0, \dots, x_{n_0 - 1}$ and $m_0 \ge 1$ clauses $C_1, \dots, C_{m_0}$ (each a triple of literals, possibly with repeated variables; $m_0 = 0$ is trivially mapped to a fixed yes-instance):
1. Call `InsertFreeBit(1)` $n_0$ times to produce bit registers holding an arbitrary assignment $(x_0, \dots, x_{n_0 - 1}) \in \{0, 1\}^{n_0}$ at indices $1, \dots, n_0$ (with reserve known register at index $0$).
2. For each clause $C_q = ((\nu_0, \sigma_0), (\nu_1, \sigma_1), (\nu_2, \sigma_2))$ ($\nu_s \in \{0, \dots, n_0 - 1\}$, $\sigma_s \in \{+, -\}$):
   - For $s = 0, 1, 2$: call `Copy(1 + \nu_s)` (placing a fresh copy of $x_{\nu_s}$ at $2 + \nu_s$), call `Swap(j)` for $j = 2 + \nu_s, \dots, n_0 + s$ to move that copy to index $n_0 + 1 + s$, and if $\sigma_s = -$ call `NOT(n_0 + 1 + s)`.
   - Compute $\ell_0 \vee \ell_1 \vee \ell_2$ at index $q_0 := n_0 + 1$ via `NOT(q_0)`, `NOT(q_0 + 1)`, `NAND(q_0)`, `NOT(q_0)`, `NOT(q_0 + 1)`, `NAND(q_0)`, then call `Assert1(q_0)` (which deletes the result and accepts iff $\ell_0 \vee \ell_1 \vee \ell_2 = 1$).
   *(Throughout, $(x_0, \dots, x_{n_0-1})$ stays intact at indices $1, \dots, n_0$, and at most $p \le n_0 + 12$ registers exist simultaneously.)*
3. Call `Delete(p - 1)` $n_0$ times to remove $x_{n_0 - 1}, \dots, x_0$, leaving only the single reserve known register $(r_0, \mathrm{known})$. Append a final step $(\mathrm{C}, ([r_0, r_0], [r_0, r_0]))$, bringing $I_H = 0$.

**Correctness.** By Lemmas 2.3 and 2.4 and induction over the macro-operations, a satisfying execution of $\Pi_\varphi$ exists iff there exists a choice of the initial $n_0$ bits $(x_0, \dots, x_{n_0 - 1}) \in \{0, 1\}^{n_0}$ such that all $m_0$ calls to `Assert1` succeed (and every intermediate free bit created inside `NAND(b, c)` equals $\mathrm{NAND}(b, c)$), i.e., iff $\varphi$ is satisfiable.

**Polynomial size.** At every moment $p \le n_0 + 12 = O(n_0)$, and inside each primitive gadget the number of active elements increases by at most $1$, so $I_t \le n_0 + 13$. Each `Swap` executes $O(1)$ `NAND`s and `Copy`s; each `NAND` calls `InsertFreeBit` once ($O(n_0)$ `PassRight`s). Over all $m_0$ clauses, there are $O(m_0 n_0)$ `Swap`s and hence $O(m_0 n_0^2)$ top-level primitive gadgets and `PassRight`/`AlignBitGap2` calls. Each call to `EnsureGapAfter` has $\mathrm{target} - r_{\mathrm{idx}+1} \le 7$, so $T_j - r_j \le 7 + 2p = O(n_0)$ for every $j$, performing $O(n_0^2)$ primitive `Inc`/`IncK` calls and increasing $\max_j r_j$ by at most $O(n_0)$. Moreover, during the gap-closing loop of `PassRight` (while $r_{i+1} \ge r_i + 3$, `EnsureGapAfter(i, r_i + 3)` is a no-op; at $r_{i+1} = r_i + 2$, `IncK` is applied directly) and of `AlignBitGap2` (while $r_{i+1} \ge r_i + 4$, `EnsureGapAfter(i, r_i + 4)` is a no-op; at $r_{i+1} = r_i + 3$, `Inc` is applied directly), $\max_j r_j$ does not increase at all, and each loop runs at most $r_{i+1} - r_i \le \max_j r_j$ iterations. Hence $R_{\max} \le \max_j r_j + 5 = O(m_0 n_0^3)$ throughout, total height is $H = O(m_0^2 n_0^5)$, and total leaves is $N = 1 + \sum_{t=0}^{H-1} I_t \le 1 + H(n_0 + 13) = O(m_0^2 n_0^6)$ — all polynomial in $(n_0, m_0)$. Composing with Lemma 2.2 yields a polynomial-time reduction from 3-SAT to Cost-Function-Constrained BIP. $\square$

---

## 4. Theorem C: Submodular-Constrained BIP is Strongly NP-Complete

We reduce from **Partition into Triangles** (Garey–Johnson GT11, NP-complete): given a simple undirected graph $G_0 = (V_0, E_0)$ with $|V_0| = 3 m_0$ ($m_0 \ge 1$), decide whether $V_0$ can be partitioned into $m_0$ pairwise disjoint $3$-element subsets each inducing a triangle $K_3$ in $G_0$.

### Step 1: Construction

Let $r \ge 1$ be the smallest integer such that $2^{r-1} \ge m_0$ (so $2^{r-1} < 2 m_0$). Form $G_1$ as the disjoint union of $G_0$ with $2^{r-1} - m_0$ isolated copies of $K_3$ (so $|V(G_1)| = 3 \cdot 2^{r-1}$). Then add a set $I$ of $3 \cdot 2^{r-1}$ isolated vertices to obtain a simple graph $G = (N, E)$ on
$$n := |N| = 3 \cdot 2^r \ge 6$$
vertices. Set $P$ to the **uniform** distribution $p_v = 1/n$ for all $v \in N$. Define polynomial-magnitude positive integers
$$D := n^2, \qquad L := n^6, \qquad M := n^{10}.$$
For every subset $S \subseteq N$, let $e_G(S) := |\{e \in E : e \subseteq S\}|$ be the number of edges induced by $S$, and define
$$C_{\mathrm{sub}}(S) := M \cdot \mathbf{1}[S \neq \emptyset] + L \cdot \min(|S|, 2) + g(S), \qquad g(S) := \min\bigl(D |S| - e_G(S),\; 3D\bigr).$$
Set the rational decision threshold $\tau := K / n$, where
$$K := M (n r + 5 \cdot 2^r) + L (2 r n + 5 \cdot 2^r) + D (3 r n + 5 \cdot 2^r) - 3 n.$$

### Step 2: Monotonicity, Submodularity, and Size

Clearly $C_{\mathrm{sub}}(\emptyset) = 0$, $C_{\mathrm{sub}}$ is explicitly computable in $O(|N| + |E|)$ time, $n < 12 m_0 = 4 |V_0|$, and $C_{\mathrm{sub}}(S) \le M + 2L + 3D = O(n^{10})$ (polynomial magnitude, strong NP-completeness).

- The functions $\mathbf{1}[S \neq \emptyset] = \min(|S|, 1)$ and $\min(|S|, 2)$ are non-decreasing concave functions of $|S|$, hence non-decreasing and submodular.
- Let $f(S) := D |S| - e_G(S)$. By the identity $\sum_{v \in S} \deg_G(v) = |\{e \in E : e \cap S \neq \emptyset\}| + e_G(S)$, we have
  $$f(S) = \sum_{v \in S} (D - \deg_G(v)) + |\{e \in E : e \cap S \neq \emptyset\}|.$$
  Since $D = n^2 > n > \deg_G(v)$ for all $v$, the first term is a nonnegative modular function and the second is a graph edge-coverage function; thus $f$ is non-decreasing and submodular.
- For any non-decreasing submodular $f$ and constant $c$, its truncation $g(S) = \min(f(S), c)$ is non-decreasing (immediate) and submodular: for any $A, B \subseteq N$, if $f(A \cup B) \le c$ then $g$ agrees with $f$ on $A, B, A \cup B, A \cap B$; if $f(A) \ge c$ and $f(B) \ge c$ then $g(A) + g(B) = 2c \ge c + g(A \cap B) = g(A \cup B) + g(A \cap B)$; if $f(A) \ge c > f(B)$ then $g(A) + g(B) = c + g(B) \ge g(A \cup B) + g(A \cap B)$ by monotonicity (and symmetrically if $f(B) \ge c > f(A)$); and if $f(A) < c$, $f(B) < c$, and $f(A \cup B) > c$, then monotonicity gives $f(A \cap B) \le f(A) < c$, so $g(A) + g(B) = f(A) + f(B) \ge f(A \cup B) + f(A \cap B) > c + f(A \cap B) = g(A \cup B) + g(A \cap B)$.

As a nonnegative linear combination of non-decreasing submodular functions, $C_{\mathrm{sub}}$ is non-decreasing and submodular. Moreover, since $e_G(S) \le \binom{n}{2} < n^2 = D$:
- $g(\{v\}) = D$ for all $v \in N$ (so $C_{\mathrm{sub}}(\{v\}) = M + L + D$);
- $g(S) = 3D - e_G(S) \in [3D - 3, 3D]$ for all $|S| = 3$;
- for all $|S| \ge 4$, $D|S| - e_G(S) > 4D - D = 3D$, so $g(S) = 3D$ (constant).

### Step 3: Equivalence

For any full binary tree $T$ on leaf set $N$, let $\mathrm{cost}(T) := n \cdot \mathbb{E}[\text{cost}] = \sum_{u \text{ internal}} |L(u)| \min(C_{\mathrm{sub}}(L(u_L)), C_{\mathrm{sub}}(L(u_R)))$, and write $\mathrm{cost}(T) = M \cdot S_M(T) + L \cdot S_L(T) + S_g(T)$ according to the three terms of $C_{\mathrm{sub}}$. (Note $\min(C_{\mathrm{sub}}(A), C_{\mathrm{sub}}(B))$ matches choosing whichever side minimizes $C_{\mathrm{sub}}$; if $1 = |A| < |B|$, then $C_{\mathrm{sub}}(A) = M + L + D < M + 2L \le C_{\mathrm{sub}}(B)$, so the singleton side is always uniquely cheapest.)

**($\Rightarrow$)** Suppose $G_0$ partitions into $m_0$ triangles. Together with the $2^{r-1} - m_0$ added $K_3$'s, $G$ contains $2^{r-1}$ pairwise disjoint triangles $T_1, \dots, T_{2^{r-1}}$. Partition the $3 \cdot 2^{r-1}$ isolated vertices $I$ into $2^{r-1}$ disjoint triples $U_1, \dots, U_{2^{r-1}}$. Build $T$ by:
- taking a complete binary tree of depth $r - 1$ whose $2^{r-1}$ depth-$(r - 1)$ nodes have version spaces $T_j \cup U_j$ ($j = 1, \dots, 2^{r-1}$);
- splitting each $T_j \cup U_j$ into $(T_j, U_j)$ by querying $T_j$;
- splitting each of the $2^r$ depth-$r$ triples $\{a, b, c\}$ into $(\{a\}, \{b, c\})$ (querying $\{a\}$) and then $(\{b\}, \{c\})$ (querying $\{b\}$).

Every internal node at depth $0 \le d \le r - 2$ has two children of size $3 \cdot 2^{r-1-d} \ge 6 \ge 4$, paying $M + 2L + 3D$ per leaf, summing over all $r - 1$ levels to $(r - 1) n (M + 2L + 3D)$. Each of the $2^{r-1}$ nodes at depth $r - 1$ has size $6$ and queries a triangle $T_j$ (cost $M + 2L + 3D - 3$), contributing $2^{r-1} \cdot 6 (M + 2L + 3D - 3) = n (M + 2L + 3D - 3)$. Each of the $2^r$ triples at depth $r$ pays $3(M + L + D) + 2(M + L + D) = 5(M + L + D)$, contributing $5 \cdot 2^r (M + L + D)$. Summing gives $\mathrm{cost}(T) = K$, so expected cost is $\tau$.

**($\Leftarrow$)** Suppose a full binary tree $T$ on $N$ satisfies $\mathrm{cost}(T) \le K$.

1. *Minimum depth sum (forced by $M$):* Notice $S_M(T) = \sum_{v \in N} \ell_T(v)$, where $\ell_T(v)$ is leaf depth. In any full binary tree with $n$ leaves, if some leaf $x$ has depth $\ell_x \le \ell_{\max} - 2$ (where $\ell_{\max} = \max_v \ell_T(v)$), pick two sibling leaves $y, z$ at depth $\ell_{\max}$; attaching two children to $x$ and deleting $y, z$ yields a full binary tree with $n$ leaves whose depth sum changes by $(2(\ell_x + 1) - \ell_x) + ((\ell_{\max} - 1) - 2 \ell_{\max}) = \ell_x - \ell_{\max} + 1 \le -1$. Hence $S_M(T)$ is minimized only when $\max_v \ell_T(v) - \min_v \ell_T(v) \le 1$. Since $2^{r+1} < n = 3 \cdot 2^r < 2^{r+2}$, the unique depth multiset with Kraft sum $1$ and spread $\le 1$ has $2^r$ leaves at depth $r + 1$ and $2 \cdot 2^r$ leaves at depth $r + 2$, giving minimum depth sum $d^* := 2^r (r + 1) + 2 \cdot 2^r (r + 2) = n r + 5 \cdot 2^r$.
   Note that $r \le 2^{r-1} = n/6$ for all $r \ge 1$ and $5 \cdot 2^r = \frac{5}{3} n$, so for $n \ge 6$ we have $3rn + 5 \cdot 2^r \le \frac{1}{2} n^2 + \frac{5}{18} n^2 < n^2$. If $S_M(T) \ge d^* + 1$, then since $S_L(T), S_g(T) \ge 0$ while $L(2rn + 5 \cdot 2^r) + D(3rn + 5 \cdot 2^r) < (L + D) n^2 = n^8 + n^4 < n^{10} = M$, we get $\mathrm{cost}(T) \ge M(d^* + 1) > K$, contradiction.
   Thus $S_M(T) = d^*$, and every leaf of $T$ has depth $r + 1$ or $r + 2$. In particular, $T$ contains all $2^r$ nodes at depth $r$ (none is a leaf), and each depth-$r$ node $w$ has $2 \le |L(w)| \le 4$ (if $|L(w)| \le 1$ a leaf has depth $\le r$; if $|L(w)| \ge 5$, some leaf below $w$ has depth $\ge r + 3$).

2. *Uniform size-$3$ depth-$r$ nodes (forced by $L$):* For every internal node $u$ at depth $0 \le d \le r - 1$, each of its two children has at least one depth-$r$ descendant, so $\min(|L(u_L)|, |L(u_R)|) \ge 2$. Thus depths $0, \dots, r - 1$ contribute exactly $2 r n$ to $S_L(T)$. Among the $2^r$ depth-$r$ nodes, let $a, b, c$ be the numbers of nodes of sizes $2, 3, 4$, respectively. Then $a + b + c = 2^r$ and $2a + 3b + 4c = n = 3 \cdot 2^r$, so $c = a$. Below depth $r$:
   - a size-$2$ node splits $(1, 1)$, contributing $2$ to $S_L(T)$;
   - a size-$3$ node splits $(1, 2)$ then $(1, 1)$, contributing $3 + 2 = 5$ to $S_L(T)$;
   - a size-$4$ node must split $(2, 2)$ then $(1, 1), (1, 1)$ (splitting $(1, 3)$ would create a leaf at depth $r + 3$), contributing $4 \cdot 2 + 2 + 2 = 12$ to $S_L(T)$.
   Hence $S_L(T) = 2 r n + 2a + 5b + 12c = 2 r n + 5(a + b + c) + 4a = 2 r n + 5 \cdot 2^r + 4a$. If $a \ge 1$, then $S_L(T) \ge 2 r n + 5 \cdot 2^r + 4$, while $D(3rn + 5 \cdot 2^r) < D n^2 = n^4 < 4 n^6 = 4L$ and $S_g(T) \ge 0$, yielding $\mathrm{cost}(T) > K$, contradiction. Thus $a = c = 0$, so **every** depth-$r$ node of $T$ has size exactly $3$.

3. *Extracting $m_0$ triangles (forced by $g$):* Since every depth-$r$ node has size $3$, every depth-$d$ node ($0 \le d \le r - 1$) has size $3 \cdot 2^{r-d}$.
   - Each node at depth $0 \le d \le r - 2$ has both children of size $3 \cdot 2^{r-1-d} \ge 6 \ge 4$, so $g = 3D$ on both sides, contributing $(r - 1) n \cdot 3D$ to $S_g(T)$.
   - Each of the $2^r$ depth-$r$ nodes splits $(1, 2)$ (paying $3D$ on the singleton) then $(1, 1)$ (paying $2D$), contributing $5 \cdot 2^r D$ to $S_g(T)$.
   - Each of the $2^{r-1}$ depth-$(r - 1)$ nodes $v_1, \dots, v_{2^{r-1}}$ has size $6$ and splits into two disjoint triples $(A_j, B_j)$, paying $6 \cdot \min(g(A_j), g(B_j)) = 6 \bigl(3D - \max(e_G(A_j), e_G(B_j))\bigr)$, where the chosen triangle-side $T_j \in \{A_j, B_j\}$ is pairwise disjoint across $j = 1, \dots, 2^{r-1}$.
   Summing gives $S_g(T) = D(3rn + 5 \cdot 2^r) - 6 \sum_{j=1}^{2^{r-1}} e_G(T_j)$. Since $\mathrm{cost}(T) \le K$ and $e_G(T_j) \le 3$ for each triple $T_j$, we must have $e_G(T_j) = 3$ for every $j = 1, \dots, 2^{r-1}$ — i.e., $T_1, \dots, T_{2^{r-1}}$ are $2^{r-1}$ pairwise vertex-disjoint triangles in $G$. None can intersect the isolated set $I$, so they partition $V(G_1)$ (size $3 \cdot 2^{r-1}$). Because each added $K_3$ is an isolated connected component of $G_1$, removing the $2^{r-1} - m_0$ added $K_3$'s leaves $m_0$ pairwise vertex-disjoint triangles partitioning $V_0$. $\square$

---

## 5. Scope Notes, Caveats, and Exact Verification

- **Verification label (pending independent audit):** `written proof, not yet internally audited` (not externally peer-reviewed; not formalized in Lean 4).
- **Variant 1 model scope:** Theorem A matches Karbasi–Zadimoghaddam §3 (p. 553), where an admissible query is any $Q \subseteq N$ with $G|Q$ connected (allowing already-eliminated vertices as virtual connectors). We do not claim hardness for the distinct, stricter variant requiring $Q \subseteq V$ (no virtual connectors).
- **Variant 2 encoding & strength:** Theorem B establishes NP-completeness under standard binary encoding of probabilities, costs, and threshold (just as in Chandran–Gajjala `arXiv:2611.04444` Theorem 1.1). Both $M$ and $W_{\mathrm{tot}}$ have magnitude $2^{\Theta(H)}$ (polynomial bit-length). Whether Variant 2 is *strongly* NP-hard (with unary-encoded $P$ and $C$) or admits an FPTAS remains open.
- **Variant 3 representation:** Theorem C constructs an explicit polynomial-time closed-form monotone submodular function $C_{\mathrm{sub}}$, so NP-hardness holds both in the explicit-formula model and in the standard value-oracle model (and since $C_{\mathrm{sub}}$ is symmetric in complement/non-complement via monotonicity, it holds whether or not eliminated elements may appear in queries).
- **Attribution note:** For Variant 2, Lemma 2.1 adapts the quadratic-potential elimination of width-$\le 1$ interval penalties from Chandran and Gajjala (*Binary Huffman Coding with Unequal Letter Costs Is NP-Complete*, `arXiv:2611.04444v1`, Nov 2026, Lemma A.1) to symmetric branch-count costs $C(1) = M, C(k \ge 2) = M + 1$; the entire proof above (including Lemma 2.1, the nine primitive gadgets, and the direct 3-SAT/NAND/crossover compilation) is completely self-contained.
- **Machine verification:** `verify.py` (exact zero-float stdlib Python with AST self-audit) checks:
  1. Variant 1: exhaustive subset-DP on $A = 2, B = 1$ ($n = 11$); exact counting of connected half-weight subsets on five $A = 3, B = 3$ ($n = 21$) yes/no instances confirming exact $2 \times |\mathrm{VC}_3|$ bijection; full padding reduction and constructive decision-tree admissibility/depth verification on 20 graphs (including $2 k_0 < n_0$).
  2. Variant 2: exhaustive reachability and pre-step window bounds for all 9 primitive gadgets with and without arbitrary left/right bystanders; exact brute-force Variant 2 tree DP on 4 full `B/C`-profiles ($N = 5, 10$, both satisfiable and unsatisfiable); exact quadratic-to-linear potential identity (Lemma 2.1) on 100 random executions across profiles of height up to $81$; and full end-to-end 3-SAT compilation and reachability verification on 4 satisfiable and unsatisfiable 1- and 2-variable formulas.
  3. Variant 3: exhaustive monotonicity, submodularity, and exact subset-DP on all 4 non-isomorphic 3-vertex graphs ($n = 6, r = 1$); monotonicity/submodularity spot-check on 5,000 random subset pairs plus explicit tree-cost verification at $n = 12, r = 2$; and exact 1D size-DP check of the empty-graph optimal threshold for $r = 1, 2, 3, 4$.
