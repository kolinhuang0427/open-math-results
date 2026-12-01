# Proof: Matching-Lean Clause-Sets of Arbitrary Deficiency and Arbitrarily High Minimum Literal-Degree

This document settles **Question `que:exmpmlean1`** from Oliver Kullmann and Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms* (`arXiv:1408.0629v5`, Section 10, `L4047–4049`, originating in *SAT 2011* / `arXiv:1010.5756v3`, `L1176`) in the **affirmative** for **both** parts ($\mu\mathrm{ld}(F) \ge k+1$ and $\mu\mathrm{ld}(F) \ge K$ for arbitrary $k, K \in \mathbb{N}$). We also provide an **unsatisfiable** analogue for every $k \ge 2$ (strengthening Lemma `lem:exmpmlean`, `L4036–4038`).

---

## 1. Preliminaries & Exact Definitions (`arXiv:1408.0629v5`)

Following `arXiv:1408.0629v5` (`L2333–2367, L2537–2584, L4027`), let $\mathbb{N} = \{1, 2, \dots\}$. For a finite variable set $V = \{1, \dots, n\} \subset \mathbb{N}$:
- The literal set is $\mathrm{lit}(V) = V \cup \overline{V} = \{1, \dots, n, -1, \dots, -n\}$, where $\overline{v} = -v$ and $\overline{-v} = v$.
- A *clause* $C \subset \mathrm{lit}(V)$ is clash-free ($C \cap \overline{C} = \emptyset$); a *clause-set* $F$ is a finite set of distinct clauses.
- A clause $C$ over $V$ is *full* if $\mathrm{var}(C) = V$, and $A(V) = \{C \in \mathrm{Cl} : \mathrm{var}(C) = V\}$ has $|A(V)| = 2^{|V|}$ full clauses. Note that if $C \in A(V)$, its elementwise complement $\overline{C} = \{-x : x \in C\}$ is also in $A(V)$, $\overline{\overline{C}} = C$, $\overline{C} \ne C$ (for $|V| \ge 1$), and $C \cap \overline{C} = \emptyset$. Thus $A(V)$ partitions into $2^{|V|-1}$ disjoint complementary pairs $\{C, \overline{C}\}$.
- For $F \in \mathrm{Cls}$ with $\mathrm{var}(F) = V$ and $n = n(F) = |V|$, $c(F) = |F|$, $\delta(F) = c(F) - n(F)$, and $\mathrm{ld}_F(x) = |\{C \in F : x \in C\}|$, we have $\mu\mathrm{ld}(F) = \min_{x \in \mathrm{lit}(F)} \mathrm{ld}_F(x)$.
- For $\emptyset \ne U \subseteq V$, the restriction $F[U]$ consists of the subclauses $\{C \cap \mathrm{lit}(U) : C \in F,\ \mathrm{var}(C) \cap U \ne \emptyset\}$ (keeping multiplicities if clauses collide, equivalently $c(F[U]) = |\{C \in F : \mathrm{var}(C) \cap U \ne \emptyset\}|$), so
  $$\delta(F[U]) = |\{C \in F : \mathrm{var}(C) \cap U \ne \emptyset\}| - |U|.$$
- By Tarsi's Lemma / Kullmann (`L2559, L2577–2580`), $F \ne \top$ is *matching-lean* ($F \in \mathcal{M}\text{-}\mathrm{Lean}$) if and only if
  $$\mathrm{surp}(F) := \min_{\emptyset \ne U \subseteq \mathrm{var}(F)} \delta(F[U]) \ge 1.$$
  Directly by definition of a matching autarky (`L2553`), $\varphi$ is a non-trivial matching autarky for $F$ iff $U := \mathrm{var}(\varphi) \cap \mathrm{var}(F) \ne \emptyset$, $\varphi$ satisfies every clause $C \in F$ with $\mathrm{var}(C) \cap U \ne \emptyset$, and there is an injection selecting for each such touched clause $C$ a satisfied literal $\ell_C \in C \cap \varphi^{-1}(1)$ with pairwise distinct underlying variables $\mathrm{var}(\ell_C) \in U$.

---

## 2. Main Theorem (Positive Settlement of `Question que:exmpmlean1`)

**Theorem 1.** *For every $k \in \mathbb{N}$ and every $K \in \mathbb{N}$, there exists a clause-set $F_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$ with $n(F_{k,K}) > 0$, $F_{k,K} \notin \mathrm{Lean}$, and*
$$\mu\mathrm{ld}(F_{k,K}) \ge \max(K, k + 1).$$

### Construction

Given $k \ge 1$ and $K \ge 1$, set:
$$K' := \max(K, k + 1) \ge 2, \qquad n := \max(2K', k + 2, 4), \qquad c := n + k.$$
Set $p := \lfloor c / 2 \rfloor$ and $r := c - 2p \in \{0, 1\}$. Let $V := \{1, \dots, n\}$, and fix $p + r$ distinct complementary pairs $\{C_1, \overline{C}_1\}, \dots, \{C_{p+r}, \overline{C}_{p+r}\} \subseteq A(V)$ (choosing, for instance, the lexicographically first $p+r$ assignments in $\{0,1\}^{n-1}$ fixing variable $1$ positive in $C_j$). Define
$$F_{k,K} := \bigcup_{j=1}^{p} \{C_j, \overline{C}_j\} \;\cup\; \begin{cases} \emptyset & \text{if } r = 0, \\ \{C_{p+1}\} & \text{if } r = 1. \end{cases}$$

### Proof of All Required Properties

1. **Well-definedness ($p + r \le 2^{n-1}$ and distinct full clauses):**
   Since $n \ge k + 2$, we have
   $$c = n + k \le 2n - 2,$$
   and hence
   $$p + r = \left\lceil \frac{n + k}{2} \right\rceil \le n - 1.$$
   Because $n \ge 4$, $2^{n-1} > n - 1$ holds (at $n = 4$: $8 > 3$; if $2^{n-1} > n - 1$ for $n \ge 4$, then $2^n > 2n - 2 > n$), so $p + r \le n - 1 < 2^{n-1}$ pairs always exist inside $A(V)$. The $2p + r = c$ clauses are pairwise distinct elements of $A(V)$, so $F_{k,K}$ is a valid clause-set of distinct full clauses over $V$.

2. **Variables, size, and deficiency:**
   Since $c \ge 1$ and every clause of $F_{k,K}$ has variable set $V$, we have $\mathrm{var}(F_{k,K}) = V$, $n(F_{k,K}) = n \ge 4 > 0$, $c(F_{k,K}) = c = n + k$, and therefore
   $$\delta(F_{k,K}) = c - n = k.$$

3. **Matching-leanness ($\mathrm{surp}(F_{k,K}) = k \ge 1$, hence $F_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$):**
   Let $\emptyset \ne U \subseteq V$. Because every clause $C \in F_{k,K}$ satisfies $\mathrm{var}(C) = V \supseteq U$, we have $\mathrm{var}(C) \cap U = U \ne \emptyset$ for **every** $C \in F_{k,K}$. Hence every non-empty variable subset $U$ touches all $c = n + k$ clauses:
   $$\delta(F_{k,K}[U]) = c - |U| = n + k - |U| \ge n + k - n = k \ge 1,$$
   with equality at $U = V$. Therefore $\mathrm{surp}(F_{k,K}) = k \ge 1$, so $F_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$.

   *(Direct matching verification without invoking Tarsi's Lemma:)* For any partial assignment $\varphi$ with $U := \mathrm{var}(\varphi) \cap V \ne \emptyset$, $\varphi$ touches all $c = n + k$ clauses, whereas any injection matching touched clauses to distinct variables in $U$ can select at most $|U| \le n < n + k = c$ clauses; thus no non-trivial matching autarky exists.

4. **Non-leanness ($F_{k,K} \notin \mathrm{Lean}$):**
   Since $c = n + k \le 2n - 2 < 2^n = |A(V)|$ (as $n \ge 4$), there exists at least one full clause $D \in A(V) \setminus F_{k,K}$. The total assignment $\varphi_D : V \to \{0,1\}$ falsifying $D$ (setting $x \mapsto 0$ for every $x \in D$) falsifies no clause in $F_{k,K}$, because every $C \in F_{k,K} \subseteq A(V)$ satisfies $C \ne D$ and hence clashes with $D$ ($C \cap \overline{D} \ne \emptyset$, giving at least one satisfied literal under $\varphi_D$). Therefore $F_{k,K} \in \mathrm{Sat}$. Since $\mathrm{Lean} \subseteq \mathrm{Usat} \cup \{\top\}$ (`L2543`) and $F_{k,K} \ne \top$, it follows that $F_{k,K} \notin \mathrm{Lean}$.

5. **Minimum literal-degree ($\mu\mathrm{ld}(F_{k,K}) \ge \max(K, k+1)$):**
   For every $j \in \{1, \dots, p\}$ and every literal $x \in \mathrm{lit}(V)$, the full clause $C_j$ contains either $x$ or $\overline{x}$ (and not both), so $x$ belongs to **exactly one** of $C_j$ or $\overline{C}_j$. Hence every complementary pair $\{C_j, \overline{C}_j\}$ contributes $+1$ to $\mathrm{ld}_{F_{k,K}}(x)$, yielding
   $$\mathrm{ld}_{F_{k,K}}(x) \ge p \qquad \text{for all } x \in \mathrm{lit}(V) = \mathrm{lit}(F_{k,K}).$$
   Finally, since $n \ge 2K'$ and $k \ge 1$, we have $c = n + k \ge 2K' + 1 > 2K'$, so
   $$\mu\mathrm{ld}(F_{k,K}) \ge p = \left\lfloor \frac{n + k}{2} \right\rfloor \ge K' = \max(K, k + 1). \quad \blacksquare$$

*(Remark: Notice that in fact $\mu\mathrm{ld}(F_{k,K}) \ge \max(K, k+1)$ holds simultaneously for **both** parts of `Question que:exmpmlean1`, and for $k=1, K=2$ with $n=4, c=5$ we already get a $4$-variable, $5$-clause full clause-set with $\delta = 1, \mu\mathrm{ld} = 2$.)*

---

## 3. Corollary: Unsatisfiable Examples for Every $k \ge 2$

In `arXiv:1408.0629v5` (`L4046`), Kullmann and Zhao note that for $k = 1$, $\mathcal{M}\text{-}\mathrm{Lean}_{\delta=1} \cap \mathrm{Usat} = \mathcal{MU}_{\delta=1} \subseteq \mathrm{Lean}$, where $\min_{v} \mathrm{vd}_F(v) \le \mathrm{nM}(1) = 2$ prevents $\mu\mathrm{ld}(F) \ge 2$ in the unsatisfiable case. For $k \ge 2$, Lemma `lem:exmpmlean` (`L4037`) produced *unsatisfiable* examples with $\mathrm{ld}_F(v) \ge K$ (positive literals only). Adding two opposite unit clauses extends Theorem 1 to unsatisfiable clause-sets for every $k \ge 2$:

**Corollary 2.** *For every integer $k \ge 2$ and every $K \in \mathbb{N}$, there exists an **unsatisfiable** clause-set $F^{\mathrm{UNSAT}}_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k} \cap \mathrm{Usat}$ with $n(F^{\mathrm{UNSAT}}_{k,K}) > 0$ and $\mu\mathrm{ld}(F^{\mathrm{UNSAT}}_{k,K}) \ge \max(K, k + 1)$.*

### Proof
Set $K' := \max(K, k + 1) \ge 3$, $n := \max(2K', k + 4, 6)$, and $c' := n + k - 2$. Let $p' := \lfloor c'/2 \rfloor$ and $r' := c' - 2p' \in \{0, 1\}$. Since $n \ge k + 4$, we have $p' + r' = \lceil (n + k - 2)/2 \rceil \le n - 3 < 2^{n-1}$, so we may choose $p' + r'$ complementary pairs in $A(V)$ ($V = \{1, \dots, n\}$) and form the full clause-set $F_{\mathrm{full}}$ with $c'$ distinct full clauses ($p'$ pairs plus $r'$ single full clause). Define
$$F^{\mathrm{UNSAT}}_{k,K} := \{\{1\}, \{-1\}\} \cup F_{\mathrm{full}}.$$
1. Because every clause in $F_{\mathrm{full}}$ has length $n \ge 6 > 1$, the clauses $\{1\}, \{-1\}$ are distinct from $F_{\mathrm{full}}$, so $c(F^{\mathrm{UNSAT}}_{k,K}) = 2 + (n + k - 2) = n + k$, $\mathrm{var}(F^{\mathrm{UNSAT}}_{k,K}) = V$, and $\delta(F^{\mathrm{UNSAT}}_{k,K}) = k$.
2. Because $\{\{1\}, \{-1\}\} \subseteq F^{\mathrm{UNSAT}}_{k,K}$, $F^{\mathrm{UNSAT}}_{k,K} \in \mathrm{Usat}$ (and since $n \ge 6$, it has strictly more clauses than $\{\{1\}, \{-1\}\}$, hence is not minimally unsatisfiable).
3. For any $\emptyset \ne U \subseteq V$:
   - If $1 \in U$, then $U$ hits $\{1\}$, $\{-1\}$, and all $c'$ clauses of $F_{\mathrm{full}}$, so $\delta(F^{\mathrm{UNSAT}}_{k,K}[U]) = (n + k) - |U| \ge k \ge 2$.
   - If $1 \notin U$, then $|U| \le n - 1$ and $U$ hits all $c' = n + k - 2$ full clauses of $F_{\mathrm{full}}$, so $\delta(F^{\mathrm{UNSAT}}_{k,K}[U]) = (n + k - 2) - |U| \ge (n + k - 2) - (n - 1) = k - 1 \ge 1$ (using $k \ge 2$).
   Hence $\mathrm{surp}(F^{\mathrm{UNSAT}}_{k,K}) = k - 1 \ge 1$, so $F^{\mathrm{UNSAT}}_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$.
4. Because $k \ge 2$ and $n \ge 2K'$, $c' = n + k - 2 \ge 2K'$, so every literal $x \in \mathrm{lit}(V)$ appears at least $p' = \lfloor c'/2 \rfloor \ge K' = \max(K, k + 1)$ times in $F_{\mathrm{full}} \subseteq F^{\mathrm{UNSAT}}_{k,K}$. Thus $\mu\mathrm{ld}(F^{\mathrm{UNSAT}}_{k,K}) \ge \max(K, k + 1)$. $\quad \blacksquare$

---

## 4. Boundary Note on Related Open Conjectures in `arXiv:1408.0629v5`

- In `arXiv:1408.0629v5` Example `exp:mlcr` (`L3932–3945`), Kullmann and Zhao already noted that any full clause-set $F \subseteq A(V)$ with $n < |F| < 2^n$ lies in $\mathcal{M}_{\mathrm{CR}} \subset \mathcal{M}\text{-}\mathrm{Lean}$. Theorem 1 shows that **precisely within this full-clause family** (specifically by pairing complementary clauses $\{C_j, \overline{C}_j\}$ instead of all-positive/nearly-positive clauses $M(V)$), one immediately eliminates all singular variables and achieves arbitrarily high $\mu\mathrm{ld}(F)$ at every deficiency $k \ge 1$.
- Because $F_{k,K}$ is easily satisfiable (any assignment outside the $c < 2^n$ forbidden ones satisfies it) and $F^{\mathrm{UNSAT}}_{k,K}$ contains the trivial conflict $\{\{1\}, \{-1\}\}$, these constructions settle `Question que:exmpmlean1` completely without resolving `Conjecture con:findauthard` (polynomial-time computation of a non-trivial autarky in general $\mathcal{M}_{\mathrm{CR}}$ instances).
