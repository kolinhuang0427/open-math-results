# Proof — `ghr95-b17-rlfmis-planar-bipartite`: `RLFMIS` $\in \mathsf{NC}^4 \subseteq \mathsf{NC}$ (and $\mathsf{SAC}^2$ for $\Delta(G) \le 5$)

## Main Theorems

- **Theorem 1 (Complete Resolution of `GHR95 B.1.7`).** *Restricted Lexicographically First Maximal Independent Set* (`RLFMIS`) — given an undirected planar bipartite graph $G = (V, E)$ with a vertex numbering $v_1 < \dots < v_n$, find its lexicographically first maximal independent set $I$ — lies in **$\mathsf{NC}^4 \subseteq \mathsf{NC}$** (with polynomial processors / circuit size, deterministic, uniform, for arbitrary maximum degree $\Delta(G)$ and without requiring a planar embedding or bipartition as part of the input).
- **Theorem 2 (Sharper Bound for $\Delta(G) \le 5$).** On planar bipartite graphs in which every vertex has at most $2$ incoming blocks and at most $2$ outgoing blocks (at most $4$ transitions) in the cyclic order around it (in particular, all planar bipartite graphs with $\Delta(G) \le 5$), deciding $v \in I$ lies in **$\mathsf{SAC}^2 = \mathsf{AC}^1(\mathsf{LogCFL}) \subseteq \mathsf{NC}^3$** (and computing the full set $I$ in parallel lies in $\mathsf{FSAC}^2$).

*(Note: For general planar graphs `LFMIS` is $P$-complete [Miyano 1989], and for planar bipartite graphs of degree $\le 3$ the lexicographically first maximal subgraph of max degree $1$ is $P$-complete [`GHR95 B.1.7` Remark]. `RLFMIS` itself has been listed as open since Miyano 1989 / `GHR95 B.1.7` (p. 225). Our proof is completely self-contained modulo standard published $\mathsf{NC}$/$\mathsf{L}$ primitives: Reingold [2005], Allender–Mahajan [2004], Luby [1986], and Limaye–Mahajan–Sarma [2009, *Comput. Complex.* 18(3):377–412, Lemmas 4.1 & 4.3, Proposition 5.4, Theorem 5.8]. It does **not** rely on closed-access analyses in Yang [1991] or Delcher–Kosaraju [1995].)*

---

## Section 1: Exact Reduction from `RLFMIS` to (Possibly Non-Bimodal) Unbounded-Fan-In `MPCVP`

Let $G = (V, E)$ be a planar bipartite graph with vertex numbering $v_1 < v_2 < \dots < v_n$.

1. **Logspace preprocessing.** Compute the connected components of $G$ in $\mathsf{L}$ (Reingold, *J. ACM* 55(4), 2008 / STOC 2005). Since `LFMIS` acts independently on each connected component, solve each component in parallel. On a connected component $G = (V, E)$:
   - If $|V| = 1$, output $I = V$.
   - Compute a bipartition $V = A \sqcup B$ in $\mathsf{L}$: fix an arbitrary root $r \in V$ and place $v \in A$ iff $r$ reaches $v$ via an even-length path (tested by undirected connectivity in the bipartite double cover $G \times K_2$ using Reingold [2005]).
   - Compute a combinatorial planar embedding $\mathcal{E}$ of $G$ (specifying the clockwise cyclic ordering of incident edges around every vertex) in $\mathsf{L}$ (Allender–Mahajan, *Inf. Comput.* 189(1):117–134, 2004; Reingold [2005]).

2. **DAG orientation and gate assignment.** Orient every edge $\{u, v\} \in E$ from $\min(u, v)$ to $\max(u, v)$, obtaining a connected planar DAG $C = (V, E)$ inheriting embedding $\mathcal{E}$. Label every $v \in A$ as an $\mathrm{AND}$ gate (constant $1$ if in-degree $0$) and every $w \in B$ as an $\mathrm{OR}$ gate (constant $0$ if in-degree $0$). Note $C$ may have unbounded fan-in, unbounded fan-out, and **non-bimodal** vertices (more than $2$ alternating contiguous blocks of incoming and outgoing edges in $\mathcal{E}$).

**Lemma 1 (Exact Equivalence).** *For the lexicographically first maximal independent set $I$ of $G$, the gate values $\mathrm{val}(u) \in \{0, 1\}$ in $C$ satisfy*
$$\mathrm{val}(v) = \mathbf{1}[v \in I] \quad (v \in A), \qquad \mathrm{val}(w) = \mathbf{1}[w \notin I] \quad (w \in B).$$

*Proof.* By strong induction on $i = 1, \dots, n$ for $u = v_i$:
- If $u \in A$, all predecessors $w$ of $u$ lie in $B$ with $w < u$. By definition of `LFMIS`, $u \in I \iff \forall w \in N^-(u),\, w \notin I$. By induction hypothesis, $\mathbf{1}[w \notin I] = \mathrm{val}(w)$, so $\mathbf{1}[u \in I] = \bigwedge_{w \in N^-(u)} \mathrm{val}(w) = \mathrm{val}(u)$ (empty conjunction $= 1$).
- If $u \in B$, all predecessors $v$ of $u$ lie in $A$ with $v < u$. Thus $u \notin I \iff \exists v \in N^-(u),\, v \in I$. By induction hypothesis, $\mathbf{1}[v \in I] = \mathrm{val}(v)$, so $\mathbf{1}[u \notin I] = \bigvee_{v \in N^-(u)} \mathrm{val}(v) = \mathrm{val}(u)$ (empty disjunction $= 0$). $\square$

---

## Section 2: Automatic Bimodality and One-Input-Face Evaluation

**Lemma 2 (Automatic Bimodality Lemma).** *Let $D$ be a finite connected plane DAG embedded on the sphere $S^2$ such that all sources of $D$ lie on the boundary of a single face $f$ and $D$ has a unique sink $t$ (every vertex of $D$ reaches $t$ by a directed path). Then every vertex $v \in V(D)$ is strictly bimodal (its incident edges in cyclic order form at most one contiguous block of incoming edges and at most one contiguous block of outgoing edges).*

*Proof.* Place a virtual super-source $p_\infty$ inside the open face $f$ and draw pairwise non-crossing radial directed edges inside $f$ from $p_\infty$ to one corner of each source $s \in S_D$, forming a plane DAG $D^+$ on $S^2$ in which every vertex is reachable from $p_\infty$ and can reach $t$. Suppose for contradiction that some vertex $v \in V(D)$ is non-bimodal. Then $v$ has four incident edges $e_1, f_1, e_2, f_2$ in $D$ appearing in this cyclic order around $v$, with $e_1, e_2$ incoming and $f_1, f_2$ outgoing. Trace $e_1$ and $e_2$ backwards in $D^+$ to directed paths $P_1^+, P_2^+$ from $p_\infty$ to $v$. Since both paths begin at $p_\infty$, they share at least one vertex strictly before $v$; let $w \ne v$ be the last vertex on $P_1^+$ before $v$ that also lies on $P_2^+$. The subpaths of $P_1^+, P_2^+$ from $w$ to $v$ form a simple closed curve (Jordan curve) $\Gamma \subset S^2$ containing $v$ and separating $f_1$ from $f_2$.

Every vertex of $\Gamma$ has a directed path to $v$ in $D^+$, and since $v$ has outgoing edges, $t \notin \Gamma$. Thus $t$ lies strictly in one component of $S^2 \setminus \Gamma$; without loss of generality, $t$ lies on the side of $f_1$. Take a directed path $Q$ in $D$ from $v$ to $t$ whose first edge is $f_2$ (which exists because every vertex — in particular the head of $f_2$ — reaches $t$). Since $Q$ starts on the $f_2$-side of $\Gamma$ and ends at $t$ on the $f_1$-side, by the Jordan curve theorem $Q$ must intersect $\Gamma$ at some vertex $u \ne v$ (since $D^+$ is plane, edges do not cross, and $Q$ is simple). Because $u \in \Gamma$ reaches $v$ in $D^+$, concatenating the subpath of $Q$ from $v$ to $u$ with the path along $\Gamma$ from $u$ to $v$ produces a directed cycle in $D^+$, contradicting acyclicity of $D^+$ (as $p_\infty$ has in-degree $0$ and $D$ is acyclic). $\square$

*(Remark: In particular, any vertex with $k \ge 3$ alternating in/out blocks in a single-sink planar DAG must draw its $k$ incoming blocks from $k$ distinct input faces.)*

**Corollary 3 (Evaluating One-Input-Face Subcircuits with Generalized Constants).** *Let $D = (V_D, E_D)$ be a connected plane monotone DAG (arbitrary fan-in, arbitrary fan-out, possibly non-bimodal!) with a single sink $t$, a designated face $f$ containing all sources $S_D$ of $D$, and optional **generalized constant** gates (internal vertices labeled $\mathrm{CONST}_0$ or $\mathrm{CONST}_1$ that ignore their incoming edges, each having in-degree $\ge 1$ in $D$). Then $\mathrm{val}(t)$ can be computed in $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$.*

*Proof.*
1. If $t$ is a source or a generalized constant gate, output its constant value immediately.
2. View $D$ as a connected plane DAG on $S^2$ with all sources $S_D$ on the boundary of face $f$. Since $D$ is single-sink and all sources lie on $\partial f$, **Lemma 2** guarantees that every vertex $u \in V_D$ is strictly bimodal.
3. Expand $D$ into an equivalent strictly bimodal, fan-in-$\le 2$, fan-out-$\le 2$ plane monotone circuit $\widehat{D}$ in $\mathsf{L}$: around each vertex $u$ with contiguous incoming edges $e_1, \dots, e_d$ and contiguous outgoing edges $g_1, \dots, g_r$ (in cyclic order), place inside a small disk around $u$:
   - if $d \ge 1$, a planar binary tree of `op`-gates (using $\mathrm{AND}$ if $u$ is $\mathrm{AND}$ or $\mathrm{CONST}_0$, and $\mathrm{OR}$ if $u$ is $\mathrm{OR}$ or $\mathrm{CONST}_1$) collapsing $e_1, \dots, e_d$ to a single wire $w$ (no tree needed if $d = 1$);
   - a single gate $u_0$ receiving $w$ (if $d \ge 1$) labeled $\mathrm{NO\text{-}OP}$ (if $u$ was $\mathrm{AND}/\mathrm{OR}$) or $\mathrm{CONST}_c$ (if $u$ was $\mathrm{CONST}_c$, keeping fan-in $1$ so no new source is created!); if $u \in S_D$ ($d = 0$), keep $u_0 = u$ on face $f$ with fan-in $0$;
   - if $r \ge 1$, a planar binary tree of $\mathrm{NO\text{-}OP}$ fan-out gates expanding $u_0$ to $g_1, \dots, g_r$ (no tree needed if $r = 1$).
   All original faces are preserved, every source of $\widehat{D}$ lies on $f$, every vertex has fan-in $\le 2$ and fan-out $\le 2$, and $\widehat{D}$ is strictly bimodal and single-sink ($t_0$).
   *(This works in $\mathsf{L}$ since the cyclic adjacency lists of $D$ give explicit index positions for each tree node.)*
4. Treating generalized $\mathrm{CONST}_c$ nodes temporarily as $\mathrm{NO\text{-}OP}$ nodes (preserving their exact locations as vertices), apply Limaye–Mahajan–Sarma [2009, *Comput. Complex.* 18(3):377–412] **Lemma 4.3** (in $\mathsf{L}(\mathsf{PDLP}) \subseteq \mathsf{NL} \subseteq \mathsf{AC}^1$, noting $\widehat{D}$ has a single-sink one-input-face embedding) to obtain an equivalent stratified cylindrical circuit $D'$, and then **Lemma 4.1** (in $\mathsf{L}$) to obtain an equivalent stratified upward planar circuit $D''$ (both preserving fan-in $\le 2$, fan-out $\le 2$, and preserving every $\mathrm{CONST}_c$ node in every copy).
5. Restore the $\mathrm{CONST}_c$ labels in $D''$ and delete all incoming edges of every $\mathrm{CONST}_c$ node in $\mathsf{L}$ (leaving them as constant sources $0$ or $1$ at intermediate layers; note their values are unchanged in every copy of Lemma 4.1, and any $\mathrm{NO\text{-}OP}(x)$ gate can be written as $\mathrm{AND}(x, 1)$ with a fresh adjacent $1$-source, preserving upward planarity and layering).
6. The resulting circuit $D'''$ is a **layered upward planar** monotone circuit (non-stratified, with sources possibly at intermediate layers, fan-in $\le 2$, fan-out $\le 2$). By Limaye–Mahajan–Sarma [2009] **Proposition 5.4** (exactly matching their proof of **Theorem 5.7** for focused circuits!), $D'''$ evaluates in $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$. $\square$

*(Remark on complexity inclusion: $\mathsf{AC}^1(\mathsf{LogDCFL})$ allows $O(\log n)$ sequential layers of `LogDCFL` ($\subseteq \mathsf{NC}^2$, bounded-fan-in depth $O(\log^2 n)$) oracle gates, yielding bounded-fan-in depth $O(\log n) \cdot O(\log^2 n) = O(\log^3 n) = \mathsf{NC}^3$; indeed $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{AC}^1(\mathsf{LogCFL}) = \mathsf{SAC}^2 \subseteq \mathsf{NC}^3$.)*

---

## Section 3: Self-Contained $O(\log n)$-Round Proof for Arbitrary Non-Bimodal `RLFMIS`

To compute $\mathrm{val}(t)$ for every $t \in V(G)$ (and hence output the full `LFMIS` $I$), run the following algorithm **in parallel** for each target $t \in V(G)$.

### State and Invariant (at the start of round $q \ge 0$)

We maintain a connected plane monotone DAG $C$ with combinatorial embedding $\mathcal{E}$, containing $t$, such that:
1. Every vertex of $C$ can reach $t$ (so $t$ is the unique sink of $C$, and every face of $\mathcal{E}$ is homeomorphic to an open disk).
2. Every source $s \in S(C)$ (in-degree $0$) carries its exact value $\mathrm{val}(s) \in \{0, 1\}$ from the original DAG, and every non-source vertex preserves its exact gate type ($\mathrm{AND}$ or $\mathrm{OR}$) and exact value $\mathrm{val}(v)$ from the original DAG.
3. Every source $s \in S(C)$ is **owned** by one face $\mathrm{owner}(s)$ of $\mathcal{E}$ incident to $s$. Let $F_{\mathrm{in}} = \{\mathrm{owner}(s) : s \in S(C)\}$ and $k := |F_{\mathrm{in}}|$.

Initially ($q = 0$): restrict the original DAG to the ancestors of $t$ (plus $t$) in $\mathsf{NL}$, inherit $\mathcal{E}$ in $\mathsf{L}$, and assign each source $s$ in $\mathsf{L}$ to the smallest-ID face of $\mathcal{E}$ incident to $s$. Note $|V(C)| \le n$ and $k \le n$.

### Base Cases

- If $t \in S(C)$, output $\mathrm{val}(t)$ and halt.
- If $k = 1$, $C$ is a single-sink one-input-face plane monotone DAG; evaluate $\mathrm{val}(t)$ in $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$ by **Corollary 3** and halt.

### One Round ($k \ge 2$)

1. **Compute extreme evaluations and $K_f$ for all $f \in F_{\mathrm{in}}$ in parallel.**
   For each $f \in F_{\mathrm{in}}$, let $S_f := \{s \in S(C) : \mathrm{owner}(s) = f\}$, and let
   $$C_f := \{v \in V(C) : \exists s \in S_f,\; s \leadsto_C v\}$$
   (computed in $\mathsf{NL}$). Note that every vertex $u \in C_f \setminus S_f$ has at least one incoming edge from a vertex in $C_f$ (since $C_f$ is closed under reachable successors from $S_f$). Let $E_{\mathrm{ext}}(f) := \{(z, u) \in E(C) : z \notin C_f,\, u \in C_f\}$ be the external incoming edges entering $C_f$ (including edges from sources $s' \notin S_f$, even if $s'$ happens to lie on $\partial f$).

   For every $v \in C_f$ in parallel, define two single-sink one-input-face subcircuits with generalized constants:
   - $C'_{f, v}(0)$: take the subgraph of $C[C_f]$ induced by vertices reaching $v$ in $C[C_f]$; for every $u$ with an external edge $(z, u) \in E_{\mathrm{ext}}(f)$, if $u$ is $\mathrm{AND}$, relabel $u$ as $\mathrm{CONST}_0$ (retaining its incoming edges from $C_f$); if $u$ is $\mathrm{OR}$, leave its label as $\mathrm{OR}$ (equivalent to setting external edges to $0$).
   - $C'_{f, v}(1)$: symmetrically, if $u$ is $\mathrm{OR}$, relabel $u$ as $\mathrm{CONST}_1$ (retaining its incoming edges from $C_f$); if $u$ is $\mathrm{AND}$, leave its label as $\mathrm{AND}$ (equivalent to setting external edges to $1$).

   Both inherit their planar embeddings from $\mathcal{E}$, have unique sink $v$, have all sources contained in $S_f \subseteq \partial f$, and every generalized $\mathrm{CONST}_c$ node has in-degree $\ge 1$. Evaluate $\mathrm{low}_f(v) := \mathrm{val}(C'_{f, v}(0))$ and $\mathrm{high}_f(v) := \mathrm{val}(C'_{f, v}(1))$ in $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$ by **Corollary 3**.

   Define
   $$K_f := \{v \in C_f : \mathrm{high}_f(v) = 0 \lor \mathrm{low}_f(v) = 1\}, \qquad K := \bigcup_{f \in F_{\mathrm{in}}} K_f.$$
   *(By monotonicity, since every external edge takes a value in $\{0, 1\}$, we have $\mathrm{low}_f(v) \le \mathrm{val}(v) \le \mathrm{high}_f(v)$ for all $v \in C_f$. Hence $\mathrm{high}_f(v) = 0 \implies \mathrm{val}(v) = 0$ and $\mathrm{low}_f(v) = 1 \implies \mathrm{val}(v) = 1$. Also clearly $S_f \subseteq K_f$.)*
   If $t \in K$, output $\mathrm{val}(t)$ (from $\mathrm{high}_f(t) = 0$ or $\mathrm{low}_f(t) = 1$) and halt.

2. **Merge overlapping $K_f$'s.**
   Construct the auxiliary graph on $F_{\mathrm{in}}$ with an edge $\{f_1, f_2\}$ whenever $K_{f_1} \cap K_{f_2} \ne \emptyset$. Compute its connected components $\mathcal{C}_1, \dots, \mathcal{C}_r$ (partitioning $F_{\mathrm{in}}$) in $\mathsf{NL}$, and set $K^{(j)} := \bigcup_{f \in \mathcal{C}_j} K_f$ for $j = 1, \dots, r$. Note $K^{(1)}, \dots, K^{(r)}$ are pairwise vertex-disjoint.

3. **Delete $K$ and identify surviving sources $W_{\mathrm{live}}$.**
   Form $C_{\mathrm{mid}} := C \setminus K$ (deleting $K$ and all incident edges). Let $C'$ be the subgraph of $C_{\mathrm{mid}}$ induced by all vertices that can reach $t$ in $C_{\mathrm{mid}}$ (computed in $\mathsf{NL}$). Let $W_{\mathrm{live}}$ be the set of sources of $C'$ (vertices of in-degree $0$ in $C'$). If $t \in W_{\mathrm{live}}$, compute $\mathrm{val}(t)$ ($1$ if $t$ was $\mathrm{AND}$, $0$ if $t$ was $\mathrm{OR}$) and halt.
   For each $w \in W_{\mathrm{live}}$, let $J(w) := \{j \in \{1, \dots, r\} : \exists u \in K^{(j)},\, (u, w) \in E(C)\}$.

4. **Contract singletons into a simple planar graph $H$ and delete an independent set of faces.**
   Let $S_1 := \{j : |\mathcal{C}_j| = 1\}$ (singletons, $r_1 := |S_1|$) and $S_{\ge 2} := \{j : |\mathcal{C}_j| \ge 2\}$ ($r_{\ge 2} := |S_{\ge 2}|$).
   Let $W_1 := \{w \in W_{\mathrm{live}} : J(w) \subseteq S_1\}$.
   Construct the simple graph $H = (S_1, E_H)$ by picking, for each $w \in W_1$, its two smallest-index elements $a_w < b_w$ in $J(w)$ (which exist since $|J(w)| \ge 2$ by Lemma 4, Corollary 2) and setting $E_H := \{\{a_w, b_w\} : w \in W_1\}$ (deduplicating parallel pairs, computed in $\mathsf{AC}^0$).
   Let $U := \{j \in S_1 : \deg_H(j) \le 6\}$. Compute a maximal independent set $I \subseteq U$ of the induced subgraph $H[U]$ in deterministic $\mathsf{NC}^2$ (Luby, *SIAM J. Comput.* 15(4):1036–1053, 1986; or deterministic $\mathsf{NC}^3$/$\mathsf{NC}^4$ EREW via Goldberg–Spencer, *SIAM J. Discrete Math.* 2(3):322–328, 1989 / *SIAM J. Comput.* 18(3):419–427, 1989).

5. **Assign ownership for round $q + 1$.**
   - For each $w \in W_{\mathrm{live}} \setminus W_1$, assign $g(w)$ to the smallest index in $J(w) \cap S_{\ge 2}$.
   - For each $w \in W_1$, since $I$ is independent in $H$, at least one of $\{a_w, b_w\}$ lies outside $I$; assign $g(w)$ to the smallest element of $\{a_w, b_w\} \setminus I$.
   Compute the induced combinatorial embedding $\mathcal{E}'$ of $C'$ (deleting removed darts from cyclic lists of $\mathcal{E}$ in $\mathsf{L}$) and its face IDs (tracing dart cycles via Reingold [2005] in $\mathsf{L}$). For each group $j \in \{1, \dots, r\} \setminus I$ with at least one assigned source, all sources with $g(w) = j$ lie on a single face $f'(j)$ of $\mathcal{E}'$ (proved in Lemma 6 below); set $\mathrm{owner}'(w) := f'(j)$ (smallest face ID containing all sources of group $j$, found in $\mathsf{AC}^0$/$\mathsf{L}$). Set $C \leftarrow C'$, $\mathcal{E} \leftarrow \mathcal{E}'$, and repeat.

---

## Section 4: Proof of Correctness, Shrink Guarantee, and $\mathsf{NC}^4$ Bound

**Lemma 4 (No Killing Edges Leave $K_f$).** *For every $f \in F_{\mathrm{in}}$ and every edge $(u, w) \in E(C)$ with $u \in K_f$ and $w \notin K_f$, either ($w$ is $\mathrm{AND}$ and $\mathrm{val}(u) = 1$) or ($w$ is $\mathrm{OR}$ and $\mathrm{val}(u) = 0$).*

*Proof.* Since $u \in K_f \subseteq C_f$ and $(u, w) \in E(C)$, we have $w \in C_f$. If $w$ is $\mathrm{AND}$ and $\mathrm{val}(u) = 0$, then $\mathrm{high}_f(u) = 0$ (since $u \in K_f$ implies $\mathrm{low}_f(u) = \mathrm{high}_f(u) = \mathrm{val}(u) = 0$). In $C'_{f, w}(1)$, external edges only turn $\mathrm{OR}$ gates into $\mathrm{CONST}_1$, never $\mathrm{AND}$ gates, so $w$ remains an $\mathrm{AND}$ gate receiving input $0$ from $u \in C_f$; hence $\mathrm{high}_f(w) = 0$ and $w \in K_f$, contradiction. Dually, if $w$ is $\mathrm{OR}$ and $\mathrm{val}(u) = 1$, then $\mathrm{low}_f(u) = 1$, $w$ remains an $\mathrm{OR}$ gate in $C'_{f, w}(0)$, so $\mathrm{low}_f(w) = 1$ and $w \in K_f$, contradiction. $\square$

*Corollaries:*
1. **Exact preservation of $C'$:** Because any predecessor in $C_{\mathrm{mid}}$ of a vertex in $C'$ also reaches $t$ in $C_{\mathrm{mid}}$ and therefore belongs to $C'$, every surviving non-source vertex $v \in V(C') \setminus W_{\mathrm{live}}$ loses only non-killing incoming edges (from $K$), so its gate function on its remaining inputs equals $\mathrm{val}(v)$. Every surviving source $w \in W_{\mathrm{live}}$ lost *all* its incoming edges, all from $K$ and all non-killing, so $\mathrm{val}(w) = 1$ if $w$ was $\mathrm{AND}$ and $\mathrm{val}(w) = 0$ if $w$ was $\mathrm{OR}$.
2. **$|J(w)| \ge 2$ for every $w \in W_1$:** For any $w \in W_{\mathrm{live}}$, all predecessors of $w$ in $C$ lie in $K$ and are non-killing. If all predecessors of $w$ belonged to a single $K_f$, then $w \in C_f$ would have *no* external incoming edges ($E_{\mathrm{ext}}(f)$ contains no edge into $w$), so in both $C'_{f, w}(0)$ and $C'_{f, w}(1)$ all inputs of $w$ equal $1$ (if $\mathrm{AND}$) or $0$ (if $\mathrm{OR}$), forcing $\mathrm{low}_f(w) = \mathrm{high}_f(w)$ and hence $w \in K_f \subseteq K$, contradiction. Thus $w$ has predecessors in at least two distinct $K_{f_1}, K_{f_2}$ ($f_1 \ne f_2$). If $w \in W_1$, every component touching $w$ is a singleton $|\mathcal{C}_j| = 1$, so $f_1, f_2$ lie in *distinct* singletons, giving $|J(w)| \ge 2$.

**Lemma 5 (Witness Connectedness of $K_f$).** *For every $f \in F_{\mathrm{in}}$ and every $v \in K_f$, there is a directed path from some source $s \in S_f$ to $v$ consisting wholly of vertices in $K_f$.*

*Proof.* By induction on topological order in $C[C_f]$. If $v \in S_f$, the trivial path suffices. Otherwise $v \in C_f \setminus S_f$ has at least one incoming edge from $C_f$.
- If $\mathrm{high}_f(v) = 0$, then in $C'_{f, v}(1)$ the gate $v$ evaluates to $0$, so $v$ is not a $\mathrm{CONST}_1$ gate. If $v$ is $\mathrm{AND}$, some predecessor $u \in C_f$ evaluates to $0$ in $C'_{f, v}(1)$ (hence $\mathrm{high}_f(u) = 0$, so $u \in K_f$); if $v$ is $\mathrm{OR}$, every predecessor $u \in C_f$ evaluates to $0$ in $C'_{f, v}(1)$ (at least one exists, and all lie in $K_f$).
- Dually, if $\mathrm{low}_f(v) = 1$, then in $C'_{f, v}(0)$ the gate $v$ is not a $\mathrm{CONST}_0$ gate, and some predecessor $u \in C_f$ (if $\mathrm{OR}$) or every predecessor $u \in C_f$ (if $\mathrm{AND}$) has $\mathrm{low}_f(u) = 1$, hence $u \in K_f$.
By the induction hypothesis, $u$ is reachable from $S_f$ inside $K_f$; appending $(u, v)$ yields the desired path to $v$. $\square$

**Lemma 6 (Unique-Face Property and Planarity of $H$).** *In the sphere $S^2$ carrying embedding $\mathcal{E}$:*
1. *For every $j \in \{1, \dots, r\}$, all vertices $w \in W_{\mathrm{live}}$ with $j \in J(w)$ lie on the boundary of a single face $R_j$ of $C'$.*
2. *The simple graph $H = (S_1, E_H)$ is planar.*

*Proof.* Since $C$ is connected, every face $f \in F_{\mathrm{in}}$ of $\mathcal{E}$ is homeomorphic to an open disk. Form the augmented plane graph $C^*$ by placing one virtual vertex $p_f$ inside each open face $f \in F_{\mathrm{in}}$ and drawing pairwise non-crossing radial edges inside $f$ from $p_f$ to one corner of each source $s \in S_f$ on $\partial f$. Set $M_j := \{p_f : f \in \mathcal{C}_j\} \cup K^{(j)}$.
By Lemma 5, each $K_f$ is connected to $p_f$ inside $C^*[\{p_f\} \cup K_f]$; since $\mathcal{C}_j$ is connected under overlapping $K_f$'s, each subgraph $C^*[M_j]$ is **connected**. Moreover, by definition of $\mathcal{C}_1, \dots, \mathcal{C}_r$, the sets $M_1, \dots, M_r$ are pairwise vertex-disjoint.

1. For each $j$, the union of $C^*[M_j]$ (as a subset of $S^2$) and all open edges $(u, w) \in E(C)$ with $u \in K^{(j)}$ and $w \in W_{\mathrm{live}}$ is a **connected** subset of $S^2 \setminus C'$, because $C' \subseteq C \setminus K$ contains no vertex of $M_j$ and no open edge leaving $K$. Hence this union is contained in a **unique** connected component (face $R_j$) of $S^2 \setminus C'$. Every $w \in W_{\mathrm{live}}$ with $j \in J(w)$ is an endpoint of one of these open edges, so $w$ lies in $\overline{R_j} \cap C' = \partial R_j$.
2. For each edge $e = \{a, b\} \in E_H$ (with $a < b$ in $S_1$), pick one witness vertex $w_e \in W_1$ with $\{a_w, b_w\} = \{a, b\}$ (so the $w_e$'s are pairwise distinct for distinct edges $e \in E_H$), and pick one edge $(u_{e,a}, w_e)$ with $u_{e,a} \in K^{(a)}$ and one edge $(u_{e,b}, w_e)$ with $u_{e,b} \in K^{(b)}$. In the planar graph $C^*$, take the subgraph consisting of $\bigcup_{j \in S_1} C^*[M_j]$ together with all chosen paths $u_{e,a} - w_e - u_{e,b}$ ($e \in E_H$). Contract each pairwise-disjoint connected subgraph $C^*[M_j]$ ($j \in S_1$) to a single vertex $q_j$, and suppress each degree-2 vertex $w_e$ to an edge $\{q_a, q_b\}$. The result is exactly $H$, exhibited as a **minor** of the planar graph $C^*$; therefore $H$ is planar. $\square$

**Lemma 7 (Constant-Factor Face Reduction).** *If the algorithm does not halt during a round with $k \ge 2$ input faces, then the new number of input faces $k' := |F'_{\mathrm{in}}|$ satisfies*
$$k' \le \frac{48}{49}\, k.$$

*Proof.* First, since $\mathcal{C}_1, \dots, \mathcal{C}_r$ partition $F_{\mathrm{in}}$, we have $r_1 + 2 r_{\ge 2} \le k$ and $r = r_1 + r_{\ge 2}$.
Because $H = (S_1, E_H)$ is a simple planar graph on $r_1$ vertices, Euler's formula gives $|E_H| \le 3 r_1 - 6$ for $r_1 \ge 3$ (and $\deg_H(j) \le 1 \le 6$ for $r_1 \le 2$), so $\sum_{j \in S_1} \deg_H(j) < 6 r_1$ (for $r_1 \ge 1$). Hence
$$7(r_1 - |U|) \le \sum_{j \in S_1 \setminus U} \deg_H(j) < 6 r_1 \implies |U| \ge \frac{r_1}{7}$$
(which also holds trivially for $r_1 = 0$). Since $I$ is a maximal independent set of $H[U]$ and every vertex in $I$ has degree at most $6$ in $H[U]$, each vertex of $I$ dominates at most $7$ vertices of $U$ (itself plus at most $6$ neighbors), so $|U| \le 7 |I|$ and therefore $|I| \ge |U| / 7 \ge r_1 / 49$.

In Step 5, every surviving source $w \in W_{\mathrm{live}}$ is assigned to some group $j \in \{1, \dots, r\} \setminus I$, and by Lemma 6(1) all sources sharing a group ID $j$ belong to a single face $f'(j)$ of $\mathcal{E}'$. Therefore (even before accounting for possible further merging of distinct groups into the same face of $\mathcal{E}'$),
$$k' = |F'_{\mathrm{in}}| \le r - |I| \le r_1 + r_{\ge 2} - \frac{r_1}{49} = \frac{48}{49} r_1 + r_{\ge 2} \le \frac{48}{49}(r_1 + 2 r_{\ge 2}) \le \frac{48}{49}\, k. \quad \square$$

*Proof of Theorem 1.* By Lemma 7, after at most $\lfloor \log_{49/48}(n) \rfloor + 1 = O(\log n)$ rounds, either $t$ is evaluated directly or $k = 1$, which is resolved in one final call to **Corollary 3**. Every round runs with polynomially many processors and depth $O(\log^3 n)$:
- Reachability / connected components / ancestor restriction: $\mathsf{NL} \subseteq \mathsf{NC}^2$.
- Parallel calls to **Corollary 3** (at most $2 n^2$ calls per round): $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$.
- Construction of $H$, extraction of $U$, and ownership assignment: $\mathsf{L} \subseteq \mathsf{NC}^2$ (with face-ID tracing in $\mathsf{L}$ via Reingold [2005]).
- Maximal independent set $I$ of $H[U]$ (maximum degree $\Delta \le 6$): deterministic $\mathsf{NC}^2$ (Luby [1986], *SIAM J. Comput.* 15(4):1036–1053; or deterministic $\mathsf{NC}^3$ EREW via Goldberg–Spencer [1989], *SIAM J. Discrete Math.* 2(3):322–328, or deterministic $\mathsf{NC}^4$ EREW via *SIAM J. Comput.* 18(3):419–427).

Running all $n$ targets $t \in V(G)$ in parallel yields the entire `LFMIS` $I$ in deterministic $\mathsf{NC}^4 \subseteq \mathsf{NC}$. $\square$

---

## Section 5: Proof of Theorem 2 ($\Delta(G) \le 5 \implies \mathsf{RLFMIS} \in \mathsf{SAC}^2$)

If every vertex $v$ in the DAG $C$ from Section 1 has at most $2$ incoming blocks and at most $2$ outgoing blocks (at most $4$ transitions) in $\mathcal{E}$ — which holds automatically whenever $\Delta(G) \le 5$, since any cyclic binary string of length $\le 5$ has at most $4$ transitions — then in $\mathsf{L}$ we replace each vertex $v$ locally by a strictly bimodal, fan-in-$\le 2$, fan-out-$\le 2$ planar gadget:
- If $v$ is bimodal (at most $2$ transitions, blocks $(I_1, O_1)$): collapse $I_1$ by a planar binary `op`-tree and expand $O_1$ by a planar binary $\mathrm{NO\text{-}OP}$ fan-out tree.
- If $v$ has $4$ transitions (blocks $(I_1, O_1, I_2, O_2)$ in cyclic order, `op` $\in \{\mathrm{AND}, \mathrm{OR}\}$): collapse $I_1$ and $I_2$ by planar binary `op`-trees into wires $y_1, y_2$ (inserting a $\mathrm{NO\text{-}OP}$ gate $y_1$, resp. $y_2$, inside the disk when $|I_1| = 1$, resp. $|I_2| = 1$, so fan-out stays $\le 2$ everywhere!); insert the 4-cycle gadget with two `op`-gates $v_E, v_W$, each receiving $(y_1, y_2)$ in planar order (around the disk boundary $[y_1, O_1, y_2, O_2]$: $y_1 \to v_E \leftarrow y_2$ and $y_1 \to v_W \leftarrow y_2$, strictly non-crossing with $v_E$ facing $O_1$ and $v_W$ facing $O_2$, both strictly bimodal with fan-in $2$ and fan-out $1$!); expand $v_E$ to $O_1$ and $v_W$ to $O_2$ by planar binary $\mathrm{NO\text{-}OP}$ fan-out trees.

Both $v_E$ and $v_W$ compute $\mathrm{op}(y_1, y_2) = \mathrm{val}(v)$, preserving planarity, monotonicity, and all values identically (with size $O(|V| + |E|)$). Applying Limaye–Mahajan–Sarma [2009] **Theorem 5.8** (`MPCVP` $\in \mathsf{SAC}^2 = \mathsf{AC}^1(\mathsf{LogCFL}) \subseteq \mathsf{NC}^3$) decides $v \in I$ in $\mathsf{SAC}^2$ (and running in parallel for all $n$ vertices outputs the full set $I$ in $\mathsf{FSAC}^2$). $\square$

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/ghr95-b17-rlfmis-planar-bipartite/verify.py` (zero-float). It checks:
1. Exact `RLFMIS` $\leftrightarrow$ non-bimodal `MPCVP` equivalence on 40 random planar bipartite graphs (degrees up to 8–10, all 40 containing non-bimodal vertices) plus an explicit $k = 3$ (6 transitions, degree 6) planar bipartite wheel.
2. Every single invariant of Section 3–4 at every round across **124** DAGs (including adversarial concentric rings, ladder, and 2-gate/random checkerboards up to 349 vertices / 576 edges): strict bimodality of every $C'_{f, v}(0)$ and $C'_{f, v}(1)$, non-empty in-degree of every generalized $\mathrm{CONST}_c$ gate, witness connectedness of every $K_f$, zero killing edges leaving $K_f$, exact non-singleton/singleton partition, planarity of $H$, $|U| \ge r_1 / 7$, $|I| \ge |U| / 7$, unique-face ownership, exact shrink bound $49 k' \le 48 k$, and exact output agreement with sequential `RLFMIS`.
3. Planarity (via rigid wheel collar), bimodality, fan-in/fan-out $\le 2$, and exact truth tables of the Theorem 2 4-cycle bimodalization gadget.
