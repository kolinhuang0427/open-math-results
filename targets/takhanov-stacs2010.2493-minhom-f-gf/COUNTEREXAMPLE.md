# Counterexample to Takhanov's (STACS 2010) $G_F$ Conjecture for $\mathrm{MinHom}_F(\Gamma)$

**Target:** Rustem Takhanov, *"A Dichotomy Theorem for the General Minimum Cost Homomorphism Problem"*, *STACS 2010*, LIPIcs Vol. 5, pp. 657–668 (`doi:10.4230/LIPIcs.STACS.2010.2493`), §9 Open Problem 1, p. 667.

**Claim disproved (under the paper's standing assumption $\mathrm{P} \neq \mathrm{NP}$):** For a finite constraint language $\Gamma$ over a finite domain $D$ and a finite family $F \subseteq \{f : D \to \mathbb{N}\}$, the computational complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $\Gamma$ and the loopless digraph $G_F = (D, \{(x, y) : \exists f \in F,\ f(x) > f(y)\})$.

---

## 1. Explicit Counterexample

Let $D = \{0, 1, 2\}$, define the binary relation
$$R = \{(x, y) \in D^2 : x + y \ge 2\} = \{(0, 2), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)\},$$
and define the finite constraint language
$$\Gamma = \{R,\ \{(0,)\},\ \{(1,)\},\ \{(2,)\}\}.$$
Note that $(D; \Gamma)$ is a **rigid core**: any endomorphism $h : D \to D$ preserving $\{(0,)\}, \{(1,)\}, \{(2,)\}$ must satisfy $h(0) = 0$, $h(1) = 1$, $h(2) = 2$, so $h = \mathrm{id}_D$. (It is not conservative, as it omits the two-element unary relations $\{0, 1\}, \{0, 2\}, \{1, 2\}$, consistent with Takhanov's remark that the conjecture holds when $\Gamma$ is conservative and every pair of vertices of $G_F$ has an arc between them.)

Define three strictly positive unary functions $D \to \{1, 2, 3\} \subset \mathbb{Z}_{>0}$:
- $f_1(x) = x + 1$, i.e., $(f_1(0), f_1(1), f_1(2)) = (1, 2, 3)$;
- $f_2(x) = 3 - x$, i.e., $(f_2(0), f_2(1), f_2(2)) = (3, 2, 1)$;
- $f_3(x) = 1 + \mathbf{1}[x = 1]$, i.e., $(f_3(0), f_3(1), f_3(2)) = (1, 2, 1)$.

Let $F_1 = \{f_1, f_2\}$ and $F_2 = \{f_1, f_2, f_3\}$. Because all values lie in $\mathbb{Z}_{>0}$, both families are valid under either convention $\mathbb{N} = \{0, 1, 2, \dots\}$ or $\mathbb{N} = \{1, 2, \dots\}$.

---

## 2. Theorem

1. $G_{F_1} = G_{F_2} = (D, \{(x, y) \in D^2 : x \neq y\})$.
2. $\mathrm{MinHom}_{F_1}(\Gamma)$ is solvable in exact polynomial time (both the optimization/search problem and its decision version).
3. $\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard (and its decision version is $\mathrm{NP}$-complete).

Hence, assuming $\mathrm{P} \neq \mathrm{NP}$, the pair $(\Gamma, G_F)$ does not determine the complexity of $\mathrm{MinHom}_F(\Gamma)$.

*(Remark: The unaugmented single-relation language $\Gamma_0 = \{R\} \subseteq \Gamma$ also separates $F_1$ and $F_2$, because the polynomial-time algorithm for $\mathrm{MinHom}_{F_1}(\Gamma)$ applies directly to $\Gamma_0$ and the $\mathrm{NP}$-hardness reduction for $\mathrm{MinHom}_{F_2}(\Gamma)$ uses only $R$. Adding the constant relations $\{(0,)\}, \{(1,)\}, \{(2,)\}$ ensures that the counterexample is also a rigid core.)*

*(Remark on robustness of weights: Proof part 2 holds for arbitrary real weights $w_{if} \in \mathbb{R}$, and proof part 3 uses strictly positive integer weights $w_{if} \in \mathbb{Z}_{>0}$. Thus the separation holds whether weights are taken in $\mathbb{Z}_{>0}$, $\mathbb{Z}_{\ge 0}$, $\mathbb{Q}_{\ge 0}$, $\mathbb{R}_{\ge 0}$, or $\mathbb{Z}$.)*

---

## 3. Proof of (1): $G_{F_1} = G_{F_2}$

By definition, $(x, y)$ is an arc of $G_F$ iff there exists $f \in F$ with $f(x) > f(y)$ (and no self-loops exist since $f(x) > f(x)$ is false).
- Since $f_1(2) > f_1(1) > f_1(0)$, $G_{F_1}$ contains $(2, 1)$, $(2, 0)$, and $(1, 0)$.
- Since $f_2(0) > f_2(1) > f_2(2)$, $G_{F_1}$ contains $(0, 1)$, $(0, 2)$, and $(1, 2)$.

Therefore $G_{F_1}$ contains all 6 ordered pairs $(x, y) \in D^2$ with $x \neq y$. Since $F_1 \subseteq F_2$ and $G_{F_2}$ is loopless on the same vertex set $D$, we have
$$G_{F_1} \subseteq G_{F_2} \subseteq (D, \{(x, y) \in D^2 : x \neq y\}) = G_{F_1},$$
so $G_{F_1} = G_{F_2}$. $\square$

---

## 4. Proof of (2): $\mathrm{MinHom}_{F_1}(\Gamma) \in \mathrm{P}$

Let $(\Phi, w)$ be an instance of $\mathrm{MinHom}_{F_1}(\Gamma)$ over variables $V = \{x_1, \dots, x_n\}$, with unary constraints $\{(d,)\}$ and binary constraints $R(x_i, x_j)$ (possibly with $i = j$). Note that for every $i \in \{1, \dots, n\}$ and every $x_i \in D$,
$$w_{i, f_1} f_1(x_i) + w_{i, f_2} f_2(x_i) = w_{i, f_1}(x_i + 1) + w_{i, f_2}(3 - x_i) = c_i x_i + k_i,$$
where $c_i = w_{i, f_1} - w_{i, f_2}$ and $k_i = w_{i, f_1} + 3 w_{i, f_2}$. Thus the objective equals $\sum_{i=1}^n k_i + \sum_{i=1}^n c_i x_i$.

**Step 1 (Arc-consistency propagation).** Initialize $D_i \subseteq D$ to the intersection of $D$ with all unary constraints applied to $x_i$. Repeat until convergence (at most $3n$ removals, polynomial time): for each binary constraint $R(x_i, x_j)$ (including $i = j$), replace
$$D_i \leftarrow \{a \in D_i : \exists b \in D_j,\ a + b \ge 2\}, \qquad D_j \leftarrow \{b \in D_j : \exists a \in D_i,\ a + b \ge 2\}.$$
This only removes values that cannot belong to any satisfying assignment. If any $D_i = \emptyset$, the instance is unsatisfiable; output INFEASIBLE.

Otherwise, we claim that every $D_i$ is either a singleton ($\{0\}$, $\{1\}$, or $\{2\}$) or upward-closed with $2 \in D_i$ (namely $\{1, 2\}$ or $\{0, 1, 2\}$). Indeed, initially each $D_i$ is either $D$ or a singleton (or $\emptyset$, already rejected). Each refinement step keeps all $a \in D_i$ satisfying $a \ge 2 - \max(D_j)$, which preserves the family $\{\{0\}, \{1\}, \{2\}, \{1, 2\}, \{0, 1, 2\}\}$. (For a self-loop $R(x_i, x_i)$, the condition is $2a \ge 2$, i.e., $a \ge 1$, which maps $\{0, 1, 2\} \mapsto \{1, 2\}$, $\{1, 2\} \mapsto \{1, 2\}$, $\{1\} \mapsto \{1\}$, $\{2\} \mapsto \{2\}$, and $\{0\} \mapsto \emptyset$.)

At the fixed point, every binary constraint $R(x_i, x_j)$ touching a singleton variable is automatically satisfied by every assignment choosing values in $D_i$ and $D_j$:
- if $D_i = \{0\}$, then arc-consistency forces $D_j = \{2\}$, and $0 + 2 = 2 \ge 2$;
- if $D_i = \{1\}$, then arc-consistency forces $D_j \subseteq \{1, 2\}$, and $1 + b \ge 2$ for all $b \in \{1, 2\}$;
- if $D_i = \{2\}$, then $2 + b \ge 2$ for all $b \in D$.

Fix each singleton variable to its unique value and discard all constraints involving any singleton variable. Let $V_1$ be the remaining variables; each $i \in V_1$ has $D_i \in \{\{0, 1, 2\}, \{1, 2\}\}$. (Note that setting all $x_i = 2$ satisfies every remaining constraint, so the instance is guaranteed feasible.)

**Step 2 (Fix nonpositive slopes).** For every $i \in V_1$ with $c_i \le 0$, we have $2 \in D_i$, $c_i \cdot 2 \le c_i \cdot a$ for all $a \in D_i$, and $2 + b \ge 2$ for all $b \in D$. Thus setting $x_i = 2$ for every $i \in V_1$ with $c_i \le 0$ and discarding all constraints involving such variables preserves exact optimality.

Let $V' = \{i \in V_1 : c_i > 0\}$. Collect the remaining constraints as pairs $E' \subseteq V' \times V'$, and additionally insert the self-loop $(i, i)$ into $E'$ for every $i \in V'$ with $D_i = \{1, 2\}$ (since $x_i \in \{1, 2\} \iff 2 x_i \ge 2$ for $x_i \in D$). After dropping the constant contribution of all fixed variables and $\sum_{i=1}^n k_i$, the remaining task is exactly:
$$\min \sum_{i \in V'} c_i x_i \quad \text{subject to} \quad x_i \in \{0, 1, 2\} \ (\forall i \in V'), \quad x_i + x_j \ge 2 \ (\forall (i, j) \in E'),$$
where every $c_i > 0$.

**Step 3 (Exact reduction to bipartite minimum-weight vertex cover).** Form the bipartite graph $B = (U \sqcup W, E_B)$ with $U = \{u_i : i \in V'\}$, $W = \{v_i : i \in V'\}$, and edge set
$$E_B = \{(u_i, v_j) : (i, j) \in E'\} \cup \{(u_j, v_i) : (i, j) \in E'\},$$
(so each self-loop $(i, i) \in E'$ produces the single edge $(u_i, v_i) \in E_B$). Assign positive weight $c_i$ to both $u_i$ and $v_i$.

We claim that the optimal objective equals the minimum weight of a vertex cover of $B$:
- **($\ge$) Cover from feasible $x$:** Given a feasible $x \in \{0, 1, 2\}^{V'}$, let $C_x \subseteq U \sqcup W$ contain $u_i$ iff $x_i \ge 1$, and contain $v_i$ iff $x_i = 2$. Then $\mathbf{1}[u_i \in C_x] + \mathbf{1}[v_i \in C_x] = x_i$ for every $i \in V'$, so the weight of $C_x$ equals $\sum_{i \in V'} c_i x_i$. For every $(i, j) \in E'$: since $x_i + x_j \ge 2$, we cannot have both $x_i = 0$ and $x_j \le 1$, so either $x_i \ge 1$ ($u_i \in C_x$) or $x_j = 2$ ($v_j \in C_x$), covering $(u_i, v_j)$; symmetrically $(u_j, v_i)$ is covered. (When $i = j$, $2 x_i \ge 2 \implies x_i \ge 1 \implies u_i \in C_x$, covering $(u_i, v_i)$.)
- **($\le$) Feasible $x$ from cover $C$:** Given any vertex cover $C \subseteq U \sqcup W$ of $B$, define $x_i = \mathbf{1}[u_i \in C] + \mathbf{1}[v_i \in C] \in \{0, 1, 2\}$. Its objective equals the weight of $C$. For every $(i, j) \in E'$, covering $(u_i, v_j)$ and $(u_j, v_i)$ gives $\mathbf{1}[u_i \in C] + \mathbf{1}[v_j \in C] \ge 1$ and $\mathbf{1}[u_j \in C] + \mathbf{1}[v_i \in C] \ge 1$; summing yields $x_i + x_j \ge 2$. (When $i = j$, covering $(u_i, v_i)$ gives $x_i \ge 1$, hence $x_i + x_i \ge 2$.)

**Step 4 (Polynomial-time $s$–$t$ min-cut).** Construct a directed flow network on $\{s, t\} \cup U \sqcup W$ with capacities:
- $s \to u_i$ of capacity $c_i$ for each $i \in V'$;
- $v_i \to t$ of capacity $c_i$ for each $i \in V'$;
- $u_i \to v_j$ of capacity $M = 1 + 2 \sum_{i \in V'} c_i$ for each $(u_i, v_j) \in E_B$.

(If $V' = \emptyset$, return the fixed assignment directly.) Let $(S, T)$ be a minimum $s$–$t$ cut (with $s \in S$, $t \in T$), computed in polynomial time by a standard maximum-flow algorithm (e.g., Edmonds–Karp). Since the cut $\{s\}$ vs. $\{t\} \cup U \sqcup W$ has capacity $\sum_{i \in V'} c_i < M$, no edge $u_i \to v_j$ crosses from $S$ to $T$. Thus $C = (U \cap T) \cup (W \cap S)$ is a vertex cover of $B$ with weight equal to $\mathrm{cap}(S, T)$. Conversely, every vertex cover $C$ defines the $s$–$t$ cut $S_C = \{s\} \cup (U \setminus C) \cup (W \cap C)$, $T_C = \{t\} \cup (U \cap C) \cup (W \setminus C)$ with no edge $u_i \to v_j$ crossing from $S_C$ to $T_C$ and capacity equal to the weight of $C$. Setting $x_i = \mathbf{1}[u_i \in C] + \mathbf{1}[v_i \in C]$ for $i \in V'$ yields an exact optimal solution in polynomial time. $\square$

*(Remark: Notice why $F_1$ is tractable while $F_2$ is not: on $\{0, 1, 2\}$, $F_1$ only generates affine costs with $2 c(1) = c(0) + c(2)$, and $R$ admits the binary fractional polymorphism $(m_1, m_2)$ defined by $m_1(0,1)=0, m_2(0,1)=1$, $m_1(1,2)=2, m_2(1,2)=1$, $m_1(0,2)=m_2(0,2)=1$, $m_1(x,x)=m_2(x,x)=x$, which preserves $f_1, f_2$ with equality but violates $f_3$ since $f_3(1)+f_3(1) = 4 > 2 = f_3(0)+f_3(2)$.)*

---

## 5. Proof of (3): $\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard

We give a polynomial-time reduction from Minimum Vertex Cover (decision version $\mathrm{NP}$-complete). Given a simple undirected graph $G = (V, E)$ with $n = |V| \ge 1$, construct an instance $(\Phi_G, w)$ of $\mathrm{MinHom}_{F_2}(\Gamma)$ with variables $\{x_i : i \in V\}$:
- For every edge $\{i, j\} \in E$, include the constraint $R(x_i, x_j)$ (using only $R \in \Gamma$).
- For every vertex $i \in V$, set the strictly positive integer weights
  $$w_{i, f_1} = 2, \qquad w_{i, f_2} = 1, \qquad w_{i, f_3} = 2n + 1.$$

For each vertex $i \in V$, the local cost function $c(a) = w_{i, f_1} f_1(a) + w_{i, f_2} f_2(a) + w_{i, f_3} f_3(a)$ evaluates to:
- $c(0) = 2(1) + 1(3) + (2n + 1)(1) = 2n + 6$;
- $c(1) = 2(2) + 1(2) + (2n + 1)(2) = 4n + 8$;
- $c(2) = 2(3) + 1(1) + (2n + 1)(1) = 2n + 8$.

Note that the instance is always feasible (e.g., $x \equiv 2$). Let $x : V \to D$ be any satisfying assignment:
1. If $x_i = 1$ for some $i \in V$, replacing $x_i$ with $2$ preserves every constraint $x_u + x_v \ge 2$ (since $2 > 1$) and strictly decreases the objective by $c(1) - c(2) = 2n > 0$. Therefore **every** optimal assignment satisfies $x(V) \subseteq \{0, 2\}$.
2. For any $x : V \to \{0, 2\}$, define $S_x = \{i \in V : x_i = 2\}$. For every $\{i, j\} \in E$, $x_i + x_j \ge 2 \iff (x_i, x_j) \neq (0, 0) \iff \{i, j\} \cap S_x \neq \emptyset$. Thus $x$ satisfies $\Phi_G$ iff $S_x$ is a vertex cover of $G$.
3. The objective of any $x : V \to \{0, 2\}$ equals
   $$\sum_{i \in V} c(x_i) = n(2n + 6) + 2 |S_x|.$$

Therefore the minimum objective value of $(\Phi_G, w)$ equals $n(2n + 6) + 2\tau(G)$, where $\tau(G)$ is the minimum vertex cover size of $G$, and every optimal assignment encodes a minimum vertex cover $S_x$. (The reduction size is $O(|V| + |E|)$ with weights bounded by $2n + 1$.) Hence $\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard (and its decision version, given target $K$, belongs to $\mathrm{NP}$ and is therefore $\mathrm{NP}$-complete). $\square$

---

## 6. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/takhanov-stacs2010.2493-minhom-f-gf/verify.py
```
Exact zero-float, zero-true-division check verifying: rigid core property of $\Gamma$, equality $G_{F_1} = G_{F_2} = K_3$, exact fractional polymorphism $(m_1, m_2)$ preserving $R, \{0\}, \{1\}, \{2\}, f_1, f_2$ and violating $f_3$, exactness of the polynomial-time algorithm for $\mathrm{MinHom}_{F_1}(\Gamma)$ against brute force across all 64 graphs on $n = 3$ (incl. self-loops), all 64 simple graphs on $n = 4$, and randomized instances with unary pins/self-loops/zero-and-positive weights up to $n = 5$, and exactness of the Minimum Vertex Cover reduction for $\mathrm{MinHom}_{F_2}(\Gamma)$ across all 64 simple graphs on $n = 4$, random graphs on $n = 5, 6$, and canonical graphs ($n=1$, $K_2$, $K_3$, $C_5$).
