# Proof — Complete Settlement of Both Open Problems in Mezzini (JGAA 2007)

Source: Mauro Mezzini, *"Finding a Nonempty Algebraic Subset of an Edge Set in Linear Time"*, *Journal of Graph Algorithms and Applications* (JGAA) **11**(1):239–257, 2007 (`doi:10.7155/jgaa.00144`, `Zbl 1161.68687`, §6 p. 255).

> **Disclaimer:** The proofs and verification scripts in this dossier are **not externally peer-reviewed and not formalized in Lean 4**.

---

## Setup (Mezzini 2007, §§1–2)

Let $G = (V, E)$ be a finite undirected graph without parallel edges, where loops $e = \{v\}$ are permitted. A non-loop edge $e = \{u, v\}$ ($u \ne v$) is called a **link**, written $uv$. The binary $|V| \times |E|$ node–edge incidence matrix $M$ has entry $m_{v,e} = 1$ iff $v \in e$ (so a loop $\{v\}$ has a single $1$ in row $v$, and a link $uv$ has $1$s in rows $u$ and $v$). A subset $A \subseteq E$ is **algebraic** (in $G$) if there exists a real vector $c \in \mathbb{R}^V$ such that:
- $c_v = \mathbf{1}_{\{v\} \in A}$ for every loop $\{v\} \in E$, and
- $c_u + c_v = \mathbf{1}_{uv \in A}$ for every link $uv \in E$.

Because $M$ is block-diagonal across connected components of $G$, a subset $A \subseteq E$ is algebraic in $G$ iff $A \cap E(C)$ is algebraic in $C$ for every connected component $C$ of $G$ (isolated vertices with $E(C) = \emptyset$ impose no constraint).

---

## Part 1 — Open Problem 1: Algebraic Superset When $G$ Contains Loops

**Problem (§6, p. 255):** Given a graph $G = (V, E)$ (loops allowed, no parallel edges) and $F \subseteq E$, decide whether there exists an algebraic subset $B \subseteq E$ containing $F$ (and construct $B$ if so). Section 6 explicitly discusses finding a *proper* algebraic subset $B \subsetneq E$ containing $F$ ($F \subseteq B \subsetneq E$). We solve **all four** variants in strongly polynomial time (for arbitrary $F \subseteq E$, including $F = \emptyset$ and $F = E$):
- **(1a) Proper:** $F \subseteq B \subsetneq E$ in $O(|V| + |E|^2)$ time;
- **(1b) Non-strict:** $F \subseteq B \subseteq E$ in $O(|V| + |E|)$ time;
- **(1c) Strict non-proper:** $F \subsetneq B \subseteq E$ in $O(|V| + |E|^2)$ time;
- **(1d) Strict proper:** $F \subsetneq B \subsetneq E$ in $O(|V| + |E|^3)$ time.

### Lemma 1.1 (Integrality on looped components)
Let $C = (V_C, E_C)$ be a connected graph containing at least one loop $\{w\} \in E_C$. If $B \subseteq E_C$ is algebraic with witness $c \in \mathbb{R}^{V_C}$, then $c \in \mathbb{Z}^{V_C}$.

*Proof.* Since $\{w\} \in E_C$, $c_w = \mathbf{1}_{\{w\} \in B} \in \{0, 1\} \subseteq \mathbb{Z}$. For any $v \in V_C$, choose a path $w = v_0, v_1, \dots, v_k = v$ in $C$. By induction on $j$, $c_{v_j} = \mathbf{1}_{v_{j-1}v_j \in B} - c_{v_{j-1}} \in \mathbb{Z}$. $\square$

*(Equivalently, this follows from Mezzini's eq. (2), p. 243.)*

### Lemma 1.2 (Domain reduction to $\{-1, 0, 1, 2\}$ and $\{0, 1\}$)
Define $\mathrm{sh}, \mathrm{sh}_2 : \mathbb{Z} \to \mathbb{Z}$ by
$$\mathrm{sh}(x) = \begin{cases} x - 1 & \text{if } x \ge 2, \\ x + 1 & \text{if } x \le -1, \\ x & \text{if } x \in \{0, 1\}, \end{cases}
\qquad
\mathrm{sh}_2(x) = \begin{cases} x - 1 & \text{if } x \ge 3, \\ x + 1 & \text{if } x \le -2, \\ x & \text{if } x \in \{-1, 0, 1, 2\}. \end{cases}$$

Let $C = (V_C, E_C)$ be connected with a loop, let $F_C \subseteq E_C$, and let $c \in \mathbb{Z}^{V_C}$ satisfy:
- (i) $c_v = 1$ for every loop $\{v\} \in F_C$, and $c_v \in \{0, 1\}$ for every loop $\{v\} \in E_C \setminus F_C$;
- (ii) $c_u + c_v = 1$ for every link $uv \in F_C$, and $c_u + c_v \in \{0, 1\}$ for every link $uv \in E_C \setminus F_C$.

Then:
1. Both $c' = \mathrm{sh}(c)$ and $c'' = \mathrm{sh}_2(c)$ (applied coordinatewise) still satisfy (i) and (ii). Moreover, every edge $e \in E_C$ with value $1$ under $c$ retains value $1$ under both $c'$ and $c''$.
2. If (i)–(ii) is feasible, there exists a feasible $c^* \in \{0, 1\}^{V_C}$.
3. If (i)–(ii) is feasible with some edge $e_0 \in E_C \setminus F_C$ having value $0$ under $c$, then there exists a feasible $c^* \in \{-1, 0, 1, 2\}^{V_C}$ preserving value $0$ on $e_0$ and preserving value $1$ on every edge $e_1 \in E_C$ that had value $1$ under $c$. Specifically:
   - if $e_0$ is a loop $\{v_0\}$ or a link $u_0 v_0$ with $c_{u_0} = c_{v_0} = 0$, we can take $c^* \in \{0, 1\}^{V_C}$;
   - if $e_0 = u_0 v_0$ is a link with $c_{u_0} \ne 0$, we can take $c^* \in \{-1, 0, 1, 2\}^{V_C}$ with $\{c^*_{u_0}, c^*_{v_0}\} = \{1, -1\}$.

*Proof.*
For (1), both maps fix $0$ and $1$, preserving (i) and every $1$-loop. For a link with $x + y = 1$ (without loss of generality $x \ge y$, so $x \ge 1$ and $y = 1 - x \le 0$):
- under $\mathrm{sh}$: $(1, 0) \mapsto (1, 0)$; for $x \ge 2$, $y \le -1$, so $(x, y) \mapsto (x - 1, y + 1)$, sum $1$.
- under $\mathrm{sh}_2$: $(1, 0) \mapsto (1, 0)$ and $(2, -1) \mapsto (2, -1)$; for $x \ge 3$, $y \le -2$, so $(x, y) \mapsto (x - 1, y + 1)$, sum $1$.

For a link with $x + y = 0$ (without loss of generality $x \ge y$, so $x \ge 0$ and $y = -x \le 0$):
- under $\mathrm{sh}$: $(0, 0) \mapsto (0, 0)$ (sum $0$); $(1, -1) \mapsto (1, 0)$ (sum $1 \in \{0, 1\}$); for $x \ge 2$, $y \le -2$, so $(x, y) \mapsto (x - 1, y + 1)$ (sum $0$).
- under $\mathrm{sh}_2$: $(0, 0) \mapsto (0, 0)$ (sum $0$); $(1, -1) \mapsto (1, -1)$ (sum $0$); $(2, -2) \mapsto (2, -1)$ (sum $1 \in \{0, 1\}$); for $x \ge 3$, $y \le -3$, so $(x, y) \mapsto (x - 1, y + 1)$ (sum $0$).

This proves (1). Moreover, the nonnegative integer potential $\Phi(c) = \sum_{v \in V_C} \max(0, c_v - 1, -c_v)$ strictly decreases under $\mathrm{sh}$ whenever $c \notin \{0, 1\}^{V_C}$, and $\Psi(c) = \sum_{v \in V_C} \max(0, c_v - 2, -1 - c_v)$ strictly decreases under $\mathrm{sh}_2$ whenever $c \notin \{-1, 0, 1, 2\}^{V_C}$.

For (2), iterate $\mathrm{sh}$ until $\Phi(c) = 0$.

For (3), if $e_0 = \{v_0\}$ (with $c_{v_0} = 0$) or $e_0 = u_0 v_0$ (with $c_{u_0} = c_{v_0} = 0$), $\mathrm{sh}$ keeps $e_0$ at $0$ at every step, so iterating $\mathrm{sh}$ until $\Phi(c) = 0$ gives $c^* \in \{0, 1\}^{V_C}$. Otherwise $e_0 = u_0 v_0$ has $c_{u_0} = -c_{v_0} \ne 0$; without loss of generality $c_{u_0} = a \ge 1$ and $c_{v_0} = -a$. Applying $\mathrm{sh}$ exactly $a - 1$ times keeps $e_0$ at $0$ at every step (since $a - j \ge 2$ for $0 \le j < a - 1$) and brings $(c_{u_0}, c_{v_0})$ to $(1, -1)$. Then iterating $\mathrm{sh}_2$ until $\Psi(c) = 0$ preserves $(c_{u_0}, c_{v_0}) = (1, -1)$ (so $e_0$ stays at $0$) and produces $c^* \in \{-1, 0, 1, 2\}^{V_C}$. By (1), every edge initially equal to $1$ retains value $1$ throughout. $\square$

### Lemma 1.3 (Exact 2-SAT encoding of $\{-1, 0, 1, 2\}$)
Introduce three Boolean variables $p_1(v), p_2(v), p_3(v)$ per vertex $v \in V_C$ with the monotonicity clauses
$$(\neg p_3(v) \vee p_2(v)) \wedge (\neg p_2(v) \vee p_1(v)).$$
This gives a bijection with $c_v \in \{-1, 0, 1, 2\}$ via $c_v = -1 + p_1(v) + p_2(v) + p_3(v)$, i.e., $p_k(v) = [c_v \ge k - 1]$ for $k \in \{1, 2, 3\}$:
`(-1) <-> (0,0,0)`, `(0) <-> (1,0,0)`, `(1) <-> (1,1,0)`, `(2) <-> (1,1,1)`.

Every vertex and edge constraint is equivalent to a conjunction of $1$- and $2$-clauses:
- $c_v = 1$ (loop in $F_C$): $p_2(v) \wedge \neg p_3(v)$.
- $c_v = 0$ (forced $0$-loop): $p_1(v) \wedge \neg p_2(v)$.
- $c_v \in \{0, 1\}$ (loop in $E_C \setminus F_C$, or domain restriction to $\{0, 1\}$): $p_1(v) \wedge \neg p_3(v)$.
- $c_v = -1$: $\neg p_1(v)$.
- $c_u + c_v \le 1$: $(\neg p_3(u) \vee \neg p_1(v)) \wedge (\neg p_2(u) \vee \neg p_2(v)) \wedge (\neg p_1(u) \vee \neg p_3(v))$.
- $c_u + c_v \ge 1$: $(p_3(u) \vee p_1(v)) \wedge (p_2(u) \vee p_2(v)) \wedge (p_1(u) \vee p_3(v))$.
- $c_u + c_v \ge 0$: $(p_1(u) \vee p_2(v)) \wedge (p_2(u) \vee p_1(v))$.
- $c_u + c_v = 1$ (link in $F_C$): $(c_u + c_v \le 1) \wedge (c_u + c_v \ge 1)$.
- $c_u + c_v \in \{0, 1\}$ (link in $E_C \setminus F_C$): $(c_u + c_v \le 1) \wedge (c_u + c_v \ge 0)$.

*Proof.* Direct inspection of the $4$ unary values and all $16$ pairs in $\{-1, 0, 1, 2\}^2$:
- $c_u + c_v \ge 2 \iff (c_u \ge 2 \wedge c_v \ge 0) \vee (c_u \ge 1 \wedge c_v \ge 1) \vee (c_u \ge 0 \wedge c_v \ge 2)$; negating yields the three clauses for $c_u + c_v \le 1$.
- $c_u + c_v \le 0 \iff (c_u \le 1 \wedge c_v \le -1) \vee (c_u \le 0 \wedge c_v \le 0) \vee (c_u \le -1 \wedge c_v \le 1)$; negating yields the three clauses for $c_u + c_v \ge 1$.
- $c_u + c_v \le -1 \iff (c_u \le -1 \wedge c_v \le 0) \vee (c_u \le 0 \wedge c_v \le -1)$ (since $c_u, c_v \ge -1$); negating yields the two clauses for $c_u + c_v \ge 0$. $\square$

### Theorem 1.4 (Polynomial-time algorithm for all variants of Open Problem 1)
Let $C_1, \dots, C_r$ be the connected components of $G$ with $E_i := E(C_i) \ne \emptyset$, and set $F_i := F \cap E_i$. Each 2-SAT instance on $C_i$ has $3|V(C_i)|$ variables and $O(|V(C_i)| + |E_i|)$ clauses, and is solved (with a satisfying assignment returned if feasible) in $O(|V(C_i)| + |E_i|) = O(|E_i|)$ time via Kosaraju's or Tarjan's strongly connected components algorithm (as $|V(C_i)| \le |E_i| + 1$ for connected $C_i$ with $E_i \ne \emptyset$).

1. **Component subroutines:**
   - *Non-strict ($F_i \subseteq B_i \subseteq E_i$):* If $C_i$ is loopless, always YES ($B_i = E_i$, via $c_v = 1/2$). If $C_i$ has a loop, by Lemmas 1.1, 1.2(2), and 1.3, solve the base 2-SAT with $c_v \in \{0, 1\}$ for all $v \in V(C_i)$. Time: $O(|E_i|)$.
   - *Proper ($F_i \subseteq B_i \subsetneq E_i$):* Return NO if $E_i \setminus F_i = \emptyset$. If $C_i$ is loopless, since $\chi_{E_i} = \sum_v \frac{1}{2} m_v$ lies in the row space of $M_{C_i}$, $B_i$ is algebraic with $F_i \subseteq B_i \subsetneq E_i$ iff $A_i = E_i \setminus B_i$ is a nonempty algebraic subset of $E_i \setminus F_i$; decide this via Mezzini's linear-time `FIND ALGEBRAIC SUBSET` (plus a linear-time spanning-tree check whether $E_i \setminus F_i$ itself is algebraic). If $C_i$ has a loop, by Lemmas 1.1, 1.2(3), and 1.3, iterate over each $e_0 \in E_i \setminus F_i$: if $e_0 = \{v_0\}$, force $c_{v_0} = 0$ with domain $\{0, 1\}$ (if $F_i$ forces $c_{v_0} = 1$, that branch is correctly UNSAT); if $e_0 = u_0 v_0$, try $(c_{u_0}, c_{v_0}) = (0, 0)$ with domain $\{0, 1\}$, $(1, -1)$ with domain $\{-1, 0, 1, 2\}$, and $(-1, 1)$ with domain $\{-1, 0, 1, 2\}$. Total at most $3|E_i|$ 2-SAT calls; time: $O(|E_i|^2)$.
   - *Strict non-proper ($F_i \subsetneq B_i \subseteq E_i$):* Return NO if $E_i \setminus F_i = \emptyset$. If $C_i$ is loopless, always YES ($B_i = E_i$). If $C_i$ has a loop, iterate over each $e_1 \in E_i \setminus F_i$ forced to $1$ with domain $\{0, 1\}$ (valid by Lemma 1.2(1)–(2)). Time: $O(|E_i|^2)$.
   - *Strict proper ($F_i \subsetneq B_i \subsetneq E_i$):* If $C_i$ is loopless, $F_i \subsetneq B_i \subsetneq E_i$ iff there exists $e_1 \in E_i \setminus F_i$ such that $(E_i \setminus F_i) \setminus \{e_1\}$ contains a nonempty algebraic subset $A_i$ (taking $B_i = E_i \setminus A_i$); run Mezzini's `FIND ALGEBRAIC SUBSET` (plus whole-set check) for each $e_1 \in E_i \setminus F_i$, time $O(|E_i|^2)$. If $C_i$ has a loop, iterate over all pairs $(e_0, e_1) \in (E_i \setminus F_i)^2$ with $e_0 \ne e_1$, applying the zero-forcing branch for $e_0$ together with forcing $e_1$ to $1$ (valid by Lemma 1.2(3)); at most $3|E_i|^2$ 2-SAT calls, time $O(|E_i|^3)$.
2. **Combining across components:**
   - **(1b)** $F \subseteq B \subseteq E$: YES iff every $C_i$ passes non-strict. Time $O(|V| + |E|)$.
   - **(1a)** $F \subseteq B \subsetneq E$: YES iff every $C_i$ passes non-strict AND some $C_i$ passes proper. Time $O(|V| + \sum_i |E_i|^2) = O(|V| + |E|^2)$.
   - **(1c)** $F \subsetneq B \subseteq E$: YES iff every $C_i$ passes non-strict AND some $C_i$ passes strict non-proper. Time $O(|V| + |E|^2)$.
   - **(1d)** $F \subsetneq B \subsetneq E$: YES iff every $C_i$ passes non-strict AND either some $C_i$ passes strict proper, or there exist two distinct components $C_i \ne C_j$ such that $C_i$ passes strict non-proper and $C_j$ passes proper. Time $O(|V| + \sum_i |E_i|^3) = O(|V| + |E|^3)$.

*(Remark: when $E = \emptyset$, non-strict returns YES with $B = \emptyset$ and the other three variants return NO. Every YES answer directly yields a witness $c$ and $B = \{e \in E : (M^\top c)_e = 1\}$. The domain $\{-1, 0, 1, 2\}$ is strictly minimal for proper supersets: on $V = \{0, 1, 2, 3, 4\}$ with links $\{(0,2),(0,3),(0,4),(1,3)\}$, loop $\{3\}$, and $F = \{(0,2),(0,4),(1,3),\{3\}\}$, the unique solution is $c = (-1, 0, 2, 1, 2)$.)* $\square$

---

## Part 2 — Open Problem 2: Maximum Algebraic Subset of an Edge Set

**Problem (§6, p. 255):** Given a graph $G = (V, E)$ (no parallel edges, loops allowed), an edge subset $F \subseteq E$, and an integer $k \ge 0$, decide whether there exists an algebraic subset $A \subseteq F$ (in $G$) with $|A| \ge k$ (`MAX-ALG-SUBSET`).

### Theorem 2.1 (`MAX-ALG-SUBSET` is NP-complete and polynomial-factor inapproximable, even on simple, loopless, connected graphs)
1. `MAX-ALG-SUBSET` is in **NP**.
2. `MAX-ALG-SUBSET` is **NP-complete** even when $G$ is simple, loopless, and connected (and $F$ is a proper nonempty subset of $E$).
3. Unless $\mathrm{P} = \mathrm{NP}$, for every $\varepsilon > 0$ no polynomial-time algorithm approximates the maximum cardinality of an algebraic subset of $F$ within a factor of $|V(G)|^{1/2 - \varepsilon}$ (or $|E(G)|^{1/2 - \varepsilon}$), even on simple, loopless, connected graphs.

*Proof.*
**(1) Membership in NP.** Given $(G, F, k)$ and an integer vector $d \in \mathbb{Z}^V$ with $|d_v| \le 3|V|$: verify in $O(|V| + |E|)$ time that (a) $d_v \in \{0, 2\}$ for every loop $\{v\} \in F$ and $d_v = 0$ for every loop $\{v\} \in E \setminus F$; (b) $d_u + d_v \in \{0, 2\}$ for every link $uv \in F$ and $d_u + d_v = 0$ for every link $uv \in E \setminus F$; and (c) the number of edges in $F$ with value $2$ is at least $k$. Setting $c = d/2 \in \mathbb{R}^V$ witnesses an algebraic subset $A \subseteq F$ of size $\ge k$.

Conversely, if $A \subseteq F$ is algebraic with witness $c \in \mathbb{R}^V$, on each connected component $C$ of $G$:
- if $C$ has a loop $\{r\}$, then $c_r \in \{0, 1\}$, so $d_r = 2c_r \in \{0, 2\}$ and spanning-tree propagation ($d_u + d_v \in \{0, 2\}$) gives $d_v \in \mathbb{Z}$ with $|d_v| \le 2|V(C)|$;
- if $C$ is loopless and non-bipartite, pick an odd cycle of length $2\ell + 1 \le |V(C)|$ through a vertex $r$; alternating summation gives $2c_r = \sum_{j=0}^{2\ell} (-1)^j \mathbf{1}_{e_j \in A} \in \mathbb{Z}$ with $|2c_r| \le \ell + 1 \le |V(C)|$ (at most $\ell + 1$ terms have sign $+1$ and at most $\ell$ have sign $-1$), and spanning-tree propagation gives $d_v = 2c_v \in \mathbb{Z}$ with $|d_v| \le |V(C)| + 2(|V(C)| - 1) \le 3|V(C)|$;
- if $C$ is bipartite (including isolated vertices), pick a vertex $r$ and shift $c_v$ by $-c_r$ on $r$'s side and $+c_r$ on the opposite side (preserving all link sums $c_u + c_v$), so $c_r = 0$, giving $d_v = 2c_v \in \mathbb{Z}$ with $|d_v| \le 2(|V(C)| - 1)$.

Thus every YES instance admits a polynomial-size integer certificate $d$ verifiable in linear time.

**(2) Reduction from `MAX INDEPENDENT SET`.** Let $(G_0 = (V_0, E_0), t)$ be an instance of `MAX INDEPENDENT SET` with $G_0$ simple and $n_0 := |V_0| \ge 1$. Let $\Delta = \max_{v \in V_0} \deg_{G_0}(v)$ and $L = \Delta + 1 \ge 1$. For each $v \in V_0$, set $k_v = L - \deg_{G_0}(v) \ge 1$. Construct $G = (V, E)$ and $F \subseteq E$ by:
- $V = V_0 \sqcup \{x, y, z\} \sqcup \{u_{v, i} : v \in V_0,\; 1 \le i \le k_v\}$, where $x, y, z$ and all $u_{v, i}$ are distinct fresh vertices;
- $E \setminus F = \{xy, yz, zx\} \cup \{x u_{v, i} : v \in V_0,\; 1 \le i \le k_v\}$;
- $F = E_0 \cup \{v u_{v, i} : v \in V_0,\; 1 \le i \le k_v\}$.

Then $G$ is simple, loopless, and connected (every $v \in V_0$ connects to $x$ via $v - u_{v,1} - x$, and $x, y, z$ form a triangle), $F$ is nonempty and proper ($xy \in E \setminus F$, $v u_{v,1} \in F$), and construction takes polynomial time with
$$|V| = n_0 + 3 + \sum_{v \in V_0} (L - \deg_{G_0}(v)) = (L + 1)n_0 - 2|E_0| + 3 \le n_0^2 + n_0 + 3,$$
$$|E| = 3 + |E_0| + 2(Ln_0 - 2|E_0|) = 3 + 2Ln_0 - 3|E_0| \le 2n_0^2 + 3.$$

*(Bijection: algebraic subsets $A \subseteq F$ correspond bijectively to independent sets $I \subseteq V_0$, with $|A| = L \cdot |I|$.)*
- ($\Rightarrow$) Suppose $A \subseteq F$ is algebraic in $G$, witnessed by $c \in \mathbb{R}^V$. Since $xy, yz, zx \in E \setminus F \subseteq E \setminus A$, we have $c_x + c_y = c_y + c_z = c_z + c_x = 0$, hence $c_x = c_y = c_z = 0$ (since $2(c_x + c_y + c_z) = 0$). For every $v \in V_0$ and $1 \le i \le k_v$, $x u_{v, i} \in E \setminus F \subseteq E \setminus A$ gives $c_x + c_{u_{v, i}} = 0$, so $c_{u_{v, i}} = 0$. Therefore each edge $v u_{v, i} \in F$ satisfies $c_v + c_{u_{v, i}} = c_v = \mathbf{1}_{v u_{v, i} \in A} \in \{0, 1\}$. Since $k_v \ge 1$ for every $v \in V_0$, we obtain $c_v \in \{0, 1\}$ for every $v \in V_0$. Set $I = \{v \in V_0 : c_v = 1\}$. Every edge $vw \in E_0 \subseteq F$ satisfies $c_v + c_w = \mathbf{1}_{vw \in A} \in \{0, 1\}$, so $I$ cannot contain both $v$ and $w$; hence $I$ is an independent set of $G_0$. Moreover, $A$ consists precisely of the $k_v$ edges $\{v u_{v, i}\}$ for each $v \in I$ and the edges of $E_0$ with exactly one endpoint in $I$. Since $I$ is independent, no edge of $E_0$ has both endpoints in $I$, so
  $$|A| = \sum_{v \in I} k_v + \sum_{v \in I} \deg_{G_0}(v) = \sum_{v \in I} (L - \deg_{G_0}(v) + \deg_{G_0}(v)) = L \cdot |I|.$$
- ($\Leftarrow$) Conversely, for any independent set $I \subseteq V_0$, define $c \in \{0, 1\}^V$ by $c_v = 1$ for $v \in I$ and $c_w = 0$ for all $w \in V \setminus I$. Then $c$ evaluates to $0$ on all of $E \setminus F$, to $1$ on $v u_{v, i}$ iff $v \in I$, and to $1$ on $vw \in E_0$ iff $|\{v, w\} \cap I| = 1$ (and $0$ otherwise, as $I$ is independent). Thus $A_I = \{e \in F : (M^\top c)_e = 1\} \subseteq F$ is algebraic with $|A_I| = L \cdot |I|$.

Setting $k = L \cdot t$, $G_0$ has an independent set of size $\ge t$ iff $F$ has an algebraic subset of size $\ge k$. *(If proper subsets $A \subsetneq F$ are required: whenever $E_0 \ne \emptyset$, any independent set $I$ omits at least one endpoint $w \in V_0 \setminus I$, and since $k_w \ge 1$ the edge $w u_{w, 1}$ lies in $F \setminus A_I$, so $A_I \subsetneq F$ automatically. And since $\alpha(G_0) \ge 1$, any maximum $A_I$ is nonempty.)*

**(3) Inapproximability.** Every feasible algebraic subset $A \subseteq F$ yields in polynomial time an independent set $I$ with $|A| = L \cdot |I|$, and $\mathrm{OPT}(G, F) = L \cdot \alpha(G_0)$, so any polynomial-time $r$-approximation for `MAX-ALG-SUBSET` yields a polynomial-time $r$-approximation for `MAX INDEPENDENT SET`. By Zuckerman (2007) (*Linear degree extractors and the inapproximability of max clique and chromatic number*, *Theory of Computing* **3**(6):103–128), for every $\delta > 0$, `MAX INDEPENDENT SET` on $n_0$-vertex graphs cannot be approximated within $n_0^{1 - \delta}$ in polynomial time unless $\mathrm{P} = \mathrm{NP}$. Since $|V| \le 2n_0^2$ (for $n_0 \ge 3$) and $|E| \le 3n_0^2$ (for $n_0 \ge 2$), for every $\varepsilon > 0$ choosing $\delta = \varepsilon$ gives $n_0^{1 - \varepsilon} > |V|^{1/2 - \varepsilon}$ and $n_0^{1 - \varepsilon} > |E|^{1/2 - \varepsilon}$ for all sufficiently large $n_0$ (as the factor $n_0^\varepsilon$ absorbs $2^{1/2 - \varepsilon}$ and $3^{1/2 - \varepsilon}$), ruling out polynomial-time $|V|^{1/2 - \varepsilon}$- and $|E|^{1/2 - \varepsilon}$-approximations unless $\mathrm{P} = \mathrm{NP}$. $\square$

### Corollary 2.2 (Even $F = E(G)$ is NP-complete and APX-hard when $G$ has loops)
Let $G_0 = (V_0, E_0)$ be a simple $3$-regular (cubic) graph. Obtain $G = (V_0, E)$ by adding a loop $\{v\}$ at every vertex $v \in V_0$, and set $F = E(G)$. For any algebraic subset $A \subseteq E(G)$ witnessed by $c \in \mathbb{R}^{V_0}$:
- every loop $\{v\} \in E(G)$ forces $c_v = \mathbf{1}_{\{v\} \in A} \in \{0, 1\}$;
- letting $S = \{v \in V_0 : c_v = 1\}$, every link $uv \in E_0 \subseteq E(G)$ forces $c_u + c_v \in \{0, 1\}$, so $S$ is an independent set of $G_0$;
- $A$ consists of the $|S|$ loops at $S$ and the $\sum_{v \in S} 3 = 3|S|$ links incident to $S$, so $|A| = 4|S|$.

Conversely, every independent set $S$ of $G_0$ defines an algebraic subset $A_S \subseteq E(G)$ (via $c = \mathbf{1}_S$) of size $4|S|$ (and since $E_0 \ne \emptyset$, some $w \in V_0 \setminus S$ satisfies $\{w\} \in E(G) \setminus A_S$, so $A_S \subsetneq E(G)$ automatically). Since `MAX INDEPENDENT SET` on cubic graphs is NP-complete (Garey, Johnson & Stockmeyer 1976, *Theoret. Comput. Sci.* **1**(3):237–267) and APX-complete (Alimonti & Kann 2000, *Theoret. Comput. Sci.* **237**(1–2):123–134), finding a maximum algebraic subset of $E(G)$ is NP-complete and APX-hard even on looped graphs of maximum degree $4$ (including loops). *(By contrast, on loopless graphs $E(G)$ itself is always algebraic via $c_v = 1/2$, so only proper subsets $A \subsetneq E(G)$ are non-trivial when $F = E(G)$ and $G$ is loopless.)* $\square$

---

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/mezzini-jgaa2007-algebraic-subset-superset/verify.py` (exit `0`, runtime `0.852s`, pure arbitrary-precision integers).

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
MEZZINI07_VERIFY_OK op1_hit12=[-1, 0, 2, 1, 2] op1_300x4_sat={'nonstrict': 240, 'proper': 184, 'strict_nonproper': 183, 'strict': 130} op2_exact=K1=1,K2=2,P3=6,C3=3,P4=6,C4=6,C5=6,K4=4,diamond=8,K13=12,disconnected=9 cubic_k4=4 cubic_k33=12 ALL_CHECKS_PASSED
```
