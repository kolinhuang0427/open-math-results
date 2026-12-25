# Counterexample: No Directed Graph Minor Theorem for d-Minors or d-Embeddings

This note gives a complete, self-contained negative answer to the open question in Section 6 (p. 44:12) of Deligkas and Meir, *Directed Graph Minors and Serial-Parallel Width*, MFCS 2018 (LIPIcs Vol. 117, pp. 44:1–44:14, `doi:10.4230/LIPIcs.MFCS.2018.44`): neither **d-minors** nor **d-embeddings** satisfy a directed analogue of the Graph Minor Theorem (well-quasi-ordering / finite set of excluded minors for every closed class).

The counterexample works simultaneously for:
1. general directed graphs (digraphs),
2. directed acyclic graphs (DAGs),
3. 2-terminal directed acyclic graphs (TDAGs),
4. simple planar TDAGs, and
5. simple planar TDAGs of serial-parallel width $\mathrm{SPW} = 2$,

under **all four** relations: **d-minors** (Def. 3), **d-embeddings** (Def. 6), **h-embeddings** (Def. 5), and **butterfly minors** (Def. 3 without the degree restriction on edge deletion, plus arbitrary vertex deletions), and under both unrooted and terminal-preserving conventions.

*(Convention remark on Definition 6: The prose sentence of Def. 6 on p. 44:4 swaps $G$ and $G'$. Following Figure 1b, Lemma 7, and Theorem 11 of the paper, we read "$G'$ is d-embedded in $G$" as "$G$ is isomorphic to $G'$ or to a graph derived from $G'$ by a sequence of additions, forward splits, and backward splits," with edge subdivision and terminal extension also allowed as noted directly below Def. 6.)*

---

## 1. The Family $\{G_n\}_{n \ge 2}$

For each integer $n \ge 2$, define the directed graph $G_n = \langle V_n, E_n, s, t \rangle$ by:
- $V_n = \{s, t\} \cup U_n \cup V_n'$, where $U_n = \{u_0, \dots, u_{n-1}\}$ and $V_n' = \{v_0, \dots, v_{n-1}\}$ are disjoint $n$-element sets, so $|V_n| = 2n + 2$.
- $E_n = \{(s, u_i) : i \in \mathbb{Z}_n\} \cup \{(v_i, t) : i \in \mathbb{Z}_n\} \cup \{(u_i, v_i), (u_i, v_{(i+1)\bmod n}) : i \in \mathbb{Z}_n\}$, so $|E_n| = 4n$.

*(Note: For $n = 2$, $(u_0, v_0), (u_0, v_1), (u_1, v_1), (u_1, v_0)$ are four distinct arcs, so $G_2$ is also simple. Readers who prefer avoiding $4$-cycles may restrict to $\{G_n\}_{n \ge 3}$, which is a subfamily of $\{G_n\}_{n \ge 2}$ with girth-$2n \ge 6$ middle layer.)*

### Proposition 1 (Basic properties of $G_n$)
For every $n \ge 2$:
1. $G_n$ is a **simple**, **strictly 4-layered TDAG** with layers $L_0 = \{s\}$, $L_1 = U_n$, $L_2 = V_n'$, $L_3 = \{t\}$: every arc goes from $L_r$ to $L_{r+1}$ for some $r \in \{0, 1, 2\}$.
2. $G_n$ is **planar**.
3. The parallel width is $\mathrm{PW}(G_n) = 2n$ and the serial-parallel width is $\mathrm{SPW}(G_n) = 2$.
4. The induced subdigraph $G_n[U_n \cup V_n']$ has undirected underlying graph isomorphic to the simple cycle $C_{2n}$ of length $2n$, and for $x \in U_n$, $y \in V_n'$, there is a directed path from $x$ to $y$ in $G_n$ if and only if $(x, y) \in E_n$.

**Proof.**
1. No self-loops or parallel arcs exist in $E_n$, and every arc increases the layer index $r \in \{0, 1, 2, 3\}$ by exactly $1$, so $G_n$ is acyclic. Every vertex and arc lies on a simple directed $s$–$t$ path: $(s, u_i)$ lies on $s \to u_i \to v_i \to t$, $(v_j, t)$ lies on $s \to u_j \to v_j \to t$, and $(u_i, v_j)$ (with $j \in \{i, (i+1)\bmod n\}$) lies on $s \to u_i \to v_j \to t$. Thus $G_n$ is a TDAG (Definition 1).
2. Arrange the $2n$ vertices of $U_n \cup V_n'$ around a circle in alternating cyclic order $v_0, u_0, v_1, u_1, \dots, v_{n-1}, u_{n-1}$ connected along the circle by the $2n$ arcs $(u_i, v_i)$ and $(u_i, v_{(i+1)\bmod n})$. Place $s$ in the bounded interior region and draw the $n$ arcs $(s, u_i)$ radially inside the disk; place $t$ in the unbounded exterior region and draw the $n$ arcs $(v_i, t)$ radially outside the disk. No two edges cross.
3. Let $M_n = \{(u_i, v_i), (u_i, v_{(i+1)\bmod n}) : i \in \mathbb{Z}_n\}$. Every $s$–$t$ path uses one arc of $M_n$, so $M_n$ is an $s$–$t$ cut; removing any $(u_i, v_j) \in M_n$ exposes the $s$–$t$ path $s \to u_i \to v_j \to t$, so $M_n$ is minimal. Hence $\mathrm{PW}(G_n) \ge |M_n| = 2n$. Conversely, let $C$ be any minimal $s$–$t$ cut, let $A = \{i \in \mathbb{Z}_n : (s, u_i) \in C\}$ with $|A| = a$, and let $B = \{j \in \mathbb{Z}_n : (v_j, t) \in C\}$ with $|B| = b$. By minimality of $C$, no arc $(u_i, v_j) \in M_n$ with $i \in A$ or $j \in B$ can belong to $C$ (otherwise deleting $(u_i, v_j)$ from $C$ would still block every $s$–$t$ path through $(u_i, v_j)$ via $(s, u_i) \in C$ or $(v_j, t) \in C$). Letting $k = |\{(u_i, v_j) \in M_n : i \in A \text{ and } j \in B\}|$, the number of arcs in $M_n$ incident to $A \cup B$ is $2a + 2b - k$ (since every vertex of $U_n \cup V_n'$ is incident to exactly $2$ arcs of $M_n$), so $|C| \le a + b + (2n - 2a - 2b + k) = 2n - (a + b - k)$. Moreover, $k \le 2a$ and $k \le 2b$, so $k \le a + b$ and hence $|C| \le 2n$. Therefore $\mathrm{PW}(G_n) = 2n$.

   For $\mathrm{SPW}(G_n)$: the two arcs $S = \{(s, u_0), (v_1, t)\}$ lie on the simple $s$–$t$ path $s \to u_0 \to v_1 \to t$ (serial) and are contained in the cut
   $$C = \{(s, u_i) : i \in \mathbb{Z}_n \setminus \{1\}\} \cup \{(v_1, t), (u_1, v_{2 \bmod n})\}.$$
   Every $s$–$t$ path $s \to u_i \to v_j \to t$ hits $(s, u_i) \in C$ if $i \neq 1$, hits $(v_1, t) \in C$ if $i = 1, j = 1$, and hits $(u_1, v_{2 \bmod n}) \in C$ if $i = 1, j = 2 \bmod n$. $C$ is minimal: removing $(s, u_i)$ ($i \neq 1$) exposes $s \to u_i \to v_i \to t$ (since $i \neq 1$ implies $v_i \neq v_1$ and $u_i \neq u_1$); removing $(v_1, t)$ exposes $s \to u_1 \to v_1 \to t$; removing $(u_1, v_{2 \bmod n})$ exposes $s \to u_1 \to v_{2 \bmod n} \to t$ (since $2 \bmod n \neq 1$ for all $n \ge 2$). Thus $\mathrm{SPW}(G_n) \ge 2$. Conversely, every simple $s$–$t$ path has $3$ arcs $e_1 = (s, u_i), e_2 = (u_i, v_j), e_3 = (v_j, t)$; no minimal cut $C$ can contain all three because deleting $e_2$ from $C$ must leave an $s$–$t$ path using $e_2$ and no other arc of $C$, yet every $s$–$t$ path using $e_2$ enters $u_i$ through its unique incoming arc $e_1 \in C$. Thus $\mathrm{SPW}(G_n) = 2$.
4. Direct from the definition of $E_n$: in $G_n$, arcs leaving $U_n$ end in $V_n'$, arcs leaving $V_n'$ go solely to $t$, and $t$ has outdegree $0$. Hence any directed path from $x \in U_n$ to $y \in V_n'$ consists of a single arc $(x, y) \in M_n$, whose underlying undirected graph is the alternating cycle $v_0 - u_0 - v_1 - u_1 - \dots - v_{n-1} - u_{n-1} - v_0$ isomorphic to $C_{2n}$. $\square$

---

## 2. Strict-Reachability Poset Embedding Lemma

For any DAG $G$, define the strict directed reachability relation $<_G$ on $V(G)$ by writing $x <_G y$ if and only if there is a directed path of length at least $1$ from $x$ to $y$ in $G$. Because $G$ is acyclic, $<_G$ is a strict partial order (irreflexive, transitive, and antisymmetric). Note that parallel arcs do not change $<_G$, and self-loops (if any arise transiently during edge contraction and are discarded) never affect paths between distinct vertices.

### Lemma 1 (Poset embedding invariance)
Let $G$ and $G'$ be finite DAGs (multigraphs without self-loops allowed). Suppose $G'$ is related to $G$ by any of:
1. $G'$ is a **d-minor** of $G$ (Def. 3),
2. $G'$ is **butterfly minor** of $G$ (Def. 3 with unrestricted edge deletion, plus arbitrary vertex deletion),
3. $G'$ is **d-embedded** in $G$ (Def. 6), or
4. $G'$ is **h-embedded** in $G$ (Def. 5).

Then there exists an injective map $\varphi : V(G') \hookrightarrow V(G)$ such that for all $x, y \in V(G')$,
$$x <_{G'} y \implies \varphi(x) <_G \varphi(y).$$

**Proof.** In all four cases, the relation is defined by finite sequences of single local operations (plus graph isomorphisms, which induce bijections preserving $<$). Since injective $<$-preserving maps compose ($\varphi_2 \circ \varphi_1$ is injective and preserves $<$), it suffices to verify the claim for a single operation step, while checking that acyclicity is maintained at every intermediate step.

**Cases 1 and 2 (d-minor and butterfly minor).** Let $H$ be a DAG and let $H'$ result from $H$ by one operation. We verify that $H'$ is a DAG and exhibit an injective $\varphi : V(H') \hookrightarrow V(H)$ such that for every arc $(x, y) \in E(H')$, $\varphi(x) <_H \varphi(y)$ (which by transitivity of $<_H$ gives $x <_{H'} y \implies \varphi(x) <_H \varphi(y)$).
- *Edge deletion* (restricted or unrestricted) or *vertex deletion*: $H'$ is a subdigraph of $H$, hence acyclic; take $\varphi(x) = x$ (inclusion). Every arc $(x, y) \in E(H')$ lies in $E(H)$, so $x <_H y$.
- *Backward contraction* of an arc $e = (a, b) \in E(H)$ where $b$ has indegree $1$: Since $H$ is acyclic, $a \neq b$ and there is no directed path from $b$ to $a$ in $H$. Contracting $(a, b)$ identifies $b$ into $a$ (removing $e$ and any self-loops on $a$, which cannot occur here since $H$ has no $b \to a$ arc). In fact, every arc in $H'$ is obtained by replacing any endpoint equal to $b$ with $a$. Let $V(H') = V(H) \setminus \{b\}$ and define $\varphi(x) = x$. Then $\varphi$ is injective. Take any arc $(x, y) \in E(H')$ (so $x \neq y$):
  - Because $\mathrm{indeg}_H(b) = 1$, $e = (a, b)$ is the unique arc entering $b$ in $H$ (whether indegree counts multiplicity or not: if parallel copies of $(a, b)$ exist and are all discarded as self-loops upon identifying $b$ with $a$, still no arc from any $x \neq a$ enters $b$ in $H$). Hence $(x, y)$ cannot come from an arc entering $b$ in $H$.
  - Therefore either $(x, y) \in E(H)$ (so $x <_H y$), or $x = a$ and $(b, y) \in E(H)$ (so $a \to b \to y$ is a directed path of length $2$ in $H$, giving $x = a <_H y$).
  By transitivity of $<_H$, any directed cycle in $H'$ would imply $x <_H x$ for some $x \in V(H)$, contradicting acyclicity of $H$. Thus $H'$ is a DAG and $\varphi$ preserves $<$.
- *Forward contraction* of an arc $e = (a, b) \in E(H)$ where $a$ has outdegree $1$: Completely dual. Let $V(H') = V(H) \setminus \{a\}$ and define $\varphi(x) = x$. For any arc $(x, y) \in E(H')$, since $\mathrm{outdeg}_H(a) = 1$, no arc from $a$ leaves to any vertex other than $b$; hence either $(x, y) \in E(H)$ (so $x <_H y$), or $y = b$ and $(x, a) \in E(H)$ (so $x \to a \to b$ gives $x <_H b = y$). Again $H'$ is a DAG and $\varphi$ preserves $<$.

*(Remark: Acyclicity closure for d-minors is also Lemma 4 of the VoR.)*

**Cases 3 and 4 (d-embedding and h-embedding).** Let $H$ be a DAG and let $H'$ result from $H$ by one expansion operation (so $H$ is embedded in $H'$). Because $G'$ is a DAG and $G$ is a DAG, we check acyclicity first:
- In Case 3 (d-embedding), every operation preserves acyclicity by Lemma 7 of the VoR (for addition, adding $(a, b)$ when no $b$–$a$ path exists forbids both self-loops and new cycles; for forward/backward split, replacing a vertex $a$ by $a_1 \to a_2$ cannot create a cycle; for subdivision and terminal extension, likewise).
- In Case 4 (h-embedding), note that the single operation *addition* is unrestricted in Def. 5 — it could temporarily create a cycle, which cannot subsequently be broken by additions, subdivisions, or terminal extensions (each maps any directed cycle to a directed cycle of equal or greater length). Since the final graph $G$ is a DAG, no intermediate graph in an h-embedding sequence ending in $G$ can contain a directed cycle; thus every intermediate graph $H$ is automatically a DAG.

Now define an injective map $\varphi : V(H) \hookrightarrow V(H')$ such that every arc $(x, y) \in E(H)$ satisfies $\varphi(x) <_{H'} \varphi(y)$ (hence $x <_H y \implies \varphi(x) <_{H'} \varphi(y)$ by transitivity):
- *Addition* of an arc $(a, b)$: $\varphi(x) = x$. Every arc of $H$ remains in $H'$.
- *Subdivision* of an arc $(a, b)$ into $(a, z)$ and $(z, b)$: $\varphi(x) = x$. All other arcs remain, and $(a, b)$ yields $a \to z \to b$, so $a <_{H'} b$.
- *Terminal extension* adding a new vertex $z$ and an arc $(z, s)$ or $(t, z)$: $\varphi(x) = x$. Every arc of $H$ remains in $H'$.
- *Forward split* of a vertex $a \in V(H)$ into $a_1, a_2$ with arc $(a_1, a_2)$, where $a_1$ retains all incoming arcs of $a$, $a_2$ retains at least one outgoing arc of $a$, and $a_1$ retains the remaining outgoing arcs of $a$: Define $\varphi(a) = a_1$ and $\varphi(x) = x$ for $x \in V(H) \setminus \{a\}$. Clearly $\varphi$ is injective (its image avoids $a_2$). Let $(x, y) \in E(H)$ (so $x \neq y$ since $H$ is acyclic):
  - If $x \neq a$ and $y \neq a$, then $(x, y) \in E(H')$, so $\varphi(x) <_{H'} \varphi(y)$.
  - If $x \neq a$ and $y = a$, then $(x, a_1) \in E(H')$ (since $a_1$ retains all incoming arcs), so $\varphi(x) = x <_{H'} a_1 = \varphi(y)$.
  - If $x = a$ and $y \neq a$, then either $(a_1, y) \in E(H')$ (giving $a_1 <_{H'} y$) or $(a_2, y) \in E(H')$ (giving $a_1 \to a_2 \to y$, hence $a_1 <_{H'} y$). Thus $\varphi(x) = a_1 <_{H'} y = \varphi(y)$.
- *Backward split* of a vertex $a \in V(H)$ into $a_1, a_2$ with arc $(a_1, a_2)$, where $a_2$ retains all outgoing arcs of $a$, $a_1$ retains at least one incoming arc of $a$, and $a_2$ retains the remaining incoming arcs of $a$: Dual to forward split. Define $\varphi(a) = a_2$ and $\varphi(x) = x$ for $x \in V(H) \setminus \{a\}$. For $(x, y) \in E(H)$: if $x, y \neq a$, $(x, y) \in E(H')$; if $x = a, y \neq a$, $(a_2, y) \in E(H')$; if $x \neq a, y = a$, either $(x, a_2) \in E(H')$ or $(x, a_1), (a_1, a_2) \in E(H')$, giving $\varphi(x) <_{H'} \varphi(y)$ in all cases.

Composing across the sequence of operations yields the required injective $<$-preserving map $\varphi : V(G') \hookrightarrow V(G)$. $\square$

---

## 3. Main Refutation

### Theorem 1 (Infinite antichain)
For all distinct integers $m, n \ge 2$, $G_m$ is **not** a d-minor of $G_n$, **not** d-embedded in $G_n$, **not** h-embedded in $G_n$, and **not** a butterfly minor of $G_n$ (whether or not terminals are required to be preserved).

**Proof.** Suppose for contradiction that for some $m, n \ge 2$ with $m \neq n$, $G_m$ relates to $G_n$ under one of the four relations. By Proposition 1(1), both $G_m$ and $G_n$ are DAGs, so Lemma 1 supplies an injective map $\varphi : V_m \hookrightarrow V_n$ such that $x <_{G_m} y \implies \varphi(x) <_{G_n} \varphi(y)$.

- **If $m > n$:** $|V_m| = 2m + 2 > 2n + 2 = |V_n|$, contradicting injectivity of $\varphi$.
- **If $m < n$:** Denote the vertices of $G_m$ by $s_m, t_m, u_0, \dots, u_{m-1}, v_0, \dots, v_{m-1}$. For every $i \in \mathbb{Z}_m$, $G_m$ contains the directed path $s_m \to u_i \to v_i \to t_m$, so
  $$\varphi(s_m) <_{G_n} \varphi(u_i) <_{G_n} \varphi(v_i) <_{G_n} \varphi(t_m).$$
  By Proposition 1(1), $G_n$ is strictly 4-layered with layer indices in $\{0, 1, 2, 3\}$ and every arc increases the layer index by $1$, so $x <_{G_n} y$ forces $\mathrm{layer}(x) < \mathrm{layer}(y)$. Therefore
  $$0 \le \mathrm{layer}(\varphi(s_m)) < \mathrm{layer}(\varphi(u_i)) < \mathrm{layer}(\varphi(v_i)) < \mathrm{layer}(\varphi(t_m)) \le 3,$$
  which uniquely forces $\mathrm{layer}(\varphi(u_i)) = 1$ (so $\varphi(u_i) \in U_n$) and $\mathrm{layer}(\varphi(v_i)) = 2$ (so $\varphi(v_i) \in V_n'$) for all $i \in \mathbb{Z}_m$.

  For every $i \in \mathbb{Z}_m$, we have $u_i <_{G_m} v_i$ and $u_i <_{G_m} v_{(i+1)\bmod m}$ in $G_m$, so $\varphi(u_i) <_{G_n} \varphi(v_i)$ and $\varphi(u_i) <_{G_n} \varphi(v_{(i+1)\bmod m})$ in $G_n$. Since $\varphi(u_i) \in U_n$ and $\varphi(v_i), \varphi(v_{(i+1)\bmod m}) \in V_n'$, Proposition 1(4) implies that the $2m$ pairs
  $$\{\varphi(u_i), \varphi(v_i)\}, \quad \{\varphi(u_i), \varphi(v_{(i+1)\bmod m})\} \qquad (i \in \mathbb{Z}_m)$$
  are edges of the simple cycle $C_{2n}$ (the underlying undirected graph of $G_n[U_n \cup V_n']$). Since $\varphi$ is injective and $m \ge 2$, the $2m$ vertices
  $$\varphi(v_0),\, \varphi(u_0),\, \varphi(v_1),\, \varphi(u_1),\, \dots,\, \varphi(v_{m-1}),\, \varphi(u_{m-1})$$
  are pairwise distinct, and consecutive vertices in cyclic order are adjacent in $C_{2n}$ (via $\{\varphi(v_i), \varphi(u_i)\}$ and $\{\varphi(u_i), \varphi(v_{(i+1)\bmod m})\}$). Thus they form a simple cycle of length $2m$ inside $C_{2n}$. (For $m = 2$, the four distinct edges $\{\varphi(v_0),\varphi(u_0)\}, \{\varphi(u_0),\varphi(v_1)\}, \{\varphi(v_1),\varphi(u_1)\}, \{\varphi(u_1),\varphi(v_0)\}$ form a simple $4$-cycle in $C_{2n}$ with $2n \ge 6$.) This is impossible because $C_{2n}$ has no cycle of length strictly less than $2n$.

In both cases we reach a contradiction. $\square$

### Corollary 1 (Failure of the Directed Graph Minor Theorem)
Let $\mathcal{U}$ be any of the following ambient classes of directed graphs:
- all finite directed multigraphs without self-loops (digraphs),
- all finite DAGs,
- all finite TDAGs,
- all finite planar TDAGs, or
- all finite TDAGs of serial-parallel width at most $2$.

Let $\preceq$ denote the d-minor relation on $\mathcal{U}$ (or the d-embedding relation on $\mathcal{U}$). Define
$$\mathcal{C} = \{G \in \mathcal{U} : G_n \npreceq G \text{ for every } n \ge 2\}.$$
Then $\mathcal{C}$ is closed under $\preceq$ within $\mathcal{U}$, and its set of $\preceq$-minimal excluded members in $\mathcal{U}$ is precisely the infinite set $\{G_n : n \ge 2\}$. Thus $\mathcal{C}$ admits no finite set of excluded d-minors (resp. excluded d-embeddings), and $(\mathcal{U}, \preceq)$ is not a well-quasi-order.

*(Indeed, for every subset $S \subseteq \{2, 3, 4, \dots\}$, the class $\mathcal{C}_S = \{G \in \mathcal{U} : G_n \npreceq G \text{ for all } n \in S\}$ is closed under $\preceq$ and has exact minimal excluded set $\{G_n : n \in S\}$, yielding $2^{\aleph_0}$ distinct closed classes.)*

**Proof.** Note first that $\preceq$ is reflexive and transitive (by concatenating sequences of local operations), so $\mathcal{C}$ is $\preceq$-closed: if $G \in \mathcal{C}$ and $H \preceq G$ with $H \in \mathcal{U}$, then $G_n \preceq H$ would imply $G_n \preceq G$, contradiction. Every $G_n$ ($n \ge 2$) lies in $\mathcal{U}$ by Proposition 1(1)–(3) and does not lie in $\mathcal{C}$ (since $G_n \preceq G_n$).

It remains to verify minimality: let $H \in \mathcal{U} \setminus \{G_n\}$ (up to isomorphism) satisfy $H \preceq G_n$. We must show $H \in \mathcal{C}$. Suppose for contradiction that $G_m \preceq H$ for some $m \ge 2$. By transitivity, $G_m \preceq G_n$, so Theorem 1 forces $m = n$, giving $G_n \preceq H \preceq G_n$.
- If $\preceq$ is the d-minor relation, every non-empty sequence of d-minor operations strictly decreases $|V| + |E|$ (each deletion decreases $|E|$ by $1$ and preserves $|V|$; each contraction decreases $|V|$ by $1$ and decreases $|E|$ by at least $1$). Since $H \not\cong G_n$, $|V(H)| + |E(H)| < |V(G_n)| + |E(G_n)|$, and $G_n \preceq H$ implies $|V(G_n)| + |E(G_n)| \le |V(H)| + |E(H)|$, a contradiction.
- If $\preceq$ is the d-embedding relation, every non-empty sequence of d-embedding operations (addition, forward split, backward split, subdivision, terminal extension) strictly increases $|V| + |E|$ (addition adds $1$ to $|E|$; forward/backward split adds $1$ to $|V|$ and $1$ to $|E|$; subdivision adds $1$ to $|V|$ and $1$ to $|E|$; terminal extension adds $1$ to $|V|$ and $1$ to $|E|$). Since $H \not\cong G_n$, $|V(H)| + |E(H)| < |V(G_n)| + |E(G_n)|$, contradicting $G_n \preceq H$.

*(Notice that this argument also shows $\{G_n : n \ge 2\}$ are minimal excluded members for butterfly minors and h-embeddings by the same strict monotonicity of $|V| + |E|$.)* Hence every proper $\preceq$-predecessor of $G_n$ in $\mathcal{U}$ belongs to $\mathcal{C}$, so the exact set of minimal excluded members is $\{G_n : n \ge 2\}$, which is infinite. In particular, no finite subset $F \subseteq \mathcal{U}$ can characterize $\mathcal{C}$ as $\{G \in \mathcal{U} : \forall H \in F,\, H \npreceq G\}$: any such $F$ would have to contain a member $H \preceq G_n$ with $H \notin \mathcal{C}$ for every $n \ge 2$, and since $G_n \in \mathcal{U} \setminus \mathcal{C}$ has all its proper $\preceq$-predecessors in $\mathcal{C}$, we must have $H \cong G_n$, forcing $G_n \in F$ (up to isomorphism) for all $n \ge 2$, contradicting finiteness of $F$. $\square$

---

## 4. Scope and Non-Claims

- This disproof settles the Section 6 question negatively for both d-minors and d-embeddings (and simultaneously for butterfly minors and h-embeddings), across general digraphs, DAGs, TDAGs, planar TDAGs, and $\mathrm{SPW} \le 2$ TDAGs, whether terminals are preserved or ignored.
- We do not claim to determine which further-restricted subclasses of TDAGs are well-quasi-ordered under d-minors/d-embeddings (for example, bounded-degree TDAGs, bounded-parallel-width TDAGs, or TDAGs of serial-parallel width $1$, i.e., directed series-parallel graphs).
- Notice that $G_n$ has $\Delta(G_n) = n$ (at the terminals $s, t$) and $\mathrm{PW}(G_n) = 2n$.
- All finite computational checks in [verify.py](verify.py) are exact integer/combinatorial verifications for small $n$ and complement the general proof above; this proof is not formalized in Lean and has not undergone external peer review.
