# Proof: Affirmative Answer to Question 2 of `doi:10.4204/EPTCS.96.11`

## Theorem

There exists a universal first-order sentence over the signature $\{R, =\}$ defining an elementary modal logic whose **local satisfiability problem is decidable** (in $\mathsf{EXPTIME}$) and whose **finite local satisfiability problem is undecidable**.

Specifically, the sentence $\Gamma_2$ of Michaliszyn, Otop, and Witkowski (*EPTCS* **96**, §5.1, p. 150) has both properties:
$$\Gamma_2 \;\equiv\; (\Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}) \wedge \Gamma_2^{\mathrm{trans}},$$
where, using fresh witness variables $u_1^v,\dots,u_7^v$ for $\mathrm{deg}_{\ge 7}(v)$ and pairwise disjoint fresh witness variable blocks for $\mathrm{deg}_{\ge 7}(x)$, $\mathrm{deg}_{\ge 2}(x)$, $\mathrm{deg}_{\ge 4}(u)$, $\mathrm{deg}_{\ge 2}(z)$ (with all variables disjoint between $\Gamma_2^{\mathrm{refram}}$ and $\Gamma_2^{\mathrm{grid}}$),
$$\begin{aligned}
\mathrm{deg}_{\ge m}(w) &:= \bigwedge_{1 \le i \le m} (w R u_i^w) \wedge \bigwedge_{1 \le i < j \le m} \neg(u_i^w = u_j^w), \\
\Gamma_2^{\mathrm{refram}} &:= \mathrm{deg}_{\ge 7}(v) \wedge v R v, \\
\Gamma_2^{\mathrm{trans}} &:= \mathrm{deg}_{\ge 7}(x) \wedge x R y \wedge y R z \Rightarrow x R z, \\
\Gamma_2^{\mathrm{grid}} &:= x R y \wedge x R u \wedge u R z \wedge \mathrm{deg}_{\ge 2}(x) \wedge \mathrm{deg}_{\ge 4}(u) \wedge \mathrm{deg}_{\ge 2}(z) \Rightarrow y R z \vee x R z.
\end{aligned}$$

*Prenex check.* Pulling all variables of $\Gamma_2^{\mathrm{refram}}$ and $\Gamma_2^{\mathrm{grid}}$ to the front as universal quantifiers is equivalent to $(\exists \vec{a}\,\Gamma_2^{\mathrm{refram}}(\vec{a})) \Rightarrow (\forall \vec{b}\,\Gamma_2^{\mathrm{grid}}(\vec{b}))$ because $\vec{a}$ and $\vec{b}$ are disjoint: a frame $\langle W, R \rangle$ satisfies $\Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}$ iff either it contains no reflexive ramified world or it satisfies $\forall \vec{b}\,\Gamma_2^{\mathrm{grid}}(\vec{b})$. Likewise, the witness variables inside $\mathrm{deg}_{\ge m}$ occur only in the antecedents of implications, so pulling them to the front yields a purely universal sentence $\forall \vec{w}\,\Psi(\vec{w})$ with quantifier-free $\Psi$. In particular, satisfaction of $\Gamma_2$ is preserved under induced substructures.

We say a world $w$ of a frame $\langle W, R \rangle$ is *ramified* if it has at least $7$ distinct $R$-successors (including possibly itself).

---

## Part 1: Local $\mathcal{K}_{\Gamma_2}$-SAT is Decidable (in $\mathsf{EXPTIME}$)

### Step 1.1: Quasi-tree model property

A frame $\langle U, R_N \rangle$ is a *quasi-tree* if there exists a (possibly infinite) rooted tree $\langle U, E \rangle$ such that for all $u, v \in U$,
$$(u, v) \in R_N \;\Longleftrightarrow\; (u, v) \in E \;\text{ or }\; (\text{outdeg}_E(u) \ge 7 \text{ and } u E^+ v),$$
where $E^+$ denotes the transitive (irreflexive) closure of $E$.

**Lemma 1 (Quasi-tree model property).** *A modal formula $\varphi$ is locally $\mathcal{K}_{\Gamma_2}$-satisfiable if and only if it is locally satisfied at the root of a Kripke structure based on a quasi-tree.*

*Proof.* ($\Leftarrow$) Let $\mathfrak{N} = \langle U, R_N, \pi_N \rangle$ be based on a quasi-tree arising from a rooted tree $\langle U, E \rangle$. Every edge $(u, v) \in R_N$ satisfies $u E^+ v$, so $R_N$ is acyclic and in particular irreflexive. Hence $\Gamma_2^{\mathrm{refram}}$ is false for every assignment, so $\Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}$ holds vacuously. Moreover, for any $u \in U$: if $\text{outdeg}_E(u) \ge 7$ then $\text{outdeg}_{R_N}(u) \ge \text{outdeg}_E(u) \ge 7$, and if $\text{outdeg}_E(u) \le 6$ then no non-$E$ edges leave $u$, so $\text{outdeg}_{R_N}(u) = \text{outdeg}_E(u) \le 6$. Thus $u$ is ramified in $\mathfrak{N}$ iff $\text{outdeg}_E(u) \ge 7$. If $u$ is ramified and $(u, v), (v, z) \in R_N$, then $u E^+ v$ and $v E^+ z$, hence $u E^+ z$, and since $\text{outdeg}_E(u) \ge 7$ we get $(u, z) \in R_N$. Thus $\mathfrak{N} \models \Gamma_2$.

($\Rightarrow$) Suppose $\mathfrak{M} = \langle W, R, \pi \rangle \models \Gamma_2$ and $\mathfrak{M}, w_0 \models \varphi$. Let $U$ be the set of all nonempty finite sequences $u = (w_0, w_1, \dots, w_k)$ of elements of $W$ such that $(w_i, w_{i+1}) \in R$ for all $0 \le i < k$. Define $E$ by $((w_0, \dots, w_k), (w_0, \dots, w_k, w_{k+1})) \in E$ whenever $(w_k, w_{k+1}) \in R$. Then $\langle U, E \rangle$ is a rooted tree with root $u_0 = (w_0)$. Let $\alpha : U \to W$ map each sequence to its last element. Note that for every $u \in U$, the map $w \mapsto u \cdot w$ is a bijection between $\{w \in W : (\alpha(u), w) \in R\}$ and $\{v \in U : (u, v) \in E\}$ (in particular, a self-loop $(w, w) \in R$ produces a distinct child $u \cdot w \ne u$). Hence $\text{outdeg}_E(u) = \text{outdeg}_R(\alpha(u))$ for all $u \in U$.

Define the quasi-tree $\langle U, R_N \rangle$ from $\langle U, E \rangle$ as above, and set $\pi_N(u) := \pi(\alpha(u))$ to obtain $\mathfrak{N} = \langle U, R_N, \pi_N \rangle$. We verify that $\alpha$ is a bounded morphism from $\mathfrak{N}$ to $\mathfrak{M}$:
1. *Atomic harmony:* $\pi_N(u) = \pi(\alpha(u))$ by definition.
2. *Forth:* Suppose $(u, v) \in R_N$. If $(u, v) \in E$, then $(\alpha(u), \alpha(v)) \in R$ by definition of $E$. Otherwise $\text{outdeg}_E(u) \ge 7$ and there is a path $u = u_0 E u_1 E \cdots E u_m = v$ with $m \ge 1$. Then $\text{outdeg}_R(\alpha(u)) = \text{outdeg}_E(u) \ge 7$, so $\alpha(u)$ is ramified in $\mathfrak{M}$, and $(\alpha(u_j), \alpha(u_{j+1})) \in R$ for all $0 \le j < m$. Induction on $m$ using $\Gamma_2^{\mathrm{trans}}$ in $\mathfrak{M}$ yields $(\alpha(u), \alpha(v)) \in R$.
3. *Back:* Suppose $(\alpha(u), w) \in R$. Setting $v = u \cdot w \in U$, we have $(u, v) \in E \subseteq R_N$ and $\alpha(v) = w$.

By the bounded morphism lemma, $\mathfrak{N}, u_0 \models \varphi \iff \mathfrak{M}, w_0 \models \varphi$, so $\mathfrak{N}, u_0 \models \varphi$. $\square$

---

### Step 1.2: Exact greatest-fixed-point decision procedure

Given any modal formula $\varphi$, convert $\varphi$ in linear time to an equivalent formula $\varphi_0$ in negation normal form (NNF) over $\{p, \neg p, \wedge, \vee, \Diamond, \square\}$. For any NNF formula $\chi$, let $\overline{\chi}$ denote its NNF negation (swapping $p \leftrightarrow \neg p$, $\wedge \leftrightarrow \vee$, and $\Diamond \leftrightarrow \square$). Define the closure
$$\mathrm{Cl}(\varphi_0) := \{\chi, \overline{\chi} : \chi \text{ is a subformula of } \varphi_0\},$$
which has size $|\mathrm{Cl}(\varphi_0)| \le 2|\varphi_0|$. Let $\mathrm{Box}(\varphi_0) := \{\psi : \square\psi \in \mathrm{Cl}(\varphi_0)\}$.

A *local type* is a subset $t \subseteq \mathrm{Cl}(\varphi_0)$ such that:
- for every $\chi \in \mathrm{Cl}(\varphi_0)$, exactly one of $\chi, \overline{\chi}$ lies in $t$;
- for every $\chi_1 \wedge \chi_2 \in \mathrm{Cl}(\varphi_0)$, $\chi_1 \wedge \chi_2 \in t \iff (\chi_1 \in t \text{ and } \chi_2 \in t)$;
- for every $\chi_1 \vee \chi_2 \in \mathrm{Cl}(\varphi_0)$, $\chi_1 \vee \chi_2 \in t \iff (\chi_1 \in t \text{ or } \chi_2 \in t)$.

For a local type $t$, write $\mathrm{box}(t) := \{\psi : \square\psi \in t\} \subseteq \mathrm{Box}(\varphi_0)$. A *state* is a triple $s = (t, S, r)$ where $t$ is a local type, $S \subseteq \mathrm{Box}(\varphi_0)$ satisfies $S \subseteq t$, and $r \in \{0, 1\}$. Write $t(s) := t$, $S(s) := S$, and $r(s) := r$. Let $X_0$ be the set of all states; clearly $|X_0| \le 2^{|\mathrm{Cl}(\varphi_0)| + |\mathrm{Box}(\varphi_0)| + 1} \le 2^{3|\varphi_0| + 1}$.

For any subset $X \subseteq X_0$, define the binary transition relation $\to_X$ on $X$ by:
- If $s = (t, S, 0) \in X$ and $s' = (t', S', r') \in X$: $s \to_X s'$ iff $S' = S$, $\mathrm{box}(t) \subseteq t'$, and there exists a subset $C \subseteq X$ with $|C| \le 6$ such that $s' \in C$, every $c \in C$ satisfies $S(c) = S$ and $\mathrm{box}(t) \subseteq t(c)$, and for every $\Diamond\psi \in t$ there exists $c \in C$ with $\psi \in t(c)$.
- If $s = (t, S, 1) \in X$ and $s' = (t', S', r') \in X$: $s \to_X s'$ iff $S' = S \cup \mathrm{box}(t)$ and $\mathrm{box}(t) \subseteq t'$.

Define the operator $F : \mathcal{P}(X_0) \to \mathcal{P}(X_0)$ by putting $s = (t, S, r) \in X$ into $F(X)$ if and only if:
- **Case $r = 0$:** there exists a subset $C \subseteq X$ with $|C| \le 6$ (allowing $C = \emptyset$ when $t$ contains no $\Diamond\psi$) such that every $c \in C$ satisfies $S(c) = S$ and $\mathrm{box}(t) \subseteq t(c)$, and for every $\Diamond\psi \in t$ there exists $c \in C$ with $\psi \in t(c)$.
- **Case $r = 1$:** there exists $s' \in X$ with $s \to_X s'$, and for every $\Diamond\psi \in t$ there exists a finite path $s = s_0 \to_X s_1 \to_X \cdots \to_X s_m$ in $X$ with $m \ge 1$ and $\psi \in t(s_m)$.

Notice that $F$ is monotone: if $X \subseteq Y \subseteq X_0$, then $\to_X \,\subseteq\, \to_Y$, and therefore $F(X) \subseteq F(Y)$. Define $X_{i+1} := F(X_i)$ for $i \ge 0$. Since $X_0$ is finite and $X_0 \supseteq X_1 \supseteq X_2 \supseteq \cdots$, the sequence stabilizes at the unique greatest fixed point $X^* = F(X^*)$ in at most $|X_0|$ iterations. Each iteration inspects $|X_0| = 2^{O(|\varphi_0|)}$ states, tests subsets $C$ of size at most $6$ (at most $|X_0|^6 = 2^{O(|\varphi_0|)}$ choices), and computes graph reachability on $(X_i, \to_{X_i})$ in time polynomial in $|X_0|$. Thus $X^*$ is computable in deterministic exponential time $2^{O(|\varphi_0|)}$.

**Lemma 2 (Exactness).** *$\varphi_0$ is locally satisfied at the root of a quasi-tree structure if and only if there exists $s_0 = (t_0, \emptyset, r_0) \in X^*$ with $\varphi_0 \in t_0$.*

*Proof.* ($\Rightarrow$) Let $\mathfrak{N} = \langle U, R_N, \pi_N \rangle$ be a quasi-tree model built from a rooted tree $\langle U, E \rangle$ with root $u_0$, such that $\mathfrak{N}, u_0 \models \varphi_0$. For each $u \in U$, define:
- $t(u) := \{\chi \in \mathrm{Cl}(\varphi_0) : \mathfrak{N}, u \models \chi\}$,
- $r(u) := 1$ if $\text{outdeg}_E(u) \ge 7$, and $r(u) := 0$ otherwise,
- $S(u) := \bigcup\{\mathrm{box}(t(a)) : a \in U,\; a E^+ u,\; r(a) = 1\}$,
- $s(u) := (t(u), S(u), r(u))$.

Each $t(u)$ is a local type by the semantics of $\{\neg, \wedge, \vee\}$. For every strict ancestor $a$ of $u$ with $r(a) = 1$, we have $(a, u) \in R_N$, so $\square\psi \in t(a)$ implies $\mathfrak{N}, u \models \psi$, i.e., $\psi \in t(u)$; thus $S(u) \subseteq t(u)$ and $s(u) \in X_0$. Note also $S(u_0) = \emptyset$ and $\varphi_0 \in t(u_0)$.

Let $X := \{s(u) : u \in U\} \subseteq X_0$. First, we show $s(u) \to_X s(v)$ for every $(u, v) \in E$:
- If $r(u) = 0$, the strict ramified ancestors of $v$ are exactly those of $u$, so $S(v) = S(u)$. Since $(u, v) \in R_N$, $\mathrm{box}(t(u)) \subseteq t(v)$. Let $C := \{s(c) : (u, c) \in E\} \subseteq X$. Then $s(v) \in C$, $|C| \le \text{outdeg}_E(u) \le 6$, every $c \in C$ has $S(s(c)) = S(u)$ and $\mathrm{box}(t(u)) \subseteq t(c)$, and every $\Diamond\psi \in t(u)$ is witnessed by some $E$-child $c$ of $u$ (since all $R_N$-successors of $u$ are $E$-children), giving $\psi \in t(c)$.
- If $r(u) = 1$, the strict ramified ancestors of $v$ are those of $u$ together with $u$, so $S(v) = S(u) \cup \mathrm{box}(t(u))$. Also $(u, v) \in R_N$ gives $\mathrm{box}(t(u)) \subseteq t(v)$.

Next, we show $X \subseteq F(X)$. For any $s(u) \in X$:
- If $r(u) = 0$, the same set $C = \{s(c) : (u, c) \in E\} \subseteq X$ satisfies $|C| \le 6$ and all conditions for $s(u) \in F(X)$.
- If $r(u) = 1$, then $\text{outdeg}_E(u) \ge 7$, so $u$ has at least one $E$-child $c$, yielding $s(u) \to_X s(c)$. For every $\Diamond\psi \in t(u)$, there is $v \in U$ with $(u, v) \in R_N$ and $\mathfrak{N}, v \models \psi$, i.e., $u E^+ v$ and $\psi \in t(v)$. Taking the unique $E$-path $u = u_0 E u_1 E \cdots E u_m = v$ ($m \ge 1$) gives $s(u_0) \to_X s(u_1) \to_X \cdots \to_X s(u_m)$ in $X$ with $\psi \in t(s(u_m))$.

Since $X \subseteq F(X)$ and $F$ is monotone, induction on $i$ yields $X \subseteq X_i$ for all $i \ge 0$, so $X \subseteq X^*$. Hence $s(u_0) = (t(u_0), \emptyset, r(u_0)) \in X^*$ with $\varphi_0 \in t(u_0)$.

($\Leftarrow$) Suppose $s_0 = (t_0, \emptyset, r_0) \in X^* = F(X^*)$ with $\varphi_0 \in t_0$. We inductively construct a rooted tree $\langle U, E \rangle$ with root $u_0$, a labeling $\ell : U \to X^*$, and a finite *spine* $\sigma(u) = [s_1, \dots, s_k]$ ($k \ge 0$) attached to each node $u \in U$ satisfying the invariant
$$\ell(u) \to_{X^*} s_1 \to_{X^*} \cdots \to_{X^*} s_k.$$
Initialize $u_0$ with $\ell(u_0) := s_0$ and $\sigma(u_0) := []$. When expanding a node $u$ with $\ell(u) = s = (t, S, r) \in X^*$:
- **Case $r = 0$, $\sigma(u) = []$:** Since $s \in F(X^*)$, choose $C \subseteq X^*$ with $|C| \le 6$ satisfying the $r = 0$ condition for $s$. Add one fresh child $c_y$ for each $y \in C$ with $\ell(c_y) := y$ and $\sigma(c_y) := []$.
- **Case $r = 0$, $\sigma(u) = [s_1, \dots, s_k]$ ($k \ge 1$):** Since $s \to_{X^*} s_1$, choose $C \subseteq X^*$ with $|C| \le 6$ and $s_1 \in C$ satisfying the $r = 0$ condition for $s$. Add one fresh child $c_y$ for each $y \in C$ with $\ell(c_y) := y$; set $\sigma(c_{s_1}) := [s_2, \dots, s_k]$ and $\sigma(c_y) := []$ for all $y \in C \setminus \{s_1\}$.
- **Case $r = 1$:**
  1. If $\sigma(u) = [s_1, \dots, s_k]$ ($k \ge 1$), add a fresh child $c_0$ with $\ell(c_0) := s_1$ and $\sigma(c_0) := [s_2, \dots, s_k]$.
  2. For each $\Diamond\psi \in t$, since $s \in F(X^*)$, choose a finite path $s \to_{X^*} y_1 \to_{X^*} \cdots \to_{X^*} y_m$ ($m \ge 1$) in $X^*$ with $\psi \in t(y_m)$, and add a fresh child $c_\psi$ with $\ell(c_\psi) := y_1$ and $\sigma(c_\psi) := [y_2, \dots, y_m]$.
  3. Since $s \in F(X^*)$, choose some $y^* \in X^*$ with $s \to_{X^*} y^*$, and if fewer than $7$ children have been added in steps 1–2, add fresh padding children with label $y^*$ and spine $[]$ until $\text{outdeg}_E(u) = 7$.

Let $\langle U, R_N \rangle$ be the quasi-tree induced by $\langle U, E \rangle$, and define $\pi_N(u) := \{p : p \in t(\ell(u))\}$ for every propositional variable $p$. Note the following properties:
- For every $u \in U$, $\text{outdeg}_E(u) \le 6$ when $r(\ell(u)) = 0$, and $\text{outdeg}_E(u) \ge 7$ when $r(\ell(u)) = 1$. Hence $u$ is ramified in $R_N$ iff $r(\ell(u)) = 1$.
- For every $(u, v) \in E$, $\ell(u) \to_{X^*} \ell(v)$. In particular, $\mathrm{box}(t(\ell(u))) \subseteq t(\ell(v))$, and $S(\ell(u)) \subseteq S(\ell(v))$, with $\mathrm{box}(t(\ell(u))) \subseteq S(\ell(v))$ whenever $r(\ell(u)) = 1$.
- By induction along any path $u E^+ v$, if $r(\ell(u)) = 1$, then $\mathrm{box}(t(\ell(u))) \subseteq S(\ell(v)) \subseteq t(\ell(v))$.
- By induction on the spine length, whenever $\sigma(u) = [s_1, \dots, s_k]$ with $k \ge 1$, the tree contains a descendant $v$ of $u$ at depth $k$ with $\ell(v) = s_k$.

We prove by structural induction on $\chi \in \mathrm{Cl}(\varphi_0)$ that for every $u \in U$,
$$\mathfrak{N}, u \models \chi \;\Longleftrightarrow\; \chi \in t(\ell(u)).$$
- *Literals:* If $\chi = p$, this holds by definition of $\pi_N$. If $\chi = \neg p$, then $\neg p \in t(\ell(u)) \iff p \notin t(\ell(u)) \iff p \notin \pi_N(u) \iff \mathfrak{N}, u \models \neg p$.
- *Conjunction and disjunction:* Immediate from local type consistency and the induction hypothesis.
- *$\chi = \Diamond\psi$:*
  - Suppose $r(\ell(u)) = 0$. The $R_N$-successors of $u$ are precisely its $E$-children. If $\Diamond\psi \in t(\ell(u))$, some child $c$ has $\psi \in t(\ell(c))$, so $\mathfrak{N}, c \models \psi$ by IH and hence $\mathfrak{N}, u \models \Diamond\psi$. If $\Diamond\psi \notin t(\ell(u))$, then $\overline{\Diamond\psi} = \square\overline{\psi} \in t(\ell(u))$, so $\overline{\psi} \in \mathrm{box}(t(\ell(u))) \subseteq t(\ell(c))$, hence $\psi \notin t(\ell(c))$ and $\mathfrak{N}, c \not\models \psi$ for every child $c$, giving $\mathfrak{N}, u \not\models \Diamond\psi$.
  - Suppose $r(\ell(u)) = 1$. The $R_N$-successors of $u$ are precisely its strict $E$-descendants. If $\Diamond\psi \in t(\ell(u))$, step 2 created a child $c_\psi$ with spine $[y_2, \dots, y_m]$ ($m \ge 1$, $\psi \in t(y_m)$), so by the spine property there is a descendant $v$ of $c_\psi$ (possibly $v = c_\psi$ when $m = 1$) with $\ell(v) = y_m$; then $u E^+ v$ (so $(u, v) \in R_N$) and $\psi \in t(\ell(v))$, giving $\mathfrak{N}, v \models \psi$ by IH and $\mathfrak{N}, u \models \Diamond\psi$. If $\Diamond\psi \notin t(\ell(u))$, then $\square\overline{\psi} \in t(\ell(u))$, so for every strict $E$-descendant $v$ of $u$, $\overline{\psi} \in \mathrm{box}(t(\ell(u))) \subseteq S(\ell(v)) \subseteq t(\ell(v))$, hence $\psi \notin t(\ell(v))$ and $\mathfrak{N}, v \not\models \psi$ by IH, giving $\mathfrak{N}, u \not\models \Diamond\psi$.
- *$\chi = \square\psi$:* If $\square\psi \in t(\ell(u))$, then $\psi \in \mathrm{box}(t(\ell(u))) \subseteq t(\ell(v))$ for every $R_N$-successor $v$ of $u$ (both for $r = 0$ and for $r = 1$), so $\mathfrak{N}, u \models \square\psi$ by IH. If $\square\psi \notin t(\ell(u))$, then $\overline{\square\psi} = \Diamond\overline{\psi} \in t(\ell(u))$; by the $\Diamond$ case above applied to $\Diamond\overline{\psi} \in \mathrm{Cl}(\varphi_0)$, there is an $R_N$-successor $v$ of $u$ with $\overline{\psi} \in t(\ell(v))$, hence $\psi \notin t(\ell(v))$ and $\mathfrak{N}, v \not\models \psi$ by IH, giving $\mathfrak{N}, u \not\models \square\psi$.

Since $\varphi_0 \in t_0 = t(\ell(u_0))$, we obtain $\mathfrak{N}, u_0 \models \varphi_0$. $\square$

Combining Lemmas 1 and 2, local $\mathcal{K}_{\Gamma_2}$-SAT is decidable in $\mathsf{EXPTIME}$.

---

## Part 2: Local $\mathcal{K}_{\Gamma_2}$-FINSAT is Undecidable

We reduce from the domino problem using a spy-point root world $w_0$ with $7$ pairwise disjoint leaf witnesses $H_0, \dots, H_6$.

### Step 2.1: Modal formulas

Let $\mathcal{L}_2$ be the finite set of $117$ unary predicates
$$\mathcal{L}_2 := \{P_{ij}, A_{ij}, B_{ij}, F_{ij} : i, j \in \{0,1,2\}\} \cup \{E_{ij}^k : i, j, k \in \{0,1,2\}\} \cup \{G_{ij}^l : i, j \in \{0,1,2\},\; l \in \{0,\dots,5\}\},$$
and let $W_0, H_0, \dots, H_6$ be $8$ fresh propositional variables disjoint from $\mathcal{L}_2$. Write $i^+ := (i + 1) \bmod 3$ and $j^+ := (j + 1) \bmod 3$. Recall the shorthand "$P$ is followed by $Q_1, \dots, Q_s$":
$$P \rightarrow \Big(\bigwedge_{q=1}^s \Diamond Q_q \wedge \square \bigvee_{q=1}^s Q_q\Big).$$

Let $\tau_2'$ be the conjunction of:
1. Exactly one predicate from $\mathcal{L}_2$ holds, and $\neg W_0 \wedge \bigwedge_{l=0}^6 \neg H_l$ holds.
2. For all $i, j \in \{0,1,2\}$, $P_{ij}$ is followed by $P_{i^+ j},\, P_{i j^+},\, A_{ij}$.
3. For all $i, j \in \{0,1,2\}$, $A_{ij}$ is followed by $P_{i^+ j^+},\, F_{ij},\, E_{ij}^0,\, E_{ij}^1,\, E_{ij}^2$.
4. For all $i, j, k \in \{0,1,2\}$, $E_{ij}^k$ is followed by $A_{ij}$.
5. For all $i, j \in \{0,1,2\}$ and all $l \in \{0,\dots,5\}$, both $F_{ij}$ and $G_{ij}^l$ are followed by $B_{ij}$. *(This corrects the minor range typo $k \in [0,2]$ in the paper's item (v), p. 148.)*
6. For all $i, j \in \{0,1,2\}$,
   $$B_{ij} \rightarrow \Big(\Diamond P_{i^+ j^+} \wedge \bigwedge_{l=0}^5 \Diamond G_{ij}^l \wedge \square\Big(\neg W_0 \wedge \bigwedge_{l=0}^6 \neg H_l\Big)\Big).$$

For a finite domino system $\mathcal{D} = (D, D_H, D_V)$ with fresh propositional variables $\{P_d : d \in D\}$, define
$$\lambda^{\mathcal{D}} := \lambda_0 \wedge \bigwedge_{i, j \in \{0,1,2\}} (\lambda_{ij}^H \wedge \lambda_{ij}^V),$$
where:
- $\lambda_0 := \Big(\bigvee_{i,j} P_{ij} \rightarrow \bigvee_{d \in D} P_d\Big) \wedge \bigwedge_{d \ne d' \in D} \neg(P_d \wedge P_{d'})$ (ensuring every $P_{ij}$-world carries a **unique** domino piece),
- $\lambda_{ij}^H := \bigwedge_{d \in D} \Big((P_d \wedge P_{ij}) \rightarrow \square\Big(P_{i^+ j} \rightarrow \bigvee_{d' : (d,d') \in D_H} P_{d'}\Big)\Big)$,
- $\lambda_{ij}^V := \bigwedge_{d \in D} \Big((P_d \wedge P_{ij}) \rightarrow \square\Big(P_{i j^+} \rightarrow \bigvee_{d' : (d,d') \in D_V} P_{d'}\Big)\Big)$.

Finally, let
$$\mathcal{H}_{\mathrm{exact}} := \Big(\bigvee_{l=0}^6 \Big(H_l \wedge \bigwedge_{l' \ne l} \neg H_{l'}\Big)\Big) \wedge \bigwedge_{L \in \mathcal{L}_2} \neg L,$$
and define the local formula
$$\varphi_{\mathcal{D}} := W_0 \wedge \Big(\bigwedge_{l=0}^6 \Diamond H_l\Big) \wedge \Diamond P_{00} \wedge \square\Big(\neg W_0 \wedge \big(\mathcal{H}_{\mathrm{exact}} \vee (\tau_2' \wedge \lambda^{\mathcal{D}})\big)\Big).$$

The mapping $\mathcal{D} \mapsto \varphi_{\mathcal{D}}$ is clearly computable.

---

### Step 2.2: Two implications for $\varphi_{\mathcal{D}}$

**Lemma 3 (Forward direction).** *If $\mathcal{D}$ tiles $\mathbb{Z}_m \times \mathbb{Z}_m$ for some $m \ge 1$, then $\varphi_{\mathcal{D}}$ is locally satisfiable in a finite $\mathcal{K}_{\Gamma_2}$-based structure.*

*Proof.* Let $t_0 : \mathbb{Z}_m \times \mathbb{Z}_m \to D$ tile $\mathbb{Z}_m \times \mathbb{Z}_m$. Set $M := 3m \ge 3$ and define $t : \mathbb{Z}_M \times \mathbb{Z}_M \to D$ by $t(i, j) := t_0(i \bmod m,\, j \bmod m)$. Then $t$ tiles $\mathbb{Z}_M \times \mathbb{Z}_M$ and $3 \mid M$, so $(i + 1) \bmod M \equiv (i \bmod 3)^+ \pmod 3$ and $(j + 1) \bmod M \equiv (j \bmod 3)^+ \pmod 3$ for all $i, j \in \mathbb{Z}_M$.

Construct a finite structure $\mathfrak{M}$ with universe $W = W_{\mathrm{grid}} \cup \{w_0, h_0, \dots, h_6\}$, where $W_{\mathrm{grid}}$ consists of the $13 M^2$ distinct worlds
$$w_{ij},\; a_{ij},\; b_{ij},\; f_{ij},\; e_{ij}^k\;(k \in \{0,1,2\}),\; g_{ij}^l\;(l \in \{0,\dots,5\}) \qquad (i, j \in \mathbb{Z}_M).$$
Write $i' := (i + 1) \bmod M$ and $j' := (j + 1) \bmod M$. The edge relation $R$ consists of:
- $(w_{ij}, w_{i'j}),\, (w_{ij}, w_{ij'}),\, (w_{ij}, a_{ij})$,
- $(a_{ij}, w_{i'j'}),\, (a_{ij}, f_{ij}),\, (a_{ij}, e_{ij}^0),\, (a_{ij}, e_{ij}^1),\, (a_{ij}, e_{ij}^2)$,
- $(e_{ij}^k, a_{ij})$ for $k \in \{0,1,2\}$,
- $(f_{ij}, b_{ij})$ and $(g_{ij}^l, b_{ij})$ for $l \in \{0,\dots,5\}$,
- $(b_{ij}, v)$ for **every** $v \in W_{\mathrm{grid}}$,
- $(w_0, h_l)$ for $l \in \{0,\dots,6\}$ and $(w_0, v)$ for **every** $v \in W_{\mathrm{grid}}$.

Label each world as follows: $w_{ij}$ by $\{P_{(i\bmod 3)(j\bmod 3)}, P_{t(i,j)}\}$; $a_{ij}$ by $\{A_{(i\bmod 3)(j\bmod 3)}\}$; $b_{ij}$ by $\{B_{(i\bmod 3)(j\bmod 3)}\}$; $f_{ij}$ by $\{F_{(i\bmod 3)(j\bmod 3)}\}$; $e_{ij}^k$ by $\{E_{(i\bmod 3)(j\bmod 3)}^k\}$; $g_{ij}^l$ by $\{G_{(i\bmod 3)(j\bmod 3)}^l\}$; $h_l$ by $\{H_l\}$; and $w_0$ by $\{W_0\}$.

1. *Out-degrees:* $\text{outdeg}(h_l) = 0$; $\text{outdeg}(e_{ij}^k) = \text{outdeg}(f_{ij}) = \text{outdeg}(g_{ij}^l) = 1$; $\text{outdeg}(w_{ij}) = 3$ (since $M \ge 3$ guarantees $w_{i'j} \ne w_{ij'}$); $\text{outdeg}(a_{ij}) = 5$; $\text{outdeg}(b_{ij}) = |W_{\mathrm{grid}}| = 13M^2 \ge 117 \ge 7$; $\text{outdeg}(w_0) = 7 + 13M^2 \ge 124 \ge 7$. Thus the ramified worlds are precisely $\{w_0\} \cup \{b_{ij} : i, j \in \mathbb{Z}_M\}$.
2. *$\mathfrak{M} \models \Gamma_2^{\mathrm{trans}}$:* No edge leaves any $h_l$, and no edge enters $\{w_0, h_0, \dots, h_6\}$ from $W_{\mathrm{grid}}$. Every ramified world $x \in \{w_0\} \cup \{b_{ij}\}$ has an edge to every world in $W_{\mathrm{grid}}$; if $x R y$ and $y R z$, then $y \notin \{w_0, h_0, \dots, h_6\}$ (since $y$ has a successor $z$ and $w_0$ has in-degree $0$), so $y \in W_{\mathrm{grid}}$, hence $z \in W_{\mathrm{grid}}$, hence $x R z$.
3. *$\mathfrak{M} \models \Gamma_2^{\mathrm{grid}}$ (hence $\mathfrak{M} \models \Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}$):* Consider any $x, y, u, z \in W$ with $x R y$, $x R u$, $u R z$, $\text{outdeg}(x) \ge 2$, $\text{outdeg}(u) \ge 4$, and $\text{outdeg}(z) \ge 2$.
   - Since $\text{outdeg}(u) \ge 4$ and $u$ has a predecessor $x$ (ruling out $w_0$, whose in-degree is $0$), either $u = b_{ij}$ or $u = a_{ij}$.
   - If $x \in \{w_0\} \cup \{b_{i''j''}\}$: since $u \in W_{\mathrm{grid}}$, we have $z \in W_{\mathrm{grid}}$, and thus $x R z$ holds directly.
   - Otherwise $x \notin \{w_0\} \cup \{b_{i''j''}\}$ and $\text{outdeg}(x) \ge 2$, so either $x = a_{i''j''}$ or $x = w_{i''j''}$ for some $i'', j'' \in \mathbb{Z}_M$. The case $x = a_{i''j''}$ is impossible because every successor of $a_{i''j''}$ ($w_{(i'')'(j'')'}$ of out-degree $3$, and $f_{i''j''}, e_{i''j''}^0, e_{i''j''}^1, e_{i''j''}^2$ of out-degree $1$) has out-degree $\le 3 < 4$, contradicting $x R u$ and $\text{outdeg}(u) \ge 4$. Hence $x = w_{i''j''}$. The only successor of $w_{i''j''}$ with out-degree $\ge 4$ is $u = a_{i''j''}$. Among the $5$ successors $\{w_{(i'')'(j'')'}, f_{i''j''}, e_{i''j''}^0, e_{i''j''}^1, e_{i''j''}^2\}$ of $a_{i''j''}$, only $z = w_{(i'')'(j'')'}$ has out-degree $\ge 2$. For each of the $3$ possible successors $y \in \{w_{(i'')'j''}, w_{i''(j'')'}, a_{i''j''}\}$ of $x = w_{i''j''}$, we have $y R w_{(i'')'(j'')'} = z$.
   Thus $y R z \vee x R z$ holds in every case.
4. *$\mathfrak{M}, w_0 \models \varphi_{\mathcal{D}}$:* At $w_0$, $W_0$ holds, $h_0, \dots, h_6$ witness $\bigwedge_{l=0}^6 \Diamond H_l$, and $w_{00}$ witnesses $\Diamond P_{00}$. Every $h_l$ satisfies $\neg W_0 \wedge \mathcal{H}_{\mathrm{exact}}$. Every $v \in W_{\mathrm{grid}}$ satisfies $\neg W_0$, $\bigwedge_{l=0}^6 \neg H_l$, conditions (1)–(6) of $\tau_2'$ (using $3 \mid M$ and $M \ge 3$ for exact index transitions and distinctness of $w_{i'j}, w_{ij'}, w_{i'j'}$), $\lambda_0$ (unique tile $t(i, j)$ at $w_{ij}$), and $\lambda_{ij}^H, \lambda_{ij}^V$ (since the unique $P_{(i\bmod 3)^+(j\bmod 3)}$-successor of $w_{ij}$ is $w_{i'j}$, and the unique $P_{(i\bmod 3)(j\bmod 3)^+}$-successor of $w_{ij}$ is $w_{ij'}$, and $t$ tiles $\mathbb{Z}_M \times \mathbb{Z}_M$). Note also that $b_{ij}$ has successor $w_{i'j'}$ (labeled $P_{(i\bmod 3)^+(j\bmod 3)^+}$) and successors $g_{ij}^0, \dots, g_{ij}^5$, and no successor of $b_{ij}$ satisfies $W_0$ or any $H_l$. Hence $\mathfrak{M}, w_0 \models \varphi_{\mathcal{D}}$. $\square$

**Lemma 4 (Converse direction).** *If $\varphi_{\mathcal{D}}$ is locally satisfiable in a finite $\mathcal{K}_{\Gamma_2}$-based structure, then $\mathcal{D}$ tiles $\mathbb{N} \times \mathbb{N}$.*

*Proof.* Let $\mathfrak{M} = \langle W, R, \pi \rangle$ be a finite model of $\Gamma_2$ with $\mathfrak{M}, w_0 \models \varphi_{\mathcal{D}}$.

1. *$w_0$ is ramified:* Since $\mathfrak{M}, w_0 \models \bigwedge_{l=0}^6 \Diamond H_l$, there exist successors $h_0, \dots, h_6$ of $w_0$ with $H_l \in \pi(h_l)$. Since $w_0 \models \square(\mathcal{H}_{\mathrm{exact}} \vee \tau_2')$ and $\tau_2'$ entails $\bigwedge_{l=0}^6 \neg H_l$, each $h_l$ satisfies $\mathcal{H}_{\mathrm{exact}}$, so $h_l$ satisfies $H_l$ and no $H_{l'}$ for $l' \ne l$. Hence $h_0, \dots, h_6$ are $7$ pairwise distinct successors of $w_0$.
2. *Extracting a finite global model of $\Gamma_2$ and $\tau_2' \wedge \lambda^{\mathcal{D}}$:* Since $\mathfrak{M}, w_0 \models \Diamond P_{00}$, pick $v_{00} \in W$ with $(w_0, v_{00}) \in R$ and $P_{00} \in \pi(v_{00})$. Since $P_{00} \in \mathcal{L}_2$ and $\mathcal{H}_{\mathrm{exact}}$ entails $\bigwedge_{L \in \mathcal{L}_2} \neg L$, $v_{00}$ cannot satisfy $\mathcal{H}_{\mathrm{exact}}$, so $\mathfrak{M}, v_{00} \models \tau_2' \wedge \lambda^{\mathcal{D}}$. Let $U \subseteq W$ be the set of all worlds reachable from $v_{00}$ in zero or more $R$-steps.
   We claim that every $u \in U$ satisfies both $(w_0, u) \in R$ and $\mathfrak{M}, u \models \tau_2' \wedge \lambda^{\mathcal{D}}$, by induction on the length $d \ge 0$ of a path from $v_{00}$ to $u$. The base case $d = 0$ ($u = v_{00}$) holds by choice of $v_{00}$. For $d \ge 1$, take a predecessor $u' \in U$ of $u$ at distance $d - 1$. By IH, $(w_0, u') \in R$ and $\mathfrak{M}, u' \models \tau_2'$. Since $w_0$ is ramified and $(w_0, u'), (u', u) \in R$, $\Gamma_2^{\mathrm{trans}}$ gives $(w_0, u) \in R$. Since $\mathfrak{M}, w_0 \models \square(\mathcal{H}_{\mathrm{exact}} \vee (\tau_2' \wedge \lambda^{\mathcal{D}}))$, either $u$ satisfies $\mathcal{H}_{\mathrm{exact}}$ or $u$ satisfies $\tau_2' \wedge \lambda^{\mathcal{D}}$. Now $u'$ satisfies a unique predicate in $\mathcal{L}_2$: if $u'$ satisfies one of $P_{ij}, A_{ij}, E_{ij}^k, F_{ij}, G_{ij}^l$, then conditions (2)–(5) force $u$ to satisfy some $L \in \mathcal{L}_2$, violating $\bigwedge_{L \in \mathcal{L}_2} \neg L$ in $\mathcal{H}_{\mathrm{exact}}$; if $u'$ satisfies $B_{ij}$, then condition (6) forces $u$ to satisfy $\bigwedge_{l=0}^6 \neg H_l$, violating $\bigvee_{l=0}^6 H_l$ in $\mathcal{H}_{\mathrm{exact}}$. In both cases $\mathcal{H}_{\mathrm{exact}}$ fails at $u$, so $\mathfrak{M}, u \models \tau_2' \wedge \lambda^{\mathcal{D}}$.

   Let $\mathfrak{M}_U$ be the substructure of $\mathfrak{M}$ induced by $U$. Since $U$ is finite, nonempty ($v_{00} \in U$), and closed under outgoing $R$-edges, $\mathfrak{M}_U$ globally satisfies $\tau_2' \wedge \lambda^{\mathcal{D}}$, and because $\Gamma_2$ is universal, $\mathfrak{M}_U \models \Gamma_2$.
3. *$\mathfrak{M}_U$ satisfies $\Gamma_2^{\mathrm{grid}}$:* Let $U_B := \{u \in U : u \text{ satisfies } B_{ij} \text{ for some } i, j \in \{0,1,2\}\}$. Starting from $v_{00} \models P_{00}$, conditions (2), (3), (5) yield a path $v_{00} \to a_{00} \to f_{00} \to b_{00}$ in $\mathfrak{M}_U$ with $b_{00} \in U_B$, so $U_B$ is nonempty. Every $b \in U_B$ (say satisfying $B_{ij}$) has in $\mathfrak{M}_U$ a successor satisfying $P_{i^+ j^+}$ and six successors satisfying $G_{ij}^0, \dots, G_{ij}^5$; these $7$ successors are pairwise distinct by condition (1) (exact-one predicate from $\mathcal{L}_2$), so every $b \in U_B$ is ramified in $\mathfrak{M}_U$. Moreover, taking the $G_{ij}^0$-successor $g$ of $b$, condition (5) yields a successor $b' \in U_B$ of $g$ (satisfying $B_{ij}$), and $\Gamma_2^{\mathrm{trans}}$ in $\mathfrak{M}_U$ yields $(b, b') \in R$. Since $U_B$ is finite and nonempty and every vertex of $U_B$ has an $R$-successor in $U_B$, there exists a directed cycle $b_0 R b_1 R \cdots R b_r = b_0$ ($r \ge 1$) inside $U_B$. Repeated application of $\Gamma_2^{\mathrm{trans}}$ gives $(b_0, b_0) \in R$. Hence $b_0$ satisfies $\mathrm{deg}_{\ge 7}(b_0) \wedge b_0 R b_0$, witnessing $\Gamma_2^{\mathrm{refram}}$ in $\mathfrak{M}_U$. Therefore $\mathfrak{M}_U \models \Gamma_2^{\mathrm{grid}}$.
4. *Passing to $\mathfrak{N} \models \Gamma$:* Let $\mathfrak{N}$ be the induced substructure of $\mathfrak{M}_U$ obtained by deleting all worlds satisfying $B_{ij}$, $F_{ij}$, or $G_{ij}^l$ (for $i, j \in \{0,1,2\}$, $l \in \{0,\dots,5\}$). Since $v_{00} \models P_{00}$, $v_{00} \in N$ so $\mathfrak{N}$ is nonempty. Because $\Gamma_2^{\mathrm{grid}}$ is universal, $\mathfrak{N} \models \Gamma_2^{\mathrm{grid}}$. In $\mathfrak{N}$, every world satisfies a unique predicate from $\{P_{ij}, A_{ij}, E_{ij}^k : i, j, k \in \{0,1,2\}\}$, and by conditions (2)–(4) the outgoing transitions in $\mathfrak{N}$ satisfy:
   - $P_{ij}$ is followed by $P_{i^+ j},\, P_{i j^+},\, A_{ij}$;
   - $A_{ij}$ is followed by $P_{i^+ j^+},\, E_{ij}^0,\, E_{ij}^1,\, E_{ij}^2$ (removing $F_{ij}$-successors leaves all others intact);
   - $E_{ij}^k$ is followed by $A_{ij}$;
   and $\mathfrak{N} \models \lambda^{\mathcal{D}}$ (since $\lambda_0$ is propositional and $\lambda_{ij}^H, \lambda_{ij}^V$ only quantify over $P$-successors of $P$-worlds, all of which remain in $\mathfrak{N}$).

   We verify that $\mathfrak{N}$ satisfies the anti-transitivity law $x R u \wedge u R z \Rightarrow \neg(x R z)$ by checking the allowed successor label sets (all indices modulo $3$):
   - $x \models P_{ij}$: $1$-step labels are $\{P_{i^+j}, P_{ij^+}, A_{ij}\}$. $2$-step labels are $\{P_{(i+2)j}, P_{i^+j^+}, A_{i^+j}, P_{i(j+2)}, A_{ij^+}, E_{ij}^0, E_{ij}^1, E_{ij}^2\}$. Disjoint from $1$-step labels.
   - $x \models A_{ij}$: $1$-step labels are $\{P_{i^+j^+}, E_{ij}^0, E_{ij}^1, E_{ij}^2\}$. $2$-step labels are $\{P_{(i+2)j^+}, P_{i^+(j+2)}, A_{i^+j^+}, A_{ij}\}$. Disjoint from $1$-step labels.
   - $x \models E_{ij}^k$: $1$-step label is $\{A_{ij}\}$. $2$-step labels are $\{P_{i^+j^+}, E_{ij}^0, E_{ij}^1, E_{ij}^2\}$. Disjoint from $1$-step label.

   Combining $\Gamma_2^{\mathrm{grid}}$ with $x R u \wedge u R z \Rightarrow \neg(x R z)$ eliminates the disjunct $x R z$, proving $\mathfrak{N} \models \Gamma$.
5. *Constructing a tiling of $\mathbb{N} \times \mathbb{N}$:* Define a grid map $f : \mathbb{N} \times \mathbb{N} \to N$ such that for all $i, j \in \mathbb{N}$, $f(i, j)$ satisfies $P_{(i\bmod 3)(j\bmod 3)}$, $(f(i, j), f(i+1, j)) \in R$, and $(f(i, j), f(i, j+1)) \in R$:
   - Set $f(0, 0) := v_{00}$ (satisfies $P_{00}$).
   - For all $i \ge 0$, pick $f(i+1, 0)$ to be a $P_{((i+1)\bmod 3) 0}$-successor of $f(i, 0)$ in $\mathfrak{N}$.
   - For all $j \ge 0$, pick $f(0, j+1)$ to be a $P_{0 ((j+1)\bmod 3)}$-successor of $f(0, j)$ in $\mathfrak{N}$.
   - For all $i, j \ge 0$, having defined $f(i, j), f(i+1, j), f(i, j+1)$ with $(f(i, j), f(i+1, j)) \in R$ and $(f(i, j), f(i, j+1)) \in R$, let $u \in N$ be an $A_{(i\bmod 3)(j\bmod 3)}$-successor of $f(i, j)$ and let $z \in N$ be a $P_{((i+1)\bmod 3)((j+1)\bmod 3)}$-successor of $u$; set $f(i+1, j+1) := z$. In $\mathfrak{N}$, $f(i, j)$ has at least $3 \ge 2$ distinct successors (by exact-one labeling), $u$ has at least $4$ distinct successors ($P_{i^+j^+}, E_{ij}^0, E_{ij}^1, E_{ij}^2$), and $z$ has at least $3 \ge 2$ distinct successors. Applying $\Gamma$ in $\mathfrak{N}$ with $(x, y, u, z) = (f(i, j), f(i+1, j), u, z)$ gives $(f(i+1, j), f(i+1, j+1)) \in R$, and applying $\Gamma$ with $(x, y, u, z) = (f(i, j), f(i, j+1), u, z)$ gives $(f(i, j+1), f(i+1, j+1)) \in R$.

   Finally, since $\mathfrak{N} \models \lambda_0$, for each $(i, j) \in \mathbb{N} \times \mathbb{N}$ there is a **unique** $t(i, j) \in D$ such that $P_{t(i,j)} \in \pi(f(i, j))$. Since $(f(i, j), f(i+1, j)) \in R$ and $f(i+1, j) \models P_{(i\bmod 3)^+(j\bmod 3)}$, $\lambda_{(i\bmod 3)(j\bmod 3)}^H$ at $f(i, j)$ forces $P_{d'} \in \pi(f(i+1, j))$ for some $d'$ with $(t(i, j), d') \in D_H$; uniqueness forces $d' = t(i+1, j)$, so $(t(i, j), t(i+1, j)) \in D_H$. Symmetrically, $\lambda_{(i\bmod 3)(j\bmod 3)}^V$ forces $(t(i, j), t(i, j+1)) \in D_V$. Hence $t$ tiles $\mathbb{N} \times \mathbb{N}$. $\square$

### Step 2.3: Conclusion via recursive inseparability

By the theorem of Gurevich and Koryakov (1972; see Börger, Grädel, and Gurevich, *The Classical Decision Problem*, Springer, 1997, Theorem 3.1.3), the sets
$$S_{\mathrm{per}} := \{\mathcal{D} : \mathcal{D} \text{ tiles } \mathbb{Z}_m \times \mathbb{Z}_m \text{ for some } m \ge 1\}, \qquad S_{\mathrm{no}} := \{\mathcal{D} : \mathcal{D} \text{ does not tile } \mathbb{N} \times \mathbb{N}\}$$
are recursively inseparable. Define $S_{\mathrm{fin}} := \{\mathcal{D} : \varphi_{\mathcal{D}} \text{ is locally } \mathcal{K}_{\Gamma_2}\text{-FINSAT}\}$. By Lemma 3, $S_{\mathrm{per}} \subseteq S_{\mathrm{fin}}$; by Lemma 4, $S_{\mathrm{fin}} \cap S_{\mathrm{no}} = \emptyset$. Therefore $S_{\mathrm{fin}}$ is undecidable. Since $\mathcal{D} \mapsto \varphi_{\mathcal{D}}$ is computable, local $\mathcal{K}_{\Gamma_2}$-FINSAT is undecidable. $\square$

---

## Verification Notes

[verify.py](verify.py) executes pure-integer checks covering:
1. Full construction and exhaustive Kripke/first-order verification of $\mathfrak{M} \models \Gamma_2$ and $\mathfrak{M}, w_0 \models \varphi_{\mathcal{D}}$ for $3m = 3$ ($125$ worlds) and $3m = 6$ ($476$ worlds), plus induced-submodel checks on $\mathfrak{M}_U$ and $\mathfrak{N}$.
2. Exhaustive verification of anti-transitivity ($x R u \wedge u R z \Rightarrow \neg x R z$) across all $45$ labels of $\mathfrak{N}$ and all $2$-step paths consistent with $\tau$.
3. Truth-table verification that $\Gamma_2^{\mathrm{grid}}$ and anti-transitivity imply $\Gamma$, and that $\Gamma_2$ admits a universal prenex form.
4. Complete pure-integer implementation of the greatest-fixed-point operator $F$ and $X^*$ from Part 1, tested on `7` formulas covering unsatisfiable ($\Diamond p \wedge \square\neg p$), infinity-axiom ($\Diamond p \wedge \square\Diamond p$), non-ramified-only ($\Diamond(p \wedge \Diamond q) \wedge \square\neg q$), transitive-box, disjunctive, and unsatisfiable-child cases.
5. Negative/corruption checks verifying that (a) dropping an edge $(w_{10}, w_{11})$ violates $\Gamma_2^{\mathrm{grid}}$, (b) using torus side $m = 4$ (not divisible by $3$) violates $\tau_2'$, (c) omitting unique-tile exclusion in $\lambda_0$ allows invalid domino transitions to satisfy $\lambda^H$, (d) deleting a transitive edge from $w_0$ violates $\Gamma_2^{\mathrm{trans}}$, (e) adding an edge $(b_{00}, h_0)$ violates condition (6) of $\tau_2'$, and (f)–(g) the $8$-world ($h_0$ carrying $H_0 \wedge P_{00}$) and $12$-world ($v_{10}, v_{01}, a_{00}$ carrying $H_0$ together with $\mathcal{L}_2$-predicates) counterexamples are both rejected by $\mathcal{H}_{\mathrm{exact}}$ in $\varphi_{\mathcal{D}}$.

---

## Scope and Non-Claims

- This proof settles **Question 2** (§6, p. 153) of `doi:10.4204/EPTCS.96.11` affirmatively using the paper's own universal first-order sentence $\Gamma_2$.
- It does **not** settle Question 1 (undecidable local SAT with decidable local FINSAT), Question 3 (equality-free formulas), or Question 4 ($\mathsf{NEXPTIME}$-hardness).
- Part 1 establishes membership of local $\mathcal{K}_{\Gamma_2}$-SAT in $\mathsf{EXPTIME}$; it does **not** claim $\mathsf{EXPTIME}$-completeness or $\mathsf{PSPACE}$ membership.
- The finite checks in [verify.py](verify.py) sanity-check the constructions and decision procedure on finite instances; the full theorems rest on the proofs above.
