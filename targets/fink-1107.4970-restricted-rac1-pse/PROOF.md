# Proof: Restricted $\mathrm{RAC}_1$ Point-Set Embeddability Is $\mathsf{NP}$-Complete

**Theorem.** *Given an undirected graph $G = (V, E)$ on $n = |V|$ vertices and an $n \times n$ grid point set $S$ (no two points sharing an $x$- or $y$-coordinate, `arXiv:1107.4970v1`, `rac-pse.tex` L131–143), deciding whether $G$ admits a restricted $\mathrm{RAC}_1$ embedding on $S$ is **$\mathsf{NP}$-complete** (Open Problem 4, `rac-pse.tex` L812–813).*

*Moreover, $\mathsf{NP}$-completeness holds even when:*
- *$G$ is **simple**, **connected**, and has maximum degree $\Delta(G) \le 4$;*
- *$S$ is fixed to the diagonal $S_n := \{(1, 1), (2, 2), \dots, (n, n)\}$; and*
- *the drawing is additionally required to remain inside the bounding box $[1, n] \times [1, n]$ of $S_n$ (or allowed to leave it).*

*(Note: A restricted $\mathrm{RAC}_1$ drawing on $S$ assigns vertices bijectively to $S$, places each bend on a grid point, draws every edge as an axis-parallel polyline with at most $1$ bend—on $S_n$, necessarily exactly $1$ bend, i.e., an L-shape, since no two points share an $x$- or $y$-coordinate—and forbids edge overlaps and edges passing through non-incident vertices; any two crossing segments are automatically perpendicular. Because every L-shape connecting $(i, i)$ and $(j, j)$ lies in $[1, n] \times [1, n]$, the bounded-box and unbounded-box variants coincide on $S_n$.)*

---

## 1. Membership in $\mathsf{NP}$ and the Diagonal Characterization

Let $S$ be any $n \times n$ grid point set (no two points share an $x$- or $y$-coordinate). For any two distinct points $p = (x_p, y_p), q = (x_q, y_q) \in S$, there are exactly two L-shapes connecting $p$ and $q$ on grid lines:
- the *hv-shape* with bend $(x_q, y_p)$ (segment $p$–$(x_q, y_p)$ horizontal, $(x_q, y_p)$–$q$ vertical), and
- the *vh-shape* with bend $(x_p, y_q)$ (segment $p$–$(x_p, y_q)$ vertical, $(x_p, y_q)$–$q$ horizontal).

**Observation (No non-incident degeneracies).** Since all points of $S$ have pairwise distinct $x$-coordinates and pairwise distinct $y$-coordinates:
1. No horizontal (resp. vertical) segment of an edge $e = uv$ lies on the same grid line as any point $w \in S \setminus \{u, v\}$ or as any horizontal (resp. vertical) segment of any edge not incident to $u$ or $v$.
2. No bend $(x_u, y_v)$ coincides with any point $w \in S$, with any other bend $(x_{u'}, y_{v'})$ (for $\{u', v'\} \neq \{u, v\}$ as ordered pairs; note $u \neq v$ so $(x_u, y_v) \neq (x_v, y_u)$), or with any non-incident edge segment.
3. For any two edges $e_1 = uv$ and $e_2 = uw$ sharing a vertex $u$, their L-shapes intersect only at $\mu(u)$ (no overlapping segment) iff their segments incident to $\mu(u)$ leave $\mu(u)$ in **distinct** cardinal directions in $\{\mathrm{N}, \mathrm{S}, \mathrm{E}, \mathrm{W}\}$. (Their opposite segments lie on distinct grid lines $x = x_v, x_w$ and $y = y_v, y_w$, so they can only cross perpendicularly in their interiors.)

**Membership in $\mathsf{NP}$.** A certificate consists of a bijection $\mu : V \to S$ and one bit per edge $e \in E$ selecting its *hv*- or *vh*-shape. (Clearly $\Delta(G) \le 4$ is necessary, so $|E| \le 2n$.) By the Observation, verifying that $\mu$ is a bijection and that at every vertex $v \in V$ all incident edges use distinct cardinal ports in $\{\mathrm{N}, \mathrm{S}, \mathrm{E}, \mathrm{W}\}$ takes $O(n)$ time and is necessary and sufficient for a valid restricted $\mathrm{RAC}_1$ embedding (and similarly if a graph has no 0-bend edges, or if we check any 0-bend edges on general $S$—no two points share $x$ or $y$, so 0-bend grid edges never exist).

**Lemma 1 (Diagonal Characterization).** *Let $G = (V, E)$ be a simple graph on $n$ vertices and let $S_n = \{(1, 1), \dots, (n, n)\}$. Then $G$ admits a restricted $\mathrm{RAC}_1$ embedding on $S_n$ if and only if there exists a linear ordering $v_1 < v_2 < \dots < v_n$ of $V$ such that every vertex $v \in V$ satisfies*
$$d^-(v) := |\{u \in N_G(v) : u < v\}| \le 2 \qquad \text{and} \qquad d^+(v) := |\{u \in N_G(v) : v < u\}| \le 2.$$

*Proof.* For any edge $e = v_i v_j \in E$ with $i < j$, we have $x_i = y_i = i < j = x_j = y_j$, so its two L-shapes are:
- *vh-shape* (bend $(i, j)$): leaves $v_i$ going **North** ($\mathrm{N}$) and enters $v_j$ going **West** ($\mathrm{W}$);
- *hv-shape* (bend $(j, i)$): leaves $v_i$ going **East** ($\mathrm{E}$) and enters $v_j$ going **South** ($\mathrm{S}$).

($\Rightarrow$) Given a valid restricted $\mathrm{RAC}_1$ embedding $(\mu, \{b_e\})$ on $S_n$, order $V$ by $v_i := \mu^{-1}(i, i)$. Every neighbor $v_j$ with $j > i$ uses either port $\mathrm{N}$ or port $\mathrm{E}$ at $v_i$; since no two edges share a port, $d^+(v_i) \le 2$. Symmetrically, every neighbor $v_j$ with $j < i$ uses either port $\mathrm{W}$ or port $\mathrm{S}$ at $v_i$, so $d^-(v_i) \le 2$.

($\Leftarrow$) Given a linear ordering $v_1 < \dots < v_n$ with $d^-(v_i) \le 2$ and $d^+(v_i) \le 2$ for all $i$, set $\mu(v_i) := (i, i)$. Construct a bipartite multigraph (actually simple graph, since $G$ is simple) $H = (V_{\mathrm{out}} \sqcup V_{\mathrm{in}}, E_H)$ where $V_{\mathrm{out}} = \{v_i^{\mathrm{out}} : i \in [n]\}$, $V_{\mathrm{in}} = \{v_i^{\mathrm{in}} : i \in [n]\}$, and each edge $v_i v_j \in E$ with $i < j$ becomes the edge $\{v_i^{\mathrm{out}}, v_j^{\mathrm{in}}\} \in E_H$. Then $\deg_H(v_i^{\mathrm{out}}) = d^+(v_i) \le 2$ and $\deg_H(v_i^{\mathrm{in}}) = d^-(v_i) \le 2$. Thus every connected component of $H$ is a path or an even cycle (since $H$ is bipartite), so $E_H$ can be properly $2$-edge-colored with colors $\{0, 1\}$. Draw each color-$0$ edge with its *vh*-shape (using $\mathrm{N}$ at $v_i$ and $\mathrm{W}$ at $v_j$) and each color-$1$ edge with its *hv*-shape (using $\mathrm{E}$ at $v_i$ and $\mathrm{S}$ at $v_j$). Because the color-$0$ and color-$1$ edges incident to any $v_i^{\mathrm{out}}$ are distinct (at most one of each) and those incident to any $v_i^{\mathrm{in}}$ are distinct (at most one of each), and $\{\mathrm{N}, \mathrm{E}\} \cap \{\mathrm{W}, \mathrm{S}\} = \emptyset$, all edges incident to each $v_i$ leave $\mu(v_i)$ in pairwise distinct cardinal directions. By the Observation, this gives a valid restricted $\mathrm{RAC}_1$ embedding of $G$ on $S_n$ inside $[1, n] \times [1, n]$. $\square$

---

## 2. Reduction from `3-SAT` via `(2,1)-{2,3}-SAT`

We call a CNF formula $\Phi'$ a *`(2,1)-{2,3}-SAT` instance* if:
1. every clause $C_j$ contains either $2$ or $3$ literals over **pairwise distinct** variables, and
2. every variable $x_i$ occurs **exactly twice positively** and **exactly once negatively** in $\Phi'$.

**Proposition 1.** *There is a polynomial-time reduction from `3-SAT` that either decides $\Phi$ directly or produces an equisatisfiable `(2,1)-{2,3}-SAT` instance $\Phi'$.*

*Proof.* Given a `3-SAT` formula $\Phi$, repeatedly apply unit propagation, delete tautological clauses (containing both $x$ and $\neg x$), deduplicate repeated literals within a clause, delete variables with $0$ occurrences, and satisfy/delete any clause containing a variable with $1$ occurrence (removing that variable). If an empty clause arises, $\Phi$ is `UNSAT`; if no clauses remain, $\Phi$ is `SAT`. Otherwise every clause has size $2$ or $3$ with distinct variables, and every remaining variable $X_a$ has total occurrence count $d_a \ge 2$.

Replace the $d_a$ occurrences of each $X_a$ by fresh distinct variables $x_{a,1}, \dots, x_{a,d_a}$ (one per occurrence) and append the $d_a$ implication $2$-clauses
$$(\neg x_{a,1} \vee x_{a,2}) \wedge (\neg x_{a,2} \vee x_{a,3}) \wedge \dots \wedge (\neg x_{a,d_a} \vee x_{a,1}).$$
(Since $d_a \ge 2$, each $2$-clause has two distinct variables, and the cycle holds iff $x_{a,1} = x_{a,2} = \dots = x_{a,d_a}$.) Every variable $x_{a,b}$ now occurs once positively in $(\neg x_{a,b-1} \vee x_{a,b})$, once negatively in $(\neg x_{a,b} \vee x_{a,b+1})$, and once in its original clause. Finally, for every $x_{a,b}$ whose original occurrence is negative (so it has $1$ positive and $2$ negative occurrences), substitute $x_{a,b} \mapsto \neg y_{a,b}$ throughout all $3$ clauses containing it, leaving $y_{a,b}$ with $2$ positive and $1$ negative occurrences. The resulting formula $\Phi'$ is equisatisfiable with $\Phi$ and has size $O(|\Phi|)$. $\square$

If Proposition 1 decides $\Phi$, output a constant-size graph ($K_2$ on $S_2$ for `SAT`; $K_4$ on $S_4$ for `UNSAT`, which has no valid ordering by Lemma 1 since the first vertex of $K_4$ has $d^+ = 3 > 2$).

Now suppose $\Phi'$ is a `(2,1)-{2,3}-SAT` instance with $N \ge 1$ variables $x_1, \dots, x_N$ and $M \ge 1$ clauses $C_1, \dots, C_M$. Set
$$K := M + N, \qquad L := 4K + 5.$$
We build a simple, connected graph $G$ with $\Delta(G) \le 4$ as follows (and pair it with $S_n$ where $n = |V(G)|$):

### A. Backbone $B$ ($L + 1$ vertices)
Create vertices $a_0, a_1, \dots, a_L$ with edges:
- $\{a_r, a_{r+1}\}$ for all $0 \le r \le L - 1$, and
- $\{a_r, a_{r+2}\}$ for all $0 \le r \le L - 2$, **except** delete the $K$ edges $\{a_{4t}, a_{4t+2}\}$ for $t = 1, 2, \dots, K$.

For each $t \in \{1, \dots, K\}$, we will attach exactly one external vertex $x_t$ to $a_{4t}$ and exactly one external vertex $y_t$ to $a_{4t+2}$, and add no other edges incident to $B$. Note that $4(1) - 2 = 2 > 0$ and $4K + 4 = L - 1 < L$, so:
- $\deg_B(a_0) = \deg_B(a_L) = 2$ (and $\deg_G = 2$);
- $\deg_B(a_1) = \deg_B(a_{L-1}) = 3$ (and $\deg_G = 3$);
- $\deg_B(a_{4t}) = \deg_B(a_{4t+2}) = 3$ and $\deg_G = 4$ for all $1 \le t \le K$;
- $\deg_B(a_r) = \deg_G(a_r) = 4$ for all remaining $r \in \{2, \dots, L-2\}$.

Reserve slots $t = 1, \dots, M$ for the clauses $C_1, \dots, C_M$, and slots $t = M + 1, \dots, M + N$ for the variables $x_1, \dots, x_N$. For convenience denote:
$$a_j^{\mathrm{cl}} := a_{4j+2} \;\; (1 \le j \le M), \qquad a_i^{L} := a_{4(M+i)},\quad a_i^{R} := a_{4(M+i)+2} \;\; (1 \le i \le N).$$

### B. Literal Vertices ($3N$ vertices)
For each variable $x_i$ ($1 \le i \le N$), create three distinct literal-occurrence vertices:
- $p_{i,1}, p_{i,2}$ corresponding bijectively to the two positive occurrences of $x_i$ in $\Phi'$, and
- $q_i$ corresponding to the unique negative occurrence of $\neg x_i$ in $\Phi'$.

Each literal vertex will receive exactly $2$ edges total (one to its variable triangle, one to its clause gadget).

### C. Clause Gadgets
For each clause $C_j$ ($1 \le j \le M$):
- Attach a fresh dummy leaf $d_j$ ($\deg_G(d_j) = 1$) to $a_{4j}$ (filling $x_j$ on slot $j$).
- If $C_j$ is a **$2$-clause** with literal vertices $\ell_1, \ell_2$: create one vertex $c_j$ ($\deg_G(c_j) = 3$) with edges
  $$\{c_j, \ell_1\},\quad \{c_j, \ell_2\},\quad \{c_j, a_j^{\mathrm{cl}}\}.$$
- If $C_j$ is a **$3$-clause** with literal vertices $\ell_1, \ell_2, \ell_3$: create two vertices $c_{j,1}, c_{j,2}$ ($\deg_G = 3$ each) with edges
  $$\{c_{j,1}, \ell_1\},\quad \{c_{j,1}, \ell_2\},\quad \{c_{j,1}, c_{j,2}\},\quad \{c_{j,2}, \ell_3\},\quad \{c_{j,2}, a_j^{\mathrm{cl}}\}.$$
  (In both cases, $a_j^{\mathrm{cl}} = a_{4j+2}$ receives exactly one external edge $y_j$.)

### D. Variable Triangle Gadgets ($3N$ vertices)
For each variable $x_i$ ($1 \le i \le N$), create three vertices $u_i, v_i, w_i$ forming a triangle $\{u_i, v_i\}, \{u_i, w_i\}, \{v_i, w_i\}$, plus external edges:
- $\{u_i, p_{i,1}\}, \{u_i, p_{i,2}\}$ (so $\deg_G(u_i) = 4$),
- $\{w_i, a_i^{L}\}$ (so $\deg_G(w_i) = 3$; fills $x_{M+i}$ on slot $M + i$),
- $\{v_i, q_i\}, \{v_i, a_i^{R}\}$ (so $\deg_G(v_i) = 4$; fills $y_{M+i}$ on slot $M + i$).

Every edge joins distinct vertices and no pair is added twice (all literal vertices, clause vertices, dummy leaves, triangle vertices, and backbone vertices are pairwise distinct and all attachments are unique). Thus $G$ is **simple**, **connected**, has $\Delta(G) \le 4$, and has $|V(G)| = (4K + 6) + 3N + M + M_2 + 2M_3 + 3N = 10N + 5M + M_2 + 2M_3 + 6 = O(|\Phi|)$ (where $M_2, M_3$ are the counts of $2$- and $3$-clauses, $M_2 + M_3 = M$), constructed in polynomial time.

---

## 3. Structural Lemmas and Correctness

**Lemma 2 (Backbone Rigidity).** *In any linear ordering $<$ of $V(G)$ satisfying $d^-(v) \le 2$ and $d^+(v) \le 2$ for all $v \in V(G)$:*
1. *Either $a_0 < a_1 < \dots < a_L$ or $a_L < a_{L-1} < \dots < a_0$.*
2. *If $a_0 < a_1 < \dots < a_L$, then $a_{4t} < x_t$ and $y_t < a_{4t+2}$ for every $t \in \{1, \dots, K\}$.*

*Proof.* (1) Consider the ordering restricted to $B = \{a_0, \dots, a_L\}$. The first vertex $u$ of $B$ has $d^-_B(u) = 0$, so $\deg_B(u) = d^+_B(u) \le d^+(u) \le 2$; symmetrically, the last vertex $w$ of $B$ has $\deg_B(w) \le 2$. Since $a_0$ and $a_L$ are the **only** vertices in $B$ with $\deg_B \le 2$, we have $\{u, w\} = \{a_0, a_L\}$. By reversing the entire ordering of $V(G)$ if necessary (which swaps $d^-$ and $d^+$ and preserves the bounds $\le 2$), assume $a_0$ is first and $a_L$ is last in $B$.

We prove by induction on $s = 0, 1, \dots, L - 1$ that the $(s+1)$-th vertex of $B$ is $a_s$. The base case $s = 0$ holds. For $s \ge 1$, assume the first $s$ vertices of $B$ are $a_0 < \dots < a_{s-1}$, and let $a_j$ be the first vertex of $R := \{a_s, \dots, a_L\}$. Since $a_L$ is last in $B$ and $s \le L - 1$, we have $j \in \{s, \dots, L - 1\}$. Because all neighbors of $a_j$ in $R$ lie strictly to its right, $|N_B(a_j) \cap R| = d^+_B(a_j) \le 2$, and hence
$$|N_B(a_j) \cap \{a_0, \dots, a_{s-1}\}| \ge \deg_B(a_j) - 2 \ge 1$$
(since $1 \le j \le L - 1$). Every edge $\{a_p, a_q\}$ of $B$ satisfies $|p - q| \le 2$, so the only index $j \in \{s, \dots, L-1\}$ other than $s$ with any possible neighbor in $\{a_0, \dots, a_{s-1}\}$ is $j = s + 1$ (whose only possible neighbor there is $a_{s-1}$). Suppose for contradiction that $j = s + 1$. Then we must have both $\{a_{s-1}, a_{s+1}\} \in E(B)$ and $\deg_B(a_{s+1}) = 3$. Since $s + 1 \ge 2$, the only indices in $\{2, \dots, L-1\}$ with $\deg_B = 3$ are $4t$, $4t + 2$ ($1 \le t \le K$), and $L - 1$:
- $s + 1 = 4t + 2$ is impossible because $\{a_{4t}, a_{4t+2}\} \notin E(B)$.
- If $s + 1 = 4t$ (so $s = 4t - 1 \ge 3$), then $a_{4t-1} \in R$ lies strictly after $a_{4t-3}, a_{4t-2}$ (in $\{a_0, \dots, a_{s-1}\}$) and after $a_{4t}$ (the first vertex of $R$). All three edges $\{a_{4t-3}, a_{4t-1}\}, \{a_{4t-2}, a_{4t-1}\}, \{a_{4t-1}, a_{4t}\}$ lie in $E(B)$ (none equals $\{a_{4r}, a_{4r+2}\}$ since $4t - 1$ is odd), giving $d^-(a_{4t-1}) \ge 3$, contradiction.
- If $s + 1 = L - 1$ (so $s = L - 2 = 4K + 3$), then $a_{L-2} \in R$ lies strictly after $a_{L-4}, a_{L-3}, a_{L-1}$. All three edges $\{a_{L-4}, a_{L-2}\}, \{a_{L-3}, a_{L-2}\}, \{a_{L-2}, a_{L-1}\}$ lie in $E(B)$ (since $L - 2 = 4K + 3$ is odd), giving $d^-(a_{L-2}) \ge 3$, contradiction.

Thus $j = s$, completing the induction and proving $a_0 < a_1 < \dots < a_L$.

(2) In the ordering $a_0 < \dots < a_L$, for every $t \in \{1, \dots, K\}$:
- $a_{4t}$ has two backbone neighbors $a_{4t-2}, a_{4t-1}$ strictly to its left (as $4t - 2 \ge 2 > 0$ and neither edge is deleted); since $d^-(a_{4t}) \le 2$, its external port $x_t$ must satisfy $a_{4t} < x_t$.
- $a_{4t+2}$ has two backbone neighbors $a_{4t+3}, a_{4t+4}$ strictly to its right (as $4t + 4 \le L - 1 < L$ and neither edge is deleted); since $d^+(a_{4t+2}) \le 2$, its external port $y_t$ must satisfy $y_t < a_{4t+2}$. $\square$

**Lemma 3 (Clause Forcing).** *Assume $a_0 < \dots < a_L$ and $d^-, d^+ \le 2$. For every clause $C_j$ ($1 \le j \le M$), at least one literal vertex $\ell$ of $C_j$ satisfies $\ell < a_j^{\mathrm{cl}}$.*

*Proof.* By Lemma 2(2), $c_j < a_j^{\mathrm{cl}}$ (if $C_j$ is a $2$-clause) or $c_{j,2} < a_j^{\mathrm{cl}}$ (if $C_j$ is a $3$-clause).
- *2-clause* $C_j$ with literal vertices $\ell_1, \ell_2$: if both $\ell_1 > a_j^{\mathrm{cl}}$ and $\ell_2 > a_j^{\mathrm{cl}}$, then $\{a_j^{\mathrm{cl}}, \ell_1, \ell_2\}$ are $3$ distinct neighbors of $c_j$ strictly to its right, giving $d^+(c_j) = 3 > 2$, contradiction.
- *3-clause* $C_j$ with literal vertices $\ell_1, \ell_2, \ell_3$: suppose for contradiction $\ell_1, \ell_2, \ell_3 > a_j^{\mathrm{cl}}$. Then $c_{j,2} < a_j^{\mathrm{cl}} < \ell_3$, so $a_j^{\mathrm{cl}}$ and $\ell_3$ are both strictly to the right of $c_{j,2}$. Because $d^+(c_{j,2}) \le 2$ and $N_G(c_{j,2}) = \{c_{j,1}, \ell_3, a_j^{\mathrm{cl}}\}$, we must have $c_{j,1} < c_{j,2}$. Then $c_{j,1} < c_{j,2} < a_j^{\mathrm{cl}} < \ell_1, \ell_2$, so $\{c_{j,2}, \ell_1, \ell_2\}$ are $3$ distinct neighbors of $c_{j,1}$ strictly to its right, giving $d^+(c_{j,1}) = 3 > 2$, contradiction. $\square$

**Lemma 4 (Variable Exclusion).** *Assume $a_0 < \dots < a_L$ and $d^-, d^+ \le 2$. For every variable $x_i$ ($1 \le i \le N$), it is impossible that both $q_i < a_i^L$ and $p_{i,r} < a_i^L$ (for either $r \in \{1, 2\}$).*

*Proof.* By Lemma 2(2), $a_i^L < w_i$ and $v_i < a_i^R$. Suppose for contradiction that $q_i < a_i^L$ and $p_{i,r} < a_i^L$.
1. Since $q_i < a_i^L < w_i$ and $v_i < a_i^R$, we cannot have $v_i < q_i$: otherwise $\{q_i, w_i, a_i^R\}$ are $3$ distinct neighbors of $v_i$ strictly to its right ($d^+(v_i) \ge 3 > 2$). Hence $q_i < v_i$.
2. Now $q_i < v_i < a_i^R$. Since $N_G(v_i) = \{q_i, a_i^R, u_i, w_i\}$ and $d^-(v_i), d^+(v_i) \le 2$, one of $\{u_i, w_i\}$ lies strictly before $v_i$ and the other strictly after $v_i$.
3. If $u_i < v_i < w_i$, then $\{a_i^L, u_i, v_i\}$ are $3$ distinct neighbors of $w_i$ strictly before $w_i$ ($d^-(w_i) = 3 > 2$), contradiction.
4. Hence $w_i < v_i < u_i$. Since $p_{i,r} < a_i^L < w_i < v_i < u_i$, the $3$ distinct neighbors $\{p_{i,r}, w_i, v_i\}$ of $u_i$ lie strictly before $u_i$ ($d^-(u_i) = 3 > 2$), contradiction. $\square$

### Proof of Equivalence

**($\Rightarrow$) $\Phi'$ satisfiable $\implies$ valid ordering of $G$ (hence restricted $\mathrm{RAC}_1$ embedding on $S_n$).**
Let $\alpha : \{x_1, \dots, x_N\} \to \{\mathrm{T}, \mathrm{F}\}$ satisfy $\Phi'$. Call a literal vertex *true* if its corresponding literal evaluates to $\mathrm{T}$ under $\alpha$ (i.e., $p_{i,1}, p_{i,2}$ when $\alpha(x_i) = \mathrm{T}$, and $q_i$ when $\alpha(x_i) = \mathrm{F}$), and *false* otherwise. Order $V(G)$ from left to right as follows:
1. All **true** literal vertices (in any order).
2. The backbone vertices $a_0, a_1, \dots, a_L$ in increasing index order, with the following local insertions strictly between consecutive backbone vertices:
   - For each clause $j \in \{1, \dots, M\}$:
     - insert dummy leaf $d_j$ strictly between $a_{4j}$ and $a_{4j+1}$;
     - insert the gadget of $C_j$ strictly between $a_{4j+1}$ and $a_{4j+2} = a_j^{\mathrm{cl}}$:
       - if $C_j$ is a $2$-clause, place $c_j$;
       - if $C_j$ is a $3$-clause with literal vertices $\ell_1, \ell_2, \ell_3$: if $\ell_1$ or $\ell_2$ is true, place $c_{j,1} < c_{j,2}$; otherwise ($\ell_3$ must be true), place $c_{j,2} < c_{j,1}$.
   - For each variable $i \in \{1, \dots, N\}$, insert $(u_i, v_i, w_i)$ strictly between $a_{4(M+i)+1}$ and $a_{4(M+i)+2} = a_i^R$:
     - if $\alpha(x_i) = \mathrm{T}$, place $u_i < w_i < v_i$;
     - if $\alpha(x_i) = \mathrm{F}$, place $w_i < v_i < u_i$.
3. All **false** literal vertices (in any order).

Check $d^-(v), d^+(v) \le 2$ for every vertex $v \in V(G)$:
- **True literals:** $\deg_G = 2$, both neighbors in Step 2 $\implies (d^-, d^+) = (0, 2)$.
- **False literals:** $\deg_G = 2$, both neighbors in Step 2 $\implies (d^-, d^+) = (2, 0)$.
- **Backbone $a_r$:** $a_0, a_L$ have $\deg_G = 2$; $a_1, a_{L-1}$ have $\deg_G = 3$ with at least one neighbor on each side; each non-port interior $a_r$ has $\{a_{r-2}, a_{r-1}\}$ left and $\{a_{r+1}, a_{r+2}\}$ right, i.e., $(2, 2)$; each $a_{4t}$ has $\{a_{4t-2}, a_{4t-1}\}$ left and $\{a_{4t+1}, x_t\}$ right, i.e., $(2, 2)$; each $a_{4t+2}$ has $\{y_t, a_{4t+1}\}$ left and $\{a_{4t+3}, a_{4t+4}\}$ right, i.e., $(2, 2)$.
- **Dummy leaves $d_j$:** $(d^-, d^+) = (1, 0)$ (unique neighbor $a_{4j}$ is to its left).
- **$2$-clause $c_j$:** $a_j^{\mathrm{cl}}$ is right; at least one of $\ell_1, \ell_2$ is true (Step 1, left) and the other is in Step 1 or Step 3 $\implies (d^-, d^+) \in \{(1, 2), (2, 1)\}$.
- **$3$-clause $c_{j,1}, c_{j,2}$:**
  - If $\ell_1$ or $\ell_2$ is true ($c_{j,1} < c_{j,2}$): $c_{j,1}$ has $\ge 1$ of $\{\ell_1, \ell_2\}$ left and $c_{j,2}$ right, so $(d^-, d^+) \in \{(1, 2), (2, 1)\}$; $c_{j,2}$ has $c_{j,1}$ left and $a_j^{\mathrm{cl}}$ right (plus $\ell_3$ either left or right), so $(d^-, d^+) \in \{(1, 2), (2, 1)\}$.
  - If both $\ell_1, \ell_2$ are false, then $\ell_3$ is true ($c_{j,2} < c_{j,1}$): $c_{j,2}$ has $\{\ell_3\}$ left and $\{c_{j,1}, a_j^{\mathrm{cl}}\}$ right, i.e., $(1, 2)$; $c_{j,1}$ has $\{c_{j,2}\}$ left and $\{\ell_1, \ell_2\}$ right, i.e., $(1, 2)$.
- **Variable triangle $(u_i, v_i, w_i)$:** Note $a_i^L = a_{4(M+i)} < a_{4(M+i)+1} < u_i, v_i, w_i < a_{4(M+i)+2} = a_i^R$.
  - If $\alpha(x_i) = \mathrm{T}$ ($u_i < w_i < v_i$; $p_{i,1}, p_{i,2}$ left, $q_i$ right): $u_i$ has $\{p_{i,1}, p_{i,2}\}$ left and $\{w_i, v_i\}$ right, i.e., $(2, 2)$; $w_i$ has $\{a_i^L, u_i\}$ left and $\{v_i\}$ right, i.e., $(2, 1)$; $v_i$ has $\{u_i, w_i\}$ left and $\{a_i^R, q_i\}$ right, i.e., $(2, 2)$.
  - If $\alpha(x_i) = \mathrm{F}$ ($w_i < v_i < u_i$; $q_i$ left, $p_{i,1}, p_{i,2}$ right): $w_i$ has $\{a_i^L\}$ left and $\{v_i, u_i\}$ right, i.e., $(1, 2)$; $v_i$ has $\{q_i, w_i\}$ left and $\{u_i, a_i^R\}$ right, i.e., $(2, 2)$; $u_i$ has $\{w_i, v_i\}$ left and $\{p_{i,1}, p_{i,2}\}$ right, i.e., $(2, 2)$.

By Lemma 1, $G$ admits a restricted $\mathrm{RAC}_1$ embedding on $S_n$ (inside $[1, n] \times [1, n]$).

**($\Leftarrow$) Restricted $\mathrm{RAC}_1$ embedding on $S_n$ $\implies$ $\Phi'$ satisfiable.**
By Lemma 1, $V(G)$ admits a linear ordering $<$ with $d^-(v), d^+(v) \le 2$ for all $v \in V(G)$. By Lemma 2(1), reversing $<$ globally if necessary (preserving $d^-, d^+ \le 2$), we have $a_0 < a_1 < \dots < a_L$. Define a truth assignment $\alpha : \{x_1, \dots, x_N\} \to \{\mathrm{T}, \mathrm{F}\}$ by
$$\alpha(x_i) := \begin{cases} \mathrm{F} & \text{if } q_i < a_i^L, \\ \mathrm{T} & \text{if } q_i > a_i^L. \end{cases}$$
Take any clause $C_j$ ($1 \le j \le M$). By Lemma 3, some literal vertex $\ell$ of $C_j$ satisfies $\ell < a_j^{\mathrm{cl}}$. Since $4j + 2 < 4(M + i)$ for every $i \in \{1, \dots, N\}$, we have $a_j^{\mathrm{cl}} < a_i^L$, and hence $\ell < a_i^L$ where $x_i$ is the variable of $\ell$:
- If $\ell = q_i$ (a negative occurrence $\neg x_i$), then $q_i < a_i^L$, so $\alpha(x_i) = \mathrm{F}$ and $\neg x_i$ evaluates to $\mathrm{T}$.
- If $\ell = p_{i,r}$ (a positive occurrence $x_i$, $r \in \{1, 2\}$), then $p_{i,r} < a_i^L$. By Lemma 4, we cannot have $q_i < a_i^L$; hence $q_i > a_i^L$, so $\alpha(x_i) = \mathrm{T}$ and $x_i$ evaluates to $\mathrm{T}$.

Thus $\alpha$ satisfies every clause of $\Phi'$, and hence $\Phi$ is satisfiable. $\square$
