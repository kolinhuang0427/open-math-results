# Separating `MSTR-VE` (in `P`) from `MSTR-VE-N` (`PSPACE`-Complete)

**Target:** Haruka Mizuta, Tatsuhiko Hatanaka, Takehiro Ito, and Xiao Zhou, *"Reconfiguration of Minimum Steiner Trees via Vertex Exchanges"*, *44th International Symposium on Mathematical Foundations of Computer Science* (MFCS 2019), LIPIcs **138**, pp. 79:1–79:11 (`doi:10.4230/LIPIcs.MFCS.2019.79`), §5 Conclusion, p. 79:10.

> **Verbatim Open Question (§5, p. 79:10):**
> *"In particular, when we focus on planar graphs, chordal graphs, and split graphs, MSTR is PSPACE-complete under VE, while is solvable in polynomial time under VE-N. It would give us a deeper understanding of the problems if there is a graph class such that MSTR is solvable in polynomial time under VE but is intractable under VE-N."*

**Result:** **AFFIRMATIVE.** We define the hereditary, $O(n^4)$-time recognizable class $\mathcal{C}_{\mathrm{sim\text{-}co}}$ of **co-bipartite graphs augmented with disjoint-neighborhood simplicial pendants** (a class of perfect graphs containing all co-bipartite graphs) and prove:
1. **`MSTR-VE` is solvable in $O(n^4)$ time on $\mathcal{C}_{\mathrm{sim\text{-}co}}$** (for arbitrary terminal sets $S \subseteq V(G)$).
2. **`MSTR-VE-N` is `PSPACE`-complete on $\mathcal{C}_{\mathrm{sim\text{-}co}}$** (even on connected instances with $S = \mathrm{Simp}(G)$ and $|V(G)| = O(n_{\mathrm{tape}})$).

In particular, the separation holds both for the hereditary class $\mathcal{C}_{\mathrm{sim\text{-}co}}$ and for its subclass of connected graphs.

---

## 1. Preliminaries and the Graph Class $\mathcal{C}_{\mathrm{sim\text{-}co}}$

All graphs are finite, simple, and unweighted. For $G = (V, E)$ and $v \in V$, write $N_G(v)$ and $N_G[v] := N_G(v) \cup \{v\}$ for the open and closed neighborhoods of $v$. A vertex $v$ is **simplicial** if $G[N_G(v)]$ is a clique; let $\mathrm{Simp}(G)$ denote the set of simplicial vertices of $G$.

An instance of **`MSTR-VE`** (resp. **`MSTR-VE-N`**) is a tuple $(G, S, T_0, T_r)$ consisting of a graph $G = (V, E)$, a terminal set $S \subseteq V$, and two minimum Steiner trees $T_0, T_r$ of $G$ for $S$ (trees in $G$ containing $S$ of minimum order $\mathrm{OPT} := |V(T_0)| = |V(T_r)|$). Two minimum Steiner trees $T, T'$ are adjacent under **`VE`** if there exist $v \in V(T)$ and $v' \in V(T')$ (possibly $v = v'$) with
$$T[V(T) \setminus \{v\}] = T'[V(T') \setminus \{v'\}],$$
and adjacent under **`VE-N`** if in addition $N_T(v) = N_{T'}(v')$. The problem asks whether $T_0$ can be transformed into $T_r$ by a finite sequence of adjacent minimum Steiner trees. (Note that under `VE-N`, a move with $v = v'$ forces $T = T'$.)

**Definition 1 ($\mathcal{C}_{\mathrm{sim\text{-}co}}$).** A graph $G = (V, E)$ belongs to $\mathcal{C}_{\mathrm{sim\text{-}co}}$ if $V$ admits a partition $V = A \sqcup B \sqcup P$ (with possibly empty parts) such that:
1. $G[A]$ and $G[B]$ are cliques (i.e., $G[A \cup B]$ is co-bipartite);
2. $P$ is an independent set; and
3. the neighborhoods $\{N_G(p) : p \in P\}$ are pairwise disjoint cliques (equivalently, each $p \in P$ is simplicial and no two distinct vertices in $P$ share a neighbor).

Note that the empty set is vacuously a clique, so isolated vertices are allowed in $P$ (or singly in $A$ or $B$).

**Basic properties.**
- **Hereditary:** For any $W \subseteq V$, restricting $(A, B, P)$ to $(A \cap W, B \cap W, P \cap W)$ preserves (1)–(3).
- **Perfect:** $G \setminus P$ is co-bipartite (complement of a bipartite graph, hence perfect by Lovász's Perfect Graph Theorem), and adding simplicial vertices preserves perfection (a minimal imperfect graph has no simplicial vertex).
- **Contains all co-bipartite graphs** (take $P = \emptyset$).

**Lemma 1 ($O(n^4)$-Time Recognition).** *Membership in $\mathcal{C}_{\mathrm{sim\text{-}co}}$ — and a witnessing partition $(A, B, P)$ when one exists — can be computed in $O(n^4)$ time, where $n = |V(G)|$.*

*Proof.* Let $I_{\mathrm{simp}} := \{v \in \mathrm{Simp}(G) : N_G(v) \cap \mathrm{Simp}(G) = \emptyset\}$ be the set of isolated vertices of $G[\mathrm{Simp}(G)]$. We claim that $G \in \mathcal{C}_{\mathrm{sim\text{-}co}}$ if and only if there exists a subset $F \subseteq I_{\mathrm{simp}}$ of size $|F| \le 2$ such that, setting $P := I_{\mathrm{simp}} \setminus F$, the sets $\{N_G(p) : p \in P\}$ are pairwise disjoint and $G \setminus P$ is co-bipartite.

($\Leftarrow$) Since $P \subseteq I_{\mathrm{simp}}$, the set $P$ is independent and every $p \in P$ is simplicial (so $N_G(p)$ is a clique, contained in $V \setminus P$). Any bipartition $(A, B)$ of $\overline{G \setminus P}$ therefore yields a valid partition $(A, B, P)$ of $G$.

($\Rightarrow$) Among all valid partitions $(A, B, P)$ of $G$, choose one maximizing $|A \cup B|$. Condition (3) implies $P \subseteq \mathrm{Simp}(G)$. Suppose for contradiction that some $p \in P$ has a neighbor $x \in \mathrm{Simp}(G)$. Since $P$ is independent, $x \in A \cup B$; without loss of generality $x \in A$. Because $x$ and $p$ are adjacent simplicial vertices, their closed neighborhoods coincide: for any $u \in N_G[x] \setminus \{p\}$, both $u$ and $p$ lie in the clique $N_G[x]$, so $up \in E(G)$ and $u \in N_G[p]$; symmetrically $N_G[p] \subseteq N_G[x]$. Since $A$ is a clique containing $x$ and $p \notin A$, we have $A \subseteq N_G[x] \setminus \{p\} = N_G(p)$, so $A \cup \{p\}$ is a clique. Replacing $(A, B, P)$ by $(A \cup \{p\}, B, P \setminus \{p\})$ preserves (1)–(3) and strictly increases $|A \cup B|$, a contradiction. Hence $P \subseteq I_{\mathrm{simp}}$. Finally, because $I_{\mathrm{simp}}$ is an independent set and $A, B$ are cliques, the set $F := I_{\mathrm{simp}} \setminus P = I_{\mathrm{simp}} \cap (A \cup B)$ satisfies $|F| \le 2$.

For the running time: computing $\mathrm{Simp}(G)$ takes $O(n^3)$ time (checking $N_G(v)$ is a clique for each $v$), computing $I_{\mathrm{simp}}$ takes $O(n^2)$ time, and iterating over all $1 + |I_{\mathrm{simp}}| + \binom{|I_{\mathrm{simp}}|}{2} = O(n^2)$ subsets $F \subseteq I_{\mathrm{simp}}$ of size at most $2$ — checking disjointness of $\{N_G(p) : p \in P\}$ and 2-colorability of $\overline{G \setminus P}$ via BFS in $O(n^2)$ time each — runs in $O(n^4)$ total time. $\square$

*(Remark: The larger hereditary class $\mathcal{C}_{\mathrm{co}}$ dropping the requirement that $N_G(p)$ be a clique also separates `MSTR-VE` from `MSTR-VE-N` under the same hardness construction; working in $\mathcal{C}_{\mathrm{sim\text{-}co}}$ yields both $O(n^4)$ recognition and a markedly simpler `MSTR-VE` algorithm.)*

---

## 2. Polynomial-Time Algorithm for `MSTR-VE` on $\mathcal{C}_{\mathrm{sim\text{-}co}}$

We first record a general spanning-tree connectivity lemma under `VE`.

**Lemma 2 (Fixed-Vertex-Set Connectivity under `VE`).** *Let $K$ be any connected simple graph. Any two spanning trees $T_1, T_2$ of $K$ are connected by a sequence of `VE` moves (with $v = v'$) staying within spanning trees of $K$.*

*Proof.* First, if $T$ and $T' = T - xy + xz$ are spanning trees of $K$ differing by two edges sharing a vertex $x$, then $T[V(K) \setminus \{x\}] = T'[V(K) \setminus \{x\}]$, so $T \to T'$ is a single `VE` move with $v = v' = x$. Next, consider any single-edge exchange $T \to T - e + f$ where $f = w_0 w_t \in E(K) \setminus E(T)$ and $e = w_j w_{j+1}$ lies on the unique $w_0$–$w_t$ path $w_0 w_1 \dots w_t$ in $T$ ($0 \le j < t$). For each $s \in \{0, 1, \dots, j\}$, deleting $w_s w_{s+1}$ from the unique cycle of $T + w_0 w_t$ produces a spanning tree $T^{(s)} := T - w_s w_{s+1} + w_0 w_t$ of $K$. Here $T \to T^{(0)}$ shares $w_0$, and for $1 \le s \le j$, $T^{(s-1)} \to T^{(s)}$ replaces $w_s w_{s+1}$ with $w_{s-1} w_s$, sharing $w_s$. Thus $T$ reaches $T^{(j)} = T - e + f$ in $j + 1$ `VE` moves. By basis exchange in the graphic matroid of $K$, any two spanning trees of $K$ are connected by a sequence of single-edge exchanges, hence by `VE` moves. $\square$

**Lemma 3 (Reduction to Vertex-Set Swap Reachability on $A \cup B$).** *Let $G = (A \sqcup B \sqcup P, E) \in \mathcal{C}_{\mathrm{sim\text{-}co}}$ and $S \subseteq V(G)$ with $|S| \ge 2$ contained in one connected component of $G$. Define*
$$P' := \{p \in S \cap P : N_G(p) \cap S = \emptyset\}, \qquad m' := |P'|, \qquad C_p := N_G(p) \subseteq A \cup B \;\;(p \in P'),$$
*and $S_A := S \cap A$, $S_B := S \cap B$, $R := (A \cup B) \setminus (S \cup \bigcup_{p \in P'} C_p)$. Then:*
1. *No minimum Steiner tree of $G$ for $S$ contains any vertex of $P \setminus S$.*
2. *The optimum Steiner-tree order satisfies $\mathrm{OPT} = |S| + m' + d$ for some $d \in \{0, 1, 2\}$.*
3. *A vertex set $U \subseteq V(G)$ is the vertex set of a minimum Steiner tree for $S$ if and only if $U = S \sqcup W_{\mathrm{add}}$ where $W := U \cap (A \cup B) = S_A \sqcup S_B \sqcup W_{\mathrm{add}}$ satisfies:*
   - $|W| = |S_A \cup S_B| + m' + d$,
   - $|W \cap C_p| \ge 1$ *for every $p \in P'$, and*
   - *either $W \subseteq A$, or $W \subseteq B$, or $E_G(W \cap A, W \cap B) \neq \emptyset$.*
4. *For two minimum Steiner trees $T_0, T_r$ with $W_0 := V(T_0) \cap (A \cup B)$ and $W_r := V(T_r) \cap (A \cup B)$, the instance $(G, S, T_0, T_r)$ is a YES-instance of `MSTR-VE` if and only if $W_0$ and $W_r$ lie in the same connected component of the graph $\mathcal{W}_d$ on all valid sets $W$ (from (3)) with adjacency $W \sim W' \iff |W \setminus W'| = 1$.*

*Proof.*
(1) If a minimum Steiner tree $T$ contained $z \in P \setminus S$, then $\deg_T(z) \ge 2$ (otherwise deleting $z$ leaves a smaller Steiner tree), so $z$ has distinct neighbors $x, y \in V(T) \cap N_G(z)$. Since $N_G(z)$ is a clique, $xy \in E(G)$, so $G[V(T) \setminus \{z\}]$ stays connected and contains $S$, contradicting minimality of $T$.

(2)–(3) By (1), every candidate vertex set $U$ satisfies $U \cap (P \setminus S) = \emptyset$, so $U = (S \cap P) \sqcup W$ with $W = U \cap (A \cup B) \supseteq S_A \cup S_B$ and $|U| = |S| + |W \setminus (S_A \cup S_B)|$. Since $P$ is independent and $|S| \ge 2$, every $p \in S \cap P$ needs at least one neighbor in $W$. For $p \in (S \cap P) \setminus P'$, this already holds via $N_G(p) \cap S \subseteq S_A \cup S_B \subseteq W$. For $p \in P'$, we need $|W \cap C_p| \ge 1$. Moreover, because every $p \in S \cap P$ has clique neighborhood $N_G(p)$, the graph $G[U]$ is connected if and only if every $p \in S \cap P$ has a neighbor in $W$ and $G[W]$ is connected. Since $G[A]$ and $G[B]$ are cliques, $G[W]$ is connected if and only if $W \subseteq A$, or $W \subseteq B$, or $E_G(W \cap A, W \cap B) \neq \emptyset$.

The sets $S_A \cup S_B$ and $C_p$ ($p \in P'$) are pairwise disjoint, so $|W| \ge |S_A \cup S_B| + m'$, i.e., $d := \mathrm{OPT} - (|S| + m') \ge 0$. To see $d \le 2$, pick any $W_{\mathrm{base}}$ consisting of $S_A \cup S_B$ plus one vertex from each $C_p$ ($p \in P'$). If $G[W_{\mathrm{base}}]$ is connected, $d = 0$. Otherwise $W_{\mathrm{base}} \cap A \neq \emptyset$ and $W_{\mathrm{base}} \cap B \neq \emptyset$; since $S$ lies in one connected component of $G$, there is a shortest $A$–$B$ path $\pi$ in $G$. Because $A$ and $B$ are cliques and $P$ is independent, $\pi$ has the form $a'b'$ or $a'zb'$ ($a' \in A, b' \in B, z \in P$). In the latter case $N_G(z)$ is a clique, so $a'b' \in E(G)$, contradicting that $\pi$ is shortest. Thus $a'b' \in E(G)$, and $W_{\mathrm{base}} \cup \{a', b'\}$ is valid of size at most $|W_{\mathrm{base}}| + 2$, giving $d \le 2$.

(4) Every `VE` move $T \to T'$ with $U = V(T)$, $U' = V(T')$ satisfies $|U \setminus U'| \le 1$, hence $|W \setminus W'| \le 1$ (since $U \cap P = U' \cap P = S \cap P$). Conversely, if $W, W' \in V(\mathcal{W}_d)$ satisfy $|W \setminus W'| = 1$, say $W \setminus W' = \{x\}$ and $W' \setminus W = \{x'\}$, let $C_1, \dots, C_q$ be the connected components of $G[U \setminus \{x\}] = G[U' \setminus \{x'\}]$ (where $U = (S \cap P) \sqcup W$, $U' = (S \cap P) \sqcup W'$). Since $G[U]$ is connected, $x$ has at least one neighbor $y_i \in V(C_i)$ for each $i \in \{1, \dots, q\}$; since $G[U']$ is connected, $x'$ has at least one neighbor $y'_i \in V(C_i)$ for each $i \in \{1, \dots, q\}$. Taking any spanning tree $F_i$ of each $G[C_i]$, the trees
$$\widetilde{T} := \bigcup_{i=1}^q (F_i + x y_i) \qquad \text{and} \qquad \widetilde{T}' := \bigcup_{i=1}^q (F_i + x' y'_i)$$
are spanning trees of $G[U]$ and $G[U']$, respectively, satisfying $\widetilde{T}[U \setminus \{x\}] = \bigcup_i F_i = \widetilde{T}'[U' \setminus \{x'\}]$, so $\widetilde{T} \to \widetilde{T}'$ is a single `VE` move! Chaining these with Lemma 2 inside each $G[U]$ establishes (4). $\square$

*(Remark: The multi-component argument in Step (4) holds for arbitrary graphs $G$ and arbitrary valid sets $U, U'$ with $|U \setminus U'| = 1$!)*

Now define the **owner** of each vertex $x \in A \cup B$ by
$$\mathrm{owner}(x) := \begin{cases} \mathsf{S} & \text{if } x \in S_A \cup S_B, \\ p & \text{if } x \in C_p \;\;(p \in P'), \\ \mathsf{R} & \text{if } x \in R. \end{cases}$$
For any subset $Q \subseteq (A \cup B) \setminus S$, define its **extra cost** as
$$\mathrm{cost}(Q) := |Q \cap R| + \sum_{p \in P'} \max\bigl(0,\, |Q \cap C_p| - 1\bigr).$$
Observe that for any $Q \subseteq (A \cup B) \setminus S$, the minimum value of $|W| - (|S_A \cup S_B| + m')$ over all subsets $W \subseteq A \cup B$ containing $S_A \cup S_B \cup Q$ and hitting every $C_p$ ($p \in P'$) equals $\mathrm{cost}(Q)$ (achieved by taking $S_A \cup S_B \cup Q$ plus one arbitrary vertex from each $C_p$ disjoint from $Q$, since every $C_p \neq \emptyset$).

Define the **candidate witnesses** $\mathcal{H}$:
- $\mathsf{ALL\_A}$ (if $S_B = \emptyset$ and $C_p \cap A \neq \emptyset$ for all $p \in P'$), with $Q(\mathsf{ALL\_A}) := \emptyset$ and $\mathrm{cost}(\mathsf{ALL\_A}) := 0$;
- $\mathsf{ALL\_B}$ (if $S_A = \emptyset$ and $C_p \cap B \neq \emptyset$ for all $p \in P'$), with $Q(\mathsf{ALL\_B}) := \emptyset$ and $\mathrm{cost}(\mathsf{ALL\_B}) := 0$;
- $(\mathsf{E}, u, v)$ for every edge $uv \in E_G(A, B)$ ($u \in A, v \in B$), with $Q(\mathsf{E}, u, v) := \{u, v\} \setminus S$ and $\mathrm{cost}(\mathsf{E}, u, v) := \mathrm{cost}(\{u, v\} \setminus S) \in \{0, 1, 2\}$.

Notice that $d = \min_{h \in \mathcal{H}} \mathrm{cost}(h) \in \{0, 1, 2\}$, and define the **bridge-witness graph** $\mathcal{B}_d$ with vertex set
$$V(\mathcal{B}_d) := \{h \in \mathcal{H} : \mathrm{cost}(h) \le d\}$$
and an undirected edge between distinct $h_1, h_2 \in V(\mathcal{B}_d)$ if and only if:
- $\{h_1, h_2\} \neq \{\mathsf{ALL\_A}, \mathsf{ALL\_B}\}$; and
- if both $h_1, h_2$ are edge witnesses, then $\mathrm{cost}\bigl(Q(h_1) \cup Q(h_2)\bigr) \le d + 1$.

Say a valid set $W \in V(\mathcal{W}_d)$ **supports** $h \in V(\mathcal{B}_d)$ if: $W \subseteq A$ (for $h = \mathsf{ALL\_A}$), $W \subseteq B$ (for $h = \mathsf{ALL\_B}$), or $\{u, v\} \subseteq W$ (for $h = (\mathsf{E}, u, v)$).

**Theorem 1 (`MSTR-VE` $\in \mathrm{P}$ on $\mathcal{C}_{\mathrm{sim\text{-}co}}$).** *Let $(G, S, T_0, T_r)$ be an instance of `MSTR-VE` with $G \in \mathcal{C}_{\mathrm{sim\text{-}co}}$. If $|S| \le 1$, it is always a YES-instance. Otherwise, let $W_0 = V(T_0) \cap (A \cup B)$ and $W_r = V(T_r) \cap (A \cup B)$, and pick any $h_0, h_r \in V(\mathcal{B}_d)$ supported by $W_0, W_r$ respectively. Then $(G, S, T_0, T_r)$ is a YES-instance of `MSTR-VE` if and only if $h_0$ and $h_r$ lie in the same connected component of $\mathcal{B}_d$. Consequently, `MSTR-VE` on $\mathcal{C}_{\mathrm{sim\text{-}co}}$ is solvable in $O(n^4)$ time.*

*Proof.* The case $|S| \le 1$ is trivial ($T_0 = T_r$). Assume $|S| \ge 2$. By Lemma 3(3), every valid $W \in V(\mathcal{W}_d)$ supports at least one witness in $V(\mathcal{B}_d)$ (since supporting $h$ forces $\mathrm{cost}(h) \le |W| - |S_A \cup S_B| - m' = d$). Also, for any $h \in V(\mathcal{B}_d)$, write $\mathcal{F}(h) \subseteq V(\mathcal{W}_d)$ for the fiber of valid sets supporting $h$.

**Claim 1 (Nonemptiness and connectivity of every fiber $\mathcal{F}(h)$).**
For $h = \mathsf{ALL\_A}$ (only possible when $d = 0$, since $\mathrm{cost}(\mathsf{ALL\_A}) = 0$): $\mathcal{F}(h)$ consists of all sets $S_A \sqcup \{v_p : p \in P'\}$ with $v_p \in C_p \cap A$. Since each $C_p \cap A \neq \emptyset$, $\mathcal{F}(h) \neq \emptyset$, and changing one $v_p$ at a time connects any two members of $\mathcal{F}(h)$ in $\mathcal{W}_d$. Symmetrically for $\mathsf{ALL\_B}$.

For $h = (\mathsf{E}, u, v)$: let $Q := Q(h) = \{u, v\} \setminus S$ and let $W_{\min}$ be a minimal subset of $A \cup B$ containing $S_A \cup S_B \cup Q$ and hitting every $C_p$. Then $|W_{\min}| = |S_A \cup S_B| + m' + \mathrm{cost}(h) \le |S_A \cup S_B| + m' + d \le |A \cup B|$ (the last inequality holds because $W_0$ exists). Thus $W_{\min}$ can be padded arbitrarily to size $|S_A \cup S_B| + m' + d$, so $\mathcal{F}(h) \neq \emptyset$. Now let $W, W' \in \mathcal{F}(h)$ be distinct; we show $W$ has a neighbor in $\mathcal{F}(h)$ strictly closer to $W'$ (smaller $|W \setminus W'|$):
- If some $x \in W \setminus W'$ satisfies either $x \in R$ or $|W \cap C_{\mathrm{owner}(x)}| \ge 2$: pick any $x' \in W' \setminus W$ and replace $x$ by $x'$. Since $x \notin S \cup Q$, the set $(W \setminus \{x\}) \cup \{x'\}$ still contains $S_A \cup S_B \cup Q$, still hits every $C_p$, has the same size, and lies strictly closer to $W'$.
- Otherwise, every $x \in W \setminus W'$ belongs to some $C_p$ ($p \in P'$) with $|W \cap C_p| = 1$. Since $|W' \cap C_p| \ge 1$ and $x \notin W'$, there exists $x' \in (W' \setminus W) \cap C_p$. Replacing $x$ by $x'$ keeps $S_A \cup S_B \cup Q$, hits every $C_q$, preserves size, and reduces $|W \setminus W'|$ by $1$.

By induction on $|W \setminus W'|$, every fiber $\mathcal{F}(h)$ induces a connected subgraph of $\mathcal{W}_d$.

**Claim 2 (Adjacency between fibers matches edges of $\mathcal{B}_d$).**
For distinct $h_1, h_2 \in V(\mathcal{B}_d)$, we show there exist $W_1 \in \mathcal{F}(h_1)$ and $W_2 \in \mathcal{F}(h_2)$ with $|W_1 \setminus W_2| \le 1$ if and only if $h_1 h_2 \in E(\mathcal{B}_d)$.
- *Case $\{h_1, h_2\} = \{\mathsf{ALL\_A}, \mathsf{ALL\_B}\}$:* Here $d = 0$ and $S_A = S_B = \emptyset$, so $|S| = |P'| = m' \ge 2$ (as any $p \in (S \cap P) \setminus P'$ would need a neighbor in $S_A \cup S_B = \emptyset$, impossible). Thus for $W_1 \subseteq A$ and $W_2 \subseteq B$, $W_1 \cap W_2 = \emptyset$ and $|W_1 \setminus W_2| = |W_1| = m' \ge 2$. Non-adjacent in both graphs.
- *Case $h_1 = \mathsf{ALL\_A}$ and $h_2 = (\mathsf{E}, u, v)$ (and symmetrically $\mathsf{ALL\_B}$):* Here $d = 0$, $S_B = \emptyset$, $C_p \cap A \neq \emptyset$ for all $p \in P'$, and $\mathrm{cost}(Q(h_2)) = 0$. Since $v \in B$ and $S_B = \emptyset$, we have $\mathrm{owner}(v) = p \in P'$, and since $\mathrm{cost}(\{u, v\} \setminus S) = 0$, either $u \in S_A$ or $\mathrm{owner}(u) = p' \in P' \setminus \{p\}$. Form $W_1 \in \mathcal{F}(\mathsf{ALL\_A})$ by choosing $u$ for $p'$ (if $u \notin S_A$), any $w \in C_p \cap A$ for $p$, and any vertex from $C_q \cap A$ for all other $q \in P'$. Then $W_2 := (W_1 \setminus \{w\}) \cup \{v\} \in \mathcal{F}(h_2)$ satisfies $|W_1 \setminus W_2| = 1$. Adjacent in both graphs.
- *Case $h_1 = (\mathsf{E}, u_1, v_1)$ and $h_2 = (\mathsf{E}, u_2, v_2)$:* Set $Q_i := Q(h_i)$ ($i = 1, 2$) and $Q := Q_1 \cup Q_2$.
  - ($\Rightarrow$) If $W_i \in \mathcal{F}(h_i)$ with $|W_1 \setminus W_2| \le 1$, then $W_{\cup} := W_1 \cup W_2$ contains $S_A \cup S_B \cup Q$, hits every $C_p$, and has size $|W_1| + |W_2 \setminus W_1| \le |S_A \cup S_B| + m' + d + 1$, whence $\mathrm{cost}(Q) \le d + 1$.
  - ($\Leftarrow$) Suppose $\mathrm{cost}(Q) \le d + 1$. Let $W^*$ be a minimal subset of $A \cup B$ containing $S_A \cup S_B \cup Q$ and hitting every $C_p$, so $|W^*| = |S_A \cup S_B| + m' + \mathrm{cost}(Q)$. If $\mathrm{cost}(Q) \le d$, pad $W^*$ arbitrarily (using $|W_0| = |S_A \cup S_B| + m' + d \le |A \cup B|$) to obtain a single set $W \in \mathcal{F}(h_1) \cap \mathcal{F}(h_2)$ (so $|W \setminus W| = 0 \le 1$). If $\mathrm{cost}(Q) = d + 1$, then since $\mathrm{cost}(Q_1) \le d < d + 1 = \mathrm{cost}(Q_1 \cup Q_2)$, comparing the defining sums shows that either there exists $x_1 \in (Q_2 \setminus Q_1) \cap R$, or there exists $p \in P'$ with $|Q \cap C_p| \ge 2$ and $x_1 \in (Q_2 \setminus Q_1) \cap C_p$. In either case $W_1 := W^* \setminus \{x_1\}$ lies in $\mathcal{F}(h_1)$. Symmetrically, there exists $x_2 \in Q_1 \setminus Q_2$ such that $W_2 := W^* \setminus \{x_2\} \in \mathcal{F}(h_2)$. Because $x_1 \in Q_2 \setminus Q_1$ and $x_2 \in Q_1 \setminus Q_2$, we have $x_1 \neq x_2$ and $|W_1 \setminus W_2| = |\{x_2\}| = 1$.

Claims 1 and 2 together imply that $W_0$ and $W_r$ lie in the same component of $\mathcal{W}_d$ iff $h_0$ and $h_r$ lie in the same component of $\mathcal{B}_d$ (note that if $W_0$ supports two witnesses $h_0, h'_0$, then $|W_0 \setminus W_0| = 0 \le 1$ so $h_0 h'_0 \in E(\mathcal{B}_d)$). By Lemma 3(4), this decides `MSTR-VE`.

**Running time.** Compute a partition $(A, B, P)$ in $O(n^4)$ time (Lemma 1). Computing $P', S_A, S_B, R, \mathrm{owner}, d$, and $V(\mathcal{B}_d)$ takes $O(n^2)$ time; note $|V(\mathcal{B}_d)| \le |E(G)| + 2 = O(n^2)$. Since $|Q(h_1) \cup Q(h_2)| \le 4$, testing each pair of witnesses for adjacency takes $O(1)$ time, so building $\mathcal{B}_d$ and running BFS takes $O(|V(\mathcal{B}_d)|^2) = O(n^4)$ time. $\square$

---

## 3. `PSPACE`-Completeness of `MSTR-VE-N` on $\mathcal{C}_{\mathrm{sim\text{-}co}}$

### 3.1. Unique-Target Deterministic Linear-Bounded Automata

A deterministic single-tape **linear-bounded automaton (LBA)** is a tuple $M = (Q, \Gamma, \delta, q_{\mathrm{start}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ operating on tape cells $1, \dots, n$ ($n \ge 2$) bounded by fixed endmarkers $\# \notin \Gamma$ at cells $0$ and $n+1$. Each transition has the form $(q, a) \to (q', a', d)$ with $q, q' \in Q$, $a, a' \in \Gamma$, and $d \in \{L, R, S\}$ (moving the head by $-1, +1, 0$, never entering cells $0$ or $n+1$). A **configuration** is a triple $(p, q, t) \in \{1, \dots, n\} \times Q \times \Gamma^n$. In the directed configuration graph of $M$, determinism means every configuration has out-degree at most $1$; note that **reversibility is not needed** for our reduction.

**Lemma 4 (Unique-Target Deterministic LBA Reachability is `PSPACE`-Complete).** *There exists a fixed deterministic single-tape LBA $\widehat{M} = (\widehat{Q}, \Gamma, \widehat{\delta})$ and distinct states $q_0, q_{\mathrm{done}} \in \widehat{Q}$ such that, given an instance $x$ of a `PSPACE`-complete language $L$, one can compute in polynomial time a tape length $n = \mathrm{poly}(|x|) \ge 4$ and an initial tape $w_x \in \Gamma^n$ such that the fixed target configuration $C_{\mathrm{done}}(x) := (1, q_{\mathrm{done}}, \triangleright \sqcup^{n-2} \triangleleft)$ is reachable from $C_0(x) := (1, q_0, w_x)$ in the undirected configuration graph of $\widehat{M}$ if and only if $x \in L$.*

*Proof.* Fix a `PSPACE`-complete language $L$ (e.g., `TQBF`) decided by a deterministic single-tape Turing machine $M_0 = (Q_0, \Gamma_0, \delta_0, q_{\mathrm{start}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with blank symbol $\sqcup \in \Gamma_0$ that runs in polynomial space $s(|x|) \ge 2$ and halts on every input $x$ in either $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ (with zero outgoing transitions out of $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$, and keeping its head within $s(|x|)$ working cells).

Augment the tape alphabet with fresh left and right sentinel symbols $\triangleright, \triangleleft \notin \Gamma_0$ by setting $\Gamma := \Gamma_0 \cup \{\triangleright, \triangleleft\}$. Given $x$, set $n := s(|x|) + 2 \ge 4$ and $w_x := \triangleright\, x\, \sqcup^{n - 2 - |x|}\, \triangleleft \in \Gamma^n$ (so cells $2, \dots, n - 1$ serve as the $s(|x|)$ working cells of $M_0$). Define $\widehat{M} = (\widehat{Q}, \Gamma, \widehat{\delta})$ with $\widehat{Q} := Q_0 \cup \{q_0, q_{\mathrm{seek\_R}}, q_{\mathrm{erase\_L}}, q_{\mathrm{done}}\}$ (all four added states fresh) and transitions $\widehat{\delta}$ consisting of:
1. **Launch:** $(q_0, \triangleright) \to (q_{\mathrm{start}}, \triangleright, R)$ (moves from cell $1$ to cell $2$).
2. **Simulate $M_0$:** all transitions in $\delta_0$ (operating strictly on symbols in $\Gamma_0$, hence never leaving cells $2, \dots, n - 1$ or overwriting $\triangleright, \triangleleft$).
3. **Seek right sentinel on accept:** for each $a \in \Gamma_0$, add $(q_{\mathrm{acc}}, a) \to (q_{\mathrm{seek\_R}}, a, R)$ and $(q_{\mathrm{seek\_R}}, a) \to (q_{\mathrm{seek\_R}}, a, R)$; add $(q_{\mathrm{seek\_R}}, \triangleleft) \to (q_{\mathrm{erase\_L}}, \triangleleft, L)$.
4. **Erase working tape and halt at cell $1$:** for each $a \in \Gamma_0$, add $(q_{\mathrm{erase\_L}}, a) \to (q_{\mathrm{erase\_L}}, \sqcup, L)$; add $(q_{\mathrm{erase\_L}}, \triangleright) \to (q_{\mathrm{done}}, \triangleright, S)$.

Neither $q_{\mathrm{rej}}$ nor $q_{\mathrm{done}}$ has any outgoing transitions. Note that every configuration of $\widehat{M}$ has out-degree at most $1$ in the directed configuration graph $D$ (even if $q_{\mathrm{start}}$ has incoming transitions in $\delta_0$ or $D$ has in-degrees $> 1$).

**Unique-sink property.** In any directed graph $D$ where every vertex has out-degree at most $1$, every weakly connected component contains at most one sink (vertex of out-degree $0$). Indeed, suppose distinct sinks $u, v$ lay in the same weakly connected component, and take a shortest undirected path $z_0, z_1, \dots, z_m$ ($m \ge 1$) from $z_0 = u$ to $z_m = v$. Since $u$ has out-degree $0$, the first edge must be directed $z_1 \to z_0$; by induction, if $z_i \to z_{i-1}$ ($1 \le i < m$), out-degree $\le 1$ forbids $z_i \to z_{i+1}$, forcing $z_{i+1} \to z_i$. At $i = m$ this yields $z_m \to z_{m-1}$, contradicting that $v$ is a sink.

Starting from $C_0(x) = (1, q_0, w_x)$, $\widehat{M}$ moves to $(2, q_{\mathrm{start}}, w_x)$, simulates $M_0$ strictly inside cells $2, \dots, n - 1$, and halts at a unique sink $C_{\mathrm{sink}}$ in the undirected component of $C_0(x)$:
- If $x \in L$, $M_0$ halts in $q_{\mathrm{acc}}$ at some cell $p \in \{2, \dots, n - 1\}$; Phase 3 sweeps right to $\triangleleft$ at cell $n$ and steps left to cell $n - 1$, and Phase 4 overwrites cells $n - 1, \dots, 2$ with $\sqcup$ and stops at $\triangleright$ at cell $1$ in state $q_{\mathrm{done}}$, so $C_{\mathrm{sink}} = (1, q_{\mathrm{done}}, \triangleright \sqcup^{n-2} \triangleleft) = C_{\mathrm{done}}(x)$.
- If $x \notin L$, $M_0$ halts in $q_{\mathrm{rej}} \neq q_{\mathrm{done}}$ at some sink $C_{\mathrm{sink}} \neq C_{\mathrm{done}}(x)$.

Since $C_{\mathrm{done}}(x)$ is also a sink, the unique-sink property implies that $C_{\mathrm{done}}(x)$ is reachable from $C_0(x)$ in the undirected configuration graph of $\widehat{M}$ if and only if $C_{\mathrm{sink}} = C_{\mathrm{done}}(x)$, if and only if $x \in L$. $\square$

### 3.2. The Asymmetric Staircase Reduction to $\mathcal{C}_{\mathrm{sim\text{-}co}}$

Fix $\widehat{M} = (\widehat{Q}, \Gamma, \widehat{\delta})$ from Lemma 4, and give each transition $\tau \in \widehat{\delta}$ a unique identifier, writing $\tau : (q_\tau, a_\tau) \to (q'_\tau, a'_\tau, d_\tau)$ with $d_\tau \in \{L, R, S\}$. Define the constant-size internal symbol alphabet $\Sigma_{\mathrm{int}}$ (of size $|\Gamma| + |\widehat{Q}||\Gamma| + 3|\widehat{\delta}_R \cup \widehat{\delta}_L||\Gamma| + |\widehat{\delta}_S| = O(1)$):
- $\mathsf{T}(x)$ for all $x \in \Gamma$;
- $\mathsf{H}(q, x)$ for all $q \in \widehat{Q}$ and $x \in \Gamma$;
- $\mathsf{P}_1(\tau, b), \mathsf{P}_2(\tau, b), \mathsf{R}_1(\tau, b)$ for all $\tau \in \widehat{\delta}$ with $d_\tau \in \{L, R\}$ and all $b \in \Gamma$;
- $\mathsf{M}(\tau)$ for all $\tau \in \widehat{\delta}$ with $d_\tau = S$.

Also let $\mathsf{T}(\#)$ be the unique boundary symbol (not in $\Sigma_{\mathrm{int}}$), and set $\Sigma := \Sigma_{\mathrm{int}} \cup \{\mathsf{T}(\#)\}$.

Define the **asymmetric internal relation** $E_{\mathrm{int}} \subseteq \Sigma_{\mathrm{int}} \times \Sigma_{\mathrm{int}}$ as the union of:
1. **Diagonal:** $(s, s)$ for all $s \in \Sigma_{\mathrm{int}}$.
2. **Right moves** ($\tau$ with $d_\tau = R$, all $b \in \Gamma$):
   - sender staircase: $(\mathsf{H}(q_\tau, a_\tau), \mathsf{P}_1(\tau, b))$, $(\mathsf{P}_1(\tau, b), \mathsf{P}_2(\tau, b))$, $(\mathsf{P}_2(\tau, b), \mathsf{T}(a'_\tau))$;
   - receiver staircase: $(\mathsf{R}_1(\tau, b), \mathsf{T}(b))$, $(\mathsf{H}(q'_\tau, b), \mathsf{R}_1(\tau, b))$.
3. **Left moves** ($\tau$ with $d_\tau = L$, all $b \in \Gamma$) — exact left–right mirror:
   - sender staircase: $(\mathsf{P}_1(\tau, b), \mathsf{H}(q_\tau, a_\tau))$, $(\mathsf{P}_2(\tau, b), \mathsf{P}_1(\tau, b))$, $(\mathsf{T}(a'_\tau), \mathsf{P}_2(\tau, b))$;
   - receiver staircase: $(\mathsf{T}(b), \mathsf{R}_1(\tau, b))$, $(\mathsf{R}_1(\tau, b), \mathsf{H}(q'_\tau, b))$.
4. **Stationary moves** ($\tau$ with $d_\tau = S$): $(\mathsf{H}(q_\tau, a_\tau), \mathsf{M}(\tau))$ and $(\mathsf{M}(\tau), \mathsf{H}(q'_\tau, a'_\tau))$.

Define the **external relation** $E_{\mathrm{ext}} \subseteq \Sigma \times \Sigma$ as the union of:
1. **Pure pairs:** $(\mathsf{T}(x), \mathsf{T}(y))$ for all $x, y \in \Gamma \cup \{\#\}$; $(\mathsf{T}(x), \mathsf{H}(q, y))$ for all $x \in \Gamma \cup \{\#\}, q \in \widehat{Q}, y \in \Gamma$; and $(\mathsf{H}(q, x), \mathsf{T}(y))$ for all $q \in \widehat{Q}, x \in \Gamma, y \in \Gamma \cup \{\#\}$. *(There are no $(\mathsf{H}, \mathsf{H})$ pairs.)*
2. **Right moves** ($\tau$ with $d_\tau = R$, all $b \in \Gamma$):
   - active bridge: $(\mathsf{P}_1(\tau, b), \mathsf{T}(b))$, $(\mathsf{P}_1(\tau, b), \mathsf{R}_1(\tau, b))$, $(\mathsf{P}_2(\tau, b), \mathsf{R}_1(\tau, b))$, $(\mathsf{P}_2(\tau, b), \mathsf{H}(q'_\tau, b))$;
   - quiet flanks: $(\mathsf{T}(x), \mathsf{P}_1(\tau, b))$, $(\mathsf{T}(x), \mathsf{P}_2(\tau, b))$, $(\mathsf{R}_1(\tau, b), \mathsf{T}(x))$ for all $x \in \Gamma \cup \{\#\}$.
3. **Left moves** ($\tau$ with $d_\tau = L$, all $b \in \Gamma$) — exact mirror:
   - active bridge: $(\mathsf{T}(b), \mathsf{P}_1(\tau, b))$, $(\mathsf{R}_1(\tau, b), \mathsf{P}_1(\tau, b))$, $(\mathsf{R}_1(\tau, b), \mathsf{P}_2(\tau, b))$, $(\mathsf{H}(q'_\tau, b), \mathsf{P}_2(\tau, b))$;
   - quiet flanks: $(\mathsf{T}(x), \mathsf{R}_1(\tau, b))$, $(\mathsf{P}_1(\tau, b), \mathsf{T}(x))$, $(\mathsf{P}_2(\tau, b), \mathsf{T}(x))$ for all $x \in \Gamma \cup \{\#\}$.
4. **Stationary moves** ($\tau$ with $d_\tau = S$): $(\mathsf{T}(x), \mathsf{M}(\tau))$ and $(\mathsf{M}(\tau), \mathsf{T}(x))$ for all $x \in \Gamma \cup \{\#\}$.

Finally, define the **boundary restrictions** $E_{\mathrm{L}} \subseteq \{\mathsf{T}(\#)\} \times \Sigma_{\mathrm{int}}$ and $E_{\mathrm{R}} \subseteq \Sigma_{\mathrm{int}} \times \{\mathsf{T}(\#)\}$ by removing off-tape transitions:
- $E_{\mathrm{L}}$ contains $(\mathsf{T}(\#), s)$ iff $s$ is $\mathsf{T}(x)$, $\mathsf{H}(q, x)$, $\mathsf{M}(\tau)$, $\mathsf{P}_1(\tau, b)$ or $\mathsf{P}_2(\tau, b)$ with $d_\tau = R$, or $\mathsf{R}_1(\tau, b)$ with $d_\tau = L$;
- $E_{\mathrm{R}}$ contains $(s, \mathsf{T}(\#))$ iff $s$ is $\mathsf{T}(x)$, $\mathsf{H}(q, x)$, $\mathsf{M}(\tau)$, $\mathsf{P}_1(\tau, b)$ or $\mathsf{P}_2(\tau, b)$ with $d_\tau = L$, or $\mathsf{R}_1(\tau, b)$ with $d_\tau = R$.

**Construction of $(G, S, T_0, T_r)$.** Given $(n, w_x)$ from Lemma 4, let $k := 2n$ and create $k + 4$ disjoint layer cliques $C_0, C_1, \dots, C_{k+3}$:
- Boundary layers: $C_0 = C_1 = C_{k+2} = C_{k+3} = \{\mathsf{T}(\#)\}$ (each size $1$).
- Internal tape layers: for each cell $j \in \{1, \dots, n\}$, set $C_{2j}$ (representing $j_L$) and $C_{2j+1}$ (representing $j_R$) to be disjoint copies of $\Sigma_{\mathrm{int}}$.

Define $G = (V, E)$ with $V := A \sqcup B \sqcup S$, where:
- $A := \bigcup_{i \text{ even}} C_i$ and $B := \bigcup_{i \text{ odd}} C_i$, with $G[A]$ and $G[B]$ made complete (cliques).
- For $|i - j| \ge 2$ of opposite parity, add **all** edges between $C_i$ and $C_j$.
- For adjacent layers $(C_i, C_{i+1})$ ($0 \le i \le k + 2$), add the edges of $E_i$, defined by:
  - $E_0 = E_{k+2} := \{(\mathsf{T}(\#), \mathsf{T}(\#))\}$,
  - $E_1 := E_{\mathrm{L}}$, $E_{k+1} := E_{\mathrm{R}}$,
  - $E_{2j} := E_{\mathrm{int}}$ ($1 \le j \le n$), and
  - $E_{2j+1} := E_{\mathrm{ext}} \cap (\Sigma_{\mathrm{int}} \times \Sigma_{\mathrm{int}})$ ($1 \le j \le n - 1$).
- Terminal set $S := \{s_0, s_1, \dots, s_{k+3}\}$ is an independent set with $N_G(s_i) := C_i$ for each $i \in \{0, \dots, k+3\}$.

For any configuration $C = (p, q, t_1 \dots t_n)$ of $\widehat{M}$, let $\phi(C) \in C_0 \times \dots \times C_{k+3}$ be the tuple with $v_0 = v_1 = v_{k+2} = v_{k+3} = \mathsf{T}(\#)$, $v_{2p} = v_{2p+1} = \mathsf{H}(q, t_p)$, and $v_{2j} = v_{2j+1} = \mathsf{T}(t_j)$ for all $j \neq p$; let $T(C)$ be the tree on $S \sqcup \{v_0, \dots, v_{k+3}\}$ with spine path $v_0 - v_1 - \dots - v_{k+3}$ and leaf edges $s_i v_i$ ($0 \le i \le k+3$). Set $T_0 := T(C_0(x))$ and $T_r := T(C_{\mathrm{done}}(x))$.

Clearly $G$ is connected, simple, belongs to $\mathcal{C}_{\mathrm{sim\text{-}co}}$ (with $P = S$, since each $C_i$ is a clique and the $C_i$ are pairwise disjoint), has $|V(G)| = (2n)(|\Sigma_{\mathrm{int}}| + 1) + 8 = O(n)$, and is constructible in polynomial time. Moreover, $P' = S$, so $\mathrm{OPT} \ge 2(k + 4) = |V(T_0)| = |V(T_r)|$; both $T_0$ and $T_r$ are valid minimum Steiner trees (all consecutive pairs in $\phi(C)$ lie in $E_i$ since $(\mathsf{T}, \mathsf{T}), (\mathsf{T}, \mathsf{H}), (\mathsf{H}, \mathsf{T}) \in E_{\mathrm{ext}}$ and $(s, s) \in E_{\mathrm{int}}$).

*(Remark: Under `VE`, every tuple $(v_0, \dots, v_{k+3}) \in C_0 \times \dots \times C_{k+3}$ induces a connected graph $G[S \cup \{v_i\}]$ because $v_0 \in A$ and $v_{k+3} \in B$ satisfy $|(k+3) - 0| = 2n + 3 \ge 7 \ge 2$, so $v_0 v_{k+3} \in E(G)$ is a permanent cost-$0$ bridge; thus $T_0$ and $T_r$ are trivially `VE`-equivalent by Theorem 1.)*

### 3.3. Exact Equivalence Under `VE-N` (Flank Invariant Proof)

**Lemma 5 (Reduction to the Local Layer Game).** *Every tree $T$ reachable from $T_0$ under `VE-N` has vertex set $S \sqcup \{v_0, \dots, v_{k+3}\}$ with $v_i \in C_i$, spine edges $v_i v_{i+1}$ ($0 \le i \le k+2$), leaf edges $s_i v_i$, and $(v_i, v_{i+1}) \in E_i$. A non-trivial `VE-N` move replaces a single $v_i$ ($2 \le i \le k+1$) by $v'_i \in C_i \setminus \{v_i\}$ satisfying $(v_{i-1}, v'_i) \in E_{i-1}$ and $(v'_i, v_{i+1}) \in E_i$.*

*Proof.* By induction along a `VE-N` sequence. A non-trivial `VE-N` move swaps some $v \in V(T)$ with $v' \in V(G) \setminus V(T)$ keeping $N_T(v) = N_{T'}(v')$. Since $S \subseteq V(T')$, we cannot swap any $s_i$. Since $|C_0| = |C_1| = |C_{k+2}| = |C_{k+3}| = 1$ and $N_G(s_i) = C_i$, we cannot swap $v_0, v_1, v_{k+2}, v_{k+3}$. For $2 \le i \le k+1$, we have $N_T(v_i) = \{s_i, v_{i-1}, v_{i+1}\}$, so $v'_i \in N_G(s_i) = C_i$ and $v'_i$ must be adjacent to both $v_{i-1} \in C_{i-1}$ and $v_{i+1} \in C_{i+1}$, i.e., $(v_{i-1}, v'_i) \in E_{i-1}$ and $(v'_i, v_{i+1}) \in E_i$. The edges between layers at distance $\ge 2$ are never used because $N_T(v_i)$ pins $v'_i$ to $C_i$, $v_{i-1}$, and $v_{i+1}$. $\square$

Write a layer-game state as $w = (w_1, \dots, w_n)$ where each cell is the pair $w_j = (v_{2j}, v_{2j+1}) \in \Sigma_{\mathrm{int}} \times \Sigma_{\mathrm{int}}$ satisfying $(v_{2j}, v_{2j+1}) \in E_{\mathrm{int}}$, with consecutive cell boundaries $(v_{2j+1}, v_{2j+2}) \in E_{\mathrm{ext}}$ and boundary conditions $(\mathsf{T}(\#), v_2) \in E_{\mathrm{L}}$, $(v_{2n+1}, \mathsf{T}(\#)) \in E_{\mathrm{R}}$.

**Cell Classification.** By inspection of $E_{\mathrm{int}}$ (whose non-diagonal edges partition into disjoint components per transition tag $\tau$ and neighbor symbol $b$, with no edge between sender and receiver symbols or between two distinct pure symbols), every valid cell pair $w_j \in E_{\mathrm{int}}$ belongs to exactly one of the following types:
- **Pure:** `T`$(x) = (\mathsf{T}(x), \mathsf{T}(x))$; `H`$(q, x) = (\mathsf{H}(q, x), \mathsf{H}(q, x))$.
- **Right-move sender/receiver/cleanup** ($d_\tau = R$, writing $P_1, P_2, R_1$ for $\mathsf{P}_1(\tau, b), \mathsf{P}_2(\tau, b), \mathsf{R}_1(\tau, b)$):
  - `CL_R`$(\tau, b) = (P_2, \mathsf{T}(a'_\tau))$ *(trailing cleanup; quiet)*;
  - `S1_R`$(\tau, b) \in \{(\mathsf{H}(q_\tau, a_\tau), P_1), (P_1, P_1)\}$ *(pre-commit sender)*;
  - `S2_R`$(\tau, b) \in \{(P_1, P_2), (P_2, P_2)\}$ *(post-commit sender)*;
  - `R1_R`$(\tau, b) \in \{(R_1, \mathsf{T}(b)), (R_1, R_1)\}$ *(passive receiver)*;
  - `R2_R`$(\tau, b) = (\mathsf{H}(q'_\tau, b), R_1)$ *(receiver at head)*.
- **Left-move** ($d_\tau = L$): exact left–right mirrors `CL_L`, `S1_L`, `S2_L`, `R1_L`, `R2_L`.
- **Stationary** ($d_\tau = S$): `SM1`$(\tau) \in \{(\mathsf{H}(q_\tau, a_\tau), \mathsf{M}(\tau)), (\mathsf{M}(\tau), \mathsf{M}(\tau))\}$; `SM2`$(\tau) = (\mathsf{M}(\tau), \mathsf{H}(q'_\tau, a'_\tau))$.

Call $\mathcal{Q} := \{\text{`T`}, \text{`CL\_R`}, \text{`CL\_L`}\}$ the **quiet** cell types; the **tape symbol** $\mathrm{tsym}(w_j)$ of a quiet cell is $x$ (for `T`$(x)$) or $a'_\tau$ (for `CL_R`$(\tau, b)$ or `CL_L`$(\tau, b)$).

**Definition 2 (Flank Invariant $\mathcal{I}(w)$ and Projection $\pi(w)$).** A layer-game state $w = (w_1, \dots, w_n)$ satisfies $\mathcal{I}(w)$ if there exists a cell index $p \in \{1, \dots, n\}$, a state $q \in \widehat{Q}$, and a tape $t = (t_1, \dots, t_n) \in \Gamma^n$ such that:
1. **Central head block:** Cell $p$ has one of the following types (defining an interval $[\ell, r] \subseteq \{1, \dots, n\}$ containing $p$):
   - `H`$(q, t_p)$, `R2_R`$(\tau, t_p)$ (with $q'_\tau = q$), `R2_L`$(\tau, t_p)$ (with $q'_\tau = q$), `SM1`$(\tau)$ (with $q_\tau = q, a_\tau = t_p$), or `SM2`$(\tau)$ (with $q'_\tau = q, a'_\tau = t_p$), setting $\ell = r = p$;
   - `S1_R`$(\tau, b)$ (with $q_\tau = q, a_\tau = t_p$, $p < n$, $b = t_{p+1}$), where cell $p + 1$ is either `R1_R`$(\tau, b)$ or a quiet cell with $\mathrm{tsym}(w_{p+1}) = b$, setting $\ell = p, r = p + 1$;
   - `S1_L`$(\tau, b)$ (mirror: $p > 1$, $b = t_{p-1}$, cell $p - 1$ is `R1_L`$(\tau, b)$ or quiet with $\mathrm{tsym} = b$), setting $\ell = p - 1, r = p$;
   - `R1_R`$(\tau, t_p)$ (with $p > 1$, $q'_\tau = q$, and cell $p - 1$ of type `S2_R`$(\tau, t_p)$ with $a'_\tau = t_{p-1}$), setting $\ell = r = p$;
   - `R1_L`$(\tau, t_p)$ (mirror: $p < n$, cell $p + 1$ of type `S2_L`$(\tau, t_p)$ with $a'_\tau = t_{p+1}$), setting $\ell = r = p$.
2. **Optional flanks:**
   - Cell $\ell - 1$ may be `S2_R`$(\tau, t_p)$ (with $q'_\tau = q, a'_\tau = t_{\ell-1}$) if $\ell = p$ and either ($v_{2p} = \mathsf{H}(q, t_p)$ and cell $p$ is `H`, `R2_R`, `S1_R`, or `SM1`) or (cell $p$ is `R1_R`$(\tau, t_p)$ with the same $\tau$); in that case set $\ell' := p - 1$, else $\ell' := \ell$. *(Note this is mandatory when cell $p$ is `R1_R`.)*
   - Mirror on the right: cell $r + 1$ may be `S2_L`$(\sigma, t_p)$ (with $q'_\sigma = q, a'_\sigma = t_{r+1}$) if $r = p$ and either ($v_{2p+1} = \mathsf{H}(q, t_p)$ and cell $p$ is `H`, `R2_L`, `S1_L`, or `SM2`) or (cell $p$ is `R1_L`$(\sigma, t_p)$ with the same $\sigma$); set $r' := p + 1$, else $r' := r$. *(Mandatory when cell $p$ is `R1_L`.)*
3. **Quiet exterior:** Every cell $j \notin \{\ell', \dots, r'\}$ is quiet with $\mathrm{tsym}(w_j) = t_j$.

Observe that the triple $(p, q, t)$ is uniquely determined by $w$ (no cell outside $\{\ell', \dots, r'\}$ can be a head/sender/receiver cell; inside $\{\ell', \dots, r'\}$, `S2_R` only matches to its right, `S2_L` only to its left, `R1_R`/`R1_L` at $p + 1$/$p - 1$ are paired uniquely with `S1_R`/`S1_L` at $p$, and `R1_R`/`R1_L` at $p$ are paired uniquely with `S2_R`/`S2_L` flanks). Write $\pi(w) := (p, q, t)$.

**Theorem 2 (`MSTR-VE-N` is `PSPACE`-Complete on $\mathcal{C}_{\mathrm{sim\text{-}co}}$).** *$(G, S, T_0, T_r)$ is a YES-instance of `MSTR-VE-N` if and only if $x \in L$. Hence `MSTR-VE-N` is `PSPACE`-complete on $\mathcal{C}_{\mathrm{sim\text{-}co}}$.*

*Proof.* Membership in `PSPACE` follows immediately from Savitch's theorem (`NPSPACE = PSPACE`), since each minimum Steiner tree has polynomial description size and single `VE-N` steps are checkable in polynomial time.

For hardness, by Lemmas 4 and 5 it suffices to prove that $\phi(C_{\mathrm{done}}(x))$ is reachable from $\phi(C_0(x))$ in the layer game if and only if $C_{\mathrm{done}}(x)$ is reachable from $C_0(x)$ in the undirected configuration graph of $\widehat{M}$.

**Completeness ($\Leftarrow$).** Consider any single transition $\tau : (q, a) \to (q', a', d_\tau)$ of $\widehat{M}$ mapping $C$ to $C'$.
- If $d_\tau = R$ (head moves $j \to j + 1$, reading $b$ at $j + 1$, with $1 \le j < n$), the 10 valid layer-game moves below transform $(w_j, w_{j+1})$ from $(\mathsf{H}(q, a), \mathsf{H}(q, a), \mathsf{T}(b), \mathsf{T}(b))$ to $(\mathsf{T}(a'), \mathsf{T}(a'), \mathsf{H}(q', b), \mathsf{H}(q', b))$ while leaving all other cells fixed (abbreviating $\mathsf{P}_i(\tau, b), \mathsf{R}_1(\tau, b)$ by $P_i, R_1$):
  $$
  \begin{aligned}
  &(\mathsf{H}(q,a),\,\mathsf{H}(q,a),\,\mathsf{T}(b),\,\mathsf{T}(b))
  \to (\mathsf{H}(q,a),\,P_1,\,\mathsf{T}(b),\,\mathsf{T}(b))
  \to (P_1,\,P_1,\,\mathsf{T}(b),\,\mathsf{T}(b)) \\
  &\to (P_1,\,P_1,\,R_1,\,\mathsf{T}(b))
  \to (P_1,\,P_1,\,R_1,\,R_1)
  \to (P_1,\,P_2,\,R_1,\,R_1)
  \to (P_2,\,P_2,\,R_1,\,R_1) \\
  &\to (P_2,\,P_2,\,\mathsf{H}(q',b),\,R_1)
  \to (P_2,\,P_2,\,\mathsf{H}(q',b),\,\mathsf{H}(q',b))
  \to (P_2,\,\mathsf{T}(a'),\,\mathsf{H}(q',b),\,\mathsf{H}(q',b)) \\
  &\to (\mathsf{T}(a'),\,\mathsf{T}(a'),\,\mathsf{H}(q',b),\,\mathsf{H}(q',b)).
  \end{aligned}
  $$
  Every internal pair belongs to $E_{\mathrm{int}}$, every bridge pair belongs to $E_{\mathrm{ext}}$, and every outer flank pair (with $\mathsf{T}(x)$ for $x \in \Gamma \cup \{\#\}$) belongs to $E_{\mathrm{ext}}$ (and to $E_{\mathrm{L}}$ if $j = 1$, to $E_{\mathrm{R}}$ if $j + 1 = n$).
- If $d_\tau = L$ (with $1 < j \le n$), the exact left–right mirror sequence performs the move in 10 steps.
- If $d_\tau = S$ (at $1 \le j \le n$), the 4 moves
  $$(\mathsf{H}(q,a),\mathsf{H}(q,a)) \to (\mathsf{H}(q,a),\mathsf{M}(\tau)) \to (\mathsf{M}(\tau),\mathsf{M}(\tau)) \to (\mathsf{M}(\tau),\mathsf{H}(q',a')) \to (\mathsf{H}(q',a'),\mathsf{H}(q',a'))$$
  perform the move.
Since the layer game is undirected, both forward and backward steps of $\widehat{M}$ are simulated.

**Soundness ($\Rightarrow$).** We show that $\mathcal{I}(w)$ is preserved by every legal layer-game move $w \to w'$ (changing a single half-cell $v_i \to v'_i$), and that either $\pi(w') = \pi(w)$ or $\pi(w)$ and $\pi(w')$ are adjacent in the undirected configuration graph of $\widehat{M}$. Since $\phi(C_0(x))$ satisfies $\mathcal{I}$ with $\pi(\phi(C_0(x))) = C_0(x)$ and $\pi(\phi(C_{\mathrm{done}}(x))) = C_{\mathrm{done}}(x)$, soundness follows by induction.

Check each possible position of the modified half-cell in a state $w$ satisfying $\mathcal{I}(w)$ with $\pi(w) = (p, q, t)$:

1. **Quiet cell $j \notin \{\ell', \dots, r'\}$.**
   - Suppose $w_j = \text{`T`}(t_j)$. In $E_{\mathrm{int}}$, the only non-diagonal left partners of $\mathsf{T}(t_j)$ are $\mathsf{P}_2(\tau, b)$ ($d_\tau = R, a'_\tau = t_j$) and $\mathsf{R}_1(\tau, t_j)$ ($d_\tau = R$).
     - If $v_{2j}$ moves to $\mathsf{P}_2(\tau, b)$ (allowed whenever $v_{2j-1} \in \{\mathsf{T}(x) : x \in \Gamma \cup \{\#\}\}$), cell $j$ becomes `CL_R`$(\tau, b)$ with the same $\mathrm{tsym} = t_j$, preserving $\mathcal{I}$ and $\pi$. *(Note: if $v_{2j-1} \in \{\mathsf{P}_1, \mathsf{P}_2, \mathsf{R}_1, \mathsf{H}, \mathsf{M}\}$, then $(v_{2j-1}, \mathsf{P}_2(\tau, b)) \notin E_{\mathrm{ext}}$ blocks this move.)*
     - If $v_{2j}$ moves to $\mathsf{R}_1(\tau, t_j)$ ($d_\tau = R$), then $E_{\mathrm{ext}}$ (and $E_{\mathrm{L}}$) forces $v_{2j-1} \in \{\mathsf{P}_1(\tau, t_j), \mathsf{P}_2(\tau, t_j)\}$ (for this exact $R$-move $\tau$ and $b = t_j$). By $\mathcal{I}$, the only cell whose right half is $\mathsf{P}_1(\tau, t_j)$ or $\mathsf{P}_2(\tau, t_j)$ for an $R$-move $\tau$ is either `S1_R`$(\tau, t_j)$ at $j - 1 = p$ (in which case cell $j$ becomes `R1_R`$(\tau, t_j)$, explicitly allowed in $\mathcal{I}$ and preserving $\pi$) or `S2_R`$(\tau, t_j)$ at $j - 1$ (impossible, since the cell immediately right of `S2_R` is cell $p$, never a quiet cell!).
     - Symmetrically, the only non-diagonal right partners of $\mathsf{T}(t_j)$ in $E_{\mathrm{int}}$ yield `CL_L` (same $\mathrm{tsym} = t_j$, preserving $\mathcal{I}$ and $\pi$) or `R1_L` (only if $j = p - 1$ and $w_p = \text{`S1\_L`}(\tau, t_j)$, preserving $\mathcal{I}$ and $\pi$).
   - Suppose $w_j = \text{`CL\_R`}(\tau, b) = (P_2, \mathsf{T}(a'_\tau))$ (with $a'_\tau = t_j$). By $E_{\mathrm{int}}$, its left half $P_2$ can move to $\mathsf{T}(t_j)$ (becoming `T`$(t_j)$) or to $\mathsf{P}_2(\tau', b')$ for any $R$-move $\tau'$ with $a'_{\tau'} = t_j$ and any $b' \in \Gamma$ (becoming `CL_R`$(\tau', b')$); both stay quiet with the same $\mathrm{tsym} = t_j$ and preserve $\mathcal{I}, \pi$ (note $(\mathsf{P}_1, \mathsf{T}(t_j)) \notin E_{\mathrm{int}}$, and moving to $\mathsf{R}_1(\tau', t_j)$ is blocked because $(v_{2j-1}, P_2) \in E_{\mathrm{ext}}$ forces $v_{2j-1} = \mathsf{T}(x)$, whereas $\mathsf{R}_1(\tau', t_j)$ requires $v_{2j-1} \in \{\mathsf{P}_1(\tau', t_j), \mathsf{P}_2(\tau', t_j)\}$). Its right half $\mathsf{T}(a'_\tau)$ can only move to $P_2$ (since the only right partners of $P_2$ in $E_{\mathrm{int}}$ are $P_2$ and $\mathsf{T}(a'_\tau)$). Moving the right half to $P_2$ requires its right neighbor in $E_{\mathrm{ext}}$ (or $E_{\mathrm{R}}$) to be $\mathsf{R}_1(\tau, b)$ or $\mathsf{H}(q'_\tau, b)$. Since no quiet cell or `S1_L`/`S2_L`/`R1_L`/`R2_L`/`SM2` starts with $\mathsf{R}_1(\tau, b)$ or $\mathsf{H}(q'_\tau, b)$, this forces $j = p - 1$, $\ell' = p$, $b = t_p$, $q'_\tau = q$, and cell $p$ to be in $\{\text{`H`}, \text{`R2\_R`}, \text{`S1\_R`}, \text{`SM1`}\}$ with $v_{2p} = \mathsf{H}(q, t_p)$ (not `R1_R`, which already has a flank at $p - 1$). Thus cell $p - 1$ becomes the allowed left flank `S2_R`$(\tau, t_p)$, preserving $\mathcal{I}$ and $\pi$!
   - `CL_L`$(\tau, b)$ is the exact left–right mirror (allowing cell $p$ to be in $\{\text{`H`}, \text{`R2\_L`}, \text{`S1\_L`}, \text{`SM2`}\}$ with $v_{2p+1} = \mathsf{H}(q, t_p)$).

2. **Optional left flank $p - 1$ of type `S2_R`$(\tau, t_p)$** (and exact mirror for right flank `S2_L` at $p + 1$).
   - If $w_{p-1} = (P_2, P_2)$: the left half can only move to $P_1$ (staying `S2_R`, preserving $\mathcal{I}, \pi$). The right half $P_2$ cannot move to $P_1$ when $v_{2p} = \mathsf{H}(q, t_p)$ (since $(P_1, \mathsf{H}) \notin E_{\mathrm{ext}}$); if $w_p = \text{`R1\_R`}(\tau, t_p)$ (so $v_{2p} = R_1$), moving the right half $P_2 \to P_1$ gives $(P_2, P_1) \notin E_{\mathrm{int}}$, blocked! Thus the right half can only move to $\mathsf{T}(a'_\tau)$ when $v_{2p} = \mathsf{H}(q, t_p)$ (turning $p - 1$ into quiet `CL_R` with $\mathrm{tsym} = a'_\tau = t_{p-1}$, preserving $\mathcal{I}, \pi$; note $(\mathsf{T}(a'_\tau), R_1) \notin E_{\mathrm{ext}}$ blocks this when $w_p = \text{`R1\_R`}$).
   - If $w_{p-1} = (P_1, P_2)$: the left half can only move to $P_2$ (staying `S2_R`, preserving $\mathcal{I}, \pi$). The right half $P_2$ cannot move to $\mathsf{T}(a'_\tau)$ (since $(P_1, \mathsf{T}(a'_\tau)) \notin E_{\mathrm{int}}$). It can move to $P_1$ **only** when $v_{2p} \in \{\mathsf{T}(t_p), R_1(\tau, t_p)\}$, which in $\mathcal{I}$ forces $w_p = \text{`R1\_R`}(\tau, t_p)$ (and hence no right flank exists!). This yields $w_{p-1} = \text{`S1\_R`}(\tau, t_p)$ and $w_p = \text{`R1\_R`}(\tau, t_p)$, preserving $\mathcal{I}$ and updating $\pi$ from $(p, q, t)$ to $(p - 1, q_\tau, t')$ where $t'_{p-1} = a_\tau$ — **exact reverse step of $\tau$ in $\widehat{M}$**.

3. **Central cell $p$ (and passive receiver $p + 1$ for `S1_R`, or $p - 1$ for `S1_L`).**
   First state a unified observation for the **left-anchored head states**
   $$\mathcal{L}_p(q, t_p) := \bigl\{(\mathsf{H}(q, t_p),\, X) \in E_{\mathrm{int}}\bigr\},$$
   consisting precisely of `H`$(q, t_p)$ ($X = \mathsf{H}(q, t_p)$), `R2_R`$(\sigma, t_p)$ ($X = \mathsf{R}_1(\sigma, t_p)$ with $d_\sigma = R, q'_\sigma = q$), `S1_R`$(\sigma, b)$ ($X = \mathsf{P}_1(\sigma, b)$ with $d_\sigma = R, q_\sigma = q, a_\sigma = t_p, b \in \Gamma$), and `SM1`$(\sigma)$ ($X = \mathsf{M}(\sigma)$ with $d_\sigma = S, q_\sigma = q, a_\sigma = t_p$). *(In particular, no `R1_L` symbol appears as a right partner of $\mathsf{H}(q, t_p)$ in $E_{\mathrm{int}}$; `R1_L` is a left partner of $\mathsf{H}(q, t_p)$.)* Whenever $w_p \in \mathcal{L}_p(q, t_p)$ and we move only its right half $v_{2p+1} \to X'$ (keeping $v_{2p} = \mathsf{H}(q, t_p)$ fixed), $E_{\mathrm{int}}$ forces $w'_p = (\mathsf{H}(q, t_p), X') \in \mathcal{L}_p(q, t_p)$. Checking $v_{2p+2}$:
   - If $p = n$, then $v_{2p+2} = \mathsf{T}(\#)$, so $E_{\mathrm{R}}$ allows $X' = \mathsf{H}(q, t_p)$, any $\mathsf{R}_1(\sigma, t_p)$, or any $\mathsf{M}(\sigma)$ (blocking $\mathsf{P}_1(\sigma, b)$).
   - If $p < n$ and $w_{p+1}$ is quiet with $\mathrm{tsym}(w_{p+1}) = t_{p+1}$, then $w_{p+1}$ cannot be `CL_R` (as no right half in $\mathcal{L}_p(q, t_p)$ pairs with $\mathsf{P}_2^R$ in $E_{\mathrm{ext}}$), so $v_{2p+2} = \mathsf{T}(t_{p+1})$; then $E_{\mathrm{ext}}$ allows $X' = \mathsf{H}(q, t_p)$, any $\mathsf{R}_1(\sigma, t_p)$, any $\mathsf{M}(\sigma)$, and any $\mathsf{P}_1(\sigma, t_{p+1})$ (matching $b = t_{p+1}$).
   - If $p < n$ and $w_{p+1} = \text{`R1\_R`}(\sigma, b)$ (so $v_{2p+2} = \mathsf{R}_1(\sigma, b)$ and $w_p = (\mathsf{H}(q, t_p), \mathsf{P}_1(\sigma, b))$), then $\mathsf{P}_1(\sigma, b)$ is the unique left partner of $\mathsf{R}_1(\sigma, b)$ among right halves in $\mathcal{L}_p(q, t_p)$, so no move of $v_{2p+1}$ is legal.
   - If $p < n$ and $w_{p+1} = \text{`S2\_L`}(\rho, t_p)$ (so $v_{2p+2} = \mathsf{P}_2(\rho, t_p)$ and $w_p = \text{`H`}(q, t_p)$), then $\mathsf{H}(q, t_p)$ is the unique left partner of $\mathsf{P}_2(\rho, t_p)$ among right halves in $\mathcal{L}_p(q, t_p)$, so no move of $v_{2p+1}$ is legal.
   Thus every legal move of $v_{2p+1}$ from $\mathcal{L}_p(q, t_p)$ remains in $\mathcal{L}_p(q, t_p)$, leaves $v_{2p} = \mathsf{H}(q, t_p)$ unchanged (keeping any left flank `S2_R` at $p - 1$ valid), and preserves both $\mathcal{I}$ and $\pi = (p, q, t)$. Symmetrically, the **right-anchored head states** $\mathcal{R}_p(q, t_p) := \{(X, \mathsf{H}(q, t_p)) \in E_{\mathrm{int}}\}$ (i.e., `H`, `R2_L`, `S1_L` in form $(P_1^L, \mathsf{H})$, and `SM2` in form $(\mathsf{M}, \mathsf{H})$) are closed under every legal move of $v_{2p}$, leaving $v_{2p+1} = \mathsf{H}(q, t_p)$ unchanged (keeping any right flank `S2_L` valid) and preserving $\mathcal{I}$ and $\pi$.

   Now check all central cell types (every move of $v_{2p}$ or $v_{2p+1}$ is accounted for):
   - `H`$(q, t_p) \in \mathcal{L}_p(q, t_p) \cap \mathcal{R}_p(q, t_p)$: moving $v_{2p+1}$ is covered by $\mathcal{L}_p(q, t_p)$; moving $v_{2p}$ is covered by $\mathcal{R}_p(q, t_p)$.
   - `R2_R`$(\tau, t_p) = (\mathsf{H}(q, t_p), \mathsf{R}_1(\tau, t_p)) \in \mathcal{L}_p(q, t_p)$: moving $v_{2p+1}$ is covered by $\mathcal{L}_p(q, t_p)$ (yielding `H`, another `R2_R`, `S1_R`, or `SM1`). Moving $v_{2p}$: the only other left partner of $\mathsf{R}_1(\tau, t_p)$ in $E_{\mathrm{int}}$ is $\mathsf{R}_1(\tau, t_p)$, which requires $v_{2p-1} \in \{\mathsf{P}_1(\tau, t_p), \mathsf{P}_2(\tau, t_p)\}$ in $E_{\mathrm{ext}}$ (blocked by $E_{\mathrm{L}}$ if $p = 1$); by $\mathcal{I}$, this forces $w_{p-1} = \text{`S2\_R`}(\tau, t_p)$ and turns cell $p$ into `R1_R`$(\tau, t_p)$, preserving $\mathcal{I}$ and $\pi$. `R2_L` is the mirror.
   - `SM1`$(\tau)$ / `SM2`$(\tau)$:
     - From `SM1`$(\tau) = (\mathsf{H}(q_\tau, a_\tau), \mathsf{M}(\tau)) \in \mathcal{L}_p(q_\tau, a_\tau)$: moving $v_{2p+1}$ is covered by $\mathcal{L}_p(q_\tau, a_\tau)$ (yielding `H`, `R2_R`, `S1_R`, or another `SM1`). Moving $v_{2p}$: the only other left partner of $\mathsf{M}(\tau)$ in $E_{\mathrm{int}}$ is $\mathsf{M}(\tau)$ (blocked by any left flank `S2_R` since $(\mathsf{P}_2, \mathsf{M}(\tau)) \notin E_{\mathrm{ext}}$), giving $(\mathsf{M}(\tau), \mathsf{M}(\tau))$ and preserving $\mathcal{I}, \pi$.
     - From `SM1`$(\tau) = (\mathsf{M}(\tau), \mathsf{M}(\tau))$ (no flank possible, since $(\mathsf{P}_2, \mathsf{M}(\tau)), (\mathsf{M}(\tau), \mathsf{P}_2) \notin E_{\mathrm{ext}}$): the only other left partner of $\mathsf{M}(\tau)$ is $\mathsf{H}(q_\tau, a_\tau)$ (giving $(\mathsf{H}, \mathsf{M})$, same $\mathcal{I}, \pi$), and the only other right partner of $\mathsf{M}(\tau)$ is $\mathsf{H}(q'_\tau, a'_\tau)$ (giving `SM2`$(\tau) = (\mathsf{M}, \mathsf{H})$, updating $\pi$ by the exact stationary transition $\tau$).
     - From `SM2`$(\tau) = (\mathsf{M}(\tau), \mathsf{H}(q'_\tau, a'_\tau)) \in \mathcal{R}_p(q'_\tau, a'_\tau)$: moving $v_{2p}$ is covered by $\mathcal{R}_p(q'_\tau, a'_\tau)$ (yielding `H`, `R2_L`, `S1_L`, or another `SM2`); moving $v_{2p+1}$ can only give $(\mathsf{M}(\tau), \mathsf{M}(\tau))$ (blocked by any right flank `S2_L`, reverse stationary step of $\tau$).
   - `R1_R`$(\tau, t_p)$ (with mandatory left flank $w_{p-1} = \text{`S2\_R`}(\tau, t_p)$, so $v_{2p-1} = \mathsf{P}_2(\tau, t_p)$): $v_{2p} = \mathsf{R}_1$ cannot move to $\mathsf{T}(t_p)$ (as $(\mathsf{P}_2, \mathsf{T}) \notin E_{\mathrm{ext}}$) and can only move to $\mathsf{H}(q'_\tau, t_p)$ when $v_{2p+1} = \mathsf{R}_1$ (giving `R2_R`, same $\mathcal{I}, \pi$). $v_{2p+1}$ can only toggle between $\mathsf{T}(t_p)$ and $\mathsf{R}_1$ (staying `R1_R`, same $\mathcal{I}, \pi$; note $E_{\mathrm{R}}$ allows $\mathsf{R}_1$ at $p = n$, and $w_{p+1}$ must be quiet since $\mathsf{R}_1$ only accepts $\mathsf{T}$ on its right). `R1_L` is the mirror.
   - `S1_R`$(\tau, b)$ at $p$ with $w_{p+1}$ quiet ($\mathrm{tsym} = b$) or `R1_R`$(\tau, b)$:
     - Inside $w_{p+1}$: if quiet, $w_{p+1}$ cannot be `CL_R` (since $(\mathsf{P}_1^R, \mathsf{P}_2^R) \notin E_{\mathrm{ext}}$), so $v_{2p+2} = \mathsf{T}(b)$ (either `T`$(b)$ or `CL_L`). If `T`$(b)$, moving $v_{2p+2}$ can only give $\mathsf{R}_1(\tau, b)$ (`CL_R` is blocked by $(\mathsf{P}_1^R, \mathsf{P}_2^R) \notin E_{\mathrm{ext}}$, and $v_{2p+1} = \mathsf{P}_1(\tau, b)$ pins $\tau, b$), yielding `R1_R`$(\tau, b)$ and preserving $\mathcal{I}, \pi$. If `CL_L`, $v_{2p+2} = \mathsf{T}(b)$ cannot move (since $(\mathsf{R}_1, \mathsf{P}_2^L) \notin E_{\mathrm{int}}$ and $(\mathsf{P}_1^R, \mathsf{P}_2^R) \notin E_{\mathrm{ext}}$). Moving $v_{2p+3}$ in quiet $w_{p+1}$ is covered by Case 1 (`T` $\leftrightarrow$ `CL_L`, preserving $\mathrm{tsym} = b$ and $\pi$). If $w_{p+1} = \text{`R1\_R`}(\tau, b)$, $v_{2p+3}$ toggles $\mathsf{T}(b) \leftrightarrow \mathsf{R}_1(\tau, b)$, and $v_{2p+2}$ can only revert $\mathsf{R}_1 \to \mathsf{T}(b)$ when $v_{2p+3} = \mathsf{T}(b)$ (all preserve $\mathcal{I}, \pi$).
     - Inside $w_p$: if $(\mathsf{H}(q_\tau, a_\tau), \mathsf{P}_1(\tau, b)) \in \mathcal{L}_p(q_\tau, a_\tau)$, moving $v_{2p+1}$ is covered by $\mathcal{L}_p(q_\tau, a_\tau)$ (pinned if $w_{p+1} = \text{`R1\_R`}$, or moving to `H`, `R2_R`, another `S1_R`, or `SM1` if $w_{p+1}$ is quiet), and moving $v_{2p}$ can only toggle $\mathsf{H} \to \mathsf{P}_1$ (blocked by any left flank `S2_R` since $(\mathsf{P}_2, \mathsf{P}_1^R) \notin E_{\mathrm{ext}}$), giving $(\mathsf{P}_1, \mathsf{P}_1)$ (same $\mathcal{I}, \pi$). If $(\mathsf{P}_1, \mathsf{P}_1)$ (no left flank `S2_R` possible), $v_{2p}$ can only revert to $\mathsf{H}$ (same $\mathcal{I}, \pi$), while $v_{2p+1}$ can move $\mathsf{P}_1 \to \mathsf{P}_2$ **only** when $v_{2p+2} = \mathsf{R}_1(\tau, b)$ (since $(\mathsf{P}_2, \mathsf{T}(b)) \notin E_{\mathrm{ext}}$), forcing $w_{p+1} = \text{`R1\_R`}(\tau, b)$! That yields $w_p = \text{`S2\_R`}(\tau, b)$ and $w_{p+1} = \text{`R1\_R`}(\tau, b)$, preserving $\mathcal{I}$ and updating $\pi$ from $(p, q_\tau, t)$ to $(p + 1, q'_\tau, t')$ where $t'_p = a'_\tau$ — **exact forward step of $\tau$ in $\widehat{M}$**.
   - `S1_L`$(\tau, b)$ is the exact left–right mirror.

*(Note: in Case 1 above, a quiet cell $w_j = \text{`T`}(t_j)$ at $j = p + 1$ next to $w_p = \text{`S1\_R`}(\tau, t_j)$ is allowed to become `CL_L` with $\mathrm{tsym} = t_j$ in $\mathcal{I}$, preserving $\pi$.)*

Thus every reachable state $w$ satisfies $\mathcal{I}(w)$ and $\pi(w)$ traces a valid walk in the undirected configuration graph of $\widehat{M}$. This completes the proof. $\square$

---

## 4. Computational Verification Summary

The standalone AST-strict, zero-float script [`verify.py`](verify.py) (exit code `0`) checks:
1. **$O(n^4)$ $\mathcal{C}_{\mathrm{sim\text{-}co}}$ Recognizer (Lemma 1):** `0` mismatches against exact brute-force recognition across `500` random graphs (`n = 1..8`, `250` constructed in $\mathcal{C}_{\mathrm{sim\text{-}co}}$ including isolated vertices + `250` Erdős–Rényi), plus hereditariness checks on induced subgraphs.
2. **Unified `MSTR-VE` Algorithm (Theorem 1):** `0` mismatches against exact brute-force vertex-set BFS across `4,000` random $\mathcal{C}_{\mathrm{sim\text{-}co}}$ instances spanning $d \in \{0, 1, 2\}$ (including disconnected instances for all three budgets: `d0=[2363, 4]`, `d1=[272, 1]`, `d2=[38, 2]`), plus **actual spanning-tree-level `VE` BFS** on `227` small instances (including `2` disconnected cases, `|S| = 2`, and `ALL_A`/`ALL_B`).
3. **Explicit Disconnected `MSTR-VE` Witnesses:** concrete minimal $\mathcal{C}_{\mathrm{sim\text{-}co}}$ graphs confirming that `MSTR-VE` has `2` connected components for each of $d = 0$, $d = 1$, and $d = 2$.
4. **Unique-Target Deterministic Erasing LBA (Lemma 4):** implements the exact launch–simulate–seek–erase construction (with fresh sentinels $\triangleright, \triangleleft$ and blank $\sqcup$) on a **non-reversible looping** deterministic LBA $M_0$ in which $q_{\mathrm{start}}$ has an incoming transition (executed twice on input `(0, 1)`) and $M_0$ accepts with dirty tape `(1, 1)`; verifies `max_out <= 1`, `max_in == 2`, unique sink per weak component, and exact reachability of $C_{\mathrm{done}}(x) = (1, q_{\mathrm{done}}, \triangleright \sqcup^{n-2} \triangleleft)$ across all $4$ inputs ($2$ accepting, $2$ rejecting).
5. **Flank Invariant $\mathcal{I}(w)$ & Exact LBA Simulation (Theorem 2):** exhaustively checks **every reachable state and every transition edge** of:
   - a `4`-cell cyclic reversible LBA (`R` + `L` moves),
   - a `3`-cell LBA where an `R`-move and an `L`-move share the exact same target `(q1, 1)`,
   - a `3`-cell reversible LBA including stationary `S` moves,
   - `3cell_R_S_L`, `3cell_R_S_L_bidir`, `3cell_S_into_L`, `3cell_Toggle_RSLrev` (`R -> S -> L_rev`), `3cell_stress_all_flanks` (`R`, `L`, outgoing `S`, and incoming `S` all sharing `(q1, 0)`), and `3cell_stress_soundness_moves` (which witnesses `CL_R->CL_R`, `R2_R->S1_R`, `R2_R->SM1`, `S1_R->R2_R`, `S1_R->S1_R`, `S1_R->SM1`, `SM1->R2_R`, `SM1->S1_R`, and `SM1->SM1`),
   asserting unique decomposition `len(matches) == 1`, every edge maps to a self-loop or valid undirected step of $M$, exact pure-state orbit equality, and orbit disjointness.
6. **Direct Graph-Level `MSTR-VE-N` and `MSTR-VE` Verification on $G \in \mathcal{C}_{\mathrm{sim\text{-}co}}$:** builds the actual graph $G$ for a `2`-cell reversible LBA (with `R`, `L`, and `S` moves), verifies `G` is connected, `G` passes the $\mathcal{C}_{\mathrm{sim\text{-}co}}$ recognizer, `OPT = 2(k + 4)`, runs **actual spanning-tree-level `VE-N` BFS directly on $G$** (confirming exact pure-tree orbit equality and disjointness of a second orbit), confirms `VE` connects both orbits directly in $\le 2k$ vertex exchanges, and verifies Theorem 1 returns `YES` (`1` component) on $G$.

---

## 5. References

1. H. Mizuta, T. Hatanaka, T. Ito, and X. Zhou, *Reconfiguration of Minimum Steiner Trees via Vertex Exchanges*, LIPIcs **138** (MFCS 2019), pp. 79:1–79:11 (`doi:10.4230/LIPIcs.MFCS.2019.79`).
