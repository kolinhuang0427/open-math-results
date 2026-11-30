# Deciding Semilattice Polymorphisms on Digraphs is NP-Complete

## Exact Target Statement

From Pavol Hell, Akbar Rafiey, and Arash Rafiey, *"Bi-Arc Digraphs and Conservative Polymorphisms"*, `arXiv:1608.03368v3` (March 2020; byte-identical to `v5`), Section 10 (*Conclusions*), `main.tex` lines 2580–2583:

> **Open Problem.** *What is the complexity of deciding whether a digraph admits a (not necessarily conservative) semilattice polymorphism?*

(Also highlighted as Open Problem 10 in B. Larose, *"Algebra and the Complexity of Digraph CSPs: a Survey"*, *Dagstuhl Follow-Ups* Vol. 7, 2017, p. 281.)

**Resolution.** The problem is **$\mathrm{NP}$-complete**. Moreover, $\mathrm{NP}$-completeness holds even when restricted to **connected, irreflexive directed acyclic graphs (DAGs) of longest directed path length $2$** whose core is the transitive tournament $\vec{T}_3$ (which itself admits a conservative semilattice polymorphism), and even for the promise problem separating digraphs that admit a **height-$5$ rooted-tree semilattice polymorphism** from those that admit **no semilattice polymorphism at all**.

As an immediate corollary (contrasting sharply with the Conservative Semilattice Dichotomy of Hell–Rafiey–Rafiey, `arXiv:1608.03368v3` Section 9.2), we obtain a **complete signature dichotomy for general semilattice polymorphisms**: deciding whether a finite relational structure $\mathbb{H} = \langle V; R_1, \dots, R_s \rangle$ of a fixed positive-arity signature admits a semilattice polymorphism is trivially in $\mathrm{P}$ (always YES) if every relation is unary, and $\mathrm{NP}$-complete whenever at least one relation has arity $r \ge 2$.

---

## 1. Preliminaries and Definitions

Following `arXiv:1608.03368v3` Section 2 (`main.tex` lines 256–305):

- A **finite relational structure** is a tuple $\mathbb{H} = \langle V; R_1, \dots, R_s \rangle$, where $V$ is a nonempty finite set and each $R_i \subseteq V^{r_i}$ is a relation of arity $r_i \ge 1$.
- A **finite digraph** $D = \langle V, A \rangle$ is a relational structure with a single binary relation $A \subseteq V \times V$ (loops $(v, v) \in A$ are allowed in general; our reduction outputs simple irreflexive DAGs). For $v \in V$, we write $N^-(v) := \{u \in V : (u, v) \in A\}$ for its in-neighborhood.
- A **binary polymorphism** of $\mathbb{H} = \langle V; R_1, \dots, R_s \rangle$ is an operation $f : V^2 \to V$ preserving every relation $R_i$: for all $(x_1, \dots, x_{r_i}), (y_1, \dots, y_{r_i}) \in R_i$,
  $$\bigl(f(x_1, y_1), \dots, f(x_{r_i}, y_{r_i})\bigr) \in R_i.$$
  In particular:
  - for a binary relation $R \subseteq V^2$: $(u_1, v_1), (u_2, v_2) \in R \implies (f(u_1, u_2), f(v_1, v_2)) \in R$;
  - for a unary relation $U \subseteq V$: $u_1, u_2 \in U \implies f(u_1, u_2) \in U$.
- A **semilattice polymorphism** of $\mathbb{H}$ is a binary polymorphism $f : V^2 \to V$ satisfying for all $x, y, z \in V$:
  1. **Idempotency:** $f(x, x) = x$,
  2. **Commutativity:** $f(x, y) = f(y, x)$,
  3. **Associativity:** $f(f(x, y), z) = f(x, f(y, z))$.

### Rooted-Tree Semilattices (LCA Operations)

Let $T$ be a rooted tree on a finite vertex set $V$ with root $r \in V$. For each $v \in V$, let $P_T(v) \subseteq V$ denote the set of vertices on the unique path from $r$ to $v$ in $T$ (including $r$ and $v$). For any $u, v \in V$, $P_T(u) \cap P_T(v)$ is nonempty (it contains $r$) and forms an initial prefix of the root path $P_T(u)$, so it has a unique vertex of maximum depth in $T$, called the **lowest common ancestor** $\mathrm{lca}_T(u, v) \in V$, which satisfies
$$P_T(\mathrm{lca}_T(u, v)) = P_T(u) \cap P_T(v).$$

**Fact 1.** *For any rooted tree $T$ on $V$, the operation $f(u, v) := \mathrm{lca}_T(u, v)$ is idempotent, commutative, and associative.*

*Proof.* The map $v \mapsto P_T(v)$ is injective because $v$ is the unique vertex of maximum depth in $P_T(v)$. For all $u, v, w \in V$:
- $P_T(\mathrm{lca}_T(u, u)) = P_T(u) \cap P_T(u) = P_T(u)$, so $\mathrm{lca}_T(u, u) = u$;
- $P_T(\mathrm{lca}_T(u, v)) = P_T(u) \cap P_T(v) = P_T(v) \cap P_T(u) = P_T(\mathrm{lca}_T(v, u))$, so $\mathrm{lca}_T(u, v) = \mathrm{lca}_T(v, u)$;
- $P_T(\mathrm{lca}_T(\mathrm{lca}_T(u, v), w)) = (P_T(u) \cap P_T(v)) \cap P_T(w) = P_T(u) \cap (P_T(v) \cap P_T(w)) = P_T(\mathrm{lca}_T(u, \mathrm{lca}_T(v, w)))$, so $\mathrm{lca}_T(\mathrm{lca}_T(u, v), w) = \mathrm{lca}_T(u, \mathrm{lca}_T(v, w))$. $\square$

The **height** of $T$ is the maximum number of edges on a root-to-leaf path in $T$.

---

## 2. Three Lemmas

### Lemma 1 (NP-Completeness of Distinct-Variable NAE-3SAT)

Define **Distinct-Variable NAE-3SAT** as follows: given $n \ge 3$ Boolean variables $v_1, \dots, v_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$, where each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$ is a triple of literals over **three pairwise distinct** variables in $\{v_1, \dots, v_n\}$, decide whether there exists an assignment $\tau : \{v_1, \dots, v_n\} \to \{0, 1\}$ (extended to literals by $\tau(\neg v_i) := 1 - \tau(v_i)$) such that for every $j \in \{1, \dots, m\}$, the triple $(\tau(\ell_{j,1}), \tau(\ell_{j,2}), \tau(\ell_{j,3}))$ is neither $(0, 0, 0)$ nor $(1, 1, 1)$.

*Claim.* Distinct-Variable NAE-3SAT is $\mathrm{NP}$-complete.

*Proof.* Membership in $\mathrm{NP}$ is immediate. For $\mathrm{NP}$-hardness, we give a self-contained polynomial-time reduction from standard 3-SAT (Cook 1971; Karp 1972; cf. Schaefer 1978 and Garey–Johnson `[LO4]`). Let $\psi$ be any 3-SAT instance on variables $v_1, \dots, v_n$ with clauses $D_1, \dots, D_k$ (each a disjunction of at most $3$ literals).

First preprocess each clause $D_j$: discard $D_j$ if it contains both $v_i$ and $\neg v_i$ for some $i$ (tautology); otherwise delete duplicate occurrences of the same literal within $D_j$.
- If any empty clause results, output the fixed $3$-variable, $4$-clause unsatisfiable instance
  $$\Phi_{\mathrm{UNSAT}} := \bigl\{(v_1, v_2, v_3),\; (\neg v_1, v_2, v_3),\; (v_1, \neg v_2, v_3),\; (v_1, v_2, \neg v_3)\bigr\}.$$
  (Indeed, any $\tau : \{v_1, v_2, v_3\} \to \{0, 1\}$ either satisfies $\tau(v_1)=\tau(v_2)=\tau(v_3)$, violating the first clause, or has one variable differing from the other two, violating the unique clause in which that variable is negated.)
- If no clauses remain (so $\psi$ is tautologically satisfiable), output the fixed $3$-variable, $1$-clause satisfiable instance $\Phi_{\mathrm{SAT}} := \{(v_1, v_2, v_3)\}$.

Otherwise, every remaining clause $D_j$ ($1 \le j \le k'$, $k' \ge 1$) is a disjunction of $r_j \in \{1, 2, 3\}$ literals over **pairwise distinct** variables in $\{v_1, \dots, v_n\}$. Introduce one global fresh variable $s$, and for each $j = 1, \dots, k'$ emit NAE clauses as follows:
1. If $r_j = 1$, $D_j = (\ell_1)$: introduce three fresh variables $a_j, b_j, c_j$ and emit the four clauses
   $$(\ell_1, s, a_j),\quad (\ell_1, s, b_j),\quad (\ell_1, s, c_j),\quad (a_j, b_j, c_j).$$
2. If $r_j = 2$, $D_j = (\ell_1 \lor \ell_2)$: emit the single clause $(\ell_1, \ell_2, s)$.
3. If $r_j = 3$, $D_j = (\ell_1 \lor \ell_2 \lor \ell_3)$: introduce one fresh variable $w_j$ and emit the two clauses
   $$(\ell_1, \ell_2, w_j),\quad (\neg w_j, \ell_3, s).$$

Let $\Phi$ be the resulting instance. Because all fresh variables ($s$, $a_j, b_j, c_j$, $w_j$) are pairwise distinct and disjoint from $\{v_1, \dots, v_n\}$, every emitted clause has three pairwise distinct variables, the total number of variables is at least $3$ (and at most $n + 1 + 3k$), the number of clauses is at least $1$ (and at most $4k$), and $\Phi$ is constructed in linear time.

- **($\psi$ satisfiable $\implies$ $\Phi$ NAE-satisfiable):** Let $\tau$ satisfy $\psi$. Set $\tau(s) := 0$. For each $j = 1, \dots, k'$:
  - If $r_j = 1$: $\tau(\ell_1) = 1 \neq 0 = \tau(s)$, so $(\ell_1, s, a_j), (\ell_1, s, b_j), (\ell_1, s, c_j)$ are NAE-satisfied for any values of $a_j, b_j, c_j$; set $\tau(a_j) := 0$, $\tau(b_j) := \tau(c_j) := 1$ to satisfy $(a_j, b_j, c_j)$.
  - If $r_j = 2$: $\max(\tau(\ell_1), \tau(\ell_2)) = 1$ while $\tau(s) = 0$, so $(\ell_1, \ell_2, s)$ contains both $0$ and $1$.
  - If $r_j = 3$:
    - If $\tau(\ell_1) = \tau(\ell_2) = 0$, then necessarily $\tau(\ell_3) = 1$; set $\tau(w_j) := 1$, giving $(\tau(\ell_1), \tau(\ell_2), \tau(w_j)) = (0, 0, 1)$ and $(\tau(\neg w_j), \tau(\ell_3), \tau(s)) = (0, 1, 0)$, both NAE-satisfied.
    - Otherwise $\max(\tau(\ell_1), \tau(\ell_2)) = 1$; set $\tau(w_j) := 0$, giving $(\tau(\ell_1), \tau(\ell_2), 0)$ (contains both $1$ and $0$) and $(1, \tau(\ell_3), 0)$ (contains both $1$ and $0$), both NAE-satisfied.
- **($\Phi$ NAE-satisfiable $\implies$ $\psi$ satisfiable):** Let $\tau$ NAE-satisfy $\Phi$. If $\tau(s) = 1$, replace $\tau$ by its complement $\bar{\tau}(v) := 1 - \tau(v)$ for all variables $v$; since complementing flips $(0,0,0) \leftrightarrow (1,1,1)$ on every clause, $\bar{\tau}$ still NAE-satisfies $\Phi$ and satisfies $\bar{\tau}(s) = 0$. Thus assume $\tau(s) = 0$. For each $j = 1, \dots, k'$:
  - If $r_j = 1$: if $\tau(\ell_1) = 0 = \tau(s)$, then $(\ell_1, s, a_j), (\ell_1, s, b_j), (\ell_1, s, c_j)$ force $\tau(a_j) = \tau(b_j) = \tau(c_j) = 1$, contradicting $(a_j, b_j, c_j)$. Hence $\tau(\ell_1) = 1$.
  - If $r_j = 2$: since $\tau(s) = 0$, NAE-satisfaction of $(\ell_1, \ell_2, s)$ forces $\max(\tau(\ell_1), \tau(\ell_2)) = 1$.
  - If $r_j = 3$: if $\tau(\ell_1) = \tau(\ell_2) = \tau(\ell_3) = 0$, then $(\ell_1, \ell_2, w_j)$ forces $\tau(w_j) = 1$, whence $(\tau(\neg w_j), \tau(\ell_3), \tau(s)) = (0, 0, 0)$, contradicting $(\neg w_j, \ell_3, s)$. Hence $\max(\tau(\ell_1), \tau(\ell_2), \tau(\ell_3)) = 1$.

Thus $\tau|_{\{v_1, \dots, v_n\}}$ satisfies $\psi$. $\square$

---

### Lemma 2 (Unary-Gadget Reduction to a Single Digraph)

Let $\mathbb{H} = \langle A; R, U_1, \dots, U_k \rangle$ be any finite relational structure with nonempty universe $A$, a single binary relation $R \subseteq A \times A$, and $k \ge 0$ nonempty unary relations $U_1, \dots, U_k \subseteq A$. Define the finite digraph $D(\mathbb{H}) = \langle V, E \rangle$ by:
- $V := A \sqcup B$, where $B := \{b_*, b_1, \dots, b_k\}$ is a set of $k + 1$ fresh vertices disjoint from $A$;
- $E := R \;\cup\; \{(a, b_*) : a \in A\} \;\cup\; \bigcup_{r=1}^k \{(a, b_r) : a \in U_r\}$.

*Claim.*
1. $D(\mathbb{H})$ admits a semilattice polymorphism if and only if $\mathbb{H}$ admits a semilattice polymorphism.
2. If $\mathbb{H}$ admits a rooted-tree semilattice polymorphism of height $h$, then $D(\mathbb{H})$ admits a rooted-tree semilattice polymorphism of height $h + 1$.
3. $D(\mathbb{H})$ is connected (diameter at most $4$ in the underlying undirected graph). If $(A, R)$ is irreflexive, so is $D(\mathbb{H})$. If $(A, R)$ is a DAG of longest directed path length $d \ge 0$, then $D(\mathbb{H})$ is a DAG of longest directed path length $d + 1$.

*Proof.*

**($\Rightarrow$ in (1)).** Suppose $f : V^2 \to V$ is a semilattice polymorphism of $D(\mathbb{H})$. Notice that every arc in $E$ has its tail in $A$ (vertices in $B$ have out-degree $0$), so $N^-(b_*) = A$ and $N^-(b_r) = U_r$ for every $1 \le r \le k$.
- *Closure of $A$:* For any $a_1, a_2 \in A$, we have $(a_1, b_*), (a_2, b_*) \in E$. By homomorphism and idempotency ($f(b_*, b_*) = b_*$), $(f(a_1, a_2), b_*) \in E$, so $f(a_1, a_2) \in N^-(b_*) = A$.
- Therefore the restriction $g := f|_{A \times A} : A^2 \to A$ is well-defined and inherits idempotency, commutativity, and associativity from $f$.
- *Preservation of $R$:* For any $(a_1, a_2), (a_3, a_4) \in R \subseteq E$, homomorphism gives $(g(a_1, a_3), g(a_2, a_4)) \in E \cap (A \times A) = R$.
- *Preservation of $U_r$ ($1 \le r \le k$):* For any $a_1, a_2 \in U_r$, we have $(a_1, b_r), (a_2, b_r) \in E$. By homomorphism and idempotency ($f(b_r, b_r) = b_r$), $(g(a_1, a_2), b_r) \in E$, so $g(a_1, a_2) \in N^-(b_r) = U_r$.

Hence $g$ is a semilattice polymorphism of $\mathbb{H}$.

**($\Leftarrow$ in (1) and (2)).** Suppose $g : A^2 \to A$ is a semilattice polymorphism of $\mathbb{H}$. Define $f : V^2 \to V$ by:
$$f(x, y) := \begin{cases} g(x, y) & \text{if } x, y \in A, \\ x & \text{if } x = y \in B, \\ b_* & \text{otherwise (i.e., } x \neq y \text{ and } \{x, y\} \cap B \neq \emptyset\text{).} \end{cases}$$

- *Idempotency and commutativity:* Immediate from idempotency and commutativity of $g$ and symmetry of the definition.
- *Associativity:* Let $x, y, z \in V$.
  - If $x, y, z \in A$: $f(f(x, y), z) = g(g(x, y), z) = g(x, g(y, z)) = f(x, f(y, z))$.
  - If $x = y = z \in B$: both $f(f(x, y), z)$ and $f(x, f(y, z))$ equal $x$.
  - Otherwise, $\{x, y, z\} \cap B \neq \emptyset$ and not all three of $x, y, z$ are equal. We verify that both $f(f(x, y), z)$ and $f(x, f(y, z))$ equal $b_*$:
    - *Case A:* $x, y \in A$ and $z \in B$. Then $f(x, y) = g(x, y) \in A \neq z$, so $f(f(x, y), z) = b_*$. Also $y \neq z$ and $z \in B$ give $f(y, z) = b_* \in B$, and $x \in A \implies x \neq b_*$, so $f(x, f(y, z)) = b_*$.
    - *Case B:* $y, z \in A$ and $x \in B$. Symmetrically, $f(x, y) = b_* \neq z$ (since $z \in A$) gives $f(f(x, y), z) = b_*$, and $f(y, z) = g(y, z) \in A \neq x$ gives $f(x, f(y, z)) = b_*$.
    - *Case C:* $x, z \in A$ and $y \in B$. Then $f(x, y) = b_* \neq z \implies f(f(x, y), z) = b_*$, and $f(y, z) = b_* \neq x \implies f(x, f(y, z)) = b_*$.
    - *Case D:* At least two of $x, y, z$ lie in $B$, and not all three are equal. Note that for every $w \in V$, $f(b_*, w) = f(w, b_*) = b_*$ (if $w = b_*$ by idempotency, else by the third clause).
      - If $x = y \in B$, then $z \neq x$, so $f(f(x, y), z) = f(x, z) = b_*$ and $f(x, f(y, z)) = f(x, b_*) = b_*$.
      - If $y = z \in B$, then $x \neq y$, so $f(f(x, y), z) = f(b_*, z) = b_*$ and $f(x, f(y, z)) = f(x, y) = b_*$.
      - If $x \neq y$ and $y \neq z$, then at least one of $x, y$ lies in $B$ (since at least two of $x, y, z$ lie in $B$) so $f(x, y) = b_*$, whence $f(f(x, y), z) = f(b_*, z) = b_*$; and at least one of $y, z$ lies in $B$ so $f(y, z) = b_*$, whence $f(x, f(y, z)) = f(x, b_*) = b_*$.
- *Homomorphism ($D(\mathbb{H})^2 \to D(\mathbb{H})$):* Let $(u_1, v_1), (u_2, v_2) \in E$. Because every arc of $E$ starts in $A$, we have $u_1, u_2 \in A$, so $f(u_1, u_2) = g(u_1, u_2) \in A$.
  - If $v_1, v_2 \in A$: then $(u_1, v_1), (u_2, v_2) \in R$, so $(f(u_1, u_2), f(v_1, v_2)) = (g(u_1, u_2), g(v_1, v_2)) \in R \subseteq E$.
  - If $v_1 = v_2 = b_r$ for some $1 \le r \le k$: then $u_1, u_2 \in U_r$, so $g(u_1, u_2) \in U_r$ and $f(b_r, b_r) = b_r$, giving $(g(u_1, u_2), b_r) \in E$.
  - In every remaining case, either $v_1 = v_2 = b_*$ or ($v_1 \neq v_2$ and $\{v_1, v_2\} \cap B \neq \emptyset$); hence $f(v_1, v_2) = b_*$, and since $f(u_1, u_2) \in A$, we have $(f(u_1, u_2), b_*) \in A \times \{b_*\} \subseteq E$.
- *Rooted-tree height (claim (2)):* If $g = \mathrm{lca}_{T_A}$ for a rooted tree $T_A$ on $A$ of height $h$ with root $r_A$, form the rooted tree $T$ on $V = A \sqcup B$ with new root $b_*$ whose children are $r_A$ and $b_1, \dots, b_k$ (each $b_r$ being a leaf at depth $1$), keeping $T_A$ unchanged as the subtree rooted at $r_A$. Then $\mathrm{lca}_T$ coincides identically with the operation $f$ defined above, and $T$ has height $h + 1$.

**(3) Graph properties.**
- *Connectedness:* Every $a \in A$ has the arc $(a, b_*)$, and every $b_r$ ($1 \le r \le k$) has at least one incoming arc from some $a \in U_r$ (as $U_r \neq \emptyset$), which in turn reaches $b_*$. Thus every vertex in $V$ is at undirected distance at most $2$ from $b_*$.
- *Irreflexivity:* Every arc outside $R$ runs from $A$ to $B$ with $A \cap B = \emptyset$, so $D(\mathbb{H})$ has a loop iff $(A, R)$ has a loop.
- *DAG depth:* Because vertices in $B$ have out-degree $0$, any directed walk in $D(\mathbb{H})$ visits $B$ at most once (at its last vertex). Hence if $(A, R)$ is acyclic with longest directed path length $d$, then $D(\mathbb{H})$ is acyclic, every directed path has length at most $d + 1$, and any length-$d$ directed path in $(A, R)$ ends in $A$ and extends via its arc to $b_*$ to a directed path of length $d + 1$. $\square$

---

### Lemma 3 (Encoding Distinct-Variable NAE-3SAT into One Binary Relation + Unary Pairs)

Let $\Phi$ be any instance of Distinct-Variable NAE-3SAT with $n \ge 3$ variables $v_1, \dots, v_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$, where each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$ has literals over three pairwise distinct variables $i_{j,1}, i_{j,2}, i_{j,3} \in \{1, \dots, n\}$.

Construct the finite relational structure $\mathbb{H}(\Phi) = \langle A; R, \mathcal{U} \rangle$ as follows:
- **Universe $A := L \sqcup W$** ($2n + 3m + 2$ elements):
  $$L := \{\bot_V\} \sqcup \{p_i, q_i : 1 \le i \le n\}, \qquad W := \{\bot_C\} \sqcup \{x_j, y_j, z_j : 1 \le j \le m\}.$$
- **Unary relations $\mathcal{U}$** ($n + 3m$ nonempty $2$-element subsets of $A$):
  - For each variable $i \in \{1, \dots, n\}$: $U_{\mathrm{var}, i} := \{p_i, q_i\}$.
  - For each clause $j \in \{1, \dots, m\}$: $U_{j,1} := \{x_j, y_j\}$, $U_{j,2} := \{y_j, z_j\}$, $U_{j,3} := \{z_j, x_j\}$.
- **Single binary relation $R \subseteq L \times W$** ($2n + 9m + 1$ arcs):
  - *Absorber arcs:* $(\bot_V, w)$ for all $w \in W$, and $(u, \bot_C)$ for all $u \in L$.
  - *Clause-variable arcs:* For each clause $j \in \{1, \dots, m\}$, denote the three ordered clause pairs by
    $$(c_{j,1}, d_{j,1}) := (x_j, y_j), \qquad (c_{j,2}, d_{j,2}) := (y_j, z_j), \qquad (c_{j,3}, d_{j,3}) := (z_j, x_j).$$
    For each $t \in \{1, 2, 3\}$ with variable $i = i_{j,t}$:
    - if $\ell_{j,t} = v_i$ (positive), add $(p_i, c_{j,t})$ and $(q_i, d_{j,t})$ to $R$;
    - if $\ell_{j,t} = \neg v_i$ (negative), add $(p_i, d_{j,t})$ and $(q_i, c_{j,t})$ to $R$.

*Claim.*
1. $\mathbb{H}(\Phi)$ admits a semilattice polymorphism if and only if $\Phi$ is NAE-satisfiable.
2. Whenever $\Phi$ is NAE-satisfiable, $\mathbb{H}(\Phi)$ admits a rooted-tree semilattice polymorphism of height $4$.
3. $(A, R)$ is a bipartite irreflexive DAG of longest directed path length $1$.

*Proof.*

**(3)** Every arc of $R$ goes from $L$ to $W$ with $L \cap W = \emptyset$, and $R$ is nonempty (e.g., $(\bot_V, \bot_C) \in R$). Thus $(A, R)$ is irreflexive, bipartite, and acyclic with longest directed path length $1$.

**($\Rightarrow$ in (1)).** Suppose $g : A^2 \to A$ is a semilattice polymorphism of $\mathbb{H}(\Phi)$.
- For each variable $i \in \{1, \dots, n\}$, preservation of $U_{\mathrm{var}, i} = \{p_i, q_i\}$ forces $g(p_i, q_i) \in \{p_i, q_i\}$. Define $\tau : \{v_1, \dots, v_n\} \to \{0, 1\}$ by
  $$\tau(v_i) := \begin{cases} 1 & \text{if } g(p_i, q_i) = p_i, \\ 0 & \text{if } g(p_i, q_i) = q_i. \end{cases}$$
- Fix any clause $j \in \{1, \dots, m\}$ and any position $t \in \{1, 2, 3\}$, with variable $i = i_{j,t}$. Preservation of $U_{j,t} = \{c_{j,t}, d_{j,t}\}$ forces $g(c_{j,t}, d_{j,t}) \in \{c_{j,t}, d_{j,t}\}$.
  Because the three variables $i_{j,1}, i_{j,2}, i_{j,3}$ in clause $C_j$ are **pairwise distinct**, variable $i$ contributes arcs into $\{x_j, y_j, z_j\}$ **only** at position $t$. Consequently:
  - If $\ell_{j,t} = v_i$ (positive), then $R \cap (\{p_i, q_i\} \times \{c_{j,t}, d_{j,t}\}) = \{(p_i, c_{j,t}), (q_i, d_{j,t})\}$. Applying $g$ to these two arcs gives $(g(p_i, q_i), g(c_{j,t}, d_{j,t})) \in R \cap (\{p_i, q_i\} \times \{c_{j,t}, d_{j,t}\})$, so:
    $$g(c_{j,t}, d_{j,t}) = c_{j,t} \iff g(p_i, q_i) = p_i \iff \tau(\ell_{j,t}) = 1,$$
    and $g(c_{j,t}, d_{j,t}) = d_{j,t} \iff \tau(\ell_{j,t}) = 0$.
  - If $\ell_{j,t} = \neg v_i$ (negative), then $R \cap (\{p_i, q_i\} \times \{c_{j,t}, d_{j,t}\}) = \{(p_i, d_{j,t}), (q_i, c_{j,t})\}$. Applying $g$ to these two arcs gives $(g(p_i, q_i), g(d_{j,t}, c_{j,t})) \in R$, and using commutativity $g(d_{j,t}, c_{j,t}) = g(c_{j,t}, d_{j,t})$ we obtain:
    $$g(c_{j,t}, d_{j,t}) = c_{j,t} \iff g(p_i, q_i) = q_i \iff \tau(v_i) = 0 \iff \tau(\ell_{j,t}) = 1,$$
    and $g(c_{j,t}, d_{j,t}) = d_{j,t} \iff \tau(\ell_{j,t}) = 0$.
- Now apply **associativity** (and commutativity) of $g$ to $(x_j, y_j, z_j)$:
  - If $\tau(\ell_{j,1}) = \tau(\ell_{j,2}) = \tau(\ell_{j,3}) = 1$, then $g(x_j, y_j) = x_j$, $g(y_j, z_j) = y_j$, and $g(z_j, x_j) = z_j$. Then
    $$g(g(x_j, y_j), z_j) = g(x_j, z_j) = g(z_j, x_j) = z_j, \qquad g(x_j, g(y_j, z_j)) = g(x_j, y_j) = x_j \neq z_j,$$
    contradicting associativity.
  - If $\tau(\ell_{j,1}) = \tau(\ell_{j,2}) = \tau(\ell_{j,3}) = 0$, then $g(x_j, y_j) = y_j$, $g(y_j, z_j) = z_j$, and $g(z_j, x_j) = x_j$. Then
    $$g(g(x_j, y_j), z_j) = g(y_j, z_j) = z_j, \qquad g(x_j, g(y_j, z_j)) = g(x_j, z_j) = x_j \neq z_j,$$
    contradicting associativity.

Hence every clause $C_j$ is NAE-satisfied by $\tau$.

**($\Leftarrow$ in (1) and (2)).** Suppose $\tau : \{v_1, \dots, v_n\} \to \{0, 1\}$ NAE-satisfies $\Phi$. We construct a rooted tree $T_A$ on $A = L \sqcup W$ of height $4$ as follows:
- **Root (depth $0$):** $\bot_V$.
- **Variable branches (depths $1, 2$):** For each $i \in \{1, \dots, n\}$, attach a $2$-vertex chain directly above $\bot_V$:
  - if $\tau(v_i) = 1$: $\bot_V \to p_i \to q_i$;
  - if $\tau(v_i) = 0$: $\bot_V \to q_i \to p_i$.
- **Clause trunk (depth $1$):** Attach $\bot_C$ as a child of $\bot_V$.
- **Clause branches (depths $2, 3, 4$):** For each $j \in \{1, \dots, m\}$, orient the three pairs of $\{x_j, y_j, z_j\}$ by declaring $c_{j,t} \prec_j d_{j,t}$ if $\tau(\ell_{j,t}) = 1$ and $d_{j,t} \prec_j c_{j,t}$ if $\tau(\ell_{j,t}) = 0$ (for $t = 1, 2, 3$). Because $(\tau(\ell_{j,1}), \tau(\ell_{j,2}), \tau(\ell_{j,3})) \notin \{(0,0,0), (1,1,1)\}$, this orientation on $\{x_j, y_j, z_j\}$ is an acyclic tournament on $3$ vertices, hence a unique strict total order $w_{j,1} \prec_j w_{j,2} \prec_j w_{j,3}$ on $\{x_j, y_j, z_j\}$. Attach the $3$-vertex chain $\bot_C \to w_{j,1} \to w_{j,2} \to w_{j,3}$ directly above $\bot_C$.

Clearly $T_A$ is a rooted tree on $A$ of height $4$ (since $m \ge 1$). Set $g := \mathrm{lca}_{T_A} : A^2 \to A$. By Fact 1, $g$ is idempotent, commutative, and associative. Observe that:
- For $u_1, u_2 \in L$: $g(u_1, u_2) \in L$; specifically, if $u_1, u_2$ lie in the same variable chain $\{p_i, q_i\}$ then $g(u_1, u_2)$ is the shallower vertex ($p_i$ if $\tau(v_i)=1$, $q_i$ if $\tau(v_i)=0$ when $u_1 \neq u_2$), and in all other cases $g(u_1, u_2) = \bot_V$.
- For $w_1, w_2 \in W$: $g(w_1, w_2) \in W$; specifically, if $w_1, w_2$ lie in the same clause chain $\{x_j, y_j, z_j\}$ then $g(w_1, w_2) = \min_{\prec_j}(w_1, w_2)$, and in all other cases $g(w_1, w_2) = \bot_C$.

We check preservation of every relation of $\mathbb{H}(\Phi)$:
- **Unary relations $\mathcal{U}$:** Each $U_{\mathrm{var}, i} = \{p_i, q_i\}$ is a chain in $T_A$, so $g(p_i, q_i) \in \{p_i, q_i\}$. Each $U_{j,t} = \{c_{j,t}, d_{j,t}\}$ is a $2$-element subset of the chain $\{x_j, y_j, z_j\}$ in $T_A$, so $g(c_{j,t}, d_{j,t}) \in \{c_{j,t}, d_{j,t}\}$.
- **Binary relation $R \subseteq L \times W$:** Let $(u_1, w_1), (u_2, w_2) \in R$. Then $u := g(u_1, u_2) \in L$ and $w := g(w_1, w_2) \in W$.
  - *Case 1:* $u = \bot_V$. Then $(u, w) = (\bot_V, w) \in \{\bot_V\} \times W \subseteq R$.
  - *Case 2:* $w = \bot_C$. Then $(u, w) = (u, \bot_C) \in L \times \{\bot_C\} \subseteq R$.
  - *Case 3:* $u \neq \bot_V$ and $w \neq \bot_C$. By the structure of $T_A$, $u_1, u_2$ must belong to the same variable pair $\{p_i, q_i\}$ (for a unique $i \in \{1, \dots, n\}$), and $w_1, w_2$ must belong to the same clause triple $\{x_j, y_j, z_j\}$ (for a unique $j \in \{1, \dots, m\}$). Since $(u_1, w_1) \in R$, variable $i$ appears in clause $C_j$, and since the three variables in $C_j$ are pairwise distinct, it appears at a unique position $t \in \{1, 2, 3\}$.
    - If $(u_1, w_1) = (u_2, w_2)$, then $(u, w) = (u_1, w_1) \in R$.
    - Otherwise $(u_1, w_1)$ and $(u_2, w_2)$ are the two distinct arcs between $\{p_i, q_i\}$ and $\{c_{j,t}, d_{j,t}\}$:
      - If $\ell_{j,t} = v_i$: the two arcs are $(p_i, c_{j,t})$ and $(q_i, d_{j,t})$. If $\tau(v_i) = 1$, then $u = p_i$ and $c_{j,t} \prec_j d_{j,t}$ so $w = c_{j,t}$, giving $(p_i, c_{j,t}) \in R$; if $\tau(v_i) = 0$, then $u = q_i$ and $d_{j,t} \prec_j c_{j,t}$ so $w = d_{j,t}$, giving $(q_i, d_{j,t}) \in R$.
      - If $\ell_{j,t} = \neg v_i$: the two arcs are $(p_i, d_{j,t})$ and $(q_i, c_{j,t})$. If $\tau(v_i) = 1$, then $\tau(\ell_{j,t}) = 0$, so $u = p_i$ and $d_{j,t} \prec_j c_{j,t}$ giving $w = d_{j,t}$ and $(p_i, d_{j,t}) \in R$; if $\tau(v_i) = 0$, then $\tau(\ell_{j,t}) = 1$, so $u = q_i$ and $c_{j,t} \prec_j d_{j,t}$ giving $w = c_{j,t}$ and $(q_i, c_{j,t}) \in R$.

Thus $g$ is a height-$4$ rooted-tree semilattice polymorphism of $\mathbb{H}(\Phi)$. $\square$

---

## 3. Main Theorem and Corollaries

### Theorem 1 (Main Result)

*Deciding whether a finite digraph $D = \langle V, A \rangle$ admits a (not necessarily conservative) semilattice polymorphism is $\mathrm{NP}$-complete. Moreover, $\mathrm{NP}$-completeness holds even when restricted to connected, irreflexive DAGs of longest directed path length $2$ whose core is the transitive tournament $\vec{T}_3$, and even for the promise problem of distinguishing digraphs admitting a height-$5$ rooted-tree semilattice polymorphism from digraphs admitting no semilattice polymorphism.*

*Proof.*
- **Membership in $\mathrm{NP}$:** Given $D = \langle V, A \rangle$ with $|V| = N$, a candidate binary operation $f : V^2 \to V$ is specified by an $N \times N$ table of $O(N^2 \log N)$ bits. Checking idempotency ($N$ checks), commutativity ($N^2$ checks), associativity ($N^3$ checks), and homomorphism $D^2 \to D$ ($|A|^2 \le N^4$ checks) takes deterministic $O(N^4)$ time.
- **$\mathrm{NP}$-hardness:** Given an instance $\Phi$ of Distinct-Variable NAE-3SAT ($n \ge 3$ variables, $m \ge 1$ clauses), let $D(\Phi) := D(\mathbb{H}(\Phi))$ be the composition of Lemma 3 and Lemma 2.
  - *Size and polynomial computability:*
    $$|V(D(\Phi))| = (2n + 3m + 2) + (n + 3m + 1) = 3n + 6m + 3,$$
    $$|A(D(\Phi))| = (2n + 9m + 1) + (2n + 3m + 2) + 2(n + 3m) = 6n + 18m + 3.$$
    (In $R$, the absorber arcs $(\bot_V, w)$ and $(u, \bot_C)$ share the single arc $(\bot_V, \bot_C)$, giving $(3m+1)+(2n+1)-1 = 2n+3m+1$ absorber arcs, plus $6m$ pairwise disjoint clause-variable arcs since the three variables in each clause are distinct.) Clearly $D(\Phi)$ is computable in deterministic linear time.
  - *Correctness and promise gap:* By Lemmas 2 and 3:
    - If $\Phi$ is NAE-satisfiable, then $\mathbb{H}(\Phi)$ admits a height-$4$ rooted-tree semilattice polymorphism, hence $D(\Phi)$ admits a height-$5$ rooted-tree semilattice polymorphism.
    - If $\Phi$ is not NAE-satisfiable, then $\mathbb{H}(\Phi)$ admits no semilattice polymorphism, hence $D(\Phi)$ admits no semilattice polymorphism.
  - *Digraph structure:* By Lemmas 2(3) and 3(3), $D(\Phi)$ is connected, irreflexive, and a DAG of longest directed path length $2$. Furthermore, the map $\rho : V(D(\Phi)) \to \{\bot_V, \bot_C, b_*\}$ sending $L \mapsto \bot_V$, $W \mapsto \bot_C$, and $B \mapsto b_*$ is a retraction onto the induced subdigraph on $\{\bot_V, \bot_C, b_*\}$, whose arc set is $\{(\bot_V, \bot_C), (\bot_V, b_*), (\bot_C, b_*)\} \cong \vec{T}_3$. Since $\vec{T}_3$ is an irreflexive $3$-clique (hence has no homomorphism to any strictly smaller irreflexive digraph), $\mathrm{core}(D(\Phi)) \cong \vec{T}_3$.

Combining with Lemma 1 completes the proof. $\square$

---

### Corollary 1 (Complete Signature Dichotomy for Semilattice Polymorphisms)

*Fix any finite relational signature $\sigma = (r_1, \dots, r_s)$ with $s \ge 1$ and $r_i \ge 1$. Deciding whether a finite $\sigma$-structure $\mathbb{H} = \langle V; R_1, \dots, R_s \rangle$ admits a (not necessarily conservative) semilattice polymorphism is:*
1. *trivially in $\mathrm{P}$ (every instance is a YES-instance) if $r_i = 1$ for all $1 \le i \le s$;*
2. *$\mathrm{NP}$-complete if $r_{i^*} \ge 2$ for at least one $i^* \in \{1, \dots, s\}$.*

*Proof.*
1. If every $R_i$ is unary ($R_i \subseteq V$), choose any total order $\le$ on $V$ and set $f(x, y) := \min_{\le}(x, y)$. Then $f$ is a semilattice operation, and for every $i$ and every $x, y \in R_i$, $f(x, y) \in \{x, y\} \subseteq R_i$.
2. Membership in $\mathrm{NP}$ holds for any fixed signature $\sigma$: checking a candidate table $f : V^2 \to V$ against each $R_i$ takes $O(|R_i|^2 \cdot r_i)$ time, polynomial in the input size. For $\mathrm{NP}$-hardness, reduce from Theorem 1: given a finite digraph $D = \langle V, A \rangle$, construct the $\sigma$-structure $\mathbb{H} = \langle V; R_1, \dots, R_s \rangle$ by setting
   $$R_{i^*} := \bigl\{(\underbrace{a, \dots, a}_{r_{i^*} - 2}, u, v) : a \in V,\; (u, v) \in A\bigr\},$$
   and $R_j := V^{r_j}$ (the full relation) for every $j \neq i^*$. (Since $r_{i^*}$ is fixed in $\sigma$, $|R_{i^*}| = |V| \cdot |A|$ for $r_{i^*} \ge 3$ and $R_{i^*} = A$ for $r_{i^*} = 2$, and $|R_j| = |V|^{r_j}$ is polynomial in $|V|$.) Every operation $f : V^2 \to V$ preserves every full relation $V^{r_j}$.
   - If $f$ is a semilattice polymorphism of $D$, then for any $(a, \dots, a, u_1, v_1), (b, \dots, b, u_2, v_2) \in R_{i^*}$, we have $f(a, b) \in V$ and $(f(u_1, u_2), f(v_1, v_2)) \in A$, so $(f(a,b), \dots, f(a,b), f(u_1, u_2), f(v_1, v_2)) \in R_{i^*}$.
   - Conversely, if $f$ is a semilattice polymorphism of $\mathbb{H}$, fix any $a \in V$ (nonempty). For any $(u_1, v_1), (u_2, v_2) \in A$, both $(a, \dots, a, u_1, v_1)$ and $(a, \dots, a, u_2, v_2)$ lie in $R_{i^*}$; applying $f$ and using $f(a, a) = a$ yields $(a, \dots, a, f(u_1, u_2), f(v_1, v_2)) \in R_{i^*}$, hence $(f(u_1, u_2), f(v_1, v_2)) \in A$. $\square$

---

### Proposition 1 (Analytical Barrier Against Singleton Arc + Associativity Consistency)

Consider the standard $O(|V|^7)$ local-consistency relaxation **$\mathrm{SAC}$** (Singleton Arc + Associativity Consistency) on domain tables $L : V \times V \to \mathcal{P}(V)$ with $L[i, i] = \{i\}$ and $L[i, j] = L[j, i]$:
- Let $\mathrm{PROP}(D, L)$ iterate to a fixed point the filtering rules:
  1. *(Homomorphism arc consistency)* For all $(u_1, v_1), (u_2, v_2) \in A$:
     - if $\{u_1, u_2\} = \{v_1, v_2\}$, filter $L[u_1, u_2]$ to $\{x \in L[u_1, u_2] : (x, x) \in A\}$;
     - otherwise, filter $L[u_1, u_2]$ to $\{x \in L[u_1, u_2] : \exists y \in L[v_1, v_2],\, (x, y) \in A\}$ and $L[v_1, v_2]$ symmetrically.
  2. *(3-variable associativity consistency)* For all $i, j, k \in V$: set $\mathrm{lhs} := \bigcup_{a \in L[i, j]} L[a, k]$, $\mathrm{rhs} := \bigcup_{b \in L[j, k]} L[i, b]$, and $I := \mathrm{lhs} \cap \mathrm{rhs}$; filter $L[i, j]$ to $\{a \in L[i, j] : L[a, k] \cap I \neq \emptyset\}$ and $L[j, k]$ to $\{b \in L[j, k] : L[i, b] \cap I \neq \emptyset\}$; if after filtering $L[i, j] = \{a\}$ and $L[j, k] = \{b\}$ are singletons, replace both $L[a, k]$ and $L[i, b]$ by $L[a, k] \cap L[i, b]$.
  $\mathrm{PROP}(D, L)$ returns `FAIL` if any entry becomes empty, and otherwise the resulting fixed-point table.
- Let $\mathrm{SAC}(D)$ start from $L^{(0)}[i, i] = \{i\}$, $L^{(0)}[i, j] = V$ ($i \neq j$), apply $\mathrm{PROP}$, and repeatedly restrict each $L[i, j]$ to $\{v \in L[i, j] : \mathrm{PROP}(D, L|_{[i,j] \leftarrow \{v\}}) \neq \mathrm{FAIL}\}$ (interleaved with $\mathrm{PROP}$) until convergence.

*Claim.* For **every** Distinct-Variable NAE-3SAT instance $\Phi$ (whether satisfiable or unsatisfiable), $\mathrm{SAC}(D(\Phi))$ terminates with a nonempty fixed point (`SAC = 1`). In particular, for the $3$-variable, $4$-clause unsatisfiable instance $\Phi_{\mathrm{UNSAT}}$ of Lemma 1, the $36$-vertex, $93$-arc connected irreflexive DAG $D(\Phi_{\mathrm{UNSAT}})$ is an explicit **$\mathrm{SAC}$ false positive** ($\mathrm{SAC} = 1$, yet no semilattice polymorphism exists).

*Proof.* Define the sub-domain table $M$ on $V = L \sqcup W \sqcup B$ by:
- $M[v, v] := \{v\}$ for all $v \in V$;
- $M[p_i, q_i] = M[q_i, p_i] := \{p_i, q_i\}$ for all $1 \le i \le n$;
- $M[x_j, y_j] = \{x_j, y_j\}$, $M[y_j, z_j] = \{y_j, z_j\}$, $M[z_j, x_j] = \{z_j, x_j\}$ (and symmetric entries) for all $1 \le j \le m$;
- For every remaining unordered pair $\{u, v\}$ ($u \neq v$):
  $$M[u, v] := \begin{cases} \{b_*\} & \text{if } \{u, v\} \cap B \neq \emptyset, \\ \{\bot_C\} & \text{if } u, v \in W \text{ (in different clause blocks, or one is } \bot_C\text{)}, \\ \{\bot_V\} & \text{otherwise (both in } L \text{ outside a variable pair, or one in } L \text{ and one in } W\text{).} \end{cases}$$

Observe that every pair in $M$ is either a singleton or one of the $n + 3m$ size-$2$ pairs $\{p_i, q_i\}$ or $\{c_{j,t}, d_{j,t}\}$.

We first verify that $\mathrm{PROP}(D(\Phi), M) = M$ and that for every $(u, v)$ and every $w \in M[u, v]$, $\mathrm{PROP}(D(\Phi), M|_{[u,v]\leftarrow \{w\}}) \neq \mathrm{FAIL}$.
- If $|M[u, v]| = 1$, then $M|_{[u,v]\leftarrow \{w\}} = M$, so it suffices to check $M$ itself and the $2(n + 3m)$ singleton restrictions on size-$2$ pairs.
- If we restrict either $M[p_i, q_i] \leftarrow \{p_i\}$ (or $\{q_i\}$), or $M[c_{j,t}, d_{j,t}] \leftarrow \{c_{j,t}\}$ (or $\{d_{j,t}\}$): let $i \in \{1, \dots, n\}$ be the unique variable associated with that restriction (namely $i = i_{j,t}$ in the second case), and define $M'$ from $M$ by fixing $M'[p_i, q_i]$ to the corresponding singleton (matching a single-variable truth bit $b \in \{0, 1\}$ for $v_i$) and fixing $M'[c_{j', t'}, d_{j', t'}]$ to the unique matching singleton in every clause $C_{j'}$ containing $v_i$ at position $t'$. Clearly $M' \subseteq M|_{[u,v]\leftarrow \{w\}}$ is nonempty, and because the three variables in every clause $C_{j'}$ are pairwise distinct, **at most one** of the three pairs in each clause triple $\{x_{j'}, y_{j'}, z_{j'}\}$ is a singleton in $M'$; the other two remain of size $2$.
- Now check that $M'$ is an **exact fixed point** of every filtering step of $\mathrm{PROP}$ (and the identical argument shows $M$ itself is an exact fixed point):
  1. *Homomorphism:* Every arc has tail in $L \sqcup W$. Note first that in any irreflexive DAG, no pair of arcs $(u_1, v_1), (u_2, v_2) \in A$ ever satisfies $\{u_1, u_2\} = \{v_1, v_2\}$ (since $u_1 = v_1$ is a loop and $u_1 = v_2, u_2 = v_1$ is a directed $2$-cycle), so the loop-check branch of $\mathrm{PROP}$ never triggers. For any two arcs whose tails or heads lie in singleton absorber entries ($\bot_V, \bot_C, b_*$), the exact case analysis of Lemmas 2 and 3 verifies that the absorber arc is present in $E$. For arcs between $\{p_{i'}, q_{i'}\}$ and $\{c_{j',t'}, d_{j',t'}\}$: if $i' = i$, both endpoints are matched singletons forming an arc in $E$; if $i' \neq i$, both pairs retain size $2$ and each value is supported by its matched arc in $E$. For arcs $(a_1, b_r), (a_2, b_r)$ ($b_r \in B \setminus \{b_*\}$), $M'[a_1, a_2] \subseteq N^-(b_r)$ by construction.
  2. *Associativity:* Let $a, b, c \in V$.
     - *Case $|\{a, b, c\}| \le 2$:* If $a = b = c$, associativity is trivial. Otherwise $\{a, b, c\} = \{u, v\}$ with $u \neq v$. If $M'[u, v] = \{u, v\}$ (size $2$), then every ordering of $(u, u, v)$ has at least one size-$2$ operand among $M'[a, b], M'[b, c]$, and both $\mathrm{lhs}$ and $\mathrm{rhs}$ equal $\{u, v\}$ (supporting both $u$ and $v$). If $M'[u, v] = \{\alpha\}$ (size $1$), then by construction $\alpha \in \{u, v, \bot_V, \bot_C, b_*\}$ satisfies $M'[u, \alpha] = M'[v, \alpha] = \{\alpha\}$, so every ordering yields $\{\alpha\} = \{\alpha\}$.
     - *Case $|\{a, b, c\}| = 3$ and $\{a, b, c\} \neq \{x_{j'}, y_{j'}, z_{j'}\}$ for all $j'$:* Either all three pairs among $\{a, b, c\}$ are singletons agreeing with the rooted-tree LCA of Lemmas 2–3 (hence associative), or exactly one pair is a size-$2$ block $\{r, s\}$ (either $\{p_{i'}, q_{i'}\}$ or a pair inside some clause triple) while the third element $t$ lies outside that block's branch, so $M'[r, t] = M'[s, t] = \{\alpha\}$ for a single tree ancestor $\alpha \in \{\bot_V, \bot_C, b_*\}$ satisfying $M'[r, \alpha] = M'[s, \alpha] = \{\alpha\}$. Then for every permutation of $(r, s, t)$, both $\mathrm{lhs}$ and $\mathrm{rhs}$ equal $\{\alpha\}$, every element of $M'[r, s]$ is supported, and at most one of $M'[a, b], M'[b, c]$ is a singleton whenever $\{r, s\}$ appears among them (when neither is $\{r, s\}$, both equal $\{\alpha\}$ and $M'[\alpha, s] = M'[r, \alpha] = \{\alpha\}$).
     - *Case $\{a, b, c\} = \{x_{j'}, y_{j'}, z_{j'}\}$ ($a, b, c$ pairwise distinct):* At most one of the three pairs in $M'$ is a singleton (say $M'[x_{j'}, y_{j'}] = \{x_{j'}\}$, up to symmetry), while the other two remain $\{y_{j'}, z_{j'}\}$ and $\{z_{j'}, x_{j'}\}$. Consider the two linear orders $x_{j'} < y_{j'} < z_{j'}$ and $z_{j'} < x_{j'} < y_{j'}$ on $\{x_{j'}, y_{j'}, z_{j'}\}$: both are valid semilattices agreeing with $x_{j'} \wedge y_{j'} = x_{j'}$, and together their meets cover both values of $\{y_{j'}, z_{j'}\}$ and both values of $\{z_{j'}, x_{j'}\}$. Because every filtering step of $3$-variable associativity is sound for all semilattices on $\{x_{j'}, y_{j'}, z_{j'}\}$, no element of $M'$ is pruned, and since $a, b, c$ are pairwise distinct, at most one of $M'[a, b], M'[b, c]$ is a singleton, so the singleton-intersection rule never fires.

Finally, $\mathrm{PROP}$ is **monotone** on nonempty domain tables: if $\emptyset \neq N \subseteq L$ and $N$ is a fixed point of every $\mathrm{PROP}$ rule, then every filtering rule applied to $L$ preserves $N \subseteq L$ (including the singleton equality branch, since if $L[i, j] = \{a\}$ and $L[j, k] = \{b\}$ are singletons then $\emptyset \neq N[i, j] \subseteq \{a\}$ and $\emptyset \neq N[j, k] \subseteq \{b\}$ force $N[i, j] = \{a\}$, $N[j, k] = \{b\}$, and hence $N[a, k] = N[i, b] \subseteq L[a, k] \cap L[i, b]$). Consequently, if $M \subseteq L$, then for every $(u, v)$ and every $w \in M[u, v]$ we have $\emptyset \neq M' \subseteq M|_{[u,v]\leftarrow \{w\}} \subseteq L|_{[u,v]\leftarrow \{w\}}$, so $\emptyset \neq M' \subseteq \mathrm{PROP}(D(\Phi), L|_{[u,v]\leftarrow \{w\}})$, showing $M$ is preserved by every $\mathrm{SAC}$ iteration. Starting from $M \subseteq L^{(0)}$, induction yields $M \subseteq L_{\mathrm{SAC}}$, so $\mathrm{SAC}(D(\Phi))$ terminates with a nonempty fixed point. $\square$

---

## 4. Computational Verification (`verify.py`)

The accompanying zero-float, standard-library Python script `verify.py` independently verifies:
1. **Suite 1 (Lemma 1):** Exhaustive exact truth-table equivalence and pairwise-distinct-variable compliance of the 3-SAT $\to$ Distinct-Variable NAE-3SAT reduction across degenerate (empty/tautological/duplicate/1-/2-/3-literal) and 200 deterministic SAT & UNSAT 3-SAT instances.
2. **Suite 2 (Lemmas 2–3 & Theorem 1, $\Leftarrow$ direction):** Exact construction of $D(\Phi)$ and its height-$5$ rooted-tree LCA operation $f : V^2 \to V$ across 5 SAT instances (up to $n = 7, m = 6$, $60$ vertices, $153$ arcs — the Fano plane minus one hyperedge), exhaustively verifying all $|V|$ idempotency identities, $|V|^2$ commutativity identities, $|V|^3$ associativity triples, $|A|^2$ homomorphism arc-pairs, exact $|V| = 3n + 6m + 3$, $|A| = 6n + 18m + 3$, irreflexivity, connectedness, DAG longest directed path length $= 2$, retraction onto core $\vec{T}_3$, and tree height $= 5$.
3. **Suite 3 (Lemma 2 exhaustive check & Theorem 1, $\Rightarrow$ direction):**
   - Exhaustive backtracking over *all* semilattice operations on small structures $\mathbb{H} = \langle A; R, \mathcal{U} \rangle$ vs. $D(\mathbb{H})$ (both YES and NO cases, $|V(D(\mathbb{H}))| \le 7$).
   - Direct exact refutation of *every* semilattice polymorphism on the $36$-vertex, $93$-arc DAG $D(\Phi_{\mathrm{UNSAT}})$ by verifying exact in-neighborhoods $N^-(u_i) = \{p_i, q_i\}$, $N^-(c_{j,t}) = \{c_{j,t}, d_{j,t}\}$, exact matching restrictions between $\{p_i, q_i\}$ and $\{c_{j,t}, d_{j,t}\}$, and checking all $2^3 = 8$ forced clause-pair configurations for an explicit associativity contradiction.
4. **Suite 4 (Corollary 1 — Higher-Arity Padding):** Exact exhaustive semilattice verification for arities $r = 3, 4$ on small YES and NO digraphs ($n = 3, 4$).
5. **Suite 5 (Proposition 1 — $\mathrm{SAC}$ Invariant on $D(\Phi_{\mathrm{UNSAT}})$):** Direct execution of $\mathrm{PROP}$ on the invariant table $M$ (`36` vertices, `93` arcs) and on all $30$ singleton restrictions of its $15$ size-$2$ pairs, confirming `PROP(M) == M` and all $30/30$ singleton tests return nonempty consistent tables.
