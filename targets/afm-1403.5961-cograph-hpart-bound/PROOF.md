# Proof: Explicit Computable Bound and Algorithm for Forbidden Induced Cographs of $(H_1, \dots, H_k)$-Partitioning

## Statement

We resolve the open problem in Section 5 (*Further Work*, `L2044–2047`) of Abu-Khzam, Feghali, and Müller, *"Partitioning a graph into disjoint cliques and a triangle-free graph"* (`arXiv:1403.5961v6`, *Discrete Applied Mathematics* **190–191** (2015), 1–12, `doi:10.1016/j.dam.2015.03.015`):

> Given a finite sequence $(H_1, \dots, H_k)$ of cographs, can we compute the finite set $F$ of cographs such that for every cograph $G$, the vertices of $G$ can be partitioned into $V_1, \dots, V_k$ such that $G[V_i]$ is $H_i$-free if and only if $G$ is $F$-free? By Damaschke's result we know that such a finite set $F$ of forbidden induced subgraphs exists. It would be enough to prove a recursive bound on the size of the graphs in $F$.

*(Implicitly in Section 3 of `arXiv:1403.5961v6`, parts $V_i$ are allowed to be empty, and all graphs are finite simple undirected graphs. See Remark 2 below for the identical variant where all parts $V_i$ must be nonempty.)*

**Theorem.** Let $\vec{H} = (H_1, \dots, H_k)$ be a finite sequence of finite cographs. Call a graph $G$ *$\vec{H}$-partitionable* if $V(G)$ admits a partition into pairwise disjoint (possibly empty) subsets $V_1, \dots, V_k$ such that $G[V_i]$ contains no induced subgraph isomorphic to $H_i$ for every $i \in \{1, \dots, k\}$. Let $F(\vec{H})$ be the set of isomorphism types of minimal non-$\vec{H}$-partitionable cographs (cographs $M$ that are not $\vec{H}$-partitionable, while every proper induced subgraph of $M$ is $\vec{H}$-partitionable).

1. If $k = 0$, then $F(\vec{H}) = \{K_1\}$ (assuming $K_0$ is the unique empty graph; if restricting to nonempty cographs, $F = \{K_1\}$ as well).
2. If some $H_i$ is the empty graph $K_0$, then no graph is $H_i$-free, so $F(\vec{H}) = \{K_0\}$ (or $\{K_1\}$ if restricting to nonempty cographs).
3. Otherwise ($k \ge 1$ and $|V(H_i)| \ge 1$ for all $i$), let
   - $h = \max_{1 \le i \le k} |V(H_i)| \ge 1$,
   - $s_i = |\mathrm{Sub}(H_i)| \le 2^{|V(H_i)|} - 1$, where $\mathrm{Sub}(H_i)$ is the set of isomorphism types of all **nonempty** induced subgraphs of $H_i$,
   - $P = \prod_{i=1}^k 2^{s_i}$,
   - $N = 2^P$,
   - $R = h \cdot P \cdot N$.

   Then every $M \in F(\vec{H})$ satisfies the explicit elementary (3-exponential) bound
   $$|V(M)| \le B(\vec{H}) := R^{N - 1}.$$
   Consequently, $F(\vec{H})$ is finite and computable (by enumerating all cographs on at most $B(\vec{H})$ vertices, testing $\vec{H}$-partitionability, and keeping the minimal failing ones), and for every cograph $G$, $G$ is $\vec{H}$-partitionable if and only if $G$ is $F(\vec{H})$-free.

*(Note: replacing $s_i$ by $2^{|V(H_i)|} - 1$ gives an even simpler closed-form primitive-recursive upper bound depending only on $(|V(H_1)|, \dots, |V(H_k)|)$.)*

---

## Proof

Cases 1 and 2 are immediate: if $k = 0$, $K_0$ has the empty partition and every nonempty cograph contains $K_1$; if some $H_i = K_0$, every graph contains $K_0$ as an induced subgraph (even $G[V_i]$ for $V_i = \emptyset$), so no graph is $\vec{H}$-partitionable. Assume henceforth that $k \ge 1$ and $|V(H_i)| \ge 1$ for every $i \in \{1, \dots, k\}$. In particular, $K_0$ is $\vec{H}$-partitionable (via $V_1 = \dots = V_k = \emptyset$), so every $M \in F(\vec{H})$ has $|V(M)| \ge 1$.

For two vertex-disjoint graphs $X$ and $Y$, denote their *disjoint union* by $X \sqcup Y$ and their *join* (disjoint union plus all edges between $V(X)$ and $V(Y)$) by $X \bowtie Y$. Recall that every nonempty cograph $G$ admits a rooted *cotree* $T$ whose leaves are bijectively labeled by $V(G)$, whose internal nodes are labeled $\sqcup$ or $\bowtie$ (alternating along every root-to-leaf path), and where every internal node has at least $2$ children; for each node $u$ of $T$, the subgraph $G_u$ of $G$ induced by the leaves in the subtree rooted at $u$ is obtained by applying the operation at $u$ to the graphs of its children.

For a graph $A$ and a graph $H$, write $A \hookrightarrow_{\mathrm{ind}} H$ if $A$ is isomorphic to an induced subgraph of $H$, and denote the isomorphism type of a graph $S$ by $[S]$.

### Step 1: Finite compositional signatures on cographs

For each $i \in \{1, \dots, k\}$, let $\mathrm{Sub}(H_i)$ be the finite set of isomorphism types of all nonempty induced subgraphs of $H_i$, so $1 \le s_i := |\mathrm{Sub}(H_i)| \le 2^{|V(H_i)|} - 1$. Define the *profile space*
$$\mathrm{Prof}(\vec{H}) := \prod_{i=1}^k 2^{\mathrm{Sub}(H_i)},$$
which has exact cardinality $P = \prod_{i=1}^k 2^{s_i} \ge 2$.

For any finite graph $G$ and any ordered $k$-partition $\pi = (V_1, \dots, V_k)$ of $V(G)$ (pairwise disjoint, union $V(G)$, empty parts allowed), define for each $i \in \{1, \dots, k\}$:
$$\mathcal{I}(G[V_i], H_i) := \{[S] \in \mathrm{Sub}(H_i) : S \hookrightarrow_{\mathrm{ind}} G[V_i]\},$$
and define the *profile* of $(G, \pi)$ and the *signature* of $G$ (with respect to $\vec{H}$) by
$$\mathrm{prof}_{\vec{H}}(G, \pi) := \bigl(\mathcal{I}(G[V_1], H_1), \dots, \mathcal{I}(G[V_k], H_k)\bigr) \in \mathrm{Prof}(\vec{H}),$$
$$\Sigma_{\vec{H}}(G) := \{\mathrm{prof}_{\vec{H}}(G, \pi) : \pi \text{ is an ordered } k\text{-partition of } V(G)\} \subseteq \mathrm{Prof}(\vec{H}).$$

Observe three immediate properties:
1. **Bounded size & non-emptiness:** There are exactly $N = 2^P$ possible subsets of $\mathrm{Prof}(\vec{H})$, so $\Sigma_{\vec{H}}(G)$ takes at most $N$ distinct values. Moreover, since $k \ge 1$, the partition $(V(G), \emptyset, \dots, \emptyset)$ exists, so $1 \le |\Sigma_{\vec{H}}(G)| \le P$.
2. **Deciding $\vec{H}$-partitionability:** Since $[H_i] \in \mathrm{Sub}(H_i)$ for every $i$, a partition $\pi$ of $G$ avoids an induced copy of $H_i$ in $G[V_i]$ for all $i$ if and only if $[H_i] \notin \mathcal{I}(G[V_i], H_i)$ for all $i$. Thus $G$ is $\vec{H}$-partitionable if and only if there exists $(I_1, \dots, I_k) \in \Sigma_{\vec{H}}(G)$ such that $[H_i] \notin I_i$ for every $i \in \{1, \dots, k\}$.
3. **Compositionality under $\sqcup$ and $\bowtie$:** Let $X$ and $Y$ be vertex-disjoint graphs. Any ordered $k$-partition $\pi = (V_1, \dots, V_k)$ of $X \sqcup Y$ (or of $X \bowtie Y$) decomposes uniquely into ordered $k$-partitions $\pi_X = (V_1 \cap V(X), \dots, V_k \cap V(X))$ of $X$ and $\pi_Y = (V_1 \cap V(Y), \dots, V_k \cap V(Y))$ of $Y$, and conversely any pair $(\pi_X, \pi_Y)$ determines a unique $\pi$.
   - *Disjoint union:* For any $i \in \{1, \dots, k\}$ and any $[S] \in \mathrm{Sub}(H_i)$, write $S = A_1 \sqcup \dots \sqcup A_c$ ($c \ge 1$) as the disjoint union of its connected components. In $A \sqcup B$ (with $A = X[V_i \cap V(X)]$, $B = Y[V_i \cap V(Y)]$), every connected component of an induced copy of $S$ must lie wholly in $A$ or wholly in $B$, with no edges between them. Therefore $S \hookrightarrow_{\mathrm{ind}} A \sqcup B$ if and only if there exists a subset $J \subseteq \{1, \dots, c\}$ such that:
     - either $J = \emptyset$, or $\bigl[\bigsqcup_{q \in J} A_q\bigr] \in \mathcal{I}(A, H_i)$; and
     - either $J = \{1, \dots, c\}$, or $\bigl[\bigsqcup_{q \notin J} A_q\bigr] \in \mathcal{I}(B, H_i)$.

     Note that each $\bigsqcup_{q \in J} A_q$ and $\bigsqcup_{q \notin J} A_q$ is a union of connected components of $S$, hence an induced subgraph of $S$, hence an induced subgraph of $H_i$, so when nonempty its isomorphism type lies in $\mathrm{Sub}(H_i)$. Thus $\mathcal{I}(A \sqcup B, H_i)$ depends only on $\mathcal{I}(A, H_i)$ and $\mathcal{I}(B, H_i)$. Consequently, $\Sigma_{\vec{H}}(X \sqcup Y)$ is uniquely determined by $\Sigma_{\vec{H}}(X)$ and $\Sigma_{\vec{H}}(Y)$.
   - *Join:* By graph complementation, for any $[S] \in \mathrm{Sub}(H_i)$ and any $A, B$, we have $S \hookrightarrow_{\mathrm{ind}} A \bowtie B \iff \overline{S} \hookrightarrow_{\mathrm{ind}} \overline{A} \sqcup \overline{B}$, and $[T] \in \mathcal{I}(A, H_i) \iff [\overline{T}] \in \mathcal{I}(\overline{A}, \overline{H_i})$. Applying the disjoint-union rule to $\overline{\vec{H}} := (\overline{H_1}, \dots, \overline{H_k})$ shows that $\mathcal{I}(A \bowtie B, H_i)$ depends only on $\mathcal{I}(A, H_i)$ and $\mathcal{I}(B, H_i)$, so $\Sigma_{\vec{H}}(X \bowtie Y)$ is uniquely determined by $\Sigma_{\vec{H}}(X)$ and $\Sigma_{\vec{H}}(Y)$.

By induction on $r \ge 2$, both $\Sigma_{\vec{H}}(G_1 \sqcup \dots \sqcup G_r)$ and $\Sigma_{\vec{H}}(G_1 \bowtie \dots \bowtie G_r)$ are uniquely determined by the tuple $(\Sigma_{\vec{H}}(G_1), \dots, \Sigma_{\vec{H}}(G_r))$.

### Step 2: Bounding the height of a cotree of $M \in F(\vec{H})$

Let $M \in F(\vec{H})$ and let $T$ be a cotree of $M$. Suppose for contradiction that some root-to-leaf path in $T$ contains at least $N + 1$ nodes. Since $\Sigma_{\vec{H}}$ takes at most $N$ distinct values, by the Pigeonhole Principle there exist two distinct nodes $u, v$ on this path, with $v$ a strict descendant of $u$, such that
$$\Sigma_{\vec{H}}(M_u) = \Sigma_{\vec{H}}(M_v).$$
Let $M'$ be the graph obtained from $M$ by replacing the subtree of $T$ rooted at $u$ with the subtree rooted at $v$ (and contracting the edge between $v$ and the parent of $u$ if they share the same label $\sqcup$ or $\bowtie$, to restore alternation). Then:
1. $M'$ is represented by a cotree, so $M'$ is a cograph.
2. In a cotree, all vertices in $V(M_u)$ have identical adjacencies to every vertex in $V(M) \setminus V(M_u)$ (determined by the label of the lowest common ancestor). Since $V(M_v) \subsetneq V(M_u)$ (every internal node of $T$ has at least $2$ children, and all leaves represent distinct vertices), $M'$ is isomorphic to the **proper induced subgraph** $M[V(M_v) \cup (V(M) \setminus V(M_u))]$ of $M$.
3. By bottom-up induction on the ancestors of $u$ in $T$, using Property 3 (compositionality) from Step 1 and $\Sigma_{\vec{H}}(M_u) = \Sigma_{\vec{H}}(M_v)$, we have $\Sigma_{\vec{H}}(M') = \Sigma_{\vec{H}}(M)$.

By Property 2 of Step 1, since $M$ is not $\vec{H}$-partitionable, $M'$ is also not $\vec{H}$-partitionable. This contradicts the minimality of $M \in F(\vec{H})$.

Therefore every root-to-leaf path in $T$ contains at most $N$ nodes, i.e., $T$ has height at most $N - 1$.

### Step 3: Bounding the branching factor of a cotree of $M \in F(\vec{H})$

Let $u$ be any internal node of $T$ with children $u_1, \dots, u_r$, and write $M_j := M_{u_j}$ for $j = 1, \dots, r$. We claim that no signature $\sigma \subseteq \mathrm{Prof}(\vec{H})$ can occur more than $h \cdot |\sigma|$ times among $\Sigma_{\vec{H}}(M_1), \dots, \Sigma_{\vec{H}}(M_r)$.

**Case 3a: $u$ is labeled $\sqcup$** (so $M_u = M_1 \sqcup \dots \sqcup M_r$).
Suppose for contradiction that some signature $\sigma \subseteq \mathrm{Prof}(\vec{H})$ occurs at least $h \cdot |\sigma| + 1$ times among $\Sigma_{\vec{H}}(M_1), \dots, \Sigma_{\vec{H}}(M_r)$. Choose one index $a \in \{1, \dots, r\}$ with $\Sigma_{\vec{H}}(M_a) = \sigma$, and write $M_u^- := M_u - V(M_a) = \bigsqcup_{j \neq a} M_j$.

We first prove that $\Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$. Let $\vec{p}_u \in \Sigma_{\vec{H}}(M_u^-)$ be arbitrary, realized by an ordered $k$-partition $\pi_u = (U_1, \dots, U_k)$ of $V(M_u^-)$. For each of the at least $h \cdot |\sigma|$ indices $j \in \{1, \dots, r\} \setminus \{a\}$ with $\Sigma_{\vec{H}}(M_j) = \sigma$, the restriction $\pi_j = (U_1 \cap V(M_j), \dots, U_k \cap V(M_j))$ satisfies $\mathrm{prof}_{\vec{H}}(M_j, \pi_j) \in \Sigma_{\vec{H}}(M_j) = \sigma$. Note that $|\sigma| \ge 1$ by Property 1 of Step 1. By the Pigeonhole Principle, there exist a single profile $\vec{p}^* = (I_1^*, \dots, I_k^*) \in \sigma$ and $h$ distinct indices $j_1, \dots, j_h \in \{1, \dots, r\} \setminus \{a\}$ such that
$$\mathrm{prof}_{\vec{H}}(M_{j_t}, \pi_{j_t}) = \vec{p}^* \qquad \text{for all } t \in \{1, \dots, h\}.$$
Since $\vec{p}^* \in \sigma = \Sigma_{\vec{H}}(M_a)$, there exists an ordered $k$-partition $\pi_a = (W_1, \dots, W_k)$ of $V(M_a)$ with $\mathrm{prof}_{\vec{H}}(M_a, \pi_a) = \vec{p}^*$. Define the ordered $k$-partition $\widehat{\pi}_u = (U_1 \cup W_1, \dots, U_k \cup W_k)$ of $V(M_u)$.

We verify that $\mathrm{prof}_{\vec{H}}(M_u, \widehat{\pi}_u) = \vec{p}_u$, i.e., for every $i \in \{1, \dots, k\}$ and every $[S] \in \mathrm{Sub}(H_i)$,
$$S \hookrightarrow_{\mathrm{ind}} M_u[U_i \cup W_i] \iff S \hookrightarrow_{\mathrm{ind}} M_u^-[U_i].$$
- $(\Leftarrow)$ Immediate because $M_u^-[U_i]$ is an induced subgraph of $M_u[U_i \cup W_i]$.
- $(\Rightarrow)$ Suppose $M_u[U_i \cup W_i]$ contains an induced copy $K \cong S$. Since $S$ is a nonempty induced subgraph of $H_i$, the number of connected components $c$ of $K$ satisfies $1 \le c \le |V(S)| \le |V(H_i)| \le h$. Let $C_1, \dots, C_c$ be the connected components of $K$. Because $M_u = M_1 \sqcup \dots \sqcup M_r$ has no edges between distinct children, each component $C_q$ lies wholly inside a single child $M_{g(q)}$ ($g(q) \in \{1, \dots, r\}$).
  - If $g(q) \neq a$ for all $q \in \{1, \dots, c\}$, then $K$ already lies in $M_u^-[U_i]$.
  - Otherwise, let $Q := \{q \in \{1, \dots, c\} : g(q) = a\} \neq \emptyset$. Then $|\{1, \dots, c\} \setminus Q| = c - |Q| \le h - 1$, so the set $\{g(q) : q \notin Q\}$ cannot contain all $h$ distinct indices $\{j_1, \dots, j_h\}$. Pick $j^* \in \{j_1, \dots, j_h\} \setminus \{g(q) : q \notin Q\}$.
    Let $S_Q := K\bigl[\bigcup_{q \in Q} V(C_q)\bigr] = \bigsqcup_{q \in Q} C_q$. Because $Q$ is a nonempty union of connected components of $K \cong S$ and $S \hookrightarrow_{\mathrm{ind}} H_i$, we have $S_Q \hookrightarrow_{\mathrm{ind}} H_i$, so $[S_Q] \in \mathrm{Sub}(H_i)$. Since $V(S_Q) \subseteq W_i$, we have $[S_Q] \in \mathcal{I}(M_a[W_i], H_i) = I_i^* = \mathcal{I}(M_{j^*}[U_i \cap V(M_{j^*})], H_i)$. Thus $M_{j^*}[U_i \cap V(M_{j^*})]$ contains an induced copy $S_Q' \cong S_Q$. Since $j^* \neq a$ and $j^* \neq g(q)$ for all $q \notin Q$, there are no edges in $M_u$ between $V(S_Q') \subseteq V(M_{j^*})$ and $\bigcup_{q \notin Q} V(C_q)$, nor are there edges in $K$ between $V(S_Q)$ and $\bigcup_{q \notin Q} V(C_q)$. Hence $M_u^-\bigl[V(S_Q') \cup \bigcup_{q \notin Q} V(C_q)\bigr] \cong S_Q' \sqcup \bigsqcup_{q \notin Q} C_q \cong K \cong S$ is an induced copy of $S$ in $M_u^-[U_i]$!

Therefore $\mathrm{prof}_{\vec{H}}(M_u, \widehat{\pi}_u) = \vec{p}_u$, proving $\Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$.

Now since $|V(M_a)| \ge 1$, the graph $M - V(M_a)$ is a proper induced subgraph of $M$; by minimality of $M$, it admits a valid $\vec{H}$-partition $\pi = (V_1, \dots, V_k)$. Restrict $\pi$ to $M_u^-$ to obtain $\pi_u = (V_1 \cap V(M_u^-), \dots, V_k \cap V(M_u^-))$ with profile $\vec{p}_u \in \Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$. Replace $\pi_u$ on $M_u^-$ by the partition $\widehat{\pi}_u$ of $M_u$ having the exact same profile $\mathrm{prof}_{\vec{H}}(M_u, \widehat{\pi}_u) = \vec{p}_u$, leaving $\pi$ unchanged on $V(M) \setminus V(M_u)$. By bottom-up compositionality (Property 3 of Step 1) along the ancestors of $u$ to the root of $T$, the resulting partition $\widehat{\pi}$ of all of $M$ satisfies
$$\mathrm{prof}_{\vec{H}}(M, \widehat{\pi}) = \mathrm{prof}_{\vec{H}}(M - V(M_a), \pi).$$
Since $[H_i]$ is absent from the $i$-th coordinate of $\mathrm{prof}_{\vec{H}}(M - V(M_a), \pi)$ for every $i \in \{1, \dots, k\}$, it is absent from $\mathrm{prof}_{\vec{H}}(M, \widehat{\pi})$ as well! Thus $M$ is $\vec{H}$-partitionable, contradicting $M \in F(\vec{H})$.

**Case 3b: $u$ is labeled $\bowtie$** (so $M_u = M_1 \bowtie \dots \bowtie M_r$).
Apply Case 3a to the complement tuple $\overline{\vec{H}} = (\overline{H_1}, \dots, \overline{H_k})$ and the complement graph $\overline{M}$ (which belongs to $F(\overline{\vec{H}})$ and has cotree $\overline{T}$ obtained by swapping $\sqcup$ and $\bowtie$ labels, so $u$ is labeled $\sqcup$ in $\overline{T}$ with children $\overline{M_1}, \dots, \overline{M_r}$). Since graph complementation induces a bijection between $\mathrm{Sub}(H_i)$ and $\mathrm{Sub}(\overline{H_i})$ (preserving sizes $|V(\overline{H_i})| = |V(H_i)|$ and $s_i = |\mathrm{Sub}(\overline{H_i})|$) and therefore between $\Sigma_{\vec{H}}(G)$ and $\Sigma_{\overline{\vec{H}}}(\overline{G})$, we have $\Sigma_{\vec{H}}(M_j) = \Sigma_{\vec{H}}(M_{j'}) \iff \Sigma_{\overline{\vec{H}}}(\overline{M_j}) = \Sigma_{\overline{\vec{H}}}(\overline{M_{j'}})$ and $|\Sigma_{\vec{H}}(M_j)| = |\Sigma_{\overline{\vec{H}}}(\overline{M_j})|$. Hence no signature occurs more than $h \cdot |\sigma|$ times among $\Sigma_{\vec{H}}(M_1), \dots, \Sigma_{\vec{H}}(M_r)$.

Summing over all at most $N$ possible signatures $\sigma \subseteq \mathrm{Prof}(\vec{H})$ (each of size $|\sigma| \le P$), every internal node $u$ of $T$ has at most
$$r \le \sum_{\sigma \subseteq \mathrm{Prof}(\vec{H})} h \cdot |\sigma| \le N \cdot h \cdot P = R$$
children!

### Step 4: Vertex bound and algorithm to compute $F(\vec{H})$

By Steps 2 and 3, for any $M \in F(\vec{H})$, its cotree $T$ has height at most $N - 1$ and every internal node has at most $R$ children. By straightforward induction on height $d \ge 0$, a rooted tree of height at most $d$ with branching factor at most $R$ has at most $R^d$ leaves (for $d = 0$, $1 = R^0$; for $d \ge 1$, the root has at most $R$ subtrees each of height at most $d - 1$, giving at most $R \cdot R^{d-1} = R^d$ leaves). Hence
$$|V(M)| \le R^{N - 1} =: B(\vec{H}).$$

**Algorithm to compute $F(\vec{H})$:**
1. Compute $B(\vec{H}) = R^{N - 1}$ explicitly from $\vec{H}$ (using $h = \max_i |V(H_i)|$, $s_i = |\mathrm{Sub}(H_i)|$, $P = \prod_{i=1}^k 2^{s_i}$, $N = 2^P$, $R = hPN$).
2. Enumerate one representative per isomorphism class of all finite simple cographs $G$ with $1 \le |V(G)| \le B(\vec{H})$ (e.g., list all simple graphs on $n = 1, \dots, B(\vec{H})$ vertices, reject those containing an induced $P_4$, and deduplicate up to isomorphism).
3. Test each such cograph $G$ for $\vec{H}$-partitionability (by iterating over all $k^{|V(G)|}$ ordered $k$-partitions $(V_1, \dots, V_k)$ of $V(G)$ and checking whether each $G[V_i]$ is $H_i$-free).
4. Output the set $F$ of all non-$\vec{H}$-partitionable cographs $G$ in this list such that every single-vertex deletion $G - v$ ($v \in V(G)$) is $\vec{H}$-partitionable.

By heredity of $\vec{H}$-partitionability, a non-$\vec{H}$-partitionable cograph $G$ is minimal iff $G - v$ is $\vec{H}$-partitionable for every $v \in V(G)$. Since every $M \in F(\vec{H})$ satisfies $1 \le |V(M)| \le B(\vec{H})$, Step 4 outputs precisely $F(\vec{H})$. Finally, for any cograph $G$:
- If $G$ is $\vec{H}$-partitionable, then every induced subgraph of $G$ is $\vec{H}$-partitionable, so $G$ contains no induced subgraph in $F(\vec{H})$.
- Conversely, if $G$ is not $\vec{H}$-partitionable, let $M$ be a vertex-minimal induced subgraph of $G$ that is not $\vec{H}$-partitionable. Since cographs are hereditary, $M$ is a cograph, so $[M] \in F(\vec{H})$, and $G$ is not $F(\vec{H})$-free. $\blacksquare$

---

## Remarks

1. **Relationship to tree automata / Myhill–Nerode.** Conceptually, $\Sigma_{\vec{H}}$ realizes an explicit finite-state bottom-up tree automaton over cotrees (analogous to Myhill–Nerode congruence), avoiding any non-constructive appeal to Damaschke's well-quasi-ordering theorem or general MSO-to-automata translations, and giving a completely explicit elementary (3-exponential) size bound $B(\vec{H}) = R^{N-1}$ (which is certainly recursive / primitive-recursive).
2. **Variant with nonempty parts.** If one requires every part $V_i$ to be nonempty (assuming $k \ge 1$ and $|V(H_i)| \ge 1$ for all $i$), note that $[K_1] \in \mathrm{Sub}(H_i)$ already holds for every $i$, so $s_i$ does not increase. Allowing empty parts inside proper subtrees while requiring both $[H_i] \notin I_i$ and $[K_1] \in I_i$ for all $i$ at the root keeps $\Sigma_{\vec{H}}$ identical and nonempty at every node, so Steps 1–4 yield the exact same bound $|V(M)| \le R^{N-1}$ (with the same $h, s_i, P, N, R$).
3. **Sharper bound in practice.** The bound $R^{N-1}$ can be substantially reduced by restricting $\mathcal{I}(A, H_i)$ to downward-closed subsets of $\mathrm{Sub}(H_i)$, noticing that only profiles $\vec{p}$ with $[H_i] \notin p_i$ for all $i$ are needed in $\Sigma_{\vec{H}}(G)$ (replacing $P$ by $\prod_i 2^{s_i - 1}$), and observing that $M_u$ only needs $\Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$ on *valid* profiles. In `verify.py`, computing $\Sigma_{\vec{H}}$ bottom-up with this exact transition law reproduces $\{K_3\}$ for $(K_2, K_2)$, $\{2K_2, C_4\}$ for $(\overline{K_2}, K_2)$ (split cographs), $\{K_4\}$ up to $n \le 6$ for $(K_3, K_2)$, and finds no minimal forbidden cograph on $n \le 6$ vertices for $(K_3, P_3)$ (consistent with `arXiv:1403.5961v6` Theorem~\ref{mainthm}, whose obstructions $H_1, \dots, H_{17}$ lie at $n \ge 7$).
