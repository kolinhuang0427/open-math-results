# Proof: `LF3Edge` is `P`-Complete for Max Degree $\le 5$ and for Planar Graphs of Max Degree $\le 7$ (`GHR95 B.1.8`)

## Problem Definition

Let $G = (V, E)$ be a simple undirected graph with a strict total ordering $e_1 < e_2 < \dots < e_m$ on $E$. The *lexicographically first maximal triangle-free edge-induced subgraph* (`LF3Edge`, Problem B.1.8 / A.2.21 in Greenlaw–Hoover–Ruzzo 1995; Miyano 1988, 1989) is the subset $S \subseteq E$ computed greedily by initializing $S = \emptyset$ and, for $t = 1, \dots, m$, adding $e_t = \{u, v\}$ to $S$ if and only if $S \cup \{e_t\}$ contains no triangle ($C_3$), i.e., there is no vertex $w \in V$ such that both $\{u, w\}$ and $\{v, w\}$ belong to $S$ (equivalently, both precede $e_t$ and are included in $S$).

We write $v(e) = 1$ if $e \in S$ and $v(e) = 0$ if $e \notin S$. For any edge $e = \{u, v\}$, $v(e) = 1$ iff no vertex $w \in N_{<e}(u) \cap N_{<e}(v)$ satisfies $v(\{u, w\}) = v(\{v, w\}) = 1$, where $N_{<e}(x)$ denotes the set of neighbors of $x$ via edges strictly preceding $e$.

The decision problem asks, given $(G, <, e^*)$, whether $e^* \in S$. Membership in $\mathsf{P}$ (and in $\mathsf{FP}$ for computing all of $S$) is immediate by executing the greedy loop in polynomial time (in fact $O(m)$ time for bounded degree).

---

## Theorem A (General Graphs, $\Delta(G) \le 5$)

> **Theorem A.** `LF3Edge` restricted to simple undirected graphs with maximum degree at most $5$ is $\mathsf{P}$-complete under logspace many-one reductions (and its search/construction version is $\mathsf{FP}$-complete).

### Wire Invariant

We reduce from topologically ordered `NAND-CVP`: given Boolean inputs $x_0, \dots, x_{m-1} \in \{0, 1\}$ and gates $g_i = \operatorname{NAND}(g_{j_i}, g_{k_i})$ for $i = m, \dots, n-1$ with $0 \le j_i, k_i < i$ (allowing $j_i = k_i$), decide whether $g_{n-1} = 1$. (Standard `CVP` with `AND`, `OR`, `NOT`, and constants reduces to `NAND-CVP` in logspace via constant-size replacements $\neg a = \operatorname{NAND}(a, 1)$, $a \wedge b = \operatorname{NAND}(\operatorname{NAND}(a,b), 1)$, $a \vee b = \operatorname{NAND}(\operatorname{NAND}(a,1), \operatorname{NAND}(b,1))$.)

During the construction, we maintain a finite list of *active wires* $w = (p, q)$ representing Boolean values $\mathrm{val}(w) \in \{0, 1\}$ via the invariant:
1. $e_w = \{p, q\}$ is an already-emitted edge with $v(e_w) = \mathrm{val}(w)$.
2. $\deg(p) \le 3$ and $\deg(q) \le 2$ in the graph constructed so far.
3. (**Closed-neighborhood disjointness / distance $\ge 3$**) Writing $N[p, q] := \{p, q\} \cup N(p) \cup N(q)$ (in the graph constructed so far), the sets $N[p, q]$ are pairwise disjoint across all distinct active wires.

Every gadget consumes its input wire(s) (which are removed from the active list and whose endpoints are *never* part of any subsequent active wire), emits a constant number of edges strictly after all previously emitted edges, uses only fresh vertices (except the input wire endpoints), and preserves invariants (1)–(3) and $\Delta(G) \le 5$.

### Gadgets (All Edges Strictly Ordered as Listed)

1. **`CONST_1()`** — fresh vertices $p, q$; edge:
   $$(p, q).$$
   No earlier triangle exists, so $v(p, q) = 1$. Degrees: $\deg(p) = 1 \le 3$, $\deg(q) = 1 \le 2$. $N[p, q] = \{p, q\}$.

2. **`CONST_0()`** — fresh vertices $p, q, c$; edges:
   $$(p, c),\; (q, c),\; (p, q).$$
   First two edges have no earlier triangles, so $v(p, c) = v(q, c) = 1$; then $(p, q)$ forms a triangle with $c$, so $v(p, q) = 0$. Degrees: $\deg(p) = 2 \le 3$, $\deg(q) = 2 \le 2$, $\deg(c) = 2 \le 5$. $N[p, q] = \{p, q, c\}$.

3. **`COPY(a, b)`** (auxiliary gadget; requires an active wire $\{a, b\}$ carrying $x$ with $\deg(a) \le 4, \deg(b) \le 3$) — fresh vertices $r, s$; edges:
   $$(a, r),\; (b, r),\; (b, s),\; (r, s).$$
   - $(a, r)$: $r$ is fresh $\implies v(a, r) = 1$.
   - $(b, r)$: $N_{<(b,r)}(r) = \{a\}$, unique triangle $(a, b, r)$ with $v(a, r) = 1$, $v(a, b) = x$ $\implies v(b, r) = \neg x$.
   - $(b, s)$: $s$ is fresh $\implies v(b, s) = 1$.
   - $(r, s)$: $N_{<(r,s)}(s) = \{b\}$, unique triangle $(b, r, s)$ with $v(b, s) = 1$, $v(b, r) = \neg x$ $\implies v(r, s) = x$.
   Degrees added: $a: +1$, $b: +2$; new degrees: $\deg(r) = 3$, $\deg(s) = 2$. All $\le 5$. Output wire is $(r, s)$ with $N[r, s] = \{a, b, r, s\}$.

4. **`NAND(w_x, w_y)`** on distinct active wires $w_x = (v_0, v_1)$ (value $x$) and $w_y = (v_2, v_3)$ (value $y$) — fresh vertices $v_4, v_5, v_6$; 9 edges:
   $$(v_0, v_2),\; (v_1, v_5),\; (v_0, v_5),\; (v_2, v_5),\; (v_5, v_6),\; (v_3, v_4),\; (v_3, v_5),\; (v_3, v_6),\; (v_6, v_4).$$
   By invariant (3), $N[v_0, v_1] \cap N[v_2, v_3] = \emptyset$, so $\{v_0, v_2\}$ is not an existing edge, $v_0 \ne v_2$, and all 9 edges are new and simple. Evaluating in order:
   - $(v_0, v_2)$: $N(v_0) \cap N(v_2) = \emptyset$ (before step 1) $\implies v(v_0, v_2) = 1$.
   - $(v_1, v_5)$: $v_5$ is fresh $\implies v(v_1, v_5) = 1$.
   - $(v_0, v_5)$: $N_{<(v_0,v_5)}(v_5) = \{v_1\}$, unique triangle $(v_0, v_1, v_5)$ $\implies v(v_0, v_5) = \neg x$.
   - $(v_2, v_5)$: $N_{<(v_2,v_5)}(v_5) = \{v_0, v_1\}$; since $v_2 \notin N(v_1)$, unique triangle $(v_0, v_2, v_5)$ with $v(v_0, v_2) = 1, v(v_0, v_5) = \neg x$ $\implies v(v_2, v_5) = x$.
   - $(v_5, v_6)$: $v_6$ is fresh $\implies v(v_5, v_6) = 1$.
   - $(v_3, v_4)$: $v_4$ is fresh $\implies v(v_3, v_4) = 1$.
   - $(v_3, v_5)$: $N_{<(v_3,v_5)}(v_5) = \{v_0, v_1, v_2, v_6\}$; since $v_3 \notin N(v_0) \cup N(v_1)$ and $v_6$ is only adjacent to $v_5$, unique triangle $(v_2, v_3, v_5)$ with $v(v_2, v_5) = x, v(v_2, v_3) = y$ $\implies v(v_3, v_5) = \operatorname{NAND}(x, y)$.
   - $(v_3, v_6)$: $N_{<(v_3,v_6)}(v_6) = \{v_5\}$, unique triangle $(v_3, v_5, v_6)$ with $v(v_5, v_6) = 1, v(v_3, v_5) = \operatorname{NAND}(x, y)$ $\implies v(v_3, v_6) = x \wedge y$.
   - $(v_6, v_4)$: $N_{<(v_6,v_4)}(v_4) = \{v_3\}$, unique triangle $(v_3, v_4, v_6)$ with $v(v_3, v_4) = 1, v(v_3, v_6) = x \wedge y$ $\implies v(v_6, v_4) = \operatorname{NAND}(x, y)$.
   Degrees:
   - $v_0: \le 3 + 2 = 5$, $v_1: \le 2 + 1 = 3$, $v_2: \le 3 + 2 = 5$, $v_3: \le 2 + 3 = 5$,
   - $v_5: 5$, $v_6: 3$, $v_4: 2$.
   Output wire is $(v_6, v_4)$ with $\deg(v_6) = 3, \deg(v_4) = 2$. Its closed neighborhood is $N[v_6, v_4] = \{v_3, v_4, v_5, v_6\}$; since $v_4, v_5, v_6$ are fresh and $v_3$ belonged only to $N[v_2, v_3]$, $N[v_6, v_4]$ is disjoint from $N[p', q']$ for every remaining active wire $(p', q')$.

5. **`FANOUT_2(w)`** on active wire $w = (v_0, v_1)$ (value $x$, $\deg(v_0) \le 3, \deg(v_1) \le 2$) — fresh vertices $v_2, v_3, v_4$; 7 core edges:
   $$(v_0, v_2),\; (v_0, v_3),\; (v_1, v_2),\; (v_1, v_4),\; (v_1, v_3),\; (v_2, v_4),\; (v_3, v_4).$$
   Since $v_2, v_3, v_4$ are fresh and $\{v_2, v_3\}$ is absent:
   - $v(v_0, v_2) = v(v_0, v_3) = v(v_1, v_4) = 1$;
   - $v(v_1, v_2) = \neg x$ (unique tri $(v_0, v_1, v_2)$), $v(v_1, v_3) = \neg x$ (unique tri $(v_0, v_1, v_3)$);
   - $v(v_2, v_4) = x$ (unique tri $(v_1, v_2, v_4)$), $v(v_3, v_4) = x$ (unique tri $(v_1, v_3, v_4)$).
   Degrees after core: $v_0 \le 5, v_1 \le 5, v_2 = 3, v_3 = 3, v_4 = 3$.
   Next apply two inner copies (both fresh pairs, using `COPY` on $(v_4, v_2)$ and $(v_4, v_3)$, which raises $v_4: 3 \to 4 \to 5$, $v_2: 3 \to 5$, $v_3: 3 \to 5$):
   $$u_1 = \mathrm{COPY}(v_4, v_2) = (r_1, s_1),\qquad u_2 = \mathrm{COPY}(v_4, v_3) = (r_2, s_2).$$
   Each $u_\ell$ carries $x$ with $\deg(r_\ell) = 3, \deg(s_\ell) = 2$ (and $N_{<}(r_\ell), N_{<}(s_\ell)$ intersect $\{v_0, \dots, v_4\}$ only inside $\{v_4, v_{1+\ell}\}$, creating no extra triangles). Finally apply two outer copies to separate closed neighborhoods:
   $$w_1 = \mathrm{COPY}(r_1, s_1) = (p_1, q_1),\qquad w_2 = \mathrm{COPY}(r_2, s_2) = (p_2, q_2).$$
   Then $\deg(r_\ell) = \deg(s_\ell) = 4 \le 5$, $\deg(p_\ell) = 3, \deg(q_\ell) = 2$, $v(w_1) = v(w_2) = x$, and $N[p_1, q_1] = \{p_1, q_1, r_1, s_1\}$ and $N[p_2, q_2] = \{p_2, q_2, r_2, s_2\}$ are pairwise disjoint and disjoint from all previously existing vertices.

   *(Remark: once a wire is consumed by `NAND` or `FANOUT_2`, its endpoints are never attached to any future edge. Therefore, no triangle is ever created retroactively involving consumed edges, and every vertex in the entire graph has degree $\le 5$.)*

### Reduction and Logspace Computability

Given a `NAND-CVP` instance $(x_0, \dots, x_{m-1}; g_m, \dots, g_{n-1})$ with $g_i = \operatorname{NAND}(g_{j_i}, g_{k_i})$:
- Emit `CONST_1` (if $x_i = 1$) or `CONST_0` (if $x_i = 0$) for $i = 0, \dots, m-1$, giving initial active wires $r_0, \dots, r_{m-1}$.
- For $i = m, \dots, n-1$ in order:
  1. $(r'_{j_i}, c_{j_i}) \leftarrow \mathrm{FANOUT\_2}(r_{j_i})$; replace $r_{j_i} \leftarrow r'_{j_i}$.
  2. $(r'_{k_i}, c_{k_i}) \leftarrow \mathrm{FANOUT\_2}(r_{k_i})$; replace $r_{k_i} \leftarrow r'_{k_i}$. *(This works verbatim when $j_i = k_i$, since $r'_{j_i}$ is a fresh active wire.)*
  3. $r_i \leftarrow \mathrm{NAND}(c_{j_i}, c_{k_i})$.
- Output the graph $G$ with edges ordered lexicographically by `(phase_i, step, local_rank)` and designated edge $e^* = e_{r_{n-1}}$.

By induction on $i$, $v(e_{r_t}) = g_t$ for all $t$, so $e^* \in S \iff g_{n-1} = 1$. Moreover, all $n$ registers $r_0, \dots, r_{n-1}$ remain exposed simultaneously in $S$ (so the same reduction reduces multi-output `NAND-CVP` to computing $S$, yielding $\mathsf{FP}$-completeness). The graph is simple and has $\Delta(G) \le 5$. To emit the incident wire IDs for phase $i$ in `LOGSPACE`, the transducer needs only scan backwards over $i' = i-1, i-2, \dots, t$ to locate the most recent phase $i'$ that replaced register $r_t$ (requiring only $O(\log n)$ bits of workspace). $\square$

---

## Theorem B (Planar Graphs, $\Delta(G) \le 7$)

> **Theorem B.** `LF3Edge` restricted to simple undirected **planar** graphs with maximum degree at most $7$ is $\mathsf{P}$-complete under logspace many-one reductions (and its search/construction version is $\mathsf{FP}$-complete).

### Outer-Face Planar Invariant

Every active wire is now oriented on the top boundary of the outer face as $w = (L, R, o)$ (walking left-to-right along the top outer face), where $o = \text{`32'}$ means $\deg(L) \le 3, \deg(R) \le 2$ and $o = \text{`23'}$ means $\deg(L) \le 2, \deg(R) \le 3$. All active wires $w_0, \dots, w_{t-1}$ lie consecutively on the outer face in left-to-right order with pairwise disjoint closed neighborhoods $N[L, R]$.

Each gadget below is planar and admits a plane embedding placing its input wire(s) consecutively on the bottom boundary and its output wire(s) consecutively on the top boundary in the stated cyclic order (so splicing the gadget into the exterior face along its consecutive input edges preserves planarity and leaves the updated wire list on the outer face):

1. **`CONST_1` / `CONST_0`:** Identical to Theorem A (trivially outer-face planar, valid for either orientation `'32'` or `'23'`).

2. **`COPY(w, o_out)`** (planar wire passthrough & orientation flipper between `'32'` and `'23'`):
   Given $w = (L, R, o_{\text{in}})$ on the bottom:
   - If $o_{\text{out}} = \text{`32'}$, apply `COPY(a=L, b=R)` outputting $(r, s, \text{`32'})$ (boundary ccw: $[L, R, s, r]$).
   - If $o_{\text{out}} = \text{`23'}$, apply `COPY(a=R, b=L)` outputting $(s, r, \text{`23'})$ (boundary ccw: $[L, R, r, s]$).
   In all four cases $(o_{\text{in}}, o_{\text{out}}) \in \{\text{`32'}, \text{`23'}\}^2$, the gadget is outer-face planar with boundary $[L, R, R', L']$ and all degrees $\le 5$.

3. **Planar `NAND(w_x, w_y)`** on adjacent wires $w_x, w_y$:
   First apply `COPY` if needed to ensure $w_x = (v_1, v_0, \text{`23'})$ and $w_y = (v_2, v_3, \text{`32'})$. Then attach the exact 9-edge `NAND` gadget from Theorem A. It admits a plane embedding with full CCW outer-face cycle $[v_1, v_0, v_2, v_3, v_4, v_6, v_5]$ ($v_5$ lies on the left outer boundary and is never touched again, leaving terminals $[v_1, v_0, v_2, v_3, v_4, v_6]$ in CCW cyclic order on the outer face), outputting $(v_6, v_4, \text{`32'})$ on top with all degrees $\le 5$.
   *(In particular, `NEG(w) := NAND(w, CONST_1('32'))` is outer-face planar with $\Delta \le 5$.)*

4. **Planar `FANOUT_2(w)`** ($\Delta \le 7$) on $w$ (oriented to $(v_0, v_1, \text{`32'})$):
   Add fresh vertex $v_2$ on top and three interior vertices $i_1, i_2, i_3$ inside triangle $(v_0, v_1, v_2)$, with 9 strictly ordered edges:
   $$(v_0, i_1),\; (v_1, i_1),\; (i_1, i_2),\; (v_1, i_2),\; (i_2, i_3),\; (v_1, i_3),\; (i_3, v_2),\; (v_1, v_2),\; (v_0, v_2).$$
   - The interior fan forces $v(v_0, i_1) = v(i_1, i_2) = v(i_2, i_3) = v(i_3, v_2) = 1$, hence alternating values $v(v_1, i_1) = \neg x$, $v(v_1, i_2) = x$, $v(v_1, i_3) = \neg x$, and $v(v_1, v_2) = x$.
   - For $(v_0, v_2)$, since $i_1, i_2, i_3$ do not connect to both $v_0$ and $v_2$, the unique earlier triangle is $(v_0, v_1, v_2)$ with $v(v_0, v_1) = v(v_1, v_2) = x$, giving $v(v_0, v_2) = \neg x$.
   - Degrees after the 9 core edges: $\deg(v_0) \le 5$, $\deg(v_1) \le 6$, $\deg(v_2) = 3$, $\deg(i_1) = \deg(i_2) = \deg(i_3) = 3$.
   - Next apply two inner copies along the outer edges $(v_0, v_2)$ and $(v_2, v_1)$ (using the relaxed degree precondition $\deg(a) \le 6, \deg(b) \le 5$ for $\Delta \le 7$):
     - $u_L = \mathrm{COPY}(a=v_0, b=v_2)$ (outputting `32`, value $\neg x$; raises $v_0 \le 6$, $v_2 = 5$),
     - $u_R = \mathrm{COPY}(a=v_1, b=v_2)$ (outputting `23`, value $x$; raises $v_1 \le 7$, $v_2 = 7$).
   - Apply two outer copies $w_L = \mathrm{COPY}(u_L, \text{`32'})$ (value $\neg x$) and $w_R = \mathrm{COPY}(u_R, \text{`32'})$ (value $x$) to make closed neighborhoods disjoint.
   - Finally negate the left branch via $w_L^+ = \mathrm{NEG}(w_L)$ (value $x$, orient `'32'`).
   Every vertex has degree $\le 7$, both outputs $(w_L^+, w_R)$ carry $x$ with orientation `'32'` and pairwise disjoint closed neighborhoods, and the outer-face boundary is $[v_0, v_1, R_R, L_R, R_L^+, L_L^+]$.

5. **Planar `XOR` and `CROSSOVER`:**
   - `XOR(w_x, w_y)` (4-`NAND` planar identity, zero crossings): $(x_1, x_2) = \mathrm{FANOUT\_2}(w_x)$, $(y_1, y_2) = \mathrm{FANOUT\_2}(w_y)$, $t = \mathrm{NAND}(x_2, y_1)$, $(t_1, t_2) = \mathrm{FANOUT\_2}(t)$, $a = \mathrm{NAND}(x_1, t_1)$, $b = \mathrm{NAND}(t_2, y_2)$, output $\mathrm{NAND}(a, b)$.
   - `CROSSOVER(w_x, w_y)` (3-`XOR` planar identity, $(x, y) \mapsto (y, x)$, zero crossings): $(x_1, x_2) = \mathrm{FANOUT\_2}(w_x)$, $(y_1, y_2) = \mathrm{FANOUT\_2}(w_y)$, $a = \mathrm{XOR}(x_2, y_1)$, $(a_1, a_2) = \mathrm{FANOUT\_2}(a)$, output $(\mathrm{XOR}(x_1, a_1), \mathrm{XOR}(a_2, y_2))$.
   All degrees remain $\le 7$ and outer-face boundary order $[L_x, R_x, L_y, R_y, R_{\text{out},R}, L_{\text{out},R}, R_{\text{out},L}, L_{\text{out},L}]$ is preserved ($288$ fresh vertices and $624$ new edges per `CROSSOVER('32', '32')`; $292$ vertices and $626$ edges including two `CONST_1` input wires).

### Logspace Planar Phase-$i$ Reduction

Starting from $m$ adjacent wires $(r_0, \dots, r_{m-1})$ on the outer face (`CONST_1`/`CONST_0`), for each gate $i = m, \dots, n-1$ with $g_i = \operatorname{NAND}(g_{j}, g_{k})$ ($0 \le j, k < i$):
1. Bubble $r_j$ rightward to index $i-1$ via $i-1-j$ adjacent `CROSSOVER`s.
2. Apply `FANOUT_2` at index $i-1$, producing $(r_j, c_j)$ at $(i-1, i)$ (width becomes $i+1$).
3. Bubble $r_j$ leftward back to index $j$ via $i-1-j$ adjacent `CROSSOVER`s (leaving $c_j$ at index $i$).
4. Bubble $r_k$ rightward to index $i$ via $i-k$ adjacent `CROSSOVER`s (crossing $c_j$ to index $i-1$).
5. Apply `FANOUT_2` at index $i$, producing $(r_k, c_k)$ at $(i, i+1)$ (width becomes $i+2$).
6. Bubble $r_k$ leftward back to index $k$ via $i-k$ adjacent `CROSSOVER`s (crossing $c_j$ back to index $i$).
7. Apply `NAND(c_j, c_k)` at indices $(i, i+1)$, yielding $r_i$ at index $i$ (width becomes $i+1$).

Set $e^* = e_{r_{n-1}}$. Every step operates on consecutive outer-face wires, preserves the outer-face planarity and closed-neighborhood disjointness invariants, keeps $\Delta(G) \le 7$, uses $O(n^2)$ vertices and edges, and handles $j = k$ identically. Every wire reference in phase $i$ is recovered in `LOGSPACE` by scanning backwards over phases $i' < i$ (since every wire permutation in phase $i'$ is an explicit function of $(i', j_{i'}, k_{i'})$). As in Theorem A, all $n$ registers $v(e_{r_t}) = g_t$ ($0 \le t < n$) remain exposed simultaneously in $S$, giving $\mathsf{FP}$-completeness for the construction version as well. Hence planar `LF3Edge` with $\Delta(G) \le 7$ is $\mathsf{P}$-complete. $\square$

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/ghr95-b18-lf3edge-deg5/verify.py` (identical to `verify_reduction.py`; uses `networkx.check_planarity` with a rigid frame to test exact cyclic outer-face embedding of every primitive gadget, and executes the exact greedy `LF3Edge` algorithm on the full Phase-$i$ reduced graphs).
