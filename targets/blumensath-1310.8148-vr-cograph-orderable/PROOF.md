# Proof: VR-Equational Classes of Cographs with Property `SEP` Are $\mathrm{MSO}_2$-Orderable

**Source problem:** Achim Blumensath and Bruno Courcelle, *Monadic second-order definable graph orderings*, *Logical Methods in Computer Science* **10**(1:2):1–36, 2014 (`arXiv:1310.8148v2`, `doi:10.2168/LMCS-10(1:2)2014`, `CC-BY-ND 2.0` p. 36; Conjecture 4.25, §4.3 p. 18; cograph case, §4.5 p. 22).

---

## Theorem

Let $\mathcal{C}$ be a class of finite simple undirected cographs.

1. **(Sufficient combinatorial condition.)** If there exist constants $a, b \in \mathbb{N}$ such that every graph $G = \langle V, E \rangle \in \mathcal{C}$ and every disconnected strong module ($\oplus$-node) $A$ of the canonical cotree $T_G$ with $r_A$ children satisfies
   $$r_A \le a |S_A| + b, \qquad \text{where } S_A := \{v \in V \setminus A : \forall x \in A,\, \{v, x\} \in E\},$$
   then $\mathcal{C}$ is $\mathrm{MSO}_2$-orderable (using $3a' + b' + 6 + c$ fixed parameters, where $a' = \max(a, 1)$, $b' = \max(b, 1)$, and $c$ is the parameter count of Theorem 5.15$(3)\Rightarrow(1)$, p. 29, for outdegree $2\max(b', 2)$).
2. **(Full characterization & decidability for VR-equational cographs.)** If $\mathcal{C}$ is a VR-equational class of cographs, the following are equivalent:
   - **(i)** $\mathcal{C}$ is $\mathrm{MSO}_2$-orderable;
   - **(ii)** $\mathcal{C}$ has property $\mathrm{SEP}$;
   - **(iii)** there exist $a, b \in \mathbb{N}$ such that $r_A \le a |S_A| + b$ for all $G \in \mathcal{C}$ and all $\oplus$-nodes $A$ of $T_G$.

   Moreover, these properties are decidable from a VR-equational presentation of $\mathcal{C}$.

In particular, Conjecture 4.25 (§4.3, p. 18) holds for all VR-equational classes of cographs, settling the open case stated in §4.5 (p. 22).

> **Remark (scope vs. Question (b)).** For *non*-VR classes of cographs, property $\mathrm{SEP}$ alone does not imply $\mathrm{MSO}_2$-orderability: by Corollary 4.5 (§4.1, p. 13), any $\mathrm{MSO}_2$-orderable class has $\mathrm{SEP}(f)$ for an *elementary* function $f$, so $\{K_{k, g(k)} : k \ge 1\}$ with non-elementary $g$ has $\mathrm{SEP}$ but is not $\mathrm{MSO}_2$-orderable. Note also that Definition 5.13 (p. 29) contains a standard typo in defining a strong module ("$M \setminus N$ and $N \setminus M$ are both nonempty"); we use the standard overlapping definition ($M \cap N$, $M \setminus N$, and $N \setminus M$ are all nonempty), under which strong modules of a cograph are precisely the node sets of its unique canonical cotree $T_G$.

---

## Preliminaries & Notation

For a simple undirected graph $G = \langle V, E \rangle$, $\lceil G \rceil = \langle V \cup E, \mathrm{inc} \rangle$ (§2.1, p. 3). Notice that vertices and edges are $\mathrm{MSO}$-definable in $\lceil G \rceil$: an element $y$ belongs to $E$ iff $\exists x\, \mathrm{inc}(x, y)$, and $x \in V$ iff $\neg \exists z\, \mathrm{inc}(z, x)$. We write $\{u, v\} \in E$ for $\exists e \in E\, (\mathrm{inc}(u, e) \land \mathrm{inc}(v, e) \land u \neq v)$, and for an edge-set parameter $H \subseteq E$ we write $\{u, v\} \in H$ for $\exists e \in H\, (\mathrm{inc}(u, e) \land \mathrm{inc}(v, e) \land u \neq v)$. (For every parameter below, the formula $\mathrm{ord}_\Phi(\bar Z)$ explicitly asserts that vertex-set parameters are subsets of $V$ and edge-set parameters are subsets of $E$.)

Every nonempty cograph $G = \langle V, E \rangle$ has a unique canonical cotree $T_G$ (§5.2, p. 29) whose leaves are the singletons $\{v\}$ ($v \in V$) and whose internal nodes are the strong modules $A \subseteq V$ of size $|A| \ge 2$, each labeled $\ell(A) \in \{\oplus, \otimes\}$ with $r_A \ge 2$ children (the maximal proper strong submodules of $A$), such that no child has the same label as its parent:
- $A$ is a $\oplus$-node iff $G[A]$ is disconnected (its children are the connected components of $G[A]$);
- $A$ is a $\otimes$-node iff $G[A]$ is connected (its children are the connected components of $\overline{G}[A]$).

All of the following predicates are expressible in $\mathrm{MSO}_1$ (hence in $\mathrm{MSO}_2$ by restricting quantifiers to $V$):
- `mod(M)`: $M \neq \emptyset$ and $\forall v \in V \setminus M\, [(\forall x \in M\, \{v, x\} \in E) \lor (\forall x \in M\, \{v, x\} \notin E)]$.
- `smod(M)`: `mod(M)` and there is no $N \subseteq V$ with `mod(N)` such that $M \cap N, M \setminus N, N \setminus M$ are all nonempty.
- `child(B, A)`: `smod(B)` $\land$ `smod(A)` $\land$ $B \subsetneq A$ $\land$ $\neg\exists C\, (`smod(C)` $\land$ B \subsetneq C \subsetneq A)$.
- `is_plus(A)` (internal $\oplus$-node): `smod(A)` $\land$ $|A| \ge 2$ $\land$ $G[A]$ is disconnected (i.e., $\exists Y \subsetneq A\, (Y \neq \emptyset \land \forall x \in Y\, \forall y \in A \setminus Y\, \{x, y\} \notin E)$).
- `is_times(A)` (internal $\otimes$-node): `smod(A)` $\land$ $|A| \ge 2$ $\land$ $\neg$`is_plus(A)`.
- `lca(u, v, A)`: `smod(A)` $\land$ $u, v \in A$ $\land$ $\neg\exists B\, (`smod(B)` $\land$ B \subsetneq A \land u, v \in B)$.
- `large_d(A)`: `smod(A)` $\land$ $\exists x_0, \dots, x_d \in A\, \bigwedge_{0 \le i < j \le d}$ `lca(x_i, x_j, A)` (i.e., $r_A > d$).
- `ext_S(v, A)` (membership in $S_A$): $v \in V \setminus A \land \forall x \in A\, \{v, x\} \in E$.

---

## Proof of Part 2 from Part 1

- **(i) $\Rightarrow$ (ii):** Corollary 4.5 (§4.1, p. 13).
- **(ii) $\Rightarrow$ (iii):** Suppose $\mathcal{C}$ is a VR-equational class of cographs with property $\mathrm{SEP}(f)$ for some $f : \mathbb{N} \to \mathbb{N}$. Let $\varphi(S, X)$ be the $\mathrm{MSO}_1$-formula stating that there exists a set $A \subseteq V$ satisfying `is_plus(A)` such that:
  1. $S = \{v \in V \setminus A : \forall x \in A,\, \{v, x\} \in E\}$ (i.e., $S = S_A$);
  2. $X \subseteq A$ contains exactly one vertex from each connected component of $G[A]$ (i.e., for every $B$ with `child(B, A)`, $|X \cap B| = 1$).

  Fix any $G \in \mathcal{C}$ and any $\oplus$-node $A = B_0 \oplus \dots \oplus B_{r_A - 1}$ of $T_G$. Every vertex $v \in V \setminus (A \cup S_A)$ is non-adjacent to every vertex of $A$ (because $A$ is a module and $v \notin S_A$). Inside $G[A]$, there are no edges between distinct children $B_i, B_j$, and each $G[B_i]$ is connected. Hence $B_0, \dots, B_{r_A - 1}$ are $r_A$ distinct connected components of $G - S_A$ (possibly along with additional components inside $V \setminus (A \cup S_A)$). Therefore
  $$r_A \le \operatorname{Sep}(G, |S_A|) \le f(|S_A|).$$
  Moreover, if $X \subseteq A$ picks one vertex from each $B_i$, then $\lfloor G \rfloor \models \varphi(S_A, X)$ and $|X| = r_A$.

  By the Semi-Linearity Theorem (Theorem 2.9, §2.4, p. 8), the set
  $$M_\varphi(\mathcal{C}) = \{(|S|, |X|) : \exists G \in \mathcal{C},\; \lfloor G \rfloor \models \varphi(S, X)\} \subseteq \mathbb{N}^2$$
  is semi-linear:
  $$M_\varphi(\mathcal{C}) = \bigcup_{j=1}^{K} \left\{ (\alpha_j, \beta_j) + \sum_{l=1}^{m_j} i_l (x_{j,l}, y_{j,l}) : i_1, \dots, i_{m_j} \in \mathbb{N} \right\},$$
  with $\alpha_j, \beta_j, x_{j,l}, y_{j,l} \in \mathbb{N}$. If some period $(x_{j,l}, y_{j,l})$ satisfied $x_{j,l} = 0$ and $y_{j,l} \ge 1$, then $(\alpha_j, \beta_j + i y_{j,l}) \in M_\varphi(\mathcal{C})$ for all $i \in \mathbb{N}$, contradicting $|X| \le f(\alpha_j)$ whenever $|S| = \alpha_j$. Thus every period with $x_{j,l} = 0$ has $y_{j,l} = 0$. Define
  $$a := \max\!\bigl(\{1\} \cup \{\lceil y_{j,l} / x_{j,l} \rceil : 1 \le j \le K,\; 1 \le l \le m_j,\; x_{j,l} \ge 1\}\bigr), \qquad b := \max\!\bigl(\{0\} \cup \{\beta_j : 1 \le j \le K\}\bigr).$$
  (If $K = 0$, i.e., $M_\varphi(\mathcal{C}) = \emptyset$, then $a = 1, b = 0$ holds vacuously.) For every $(s, r) = (\alpha_j, \beta_j) + \sum_l i_l (x_{j,l}, y_{j,l}) \in M_\varphi(\mathcal{C})$:
  $$r = \beta_j + \sum_{x_{j,l} \ge 1} i_l y_{j,l} \le b + \sum_{x_{j,l} \ge 1} i_l (a x_{j,l}) \le b + a\!\left(\alpha_j + \sum_{l=1}^{m_j} i_l x_{j,l}\right) = a s + b.$$
  Hence $r_A \le a |S_A| + b$ for every $G \in \mathcal{C}$ and every $\oplus$-node $A$ of $T_G$.
- **(iii) $\Rightarrow$ (i):** Part 1.
- **Decidability:** Property $\mathrm{SEP}$ is decidable for every VR-equational class by Proposition 4.22 (§4.3, pp. 17–18).

---

## Proof of Part 1

Replace $a$ by $\max(a, 1)$ and $b$ by $\max(b, 1)$, so $a \ge 1$, $b \ge 1$, and $r_A \le a |S_A| + b$ still holds for every $G \in \mathcal{C}$ and every $\oplus$-node $A$ of $T_G$. Set
$$d := \max(b, 2) \ge 2.$$
Call an internal node $A$ of $T_G$ *large* if $r_A > d$ (hence $r_A \ge 3$ and $r_A - 1 \ge 2$). Note that if $A$ is a large $\oplus$-node, then $a |S_A| + b \ge r_A \ge d + 1 \ge b + 1$, so $|S_A| \ge 1$.

Fix any nonempty graph $G = \langle V, E \rangle \in \mathcal{C}$ and its canonical cotree $T_G$.

### Step 1: Injective representative map $\mathrm{rep}$ and rooted forest $(F, R_{\mathrm{root}})$

Fix an arbitrary initial ordering $B_0, B_1, \dots, B_{r_A - 1}$ of the children of each internal node $A$ of $T_G$ (for a large node, we will later read off this ordering from our $\mathrm{MSO}_2$ parameters and write $B_0 <_A B_1 <_A \dots <_A B_{r_A - 1}$). Define recursively bottom-up on $T_G$ a vertex $\mathrm{free}(A) \in A$, a vertex $\mathrm{rep}(B_i) \in B_i$ for each non-first child $B_i$ ($1 \le i < r_A$) of each internal node $A$, an edge set $F(A) \subseteq E(G[A])$, and a root set $R(A) \subseteq A$:

- **Leaf $A = \{x\}$:** $\mathrm{free}(A) := x$, $F(A) := \emptyset$, $R(A) := \{x\}$.
- **$\oplus$-node $A = B_0 \oplus \dots \oplus B_{r_A - 1}$ ($r_A \ge 2$):**
  - $\mathrm{free}(A) := \mathrm{free}(B_0)$, and $\mathrm{rep}(B_i) := \mathrm{free}(B_i)$ for $1 \le i < r_A$;
  - $F(A) := \bigcup_{i=0}^{r_A - 1} F(B_i)$ and $R(A) := \bigcup_{i=0}^{r_A - 1} R(B_i)$.
- **$\otimes$-node $M = C_0 \otimes \dots \otimes C_{r_M - 1}$ ($r_M \ge 2$):**
  - $\mathrm{free}(M) := \mathrm{free}(C_0)$, and $\mathrm{rep}(C_j) := \mathrm{free}(C_j)$ for $1 \le j < r_M$;
  - $F(M) := \bigcup_{j=0}^{r_M - 1} F(C_j) \cup \bigl\{\{\mathrm{free}(C_j),\, \mathrm{free}(C_{j+1})\} : 0 \le j \le r_M - 2\bigr\}$;
  - $R(M) := \bigcup_{j=0}^{r_M - 1} R(C_j) \setminus \{\mathrm{rep}(C_1), \dots, \mathrm{rep}(C_{r_M - 1})\}$.

Set $F := F(V)$ and $R_{\mathrm{root}} := R(V)$.

**Lemma 1 (Injectivity and forest invariants).**
1. *(Injectivity of $\mathrm{rep}$.)* For every node $A$, $\mathrm{free}(A)$ is distinct from all $\mathrm{rep}(C)$ over non-first children $C$ inside $T_G[A]$, all such $\mathrm{rep}(C)$ are pairwise distinct, and $\mathrm{free}(A) \in R(A)$. Thus $\mathrm{rep}$ maps the set of all non-first children of all internal nodes of $T_G$ injectively into $V$. For every $u \in \mathrm{rng}(\mathrm{rep})$, let $\mathrm{child}(u)$ be the unique non-first child with $\mathrm{rep}(\mathrm{child}(u)) = u$, and $\mathrm{owner}(u)$ be the parent of $\mathrm{child}(u)$ in $T_G$.
2. *(Characterization of $R_{\mathrm{root}}$.)* $V \setminus R_{\mathrm{root}} = \{\mathrm{rep}(C) : \mathrm{owner}(\mathrm{rep}(C)) \text{ is a }\otimes\text{-node}\}$. In particular, every $\mathrm{rep}(B)$ with $\mathrm{owner}(\mathrm{rep}(B))$ a $\oplus$-node lies in $R_{\mathrm{root}}$.
3. *(Genuine rooted forest.)* $F \subseteq E(G)$, and $(V, F)$ is a forest in which every connected component contains exactly one vertex of $R_{\mathrm{root}}$ (its root). Orienting each edge of $F$ away from the root yields the strict ancestor order $\prec_F$ on $V$.
4. *(Exact $\otimes$-child order and $\mathrm{rep}$ recovery.)* For every $\otimes$-node $M = C_0 \otimes \dots \otimes C_{r_M - 1}$ and any two distinct children $C_i, C_j$ of $M$:
   $$i < j \iff \exists x \in C_i,\; \exists y \in C_j:\; x \prec_F y.$$
   Furthermore, for every $j \in \{0, \dots, r_M - 1\}$: $j \ge 1$ and $u = \mathrm{rep}(C_j)$ iff $u \in C_j \setminus R_{\mathrm{root}}$ and the $F$-parent of $u$ lies in $M \setminus C_j$.

*Proof.* All statements follow by straightforward structural induction on $T_G$.
- **(1)–(2):** Children of an internal node are pairwise disjoint. By IH, $\mathrm{free}(B_i) \in R(B_i)$ is distinct from every $\mathrm{rep}(D)$ inside $T_G[B_i]$. At a $\oplus$-node, $\mathrm{free}(A) = \mathrm{free}(B_0) \in R(B_0) \subseteq R(A)$ and none of $\mathrm{rep}(B_i)$ ($i \ge 1$) is removed from $R(A)$. At a $\otimes$-node, $\mathrm{free}(M) = \mathrm{free}(C_0) \in R(C_0)$ is kept in $R(M)$, while $\mathrm{rep}(C_1), \dots, \mathrm{rep}(C_{r_M - 1})$ are removed from $R(M)$ and never reappear above $M$ (since they lie in disjoint subtrees and are not equal to $\mathrm{free}(M)$).
- **(3):** At a $\otimes$-node $M$, each $\mathrm{free}(C_j)$ lies in $R(C_j)$ by (1), so $\mathrm{free}(C_0), \dots, \mathrm{free}(C_{r_M - 1})$ are roots of pairwise disjoint components of $\bigcup_j F(C_j)$. Each edge $\{\mathrm{free}(C_j), \mathrm{free}(C_{j+1})\}$ belongs to $E(G)$ because $C_j, C_{j+1}$ are distinct children of the $\otimes$-node $M$. Adding the path $\mathrm{free}(C_0) - \mathrm{free}(C_1) - \dots - \mathrm{free}(C_{r_M - 1})$ merges those $r_M$ trees into a single tree rooted at $\mathrm{free}(C_0) \in R(M)$, removing precisely $\mathrm{free}(C_1), \dots, \mathrm{free}(C_{r_M - 1})$ from the root set. Hence $(V, F)$ is acyclic and every component contains a unique element of $R_{\mathrm{root}}$.
- **(4):** By (3), the directed chain $\mathrm{free}(C_0) \to_F \mathrm{free}(C_1) \to_F \dots \to_F \mathrm{free}(C_{r_M - 1})$ lies in $F$ (and any ancestor node above $M$ only adds an incoming edge to $\mathrm{free}(M) = \mathrm{free}(C_0)$, never reversing edge orientations inside $M$). Thus for $i < j$, $x = \mathrm{free}(C_i) \in C_i$ and $y = \mathrm{free}(C_j) \in C_j$ satisfy $x \prec_F y$. Conversely, by induction above $M$, the only edges of $F$ leaving any $C_k$ are: (a) the edge from $\mathrm{free}(C_{k-1})$ into $\mathrm{free}(C_k)$ (if $k \ge 1$) or from outside $M$ into $\mathrm{free}(C_0)$ (if $k = 0$), and (b) the edge from $\mathrm{free}(C_k)$ out to $\mathrm{free}(C_{k+1})$ (if $k \le r_M - 2$). Hence the $F$-descendants of any vertex $y \in C_j$ lie in $C_j \cup \bigcup_{k > j} C_k$, which is disjoint from $C_i$ for all $i < j$. Therefore $C_i <_M C_j \iff i < j$ is a strict linear order on the children of $M$. Finally, for any $u \in C_j \setminus R_{\mathrm{root}}$, its $F$-parent was assigned at $\mathrm{owner}(u)$: if $\mathrm{owner}(u) \subseteq C_j$ then the parent lies in $C_j$; if $\mathrm{owner}(u) \supsetneq M$ then $u = \mathrm{free}(C_j) = \mathrm{free}(M)$, forcing $j = 0$ and the parent to lie outside $M$; and if $\mathrm{owner}(u) = M$ then $j \ge 1$, $u = \mathrm{rep}(C_j)$, and the parent is $\mathrm{free}(C_{j-1}) \in C_{j-1} \subseteq M \setminus C_j$. $\square$

**$\mathrm{MSO}_2$ definability of $\prec_F$, $<_M$, and $\prec_{\mathrm{edge}}$.**
Using only $F$ and $R_{\mathrm{root}}$, we define:
$$u \prec_F v \;:\Longleftrightarrow\; u \neq v \land \exists X \subseteq V\,\Bigl[v \in X \land u \notin X \land X \cap R_{\mathrm{root}} = \emptyset \land \forall x, y \in V\,\bigl((x \in X \land y \neq u \land \{x, y\} \in F) \implies y \in X\bigr)\Bigr].$$
(Indeed, for $u \neq v$, if $u \prec_F v$ then the connected component of $v$ in $(V, F) - \{u\}$ witnesses $X$; conversely, any such $X$ contains that component and avoids $R_{\mathrm{root}}$, forcing $u$ to lie strictly on the unique path in $F$ from the root of $v$'s component to $v$.)
Then for any $\otimes$-node $M$ and distinct children $C, C'$ of $M$, $C <_M C' :\Longleftrightarrow \exists x \in C\, \exists y \in C'\, (x \prec_F y)$.
For any two adjacent vertices $x, y \in V$ ($\{x, y\} \in E$), their least common ancestor $M = \mathrm{lca}_{T_G}(x, y)$ is a $\otimes$-node; letting $C_x, C_y$ be the distinct children of $M$ containing $x, y$, define
$$x \prec_{\mathrm{edge}} y \;:\Longleftrightarrow\; \{x, y\} \in E \land C_x <_M C_y.$$
By Lemma 1(4), $\prec_{\mathrm{edge}}$ is an asymmetric relation that strictly orients every edge of $G$.

Also, for any child $B$ of a large $\otimes$-node $M$, Lemma 1(4) recovers $\mathrm{rep}(B)$ via
$$\psi_{\mathrm{rep}}^\otimes(u; M, B) \;:\Longleftrightarrow\; u \in B \setminus R_{\mathrm{root}} \land \exists p \in M \setminus B\, (p \prec_F u \land \{p, u\} \in F),$$
which holds iff $B \neq C_0$ and $u = \mathrm{rep}(B)$.

---

### Step 2: Parameters and recovery for large $\oplus$-nodes

Define the remaining fixed parameters ($3a + b + 4$ sets; total with $F, R_{\mathrm{root}}$ is $3a + b + 6$):

- **Vertex sets (all subsets of $V$):**
  - $U_\oplus^{\mathrm{large}} := \{\mathrm{rep}(B_i) : A \text{ a large }\oplus\text{-node},\; 1 \le i < r_A\}$. By Lemma 1(2), $U_\oplus^{\mathrm{large}} \subseteq R_{\mathrm{root}}$.
  - Partition $U_\oplus^{\mathrm{large}}$ into $a + 1$ disjoint sets $T_0, T_1, \dots, T_a$ as follows. For each large $\oplus$-node $A$ with children $B_0, \dots, B_{r_A - 1}$, set $R_A := \{\mathrm{rep}(B_1), \dots, \mathrm{rep}(B_{r_A - 1})\}$. Since $|R_A| = r_A - 1 \le a |S_A| + b - 1 < a |S_A| + b$, partition $R_A$ into disjoint buckets $R_A^{(0)}, R_A^{(1)}, \dots, R_A^{(a)}$ with $|R_A^{(0)}| \le b$ and $|R_A^{(t)}| \le |S_A|$ for all $1 \le t \le a$ (e.g., place the first $\min(|R_A|, b)$ elements into $R_A^{(0)}$, and split the remaining $\le a|S_A|$ elements into $a$ buckets of size at most $|S_A|$). Place $R_A^{(t)} \subseteq T_t$ for each $0 \le t \le a$.
  - Partition $T_0$ into $b$ disjoint sets $L_0, \dots, L_{b-1}$: for each large $\oplus$-node $A$, enumerate $R_A^{(0)} = \{v_0, \dots, v_{m_0 - 1}\}$ ($m_0 \le b$) and place $v_q \in L_q$ ($0 \le q < m_0$).
  - $E_{\mathrm{odd}} \subseteq V$: for every large node $A$ (either $\oplus$ or $\otimes$), with respect to the ordering $B_0 <_A B_1 <_A \dots <_A B_{r_A - 1}$ (using the fixed order from Step 1 for $\otimes$-nodes, and the bucket order $B_0 < B^{(0)} < B^{(1)} < \dots < B^{(a)}$ defined immediately below for $\oplus$-nodes), put $\mathrm{rep}(B_i) \in E_{\mathrm{odd}}$ iff $1 \le i < r_A$ and $i$ is odd.

- **Edge sets (all subsets of $E$):**
  - $O_\oplus \subseteq F \subseteq E$: for each large $\oplus$-node $A$ and each non-first **non-leaf** child $B_i$ ($1 \le i < r_A$), since $T_G$ alternates labels, $B_i$ is a $\otimes$-node with children $C_0, \dots, C_{s-1}$ ($s \ge 2$). Note that $u_i := \mathrm{rep}(B_i) = \mathrm{free}(B_i) = \mathrm{free}(C_0) \in C_0$ and $w_i := \mathrm{rep}(C_1) = \mathrm{free}(C_1) \in C_1$, so $\{u_i, w_i\} \in F \subseteq E$ (with $u_i \in U_\oplus^{\mathrm{large}} \subseteq R_{\mathrm{root}}$, $w_i \in V \setminus R_{\mathrm{root}}$, and $\mathrm{lca}_{T_G}(u_i, w_i) = B_i$). Add $\{u_i, w_i\}$ to $O_\oplus$.
  - $S_t^+, S_t^- \subseteq E$ for each $t \in \{1, \dots, a\}$: for each large $\oplus$-node $A$, enumerate $R_A^{(t)} = \{v_0, \dots, v_{m_t - 1}\}$ ($m_t \le |S_A|$) and pick $m_t$ distinct vertices $s_0, \dots, s_{m_t - 1} \in S_A$ (possible since $m_t \le |S_A|$). For every pair $0 \le p \le q < m_t$, since $s_p \in S_A$ and $v_q \in A$, we have $\{s_p, v_q\} \in E$, so $\prec_{\mathrm{edge}}$ strictly compares $s_p$ and $v_q$:
    - if $s_p \prec_{\mathrm{edge}} v_q$, add $\{s_p, v_q\}$ to $S_t^+$;
    - if $v_q \prec_{\mathrm{edge}} s_p$, add $\{s_p, v_q\}$ to $S_t^-$.

**Lemma 2 (Exact recovery of $\mathrm{rep}$, $B_0$, and $<_A$ for large $\oplus$-nodes).**
Fix any large $\oplus$-node $A$ with children $B_0, \dots, B_{r_A - 1}$.

1. *(Representative recovery.)* Define $\psi_{\mathrm{rep}}^\oplus(u; A, B)$ for a child $B$ of $A$ and $u \in B$ by:
   - if $|B| = 1$ (so $B = \{u\}$): $u \in U_\oplus^{\mathrm{large}} \land \neg\exists w \in V\, (\{u, w\} \in O_\oplus)$;
   - if $|B| \ge 2$: $u \in B \cap U_\oplus^{\mathrm{large}} \land \exists w \in B \setminus R_{\mathrm{root}}\, (\{u, w\} \in O_\oplus \land \mathrm{lca}_{T_G}(u, w) = B)$.

   Then $\psi_{\mathrm{rep}}^\oplus(u; A, B)$ holds iff $B = B_i$ for some $1 \le i < r_A$ and $u = \mathrm{rep}(B_i)$. Consequently, $B_0$ is the unique child of $A$ containing no vertex satisfying $\psi_{\mathrm{rep}}^\oplus(u; A, B)$, and $R_A = \{\mathrm{rep}(B_1), \dots, \mathrm{rep}(B_{r_A - 1})\}$ is $\mathrm{MSO}_2$-definable from $A$.

2. *(Collision-free ordering of $R_A$.)* For each $t \in \{1, \dots, a\}$, $s \in S_A$, and $v \in R_A \cap T_t = R_A^{(t)}$, define
   $$\mathrm{in}_t(s, v) \;:\Longleftrightarrow\; \bigl(s \prec_{\mathrm{edge}} v \land \{s, v\} \in S_t^+\bigr) \lor \bigl(v \prec_{\mathrm{edge}} s \land \{s, v\} \in S_t^-\bigr).$$
   Then $\mathrm{in}_t(s, v)$ holds iff $s = s_p$ and $v = v_q$ (in the enumeration chosen for $A$ and $t$) for some $0 \le p \le q < m_t$. Hence the formula
   $$v <_t v' \;:\Longleftrightarrow\; v \neq v' \land \forall s \in S_A\,\bigl(\mathrm{in}_t(s, v) \implies \mathrm{in}_t(s, v')\bigr)$$
   defines the exact strict linear order $v_0 <_t v_1 <_t \dots <_t v_{m_t - 1}$ on $R_A^{(t)}$.

3. *(Full child order $<_A$.)* Ordering $R_A^{(0)}$ by $v <_0 v' \iff \bigvee_{0 \le p < q < b} (v \in L_p \land v' \in L_q)$, and placing $B_0 < R_A^{(0)} < R_A^{(1)} < \dots < R_A^{(a)}$, defines a strict linear order $<_A$ on the children of $A$ matching the order used to define $E_{\mathrm{odd}}$.

*Proof.*
- **(1):** Every edge of $O_\oplus$ has one endpoint $u' \in U_\oplus^{\mathrm{large}} \subseteq R_{\mathrm{root}}$ and one endpoint $w' \in V \setminus R_{\mathrm{root}}$. Since $R_{\mathrm{root}}$ and $V \setminus R_{\mathrm{root}}$ are disjoint, each $u' \in U_\oplus^{\mathrm{large}}$ is the $u'$-endpoint of *zero* edges in $O_\oplus$ if $\mathrm{child}(u')$ is a leaf, and of *exactly one* edge $\{u', w'\} \in O_\oplus$ — satisfying $\mathrm{lca}_{T_G}(u', w') = \mathrm{child}(u')$ — if $\mathrm{child}(u')$ is non-leaf (by injectivity of $\mathrm{rep}$, Lemma 1(1)).
  - If $B = \{u\}$ is a leaf: if $B = B_i$ ($i \ge 1$), then $\mathrm{child}(u) = B_i$ is a leaf and $u \in U_\oplus^{\mathrm{large}}$, so no $O_\oplus$-edge touches $u$ and $\psi_{\mathrm{rep}}^\oplus$ holds. If $B = B_0$ and $u \in U_\oplus^{\mathrm{large}}$, then since $u = \mathrm{free}(B_0) = \mathrm{free}(A)$, $\mathrm{owner}(u)$ must be a strict ancestor $A^* \supsetneq A$, so $\mathrm{child}(u) \supseteq A$ has size $\ge |A| \ge 2$ (non-leaf), hence $u$ has an incident edge in $O_\oplus$ and $\psi_{\mathrm{rep}}^\oplus$ fails.
  - If $|B| \ge 2$: if $B = B_i$ ($i \ge 1$), then $u = \mathrm{rep}(B_i)$ and $w = \mathrm{rep}(C_1) \in B_i \setminus R_{\mathrm{root}}$ witness $\psi_{\mathrm{rep}}^\oplus$. Conversely, if $u \in B \cap U_\oplus^{\mathrm{large}}$ and $w \in B \setminus R_{\mathrm{root}}$ satisfy $\{u, w\} \in O_\oplus$ and $\mathrm{lca}_{T_G}(u, w) = B$, then $\{u, w\}$ must be the unique $O_\oplus$-edge added for $\mathrm{child}(u)$, so $\mathrm{child}(u) = \mathrm{lca}_{T_G}(u, w) = B$, whence $B \neq B_0$ and $u = \mathrm{rep}(B)$.
- **(2):** Fix $s \in S_A$ and $v \in R_A^{(t)}$. The "if" direction is immediate by construction (using asymmetry of $\prec_{\mathrm{edge}}$). For the "only if" direction, suppose without loss of generality that $s \prec_{\mathrm{edge}} v$ and $\{s, v\} \in S_t^+$ (the case $v \prec_{\mathrm{edge}} s$ and $\{s, v\} \in S_t^-$ is identical). By construction of $S_t^+$, there exist a large $\oplus$-node $A^*$ and vertices $s' \in S_{A^*}$, $v' \in R_{A^*}^{(t)}$ such that $s' \prec_{\mathrm{edge}} v'$, $\{s', v'\} = \{s, v\}$, and $s' = s^*_p, v' = v^*_q$ with $p \le q$. Asymmetry of $\prec_{\mathrm{edge}}$ rules out $(s', v') = (v, s)$, so $s' = s$ and $v' = v$. Thus $v \in R_{A^*}^{(t)}$, which forces $A^* = \mathrm{owner}(v) = A$ by Lemma 1(1). Hence $s = s_p$ and $v = v_q$ with $p \le q$. Since $s_0, \dots, s_{m_t - 1} \in S_A$ are distinct, $\{s \in S_A : \mathrm{in}_t(s, v_q)\} = \{s_0, \dots, s_q\}$, so $\{s_0, \dots, s_q\} \subseteq \{s_0, \dots, s_{q'}\}$ with $q \neq q'$ holds iff $q < q'$.
- **(3):** Immediate from (1)–(2) and the disjointness of $T_0, \dots, T_a$ and $L_0, \dots, L_{b-1}$. $\square$

---

### Step 3: $\mathrm{MSO}_2$-definable cograph $G'$ of cotree outdegree $\le 2d$

For every large node $A$ (either $\oplus$ or $\otimes$) and every child $B$ of $A$, define the $\mathrm{MSO}_2$-definable parity predicate $\mathrm{odd}_A(B)$ stating that there exists $u \in B$ satisfying $\psi_{\mathrm{rep}}^\oplus(u; A, B)$ (if `is_plus(A)`) or $\psi_{\mathrm{rep}}^\otimes(u; A, B)$ (if `is_times(A)`) with $u \in E_{\mathrm{odd}}$. By Lemmas 1(4) and 2(1), if $B_0 <_A B_1 <_A \dots <_A B_{r_A - 1}$, then $\mathrm{odd}_A(B_i)$ holds iff $i$ is odd.

Define an undirected graph $G' = \langle V, E' \rangle$ on the *same* vertex set $V$ by an $\mathrm{MSO}_2$-formula $\eta(x, y; \bar Z)$: for distinct $x, y \in V$, let $A$ be the unique strong module with `lca(x, y, A)`, and let $B_x, B_y$ be the unique distinct children of $A$ containing $x$ and $y$, respectively.
- If $\neg$`large_d(A)`: $E'(x, y) \iff \{x, y\} \in E$.
- If `large_d(A)`: let $B_{\min} = B_x$ if $B_x <_A B_y$, and $B_{\min} = B_y$ otherwise.
  - If `is_plus(A)`: $E'(x, y) \iff \mathrm{odd}_A(B_{\min})$.
  - If `is_times(A)`: $E'(x, y) \iff \neg\mathrm{odd}_A(B_{\min})$.

(Clearly $\eta$ is symmetric and irreflexive, so $G'$ is a simple undirected graph.)

**Lemma 3 (Cotree bound for $G'$).** $G'$ is a cograph whose canonical cotree $T_{G'}$ has maximal outdegree at most $2d$.

*Proof.* Construct a (not necessarily alternating) cotree $\widehat T$ on vertex set $V$ from $T_G$ by replacing each large node $A$ (with label $\ell(A) \in \{\oplus, \otimes\}$ and ordered children $B_0 <_A B_1 <_A \dots <_A B_{r_A - 1}$, $r_A \ge 3$) by the right-deep binary comb
$$D_{r_A - 2} := B_{r_A - 2} \circ_{r_A - 2} B_{r_A - 1}, \qquad D_i := B_i \circ_i D_{i+1} \quad (i = r_A - 3, \dots, 0),$$
where $\circ_i := \ell(A)$ for even $i$ and $\circ_i := \overline{\ell(A)}$ (the opposite label) for odd $i$, attaching $D_0$ in place of $A$.

1. *Correctness:* For distinct $x, y \in V$ with $A = \mathrm{lca}_{T_G}(x, y)$: if $A$ is not large, $\mathrm{lca}_{\widehat T}(x, y) = A$ has label $\ell(A)$, matching $E(x, y)$; if $A$ is large with $x \in B_i, y \in B_j$ and $i < j$ (so $B_{\min} = B_i$), then $\mathrm{lca}_{\widehat T}(x, y) = D_i$, which has label $\otimes$ iff (i) $\ell(A) = \oplus$ and $i$ is odd, or (ii) $\ell(A) = \otimes$ and $i$ is even — matching $E'(x, y)$ exactly. Thus $G'$ is a cograph.
2. *Outdegree bound:* To obtain the canonical cotree $T_{G'}$ from $\widehat T$, repeatedly contract any internal node whose label equals its parent's label into its parent. Observe that for every internal node $A$ of $T_G$, the root node of the replacement of $A$ in $\widehat T$ (namely $A$ itself if $A$ is small, or $D_0$ if $A$ is large) retains the label $\ell(A)$. Therefore:
   - A small node $A$ (outdegree $r_A \le d$) has children in $\widehat T$ all of label $\overline{\ell(A)}$ (or leaves), so no child contracts into $A$; its outdegree in $T_{G'}$ is $r_A \le d \le 2d$.
   - Inside the comb of a large node $A$:
     - For every $0 \le i \le r_A - 3$, $\circ_i$ and $\circ_{i+1}$ are opposite, so $D_{i+1}$ never contracts into $D_i$.
     - For every even $i \le r_A - 2$, $\circ_i = \ell(A)$, whereas $B_i$ (and $B_{r_A - 1}$ if $i = r_A - 2$, since then $r_A - 1$ is odd) has label $\overline{\ell(A)}$ (or is a leaf), so no child contracts into $D_i$; its outdegree is $2 \le 2d$.
     - For every odd $i \le r_A - 2$, $\circ_i = \overline{\ell(A)}$, which equals the label of any non-leaf child $B_i$ (and of $B_{r_A - 1}$ when $i = r_A - 2$, i.e., $r_A$ is odd). Each such child $B$ contributes: $1$ child if $B$ is a leaf, $r_B \le d$ children if $B$ is small (its own children have label $\ell(A) \neq \circ_i$, so contraction stops there), or $2 \le d$ children if $B$ is large (its comb root $D_0'$ has two children $B_0'$ and $D_1'$, where $B_0'$ is a leaf or has label $\ell(A) \neq \circ_i$ and $D_1'$ has label $\ell(A) \neq \circ_i$, so contraction stops there). Hence $D_i$ ends up with at most $d + 1 \le 2d$ children if $i \le r_A - 3$, and at most $d + d = 2d$ children if $i = r_A - 2$ is odd.

   Therefore every internal node of $T_{G'}$ has outdegree at most $2d$. $\square$

*(Sharpness remark: when $r_A$ is odd and both $B_{r_A - 2}$ and $B_{r_A - 1}$ are small nodes of outdegree $d$, $D_{r_A - 2}$ indeed attains outdegree $2d$.)*

---

### Step 4: Applying Theorem 5.15 and extending $<_V$ to $V \cup E$

By Theorem 5.15$(3)\Rightarrow(1)$ (p. 29, citing Corollary 6.12 of Courcelle, *The monadic second-order logic of graphs X: Linear Orderings*, TCS 160, 1996), the class of all cographs of cotree outdegree at most $2d$ is $\mathrm{MSO}_1$-orderable: there exists an $\mathrm{MSO}_1$-formula $\theta(x, y; \bar W)$ with a fixed tuple $\bar W = (W_0, \dots, W_{c-1})$ of vertex-set parameters that defines a linear order on every nonempty such cograph.

In $\theta(x, y; \bar W)$, replace every atomic edge formula $E(u, v)$ by $\eta(u, v; \bar Z)$, and relativize all first-order and set quantifiers to the $\mathrm{MSO}_2$-definable vertex set $V$. This yields an $\mathrm{MSO}_2$-formula $\Phi_V(x, y; \bar Z, \bar W)$ which, for suitable parameters $(\bar Z, \bar W)$ (with $\bar Z$ from Steps 1–2 and $\bar W$ chosen for $G'$), defines a linear order $\le_V$ on $V$.

Finally, to define a linear order $\le$ on the full universe $V \cup E$ of $\lceil G \rceil$ with zero additional parameters, set:
- $x \le y \iff x \le_V y$ for $x, y \in V$;
- $x \le y$ for all $x \in V$ and $y \in E$ (and $y \not\le x$);
- for $e_1, e_2 \in E$, since $G$ is a simple graph, each $e_k$ has a unique $\le_V$-ordered pair of endpoints $(u_k, v_k)$ with $u_k <_V v_k$ and $\mathrm{inc}(u_k, e_k) \land \mathrm{inc}(v_k, e_k)$; set $e_1 \le e_2 \iff u_1 <_V u_2 \lor (u_1 = u_2 \land v_1 \le_V v_2)$.

(Wrapping with $\mathrm{ord}_\Phi(\bar Z, \bar W)$ as in Remark 3.2(a), pp. 8–9, and Remark 3.3, p. 9, also enforces the parameter constraints $U \subseteq V$, $H \subseteq E$.)

For $|V| = 1$, $T_G$ is a single leaf $\{v\}$ with no internal or large nodes: setting $F = \emptyset$, $R_{\mathrm{root}} = \{v\}$, and all other $\bar Z$-parameters empty gives $G' = G = K_1$ (cotree outdegree $0 \le 2d$), and $\Phi$ defines the trivial linear order on $\{v\}$ ($E = \emptyset$).

Hence $\mathcal{C}$ is $\mathrm{MSO}_2$-orderable. $\blacksquare$
