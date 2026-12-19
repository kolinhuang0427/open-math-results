# Proof: Partial $s$-Respecting and Partial $(\ell, s)$-Respecting Interval Graph Representation Are $\mathsf{NP}$-Complete

## Definitions & Models

Let $G = (V, E)$ be a finite simple undirected graph with $n := |V|$ and $m := |E|$. We consider all three standard interval models simultaneously:
1. **Discrete integer model** (`TR12-032` §2): assign to each $v \in V$ a nonempty discrete interval $\rho(v) = [l_v, r_v] \cap \mathbb{Z}$ ($l_v, r_v \in \mathbb{Z}$, $l_v \le r_v$), with length $\|\rho(v)\| := |\rho(v)| = r_v - l_v + 1 \in \mathbb{Z}_+$ and intersection length $\|\rho(u) \cap \rho(v)\| := |\rho(u) \cap \rho(v)|$. Adjacency requires $\rho(u) \cap \rho(v) \ne \emptyset$ iff $\{u, v\} \in E$.
2. **Closed real model**: assign $\rho(v) = [l_v, r_v] \subseteq \mathbb{R}$ ($l_v \le r_v$), with length $\|\rho(v)\| := r_v - l_v \ge 0$ and $\|\rho(u) \cap \rho(v)\| := \max(0, \min(r_u, r_v) - \max(l_u, l_v))$. Adjacency requires $\rho(u) \cap \rho(v) \ne \emptyset$ iff $\{u, v\} \in E$.
3. **Open real model**: assign $\rho(v) = (l_v, r_v) \subseteq \mathbb{R}$ ($l_v < r_v$), with length $\|\rho(v)\| := r_v - l_v > 0$ and $\|\rho(u) \cap \rho(v)\| := \max(0, \min(r_u, r_v) - \max(l_u, l_v))$. Adjacency requires $\rho(u) \cap \rho(v) \ne \emptyset$ iff $\{u, v\} \in E$.

*(In all three models, note that for a discrete representation $[l_v, r_v] \cap \mathbb{Z}$, replacing each integer interval by the open real interval $(l_v - \tfrac{1}{2}, r_v + \tfrac{1}{2})$ preserves adjacency and all lengths verbatim, as noted in `TR12-032` footnote 3.)*

Define the decision problems (with weights encoded in binary, or equivalently in unary — our reductions preserve unary encoding verbatim):
- **$\ell$-$\mathrm{IR}$** ($\ell$-respecting interval representation): given $(G = (V, E), \ell : V \to \mathbb{Z}_+)$ (or $\ell : V \to \mathbb{Z}_{\ge 0}$ in the closed real model), decide whether $G$ admits an interval representation $\rho$ with $\|\rho(v)\| = \ell(v)$ for all $v \in V$.
  By Pe'er & Shamir (`[PS97]`, *SIAM J. Discrete Math.* **10**(4):662–687, 1997, `doi:10.1137/S0895480196306373`; cited in `TR12-032` Abstract and §6), $\ell$-$\mathrm{IR}$ is $\mathsf{NP}$-complete.
- **$\mathrm{PSIR}$** (partial $s$-respecting interval representation): given $(G = (V, E), E', s : E' \to \mathbb{Z}_+)$ with $E' \subseteq E$, decide whether $G$ admits an interval representation $\rho$ with $\|\rho(u) \cap \rho(v)\| = s(\{u, v\})$ for all $\{u, v\} \in E'$.
- **$\mathrm{PLSIR}$** (partial $(\ell, s)$-respecting interval representation): given $(G = (V, E), V', E', \ell : V' \to \mathbb{Z}_+, s : E' \to \mathbb{Z}_+)$ with $V' \subseteq V$ and $E' \subseteq E$, decide whether $G$ admits an interval representation $\rho$ satisfying $\|\rho(v)\| = \ell(v)$ for all $v \in V'$ and $\|\rho(u) \cap \rho(v)\| = s(\{u, v\})$ for all $\{u, v\} \in E'$.

---

## Theorem 1

1. *In the **discrete integer model** (`TR12-032` §2), **both** $\mathrm{PSIR}$ and $\mathrm{PLSIR}$ are **$\mathsf{NP}$-complete** unconditionally (given `[PS97]` in any of the three models: discrete integer, closed real, or open real).*
2. *In the **closed real** and **open real** models, both $\mathrm{PSIR}$ and $\mathrm{PLSIR}$ lie in $\mathsf{NP}$ (Lemma 1) and are $\ell$-$\mathrm{IR}$-hard under deterministic logspace many-one reductions (Lemma 3); hence both are $\mathsf{NP}$-complete in the model(s) where `[PS97]` establishes $\mathsf{NP}$-hardness of $\ell$-$\mathrm{IR}$.*

*(In every model, $\ell$-$\mathrm{IR}$ reduces to $\mathrm{PSIR}$ in deterministic logarithmic space $\le_m^L$, adding only $5$ vertices and prescribing $s$ only on $|V| + 2$ edges forming a star with two unit-overlap pins. Setting $V' = \emptyset$ embeds $\mathrm{PSIR}$ into $\mathrm{PLSIR}$ trivially.)*

---

## Lemma 1 ($\mathsf{NP}$ Membership in All Three Models)

*$\mathrm{PSIR}$ and $\mathrm{PLSIR}$ belong to $\mathsf{NP}$ in the discrete integer, closed real, and open real models.*

**Proof.** Given $(G = (V, E), V', E', \ell, s)$ with $n = |V|$, nondeterministically guess a weak total preorder $\preceq$ on the $2n$ formal endpoint symbols $\mathcal{E} := \{l_v, r_v : v \in V\}$ (encoded as a ranking $f : \mathcal{E} \to \{1, \dots, 2n\}$ of $O(n \log n)$ bits). Verify in $O(n^2)$ time that $\preceq$ enforces $l_v \preceq r_v$ ($l_v \prec r_v$ in the open model), satisfies the adjacency condition of $G$ for every unordered pair $\{u, v\} \subseteq V$, and yields unambiguous endpoint identities $a_{uv} := \max_{\preceq}(l_u, l_v)$ and $b_{uv} := \min_{\preceq}(r_u, r_v)$ for every $\{u, v\} \in E'$ (with $a_{uv} \preceq b_{uv}$ in discrete/closed, $a_{uv} \prec b_{uv}$ in open).

For this fixed weak preorder $\preceq$, realizability is equivalent to feasibility of a system of $O(n^2)$ binary difference constraints $x - y \le c$ or $x - y < c$ ($c \in \mathbb{Z}$, binary-encoded within the input bit-length):
- Preorder relations: $x - y \le 0$ if $x \preceq y$ and $y \preceq x$; $x - y \le -1$ (discrete) or $x - y < 0$ (closed/open) if $x \prec y$.
- Length constraints ($v \in V'$): $r_v - l_v = \ell(v) - 1$ (discrete) or $r_v - l_v = \ell(v)$ (closed/open), each written as two opposite $\le$-inequalities.
- Intersection constraints ($\{u, v\} \in E'$): $b_{uv} - a_{uv} = s(\{u, v\}) - 1$ (discrete) or $b_{uv} - a_{uv} = s(\{u, v\})$ (closed/open), each written as two opposite $\le$-inequalities.

*(Note: in all three models, verify that every feasible solution automatically enforces the exact graph $G$ and every constraint: for discrete, $l_v \le r_v$ gives $|\rho(v)| = r_v - l_v + 1 \ge 1$, non-edges $\{u, v\} \notin E$ have $r_u \prec l_v$ or $r_v \prec l_u$ giving $r_u \le l_v - 1$ or $r_v \le l_u - 1$, edges $\{u, v\} \in E$ have $a_{uv} \le b_{uv}$ giving nonempty overlap of exact cardinality $b_{uv} - a_{uv} + 1$; closed and open are analogous, with strictness preventing overlap on non-edges in closed and forcing positive overlap on edges in open.)*

In the discrete integer model, feasibility over $\mathbb{Z}$ holds iff the weighted constraint digraph on $2n$ vertices has no negative-weight directed cycle, decidable in $O(n^3)$ time by Bellman–Ford (and shifting a feasible solution by $1 - \min l_v$ keeps all coordinates in $\mathbb{Z}_+$). In the closed/open real models, feasibility over $\mathbb{R}$ of a mixed system of $\le$ and $<$ difference constraints holds iff the constraint digraph has no directed cycle of negative weight and no directed cycle of weight $0$ containing at least one strict ($<$) edge! This is decidable in $O(n^3)$ time by Bellman–Ford over the ordered abelian group $(\mathbb{Z} \times \mathbb{Z},\, +,\, \le_{\mathrm{lex}})$ with weight $(c, 0)$ for $x - y \le c$ and $(c, -1)$ for $x - y < c$ (a cycle has negative lex-weight iff its sum of $c$'s is $< 0$, or $= 0$ with at least one strict edge!).

*(Necessity is immediate by summing cycle weights; sufficiency follows because when no negative lex-cycle exists, replacing every strict edge weight $(c, 0)$ by $(c, -\varepsilon)$ for $\varepsilon := \frac{1}{2n+1}$ preserves nonnegativity of every simple cycle — a cycle of sum $c \ge 1$ has adjusted sum $\ge 1 - \frac{2n}{2n+1} > 0$, while a cycle of sum $0$ has zero strict edges — so Bellman–Ford shortest-path potentials give an exact rational solution!)* $\square$

---

## Lemma 2 (Cross-Model Logspace Equivalence for $\ell$-$\mathrm{IR}$)

*Let $(G = (V, E), \ell : V \to \mathbb{Z}_{\ge 0})$ be an instance on $n = |V| \ge 1$ vertices, and set $M := 2n + 1$. Then:*
1. *$G$ admits a **closed real** $\ell$-respecting representation iff $G$ admits a **discrete integer** $\ell_{\mathrm{cl}}$-respecting representation, where $\ell_{\mathrm{cl}}(v) := M \ell(v) + 1 \in \mathbb{Z}_+$.*
2. *Assuming $\ell(v) \ge 1$ for all $v \in V$, $G$ admits an **open real** $\ell$-respecting representation iff $G$ admits a **discrete integer** $\ell_{\mathrm{op}}$-respecting representation, where $\ell_{\mathrm{op}}(v) := M \ell(v) \in \mathbb{Z}_+$.*

*(Both maps $(G, \ell) \mapsto (G, \ell_{\mathrm{cl}})$ and $(G, \ell) \mapsto (G, \ell_{\mathrm{op}})$ are computable in deterministic logspace and preserve polynomial unary bounds, since $M = 2n + 1$.)*

**Proof.**
**(1) Closed real $\iff$ discrete $\ell_{\mathrm{cl}}$:**
- *($\Leftarrow$):* Given a discrete representation $\rho(v) = [l_v, r_v] \cap \mathbb{Z}$ with $r_v - l_v + 1 = M \ell(v) + 1$ (so $r_v - l_v = M \ell(v)$), set $\rho_{\mathbb{R}}(v) := [l_v / M,\, r_v / M] \subseteq \mathbb{R}$. Then $\mathrm{len}(\rho_{\mathbb{R}}(v)) = \ell(v)$. For every $\{u, v\} \in E$, $\rho(u) \cap \rho(v) \ne \emptyset$ gives $\max(l_u, l_v) \le \min(r_u, r_v)$, so $\rho_{\mathbb{R}}(u) \cap \rho_{\mathbb{R}}(v) \ne \emptyset$. For every $\{u, v\} \notin E$, without loss of generality $r_u \le l_v - 1 < l_v$, so $r_u / M < l_v / M$ and $\rho_{\mathbb{R}}(u) \cap \rho_{\mathbb{R}}(v) = \emptyset$.
- *($\Rightarrow$):* Given a closed real representation $\rho_{\mathbb{R}}(v) = [l_v, r_v] \subseteq \mathbb{R}$ with $r_v - l_v = \ell(v) \in \mathbb{Z}_{\ge 0}$, form the mixed difference-constraint graph $D$ on $2n$ vertices $\{l_v, r_v : v \in V\}$ with:
  - non-strict edges $r_v - l_v \le \ell(v)$ and $l_v - r_v \le -\ell(v)$ for all $v \in V$;
  - non-strict edges $l_u - r_v \le 0$ and $l_v - r_u \le 0$ for all $\{u, v\} \in E$;
  - strict edge $r_u - l_v < 0$ (if $r_u < l_v$ in $\rho_{\mathbb{R}}$) or $r_v - l_u < 0$ (otherwise) for all $\{u, v\} \notin E$.
  Since $(l_v, r_v)$ satisfies $D$ over $\mathbb{R}$, every simple directed cycle $C$ in $D$ has integer weight $w_D(C) \ge 0$, and if $w_D(C) = 0$ then $C$ contains no strict edges. Form the integer-weighted graph $D'$ by multiplying every edge weight by $M = 2n + 1$ and replacing every strict edge weight $0$ by $-1$ (making all constraints non-strict $\le$). For every simple directed cycle $C$ in $D'$ (having $|C| \le 2n$ edges):
  - if $w_D(C) \ge 1$, then $w_{D'}(C) \ge M \cdot 1 - |C| \ge (2n + 1) - 2n = 1 > 0$;
  - if $w_D(C) = 0$, then $C$ has no strict edges, so $w_{D'}(C) = 0$.
  Hence $D'$ has no negative cycle, so it admits an integer solution $(l'_v, r'_v) \in \mathbb{Z}^{2n}$ satisfying $r'_v - l'_v = M \ell(v)$, $l'_u \le r'_v$ and $l'_v \le r'_u$ for $\{u, v\} \in E$, and $r'_u \le l'_v - 1$ (or $r'_v \le l'_u - 1$) for $\{u, v\} \notin E$. Setting $\rho(v) := [l'_v, r'_v] \cap \mathbb{Z}$ gives a valid discrete $\ell_{\mathrm{cl}}$-respecting representation.

**(2) Open real $\iff$ discrete $\ell_{\mathrm{op}}$:**
- *($\Leftarrow$):* Given a discrete representation $\rho(v) = [l_v, r_v] \cap \mathbb{Z}$ with $r_v - l_v + 1 = M \ell(v) \ge 3$, set $\rho_{\mathbb{R}}(v) := (l_v / M,\, (r_v + 1) / M)$. Then $\mathrm{len}(\rho_{\mathbb{R}}(v)) = (r_v + 1 - l_v) / M = \ell(v)$. For $\{u, v\} \in E$, $l_u \le r_v < r_v + 1$ and $l_v \le r_u < r_u + 1$, so the open intervals intersect. For $\{u, v\} \notin E$, wlog $r_u \le l_v - 1$, so $(r_u + 1) / M \le l_v / M$, and the open intervals are disjoint.
- *($\Rightarrow$):* Given an open real representation $\rho_{\mathbb{R}}(v) = (l_v, r_v)$ with $r_v - l_v = \ell(v) \in \mathbb{Z}_+$, form $D$ with non-strict $r_v - l_v = \ell(v)$ ($v \in V$), strict $l_u - r_v < 0$ and $l_v - r_u < 0$ ($\{u, v\} \in E$), and non-strict $r_u - l_v \le 0$ (or $r_v - l_u \le 0$) ($\{u, v\} \notin E$). By the exact same $M = 2n + 1$ scaling argument, $D'$ yields an integer solution $(l'_v, r'_v) \in \mathbb{Z}^{2n}$ with $r'_v - l'_v = M \ell(v)$, $l'_u \le r'_v - 1$ and $l'_v \le r'_u - 1$ ($\{u, v\} \in E$), and $r'_u \le l'_v$ (or $r'_v \le l'_u$) ($\{u, v\} \notin E$). Setting $\rho(v) := [l'_v, r'_v - 1] \cap \mathbb{Z}$ (nonempty since $r'_v - 1 - l'_v + 1 = M \ell(v) \ge 3$) gives exact lengths $M \ell(v)$, nonempty intersection for edges ($l'_u \le r'_v - 1$ and $l'_v \le r'_u - 1$), and disjointness for non-edges ($r'_u - 1 \le l'_v - 1 < l'_v$). $\square$

---

## Lemma 3 (5-Vertex Universal Reduction: $\ell$-$\mathrm{IR} \le_m^L \mathrm{PSIR}$)

*In each of the three interval models (discrete integer, closed real, and open real), there is a deterministic logspace many-one reduction mapping any $\ell$-$\mathrm{IR}$ instance $(G = (V, E), \ell : V \to \mathbb{Z}_+)$ to a $\mathrm{PSIR}$ instance $(G' = (V', E_{\mathrm{all}}), E', s : E' \to \mathbb{Z}_+)$ with $|V'| = |V| + 5$ and $|E'| = |V| + 2$.*

**Construction.** Given $G = (V, E)$ and $\ell : V \to \mathbb{Z}_+$, introduce five fresh pairwise distinct vertices $L_0, L_g, H, R_g, R_0 \notin V$, and define:
- $V' := V \sqcup \{L_0, L_g, H, R_g, R_0\}$;
- $E_{\mathrm{all}} := E \;\sqcup\; \bigl\{\{L_0, L_g\},\, \{L_g, H\},\, \{H, R_g\},\, \{R_g, R_0\}\bigr\} \;\sqcup\; \bigl\{\{H, v\} : v \in V\bigr\}$;
- $E' := \bigl\{\{L_g, H\},\, \{H, R_g\}\bigr\} \;\sqcup\; \bigl\{\{H, v\} : v \in V\bigr\}$ (all original edges $E$ and the two outer edges $\{L_0, L_g\}, \{R_g, R_0\}$ are **unrestricted**);
- $s(\{L_g, H\}) := 1$, $s(\{H, R_g\}) := 1$, and $s(\{H, v\}) := \ell(v)$ for every $v \in V$.

Clearly this construction is computable in deterministic logarithmic space (and preserves unary weight bounds since $\max s = \max(\{1\} \cup \mathrm{im}(\ell))$).

**Proof of Correctness (all three models).**
If $V = \emptyset$, both instances are trivially YES (e.g., place $L_0, L_g, H, R_g, R_0$ as a $5$-vertex path with unit overlaps on $\{L_g, H\}$ and $\{H, R_g\}$: discrete $[0,0], [0,1], [1,2], [2,3], [3,3]$; closed real $[0,0], [0,2], [1,4], [3,5], [5,5]$; open real $(0,1), (0,2), (1,3), (2,4), (3,4)$). Assume $V \ne \emptyset$.

**(1) Discrete integer model.**
- *($\Rightarrow$):* Suppose $\rho : V \to \mathcal{I}$ is a discrete $\ell$-respecting representation of $G$. By translation, assume $\rho(v) \subseteq [2, K] \cap \mathbb{Z}$ for some integer $K \ge 2$. Extend $\rho$ to $\rho'$ on $V'$ by setting:
  $$\rho'(L_0) := [0, 0], \quad \rho'(L_g) := [0, 1], \quad \rho'(H) := [1, K+1], \quad \rho'(R_g) := [K+1, K+2], \quad \rho'(R_0) := [K+2, K+2]$$
  (all intersected with $\mathbb{Z}$). On $V$, $\rho'$ agrees with $\rho$. The five gadget vertices form the exact induced path $L_0 - L_g - H - R_g - R_0$, and no vertex in $V$ intersects $\{0, 1, K+1, K+2\}$, so every $v \in V$ is adjacent to $H$ and non-adjacent to $L_0, L_g, R_g, R_0$. Finally, $|\rho'(L_g) \cap \rho'(H)| = |\{1\}| = 1$, $|\rho'(H) \cap \rho'(R_g)| = |\{K+1\}| = 1$, and $|\rho'(H) \cap \rho'(v)| = |\rho(v)| = \ell(v)$ for all $v \in V$.
- *($\Leftarrow$):* Suppose $\rho'$ is a discrete partial-$s$-respecting representation of $(G', E', s)$, writing $\rho'(u) = [l_u, r_u] \cap \mathbb{Z}$. Since $\{L_g, R_g\} \notin E_{\mathrm{all}}$, their intervals are disjoint; by reflection symmetry assume $r_{L_g} < l_{R_g}$. Put $p_L := r_{L_g}$ and $p_R := l_{R_g}$ (so $p_L < p_R$).
  - Since $\{L_g, H\} \in E_{\mathrm{all}}$ and $\{H, R_g\} \in E_{\mathrm{all}}$, there exist points in $\rho'(H)$ at most $p_L$ and at least $p_R$, so $l_H \le p_L < p_R \le r_H$.
  - Since $\{L_0, L_g\} \in E_{\mathrm{all}}$, pick $q_L \in \rho'(L_0) \cap \rho'(L_g)$. Then $q_L \le r_{L_g} = p_L$. Since $\{L_0, H\} \notin E_{\mathrm{all}}$, $q_L \notin [l_H, r_H]$. Because $p_L \in [l_H, r_H]$, we must have $q_L < l_H \le p_L$. As $q_L, p_L \in \rho'(L_g)$, we have $[l_H, p_L] \cap \mathbb{Z} \subseteq \rho'(L_g) \cap \rho'(H)$. Because $|\rho'(L_g) \cap \rho'(H)| = s(\{L_g, H\}) = 1$, it follows that $l_H = p_L$.
  - Symmetrically, picking $q_R \in \rho'(R_0) \cap \rho'(R_g) \setminus \rho'(H)$ gives $p_R \le r_H < q_R$, hence $[p_R, r_H] \cap \mathbb{Z} \subseteq \rho'(R_g) \cap \rho'(H)$, and $s(\{H, R_g\}) = 1$ forces $r_H = p_R$.
  - Thus $\rho'(H) = [p_L, p_R] \cap \mathbb{Z}$, with $p_L \in \rho'(L_g)$ and $p_R \in \rho'(R_g)$.
  - Now take any $v \in V$. Since $\{v, H\} \in E_{\mathrm{all}}$, $\rho'(v) \cap [p_L, p_R] \ne \emptyset$. Since $\{v, L_g\} \notin E_{\mathrm{all}}$ and $p_L \in \rho'(L_g)$, we have $p_L \notin \rho'(v)$. Since $\{v, R_g\} \notin E_{\mathrm{all}}$ and $p_R \in \rho'(R_g)$, we have $p_R \notin \rho'(v)$. Since $\rho'(v)$ is an interval, $\rho'(v) \subseteq [p_L + 1, p_R - 1] \cap \mathbb{Z} \subseteq \rho'(H)$. Therefore,
    $$|\rho'(v)| \;=\; |\rho'(v) \cap \rho'(H)| \;=\; s(\{H, v\}) \;=\; \ell(v).$$
  Restricting $\rho'$ to $V$ yields a valid discrete $\ell$-respecting interval representation of $G$.

**(2) Closed real model.**
- *($\Rightarrow$):* Translate $\rho$ so that $\rho(v) \subseteq [1, K] \subseteq \mathbb{R}$ ($K \ge 1$). Set
  $$\rho'(L_0) := [-2, -2], \quad \rho'(L_g) := [-2, 0], \quad \rho'(H) := [-1, K+2], \quad \rho'(R_g) := [K+1, K+3], \quad \rho'(R_0) := [K+3, K+3].$$
  Then $\rho'(L_g) \cap \rho'(H) = [-1, 0]$ (length $1$), $\rho'(H) \cap \rho'(R_g) = [K+1, K+2]$ (length $1$), $\rho'(L_0) \cap \rho'(L_g) = \{-2\}$, $\rho'(R_0) \cap \rho'(R_g) = \{K+3\}$, all other gadget pairs are disjoint, every $\rho'(v) \subseteq [1, K]$ is disjoint from $\rho'(L_0), \rho'(L_g), \rho'(R_g), \rho'(R_0)$ and contained in $\rho'(H)$ with intersection length $\mathrm{len}(\rho(v)) = \ell(v)$.
- *($\Leftarrow$):* Given $\rho'$, wlog $p_L := r_{L_g} < l_{R_g} =: p_R$. As above, $l_H \le p_L < p_R \le r_H$, and $q_L \in \rho'(L_0) \cap \rho'(L_g) \setminus \rho'(H)$ forces $q_L < l_H \le p_L$, so $[l_H, p_L] \subseteq \rho'(L_g)$ (hence $l_H \in \rho'(L_g)$ and $[l_H, p_L] = \rho'(L_g) \cap \rho'(H)$ has length $1$). Symmetrically $[p_R, r_H] \subseteq \rho'(R_g)$ has length $1$. For every $v \in V$, $\rho'(v)$ intersects $[l_H, r_H]$ and is disjoint from $\rho'(L_g) \supseteq [l_H, p_L]$ and $\rho'(R_g) \supseteq [p_R, r_H]$, so $\rho'(v) \subseteq (p_L, p_R) \subseteq \rho'(H)$, forcing $\mathrm{len}(\rho'(v)) = \mathrm{len}(\rho'(v) \cap \rho'(H)) = s(\{H, v\}) = \ell(v)$.

**(3) Open real model.**
- *($\Rightarrow$):* Translate $\rho$ so that $\rho(v) \subseteq (0, K) \subseteq \mathbb{R}$ ($K \ge 1$). Set
  $$\rho'(L_0) := (-2, -1), \quad \rho'(L_g) := (-2, 0), \quad \rho'(H) := (-1, K+1), \quad \rho'(R_g) := (K, K+2), \quad \rho'(R_0) := (K+1, K+2).$$
  Then $\rho'(L_g) \cap \rho'(H) = (-1, 0)$ (length $1$), $\rho'(H) \cap \rho'(R_g) = (K, K+1)$ (length $1$), $\rho'(L_0) \cap \rho'(L_g) = (-2, -1) \ne \emptyset$, $\rho'(R_0) \cap \rho'(R_g) = (K+1, K+2) \ne \emptyset$, all other gadget pairs are disjoint, and every $\rho'(v) \subseteq (0, K)$ is disjoint from $\rho'(L_0), \rho'(L_g), \rho'(R_g), \rho'(R_0)$ and contained in $\rho'(H)$ with intersection length $\ell(v)$.
- *($\Leftarrow$):* Given $\rho'$, $\{L_g, R_g\} \notin E_{\mathrm{all}}$ implies wlog $p_L := r_{L_g} \le l_{R_g} =: p_R$. Since $\{L_g, H\}, \{H, R_g\} \in E_{\mathrm{all}}$, we have $l_H < p_L \le p_R < r_H$. Pick $q_L \in \rho'(L_0) \cap \rho'(L_g)$; since $\{L_0, H\} \notin E_{\mathrm{all}}$ and $q_L < p_L < r_H$, we have $q_L \le l_H < p_L$, so $l_{L_g} < q_L \le l_H < p_L = r_{L_g}$, hence $\rho'(L_g) \cap \rho'(H) = (l_H, p_L)$ (length $1$) and $(l_H, p_L) \subseteq \rho'(L_g)$. Symmetrically $(p_R, r_H) \subseteq \rho'(R_g)$ has length $1$. For every $v \in V$, $\rho'(v)$ intersects $(l_H, r_H)$ and is disjoint from $\rho'(L_g) \supseteq (l_H, p_L)$ and $\rho'(R_g) \supseteq (p_R, r_H)$; since $\rho'(v)$ is open, this forces $l_v \ge p_L$ and $r_v \le p_R$ (if $l_v < p_L$, then $(\max(l_v, l_H), \min(r_v, p_L))$ would be a nonempty open subset of $\rho'(v) \cap (l_H, p_L) = \emptyset$), hence $\rho'(v) \subseteq (p_L, p_R) \subseteq \rho'(H)$, and therefore $\mathrm{len}(\rho'(v)) = \mathrm{len}(\rho'(v) \cap \rho'(H)) = s(\{H, v\}) = \ell(v)$. $\square$

---

## Proof of Theorem 1

By Lemma 1, both $\mathrm{PSIR}$ and $\mathrm{PLSIR}$ lie in $\mathsf{NP}$ in all three interval models. By Pe'er & Shamir `[PS97]` (`doi:10.1137/S0895480196306373`; cited in `TR12-032` Abstract and §6), $\ell$-$\mathrm{IR}$ is $\mathsf{NP}$-complete (for positive integer lengths $\ell : V \to \mathbb{Z}_+$).

For Part (1) (the discrete integer model of `TR12-032` §2): if `[PS97]` is stated in the discrete integer model, then discrete $\ell$-$\mathrm{IR}$ is directly $\mathsf{NP}$-hard; if `[PS97]` is stated in the closed real model, Lemma 2(1) gives a deterministic logspace reduction $\mathrm{closed}\text{-}\ell\text{-}\mathrm{IR} \le_m^L \mathrm{discrete}\text{-}\ell_{\mathrm{cl}}\text{-}\mathrm{IR}$ ($\ell_{\mathrm{cl}} = (2n+1)\ell + 1$); and if `[PS97]` is stated in the open real model, Lemma 2(2) gives a deterministic logspace reduction $\mathrm{open}\text{-}\ell\text{-}\mathrm{IR} \le_m^L \mathrm{discrete}\text{-}\ell_{\mathrm{op}}\text{-}\mathrm{IR}$ ($\ell_{\mathrm{op}} = (2n+1)\ell$). *(We do not claim the converse reductions $\mathrm{discrete} \to \mathrm{closed}/\mathrm{open}$ or $\mathrm{closed} \leftrightarrow \mathrm{open}$.)* Thus discrete $\ell$-$\mathrm{IR}$ is $\mathsf{NP}$-complete in all cases, and Lemma 3 ($\ell$-$\mathrm{IR} \le_m^L \mathrm{PSIR}$) proves discrete $\mathrm{PSIR}$ — and hence discrete $\mathrm{PLSIR}$ (taking $V' = \emptyset$) — $\mathsf{NP}$-complete.

For Part (2) (closed real and open real models): Lemma 1 gives $\mathsf{NP}$ membership and Lemma 3 gives $\ell$-$\mathrm{IR} \le_m^L \mathrm{PSIR} \le_m^L \mathrm{PLSIR}$ in both models, so $\mathrm{PSIR}$ and $\mathrm{PLSIR}$ are $\mathsf{NP}$-complete in whichever real model(s) `[PS97]` establishes $\mathsf{NP}$-hardness of $\ell$-$\mathrm{IR}$. $\blacksquare$
