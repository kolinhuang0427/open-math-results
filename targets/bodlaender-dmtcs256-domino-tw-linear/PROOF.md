# Linear-Time Construction of $O(kd^2)$-Width Domino Tree-Decompositions

**Target:** `bodlaender-dmtcs256-domino-tw-linear`  
**Primary Source:** Hans L. Bodlaender, *"A note on domino treewidth"*, *Discrete Mathematics and Theoretical Computer Science* (DMTCS) **3** (1999), pp. 141–150 (`doi:10.46298/dmtcs.256`, `hal-00958932`), §5 (*Final remarks*), p. 148.  
**Outcome:** **Proved (affirmative resolution of the linear-time construction open problem).**

---

## 1. Exact Statement Resolved and Scope

In §5 (p. 148), Bodlaender asks:

> *"The proof given in this paper seems unable to yield linear time algorithms - the approach typically leads to algorithmic results of $\Omega(n \log n)$ time. It is open whether domino tree decompositions of $O(kd^2)$ width can be obtained with a linear time algorithm."*

Here a graph $G = (V, E)$ has $n = |V|$ vertices, treewidth at most $k$, and maximum degree at most $d$. A *tree-decomposition* of $G$ is a pair $(\{X_t\}_{t \in V(T)}, T)$ with $T$ a tree such that $\bigcup_{t \in V(T)} X_t = V$, every edge $uv \in E$ lies in some bag $X_t$, and for every $v \in V$ the induced set $T_v = \{t \in V(T) : v \in X_t\}$ induces a connected subtree of $T$. Its *width* is $\max_{t \in V(T)} |X_t| - 1$. It is a *domino tree-decomposition* if $|T_v| \le 2$ for every $v \in V$.

**Theorem 1 (Main Result).** *In the standard deterministic word-RAM model (with $\Theta(\log n)$-bit words), there is an algorithm that, given a simple $n$-vertex graph $G = (V, E)$ of maximum degree at most $d$ and a tree-decomposition $\mathcal{T}_0 = (\{X_t\}_{t \in V(T_0)}, T_0)$ of $G$ of width at most $k$ with $|V(T_0)| \le n$, constructs a domino tree-decomposition of $G$ with at most $n$ bags and width at most*
$$W(k, d) := (k + 1)(8d - 3)(d + 1) - 1 = O(kd^2) \qquad (\text{for } k, d \ge 1; \text{ width } 0 \text{ if } k = 0 \text{ or } d = 0)$$
*in deterministic worst-case time*
$$O\!\bigl(n\bigl(k + 1 + d\log((k + 1)d)\bigr)\bigr).$$
*(For an arbitrary input tree-decomposition with $m_T = |V(T_0)|$ bags, replace the $(k+1)n$ term by $(k+1)m_T$, or contract redundant bags first.)*

**Corollary 2 (From-scratch linear-time algorithm).** *Given only a simple $n$-vertex graph $G = (V, E)$ of treewidth at most $k$ and maximum degree at most $d$:*
1. *Applying Bodlaender [Bod96] (*SIAM J. Comput.* **25**(6):1305–1317, 1996, cited in [Bod99, Cor. 2.3]) computes a width-$\le k$ tree-decomposition with $|V(T_0)| \le n$ in $2^{O(k^3)} n$ time. Feeding it to Theorem 1 yields a domino tree-decomposition of width at most $(k+1)(8d-3)(d+1) - 1 = O(kd^2)$ in deterministic worst-case time $2^{O(k^3)} n + O(n d \log((k+1)d))$, which is **$O(n)$ linear time** for fixed $k$ and $d$ (and matches/slightly improves Bodlaender's $(9k+7)d(d+1)-1$ width constant).*
2. *Alternatively, applying Korhonen [Kor21] (*FOCS 2021*, `arXiv:2104.07463`) computes a tree-decomposition of width at most $2k+1$ in $2^{O(k)} n$ time (which shrinks to at most $n$ bags in $2^{O(k)} n$ time by contracting edges $st$ with $X_s \subseteq X_t$). Feeding it to Theorem 1 yields a domino tree-decomposition of width at most $(2k+2)(8d-3)(d+1) - 1 = O(kd^2)$ in time $2^{O(k)} n + O(n d \log((k+1)d))$.*

**Relation to the second paragraph of §5 (not claimed here).** The extremal width question in §5 para. 2 (whether $O(kd^2)$ can be improved to $O(kd)$) was resolved negatively as $\Theta(k\Delta^2)$ for $k \ge 2$ by Distel, Kaul, Kaul, and Wood (`arXiv:2604.05690v1`, Apr. 2026). We also adopt the simple tree-partition-to-domino conversion (`NewMakeDomino`, eq. (1) of `arXiv:2604.05690v1`, proved self-contained in Lemma 5 below), which avoids bounding the degree of the partition tree and yields the cleaner bound $(k+1)(8d-3)(d+1)-1$.

---

## 2. Key Idea

Bodlaender's recursive `MAKEDEC` procedure (`[Bod99, Thm. 3.1]`) runs in $O(n^2)$ (or $O(n \log n)$) time because each recursive call scans the remaining subgraph $G_i$ from scratch to invoke `[Bod96]` and find connected components.

We eliminate **both** sources of super-linear work:
1. We invoke `[Bod96]` **once** upfront to obtain a single rooted binary tree-decomposition $T$ of width $\le k$ with $|V(T)| \le 2n$, and preprocess $T$ once in $O(n)$ time for Euler-tour intervals `tin`/`tout`, `depth`, and $O(1)$-time `LCA` queries (Bender–Farach-Colton [BFC00]).
2. We maintain the remaining graph implicitly as connected components $C$ of $T \setminus D$ (where $D$ is the set of deleted nodes of $T$), storing for each vertex $v \in V(G)$ a single fixed representative node $\mathrm{rep}[v] \in V(T)$ with $v \in X_{\mathrm{rep}[v]}$ and a global boolean `placed[v]`.
   - Whenever the boundary set $S$ has size $1 \le |S| \le 2(k+1)$, we **do not cut $T$ at all**: we simply emit $B_x = S$ and pass its unplaced neighbors $S_{\mathrm{next}}$ (size $\le 2(k+1)d \le 4(k+1)d$).
   - Whenever $|S| > 2(k+1)$ (which can happen at most $\lfloor n/(2k+3)\rfloor$ times total because all of $S$ is permanently placed!), we compute the $2(k+1)$-separator $X_{\mathrm{nodes}}$ and its LCA-closure $Y_{\mathrm{nodes}}$ (size $\le 4d-3$) entirely inside the **virtual (compressed) tree $V_S$** of $\{\mathrm{rep}[s] : s \in S\}$ (size $< 8(k+1)d$), and partition the unplaced neighbors across the components of $C \setminus Y_{\text{nodes}}$ using an exact interval-stack key in $O(\log d)$ time per neighbor!
   - We never compute connected components of $G - (S \cup Y)$ and never merge pseudo-components, because Lemma 5 converts **any** tree-partition of bag size $\le W$ into a domino tree-decomposition of bag size $\le W(d+1)$ in $O(dn)$ time regardless of the partition tree's degree!

---

## 3. Preliminary Lemmas

Set $K := k + 1 \ge 1$ and assume $k \ge 1, d \ge 1, n \ge 1$. (If $n = 0$, return the empty decomposition; if $k = 0$ or $d = 0$, then $E = \emptyset$ and chaining singleton bags $\{v\}$ in a path gives a domino tree-decomposition of width $0$ and spread $1$ in $O(n)$ time.)

### Lemma 1 (Binarization and LCA Preprocessing)
Given a tree-decomposition $\mathcal{T}_0 = (\{X_t\}_{t \in V(T_0)}, T_0)$ of $G$ of width $\le k$ with $m_T = |V(T_0)| \le n$, one can construct in $O(Kn)$ time a rooted binary tree-decomposition $\mathcal{T} = (\{X_t\}_{t \in V(T)}, T)$ of width $\le k$ with $N = |V(T)| \le \max(1, 2n - 1) \le 2n$ (every node has at most $2$ children, hence degree $\le 3$ in $T$), together with:
- a fixed representative $\mathrm{rep}[v] \in V(T)$ with $v \in X_{\mathrm{rep}[v]}$ for every $v \in V(G)$;
- DFS Euler-tour timestamps $\mathrm{tin}[u], \mathrm{tout}[u] \in \{1, \dots, N\}$ and $\mathrm{depth}[u]$ for every $u \in V(T)$, so that $a$ is an ancestor of $b$ (allowing $a = b$) iff $\mathrm{tin}[a] \le \mathrm{tin}[b]$ and $\mathrm{tout}[b] \le \mathrm{tout}[a]$;
- a deterministic word-RAM data structure answering $\mathrm{LCA}_T(a, b)$ in $O(1)$ time after $O(N) = O(n)$ preprocessing.

*Proof.* Root $T_0$ arbitrarily. Whenever a node $u$ has $c \ge 3$ children $c_0, \dots, c_{c-1}$, replace $u$ by a downward chain $u = u_0 \to u_1 \to \dots \to u_{c-2}$ of $c - 1$ copies of bag $X_u$, giving $u_i$ children $(c_i, u_{i+1})$ for $0 \le i < c - 2$ and giving $u_{c-2}$ children $(c_{c-2}, c_{c-1})$. The parent of $u$ remains attached to $u_0 = u$.
- Every node now has $\le 2$ children, bag sizes stay $\le K$, every edge stays covered, and replacing $u$ by a connected path of copies preserves connectedness of every vertex's induced subtree $T_v$.
- Each added copy reduces the excess child count $\max(0, \deg^+(u) - 2)$ by $1$. Since $\sum_u \deg^+(u) = m_T - 1$, the number of added copies is at most $\sum_u \max(0, \deg^+(u) - 2) \le m_T - 1$ (if $m_T = 1$, $0$ copies are added; if $m_T \ge 2$, at least one non-root node is a leaf contributing $0$, and every internal node with $\deg^+(u) \ge 3$ contributes $\deg^+(u) - 2 < \deg^+(u) - 1$, so the sum is at most $m_T - 2$). Hence $N \le \max(1, 2m_T - 2) \le 2n$.
- One pass over $V(T)$ sets $\mathrm{rep}[v]$ to the first node with $v \in X_t$ in $O(KN) = O(Kn)$ time. (Every $v \in V(G)$ lies in at least one bag, so $\mathrm{rep}[v]$ is defined.)
- Iterative DFS computes `tin`, `tout`, `depth` in $O(N)$ time.
- Standard $\pm 1$-RMQ LCA preprocessing (Bender–Farach-Colton [BFC00], *LATIN 2000*, LNCS 1776, pp. 88–94): record the length-$(2N-1)$ Euler walk $(e_0, \dots, e_{2N-2})$ and its depth array (adjacent entries differ by $\pm 1$). Partition into blocks of size $b = \max(1, \lfloor \tfrac{1}{2}\log_2(2N-1)\rfloor)$. A sparse table on the $\lceil (2N-1)/b\rceil$ block minima takes $O((N/b)\log N) = O(N)$ time and space. Within each block, the normalized $\pm 1$-difference vector has at most $2^{b-1} \le \sqrt{2N-1}$ possibilities; precomputing the minimum position for every `(profile, l, r)` with $0 \le l \le r < b$ takes $O(\sqrt{N} \cdot b^2) = O(N)$ time and space. Each $\mathrm{LCA}_T(a, b)$ query reduces to one RMQ query spanning at most one sparse-table lookup and two in-block lookups, taking $O(1)$ deterministic time. $\square$

### Lemma 2 (Virtual Tree and LCA-Closure)
Let $T$ be a rooted tree with Euler timestamps `tin`, `tout` and $O(1)$ `LCA`. For any nonempty set $A \subseteq V(T)$ listed in strictly increasing `tin`-order as $a_1, \dots, a_t$:
1. The closure $\mathrm{cl}(A) := \{\mathrm{LCA}_T(a, a') : a, a' \in A\}$ equals $A \cup \{\mathrm{LCA}_T(a_i, a_{i+1}) : 1 \le i < t\}$, so $|\mathrm{cl}(A)| \le 2|A| - 1$.
2. If $A$ lies inside a connected subtree $C \subseteq T$, then $\mathrm{cl}(A) \subseteq C$.
3. Sorting $\mathrm{cl}(A)$ by `tin` and running the standard ancestor stack builds the rooted virtual tree $V(A)$ on $\mathrm{cl}(A)$ (where the parent of $u$ is its deepest proper ancestor in $\mathrm{cl}(A)$) in deterministic time $O(|A|\log|A|)$.
4. **Two-neighbor property (cf. [Bod99, Lemma 2.1]):** For any nonempty set $X \subseteq V(T)$ lying in a connected subtree $C \subseteq T$, let $Y := \mathrm{cl}(X)$. Then $|Y| \le 2|X| - 1$, $Y \subseteq C$, and every connected component $C'$ of $C \setminus Y$ is adjacent in $T$ to **at most $2$** nodes of $Y$.

*Proof.*
1. For any $1 \le i < j \le t$, in the Euler walk of $T$ the minimum-depth node between the first visit to $a_i$ and the first visit to $a_j$ equals $\mathrm{LCA}_T(a_i, a_j)$. Partitioning this walk interval at the first visits to $a_{i+1}, \dots, a_{j-1}$ shows the minimum is attained in some sub-interval $[a_r, a_{r+1}]$ ($i \le r < j$), so $\mathrm{LCA}_T(a_i, a_j) = \mathrm{LCA}_T(a_r, a_{r+1})$. Thus $\mathrm{cl}(A) = A \cup \{\mathrm{LCA}_T(a_i, a_{i+1}) : 1 \le i < t\}$, which has size at most $t + (t - 1) = 2t - 1$.
   Moreover, $\mathrm{cl}(A)$ is already closed under pairwise LCAs: for any $u, v \in \mathrm{cl}(A)$, pick $a_i, a_j \in A$ in the subtrees of $u, v$ respectively; since the set of nodes in $A$ under any $w \in \mathrm{cl}(A)$ spans the interval between its minimum and maximum `tin` elements, $\mathrm{LCA}_T(u, v) = \mathrm{LCA}_T(\{a \in A : a \text{ below } u \text{ or } v\}) = \mathrm{LCA}_T(a_{\min}, a_{\max}) \in \mathrm{cl}(A)$.
2. Every $\mathrm{LCA}_T(a, a')$ lies on the unique path between $a$ and $a'$ in $T$; since $C$ is a connected subtree containing $A$, it contains $\mathrm{cl}(A)$.
3. For each node $u \in \mathrm{cl}(A)$ after the minimum-`tin` node $r_A$ (which is an ancestor of all nodes in $\mathrm{cl}(A)$ because $\mathrm{LCA}_T(r_A, u) \in \mathrm{cl}(A)$ has `tin` $\le \mathrm{tin}[r_A]$, forcing $\mathrm{LCA}_T(r_A, u) = r_A$), popping the stack while $\mathrm{tout}[\mathrm{top}] < \mathrm{tin}[u]$ leaves precisely the deepest proper ancestor of $u$ in $\mathrm{cl}(A)$ on top. Using deterministic merge sort on `tin` and $O(1)$ `LCA` takes $O(|A|\log|A|)$ time.
4. Let $C'$ be a connected component of $C \setminus Y$, and let $r'$ be the unique minimum-depth node of $C'$. Any node $y \in Y$ adjacent to $C'$ is either the parent of $r'$ in $T$ (at most $1$ node) or a child of some node in $C'$. If two distinct nodes $y_1, y_2 \in Y$ were children of nodes $p_1, p_2 \in C'$, then neither could be an ancestor of the other (otherwise, say $y_1$ is a proper ancestor of $y_2$, then $p_2 \in C'$ lies strictly below $y_1$, whereas $r' \in C'$ lies strictly above $y_1$ since $y_1$ is a child of $p_1 \in C'$; the path in $C'$ from $r'$ to $p_2$ would then pass through $y_1 \in Y$, impossible). Hence $w = \mathrm{LCA}_T(y_1, y_2)$ lies on the unique path in $T$ between $p_1$ and $p_2$, so $w \in C'$. Yet $Y = \mathrm{cl}(X)$ is closed under pairwise LCAs, so $w \in Y$, contradiction. Thus $|N_T(C') \cap Y| \le 1 + 1 = 2$. $\square$

### Lemma 3 (Exact Component Key via Interval Sweep)
Let $T$ be a rooted binary tree on $N$ nodes with Euler timestamps `tin`, `tout`, `depth`. Let $C \subseteq T$ be a connected subtree and let $Y \subseteq C$ be a nonempty subset. For each $u \in C \setminus Y$, define:
- $y^*(u) \in Y$ to be the deepest proper ancestor of $u$ in $Y$ (or $\bot$ if $u$ has no ancestor in $Y$);
- $\mathrm{key}_Y(u) := (\bot, 0)$ if $y^*(u) = \bot$, and $\mathrm{key}_Y(u) := (y, b)$ if $y^*(u) = y \in Y$ and $u$ lies in the subtree of the $b$-th child $c_b$ of $y$ ($b \in \{0, 1\}$).

Then:
1. For all $u, v \in C \setminus Y$, $\mathrm{key}_Y(u) = \mathrm{key}_Y(v)$ if and only if $u$ and $v$ lie in the same connected component of $C \setminus Y$.
2. A sorted array of at most $4|Y| + 1$ disjoint intervals partitioning $\{1, \dots, N\}$ and storing $\mathrm{key}_Y(u)$ for every $u \in C \setminus Y$ can be constructed in deterministic time $O(|Y|\log|Y|)$, after which $\mathrm{key}_Y(u)$ is computed in $O(\log|Y|)$ time via binary search on $\mathrm{tin}[u]$.
3. The set $R_{\mathrm{cand}} := \{z \in N_T(y) : y \in Y,\, z \in C \setminus Y\}$ has size at most $3|Y|$ and contains at least one node from every connected component of $C \setminus Y$.

*Proof.*
1. ($\Leftarrow$) It suffices to check adjacent nodes $u, v \in C \setminus Y$; assume $u$ is the parent of $v$. Because $u \notin Y$, $u$ and $v$ have the exact same set of proper ancestors in $Y$, hence $y^*(u) = y^*(v)$. If $y^*(u) = \bot$, both have key $(\bot, 0)$. If $y^*(u) = y \in Y$, then $u$ is a proper descendant of $y$, so $u$ and its child $v$ lie in the same child subtree of $y$, giving the same $b$.
   ($\Rightarrow$) Suppose $\mathrm{key}_Y(u) = \mathrm{key}_Y(v)$ and let $w = \mathrm{LCA}_T(u, v)$. The unique path $P_{uv}$ in $T$ from $u$ to $v$ passes through $w$ and consists entirely of nodes in $C$ (as $C$ is a connected subtree containing $u, v$). If $\mathrm{key}_Y(u) = \mathrm{key}_Y(v) = (\bot, 0)$, no node of $Y$ can lie on $P_{uv}$ since every node of $P_{uv}$ is an ancestor of $u$ or $v$. If $\mathrm{key}_Y(u) = \mathrm{key}_Y(v) = (y, b)$, then both $u$ and $v$ are descendants of child $c_b$ of $y$, so $w$ is also a descendant of $c_b$ (hence strictly below $y$). Every node of $P_{uv}$ is a proper descendant of $y$ and an ancestor of $u$ or $v$, so none can lie in $Y$ (otherwise it would be a deeper ancestor of $u$ or $v$ in $Y$ than $y$). Thus $P_{uv} \subseteq C \setminus Y$.
2. For each $y \in Y$ and each child $c_b$ of $y$ ($b \in \{0, 1\}$), create a push event $(\mathrm{tin}[c_b], 1, \mathrm{depth}[y], y, b)$ and a pop event $(\mathrm{tout}[c_b] + 1, 0, -\mathrm{depth}[y], y, b)$. There are at most $4|Y|$ events. Distinct pairs $(y_1, b_1) \neq (y_2, b_2)$ correspond to distinct child nodes $c_{b_1} \neq c_{b_2}$, whose intervals $[\mathrm{tin}[c_{b_i}], \mathrm{tout}[c_{b_i}]]$ are either disjoint or strictly nested; when nested ($c_{b_1}$ proper ancestor of $c_{b_2}$), we have $\mathrm{depth}[y_1] < \mathrm{depth}[y_2]$. Sorting events lexicographically processes pops before pushes at the same coordinate, and deeper pops before shallower pops when two nested intervals share the same `tout`, while pushes have distinct `tin` values. Hence a stack initialized with $(\bot, 0)$ obeys exact LIFO matching, and its top entry is always the deepest covering child subtree $(y, b)$ (or $(\bot, 0)$). Recording `(pos, stack_top)` at each distinct event coordinate $\le N$ (and starting at `1`) produces at most $4|Y| + 1$ disjoint intervals in $O(|Y|\log|Y|)$ time (merge sort). Every $u \in C \setminus Y$ satisfies $u \neq y$ for all $y \in Y$, so its deepest ancestor $y \in Y$ (if any) contains $u$ in some child subtree $c_b$, and binary search on $\mathrm{tin}[u]$ returns $\mathrm{key}_Y(u)$ in $O(\log|Y|)$ time.
3. Each $y \in Y$ has degree $\le 3$ in $T$, so $|R_{\mathrm{cand}}| \le 3|Y|$. Every component $C'$ of $C \setminus Y$ is nonempty and proper in the connected tree $C$ (as $\emptyset \neq Y \subseteq C$), so some edge of $C$ joins $C'$ to $Y$; its endpoint in $C'$ lies in $R_{\mathrm{cand}}$. $\square$

### Lemma 4 (Greedy $2K$-Separator on Virtual Tree)
Let $C \subseteq T$ be a connected subtree, let $S \subseteq V(G)$ satisfy $2K < |S| \le 4Kd$ with $\mathrm{rep}[s] \in C$ for all $s \in S$, and let $V_S$ be the virtual tree of $A = \{\mathrm{rep}[s] : s \in S\}$ with node weights $w(u) = |\{s \in S : \mathrm{rep}[s] = u\}|$. Processing $V_S$ in bottom-up order (reverse `tin`-order), set $\mathrm{sub}[u] = w(u) + \sum_{c \text{ child of } u} \mathrm{sub}[c]$, and whenever $\mathrm{sub}[u] > 2K$, add $u$ to $X_{\mathrm{nodes}}$ and reset $\mathrm{sub}[u] := 0$. Then:
1. $1 \le |X_{\mathrm{nodes}}| \le 2d - 1$.
2. Setting $Y_{\mathrm{nodes}} := \mathrm{cl}(X_{\mathrm{nodes}})$, we have $Y_{\mathrm{nodes}} \subseteq V_S \subseteq C$ and $|Y_{\mathrm{nodes}}| \le 4d - 3$.
3. Every connected component $C'$ of $C \setminus Y_{\mathrm{nodes}}$ satisfies $|\{s \in S : \mathrm{rep}[s] \in C'\}| \le 2K$ and $|N_T(C') \cap Y_{\mathrm{nodes}}| \le 2$.

*Proof.*
1. If no descendant of the root $r_A$ of $V_S$ enters $X_{\mathrm{nodes}}$, then $\mathrm{sub}[r_A] = |S| > 2K$, so $r_A \in X_{\mathrm{nodes}}$; hence $|X_{\mathrm{nodes}}| \ge 1$. Each node $u \in X_{\mathrm{nodes}}$ accounts for a value $m_u \ge 2K + 1$ of $\mathrm{sub}[u]$ which is then zeroed, so every $s \in S$ contributes $+1$ to $m_u$ for at most one $u \in X_{\mathrm{nodes}}$ (the first ancestor of $\mathrm{rep}[s]$ in $V_S$ placed in $X_{\mathrm{nodes}}$). Thus $(2K + 1)|X_{\mathrm{nodes}}| \le \sum_{u \in X_{\mathrm{nodes}}} m_u \le |S| \le 4Kd < 2d(2K + 1)$, giving $|X_{\mathrm{nodes}}| \le 2d - 1$.
2. Since $X_{\mathrm{nodes}} \subseteq V_S = \mathrm{cl}(A)$ and $\mathrm{cl}(A)$ is closed under pairwise LCAs (Lemma 2(1)), $Y_{\mathrm{nodes}} = \mathrm{cl}(X_{\mathrm{nodes}}) \subseteq V_S \subseteq C$, and $|Y_{\mathrm{nodes}}| \le 2|X_{\mathrm{nodes}}| - 1 \le 4d - 3$.
3. Let $C'$ be a component of $C \setminus Y_{\mathrm{nodes}}$ and let $A' := A \cap C'$. If $A' = \emptyset$, the count is $0$. Otherwise let $u_0 := \mathrm{LCA}_T(A')$. Because $C'$ is a connected subtree containing $A'$, $u_0 \in C'$ (so $u_0 \notin Y_{\mathrm{nodes}}$ and in particular $u_0 \notin X_{\mathrm{nodes}}$). Because $V_S$ is closed under pairwise LCAs, $u_0 \in V_S$. For every $a \in A'$, the path in $T$ from $a$ up to $u_0$ lies entirely in $C'$, so no node on that path (in particular, no node of $V_S$ on that path) belongs to $X_{\mathrm{nodes}}$. Hence every $a \in A'$ contributes its full weight $w(a)$ to $\mathrm{sub}[u_0]$ before $u_0$ is checked. Since $u_0 \notin X_{\mathrm{nodes}}$, $\sum_{a \in A'} w(a) \le \mathrm{sub}[u_0] \le 2K$. The bound $|N_T(C') \cap Y_{\mathrm{nodes}}| \le 2$ is Lemma 2(4). $\square$

### Lemma 5 (Tree-Partition to Domino Tree-Decomposition, cf. `arXiv:2604.05690v1`, eq. (1))
Let $G = (V, E)$ be a graph of maximum degree at most $d$, and let $(\{B_x\}_{x \in V(P)}, P)$ be a *tree-partition* of $G$ (i.e., $\{B_x\}$ partitions $V$, $P$ is a tree, and every edge $uv \in E$ has endpoints in the same bag or in adjacent bags of $P$) with $|B_x| \le W$ for all $x \in V(P)$. Root $P$ arbitrarily, and for each $x \in V(P)$ set
$$B'_x := B_x \cup \{w \in V : w \in B_y \text{ for some child } y \text{ of } x \text{ in } P, \text{ and } w \text{ has a neighbor in } B_x\}.$$
Then $(\{B'_x\}_{x \in V(P)}, P)$ is a domino tree-decomposition of $G$ of width at most $W(d + 1) - 1$, computable in $O(|V(P)| + n + |E|) = O(|V(P)| + dn)$ deterministic time.

*Proof.*
- **Vertex cover:** $B_x \subseteq B'_x$, so $\bigcup_x B'_x = V$.
- **Edge cover:** Let $uv \in E$ with $u \in B_x$ and $v \in B_y$. Either $x = y$ (so $u, v \in B'_x$), or wlog $x$ is the parent of $y$ in $P$ (so $u \in B_x \subseteq B'_x$ and $v \in B'_x$ by definition).
- **Domino property (connectedness and spread $\le 2$):** Each $w \in V$ belongs to a unique bag $B_y$. By definition, $w \in B'_x$ iff either $x = y$, or $x = \mathrm{parent}_P(y)$ and $w$ has a neighbor in $B_x$. Thus $\{x \in V(P) : w \in B'_x\}$ is either $\{y\}$ or $\{y, \mathrm{parent}_P(y)\}$, which is connected and of size $\le 2$.
- **Width:** Every $w \in B'_x \setminus B_x$ is adjacent to at least one vertex $u \in B_x$, so $|B'_x \setminus B_x| \le \sum_{u \in B_x} \deg_G(u) \le d|B_x|$, giving $|B'_x| \le (d + 1)|B_x| \le W(d + 1)$.
- **Time:** Store `bag_of[v]` and `parent_P[x]`. For each $x \in V(P)$, increment a stamp counter, mark and emit each $u \in B_x$, then scan each neighbor $w \in N_G(u)$ and emit $w$ if `parent_P[bag_of[w]] == x` and `seen[w] != stamp`. Each vertex is emitted once in its own bag and each edge is scanned twice (once from each endpoint), totaling $O(|V(P)| + n + |E|) = O(|V(P)| + dn)$ time. $\square$

---

## 4. The Algorithm and Proof of Theorem 1

### 4.1 Global State (Deterministic Word-RAM Arrays)
After Lemma 1 (on $G$ with $k, d \ge 1$, $K = k + 1$, $N = |V(T)| \le 2n$):
- `deleted[0..N-1]` (booleans, initially `False`), denoting the deleted set $D \subseteq V(T)$;
- `placed[0..n-1]` (booleans, initially `False`);
- `bag_of[0..n-1]` (integers, initially `-1`);
- dynamic arrays `B_bags` and `par_P` for the tree-partition $P$;
- reusable timestamp arrays `seen[0..n-1]`, `wt[0..N-1]`, `wt_stamp[0..N-1]`, `vs_stamp[0..N-1]` (each initialized to `0` once in $O(N + n)$ time, with monotonically increasing integer stamps — zero hash tables, zero randomization).

### 4.2 Iterative Procedure `BUILD`
Maintain an explicit stack of triples `(r_C, S, parent_bag)` initialized with `[(0, [], -1)]`. While the stack is nonempty, pop `(r_C, S, parent_bag)` and let $C$ denote the connected component of $T \setminus D$ containing $r_C$, and $V_C := \{v \in V(G) : \neg \mathrm{placed}[v] \land \mathrm{rep}[v] \in C\}$.

- **Case 1 (`len(S) == 0`):**
  Mark `deleted[r_C] = True`. Collect $B_x := \{v \in X_{r_C} : \neg \mathrm{placed}[v]\}$ and mark every $v \in B_x$ as `placed[v] = True`.
  - If $B_x = \emptyset$: for each $z \in N_T(r_C)$ with `not deleted[z]`, push `(z, [], parent_bag)`. Continue.
  - Otherwise: create bag `x_id` with $B_{x\_\mathrm{id}} = B_x$ and `par_P[x_id] = parent_bag`, setting `bag_of[v] = x_id`. Define `key_single(u)` for $u \in C \setminus \{r_C\}$ as `(r_C, b)` if $u$ lies in child $c_b$'s subtree of $r_C$ (checked by 2 timestamp comparisons), else `(-1, 0)`. Among the $\le 3$ nodes $z \in N_T(r_C)$ with `not deleted[z]`, record one representative `r_z` and empty list `S_z` per distinct `key_single(z)`. Increment `stamp`; for each $u \in B_x$ and each $v \in N_G(u)$ with `not placed[v]` and `seen[v] != stamp`, set `seen[v] = stamp` and append $v$ to `S_{key_single(rep[v])}`. Push `(r_z, S_z, x_id)` for each distinct key.

- **Case 2 (`1 <= len(S) <= 2K`):**
  Set $B_x := S$, mark every $v \in B_x$ as `placed[v] = True`, create bag `x_id` with `par_P[x_id] = parent_bag`, and set `bag_of[v] = x_id`. Increment `stamp` and collect `S_next := {v in N_G(u) : u in B_x, not placed[v]}` (deduplicated by `seen[v] != stamp`). Push `(r_C, S_next, x_id)`.

- **Case 3 (`2K < len(S) <= 4Kd`):**
  1. Count weights $w(u) = |\{s \in S : \mathrm{rep}[s] = u\}|$ using `wt`/`wt_stamp` and collect the distinct nodes $A = \{\mathrm{rep}[s] : s \in S\}$; sort $A$ by `tin` (merge sort).
  2. Build `VS` = $\mathrm{cl}(A)$ using consecutive `LCA_T` calls and `vs_stamp`, sort `VS` by `tin`, and link parent/child pointers of $V_S$ with a stack (Lemma 2).
  3. Run the reverse-`tin` greedy $2K$-separator (Lemma 4) to obtain $X_{\mathrm{nodes}}$ ($1 \le |X_{\mathrm{nodes}}| \le 2d - 1$), sort $X_{\mathrm{nodes}}$ by `tin`, and build $Y_{\mathrm{nodes}} = \mathrm{cl}(X_{\mathrm{nodes}})$ ($Y_{\mathrm{nodes}} \subseteq V_S \subseteq C$, $|Y_{\mathrm{nodes}}| \le 4d - 3$).
  4. Build the interval table `(starts, labels)` for $\mathrm{key}_{Y_{\mathrm{nodes}}}$ (Lemma 3(2); at most $4|Y_{\mathrm{nodes}}| + 1 \le 16d$ intervals, indexed `0..L-1`). Because two non-adjacent intervals may carry the same label `(y, b)` across a nested child subtree's interval, merge-sort the pairs `(labels[ii], ii)` ($0 \le ii < L$) in $O(d\log d)$ time to assign a unique component ID `idx_to_cid[ii]` $\in \{0, \dots, C_{\mathrm{cnt}}-1\}$ ($C_{\mathrm{cnt}} \le L \le 16d$) to each distinct label. Allocate `comp_rep[0..C_cnt-1]` (initialized `-1`) and `comp_S[0..C_cnt-1]`.
  5. Mark `deleted[y] = True` for every $y \in Y_{\mathrm{nodes}}$. For every $y \in Y_{\mathrm{nodes}}$ and every $z \in N_T(y)$ with `not deleted[z]`, look up `cid = idx_to_cid[key_index(z)]` in $O(\log d)$ time; if `comp_rep[cid] == -1`, set `comp_rep[cid] = z` and record `cid` in `active_cids`.
  6. Collect $B_x$ by scanning all $v \in S$ and all $v \in X_y$ for $y \in Y_{\mathrm{nodes}}$: whenever `not placed[v]`, set `placed[v] = True` and append $v$ to $B_x$. Create bag `x_id` with `par_P[x_id] = parent_bag`, setting `bag_of[v] = x_id`.
  7. Increment `stamp`; for each $u \in B_x$ and each $v \in N_G(u)$ with `not placed[v]` and `seen[v] != stamp`, set `seen[v] = stamp`, compute `cid = idx_to_cid[key_index(rep[v])]` in $O(\log d)$ time, and append $v$ to `comp_S[cid]`.
  8. For each `cid` in `active_cids`, push `(comp_rep[cid], comp_S[cid], x_id)`.

### 4.3 Post-processing
After the stack empties, let $r_1, \dots, r_c$ be all bag IDs with `par_P[r_i] == -1` (note $c \ge 1$ since $n \ge 1$; $c > 1$ occurs when $G$ is disconnected or when an initial empty bag splits into multiple subtrees). For $i = 2, \dots, c$, set `par_P[r_i] = r_{i-1}`, linking the forest into a single rooted tree $P$ without modifying any bag. Finally, apply Lemma 5 (`NewMakeDomino`) to $(\{B_x\}, P)$ to output $(\{B'_x\}, P)$.

---

## 5. Correctness Proof

We verify by induction on iterations of `BUILD` the following invariants:
- **(I1) Disjointness & coverage:** For every unplaced vertex $v \in V(G)$, its entire bag-subtree $T_v = \{t \in V(T) : v \in X_t\}$ is disjoint from $D$ (hence lies inside a single connected component of $T \setminus D$ containing $\mathrm{rep}[v]$). Moreover, the triples on the stack correspond to **pairwise disjoint** components $C$ of $T \setminus D$ whose union contains every node $t \in V(T) \setminus D$ belonging to $T_v$ for some unplaced $v$ (in particular, every popped `r_C` satisfies `not deleted[r_C]`).
- **(I2) Boundary validity and size:** For each triple `(r_C, S, parent_bag)` on the stack, $S$ is a list of distinct vertices in $V_C$ with $|S| \le 4Kd$.
- **(I3) Exact frontier (no stray edges):** For every triple `(r_C, S, parent_bag)` on the stack, every unplaced vertex $v \in V_C$, and every already-placed vertex $u \in V(G)$ with $uv \in E(G)$: we must have $v \in S$ and $u \in B_{\mathrm{parent\_bag}}$ (in particular, if $S = \emptyset$ or `parent_bag == -1`, no edge joins $V_C$ to any already-placed vertex).

**Base case:** Initially $D = \emptyset$, no vertex is placed, the stack holds `(0, [], -1)`, and $C = T$ contains all of $V(T)$. (I1)–(I3) hold trivially.

**Inductive step:** Pop `(r_C, S, parent_bag)` with component $C$. By (I1), `r_C` is undeleted, and no edge joins $V_C$ to any unplaced vertex outside $V_C$ (if $uv \in E(G)$ with $u \in V_C$ and unplaced $v \notin V_C$, the bag $B_{uv}$ covering $uv$ must lie in $T_u \cap T_v$, impossible since $T_u \subseteq C$ and $T_v \subseteq C'$ are disjoint).

- **Case 1 (`S = []`):** Deleting `r_C` adds `r_C` to $D$ and places all unplaced vertices of $X_{r_C}$, preserving (I1) (all unplaced vertices in $C \setminus \{r_C\}$ fall in unique components $C_j$ of $C \setminus \{r_C\}$, each represented by an undeleted neighbor of `r_C` in $T$ and separated by `key_single`, by Lemma 3(1) applied to $Y = \{r_C\}$). If $B_x = \emptyset$, `placed` does not change, so (I2)–(I3) persist with `parent_bag` and `S_j = []`. If $B_x \neq \emptyset$, then $|B_x| \le |X_{r_C}| \le K \le K(8d - 3)$, and every unplaced neighbor $v$ of $B_x$ lies in $V_C \setminus B_x$, hence in some component $C_j$ with `key_single(rep[v])` identifying $C_j$ and placing $v$ in $S_j$. Distinctness follows from `seen`. Size satisfies $|S_j| \le |N_G(B_x)| \le Kd \le 4Kd$, proving (I2). Every edge from $V_{C_j}$ to an already-placed vertex cannot go to a previously placed vertex (by old (I3), since $S = \emptyset$), so it goes to $B_x$ and has its endpoint in $S_j$, proving (I3).

- **Case 2 (`1 <= |S| <= 2K`):** $D$ is unchanged, $B_x = S$ is nonempty of size $\le 2K \le K(8d - 3)$, and all vertices of $S$ are marked placed, preserving (I1). Every unplaced neighbor $v$ of $B_x$ lies in $V_C \setminus S$, so `S_next` consists of distinct vertices of $V_C \setminus S$ with $|S_{\mathrm{next}}| \le d|S| \le 2Kd \le 4Kd$, proving (I2). Any edge from $v \in V_C \setminus S$ to an already-placed vertex cannot hit any previously placed vertex (by old (I3), since $v \notin S$), so it hits $B_x$ and places $v \in S_{\mathrm{next}}$, proving (I3).

- **Case 3 (`2K < |S| <= 4Kd`):** By Lemma 4, $Y_{\mathrm{nodes}} \subseteq V_S \subseteq C$ is nonempty with $|Y_{\mathrm{nodes}}| \le 4d - 3$. Deleting $Y_{\mathrm{nodes}}$ and placing all unplaced vertices of $S \cup \bigcup_{y \in Y_{\mathrm{nodes}}} X_y$ ensures (I1): every unplaced $v \in V_C \setminus B_x$ has $T_v \subseteq C \setminus Y_{\mathrm{nodes}}$ containing `rep[v]`. By Lemma 3(1)–(3), `active_cids` enumerates **exactly** the distinct connected components $C'$ of $C \setminus Y_{\mathrm{nodes}}$ (each with an undeleted representative `comp_rep[cid]`), and `idx_to_cid[key_index(rep[v])]` routes each unplaced neighbor $v \in N_G(B_x)$ to the unique component $C'$ containing $V_{C'} \ni v$. (Note $B_x \supseteq S \neq \emptyset$.)
  - **Bag-size bound:** $|B_x| \le |S| + \sum_{y \in Y_{\mathrm{nodes}}} |X_y| \le 4Kd + (4d - 3)K = K(8d - 3)$.
  - **Frontier-size bound (I2):** Let $v \in S_{C'}$ be an unplaced neighbor of some $u \in B_x$. Note $v \notin S$ and $v \notin Y := \bigcup_{y \in Y_{\mathrm{nodes}}} X_y$. Since $uv \in E(G)$, some bag $B_{uv} \in V(T)$ contains $\{u, v\}$. Because $v \notin Y$ and $v$ is unplaced, $B_{uv} \in T_v \subseteq C'$.
    - If $u \in S$ and $u \notin Y$: since $u$ was unplaced before this step, $T_u \subseteq C \setminus Y_{\mathrm{nodes}}$ (by (I1), as no vertex of $u$ lies in $Y_{\mathrm{nodes}}$). Since $B_{uv} \in T_u \cap C'$, we have $\mathrm{rep}[u] \in C'$. By Lemma 4(3), there are at most $2K$ such vertices $u \in S$.
    - If $u \in Y$: then $u \in X_y$ for some $y \in Y_{\mathrm{nodes}}$, while $B_{uv} \in C'$. By connectedness of $T_u$, the path in $T$ from $B_{uv} \in C'$ to $y \in Y_{\mathrm{nodes}}$ exits $C'$ at some node $y' \in N_T(C') \cap Y_{\mathrm{nodes}}$, so $u \in X_{y'}$. By Lemma 4(3), $|N_T(C') \cap Y_{\mathrm{nodes}}| \le 2$, so there are at most $2K$ such vertices $u \in Y$.
    Thus at most $2K + 2K = 4K$ vertices of $B_x$ have a neighbor in $V_{C'}$. Since each has degree $\le d$, $|S_{C'}| \le 4Kd$.
  - **Exact frontier (I3):** Because $S \subseteq B_x$, no vertex $v \in V_{C'}$ belongs to $S$, so by old (I3) $v$ has no edge to any previously placed vertex. Every edge from $v \in V_{C'}$ to $B_x$ places $v \in S_{C'}$. Thus (I3) holds with `parent_bag = x_id`.

**Termination & Partition Validity:** Each Case 1 call deletes a previously undeleted node of $T$ (at most $N \le 2n$ calls); each Case 2 or Case 3 call places at least $|S| \ge 1$ previously unplaced vertices (at most $n$ calls). Hence `BUILD` terminates. When the stack empties, every node of $T$ holding an unplaced vertex has been deleted by (I1), so **every** vertex $v \in V(G)$ has been placed in **exactly one** nonempty bag $B_x$ (thus $|V(P)| \le n$). Each bag $B_x$ has size $\le K(8d - 3)$. Whenever $B_x$ is created, by (I3) every edge between $B_x$ and any previously placed vertex joins $B_x$ to $B_{\mathrm{parent\_bag}}$. Linking the roots $r_1, \dots, r_c$ into a path makes $P$ a single tree without changing any bag or breaking edge coverage. Therefore $(\{B_x\}, P)$ is a valid tree-partition of $G$ of width at most $K(8d - 3) - 1$. By Lemma 5, $(\{B'_x\}, P)$ is a valid domino tree-decomposition of $G$ with $|V(P)| \le n$ and width at most
$$K(8d - 3)(d + 1) - 1 = (k + 1)(8d - 3)(d + 1) - 1 = O(kd^2).$$

---

## 6. Deterministic Worst-Case Running Time Analysis

Let $K = k + 1 \ge 2$, $d \ge 1$, $N \le 2n$. Every vertex $u \in V(G)$ enters $B_x$ **exactly once**, so $\sum_x |B_x| = n$ and $\sum_x \sum_{u \in B_x} (1 + \deg_G(u)) \le (d + 1)n$.

1. **Preprocessing (Lemma 1 + adjacency lists + global arrays):**
   - Building adjacency lists: $O(n + |E|) = O(dn)$.
   - Binarization, `rep`, Euler tour, BFC [BFC00] LCA preprocessing, and allocating global arrays: $O(Kn + N) = O(Kn)$.
2. **All Case 1 calls:** At most $N \le 2n$ calls (each deletes a distinct node of $T$). Total time scanning `bags[r_C]` is $\sum_{t \in V(T)} |X_t| \le KN \le 2Kn$; scanning $\le 3$ neighbors of `r_C` in $T$ is $O(n)$; scanning `adj_G[u]` and calling `key_single` ($O(1)$ per edge) is $O((d + 1)n)$. **Total: $O((K + d)n)$.**
3. **All Case 2 calls:** Scanning `S = B_x` and `adj_G[u]` ($O(1)$ per edge) across all Case 2 calls sums to **$O((d + 1)n)$.**
4. **All Case 3 calls:** Every vertex $s \in S$ is unplaced upon entry and permanently marked placed in Step 6, so the sets $S$ across all Case 3 calls are pairwise disjoint. Because $|S| \ge 2K + 1$ in every Case 3 call, there are **at most $\lfloor n / (2K + 1) \rfloor$** Case 3 calls.
   In a single Case 3 call (with $|S| \le 4Kd$, $|V_S| \le 2|S| - 1 < 8Kd$, $|Y_{\mathrm{nodes}}| \le 4d - 3$, $L \le 4|Y_{\mathrm{nodes}}| + 1 \le 16d$):
   - Steps 1–3 (`wt` counting, sorting `A`, consecutive $O(1)$ `LCA`, sorting `VS`, stack-linking $V_S$, greedy separator, sorting $X_{\mathrm{nodes}}$, building `Y_nodes`): $O(|S|\log|S| + d\log d) = O(Kd\log(Kd))$.
   - Steps 4–5 (sorting $\le 16d$ events, stack sweep, merge-sorting `(labels[ii], ii)` to build `idx_to_cid`, marking `deleted`, routing $\le 3|Y_{\mathrm{nodes}}| \le 12d$ candidate neighbors via $O(\log d)$ binary search on `starts` and $O(1)$ indexing into `comp_rep[0..C_cnt-1]`): $O(d\log d)$.
   - Step 6 (collecting $B_x$ from $S$ and $\bigcup_{y \in Y_{\mathrm{nodes}}} X_y$): $O(|S| + K|Y_{\mathrm{nodes}}|) = O(Kd)$.
   - Step 7 (scanning `adj_G[u]` for each newly placed $u \in B_x$, calling binary search `key_index` in $O(\log d)$ time per neighbor): $O(\log d \cdot \sum_{u \in B_x} (1 + \deg_G(u)))$.
   - Step 8 (pushing at most $12d$ components): $O(d)$.
   Summing over all $\le n/(2K + 1)$ Case 3 calls (and noting $\sum_{\text{Case 3}} \sum_{u \in B_x} (1 + \deg_G(u)) \le (d + 1)n$):
   $$\frac{n}{2K + 1} \cdot O\bigl(Kd\log(Kd)\bigr) + O\bigl(n d \log d\bigr) = O\bigl(n d \log(Kd)\bigr).$$
5. **Post-processing (root linking + Lemma 5):** $O(|V(P)| + n + |E|) = O(dn)$.

Adding items 1–5 yields deterministic worst-case time
$$O\!\bigl(n\bigl(k + 1 + d\log((k + 1)d)\bigr)\bigr).$$
Combined with [Bod96] ($2^{O(k^3)} n$ time for width $\le k$ and $|V(T_0)| \le n$), this runs in $2^{O(k^3)} n + O(n d \log((k + 1)d))$ deterministic worst-case time — i.e., **$O(n)$ linear time** for fixed $k$ and $d$ — and outputs a domino tree-decomposition of width at most $(k + 1)(8d - 3)(d + 1) - 1 = O(kd^2)$. $\square$

---

## 7. Remarks and References

- **Model note:** The $O(1)$-time LCA preprocessing [BFC00] operates in the standard deterministic word-RAM model with $\Theta(\log n)$-bit words (the same RAM model used by [Bod96] for bucket sorting and array indexing).
- **Exactness check:** See [`verify.py`](verify.py) (strict pure-integer AST-audited implementation using only `ast`, `sys`, `+`, `-`, `*`, deterministic stamp arrays, and zero hashing/floats/div/mod/pow/shifts/bitwise ops), which runs the full algorithm and checks every internal invariant (including `key_Y` vs. BFS components, Lemma 2(4), Lemma 4(1)–(3), tree-partition axioms, domino tree-decomposition axioms, and flat `ops/n` linearity across growing grids, king grids, star-trees, Bodlaender Lemma 4.3 graphs, DKKW26 outerplanar graphs $H_{d, m}$, disconnected/edge-case instances, and $80$ deterministic partial $k$-trees).

**References:**
- **[Bod96]** H. L. Bodlaender, *A linear time algorithm for finding tree-decompositions of small treewidth*, *SIAM J. Comput.* **25**(6):1305–1317, 1996.
- **[Bod99]** H. L. Bodlaender, *A note on domino treewidth*, *Discrete Math. Theor. Comput. Sci.* **3**:141–150, 1999 (`doi:10.46298/dmtcs.256`).
- **[BFC00]** M. A. Bender and M. Farach-Colton, *The LCA problem revisited*, *LATIN 2000*, LNCS **1776**, pp. 88–94, 2000.
- **[Kor21]** T. Korhonen, *A single-exponential time 2-approximation algorithm for treewidth*, *FOCS 2021* (`arXiv:2104.07463`).
- **[DKKW26]** M. Distel, A. Kaul, M. Kaul, and D. R. Wood, *Tree-partitions and small-spread tree-decompositions*, `arXiv:2604.05690v1`, 2026.
