# Proof: All Four Remaining Queries in Table 1 of `arXiv:cs/0308014v2` Remain Inexpressible in SA with Order

## Result

**Theorem.** Let $\Omega = \{=, <\}$, where $<$ is a total order on the domain $\mathbb{U}$ (without constants), and let $\mathrm{SA}(<)$ denote the semijoin algebra over $\Omega$ as defined in `arXiv:cs/0308014v2` (`expr_pwr_sa.tex`, L120–143). Then **none** of the four remaining SA-inexpressible queries in Table 1 (`tab:delineate`, L299–327) becomes expressible in $\mathrm{SA}(<)$:

1. **$R \circ S \cap T$** (for binary relations $R, S, T$): neither the Boolean query $R \circ S \cap T \neq \emptyset$ (nor its complement $R \circ S \cap T = \emptyset$) nor the binary query returning the relation $R \circ S \cap T$ is expressible in $\mathrm{SA}(<)$.
2. **$T \subseteq R \circ S$** (for binary relations $R, S, T$): the Boolean query $T \subseteq R \circ S$ is inexpressible in $\mathrm{SA}(<)$ (and our witness pair also separates $T = R \circ S$ from $T \neq R \circ S$).
3. **$\exists$ cycle of length $k$** ($k \ge 3$, for a binary edge relation $R$): inexpressible in $\mathrm{SA}(<)$ for every integer $k \ge 3$ (directed simple cycles, matching `expr_pwr_sa.tex` L509–531; for $k = 3$, symmetrizing $R$ also proves undirected triangles inexpressible).
4. **$\exists$ simple path of length $k$** ($k \ge 3$, for a binary edge relation $R$): inexpressible in $\mathrm{SA}(<)$ for every integer $k \ge 3$ (directed simple paths of $k$ edges / $k+1$ distinct vertices, matching L500–525; symmetrizing $R$ also proves undirected simple paths of length $k$ inexpressible).

*(For completeness, the other entries of Table 1 were already settled in Section 5 of `arXiv:cs/0308014v2`: $\exists \ge k$ elements ($k \ge 3$) is expressible with order (L543–554), while $R \times S \subseteq T$, $T = R \times S$, and $R \circ S \subseteq T$ remain inexpressible with order (L561–605). Thus the status in $\mathrm{SA}(<)$ of every entry of Table 1 is completely resolved.)*

---

## Preliminaries and Reduction to the Semijoin Game

For any two finite ordered databases $A, B$ over a schema $\mathbf{S}$, suppose Duplicator wins the $n$-round semijoin game $G_n(A, \langle\rangle; B, \langle\rangle)$ over $\Omega = \{=, <\}$ for every $n \ge 1$ (with $A = A_n, B = B_n$ depending on $n$).

- **Boolean queries.** In `expr_pwr_sa.tex`, a Boolean query $Q$ is expressed by an SA expression $E$ (over $\mathbf{S}$, of some arity $a \ge 0$) via nonemptiness: $D \models Q \iff E(D) \neq \emptyset$. (Equivalently, if a sentence/0-ary expression is used, Proposition 1 applies directly to $\bar{a} = \bar{b} = \langle\rangle$.) Suppose $E$ has nesting depth $\le m$ in semijoins and projections, and suppose $A_n \models Q$ while $B_n \not\models Q$ for all $n$. Choose $n = m + 1$.
  - If $a = 0$: $\langle\rangle \in E(A_n)$ and $\langle\rangle \notin E(B_n)$, contradicting Proposition 1 (`lem:S_m`) for $G_m(A_n, \langle\rangle; B_n, \langle\rangle)$ (which Duplicator wins since $n > m$).
  - If $a \ge 1$: by structural induction on the definition of SA (L120–143), every $a$-tuple produced by $E$ lies in $T_{A_n}$ (relations are in $T_{A_n}$; $-, \sigma$ return subsets of their argument; if $E = E_1 \cup E_2$ then every tuple in $E(D)$ lies in either $E_1(D) \subseteq T_D$ or $E_2(D) \subseteq T_D$; $\ltimes$ returns a subset of its left argument; and $\pi_X$ maps a subset of $\pi_Y(R)$ to a subset of $\pi_{X'}(R)$ where $X'$ is the corresponding subset of $\{1, \dots, \mathrm{arity}(R)\}$).
  - Hence if $E(A_n) \neq \emptyset = E(B_n)$, pick $\bar{c} \in E(A_n) \subseteq T_{A_n}$ as Spoiler's opening move in $G_{m+1}(A_n, \langle\rangle; B_n, \langle\rangle)$. Any legal answer $\bar{d} \in T_{B_n}$ satisfies $\bar{d} \notin E(B_n)$, contradicting Proposition 1 for $G_m(A_n, \bar{c}; B_n, \bar{d})$.
- **Binary query $R \circ S \cap T$.** If an $\mathrm{SA}(<)$ expression $E$ computed the relation $R \circ S \cap T$, then $E(D) \neq \emptyset \iff D \models (R \circ S \cap T \neq \emptyset)$, reducing immediately to the Boolean case above.

(Note: if the empty tuple $\langle\rangle$ is included in $T_A$ via $X = \emptyset$, matching $\langle\rangle$ with $\langle\rangle$ preserves all conditions trivially. We explicitly handle $|\bar{c}| = 0$ below.)

---

## Lemma 1 (1D Order-Rank Step)

For integers $m \ge 1$ and $L \ge 0$, define the interior $M_{m, L} := \{x \in [1..m] : L + 1 \le x \le m - L\}$ (so $M_{m, 0} = [1..m]$, and $M_{m, L} \subseteq M_{m, L'}$ whenever $L \ge L'$). Write $x \equiv_{m, L} y$ for $x, y \in [1..m]$ if either $x = y$ or both $x, y \in M_{m, L}$. Note that $\equiv_{m, L}$ is an equivalence relation whose classes are $M_{m, L}$ and the singletons outside $M_{m, L}$, and $x \equiv_{m, L} y \implies x \equiv_{m, L'} y$ for $L \ge L'$.

For $u, v \in [1..m]$, define $\operatorname{cmp}(u, v) := -1$ if $u < v$, $0$ if $u = v$, and $+1$ if $u > v$.

For $u, v, p \in [1..m]$ and $L' \ge 0$, define the admissible target set
$$T(u, v, p; m, L') := \{q \in [1..m] : \operatorname{cmp}(q, v) = \operatorname{cmp}(p, u) \text{ and } q \equiv_{m, L'} p\}.$$

**Lemma 1.** Let $L' \ge 0$, $L \ge L' + 2$, and $m \ge 2L + 1$. For all $u, v, p \in [1..m]$ with $u \equiv_{m, L} v$:
1. If $p = u$, then $T(u, v, p; m, L') = \{v\}$.
2. If $p \neq u$ and $p \notin M_{m, L'}$, then $T(u, v, p; m, L') = \{p\}$.
3. If $p \neq u$, $p \in M_{m, L'}$, and $u = v$, then $p \in T(u, v, p; m, L')$ (so the set is nonempty). Moreover, if $p \in M_{m, L}$ as well, then $|T(u, v, p; m, L')| \ge 2$.
4. If $p \neq u$, $p \in M_{m, L'}$, and $u \neq v$, then $|T(u, v, p; m, L')| \ge 2$. Specifically, if $p < u$ then $\{L'+1, L'+2\} \subseteq T(u, v, p; m, L')$, and if $p > u$ then $\{m-L'-1, m-L'\} \subseteq T(u, v, p; m, L')$.

In all four cases, $T(u, v, p; m, L') \neq \emptyset$.

*Proof.*
1. $\operatorname{cmp}(q, v) = 0 \iff q = v$, and $u \equiv_{m, L} v \implies u \equiv_{m, L'} v$ since $L \ge L'$.
2. $q \equiv_{m, L'} p$ forces $q = p$ because $p \notin M_{m, L'}$. To see $\operatorname{cmp}(p, v) = \operatorname{cmp}(p, u)$: if $u = v$ this is trivial; if $u \neq v$ then $u, v \in M_{m, L} = [L+1..m-L]$. If $p \le L'$ then $p \le L' < L+1 \le u, v$ so both signs are $-1$; if $p \ge m-L'+1$ then $p > m-L' > m-L \ge u, v$ so both signs are $+1$.
3. $q = p$ trivially satisfies $\operatorname{cmp}(p, u) = \operatorname{cmp}(p, u)$ and $p \equiv_{m, L'} p$. If moreover $p \in M_{m, L}$, then $p \ge L+1 \ge L'+3 > L'+1$ and $p \le m-L \le m-L'-2 < m-L'$. Thus if $p < u$ then $L'+1 \in M_{m, L'}$ satisfies $L'+1 < p < u$, so $\{L'+1, p\} \subseteq T$; if $p > u$ then $m-L' \in M_{m, L'}$ satisfies $m-L' > p > u$, so $\{p, m-L'\} \subseteq T$.
4. Since $u \neq v$ and $u \equiv_{m, L} v$, we have $u, v \in M_{m, L} = [L+1..m-L]$. Because $L \ge L'+2$ and $m \ge 2L+1 \ge 2L'+5$:
   - $L'+1 < L'+2 < L'+3 \le L+1 \le v$, and $L'+2 \le m - L' - 3 < m - L'$, so $\{L'+1, L'+2\} \subseteq M_{m, L'}$ are both strictly less than $v$. If $p < u$, both satisfy $\operatorname{cmp}(q, v) = -1 = \operatorname{cmp}(p, u)$ and $q \equiv_{m, L'} p$.
   - Symmetrically, $v \le m-L \le m-L'-2 < m-L'-1 < m-L'$, and $m-L'-1 \ge L'+4 > L'+1$, so $\{m-L'-1, m-L'\} \subseteq M_{m, L'}$ are both strictly greater than $v$. If $p > u$, both lie in $T$. $\square$

---

## Lemma 2 (Unified Game Lemma for Block-Ordered Matchings + Off-Diagonal-Plus-Middle)

Fix $k \ge 3$ and a schema $\mathbf{S}$ of binary relations $\{R_1, \dots, R_s\}$ whose relations occupy pairs of distinct blocks $(a_1, b_1), \dots, (a_s, b_s) \in \{1, \dots, k\}^2$ ($a_\ell \neq b_\ell$) with pairwise distinct **unordered** pairs $\{a_1, b_1\}, \dots, \{a_s, b_s\}$, such that every block $j \in \{1, \dots, k\}$ appears in at least one $a_\ell$ or $b_\ell$.

For any $n \ge 1$, set $m := 4n + 3$ and $c := 2n + 2$, and take the ordered domain $U := \bigsqcup_{j=1}^k U_j$ where $U_j := \{(j, i) : 1 \le i \le m\}$, ordered lexicographically so that $U_1 < U_2 < \dots < U_k$ and $(j, i) < (j, i') \iff i < i'$. Write $\mathrm{blk}(j, i) := j$ and $\mathrm{pos}(j, i) := i$.

Assign each relation $R_\ell$ (on blocks $(a_\ell, b_\ell)$) to one of three types, identically in $A_n$ and $B_n$ except possibly on type (iii):
- **(i) Matching:** $A_n(R_\ell) = B_n(R_\ell) = \{((a_\ell, i), (b_\ell, i)) : 1 \le i \le m\}$.
- **(ii) Off-diagonal:** $A_n(R_\ell) = B_n(R_\ell) = \{((a_\ell, i), (b_\ell, i')) : 1 \le i, i' \le m,\; i \neq i'\}$.
- **(iii) Off-diagonal plus middle:** one of $\{A_n, B_n\}$ gets $\{((a_\ell, i), (b_\ell, i')) : i \neq i'\} \cup \{((a_\ell, c), (b_\ell, c))\}$ and the other gets $\{((a_\ell, i), (b_\ell, i')) : i \neq i'\}$.

**Lemma 2.** Duplicator wins the $n$-round semijoin game $G_n(A_n, \langle\rangle; B_n, \langle\rangle)$ over $\Omega = \{=, <\}$.

*Proof.* For $r \in \{0, 1, \dots, n\}$, set $L_r := 2r$. Note that:
- $L_n = 2n$, $M_{m, L_n} = [2n+1..2n+3]$, so **$c = 2n+2 \in M_{m, L_n} \subseteq M_{m, L_r}$** for all $r$.
- For every $r \in \{1, \dots, n\}$, $L_r = L_{r-1} + 2$ and $m = 4n + 3 \ge 2L_r + 3 > 2L_r + 1$.

Define the binary relation $I_r$ between $T_{A_n} \cup \{\langle\rangle\}$ and $T_{B_n} \cup \{\langle\rangle\}$ by: $(\bar{a}, \bar{b}) \in I_r$ iff $|\bar{a}| = |\bar{b}|$ and for every coordinate $t \in \{1, \dots, |\bar{a}|\}$, $\mathrm{blk}(a_t) = \mathrm{blk}(b_t)$ and $\mathrm{pos}(a_t) \equiv_{m, L_r} \mathrm{pos}(b_t)$.

**Check that $I_r$ implies identical projection signatures and internal atomic $\{=, <\}$-types:**
- $|\bar{a}| = 0$: trivial.
- $|\bar{a}| = 1$: since $m = 4n+3 \ge 7 \ge 2$, every element $(j, i) \in U_j$ appears in $\pi_1(R_\ell)$ iff $j = a_\ell$, and in $\pi_2(R_\ell)$ iff $j = b_\ell$ (for every type (i), (ii), (iii)). Thus the projection signature of $(j, i)$ depends only on $j = \mathrm{blk}(j, i)$. Internal atomic type is trivial ($x_1 = x_1$).
- $|\bar{a}| = 2$: the unordered block pairs $\{a_\ell, b_\ell\}$ are pairwise distinct with $a_\ell \neq b_\ell$, so for any $\bar{a} \in T_{A_n}$ (resp. $\bar{b} \in T_{B_n}$), $\bar{a} \in A_n(R_\ell) \iff (\mathrm{blk}(a_1), \mathrm{blk}(a_2)) = (a_\ell, b_\ell)$ (and analogously for $\bar{b} \in B_n(R_\ell)$), and no $2$-tuple lies in two different relations. Moreover $a_1 < a_2 \iff a_\ell < b_\ell \iff b_1 < b_2$ (and $a_1 \neq a_2$, $b_1 \neq b_2$).

**Induction on $r = 0, 1, \dots, n$:** We prove that if $(\bar{a}, \bar{b}) \in I_r$ (and $(\bar{a}, \bar{b}) = (\langle\rangle, \langle\rangle)$ or $\bar{a} \in T_{A_n}, \bar{b} \in T_{B_n}$), then Duplicator wins $G_r(A_n, \bar{a}; B_n, \bar{b})$.
- Base case $r = 0$: vacuous (0 rounds remain).
- Step $r - 1 \to r$ ($r \ge 1$): write $L := L_r$ and $L' := L_{r-1}$ (so $L = L' + 2$). Let $(X, Y) \in \{(A_n, B_n), (B_n, A_n)\}$, let $(\bar{x}, \bar{y}) = (\bar{a}, \bar{b})$ if $X = A_n$ and $(\bar{b}, \bar{a})$ otherwise (so $(\bar{x}, \bar{y}) \in I_r$), and suppose Spoiler picks $\bar{c} \in T_X$. We construct $\bar{d} \in T_Y$ with the same length and block tuple as $\bar{c}$, matching $\operatorname{cmp}(d_t, y_s) = \operatorname{cmp}(c_t, x_s)$ for all $t, s$, and satisfying $\mathrm{pos}(d_t) \equiv_{m, L'} \mathrm{pos}(c_t)$ for all $t$. (Then $(\bar{c}, \bar{d})$ or $(\bar{d}, \bar{c})$ lies in $I_{r-1}$, so $\bar{d}$ automatically has the same projection signature and internal atomic type as $\bar{c}$, hence is a legal answer, and the induction hypothesis closes the round.)

  For each coordinate $t$ of $\bar{c}$ with block $j = \mathrm{blk}(c_t)$ and position $p = \mathrm{pos}(c_t)$:
  - Note that for any $s$ with $\mathrm{blk}(x_s) \neq j$, $\operatorname{cmp}(d_t, y_s) = \operatorname{cmp}(j, \mathrm{blk}(y_s)) = \operatorname{cmp}(j, \mathrm{blk}(x_s)) = \operatorname{cmp}(c_t, x_s)$ holds automatically.
  - Because every relation has $a_\ell \neq b_\ell$, $\bar{x}$ has at most one coordinate in block $j$.
    - If $\bar{x}$ has no coordinate in block $j$, define $S_t := \{q \in [1..m] : q \equiv_{m, L'} p\}$. Notice $p \in S_t$, and if $p \in M_{m, L'}$ then $S_t = M_{m, L'}$ has size $m - 2L' \ge 7 \ge 2$.
    - If $\bar{x}$ has a unique coordinate $x_s$ in block $j$ (with $u = \mathrm{pos}(x_s), v = \mathrm{pos}(y_s)$, so $u \equiv_{m, L} v$), define $S_t := T(u, v, p; m, L')$, which is nonempty by Lemma 1.

  Now choose $\bar{d}$ by cases on $\bar{c}$:
  - **Case $|\bar{c}| = 0$:** pick $\bar{d} = \langle\rangle$.
  - **Case $|\bar{c}| = 1$:** pick any $q \in S_1$ and set $\bar{d} = ((j_1, q))$. Since every vertex of $U_{j_1}$ belongs to $T_Y$, $\bar{d} \in T_Y$.
  - **Case $|\bar{c}| = 2$, $R_\ell$ is type (i) (matching):** here $\mathrm{pos}(c_1) = \mathrm{pos}(c_2) = p$.
    - If $\bar{x}$ intersects both blocks $a_\ell, b_\ell$, then since block pairs are distinct, $\bar{x}$ is itself a tuple of $X(R_\ell)$, so $\mathrm{pos}(x_1) = \mathrm{pos}(x_2) = u$ and $\mathrm{pos}(y_1) = \mathrm{pos}(y_2) = v$ (as $\bar{y} \in Y(R_\ell)$). Hence $S_1 = S_2$. Pick any $q \in S_1$ and set $\bar{d} = ((a_\ell, q), (b_\ell, q)) \in Y(R_\ell)$.
    - If $\bar{x}$ intersects only one of $\{a_\ell, b_\ell\}$, say $a_\ell$, then $S_1 \subseteq S_2$ (every $q \in S_1$ satisfies $q \equiv_{m, L'} p$). Pick any $q \in S_1$ and set $\bar{d} = ((a_\ell, q), (b_\ell, q)) \in Y(R_\ell)$. (Symmetric for $b_\ell$.)
    - If $\bar{x}$ intersects neither block, pick $\bar{d} = ((a_\ell, p), (b_\ell, p)) \in Y(R_\ell)$.
  - **Case $|\bar{c}| = 2$, $R_\ell$ is type (ii) or (iii) (off-diagonal, possibly plus $(c, c)$):** write $p_1 = \mathrm{pos}(c_1), p_2 = \mathrm{pos}(c_2)$. We need $(q_1, q_2) \in S_1 \times S_2$ with $((a_\ell, q_1), (b_\ell, q_2)) \in Y(R_\ell)$.
    - If there exists $(q_1, q_2) \in S_1 \times S_2$ with $q_1 \neq q_2$, we are done because every off-diagonal pair lies in $Y(R_\ell)$.
    - Otherwise, since $S_1, S_2$ are nonempty, we must have $S_1 = S_2 = \{q\}$ for a single $q \in [1..m]$. We prove that $((a_\ell, q), (b_\ell, q)) \in Y(R_\ell)$!
      First, $q \in M_{m, L'}$: indeed, if $q \notin M_{m, L'}$, then for each $t \in \{1, 2\}$ either $S_t$ has no constraint (forcing $p_t = q$), or $p_t = u_t$ and $v_t = q \notin M_{m, L'}$ (forcing $u_t = v_t = q$ since $u_t \equiv_{m, L} v_t$, hence $p_t = q$), or $p_t \neq u_t$ (so by Lemma 1(2)–(4), $q \in S_t \subseteq M_{m, L'}$ unless $p_t \notin M_{m, L'}$, forcing $p_t = q$). Thus $p_1 = p_2 = q \notin M_{m, L'}$, impossible because in both $A_n$ and $B_n$ the only possible diagonal tuple in $R_\ell$ has $p_1 = p_2 = c \in M_{m, L_n} \subseteq M_{m, L'}$.
      Now, since $q \in M_{m, L'}$ and $|S_t| = 1$ for both $t = 1, 2$, Lemma 1(3)–(4) rules out unconstrained coordinates (which have $|S_t| = |M_{m, L'}| \ge 7$), rules out $u_t \neq v_t$ with $p_t \neq u_t$ (which gives $|S_t| \ge 2$), and rules out $u_t = v_t$ with $p_t \in M_{m, L}$ (which gives $|S_t| \ge 2$). Hence $\bar{x}$ has coordinates in **both** blocks $a_\ell$ and $b_\ell$ — meaning $\bar{x} \in X(R_\ell)$ and $\bar{y} \in Y(R_\ell)$! — and for each $t \in \{1, 2\}$, either:
      - (a) $p_t = u_t$ and $v_t = q$, or
      - (b) $u_t = v_t$, $p_t = q \in M_{m, L'} \setminus M_{m, L}$, and $p_t \neq u_t$.
      Check the four subcases for $(t=1, t=2)$:
      - **(a, a):** $v_1 = v_2 = q$, so $((a_\ell, q), (b_\ell, q)) = \bar{y} \in Y(R_\ell)$! Done.
      - **(b, b):** then $p_1 = p_2 = q \in M_{m, L'} \setminus M_{m, L}$, impossible because any diagonal pair in $X(R_\ell)$ has $p_1 = p_2 = c \in M_{m, L_n} \subseteq M_{m, L}$!
      - **(a, b):** $p_1 = u_1, v_1 = q \in M_{m, L'} \setminus M_{m, L}$, and $u_2 = v_2$ with $p_2 = q$. Notice $v_1 = q \notin M_{m, L}$; since $u_1 \equiv_{m, L} v_1$, this forces $u_1 = v_1 = q$! Hence $p_1 = u_1 = q = p_2$, so $(p_1, p_2) = (q, q)$ is a diagonal pair in $X(R_\ell)$ with $q \notin M_{m, L}$, again contradicting $c \in M_{m, L}$!
      - **(b, a):** symmetric to (a, b), contradiction!

  Thus in every case $\bar{d} \in T_Y$ is a legal answer with $(\bar{c}, \bar{d})$ (or $(\bar{d}, \bar{c})$) in $I_{r-1}$. $\square$

*(Remark: Even if projections in SA are extended to allow repetitions and permutations of columns, every tuple in $T_X$ still has coordinates drawn from a single binary relation, hence at most two distinct coordinates from two distinct blocks; assigning $q_t$ to the distinct blocks yields the exact same proof for $\mathrm{SA}_{\mathrm{rep,perm}}(<)$.)*

---

## Corollaries 1, 2, 3 (Three of the Four Remaining Queries)

Apply Lemma 2 directly:

### 1. $R \circ S \cap T$ (Corollary 1)
Take $k = 3$ and $\mathbf{S} = \{R, S, T\}$ on block pairs $(1, 2), (2, 3), (1, 3)$, with $R$ and $S$ of type (i) (matching) and $T$ of type (iii) ($A_n(T)$ includes $((1, c), (3, c))$, $B_n(T)$ omits it).
- In $A_n$: $((1, c), (2, c)) \in A_n(R)$, $((2, c), (3, c)) \in A_n(S)$, and $((1, c), (3, c)) \in A_n(T)$, so $((1, c), (3, c)) \in A_n(R \circ S \cap T) \neq \emptyset$.
- In $B_n$: $B_n(R \circ S) = \{((1, i), (3, i)) : 1 \le i \le m\}$, which is disjoint from $B_n(T) = \{((1, i), (3, i')) : i \neq i'\}$. So $B_n(R \circ S \cap T) = \emptyset$.
- By Lemma 2 and Proposition 1, neither $R \circ S \cap T \neq \emptyset$, nor $R \circ S \cap T = \emptyset$, nor the binary query $R \circ S \cap T$ is expressible in $\mathrm{SA}(<)$. $\square$

### 2. $T \subseteq R \circ S$ (Corollary 2)
Take $k = 3$ and $\mathbf{S} = \{R, S, T\}$ on block pairs $(1, 2), (2, 3), (1, 3)$, with $R$ of type (i) (matching), $S$ of type (ii) (off-diagonal), and $T$ of type (iii) ($A_n(T)$ omits $((1, c), (3, c))$, $B_n(T)$ includes it).
- In both $A_n$ and $B_n$: $R \circ S = \{((1, i), (3, i')) : 1 \le i, i' \le m,\; i \neq i'\}$.
- In $A_n$: $A_n(T) = A_n(R \circ S)$, so $A_n \models T \subseteq R \circ S$ (and even $A_n \models T = R \circ S$).
- In $B_n$: $((1, c), (3, c)) \in B_n(T) \setminus B_n(R \circ S)$, so $B_n \not\models T \subseteq R \circ S$ (and $B_n \not\models T = R \circ S$).
- By Lemma 2 and Proposition 1, $T \subseteq R \circ S$ (and $T = R \circ S$) is inexpressible in $\mathrm{SA}(<)$. $\square$

### 3. $\exists$ cycle of length $k$ for all $k \ge 3$ (Corollary 3)
Fix $k \ge 3$. Lemma 2 uses distinct binary relations $R_1, \dots, R_k$, whereas a graph has a **single** binary relation $R$. Set $R := R_1 \cup \dots \cup R_k$ where $R_j$ occupies block pair $(j, j+1)$ for $1 \le j \le k-1$ (type (i), matching) and $R_k$ occupies block pair $(k, 1)$ (type (iii), with $A_n(R_k)$ including $((k, c), (1, c))$ and $B_n(R_k)$ omitting it).
- Check that replacing $\{R_1, \dots, R_k\}$ by their union $R$ only **coarsens** the game: every $1$-tuple $(j, i)$ belongs to both $\pi_1(R)$ and $\pi_2(R)$ (since every block has both outgoing and incoming edges as $m \ge 2$), and every $2$-tuple in $R$ belongs to a unique $R_j$ (determined by its block pair $(a_j, b_j)$). Hence every legal answer in the $\{R_1, \dots, R_k\}$-game (which Duplicator wins by Lemma 2) is immediately a legal answer in the $\{R\}$-game! (Equivalently, every $\mathrm{SA}(<)$ expression over $\{R\}$ yields one over $\{R_1, \dots, R_k\}$ by substituting $R_1 \cup \dots \cup R_k$ for $R$.)
- In $A_n$: $(1, c) \to (2, c) \to \dots \to (k, c) \to (1, c)$ is a directed (simple) cycle of length $k$ (all $k$ vertices lie in distinct blocks).
- In $B_n$: every directed edge maps block $j$ to block $j + 1$ (for $j < k$) or block $k$ to block $1$. Thus any directed closed walk of length $k$ visits each block exactly once in cyclic order; shifting it to start in $U_1$ yields $(1, i_1) \to (2, i_2) \to \dots \to (k, i_k) \to (1, i_1)$. The matching edges force $i_1 = i_2 = \dots = i_k$, so the closing edge $((k, i_1), (1, i_1))$ would belong to $B_n(R_k)$, contradiction. Thus $B_n$ has no directed cycle (even closed walk) of length $k$.
- *(Note: for $k = 3$, symmetrizing $R$ to $R \cup R^{-1}$ also proves undirected triangles inexpressible: the unordered pairs $\{1, 2\}, \{2, 3\}, \{3, 1\}$ are pairwise distinct, so every $2$-tuple $\bar{c} \in R \cup R^{-1}$ uniquely determines both its relation $R_j$ and its orientation (forward or reversed). Every $1$-tuple still lies in $\pi_1(R \cup R^{-1}) \cap \pi_2(R \cup R^{-1})$. In the $\{R \cup R^{-1}\}$-game, normalize any reversed $2$-tuple $\bar{x}$ (resp. $\bar{c}$) by swapping its two coordinates before invoking the Lemma 2 reply function — since the atomic $\{=, <\}$-type of $(\bar{x}, \bar{c})$ is completely determined by the coordinatewise comparisons within each block and the fixed block order — and swap the reply's coordinates back when $\bar{c}$ was reversed. Any undirected $3$-cycle must pick one vertex from each of $U_1, U_2, U_3$, so $B_n$ has no undirected triangle while $A_n$ has $\{(1, c), (2, c), (3, c)\}$.)*
- By Lemma 2 and Proposition 1, $\exists$ cycle of length $k$ ($k \ge 3$) is inexpressible in $\mathrm{SA}(<)$. $\square$

---

## Theorem 4 ($\exists$ simple path of length $k$ for all $k \ge 3$)

Fix $k \ge 3$ and $n \ge 1$. Set $s := 4n + 4$ and $c := 2n + 2$ (so $s \ge 8$, and for every $r \in \{0, \dots, n\}$ with $L_r := 2r$, we have $c, c+1 \in \{2n+2, 2n+3\} \subseteq [2n+1..2n+4] = M_{s, L_n} \subseteq M_{s, L_r}$).

Take the ordered domain $U := \bigsqcup_{j=1}^k U_j$, where each $U_j := \{(j, x, y) : x, y \in [1..s]\}$ is ordered lexicographically as a triple $(j, x, y)$ (so $U_1 < U_2 < \dots < U_k$, and within each $U_j$, $(j, x, y) < (j, x', y')$ iff $x < x'$, or $x = x'$ and $y < y'$).

Define the directed graph $B_n(R)$ as the disjoint union of $s^2$ directed cycles of length $k$: for every $(i, j) \in [1..s]^2$, include the edges
$$(1, i, j) \to (2, j, i) \to (3, j, i) \to \dots \to (k, j, i) \to (1, i, j).$$
(Note that within $U_1$ the pair appears as $(i, j)$, while within $U_2, \dots, U_k$ it appears transposed as $(j, i)$! Thus the wrap-around edges from $U_k$ to $U_1$ are precisely $\{((k, p, q), (1, q, p)) : p, q \in [1..s]\}$.)

Define $A_n(R)$ from $B_n(R)$ by swapping the wrap-around targets of $(k, c, c)$ and $(k, c+1, c+1)$:
$$A_n(R) := \bigl(B_n(R) \setminus \{((k, c, c), (1, c, c)),\; ((k, c+1, c+1), (1, c+1, c+1))\}\bigr) \cup \{((k, c, c), (1, c+1, c+1)),\; ((k, c+1, c+1), (1, c, c))\}.$$
Let $S_{\mathrm{swap}} := \{(c, c), (c+1, c+1)\}$. Observe that for any $(p, q) \in [1..s]^2 \setminus S_{\mathrm{swap}}$, the edge $((k, p, q), (1, q, p))$ lies in **both** $A_n(R)$ and $B_n(R)$.

**Separation:**
- In $B_n$: every vertex has in-degree $1$ and out-degree $1$, and every connected component is a directed cycle of length $k$. Starting from any vertex, the unique directed walk of length $k$ returns to the starting vertex, so $B_n$ has **no** directed simple path of length $k$ (and by symmetrizing $R$, no undirected simple path of length $k$ either, since every component of $B_n \cup B_n^{-1}$ is a $k$-cycle $C_k$ with only $k < k+1$ vertices!).
- In $A_n$: $(1, c, c) \to (2, c, c) \to \dots \to (k, c, c) \to (1, c+1, c+1)$ is a directed simple path of length $k$ ($k$ edges and $k+1$ distinct vertices, since the first $k$ lie in distinct blocks and $(1, c+1, c+1) \neq (1, c, c)$). (In $A_n \cup A_n^{-1}$, the two swapped cycles merge into a single $2k$-cycle $C_{2k}$, which also contains an undirected simple path of length $k$.)

**Game Proof ($G_n(A_n, \langle\rangle; B_n, \langle\rangle)$):**
For $r \in \{0, \dots, n\}$, set $L_r := 2r$ and define $I_r$ between $T_{A_n} \cup \{\langle\rangle\}$ and $T_{B_n} \cup \{\langle\rangle\}$ by: $(\bar{a}, \bar{b}) \in I_r$ iff $|\bar{a}| = |\bar{b}|$, and for each coordinate $t$ with $a_t = (\mathrm{blk}, x, y)$ and $b_t = (\mathrm{blk}', x', y')$, we have $\mathrm{blk} = \mathrm{blk}'$, $x \equiv_{s, L_r} x'$, and $y \equiv_{s, L_r} y'$.

Notice that:
- Every vertex in $U$ has in-degree $1$ and out-degree $1$ in both $A_n$ and $B_n$, so every $1$-tuple lies in $\pi_1(R) \cap \pi_2(R)$.
- Every $2$-tuple in $R$ lies on blocks $(j, j')$ with $j' = j+1$ ($1 \le j < k$) or $(k, 1)$ (all distinct, with $j \neq j'$), so $(\bar{a}, \bar{b}) \in I_r$ guarantees identical projection signatures and internal atomic $\{=, <\}$-types.
- In any step $r - 1 \to r$ ($r \ge 1$), write $L := L_r = 2r$ and $L' := L_{r-1} = 2r - 2$ (so $L = L' + 2$, $s = 4n+4 \ge 2L + 4$, $c = 2n+2 \ge L + 2$, $c + 1 = 2n+3 \le s - L - 1$). In particular, define the two **safe extreme interior elements**:
  $$\ell_- := L' + 1, \qquad \ell_+ := s - L'.$$
  Check their inequalities:
  - $\ell_-, \ell_+ \in M_{s, L'}$ (since $L'+1 \le s - L'$).
  - For **every** $z \in M_{s, L} = [L+1..s-L]$: $\ell_- = L'+1 < L+1 \le z \le s-L < s-L' = \ell_+$.
  - $\ell_- \le L' + 1 \le 2n - 1 < 2n + 2 = c < c + 1 = 2n + 3 < 2n + 6 \le s - L' = \ell_+$, so **neither $\ell_-$ nor $\ell_+$ belongs to $\{c, c+1\}$**!
  - For every $z \le L$: $z \le L < c$ and $z < \ell_+$. For every $z \ge s - L + 1$: $z > c + 1$ and $z > \ell_-$.
  - Also for every $z \le L$: $z \le L < s - L < s - L' = \ell_+$; and for every $z \ge s - L + 1$: $\ell_- = L' + 1 < L + 1 \le s - L < s - L + 1 \le z$.

Let $(X, Y) \in \{(A_n, B_n), (B_n, A_n)\}$, let $(\bar{x}, \bar{y}) \in I_r$ be $(\bar{a}, \bar{b})$ (if $X = A_n$) or $(\bar{b}, \bar{a})$ (if $X = B_n$), and let Spoiler pick $\bar{c} \in T_X$. Write $\operatorname{lexcmp}((x_1, x_2), (y_1, y_2)) \in \{-1, 0, +1\}$ for the lexicographic order sign of $(x_1, x_2)$ vs $(y_1, y_2)$.

**Sub-lemma (1D Pair Step).** Given $(u_1, u_2), (v_1, v_2), (a_1, a_2) \in [1..s]^2$ with $u_1 \equiv_{s, L} v_1$ and $u_2 \equiv_{s, L} v_2$, there exists $(b_1, b_2) \in [1..s]^2$ with $b_1 \equiv_{s, L'} a_1$, $b_2 \equiv_{s, L'} a_2$, and $\operatorname{lexcmp}((b_1, b_2), (v_1, v_2)) = \operatorname{lexcmp}((a_1, a_2), (u_1, u_2))$.
*Proof.* If $a_1 = u_1$, take $b_1 := v_1$ and pick $b_2 \in T(u_2, v_2, a_2; s, L')$ (nonempty by Lemma 1). If $a_1 \neq u_1$, pick $b_1 \in T(u_1, v_1, a_1; s, L')$ (nonempty by Lemma 1, and $b_1 \neq v_1$ since $\operatorname{cmp}(b_1, v_1) = \operatorname{cmp}(a_1, u_1) \neq 0$) and set $b_2 := a_2$ (which satisfies $b_2 \equiv_{s, L'} a_2$ trivially). $\square$

**Sub-lemma (Key Bijection Step for Block Pair $(k, 1)$).** Suppose $\bar{x} = ((k, u_1, u_2), (1, w_1, w_2)) \in X(R)$ and $\bar{y} = ((k, u'_1, u'_2), (1, w'_1, w'_2)) \in Y(R)$ satisfy $I_r$, and Spoiler picks $\bar{c} = ((k, a_1, a_2), (1, b_1, b_2)) \in X(R)$. We construct $(p, q) \in [1..s]^2$ such that $\bar{d} := ((k, p, q), (1, q, p)) \in Y(R)$ satisfies $I_{r-1}$ with $\bar{c}$ and matches $\sigma_1 := \operatorname{lexcmp}((a_1, a_2), (u_1, u_2))$ and $\sigma_2 := \operatorname{lexcmp}((b_1, b_2), (w_1, w_2))$.

*(Note: we also verify that if $Y = A_n$, then $(p, q) \notin S_{\mathrm{swap}}$, OR we explicitly set $\bar{d} = \bar{y}$ which already lies in $Y(R)$!)*

*Proof.* Recall that any non-swapped edge $((k, \alpha, \beta), (1, \gamma, \delta))$ satisfies $\alpha = \delta$ and $\beta = \gamma$; any swapped edge (which occurs only in $A_n$) satisfies $(\alpha, \beta, \gamma, \delta) \in \{c, c+1\}^4 \subseteq M_{s, L}^4$, with $\alpha = \beta \neq \gamma = \delta$.

- **Case 0: $\bar{c} = \bar{x}$.** Set $\bar{d} := \bar{y} \in Y(R)$. Then $\sigma_1 = \sigma_2 = 0$ and $(\bar{c}, \bar{d}) \in I_r \subseteq I_{r-1}$.
- **Case 1: $\bar{c} \neq \bar{x}$.** Because every vertex has out-degree $1$ and in-degree $1$ in $X$, $\bar{c}$ and $\bar{x}$ share neither their $U_k$-vertex nor their $U_1$-vertex; hence **$\sigma_1, \sigma_2 \in \{-1, +1\}$**!
  For $\sigma \in \{-1, +1\}$, write $\varepsilon(\sigma) := \ell_-$ if $\sigma = -1$ and $\varepsilon(\sigma) := \ell_+$ if $\sigma = +1$.

  - **Subcase 1a: $\bar{c}$ is swapped** (so $X = A_n, Y = B_n$, and $a_1, a_2, b_1, b_2 \in M_{s, L} \subseteq M_{s, L'}$; any $(p, q) \in M_{s, L'}^2$ works and automatically yields $\bar{d} \in B_n(R)$!).
    - Choose $p \in M_{s, L'}$ with $\operatorname{cmp}(p, u'_1) = \sigma_1$:
      - If $u_1 \in M_{s, L}$, then $u'_1 \in M_{s, L}$, so $p := \varepsilon(\sigma_1) \in M_{s, L'}$ satisfies $\operatorname{cmp}(p, u'_1) = \sigma_1$.
      - If $u_1 \notin M_{s, L}$, then $u'_1 = u_1 \notin M_{s, L}$. Since $a_1 \in M_{s, L}$, we have $a_1 \neq u_1$, so $\sigma_1 = \operatorname{cmp}(a_1, u_1) = \operatorname{cmp}(c, u_1)$. Set $p := c \in M_{s, L'}$, which satisfies $\operatorname{cmp}(c, u'_1) = \operatorname{cmp}(c, u_1) = \sigma_1$.
    - Independently choose $q \in M_{s, L'}$ with $\operatorname{cmp}(q, w'_1) = \sigma_2$:
      - If $w_1 \in M_{s, L}$, set $q := \varepsilon(\sigma_2)$.
      - If $w_1 \notin M_{s, L}$, set $q := c$.
    Since $p \neq u'_1$ and $q \neq w'_1$, we have $\operatorname{lexcmp}((p, q), (u'_1, u'_2)) = \operatorname{cmp}(p, u'_1) = \sigma_1$ and $\operatorname{lexcmp}((q, p), (w'_1, w'_2)) = \operatorname{cmp}(q, w'_1) = \sigma_2$! And $p, q, a_1, a_2, b_1, b_2 \in M_{s, L'}$, so $I_{r-1}$ holds.

  - **Subcase 1b: $\bar{c}$ is non-swapped** (so $a_1 = b_2$ and $a_2 = b_1$; write $\alpha := a_1 = b_2$ and $\beta := a_2 = b_1$).
    First check if **$\bar{x}$ or $\bar{y}$ is swapped**:
    - If $\bar{x}$ or $\bar{y}$ is swapped, then $u_1, u_2, w_1, w_2, u'_1, u'_2, w'_1, w'_2 \in M_{s, L}$! (Because the swapped edge lies in $M_{s, L}^4$, and $I_r$ forces the paired edge to lie in $M_{s, L}^4$ too!)
      Define $p$: if $\alpha \in M_{s, L'}$, set $p := \varepsilon(\sigma_1)$; if $\alpha \notin M_{s, L'}$, set $p := \alpha$.
      Define $q$: if $\beta \in M_{s, L'}$, set $q := \varepsilon(\sigma_2)$; if $\beta \notin M_{s, L'}$, set $q := \beta$.
      Check!
      - If $\alpha \in M_{s, L'}$: $p = \varepsilon(\sigma_1) \in M_{s, L'} \setminus \{c, c+1\}$ satisfies $\operatorname{cmp}(p, u'_1) = \sigma_1$ (since $u'_1 \in M_{s, L}$) and $p \equiv_{s, L'} \alpha$.
      - If $\alpha \notin M_{s, L'}$: then $p = \alpha \notin M_{s, L'} \supseteq M_{s, L}$, so $\alpha \notin \{c, c+1\}$ and $\alpha \neq u_1$ (as $u_1 \in M_{s, L}$). Thus $\sigma_1 = \operatorname{cmp}(\alpha, u_1) = \operatorname{cmp}(\alpha, u'_1)$ (as both $u_1, u'_1 \in M_{s, L}$ lie on the same side of $\alpha \notin M_{s, L'}$!).
      - Symmetrically for $q$ and $\sigma_2$!
      - Moreover, since neither $p$ nor $q$ belongs to $\{c, c+1\}$ (in either branch: $\varepsilon(\sigma) \notin \{c, c+1\}$, and elements outside $M_{s, L'}$ are not in $\{c, c+1\}$!), we have $(p, q) \notin S_{\mathrm{swap}}$, so $\bar{d} = ((k, p, q), (1, q, p)) \in Y(R)$ whether $Y = A_n$ or $Y = B_n$!

    - Now suppose **neither $\bar{x}$ nor $\bar{y}$ is swapped**: so $u_1 = w_2, u_2 = w_1, u'_1 = w'_2, u'_2 = w'_1$!
      - *If $\alpha \neq u_1$ and $\beta \neq u_2$:* then $\sigma_1 = \operatorname{cmp}(\alpha, u_1)$ and $\sigma_2 = \operatorname{cmp}(\beta, u_2)$.
        Set $p := \varepsilon(\sigma_1)$ if $\alpha \in M_{s, L'}$ and $p := \alpha$ otherwise; set $q := \varepsilon(\sigma_2)$ if $\beta \in M_{s, L'}$ and $q := \beta$ otherwise.
        Check that $\operatorname{cmp}(p, u'_1) = \sigma_1$ in every case:
        - If $\alpha \notin M_{s, L'}$: $p = \alpha$. By Lemma 1(2), $\operatorname{cmp}(\alpha, u'_1) = \operatorname{cmp}(\alpha, u_1) = \sigma_1$, and $\alpha \notin \{c, c+1\}$.
        - If $\alpha \in M_{s, L'}$: $p = \varepsilon(\sigma_1) \in M_{s, L'} \setminus \{c, c+1\}$. If $\sigma_1 = -1$ ($\alpha < u_1$), then either $u_1 \in M_{s, L}$ (so $u'_1 \ge L+1 > L'+1 = p$) or $u_1 \notin M_{s, L}$ (so $u'_1 = u_1 > \alpha \ge L'+1 = p$); in both cases $p < u'_1$. Symmetrically, if $\sigma_1 = +1$ ($\alpha > u_1$), then either $u_1 \in M_{s, L}$ (so $u'_1 \le s-L < s-L' = p$) or $u_1 \notin M_{s, L}$ (so $u'_1 = u_1 < \alpha \le s-L' = p$); in both cases $p > u'_1$.
        Symmetrically, $\operatorname{cmp}(q, u'_2) = \sigma_2$, and $p \equiv_{s, L'} \alpha, q \equiv_{s, L'} \beta$. Since $p \neq u'_1$ and $q \neq u'_2$, we have $\operatorname{lexcmp}((p, q), (u'_1, u'_2)) = \sigma_1$ and $\operatorname{lexcmp}((q, p), (u'_2, u'_1)) = \sigma_2$. Moreover $(p, q) \notin S_{\mathrm{swap}}$ because neither $p$ nor $q$ belongs to $\{c, c+1\}$.
      - *If $\alpha = u_1$ and $\beta \neq u_2$:* then $\sigma_1 = \operatorname{cmp}(\beta, u_2) = \sigma_2$!
        - If $u_1 \in M_{s, L}$ (so $u'_1 \in M_{s, L}$ and $\alpha \in M_{s, L'}$): set $p := \varepsilon(\sigma_1)$ and set $q := \varepsilon(\sigma_1)$ if $\beta \in M_{s, L'}$, else $q := \beta$! Then $p \neq u'_1$ gives $\operatorname{lexcmp}((p, q), (u'_1, u'_2)) = \operatorname{cmp}(p, u'_1) = \sigma_1$; and $q \neq u'_2$ gives $\operatorname{lexcmp}((q, p), (u'_2, u'_1)) = \operatorname{cmp}(q, u'_2) = \sigma_1 = \sigma_2$ (same check as above for $q$!). Moreover $p, q \notin \{c, c+1\}$, so $(p, q) \notin S_{\mathrm{swap}}$!
        - If $u_1 \notin M_{s, L}$ (so $u'_1 = u_1 = \alpha \notin M_{s, L}$): set $p := u'_1$ (note $p \notin \{c, c+1\}$, so $(p, q) \notin S_{\mathrm{swap}}$ for ANY $q$!), and set $q := \varepsilon(\sigma_2)$ if $\beta \in M_{s, L'}$, else $q := \beta$! Then $\operatorname{cmp}(q, u'_2) = \sigma_2 = \sigma_1$ (same check as above), so $\operatorname{lexcmp}((p, q), (u'_1, u'_2)) = \operatorname{cmp}(q, u'_2) = \sigma_1$ and $\operatorname{lexcmp}((q, p), (u'_2, u'_1)) = \operatorname{cmp}(q, u'_2) = \sigma_2$!
      - *If $\alpha \neq u_1$ and $\beta = u_2$:* completely symmetric to the previous case (swap roles of $(\alpha, u_1, u'_1, p)$ and $(\beta, u_2, u'_2, q)$)!
      - *If $\alpha = u_1$ and $\beta = u_2$:* impossible since $\bar{c} \neq \bar{x}$ (both non-swapped). $\square$

*(Check one remaining boundary detail for $\bar{c}$ swapped in Subcase 1a: if $u_1 \notin M_{s, L}$, then $u'_1 = u_1 \notin M_{s, L}$ and $a_1 \in \{c, c+1\} \subseteq M_{s, L}$, so $\operatorname{cmp}(c, u'_1) = \operatorname{cmp}(a_1, u_1) = \sigma_1$.)*

**Completing the induction $I_r \implies I_{r-1}$ for all moves $\bar{c} \in T_X$:**
- $|\bar{c}| = 0$: pick $\bar{d} = \langle\rangle$.
- $|\bar{c}| = 1$ (block $j$): if $\bar{x}$ has no coordinate in block $j$, pick $\bar{d} = \bar{c}$; else apply the 1D Pair Step to the unique coordinate of $\bar{x}$ in block $j$.
- $|\bar{c}| = 2$, block pair $(k, 1)$:
  - If $\bar{x}$ contains both blocks $k$ and $1$: apply the Key Bijection Step directly!
  - If $\bar{x}$ contains only block $k$ (say $u = (u_1, u_2), u' = (u'_1, u'_2)$): if $\bar{c}$ is non-swapped, apply the 1D Pair Step to get $(p, q)$ matching $\operatorname{lexcmp}((a_1, a_2), (u_1, u_2))$, and return the unique edge of $Y(R)$ starting at $(k, p, q)$: if $Y = A_n$ and $(p, q) \in S_{\mathrm{swap}}$, that edge is $((k, c, c), (1, c+1, c+1))$ (if $(p, q) = (c, c)$) or $((k, c+1, c+1), (1, c, c))$ (if $(p, q) = (c+1, c+1)$), which preserves the $U_k$-coordinate $(k, p, q)$ and satisfies $I_{r-1}$ since $c, c+1 \in M_{s, L}$! (If $\bar{c}$ is swapped, $X = A_n, Y = B_n$, so $(p, q)$ has no exclusion in $B_n$ and we return $((k, p, q), (1, q, p))$.)
  - If $\bar{x}$ contains only block $1$ (say $w = (w_1, w_2), w' = (w'_1, w'_2)$): completely symmetric! Apply the 1D Pair Step to get $(q, p)$ matching $\operatorname{lexcmp}((b_1, b_2), (w_1, w_2))$, and return the unique edge of $Y(R)$ ending at $(1, q, p)$: if $Y = A_n$ and $(q, p) \in S_{\mathrm{swap}}$, that edge is $((k, c+1, c+1), (1, c, c))$ (if $(q, p) = (c, c)$) or $((k, c, c), (1, c+1, c+1))$ (if $(q, p) = (c+1, c+1)$), which preserves the $U_1$-coordinate $(1, q, p)$ and satisfies $I_{r-1}$ since $c, c+1 \in M_{s, L}$! (If $\bar{c}$ is swapped, $X = A_n, Y = B_n$, so $(q, p)$ has no exclusion in $B_n$ and we return $((k, p, q), (1, q, p))$.)
  - If $\bar{x}$ contains neither block $k$ nor block $1$: pick $\bar{d} = \bar{c}$ if $\bar{c} \in Y(R)$; if $\bar{c} \notin Y(R)$, pick $\bar{d} = ((k, c, c), (1, c, c)) \in B_n(R)$ (when $Y = B_n$, $\bar{c}$ swapped) or $\bar{d} = ((k, c, c), (1, c+1, c+1)) \in A_n(R)$ (when $Y = A_n$, $\bar{c} \in \{((k, c, c), (1, c, c)), ((k, c+1, c+1), (1, c+1, c+1))\}$). Both satisfy $I_r \subseteq I_{r-1}$ since $c, c+1 \in M_{s, L}$.
- $|\bar{c}| = 2$, block pair $(1, 2)$: identical structure to $(k, 1)$, except **neither** $A_n$ nor $B_n$ has any swapped edges on $(1, 2)$! So:
  - If $\bar{x}$ contains both blocks $1$ and $2$: apply the Key Bijection Step (with $S_{\mathrm{swap}} = \emptyset$, i.e. the non-swapped case only!).
  - If $\bar{x}$ contains only block $1$ (or only $2$): apply the 1D Pair Step to get $(p, q)$, and return $((1, p, q), (2, q, p))$ (or $((1, q, p), (2, p, q))$).
  - If $\bar{x}$ contains neither: pick $\bar{d} = \bar{c}$.
- $|\bar{c}| = 2$, block pair $(j, j+1)$ for $2 \le j \le k-1$: here edges are identity matchings $((j, p, q), (j+1, p, q))$ in both $A_n$ and $B_n$.
  - If $\bar{x}$ contains both $j$ and $j+1$ (so $\bar{x}$ is also such a matching edge, with identical coordinates in both blocks), or contains only one of them: apply the 1D Pair Step on that coordinate to get $(p, q)$ and return $((j, p, q), (j+1, p, q))$.
  - If $\bar{x}$ contains neither: pick $\bar{d} = \bar{c}$.

*(Remark on undirected simple paths of length $k$: symmetrizing $R$ to $R \cup R^{-1}$ adds the reversed block pairs $(1, k), (2, 1), (j+1, j)$, whose underlying unordered pairs remain pairwise distinct since $k \ge 3$. Swapping the two coordinates of any reversed tuple — including $\bar{x}$ and $\bar{y}$ when they lie in the same reversed pair — before invoking the directed reply function, and swapping the reply back when $\bar{c}$ was reversed, gives the exact same proof; as noted above, every component of $B_n \cup B_n^{-1}$ is a $k$-cycle $C_k$ while $A_n \cup A_n^{-1}$ contains a $2k$-cycle $C_{2k}$.)*

By induction, Duplicator wins $G_n(A_n, \langle\rangle; B_n, \langle\rangle)$ for every $n \ge 1$. By Proposition 1, $\exists$ simple path of length $k$ ($k \ge 3$) is inexpressible in $\mathrm{SA}(<)$. $\square$

---

## Verification

Exact zero-float script: `targets/leinders-cs0308014-sa-order/verify.py`, run with `.venv/bin/python -B -W error -u`.
- **Suite 1:** Verifies Lemma 1 exhaustively across $m \in \{5, 7, 9, 11, 13\}$ and all valid $L \ge L'+2$ with $2L+1 \le m$.
- **Suite 2:** Verifies Corollaries 1, 2, 3 (`R ∘ S ∩ T`, `T ⊆ R ∘ S` and `T = R ∘ S`, `cycle(k)` for $k=3,4,5$ plus undirected `cycle(3)`) for exact query separation on $A_n, B_n$, projection signatures, exhaustive invariant step $I_{2r} \implies I_{2r-2}$ via an explicit Duplicator response function, and direct minimax game-tree verification of `dup_wins(A_n, B_n, n)` (without any invariant!) for small $n$.
- **Suite 3:** Verifies Theorem 4 (`simple_path(k)` for $k=3,4$, directed and undirected) for exact query separation (exact DFS for no length-$k$ simple path in $B_n$, explicit length-$k$ simple path in $A_n$), projection signatures, unsampled exhaustive verification on $(k,1)$ and single-block endpoint cases ($k=3, n=1,2$) including $Y=A_n$ exclusion of $S_{\mathrm{swap}}$, and representative boundary+interior verification (`sample_only=True`) of the full reply function across all block pairs for $k=3$ ($n=1, s=8, L=2\to 0$; $n=2, s=12, L=4\to 2$ and $L=2\to 0$; undirected $n=1$) and $k=4$ ($n=1, s=8, L=2\to 0$).
