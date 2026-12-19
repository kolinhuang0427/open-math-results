# Counterexample to Conjecture `con:Winkler` (`arXiv:1103.3693v1`)

- **Target:** Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, `arXiv:1103.3693v1` (2011-03-18; *Fundamenta Informaticae* 109(1), 2011, `10.3233/fi-2011-429`), Conjecture `con:Winkler` (L2966–2969).
- **Verdict:** **FALSE.** There exists a Boolean clause-set $F$ (with $5$ clauses and $4$ variables, no pure literals, and no duplicate clauses) such that:
  1. $\mathrm{CM}(F)$ is the distance matrix of the connected bipartite graph $K_{2,3}$;
  2. $F$ is **exact** over **all generalised multi-clause-sets** (and hence also over all Boolean clause-sets): every generalised multi-clause-set $F'$ with $\mathrm{CM}(F') = D(K_{2,3})$ satisfies $\delta(F') \le 1 = \delta(F)$;
  3. $F$ is **not matching lean**: the strict subset $F' \subsetneq F$ of size $3$ satisfies $\delta(F') = 1 = \delta(F)$ (and $\langle x_3 \mapsto 1, x_4 \mapsto 0 \rangle$ is a nontrivial matching autarky for $F$).

---

## 1. The Counterexample ($G = K_{2,3}$)

Let $G = K_{2,3}$ be the complete bipartite graph with bipartition $A = \{1, 2\}$ and $B = \{3, 4, 5\}$. Its distance matrix is
$$D(K_{2,3}) = \begin{pmatrix} 0 & 2 & 1 & 1 & 1 \\ 2 & 0 & 1 & 1 & 1 \\ 1 & 1 & 0 & 2 & 2 \\ 1 & 1 & 2 & 0 & 2 \\ 1 & 1 & 2 & 2 & 0 \end{pmatrix}.$$

Define the Boolean clause-set $F = \{C_1, C_2, C_3, C_4, C_5\}$ over four Boolean variables $\{x_1, x_2, x_3, x_4\}$ ($D_{x_i} = \{0, 1\}$, so $|D_{x_i}| - 1 = 1$):
$$\begin{aligned}
C_1 &= \{x_1,\; x_2\}, \\
C_2 &= \{\bar{x}_1,\; \bar{x}_2\}, \\
C_3 &= \{x_1,\; \bar{x}_2\}, \\
C_4 &= \{\bar{x}_1,\; x_2,\; x_3,\; x_4\}, \\
C_5 &= \{\bar{x}_1,\; x_2,\; \bar{x}_3,\; \bar{x}_4\}.
\end{aligned}$$
(In `0, 1, *` addressing notation, where `0` encodes positive $x_i$, `1` encodes negative $\bar{x}_i$, and `*` encodes absence: $C_1 = 00**$, $C_2 = 11**$, $C_3 = 01**$, $C_4 = 1000$, $C_5 = 1011$.)

Note that $F$ is a valid simple Boolean clause-set (all $5$ clauses distinct and non-tautological), and every variable occurs in both polarities (no pure literals).

### Check 1: $\mathrm{CM}(F) = D(K_{2,3})$
Counting literal clashes $|C_i \cap \bar{C}_j|$ for all $1 \le i < j \le 5$:
- $(1, 2)$: clash on $x_1, x_2$ $\to 2$.
- $(1, 3)$: clash on $x_2$ $\to 1$.
- $(1, 4)$: clash on $x_1$ $\to 1$.
- $(1, 5)$: clash on $x_1$ $\to 1$.
- $(2, 3)$: clash on $x_1$ $\to 1$.
- $(2, 4)$: clash on $x_2$ $\to 1$.
- $(2, 5)$: clash on $x_2$ $\to 1$.
- $(3, 4)$: clash on $x_1, x_2$ $\to 2$.
- $(3, 5)$: clash on $x_1, x_2$ $\to 2$.
- $(4, 5)$: clash on $x_3, x_4$ $\to 2$.

Hence $\mathrm{CM}(F) = D(K_{2,3})$ identically (and the conflict multigraph $\mathrm{cmg}(F)$ is isomorphic to the multigraph with adjacency matrix $D(K_{2,3})$).

### Check 2: $F$ Is Not Matching Lean
We have $c(F) = 5$ and $\mathrm{rd}(F) = 4$, so $\delta(F) = 5 - 4 = 1$. Consider the strict sub-clause-set
$$F_0 := \{C_1, C_2, C_3\} \subsetneq F.$$
Then $c(F_0) = 3$ and $\mathrm{var}(F_0) = \{x_1, x_2\}$, so $\mathrm{rd}(F_0) = 2$ and
$$\delta(F_0) = 3 - 2 = 1 = \delta(F).$$
By `lem:charakschlank` (L1742 of `arXiv:1103.3693v1`), $F$ is matching lean iff every strict sub-clause-set has deficiency strictly less than $\delta(F)$. Therefore $F$ is **not matching lean**.

Equivalently, the partial assignment $\varphi := \langle x_3 \mapsto 1, x_4 \mapsto 0 \rangle$ is a nontrivial matching autarky for $F$: it touches precisely $\{C_4, C_5\}$, satisfies $C_4$ via $x_3 = 1$ (since $x_3 \in C_4$), and satisfies $C_5$ via $x_4 = 0$ (since $\bar{x}_4 \in C_5$), matching each touched clause to a distinct variable. Deleting $\{C_4, C_5\}$ leaves the matching-lean kernel $\mathrm{nma}(F) = F_0 = \{C_1, C_2, C_3\} \subsetneq F$.

---

## 2. Proof That $F$ Is Exact (Over All Generalised Multi-Clause-Sets)

We prove that every generalised multi-clause-set $H$ with $\mathrm{CM}(H) = D(K_{2,3})$ satisfies $\mathrm{rd}(H) \ge 4$, and therefore $\delta(H) = 5 - \mathrm{rd}(H) \le 1 = \delta(F)$.

*(Recall from L2186 and L1541 of `1103.3693v1` that a generalised clause is a set of literals $(v, \varepsilon)$ with $\varepsilon \in D_v$ and at most one literal per variable; two clauses clash on $v$ iff one contains $(v, \varepsilon)$ and the other contains $(v, \varepsilon')$ with $\varepsilon \neq \varepsilon'$; and $\mathrm{rd}(H) = \sum_{v \in \mathrm{var}(H)} (|D_v| - 1)$.)*

Suppose for contradiction that some generalised multi-clause-set $H = \{H_1, \dots, H_5\}$ realizes $\mathrm{CM}(H) = D(K_{2,3})$ with $\mathrm{rd}(H) \le 3$. Notice that variables with $|D_v| = 1$ produce zero clashes and contribute $0$ to $\mathrm{rd}(H)$, so drop them; similarly, any domain value never occurring in $H$ can be removed without affecting clashes while strictly decreasing $\mathrm{rd}(H)$, so assume every element of $D_v$ appears in at least one clause of $H$.

Let $r = |\mathrm{var}(H)|$. Because each variable contributes at most $1$ clash between any two clauses and $d(1, 2) = 2$, we have $r \ge 2$. Since $\sum_{v} (|D_v| - 1) \le 3$ and $|D_v| \ge 2$ for each $v$, the sorted tuple of domain sizes must be one of $(2, 2)$, $(3, 2)$, or $(2, 2, 2)$.

For each clause $H_i$, write its coordinate tuple as a vector in $\prod_{v} (D_v \cup \{*\})$, where $*$ indicates that $v \notin \mathrm{var}(H_i)$. Two coordinates clash iff both are in $D_v$ and unequal.

### Case 1: $r = 2$, domain sizes $(2, 2)$ or $(3, 2)$
Label the two variables $u, w$ with $D_u \subseteq \{0, 1, 2\}$ ($|D_u| \in \{2, 3\}$) and $D_w = \{0, 1\}$. Since $d(1, 2) = 2$, clauses $1$ and $2$ must clash on both $u$ and $w$. Relabeling domain values, assume $H_1 = (0, 0)$ and $H_2 = (1, 1)$.

Consider any $b \in \{3, 4, 5\}$, which satisfies $d(b, 1) = d(b, 2) = 1$:
- If the $w$-coordinate of $b$ is $*$, then $w$ contributes $0$ to both $d(b, 1)$ and $d(b, 2)$, so $b$ must clash with both $H_1$ and $H_2$ on $u$; hence $b = (2, *)$ (possible only when $|D_u| = 3$).
- If the $w$-coordinate of $b$ is $0$ (resp. $1$), then $w$ clashes with $H_2$ (resp. $H_1$) and not with $H_1$ (resp. $H_2$). Thus $u$ must clash with $H_1$ (resp. $H_2$) and not with $H_2$ (resp. $H_1$), forcing $b = (1, 0)$ (resp. $b = (0, 1)$).

Hence $H_3, H_4, H_5 \in \{(0, 1), (1, 0), (2, *)\}$. However,
$$d\bigl((2, *), (0, 1)\bigr) = 1, \qquad d\bigl((2, *), (1, 0)\bigr) = 1,$$
and any repeated element has distance $0$. Thus no three elements of $\{(0, 1), (1, 0), (2, *)\}$ can have pairwise distance $2$, contradicting $d(3, 4) = d(3, 5) = d(4, 5) = 2$.

### Case 2: $r = 3$, domain sizes $(2, 2, 2)$
Label the three Boolean variables $x, y, z$ with $D_x = D_y = D_z = \{0, 1\}$. Since $d(1, 2) = 2$, clauses $1$ and $2$ clash on exactly two variables — WLOG $x$ and $y$ — and do not clash on $z$. Relabeling domain values and swapping $H_1, H_2$ if necessary, we have $H_1 = (0, 0, \alpha)$ and $H_2 = (1, 1, \beta)$ with
$$(\alpha, \beta) \in \bigl\{(*, *),\; (0, 0),\; (0, *)\bigr\}.$$

Write any $b \in \{3, 4, 5\}$ as $(b_1, b_2, b_3)$. Note that for $d_{(x, y)}(b, 1) = d_{(x, y)}(b, 2) = 1$, we must have $(b_1, b_2) \in \{(0, 1), (1, 0)\}$ (indeed, if either coordinate is $*$, then $(b_1, b_2)$ clashes with $00$ and $11$ at most once in total; and $00$ or $11$ gives distance $2$ to $H_2$ or $H_1$). Let $S_1 := \{(0, 1, \gamma), (1, 0, \gamma) : \gamma \in \{0, 1, *\}\}$.

- **Subcase $(\alpha, \beta) = (*, *)$:** Variable $z$ produces no clashes with $H_1$ or $H_2$, so $H_3, H_4, H_5 \in S_1$. By the pigeonhole principle, two of them agree on $(b_1, b_2)$, so they can clash only on $z$, giving distance $\le 1 < 2$, contradiction.
- **Subcase $(\alpha, \beta) = (0, 0)$:** If $b_3 \in \{0, *\}$, then $z$ produces no clashes with $H_1, H_2$, so $b \in S_1$. If $b_3 = 1$, then $z$ clashes with both $H_1$ and $H_2$, forcing $d_{(x,y)}(b, 1) = d_{(x,y)}(b, 2) = 0$, hence $b = (*, *, 1)$. Note that $(*, *, 1)$ can clash with any other vector in $S_1 \cup \{(*, *, 1)\}$ only on $z$, so its distance to every element of $S_1 \cup \{(*, *, 1)\}$ is at most $1 < 2$. Thus $H_3, H_4, H_5 \in S_1$, again yielding a contradiction by the pigeonhole principle.
- **Subcase $(\alpha, \beta) = (0, *)$:** If $b_3 \in \{0, *\}$, then $z$ produces no clashes with $H_1, H_2$, so $b \in S_1$. If $b_3 = 1$, then $z$ clashes with $H_1$ and not with $H_2$, forcing $d_{(x,y)}(b, 1) = 0$ and $d_{(x,y)}(b, 2) = 1$, which implies $(b_1, b_2) \in \{(0, *), (*, 0)\}$, i.e., $b \in S_2 := \{(0, *, 1), (*, 0, 1)\}$.
  - If $\{H_3, H_4, H_5\} \cap S_2 = \emptyset$, then $H_3, H_4, H_5 \in S_1$, contradiction by the pigeonhole principle.
  - Otherwise, WLOG $H_3 \in S_2$; by symmetry between $x$ and $y$, assume $H_3 = (0, *, 1)$. Any vector $b = (b_1, b_2, b_3) \in S_1 \cup S_2$ at distance $2$ from $(0, *, 1)$ must clash with $(0, *, 1)$ on both $x$ and $z$, forcing $b_1 = 1$ and $b_3 = 0$. The **only** element of $S_1 \cup S_2$ with $b_1 = 1$ and $b_3 = 0$ is $(1, 0, 0)$. Hence $H_4 = H_5 = (1, 0, 0)$, giving $d(H_4, H_5) = 0 \neq 2$, contradiction!

In every case we reach a contradiction. Therefore $\mathrm{rd}(H) \ge 4$ for every generalised multi-clause-set $H$ with $\mathrm{CM}(H) = D(K_{2,3})$, proving $\delta(F) = 1 = \max\{\delta(H) : \mathrm{CM}(H) = D(K_{2,3})\}$. Thus $F$ is exact, $\mathrm{CM}(F) = D(K_{2,3})$ is the distance matrix of a connected graph, and $F$ is not matching lean, refuting Conjecture `con:Winkler`. $\blacksquare$

*(Remark: Notice this counterexample also satisfies the stronger property that $F$ is **not** matching lean even as a Boolean clause-set, and `verify.py` additionally verifies that $K_{2,4}$ yields a Boolean counterexample of deficiency $1$ ($\mathrm{rd}_{\min}^{\mathrm{bool}} = 5$, tight subset of size $3$). Note also that $F$ is satisfiable; whether `con:Winkler` holds under the extra unstated hypothesis "$F$ is unsatisfiable" is not addressed here.)*

---

## 3. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) checks:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. Exact verification of $F$ on $K_{2,3}$: distinct non-tautological Boolean clauses, no pure literals, $\mathrm{CM}(F) = D(K_{2,3})$ (and $K_{2,3}$ is connected), $\delta(F) = 1$, strict subset $F_0 = \{C_1, C_2, C_3\}$ has $\delta(F_0) = 1$ (so $F$ is not matching lean), and $\varphi = \langle x_3 \mapsto 1, x_4 \mapsto 0 \rangle$ is a valid matching autarky reducing $F$ to $F_0$.
3. Complete exhaustive computer proof that **no** generalised multi-clause-set with $\mathrm{rd}(H) \le 3$ — checking all domain-size tuples $(2), (3), (4), (2,2), (3,2), (2,2,2)$ over all canonicalised coordinate assignments — realizes $\mathrm{CM}(H) = D(K_{2,3})$!
4. Additional Boolean exactness verification for $K_{2,4}$ ($\mathrm{rd}_{\min}^{\mathrm{bool}} = 5$, $\delta = 1$, tight subset of size $3$).
