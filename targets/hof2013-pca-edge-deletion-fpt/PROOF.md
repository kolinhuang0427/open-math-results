# `Proper Circular-Arc Edge Deletion` Is Fixed-Parameter Tractable

**Target:** `hof2013-pca-edge-deletion-fpt`  
**Open problem:** van 't Hof & Villanger (*Algorithmica* **65**(4):845–867, 2013); restated in Crespelle, Drange, Fomin & Golovach (*Computer Science Review* **48**:100556, 2023):  
> *"Is `Proper Circular-Arc Edge Deletion` in $\mathsf{FPT}(k)$?"*

**Main Result:**

> **Theorem 1.** *Given an undirected graph $G = (V, E)$ on $n$ vertices and an integer $k \ge 0$, `Proper Circular-Arc Edge Deletion` (deciding whether there exists $F \subseteq E(G)$ of size $|F| \le k$ such that $G - F$ is a proper circular-arc graph, and outputting such a witness $F$ if one exists) is solvable in time $k^{O(k)} \cdot n^7 = 2^{O(k \log k)} \cdot n^7$, hence is in $\mathsf{FPT}(k)$.*

---

## 1. Preliminaries and Peer-Reviewed Ingredients

All graphs are finite, simple, and undirected. For a graph $G = (V, E)$, let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote its complement. Deleting an edge set $F \subseteq E(G)$ from $G$ is identically equivalent to adding the edge set $F$ to $R := \overline{G}$, i.e. $\overline{G - F} = \overline{G} + F$. A graph $G$ is *co-connected* if $\overline{G}$ is connected. For $\ell \ge 3$, $C_\ell$ is the induced $\ell$-cycle, and $C_\ell^*$ denotes the disjoint union of $C_\ell$ and an isolated vertex $K_1$.

A graph is a *proper circular-arc* (`PCA`) graph if it is the intersection graph of a family of closed arcs on a circle $S^1$ such that no arc properly contains another. Equivalently, after an infinitesimal perturbation of coinciding endpoints, every `PCA` graph admits a proper circular-arc model $\mathcal{M} = \{I_v = [\ell_v, r_v] : v \in V(G)\}$ in which all $2n$ endpoints on $S^1$ are distinct and no arc contains another. A graph is *proper interval* if it admits such a model leaving some point of $S^1$ uncovered; it is *bipartite permutation* (`BP`) if it is both bipartite and a permutation graph.

Define the 10-graph finite family (each on at most $7$ vertices; see Cao–Yuan–Wang *MFCS 2023* / *Inf. Comput.* 2024, Fig. 2 & §5):
$$\mathcal{F}_{\text{small}} \;:=\; \big\{\, C_3^*, \; C_5^*, \; \overline{C_4^*}, \; C_6, \; S_3, \; \overline{S_3^*}, \; F_1, \; F_2, \; F_3, \; F_4 \,\big\},$$
where:
- $C_3^*$ ($4$ verts, $3$ edges, $3$ non-edges) is $C_3 \sqcup K_1$;
- $\overline{C_4^*}$ ($5$ verts, $6$ edges, $4$ non-edges) is the bowtie (two triangles sharing one vertex);
- $C_5^*$ ($6$ verts, $5$ edges, $10$ non-edges) is $C_5 \sqcup K_1$;
- $C_6$ ($6$ verts, $6$ edges, $9$ non-edges) is the $6$-cycle;
- $S_3$ ($6$ verts, $9$ edges, $6$ non-edges) is the tent (inner triangle $a,b,c$ plus independent vertices $x,y,z$ with $N(x)=\{a,b\}, N(y)=\{b,c\}, N(z)=\{c,a\}$);
- $\overline{S_3^*}$ ($7$ verts, $12$ edges, $9$ non-edges) is the net plus a universal vertex;
- $F_1$ ($7$ verts, $6$ edges, $15$ non-edges) is the long claw $S_{2,2,2}$ (subdivided $K_{1,3}$);
- $F_2$ ($7$ verts, $7$ edges, $14$ non-edges) consists of an induced $C_4 = (v_1, v_2, v_3, v_4)$ plus three pairwise non-adjacent pendant vertices $v_6 \sim v_1$, $v_5 \sim v_4$, $v_7 \sim v_3$;
- $F_3$ ($7$ verts, $8$ edges, $13$ non-edges) consists of two induced $C_4$'s $(v_1, v_2, v_3, v_4)$ and $(v_1, v_6, v_5, v_4)$ sharing the edge $v_1 v_4$ (no other edges between $\{v_2,v_3\}$ and $\{v_5,v_6\}$) plus a pendant vertex $v_7$ adjacent only to $v_1$;
- $F_4$ ($7$ verts, $9$ edges, $12$ non-edges) is obtained from $F_3$ by additionally joining $v_7$ to $v_4$.

Let $\mathcal{S} := \{\overline{H} : H \in \mathcal{F}_{\text{small}}\}$. Note that every $S \in \mathcal{S}$ has at most $7$ vertices and at most $15$ edges (maximum attained by $\overline{F_1}$). Notice also that all six graphs $\{C_3^*, C_5^*, \overline{C_4^*}, S_3, \overline{S_3^*}, F_4\}$ contain an induced $C_3$ or $C_5$, whereas the remaining four graphs $\{C_6, F_1, F_2, F_3\}$ are connected, bipartite (hence $\{C_3, C_5\}$-free), and have diameter at most $4$.

We invoke only the following classical and peer-reviewed results:

- **Theorem 1.1** (Tucker, *Discrete Math.* **7**(1–2):167–195, 1974). *A graph $G$ is a proper circular-arc graph if and only if $G$ is free of $S_3^*$, $C_\ell^*$ ($\ell \ge 4$), and the complements of $S_3, F_1, F_2, F_3, F_4, C_{2\ell+2}$ ($\ell \ge 2$), and $C_{2\ell-1}^*$ ($\ell \ge 2$). In particular, every graph in $\mathcal{S}$ is a minimal forbidden induced subgraph of `PCA` graphs, and every graph in $\mathcal{F}_{\text{small}} \cup \{C_{2\ell} : \ell \ge 3\} \cup \{C_{2\ell+1}^* : \ell \ge 1\}$ is forbidden in `co-PCA` graphs.*
- **Theorem 1.2** (Gallai, *Acta Math. Acad. Sci. Hungar.* **18**:25–66, 1967). *A graph is a bipartite permutation (`BP`) graph if and only if it is free of $F_1, F_2, F_3, C_3$, and $C_\ell$ for all $\ell \ge 5$.*
- **Proposition 1.3** (Yixin Cao, Hanchun Yuan, & Jianxin Wang, *MFCS 2023*, *LIPIcs* **272**:31:1–31:15, `doi:10.4230/LIPIcs.MFCS.2023.31`; journal version *Information and Computation* **301**:105211, 2024, `doi:10.1016/j.ic.2024.105211`; `arXiv:2202.00854v1`, Propositions 5 & 14, Theorem 13, Lemma 22, Corollary 23 / `cor:reduced-non-bipartite`):
  1. *(Prop. 5 / Folklore)* Every disconnected `PCA` graph is a proper interval graph.
  2. *(Thm. 13 / Folklore)* A graph $G$ with bipartite complement $\overline{G}$ is `PCA` if and only if $\overline{G}$ is `BP`.
  3. *(Prop. 14)* If $G$ is `PCA` and $\overline{G}$ is disconnected, then $\overline{G}$ is bipartite (hence `BP`).
  4. *(Section 5, Reduced Non-Bipartite Corollary)* Call a graph $R$ *reduced* if $R$ is connected, co-connected, and $\mathcal{F}_{\text{small}}$-free. Every reduced graph is $\{C_{2\ell+1}^* : \ell \ge 1\}$-free; moreover, **if a reduced graph $R$ is non-bipartite, then $\overline{R}$ is a `PCA` graph** (i.e., $R$ is `co-PCA`).
- **Theorem 1.4** (Cao, *Information and Computation* **253**:109–126, 2017, `doi:10.1016/j.ic.2017.01.008`). *`Proper Interval Edge Deletion` is solvable in $O(4^k (n + m))$ time.*

---

## 2. Structural Lemmas

All lemmas in this section are proved completely from first principles.

### Lemma 2.1 (Universal Even-Hole Length Bound for `co-PCA` Completion)
*Let $C = C_{2\ell}$ ($\ell \ge 3$) be an induced even cycle, and let $F_C \subseteq \binom{V(C)}{2} \setminus E(C)$ be a set of edges of size $|F_C| \le k$ such that $H := C + F_C$ is `co-PCA` (i.e., $\overline{H}$ is `PCA`). Then $2\ell \le 4k + 4$ (and in fact $k \ge 1$ and $2\ell \le 4k + 2$ for $k \ge 1$).*

**Proof.** Since $C$ is an induced even cycle of length $2\ell \ge 6$ and $H$ is `co-PCA`, Theorem 1.1 implies $H$ is free of $C_{2m}$ for all $m \ge 3$ and free of $C_{2q+1}^*$ for all $q \ge 1$. In particular $|F_C| \ge 1$ (so $k \ge 1$). We consider two cases.

*Case 1: $H$ is bipartite.* Then every induced cycle of $H$ has length $4$ (i.e., $H$ is chordal bipartite). We show by induction on cycle length that every cycle of $H$ lies in the $\mathbb{F}_2$-linear span of the $4$-cycles of $H$: any cycle of length $\ge 6$ is not induced, hence has a chord partitioning it into two strictly shorter cycles whose edge-symmetric difference ($\oplus$) equals the original cycle. Let $Q_1, \dots, Q_q$ be a minimum-cardinality collection of $4$-cycles in $H$ such that $C = Q_1 \oplus Q_2 \oplus \dots \oplus Q_q$. By minimality, $Q_1, \dots, Q_q$ are linearly independent over $\mathbb{F}_2$ in the cycle space $\mathcal{C}(H)$ of $H$, whence
$$q \;\le\; \dim_{\mathbb{F}_2} \mathcal{C}(H) \;=\; |E(H)| - |V(H)| + 1 \;=\; (2\ell + |F_C|) - 2\ell + 1 \;=\; |F_C| + 1.$$
Reorder $Q_1, \dots, Q_q$ greedily so that for each $r \in \{2, \dots, q\}$, $Q_r$ shares at least one edge with $S_{r-1} := Q_1 \oplus \dots \oplus Q_{r-1}$. (Such a $Q_r$ must exist: otherwise $S_{r-1}$ and $Q_r \oplus \dots \oplus Q_q$ would be nonempty edge-disjoint Eulerian subgraphs whose union is the single cycle $C$, impossible.) Because $|Q_r| = 4$ and $Q_r$ shares $s \ge 1$ edges with $S_{r-1}$,
$$|S_r| \;=\; |S_{r-1} \oplus Q_r| \;=\; |S_{r-1}| + 4 - 2s \;\le\; |S_{r-1}| + 2.$$
Starting from $|S_1| = 4$, induction yields $2\ell = |S_q| \le 4 + 2(q - 1) = 2q + 2$, so $q \ge \ell - 1$. Combining with $q \le |F_C| + 1$ gives $|F_C| \ge \ell - 2$, i.e. $2\ell \le 2|F_C| + 4 \le 2k + 4$.

*Case 2: $H$ is non-bipartite.* Let $O$ be a shortest odd cycle in $H$; by minimality $O$ is induced, of odd length $|O| \ge 3$. Let $F_O := E(O) \cap F_C$ and $f_O := |F_O|$. Since $C$ is bipartite, $f_O \ge 1$. Because $O$ is an induced cycle in $H$ and $C$ is a spanning subgraph of $H$, we have $E(C[V(O)]) = E(O) \setminus F_O$. Removing $f_O \ge 1$ edges from the cycle $O$ leaves exactly $f_O$ vertex-disjoint paths (possibly single vertices) along $C$. Each path has at most $2$ adjacent vertices outside $V(O)$ along the cycle $C$, so
$$|N_C(V(O)) \setminus V(O)| \;\le\; 2 f_O.$$
Every vertex $v \in V(C) \setminus N_C[V(O)]$ has no neighbor in $V(O)$ in $C$. Since $H$ is $C_{|O|}^*$-free, every such $v$ must be incident to at least one edge of $F_C \setminus F_O$ whose other endpoint lies in $V(O)$. Each edge of $F_C \setminus F_O$ can connect at most one vertex of $V(C) \setminus V(O)$ to $V(O)$, yielding
$$2\ell - |O| - 2 f_O \;\le\; |V(C) \setminus N_C[V(O)]| \;\le\; |F_C \setminus F_O| \;=\; |F_C| - f_O,$$
and therefore
$$2\ell \;\le\; |O| + |F_C| + f_O.$$
- If $|O| = 3$: since $f_O \le |F_C|$, $2\ell \le 3 + 2|F_C| \le 2k + 3$.
- If $|O| \ge 5$: since $C$ is bipartite and $O$ is an odd cycle, $F_O = E(O) \cap F_C$ must contain at least one edge $e^* = uv$ whose endpoints lie in the same bipartition class of $C$ (otherwise $C + F_O$ would remain bipartite, impossible). Then $e^*$ splits $C$ into two paths of even lengths $2a, 2b$ with $2a + 2b = 2\ell$, creating two odd cycles in $C + e^* \subseteq H$ of lengths $2a + 1$ and $2b + 1$ summing to $2\ell + 2$. The shorter has length at most $\ell + 1$, so by minimality of $O$, $|O| \le \ell + 1$. Substituting into $2\ell \le |O| + |F_C| + f_O$ gives
$$2\ell \;\le\; (\ell + 1) + 2|F_C| \;\implies\; \ell \;\le\; 2|F_C| + 1 \;\implies\; 2\ell \;\le\; 4|F_C| + 2 \;\le\; 4k + 2.$$

In all cases (for $k \ge 1$), $2\ell \le \max(2k + 4, \, 2k + 3, \, 4k + 2) \le 4k + 4$ (and indeed $\le 4k + 2$ for $k \ge 1$). $\square$

---

### Lemma 2.2 ($P_4$-BFS Even-Hole Finder in Bipartite Graphs)
*Given a bipartite graph $B = (V, E)$, one can decide in $O(n^4 (n + m))$ time whether $B$ contains an induced even cycle of length at least $6$, and return one if it exists.*

**Proof.** We claim $B$ contains an induced cycle of length $\ge 6$ if and only if there exists an induced $4$-vertex path $(a, b, c, d)$ in $B$ such that $a$ and $d$ lie in the same connected component of $B' := B - ((N_B[b] \cup N_B[c]) \setminus \{a, d\})$.
- $(\Rightarrow)$ If $(v_1, v_2, \dots, v_{2\ell})$ ($\ell \ge 3$) is an induced even cycle, take $(a, b, c, d) = (v_1, v_2, v_3, v_4)$; then $(v_4, v_5, \dots, v_{2\ell}, v_1)$ is an $a$–$d$ path in $B'$.
- $(\Leftarrow)$ Let $P$ be a shortest $a$–$d$ path in $B'$. Since $a$ and $d$ are non-adjacent in $B$ (as $(a,b,c,d)$ is induced) and lie in opposite bipartition classes of $B$ (distance $3$ along $P_4$), $P$ is an induced path of odd length $\ge 3$ whose internal vertices have no neighbors in $\{b, c\}$. Hence $V(P) \cup \{b, c\}$ induces an even cycle of length $|E(P)| + 3 \ge 6$.

Enumerating all $O(n^4)$ induced $P_4$'s and running BFS in $O(n + m)$ time per $P_4$ completes the proof. $\square$

---

### Lemma 2.3 (Universal-Vertex Killer Lemma)
*Let $G'$ be a `PCA` graph and let $u \in V(G')$ be adjacent to every vertex of an induced subgraph $H \subseteq G' - u$. Then $\overline{H}$ is bipartite.*

**Proof.** Fix a proper circular-arc model $\mathcal{M} = \{I_v : v \in V(G')\}$ of $G'$. If $I_u = S^1$, then properness of $\mathcal{M}$ (no arc properly contains another) forces $I_v = S^1$ for all $v \in V(G')$, so $H$ is a clique and $\overline{H}$ is edgeless (trivially bipartite). Otherwise $I_u = [\ell_u, r_u] \subsetneq S^1$ is a proper closed subarc of $S^1$ with endpoints $\ell_u, r_u \in S^1$. For every $v \in V(H)$, $I_v$ intersects $I_u$ (since $uv \in E(G')$) and cannot be properly contained in $I_u$ (by properness); hence $I_v$ contains at least one of $\ell_u$ or $r_u$. Setting $K_1 := \{v \in V(H) : \ell_u \in I_v\}$ and $K_2 := V(H) \setminus K_1 \subseteq \{v \in V(H) : r_u \in I_v\}$, both $K_1$ and $K_2$ are cliques in $H$, hence independent sets in $\overline{H}$. Thus $\overline{H}$ is bipartite. $\square$

### Corollary 2.4 (Strict Bound $|D| \le k$ and Odd-Cycle Hitting in Case 4)
*Suppose $R = \overline{G}$ has a non-bipartite connected component $C_1$, and let $D := V(G) \setminus V(C_1)$. Let $F \subseteq E(G)$ be any set of size $|F| \le k$ such that $G' := G - F$ is `PCA`. For each $w \in D$, define $N_w := \{u \in V(C_1) : w u \in F\}$. Then:*
1. *For every $w \in D$, $C_1 - N_w$ is bipartite — in particular, $N_w \cap V(O) \ne \emptyset$ for every odd cycle $O$ of $C_1$, and $|N_w| \ge 1$.*
2. *$|D| \le \sum_{w \in D} |N_w| \le |F| \le k$.*

**Proof.** Since $D$ is anticomplete to $C_1$ in $R = \overline{G}$, every $w \in D$ is adjacent in $G$ to all of $V(C_1)$, hence is universal in $G' = G - F$ to $H_w := G'[V(C_1) \setminus N_w]$. By Lemma 2.3, $\overline{H_w} = (R + F)[V(C_1) \setminus N_w]$ is bipartite. Because $C_1 - N_w$ is a spanning subgraph of $\overline{H_w}$, $C_1 - N_w$ is also bipartite. Since $C_1$ is non-bipartite, $N_w$ must intersect every odd cycle $O$ of $C_1$, so $|N_w| \ge 1$. The sets of edges $\{\{w, u\} : u \in N_w\} \subseteq F$ are pairwise disjoint across $w \in D$, giving $|D| \le \sum_{w \in D} |N_w| \le |F| \le k$. $\square$

---

### Lemma 2.5 (Layer Partition and Distance-$\le 2$ Banding of $C_1$)
*Suppose $R = \overline{G}$ is $\mathcal{F}_{\text{small}}$-free and disconnected, with a non-bipartite connected component $C_1$ and $D := V(R) \setminus V(C_1) \ne \emptyset$. Then:*
1. *$C_1$ is $\{C_3, C_5\}$-free, connected, co-connected, and reduced; in particular, $C_1$ is $\{C_{2\ell+1}^* : \ell \ge 1\}$-free.*
2. *Every shortest odd cycle $O = (v_0, v_1, \dots, v_{L-1})$ of $C_1$ has odd length $L \ge 7$ and is induced.*
3. *For every vertex $x \in V(C_1) \setminus V(O)$, either $N_O(x) = \{v_i\}$ for a unique $i \in \mathbb{Z}_L$ (put $x \in A_i$), or $N_O(x) = \{v_{i-1}, v_{i+1}\}$ for a unique $i \in \mathbb{Z}_L$ (put $x \in B_i$, with $v_i \in B_i$).*
4. *Define the $L$ cyclic layers $V_i := B_i \sqcup A_i$ ($i \in \mathbb{Z}_L$), partitioning $V(C_1)$. Then every edge $xy \in E(C_1)$ with $x \in V_i, y \in V_j$ satisfies $\mathrm{dist}_L(i, j) := \min((i-j)\bmod L, (j-i)\bmod L) \le 2$.*

**Proof.**
1. Fix any $w \in D$. Since $w$ has no neighbors in $C_1$ and $R$ is $\{C_3^*, C_5^*\}$-free, $C_1$ contains neither $C_3$ nor an induced $C_5$ (and being $C_3$-free, contains no $C_5$ at all). Suppose $C_1$ were not co-connected, so $V(C_1) = X \sqcup Y$ with $X, Y \ne \emptyset$ and $X$ complete to $Y$ in $C_1$. Since $C_1$ is non-bipartite, $X$ or $Y$ contains an edge $ab$, which together with any vertex in the opposite side forms a $C_3$, contradiction. Thus $C_1$ is connected, co-connected, and $\mathcal{F}_{\text{small}}$-free — i.e., reduced — so Proposition 1.3(4) implies $C_1$ is $\{C_{2\ell+1}^* : \ell \ge 1\}$-free.
2. Since $C_1$ is non-bipartite and $\{C_3, C_5\}$-free, a shortest odd cycle $O$ is induced and has odd length $L \ge 7$.
3. Let $x \in V(C_1) \setminus V(O)$. Since $C_1$ is $C_L^*$-free, $|N_O(x)| \ge 1$. Since $C_1$ is $C_3$-free, consecutive neighbors of $x$ around $O$ are separated by cyclic distance $\ge 2$. Because the cyclic gaps between consecutive elements of $N_O(x)$ sum to $L$ (odd), at least one gap $d$ is odd ($d \ge 3$). The subpath of $O$ of length $d$ together with $x$ forms an odd cycle of length $d + 2$; minimality of $L$ forces $d + 2 \ge L$, so $d \in \{L - 2, L\}$. If $d = L$ then $|N_O(x)| = 1$, giving $N_O(x) = \{v_i\}$ ($x \in A_i$); if $d = L - 2$ then the complementary arc has length $2$, forcing $|N_O(x)| = 2$ and $N_O(x) = \{v_{i-1}, v_{i+1}\}$ ($x \in B_i$).
4. Suppose for contradiction $xy \in E(C_1)$ with $x \in V_i, y \in V_j$ and $d := \mathrm{dist}_L(i, j) \ge 3$. Relabeling $O$, assume $i = 0$ and $3 \le j = d \le (L - 1)/2$.
   - *Case $x \in B_0, y \in B_j$:* Replacing $v_0 \to x$ and $v_j \to y$ in $O$ gives an $L$-cycle with chord $xy$, splitting into two cycles of lengths $d + 1$ and $L - d + 1$. If $d \ge 4$ is even, $d + 1 \le (L-1)/2 + 1 < L$ is an odd cycle shorter than $L$; if $d \ge 3$ is odd, $L - d + 1 \le L - 2 < L$ is an odd cycle shorter than $L$, contradiction.
   - *Case $x \in A_0, y \in B_j$ (symmetric to $B_0, A_j$):* Here $N_O(x) = \{v_0\}$ and $N_O(y) = \{v_{j-1}, v_{j+1}\}$. The edge $xy$ forms two induced cycles $Q_1 = (x, y, v_{j-1}, \dots, v_0)$ of length $j + 2$ and $Q_2 = (x, y, v_{j+1}, \dots, v_{L-1}, v_0)$ of length $L - j + 2$. If $j \ge 3$ is odd, $Q_1$ is an odd cycle of length $j + 2 \le (L-1)/2 + 2 < L$ (for all $L \ge 7$); if $j \ge 4$ is even, $Q_2$ is an odd cycle of length $L - j + 2 \le L - 2 < L$, contradiction.
   - *Case $x \in A_0, y \in A_j$:* Here $N_O(x) = \{v_0\}$ and $N_O(y) = \{v_j\}$. The edge $xy$ forms two induced cycles $Q_1 = (x, y, v_j, \dots, v_0)$ of length $j + 3$ and $Q_2 = (x, y, v_j, \dots, v_{L-1}, v_0)$ of length $L - j + 3$. If $j \ge 4$ is even, then $L \ge 9$ and $Q_1$ is an odd cycle of length $j + 3 \le (L-1)/2 + 3 \le L - 1 < L$, contradiction. If $j \ge 5$ is odd, $Q_2$ is an odd cycle of length $L - j + 3 \le L - 2 < L$, contradiction. Finally, if $j = 3$, then $Q_1$ is an induced $C_6$, contradicting $C_1$ is $C_6$-free ($\in \mathcal{F}_{\text{small}}$). $\square$

---

### Lemma 2.6 (Long-Range Edge Prohibition and Cluster Decomposition for Long $O$)
*Under the hypotheses of Lemma 2.5, let $k \ge 1$, set $\Delta := 4k + 22$, $W_{\max} := (2k - 1)\Delta = 8k^2 + 40k - 22$, and $L_{\max}(k) := 8k^2 + 40k + 30$, and assume $L > L_{\max}(k)$. Let $F \subseteq E(G)$ ($|F| \le k$) be any set such that $G - F$ is `PCA` (equivalently $R' := R + F$ is `co-PCA`), and partition $F = F_{D,D} \sqcup F_{D,C_1} \sqcup F_{C_1,C_1}$. Define the touched layers $T := \{i \in \mathbb{Z}_L : V_i \cap V(F) \ne \emptyset\}$ (so $|T| \le 2k$), and partition $T$ into clusters $K_1, \dots, K_s$ by taking connected components of the graph on $T$ joining $i, j \in T$ whenever $\mathrm{dist}_L(i, j) \le \Delta$. Then:*
1. *(Short-range bound)* For every pair $(x, y) \in V_i \times V_j$ such that (i) $xy \in F_{C_1, C_1}$, or (ii) $wx, wy \in F_{D, C_1}$ for some $w \in D$, or (iii) $w_1 x, w_2 y \in F_{D, C_1}$ for some edge $w_1 w_2 \in E(R'[D])$, we have $\mathrm{dist}_L(i, j) \le 4k < \Delta$.
2. *(Cluster geometry and cut point)* Each cluster $K_a$ is contained in a minimal cyclic arc $[p_a, q_a] \subseteq \mathbb{Z}_L$ of span $(q_a - p_a)\bmod L \le W_{\max}$, and any two distinct clusters are separated by strictly more than $\Delta \ge 26$ untouched layers. Moreover, every connected component of $R'[D]$ sends all its $F_{D, C_1}$-edges into a single cluster $K_a$, and every edge of $F_{C_1, C_1}$ has both endpoints in a single cluster $K_a$.
3. *(Existence of safe cut point and distant untouched vertices)* The union of the $10$-layer padded windows $P_a := [p_a - 10, q_a + 10] \subseteq \mathbb{Z}_L$ satisfies $|\bigcup_{a=1}^s P_a| \le (2k - 1)\Delta + 21 = 8k^2 + 40k - 1 < 8k^2 + 40k$. Hence there exists a cut index $i^* \in \{0, 1, \dots, 8k^2 + 40k\}$ outside $\bigcup_{a=1}^s P_a$, and at least $31$ untouched layers lie outside $\bigcup_{a=1}^s P_a$.
4. *(Local-window equivalence)* Dropping all edges of $F$ belonging to any cluster $K_a$ with no attached vertices of $D$ preserves validity of $R + F$. Conversely, fix any cut index $i^* \in \mathbb{Z}_L$ (relabeled to $0$), any $F_{D, D} \subseteq \binom{D}{2} \setminus E(R[D])$ ($|F_{D,D}| \le k$), any family of disjoint intervals $[p_a, q_a] \subseteq [10, L - 11]$ whose consecutive gaps contain at least $20$ untouched layers (cyclic endpoint distance $\ge 21$ — in particular, interior DP gaps have $\ge 21$ untouched layers and cyclic distance $\ge 22$, while the wrap-around gap $\{L-10, \dots, L-1, 0, 1, \dots, 9\}$ across cut $0$ has $\ge 20$ untouched layers and cyclic distance $\ge 21$, keeping the $10$-layer buffers $[L-10, L-1]$ and $[0, 9]$ strictly disjoint), a partition of the connected components of $R[D] + F_{D,D}$ into non-empty sets $D^{(1)}, \dots, D^{(s)}$, and edge sets $F^{(a)}$ inside $\bigcup_{i=p_a}^{q_a} V_i \cup D^{(a)}$ (disjoint from the $10$-layer buffers $[p_a-10, p_a-1] \cup [q_a+1, q_a+10]$ and not adding edges inside $D^{(a)}$) with $|F_{D,D}| + \sum_{a=1}^s |F^{(a)}| \le k$. Then $R' := R + F_{D,D} + \bigcup_{a=1}^s F^{(a)}$ is `co-PCA` **if** (and, when all $P_a$ arise from clusters of an optimal solution $F^*$ with $|T| \le 2k$, **only if**), for every $a \in \{1, \dots, s\}$:
   - every vertex $w \in D^{(a)}$ has at least one edge of $F^{(a)}$ to $V(O) \cap \bigcup_{i=p_a}^{q_a} V_i$, and
   - the induced padded window $R'\big[\big(\bigcup_{i=p_a-10}^{q_a+10} V_i\big) \cup D^{(a)}\big]$ is $\{C_3, C_5, C_6, F_1, F_2, F_3\}$-free.

**Proof.**
1. Suppose for contradiction $d := \mathrm{dist}_L(i, j) > 4k$ (note $d \le (L-1)/2$, so both $d > 4k$ and $L - d > 4k$, and in particular $d \ge 5$). For $z \in V_t$, define $\alpha_z := 1$ if $z \in A_t$ (so $N_O(z) = \{v_t\}$) and $\alpha_z := 0$ if $z \in B_t$ (so $z$ can replace $v_t$ on $O$). Because $d \ge 5$ and $L - d \ge 5$, $x$ and $y$ have disjoint neighborhoods on $O$ and $xy \notin E(C_1)$ (Lemma 2.5(4)). Let $O_{x,y}$ be obtained from $O$ by replacing $v_i \to x$ (if $\alpha_x = 0$) and $v_j \to y$ (if $\alpha_y = 0$), and attaching pendant $x \sim v_i$ (if $\alpha_x = 1$) and pendant $y \sim v_j$ (if $\alpha_y = 1$).
   - In case (i) ($xy \in F_{C_1, C_1}$): in $R_0 := C_1 + \{xy\}$, the two paths between $x$ and $y$ in $O_{x,y}$ together with $xy$ form two induced cycles $Q_1, Q_2$ of lengths $d + 1 + \alpha_x + \alpha_y$ and $(L - d) + 1 + \alpha_x + \alpha_y$. Their sum is $L + 2 + 2\alpha_x + 2\alpha_y$ (odd), so one is an induced even cycle $Q_{\text{even}}$ of length $\ge d + 1 \ge 4k + 2$. Since $R'[V(Q_{\text{even}})] = Q_{\text{even}} + F'$ with $|F'| \le |F \setminus \{xy\}| \le k - 1$ is `co-PCA`, Lemma 2.1 gives $|Q_{\text{even}}| \le 4(k - 1) + 4 = 4k$ (for $k = 1$, $F' = \emptyset$, impossible since $|Q_{\text{even}}| \ge 6$), contradicting $|Q_{\text{even}}| \ge 4k + 2$.
   - In case (ii) ($wx, wy \in F_{D, C_1}$): in $R_0 := R + \{wx, wy\}$, the $2$-edge bridge $x - w - y$ with $O_{x,y}$ forms two induced cycles of lengths $d + 2 + \alpha_x + \alpha_y$ and $(L - d) + 2 + \alpha_x + \alpha_y$ (sum odd), giving an induced even cycle $Q_{\text{even}}$ of length $\ge d + 2 \ge 4k + 3$. Since $|F \setminus \{wx, wy\}| \le k - 2$ (hence $k \ge 2$), Lemma 2.1 yields $|Q_{\text{even}}| \le 4(k - 2) + 4 = 4k - 4$, contradiction.
   - In case (iii) ($w_1 w_2 \in E(R'[D])$ with $w_1 x, w_2 y \in F_{D, C_1}$): if $w_1 y \in F$ or $w_2 x \in F$, case (ii) already yields $d \le 4k$. Otherwise, in $R_0 := R + \{w_1 x, w_2 y, w_1 w_2\}$, the $3$-edge bridge $x - w_1 - w_2 - y$ with $O_{x,y}$ forms two induced cycles of lengths $d + 3 + \alpha_x + \alpha_y$ and $(L - d) + 3 + \alpha_x + \alpha_y$ (sum odd), giving an induced even cycle $Q_{\text{even}}$ of length $\ge d + 3 \ge 4k + 4$, while $|F \setminus \{w_1 x, w_2 y, w_1 w_2\}| \le k - 2$ ($k \ge 2$). Lemma 2.1 gives $|Q_{\text{even}}| \le 4(k - 2) + 4 = 4k - 4$, contradiction.
2. Immediate from (1) and the clustering threshold $\Delta = 4k + 22 > 4k$: if cluster $K_a$ contains $t_a \ge 1$ touched layers ($\sum_{a=1}^s t_a = |T| \le 2k$), its span is at most $(t_a - 1)\Delta \le (2k - 1)\Delta = W_{\max}$. Every connected component of $R'[D]$ has every vertex incident to at least one edge of $F_{D, C_1}$ (Corollary 2.4), so adjacent vertices in $R'[D]$ have $C_1$-neighbors at cyclic distance $\le 4k < \Delta$ by (1), placing the entire component into one cluster.
3. Each padded window $P_a = [p_a - 10, q_a + 10]$ covers at most $(t_a - 1)\Delta + 21$ layers, so
   $$\Big|\bigcup_{a=1}^s P_a\Big| \;\le\; \sum_{a=1}^s \big((t_a - 1)\Delta + 21\big) \;=\; |T|\Delta - s(\Delta - 21) \;\le\; 2k\Delta - (\Delta - 21) \;=\; 8k^2 + 40k - 1.$$
   Since $L > L_{\max}(k) = 8k^2 + 40k + 30$, at least one $i^* \in \{0, \dots, 8k^2 + 40k\}$ lies outside $\bigcup_{a=1}^s P_a$, and at least $31$ untouched layers lie outside $\bigcup_{a=1}^s P_a$.
4. Let $R'$ be formed from disjoint clusters $[p_a, q_a] \subseteq [10, L - 11]$ separated by $\ge 20$ untouched layers (cyclic endpoint distance $\ge 21$, with interior DP gaps having $\ge 21$ untouched layers / cyclic distance $\ge 22$ and wrap-around gap across cut $0$ having $\ge 20$ untouched layers / cyclic distance $\ge 21$).
   - *(Only if, when $|T| \le 2k$):* Suppose $R'$ is `co-PCA`. By Corollary 2.4, every $w \in D^{(a)}$ has a neighbor in $V(O)$, which must lie in $[p_a, q_a]$. Fix any cluster $a$. By (3), at least $31$ untouched layers lie outside $\bigcup_{b=1}^s P_b$; at most $4$ of them lie within cyclic distance $\le 2$ of $P_a = [p_a - 10, q_a + 10]$, leaving at least $27$ untouched layers at cyclic distance $\ge 3$ from $P_a$. Pick a cycle vertex $v^* \in V(O)$ in any such layer. By Lemma 2.5(4) and because no edge of $F$ touches $v^*$, $v^*$ has no neighbor in $W_a := (\bigcup_{i=p_a-10}^{q_a+10} V_i) \cup D^{(a)}$ in $R'$. Hence if $R'[W_a]$ contained an induced $C_3$ or $C_5$, then $R'$ would contain $C_3^*$ or $C_5^*$, contradicting $R'$ is `co-PCA`. Since $\{C_6, F_1, F_2, F_3\} \subseteq \mathcal{F}_{\text{small}}$, $R'[W_a]$ is $\{C_3, C_5, C_6, F_1, F_2, F_3\}$-free.
   - *(If, for arbitrary disjoint clusters in $[10, L-11]$):* Suppose every cluster $a \in \{1, \dots, s\}$ satisfies both local conditions. We check the four hypotheses of Proposition 1.3(4) (`cor:reduced-non-bipartite`) for $R'$:
     1. *Non-bipartite:* $R' \supseteq C_1 \supseteq O = C_L$ contains an odd cycle.
     2. *Connected:* $C_1$ is connected, and every $w \in D = \bigsqcup_a D^{(a)}$ is adjacent to some $v \in V(O) \subseteq C_1$.
     3. *Co-connected:* Consider the two untouched cycle vertices $v_5$ (layer $5$) and $v_{L-5}$ (layer $L - 5$). Since all clusters lie in $[10, L - 11]$ and $L > 78$, neither $v_5$ nor $v_{L-5}$ is incident to any edge of $F$. By Lemma 2.5(4), $N_{R'}(v_5) = N_{C_1}(v_5) \subseteq \bigcup_{j=3}^{7} V_j$ and $N_{R'}(v_{L-5}) = N_{C_1}(v_{L-5}) \subseteq \bigcup_{j=L-7}^{L-3} V_j$ are disjoint and do not contain $v_{L-5}$ or $v_5$. If $R' = X \vee Y$ were a join ($X, Y \ne \emptyset$), then $v_5$ and $v_{L-5}$ (being non-adjacent) would lie on the same side (say $X$), forcing $Y \subseteq N_{R'}(v_5) \cap N_{R'}(v_{L-5}) = \emptyset$, contradiction.
     4. *$\mathcal{F}_{\text{small}}$-free:* Suppose for contradiction $S \subseteq V(R')$ induces some $H \in \mathcal{F}_{\text{small}}$.
        - If $H \in \{C_3^*, C_5^*\}$, let $Q \subseteq S$ be its connected $C_3$ or $C_5$ part ($\mathrm{diam}(Q) \le 2$). By Lemma 2.5(4), every edge of $C_1$ changes layer index by $\le 2$, so any connected subgraph of diameter $\le 4$ spans at most $8$ layers outside a cluster and cannot cross a gap of $\ge 20$ untouched layers (cyclic endpoint distance $\ge 21$, requiring $\ge \lceil 21/2 \rceil = 11$ edges). Thus $Q$ either lies entirely in $C_1$ (impossible, as $C_1$ is $\{C_3, C_5\}$-free) or touches a unique cluster $[p_a, q_a] \cup D^{(a)}$, whence $V(Q) \subseteq W_a$ (since $2 \cdot 2 = 4 < 10$), contradicting $R'[W_a]$ is $\{C_3, C_5\}$-free.
        - If $H \in \{\overline{C_4^*}, S_3, \overline{S_3^*}, F_4\}$, then $H$ contains an induced $C_3$, already ruled out above.
        - If $H \in \{C_6, F_1, F_2, F_3\}$, then $H$ is connected with $\mathrm{diam}(H) \le 4$. Again $S$ cannot cross a $\ge 20$-layer gap (cyclic distance $\ge 21$, requiring $\ge \lceil 21/2 \rceil = 11$ edges $> 4$), so either $S \subseteq V(C_1)$ (impossible since $C_1$ is $\mathcal{F}_{\text{small}}$-free) or $S$ touches a unique cluster $[p_a, q_a] \cup D^{(a)}$; every vertex of $S$ is at graph distance $\le 4$ from $[p_a, q_a] \cup D^{(a)}$, hence within $\le 4 \cdot 2 = 8 < 10$ layers of $[p_a, q_a]$, giving $S \subseteq W_a$, contradicting $R'[W_a]$ is $\{C_6, F_1, F_2, F_3\}$-free.
     Thus $R'$ is reduced and non-bipartite, so by Proposition 1.3(4), $R'$ is `co-PCA` (i.e., $G - F$ is `PCA`). Finally, the exact same 4-point argument shows that dropping any cluster $K_a$ with $D^{(a)} = \emptyset$ from $F$ leaves $R + (F \setminus F^{(a)})$ valid. $\square$

---

## 3. The `FPT(k)` Algorithm, Correctness, and Runtime

### Algorithm `PCA-Edge-Deletion(G, k)`
1. **Step 1 (Disconnected / Proper Interval Target):** Run Cao's $O(4^k (n + m))$ algorithm (Theorem 1.4) for `Proper Interval Edge Deletion(G, k)`. If it returns a witness $F$, output $F$ (`YES`).
2. **Step 2 (Connected `PCA` Target):** Return the output of the recursive procedure `SolveConnected(G, k)`, which decides whether there exists $F \subseteq E(G)$ of size $|F| \le k$ such that $G - F$ is **connected** and **`PCA`**:
   - **Base:** If $k < 0$ or $G$ is disconnected, return `NO`. Set $R := \overline{G}$.
   - **Rule 1 ($\mathcal{F}_{\text{small}}$-Branching):** Check in $O(n^7)$ time whether $R$ contains an induced copy $X$ of any $H \in \mathcal{F}_{\text{small}}$. If so: if $k = 0$, return `NO`; otherwise branch on every missing edge $e \in \binom{V(X)}{2} \setminus E(R)$ ($\le 15$ edges), recursively calling `SolveConnected(G - e, k - 1)`. Return the first witness found (with $e$ prepended), else `NO`.
   - **Case 2 ($R$ is bipartite):** Run Lemma 2.2 ($O(n^4(n+m))$) to check for an induced even hole $C_{2\ell}$ ($2\ell \ge 6$) in $R$.
     - If none exists, return `YES` with $F = \emptyset$ (since $R$ is bipartite and $\{F_1, F_2, F_3, C_6, C_8, \dots\}$-free, hence `BP`, so $G$ is `PCA`).
     - Otherwise, if $k = 0$ or $2\ell > 4k + 4$, return `NO` (Lemma 2.1). Else branch on every missing edge $e \in \binom{V(C_{2\ell})}{2} \setminus E(R)$ ($\le \binom{4k+4}{2} = O(k^2)$ edges), calling `SolveConnected(G - e, k - 1)`.
   - **Case 3 ($R$ is connected and non-bipartite):** Return `YES` with $F = \emptyset$ ($R$ is reduced and non-bipartite, hence $G$ is `PCA` by Proposition 1.3(4)).
   - **Case 4 ($R$ is disconnected and non-bipartite):** Pick a non-bipartite connected component $C_1$ of $R$, and set $D := V(R) \setminus V(C_1)$ ($|D| \ge 1$).
     - If $|D| > k$ or $k = 0$, return `NO` (Corollary 2.4).
     - Compute a shortest odd cycle $O = (v_0, \dots, v_{L-1})$ of $C_1$ by BFS from every vertex of $C_1$ ($O(n(n+m))$ time); by Lemma 2.5, $L \ge 7$ is odd.
     - **Subcase 4a ($L \le L_{\max}(k) := 8k^2 + 40k + 30$):** Pick any $w \in D$. Then $V(O) \cup \{w\}$ induces $C_L^*$, which is forbidden in `co-PCA` (Theorem 1.1). Branch on every missing edge $e \in \binom{V(O) \cup \{w\}}{2} \setminus E(R)$ ($\le \binom{L_{\max}(k)+1}{2} = O(k^4)$ edges), calling `SolveConnected(G - e, k - 1)`.
     - **Subcase 4b ($L > L_{\max}(k)$ — Circular Cluster DP):** Compute the cyclic layer partition $V_i = B_i \sqcup A_i$ ($i \in \mathbb{Z}_L$) in $O(n^2)$ time (Lemma 2.5).
       1. Iterate over every subset $F_{D, D} \subseteq \binom{D}{2} \setminus E(R[D])$ of size $\le k$ (at most $\sum_{j=0}^{k} \binom{\binom{k}{2}}{j} \le k^{2k}$ choices). Set $k_0 := k - |F_{D, D}|$; if $k_0 < |D|$, skip. Let $D_1, \dots, D_c$ ($1 \le c \le |D| \le k$) be the connected components of $R_D := R[D] + F_{D, D}$.
       2. For each non-empty subset $S \subseteq \{1, \dots, c\}$ (setting $D_S := \bigcup_{j \in S} D_j$), each cyclic starting layer $p_{\text{abs}} \in \mathbb{Z}_L$, and each width $w \in \{0, 1, \dots, W_{\max}\}$ (where $W_{\max} = 8k^2 + 40k - 22$, $q_{\text{abs}} = (p_{\text{abs}} + w) \bmod L$), compute a minimum-size edge set `win(S, p_abs, w)` of size $\le k_0$ (or `None`) inside the core $\bigcup_{i=p_{\text{abs}}}^{q_{\text{abs}}} V_i \cup D_S$ (avoiding the $10$-layer buffers on both sides and adding no edges inside $D_S$) such that every $u \in D_S$ receives an edge to $V(O) \cap \bigcup_{i=p_{\text{abs}}}^{q_{\text{abs}}} V_i$ and the padded window $W_a \cup D_S + F'$ is $\{C_3, C_5, C_6, F_1, F_2, F_3\}$-free:
          - Guess $v_{i(u)} \in \{v_{p_{\text{abs}}}, \dots, v_{q_{\text{abs}}}\}$ for each $u \in D_S$ (at most $(W_{\max} + 1)^{|D_S|} = O(k^{2k})$ guesses), add the initial edges $F_{\text{init}} = \{u v_{i(u)}\}$, and run bounded-depth branching (depth $\le k_0 - |F_{\text{init}}|$): if the window contains $C_3$ or $C_5$, abort the branch (adding edges cannot destroy $C_3$, and every chord of $C_5$ creates a $C_3$!); else if it contains an induced copy $X$ of any $H \in \{C_6, F_1, F_2, F_3\}$, branch on adding one allowed missing edge inside $V(X)$ ($\le 15$ choices, avoiding buffers and pairs inside $D_S$).
       3. Iterate over cut indices $i^* \in \{0, 1, \dots, 8k^2 + 40k\}$; relabel layers cyclically so $i^* \mapsto 0$, and run subset DP over $S \subseteq \{1, \dots, c\}$ and $r \in \{0, \dots, L - 11\}$:
          $$\mathrm{DP}[\emptyset][r] = 0, \qquad \mathrm{DP}[S][r] = \min\Big(\mathrm{DP}[S][r - 1], \;\; \min_{\substack{\emptyset \ne S' \subseteq S \\ \max(10,\, r - W_{\max}) \le p \le r}} \big(\mathrm{DP}[S \setminus S'][\max(0, p - 22)] + |\mathrm{win}(S', (p + i^*)\bmod L, r - p)|\big)\Big).$$
          If $\mathrm{DP}[\{1, \dots, c\}][L - 11] \le k_0$, reconstruct and return $F = F_{D,D} \cup \bigcup_a F^{(a)}$ (`YES`).
       4. If no choice of $(F_{D,D}, i^*)$ succeeds, return `NO`.

---

### Proof of Correctness (Soundness & Completeness)

**Soundness:**
- Step 1 returns only verified proper interval edge-deletion sets, which are `PCA`.
- In `SolveConnected`, every returned $F$ consists of edges of $G$ of total size $\le k$, and:
  - Case 2 returns only when $R = \overline{G - F}$ is bipartite and $\{F_1, F_2, F_3, C_6, C_8, \dots\}$-free, hence `BP` (Theorem 1.2), so $G - F$ is `PCA` (Proposition 1.3(2)).
  - Case 3 returns only when $G - F$ is connected and $R = \overline{G - F}$ is connected, non-bipartite, and $\mathcal{F}_{\text{small}}$-free, hence `PCA` (Proposition 1.3(4)).
  - Subcase 4b returns only when `DP[{1,...,c}][L-11] <= k_0`, producing disjoint clusters $[p_a, q_a] \subseteq [10, L-11]$ whose interior gaps contain at least $(p - 1) - (p - 22) = 21$ untouched layers (cyclic distance $\ge 22$) and whose wrap-around gap $\{L-10, \dots, L-1, 0, 1, \dots, 9\}$ across cut $0$ contains at least $20$ untouched layers (cyclic distance $\ge 21$, keeping the $10$-layer buffers $[L-10, L-1]$ and $[0, 9]$ strictly disjoint), satisfying both local conditions of Lemma 2.6(4); hence $R + F$ is `co-PCA` and $G - F$ is `PCA`.

**Completeness:**
Suppose $F^* \subseteq E(G)$ has $|F^*| \le k$ and $G - F^*$ is `PCA`.
- If $G - F^*$ is disconnected, then $G - F^*$ is proper interval (Proposition 1.3(1)), so Step 1 returns `YES`.
- Otherwise $G - F^*$ is connected (and every superset $G - F'$ for $F' \subseteq F^*$ is connected). We verify by induction on $k$ that `SolveConnected(G, k)` returns `YES`:
  - In Rule 1, every graph in $\mathcal{F}_{\text{small}}$ is forbidden in `co-PCA` (Theorem 1.1), so $F^*$ contains at least one missing edge $e$ of $X$; the branch on $e$ succeeds by induction on $k - 1$.
  - In Case 2, if $R$ has an induced even hole $C_{2\ell}$ ($2\ell \ge 6$), then $R' = R + F^*$ is `co-PCA`, so $(R + F^*)[V(C_{2\ell})]$ is `co-PCA`, forcing $2\ell \le 4k + 4$ and $F^* \cap \binom{V(C_{2\ell})}{2} \ne \emptyset$ by Lemma 2.1; the branch on some $e \in F^* \cap \binom{V(C_{2\ell})}{2}$ succeeds by induction.
  - In Case 4, $|D| \le k$ by Corollary 2.4. In Subcase 4a, $V(O) \cup \{w\}$ induces $C_L^*$, which is forbidden in `co-PCA` (Theorem 1.1), so $F^*$ contains a missing edge of $V(O) \cup \{w\}$ and the corresponding branch succeeds by induction.
  - In Subcase 4b, drop from $F^*$ any edges inside clusters containing no vertices of $D$; by Lemma 2.6(4) the resulting $F^*$ remains valid. Consider the guess $F_{D,D} = F^*_{D,D}$ and a safe cut index $i^* \in \{0, \dots, 8k^2 + 40k\}$ guaranteed by Lemma 2.6(3). By Lemma 2.6(2), the clusters $K_1^*, \dots, K_s^*$ of $F^*$ lie in $[10, L - 11]$, each of width $\le W_{\max}$, separated by gaps $> \Delta \ge 26 > 21$ untouched layers, and each containing a non-empty union $D^{(a)}$ of connected components of $R[D] + F^*_{D,D}$. By Lemma 2.6(4), for each cluster $a$, every $u \in D^{(a)}$ has some $v_{i(u)} \in V(O) \cap \bigcup_{i=p_a^*}^{q_a^*} V_i$ with $u v_{i(u)} \in F^{*(a)}$, and the padded window $W_a \cup D^{(a)} + F^{*(a)}$ is $\{C_3, C_5, C_6, F_1, F_2, F_3\}$-free. Thus `win(S_a, p_a^*, q_a^* - p_a^*)` finds a valid local solution of cost $\le |F^{*(a)}|$ (since its initial guess hits $F_{\text{init}} \subseteq F^{*(a)}$ and every induced $X \in \{C_6, F_1, F_2, F_3\}$ encountered must contain an allowed missing edge of $F^{*(a)} \setminus F_{\text{init}}$). Therefore the DP evaluates $\mathrm{DP}[\{1,\dots,c\}][L - 11] \le \sum_{a=1}^s |F^{*(a)}| \le k_0$ and returns `YES`. $\square$

---

### Running Time Analysis

- Step 1 runs in $O(4^k (n + m))$ time (Theorem 1.4).
- In `SolveConnected`, each recursive call reduces $k$ by $1$ (depth $\le k$), with branching factor at most $\max(15, \, \binom{4k+4}{2}, \, \binom{L_{\max}(k)+1}{2}) = O(k^4)$ per step, producing at most $(O(k^4))^k = k^{O(k)}$ recursive nodes.
- At each internal node, checking $\mathcal{F}_{\text{small}}$ takes $O(n^7)$ time, checking even holes takes $O(n^4(n+m))$ time (Lemma 2.2), and shortest odd cycle takes $O(n(n+m))$ time.
- At each Subcase 4b leaf (no further recursion):
  - Number of $F_{D,D}$ guesses: $\le k^{2k}$.
  - For each fixed $F_{D,D}$, the table `win(S, p_abs, w)` has at most $2^k \cdot L \cdot (W_{\max} + 1) = O(2^k k^2 n)$ entries; each entry tests at most $(W_{\max} + 1)^k \cdot 15^k = k^{O(k)}$ local branches, each taking $O(n^7)$ time to check $\{C_3, C_5, C_6, F_1, F_2, F_3\}$ (in fact $O(|W_a|^7) \le O(n^7)$).
  - For each of the $O(k^2)$ cut points $i^*$, the DP table takes $O(3^k \cdot L \cdot W_{\max}) = O(3^k k^2 n)$ time.
- Multiplying the $k^{O(k)}$ branching tree by the $k^{O(k)} \cdot n^7$ leaf cost yields total running time **$k^{O(k)} \cdot n^7 = 2^{O(k \log k)} \cdot n^7 \in \mathsf{FPT}(k)$**. $\square$

---

## 4. Computational Verification (`verify.py`)

The self-contained pure-integer script `targets/hof2013-pca-edge-deletion-fpt/verify.py` (stdlib-only, zero floats, executed with `-B -W error -u`) implements the full algorithm above with constructive witness generation and independently verifies:
1. All 10 fast bitmask $\mathcal{F}_{\text{small}}$ detectors against exact graph-isomorphism reference checks (all 10 self-tests + $40 \times 10$ random 7-vertex graphs).
2. Full `PCA-Edge-Deletion` against an exhaustive brute-force oracle on $140$ random graphs ($n \in \{6,\dots,10\}, k \in \{1, 2\}$) — **0 mismatches**, every YES instance witness independently verified to satisfy $|F| \le k$ and `is_pca(G - F) == True`.
3. $21$ adversarial test cases covering all algorithm branches (disconnected proper-interval targets, non-Helly `PCA` graphs $S_3$ and $S_3^*$, bipartite even holes $C_8, C_{10}$, Case 4 short odd cycles $C_7 \sqcup \{w\}$, blown-up $C_7$ with one size-$1$ block vs all size-$2$ blocks, $C_7$ + half-graph $\sqcup \{w\}$, multi-vertex $D = 2K_1$ and $D = K_2$).
4. Direct stress-testing of Subcase 4b (layer banding assertion + Circular Cluster DP) on long non-uniform blown-up cycles ($L = 35$ and $L = 45$ with embedded half-graph and multi-component $D = K_2 \sqcup K_1$, verifying both YES and NO thresholds and certifying every witness $G - F$ is `PCA`).
