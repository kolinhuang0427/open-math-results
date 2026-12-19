# Proof of the Finiteness Conjecture for Unsatisfiable Hitting Clause-Sets (`con:basicn` / `con:finhit`)

**Theorem.** Let $\Uclashns$ be the class of nonsingular unsatisfiable hitting boolean clause-sets, and for $k \in \mathbb{N} = \{1, 2, \dots\}$ let $\maxnhitdef(k) := \sup \{n(F) : F \in \Uclashnsi{\delta=k}\}$. Then $\maxnhitdef(1) = 0$ and
$$\maxnhitdef(k) \le 5k - 6 \qquad \text{for every integer } k \ge 2.$$
Consequently, for every $k \in \mathbb{N}$ we have $\maxnhitdef(k) < +\infty$ (settling `Conjecture con:basicn` of `arXiv:1604.01288v1` unconditionally), and $\Uclashnsi{\delta=k}$ contains only finitely many isomorphism types (settling `Conjecture con:finhit` of `arXiv:1408.0629v5` unconditionally).

The proof is completely self-contained and elementary.

---

## 1. Setup and Conventions

Let $F \in \Uclashns$ be a finite set of clash-free clauses ($C \cap \ol{C} = \emptyset$ for all $C \in F$) over variables $V := \var(F)$, with $n := |V|$, $m := |F|$, and $k := \delta(F) = m - n$. Here $\ol{x} = -x$ denotes literal complementation, $\lit(S) := \{v, \ol{v} : v \in S\}$ for $S \subseteq V$, and for $x \in \lit(V)$ and $v \in V$ we write
$$F_x := \{C \in F : x \in C\}, \qquad F[v] := F_v \cup F_{\ol{v}} = \{C \in F : v \in \var(C)\}.$$
Because clauses are clash-free, $F_v \cap F_{\ol{v}} = \emptyset$, and by nonsingularity $|F_v| \ge 2$ and $|F_{\ol{v}}| \ge 2$ (hence $|F[v]| \ge 4$) for every $v \in V$.

If $n = 0$, then $F = \{\bot\}$, giving $m = 1$ and $k = 1$. Assume from now on that $n \ge 1$. Then $\bot \notin F$: if $\bot \in F$, no other clause could clash with $\bot$, forcing $F = \{\bot\}$ and $n = 0$.

For each $C \in F$, let $B(C) \subseteq \{0, 1\}^V$ be the set of assignments falsifying $C$ (i.e., $\alpha(v) = 0$ if $v \in C$, and $\alpha(v) = 1$ if $\ol{v} \in C$). Because $C$ is clash-free, $|B(C)| = 2^{n - |C|}$, so $w_C := 2^{-|C|} = |B(C)| / 2^n > 0$. Because any two distinct clauses $C, D \in F$ clash ($C \cap \ol{D} \neq \emptyset$), the sets $B(C)$ are pairwise disjoint; because $F$ is unsatisfiable, they partition $\{0, 1\}^V$, and $\sum_{C \in F} w_C = 1$.

---

## 2. Fourier Orthogonality and Matching Bound

Equip $\mathbb{R}^F$ (of dimension $m$) with the positive-definite inner product
$$\langle f, g \rangle_w := \sum_{C \in F} w_C f(C) g(C).$$
For each $v \in V$, define $z_v : \{0, 1\}^V \to \{-1, +1\}$ by $z_v(\alpha) := 1 - 2\alpha(v)$, and define $u_v \in \mathbb{R}^F$ by
$$u_v(C) := \begin{cases} +1 & \text{if } v \in C, \\ -1 & \text{if } \ol{v} \in C, \\ 0 & \text{if } v \notin \var(C). \end{cases}$$
For every subset $S \subseteq V$, define $z_S(\alpha) := \prod_{v \in S} z_v(\alpha)$ (with $z_\emptyset \equiv 1$) and $u_S(C) := \prod_{v \in S} u_v(C)$ (with $u_\emptyset = \mathbf{1}$, the all-ones vector).

**Lemma 1 (Disjoint orthogonality).** For any two disjoint subsets $S, T \subseteq V$ ($S \cap T = \emptyset$) with $S \cup T \neq \emptyset$, we have $\langle u_S, u_T \rangle_w = 0$.

*Proof.* First observe that for every $R \subseteq V$ and every $C \in F$,
$$\sum_{\alpha \in B(C)} z_R(\alpha) = |B(C)|\, u_R(C).$$
Indeed, if $R \subseteq \var(C)$, then for every $\alpha \in B(C)$ and every $v \in R$ we have $z_v(\alpha) = u_v(C)$, so $z_R(\alpha) = u_R(C)$ is constant on $B(C)$. If instead there exists $v_0 \in R \setminus \var(C)$, then flipping coordinate $v_0$ is an involution on $B(C)$ that negates $z_R(\alpha)$, so the sum vanishes while $u_R(C) = 0$.

Now let $S, T \subseteq V$ be disjoint with $R := S \cup T \neq \emptyset$. For every $C \in F$, $u_S(C) u_T(C) = \prod_{v \in S} u_v(C) \prod_{v \in T} u_v(C) = u_R(C)$. Since $\{B(C) : C \in F\}$ partitions $\{0, 1\}^V$,
$$\langle u_S, u_T \rangle_w = \sum_{C \in F} \frac{|B(C)|}{2^n} u_R(C) = \frac{1}{2^n} \sum_{C \in F} \sum_{\alpha \in B(C)} z_R(\alpha) = \frac{1}{2^n} \sum_{\alpha \in \{0, 1\}^V} z_R(\alpha) = 0,$$
where the final sum vanishes because flipping any coordinate $v_0 \in R$ pairs all assignments with opposite signs of $z_R(\alpha)$. $\square$

Let $V_1 := \mathrm{span}(\{\mathbf{1}\} \cup \{u_v : v \in V\}) \subseteq \mathbb{R}^F$. By Lemma 1, the $n + 1$ vectors $\mathbf{1}$ and $u_v$ ($v \in V$) are pairwise orthogonal. Each is nonzero since $\langle \mathbf{1}, \mathbf{1} \rangle_w = 1 > 0$ and, for each $v \in V$, picking any $C \in F[v]$ gives $\langle u_v, u_v \rangle_w \ge w_C u_v(C)^2 = w_C > 0$. Thus $\dim(V_1) = n + 1$, and its orthogonal complement $V_1^\perp \subseteq \mathbb{R}^F$ satisfies
$$\dim(V_1^\perp) = m - n - 1 = k - 1.$$

Define a simple undirected graph $G = (V, E)$ by placing an edge $\{a, b\} \in E$ ($a \neq b$) if and only if both of the following hold:
1. $F[a] \cap F[b] \neq \emptyset$, and
2. none of $F[a] \subseteq F_b$, $F[a] \subseteq F_{\ol{b}}$, $F[b] \subseteq F_a$, $F[b] \subseteq F_{\ol{a}}$ holds.

**Lemma 2 (Matching bound).** Let $M \subseteq E$ be any matching in $G$ of size $t := |M|$. Then $t \le k - 1$.

*Proof.* For each edge $e = \{a, b\} \in M$, let
$$v_e := u_e - \alpha_e u_a - \beta_e u_b, \qquad \alpha_e := \frac{\langle u_e, u_a \rangle_w}{\langle u_a, u_a \rangle_w}, \qquad \beta_e := \frac{\langle u_e, u_b \rangle_w}{\langle u_b, u_b \rangle_w}.$$
We verify three properties:

1. *$v_e \in V_1^\perp$:* By Lemma 1, $\langle u_e, \mathbf{1} \rangle_w = \langle u_a, \mathbf{1} \rangle_w = \langle u_b, \mathbf{1} \rangle_w = 0$, so $\langle v_e, \mathbf{1} \rangle_w = 0$. Since $\langle u_a, u_b \rangle_w = 0$ (Lemma 1), the definitions of $\alpha_e, \beta_e$ give $\langle v_e, u_a \rangle_w = \langle v_e, u_b \rangle_w = 0$. For every $c \in V \setminus \{a, b\}$, the sets $\{a, b\}$, $\{a\}$, and $\{b\}$ are all disjoint from $\{c\}$, so Lemma 1 yields $\langle v_e, u_c \rangle_w = 0$.
2. *Pairwise orthogonality:* For distinct edges $e = \{a, b\}$ and $e' = \{c, d\}$ in $M$, we have $e \cap e' = \emptyset$. Since $v_e \in V_1^\perp$ and $u_c, u_d \in V_1$, we obtain
   $$\langle v_e, v_{e'} \rangle_w = \langle v_e, u_{e'} \rangle_w = \langle u_e, u_{e'} \rangle_w - \alpha_e \langle u_a, u_{e'} \rangle_w - \beta_e \langle u_b, u_{e'} \rangle_w = 0$$
   by three applications of Lemma 1 (as $e, \{a\}, \{b\}$ are all disjoint from $e'$).
3. *Nonvanishing ($v_e \neq 0$):* Suppose for contradiction that $v_e = 0$, so that
   $$u_a(C) u_b(C) = \alpha_e u_a(C) + \beta_e u_b(C) \qquad \text{for all } C \in F.$$
   - *Case 3a:* There exists $C \in F[a] \setminus F[b]$. Then $u_a(C) \in \{\pm 1\}$ and $u_b(C) = 0$, so $0 = \alpha_e u_a(C)$, forcing $\alpha_e = 0$. The identity becomes $u_a(C') u_b(C') = \beta_e u_b(C')$ for all $C' \in F$. By condition (1), pick $C_0 \in F[a] \cap F[b]$; since $u_b(C_0) \in \{\pm 1\}$, we get $\beta_e = u_a(C_0) \in \{\pm 1\}$. Then for every $C' \in F[b]$ we have $u_b(C') \in \{\pm 1\}$ and hence $u_a(C') = \beta_e$, so $F[b] \subseteq F_a$ (if $\beta_e = 1$) or $F[b] \subseteq F_{\ol{a}}$ (if $\beta_e = -1$), contradicting condition (2).
   - *Case 3b:* There exists $C \in F[b] \setminus F[a]$. Symmetrically, $\beta_e = 0$ and $\alpha_e \in \{\pm 1\}$, forcing $F[a] \subseteq F_b$ or $F[a] \subseteq F_{\ol{b}}$, contradicting condition (2).
   - *Case 3c:* $F[a] = F[b]$. Let $P := \{(u_a(C), u_b(C)) : C \in F[a]\} \subseteq \{-1, +1\}^2$. By condition (2), $P$ contains a pair with first coordinate $+1$, a pair with first coordinate $-1$, a pair with second coordinate $+1$, and a pair with second coordinate $-1$. We claim $P$ contains either $\{(+1,+1), (-1,-1)\}$ or $\{(+1,-1), (-1,+1)\}$:
     - if $(+1,+1) \in P$ and $(-1,-1) \in P$, the first holds;
     - if $(+1,+1) \in P$ and $(-1,-1) \notin P$, then the pairs with first coordinate $-1$ and second coordinate $-1$ must be $(-1,+1)$ and $(+1,-1)$, respectively;
     - if $(+1,+1) \notin P$, then the pairs with first coordinate $+1$ and second coordinate $+1$ must be $(+1,-1)$ and $(-1,+1)$, respectively.
     If $\{(+1,+1), (-1,-1)\} \subseteq P$, then $1 = \alpha_e + \beta_e$ and $1 = -\alpha_e - \beta_e$, whose sum is $2 = 0$, a contradiction. If $\{(+1,-1), (-1,+1)\} \subseteq P$, then $-1 = \alpha_e - \beta_e$ and $-1 = -\alpha_e + \beta_e$, whose sum is $-2 = 0$, a contradiction.

Thus $\{v_e : e \in M\}$ consists of $t$ nonzero pairwise orthogonal vectors in $V_1^\perp$, hence is linearly independent. Therefore $t \le \dim(V_1^\perp) = k - 1$. $\square$

---

## 3. Laminar Forest Bound on Unmatched Variables

Let $M$ be a maximum matching of $G$, set $t := |M|$, and let $I := V \setminus V(M)$ be the set of unmatched vertices, so $|I| = n - 2t$.

**Lemma 3 (Empty-slot bound).** If $I \neq \emptyset$, then $m \ge 2(|I| + 1)$.

*Proof.* Because $M$ is a maximum matching of $G$, $I$ is an independent set in $G$. Thus for any two distinct $u, v \in I$, we have $\{u, v\} \notin E$, meaning that either $F[u] \cap F[v] = \emptyset$, or one of $F[u] \subseteq F_y$ ($y \in \{v, \ol{v}\}$) or $F[v] \subseteq F_x$ ($x \in \{u, \ol{u}\}$) holds.

Whenever $F[u] \subseteq F_y$ for $y \in \{v, \ol{v}\}$, nonsingularity gives $|F_{\ol{y}}| \ge 2 > 0$ while $F_y \cap F_{\ol{y}} = \emptyset$, so $F[u] \subseteq F_y \subsetneq F_y \cup F_{\ol{y}} = F[v]$. Consequently:
- for all distinct $u, v \in I$, we have $F[u] \neq F[v]$;
- the family $\{F[u] : u \in I\}$ is **laminar**: for all $u, v \in I$, either $F[u] \cap F[v] = \emptyset$, $F[u] \subsetneq F[v]$, or $F[v] \subsetneq F[u]$;
- whenever $F[u] \subsetneq F[v]$ with $u, v \in I$, there is a unique literal $y \in \{v, \ol{v}\}$ such that $F[u] \subseteq F_y$ (uniqueness follows from $F_v \cap F_{\ol{v}} = \emptyset$ and $|F[u]| \ge 4 > 0$).

Define a strict partial order $\prec$ on $I$ by $u \prec v :\iff F[u] \subsetneq F[v]$. For every $u \in I$, its set of strict ancestors $\{v \in I : u \prec v\}$ is totally ordered by $\prec$: if $u \prec v$ and $u \prec w$ with $v \neq w$, then $F[v] \cap F[w] \supseteq F[u] \neq \emptyset$, so laminarity forces $v \prec w$ or $w \prec v$. Thus $(I, \prec)$ is a finite rooted forest.

Let $R \ge 1$ be the number of maximal elements (roots) of $(I, \prec)$ (note $R \ge 1$ since $I$ is finite and nonempty). Every non-root $u \in I$ has a unique parent $p(u) \in I$ (the $\prec$-minimum element of $\{v \in I : u \prec v\}$) and a unique **slot** $s(u) \in \{p(u), \ol{p(u)}\}$ such that $F[u] \subseteq F_{s(u)}$.

Call a literal $x \in \lit(I)$ an **empty slot** if there is no non-root $u \in I$ with $s(u) = x$, and let $\mathcal{E} \subseteq \lit(I)$ be the set of empty slots. Since each of the $|I| - R$ non-root elements $u \in I$ contributes a single element $s(u)$ to $\lit(I) \setminus \mathcal{E}$, we have $|\lit(I) \setminus \mathcal{E}| \le |I| - R$. As $|\lit(I)| = 2|I|$,
$$|\mathcal{E}| = 2|I| - |\lit(I) \setminus \mathcal{E}| \ge 2|I| - (|I| - R) = |I| + R \ge |I| + 1.$$

Next we verify that the clause-sets $\{F_x : x \in \mathcal{E}\}$ are pairwise disjoint. Take any distinct $x, y \in \mathcal{E}$, and put $u := \var(x)$ and $v := \var(y)$.
- If $u = v$, then $y = \ol{x}$, so $F_x \cap F_y = \emptyset$ because clauses are clash-free.
- If $u \neq v$ and $F[u] \cap F[v] = \emptyset$, then $F_x \cap F_y \subseteq F[u] \cap F[v] = \emptyset$.
- If $u \neq v$ and $F[u] \cap F[v] \neq \emptyset$, then by laminarity we may assume without loss of generality that $F[v] \subsetneq F[u]$, i.e., $v \prec u$. Consider the unique upward path in the forest $(I, \prec)$ from $v$ to $u$, and let $w \in I$ be the child of $u$ on this path (so $p(w) = u$, and either $w = v$ or $v \prec w$). Then $F_y \subseteq F[v] \subseteq F[w] \subseteq F_{s(w)}$. Since $x \in \mathcal{E}$ is an empty slot and $\var(x) = u = \var(s(w))$, we must have $x \neq s(w)$, hence $x = \ol{s(w)}$. Therefore $F_x \cap F_{s(w)} = \emptyset$, and so $F_x \cap F_y \subseteq F_x \cap F_{s(w)} = \emptyset$.

Finally, by nonsingularity, $|F_x| = \ldeg_F(x) \ge 2$ for every $x \in \mathcal{E}$. Since the sets $F_x$ ($x \in \mathcal{E}$) are pairwise disjoint subsets of $F$,
$$m = |F| \ge \sum_{x \in \mathcal{E}} |F_x| \ge 2|\mathcal{E}| \ge 2(|I| + 1). \qquad \square$$

---

## 4. Conclusion of the Proof

Let $F \in \Uclashnsi{\delta=k}$ with $n = n(F)$, $m = c(F) = n + k$.

- If $n = 0$, then $F = \{\bot\}$ and $k = 1$, giving $\maxnhitdef(1) = 0$.
- Suppose $n \ge 1$. Let $M$ be a maximum matching of $G$ with $t := |M|$, and $I := V \setminus V(M)$ with $|I| = n - 2t$.
  - First note that $k \ge 2$: if $t \ge 1$, Lemma 2 gives $k \ge t + 1 \ge 2$; if $t = 0$, then $|I| = n \ge 1$, so Lemma 3 gives $n + k = m \ge 2(n + 1)$, whence $k \ge n + 2 \ge 3$. Thus $\Uclashnsi{\delta=1} = \{\{\bot\}\}$ and $\maxnhitdef(1) = 0$.
  - Now assume $k \ge 2$.
    - If $I = \emptyset$, then $n = 2t$. By Lemma 2, $t \le k - 1$, so $n \le 2k - 2 \le 5k - 6$ (since $3k \ge 6 > 4$ for $k \ge 2$).
    - If $I \neq \emptyset$, then Lemma 3 gives $n + k = m \ge 2(n - 2t + 1) = 2n - 4t + 2$, so $n \le k + 4t - 2$. Applying Lemma 2 ($t \le k - 1$) yields
      $$n \le k + 4(k - 1) - 2 = 5k - 6.$$

Hence $\maxnhitdef(k) \le 5k - 6 < +\infty$ for every integer $k \ge 2$ (and $\maxnhitdef(1) = 0$), proving `Conjecture con:basicn` of `arXiv:1604.01288v1`.

For `Conjecture con:finhit` of `arXiv:1408.0629v5`: every $F \in \Uclashnsi{\delta=k}$ is isomorphic to a clause-set over a subset of $\{1, \dots, N_k\}$ where $N_1 = 0$ and $N_k = 5k - 6$ for $k \ge 2$. Because there are only $3^{N_k}$ clash-free clauses over $\{1, \dots, N_k\}$ and hence only finitely many ($2^{3^{N_k}}$) clause-sets over $\{1, \dots, N_k\}$, the class $\Uclashnsi{\delta=k}$ has only finitely many isomorphism types for every $k \in \mathbb{N}$. $\square$

---

## Remark (What Is Not Established)

- This proves $\maxnhitdef(k) \le 5k - 6$ for all $k \ge 2$ (and $\maxnhitdef(1) = 0$); it does **not** settle the stronger exact conjecture `con:concfinhitstr` ($\maxnhitdef(k) = 4k - 5$ for all $k \ge 2$, vs. the $K_m$ lower bound $n(K_m) = 4k - 5$ for $k = m + 1$).
- Note that for $k = 2$, $5(2) - 6 = 4$ (actual maximum $3$); for $k = 3$, $5(3) - 6 = 9$ (actual maximum $7$).
- As an immediate corollary of `maxnhitdef(k) <= 5k - 6`, $k \mapsto \minnonmerh(k) = \minvdeg(\Uclashi{\delta=k})$ is computable by finite enumeration over all hitting clause-sets with at most $5k - 6$ variables (by `arXiv:1408.0629v5` `Lemma lem:conjimplcomp` / `Corollary cor:wlognonsingsat`).
- Internal auditing and exact computation do not constitute external peer review.
