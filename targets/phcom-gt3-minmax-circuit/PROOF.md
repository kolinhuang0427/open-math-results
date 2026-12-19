# Proof: $\mathsf{\Pi_2^p}$-Completeness of $c$-Approximating `MINMAX CIRCUIT` (`phcom [*GT3]`) for Every Constant $c > 1$

## 1. Preliminaries & Source Problem

Recall `phcom [*GT3]` (Ko–Lin 1995; Schaefer–Umans 2002/2008, p. 10):
- **Input:** A simple undirected graph $G = (V, E)$, a partition $(V_{i, j})_{i \in I, j \in J}$ of $V$, and an integer $k$.
- For each choice function $t : I \to J$, let $G[t] := G\bigl[\bigcup_{i \in I} V_{i, t(i)}\bigr]$, and let $f_t(G) := \mathrm{LC}(G[t])$ be the length (number of edges, equivalently vertices) of the longest simple cycle in $G[t]$ (or $0$ if $G[t]$ is acyclic).
- **Objective:** $\mathrm{OPT}(G, \mathcal{V}) := \min_{t \in J^I} f_t(G)$. (Decision version: is $\mathrm{OPT}(G, \mathcal{V}) \ge k$?)

Note that for any constant $c > 1$, a polynomial-time $c$-approximation algorithm returns $A$ satisfying $\mathrm{OPT}/c \le A \le \mathrm{OPT}$ (or $\mathrm{OPT} \le A \le c\cdot\mathrm{OPT}$). Thus any polynomial-time gap reduction producing `YES` instances with $\mathrm{OPT} \ge L$ and `NO` instances with $\mathrm{OPT} \le U$ satisfying $L / U > c$ implies $\mathsf{\Pi_2^p}$-hardness of $c$-approximating `MINMAX CIRCUIT` (under both conventions), and membership of the gap promise problem in $\mathsf{\Pi_2^p}$ is immediate ($\forall t \in J^I\; \exists \text{ simple cycle } \Gamma \subseteq G[t]$ of length $\ge L$).

We start from the bounded-occurrence gap problem $\forall\exists\text{-3-SAT-}B[1-\varepsilon, 1]$ (Haviv–Regev–Ta-Shma, *Theory of Computing* 3(3):45–60, 2007, Theorem 1.1, label `thm:gapEthreesatB`, `arXiv:1806.04080`): there exist absolute constants $B \ge 1$ and $\varepsilon \in (0, 1)$ such that given $\Psi(X, Y) = \bigwedge_{\ell=1}^r C_\ell$ on $m$ universal variables $X = \{x_1, \dots, x_m\}$ and $n$ existential variables $Y = \{y_1, \dots, y_n\}$ (each clause a disjunction of exactly $3$ literals, possibly repeated; each variable occurring at most $B$ times; assume $r \ge 1$), it is $\mathsf{\Pi_2^p}$-hard to distinguish:
- **YES:** $\forall x \in \{0, 1\}^m,\; \mathrm{unsat}_\Psi(x) = 0$;
- **NO:** $\exists x \in \{0, 1\}^m,\; \mathrm{unsat}_\Psi(x) \ge \varepsilon r$.

---

## 2. Step 1: The 12-Vertex Widget Deficit Lemma

Let $W$ be the classic 12-vertex, 14-edge undirected vertex-cover-to-Hamiltonian-cycle widget (CLRS *Introduction to Algorithms*, Theorem 34.13) on vertex set
$$V(W) \;=\; \{a_1, a_2, a_3, a_4, a_5, a_6,\; b_1, b_2, b_3, b_4, b_5, b_6\}$$
with edges:
- path edges $\{a_r, a_{r+1}\}$ and $\{b_r, b_{r+1}\}$ for $r = 1, 2, 3, 4, 5$;
- cross edges $\{a_1, b_3\}, \{a_3, b_1\}, \{a_4, b_6\}, \{a_6, b_4\}$.

Its four **terminal** vertices are $T := \{a_1, a_6, b_1, b_6\}$ (when $W = W_e$ represents an edge $e = \{u, v\}$, we label the $a$-side $(u, e, 1..6)$ and the $b$-side $(v, e, 1..6)$). All $8$ non-terminal vertices $V(W) \setminus T$ have **no** edges outside $W$. Note that $W$ admits two involutive automorphisms: swapping $a_r \leftrightarrow b_r$ (exchanging the two sides), and reversing indices $a_r \leftrightarrow a_{7-r}$, $b_r \leftrightarrow b_{7-r}$ (exchanging $\{a_1, b_1\} \leftrightarrow \{a_6, b_6\}$ and $\{a_1, b_6\} \leftrightarrow \{a_6, b_1\}$).

**Definition.** Let $\Gamma$ be a simple cycle in a graph containing $W$ as a subgraph attached to the rest of the graph solely at $T$, such that $\Gamma$ is not wholly contained in $W$. Write $\Gamma \cap W := (V(\Gamma) \cap V(W),\, E(\Gamma) \cap E(W))$. Since $\Gamma$ is a single simple cycle not contained in $W$, $\Gamma \cap W$ is a vertex-disjoint union of $0, 1, 2, 3,$ or $4$ simple paths in $W$ whose endpoints all lie in $T$ — explicitly allowing **0-edge terminal bounces**, i.e., singleton path components $\{t\}$ ($t \in T$) where $\Gamma$ enters and exits $t$ via two edges outside $W$ (so $\deg_{\Gamma \cap W}(t) = 0$ while $t \in V(\Gamma)$). Every non-terminal vertex $v \in V(W) \setminus T$ has $\deg_{\Gamma \cap W}(v) \in \{0, 2\}$, and every terminal $t \in T$ has $\deg_{\Gamma \cap W}(t) \in \{0, 1, 2\}$ (if $t \in V(\Gamma)$) or is absent from $V(\Gamma)$.

Call $\Gamma \cap W$:
- **clean** if $V(\Gamma) \cap V(W) = V(W)$ and $\Gamma \cap W$ is one of the three spanning configurations:
  1. the single path $a_1\text{-}a_2\text{-}a_3\text{-}b_1\text{-}b_2\text{-}b_3\text{-}b_4\text{-}b_5\text{-}b_6\text{-}a_4\text{-}a_5\text{-}a_6$ (endpoints $a_1, a_6$; $b_1, b_6$ internal of degree $2$ in $\Gamma \cap W$);
  2. the single path $b_1\text{-}b_2\text{-}b_3\text{-}a_1\text{-}a_2\text{-}a_3\text{-}a_4\text{-}a_5\text{-}a_6\text{-}b_4\text{-}b_5\text{-}b_6$ (endpoints $b_1, b_6$; $a_1, a_6$ internal of degree $2$ in $\Gamma \cap W$);
  3. the two vertex-disjoint paths $a_1\text{-}a_2\text{-}a_3\text{-}a_4\text{-}a_5\text{-}a_6$ and $b_1\text{-}b_2\text{-}b_3\text{-}b_4\text{-}b_5\text{-}b_6$ (endpoints $a_1, a_6, b_1, b_6$);
- **bad** otherwise (i.e., $0$ vertices visited, any configuration containing a 0-edge terminal bounce, any non-Hamiltonian same-side traversal, or any crossing $1$-path or $2$-path traversal).

Define the **vertex deficit** $d(W) := 12 - |V(\Gamma) \cap V(W)| \ge 0$, and define $\mathrm{sides}(W) \subseteq \{u, v\}$ to be the set of endpoints of $e = \{u, v\}$ having at least one terminal in $V(\Gamma) \cap T$ (so $|\mathrm{sides}(W)| \in \{0, 1, 2\}$).

**Lemma 1 (Widget Deficit Inequality).** *For every bad intersection $\Gamma \cap W$:*
1. *$d(W) \ge 1$; and*
2. *$|\mathrm{sides}(W)| \le 2 \le 2\, d(W)$ (and $\max(1, |\mathrm{sides}(W)|) \le 2\, d(W)$).*

*Proof.* Note that (2) follows immediately from (1) since $|\mathrm{sides}(W)| \le |\{u, v\}| = 2$. To prove (1), suppose for contradiction that $\Gamma \cap W$ is a valid cycle intersection with $d(W) = 0$, i.e., $V(\Gamma) \cap V(W) = V(W)$. Then every non-terminal $v \in V(W) \setminus T$ satisfies $\deg_{\Gamma \cap W}(v) = 2$.

First, no terminal $t \in T$ can be a 0-edge bounce ($\deg_{\Gamma \cap W}(t) = 0$): if $\deg_{\Gamma \cap W}(a_1) = 0$, then its neighbor $a_2 \in V(W) \setminus T$, whose only neighbors in $W$ are $a_1$ and $a_3$, satisfies $\deg_{\Gamma \cap W}(a_2) \le 1$, contradicting $\deg_{\Gamma \cap W}(a_2) = 2$. By the automorphisms $a \leftrightarrow b$ and $r \leftrightarrow 7 - r$, the same holds for $a_6, b_1, b_6$.

Hence every $t \in T$ has $\deg_{\Gamma \cap W}(t) \in \{1, 2\}$. Because $\Gamma \cap W$ is a spanning linear forest whose odd-degree vertices (path endpoints) all lie in $T$ ($|T| = 4$), and the number of endpoints is even, $\Gamma \cap W$ consists of either **1 spanning path** (two terminals of degree $1$, two of degree $2$) or **2 vertex-disjoint spanning paths** (all four terminals of degree $1$).

Partition $V(W)$ into $L := \{a_1, a_2, a_3, b_1, b_2, b_3\}$ and $R := \{a_4, a_5, a_6, b_4, b_5, b_6\}$; the cut $K$ between $L$ and $R$ has exactly two edges, namely $\{a_3, a_4\}$ and $\{b_3, b_4\}$. We check all possible endpoint pairings (up to the two automorphisms):
- **1 spanning path $(a_1, a_6)$** (and symmetrically $(b_1, b_6)$): Terminals $b_1$ (neighbors $b_2, a_3$) and $b_6$ (neighbors $b_5, a_4$) have degree $2$ in $\Gamma \cap W$, forcing $\{a_3, b_1\}, \{b_1, b_2\}, \{b_5, b_6\}, \{b_6, a_4\} \in E(\Gamma \cap W)$. Also $a_2$ (neighbors $a_1, a_3$) has degree $2$, forcing $\{a_1, a_2\}, \{a_2, a_3\}$, which saturates $a_3$ (degree $2$) and forbids $\{a_3, a_4\}$. Symmetrically, $a_5$ forces $\{a_4, a_5\}, \{a_5, a_6\}$ (saturating $a_4$). Then $b_2$ forces $\{b_2, b_3\}$ and $b_5$ forces $\{b_4, b_5\}$. Since endpoints $a_1, a_6$ already have degree $1$, $\{a_1, b_3\}$ and $\{a_6, b_4\}$ are forbidden, forcing $\{b_3, b_4\}$. This uniquely yields clean configuration (1) (resp. (2)).
- **2 spanning paths $\{(a_1, a_6), (b_1, b_6)\}$:** All four terminals have degree $1$. Vertices $a_2, b_2, a_5, b_5$ each have degree $2$, forcing paths $a_1\text{-}a_2\text{-}a_3$, $b_1\text{-}b_2\text{-}b_3$, $a_4\text{-}a_5\text{-}a_6$, and $b_4\text{-}b_5\text{-}b_6$. This saturates all four terminals, forbidding all four cross edges; the remaining vertices $a_3, b_3, a_4, b_4$ each need one more incident edge, uniquely forcing $\{a_3, a_4\}$ and $\{b_3, b_4\}$. This yields clean configuration (3).
- **1 spanning path $(a_1, b_1)$** (and symmetrically $(a_6, b_6)$): Both endpoints lie in $L$, so the path crosses the 2-edge cut $K$ either $0$ times (missing all of $R$) or $2$ times (entering $R$ at $a_4$ and exiting at $b_4$, or vice versa). In $R$, the only edges between $\{a_4, b_4\}$ and $\{a_5, a_6, b_5, b_6\}$ are $\{a_4, a_5\}, \{a_4, b_6\}, \{b_4, b_5\}, \{b_4, a_6\}$, and no edge joins $\{a_5, a_6\}$ to $\{b_5, b_6\}$. Thus any simple $a_4\leadsto b_4$ path in $R$ is either $a_4\text{-}a_5\text{-}a_6\text{-}b_4$ (missing $b_5, b_6$) or $a_4\text{-}b_6\text{-}b_5\text{-}b_4$ (missing $a_5, a_6$), contradicting $d(W) = 0$.
- **1 spanning path $(a_1, b_6)$** (and symmetrically $(a_6, b_1)$): The path crosses $K$ an odd number of times, hence exactly once. If it crosses $\{a_3, a_4\}$, its restriction to $L$ is a simple $a_1\leadsto a_3$ path: either $a_1\text{-}a_2\text{-}a_3$ (missing $b_1, b_2, b_3$) or $a_1\text{-}b_3\text{-}b_2\text{-}b_1\text{-}a_3$ (missing $a_2$). If it crosses $\{b_3, b_4\}$, its restriction to $R$ is a simple $b_4\leadsto b_6$ path: either $b_4\text{-}b_5\text{-}b_6$ (missing $a_4, a_5, a_6$) or $b_4\text{-}a_6\text{-}a_5\text{-}a_4\text{-}b_6$ (missing $b_5$). Both contradict $d(W) = 0$.
- **2 spanning paths $\{(a_1, b_1), (a_6, b_6)\}$:** Each path has both endpoints on one side of $K$, so crosses $K$ either $0$ or $2$ times; since $|K| = 2$, at least one path (by symmetry, $P_1 : a_1 \leadsto b_1$) crosses $K$ zero times and stays inside $L$. Any simple $a_1\leadsto b_1$ path in $L$ is either $a_1\text{-}a_2\text{-}a_3\text{-}b_1$ (missing $b_2, b_3$) or $a_1\text{-}b_3\text{-}b_2\text{-}b_1$ (missing $a_2, a_3$). For $P_2 : a_6\leadsto b_6$ to cover those missing vertices in $L$, it would have to cross both edges of $K$ and connect $a_3$ to $b_3$ inside $L \setminus \{a_1, b_1\}$; but in $L \setminus \{a_1, b_1\}$ the components $\{a_2, a_3\}$ and $\{b_2, b_3\}$ are disconnected. This contradicts $d(W) = 0$.
- **2 spanning paths $\{(a_1, b_6), (a_6, b_1)\}$:** Each path crosses $K$ an odd number of times, hence once each (one uses $\{a_3, a_4\}$, the other uses $\{b_3, b_4\}$). Inside $L$, the two disjoint paths connect either $\{(a_1, a_3), (b_1, b_3)\}$ or $\{(a_1, b_3), (b_1, a_3)\}$. In the first case, inside $R$ they connect $(a_4, b_6)$ and $(b_4, a_6)$; since $a_5$ has only neighbors $\{a_4, a_6\}$ (which lie on *different* paths) and $b_5$ has only neighbors $\{b_4, b_6\}$ (likewise), neither $a_5$ nor $b_5$ can be visited, contradicting $d(W) = 0$. In the second case, inside $L$, $a_2$ (neighbors $\{a_1, a_3\}$) and $b_2$ (neighbors $\{b_1, b_3\}$) lie between endpoints of different paths and cannot be visited, contradicting $d(W) = 0$.

Therefore no bad configuration can have $d(W) = 0$, so $d(W) \ge 1$ in all bad cases. $\square$

---

## 3. Step 2: Base Constant-Gap Reduction (`∀∃-3-SAT-B[1-ε, 1]` $\to$ `MINMAX CIRCUIT`)

### 3.1 Preprocessing $\Psi \to \Psi'$ (at most one universal variable per clause)

Start from an instance $\Psi(X, Y) = \bigwedge_{\ell=1}^r C_\ell$ of $\forall\exists\text{-3-SAT-}B[1-\varepsilon, 1]$ ($r \ge 1$, max variable occurrence $B \ge 1$, exact clause size $3$, repeated literals allowed). Drop any unused variables from $X$ and $Y$; since every remaining variable occurs at least once, $m \le 3r$ and $n \le 3r$.

Transform $\Psi$ into a 3-CNF $\Psi'(X, Y')$ as follows:
1. For each universal variable $x_i \in X$ (occurring $d_i \le B$ times in $\Psi$), introduce one fresh existential variable $\tilde{y}_i$ and replace every occurrence of $x_i$ (resp. $\neg x_i$) in the original $r$ clauses by $\tilde{y}_i$ (resp. $\neg \tilde{y}_i$).
2. Append $B$ copies ($2Bm$ clauses total) of the equality-clause pair (padded to $3$ literals by repeating $\tilde{y}_i$):
   $$(x_i \lor \neg \tilde{y}_i \lor \neg \tilde{y}_i) \;\land\; (\neg x_i \lor \tilde{y}_i \lor \tilde{y}_i) \qquad (\forall i \in [m]).$$

Set $Y' := Y \cup \{\tilde{y}_1, \dots, \tilde{y}_m\}$, $n' := |Y'| = n + m$, $r' := r + 2Bm$, and $B' := 5B$. Then:
- **Bounds:** $n' \le 6r$, $r' \le (6B + 1)r$, and every variable in $\Psi'$ occurs at most $B'$ times (each $x_i$ occurs $2B$ times; each old $y_j$ occurs $\le B$ times; each $\tilde{y}_i$ occurs $d_i + 4B \le 5B$).
- **One universal variable per clause:** Every original clause now contains $0$ universal variables, and every added equality clause contains exactly $1$ universal variable $x_i$ and $2$ copies of $\tilde{y}_i$.
- **Exact `unsat` preservation:** For every $x \in \{0, 1\}^m$, $\mathrm{unsat}_{\Psi'}(x) = \mathrm{unsat}_\Psi(x)$! Indeed, setting $\tilde{y}_i := x_i$ satisfies all $2Bm$ equality clauses and reproduces $\Psi(x, y)$, giving $\mathrm{unsat}_{\Psi'}(x) \le \mathrm{unsat}_\Psi(x)$. Conversely, given any $(\tilde{y}, y)$, flipping each disagreeing $\tilde{y}_i$ to $x_i$ satisfies $B$ previously falsified equality clauses and can break at most $d_i \le B$ original clauses, so $\mathrm{unsat}_{\Psi'}(x) \ge \mathrm{unsat}_\Psi(x)$. In particular:
  - **YES:** $\forall x \in \{0, 1\}^m,\; \mathrm{unsat}_{\Psi'}(x) = 0$.
  - **NO:** $\exists x^* \in \{0, 1\}^m,\; \mathrm{unsat}_{\Psi'}(x^*) \ge \varepsilon r$.

### 3.2 Base Vertex-Cover Template $U$ (from `phcom-sp3-maxmin-vc`)

Apply the exact bounded-degree `MAXMIN VERTEX COVER` template construction of `phcom-sp3-maxmin-vc` to $\Psi'(X, Y')$ with $M' := B' + 1 = 5B + 1$ and $K := n' M' + 2r'$. Let $r_{\mathrm{ex}}'$ and $r_{\mathrm{un}}'$ denote the numbers of existential and universal clause slots in $\Psi'$ (so $r_{\mathrm{ex}}' + r_{\mathrm{un}}' = 3r'$). Recall:
- Template graph $U = F \sqcup \bigsqcup_{i=1}^m (U_{i, 0} \sqcup U_{i, 1})$, where for every $x \in \{0, 1\}^m$, the induced graph $G_x' := U[F \cup \bigcup_{i=1}^m U_{i, x_i}]$ satisfies
  $$\tau(G_x') \;=\; K + \mathrm{unsat}_{\Psi'}(x).$$
- Specifically, $F$ consists of: (i) for each $y_j \in Y'$, two disjoint sets $P_j, N_j$ of size $M'$ forming a complete bipartite graph $K_{M', M'}$ ($n' (M')^2$ fixed edges), and (ii) for each existential slot $u_{\ell, s}$ (say on literal $y_j$ or $\neg y_j$), a fixed vertex $u_{\ell, s} \in F$ joined to all $M'$ vertices of $N_j$ or $P_j$ respectively ($r_{\mathrm{ex}}' M'$ fixed edges).
- For each universal slot $q \in [r_{\mathrm{un}}']$ (say slot $(\ell, s)$ on variable $x_i$, falsified when $x_i = b_q^* \in \{0, 1\}$): $U_{i, b}$ contains slot vertex $u_{\ell, s}^{(b)}$ for each $b \in \{0, 1\}$, and $U_{i, b_q^*}$ additionally contains a leaf vertex $z_q$ joined by one edge to $u_{\ell, s}^{(b_q^*)}$ (the $r_{\mathrm{un}}'$ leaf edges).
- For each clause $C_\ell$ ($\ell \in [r']$), there is a clause triangle on the 3 slots ($3r'$ triangle edges per choice of $x$). Because $\Psi'$ has at most one universal variable $x_i$ per clause, each triangle edge is either fixed (between two existential slots in $F$), mixed (between one existential slot in $F$ and one universal slot $u_{\ell, s'}$, instantiated once in $U_{i, 0}$ and once in $U_{i, 1}$), or between two universal slots on the *same* $x_i$ (instantiated once in $U_{i, 0}$ and once in $U_{i, 1}$). No edge ever connects $U_{i, b}$ to $U_{i', b'}$ for $i \neq i'$.
- Every vertex of $G_x'$ has degree $\ge 1$: each $p_{j,a}, q_{j,a}$ has degree $\ge M' \ge 6$; each existential slot $u_{\ell, s} \in F$ has $M' \ge 6$ **fixed** edges (plus $2$ triangle edges, at least $0$ of which are mixed); each universal slot $u_{\ell, s}^{(b)}$ has $2$ triangle edges (if $b \neq b_q^*$) or $2$ triangle edges plus $1$ leaf edge (if $b = b_q^*$); each surviving leaf $z_q$ has degree $1$.
- For every $x \in \{0, 1\}^m$, $|E(G_x')| = |E_{\mathrm{base}}| + |Z_x|$, where $|E_{\mathrm{base}}| := n' (M')^2 + r_{\mathrm{ex}}' M' + 3r'$ (counting all non-leaf edges) and $|Z_x| \in [0, r_{\mathrm{un}}']$ is the number of universal slots falsified by $x$.

### 3.3 Construction of the Base Partitioned Template $(H^{(0)}, e_0)$

We construct a simple undirected graph $H^{(0)}$ partitioned into a fixed vertex set $F^{(0)}$ and universal vertex sets $U_{i, b}^{(0)}$ ($i \in [m], b \in \{0, 1\}$); for any $x \in \{0, 1\}^m$, write $H_x^{(0)} := H^{(0)}\bigl[F^{(0)} \cup \bigcup_{i=1}^m U_{i, x_i}^{(0)}\bigr]$.

1. **Selectors, anchor edge $e_0$, and exact-length pad chain:**
   Create $K$ selector vertices $s_1, s_2, \dots, s_K \in F^{(0)}$ (note $K = n'M' + 2r' \ge 2$ since $r' \ge 1$), plus six fixed vertices $s_0, h_0', p_1, p_2, p_3, p_4 \in F^{(0)}$. Add the **anchor edge $e_0 := \{s_0, s_1\}$** and the fixed path $s_0\text{-}h_0'\text{-}p_1\text{-}p_2\text{-}p_3\text{-}p_4$ (setting $f_0 := \{s_0, h_0'\}$ and $w_0 := h_0' \in F^{(0)}$).
   - If $r_{\mathrm{un}}' = 0$: add one fixed vertex $s_1^{\mathrm{out}} \in F^{(0)}$ joined to $p_4$.
   - If $r_{\mathrm{un}}' \ge 1$: fix an ordering $1, \dots, r_{\mathrm{un}}'$ of all universal slots in $\Psi'$, introduce fixed hubs $h_0, h_1, \dots, h_{r_{\mathrm{un}}'} \in F^{(0)}$ with $h_0 := p_4$ and $s_1^{\mathrm{out}} := h_{r_{\mathrm{un}}'}$, and for each universal slot $q \in [r_{\mathrm{un}}']$ (on variable $x_i$, falsifying bit $b_q^*$):
     - in $U_{i, 1 - b_q^*}^{(0)}$: add a $13$-internal-vertex path $P_q^{\mathrm{pad}}$ connecting $h_{q-1}$ to $h_q$ (all $13$ internal vertices have degree $2$);
     - in $U_{i, b_q^*}^{(0)}$: add a single degree-$2$ vertex $r_q$ connecting $h_{q-1}$ to $h_q$ (forming $h_{q-1}\text{-}r_q\text{-}h_q$; together with the $12$-vertex leaf widget for $z_q$, this branch also contributes $1 + 12 = 13$ vertices).
   Let $\mathcal{S} := \{s_1, s_1^{\mathrm{out}}, s_2, \dots, s_K\} \subseteq F^{(0)}$ denote the selector ports.

2. **Vertex-cover widgets:**
   For every edge $e = \{u, v\}$ in the template $U$:
   - if both $u, v \in F$ (a fixed edge), create a 12-vertex widget $W_e$ with all $12$ vertices in $F^{(0)}$;
   - if $u \in F$ and $v = u_{\ell, s'}^{(b)} \in U_{i, b}$ (one branch of a mixed triangle edge), create a 12-vertex widget $W_{e^{(b)}}$ with all $12$ vertices in $U_{i, b}^{(0)}$;
   - if both $u, v \in U_{i, b}$ (either a leaf edge $\{u_{\ell, s}^{(b_q^*)}, z_q\}$ or a triangle edge between two universal slots on the same $x_i$), create a 12-vertex widget $W_e$ with all $12$ vertices in $U_{i, b}^{(0)}$.

   Thus every 12-vertex widget lies wholly inside $F^{(0)}$ or wholly inside a single $U_{i, b}^{(0)}$, and no edge connects $U_{i, b}^{(0)}$ to $U_{i', b'}^{(0)}$ for $i \neq i'$.

3. **Chaining widgets along each vertex & attaching selector ports:**
   - **Fixed vertices $v \in F$:** Every $v \in F$ has at least $M' \ge 6$ fixed incident edges and at most $2$ mixed incident edges (each mixed template edge $e_t$ on clause $C_\ell$ with universal variable $x_i$ corresponds to a pair of mutually exclusive widgets $W_{e_t^{(0)}} \subseteq U_{i, 0}^{(0)}$ and $W_{e_t^{(1)}} \subseteq U_{i, 1}^{(0)}$). Group $v$'s incident widgets into a linear sequence of blocks $B_1, \dots, B_d$ ($d \ge M' \ge 6$), where each fixed widget forms a singleton block $\{W_{e_t}\}$ and each mixed template edge forms a 2-widget twin block $\{W_{e_t^{(0)}}, W_{e_t^{(1)}}\}$, **ordering the blocks so that $B_1$ and $B_d$ are fixed singleton blocks** (always possible since $v$ has at least $M' \ge 6$ fixed edges). For every $1 \le t \le d - 1$, add an edge between $(v, W, 6)$ and $(v, W', 1)$ for all $W \in B_t$ and $W' \in B_{t+1}$. Connect the unique first terminal $(v, e_1, 1) \in F^{(0)}$ and unique last terminal $(v, e_d, 6) \in F^{(0)}$ to every selector port in $\mathcal{S}$. *(For any $x \in \{0, 1\}^m$, exactly one widget survives in every block $B_t$, yielding a single simple linear chain of $d$ widgets in $H_x^{(0)}$ with endpoints $(v, e_1, 1)$ and $(v, e_d, 6)$!)*
   - **Universal slot vertices $u_{\ell, s}^{(b)} \in U_{i, b}$:** All $d \in \{2, 3\}$ incident widgets of $u_{\ell, s}^{(b)}$ (its $2$ triangle edges, plus its $1$ leaf edge if $b = b_q^*$) lie wholly inside $U_{i, b}^{(0)}$. Order them arbitrarily as $e_1, \dots, e_d$, add chaining edges $\{(u_{\ell, s}^{(b)}, e_t, 6), (u_{\ell, s}^{(b)}, e_{t+1}, 1)\}$ for $1 \le t \le d - 1$, and connect $(u_{\ell, s}^{(b)}, e_1, 1)$ and $(u_{\ell, s}^{(b)}, e_d, 6)$ to every selector port in $\mathcal{S}$.
   - **Leaf vertices $z_q \in U_{i, b_q^*}$:** Each leaf $z_q$ has a unique incident leaf widget $W_{e_1} \subseteq U_{i, b_q^*}^{(0)}$ ($d = 1$); connect both $(z_q, e_1, 1)$ and $(z_q, e_1, 6)$ to every selector port in $\mathcal{S}$.

   **Simplicity check:** Widget vertices are pairwise disjoint; each chaining edge connects a `6`-terminal of block $B_t$ to a `1`-terminal of block $B_{t+1}$ (distinct vertices, distinct pairs); selector edges connect $\mathcal{S}$ to first `1`-terminals and last `6`-terminals (always distinct vertices since $d \ge 1$ and $(v, e, 1) \neq (v, e, 6)$ inside any widget); and $s_1, s_1^{\mathrm{out}}$ are joined only via the pad path of length $\ge 6$. Hence $H^{(0)}$ is simple and undirected, and $\deg_{H^{(0)}}(s_0) = 2$ with incident edges $e_0 = \{s_0, s_1\}$ and $f_0 = \{s_0, h_0'\}$.

### 3.4 Exact Constant Order $L_0$ and Explicit Parameter Bounds

Let $h_{\mathrm{cnt}} := \max(1, r_{\mathrm{un}}')$. For every $x \in \{0, 1\}^m$, the vertex count of $H_x^{(0)}$ is
$$|V(H_x^{(0)})| \;=\; \underbrace{(K + 1) + (h_{\mathrm{cnt}} + 5)}_{\mathcal{S},\, s_0,\, h_0',\, p_1..p_4,\, h_1..h_{h_{\mathrm{cnt}}-1}} \;+\; \underbrace{12\, |E_{\mathrm{base}}|}_{\text{non-leaf widgets}} \;+\; \underbrace{13\, r_{\mathrm{un}}'}_{\text{leaf widget+bypass OR 13-vert pad}} \;=:\; L_0,$$
strictly independent of $x$! (When $r_{\mathrm{un}}' \ge 1$, $h_{r_{\mathrm{un}}'} = s_1^{\mathrm{out}}$ is counted in $K + 1$; when $r_{\mathrm{un}}' = 0$, $h_1 = s_1^{\mathrm{out}}$ is counted in $K + 1$.)

Using $B' = 5B$, $M' = 5B + 1$, $n' \le 6r$, $r' \le (6B + 1)r$, $r_{\mathrm{ex}}' \le 3r'$, and $r_{\mathrm{un}}' \le 3r' \le 3(6B + 1)r$ (with $B \ge 1, r \ge 1$):
- $K = n'M' + 2r' \le 6r(5B + 1) + 2(6B + 1)r = (42B + 8)r$;
- $|E_{\mathrm{base}}| = n'(M')^2 + r_{\mathrm{ex}}'M' + 3r' \le 6r(5B+1)^2 + 3(6B+1)r(5B+1) + 3(6B+1)r = (240B^2 + 111B + 12)r \le 363 B^2 r$;
- $h_{\mathrm{cnt}} + 5 \le r_{\mathrm{un}}' + 6 \le 3(6B + 1)r + 6 = (18B + 3)r + 6$;
- $L_0 \le \bigl((42B + 8)r + 1\bigr) + \bigl((18B + 3)r + 6\bigr) + 12(363 B^2 r) + 39(6B + 1)r$
  $= (4356 B^2 + 294 B + 50)r + 7 \le (4356 B^2 + 294 B + 57)r \le 4707 B^2 r \le 5000 B^2 r$.

Set $C_0 := 5000 B^2$, $\delta := \frac{\varepsilon}{2 C_0} \in (0, 10^{-4})$, and $U_0 := \lfloor (1 - \delta) L_0 \rfloor$. Since $r' \ge 1$, every clause has $3$ literals, so either $r_{\mathrm{ex}}' \ge 1$ (forcing $n' \ge 1, M' \ge 6, K \ge 8, |E_{\mathrm{base}}| \ge 57, L_0 \ge 699$) or $r_{\mathrm{un}}' \ge 3$ (forcing $K \ge 2, |E_{\mathrm{base}}| \ge 3, L_0 \ge 86$). Thus $L_0 \ge 86$ and $\delta < 10^{-4}$ imply unconditionally for **every** $r \ge 1$:
$$L_0 \;>\; U_0 \;\ge\; 85 \;\ge\; 12.$$

**Lemma 2 (Base Constant-Gap Reduction).** *For every instance $\Psi$ of $\forall\exists\text{-3-SAT-}B[1-\varepsilon, 1]$ ($r \ge 1$), the template $(H^{(0)}, e_0)$ satisfies:*
1. *(YES)* *If $\mathrm{unsat}_\Psi(x) = 0$ for all $x$, then for every $x \in \{0, 1\}^m$, $H_x^{(0)}$ contains a Hamilton cycle of length $L_0$ traversing $e_0 = \{s_0, s_1\}$.*
2. *(NO)* *If there exists $x^* \in \{0, 1\}^m$ with $\mathrm{unsat}_\Psi(x^*) \ge \varepsilon r$, then every simple cycle in $H_{x^*}^{(0)}$ has length at most $U_0 \le (1 - \delta) L_0$.*
3. *(Anchor property)* *$\deg_{H^{(0)}}(s_0) = 2$, with incident edges $e_0 = \{s_0, s_1\}$ and $f_0 = \{s_0, w_0\}$ ($s_0, s_1, w_0 \in F^{(0)}$).*

*Proof.*
- **(1) YES:** Fix any $x \in \{0, 1\}^m$. Since $\tau(G_x') = K + \mathrm{unsat}_{\Psi'}(x) = K$, let $C = \{v_1, \dots, v_K\} \subseteq V(G_x')$ be a vertex cover of $G_x'$ of size $K$. For every surviving edge $e = \{u, v\} \in E(G_x')$, at least one endpoint lies in $C$: traverse $W_e$ via clean configuration (3) (2-path) if both $u, v \in C$, via clean configuration (1) ($a_1 \leadsto a_6$) if only $u \in C$, or via clean configuration (2) ($b_1 \leadsto b_6$) if only $v \in C$. Every widget $W_e$ is visited on all $12$ vertices; since every vertex $v_t \in C$ has $\ge 1$ surviving incident edge and its surviving widgets are chained linearly, this turns each $v_t \in C$ into a single simple path $\mathrm{chain}(v_t)$ from its first terminal to its last terminal, mutually vertex-disjoint across $t = 1, \dots, K$. Splicing these $K$ paths with the selectors and the complete pad chain yields the Hamilton cycle
  $$s_1 \xrightarrow{e_0} s_0 \xrightarrow{f_0} h_0' \to p_1\text{-}p_2\text{-}p_3\text{-}p_4 \to h_1 \to \cdots \to s_1^{\mathrm{out}} \to \mathrm{chain}(v_1) \to s_2 \to \cdots \to s_K \to \mathrm{chain}(v_K) \to s_1$$
  of exact length $L_0$ containing $e_0$.
- **(2) NO:** Fix $x^*$ with $\tau(G_{x^*}') = K + \mathrm{unsat}_{\Psi'}(x^*) \ge K + \varepsilon r$, and let $\Gamma$ be any simple cycle in $H_{x^*}^{(0)}$.
  - If $\Gamma$ lies wholly inside a single widget $W_e$, then $|\Gamma| \le 12 \le U_0$.
  - Otherwise, fix an arbitrary orientation of $\Gamma$. Define $U_{\mathrm{start}} \subseteq V(G_{x^*}')$ to be the set of vertices $v$ whose chain receives a directed edge of $\Gamma$ directly from a selector port in $\mathcal{S} = \{s_1, s_1^{\mathrm{out}}, s_2, \dots, s_K\}$. Every internal vertex of the pad path $s_1\text{-}s_0\text{-}h_0'\text{-}p_1\text{-}p_2\text{-}p_3\text{-}p_4\text{-}\cdots\text{-}s_1^{\mathrm{out}}$ has exact degree $2$ in $H_{x^*}^{(0)}$ (in particular, each hub $h_{q-1}$ has one edge from the previous hub/pad and one surviving edge to either $P_q^{\mathrm{pad}}$ or $r_q$, so degree $2$). Thus either $\Gamma$ traverses the entire pad path (in which case $\{s_1, s_1^{\mathrm{out}}\}$ together act as one unit sending at most $1$ outgoing edge into the vertex chains, giving $s_{\mathrm{skip}} := 0$ and $|U_{\mathrm{start}}| \le K$), or $\Gamma$ omits all $6$ fixed vertices $\{s_0, h_0', p_1, p_2, p_3, p_4\}$ (giving $s_{\mathrm{skip}} := 1$, pad-vertex deficit $d_{\mathrm{pad}} \ge 6$, and $|U_{\mathrm{start}}| \le K + 1$). Note that $s_{\mathrm{skip}} \le 2 d_{\mathrm{pad}}$ in both cases!
  - Let $C_{\mathrm{bad}} \subseteq V(G_{x^*}')$ be formed as follows: for each surviving edge $e = \{u, v\} \in E(G_{x^*}')$ whose widget $W_e$ is **bad**, add $\mathrm{sides}(W_e)$ to $C_{\mathrm{bad}}$ (if $V(\Gamma) \cap V(W_e) = \emptyset$, add one arbitrary endpoint of $e$ to $C_{\mathrm{bad}}$). By Lemma 1,
    $$|C_{\mathrm{bad}}| \;\le\; \sum_{W_e \text{ bad}} \max\bigl(1, |\mathrm{sides}(W_e)|\bigr) \;\le\; 2 \sum_{W_e \text{ bad}} d(W_e).$$
  - We claim $C := U_{\mathrm{start}} \cup C_{\mathrm{bad}}$ is a vertex cover of $G_{x^*}'$. Consider any surviving edge $e = \{u, v\} \in E(G_{x^*}')$. If $W_e$ is bad, then $C_{\mathrm{bad}}$ contains at least one endpoint of $e$. If $W_e$ is clean, then $\Gamma \cap W_e$ contains a spanning directed path between the two terminals of some endpoint $w \in \{u, v\}$'s side (and if it is clean (1) or (2), uses no external edges at the other side's terminals). Trace $\Gamma$ backward from that path's entry terminal along $w$'s linear chain of widgets. Each clean widget encountered strictly moves one step backward along $w$'s linear widget order and exits back along $w$'s chain (never crossing to another vertex's chain or using a selector port internally). Since $w$'s chain is finite, this backward walk must exit $w$'s chain either via a directed edge directly from a selector port in $\mathcal{S}$ (so $w \in U_{\mathrm{start}}$) or via a bad widget $W_{e'}$ containing a terminal of $w$ (so $w \in \mathrm{sides}(W_{e'}) \subseteq C_{\mathrm{bad}}$). Hence $w \in C$.
  - Since the pad-chain vertices and all surviving widget vertex sets $V(W_e)$ are pairwise disjoint (and $\mathcal{S}$ consists of fixed vertices counted in $L_0$),
    $$K + \varepsilon r \;\le\; \tau(G_{x^*}') \;\le\; |C| \;\le\; K + s_{\mathrm{skip}} + 2\sum_e d(W_e) \;\le\; K + 2\Bigl(d_{\mathrm{pad}} + \sum_e d(W_e)\Bigr) \;\le\; K + 2(L_0 - |\Gamma|).$$
    Rearranging gives $|\Gamma| \le L_0 - \frac{\varepsilon r}{2} = \bigl(1 - \frac{\varepsilon r}{2 L_0}\bigr) L_0 \le \bigl(1 - \frac{\varepsilon}{2 C_0}\bigr) L_0 = (1 - \delta) L_0$, and since $|\Gamma|$ is an integer, $|\Gamma| \le \lfloor (1 - \delta) L_0 \rfloor = U_0$.
- **(3) Anchor:** Immediate from Step 1 of Section 3.3. $\square$

---

## 4. Step 3: Exact Degree-$2$-Anchored Edge-Replacement Booster

Given any constant $c > 1$, set the constant integer
$$k \;:=\; \max\!\left(1,\; \left\lceil \log_2 \frac{\ln c}{\ln(1 / (1 - \delta))} \right\rceil\right) \;\ge\; 1.$$

Define inductively a sequence of partitioned template graphs $(H^{(a)}, e_a)$ for $a = 0, 1, \dots, k$, where $e_a = \{s_0^{(a)}, s_1^{(a)}\}$ is an edge between two **fixed** vertices with $\deg_{H^{(a)}}(s_0^{(a)}) = 2$ (incident to $e_a$ and one other edge $f_a = \{s_0^{(a)}, w_a\}$, with $w_a$ fixed):
- **Base ($a = 0$):** $(H^{(0)}, e_0)$ from Lemma 2, with $s_0^{(0)} := s_0$, $s_1^{(0)} := s_1$, $w_0 := h_0'$, $L_0$, and $U_0 := \lfloor (1 - \delta) L_0 \rfloor$ (satisfying $L_0 > U_0 \ge 12$).
- **Step ($a \to a + 1$):** Construct $H^{(a+1)}$ by replacing **every** edge $e = \{u, v\} \in E(H^{(a)})$ with a fresh, internally vertex-disjoint copy $H_e^{(a)}$ of $H^{(a)} \setminus e_a$ (introducing a fresh copy of $H^{(a)}$'s universal index set $I_{\mathrm{univ}}^{(a)}$ for the internal universal vertices of $H_e^{(a)}$), identifying the copy's two ports $s_0^{(a)}, s_1^{(a)}$ with $u, v$ under the **orientation rule**:
  - **On both edges incident to outer $s_0^{(a)}$** (namely $e_a = \{s_0^{(a)}, s_1^{(a)}\}$ and $f_a = \{s_0^{(a)}, w_a\}$): the inner copy's $s_0^{(a)}$ **must** be identified with outer $s_0^{(a)}$, and the inner copy's $s_1^{(a)}$ **must** be identified with the other endpoint ($s_1^{(a)}$ for $e_a$, and $w_a$ for $f_a$).
  - **On every edge $e = \{u, v\}$ not incident to outer $s_0^{(a)}$:** either orientation works (e.g., identify inner $s_0^{(a)}$ with $u$ and inner $s_1^{(a)}$ with $v$).
  *(Orientation is critical: in $H^{(0)}$, $\deg_{H^{(0)} \setminus e_0}(s_0^{(0)}) = 1$ whereas $\deg_{H^{(0)} \setminus e_0}(s_1^{(0)}) = \Theta(Br) \gg 1$, so reversing $e_a$ or $f_a$ would destroy the degree-$2$ invariant below!)*
  - **Simplicity:** $H^{(a)} \setminus e_a$ has no edge between $s_0^{(a)}$ and $s_1^{(a)}$, and copies are internally vertex-disjoint, so $H^{(a+1)}$ is simple and undirected.
  - **New anchor edge $e_{a+1}$:** Inside $H_{e_a}^{(a)}$, by the orientation rule, outer $s_0^{(a)}$ is identified with inner $s_0^{(a)}$, which has degree $1$ in $H^{(a)} \setminus e_a$ with unique incident edge the inner copy of $f_a = \{s_0^{(a)}, w_a\}$. Denote that inner copy of $w_a$ by $w_a^{\mathrm{in}}$, set $e_{a+1} := \{s_0^{(a)}, w_a^{\mathrm{in}}\}$, $s_0^{(a+1)} := s_0^{(a)}$, $s_1^{(a+1)} := w_a^{\mathrm{in}}$.
  - **Degree-$2$ invariant:** Outer $s_0^{(a)}$ belongs to exactly two edges of $H^{(a)}$ ($e_a$ and $f_a$). By the orientation rule, in *both* $H_{e_a}^{(a)}$ and $H_{f_a}^{(a)}$ it is identified with inner $s_0^{(a)}$, which has degree $1$ in $H^{(a)} \setminus e_a$. Thus $\deg_{H^{(a+1)}}(s_0^{(a+1)}) = 1 + 1 = 2$, with incident edges $e_{a+1} = \{s_0^{(a)}, w_a^{\mathrm{in}}\}$ and $f_{a+1} := \{s_0^{(a)}, w_a'\}$ (where $w_a'$ is the copy of $w_a$ inside $H_{f_a}^{(a)}$, distinct from $w_a^{\mathrm{in}}$).
  - **Fixedness:** $s_0^{(a+1)} = s_0^{(a)}$, $s_1^{(a+1)} = w_a^{\mathrm{in}}$, and $w_{a+1} = w_a'$ are all fixed (since $s_0^{(a)}$ and $w_a$ are fixed by induction).
- **Final step:** Apply twin duplication (as in `phcom-sp3-maxmin-vc` §2 Step 4) to all fixed vertices of $H^{(k)}$ to obtain a simple undirected graph $G$ with strict uniform bipartition $(V_{i, b})_{i \in I, b \in \{0, 1\}}$ ($|V_{i, b}| \ge 1$) such that $G[t] \cong H^{(k)}[t|_{I_{\mathrm{univ}}^{(k)}}]$ for every $t : I \to \{0, 1\}$.

Define $L_{a+1} := L_a(L_a - 1)$ and $U_{a+1} := U_a(U_a - 1)$.

**Lemma 3 (Inductive Gap Amplification).** *For every $a \in \{0, 1, \dots, k\}$:*
1. *(YES)* *If $\Psi$ is a `YES` instance, then for every choice assignment $t$ on $H^{(a)}$, the induced graph $H^{(a)}[t]$ contains a simple cycle of length at least $L_a$ traversing $e_a$.*
2. *(NO)* *If $\Psi$ is a `NO` instance (witnessed by $x^*$), then choosing $x^*$ on every copy yields an assignment $t^*$ on $H^{(a)}$ such that every simple cycle in $H^{(a)}[t^*]$ has length at most $U_a$.*
3. *(Strict Ratio)* *$L_a / U_a \ge (L_0 / U_0)^{2^a}$, and for all $a \ge 1$ the inequality is strict: $L_a / U_a > (L_0 / U_0)^{2^a}$.*

*Proof.* By induction on $a$. Base case $a = 0$ is Lemma 2 (with $L_0 > U_0 \ge 12$). For the inductive step $a \to a + 1$:
- **(1) YES:** Fix any assignment $t$ on $H^{(a+1)}$, restricting to $t_{\mathrm{out}}$ on the outer vertices and $t_e$ on the internal vertices of each copy $H_e^{(a)}$. By induction, $H^{(a)}[t_{\mathrm{out}}]$ has a simple cycle $C$ of length $\ell \ge L_a$ containing $e_a$. For every edge $e = \{u, v\} \in C$, both $u, v$ survive in $H^{(a)}[t_{\mathrm{out}}]$, so $H_e^{(a)}[t_e]$ is isomorphic to $H^{(a)}[t_e] \setminus e_a$; by induction, $H^{(a)}[t_e]$ has a simple cycle of length $\ge L_a$ containing $e_a$, so deleting $e_a$ yields a simple $u$-$v$ path $\pi_e$ in $H_e^{(a)}[t_e]$ of length at least $L_a - 1$ edges. For $e = e_a$, by the orientation rule, outer $s_0^{(a)}$ is identified with inner $s_0^{(a)}$, which has degree $1$ in $H_{e_a}^{(a)}[t_{e_a}]$ (since $w_a^{\mathrm{in}}$ is fixed and survives) with unique incident edge $e_{a+1}$; hence $\pi_{e_a}$ necessarily contains $e_{a+1}$. Because the copies are internally vertex-disjoint and $C$ is simple, concatenating $\{\pi_e : e \in C\}$ yields a simple cycle in $H^{(a+1)}[t]$ containing $e_{a+1}$ of length $\ge \ell(L_a - 1) \ge L_a(L_a - 1) = L_{a+1}$.
- **(2) NO:** Set $t^*$ to choose $x^*$ on the outer copy and on every inner copy $H_e^{(a)}$. Let $\Gamma$ be any simple cycle in $H^{(a+1)}[t^*]$.
  - *Case A:* $\Gamma$ lies wholly inside a single copy $H_e^{(a)}[t^*]$ (which is a subgraph of $H^{(a)}[t^*] \setminus e_a$). By induction, $|\Gamma| \le U_a \le U_a(U_a - 1) = U_{a+1}$ (since $U_a \ge 12$).
  - *Case B:* $\Gamma$ visits edges of at least two copies. Because each copy $H_e^{(a)}[t^*]$ meets the rest of $H^{(a+1)}[t^*]$ solely at the two endpoints $\{u, v\}$ of $e$, no copy with a deleted endpoint can participate in Case B (the surviving endpoint would be a cut vertex). Hence $\Gamma$ decomposes into maximal subpaths $\pi_{e_1}, \dots, \pi_{e_q}$ through distinct copies $H_{e_1}^{(a)}, \dots, H_{e_q}^{(a)}$ such that (i) $e_1, \dots, e_q$ forms a simple cycle in $H^{(a)}[t^*]$ (so $q \le U_a$ by induction), and (ii) each $\pi_{e_r}$ is a simple path between the two ports of $H_{e_r}^{(a)}[t^*]$ (isomorphic, up to reversal, to a simple $s_0^{(a)}$-$s_1^{(a)}$ path in $H^{(a)}[t^*] \setminus e_a$). Closing $\pi_{e_r}$ with $e_a$ yields a simple cycle in $H^{(a)}[t^*]$, so $|\pi_{e_r}| + 1 \le U_a$, i.e., $|\pi_{e_r}| \le U_a - 1$. Therefore $|\Gamma| = \sum_{r=1}^q |\pi_{e_r}| \le q(U_a - 1) \le U_a(U_a - 1) = U_{a+1}$.
- **(3) Strict Ratio:** For every $a \ge 0$, we have $L_a > U_a \ge 12$ (since $L_0 > U_0 \ge 12$ and $L_a > U_a \ge 12 \implies L_{a+1} = L_a(L_a - 1) > U_a(U_a - 1) = U_{a+1} \ge 132 \ge 12$). Therefore $U_a(L_a - 1) - L_a(U_a - 1) = L_a - U_a > 0$, giving the strict inequality $\frac{L_a - 1}{U_a - 1} > \frac{L_a}{U_a}$, and hence
  $$\frac{L_{a+1}}{U_{a+1}} \;=\; \frac{L_a}{U_a} \cdot \frac{L_a - 1}{U_a - 1} \;>\; \left(\frac{L_a}{U_a}\right)^2 \;\ge\; \left(\frac{L_0}{U_0}\right)^{2^{a+1}}. \qquad \square$$

---

## 5. Proof of Theorem 1

For any fixed constant $c > 1$, let $k := \max\!\bigl(1,\, \lceil \log_2(\ln c / \ln(1/(1 - \delta))) \rceil\bigr) = O_c(1)$.
1. **Polynomial time:** $|E(H^{(a+1)})| = |E(H^{(a)})|(|E(H^{(a)})| - 1) \le |E(H^{(a)})|^2$, so $|E(H^{(k)})| \le |E(H^{(0)})|^{2^k}$ and $|V(G)| \le 2|V(H^{(k)})| \le 2|V(H^{(0)})|\cdot |E(H^{(0)})|^{2^k} = \mathrm{poly}(r)$ (since $2^k = O_c(1)$ depends only on $c, B, \varepsilon$).
2. **Strict gap:** Since $k \ge 1$, Lemma 3 yields $\mathrm{OPT}(G, \mathcal{V}) \ge L_k$ on `YES` instances and $\mathrm{OPT}(G, \mathcal{V}) \le U_k$ on `NO` instances, with
   $$\frac{L_k}{U_k} \;>\; \left(\frac{L_0}{U_0}\right)^{2^k} \;\ge\; \left(\frac{1}{1 - \delta}\right)^{2^k} \;\ge\; c.$$
3. **Conclusion:** Any polynomial-time $c$-approximation algorithm for `MINMAX CIRCUIT` (under either $\mathrm{OPT}/c \le A \le \mathrm{OPT}$ or $\mathrm{OPT} \le A \le c\cdot\mathrm{OPT}$) distinguishes `YES` from `NO` instances of $\forall\exists\text{-3-SAT-}B[1-\varepsilon, 1]$, proving $\mathsf{\Pi_2^p}$-hardness. Membership of the promise problem in $\mathsf{\Pi_2^p}$ is immediate. $\square$

---

## 6. References

1. K.-I. Ko and C.-L. Lin, *"On the complexity of min-max optimization problems and their approximation,"* in *Minimax and Applications* (D.-Z. Du and P. M. Pardalos, eds.), Kluwer Academic Publishers, 1995, pp. 219–239.
2. I. Haviv, O. Regev, and A. Ta-Shma, *"On the hardness of satisfiability with bounded occurrences in the polynomial-time hierarchy,"* *Theory of Computing* 3(3):45–60, 2007 (`DOI:10.4086/toc.2007.v003a003`, `arXiv:1806.04080`, Theorem 1.1 / `thm:gapEthreesatB`).
3. T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein, *Introduction to Algorithms*, Theorem 34.13 (12-vertex vertex-cover-to-Hamiltonian-cycle widget).
4. M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium,"* *ACM SIGACT News* 33(3):32–49, 2002 (updated Oct 5, 2008), Problem `[*GT3] MINMAX CIRCUIT` (p. 10).
