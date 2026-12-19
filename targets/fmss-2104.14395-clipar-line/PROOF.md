# Proof: `Partition into Cliques` on Line Graphs Is Fixed-Parameter Tractable (with a $2k^2$-Vertex Proper Kernel)

## Exact Statement Resolved

**Source:** Celina M. H. de Figueiredo, Alexsander A. de Melo, Diana Sasaki, and Ana Silva, *"Revising Johnson's table for the 21st century"*, `arXiv:2104.14395v1` (2021) / *Discrete Applied Mathematics* **323** (2022), 184–200 (`doi:10.1016/j.dam.2021.05.021`), Table 2 and Section 5 (p. 197; revising David S. Johnson, Column 16, *J. Algorithms* **6**(3):434–451, 1985):

> *"Our proposed Table 2 leaves as open the parameterized complexity classification of **Partition into Cliques** for **Line** graphs."*

**Problem (`p-Clique Partition on Line Graphs`):**
- **Input:** A finite simple undirected graph $H$ that is a line graph ($H \cong L(G)$ for some finite simple undirected graph $G$) and a positive integer $k$ (with parameter $k$).
- **Question:** Can $V(H)$ be partitioned into $k$ (nonempty) disjoint cliques? (Equivalently: into *at most* $k$ disjoint cliques; see Remark 1 below.)

**Theorem (Main Result).**
`Partition into Cliques` on line graphs, parameterized by the natural parameter $k$, is in $\mathsf{FPT}$. Specifically:
1. **(Proper Polynomial Kernel)** Given $(H, k)$ with $n = |V(H)|$, $m = |E(H)|$, and $k \in \mathbb{Z}_{\ge 0}$, there is a deterministic $O(n + m)$-time kernelization outputting an equivalent instance $(H', k')$ where $H'$ is a finite simple line graph, $0 \le k' \le k$, and
   $$|V(H')| \le \begin{cases} 1 & \text{if } k' = 0,\\ 3 & \text{if } k' = 1,\\ 2(k')^2 & \text{if } k' \ge 2. \end{cases}$$
   In particular, $|V(H')| \le 2k^2$ for all $k \ge 2$, and the kernel edge-bound is tight (achieved by $G = k K_{1, 2k}$).
2. **(Exact FPT Algorithm)** $(H, k)$ can be decided in deterministic time $O(n + m + k^2 (2k^2 + 3k)^k) = O(n + m) + 2^{O(k \log k)}$ (and a witnessing partition of $V(H)$ into cliques can be output in the same time on YES-instances).
3. **(Multigraph Extension)** The same kernel bounds and FPT time bound hold verbatim if $H$ is the line graph of a finite *loopless multigraph*.

*(Remark 1: "at most $k$" vs. "exactly $k$ nonempty".)*
If $H$ admits a partition into $t \le k$ nonempty disjoint cliques and $k \le |V(H)|$, repeatedly splitting any clique of size $\ge 2$ into two nonempty subcliques produces a partition into *exactly* $k$ nonempty disjoint cliques (every subset of a clique is a clique). Conversely, any partition into $k$ nonempty disjoint cliques is a partition into at most $k$ cliques. For $k > |V(H)|$, the "at most $k$" version is trivially YES (singleton partition) and the "exactly $k$ nonempty" version is trivially NO. Hence we assume $0 \le k \le |V(H)|$ and work with the "at most $k$" version (with the convention that the empty graph has a partition into $0$ cliques).

---

## Proof

Let $G = (V, E)$ be a finite simple undirected graph (no loops, no parallel edges). Its **line graph** $L(G)$ has vertex set $V(L(G)) = E(G)$, with two distinct edges $e, f \in E(G)$ adjacent in $L(G)$ iff $e \cap f \neq \emptyset$. Denote by $\theta(H)$ the minimum number of cliques partitioning $V(H)$ (with $\theta(\emptyset) = 0$).

### Lemma 1 (Cliques in $L(G)$)
Let $G = (V, E)$ be a finite simple graph, and let $C \subseteq E(G)$ be a nonempty clique of $L(G)$. Then at least one of the following holds:
1. **(Star type)** There exists a vertex $v \in V(G)$ such that $v \in e$ for every $e \in C$.
2. **(Triangle type)** There exist three pairwise distinct vertices $u, v, w \in V(G)$ such that $C = \{uv, vw, wu\}$ (so $|C| = 3$).

*Proof.*
If $|C| = 1$, say $C = \{uv\}$, then (1) holds with $v$. If $|C| = 2$, say $C = \{e_1, e_2\}$, then adjacency in $L(G)$ gives $e_1 \cap e_2 \neq \emptyset$, so (1) holds with any $v \in e_1 \cap e_2$.

Now suppose $|C| \ge 3$. Choose two distinct edges $e_1, e_2 \in C$. Since $G$ is simple and $e_1 \cap e_2 \neq \emptyset$, they share a unique vertex $v$: write $e_1 = \{v, u\}$ and $e_2 = \{v, w\}$ with $u, v, w$ pairwise distinct.
- **Case A:** Every $e \in C$ contains $v$. Then (1) holds.
- **Case B:** Some $e_3 \in C$ does not contain $v$. Since $e_3$ intersects both $e_1 = \{v, u\}$ and $e_2 = \{v, w\}$ and avoids $v$, we must have $u \in e_3$ and $w \in e_3$, hence $e_3 = \{u, w\}$. Let $e \in C$ be arbitrary. If $v \in e$, write $e = \{v, x\}$; since $e$ must intersect $e_3 = \{u, w\}$ and $v \notin \{u, w\}$, we get $x \in \{u, w\}$, so $e \in \{e_1, e_2\}$. If $v \notin e$, then since $e$ must intersect $e_1$ and $e_2$, we get $e = \{u, w\} = e_3$. Thus $C = \{e_1, e_2, e_3\} = \{uv, vw, wu\}$, giving (2). $\square$

### Lemma 2 (Star–Triangle Normalization)
For every finite simple graph $G = (V, E)$ and every integer $k \ge 0$, we have $\theta(L(G)) \le k$ if and only if there exist a vertex subset $S \subseteq V(G)$ and a family $\mathcal{T}$ of pairwise edge-disjoint triangles ($K_3$ subgraphs) of $G - S$ such that
$$E(G - S) = \bigsqcup_{T \in \mathcal{T}} E(T) \qquad \text{and} \qquad |S| + |\mathcal{T}| \le k.$$

*(Note: this normalization also appears as Lemma 1(i) for "ST-partitions" in `arXiv:2003.08255v2`; we give a full self-contained proof.)*

*Proof.*
**($\Leftarrow$)** Suppose $(S, \mathcal{T})$ satisfies the condition. Fix an arbitrary ordering $S = \{v_1, \dots, v_s\}$. For every edge $e \in E(G) \setminus E(G - S)$, assign $e$ to $C_{i(e)}$ where $i(e) = \min\{i \in \{1, \dots, s\} : v_i \in e\}$. Each nonempty $C_i$ is a star-type clique of $L(G)$ (every edge in $C_i$ contains $v_i$), and each $E(T)$ ($T \in \mathcal{T}$) is a triangle-type clique of $L(G)$. Since every edge of $G$ either has an endpoint in $S$ (hence lies in a unique $C_i$) or has both endpoints in $V(G) \setminus S$ (hence belongs to $E(G - S)$ and lies in a unique $E(T)$), the nonempty sets among $\{C_1, \dots, C_s\} \cup \{E(T) : T \in \mathcal{T}\}$ partition $E(G) = V(L(G))$ into at most $|S| + |\mathcal{T}| \le k$ cliques.

**($\Rightarrow$)** Suppose $\mathcal{P}$ is a partition of $E(G)$ into $m \le k$ nonempty disjoint cliques of $L(G)$. By Lemma 1, classify each clique in $\mathcal{P}$ as either star type (choosing one center vertex $v \in V(G)$ shared by all its edges) or triangle type (not star type, hence $E(T)$ for a triangle $T$ in $G$). Whenever two star-type cliques in $\mathcal{P}$ have the same chosen center $v$, replacing them by their union yields a single star-type clique centered at $v$ and strictly decreases the total number of cliques.

Thus we may represent a clique partition of size at most $k$ as a triple $(S, \sigma, \mathcal{T})$, where $S \subseteq V(G)$, $\sigma : S \to 2^{E(G)}$ assigns to each $v \in S$ a nonempty set of edges incident to $v$, $\mathcal{T}$ is a set of triangles of $G$, the sets $\{\sigma(v) : v \in S\} \cup \{E(T) : T \in \mathcal{T}\}$ are pairwise disjoint and have union $E(G)$, and $|S| + |\mathcal{T}| \le k$.

Among all such valid triples $(S, \sigma, \mathcal{T})$ with $|S| + |\mathcal{T}| \le k$, choose one minimizing $|\mathcal{T}|$. We claim that no triangle $T \in \mathcal{T}$ contains any vertex of $S$.

Suppose for contradiction that some $T \in \mathcal{T}$ has vertex set $\{u, v, w\}$ with $u \in S$. Construct $(S', \sigma', \mathcal{T}')$ by removing $T$ from $\mathcal{T}$ (so $\mathcal{T}' = \mathcal{T} \setminus \{T\}$), adding the two edges $uv, uw$ to $\sigma(u)$, and handling the remaining edge $vw$ as follows:
- If $v \in S$, set $S' = S$ and add $vw$ to $\sigma(v)$ (keeping all other $\sigma(x)$ unchanged). Then $|S'| + |\mathcal{T}'| = |S| + |\mathcal{T}| - 1 < k$.
- If $v \notin S$, set $S' = S \cup \{v\}$, define $\sigma'(v) = \{vw\}$, and keep all other $\sigma(x)$ unchanged (except adding $uv, uw$ to $\sigma(u)$). Then $|S'| + |\mathcal{T}'| = (|S| + 1) + (|\mathcal{T}| - 1) = |S| + |\mathcal{T}| \le k$.

(Notice that in the second case, adding $v$ to $S$ may cause *other* triangles in $\mathcal{T}'$ to now intersect $S'$, which is allowed since we only claim a contradiction to the minimality of $|\mathcal{T}|$.) In both cases, every edge in $\sigma'(x)$ is incident to $x$ and nonempty for all $x \in S'$, the family $\{\sigma'(x) : x \in S'\} \cup \{E(T') : T' \in \mathcal{T}'\}$ still partitions $E(G)$ (because $E(T) = \{uv, uw, vw\}$ was redistributed without duplication or omission), $|S'| + |\mathcal{T}'| \le k$, and $|\mathcal{T}'| = |\mathcal{T}| - 1 < |\mathcal{T}|$. Contradiction!

Therefore, every $T \in \mathcal{T}$ satisfies $V(T) \cap S = \emptyset$, so $T$ is a triangle in $G - S$. Because every edge in $\bigcup_{v \in S} \sigma(v)$ has at least one endpoint in $S$, no such edge lies in $G - S$. Hence $E(G - S) = \bigsqcup_{T \in \mathcal{T}} E(T)$ with $|S| + |\mathcal{T}| \le k$. $\square$

Call a pair $(S, \mathcal{T})$ satisfying Lemma 2 a **normalized solution** of $(G, k)$.

### Lemma 3 (High-Degree Reduction Rule)
Let $G = (V, E)$ be a finite simple graph, let $k \ge 1$ be an integer, and let $v \in V(G)$ satisfy $\deg_G(v) > 2k$. Then $\theta(L(G)) \le k$ if and only if $\theta(L(G - v)) \le k - 1$.

*Proof.*
**($\Leftarrow$)** Let $(S', \mathcal{T}')$ be a normalized solution of $(G - v, k - 1)$. Set $S = S' \cup \{v\}$ and $\mathcal{T} = \mathcal{T}'$. Since $v \notin S'$, we have $|S| + |\mathcal{T}| = |S'| + 1 + |\mathcal{T}'| \le k$, and $G - S = (G - v) - S'$, so $E(G - S) = \bigsqcup_{T \in \mathcal{T}} E(T)$. By Lemma 2, $\theta(L(G)) \le k$.

**($\Rightarrow$)** Let $(S, \mathcal{T})$ be a normalized solution of $(G, k)$. Suppose for contradiction that $v \notin S$. Partition the edges incident to $v$ in $G$ into two sets:
- Edges $\{v, u\}$ with $u \in S$: since $G$ is simple, there are at most $|S|$ such edges.
- Edges $\{v, u\}$ with $u \in V(G) \setminus S$: these are edges of $G - S$, so each belongs to a unique triangle $T \in \mathcal{T}$, and necessarily $v \in V(T)$. Each triangle $T \in \mathcal{T}$ containing $v$ contains exactly $2$ edges incident to $v$, and the triangles in $\mathcal{T}$ are pairwise edge-disjoint, so there are at most $2|\mathcal{T}|$ such edges.

Hence
$$\deg_G(v) \le |S| + 2|\mathcal{T}| \le 2(|S| + |\mathcal{T}|) \le 2k,$$
contradicting $\deg_G(v) > 2k$. Therefore $v \in S$. Setting $S' = S \setminus \{v\} \subseteq V(G - v)$ and $\mathcal{T}' = \mathcal{T}$ gives $(G - v) - S' = G - S$, so $E((G - v) - S') = \bigsqcup_{T \in \mathcal{T}'} E(T)$ and $|S'| + |\mathcal{T}'| = |S| - 1 + |\mathcal{T}| \le k - 1$. By Lemma 2, $\theta(L(G - v)) \le k - 1$. $\square$

### Lemma 4 (Size Bounds After Reduction)
Let $G = (V, E)$ be a finite simple graph with no isolated vertices, let $k \ge 0$ be an integer, and assume $\Delta(G) \le 2k$. If $\theta(L(G)) \le k$, then:
1. $|E(G)| \le \begin{cases} 0 & \text{if } k = 0,\\ 3 & \text{if } k = 1,\\ 2k^2 & \text{if } k \ge 2. \end{cases}$
2. $|V(G)| \le 2k^2 + k$ for all $k \ge 0$.

*Proof.*
Let $(S, \mathcal{T})$ be a normalized solution of $(G, k)$, and write $s = |S|$ and $r = |\mathcal{T}|$, so $s, r \in \mathbb{Z}_{\ge 0}$ and $s + r \le k$. Every edge of $G$ either has an endpoint in $S$ (at most $\sum_{v \in S} \deg_G(v) \le 2ks$ edges) or lies in some triangle $T \in \mathcal{T}$ (exactly $3r$ edges). Thus
$$|E(G)| \le 2ks + 3r \le 2ks + 3(k - s) = (2k - 3)s + 3k.$$
- If $k = 0$, then $s = r = 0$, so $|E(G)| = 0$.
- If $k = 1$, then $2k - 3 = -1 < 0$, so the maximum over $0 \le s \le 1$ is at $s = 0$, giving $|E(G)| \le 3$.
- If $k \ge 2$, then $2k - 3 \ge 1 > 0$, so the maximum over $0 \le s \le k$ is at $s = k$, giving $|E(G)| \le (2k - 3)k + 3k = 2k^2$.

For $|V(G)|$, since $G$ has no isolated vertices, every vertex $u \in V(G) \setminus (S \cup \bigcup_{T \in \mathcal{T}} V(T))$ has at least one neighbor in $S$ (it cannot have a neighbor in $V(G) \setminus S$, since all edges of $G - S$ lie in $\bigcup_{T \in \mathcal{T}} E(T)$). The number of such vertices is at most $\sum_{v \in S} \deg_G(v) \le 2ks$. Therefore
$$|V(G)| \le s + 3r + 2ks \le (2k + 1)s + 3(k - s) = (2k - 2)s + 3k.$$
For $k = 0$, this is $0 = 2(0)^2 + 0$. For $k \ge 1$, we have $2k - 2 \ge 0$, so the maximum over $0 \le s \le k$ is at $s = k$, giving $|V(G)| \le (2k - 2)k + 3k = 2k^2 + k$. $\square$

*(Tightness: for $k \ge 2$, the disjoint union of $k$ stars $K_{1, 2k}$ has $\Delta = 2k$, $|E(G)| = 2k^2$, $|V(G)| = 2k^2 + k$, and $\theta(L(G)) = k$; for $k = 1$, $K_3$ has $\Delta = 2$, $|E(G)| = 3$, $|V(G)| = 3$, and $\theta(L(G)) = 1$.)*

### Proof of Main Theorem (Parts 1 & 2)

**Step 1 (Root Graph Reconstruction in Linear Time).**
Given a line graph $H$ with $n = |V(H)|$, $m = |E(H)|$, and integer $k \ge 0$:
- If $k = 0$: output $(L(\emptyset), 0)$ if $n = 0$, or $(L(K_2), 0) = (K_1, 0)$ if $n \ge 1$ (NO-instance, $k' = 0 \le k$, $|V(H')| = 1$).
- If $k \ge n$: output $(L(\emptyset), 0)$ (YES-instance, $k' = 0 \le k$, singleton cliques partition $V(H)$).
- Otherwise $1 \le k < n$. Construct in deterministic $O(n + m)$ time a finite simple graph $G = (V, E)$ with no isolated vertices such that $L(G) \cong H$ (Roussopoulos 1973, *Inf. Process. Lett.* **2**:108–112; Lehot 1974, *J. ACM* **21**:569–575). Note that $|E(G)| = n$ and $|V(G)| \le 2n$. (Even if $H$ contains $K_3$ connected components, where $K_3$ and $K_{1,3}$ are both valid root graphs, either choice satisfies $L(G) \cong H$, so $\theta(L(G)) = \theta(H)$.) Also retain the bijection $\phi : E(G) \xrightarrow{\sim} V(H)$.

**Step 2 (Linear-Time Proper Kernelization).**
Maintain a current simple graph $G'$ (initially $G$) and budget $k'$ (initially $k$), together with vertex degrees and a list of vertices of degree $> 2k'$ (or bucketed by degree in $\{0, \dots, |V(G)| - 1\}$). Repeat:
- **(R1)** Delete any isolated vertex ($\deg_{G'}(v) = 0$). Obviously $\theta(L(G' - v)) = \theta(L(G'))$.
- **(R2)** If $k' \ge 1$ and there exists $v \in V(G')$ with $\deg_{G'}(v) > 2k'$, record $v$ in the forced star-center set $S_0$, delete $v$ (and its incident edges) from $G'$, and decrement $k' \leftarrow k' - 1$. Safe by Lemma 3.
  *(Implementation note for $O(n + m)$ time: as $k'$ decreases, vertices whose degree exceeds the new threshold $2k'$ are caught by scanning degree buckets downward from $2k_{\text{prev}}$ to $2k' + 1$. Each vertex and edge is deleted at most once, so the entire loop runs in $O(|V(G)| + |E(G)|) = O(n + m)$ time!)*

When neither (R1) nor (R2) applies:
- If $|E(G')| = 0$: return the trivial YES-instance $(L(\emptyset), 0)$ ($k' = 0 \le k$, $|V(H')| = 0$).
- If $k' = 0$ and $|E(G')| > 0$: return the trivial NO-instance $(L(K_2), 0) = (K_1, 0)$ ($k' = 0 \le k$, $|V(H')| = 1$).
- If $k' = 1$ and $|E(G')| > 3$, or if $k' \ge 2$ and $|E(G')| > 2(k')^2$: by Lemma 4, $(G', k')$ is a NO-instance; return the fixed trivial NO-instance $(L(2K_2), 1) = (\overline{K_2}, 1)$ (here $1 \le k' \le k$, $|V(L(2K_2))| = 2 \le 3$, and $\theta(L(2K_2)) = 2 > 1$).
- Otherwise, $k' \ge 1$, $G'$ is a finite simple graph with no isolated vertices, $\Delta(G') \le 2k'$, $|E(G')| \le 3$ (if $k' = 1$) or $|E(G')| \le 2(k')^2$ (if $k' \ge 2$), and $|V(G')| \le 2(k')^2 + k'$ (if $|V(G')| > 2(k')^2 + k'$, return $(L(2K_2), 1)$ as above).

Output $(H', k') = (L(G'), k')$. Note that $H'$ is a simple line graph (constructed in $O(|E(G')| \cdot \Delta(G')) = O((k')^3)$ time), $0 \le k' \le k$, $|V(H')| = |E(G')|$ satisfies the claimed bound, and $(H', k')$ is equivalent to $(H, k)$. This proves **Part 1**.

**Step 3 (Exact FPT Algorithm on the Kernel).**
On a non-trivial kernel $(G', k')$ with $k' \ge 1$, $\Delta(G') \le 2k'$, $|V(G')| \le 2(k')^2 + k'$, and $|E(G')| \le \max(2(k')^2, 3)$:

Enumerate all subsets $S \subseteq V(G')$ with $|S| = s \le k'$. For each $S$:
1. Form $F = G' - S$ in $O(|V(G')| + |E(G')|) = O((k')^2)$ time.
2. Check whether $|E(F)| \equiv 0 \pmod 3$ and $|E(F)| \le 3(k' - s)$. If not, skip $S$.
3. Otherwise let $r = |E(F)| / 3 \le k' - s$, and decide whether $E(F)$ can be partitioned into $r$ edge-disjoint triangles by the recursive procedure `TriPart(H_rem)`:
   - If $E(H_{\mathrm{rem}}) = \emptyset$, return YES (with empty triangle list).
   - Pick an arbitrary edge $e = \{u, v\} \in E(H_{\mathrm{rem}})$.
   - Compute $W = N_{H_{\mathrm{rem}}}(u) \cap N_{H_{\mathrm{rem}}}(v)$. Since $\Delta(H_{\mathrm{rem}}) \le \Delta(G') \le 2k'$ and $v \in N_{H_{\mathrm{rem}}}(u)$ (simplicity), we have $|W| \le 2k' - 1$.
   - For each $w \in W$, recurse on $H_{\mathrm{rem}} \setminus \{uv, uw, vw\}$; if it succeeds, return YES (prepending triangle $\{u, v, w\}$).
   - If no $w \in W$ succeeds, return NO.

If some $S$ succeeds with triangle list $\mathcal{T}$, return YES (and recover the clique partition of $H$ via star centers $S_0 \cup S$ and triangles $\mathcal{T}$, mapped through $\phi$, splitting cliques arbitrarily if exactly $k$ nonempty cliques are requested). If no $S$ succeeds, return NO.

**Correctness.** By Lemma 2, $(G', k')$ is a YES-instance iff there exists a normalized solution $(S, \mathcal{T})$ with $|S| \le k'$ and $E(G' - S) = \bigsqcup_{T \in \mathcal{T}} E(T)$, $|\mathcal{T}| \le k' - |S|$. In any such edge-partition into triangles, the chosen edge $e = \{u, v\}$ must belong to a unique triangle $\{u, v, w\}$ with $w \in W$, and removing its 3 edges leaves a graph partitionable into $|\mathcal{T}| - 1$ triangles. Thus `TriPart(F)` returns YES iff $F$ admits an edge-partition into $r = |E(F)|/3$ triangles.

**Running Time.**
- For each subset $S$ of size $s$ passing Step 2, the recursion depth of `TriPart` is $r \le k' - s$, and the branching factor is at most $2k' - 1$. By induction on $r \ge 0$, the total number of recursive calls is at most
  $$\sum_{j=0}^{r} (2k' - 1)^j \le (2k')^r \le (2k')^{k' - s}$$
  (base $r = 0$: $1 = (2k')^0$; step: $1 + (2k'-1)(2k')^r \le (2k')^r + (2k'-1)(2k')^r = (2k')^{r+1}$ since $k' \ge 1$).
- Each recursive call takes $O(k')$ time (finding an edge, intersecting two neighborhoods of size $\le 2k'$, removing/restoring 3 edges in adjacency sets/bitmasks).
- Note that for every $0 \le s \le k'$, $\binom{N}{s} \le \frac{N^s}{s!} \le \binom{k'}{s} N^s$. Setting $N = 2(k')^2 + k'$, the total time across all subsets $S$ is bounded by
  $$\sum_{s=0}^{k'} \binom{N}{s} \left(O((k')^2) + O(k') \cdot (2k')^{k'-s}\right) \le O((k')^2) \sum_{s=0}^{k'} \binom{k'}{s} N^s (2k')^{k'-s} = O((k')^2 (N + 2k')^{k'}) = O(k^2 (2k^2 + 3k)^k).$$
- For the trivial edge case $k' = 0$, the kernel finishes in $O(1)$ time.
- For $k' \ge 1$, we have $2(k')^2 + 3k' = O(k^2)$, so $(2k^2 + 3k)^k = 2^{O(k \log k)}$. Together with the $O(n + m)$ root-graph reconstruction and kernelization (and $O(n)$ certificate reconstruction), the total deterministic time is
  $$O\!\left(n + m + k^2 (2k^2 + 3k)^k\right) = O(n + m) + 2^{O(k \log k)}.$$
This proves **Part 2** (and hence that `Partition into Cliques` on line graphs is in $\mathsf{FPT}$). $\square$

---

## Proof of Part 3 (Extension to Finite Loopless Multigraphs)

Let $G = (V, E)$ be a finite loopless multigraph (parallel edges allowed, no self-loops), and let $G_{\mathrm{simp}}$ be its underlying simple graph (one edge $uv$ for each pair of distinct vertices joined by at least one edge in $G$). We claim $\theta(L(G)) = \theta(L(G_{\mathrm{simp}}))$:
1. **($\theta(L(G_{\mathrm{simp}})) \le \theta(L(G))$)** Choose one representative edge $e_{uv} \in E(G)$ for each edge $uv \in E(G_{\mathrm{simp}})$, and let $E_0 = \{e_{uv}\} \subseteq E(G)$. Two edges in $E_0$ share an endpoint in $G$ iff they share an endpoint in $G_{\mathrm{simp}}$, so $L(G)[E_0] \cong L(G_{\mathrm{simp}})$ is an induced subgraph of $L(G)$. Intersecting any clique partition of $L(G)$ with $E_0$ (and discarding empty intersections) yields a clique partition of $L(G_{\mathrm{simp}})$ of no greater size.
2. **($\theta(L(G)) \le \theta(L(G_{\mathrm{simp}}))$)** Take a normalized solution $(S, \mathcal{T})$ of $(G_{\mathrm{simp}}, \theta(L(G_{\mathrm{simp}})))$. Assign every edge $e \in E(G)$ with endpoints $\{u, v\}$ according to the unique clique covering $uv \in E(G_{\mathrm{simp}})$: if $u \in S$ or $v \in S$, place $e$ in the star clique of $\min\{i : v_i \in \{u, v\}\}$; otherwise $uv$ belongs to a unique triangle $T \in \mathcal{T}$ on some $\{u, v, w\}$, and place $e$ in the clique $\widehat{T} = \{f \in E(G) : f \subseteq \{u, v, w\}\}$. Every pair of edges in $\widehat{T}$ are 2-element subsets of a 3-element set, so by pigeonhole they intersect; hence $\widehat{T}$ is a clique in $L(G)$. All resulting nonempty sets partition $E(G)$ into at most $|S| + |\mathcal{T}| = \theta(L(G_{\mathrm{simp}}))$ cliques.

Algorithmically, this reduction can be performed directly on $H = L(G)$ in $O(n + m)$ time without reconstructing the multigraph $G$. Two distinct vertices $x, y \in V(H)$ are **true twins** if $N_H[x] = N_H[y]$. For any finite simple graph $H$ and any true twins $x, y \in V(H)$, we have $\theta(H) = \theta(H - y)$: $H - y$ is an induced subgraph of $H$, and conversely any clique partition of $H - y$ extends to $H$ by inserting $y$ into the clique containing $x$ (since every vertex in $N_H[x] \setminus \{y\}$ is adjacent to $y$). Parallel edges in a loopless multigraph $G$ are true twins in $L(G)$. Grouping vertices by identical closed neighborhood $N_H[v]$ via radix sort (total list length $n + 2m$, taking $O(n + m)$ time) and retaining one representative per class yields an induced subgraph $H_{\mathrm{dedup}}$ of $L(G_{\mathrm{simp}})$—hence the line graph of a simple subgraph of $G_{\mathrm{simp}}$—satisfying $\theta(H_{\mathrm{dedup}}) = \theta(H)$. Applying Parts 1–2 to $(H_{\mathrm{dedup}}, k)$ gives the exact same kernel size bounds and FPT running time (and re-inserting each deleted twin into its representative's clique yields a valid clique partition of $H$).

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/fmss-2104.14395-clipar-line/verify.py
```
Exact-arithmetic pure-stdlib Python (`0 float`, `0 ast.Div`), checking Lemmas 1–4, tightness, the full kernelization+FPT solver against brute-force $\theta(L(G))$ (coloring of $\overline{L(G)}$), explicit clique partition certificates, the binomial complexity inequalities, and the loopless multigraph extension.

## Note on What This Is Not

This is a self-contained written proof with exact-arithmetic computational verification of every lemma on finite instances; it is not peer-reviewed and has not yet been formalized in Lean. It also does not settle the parameterized complexity of `Partition into Cliques` on `Circle` graphs (`arXiv:2104.14395v1`, `02-Parameterized.tex` L107, known to be in $\mathsf{XP}$), nor the remaining `Chromatic Index` open entries of Johnson's 1985 table.
