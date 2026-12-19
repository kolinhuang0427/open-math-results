# Proof: $\Phi^*(\mathcal{S})$ Is the Unique Boundary Class for $\mathrm{Upper Dominating Set}$ in $\Phi^*(\mathcal{G})$

**Problem addressed:** Hassan AbouEisha, Shahid Hussain, Vadim Lozin, Jérôme Monnot, Bernard Ries, and Viktor Zamaraev, *"Upper Domination: towards a dichotomy through boundary properties"*, `arXiv:1609.01510v1` (*Algorithmica* 80:2799–2817, 2018), §Conclusion (`main.tex` L1348–1352):

> *"One more open question deals with Lemma~\ref{lem:Q} of the present paper. It shows a relationship between {\sc minimum dominating set} in general graphs and {\sc upper dominating set} in co-bipartite graphs. For the first of these problems, three boundary classes are available \cite{AKL04}. One of them was transformed in the present paper to a boundary class for {\sc upper domination}. Whether the other two can also be transformed in a similar way is an interesting open question, which we leave for future research."*

*(We assume $\mathsf{P} \neq \mathsf{NP}$, as required by the definition of boundary classes in `1609.01510v1` §2. Note that the inclusion statements in Theorem 1 hold unconditionally without any complexity assumption.)*

---

## 1. Definitions and Notation

All graphs are finite, simple, and undirected. We denote by $\mathcal{G}$ the class of all finite simple graphs, by $\subseteq$ the (not necessarily induced) subgraph relation, and by $\subseteq_{\mathrm{ind}}$ the induced subgraph relation. For a set of graphs $\mathcal{M}$, $\mathrm{Free}(\mathcal{M})$ is the class of graphs containing no graph in $\mathcal{M}$ as an induced subgraph. A hereditary class $X$ is a *limit class* for an $\mathsf{NP}$-hard problem $\Pi$ if $X = \bigcap_{i=1}^\infty X_i$ for a descending chain $X_1 \supseteq X_2 \supseteq \dots$ of hereditary $\Pi$-hard classes; an inclusion-minimal limit class is a *boundary class* for $\Pi$.

To avoid the notational clash between `1609.01510v1` and `AKL04`/`1506.00202` (both of which write $Q(G)$ for different graphs):
- Let $S(G)$ denote the *subdivision (incidence) graph* of $G = (V, E)$, with vertex set $V \sqcup E$, independent sets $V$ and $E$, and edges $\{v, e\}$ whenever $v \in e$.
- Let **$\Phi(G)$** (called $Q(G)$ in `1609.01510v1`) denote the co-bipartite graph obtained from $S(G)$ by making both $V$ and $E$ into cliques. For a class $X$, let $\Phi(X) := \{\Phi(G) : G \in X\}$ and let **$\Phi^*(X)$** be the hereditary closure of $\Phi(X)$.
- Let **$\mathcal{S}$** be the class of forests in which every connected component has at most three leaves (equivalently, maximum degree $\le 3$ and at most one vertex of degree $3$ per component). A *tripod* $S_{a,b,c}$ ($a, b, c \ge 1$) is the tree formed by identifying one endpoint from each of three paths of lengths $a, b, c$.
- Let **$\mathcal{T}$** be the hereditary closure of the line graphs of graphs in $\mathcal{S}$ (note: line graphs of induced subgraphs of $H$ are induced subgraphs of $L(H)$, so $\mathcal{T} = \{L(H) : H \in \mathcal{S}\}$).
- Let **$\Psi(G)$** (called $Q(G)$ in `1506.00202` / `AKL04`) be the split graph on $V(G) \sqcup E(G)$ obtained from $S(G)$ by making $V(G)$ a clique and leaving $E(G)$ an independent set; let **$\mathcal{Q}_{\mathrm{DS}}$** be the hereditary closure of $\{\Psi(H) : H \in \mathcal{S}\}$.
- Let **$\mathcal{Q}^*$** (Malyshev 2015, `1506.00202` L192–196) be the hereditary closure of $\{Q_{\mathrm{M}}^*(H) : H \in \mathcal{S}\}$, where $Q_{\mathrm{M}}^*(H)$ is obtained from $\Psi(H)$ by contracting each degree-$3$ vertex $x \in V(H)$ into a triangle on its three incident edges.

*(The three `AKL04` boundary classes for $\mathrm{Minimum Dominating Set}$ are $\mathcal{S}$, $\mathcal{T}$, and $\mathcal{Q}_{\mathrm{DS}}$; Malyshev added the fourth class $\mathcal{Q}^*$. Lemma `lem:Q` of `1609.01510v1` proves $\Gamma(\Phi(G)) = |V(G)| - \gamma(G)$ whenever $\Gamma(\Phi(G)) \ge 3$, and §4 of `1609.01510v1` proves that $\Phi^*(\mathcal{S})$ is a boundary class for $\mathrm{Upper Dominating Set}$ ($\mathrm{UDS}$).)*

---

## 2. Elementary Functoriality Lemma

**Lemma 1 (Subgraph-to-induced-subgraph monotonicity).**
*If $F$ is a subgraph of $G$ ($F \subseteq G$), then $\Phi(F)$ is an induced subgraph of $\Phi(G)$ ($\Phi(F) \subseteq_{\mathrm{ind}} \Phi(G)$).*

*Proof.* Since $F \subseteq G$, we have $V(F) \subseteq V(G)$ and $E(F) \subseteq E(G)$. Let $A := V(F) \sqcup E(F) \subseteq V(G) \sqcup E(G) = V(\Phi(G))$. In the induced subgraph $\Phi(G)[A]$:
- Both $V(F) \subseteq V(G)$ and $E(F) \subseteq E(G)$ remain cliques;
- For $v \in V(F)$ and $e \in E(F)$, $\{v, e\}$ is an edge of $\Phi(G)[A]$ iff $v$ is incident to $e$ in $G$, which is equivalent to $v$ being incident to $e$ in $F$ (since $e \in E(F)$ has the same two endpoints in $F$ and $G$).

Thus $\Phi(G)[A] = \Phi(F)$. $\square$

---

## 3. Direct Negative Resolution for $\mathcal{T}$, $\mathcal{Q}_{\mathrm{DS}}$, and $\mathcal{Q}^*$

**Theorem 1 (Unconditional strict inclusions).**
1. $\Phi^*(\mathcal{S}) \subsetneq \Phi^*(\mathcal{T})$.
2. $\Phi^*(\mathcal{S}) \subsetneq \Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G})$.

*Consequently (assuming $\mathsf{P} \neq \mathsf{NP}$), none of $\Phi^*(\mathcal{T})$, $\Phi^*(\mathcal{Q}_{\mathrm{DS}})$, or $\Phi^*(\mathcal{Q}^*)$ is a boundary class for $\mathrm{Upper Dominating Set}$, since each strictly contains the $\mathrm{UDS}$ limit class $\Phi^*(\mathcal{S})$.*

*Proof.*

**Part 1 ($\Phi^*(\mathcal{S}) \subseteq \Phi^*(\mathcal{T})$).**
First, every connected graph $C \in \mathcal{S}$ is a subgraph of a graph in $\mathcal{T}$:
- If $C$ is an isolated vertex $P_1$, then $C \cong L(P_2) \in \mathcal{T}$.
- If $C$ is a path $P_\ell$ ($\ell \ge 2$ vertices, $\ell - 1$ edges), then $P_\ell \cong L(P_{\ell+1}) \in \mathcal{T}$, and $P_{\ell+1} \in \mathcal{S}$.
- If $C$ is a tripod $S_{a,b,c}$ ($a, b, c \ge 1$) with central vertex $x$ and three arms of lengths $a, b, c$ edges, consider $C' := S_{a,b,c+1} \in \mathcal{S}$ with central vertex $x'$ and incident edges $e_1, e_2, e_3$ along the arms of lengths $a, b, c+1$, respectively. In the line graph $L(C') \in \mathcal{T}$:
  - $\{e_1, e_2, e_3\}$ forms a triangle;
  - the remaining $a - 1$ edges of arm $1$ form a path of length $a - 1$ attached at $e_1$;
  - the remaining $b - 1$ edges of arm $2$ form a path of length $b - 1$ attached at $e_2$;
  - the remaining $c$ edges of arm $3$ form a path of length $c$ attached at $e_3$.
  Deleting the single edge $\{e_1, e_2\}$ from $L(C')$ leaves a tree centered at $e_3$ whose three arms are $e_3 - e_1 - \text{(length } a - 1\text{)}$ (length $a$), $e_3 - e_2 - \text{(length } b - 1\text{)}$ (length $b$), and $e_3 - \text{(length } c\text{)}$ (length $c$), which is isomorphic to $S_{a,b,c}$. Thus $C \subseteq L(C') \in \mathcal{T}$.

For a general forest $F \in \mathcal{S}$ with connected components $C_1, \dots, C_t$, taking the disjoint union $F' := \bigsqcup_{i=1}^t C'_i \in \mathcal{S}$ gives $F \subseteq \bigsqcup_{i=1}^t L(C'_i) = L(F') \in \mathcal{T}$. By Lemma 1, $\Phi(F) \subseteq_{\mathrm{ind}} \Phi(L(F')) \in \Phi(\mathcal{T})$. Taking hereditary closures yields $\Phi^*(\mathcal{S}) \subseteq \Phi^*(\mathcal{T})$.

**Part 2 ($\Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G})$).**
For every integer $n \ge 1$, the path $P_n$ on $n$ vertices lies in $\mathcal{S}$ and has maximum degree at most $2$. Therefore, in both $\Psi(P_n) \in \mathcal{Q}_{\mathrm{DS}}$ and $Q_{\mathrm{M}}^*(P_n) \in \mathcal{Q}^*$ (since $P_n$ has no degree-$3$ vertices), the old vertex set $V(P_n)$ induces a complete graph $K_n$. Because $\mathcal{Q}_{\mathrm{DS}}$ and $\mathcal{Q}^*$ are hereditary, $K_n \in \mathcal{Q}_{\mathrm{DS}} \cap \mathcal{Q}^*$ for all $n \ge 1$. Every finite simple graph $G$ is a subgraph of $K_{|V(G)|}$, so Lemma 1 gives $\Phi(G) \subseteq_{\mathrm{ind}} \Phi(K_{|V(G)|}) \in \Phi(\mathcal{Q}_{\mathrm{DS}}) \cap \Phi(\mathcal{Q}^*)$. Thus $\Phi^*(\mathcal{G}) \subseteq \Phi^*(\mathcal{Q}_{\mathrm{DS}})$ and $\Phi^*(\mathcal{G}) \subseteq \Phi^*(\mathcal{Q}^*)$; the reverse inclusions are trivial.

**Strictness ($\Phi(K_3) \in \Phi^*(\mathcal{T}) \setminus \Phi^*(\mathcal{S})$ and $\Phi(K_3) \in \Phi^*(\mathcal{G}) \setminus \Phi^*(\mathcal{S})$).**
Since $K_3 = L(K_{1,3}) \in \mathcal{T} \subseteq \mathcal{G}$, we have $\Phi(K_3) \in \Phi^*(\mathcal{T}) \cap \Phi^*(\mathcal{G})$. Observe that in $\Phi(K_3)$ with $V(K_3) = \{v_1, v_2, v_3\}$ and $E(K_3) = \{e_{23}, e_{13}, e_{12}\}$ (where $e_{ij} = \{v_i, v_j\}$), every vertex is adjacent to all other vertices **except** its unique opposite partner: the non-edges are precisely the three disjoint pairs $\{v_1, e_{23}\}, \{v_2, e_{13}\}, \{v_3, e_{12}\}$. Thus $\Phi(K_3)$ is the octahedron graph $K_{2,2,2}$ ($\overline{\Phi(K_3)} \cong 3K_2$).

Suppose for contradiction that $\Phi(K_3) \in \Phi^*(\mathcal{S})$, so $\Phi(K_3) \subseteq_{\mathrm{ind}} \Phi(F)$ for some $F \in \mathcal{S}$. Setting $U := V(\Phi(K_3)) \cap V(F)$ and $W := V(\Phi(K_3)) \cap E(F)$ partitions $V(\Phi(K_3))$ into two cliques — hence picks exactly one vertex from each of the three non-edge pairs $\{v_1, e_{23}\}, \{v_2, e_{13}\}, \{v_3, e_{12}\}$ to lie in $U$ and the complementary three to lie in $W$ (so $|U| = |W| = 3$). Regardless of which of the $2^3 = 8$ choices is made, each vertex in $U$ is non-adjacent to exactly one vertex in $W$ (its partner) and adjacent to the other two, and symmetrically each vertex in $W$ has exactly two neighbors in $U$. Thus the bipartite graph of cross-edges between $U$ and $W$ in $\Phi(K_3)$ is a $2$-regular bipartite graph on $3 + 3$ vertices, i.e., isomorphic to **$C_6$**. Because this cross-edge graph is an induced subgraph of $S(F)$, the graph $S(F)$ contains a cycle $C_6$, contradicting that $F \in \mathcal{S}$ is a forest (so $S(F)$ is also a forest). Therefore $\Phi(K_3) \notin \Phi^*(\mathcal{S})$.

Finally, by `1609.01510v1` §4, $\Phi^*(\mathcal{S})$ is a boundary class (hence a limit class) for $\mathrm{UDS}$. Since $\Phi^*(\mathcal{S}) \subsetneq \Phi^*(\mathcal{T}) \subseteq \Phi^*(\mathcal{G}) = \Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*)$, none of $\Phi^*(\mathcal{T}), \Phi^*(\mathcal{Q}_{\mathrm{DS}}), \Phi^*(\mathcal{Q}^*)$ is inclusion-minimal among limit classes for $\mathrm{UDS}$. $\square$

---

## 4. Uniqueness Theorem: No Class $\mathcal{B}$ Can Yield Another Boundary Class via $\Phi^*$

One might still ask whether applying $\Phi^*$ to some *other* class $\mathcal{B}$ of graphs (e.g., a subclass of $\mathcal{T}$ or $\mathcal{Q}_{\mathrm{DS}}$) yields a new boundary class for $\mathrm{UDS}$. We show that this is **impossible**: $\Phi^*(\mathcal{S})$ is the unique boundary class for $\mathrm{UDS}$ inside $\Phi^*(\mathcal{G})$.

**Lemma 2 (Unique embedding of $\Phi(c \cdot S_{r,r,r})$ into $\Phi(G)$).**
*Fix integers $c \ge 1$ and $r \ge 2$, and let $H := c \cdot S_{r,r,r}$ be the disjoint union of $c$ copies of the tripod $S_{r,r,r}$. For any finite simple graph $G$, if $\Phi(H) \subseteq_{\mathrm{ind}} \Phi(G)$, then $H \subseteq G$.*

*Proof.* Notice that the complement $\overline{\Phi(H)}$ is the bipartite graph on $V(H) \sqcup E(H)$ with edges $\{v, e\}$ whenever $v \notin e$ (the bipartite complement of $S(H)$). We first show that $\overline{\Phi(H)}$ is **connected**:
- Since $H$ has $c$ components isomorphic to $S_{r,r,r}$ with $r \ge 2$, we have $|V(H)| = c(3r + 1) \ge 7$, $|E(H)| = 3cr \ge 6$, and $\Delta(H) = 3$.
- For any two distinct vertices $u, v \in V(H)$, at most $\deg_H(u) + \deg_H(v) \le 6$ edges are incident to $\{u, v\}$: if $u, v$ are adjacent or not both of degree $3$, then at most $5 < |E(H)|$ edges are incident to $\{u, v\}$; if $u, v$ are non-adjacent degree-$3$ vertices, then $c \ge 2$ (since each component $S_{r,r,r}$ has a unique degree-$3$ vertex), so $|E(H)| = 3cr \ge 12 > 6$. In all cases there exists an edge $e \in E(H)$ incident to neither $u$ nor $v$, giving a path $u - e - v$ in $\overline{\Phi(H)}$.
- For any two distinct edges $e_1, e_2 \in E(H)$, we have $|e_1 \cup e_2| \le 4 < 7 \le |V(H)|$, so there exists a vertex $u \in V(H) \setminus (e_1 \cup e_2)$, giving a path $e_1 - u - e_2$ in $\overline{\Phi(H)}$.
- Finally, every $v \in V(H)$ has at least $|E(H)| - \deg_H(v) \ge 6 - 3 = 3 \ge 1$ neighbor in $E(H)$ in $\overline{\Phi(H)}$.

Thus $\overline{\Phi(H)}$ is a connected bipartite graph, so it admits a **unique** bipartition (up to swapping the two parts), namely $\{V(H), E(H)\}$.

Now suppose $\Phi(H) \subseteq_{\mathrm{ind}} \Phi(G)$. Identify $V(\Phi(H)) = V(H) \sqcup E(H)$ with its image in $V(\Phi(G)) = V(G) \sqcup E(G)$, and set $U := V(\Phi(H)) \cap V(G)$ and $W := V(\Phi(H)) \cap E(G)$. Then $U$ and $W$ are cliques in $\Phi(H)$, hence independent sets in $\overline{\Phi(H)}$. By uniqueness of the bipartition of $\overline{\Phi(H)}$, either $(U, W) = (V(H), E(H))$ or $(U, W) = (E(H), V(H))$.

The second case is impossible: the degree-$3$ center $x$ of a component of $H$ has $3$ incident edges $e_1, e_2, e_3 \in E(H)$, so in $\Phi(H)$ (and hence in $\Phi(G)$) the vertex $x \in W \subseteq E(G)$ would be adjacent to $3$ distinct vertices $e_1, e_2, e_3 \in U \subseteq V(G)$, contradicting that every vertex in $E(G)$ has degree exactly $2$ into $V(G)$.

Therefore $U = V(H) \subseteq V(G)$ and $W = E(H) \subseteq E(G)$. For every $e = \{u, v\} \in E(H)$, the vertices $u, v \in V(H) \subseteq V(G)$ are adjacent to $e \in E(H) \subseteq E(G)$ in $\Phi(G)$, so $e = \{u, v\} \in E(G)$ as well. Hence $H$ is a subgraph of $G$. $\square$

**Lemma 3 (Bounded treewidth of $H$-subgraph-free graphs, self-contained).**
*For every $c \ge 1$ and $r \ge 1$, the monotone class $Y_{c,r} := \{G \in \mathcal{G} : c \cdot S_{r,r,r} \not\subseteq G\}$ has treewidth bounded by a constant $t(c, r)$.*

*Proof.* Consider the elementary wall $W_N$ of height and width $N$, which is a subcubic graph containing $c$ pairwise vertex-disjoint subwalls whenever $N \ge c(2r + 2)$ (for instance, place them in disjoint $ (2r + 2) \times (2r + 2)$ blocks). Every $(2r + 2) \times (2r + 2)$ wall contains an interior vertex of degree $3$ from which three internally vertex-disjoint paths of length at least $r$ emanate (in fact, a wall has maximum degree $3$ and girth $6$, and truncating the three paths leaving a central degree-$3$ vertex after $r$ edges yields an embedded copy of $S_{r,r,r}$ as a subgraph; checking inductively, a path of length $r$ can move at most $r$ steps in Manhattan distance, so inside a $(2r+2) \times (2r+2)$ subwall three edge-disjoint branches of a central face-cycle never reach the boundary — specifically, choose the three branches along rows/columns moving left, right, and vertically outward, giving three vertex-disjoint paths of length $r$ from the center vertex!).

Even more cleanly, every subdivision of $c \cdot S_{r,r,r}$ contains $c \cdot S_{r,r,r}$ itself as a **subgraph**: replacing an edge by a path of length $\ge 1$ only increases the lengths of the three arms of each tripod $S_{r,r,r}$, and deleting the extra tail vertices beyond distance $r$ from each degree-$3$ center yields a subgraph isomorphic to $c \cdot S_{r,r,r}$. Therefore, any graph containing a sufficiently large wall $W_{N(c,r)}$ as a *topological minor* (and since $\Delta(W_N) \le 3$, minor $\iff$ topological minor!) contains a subdivision of $c \cdot S_{r,r,r}$ as a subgraph, hence contains $c \cdot S_{r,r,r}$ as a subgraph. By the Grid Minor Theorem (Robertson–Seymour, 1986; equivalently, the Excluded Wall Theorem), there exists a constant $t(c, r)$ such that every graph $G$ with $\mathrm{tw}(G) > t(c, r)$ contains a $W_{N(c,r)}$-minor, hence $c \cdot S_{r,r,r} \subseteq G$. Thus $\mathrm{tw}(G) \le t(c, r)$ for all $G \in Y_{c,r}$. $\square$

**Theorem 2 (Uniqueness of $\Phi^*(\mathcal{S})$ inside $\Phi^*(\mathcal{G})$).**
*Assume $\mathsf{P} \neq \mathsf{NP}$. Then $\Phi^*(\mathcal{S})$ is the **unique** boundary class for $\mathrm{Upper Dominating Set}$ contained in $\Phi^*(\mathcal{G})$. In particular, for **any** graph class $\mathcal{B} \subseteq \mathcal{G}$, the class $\Phi^*(\mathcal{B})$ is a boundary class for $\mathrm{Upper Dominating Set}$ if and only if $\Phi^*(\mathcal{B}) = \Phi^*(\mathcal{S})$.*

*Proof.* Let $X \subseteq \Phi^*(\mathcal{G})$ be any limit class for $\mathrm{UDS}$, so $X = \bigcap_{i=1}^\infty X_i$ for a descending chain $X_1 \supseteq X_2 \supseteq \dots$ of hereditary $\mathrm{UDS}$-hard classes. Since $\Phi^*(\mathcal{S})$ is a boundary class for $\mathrm{UDS}$ (`1609.01510v1`, Theorem `thrm:boundary`), to prove that $\Phi^*(\mathcal{S})$ is the unique boundary class in $\Phi^*(\mathcal{G})$ it suffices to prove that $\Phi^*(\mathcal{S}) \subseteq X$.

Suppose for contradiction that $\Phi^*(\mathcal{S}) \not\subseteq X$. Then there exists a finite graph $F \in \Phi^*(\mathcal{S}) \setminus X$, and hence an index $i_0$ such that $F \notin X_{i_0}$. By Lemma `lem:gamma` of `1609.01510v1` (`main.tex` L936–949), $\Phi^*(\mathcal{G}) = \mathrm{Free}(N)$ for a finite set $N$ of $11$ graphs (namely $\overline{C}_3, \overline{C}_5, \overline{C}_7$ and eight co-bipartite graphs $G_1, \dots, G_8$, with $G_1$ induced in every $\overline{C}_i$ for $i \ge 9$). Since $X = \bigcap_{i=1}^\infty X_i \subseteq \mathrm{Free}(N)$, for each $M \in N$ there exists an index $i_M$ with $M \notin X_{i_M}$. Because $N$ is finite, setting $i^* := \max(\{i_0\} \cup \{i_M : M \in N\})$ gives, by monotonicity of $(X_i)$,
$$X_{i^*} \subseteq \mathrm{Free}(N \cup \{F\}) = \Phi^*(\mathcal{G}) \cap \mathrm{Free}(\{F\}).$$

Now, since $F \in \Phi^*(\mathcal{S})$, there exists a finite forest of tripods $F_0 \in \mathcal{S}$ such that $F \subseteq_{\mathrm{ind}} \Phi(F_0)$. Let $c \ge 1$ be the number of connected components of $F_0$, and let $r := \max(2, \max_j |V(C_j)|) \ge 2$ over the connected components $C_j$ of $F_0$ (so each component of $F_0$ is a subgraph of $S_{r,r,r}$). Setting $H := c \cdot S_{r,r,r}$, we have $F_0 \subseteq H$, so Lemma 1 gives $F \subseteq_{\mathrm{ind}} \Phi(F_0) \subseteq_{\mathrm{ind}} \Phi(H)$. Hence
$$X_{i^*} \subseteq \Phi^*(\mathcal{G}) \cap \mathrm{Free}(\{\Phi(H)\}).$$

Consider any $\Phi$-graph $\Phi(G) \in X_{i^*}$. Since $\Phi(H) \not\subseteq_{\mathrm{ind}} \Phi(G)$, the contrapositive of **Lemma 1** ($H \subseteq G \implies \Phi(H) \subseteq_{\mathrm{ind}} \Phi(G)$) directly implies $H \not\subseteq G$, i.e., $G \in Y_{c,r}$. By Lemma 3, $\mathrm{tw}(G) \le t(c, r)$. Subdividing each edge of $G$ once preserves treewidth (so $\mathrm{tw}(S(G)) \le \max(t(c,r), 1)$), hence the clique-width $\mathrm{cw}(S(G))$ is bounded by a function of $t(c, r)$ (Courcelle–Olariu, 2000). Creating cliques on $V(G)$ and $E(G)$ at most **quadruples** the clique-width ($\mathrm{cw}(\Phi(G)) \le 4\,\mathrm{cw}(S(G))$): given a $k$-expression for $S(G)$, maintain labels $(i, P, t) \in \{1,\dots,k\} \times \{V, E\} \times \{1, 2\}$ (at most $4k$ labels); at every disjoint union $G_1 \oplus G_2$, keep $G_1$'s vertices in copy $t = 1$ and relabel $G_2$'s vertices to copy $t = 2$, execute $\eta_{(i, V, 1), (j, V, 2)}$ and $\eta_{(i, E, 1), (j, E, 2)}$ for all $i, j \in \{1,\dots,k\}$ (every pair has distinct labels since $1 \neq 2$), and then relabel $(i, P, 2) \mapsto (i, P, 1)$ for all $i, P$. Since each original $\eta_{i,j}$ and $\rho_{i \to j}$ is simulated on $(i, V, 1),(i, E, 1)$ and $(j, V, 1),(j, E, 1)$ (adding edges between $V$ and $E$ only when $S(G)$ does, while all edges inside $V$ and inside $E$ are created cleanly across every merge), this yields a $4k$-expression for $\Phi(G)$. Thus every $\Phi$-graph in $X_{i^*}$ has clique-width bounded by a constant $c_1(c, r)$.

By Lemma `lem:cw` of `1609.01510v1` (`main.tex` L619–645) — since $X_{i^*} \subseteq \Phi^*(\mathcal{G})$ is hereditary and every $\Phi$-graph in $X_{i^*}$ has clique-width at most $c_1(c, r)$ — the entire class $X_{i^*}$ has clique-width bounded by a constant $c_2(c, r)$. (Explicitly: for any $J \in X_{i^*}$, removing its two cliques yields $J' \in S^*(\mathcal{G})$; by Lozin–Rautenbach (2004), clique-width is bounded on $X'_{i^*}$ iff it is bounded on its $2$-connected graphs; every $2$-connected graph $B \in X'_{i^*}$ on $\ge 3$ vertices has minimum degree $\ge 2$, so every new vertex of $B$ has degree exactly $2$, hence $B = S(G_B)$ for some $G_B$, and re-adding the two cliques yields $\Phi(G_B) \in X_{i^*}$ since $X_{i^*}$ is hereditary, which has clique-width at most $c_1(c, r)$.)

Because $\mathrm{Upper Dominating Set}$ is expressible in $\mathrm{MSO}_1$, Courcelle–Makowsky–Rotics (2000) (with Oum–Seymour's rank-width approximation) solves $\mathrm{UDS}$ in polynomial time on $X_{i^*}$, contradicting that $X_{i^*}$ is $\mathrm{UDS}$-hard (assuming $\mathsf{P} \neq \mathsf{NP}$).

Hence $\Phi^*(\mathcal{S}) \subseteq X$ for every $\mathrm{UDS}$ limit class $X \subseteq \Phi^*(\mathcal{G})$. If $X$ is inclusion-minimal among limit classes (i.e., a boundary class), then $X = \Phi^*(\mathcal{S})$. Finally, for any class $\mathcal{B} \subseteq \mathcal{G}$, we have $\Phi^*(\mathcal{B}) \subseteq \Phi^*(\mathcal{G})$, so $\Phi^*(\mathcal{B})$ is a boundary class for $\mathrm{UDS}$ iff $\Phi^*(\mathcal{B}) = \Phi^*(\mathcal{S})$. $\square$

*(Remark: Observe that the proof of Theorem `thrm:boundary` in `1609.01510v1` (`main.tex` L1051–1076) already works verbatim for any limit class $X \subseteq \Phi^*(\mathcal{G})$ — not only $X \subsetneq \Phi^*(\mathcal{S})$ — via the contrapositive of Lemma 1, with no clique-swap omission. Lemma 2 above is an independent converse characterization for $H = c \cdot S_{r,r,r}$, $r \ge 2$, establishing $\Phi(H) \subseteq_{\mathrm{ind}} \Phi(G) \iff H \subseteq G$; and Lemma 3 gives a direct Grid Minor Theorem justification of the bounded-treewidth step.)*

---

## 5. Summary of Answer to `1609.01510v1` L1348–1352

- Neither $\mathcal{T}$ nor $\mathcal{Q}_{\mathrm{DS}}$ (the other two `AKL04` boundary classes for $\mathrm{Minimum Dominating Set}$), nor Malyshev's $\mathcal{Q}^*$, transforms under Lemma `lem:Q`'s co-bipartite operator $\Phi^*$ to a boundary class for $\mathrm{Upper Dominating Set}$ (Theorem 1).
- In fact, assuming $\mathsf{P} \neq \mathsf{NP}$, $\Phi^*(\mathcal{S})$ is the **unique** boundary class for $\mathrm{UDS}$ inside $\Phi^*(\mathcal{G})$, so **no** graph class $\mathcal{B}$ yields a different boundary class via $\Phi^*$ (Theorem 2). $\blacksquare$
