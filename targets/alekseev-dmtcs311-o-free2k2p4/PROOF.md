# Complete Polynomial-Time Solution to Alekseev–Farrugia–Lozin (2004): Recognition of $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-Colorable Graphs is in $\mathsf{P}$

- **Verdict:** `SOLVED` ($\mathsf{P}$ — deterministic $O(n^{10})$ recognition and witness-construction algorithm)
- **Target:** `targets/alekseev-dmtcs311-o-free2k2p4/`
- **Primary Source:** V. E. Alekseev, A. Farrugia, and V. V. Lozin, *New Results on Generalized Graph Coloring*, *Discrete Mathematics & Theoretical Computer Science* **6**(2) (2004), pp. 215–222 (received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004; 0 errata; `doi:10.46298/dmtcs.311`, `hal:hal-00959005` v1, `arXiv:math/0306178v1`, `Zbl 1059.05044`, `dmtcs:311`), §4, p. 220 (VoR PDF p. 6; license `https://about.hal.science/hal-authorisation-v1`, `67,403` B, `8` pp., SHA-256 `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412`).
- **Verification Companion:** `verify.py` (same directory; `1,428` lines, pure-integer AST-audited, `imports=['ast']`, `nodes=12713`, `Add`/`Sub`/`Mult` only, `Not`/`USub` unary ops, zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 9, `float`/`complex` names solely at line 37 — error message line 38 — inside `ast_self_audit()`, exit `0`; note `mcs_m` uses BFS-per-label while the asymptotic $O(n(n+m))$ bound cites Berry et al. 2004).
- **Disclaimer:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.

---

## 1. Exact Problem Statement and Complement Equivalence

Let $\mathcal{O}$ denote the class of edgeless graphs (independent sets), $\mathcal{K}$ the class of complete graphs (cliques), and $\mathrm{Free}(\mathcal{F})$ the hereditary class of graphs containing no graph in $\mathcal{F}$ as an induced subgraph. A graph $G = (V, E)$ is **$({\mathcal{A}}, {\mathcal{B}})$-colorable** if its vertex set admits a partition $V(G) = V_1 \sqcup V_2$ (either part may be empty) such that $G[V_1] \in \mathcal{A}$ and $G[V_2] \in \mathcal{B}$.

In §4 (p. 220) of Alekseev–Farrugia–Lozin (2004), the authors leave open the computational complexity of recognizing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs:

> **Open Problem (Alekseev–Farrugia–Lozin 2004, §4, p. 220, verbatim):** *"This discussion presents the natural question of exploring the boundary that separates polynomial from non-polynomial time solvable instances in the above-mentioned gap. As one of the smallest classes in this gap with unknown recognition time complexity, let us point out $(\mathcal{P}, \mathcal{Q})$-COLORABLE graphs with $\mathcal{P} = \mathcal{O}$ and $\mathcal{Q} = Free(2K_2, P_4)$, where $2K_2$ is the disjoint union of two copies of $K_2$."* (Asking whether recognition of $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs is in $\mathsf{P}$ or $\mathsf{NP}$-complete.)

Passing to the complement graph $H := \overline{G}$ (computable in $O(n^2)$ time on an $n$-vertex graph $G$), since $\overline{\mathcal{O}} = \mathcal{K}$, $\overline{2K_2} = C_4$, and $\overline{P_4} = P_4$, we have the exact equivalence:
$$G \text{ is } (\mathcal{O}, \mathrm{Free}(2K_2, P_4))\text{-colorable} \iff H = \overline{G} \text{ is } (\mathcal{K}, \mathrm{Free}(C_4, P_4))\text{-colorable}.$$
Recall that $\mathrm{Free}(C_4, P_4)$ is the class of **trivially perfect** (also called *quasi-threshold*) graphs. Throughout this proof we work in the complement $H = (V, E)$, seeking a partition $V(H) = K \sqcup T$ (allowing $K = \emptyset$ or $T = \emptyset$) such that $K$ is a clique in $H$ and $H[T]$ is trivially perfect.

### Main Theorem

> **Theorem 1.** Recognizing whether an $n$-vertex graph $G$ is $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable — and constructing an explicit valid partition $V(G) = I \sqcup Q$ with $I \in \mathcal{O}$ and $G[Q] \in \mathrm{Free}(2K_2, P_4)$ whenever one exists — can be solved deterministically in polynomial time $O(n^{10})$. In particular, $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-recognition belongs to $\mathsf{P}$.

### High-Level Overview of the Proof

The algorithm combines three structural ingredients in $H = \overline{G}$:

1. **Clique-$T$ Collapse to `2-SAT` (Lemma 4):** If we are given *any* subset $M \subseteq V(H)$ that contains $K$ and intersects $T$ in a **clique** ($K \subseteq M$ and $M \cap T$ is a clique in $H$), then deciding whether such a partition $(K, T)$ exists — and finding one — reduces exactly to a `2-SAT` instance on $|M|$ variables, because $\omega(C_4) = \omega(P_4) = 2$ forbids any induced $C_4$ or $P_4$ from using $3$ or $4$ vertices of the clique $M \cap T$. Using Wolk's comparability characterization of trivially perfect graphs, each candidate set $M$ is tested exactly in $O(n^3)$ time.
2. **Clique-Separator Invariance of Minimal Triangulations (Lemma 2):** For any minimal triangulation $G'$ of a graph $G$ and any clique $K_G \subseteq V(G)$, no fill edge of $G'$ ever connects two distinct connected components of $G \setminus K_G$. Hence any maximal clique $M_G$ of $G'$ containing $K_G$ intersects at most one connected component of $G \setminus K_G$.
3. **3-Set Polynomial Clique-Cover Theorem (Theorem 5):** From ONE minimal triangulation $H'$ of $H$ (giving $\mathcal{F}_0 := \mathrm{mc}(H')$, $|\mathcal{F}_0| \le n$) and ONE minimal triangulation $D'_e$ of $H[V \setminus (N_H(u) \cap N_H(v))]$ for each non-edge $e = \{u, v\} \notin E(H)$ (giving $\mathcal{Y}_e$, $|\mathcal{Y}_e| \le n + 1$), we prove via an extremal minimal-side-branch argument on the rooted forest of $T$ that **every** valid partition $V(H) = K \sqcup T$ admits a clique-cover $M^* \supseteq K$ ($M^* \cap T$ a clique) expressible as the intersection of **at most three** sets drawn from an explicit $O(n^7)$-size structured subfamily of $\{V(H)\} \cup \mathcal{F}_0 \cup \bigcup_e \mathcal{Y}_e$.

Testing every candidate $M^*$ with the exact $O(n^3)$ `2-SAT` routine yields a deterministic, zero-false-positive, zero-false-negative $O(n^{10})$ recognition and witness-construction algorithm.

---

## 2. Preliminaries and Structural Lemmas

For a graph $H = (V, E)$ and $v \in V$, let $N_H(v) := \{u \in V : uv \in E\}$ and $N_H[v] := N_H(v) \cup \{v\}$. For $S \subseteq V$, let $N_H(S) := \bigl(\bigcup_{v \in S} N_H(v)\bigr) \setminus S$, and for $U \subseteq V$, let $N_U(v) := N_H(v) \cap U$ and $N_U[v] := N_H[v] \cap U$. A **non-edge** of $H$ is an unordered pair $\{u, v\} \subseteq V$ with $u \neq v$ and $uv \notin E(H)$.

A graph $G'$ on vertex set $V(G)$ is a **triangulation** of $G$ if $E(G) \subseteq E(G')$ and $G'$ is chordal (contains no induced cycle of length $\ge 4$). It is a **minimal triangulation** of $G$ if no proper subgraph $G''$ with $E(G) \subseteq E(G'') \subsetneq E(G')$ is chordal. Every $n$-vertex chordal graph has a perfect elimination ordering (PEO) and at most $n$ maximal cliques $\mathrm{mc}(G')$ (Dirac 1961; Fulkerson–Gross 1965), and a minimal triangulation $G'$ together with a PEO and $\mathrm{mc}(G')$ can be computed deterministically in $O(n(n+m)) \le O(n^3)$ time (including maximal-clique extraction from the PEO, covering sparse or disconnected graphs with $m < n$) via `LEX-M` (Rose–Tarjan–Lueker 1976) or `MCS-M` (Berry–Blair–Heggernes–Peyton 2004).

### Lemma 1 (Characterizations of Trivially Perfect Graphs; Wolk 1962, 1965; Golumbic 1978)

For any finite graph $T = (V_T, E_T)$, the following are equivalent:
1. $T$ is **trivially perfect**, i.e., $(C_4, P_4)$-free.
2. Every non-empty connected induced subgraph of $T$ has a universal vertex.
3. $T$ is the **comparability graph of a rooted forest** $\mathcal{F}$ on $V_T$: distinct vertices $x, y \in V_T$ are adjacent in $T$ if and only if one is a strict ancestor of the other in $\mathcal{F}$.
4. (**Wolk's Edge-Comparability Criterion**) For every edge $xy \in E(T)$, either $N_T[x] \subseteq N_T[y]$ or $N_T[y] \subseteq N_T[x]$.

*Self-contained proof of (1)$\Leftrightarrow$(4) (needed explicitly in Lemma 4):*
If $T$ contains an induced $P_4$ ($a-b-c-d$), then on edge $bc$ we have $a \in N_T[b] \setminus N_T[c]$ and $d \in N_T[c] \setminus N_T[b]$; if $T$ contains an induced $C_4$ ($a-b-c-d-a$), then on edge $ab$ we have $d \in N_T[a] \setminus N_T[b]$ and $c \in N_T[b] \setminus N_T[a]$. Thus (4)$\Rightarrow$(1). Conversely, if $T$ is $(C_4, P_4)$-free and $xy \in E(T)$ had $a \in N_T[x] \setminus N_T[y]$ and $b \in N_T[y] \setminus N_T[x]$, then $a \neq b$ and $\{a, x, y, b\}$ induces $C_4$ (if $ab \in E(T)$) or $P_4$ (if $ab \notin E(T)$), contradicting (1). Thus (1)$\Leftrightarrow$(4). Equivalence of (1), (2), and (3) is standard (Wolk 1962, 1965; Golumbic 1978): from (2), recursively placing the universal vertices of each connected component as a chain at the root of a rooted tree yields (3); from (3), in any edge $xy$ where $x$ is an ancestor of $y$, every neighbor of $y$ is comparable to $y$ and hence comparable to $x$, giving $N_T[y] \subseteq N_T[x]$ and thus (4).

Moreover, (3) yields a self-contained **$O(k^2)$-time** exact recognition test for trivially perfect graphs on $k := |V_T|$ vertices (in fact $O(k + |E_T|)$ from adjacency lists of $T$): if $k = 0$, accept; otherwise compute induced degrees and bucket-sort $V_T$ in non-increasing degree order $v_1, \dots, v_k$ ($O(k^2)$ time). Process $i = 1, \dots, k$, letting $N^<(v_i) := N_T(v_i) \cap \{v_1, \dots, v_{i-1}\}$: if $N^<(v_i) = \emptyset$, make $v_i$ a root ($\mathrm{parent}(v_i) := \mathrm{none}$, $\mathrm{depth}(v_i) := 0$); otherwise set $p := \max\{j < i : v_j \in N^<(v_i)\}$ and verify in $O(k)$ time (using a Boolean membership array for $N^<(v_i)$) that $|N^<(v_i)| = \mathrm{depth}(p) + 1$ and every ancestor along $p, \mathrm{parent}(p), \dots$ lies in $N^<(v_i)$, setting $\mathrm{parent}(v_i) := p$ and $\mathrm{depth}(v_i) := \mathrm{depth}(p) + 1$ if so, else reject.
- *($\Rightarrow$)* If $T$ is trivially perfect, let $\mathcal{F}$ be a representing rooted forest (3). True-twin classes ($N_T[a] = N_T[b]$) form unbranched vertical chains in $\mathcal{F}$ (any third vertex $c$ between $a$ and $b$ satisfies $N_T[b] \subseteq N_T[c] \subseteq N_T[a]$, and no side child of $a$ can be incomparable to $b$), so reordering vertices inside each true-twin chain to match $v_1, \dots, v_k$ preserves comparability between all pairs. Because strict ancestry implies $N_T[b] \subseteq N_T[a]$, either $N_T[b] \subsetneq N_T[a]$ (so $\deg_T(a) > \deg_T(b)$) or $a, b$ are true twins (already ordered along their chain); hence every strict ancestor precedes every descendant in $v_1, \dots, v_k$. Thus $N^<(v_i)$ equals the exact ancestor set $\mathrm{Anc}_{\mathcal{F}}(v_i)$ for every $i$. By induction on $i$, the algorithm recovers $\mathrm{parent}(v_i)$ (the unique maximum-index element of $\mathrm{Anc}_{\mathcal{F}}(v_i)$ when non-empty) and $\mathrm{depth}(v_i)$ identically to $\mathcal{F}$, and accepts.
- *($\Leftarrow$)* If the algorithm accepts and constructs a rooted forest $\mathcal{F}'$, we prove by induction on $i$ that $T[\{v_1, \dots, v_i\}]$ equals the comparability graph of $\mathcal{F}'[\{v_1, \dots, v_i\}]$. For $i = 1$ both are $K_1$. For $i \ge 2$, if $N^<(v_i) = \emptyset$ then $v_i$ is a root with no strict ancestors; otherwise its strict-ancestor set $S := \{p, \mathrm{parent}(p), \dots\}$ in $\mathcal{F}'$ has size $\mathrm{depth}(p) + 1 = |N^<(v_i)|$ and satisfies $S \subseteq N^<(v_i)$, forcing $N^<(v_i) = S$. Hence $T$ is the comparability graph of $\mathcal{F}'$, so $T$ is trivially perfect by (3).
- *Complexity:* Bucket-sorting takes $O(k + |E_T|) \le O(k^2)$ time, and step $i$ scans $N_T(v_i)$ twice (to find $p$, mark $N^<(v_i)$, and clear the marks) and walks at most $\mathrm{depth}(p) + 1 = |N^<(v_i)|$ parent pointers, totaling $O(k + |E_T|) \le O(k^2)$ worst-case time. $\square$

---

### Lemma 2 (Clique-Separator Lemma for Minimal Triangulations)

Let $G = (V_G, E_G)$ be a graph, let $K_G \subseteq V_G$ be a clique in $G$, and let $C_1, \dots, C_r$ be the connected components of $G \setminus K_G$. Let $G'$ be **any** minimal triangulation of $G$. Then:
1. $G'$ contains no edge between $C_i$ and $C_j$ for any $i \neq j$.
2. Consequently, every clique $M$ of $G'$ intersects at most one connected component $C_i$ of $G \setminus K_G$.

*Proof.* Let $G''$ be the spanning subgraph of $G'$ obtained by deleting all edges of $G'$ with one endpoint in $C_i$ and the other in $C_j$ for $i \neq j$. Because $C_1, \dots, C_r$ are distinct connected components of $G \setminus K_G$, $G$ has no edges between $C_i$ and $C_j$ ($i \neq j$), so $E(G) \subseteq E(G'') \subseteq E(G')$.

We claim that $G''$ is chordal. Suppose for contradiction that $G''$ contains an induced cycle $Z$ of length $\ell \ge 4$. Since $K_G$ is a clique in $G \subseteq G''$, $Z \not\subseteq K_G$. If $Z$ contained vertices $x \in C_i$ and $y \in C_j$ with $i \neq j$, then the two internally vertex-disjoint paths in $Z$ between $x$ and $y$ would each intersect $K_G$ (as $K_G$ separates $C_i$ from $C_j$ in $G''$), yielding two distinct vertices $k_1, k_2 \in Z \cap K_G$ separated on both arcs of $Z$ by $x$ and $y$. Because $K_G$ is a clique in $G''$, $k_1 k_2$ would be a chord of $Z$, contradicting that $Z$ is induced. Hence $Z$ intersects at most one component $C_i$, so $Z \subseteq K_G \cup C_i$. But $G''[K_G \cup C_i] = G'[K_G \cup C_i]$ is an induced subgraph of the chordal graph $G'$, so it is chordal — contradiction.

Therefore $G''$ is a chordal supergraph of $G$ contained in $G'$. By minimality of $G'$, we have $G'' = G'$, proving (1). Part (2) follows immediately from (1). $\square$

---

### Lemma 3 (Canonical Ancestor Chains and Components of $T \setminus A$)

Let $T = (V_T, E_T)$ be a trivially perfect graph represented by a rooted forest $\mathcal{F}$ on $V_T$ (Lemma 1(3)). For any non-edge $\{u, v\}$ of $T$, define
$$A(u, v) := N_T(u) \cap N_T(v).$$
Then:
1. $A(u, v) = \mathrm{Anc}_{\mathcal{F}}(u) \cap \mathrm{Anc}_{\mathcal{F}}(v)$ is the set of common strict ancestors of $u$ and $v$ in $\mathcal{F}$. In particular, $A(u, v)$ is a **clique** in $T$ and is **upward-closed** in $\mathcal{F}$ (if $a \in A(u, v)$ and $a'$ is an ancestor of $a$ in $\mathcal{F}$, then $a' \in A(u, v)$).
2. Let $A = A(u, v)$ (possibly $A = \emptyset$), and let $C$ be any connected component of $T \setminus A$. Then:
   - **(2a) Uniform ancestor prefix:** Every vertex of $C$ has the exact same neighborhood in $A$, namely $A'_C := N_T(C) \cap A$. Moreover, $A'_C$ is upward-closed in $\mathcal{F}$ (a prefix of the chain $A$), $A'_C$ is complete to $C$ in $T$, and $A \setminus A'_C$ is anti-complete to $C$ in $T$.
   - **(2b) Downward closure:** For every $w \in C$, every descendant of $w$ in $\mathcal{F}$ lies in $C$.
   - **(2c) Existence of a root:** $C$ has a universal vertex $r_C \in C$ (i.e., $C \subseteq N_T[r_C]$).
   - **(2d) Neighborhood containment:** For every $x \in C$, $N_T(x) \subseteq A'_C \cup C$.
   - **(2e) Separation under strict prefix:** If $A'_C \subsetneq A$, then $C$ is also a connected component of $T \setminus A'_C$, and is disjoint from every connected component of $T \setminus A'_C$ intersecting $A \setminus A'_C$ (and in particular disjoint from the component of $T \setminus A'_C$ containing $u$ or $v$).
3. **(Prefix comparability):** Any two upward-closed subsets $P_1, P_2$ of a common chain $A$ in $\mathcal{F}$ are comparable under inclusion ($P_1 \subseteq P_2$ or $P_2 \subseteq P_1$).

*Proof.*
- **(1):** Clearly every common strict ancestor of $u$ and $v$ is adjacent to both $u$ and $v$. Conversely, suppose $x \in N_T(u) \cap N_T(v)$. Since $u \not\sim_T v$, $u$ and $v$ are incomparable in $\mathcal{F}$. If $x$ were a strict descendant of $u$, then since $x \sim_T v$, either $v$ would be a descendant of $x$ (hence a descendant of $u$, contradiction) or $v$ would be an ancestor of $x$ (making both $u$ and $v$ ancestors of $x$, hence comparable in $\mathcal{F}$, contradiction). Thus $x$ is not a descendant of $u$, and by symmetry not a descendant of $v$; as $x \sim_T u$ and $x \sim_T v$, $x$ must be a strict ancestor of both $u$ and $v$. All ancestors of $u$ form a chain in $\mathcal{F}$ (hence a clique in $T$), and transitivity of ancestry makes $A(u, v)$ upward-closed.
- **(2a)–(2d):** For any $x \in T \setminus A$, let $P(x) := \mathrm{Anc}_{\mathcal{F}}(x) \cap A$ (an upward-closed subset of $A$). Note that $N_A(x) = P(x)$: no $a \in A$ can be a descendant of $x$, for otherwise $x$ would be an ancestor of $a \in A$, forcing $x \in A$ by upward closure of $A$. Next, if $xy \in E(T \setminus A)$ with $x$ an ancestor of $y$ in $\mathcal{F}$, then every ancestor of $x$ in $A$ is an ancestor of $y$ in $A$, and conversely no vertex of $A$ can lie strictly between $x$ and $y$ in $\mathcal{F}$ (else $x \in A$ by upward closure). Thus $P(x) = P(y)$. By connectivity of $C$, $P(x)$ is constant across all $x \in C$, equal to $A'_C := N_T(C) \cap A$, establishing (2a). For (2b), if $w \in C$ and $z$ is a descendant of $w$ in $\mathcal{F}$, then $z \notin A$ (else $w \in A$ by upward closure) and $z \sim_T w$, so $z$ lies in the same connected component $C$ of $T \setminus A$. Part (2c) follows from Lemma 1(2) since $C$ is a non-empty connected induced subgraph of $T$. Part (2d) holds because $C$ has no edges to $(T \setminus A) \setminus C$ and $N_A(C) = A'_C$.
- **(2e):** Suppose $A'_C \subsetneq A$. By (2d), $N_T(C) \subseteq A'_C$, so in $T \setminus A'_C$ no vertex of $C$ has any neighbor outside $C$. Because $C$ is connected and disjoint from $A \supseteq A'_C$, $C$ is a connected component of $T \setminus A'_C$. Since $A \setminus A'_C$ is disjoint from $C$, no component of $T \setminus A'_C$ intersecting $A \setminus A'_C$ can meet $C$. Moreover, $u, v \in T \setminus A$ are adjacent to all of $A \setminus A'_C \neq \emptyset$, so $u$ and $v$ lie in the same component of $T \setminus A'_C$ as $A \setminus A'_C$, disjoint from $C$.
- **(3):** All elements of $A$ are linearly ordered by ancestry in $\mathcal{F}$, and any two prefixes of a finite linear order are comparable under $\subseteq$. $\square$

---

### Lemma 4 (Clique-$T$ Collapse Lemma and Exact $O(n^3)$ Wolk `2-SAT` Test)

Let $H = (V, E)$ be an $n$-vertex graph and let $M \subseteq V$ be any subset, with $F := V \setminus M$. Consider the decision problem $\mathrm{CheckCliqueCover}(H, M)$: does there exist a partition $M = K \sqcup S$ such that
1. $K$ is a clique in $H$,
2. $S$ is a clique in $H$, and
3. $H[F \cup S]$ is trivially perfect?

Define the `2-SAT` formula $\Phi(H, M)$ on Boolean variables $\{x_u : u \in M\}$ (interpreting $x_u = \mathsf{true} \iff u \in K$ and $x_u = \mathsf{false} \iff u \in S$) consisting of:
- **(C1)** For every non-edge $\{u, v\}$ of $H[M]$: $(\neg x_u \lor \neg x_v)$ and $(x_u \lor x_v)$.
- **(C2)** For every $u \in M$ such that $H[F \cup \{u\}]$ is not trivially perfect: $(x_u)$.
- **(C3)** For every edge $uv \in E(H[M])$ such that $H[F \cup \{u, v\}]$ is not trivially perfect: $(x_u \lor x_v)$.

Then:
- **(a) Exactness:** $\mathrm{CheckCliqueCover}(H, M)$ is satisfiable if and only if $H[F]$ is trivially perfect and $\Phi(H, M)$ is satisfiable; moreover, any satisfying assignment $x$ of $\Phi(H, M)$ directly yields a valid partition $K := \{u \in M : x_u = \mathsf{true}\}$, $T := V \setminus K = F \cup S$ of $H$ into a clique and a trivially perfect graph.
- **(b) Fast Wolk 2-Clause Criterion:** Suppose $H[F]$, $H[F \cup \{u\}]$, and $H[F \cup \{v\}]$ are all trivially perfect, and $uv \in E(H[M])$. Let $N_F(u) := N_H(u) \cap F$, $N_F(v) := N_H(v) \cap F$, and
  $$D(u) := \{f \in N_F(u) : N_F[f] \subseteq N_F(u)\}, \qquad D(v) := \{f \in N_F(v) : N_F[f] \subseteq N_F(v)\}.$$
  Then $H[F \cup \{u, v\}]$ is trivially perfect if and only if
  $$\bigl(N_F(u) \subseteq N_F(v) \;\land\; N_F(v) \setminus N_F(u) \subseteq D(v)\bigr) \;\lor\; \bigl(N_F(v) \subseteq N_F(u) \;\land\; N_F(u) \setminus N_F(v) \subseteq D(u)\bigr).$$
- **(c) Complexity:** $\mathrm{CheckCliqueCover}(H, M)$ can be solved (returning $K$ or reporting unsatisfiable) in $O(n^3)$ worst-case time.

*Proof.*
- **(a) Exactness:**
  ($\Rightarrow$) Suppose $M = K \sqcup S$ satisfies (1)–(3), and set $x_u = \mathsf{true}$ for $u \in K$, $x_u = \mathsf{false}$ for $u \in S$. Because trivially perfect graphs are hereditary, $F \subseteq F \cup S$ implies $H[F]$ is trivially perfect. Every non-edge $\{u, v\}$ in $M$ cannot lie in the clique $K$ nor in the clique $S$, satisfying (C1). For any $u \in S$, $F \cup \{u\} \subseteq F \cup S$ is trivially perfect, satisfying (C2). For any edge $uv$ with $u, v \in S$, $F \cup \{u, v\} \subseteq F \cup S$ is trivially perfect, satisfying (C3).

  ($\Leftarrow$) Suppose $H[F]$ is trivially perfect and $x$ satisfies $\Phi(H, M)$. Set $K := \{u \in M : x_u = \mathsf{true}\}$ and $S := \{u \in M : x_u = \mathsf{false}\}$. By (C1), both $K$ and $S$ are cliques in $H$. Suppose for contradiction that $H[F \cup S]$ is not trivially perfect; then $H[F \cup S]$ contains an induced subgraph $Z \cong C_4$ or $Z \cong P_4$. Consider $|Z \cap S|$:
  - $|Z \cap S| = 0$: then $Z \subseteq F$, contradicting that $H[F]$ is trivially perfect.
  - $|Z \cap S| = 1$: write $Z \cap S = \{u\}$; then $Z \subseteq F \cup \{u\}$, contradicting (C2) since $x_u = \mathsf{false}$.
  - $|Z \cap S| = 2$: write $Z \cap S = \{u, v\}$; since $S$ is a clique, $uv \in E(H[M])$, and $Z \subseteq F \cup \{u, v\}$, contradicting (C3) since $x_u = x_v = \mathsf{false}$.
  - $|Z \cap S| \ge 3$: since $S$ is a clique, $Z \cap S$ contains a triangle $K_3$, impossible because $\omega(C_4) = \omega(P_4) = 2$.

  Thus $H[F \cup S]$ is trivially perfect, and $V(H) = K \sqcup (F \cup S)$ is a valid $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$-partition of $H$.

- **(b) Fast Wolk 2-Clause Criterion:** Let $G^* := H[F \cup \{u, v\}]$. By Lemma 1(4), $G^*$ is trivially perfect iff every edge $xy \in E(G^*)$ has comparable closed neighborhoods $N_{G^*}[x]$ and $N_{G^*}[y]$.
  ($\Rightarrow$) Suppose $G^*$ is trivially perfect. Applying Lemma 1(4) to $uv \in E(G^*)$ gives $N_{G^*}[u] \subseteq N_{G^*}[v]$ or $N_{G^*}[v] \subseteq N_{G^*}[u]$. By symmetry assume $N_{G^*}[u] \subseteq N_{G^*}[v]$; intersecting with $F$ yields $N_F(u) \subseteq N_F(v)$. For any $f \in N_F(v) \setminus N_F(u)$, we have $fv \in E(G^*)$ and $u \in N_{G^*}[v] \setminus N_{G^*}[f]$ (since $u \sim v$ and $u \not\sim f$), so Lemma 1(4) on $fv$ forces $N_{G^*}[f] \subseteq N_{G^*}[v]$. Intersecting with $F$ gives $N_F[f] \subseteq N_F(v)$, i.e., $f \in D(v)$.

  ($\Leftarrow$) By symmetry assume $N_F(u) \subseteq N_F(v)$ and $N_F(v) \setminus N_F(u) \subseteq D(v)$. We check Lemma 1(4) on every edge $xy \in E(G^*)$:
  1. *$xy = uv$:* $N_{G^*}[u] = N_F(u) \cup \{u, v\} \subseteq N_F(v) \cup \{u, v\} = N_{G^*}[v]$.
  2. *$x = u, y = f \in N_F(u)$:* Since $N_F(u) \subseteq N_F(v)$, we also have $v \sim f$ and $v \sim u$, so $N_{G^*}[u] = N_{F \cup \{u\}}[u] \cup \{v\}$ and $N_{G^*}[f] = N_{F \cup \{u\}}[f] \cup \{v\}$. Comparability holds because $H[F \cup \{u\}]$ is trivially perfect.
  3. *$x = v, y = f \in N_F(v)$:* If $f \in N_F(u)$, then $u \sim f$ and $u \sim v$, so $N_{G^*}[v] = N_{F \cup \{v\}}[v] \cup \{u\}$ and $N_{G^*}[f] = N_{F \cup \{v\}}[f] \cup \{u\}$, comparable since $H[F \cup \{v\}]$ is trivially perfect. If $f \in N_F(v) \setminus N_F(u)$, then $f \in D(v)$, so $N_{G^*}[f] = N_F[f] \cup \{v\} \subseteq N_F(v) \cup \{u, v\} = N_{G^*}[v]$.
  4. *$x = f_1, y = f_2 \in F$ with $f_1 f_2 \in E(F)$:* Write $N_{G^*}[f_i] = N_F[f_i] \cup S_i$ where $S_i := N_H(f_i) \cap \{u, v\}$. Since $N_F(u) \subseteq N_F(v)$, we have $S_1, S_2 \in \{\emptyset, \{v\}, \{u, v\}\}$. If $S_1 = S_2$, adding the identical set preserves comparability from $H[F]$. Otherwise assume by symmetry $S_1 \subsetneq S_2$:
     - If $S_1 = \emptyset, S_2 = \{v\}$, then $N_{G^*}[f_i] = N_{F \cup \{v\}}[f_i]$ ($i = 1, 2$), comparable in $H[F \cup \{v\}]$.
     - If $S_1 = \{v\}, S_2 = \{u, v\}$, then $N_{G^*}[f_i] = N_{F \cup \{u\}}[f_i] \cup \{v\}$ ($i = 1, 2$), comparable in $H[F \cup \{u\}]$.
     - If $S_1 = \emptyset, S_2 = \{u, v\}$, then $v \in N_{F \cup \{v\}}[f_2] \setminus N_{F \cup \{v\}}[f_1]$, so comparability in $H[F \cup \{v\}]$ forces $N_F[f_1] \subseteq N_F[f_2]$; hence $N_{G^*}[f_1] = N_F[f_1] \subseteq N_F[f_2] \cup \{u, v\} = N_{G^*}[f_2]$.

- **(c) Complexity:** Testing whether $H[M]$ is co-bipartite (needed by (C1)) and whether $H[F]$ is trivially perfect takes $O(n^2)$ time. Checking (C2) via the $O(n^2)$ degree-descending forest check of Lemma 1 and precomputing $D(u)$ for each $u \in M$ takes $O(n \cdot n^2) = O(n^3)$ time. For each edge $uv \in E(H[M])$ passing (C2), evaluating the condition in (b) takes $O(n)$ time (using length-$|F|$ characteristic arrays), totaling $O(n^2 \cdot n) = O(n^3)$ time. Finally, $\Phi(H, M)$ has $|M| \le n$ variables and $O(n^2)$ clauses, solvable in $O(n^2)$ time by Tarjan's linear-time `2-SAT` algorithm (Aspvall–Plass–Tarjan 1979). Total time: $O(n^3)$. $\square$

---

## 3. The 3-Set Polynomial Clique-Cover Theorem

Fix an $n$-vertex graph $H = (V, E)$. Compute:
- One deterministic minimal triangulation $H'$ of $H$, and let $\mathcal{F}_0 := \mathrm{mc}(H')$ ($|\mathcal{F}_0| \le n$).
- For every unordered non-edge $e = \{u, v\}$ of $H$ (with canonical ordering $u < v$), set
  $$B_e := N_H(u) \cap N_H(v), \qquad D_e := V(H) \setminus B_e,$$
  compute one deterministic minimal triangulation $D'_e$ of $H[D_e]$, and define
  $$\mathcal{Y}_e := \{B_e\} \;\cup\; \{B_e \cup M_D : M_D \in \mathrm{mc}(D'_e)\}, \qquad |\mathcal{Y}_e| \le n + 1.$$

### Theorem 5 (3-Set Polynomial Clique-Cover Theorem)

Suppose $H = (V, E)$ admits a valid $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$-partition $V(H) = K \sqcup T$ ($K$ a clique, $H[T]$ trivially perfect). Then there exists a subset $M^* \subseteq V(H)$ such that **$K \subseteq M^*$ and $M^* \cap T$ is a clique in $H$**, belonging to one of the following five explicitly enumerated polynomial-size families:
- **(Family 0, $2$ sets):** $M^* = \emptyset$ (when $K = \emptyset$) or $M^* = V(H)$ (when $T$ is a clique).
- **(Family 1, $O(n^2)$ sets):** $M^* = M_H$ for some $M_H \in \mathcal{F}_0$, or $M^* = B_e$ for some non-edge $e$ of $H$.
- **(Family 2, $O(n^4)$ sets):** $M^* = M_H \cap Y_1$ for some $M_H \in \mathcal{F}_0$, non-edge $e_1$ of $H$, and $Y_1 \in \mathcal{Y}_{e_1}$.
- **(Family 3, $O(n^6)$ sets):** $M^* = M_H \cap Y_1 \cap Y_2$ for some $M_H \in \mathcal{F}_0$, non-edge $e_1 = \{u_1, v_1\} \subseteq M_H$ ($u_1 < v_1$), $Y_1 \in \mathcal{Y}_{e_1}$, vertex $z_2 \in (M_H \cap Y_1) \setminus N_H[u_1]$, and $Y_2 \in \mathcal{Y}_{\{u_1, z_2\}}$.
- **(Family 4, $O(n^7)$ sets):** $M^* = Y_1 \cap Y_2$ or $M^* = Y_1 \cap Y_2 \cap Y_3$ for two non-edges $e_1 = \{u_1, v_1\}$, $e_2 = \{u_2, v_2\}$ of $H$ ($u_1 < v_1$, $u_2 < v_2$) satisfying $u_1 \neq u_2$, $u_1 u_2 \notin E(H)$, and $e_1, e_2 \subseteq M_H$ for some $M_H \in \mathcal{F}_0$, with $Y_1 \in \mathcal{Y}_{e_1}$, $Y_2 \in \mathcal{Y}_{e_2}$, and $Y_3 \in \mathcal{Y}_{\{u_1, u_2\}}$.

*Proof.* Let $V(H) = K \sqcup T$ be any valid partition, and fix a rooted forest $\mathcal{F}$ representing $H[T]$ (Lemma 1(3)).

- **Step 0 (Trivial cases):** If $K = \emptyset$, then $M^* = \emptyset$ (Family 0) satisfies $K \subseteq M^*$ and $M^* \cap T = \emptyset$. If $T$ is a clique, then $M^* = V(H)$ (Family 0) works. Assume henceforth $K \neq \emptyset$ and $T$ is not a clique.

- **Step 1 (Initial triangulation $H'$):** Since $K$ is a clique in $H \subseteq H'$, there exists a maximal clique $M_H \in \mathcal{F}_0 = \mathrm{mc}(H')$ with $K \subseteq M_H$. Set $T_0 := M_H \cap T$. If $T_0$ is a clique in $H$, then $M^* = M_H$ (Family 1) works and we are done.

- **Step 2 (Maximal common-ancestor chains inside $T_0$):** Assume $T_0$ contains at least one non-edge. For every non-edge $\{u, v\} \subseteq T_0$, Lemma 3(1) shows that $A(u, v) := N_T(u) \cap N_T(v) = N_H(u) \cap N_H(v) \cap T$ is the upward-closed chain of common strict ancestors of $u$ and $v$ in $\mathcal{F}$ (a clique in $T$). Let $\mathcal{A}_{\max}$ be the non-empty collection of inclusion-maximal sets in $\{A(u, v) : \{u, v\} \subseteq T_0,\; uv \notin E(H)\}$.

- **Step 3 (Constructing $Y_A \in \mathcal{Y}_{e_A}$ for each $A \in \mathcal{A}_{\max}$):** For each $A \in \mathcal{A}_{\max}$, choose a representative non-edge $e_A = \{u_A, v_A\} \subseteq T_0 \subseteq M_H$ ($u_A < v_A$) with $A(u_A, v_A) = A$. Then
  $$B_{e_A} = N_H(u_A) \cap N_H(v_A) = (K \cap B_{e_A}) \sqcup A, \qquad D_{e_A} = V(H) \setminus B_{e_A} = (K \cap D_{e_A}) \sqcup (T \setminus A).$$
  - If $K \cap D_{e_A} = \emptyset$, then $K \subseteq B_{e_A}$ and $B_{e_A} \cap T = A$ is a clique, so $M^* = B_{e_A}$ (Family 1) works and we are done.
  - Otherwise, $K \cap D_{e_A}$ is a non-empty clique in $H[D_{e_A}] \subseteq D'_{e_A}$, so there exists a maximal clique $M_A \in \mathrm{mc}(D'_{e_A})$ containing $K \cap D_{e_A}$. Set $Y_A := B_{e_A} \cup M_A \in \mathcal{Y}_{e_A}$; clearly $K = (K \cap B_{e_A}) \cup (K \cap D_{e_A}) \subseteq Y_A$. By Lemma 2 applied to $H[D_{e_A}]$ with clique separator $K \cap D_{e_A}$, the set $M_A \cap (T \setminus A)$ is contained in at most one connected component $C_A$ of $T \setminus A$ (set $C_A := \emptyset$ if $M_A \cap (T \setminus A) = \emptyset$). Thus $Y_A \cap T \subseteq A \cup C_A$.

- **Step 4 (Immediate win cases for any $A \in \mathcal{A}_{\max}$):** Suppose for some $A \in \mathcal{A}_{\max}$ one of the following holds:
  - **Case 4(a):** $C_A = \emptyset$ or $M_H \cap M_A \cap C_A = \emptyset$.
    Then $(M_H \cap Y_A) \cap T = (M_H \cap A) \cup (M_H \cap M_A \cap C_A) \subseteq A$, which is a clique, while $K \subseteq M_H \cap Y_A$. Thus $M^* = M_H \cap Y_A$ (Family 2) works.
  - **Case 4(b):** $C_A \neq \emptyset$ and $A'_A := N_T(C_A) \cap A$ equals $A$ (i.e., $A$ is complete to $C_A$; note this automatically includes the case $A = \emptyset$).
    We claim $M_H \cap C_A$ is a clique. Suppose for contradiction that $M_H \cap C_A$ contained a non-edge $\{x, y\}$. By Lemma 3(2c), $C_A$ has a universal vertex $r \in C_A$. Since $x \not\sim_H y$, $r \notin \{x, y\}$ and $r$ is adjacent to both $x$ and $y$, so $r \in A(x, y)$. Moreover every vertex of $A = A'_A$ is adjacent to all of $C_A \supseteq \{x, y\}$, so $A \cup \{r\} \subseteq A(x, y)$. Since $r \in C_A \subseteq T \setminus A$, we obtain $A \subsetneq A(x, y)$, contradicting the maximality of $A \in \mathcal{A}_{\max}$! Hence $M_H \cap C_A$ is a clique. Since $A$ is a clique complete to $C_A$, $(M_H \cap Y_A) \cap T \subseteq A \cup (M_H \cap C_A)$ is a clique, and $M^* = M_H \cap Y_A$ (Family 2) works.
  - **Case 4(c):** $C_A \neq \emptyset$, $M_H \cap M_A \cap C_A \neq \emptyset$, $A'_A := N_T(C_A) \cap A \subsetneq A$, and $M_H \cap C_A$ is a clique.
    Set $Z_1 := M_H \cap Y_A \supseteq K$, so $Z_1 \cap T \subseteq (M_H \cap A) \cup (M_H \cap C_A)$. Pick any vertex $z_2 \in M_H \cap M_A \cap C_A \subseteq Z_1$. Recall $u_A \in T \setminus A$ is adjacent to all of $A$, and in particular to $A \setminus A'_A \neq \emptyset$. By Lemma 3(2e), $C_A$ and $u_A$ lie in distinct connected components of $T \setminus A'_A$, so $u_A z_2 \notin E(H)$ (hence $z_2 \in Z_1 \setminus N_H[u_A]$).
    We verify $A(u_A, z_2) = A'_A$: every $a \in A'_A$ is a strict ancestor of both $u_A$ (since $A'_A \subsetneq A \subseteq \mathrm{Anc}_{\mathcal{F}}(u_A)$) and $z_2 \in C_A$, so $A'_A \subseteq A(u_A, z_2)$; conversely, any $w \in A(u_A, z_2)$ is adjacent in $T$ to $z_2 \in C_A$, hence $w \in A'_A \cup C_A$ by Lemma 3(2d), and $w \notin C_A$ because otherwise $u_A$ (being a descendant of $w$) would lie in $C_A$ by Lemma 3(2b), contradicting $u_A \notin C_A$. Thus $A(u_A, z_2) = A'_A$.
    Now choose $Y_2 \in \mathcal{Y}_{\{u_A, z_2\}}$ with $K \subseteq Y_2$ (either $B_{\{u_A, z_2\}}$ if $K \subseteq B_{\{u_A, z_2\}}$, or $B_{\{u_A, z_2\}} \cup M_{D_2}$ for a maximal clique $M_{D_2} \in \mathrm{mc}(D'_{\{u_A, z_2\}})$ containing $K \setminus B_{\{u_A, z_2\}}$). Since $B_{\{u_A, z_2\}} \cap T = A'_A$ and (by Lemma 2) $M_{D_2} \cap (T \setminus A'_A)$ meets at most one connected component of $T \setminus A'_A$, Lemma 3(2e) implies that $Y_2 \cap (T \setminus A'_A)$ meets at most one of $A \setminus A'_A$ and $C_A$. Therefore $(Z_1 \cap Y_2) \cap T$ is contained either in $A'_A \cup (M_H \cap (A \setminus A'_A)) \subseteq A$ or in $A'_A \cup (M_H \cap C_A)$ — both of which are cliques in $H$! Hence $M^* = M_H \cap Y_A \cap Y_2$ (Family 3) works.

- **Step 5 (Extremal minimal side-branch argument):** Assume that none of Cases 4(a)–(c) holds for any $A \in \mathcal{A}_{\max}$. Then for **every** $A \in \mathcal{A}_{\max}$:
  $$C_A \neq \emptyset, \qquad A'_A := N_T(C_A) \cap A \subsetneq A, \qquad \text{and } M_H \cap C_A \text{ is NOT a clique.}$$
  Since $\mathcal{A}_{\max}$ is finite and non-empty, choose **$A^* \in \mathcal{A}_{\max}$ minimizing $|C_{A^*}|$**. Let $e_1 = \{u^*, v^*\} := e_{A^*} \subseteq M_H$ ($u^* < v^*$), $Y_1 := Y_{A^*} \in \mathcal{Y}_{e_1}$, $C^* := C_{A^*}$, and $A'_* := A'_{A^*} \subsetneq A^*$.

  Since $M_H \cap C^*$ is not a clique, pick a non-edge $\{x, y\} \subseteq M_H \cap C^*$. By Lemma 3(2c), $C^*$ has a universal vertex $r \in C^*$; since $x \not\sim_H y$, $r \notin \{x, y\}$ and $r \in A(x, y)$. Moreover every vertex of $A'_*$ is complete to $C^* \supseteq \{x, y\}$, so $A'_* \cup \{r\} \subseteq A(x, y)$. Choose an inclusion-maximal element **$A_2 \in \mathcal{A}_{\max}$** with $A(x, y) \subseteq A_2$, with representative non-edge $e_2 = \{u_2, v_2\} := e_{A_2} \subseteq M_H$ ($u_2 < v_2$), $Y_2 := Y_{A_2} \in \mathcal{Y}_{e_2}$, $C_2 := C_{A_2}$, and $A'_2 := A'_{A_2} \subsetneq A_2$.

  We first locate $u_2, v_2, A_2$ relative to $C^*$:
  - Since $r \in A(x, y) \subseteq A_2 = A(u_2, v_2)$, $r \in C^*$ is a strict ancestor of both $u_2$ and $v_2$ in $\mathcal{F}$. By Lemma 3(2b), **$u_2, v_2 \in C^*$**.
  - Every vertex $w \in A_2 = A(u_2, v_2)$ is adjacent in $T$ to $u_2 \in C^*$, so by Lemma 3(2d), $w \in A'_* \cup C^*$. Together with $A'_* \cup \{r\} \subseteq A_2$ and $r \in C^*$ ($r \notin A'_*$), we obtain:
    $$A'_* \subsetneq A_2 \subseteq A'_* \cup C^*, \qquad r \in A_2 \setminus A'_* \subseteq C^*.$$

  Now both $A'_*$ and $A'_2$ are upward-closed subsets of the single chain $A_2$ in $\mathcal{F}$, so by Lemma 3(3) they are comparable: either $A'_* \subsetneq A'_2$ or $A'_2 \subseteq A'_*$.

  - **Subcase 5(i): $A'_* \subsetneq A'_2$ (impossible by minimality of $|C^*|$).**
    Pick any vertex $w \in A'_2 \setminus A'_*$. Since $A'_2 \subsetneq A_2 \subseteq A'_* \cup C^*$, we have $w \in C^*$. Every vertex $z \in C_2$ is adjacent in $T$ to $w \in A'_2$, and $z \notin A_2$ (as $C_2 \subseteq T \setminus A_2$), so $z$ cannot be an ancestor of $w \in A_2$ (by upward closure of $A_2$). Hence every $z \in C_2$ is a strict descendant of $w \in C^*$ in $\mathcal{F}$, which by Lemma 3(2b) forces $C_2 \subseteq C^*$. Because $w \in C^*$ and $w \in A_2$ while $C_2 \cap A_2 = \emptyset$, we have $w \in C^* \setminus C_2$, so $|C_2| < |C^*|$ — contradicting the minimality of $|C^*|$ over $\mathcal{A}_{\max}$!

  - **Subcase 5(ii): $A'_2 \subseteq A'_*$.**
    First, we prove **$C^* \cap C_2 = \emptyset$**: suppose $z \in C^* \cap C_2$. Recall $r \in C^*$ is universal in $C^*$ and $r \in A_2 \setminus A'_*$. Since $z \in C_2 \subseteq T \setminus A_2$, we have $z \neq r$, so $z \sim_T r$. Thus $r \in N_T(C_2) \cap A_2 = A'_2 \subseteq A'_*$, contradicting $r \in C^*$ and $C^* \cap A'_* = \emptyset$.

    Now compute $(Y_1 \cap Y_2) \cap T$. Since $Y_1 \cap T \subseteq A^* \cup C^*$ and $Y_2 \cap T \subseteq A_2 \cup C_2$:
    - $A^* \cap A_2 = A'_*$ (since $A_2 \subseteq A'_* \cup C^*$ and $A^* \cap C^* = \emptyset$);
    - $C^* \cap A_2 = A_2 \setminus A'_*$;
    - $A^* \cap C_2 \subseteq A^* \setminus A'_*$ (since $C_2 \cap A_2 = \emptyset$ and $A'_* \subsetneq A_2$);
    - $C^* \cap C_2 = \emptyset$.

    Therefore,
    $$(Y_1 \cap Y_2) \cap T \;\subseteq\; A'_* \;\sqcup\; (A^* \setminus A'_*) \;\sqcup\; (A_2 \setminus A'_*).$$
    Notice that $u^* \in T \setminus A^*$ is adjacent to $A^* \setminus A'_* \neq \emptyset$, while $u_2 \in C^*$. By Lemma 3(2e), $u^*$ and $u_2$ lie in distinct connected components of $T \setminus A'_*$, so $u^* \neq u_2$ and $u^* u_2 \notin E(H)$. By the exact same 2-line check as in Case 4(c), $A(u^*, u_2) = A'_*$: every $a \in A'_*$ is a strict ancestor of both $u^*$ and $u_2$, while any $w \in A(u^*, u_2)$ lies in $A'_* \cup C^*$ (as $w \sim_T u_2 \in C^*$) and cannot lie in $C^*$ (else $u^*$, being a descendant of $w$, would lie in $C^*$ by Lemma 3(2b)).

    Choose $Y_3 \in \mathcal{Y}_{\{u^*, u_2\}}$ with $K \subseteq Y_3$ (either $B_{\{u^*, u_2\}}$ if $K \subseteq B_{\{u^*, u_2\}}$, or $B_{\{u^*, u_2\}} \cup M_{D_3}$ for $M_{D_3} \in \mathrm{mc}(D'_{\{u^*, u_2\}})$ containing $K \setminus B_{\{u^*, u_2\}}$). Since $B_{\{u^*, u_2\}} \cap T = A'_*$ and $Y_3 \cap (T \setminus A'_*)$ meets at most one connected component of $T \setminus A'_*$ (Lemma 2), and since $A^* \setminus A'_*$ and $A_2 \setminus A'_* \subseteq C^*$ lie in **distinct** connected components of $T \setminus A'_*$ (Lemma 3(2e)), the set $Y_3 \cap (T \setminus A'_*)$ intersects at most one of $A^* \setminus A'_*$ and $A_2 \setminus A'_*$. Hence
    $$(Y_1 \cap Y_2 \cap Y_3) \cap T \;\subseteq\; \text{either } A^* \text{ or } A_2,$$
    both of which are cliques in $H$, while $K \subseteq Y_1 \cap Y_2 \cap Y_3$! Thus $M^* = Y_1 \cap Y_2 \cap Y_3$ (Family 4) satisfies all required properties. $\square$

---

## 4. Complete Deterministic $O(n^{10})$ Algorithm and Proof of Theorem 1

### Algorithm `Recognize_O_Free_2K2_P4(G)`

**Input:** An $n$-vertex graph $G = (V, E_G)$.  
**Output:** A valid partition $V(G) = I \sqcup Q$ ($I$ independent set, $G[Q]$ $(2K_2, P_4)$-free), or `NO`.

1. Form the complement graph $H := \overline{G}$ ($O(n^2)$ time).
2. **Stage 0 (Family 0):**
   - If $H$ is trivially perfect, return $(I = \emptyset,\; Q = V)$.
   - Run $\mathrm{CheckCliqueCover}(H, V)$; if it returns $K$, return $(I = K,\; Q = V \setminus K)$.
3. **Preprocessing Minimal Triangulations:**
   - Compute a minimal triangulation $H'$ of $H$ via `MCS-M` ($O(n^3)$ time) and extract $\mathcal{F}_0 := \mathrm{mc}(H')$ ($|\mathcal{F}_0| \le n$).
   - For every unordered non-edge $e = \{u, v\} \notin E(H)$ ($u < v$): set $B_e := N_H(u) \cap N_H(v)$, $D_e := V \setminus B_e$, compute a minimal triangulation $D'_e$ of $H[D_e]$ via `MCS-M` ($O(n^3)$ time), and store $\mathcal{Y}_e := \{B_e\} \cup \{B_e \cup M_D : M_D \in \mathrm{mc}(D'_e)\}$ ($|\mathcal{Y}_e| \le n + 1$).
4. **Stage 1 (Family 1):** For every $M \in \mathcal{F}_0 \cup \{B_e : e \notin E(H)\}$, run $\mathrm{CheckCliqueCover}(H, M)$; if it returns $K$, return $(I = K,\; Q = V \setminus K)$.
5. **Stage 2 (Family 2):** For every $M_H \in \mathcal{F}_0$, non-edge $e_1 \notin E(H)$, and $Y_1 \in \mathcal{Y}_{e_1}$, run $\mathrm{CheckCliqueCover}(H, M_H \cap Y_1)$; if it returns $K$, return $(I = K,\; Q = V \setminus K)$.
6. **Stage 3 (Family 3):** For every $M_H \in \mathcal{F}_0$, non-edge $e_1 = \{u_1, v_1\} \subseteq M_H$ ($u_1 < v_1$), $Y_1 \in \mathcal{Y}_{e_1}$, vertex $z_2 \in (M_H \cap Y_1) \setminus N_H[u_1]$, and $Y_2 \in \mathcal{Y}_{\{u_1, z_2\}}$, run $\mathrm{CheckCliqueCover}(H, M_H \cap Y_1 \cap Y_2)$; if it returns $K$, return $(I = K,\; Q = V \setminus K)$.
7. **Stage 4 (Family 4):** Collect all unordered pairs $\{e_1, e_2\}$ of distinct non-edges of $H$ (say $e_1 = \{u_1, v_1\}$, $e_2 = \{u_2, v_2\}$ with $u_1 < v_1$, $u_2 < v_2$) such that $u_1 \neq u_2$, $u_1 u_2 \notin E(H)$, and $e_1 \cup e_2 \subseteq M_H$ for at least one $M_H \in \mathcal{F}_0$. (There are at most $\binom{\binom{n}{2}}{2} = O(n^4)$ such pairs $\{e_1, e_2\}$.) For each such pair $\{e_1, e_2\}$, each $Y_1 \in \mathcal{Y}_{e_1}$, each $Y_2 \in \mathcal{Y}_{e_2}$, and each $Y_3 \in \mathcal{Y}_{\{u_1, u_2\}}$, run $\mathrm{CheckCliqueCover}(H, Y_1 \cap Y_2)$ and $\mathrm{CheckCliqueCover}(H, Y_1 \cap Y_2 \cap Y_3)$; if either returns $K$, return $(I = K,\; Q = V \setminus K)$.
8. If no candidate succeeds, return `NO`.

### Proof of Correctness and Running Time (Proof of Theorem 1)

- **Soundness (Zero False Positives):** The algorithm returns $(I = K, Q = V \setminus K)$ only when $H$ is trivially perfect ($K = \emptyset$) or $\mathrm{CheckCliqueCover}(H, M)$ returns a clique $K \subseteq M$. By Lemma 4(a), $K$ is a clique in $H$ and $H[V \setminus K]$ is trivially perfect, hence in $G = \overline{H}$, $I = K$ is an independent set and $G[Q]$ is $(2K_2, P_4)$-free.
- **Completeness (Zero False Negatives):** If $G$ is $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable, then $H = \overline{G}$ admits a partition $V(H) = K \sqcup T$ into a clique and a trivially perfect graph. By Theorem 5, at least one candidate $M^*$ enumerated in Stages 0–4 satisfies $K \subseteq M^*$ and $M^* \cap T$ is a clique in $H$. By Lemma 4(a), $\mathrm{CheckCliqueCover}(H, M^*)$ succeeds and returns a valid partition.
- **Running Time:**
  - Complementation: $O(n^2)$.
  - Preprocessing (`MCS-M` and maximal-clique extraction on $H$ and on at most $\binom{n}{2}$ subgraphs $H[D_e]$): $O(n^2 \cdot n(n+m)) = O(n^3(n+m)) \le O(n^5)$.
  - Candidate counts: Stage 0 ($2$), Stage 1 ($O(n^2)$), Stage 2 ($O(n^4)$), Stage 3 ($O(n \cdot n^2 \cdot n \cdot n \cdot n) = O(n^6)$), Stage 4 ($O(n^4 \cdot n \cdot n \cdot n) = O(n^7)$).
  - Cost per candidate via Lemma 4(c): $O(n^3)$.
  - Total worst-case time: $O(n^5 + n^7 \cdot n^3) = O(n^{10})$. $\square$

---

## 5. Independent Computational Verification

The standalone pure-integer verifier `verify.py` (`1,428` lines, `imports == ['ast']`, `nodes=12713`, arithmetic restricted strictly to `Add`/`Sub`/`Mult`, `Not`/`USub` unary ops, zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 9, `float`/`complex` names solely at line 37 — error message line 38 — inside `ast_self_audit()`) independently checks every component of the proof and the full blind algorithm (note: `verify.py` implements `is_tp_deg_forest` using the exact $O(|V_T|^2)$ degree-descending rooted-forest check of Lemma 1, and implements `mcs_m` using BFS-per-label while the asymptotic $O(n(n+m))$ bound cites Berry et al. 2004):

1. **AST self-audit:** confirms zero forbidden imports, zero floats, and only `+`, `-`, `*`.
2. **MCS-M minimal triangulation audit:** verifies both chordality and strict fill-edge minimality (every single fill edge is indispensable) across $60$ graphs ($287$ fill edges tested individually).
3. **Clique-Separator Lemma:** verifies zero cross-component fill edges across $100$ constructed graphs $K \sqcup (C_1 + \dots + C_r)$.
4. **Fast $O(n^3)$ Wolk `CheckCliqueCover` cross-check:** verifies $200/200$ exact agreement against the naive $O(n^4)$ reference check, with direct 4-tuple verification in both $H$ and $G = \overline{H}$.
5. **Exhaustive blind end-to-end check ($n = 1, \dots, 5$):** all $1 + 2 + 8 + 64 + 1024 = 1{,}099$ labeled graphs matched $100\%$ against exact Bron–Kerbosch brute force, with 4-tuple verification in both $H$ and $G = \overline{H}$.
6. **Random blind end-to-end check ($n = 6, \dots, 11$):** $600$ pseudo-random graphs ($476$ `YES`, $124$ `NO`), $0$ false positives, $0$ false negatives.
7. **Hard `NO` benchmarks ($12$ graphs up to $n = 18$):** $C_6$, $C_7$, $K_{3,3}$, four small 3-clause traps (`FP7_0`, `FP7_1`, `FP9_0`, `FP10_0`), Petersen, $C_5 \vee C_5$, and the vertex-transitive high-density complements $\overline{M_{16}}$, $\overline{M_{18}}$, and $\overline{C_9 + C_9}$ — all $12$ confirmed `NO` by both the polynomial algorithm and brute force.
8. **Hard `YES` blind benchmarks ($11$ graphs up to $n = 48$):** $\overline{C_7}$, $\overline{C_8}$, $\overline{Q_3}$, $P_4 \vee P_4$, $C_4 \vee C_4$, `n9_miss_elim`, 12-vertex deep threshold chain, 24-vertex cycle-bipartite star flower (`cyc_4_2_m3_u1`), 22-vertex asymmetric 2-tree (`asym_2tree`), 20-vertex nested cycle-star (`nested_cyc`), and 48-vertex `DOUBLE_CYC` — all $11$ solved blindly under random vertex permutations with verified witnesses.
9. **Constructive Proof Oracle (Steps 1–5 of Theorem 5):** verifies the constructive case-by-case witness extraction across $300$ random $(\mathcal{K}, \mathrm{TP})$ graphs and $160$ adversarial trap runs (including a 15-vertex symmetric 2-branch planted trap forcing `Step5_3set` and `Step4c_3set`) with randomized per-pair minimal triangulation tie-breaking (`0` failures; exercises `K_empty`, `Step1_MH`, `Step3_BA`, `Step4a`, `Step4b`, `Step4c_2set`, `Step4c_3set`, `Step5_2set`, and `Step5_3set`).

### Exact Raw Verifier Output

Command:
```text
.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py
```

Raw stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast'] nodes=12713
CHECK1_MIN_TRIANGULATION=PASS graphs=60 fill_edges_minimality_checked=287
CHECK2_CLIQUE_SEPARATOR_LEMMA=PASS graphs=100
CHECK3_WOLK_2SAT_FAST_VS_NAIVE=PASS pairs=200 yes=46
CHECK4_EXHAUSTIVE_N1_TO_5=PASS graphs=1099 yes=1099
CHECK5_RANDOM_BLIND_N6_TO_11=PASS graphs=600 yes=476 no=124
CHECK6_HARD_NO_BENCHMARKS=PASS count=12 bruteforce_confirmed=12
CHECK7_HARD_YES_BLIND_BENCHMARKS=PASS count=11 stages=[('Stage0_cobip', 4), ('Stage1_MH', 2), ('Stage2_MH_Y1', 3), ('Stage2_Y1', 2)]
CHECK8_CONSTRUCTIVE_PROOF_ORACLE=PASS random=300 traps=160
  random_cases=[('K_empty', 42), ('Step1_MH', 181), ('Step3_BA', 27), ('Step4a', 37), ('Step4b', 11), ('Step4c_2set', 1), ('Step4c_3set', 1)]
  trap_cases=[('Step1_MH', 43), ('Step4a', 83), ('Step4c_3set', 4), ('Step5_2set', 19), ('Step5_3set', 11)]
ALL_CHECKS_PASSED
```

---

## Scope and Non-Claims

- **Claimed result:** Deterministic $O(n^{10})$ recognition and explicit witness-construction algorithm placing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graph recognition (equivalently $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$-colorable recognition in the complement) in $\mathsf{P}$.
- **No optimality claim:** No claim is made that the exponent $10$ in $O(n^{10})$ is optimal, nor is a forbidden-induced-subgraph characterization of the class claimed.
- **No generalization claim:** The proof does not settle recognition complexity for other open $(\mathcal{P}, \mathcal{Q})$-colorable classes beyond $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$ (and its complement $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$).
- **Finite verification scope:** `verify.py` performs finite exact pure-integer checks on $n \le 5$ exhaustively (`1,099` graphs), `600` random graphs on $n = 6 \dots 11$, `12` hard `NO` benchmarks up to $n = 18$, `11` blind hard `YES` benchmarks up to $n = 48$, `60` minimal-triangulation checks (`287` fill edges), `100` clique-separator checks, `200` fast-vs-naive Wolk `2-SAT` pairs, and `460` constructive proof-oracle runs (`300` random + `160` adversarial trap runs). General correctness follows from the analytic proofs in Sections 2–4.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.

---

## 6. References

1. V. E. Alekseev, A. Farrugia, and V. V. Lozin, *New Results on Generalized Graph Coloring*, *Discrete Mathematics & Theoretical Computer Science* **6**(2) (2004), 215–222 (`doi:10.46298/dmtcs.311`).
2. B. Aspvall, M. F. Plass, and R. E. Tarjan, *A linear-time algorithm for testing the truth of certain quantified boolean formulas*, *Information Processing Letters* **8**(3) (1979), 121–123.
3. A. Berry, J. R. S. Blair, P. Heggernes, and B. W. Peyton, *Maximum cardinality search for computing minimal triangulations of graphs*, *Algorithmica* **39** (2004), 287–298.
4. K. K. Dabrowski, V. V. Lozin, and J. Stacho, *Stable-$\Pi$ partitions of graphs*, *Discrete Applied Mathematics* **182** (2015), 104–114.
5. G. A. Dirac, *On rigid circuit graphs*, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* **25** (1961), 71–76.
6. E. M. Eschen and X. Wang, *Algorithms for unipolar and generalized split graphs*, *Discrete Applied Mathematics* **162** (2014), 195–201.
7. D. R. Fulkerson and O. A. Gross, *Incidence matrices and interval graphs*, *Pacific Journal of Mathematics* **15**(3) (1965), 835–855.
8. M. C. Golumbic, *Trivially perfect graphs*, *Discrete Mathematics* **24**(1) (1978), 105–107.
9. D. J. Rose, R. E. Tarjan, and G. S. Lueker, *Algorithmic aspects of vertex elimination on graphs*, *SIAM Journal on Computing* **5**(2) (1976), 266–283.
10. E. S. Wolk, *The comparability graph of a tree*, *Proceedings of the American Mathematical Society* **13**(5) (1962), 789–795; *A note on "The comparability graph of a tree"*, *Proceedings of the American Mathematical Society* **16**(1) (1965), 17–20.
