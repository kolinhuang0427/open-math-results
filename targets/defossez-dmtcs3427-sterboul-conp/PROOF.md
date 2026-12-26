# Proof: Recognizing Sterboul Hypergraphs Is $\mathrm{coNP}$-Complete

We prove that recognizing whether a finite hypergraph is a *Sterboul hypergraph* — the open complexity question posed by David Défossez (*Discrete Math. Theor. Comput. Sci.* proc. AE (EuroComb 2005), 21–24, p. 24) — is **$\mathrm{coNP}$-complete** (equivalently, deciding whether a hypergraph contains a *Sterboul cycle* is $\mathrm{NP}$-complete). The same polynomial-time reduction resolves both the literal definition on p. 21 ($|e_i \cap e_{i+1}| = 1$ for $1 \le i \le k - 1$) and the symmetric variant ($|e_i \cap e_{i+1}| = 1$ for all $i$ modulo $k$), changing only the intersection multiplicity of a single closing pair of hyperedges from $2$ to $1$.

---

## 1. Definitions and $\mathrm{coNP}$-Membership

Let $H = (V, \mathcal{E})$ be a finite hypergraph ($V$ finite, $\mathcal{E} \subseteq 2^V$). A *cycle* of length $k \ge 3$ is an alternating sequence
$$(x_1, e_1, x_2, e_2, \dots, x_k, e_k, x_1)$$
such that $e_1, \dots, e_k \in \mathcal{E}$ are pairwise distinct, $x_1, \dots, x_k \in V$ are pairwise distinct, $x_i \in e_{i-1} \cap e_i$ for $i = 2, \dots, k$, and $x_1 \in e_1 \cap e_k$. It is a *Sterboul cycle* (literal definition, p. 21) if:
1. $k$ is odd ($k \ge 3$),
2. $e_i \cap e_j = \emptyset$ for all non-consecutive pairs $\{i, j\}$ (meaning $j \not\equiv i \pm 1 \pmod k$ and $i \neq j$), and
3. $|e_i \cap e_{i+1}| = 1$ for all $i \in \{1, \dots, k - 1\}$.

In the *symmetric variant*, condition (3) is strengthened to:
3'. $|e_i \cap e_{i+1}| = 1$ for all $i \in \{1, \dots, k\}$ (with $e_{k+1} := e_1$).

A hypergraph $H$ is a *Sterboul hypergraph* (respectively, *symmetric Sterboul hypergraph*) if it contains no Sterboul cycle (respectively, no symmetric Sterboul cycle).

**Theorem 1.** *Recognizing Sterboul hypergraphs is $\mathrm{coNP}$-complete under both the literal definition (Défossez 2005, p. 21) and the symmetric variant. Moreover, $\mathrm{coNP}$-completeness persists when restricted to simple hypergraphs $H = (V, \mathcal{E})$ such that:*
- *every vertex $z \in V$ belongs to exactly $2$ hyperedges,*
- *every hyperedge $e \in \mathcal{E}$ satisfies $2 \le |e| \le 6$, and*
- *every pair of distinct hyperedges $e, f \in \mathcal{E}$ satisfies $|e \cap f| \le 2$.*

**Proof of $\mathrm{coNP}$-membership.** A witness that $H = (V, \mathcal{E})$ is *not* a Sterboul hypergraph is a sequence $(x_1, e_1, \dots, x_k, e_k)$ with $3 \le k \le |\mathcal{E}|$ (size polynomial in the input). A verifier checks in polynomial time that $k$ is odd and $k \ge 3$, that all $e_i \in \mathcal{E}$ are pairwise distinct, that all $x_i \in V$ are pairwise distinct, that $x_i \in e_{i-1} \cap e_i$ (indices mod $k$), that $e_i \cap e_j = \emptyset$ for all non-consecutive $\{i, j\}$, and that $|e_i \cap e_{i+1}| = 1$ for $1 \le i \le k - 1$ (or for all $1 \le i \le k$ in the symmetric variant). Hence both problems belong to $\mathrm{coNP}$.

---

## 2. Polynomial-Time Reduction from `3-UNSAT`

Let $\Phi = C_1 \wedge \dots \wedge C_m$ be a 3-CNF formula over Boolean variables $x_1, \dots, x_n$ (so each clause is a disjunction of at most $3$ literals). Deciding whether $\Phi \in \mathrm{3\text{-}UNSAT}$ (i.e., whether $\Phi$ has no satisfying truth assignment) is $\mathrm{coNP}$-complete.

We preprocess $\Phi$ in polynomial time:
- Within each clause, remove duplicate occurrences of the same literal.
- Discard any tautological clause that contains both $x_i$ and $\neg x_i$ for some $i$.
- If any empty clause remains, $\Phi$ is unsatisfiable: output the $4$-cycle hypergraph $H_{\mathrm{yes}} := (\{0, 1, 2, 3\}, \{\{0, 1\}, \{1, 2\}, \{2, 3\}, \{3, 0\}\})$, which is simple, has every vertex in exactly $2$ hyperedges, every hyperedge of size $2 \in [2, 6]$, pairwise intersections at most $1 \le 2$, and no odd cycle — hence is a (literal and symmetric) Sterboul hypergraph.
- If no clauses remain, $\Phi$ is satisfiable: output the triangle hypergraph $H_{\mathrm{no}} := (\{0, 1, 2\}, \{\{0, 1\}, \{1, 2\}, \{2, 0\}\})$, which is a (literal and symmetric) Sterboul cycle of length $3$ and therefore is not a Sterboul hypergraph.

Otherwise, we have $m \ge 1$ and each remaining clause $C_j = \bigvee_{r=1}^{s_j} \ell_{j,r}$ has $1 \le s_j \le 3$ literals on $s_j$ pairwise distinct variables, which also forces $n \ge 1$ (since $n = 0$ falls into one of the two trivial branches above). (Variables unused in all remaining clauses may be kept without affecting satisfiability.)

### Step 1: Underlying Graph $G = (V_G, E_G)$ with Light/Heavy Partition

We construct a simple undirected graph $G = (V_G, E_G)$ whose edge set is partitioned into three disjoint sets $E_G = L \sqcup F_c \sqcup \{e^*\}$:

1. **Variable blocks (edges in $L$):** Introduce distinct terminal vertices $u_1, u_2, \dots, u_{n+1}$. For each $i \in \{1, \dots, n\}$, connect $u_i$ to $u_{i+1}$ by two internally vertex-disjoint paths of even length $2m + 2$:
   - *True branch $T_i$:* $u_i - a_{i,1} - t_{i,1} - a_{i,2} - t_{i,2} - \dots - a_{i,m} - t_{i,m} - a_{i,m+1} - u_{i+1}$.
   - *False branch $F_i$:* $u_i - b_{i,1} - f_{i,1} - b_{i,2} - f_{i,2} - \dots - b_{i,m} - f_{i,m} - b_{i,m+1} - u_{i+1}$.

   Put all edges of $T_i$ and $F_i$ into $L$.

2. **Clause blocks (edges in $L$):** Identify $w_1 := u_{n+1}$ and introduce distinct terminal vertices $w_2, \dots, w_{m+1}$. For each $j \in \{1, \dots, m\}$, introduce $s_j$ distinct vertices $p_{j,1}, \dots, p_{j,s_j}$ and add the $2s_j$ edges $\{w_j, p_{j,r}\}$ and $\{p_{j,r}, w_{j+1}\}$ ($1 \le r \le s_j$) to $L$.

3. **Conflict edges ($F_c$):** For each $j \in \{1, \dots, m\}$ and each $r \in \{1, \dots, s_j\}$:
   - if $\ell_{j,r} = x_i$, add $\{p_{j,r}, f_{i,j}\}$ to $F_c$;
   - if $\ell_{j,r} = \neg x_i$, add $\{p_{j,r}, t_{i,j}\}$ to $F_c$.

4. **Closing edge ($e^*$):** Add $e^* := \{w_{m+1}, u_1\}$.

Note that $G$ is simple: $L$ consists of internally disjoint paths of length $\ge 2$ between distinct terminal pairs, $F_c$ only connects clause vertices $p_{j,r}$ to variable vertices $t_{i,j}, f_{i,j}$ (disjoint from all edges in $L$, and distinct across $(j, r)$ because the $p_{j,r}$ are distinct), and $e^*$ connects $w_{m+1}$ to $u_1$ (at distance $n(2m+2)+2m \ge 6$ in $(V_G, L)$, and at distance $\ge 4$ in $G - e^*$ since $N_{G - e^*}(u_1) = \{a_{1,1}, b_{1,1}\}$ and $N_{G - e^*}(w_{m+1}) = \{p_{m,r} : 1 \le r \le s_m\}$ are disjoint sets of color-$1$ vertices in the bipartition of Claim 2, so $\{w_{m+1}, u_1\} \notin L \cup F_c$). Clearly $|V_G| = n(4m+3) + m + 1 + \sum_{j=1}^m s_j$ and $|E_G|$ are polynomial (specifically $O(nm)$, hence at most quadratic) in the size of $\Phi$.

### Step 2: Hypergraph Construction $H_\Phi = (V_H, \mathcal{E}_H)$

Fix the multiplicity $\mu(e^*)$ of the closing edge as:
- **Literal definition:** $\mu(e^*) := 2$.
- **Symmetric variant:** $\mu(e^*) := 1$.

Define $\mu(e) := 1$ for every $e \in L$ and $\mu(e) := 2$ for every $e \in F_c$. Construct $H_\Phi = (V_H, \mathcal{E}_H)$ as follows:
- For every edge $e = \{u, v\} \in E_G$, create $\mu(e)$ fresh distinct vertices in $V_H$.
- For every vertex $v \in V_G$, let $e_v \subseteq V_H$ be the union of all vertices created for edges of $E_G$ incident to $v$, and set $\mathcal{E}_H := \{e_v : v \in V_G\}$.

Clearly $H_\Phi$ is constructed in polynomial time (in fact, deterministic logarithmic space). We verify its structural properties:
- **Vertex degree identically $2$:** Every vertex $z \in V_H$ was created for a unique edge $\{u, v\} \in E_G$, so $z$ belongs to exactly the two hyperedges $e_u$ and $e_v$.
- **Pairwise intersections:** For distinct $u, v \in V_G$, $|e_u \cap e_v| = \mu(\{u, v\})$ if $\{u, v\} \in E_G$ (so $|e_u \cap e_v| \in \{1, 2\}$), and $e_u \cap e_v = \emptyset$ if $\{u, v\} \notin E_G$.
- **Simple hypergraph with $2 \le |e_v| \le 6$:** Every vertex of $G$ has degree at least $2$ (namely: $\deg_G(u_1) = 3$, $\deg_G(u_i) = 4$ for $2 \le i \le n$, $\deg_G(w_1) = 2 + s_1 \in [3, 5]$, $\deg_G(w_j) = s_{j-1} + s_j \in [2, 6]$ for $2 \le j \le m$, $\deg_G(w_{m+1}) = s_m + 1 \in [2, 4]$, $\deg_G(a_{i,j}) = \deg_G(b_{i,j}) = 2$, $\deg_G(t_{i,j}), \deg_G(f_{i,j}) \in \{2, 3\}$ since each variable appears at most once per clause $C_j$, and $\deg_G(p_{j,r}) = 3$). Because $G$ is simple and each edge contributes at least $1$ vertex to $e_v$, we cannot have $e_u = e_v$ for $u \neq v$: otherwise every edge incident to $u$ would also be incident to $v$, forcing $\deg_G(u) \le 1$. Counting $\mu(e)$ for all incident edges gives:
  - $|e_{u_1}| \in \{3, 4\}$, $|e_{u_i}| = 4$ ($2 \le i \le n$), $|e_{w_1}| \in [3, 5]$, $|e_{w_j}| \in [2, 6]$ ($2 \le j \le m$), $|e_{w_{m+1}}| \in [2, 5]$,
  - $|e_{a_{i,j}}| = |e_{b_{i,j}}| = 2$, $|e_{t_{i,j}}|, |e_{f_{i,j}}| \in \{2, 4\}$, and $|e_{p_{j,r}}| = 4$.
  Hence $2 \le |e_v| \le 6$ for every $v \in V_G$.

---

## 3. Proof of Correctness

First observe the **exact correspondence between Sterboul cycles in $H_\Phi$ and induced odd cycles in $G$**:

**Claim 1.** *In both the literal definition ($\mu(e^*) = 2$) and the symmetric variant ($\mu(e^*) = 1$), $H_\Phi$ contains a Sterboul cycle if and only if $G$ contains an induced odd cycle $C$ such that $E(C) \subseteq L \cup \{e^*\}$.*

*Proof of Claim 1.*
- *($\Leftarrow$):* Let $C = (v_1, v_2, \dots, v_k, v_1)$ be an induced odd cycle in $G$ with $E(C) \subseteq L \cup \{e^*\}$. Since $G - e^*$ is bipartite (see Claim 2 below), $e^* \in E(C)$; cyclically rotate and orient $C$ so that $v_k = w_{m+1}$ and $v_1 = u_1$ (so $\{v_k, v_1\} = e^*$). Then all edges $\{v_i, v_{i+1}\}$ for $1 \le i \le k - 1$ lie in $L$, giving $|e_{v_i} \cap e_{v_{i+1}}| = 1$. For $\{v_k, v_1\} = e^*$, we have $|e_{v_k} \cap e_{v_1}| = 2 \ge 1$ (literal) or $1$ (symmetric). Because $C$ is induced in $G$, non-consecutive vertices are non-adjacent in $G$, so non-consecutive hyperedges are disjoint. For each $i$, pick any $x_i \in e_{v_{i-1}} \cap e_{v_i}$ (indices mod $k$). The $x_i$'s are automatically pairwise distinct: if $x_i = x_j$ for $i \neq j$, then since $k \ge 3$ the union $\{e_{v_{i-1}}, e_{v_i}, e_{v_{j-1}}, e_{v_j}\}$ contains at least $3$ distinct hyperedges containing $x_i$, contradicting that every vertex of $V_H$ lies in exactly $2$ hyperedges. Thus $(x_1, e_{v_1}, \dots, x_k, e_{v_k}, x_1)$ is a Sterboul cycle in $H_\Phi$ (in both versions).
- *($\Rightarrow$):* Conversely, let $(x_1, e_{v_1}, \dots, x_k, e_{v_k}, x_1)$ be a Sterboul cycle in $H_\Phi$ ($k \ge 3$ odd). Since consecutive hyperedges intersect and non-consecutive hyperedges are disjoint, $C = (v_1, \dots, v_k, v_1)$ is an induced odd cycle in $G$. In the symmetric variant, every edge $\{v_i, v_{i+1}\}$ of $C$ has multiplicity $\mu = |e_{v_i} \cap e_{v_{i+1}}| = 1$, so $E(C) \cap F_c = \emptyset$ and hence $E(C) \subseteq L \cup \{e^*\}$. In the literal definition, at most one edge of $C$ — namely $\{v_k, v_1\}$ — can have multiplicity $2$; thus $|E(C) \cap (F_c \cup \{e^*\})| \le 1$. Since $G - e^*$ is bipartite (Claim 2 below), the odd cycle $C$ must contain $e^*$. Therefore $\{v_k, v_1\} = e^*$, so no edge of $F_c$ belongs to $E(C)$, giving $E(C) \subseteq L \cup \{e^*\}$. $\square$

**Claim 2.** *The graph $G - e^* = (V_G, L \cup F_c)$ is bipartite.*

*Proof of Claim 2.* Define $c : V_G \to \{0, 1\}$ by:
- $c(v) = 0$ for all $u_i$ ($1 \le i \le n+1$), $w_j$ ($2 \le j \le m+1$), $t_{i,j}$ ($1 \le i \le n$, $1 \le j \le m$), and $f_{i,j}$ ($1 \le i \le n$, $1 \le j \le m$);
- $c(v) = 1$ for all $a_{i,j}$ ($1 \le i \le n$, $1 \le j \le m+1$), $b_{i,j}$ ($1 \le i \le n$, $1 \le j \le m+1$), and $p_{j,r}$ ($1 \le j \le m$, $1 \le r \le s_j$).

Every edge along $T_i$ alternates between $\{u_i, t_{i,1}, \dots, t_{i,m}, u_{i+1}\}$ (color $0$) and $\{a_{i,1}, \dots, a_{i,m+1}\}$ (color $1$). Every edge along $F_i$ alternates between $\{u_i, f_{i,1}, \dots, f_{i,m}, u_{i+1}\}$ (color $0$) and $\{b_{i,1}, \dots, b_{i,m+1}\}$ (color $1$). Every clause edge $\{w_j, p_{j,r}\}$ or $\{p_{j,r}, w_{j+1}\}$ joins color $0$ to color $1$. Every conflict edge in $F_c$ joins $p_{j,r}$ (color $1$) to $t_{i,j}$ or $f_{i,j}$ (color $0$). Thus $c$ is a proper 2-coloring of $G - e^*$. $\square$

**Claim 3.** *$G$ contains an induced odd cycle $C$ with $E(C) \subseteq L \cup \{e^*\}$ if and only if $\Phi$ is satisfiable.*

*Proof of Claim 3.*
- *($\Leftarrow$):* Let $\tau : \{x_1, \dots, x_n\} \to \{0, 1\}$ satisfy $\Phi$. For each $i \in \{1, \dots, n\}$, let $Q_i := T_i$ if $\tau(x_i) = 1$, and $Q_i := F_i$ if $\tau(x_i) = 0$. For each $j \in \{1, \dots, m\}$, pick an index $r_j \in \{1, \dots, s_j\}$ such that literal $\ell_{j,r_j}$ evaluates to $1$ under $\tau$, and let $R_j$ be the length-$2$ path $w_j - p_{j,r_j} - w_{j+1}$. Concatenate $Q_1, \dots, Q_n, R_1, \dots, R_m$ and close with $e^* = \{w_{m+1}, u_1\}$ to form a simple cycle $C$ of length
  $$k = n(2m + 2) + 2m + 1,$$
  which is odd (and satisfies $k \ge 7$), with $E(C) \subseteq L \cup \{e^*\}$.
  We check that $C$ is induced in $G$:
  - *No chord in $L$:* Inside each variable block, $C$ uses exactly one of the two internally disjoint chordless paths $T_i, F_i$; inside each clause block, $C$ uses exactly one path $w_j - p_{j,r_j} - w_{j+1}$; there are no other edges in $L$.
  - *No chord in $F_c$:* For each $j \in \{1, \dots, m\}$, the unique clause vertex in $V(C)$ from block $j$ is $p_{j,r_j}$, whose sole incident edge in $F_c$ connects it to $f_{i,j}$ (if $\ell_{j,r_j} = x_i$) or to $t_{i,j}$ (if $\ell_{j,r_j} = \neg x_i$). If $\ell_{j,r_j} = x_i$, then $\tau(x_i) = 1$, so $Q_i = T_i$ and $f_{i,j} \notin V(C)$. If $\ell_{j,r_j} = \neg x_i$, then $\tau(x_i) = 0$, so $Q_i = F_i$ and $t_{i,j} \notin V(C)$. Thus no edge of $F_c$ has both endpoints in $V(C)$.
  Hence $C$ is an induced odd cycle in $G$ with $E(C) \subseteq L \cup \{e^*\}$.

- *($\Rightarrow$):* Let $C$ be an induced odd cycle in $G$ with $E(C) \subseteq L \cup \{e^*\}$. By Claim 2, $e^* = \{w_{m+1}, u_1\} \in E(C)$, so $P := C - e^*$ is a simple $u_1$–$w_{m+1}$ path in $(V_G, L)$ such that $V(P)$ contains no pair joined by an edge of $F_c$.
  In $(V_G, L)$, each terminal vertex in $\{u_2, \dots, u_n, u_{n+1} = w_1, w_2, \dots, w_m\}$ is a cut-vertex separating $u_1$ from $w_{m+1}$ (indeed, $(V_G, L)$ is a chain of $n + m$ two-terminal blocks glued end-to-end along $u_1, \dots, u_{n+1}=w_1, \dots, w_{m+1}$). Therefore $P$ must visit $u_1, u_2, \dots, u_{n+1}=w_1, w_2, \dots, w_{m+1}$ in strictly increasing order, traversing for each $i \in \{1, \dots, n\}$ a simple $u_i$–$u_{i+1}$ path inside the $i$-th variable block and for each $j \in \{1, \dots, m\}$ a simple $w_j$–$w_{j+1}$ path inside the $j$-th clause block.
  - Inside the $i$-th variable block, the only simple $u_i$–$u_{i+1}$ paths are $T_i$ and $F_i$; define $\tau(x_i) := 1$ if $P$ uses $T_i$ and $\tau(x_i) := 0$ if $P$ uses $F_i$.
  - Inside the $j$-th clause block, the only simple $w_j$–$w_{j+1}$ paths are $w_j - p_{j,r} - w_{j+1}$ ($1 \le r \le s_j$); let $r_j$ be the index chosen by $P$.
  Because $P + e^*$ is induced in $G$, it contains no chord in $F_c$. For each $j \in \{1, \dots, m\}$, let $x_i$ be the variable of $\ell_{j,r_j}$.
  - If $\ell_{j,r_j} = x_i$, then $\{p_{j,r_j}, f_{i,j}\} \in F_c$ and $p_{j,r_j} \in V(P)$, so $f_{i,j} \notin V(P)$, forcing $P$ to traverse $T_i$, i.e. $\tau(x_i) = 1$, which satisfies $\ell_{j,r_j}$ and hence $C_j$.
  - If $\ell_{j,r_j} = \neg x_i$, then $\{p_{j,r_j}, t_{i,j}\} \in F_c$ and $p_{j,r_j} \in V(P)$, so $t_{i,j} \notin V(P)$, forcing $P$ to traverse $F_i$, i.e. $\tau(x_i) = 0$, which satisfies $\ell_{j,r_j}$ and hence $C_j$.
  Thus $\tau$ satisfies $\Phi$. $\square$

Combining Claims 1 and 3, $H_\Phi$ is a Sterboul hypergraph (under either the literal definition or the symmetric variant) if and only if $\Phi \in \mathrm{3\text{-}UNSAT}$. Together with $\mathrm{coNP}$-membership, this completes the proof of Theorem 1. $\square$

---

## 4. Scope and Non-Claims

- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
- Theorem 1 establishes exact $\mathrm{coNP}$-completeness of recognizing Sterboul hypergraphs for both the literal definition of Défossez (2005, p. 21) and the symmetric variant requiring $|e_k \cap e_1| = 1$, even for simple hypergraphs with every vertex of degree $2$, every hyperedge of size in $\{2, 3, 4, 5, 6\}$, and maximum pairwise edge intersection $2$.
- For *linear* hypergraphs ($|e \cap f| \le 1$ for all distinct $e, f \in \mathcal{E}$), the conflict set is absent and a Sterboul cycle is either a non-concurrent triangle (polynomial-time checkable) or an induced odd cycle of length $\ge 5$ in the edge-intersection graph (an odd hole, detectable in polynomial time by Chudnovsky, Scott, Seymour, and Spirkl, *J. ACM* 67(1), 2020); hence the bound $\max_{e \neq f} |e \cap f| = 2$ in Theorem 1 is sharp.
