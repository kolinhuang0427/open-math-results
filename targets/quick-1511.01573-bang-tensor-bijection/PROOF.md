# Proof: Characterization of the Image of $\mathcal{I}$ on `!-tensors`

This document settles Conjecture 4.1 (Sec. 4.1, p. 317) of David Quick, *"Encoding !-tensors as !-graphs with neighbourhood orders"*, *QPL 2015*, *EPTCS* **195**:307–320 (`arXiv:1511.01573v1`, `doi:10.4204/EPTCS.195.23`, CC BY on p. 307), using the formal `!-tensor` consistency conditions `F1`–`F2`, `C1`–`C3` of Kissinger & Quick, *"Tensors, !-graphs, and non-commutative quantum structures"* (`arXiv:1503.01348v1`, Definitions 3.2–3.4, pp. 7–8; extended version of *QPL 2014* / *EPTCS* **172**:56–67).

## Conventions & Statement

Let $\Sigma = (\mathcal{O}, \mathcal{M})$ be a compact closed signature (Definition 3.1, p. 313) and $\mathcal{G}_{\mathcal{I}(\Sigma)!}$ its derived compressed !-typegraph (Definitions 1.7 & 3.4, pp. 311 & 314). All graphs $X$ and !-tensor expressions $G \in \mathcal{T}_\Sigma$ (Definition 3.2, p. 313) are finite. For `BG2` (Definition 1.8, p. 311), we follow the definition of $\mathcal{I}([G]^B)$ (Definition 3.5, p. 314), where the edges inside $!(X)$ form a reflexive, transitive, antisymmetric relation $\le_X$ written $B \to B' \iff B' \le_X B$ (so $B' \in C(B) \iff B' \le_X B$, and we write $B' <_X B$ for $B' \le_X B \land B' \neq B$, and $B' \prec_X B$ for the covering relation: $B' <_X B$ with no $M \in !(X)$ satisfying $B' <_X M <_X B$). Note: the same forest argument works identically if `BG2` is read as a strict partial order by taking the reflexive closure.

For Definition 2.4 (Sec. 2.2, p. 312), we read $\mathrm{nhd}(N)$ as listing each adjacent directed edge once (no duplicate directed edge names, matching *"list, in clockwise order, the edges around a node"*, p. 312, and `F1`), enclosing each edge $a$ in each box of $\{B \in !(X) : a \in C(B) \land N \notin C(B)\}$ once in **inside-out** nesting order matching `C2` (if $B_1 \prec_X \dots \prec_X B_m$ are the !-boxes containing $a$ and not $N$, then $a$ is enclosed directly by $B_1$, then $B_2$, $\dots$, outermost by $B_m$, so $\mathrm{ectx}_{\mathrm{nhd}(N)}(a) = [B_1, \dots, B_m]$), and taken up to edgeterm equivalence (Definition 2.3, eq. (3), p. 312, eliminating empty brackets $[\varepsilon\rangle^A \equiv \varepsilon \equiv \langle\varepsilon]^A$).

Regarding signature typing, under literal Definition 3.2 (p. 313) and Kissinger & Quick `arXiv:1503.01348v1` Definitions 3.2 & 3.4 (pp. 7–8), $\phi_e \in \mathcal{T}_\Sigma$ enforces $\bullet$-arity matching (captured by `BG1`, Definition 1.4, p. 310) and $\infty$-tagging of boxed edges (captured by `BG3`, Definitions 1.6 & 1.8, p. 311), without imposing a linear/cyclic word-order constraint on $e$ against the word $w$ of $(\phi, w) \in \mathcal{M}$. Under this definition, Theorem 1 below is an exact `iff` (see Proposition 1.4 for the stricter word-order-compatible reading).

We say a wire-vertex $a \in W(X)$ is **isolated** if it has $0$ incoming and $0$ outgoing edges in $U(X)$ (ignoring box-to-wire edges from $!(X)$).

### Theorem 1 (Exact Characterization)
For every finite $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed pair $(X, \mathrm{nhd})$, there exists $G \in \mathcal{T}_\Sigma$ (satisfying `F1`–`F2` and `C1`–`C3`) such that $\mathcal{I}(G)$ equals $(X, \mathrm{nhd})$ up to vertex/edge/box renaming and wire homeomorphisms (in the sense of Theorem 3.7, p. 316 of Quick 2015) **if and only if**:
1. $X$ is a $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed !-graph (`BG1`–`BG4`, Definition 1.8, p. 311),
2. $X$ has simple overlap (Definitions 2.1–2.2, p. 312),
3. $\mathrm{nhd}$ is a neighbourhood order on $X$ (Definition 2.4, p. 312; unique adjacent directed edges, inside-out nesting order matching `C2`, modulo eq. (3)), and
4. $X$ has no isolated wire-vertices.

### Proposition 1 (Necessity of Condition 4, Wire Homeomorphism, and Conventions)
1. **Isolated wire-vertex counterexample to the literal statement:** Take $\Sigma = (\{X_0\}, \emptyset)$ and let $X$ have $W(X) = \{a\}$ (typed $X_0$), $N(X) = \emptyset$, $!(X) = \emptyset$, $E(X) = \emptyset$, and $\mathrm{nhd} = \emptyset$. Then `BG1` ($a$ has in-degree $0 \le 1$ and out-degree $0 \le 1$), `BG2`–`BG4` (vacuous), simple overlap (vacuous), and neighbourhood order (vacuous) all hold. Yet structural induction on $\mathcal{T}_\Sigma$ (Definition 3.5, p. 314) shows that every wire-vertex in $\mathcal{I}(G)$ has degree at least $1$ in $U(\mathcal{I}(G))$: $\mathcal{I}(1) = \emptyset$; $\mathcal{I}(1_{\hat b \check a}) = \{a \to b\}$ gives degree $1$; $\mathcal{I}(\phi_e)$ connects every wire-vertex in $e$ to the node $j$; $\mathcal{I}(GH) = \mathcal{I}(G) \cup \mathcal{I}(H)$ never deletes edges; and $\mathcal{I}([G]^B)$ only adds box-vertex edges. Wire homeomorphisms only replace $x \to y \to z$ with $x \to z$ (and inversely) and never create or delete degree-$0$ wire-vertices. Hence no $G \in \mathcal{T}_\Sigma$ maps to $(X, \emptyset)$ even up to renaming and wire homeomorphisms. (Equivalently, one could extend $\mathcal{T}_\Sigma$ with a unary wire-vertex constant, or exclude isolated wire-vertices as in Theorem 1.)
2. **Wire homeomorphism:** Without wire homeomorphisms, the graph $N_1 \to a \to b \to N_2$ with non-nested boxes $B_1, B_2$ ($C(B_1) = \{N_1, a, b\}$, $C(B_2) = \{N_2, a, b\}$) satisfies (1)–(4), yet has **no** preimage under $\mathcal{I}$: producing $a \to b$ forces a subterm $1_{\hat b \check a}$ with $\mathrm{ectx}(\check a) = []$; `C3` on the bound pair $\check a, \hat a$ gives $bs = es \cdot \mathrm{nctx}(\hat a)$ and $es \cdot \mathrm{nctx}(\check a) = \mathrm{ectx}(\hat a) \cdot es \cdot \mathrm{nctx}(\hat a)$, forcing $\mathrm{nctx}(1_{\hat b \check a}) = \mathrm{nctx}(\check a)$ as a multiset to equal $\mathrm{ectx}(\hat a) \uplus \mathrm{nctx}(\hat a)$. Since the boxes containing the wire-vertices $a, b$ include both $B_1$ and $B_2$, $\mathrm{nctx}(1_{\hat b \check a})$ would have to contain both $B_1$ and $B_2$, impossible because $B_1$ and $B_2$ are non-nested. Up to wire homeomorphism (matching Theorem 3.7, p. 316), it equals $\mathcal{I}([\phi_{[\hat a\rangle^{B_2}}]^{B_1} [\psi_{[\check a\rangle^{B_1}}]^{B_2})$.
3. **Closed wire-cycle note:** For a node-free wire-cycle $a_1 \to \dots \to a_k \to a_1$, constructing $1_{\hat a_2 \check a_1} 1_{\hat a_1 \check a_2}$ (using two distinct fresh edge names $a_1 \neq a_2$) maps to $a_1 \to a_2 \to a_1$, which is wire-homeomorphic to the original cycle (for $k = 1$, contracting $a_1 \to a_2 \to a_1 \rightsquigarrow a_1 \to a_1$ via Theorem 3.7's contraction $a \to b \to c \rightsquigarrow a \to c$ with $c = a$). If self-contraction $1_{\hat \alpha_w \check \alpha_w}$ is permitted (literally allowed by Definition 3.2, p. 313, where $a, b \in \mathcal{E}$), setting $T_w := 1_{\hat \alpha_w \check \alpha_w}$ for $k = 1$ yields $\{a_1 \to a_1\}$ directly without requiring $c = a$ in wire homeomorphism.
4. **Stricter word-order-compatible signature reading:** If $\mathcal{T}_\Sigma$ is read more strictly as requiring each edgeterm $e$ in $\phi_e$ to conform to the ordered word $w$ of $(\phi, w) \in \mathcal{M}$ (Definition 3.1, p. 313), then Definition 2.4 alone does not enforce word-order compatibility (counterexample: $\Sigma = (\{X, Y\}, \{(\phi, \check X^\bullet \check Y^\bullet)\})$ with $a : X \to j$, $b : Y \to j$, $\mathrm{nhd}(j) = \check b \check a$), so Theorem 1 then adds that same word-order compatibility condition on $\mathrm{nhd}(j)$.

---

## Proof of Theorem 1

### Forward Direction ($\implies$)
If $\mathcal{I}(G) \equiv (X, \mathrm{nhd})$ up to renaming and wire homeomorphisms, then by **Theorem 3.6** (Sec. 3.2, p. 315) of Quick 2015, $\mathcal{I}(G)$ satisfies (1)–(3). By structural induction on $G$ (Proposition 1.1), $\mathcal{I}(G)$ satisfies (4). Wire homeomorphisms replace $x \to y \to z$ with $x \to z$ (where $x, y$ are wire-vertices; in a !-graph, `BG3` ensures $B \to x \iff B \to y$ for every box $B$, so $C(B)$ restricted to contracted wire-vertices, box-vertices, and node-vertices agrees identically, and edges around node-vertices only rename $y \leftrightarrow x$). Thus $(X, \mathrm{nhd})$ satisfies (1)–(4).

*(Note: under Definition 3.5, p. 314, the node-free cycle $1_{\hat a \check a}$ satisfies (1)–(4) too, and in $\mathcal{I}(GH) = \mathcal{I}(G) \cup \mathcal{I}(H)$, renaming wire-vertices preserves the bijection of wire-vertices in $X$ and $\mathcal{I}(G)$.)*

---

### Reverse Direction ($\impliedby$)

Assume $(X, \mathrm{nhd})$ satisfies (1)–(4). We prove three structural lemmas and then explicitly construct $G \in \mathcal{T}_\Sigma$.

#### Lemma 1 (Forest Structure)
The poset $(!(X), \le_X)$ is a finite rooted forest: for every $B_0 \in !(X)$, the set of strict ancestors $\{B \in !(X) : B_0 <_X B\}$ is totally ordered by $\le_X$.

*Proof.* Suppose for contradiction that $B_1, B_2 \in !(X)$ satisfy $B_0 <_X B_1$ and $B_0 <_X B_2$, with $B_1$ and $B_2$ incomparable under $\le_X$. Then $B_1$ and $B_2$ are non-nested !-boxes, and the box-vertex $B_0$ lies in $C(B_1) \cap C(B_2)$ (since $B_1 \to B_0$ and $B_2 \to B_0$). This contradicts simple overlap (Definition 2.1, p. 312), which requires $C(B_1) \cap C(B_2)$ to contain only wire-vertices (interiors of wires). $\square$

In particular, every $B \in !(X)$ has at most one parent (the unique minimal element of $\{B' : B <_X B'\}$), and we can represent $(!(X), \le_X)$ as a finite rooted forest of boxes with immediate-child relation $\prec_X$.

#### Lemma 2 (Node Box Chains)
For every node-vertex $j \in N(X)$, let $\mathcal{C}(j) := \{B \in !(X) : j \in C(B)\}$. Then $\mathcal{C}(j)$ is an upward-closed chain in $(!(X), \le_X)$:
- Any two $B, B' \in \mathcal{C}(j)$ are comparable under $\le_X$.
- If $B \in \mathcal{C}(j)$ and $B <_X B'$, then $B' \in \mathcal{C}(j)$.

*Proof.* If $B, B' \in \mathcal{C}(j)$ were incomparable, then the node-vertex $j$ would lie in $C(B) \cap C(B')$, contradicting simple overlap. If $B \in \mathcal{C}(j)$ and $B <_X B'$, then $B \in C(B')$, so `BG4` gives $C(B) \subseteq C(B')$, hence $j \in C(B')$. $\square$

Thus each node $j \in N(X)$ has a unique placement in the forest: either the unique minimum element $\min \mathcal{C}(j) \in !(X)$ (if $\mathcal{C}(j) \neq \emptyset$), or the forest root $\top$ (if $\mathcal{C}(j) = \emptyset$). Note that for any $B \in !(X)$, $j \in C(B) \iff \min \mathcal{C}(j) \le_X B$ (where $\top$ is incomparable with and not $\le_X$ any $B$).

#### Lemma 3 (Wire Decomposition and Box Contexts)
By `BG1`, every wire-vertex in $U(X)$ has in-degree $\le 1$ and out-degree $\le 1$. Together with condition (4) (no isolated wire-vertices), the connected components of the subgraph induced by $W(X)$ partition the wire-vertices into maximal directed paths and directed cycles (**wires** $w$), each of one of four types:
- **Type (i) — Internal (two-node) wire:** $u \to a_1 \to \dots \to a_k \to v$ with $k \ge 1$ and $u, v \in N(X)$ (possibly $u = v$).
- **Type (ii) — Boundary (one-node) wire:** $u \to a_1 \to \dots \to a_k$ or $a_1 \to \dots \to a_k \to u$ with $k \ge 1$ and $u \in N(X)$.
- **Type (iii) — Node-free open wire:** $a_1 \to \dots \to a_k$ with $k \ge 2$ (no node-vertex endpoints).
- **Type (iv) — Node-free closed wire-cycle:** $a_1 \to \dots \to a_k \to a_1$ with $k \ge 1$ (no node-vertex endpoints).

*(Note: in Type (i) with $u = v$, $a_1$ is the unique wire-vertex of a self-loop wire $u \to a_1 \to \dots \to a_k \to u$; in Type (ii), the wire has a single node-vertex endpoint $u$ and one open boundary end; in Type (iii), $k \ge 2$ because $k = 1$ would be an isolated wire-vertex, excluded by (4).)*

For any wire $w$:
1. **Constant box membership:** All wire-vertices $a_i$ in $w$ lie in the exact same set of !-boxes $\mathcal{S}_w := \{B \in !(X) : a_1 \in C(B)\}$.
   *Proof:* By `BG3`, for every $B \in !(X)$, $U(C(B))$ is not adjacent to any wire-vertex outside $C(B)$. Hence along every edge $a_i \to a_{i+1}$ between wire-vertices, $a_i \in C(B) \iff a_{i+1} \in C(B)$.
2. **Containment of endpoint chains:** For every node-vertex endpoint $u$ of $w$, $\mathcal{C}(u) \subseteq \mathcal{S}_w$.
   *Proof:* $a_1$ (or $a_k$) is adjacent to $u$, so `BG3` gives $u \in C(B) \implies a_1 \in C(B) \implies B \in \mathcal{S}_w$.
3. **Edge-context structure (`C1`, `C2`, `C3`):**
   Write chains in **inside-out** order (smallest/innermost box first, largest/outermost box last). For a set $S \subseteq !(X)$, say $S$ is a **contiguous chain** if $S$ is totally ordered by $\le_X$ and whenever $B_1, B_2 \in S$ and $M \in !(X)$ satisfy $B_1 <_X M <_X B_2$, we have $M \in S$. Note that if $S$ is a contiguous chain listed inside-out as $[B_1, \dots, B_m]$, then $B_1 \prec_X B_2 \prec_X \dots \prec_X B_m$ (verifying `C2`).

   - **Types (iii) and (iv) (node-free wires):** $\mathcal{S}_w$ is an upward-closed chain in $(!(X), \le_X)$.
     *Proof:* Upward-closed by `BG4`. If $B, B' \in \mathcal{S}_w$ were incomparable, then $a_1 \in C(B) \cap C(B')$ lies in the interior of a wire with **no** node-vertex endpoint, violating simple overlap (which requires at least one node-vertex endpoint).

   - **Type (ii) (boundary wire with endpoint $u$):** Let $E := \mathcal{S}_w \setminus \mathcal{C}(u)$. Then $E$ is a contiguous chain in $(!(X), \le_X)$, disjoint from $\mathcal{C}(u)$.
     *Proof:* Disjointness is immediate (`C1`). If $B, B' \in E$ were incomparable, then $a_1 \in C(B) \cap C(B')$ is on a wire whose sole node-vertex endpoint is $u \notin C(B) \cup C(B')$, contradicting simple overlap. For contiguity, suppose $B_1, B_2 \in E$ and $B_1 <_X M <_X B_2$. By `BG4`, $a_1 \in C(B_1) \subseteq C(M)$, so $M \in \mathcal{S}_w$; and $M \notin \mathcal{C}(u)$ because otherwise Lemma 2 would give $B_2 \in \mathcal{C}(u)$, contradicting $B_2 \in E$. Hence $M \in E$.

   - **Type (i) (two-node wire with endpoints $u, v$, possibly $u = v$):** Write $\mathcal{C}_u := \mathcal{C}(u)$, $\mathcal{C}_v := \mathcal{C}(v)$, $E_u := \mathcal{S}_w \setminus \mathcal{C}_u$, $E_v := \mathcal{S}_w \setminus \mathcal{C}_v$. Then:
     - **(a) Disjointness (`C1`):** $E_u \cap \mathcal{C}_u = \emptyset$ and $E_v \cap \mathcal{C}_v = \emptyset$ by definition.
     - **(b) Case 1 — $\mathcal{C}_u$ and $\mathcal{C}_v$ are incomparable** (i.e., neither $\mathcal{C}_u \subseteq \mathcal{C}_v$ nor $\mathcal{C}_v \subseteq \mathcal{C}_u$; in particular both are nonempty and $u \neq v$).
       We claim $\mathcal{S}_w = \mathcal{C}_u \cup \mathcal{C}_v$.
       Let $B_u := \min \mathcal{C}_u$ and $B_v := \min \mathcal{C}_v$. Note $B_u$ and $B_v$ are incomparable (if say $B_u \le_X B_v$, then upward-closure of $\mathcal{C}_u$ would give $\mathcal{C}_v \subseteq \mathcal{C}_u$, contradiction). Suppose for contradiction there exists $B \in \mathcal{S}_w \setminus (\mathcal{C}_u \cup \mathcal{C}_v)$.
       - We cannot have $B_u \le_X B$ (else $B \in \mathcal{C}_u$ by upward-closure) nor $B_v \le_X B$ (else $B \in \mathcal{C}_v$).
       - If $B <_X B_u$, then $B$ and $B_v$ are incomparable (we cannot have $B_v \le_X B$ since that implies $B_v <_X B_u$; we cannot have $B \le_X B_v$ since Lemma 1 would make $B_u, B_v$ comparable as ancestors of $B$!). Then $a_1 \in C(B) \cap C(B_v)$, while $u \notin C(B)$ (since $B \notin \mathcal{C}_u$) and $u \notin C(B_v)$ (since $B_v \notin \mathcal{C}_u$, because $B_u \not\le_X B_v$), contradicting simple overlap!
       - Symmetrically, if $B <_X B_v$, then $B$ and $B_u$ are incomparable, $a_1 \in C(B) \cap C(B_u)$, and $v \notin C(B) \cup C(B_u)$, contradicting simple overlap!
       - Otherwise, $B$ is incomparable with both $B_u$ and $B_v$. Then $a_1 \in C(B) \cap C(B_u)$, while $v \notin C(B)$ and $v \notin C(B_u)$ (since $B_v \not\le_X B_u$), contradicting simple overlap!
       Hence $\mathcal{S}_w = \mathcal{C}_u \cup \mathcal{C}_v$. Let $\mathcal{L} := \mathcal{C}_u \cap \mathcal{C}_v$, $P_u := \mathcal{C}_u \setminus \mathcal{L}$, $P_v := \mathcal{C}_v \setminus \mathcal{L}$ (each listed inside-out). Since $\mathcal{C}_u, \mathcal{C}_v$ are upward-closed chains, $\mathcal{L}$ is a common upward-closed suffix of both $\mathcal{C}_u$ and $\mathcal{C}_v$, so $\mathcal{C}_u = P_u \cdot \mathcal{L}$ and $\mathcal{C}_v = P_v \cdot \mathcal{L}$, while $E_u = P_v$ and $E_v = P_u$ are contiguous chains (`C2` holds!). For `C3`, choose $es := []$ and $bs := \mathcal{L}$:
       $$es \cdot \mathcal{C}_v = P_v \cdot \mathcal{L} = E_u \cdot bs, \qquad es \cdot \mathcal{C}_u = P_u \cdot \mathcal{L} = E_v \cdot bs.$$
     - **(c) Case 2 — $\mathcal{C}_u$ and $\mathcal{C}_v$ are comparable** (WLOG $\mathcal{C}_u \subseteq \mathcal{C}_v$, including $\mathcal{C}_u = \mathcal{C}_v$ and $u = v$).
       Write $\mathcal{C}_v = P_v \cdot \mathcal{C}_u$ (inside-out, with $P_v = \mathcal{C}_v \setminus \mathcal{C}_u$, possibly empty) and $E := \mathcal{S}_w \setminus \mathcal{C}_v$. Then $E_u = E \cup P_v$ and $E_v = E$.
       1. *$E$ is a contiguous chain:* If $B, B' \in E$ were incomparable, then $a_1 \in C(B) \cap C(B')$ with $u, v \notin C(B) \cup C(B')$ (since $\mathcal{C}_u \subseteq \mathcal{C}_v$), contradicting simple overlap. If $B_1, B_2 \in E$ and $B_1 <_X M <_X B_2$, then $M \in \mathcal{S}_w$ by `BG4` and $M \notin \mathcal{C}_v$ by upward-closure of $\mathcal{C}_v$, so $M \in E$.
       2. *If $P_v \neq \emptyset$, then every $B \in E$ satisfies $B <_X \min P_v$:* Let $B_v := \min P_v = \min \mathcal{C}_v$, and let $B \in E$. We cannot have $B_v \le_X B$ (else $B \in \mathcal{C}_v$). If $B$ and $B_v$ were incomparable, then $a_1 \in C(B) \cap C(B_v)$, while $u \notin C(B)$ (since $B \notin \mathcal{C}_v \supseteq \mathcal{C}_u$) and $u \notin C(B_v)$ (since $B_v \in P_v = \mathcal{C}_v \setminus \mathcal{C}_u$, so $B_v \notin \mathcal{C}_u$), contradicting simple overlap! Thus $B <_X B_v$ for every $B \in E$.
       3. *`C2` holds for both $E_u$ and $E_v$:* $E_v = E$ is already a contiguous chain. If $P_v = \emptyset$, then $E_u = E$ is a contiguous chain. If $P_v \neq \emptyset$ and $E = \emptyset$, then $E_u = P_v$ is a contiguous chain (since $\mathcal{C}_u$ is upward-closed in $\mathcal{C}_v$). If both $P_v \neq \emptyset$ and $E \neq \emptyset$, then $E_u$ in inside-out order is $E \cdot P_v$ (by step 2); to check contiguity across the boundary, let $B_{\max} := \max E$ and $B_v := \min P_v$, so $B_{\max} <_X B_v$. If $B_{\max} <_X M <_X B_v$, then $M \in \mathcal{S}_w$ by `BG4` and $M \notin \mathcal{C}_v$ (since $B_v = \min \mathcal{C}_v$), so $M \in E$, contradicting $B_{\max} = \max E$. Hence $E \prec_X P_v$ at the boundary, and `C2` holds!
       4. *`C3` holds:* Choose $es := E$ and $bs := \mathcal{C}_u$ (both inside-out):
          $$es \cdot \mathcal{C}_v = E \cdot P_v \cdot \mathcal{C}_u = E_u \cdot bs, \qquad es \cdot \mathcal{C}_u = E \cdot \mathcal{C}_u = E_v \cdot bs.$$
          (Note: if $u = v$, then $P_v = \emptyset$, $E_u = E_v = E$, and both equations reduce to $E \cdot \mathcal{C}_u = E \cdot \mathcal{C}_u$.)
       5. *(Symmetrically, if $\mathcal{C}_v \subsetneq \mathcal{C}_u$, swap $u$ and $v$.)* $\square$

*(Remark on Type (i) Case 2 when $P_v = \emptyset$ and $E \neq \emptyset$: an element $B \in E$ can be either strictly below $\min \mathcal{C}_u$, or incomparable with $\min \mathcal{C}_u$ — both satisfy simple overlap and `C1`–`C3`! For instance, $G = [\phi_{[\hat a\rangle^{B'}} \psi_{[\check a\rangle^{B'}}]^B [1]^{B'}$ has $P_v = \emptyset$ and $E = \{B'\}$ incomparable with $B$.)*

#### Construction of $G \in \mathcal{T}_\Sigma$
1. **Wire contraction (up to wire homeomorphism):** Assign a distinct fresh edge name $\alpha_w$ to each wire $w$ of Types (i)–(ii); assign a pair of distinct fresh edge names $(\alpha_w, \beta_w)$ to each wire $w$ of Types (iii)–(iv).
   - For each node $j \in N(X)$ (with $\tau(j) = \phi \in \mathcal{M}$), obtain the edgeterm $e_j$ from $\mathrm{nhd}(j)$ by replacing every edge name $a_i$ belonging to wire $w$ (of Type (i) or (ii)) with $\alpha_w$. (By Definition 2.4, p. 312, bullet 1 — which lists the sets $\{w : w \to N\}$ and $\{w : N \to w\}$ without repetition, matching `F1` — each wire $w$ enters $j$ via at most one wire-vertex $a_i$ and leaves $j$ via at most one wire-vertex $a_{i'}$, each appearing once in $\mathrm{nhd}(j)$; even if $w$ is a self-loop on $j$, $\check a_i$ and $\hat a_{i'}$ become $\check \alpha_w$ and $\hat \alpha_w$, which are distinct directed edges!)
   - Define the atomic tensor $T_j := \phi_{e_j}$ and assign it to placement $\min \mathcal{C}(j)$ (or $\top$ if $\mathcal{C}(j) = \emptyset$).
   - For each Type (iii) wire $w$ ($a_1 \to \dots \to a_k$, $k \ge 2$), define the tensor $T_w := 1_{\hat \beta_w \check \alpha_w}$ and assign it to placement $\min \mathcal{S}_w$ (or $\top$ if $\mathcal{S}_w = \emptyset$).
   - For each Type (iv) wire $w$ ($a_1 \to \dots \to a_k \to a_1$, $k \ge 1$), define the tensor $T_w := 1_{\hat \beta_w \check \alpha_w} 1_{\hat \alpha_w \check \beta_w}$ (or $T_w := 1_{\hat \alpha_w \check \alpha_w}$ when $k = 1$ if self-contraction is permitted; see Proposition 1.3) and assign it to placement $\min \mathcal{S}_w$ (or $\top$ if $\mathcal{S}_w = \emptyset$).
2. **Recursive forest assembly:** By Lemma 1, $(!(X), \le_X)$ is a finite rooted forest. For each $B \in !(X)$ (bottom-up), define
   $$G_B := \Bigl[\, \prod_{j : \min \mathcal{C}(j) = B} T_j \;\cdot\; \prod_{w \in \mathrm{III}\cup\mathrm{IV} : \min \mathcal{S}_w = B} T_w \;\cdot\; \prod_{B' \prec_X B} G_{B'} \,\Bigr]^B,$$
   where an empty product equals $1$ (yielding $[1]^B$). Finally, set
   $$G := \prod_{j : \mathcal{C}(j) = \emptyset} T_j \;\cdot\; \prod_{w \in \mathrm{III}\cup\mathrm{IV} : \mathcal{S}_w = \emptyset} T_w \;\cdot\; \prod_{B \text{ root}} G_B$$
   (again taking an empty product to be $1$).

#### Verification of `F1`–`F2`, `C1`–`C3`, and $\mathcal{I}(G) \equiv (X, \mathrm{nhd})$
- **`F1`:** Fresh names are disjoint across distinct wires. For a Type (i) wire $u \to \dots \to v$, `BG1` gives a single outgoing edge $u \to a_1$ and a single incoming edge $a_k \to v$, so $\hat \alpha_w$ appears once (in $e_u$) and $\check \alpha_w$ appears once (in $e_v$). For a Type (ii) wire, exactly one of $\hat \alpha_w, \check \alpha_w$ appears once. For a Type (iii) wire, $\check \alpha_w$ and $\hat \beta_w$ each appear once. For a Type (iv) wire, $\check \alpha_w, \hat \beta_w, \check \beta_w, \hat \alpha_w$ each appear once (or $\check \alpha_w, \hat \alpha_w$ each once for $k = 1$ with $1_{\hat \alpha_w \check \alpha_w}$).
- **`F2`:** Each $B \in !(X)$ is wrapped in $[\cdots]^B$ exactly once (since each non-root $B$ has a unique parent in the forest of Lemma 1).
- **Nesting and contexts:** By construction, for every node $j$, $\mathrm{nctx}_G(\check \alpha_w) = \mathcal{C}(j)$ (resp. $\mathrm{nctx}_G(\hat \alpha_w) = \mathcal{C}(j)$) in inside-out order; and by Definition 2.4 (p. 312) bullet 2 (inside-out convention), $\mathrm{ectx}_G(\check \alpha_w) = \mathcal{S}_w \setminus \mathcal{C}(j)$ (resp. $\mathrm{ectx}_G(\hat \alpha_w) = \mathcal{S}_w \setminus \mathcal{C}(j)$). For every Type (iii)–(iv) wire $w$, all occurrences of $\alpha_w, \beta_w$ have $\mathrm{ectx}_G = []$ and $\mathrm{nctx}_G = \mathcal{S}_w$.
- **`C1`–`C3`:** Follow immediately from Lemma 3 for all four wire types! (In Type (iv), $\mathrm{ectx}_G = []$ and $\mathrm{nctx}_G(\check \alpha_w) = \mathrm{nctx}_G(\hat \alpha_w) = \mathcal{S}_w$, so $es = [], bs = \mathcal{S}_w$ satisfies `C3` for both $\alpha_w$ and $\beta_w$.)
- **Box membership and graph equality $\mathcal{I}(G) \equiv (X, \mathrm{nhd})$:**
  - *Box-vertices and edges inside $!(X)$:* By construction of $G_B$, $B' \in C_{\mathcal{I}(G)}(B) \iff B' \le_X B \iff B' \in C_X(B)$.
  - *Node-vertices:* $N(\mathcal{I}(G)) = N(X)$ (indexed by $j$), with exact same types $\tau(j)$ and exact same edgeterms $\mathrm{nhd}'(j) = e_j$ (matching $\mathrm{nhd}(j)$ under wire renaming). Moreover $j \in C_{\mathcal{I}(G)}(B) \iff B \in \mathcal{C}(j) \iff j \in C_X(B)$.
  - *Wire-vertices, $U(X)$-edges, and box-to-wire edges:*
    - Each Type (i) wire $u \to a_1 \to \dots \to a_k \to v$ becomes $u \to \alpha_w \to v$ in $\mathcal{I}(G)$, which is wire-homeomorphic to $u \to a_1 \to \dots \to a_k \to v$ (keeping $u$'s outgoing and $v$'s incoming typing tags identical). Its box set in $\mathcal{I}(G)$ is
      $$\bigl(\mathcal{C}(u) \cup (\mathcal{S}_w \setminus \mathcal{C}(u))\bigr) \cup \bigl(\mathcal{C}(v) \cup (\mathcal{S}_w \setminus \mathcal{C}(v))\bigr) = \mathcal{S}_w,$$
      matching the box set of every $a_i$ in $X$ (Lemma 3.1).
    - Each Type (ii) wire $u \to a_1 \to \dots \to a_k$ (or reverse) becomes $u \to \alpha_w$ (or $\alpha_w \to u$), wire-homeomorphic to the original wire, with box set $\mathcal{C}(u) \cup (\mathcal{S}_w \setminus \mathcal{C}(u)) = \mathcal{S}_w$.
    - Each Type (iii) wire $a_1 \to \dots \to a_k$ ($k \ge 2$) becomes $\alpha_w \to \beta_w$, wire-homeomorphic to $a_1 \to \dots \to a_k$, with box set $\mathcal{S}_w$ for both $\alpha_w$ and $\beta_w$.
    - Each Type (iv) wire $a_1 \to \dots \to a_k \to a_1$ ($k \ge 1$) becomes $\alpha_w \to \beta_w \to \alpha_w$ (or $\alpha_w \to \alpha_w$ for $k = 1$ with $1_{\hat \alpha_w \check \alpha_w}$), wire-homeomorphic to $a_1 \to \dots \to a_k \to a_1$, with box set $\mathcal{S}_w$ for its wire-vertex(es).
  - *Edge typing:* Since every $e_j$ preserves the exact input/output wire names and $\alpha_w$ inherits the type of $w$, the derived typing agrees with $\tau$ on all vertices and edges.

Therefore $\mathcal{I}(G) \equiv (X, \mathrm{nhd})$ up to renaming and wire homeomorphisms. $\square$

---

## Scope and Non-Claims

- **Word-order signature reading:** As detailed in Conventions and Proposition 1.4, Theorem 1 is an exact `iff` under literal Definition 3.2 (p. 313) and Kissinger & Quick `arXiv:1503.01348v1` Definitions 3.2 & 3.4 (pp. 7–8); under a stricter word-order-compatible reading of $\mathcal{T}_\Sigma$ against $(\phi, w) \in \mathcal{M}$ (Definition 3.1, p. 313), Theorem 1 adds that same word-order compatibility condition on $\mathrm{nhd}(j)$.
- **Verification & formalization:** [verify.py](verify.py) performs exact finite verification (reconstructing and round-tripping all single-wire posets and multi-wire two-node examples plus the isolated wire-vertex counterexample). This is an **internally audited written proof**, **not** formalized in Lean 4 and **not** external peer review.
