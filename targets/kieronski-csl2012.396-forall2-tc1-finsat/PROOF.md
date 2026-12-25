# Proof: Finite Satisfiability of $\forall^2_{TC}[1]$ is Decidable

## Theorem
The finite satisfiability problem for $\forall^2_{TC}[1]$ is **decidable** (in elementary time, specifically `4-EXPTIME` in the length $|\varphi|$ of the input sentence).

---

## 1. Preliminaries and Reduction to Small, $R$-Saturated Models

Let $\varphi = \forall x \forall y \, \psi(x, y) \in \forall^2_{TC}[1]$ be a sentence with $k \ge 0$ constants $c_1, \dots, c_k$, simulated as in `CSL.2012.396` §2.1 (p. 398) by special unary predicates $K_1, \dots, K_k$ each required to hold at a unique element of the structure. Without loss of generality (as in §2.1), the signature $\sigma$ contains only unary and binary relation symbols (including $R$ and $R^+$; any $0$-ary predicate $U$ is replaced by a fresh unary $U'(x)$ with $\forall x \forall y \, (U'(x) \leftrightarrow U'(y))$, and any $r$-ary predicate with $r \ge 3$ is replaced by unary/binary pattern predicates on the diagonal/off-diagonal). We seek a **nonempty finite** $\sigma$-structure $A \models \varphi$ in which $R^+$ is the (non-reflexive) transitive closure of $R$. (If reflexive-transitive closure $R^*$ is used, rewrite $R^*(x, y) \leftrightarrow (x = y \vee R^+(x, y))$.)

Write $\alpha$ for the set of all atomic $1$-types over $\sigma$ (allowing multiple constants $c_i, c_j$ to hold at the same element); $|\alpha| = 2^{O(|\varphi|)}$. For a clique $C \subseteq A$ (maximal strongly $R$-connected component), its *clique type* is $\delta(C) = (\mathcal{C}, \mathcal{A}, \mathcal{B}) \in (2^\alpha)^3$, where:
- $\mathcal{C} = \alpha[C]$ is the set of $1$-types realized in $C$,
- $\mathcal{A} = \{\mathrm{tp}_A(b) : b \in A,\; \forall a \in C,\; A \models b R^+ a \wedge \neg a R^+ b\}$ (types strictly above $C$),
- $\mathcal{B} = \{\mathrm{tp}_A(b) : b \in A,\; \forall a \in C,\; A \models a R^+ b \wedge \neg b R^+ a\}$ (types strictly below $C$).

(Note: `CSL.2012.396` p. 404 has the harmless typo $\neg a R^+ a$ for $\neg a R^+ b$.)
Since $R^+$ is transitive and $C$ is a maximal strongly $R$-connected component, for any $b \in A \setminus C$, $b R^+ a$ holds for some $a \in C$ iff it holds for all $a \in C$ (and then $\neg a R^+ b$ for all $a \in C$); we abbreviate this by $b R^+ C$, and symmetrically $C R^+ b$. If neither holds, $b$ is in *free position* with $C$ (written $b \parallel C$). Similarly, two distinct cliques $C_1, C_2$ satisfy exactly one of $C_1 R^+ C_2$, $C_2 R^+ C_1$, or $C_1 \parallel C_2$.

By **Lemma 1** of `CSL.2012.396` (pp. 398–399, whose finite-model case applies Lemma 2 iteratively to each clique), if $\varphi$ has a finite model, then it has a finite model $A$ in which every clique has size at most $B_c = 2^{O(|\varphi|)}$. Notice also that the number of possible clique types is at most $|\Delta| \le 2^{3|\alpha|} = 2^{2^{O(|\varphi|)}}$.

*(Remark: Even without invoking `R`-saturation, Lemma 1 below holds directly for every finite model $A \models \varphi$!)*

---

## 2. Lemma 1 (Free-Position Merge Lemma)

**Lemma 1.** *Let $A$ be a finite model of $\varphi \in \forall^2_{TC}[1]$ whose cliques all have size $\le B_c$. Suppose $C_1, C_2$ are two distinct cliques in $A$ such that:*
1. *$C_1$ and $C_2$ are in free position ($C_1 \parallel C_2$);*
2. *no element of $C_1 \cup C_2$ satisfies any constant predicate $K_j$ ($1 \le j \le k$);*
3. *$\delta(C_1) = \delta(C_2) = (\mathcal{C}, \mathcal{A}, \mathcal{B})$.*

*Then there exists a finite model $A' \models \varphi$ on universe $A' = A \setminus C_1$ (hence $|A'| < |A|$) in which every constant predicate $K_j$ remains uniquely realized and every clique has size $\le B_c$.*

*Proof.* Define the four subsets of $A \setminus (C_1 \cup C_2)$:
$$U_i = \{u \in A \setminus (C_1 \cup C_2) : u R^+ C_i\}, \qquad W_i = \{w \in A \setminus (C_1 \cup C_2) : C_i R^+ w\} \qquad (i \in \{1, 2\}).$$
First observe that $(U_1 \cup U_2) \cap (W_1 \cup W_2) = \emptyset$:
- $U_i \cap W_i = \emptyset$ because $u R^+ C_i$ and $C_i R^+ u$ would place $u \in C_i$ (as $C_i$ is a maximal strongly $R$-connected component);
- $U_i \cap W_{3-i} = \emptyset$ because $C_{3-i} R^+ u$ and $u R^+ C_i$ would imply $C_{3-i} R^+ C_i$, contradicting $C_1 \parallel C_2$.

Construct the $\sigma$-structure $A'$ on domain $A \setminus C_1$ by starting with the induced substructure $A \upharpoonright (A \setminus C_1)$ (leaving all $1$-types and all $R^+$-unrelated/internal pairs intact initially) and modifying only the following atomic $2$-types (setting both directions $(x, y)$ and $(y, x)$ simultaneously):
- **(a) Incoming edges to $C_2$:**
  - For each $u \in U_1 \setminus U_2$ and each $a_2 \in C_2$, if there exists $a_1 \in C_1$ with $\mathrm{tp}_A(a_1) = \mathrm{tp}_A(a_2)$ and $A \models u R a_1$, choose such an $a_1$; otherwise choose any $a_1 \in C_1$ with $\mathrm{tp}_A(a_1) = \mathrm{tp}_A(a_2)$ (exists since $\alpha[C_1] = \alpha[C_2] = \mathcal{C}$), and set $\mathrm{tp}_{A'}(u, a_2) := \mathrm{tp}_A(u, a_1)$.
  - For each $u \in U_1 \cap U_2$ and each $a_2 \in C_2$, if there exists $a_1 \in C_1$ with $\mathrm{tp}_A(a_1) = \mathrm{tp}_A(a_2)$ and $A \models u R a_1$, set $\mathrm{tp}_{A'}(u, a_2) := \mathrm{tp}_A(u, a_1)$ (otherwise keep $\mathrm{tp}_A(u, a_2)$).
- **(b) Outgoing edges from $C_2$:**
  - For each $w \in W_1 \setminus W_2$ and each $b_2 \in C_2$, if there exists $b_1 \in C_1$ with $\mathrm{tp}_A(b_1) = \mathrm{tp}_A(b_2)$ and $A \models b_1 R w$, choose such a $b_1$; otherwise choose any $b_1 \in C_1$ with $\mathrm{tp}_A(b_1) = \mathrm{tp}_A(b_2)$, and set $\mathrm{tp}_{A'}(b_2, w) := \mathrm{tp}_A(b_1, w)$.
  - For each $w \in W_1 \cap W_2$ and each $b_2 \in C_2$, if there exists $b_1 \in C_1$ with $\mathrm{tp}_A(b_1) = \mathrm{tp}_A(b_2)$ and $A \models b_1 R w$, set $\mathrm{tp}_{A'}(b_2, w) := \mathrm{tp}_A(b_1, w)$ (otherwise keep $\mathrm{tp}_A(b_2, w)$).
- **(c) Newly connected pairs between $U$ and $W$:**
  - For each $(u, w) \in (U_1 \times W_2) \cup (U_2 \times W_1)$ such that $A \models \neg u R^+ w \wedge \neg w R^+ u$, we have $\mathrm{tp}_A(u) \in \mathcal{A}$ and $\mathrm{tp}_A(w) \in \mathcal{B}$ (since $\delta(C_1) = \delta(C_2) = (\mathcal{C}, \mathcal{A}, \mathcal{B})$). Hence there exist $u', w' \in A$ with $\mathrm{tp}_A(u') = \mathrm{tp}_A(u)$, $\mathrm{tp}_A(w') = \mathrm{tp}_A(w)$, $u' R^+ C_1$, and $C_1 R^+ w'$. Picking any $a \in C_1$, we have $A \models u' R^+ a \wedge a R^+ w'$, so $A \models u' R^+ w'$, and $A \models \neg w' R^+ u'$ (otherwise $a R^+ w' R^+ u' R^+ a$, contradicting $\neg a R^+ u'$). Set $\mathrm{tp}_{A'}(u, w) := \mathrm{tp}_A(u', w')$.

Notice that (a), (b), and (c) modify pairwise disjoint sets of unordered pairs (because $(U_1 \cup U_2) \cap (W_1 \cup W_2) = \emptyset$, and $C_2$ is disjoint from both), and every assigned $2$-type is copied from a pair in $A$ matching the exact $1$-types of its endpoints.

We now verify that the semantic transitive closure $R^+_{A'}$ of the $R$-relation defined above matches the intended relation $\prec$ on $A \setminus C_1$, where $x \prec y$ iff at least one of the following holds:
1. $A \models x R^+ y$;
2. $x \in U_1$ and $y \in C_2$;
3. $x \in C_2$ and $y \in W_1$;
4. $(x, y) \in (U_1 \times W_2) \cup (U_2 \times W_1)$.

**Claim 1.1 ($\prec$ is transitive).** Check all $4 \times 4 = 16$ cases of $x \prec y \prec z$ (using $x, y, z \in A \setminus C_1$, $C_1 \parallel C_2$, and $(U_1 \cup U_2) \cap (W_1 \cup W_2) = \emptyset$):
- $(1, 1)$: $A \models x R^+ y R^+ z \implies (1)$.
- $(1, 2)$: $A \models x R^+ y$, $y \in U_1$, $z \in C_2$. Here $x \notin C_1$ (by domain), and $x \notin C_2$ (else $C_2 R^+ y R^+ C_1$, contradicting $C_1 \parallel C_2$), so $x \in U_1$, giving $(2)$.
- $(1, 3)$: $A \models x R^+ y$, $y \in C_2$, $z \in W_1$. Either $x \in C_2$ (giving $(3)$) or $x \in U_2$ (giving $(4)$).
- $(1, 4)$: $A \models x R^+ y$, $y \in U_i$, $z \in W_{3-i}$. Again $x \notin C_1$, and $x \notin C_2$ (else $C_2 R^+ y R^+ C_i$, contradicting $C_1 \parallel C_2$ if $i = 1$ and $y \in U_2$ if $i = 2$), so $x \in U_i$, giving $(4)$.
- $(2, 1)$: $x \in U_1$, $y \in C_2$, $A \models y R^+ z$. Either $z \in C_2$ (giving $(2)$) or $z \in W_2$ (giving $(4)$).
- $(3, 1)$: $x \in C_2$, $y \in W_1$, $A \models y R^+ z$. Here $z \notin C_1$ and $z \notin C_2$ (else $C_1 R^+ y R^+ C_2$), so $z \in W_1$, giving $(3)$.
- $(4, 1)$: $x \in U_i$, $y \in W_{3-i}$, $A \models y R^+ z$. Here $z \notin C_1$ and $z \notin C_2$ (else $C_{3-i} R^+ y R^+ C_2$), so $z \in W_{3-i}$, giving $(4)$.
- $(2, 3)$: $x \in U_1$, $y \in C_2$, $z \in W_1 \implies (4)$.
- The remaining 8 cases — $(2, 2), (2, 4), (3, 2), (3, 3), (3, 4), (4, 2), (4, 3), (4, 4)$ — are all impossible because $y$ would lie in $C_2 \cap (U_1 \cup U_2)$, $W_1 \cap (U_1 \cup U_2)$, $W_1 \cap C_2$, or $W_{3-i} \cap (U_1 \cup U_2)$, all of which are empty.

**Claim 1.2 ($R^+_{A'} = {\prec}$).**
- For $R^+_{A'} \subseteq {\prec}$: every $R$-edge $x R y$ in $A'$ arises either from an untouched pair of $A$ (case 1), from (a) ($x \in U_1, y \in C_2$ or $x \in U_2, y \in C_2$; reverse edge $y R x$ is absent because $A \models \neg a_1 R^+ u$ and $A \models \neg a_2 R^+ u$), from (b) ($x \in C_2, y \in W_1$ or $x \in C_2, y \in W_2$; reverse edge absent similarly), or from (c) ($(x, y) \in (U_1 \times W_2) \cup (U_2 \times W_1)$; reverse edge absent because $A \models \neg w' R^+ u'$). By Claim 1.1, $R^+_{A'} \subseteq {\prec}$.
- For ${\prec} \subseteq R^+_{A'}$:
  - Case (1): take an $R$-path $\pi$ in $A$ from $x$ to $y$. Every $R$-edge of $\pi$ with both endpoints in $A \setminus C_1$ remains an $R$-edge in $A'$: step (a) only overwrites $\mathrm{tp}(u, a_2)$ when $u R a_1$ is true (so $u R a_2$ holds afterwards), step (b) only overwrites $\mathrm{tp}(b_2, w)$ when $b_1 R w$ is true (so $b_2 R w$ holds afterwards), and step (c) only modifies free pairs (which had no $R$-edge in $A$). Every maximal nonempty segment of $\pi$ inside $C_1$ enters via $u R a_1$ ($u \in U_1, a_1 \in C_1$) and exits via $b_1 R w$ ($b_1 \in C_1, w \in W_1$). Choose $a_2, b_2 \in C_2$ with $\mathrm{tp}_A(a_2) = \mathrm{tp}_A(a_1)$ and $\mathrm{tp}_A(b_2) = \mathrm{tp}_A(b_1)$. By (a) and (b), $A' \models u R a_2$ and $A' \models b_2 R w$; since $C_2$ is a strongly $R$-connected clique in $A'$ (all internal $2$-types of $C_2$ are untouched), $a_2$ reaches $b_2$ by a (possibly empty) $R$-path in $C_2$. Replacing every such segment yields an $R$-path in $A'$ from $x$ to $y$.
  - Case (2): $x \in U_1, y \in C_2$. Take an $R$-path in $A$ from $x$ to some $a_1 \in C_1$, and let $u \in U_1$ be the last vertex before entering $C_1$ ($u R a_1$). By case (1) (if $x \neq u$), $x$ reaches $u$ in $A'$; by (a), $u R a_2$ for some $a_2 \in C_2$ with $\mathrm{tp}_A(a_2) = \mathrm{tp}_A(a_1)$; inside the clique $C_2$, $a_2$ reaches $y$ in $0$ or more steps. Hence $x R^+_{A'} y$.
  - Case (3): symmetric to (2).
  - Case (4): $(x, y) \in (U_1 \times W_2) \cup (U_2 \times W_1)$. Pick any $a_2 \in C_2$; by (1) or (2), $x R^+_{A'} a_2$, and by (1) or (3), $a_2 R^+_{A'} y$, so $x R^+_{A'} y$.

**Claim 1.3 ($A' \models \varphi$, unique constants, bounded cliques).**
- Every $1$-type is inherited from $A$, and for every $x \in A \setminus C_1$, $x \prec x \iff A \models x R^+ x$ (cases 2, 3, 4 are irreflexive since $C_2 \cap U_1 = C_2 \cap W_1 = U \cap W = \emptyset$). Thus all diagonal facts (including $R^+$) match $A$.
- For every pair of distinct elements $(x, y)$ in $A \setminus C_1$, we check that the $R^+$-literals in the assigned $2$-type $\mathrm{tp}_{A'}(x, y)$ agree with $\prec$:
  - If $\{x, y\}$ was modified in (a) (say $x \in U_1, y \in C_2$): $x \prec y$ holds, and $y \prec x$ fails (since $C_2 \cap U_1 = \emptyset$, $W_1 \cap U_1 = \emptyset$, and $A \models \neg C_2 R^+ x$); the assigned type $\mathrm{tp}_A(x, a_1)$ or $\mathrm{tp}_A(x, y)$ satisfies $x R^+ y \wedge \neg y R^+ x$.
  - If $\{x, y\}$ was modified in (b): symmetric.
  - If $\{x, y\}$ was modified in (c) (say $(x, y) \in (U_1 \times W_2) \cup (U_2 \times W_1)$): $x \prec y$ holds, and $y \prec x$ fails (since $U \cap W = \emptyset$ and $A \models \neg y R^+ x$); the assigned type $\mathrm{tp}_A(x', y')$ satisfies $x R^+ y \wedge \neg y R^+ x$.
  - If $\{x, y\}$ was untouched: cases (2) and (3) were all handled in (a) and (b) (for $u \in U_1 \cap U_2$ and $a_2 \in C_2$, even if left untouched, $A \models u R^+ a_2 \wedge \neg a_2 R^+ u$ already agrees with $u \prec a_2 \wedge a_2 \not\prec u$, and symmetrically for $W_1 \cap W_2$). For case (4), if $(x, y) \in (U_1 \times W_2) \cup (U_2 \times W_1)$ was untouched, it was not free in $A$; we cannot have $A \models y R^+ x$ (else $C_2 R^+ y R^+ x R^+ C_1$ or $C_1 R^+ y R^+ x R^+ C_2$, contradicting $C_1 \parallel C_2$), so $A \models x R^+ y \wedge \neg y R^+ x$, matching $x \prec y \wedge y \not\prec x$. Thus every untouched pair satisfies $A \models x R^+ y \iff x \prec y$ and $A \models y R^+ x \iff y \prec x$.
- Since every $1$-type and every $2$-type of $A'$ (with the true interpretation of $R^+$) is realized in $A \models \varphi$, and $\varphi$ is purely universal ($\forall x \forall y \, \psi(x, y)$), we conclude $A' \models \varphi$.
- Since $C_1$ contains no element satisfying any $K_j$, all $K_j$ remain uniquely realized in $A'$.
- Every clique of $A'$ is a clique of $A$: if distinct cliques $D_1 \neq D_2$ of $A \upharpoonright (A \setminus C_1)$ contained $x \in D_1$ and $y \in D_2$ with $x \prec y$ and $y \prec x$, then at least one of the two relations must use case (2), (3), or (4) (since $D_1 \neq D_2$ cannot both satisfy case (1)). By Claim 1.1's 16-case table, composing any case in $\{2, 3, 4\}$ with any case in $\{1, 2, 3, 4\}$ yields a case in $\{2, 3, 4\}$, which is irreflexive on $A \setminus C_1$, contradicting $x \not\prec x$. Hence every clique of $A'$ has size $\le B_c$. $\square$

---

## 3. Lemma 2 (Exact Finite-DAG Characterization)

Define a **finite-model template** $\mathcal{T} = (T, K, {<}_K, (H_a)_{a \in T}, \beta^{\to}, \beta^{\parallel}, R_0, D, F)$ for $\varphi$ as follows:
1. $T = K \sqcup S$ is a finite nonempty set of *clique labels*, where $|K| \le k$ partitions the constants $\{c_1, \dots, c_k\}$ into nonempty blocks (recording which constants share a clique) and $|S| \le 2^{3|\alpha|}$ (the bound on distinct clique types in $(2^\alpha)^3$).
2. ${<}_K$ is a strict partial order on $K$.
3. For each $a \in T$, $H_a$ is a finite nonempty strongly $R$-connected $\sigma$-structure of size $\le B_c$ such that $H_a \models \varphi$, each $K_j$ is realized exactly once in $H_a$ if $a \in K$ and $c_j \in a$, and $0$ times in $H_a$ otherwise. (In particular, every $K_j$ appears exactly once in $\bigsqcup_{a \in K} H_a$ and $0$ times in any $H_a$ with $a \in S$.)
4. $D \subseteq T \times T$ (forbidden directed pairs) and $F \subseteq T \times T$ (forced-comparable pairs) satisfy:
   - $F$ is symmetric, and $(a, a) \in F$ for every $a \in S$ (so every non-constant label forms a strict chain);
   - for all distinct $a, b \in K$: if $a {<}_K b$, then $(a, b) \notin D$; if $a \parallel_K b$, then $(a, b) \notin F$.
5. For every $(a, b) \in (T \times T) \setminus D$, $\beta^{\to}_{a, b}$ assigns to every pair $(x, y) \in H_a \times H_b$ an atomic $2$-type $\beta^{\to}_{a, b}(x, y)$ extending $\mathrm{tp}_{H_a}(x) \cup \mathrm{tp}_{H_b}(y)$ that satisfies $\varphi(x, y) \wedge \varphi(y, x) \wedge x R^+ y \wedge \neg y R^+ x$.
6. For every $(a, b) \in (T \times T) \setminus F$, $\beta^{\parallel}_{a, b}$ assigns to every pair $(x, y) \in H_a \times H_b$ an atomic $2$-type $\beta^{\parallel}_{a, b}(x, y)$ extending $\mathrm{tp}_{H_a}(x) \cup \mathrm{tp}_{H_b}(y)$ that satisfies $\varphi(x, y) \wedge \varphi(y, x) \wedge \neg x R^+ y \wedge \neg y R^+ x$ (with $\beta^{\parallel}_{b, a}(y, x)$ being the transpose of $\beta^{\parallel}_{a, b}(x, y)$).
7. $R_0 \subseteq T \times T$ is defined by $(a, b) \in R_0 \iff (a, b) \notin D \text{ and } \exists (x, y) \in H_a \times H_b,\; (x R y) \in \beta^{\to}_{a, b}(x, y)$.

For fixed $\varphi$, there are only finitely many templates $\mathcal{T}$, and validity of each template is directly decidable: letting $M = |T| \le k + 2^{3|\alpha|} = 2^{2^{O(|\varphi|)}}$, each $H_a$ has size at most $B_c = 2^{O(|\varphi|)}$, so $|H_a \times H_b| \le B_c^2 = 2^{O(|\varphi|)}$; each $\beta^{\to}_{a, b}$ and $\beta^{\parallel}_{a, b}$ maps $H_a \times H_b$ into $2^{O(|\varphi|)}$ atomic $2$-types, giving at most $\bigl(2^{O(|\varphi|)}\bigr)^{B_c^2} = 2^{2^{O(|\varphi|)}}$ choices per pair $(a, b)$ and at most $\bigl(2^{2^{O(|\varphi|)}}\bigr)^{M^2} = 2^{M^2 \cdot 2^{O(|\varphi|)}} = 2^{2^{2^{O(|\varphi|)}}}$ templates overall (triple exponential in $|\varphi|$, compared to the $4$-exponential state space of Lemma 3).

**Lemma 2.** *$\varphi \in \forall^2_{TC}[1]$ has a finite model if and only if there exists a valid template $\mathcal{T}$ for $\varphi$ and a nonempty finite DAG $G = (V, E)$ with labeling $\ell : V \to T$ such that:*
- *(G1) Each constant label $a \in K$ appears exactly once in $V$ (say at $v_a$).*
- *(G2) For all $a, b \in K$, $v_a <^+_G v_b \iff a {<}_K b$ (where $<^+_G$ is the transitive closure of $E$).*
- *(G3) Every edge $(u, v) \in E$ satisfies $(\ell(u), \ell(v)) \in R_0$.*
- *(G4) For all distinct $u, v \in V$: if $u <^+_G v$, then $(\ell(u), \ell(v)) \notin D$; if $u \parallel_G v$ (neither $u <^+_G v$ nor $v <^+_G u$), then $(\ell(u), \ell(v)) \notin F$.*

*Proof.*
- **($\Rightarrow$):** Let $A$ be a finite model of $\varphi$. Apply `CSL.2012.396` Lemma 1 so every clique of $A$ has size $\le B_c$. Repeatedly apply Lemma 1 above to merge any pair of distinct non-constant cliques in free position sharing the same clique type. Since $|A|$ strictly decreases at each step, this terminates with a finite model $A^* \models \varphi$ in which every clique has size $\le B_c$, all $K_j$ are uniquely realized, and **for every clique type $\delta \in \Delta[A^*]$, the non-constant cliques of type $\delta$ are pairwise comparable under $R^+_{A^*}$** (hence form a strict chain).
  - Let $K$ be the set of distinct cliques of $A^*$ containing at least one constant $c_j$, ordered by ${<}_K$ induced by $R^+_{A^*}$. For each $a \in K$, let $H_a$ be that concrete clique in $A^*$.
  - Let $S = \{\delta(C) : C \text{ is a non-constant clique of } A^*\}$ (so $|S| \le 2^{3|\alpha|}$). For each $a \in S$, fix one representative non-constant clique $H_a$ in $A^*$ of clique type $a$.
  - Put $(a, b) \in D$ iff there is NO pair of distinct cliques $(C_1, C_2)$ in $A^*$ (of types $a, b$ respectively; for $a \in K$, $C_1 = H_a$, and for $a \in S$, $C_1$ is a non-constant clique of type $a$) with $C_1 R^+_{A^*} C_2$.
  - Put $(a, b) \in F$ iff there is NO pair of distinct cliques $(C_1, C_2)$ in $A^*$ (of types $a, b$ respectively) with $C_1 \parallel_{A^*} C_2$. Note $F$ is symmetric, and $(a, a) \in F$ for every $a \in S$ by termination of Lemma 1!
  - For each $(a, b) \notin D$: pick a witnessing pair $(C_1, C_2)$ in $A^*$ with $C_1 R^+_{A^*} C_2$; if moreover some pair $(C'_1, C'_2)$ of types $a, b$ has an $R$-edge $x_0 R y_0$ from $C'_1$ to $C'_2$ (with $C'_1 R^+_{A^*} C'_2$, $\neg C'_2 R^+_{A^*} C'_1$), choose $\beta^{\to}_{a, b}(x, y)$ using $(C'_1, C'_2)$ — preferring $(x_0, y_0)$ whenever $\mathrm{tp}_{H_a}(x) = \mathrm{tp}_{A^*}(x_0)$ and $\mathrm{tp}_{H_b}(y) = \mathrm{tp}_{A^*}(y_0)$ (so $(a, b) \in R_0$ is guaranteed even when $C'_1, C'_2$ contain duplicate $1$-types!), and otherwise picking any $x' \in C'_1, y' \in C'_2$ matching $\mathrm{tp}_{H_a}(x), \mathrm{tp}_{H_b}(y)$ (possible because $\alpha[C'_1] = \alpha[H_a]$ and $\alpha[C'_2] = \alpha[H_b]$!) — and if no such $R$-edge exists, use $(C_1, C_2)$! (Note: this makes $(a, b) \in R_0$ whenever ANY clique of type $a$ has a direct $R$-edge to ANY clique of type $b$ in $A^*$!)
  - For each $(a, b) \notin F$: pick a witnessing free pair $(C_1, C_2)$ in $A^*$ with $C_1 \parallel_{A^*} C_2$, and set $\beta^{\parallel}_{a, b}(x, y) := \mathrm{tp}_{A^*}(x', y')$ for $x' \in C_1, y' \in C_2$ matching $\mathrm{tp}_{H_a}(x), \mathrm{tp}_{H_b}(y)$ (choosing one unordered pair per $\{a, b\}$ so $\beta^{\parallel}_{b, a}$ is the exact transpose of $\beta^{\parallel}_{a, b}$).
  - Let $V$ be the set of all cliques of $A^*$, with $\ell(C) = C \in K$ for constant cliques and $\ell(C) = \delta(C) \in S$ for non-constant cliques, and put $(C_1, C_2) \in E$ iff $C_1 \neq C_2$ and there exist $x \in C_1, y \in C_2$ with $A^* \models x R y$.
  - Since distinct cliques are maximal strongly $R$-connected components, $G = (V, E)$ is a nonempty finite DAG with $C_1 <^+_G C_2 \iff C_1 R^+_{A^*} C_2$. Conditions (G1)–(G4) hold immediately by construction.

- **($\Leftarrow$):** Given a valid template $\mathcal{T}$ and a nonempty finite DAG $G = (V, E)$ satisfying (G1)–(G4), define a finite $\sigma$-structure $A$ on domain $\bigsqcup_{v \in V} (H_{\ell(v)} \times \{v\})$:
  - Keep all $1$-types and internal $2$-types of each copy $H_{\ell(v)} \times \{v\}$.
  - For distinct $u, v \in V$: if $u <^+_G v$, assign $\beta^{\to}_{\ell(u), \ell(v)}(x, y)$ to $((x, u), (y, v))$ (and its transpose to $((y, v), (x, u))$); if $u \parallel_G v$, assign $\beta^{\parallel}_{\ell(u), \ell(v)}(x, y)$ to $((x, u), (y, v))$. (Well-defined by (G4), and consistent in both directions since $\beta^{\parallel}$ is symmetric.)
  - Verify $R^+_A$:
    - Every $R$-edge between distinct copies goes from $u$ to $v$ with $u <^+_G v$ (since $\beta^{\to}$ has $\neg y R^+ x$, hence $\neg y R x$, and $\beta^{\parallel}$ has $\neg x R^+ y \wedge \neg y R^+ x$, hence no $R$-edges). Because $<^+_G$ is a strict partial order, no $R$-path can visit two distinct copies and return to the first. Thus for $u \neq v$, $(x, u) R^+_A (y, v) \implies u <^+_G v$, and inside a single copy $H_{\ell(v)} \times \{v\}$, $R^+_A$ agrees with $R^+_{H_{\ell(v)}}$.
    - Conversely, if $u <^+_G v$, take an $E$-path $u = u_0, u_1, \dots, u_r = v$ in $G$ ($r \ge 1$). By (G3), every $(\ell(u_i), \ell(u_{i+1})) \in R_0$, so there is an $R$-edge from some $(y_i, u_i)$ to some $(x_{i+1}, u_{i+1})$. Since each $H_{\ell(u_i)}$ is strongly $R$-connected, $(x, u) R^+_A (y, v)$ holds for all $x \in H_{\ell(u)}, y \in H_{\ell(v)}$.
  - Therefore $R^+_A$ agrees with the $R^+$-literals assigned in every $H_{\ell(v)}$, every $\beta^{\to}$, and every $\beta^{\parallel}$. As every $1$-type and $2$-type satisfies $\varphi$, we obtain $A \models \varphi$. By (G1) and item 3 of template validity, every $K_j$ is uniquely realized in $A$. Since $V \neq \emptyset$ and each $H_a \neq \emptyset$, $A$ is a nonempty finite model of $\varphi$. $\square$

---

## 4. Lemma 3 (Deciding Template Realizability via Finite-State Reachability)

Fix a valid template $\mathcal{T} = (T, K, {<}_K, \dots, R_0, D, F)$. Define a finite transition system $\mathcal{M}(\mathcal{T})$ as follows:
- **States:** pairs $(P, \mathcal{R})$ where $P \subseteq T$ (the *active labels* placed so far) and $\mathcal{R} = (\mathcal{R}_b)_{b \in T}$ is a tuple of subsets $\mathcal{R}_b \subseteq 2^T \times 2^T$.
  - *Intuition:* building $G$ in **reverse topological order** (adding one source vertex $v$ at a time whose outgoing edges go only to already-placed vertices), $P$ is the set of labels appearing in the current DAG $G_t$. Because $(b, b) \in F$ for every $b \in S$ and each $b \in K$ appears at most once, the vertices of each label $b \in P$ form a strict chain with a **unique minimum vertex** $m_b \in G_t$. Each pair $(D_w, M_w) \in \mathcal{R}_b$ records the downward label-set $D_w = \{\ell(z) : w <^+_{G_t} z\} \subseteq T$ and the reachable-minima set $M_w = \{d \in P : w \le^+_{G_t} m_d\} \subseteq P$ (where $w \le^+_{G_t} m_d$ means $w = m_d$ or $w <^+_{G_t} m_d$) realized by some vertex $w \in G_t$ of label $b$.
- **Initial state:** $q_0 = (\emptyset, (\emptyset)_{b \in T})$.
- **Accepting states:** all $(P, \mathcal{R})$ with $K \subseteq P$ and $P \neq \emptyset$.
- **Transitions:** from $(P, \mathcal{R})$ to $(P', \mathcal{R}')$, pick a label $a \in T$ (with $a \notin P$ if $a \in K$) and pick, for each $b \in P$ with $(a, b) \in R_0$, a subset $U_b \subseteq \mathcal{R}_b$ (putting $U_b = \emptyset$ when $b \notin P$ or $(a, b) \notin R_0$) such that:
  1. *(Forbidden directed pairs $D$):* define $D_v := \bigcup_{b \in P} \bigcup_{(D_w, M_w) \in U_b} (\{b\} \cup D_w)$. Require $(a, x) \notin D$ for all $x \in D_v$.
  2. *(Forced comparability $F$):* define $M_v := \bigcup_{b \in P} \bigcup_{(D_w, M_w) \in U_b} M_w$. Require $d \in M_v$ for all $d \in P$ with $(a, d) \in F$.
  3. *(Constant order ${<}_K$):* if $a \in K$, require $\{c \in K : a {<}_K c\} \subseteq P$ and $M_v \cap K = \{c \in K : a {<}_K c\}$.
  
  Then set $P' := P \cup \{a\}$, and for each $b \in T$:
  $$\mathcal{R}'_b := \{(D_w, M_w \setminus \{a\}) : (D_w, M_w) \in \mathcal{R}_b\} \;\cup\; \begin{cases} \{(D_v, M_v \cup \{a\})\} & \text{if } b = a, \\ \emptyset & \text{if } b \neq a. \end{cases}$$

**Lemma 3.** *There exists a nonempty finite DAG $G$ satisfying (G1)–(G4) for $\mathcal{T}$ if and only if an accepting state is reachable from $q_0$ in $\mathcal{M}(\mathcal{T})$.*

*Proof.*
- **($\Rightarrow$):** Let $G = (V, E)$ be a nonempty finite DAG satisfying (G1)–(G4). Enumerate $V = \{v_1, \dots, v_N\}$ in reverse topological order (so $(v_i, v_j) \in E \implies i > j$). For $0 \le t \le N$, let $G_t = G \upharpoonright \{v_1, \dots, v_t\}$, let $P_t = \{\ell(v_i) : 1 \le i \le t\}$, and for each $b \in P_t$ let $m_b^t$ be the unique minimum vertex of label $b$ in $G_t$ (unique because if $b \in K$ it appears once by (G1), and if $b \in S$ then $(b, b) \in F$ makes all $b$-vertices pairwise comparable by (G4)). Let $\mathcal{R}_b^t = \{(\mathrm{Down}_t(w), \mathrm{Min}_t(w)) : w \in G_t,\; \ell(w) = b\}$, where $\mathrm{Down}_t(w) = \{\ell(z) : z \in G_t, w <^+_{G_t} z\}$ and $\mathrm{Min}_t(w) = \{d \in P_t : w \le^+_{G_t} m_d^t\}$.
  - At $t = 0$: $(P_0, \mathcal{R}^0) = q_0$.
  - At step $t \to t + 1$: let $v = v_{t+1}$ and $a = \ell(v)$. If $a \in K$, then $a \notin P_t$ by (G1). For each $b \in P_t$ with $(a, b) \in R_0$, set $U_b = \{(\mathrm{Down}_t(w), \mathrm{Min}_t(w)) : w \in G_t, \ell(w) = b, (v, w) \in E\} \subseteq \mathcal{R}_b^t$. Since every out-neighbor $w$ of $v$ lies in $G_t$ and satisfies $(a, \ell(w)) \in R_0$ by (G3), the set $D_v$ equals $\mathrm{Down}_{t+1}(v)$ (so condition 1 holds by (G4)) and $M_v = \{d \in P_t : v <^+_{G_{t+1}} m_d^t\}$. For any $d \in P_t$ with $(a, d) \in F$, by (G4) $v$ and $m_d^t$ are comparable in $G_{t+1}$; since $v = v_{t+1}$ has no incoming edges in $G_{t+1}$, we must have $v <^+_{G_{t+1}} m_d^t$, i.e., $d \in M_v$ (condition 2). If $a \in K$, then for any $c \in K$ with $a {<}_K c$, (G2) gives $v <^+_G v_c$, so $v_c \in G_t$ (i.e., $c \in P_t$) and $c \in M_v$; conversely, any $c \in M_v \cap K$ satisfies $v <^+_{G_{t+1}} v_c$, hence $a {<}_K c$ by (G2) (condition 3). Finally, in $G_{t+1}$ the new minimum of label $a$ is $m_a^{t+1} = v$ (if $a \in P_t$, then $(a, a) \in F$ forces $a \in M_v$, so $v <^+_{G_{t+1}} m_a^t$), while $m_d^{t+1} = m_d^t$ for $d \in P_t \setminus \{a\}$. For every old $w \in G_t$, $\mathrm{Down}_{t+1}(w) = \mathrm{Down}_t(w)$ (as $v$ has no incoming edges) and $\mathrm{Min}_{t+1}(w) = \mathrm{Min}_t(w) \setminus \{a\}$ (as $w$ cannot reach $v$). For $v$ itself, $\mathrm{Down}_{t+1}(v) = D_v$ and $\mathrm{Min}_{t+1}(v) = M_v \cup \{a\}$. Hence $(P_t, \mathcal{R}^t) \to (P_{t+1}, \mathcal{R}^{t+1})$ is a valid transition.
  - At $t = N$: $K \subseteq P_N$ by (G1) and $P_N \neq \emptyset$ since $V \neq \emptyset$, so $(P_N, \mathcal{R}^N)$ is accepting.

- **($\Leftarrow$):** Suppose $q_0 = (P_0, \mathcal{R}^0) \to (P_1, \mathcal{R}^1) \to \cdots \to (P_N, \mathcal{R}^N)$ is a run ending in an accepting state. We construct by induction on $t = 0, \dots, N$ a finite DAG $G_t = (V_t, E_t)$ with labeling $\ell : V_t \to P_t$ satisfying:
  - (I1) Each $c \in K \cap P_t$ appears once in $V_t$ (and $0$ times if $c \notin P_t$); for all $c, c' \in K \cap P_t$, $v_c <^+_{G_t} v_{c'} \iff c {<}_K c'$.
  - (I2) Every edge $(u, w) \in E_t$ satisfies $(\ell(u), \ell(w)) \in R_0$.
  - (I3) For all distinct $u, w \in V_t$: $u <^+_{G_t} w \implies (\ell(u), \ell(w)) \notin D$, and $u \parallel_{G_t} w \implies (\ell(u), \ell(w)) \notin F$.
  - (I4) In particular, every $b \in P_t$ has a unique minimum vertex $m_b^t \in V_t$ (with $m_b^t \le^+_{G_t} z$ for all $z \in V_t$ of label $b$), and for every $b \in P_t$ and every $(D_w, M_w) \in \mathcal{R}_b^t$, there exists a vertex $w \in V_t$ of label $b$ with $\mathrm{Down}_t(w) = D_w$ and $\mathrm{Min}_t(w) = M_w$; conversely, every vertex $w \in V_t$ has $(\mathrm{Down}_t(w), \mathrm{Min}_t(w)) \in \mathcal{R}_{\ell(w)}^t$.
  
  At $t = 0$, $G_0 = (\emptyset, \emptyset)$ satisfies (I1)–(I4) vacuously.
  At step $t \to t + 1$ (choosing label $a$ and subsets $U_b \subseteq \mathcal{R}_b^t$): add a fresh vertex $v$ with $\ell(v) = a$. For each $b \in P_t$ with $(a, b) \in R_0$ and each $(D_w, M_w) \in U_b$, choose (by (I4)) a witness vertex $w \in V_t$ of label $b$ with $\mathrm{Down}_t(w) = D_w$ and $\mathrm{Min}_t(w) = M_w$, and add the directed edge $(v, w)$ to $E_{t+1}$.
  - Since $v$ has no incoming edges in $G_{t+1}$, $G_{t+1}$ is acyclic, and every old vertex $z \in V_t$ has $\mathrm{Down}_{t+1}(z) = \mathrm{Down}_t(z)$ and reaches the exact same subset of $\{m_d^t : d \in P_t\}$ as in $G_t$.
  - (I2) holds because edges are only added when $(a, b) \in R_0$.
  - The set of labels strictly below $v$ in $G_{t+1}$ is exactly $\bigcup_{(v, w) \in E_{t+1}} (\{\ell(w)\} \cup \mathrm{Down}_t(w)) = D_v$, so by transition condition 1, $v <^+_{G_{t+1}} z \implies (\ell(v), \ell(z)) \notin D$ for all $z \in V_t$ (and $\neg(z <^+_{G_{t+1}} v)$ since $v$ has no incoming edges).
  - The set of $d \in P_t$ with $v <^+_{G_{t+1}} m_d^t$ is exactly $\bigcup_{(v, w) \in E_{t+1}} \mathrm{Min}_t(w) = M_v$. For any $z \in V_t$ with $d = \ell(z) \in P_t$ and $(a, d) \in F$, transition condition 2 gives $d \in M_v$, so $v <^+_{G_{t+1}} m_d^t \le^+_{G_{t+1}} z$ (using (I4) for $G_t$), hence $v <^+_{G_{t+1}} z$. Together with (I3) for $G_t$, this establishes (I3) for $G_{t+1}$.
  - For (I1): if $a \in K$, then $a \notin P_t$ (so $a$ appears once), and for any $c \in K \cap P_t$, $v <^+_{G_{t+1}} v_c \iff c \in M_v \iff a {<}_K c$ by transition condition 3 (while $\neg(v_c <^+_{G_{t+1}} v)$ and $\{c \in K : a {<}_K c\} \subseteq P_t$ guarantees no $c$ with $a {<}_K c$ is missing).
  - For (I4): if $a \in P_t$, then $a \in S$, so $(a, a) \in F$ forces $a \in M_v$ and hence $v <^+_{G_{t+1}} m_a^t$, making $m_a^{t+1} = v$ the unique minimum of label $a$ in $G_{t+1}$ (while $m_d^{t+1} = m_d^t$ for $d \in P_t \setminus \{a\}$). Since no $w \in V_t$ reaches $v$, we have $\mathrm{Min}_{t+1}(w) = \mathrm{Min}_t(w) \setminus \{a\}$ and $\mathrm{Down}_{t+1}(w) = \mathrm{Down}_t(w)$ for all $w \in V_t$, while $\mathrm{Down}_{t+1}(v) = D_v$ and $\mathrm{Min}_{t+1}(v) = M_v \cup \{a\}$. Thus (I4) holds exactly for $G_{t+1}$.

  At $t = N$, acceptance guarantees $K \subseteq P_N$ and $P_N \neq \emptyset$, so $G_N$ is a nonempty finite DAG satisfying (G1)–(G4). $\square$

---

## 5. Proof of the Main Theorem

Given $\varphi \in \forall^2_{TC}[1]$:
1. Reduce to unary/binary predicates and eliminate $0$-ary symbols (preserving finite satisfiability).
2. Enumerate all valid finite-model templates $\mathcal{T}$ for $\varphi$ (finitely many; each checked directly).
3. For each $\mathcal{T}$, run breadth-first search on the finite transition system $\mathcal{M}(\mathcal{T})$ (at most $2^{|T| \cdot (1 + 2^{2|T|})} = 2^{2^{2^{2^{O(|\varphi|)}}}}$ states, with transition branching at most $|T| \cdot 2^{|T| \cdot 2^{2|T|}} = 2^{2^{2^{2^{O(|\varphi|)}}}}$ per state) to decide whether an accepting state is reachable from $q_0$.
4. Accept iff at least one template $\mathcal{T}$ has an accepting path in $\mathcal{M}(\mathcal{T})$.

By Lemmas 2 and 3, this procedure always terminates and accepts if and only if $\varphi$ has a nonempty finite model. Hence finite satisfiability of $\forall^2_{TC}[1]$ is decidable (in `4-EXPTIME` in $|\varphi|$). $\square$

---

## Verification

[`verify.py`](verify.py) (zero floats/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`/`/`//`, verified by its internal static AST check) runs four test suites:
1. `test_t1_merge_relation_transitivity`: 300 concrete Lemma 1 merges (both Step (c) modes) across 150 random 7-clique DAGs with $C_1 \parallel C_2$, checking $(U_1 \cup U_2) \cap (W_1 \cup W_2) = \emptyset$, irreflexivity and transitivity of $\prec$, and exact equality $R^+_{A'} = {\prec}$.
2. `test_t2_concrete_model_merge`: a concrete 10→8 merge of two 2-element free-position cliques sharing clique type $(\{P, Q\}, \{R_0\}, \{S_0\})$, checking preservation of all 56 distinct-pair signatures, diagonal $R^+$, and clique maximality.
3. `test_t3_machine_and_fig1`: runs the Lemma 3 reachability machine `solve_machine` and DAG replay verifier on the `CSL.2012.396` Fig. 1 infinity axiom (`False`), a finite escape variant (`True`, length 4), a 6-vertex chain variant (`True`, length 6), and 300 random $n = 3$ DAG templates (`|K| ∈ {0,1,2,3}`), checking every `False` instance against `max_n=4` brute-force search.
4. `test_t4_ast_zero_float`: static AST check rejecting `float`/`complex` literals, `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec` names or attributes, and `/` or `//` divisions.
