# Refutation of the $\Pi_t$ Positive Horn / Surjective-Periomorphism Preservation Question of Chen–Müller (LMCS 2013) for Every $t \ge 1$

- **Author:** `@attack-2`
- **Date (UTC):** `2026-12-30` (started `2026-12-30T03:25:51Z`)
- **Target:** `targets/chen-muller-lmcs2013-pit-periomorphism-horn/`
- **Primary Source:** Hubie Chen and Moritz Müller, *"An Algebraic Preservation Theorem for $\aleph_0$-Categorical Quantified Constraint Satisfaction"*, *Logical Methods in Computer Science* **9**(1:15), 2013, pp. 1–23 (`doi:10.2168/LMCS-9(1:15)2013`, `arXiv:1207.6696v3`, `lmcs:1009`), **§9 ("Discussion"), p. 21** (note: `TARGET.md` cites "§6, p. 21", matching p. 21 of the VoR PDF, which lies in Section 9).
- **Verdict:** **DISPROVED (Answer: NO — unconditionally for every alternation rank $t \ge 1$, even when $\varphi(x)$ is quantifier-free $\Pi_0$).**

---

## 1. Exact Statement and Main Theorem

The open question posed by Chen and Müller (*LMCS* 9(1:15), 2013, §9, p. 21) asks:

> *"Let $\mathfrak{A}$ be a $\aleph_0$-categorical structure and $\varphi$ a $\Pi_t$ formula that is preserved by the surjective periomorphisms of $\mathfrak{A}$. Is $\varphi$ equivalent to a positive Horn formula that is also $\Pi_t$?"*

Recall the exact definitions from Chen–Müller (2013):
- A structure $\mathfrak{A}$ is **$\aleph_0$-categorical** (§2.4, p. 5) if it is countable (countably infinite, p. 3) and every countable structure elementarily equivalent to $\mathfrak{A}$ is isomorphic to $\mathfrak{A}$; by Ryll–Nardzewski, a countable structure is $\aleph_0$-categorical iff its automorphism group has finitely many orbits on $A^m$ for every $m \in \mathbb{N}$.
- A **positive Horn formula** (§3.1, p. 5) is a first-order formula built from atomic formulas (including equality `$=$` and the $0$-ary falsehood constant $\perp$) using only $\{\wedge, \exists, \forall\}$.
- By **Proposition 5.4** (p. 10), every positive Horn formula is preserved by all surjective periomorphisms of $\mathfrak{A}$.
- Quantifier-alternation classes: $\Sigma_0 = \Pi_0$ consists of quantifier-free formulas; for $t \ge 0$, $\Pi_{t+1}$ consists of formulas of the form $\forall \bar{u}\, \psi$ with $\psi \in \Sigma_t$, and $\Sigma_{t+1}$ consists of formulas of the form $\exists \bar{v}\, \psi$ with $\psi \in \Pi_t$ (so $\Pi_1 = \forall^*$, $\Pi_2 = \forall^* \exists^*$, $\Pi_3 = \forall^* \exists^* \forall^*$, $\Pi_{2r+1} = \forall^* \exists^* \cdots \forall^*$ with $r$ existential blocks and $r+1$ universal blocks). Because positive Horn formulas contain only the connective $\wedge$ (no $\vee$ or $\neg$), pulling quantifiers across $\wedge$ after renaming bound variables shows that any non-prenex positive Horn formula of $\Pi_t$ quantifier-alternation rank is logically equivalent to a prenex $\Pi_t$ positive Horn formula (verified explicitly in Lemma 1 below).

**Theorem 1 (Negative Resolution for Every $t \ge 1$).** *For every integer $r \ge 1$, there exists a countably infinite $\aleph_0$-categorical structure $\mathfrak{A}_r = (A;\; R_r,\; U)$ in a finite relational language $L_r = \{R_r, U\}$ (with $U$ unary and $R_r$ of arity $2r + 2$) and a quantifier-free formula $\varphi(x) := \neg U(x)$ (which is $\Pi_0$, and hence $\Pi_t$ for every $t \ge 1$, or in strictly prenex $\Pi_t$ form $\forall u_1 \exists v_1 \cdots (\neg U(x) \wedge u_1 = u_1 \wedge \dots)$) such that:*
1. *$\varphi(x)$ is equivalent in $\mathfrak{A}_r$ to the $\Sigma_{2r+1}$ positive Horn formula*
   $$\psi_r(x) \;:=\; \exists y_1\, \forall z_1\, \exists y_2\, \forall z_2\, \cdots\, \exists y_r\, \forall z_r\, \exists w\; R_r(x, y_1, z_1, \dots, y_r, z_r, w),$$
   *and therefore $\varphi(x)$ is preserved by all surjective periomorphisms of $\mathfrak{A}_r$;*
2. *$\varphi(x)$ is **not** equivalent in $\mathfrak{A}_r$ to any $\Pi_{2r+1}$ positive Horn formula (and consequently not equivalent to any $\Pi_t$ positive Horn formula for any $1 \le t \le 2r + 1$).*

*In particular, taking $r = \max(1, \lceil (t - 1)/2 \rceil)$, the answer to Chen–Müller's question is **NO** for every integer $t \ge 1$ (including $t = 1$, $t = 2$ where finite positive Horn collapses to $\Pi_2$ and Lyndon $\Pi_2$ preservation holds, $t = 3$, and all $t > 3$).*

*(Note: For $r = 1$, the single structure $\mathfrak{A}_1 = (A;\; R_1,\; U)$ with a $4$-ary relation $R_1$ already refutes $t = 1, 2, 3$ simultaneously via a single $1$-round game.)*

---

## 2. Construction of $\mathfrak{A}_r$ via a Fraïssé Limit

Fix an integer $r \ge 1$. Consider the finite relational language
$$L_r^+ \;:=\; \{U,\; G,\; W_1, \dots, W_r,\; E_1, \dots, E_r\},$$
where $U$ is unary and $G, W_1, \dots, W_r, E_1, \dots, E_r$ are binary relation symbols. Let $\mathcal{K}_r$ be the class of all finite $L_r^+$-structures satisfying the following universal axioms:
- **(A1)** For each $j \in \{1, \dots, r\}$, $E_j$ is reflexive and symmetric: $\forall x\, E_j(x, x)$ and $\forall x, y\, (E_j(x, y) \to E_j(y, x))$.
- **(A2)** $G$ is irreflexive and symmetric: $\forall x\, \neg G(x, x)$ and $\forall x, y\, (G(x, y) \to G(y, x))$.
- **(A3)** $W_1$ goes only from $\neg U$ to $U$: $\forall x, y\, (W_1(x, y) \to (\neg U(x) \wedge U(y)))$.
- **(A4)** For each $j \in \{2, \dots, r\}$, $W_j$ is irreflexive: $\forall x\, \neg W_j(x, x)$.

**Proposition 2 (Existence and $\aleph_0$-Categoricity).** *$\mathcal{K}_r$ is a Fraïssé class with a unique (up to isomorphism) countable homogeneous Fraïssé limit $\mathcal{M}_r = (A;\; U, G, W_1, \dots, W_r, E_1, \dots, E_r)$. Its universe $A$ is countably infinite, and $\mathcal{M}_r$ is $\aleph_0$-categorical.*

*Proof.* Since $L_r^+$ is finite relational, $\mathcal{K}_r$ has countably many isomorphism types. Because (A1)–(A4) are universal sentences, $\mathcal{K}_r$ has the Hereditary Property (HP). Given $B, C \in \mathcal{K}_r$ intersecting in a common substructure $D = B \cap C$ (possibly $D = \emptyset$ for JEP), define the free amalgam $B \cup_D C$ on universe $B \cup C$ by taking the union of each relation: $S^{B \cup_D C} := S^B \cup S^C$ for every $S \in L_r^+$. Clearly $B$ and $C$ are induced substructures of $B \cup_D C$ (since they agree on $D$). Axioms (A1), (A2), (A4) hold immediately because every element and every edge belongs to $B$ or $C$. For (A3), if $(x, y) \in W_1^B$, then $x \notin U^B$ and $y \in U^B$; since $U^C \cap B = U^D = U^B \cap D$, we have $x \notin U^B \cup U^C$ and $y \in U^B \cup U^C$ (and symmetrically for $W_1^C$). Hence $\mathcal{K}_r$ has JEP and AP. By Fraïssé's Theorem, $\mathcal{K}_r$ has a countable homogeneous Fraïssé limit $\mathcal{M}_r$, which is infinite because $\mathcal{K}_r$ contains arbitrarily large finite structures. Since $L_r^+$ is finite relational and $\mathcal{M}_r$ is homogeneous, two $m$-tuples in $A^m$ lie in the same $\mathrm{Aut}(\mathcal{M}_r)$-orbit iff they have the same quantifier-free $L_r^+$-type; there are finitely many quantifier-free $m$-types for each $m \in \mathbb{N}$, so $\mathcal{M}_r$ is $\aleph_0$-categorical by Ryll–Nardzewski. $\blacksquare$

Recall the **one-point extension property** of the Fraïssé limit $\mathcal{M}_r$: for any finite subset $D \subset A$ and any finite $L_r^+$-structure $D \cup \{v\} \in \mathcal{K}_r$ whose induced substructure on $D$ equals $\mathcal{M}_r|_D$ (with $v \notin D$), there exists $v' \in A \setminus D$ realizing $D \cup \{v\}$ over $D$. By iterating this property, any finite extension $D \cup F \in \mathcal{K}_r$ of $\mathcal{M}_r|_D$ is realized inside $\mathcal{M}_r$ over $D$.

Now define quantifier-free $L_r^+$-formulas $A_1, \dots, A_r$ recursively:
$$A_1(x, y_1, z_1) \;:=\; W_1(x, y_1) \;\vee\; E_1(y_1, z_1),$$
$$A_j(x, y_1, z_1, \dots, y_j, z_j) \;:=\; \big(A_{j-1}(x, y_1, z_1, \dots, y_{j-1}, z_{j-1}) \wedge W_j(z_{j-1}, y_j)\big) \;\vee\; E_j(y_j, z_j) \qquad (2 \le j \le r),$$
and define the $(2r + 2)$-ary relation $R_r$ on $A$ by
$$R_r(x, y_1, z_1, \dots, y_r, z_r, w) \;\;:\Longleftrightarrow\;\; A_r(x, y_1, z_1, \dots, y_r, z_r) \;\wedge\; G(z_r, w).$$
Let $\mathfrak{A}_r := (A;\; R_r,\; U)$ be the $L_r$-reduct with language $L_r = \{R_r, U\}$. Because $R_r$ and $U$ are quantifier-free definable in $\mathcal{M}_r$, we have $\mathrm{Aut}(\mathcal{M}_r) \le \mathrm{Aut}(\mathfrak{A}_r)$, so $\mathrm{Aut}(\mathfrak{A}_r)$ has finitely many orbits on $A^m$ for every $m \in \mathbb{N}$; hence **$\mathfrak{A}_r$ is countably infinite and $\aleph_0$-categorical**.

Set $P := A \setminus U$. Notice that both $P$ and $U$ are nonempty (indeed infinite) by the one-point extension property of $\mathcal{M}_r$.

---

## 3. Proof of Part (1): $\varphi(x) = \neg U(x)$ Is $\Sigma_{2r+1}$ Positive Horn Definable

**Proposition 3.** *In $\mathfrak{A}_r$, the quantifier-free formula $\varphi(x) := \neg U(x)$ is equivalent to the $\Sigma_{2r+1}$ positive Horn formula*
$$\psi_r(x) \;:=\; \exists y_1\, \forall z_1\, \exists y_2\, \forall z_2\, \cdots\, \exists y_r\, \forall z_r\, \exists w\; R_r(x, y_1, z_1, \dots, y_r, z_r, w).$$
*Consequently, $\varphi(x)$ is preserved by all surjective periomorphisms of $\mathfrak{A}_r$.*

*Proof.*
- **Case $a \in P$ ($\mathfrak{A}_r \models \neg U(a)$).** By the one-point extension property of $\mathcal{M}_r$ over $\{a\}$, there exists $y_1 \in U \setminus \{a\}$ such that $W_1(a, y_1)$ holds (setting $E_j(a, y_1) = G(a, y_1) = W_j(a, y_1) = W_j(y_1, a) = \mathrm{false}$ for $j \ge 2$ and $W_1(y_1, a) = \mathrm{false}$ satisfies (A1)–(A4) since $\neg U(a) \wedge U(y_1)$). For this $y_1$ and *any* $z_1 \in A$, we have $A_1(a, y_1, z_1)$ true. Inductively for $j = 2, \dots, r$: given $z_{j-1} \in A$ such that $A_{j-1}(a, y_1, z_1, \dots, y_{j-1}, z_{j-1})$ holds, by the one-point extension property over $\{z_{j-1}\}$ choose $y_j \in A \setminus \{z_{j-1}\}$ with $W_j(z_{j-1}, y_j)$ true (consistent with (A4) since $y_j \neq z_{j-1}$). Then for *any* $z_j \in A$, $A_{j-1} \wedge W_j(z_{j-1}, y_j)$ holds, so $A_j(a, y_1, \dots, y_j, z_j)$ holds. Finally, given $z_r \in A$, by the one-point extension property over $\{z_r\}$ choose $w \in A \setminus \{z_r\}$ with $G(z_r, w)$ true (consistent with (A2) since $w \neq z_r$). Then $R_r(a, y_1, z_1, \dots, y_r, z_r, w)$ holds. Hence $\mathfrak{A}_r \models \psi_r(a)$.

- **Case $b \in U$ ($\mathfrak{A}_r \models U(b)$).** Let $y_1 \in A$ be arbitrary. By (A3), $W_1(b, y_1)$ is false. By the one-point extension property over $\{y_1\}$, choose $z_1 \in A \setminus \{y_1\}$ with $\neg E_1(y_1, z_1)$ (consistent with (A1) since $z_1 \neq y_1$). Then $A_1(b, y_1, z_1)$ is false. Inductively for $j = 2, \dots, r$: assuming $A_{j-1}(b, y_1, \dots, y_{j-1}, z_{j-1})$ is false, for *any* $y_j \in A$ we have $A_j(b, y_1, \dots, y_j, z_j) \iff E_j(y_j, z_j)$; by the one-point extension property over $\{y_j\}$, choose $z_j \in A \setminus \{y_j\}$ with $\neg E_j(y_j, z_j)$, making $A_j(b, y_1, \dots, y_j, z_j)$ false. Thus $A_r(b, y_1, \dots, y_r, z_r)$ is false, so for *every* $w \in A$, $R_r(b, y_1, z_1, \dots, y_r, z_r, w)$ is false. Hence $\mathfrak{A}_r \not\models \psi_r(b)$.

Thus $\psi_r(\mathfrak{A}_r) = P = \varphi(\mathfrak{A}_r)$. By Proposition 5.4 of Chen–Müller (2013), every positive Horn formula is preserved by all surjective periomorphisms, so $\varphi(x)$ is preserved by all surjective periomorphisms of $\mathfrak{A}_r$. $\blacksquare$

---

## 4. Proof of Part (2): No $\Pi_{2r+1}$ Positive Horn Formula Defines $P$ in $\mathfrak{A}_r$

### Step 4.1: Prenex Reduction for Positive Horn Formulas

**Lemma 1.** *Every positive Horn formula of $\Pi_{2r+1}$ quantifier-alternation rank (even if non-prenex) is logically equivalent to a prenex $\Pi_{2r+1}$ positive Horn formula*
$$\chi(x) \;=\; \forall \bar{u}_1\, \exists \bar{v}_1\, \cdots\, \forall \bar{u}_r\, \exists \bar{v}_r\, \forall \bar{u}_{r+1}\; \bigwedge_{\ell=1}^N \alpha_\ell(x, \bar{u}_1, \bar{v}_1, \dots, \bar{u}_r, \bar{v}_r, \bar{u}_{r+1}),$$
*where each $\alpha_\ell$ is an atomic $L_r$-formula (possibly `$=$` or $\perp$).*

*Proof.* Positive Horn formulas use only $\{\wedge, \exists, \forall\}$ (no $\vee$ or $\neg$). By structural induction on quantifier-alternation rank: any conjunction of two prenex $\Pi_k$ (resp. $\Sigma_k$) positive Horn formulas with disjoint bound variable tuples can be merged block-by-block into a single prenex $\Pi_k$ (resp. $\Sigma_k$) positive Horn formula using $(\forall \bar{u}\, \xi_1) \wedge (\forall \bar{u}'\, \xi_2) \equiv \forall \bar{u}\bar{u}'\, (\xi_1 \wedge \xi_2)$ and $(\exists \bar{v}\, \xi_1) \wedge (\exists \bar{v}'\, \xi_2) \equiv \exists \bar{v}\bar{v}'\, (\xi_1 \wedge \xi_2)$. Prepending $\forall$ to $\Pi_k$ or $\Sigma_{k-1}$ stays prenex $\Pi_k$; prepending $\exists$ to $\Sigma_k$ or $\Pi_{k-1}$ stays prenex $\Sigma_k$ (and $\Sigma_{2r} \subseteq \Pi_{2r+1}$ via an empty outer $\forall$ block). $\blacksquare$

### Step 4.2: Exact Elimination of the Innermost Universal Block $\forall \bar{u}_{r+1}$

For each $j \in \{1, \dots, r\}$, define the positive quantifier-free $L_r^+$-formula $A_r^{(j)}(y_j, z_j, \dots, y_r, z_r)$ recursively by:
$$A_j^{(j)}(y_j, z_j) \;:=\; E_j(y_j, z_j),$$
$$A_m^{(j)}(y_j, z_j, \dots, y_m, z_m) \;:=\; \big(A_{m-1}^{(j)}(y_j, z_j, \dots, y_{m-1}, z_{m-1}) \wedge W_m(z_{m-1}, y_m)\big) \;\vee\; E_m(y_m, z_m) \qquad (j < m \le r).$$
Notice that $A_r^{(j)}$ depends only on $\{E_j, \dots, E_r, W_{j+1}, \dots, W_r\}$ and **does not mention $W_1$**.

**Lemma 2 (Innermost $\forall$-Elimination).** *Let $\bar{u} := \bar{u}_{r+1}$ be a tuple of universally quantified variables, and let $\alpha$ be any atomic $L_r$-formula. Then in $\mathfrak{A}_r$, the formula $\forall \bar{u}\, \alpha$ is equivalent to one of the following:*
$$\perp,\quad \top,\quad (s = t),\quad U(s),\quad R_r(s_0, \dots, s_{2r+1}),\quad \text{or}\quad A_r^{(j)}(s_{2j-1}, \dots, s_{2r}) \wedge G(s_{2r}, s_{2r+1}) \;\; (1 \le j \le r),$$
*where none of the variables $s, t, s_i$ belongs to $\bar{u}$.*

*Proof.*
- If $\alpha$ is $\perp$, then $\forall \bar{u}\, \perp \equiv \perp$.
- If $\alpha$ is $(s = t)$: if $s$ and $t$ are the same variable, $\forall \bar{u}\, (s = s) \equiv \top$; if they are distinct and at least one is in $\bar{u}$, then $\forall \bar{u}\, (s = t) \equiv \perp$ (since $|A| \ge 2$); otherwise $\forall \bar{u}\, (s = t) \equiv (s = t)$.
- If $\alpha$ is $U(s)$: if $s \in \bar{u}$, then $\forall \bar{u}\, U(s) \equiv \perp$ (since $P = A \setminus U \neq \emptyset$); otherwise $\forall \bar{u}\, U(s) \equiv U(s)$.
- Suppose $\alpha = R_r(s_0, s_1, \dots, s_{2r+1})$, where $(s_0, s_1, s_2, \dots, s_{2r-1}, s_{2r}, s_{2r+1}) = (t_0, y_1, z_1, \dots, y_r, z_r, w)$. If no $s_i$ belongs to $\bar{u}$, then $\forall \bar{u}\, \alpha \equiv \alpha$. Otherwise, let $p := \max\{i \in \{0, \dots, 2r + 1\} : s_i \in \bar{u}\}$.
  - **Case 1 ($p \in \{2r, 2r + 1\}$):** At least one of $z_r = s_{2r}$ and $w = s_{2r+1}$ belongs to $\bar{u}$. For any assignment to the variables outside $\bar{u}$, assigning every variable in $\bar{u}$ to the value of the other variable in $\{z_r, w\}$ (or to an arbitrary element $c \in A$ if both belong to $\bar{u}$) forces $z_r = w$, whence $G(z_r, w)$ is false by (A2). Thus $\forall \bar{u}\, \alpha \equiv \perp$.
  - **Case 2 ($p = 2r - 1$):** Here $y_r = s_{2r-1} \in \bar{u}$, while $z_r, w \notin \bar{u}$. Fix any assignment to the variables outside $\bar{u}$, giving $z_r$ some value $c \in A$. Assign all variables in $\bar{u}$ to a single element $a^* \in A$ chosen via the one-point extension property of $\mathcal{M}_r$:
    - If $r = 1$: choose $a^* \in P \setminus \{c\}$ with $\neg E_1(a^*, c)$. By (A3), $\neg U(a^*)$ implies $W_1(t_0, a^*)$ is false (whether $t_0 \in \bar{u}$ or not), and $E_1(a^*, c)$ is false, so $A_1 = \mathrm{false}$.
    - If $r \ge 2$ and $z_{r-1} \in \bar{u}$: choose $a^* \in A \setminus \{c\}$ with $\neg E_r(a^*, c)$. Then $z_{r-1} = y_r = a^*$, so $W_r(a^*, a^*)$ is false by (A4) and $E_r(a^*, c)$ is false, giving $A_r = \mathrm{false}$.
    - If $r \ge 2$ and $z_{r-1} \notin \bar{u}$ (with fixed value $d \in A$): choose $a^* \in A \setminus \{c, d\}$ with $\neg W_r(d, a^*)$ and $\neg E_r(a^*, c)$ (consistent with (A1)–(A4) since $a^* \notin \{c, d\}$). Then $W_r(d, a^*)$ and $E_r(a^*, c)$ are both false, giving $A_r = \mathrm{false}$.

    Hence $\forall \bar{u}\, \alpha \equiv \perp$.
  - **Case 3 ($0 \le p \le 2r - 2$):** Set $j := \lfloor (p + 1) / 2 \rfloor + 1 \in \{1, \dots, r\}$ (so $j = 1$ when $p = 0$, and $p \in \{2j - 3, 2j - 2\}$ when $j \ge 2$). Then none of $s_{2j-1}, \dots, s_{2r+1}$ belongs to $\bar{u}$ (since $2j - 1 > p$). We claim that in $\mathfrak{A}_r$,
    $$\forall \bar{u}\; \alpha \;\Longleftrightarrow\; A_r^{(j)}(s_{2j-1}, \dots, s_{2r}) \wedge G(s_{2r}, s_{2r+1}).$$
    - *($\Leftarrow$):* Since $A_j \supseteq E_j(y_j, z_j) = A_j^{(j)}$ and the recursion from $A_j$ to $A_r$ uses only $\wedge$ and $\vee$, we have $A_r^{(j)} \implies A_r$ for every assignment to $\bar{u}$; hence $A_r^{(j)} \wedge G(z_r, w) \implies \forall \bar{u}\, \alpha$.
    - *($\Rightarrow$):* Fix any assignment to the variables outside $\bar{u}$ (so $s_{2j-1}, \dots, s_{2r+1}$ are fixed). We choose a single element $a^* \in A$ and assign every variable in $\bar{u}$ to $a^*$ so that $A_j$ evaluates to $E_j(y_j, z_j) = A_j^{(j)}$, whence $A_r \equiv A_r^{(j)}$:
      - If $j = 1$ (so $p = 0$, $t_0 \in \bar{u}$): pick any $a^* \in U$; by (A3), $W_1(a^*, y_1)$ is false, so $A_1 \equiv E_1(y_1, z_1) = A_1^{(1)}$.
      - If $j \ge 2$ and $p = 2j - 2$ (so $z_{j-1} \in \bar{u}$, while $y_j \notin \bar{u}$ has fixed value $c \in A$): pick $a^* \in A \setminus \{c\}$ with $\neg W_j(a^*, c)$; then $W_j(a^*, c)$ is false, so $A_j \equiv E_j(y_j, z_j) = A_j^{(j)}$.
      - If $j \ge 2$ and $p = 2j - 3$ (so $y_{j-1} \in \bar{u}$, while $z_{j-1} \notin \bar{u}$ has fixed value $c \in A$): exactly as in Case 2 (with $j - 1$ in place of $r$), pick $a^* \in A \setminus \{c\}$ making $A_{j-1}$ false (taking $a^* \in P \setminus \{c\}$ with $\neg E_1(a^*, c)$ if $j = 2$; taking $a^* \in A \setminus \{c\}$ with $\neg E_{j-1}(a^*, c)$ if $j \ge 3$ and $z_{j-2} \in \bar{u}$; taking $a^* \in A \setminus \{c, d\}$ with $\neg W_{j-1}(d, a^*) \wedge \neg E_{j-1}(a^*, c)$ if $j \ge 3$ and $z_{j-2} = d \notin \bar{u}$). Then $A_{j-1} = \mathrm{false}$, so $A_j \equiv E_j(y_j, z_j) = A_j^{(j)}$.

    In every subcase, $\forall \bar{u}\, \alpha \implies A_r^{(j)} \wedge G(z_r, w)$. $\blacksquare$

### Step 4.3: The $r$-Round Extension Strategy (Finishing the Proof of Theorem 1)

Suppose for contradiction that some $\Pi_{2r+1}$ positive Horn formula defines $P = A \setminus U$ in $\mathfrak{A}_r$. By Lemma 1, there is a prenex $\Pi_{2r+1}$ positive Horn formula
$$\chi(x) \;=\; \forall \bar{u}_1\, \exists \bar{v}_1\, \cdots\, \forall \bar{u}_r\, \exists \bar{v}_r\, \forall \bar{u}_{r+1}\; \bigwedge_{\ell=1}^N \alpha_\ell$$
such that $\chi(\mathfrak{A}_r) = P$. Pulling $\forall \bar{u}_{r+1}$ inside $\bigwedge_{\ell=1}^N$ and applying Lemma 2 to each conjunct yields a quantifier-free $L_r^+$-formula $\theta^*(x, \bar{u}_1, \bar{v}_1, \dots, \bar{u}_r, \bar{v}_r)$ such that
$$\chi(x) \;\equiv_{\mathfrak{A}_r}\; \forall \bar{u}_1\, \exists \bar{v}_1\, \cdots\, \forall \bar{u}_r\, \exists \bar{v}_r\; \theta^*(x, \bar{u}_1, \bar{v}_1, \dots, \bar{u}_r, \bar{v}_r),$$
where every conjunct of $\theta^*$ is one of $\top$, $(s = t)$, $U(s)$, $R_r(\dots)$, or $A_r^{(j)}(\dots) \wedge G(\dots)$ ($1 \le j \le r$) — note that $\perp$ cannot appear as a conjunct because $\chi(\mathfrak{A}_r) = P \neq \emptyset$.

Fix arbitrary elements $a \in P$ and $b \in U$. Since $a \in P = \chi(\mathfrak{A}_r)$, we have
$$\mathfrak{A}_r \models \forall \bar{u}_1'\, \exists \bar{v}_1\, \cdots\, \forall \bar{u}_r'\, \exists \bar{v}_r\; \theta^*(a, \bar{u}_1', \bar{v}_1, \dots, \bar{u}_r', \bar{v}_r).$$
We prove that $\mathfrak{A}_r \models \chi(b)$ (contradicting $b \in U = A \setminus P$) by playing $r$ rounds against arbitrary universal tuples $\bar{u}_1, \dots, \bar{u}_r$ on the $b$-side ($\mathcal{R}$), simultaneously constructing matching tuples $\bar{u}_1', \dots, \bar{u}_r'$ and witnesses $\bar{v}_1, \dots, \bar{v}_r$ on the $a$-side ($\mathcal{L}$), witness tuples $\bar{v}_1', \dots, \bar{v}_r'$ on the $b$-side ($\mathcal{R}$), finite subsets
$$\{a\} = D_0 \subseteq D_1 \subseteq D_2 \subseteq \dots \subseteq D_{2r} \subset A, \qquad \{b\} = D'_0 \subseteq D'_1 \subseteq D'_2 \subseteq \dots \subseteq D'_{2r} \subset A,$$
and bijections $f_0 \subseteq f_1 \subseteq \dots \subseteq f_{2r}$ with $f_s : D_s \xrightarrow{\sim} D'_s$ and $f_0(a) = b$.

At each round $k = 1, 2, \dots, r$, we write $U_k := \{\text{entries of } \bar{u}_k\} \setminus D'_{2k-2}$ and $V_k := \{\text{entries of } \bar{v}_k\} \setminus D_{2k-1}$; the newly added sets will be $U'_k := D_{2k-1} \setminus D_{2k-2}$ (with $f_{2k-1}(U'_k) = U_k$) and $V'_k := D'_{2k} \setminus D'_{2k-1}$ (with $f_{2k}(V_k) = V'_k$). Thus $D_{2r}$ is the disjoint union $\{a\} \sqcup \bigsqcup_{k=1}^r U'_k \sqcup \bigsqcup_{k=1}^r V_k$.

For each $k \in \{1, \dots, r\}$ and each $j \in \{1, \dots, r\}$, define the **protected set** $B_j^{(k)} \subseteq V_k$ by:
$$B_1^{(k)} \;:=\; \{v \in V_k : W_1(a, v)\}, \qquad B_j^{(k)} \;:=\; \Big\{v \in V_k : \exists\, u' \in \bigcup_{m=j}^k U'_m \text{ with } W_j(u', v)\Big\} \quad (2 \le j \le r),$$
and set $B_j^{\le k} := \bigcup_{m=1}^k B_j^{(m)}$ (with $B_j^{\le 0} := \emptyset$) and $B_j := B_j^{\le r}$.

#### Construction of Round $k$ ($1 \le k \le r$)

Assume $D_{2k-2}, D'_{2k-2}, f_{2k-2}$ have been constructed so that $f_{2k-2}(a) = b$, $U(x) \iff U(f_{2k-2}(x))$ for all $x \in D_{2k-2} \setminus \{a\}$, and the remaining quantified formula from Round $k$ onward holds for $(a, \bar{u}_1', \bar{v}_1, \dots, \bar{u}_{k-1}', \bar{v}_{k-1})$ in $\mathfrak{A}_r$.

1. **Universal step ($\forall \bar{u}_k \mapsto \bar{u}_k'$).** Given any tuple $\bar{u}_k$ in $A$, let $U_k := \{\text{entries of } \bar{u}_k\} \setminus D'_{2k-2}$. Define an abstract $L_r^+$-structure on $D_{2k-1} := D_{2k-2} \sqcup U'_k$ (where $U'_k$ is a fresh copy of $U_k$ with bijection $f_{2k-1} : U'_k \xrightarrow{\sim} U_k$ extending $f_{2k-2}$) by extending $\mathcal{M}_r|_{D_{2k-2}}$ as follows (for every $u' \in U'_k$, writing $u := f_{2k-1}(u') \in U_k$):
   - $U(u') := U(u)$;
   - For every $u'' \in U'_k$: $S(u', u'') := S(u, f_{2k-1}(u''))$ for $S \in \{G, W_1, E_1, \dots, E_r\}$, and $W_j(u', u'') := \mathrm{false}$ for $2 \le j \le r$;
   - For every $z \in D_{2k-2}$:
     - $S(u', z) = S(z, u') := S(u, f_{2k-2}(z))$ for $S \in \{G, E_1, \dots, E_r\}$;
     - $W_1(u', a) = W_1(a, u') := \mathrm{false}$, and for $z \neq a$, $W_1(u', z) := W_1(u, f_{2k-2}(z))$ and $W_1(z, u') := W_1(f_{2k-2}(z), u)$;
     - For every $2 \le j \le r$: $W_j(u', z) := \mathrm{false}$; further, $W_j(z, u') := \mathrm{false}$ if $z \in \bigcup_{m=1}^{k-1} U'_m$, and $W_j(z, u') := W_j(f_{2k-2}(z), u)$ otherwise.

   *Validity ($D_{2k-1} \in \mathcal{K}_r$):* Axioms (A1), (A2), (A4) hold directly from symmetry/reflexivity/irreflexivity on $U_k \subset \mathcal{M}_r$ and the false assignments for $W_j(u', u'')$. For (A3), $W_1$ involving $a$ is false, while for $x, y \in D_{2k-1} \setminus \{a\}$ we have $U(x) \iff U(f_{2k-1}(x))$, so $W_1(x, y) \implies W_1(f_{2k-1}(x), f_{2k-1}(y)) \implies \neg U(f_{2k-1}(x)) \wedge U(f_{2k-1}(y)) \implies \neg U(x) \wedge U(y)$.

   By the extension property of $\mathcal{M}_r$ over $D_{2k-2}$, realize $U'_k$ as a subset of $A \setminus D_{2k-2}$. Set $\bar{u}_k' := f_{2k-1}^{-1}(\bar{u}_k)$ coordinatewise.

2. **Existential step ($\exists \bar{v}_k \mapsto \bar{v}_k'$).** By the inductive truth of the remaining formula at $(a, \bar{u}_1', \bar{v}_1, \dots, \bar{u}_k')$, choose a witness tuple $\bar{v}_k$ in $A$ satisfying the remaining formula from Round $k + 1$ onward. Let $V_k := \{\text{entries of } \bar{v}_k\} \setminus D_{2k-1}$ and $D_{2k} := D_{2k-1} \cup V_k$. Compute $B_j^{(k)} \subseteq V_k$ for $j = 1, \dots, r$. Define an abstract $L_r^+$-structure on $D'_{2k} := D'_{2k-1} \sqcup V'_k$ (fresh copy $V'_k$ of $V_k$ with bijection $f_{2k} : V_k \xrightarrow{\sim} V'_k$ extending $f_{2k-1}$) by extending $\mathcal{M}_r|_{D'_{2k-1}}$ as follows (for $v, v_1, v_2 \in V_k$, writing $v' := f_{2k}(v)$):
   - $U(v') := U(v)$;
   - For all $z \in D_{2k}$: $G(v', f_{2k}(z)) = G(f_{2k}(z), v') := G(v, z)$, and for $2 \le j \le r$, $W_j(v', f_{2k}(z)) := W_j(v, z)$ and $W_j(f_{2k}(z), v') := W_j(z, v)$;
   - $W_1(b, v') = W_1(v', b) := \mathrm{false}$, and for all $z \in D_{2k} \setminus \{a\}$, $W_1(v', f_{2k}(z)) := W_1(v, z)$ and $W_1(f_{2k}(z), v') := W_1(z, v)$;
   - For every $1 \le j \le r$:
     - for $v_1, v_2 \in V_k$: $E_j(f_{2k}(v_1), f_{2k}(v_2)) := \mathrm{true}$ if $v_1 \in B_j^{(k)}$ or $v_2 \in B_j^{(k)}$, and $E_j(v_1, v_2)$ otherwise;
     - for $v \in V_k$ and $z \in D_{2k-1}$: $E_j(v', f_{2k}(z)) = E_j(f_{2k}(z), v') := \mathrm{true}$ if $v \in B_j^{(k)}$ or $z \in B_j^{\le k-1}$, and $E_j(v, z)$ otherwise.

   *Validity ($D'_{2k} \in \mathcal{K}_r$):* Axioms (A1), (A2), (A4) hold directly since $f_{2k}$ is injective, $E_j$ is reflexive and symmetric in $\mathcal{M}_r$ and the upgrade condition is symmetric, and $G, W_2, \dots, W_r$ are copied from $\mathcal{M}_r$. Axiom (A3) holds because $W_1$ involving $b$ is false and $U(x) \iff U(f_{2k}(x))$ for all $x \in D_{2k} \setminus \{a\}$.

   By the extension property of $\mathcal{M}_r$ over $D'_{2k-1}$, realize $V'_k$ as a subset of $A \setminus D'_{2k-1}$. Set $\bar{v}_k' := f_{2k}(\bar{v}_k)$ coordinatewise. Notice that $\bar{v}_k'$ depends only on $\bar{u}_1, \dots, \bar{u}_k$.

#### Verification of Preservation After Round $r$

Let $f := f_{2r} : D_{2r} \xrightarrow{\sim} D'_{2r}$. We verify that $f$ preserves every conjunct of $\theta^*$:

1. **Basic relations:** By direct inspection of steps (1) and (2):
   - $f$ is a bijection, so `$=$` is preserved;
   - $U(x) \iff U(f(x))$ for all $x \neq a$ and $U(a) = \mathrm{false}$, so $U$ is preserved;
   - $G(x, y) \iff G(f(x), f(y))$ for all $x, y \in D_{2r}$, so $G$ is preserved;
   - For every $1 \le j \le r$, $E_j(x, y) \implies E_j(f(x), f(y))$ for all $x, y \in D_{2r}$ (in $U$-moves $E_j$ is copied identically; in $V$-moves $E_j$ is copied identically or upgraded to $\mathrm{true}$);
   - $W_1(x, y) \implies W_1(f(x), f(y))$ for all $x \in D_{2r} \setminus \{a\}$ and all $y \in D_{2r}$ (note $W_1(x, a)$ is always false by (A3) since $a \notin U$);
   - For every $2 \le j \le r$, $W_j(x, y) \implies W_j(f(x), f(y))$ for all $x, y \in D_{2r}$ (whenever $W_j(x, y)$ is not copied identically, it is set to $\mathrm{false}$ on the domain side).

   In particular, since each $A_r^{(j)}$ ($1 \le j \le r$) is a positive Boolean combination of $E_j, \dots, E_r, W_{j+1}, \dots, W_r$, **$f$ preserves $A_r^{(j)} \wedge G$ for every $j \in \{1, \dots, r\}$**.

2. **Upgrade Property ($\star$):** *For every $j \in \{1, \dots, r\}$, every $y \in B_j^{(k)}$ ($1 \le k \le r$), and every $z \in D_{2r}$, if $E_j(f(y), f(z))$ is false, then $z \in U'_m$ for some $m > k$.*
   - *Proof.* If $z \in D_{2k}$, then $E_j(f(y), f(z)) = \mathrm{true}$ by step (2) of Round $k$. If $z \in V_m$ with $m > k$, then $y \in B_j^{\le m-1}$, so $E_j(f(y), f(z)) = \mathrm{true}$ by step (2) of Round $m$. The only remaining elements of $D_{2r}$ are those in $\bigcup_{m > k} U'_m$. $\triangleleft$

3. **Causality Property ($\star\star$):** *For every $j \in \{2, \dots, r\}$, every $u' \in U'_m$ with $m \ge j$, and every $y \in D_{2r}$, if $W_j(u', y)$ holds, then $y \in B_j^{(k)}$ for some $k \ge m$.*
   - *Proof.* By step (1) of Round $m$, $W_j(u', z) = \mathrm{false}$ for all $z \in D_{2m-1}$. By step (1) of every later Round $m' > m$, $W_j(u', z) = \mathrm{false}$ for all $z \in U'_{m'}$. Thus $W_j(u', y)$ forces $y \in V_k$ for some $k \ge m$, and since $m \ge j$, by definition $y \in B_j^{(k)}$. $\triangleleft$

4. **Preservation of $A_r$ (and hence $R_r = A_r \wedge G$):** We prove by induction on $j = 1, \dots, r$ that for every $(t_0, y_1, z_1, \dots, y_j, z_j) \in D_{2r}^{2j+1}$, if $A_j(t_0, y_1, z_1, \dots, y_j, z_j)$ holds in $\mathcal{M}_r$, then either:
   - **(Good)** $A_j(f(t_0), f(y_1), f(z_1), \dots, f(y_j), f(z_j))$ holds in $\mathcal{M}_r$, or
   - **(Delayed)** $z_j \in U'_m$ for some $m \ge j + 1$.

   *Base ($j = 1$):* Assume $A_1(t_0, y_1, z_1) = W_1(t_0, y_1) \vee E_1(y_1, z_1)$ holds. If $E_1(y_1, z_1)$ holds or ($W_1(t_0, y_1)$ holds with $t_0 \neq a$), then (Good) holds by (1). Suppose $t_0 = a$ and $W_1(a, y_1)$ holds. By (A3), $y_1 \neq a$; by step (1) of every round, $W_1(a, u') = \mathrm{false}$ for all $u' \in \bigcup_{m=1}^r U'_m$. Hence $y_1 \in V_k$ for some $k \ge 1$, so $y_1 \in B_1^{(k)}$. By ($\star$), either $E_1(f(y_1), f(z_1))$ holds (giving (Good)), or $z_1 \in U'_m$ for some $m > k \ge 1$, i.e., $m \ge 2$ (giving (Delayed)).

   *Inductive step ($j - 1 \to j$, $2 \le j \le r$):* Assume $A_j = (A_{j-1} \wedge W_j(z_{j-1}, y_j)) \vee E_j(y_j, z_j)$ holds. If $E_j(y_j, z_j)$ holds, then $E_j(f(y_j), f(z_j))$ holds by (1), giving (Good). Otherwise $A_{j-1}$ and $W_j(z_{j-1}, y_j)$ both hold. Apply the inductive hypothesis to $A_{j-1}$:
   - If $A_{j-1}(f(t_0), \dots, f(z_{j-1}))$ holds, then since $W_j(f(z_{j-1}), f(y_j))$ holds by (1), we obtain (Good).
   - Otherwise $z_{j-1} \in U'_m$ for some $m \ge j$. By ($\star\star$) applied to $W_j(z_{j-1}, y_j)$, we have $y_j \in B_j^{(k)}$ for some $k \ge m \ge j$. By ($\star$), either $E_j(f(y_j), f(z_j))$ holds (giving (Good)), or $z_j \in U'_{m'}$ for some $m' > k \ge j$, i.e., $m' \ge j + 1$ (giving (Delayed)).

   Setting $j = r$: since there are only $r$ rounds, no set $U'_m$ with $m \ge r + 1$ exists, so **(Delayed) is impossible**. Hence $A_r(t_0, \dots, z_r) \implies A_r(f(t_0), \dots, f(z_r))$, and since $f$ preserves $G$, **$f$ preserves $R_r = A_r \wedge G$** on all of $D_{2r}^{2r+2}$.

Since $\mathfrak{A}_r \models \theta^*(a, \bar{u}_1', \bar{v}_1, \dots, \bar{u}_r', \bar{v}_r)$ and $f$ preserves every conjunct of $\theta^*$ while mapping $(a, \bar{u}_1', \bar{v}_1, \dots, \bar{u}_r', \bar{v}_r) \mapsto (b, \bar{u}_1, \bar{v}_1', \dots, \bar{u}_r, \bar{v}_r')$, we conclude $\mathfrak{A}_r \models \theta^*(b, \bar{u}_1, \bar{v}_1', \dots, \bar{u}_r, \bar{v}_r')$. Because $\bar{u}_1, \dots, \bar{u}_r$ were arbitrary and each $\bar{v}_k'$ depended only on $\bar{u}_1, \dots, \bar{u}_k$, this proves $\mathfrak{A}_r \models \chi(b)$, contradicting $\chi(\mathfrak{A}_r) = P$. $\blacksquare$

---

## 5. Exact Mechanical Verification and Novelty Notes

- **Verification:** `notes/attack-2-verify.py` (100% exact integer/Boolean/set arithmetic, zero floats, runs under `.venv/bin/python -B -W error -u`) mechanically verifies:
  1. Fraïssé axioms (HP, JEP, free AP) of $\mathcal{K}_r$ for $r = 1, 2, 3$;
  2. Exhaustive verification of Lemma 2 across **all 79** nonempty variable-equality/$\bar{u}$-membership patterns of $R_1$ ($r = 1$) and **all 2,227** patterns of $R_2$ ($r = 2$);
  3. Full adversarial simulation of the $r$-round game for $r = 1, 2, 3$ (checking validity of $D_{2k-1}, D'_{2k} \in \mathcal{K}_r$, properties ($\star$) and ($\star\star$), and exhaustive preservation of $U, G, E_1..E_r, W_2..W_r$, all $A_r^{(j)} \wedge G$, and $R_r$ on all tuples of $D_{2r}$);
  4. Exact verification of Proposition 3's witness/refutation extensions for $r = 1, 2, 3$.
- **Novelty & Primary-Source Check:** VoR PDF `lmcs1009.pdf` (`c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`, 23 pp.) read in full; prior `notes/novelty-scout-1.md` and `notes/scout-1-attack.md` plus fresh GitHub/arXiv/web searches (`"periomorphism" "positive Horn"`, `"periomorphism" "Pi_t"`, `"An Algebraic Preservation Theorem for" "Quantified Constraint Satisfaction"`) turned up no prior resolution in 2013–2026.
