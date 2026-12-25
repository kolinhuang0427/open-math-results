# Counterexample to Finitary-Polymorphism Preservation for Saturated EPC Model-Complete Cores

This document answers the Section 6 open question stated in [TARGET.md](TARGET.md) (Bodirsky, Hils, and Martin, *LMCS* **8**(3:13):1–30, 2012, p. 29) in the **negative** (**NO**), in pure **ZFC** (without assuming the Continuum Hypothesis), already over a **finite** relational signature of seven relations. Finite-window checks of all combinatorial mechanisms — axioms, finitary pigeonhole witnesses, the 4-case injective product homomorphism on all seven relations, Robinson's Test embeddings, the $\mathrm{Th}_{\forall^-}$-epc quotient-embedding construction, and the countable-signature counterpart — are executed by exact pure-integer computation in [verify.py](verify.py).

---

## 1. Main Theorem

**Theorem 1.** *Over the finite relational signature $\tau = \{A, \overline{A}, E, \overline{E}, R, \overline{R}, N\}$ (two unary symbols $A, \overline{A}$ and five binary symbols $E, \overline{E}, R, \overline{R}, N$), there exists in ZFC a relational $\tau$-structure $\mathfrak{M}_{2^\omega}$ of cardinality $2^\omega = (2^\omega)^\omega$ such that:*

1. *$\mathfrak{M}_{2^\omega}$ is **saturated** (i.e., $2^\omega$-saturated), hence $\omega$-saturated and possessing the **homomorphism lifting property** (satisfying all hypotheses of Theorem 3.5);*
2. *$\mathrm{Th}(\mathfrak{M}_{2^\omega})$ is a **model-complete core theory**;*
3. *$\mathfrak{M}_{2^\omega}$ is **existential-positively closed (epc)** for $\mathrm{Th}(\mathfrak{M}_{2^\omega})$, for $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$, and for $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$ (and in particular is a model-complete core);*
4. *there is a first-order definable unary relation $P \in \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{fo}}$ that is preserved by **all finitary polymorphisms** of $\mathfrak{M}_{2^\omega}$, yet is **not pp-definable** in $\mathfrak{M}_{2^\omega}$ (and indeed fails to be preserved by an explicit injective $\omega$-polymorphism $F : \mathfrak{M}_{2^\omega}^\omega \to \mathfrak{M}_{2^\omega}$).*

*Consequently, Theorem 3.5 cannot be strengthened from $\omega$-polymorphisms to finitary polymorphisms, even when $\mathfrak{A}$ has a finite relational signature, is saturated of cardinality $2^\omega$, is epc (in any of the paper's senses), and has a model-complete core theory.*

---

## 2. Construction of $\mathfrak{M}_\kappa$ and the First-Order Theory $T_0$

### 2.1 Component Types and the Model $\mathfrak{M}_\kappa$

Define the following countably many isomorphism types of directed chain components over $\{A, E, R\}$:

- **$\omega_0$:** domain $\omega = \{0, 1, 2, \dots\}$, $A = \{0\}$, $E = \{(t, t + 1) : t \in \omega\}$, $R = \emptyset$.
- **$\omega_j$ (for each integer $j \ge 1$):** domain $\omega$, $A = \{0\}$, $E = \{(t, t + 1) : t \in \omega\}$, $R = \{(t, t + 1) : t \in \omega,\ t \neq j - 1\}$ (every $E$-edge is in $R$ *except* the $j$-th edge $(j - 1, j)$).
- **$\omega_\infty$:** domain $\omega$, $A = \{0\}$, $E = \{(t, t + 1) : t \in \omega\}$, $R = E$.
- **$\mathbb{Z}_0$:** domain $\mathbb{Z}$, $A = \emptyset$, $E = \{(t, t + 1) : t \in \mathbb{Z}\}$, $R = \emptyset$.
- **$\mathbb{Z}_1$:** domain $\mathbb{Z}$, $A = \emptyset$, $E = \{(t, t + 1) : t \in \mathbb{Z}\}$, $R = \{(t, t + 1) : t \in \mathbb{Z},\ t \neq 0\}$ (every $E$-edge is in $R$ *except* $(0, 1)$).
- **$\mathbb{Z}_\infty$:** domain $\mathbb{Z}$, $A = \emptyset$, $E = \{(t, t + 1) : t \in \mathbb{Z}\}$, $R = E$.

Denote the set of these countably many component types by
$$\mathcal{T} := \{\omega_0, \omega_\infty, \mathbb{Z}_0, \mathbb{Z}_1, \mathbb{Z}_\infty\} \cup \{\omega_j : j \ge 1\}.$$

For any infinite cardinal $\kappa$, define the $\tau$-structure $\mathfrak{M}_\kappa$ as follows:

- Its domain $M_\kappa$ is the disjoint union of $\kappa$ pairwise disjoint copies of each component type $\tau_{\mathrm{c}} \in \mathcal{T}$. Thus $|M_\kappa| = \aleph_0 \cdot \aleph_0 \cdot \kappa = \kappa$.
- $A^{\mathfrak{M}_\kappa}$, $E^{\mathfrak{M}_\kappa}$, and $R^{\mathfrak{M}_\kappa}$ are the disjoint unions of the corresponding relations on the individual components.
- The remaining four relations are the exact complements and inequality on the full domain $M_\kappa$:
  $$\overline{A}^{\mathfrak{M}_\kappa} := M_\kappa \setminus A^{\mathfrak{M}_\kappa}, \qquad \overline{E}^{\mathfrak{M}_\kappa} := M_\kappa^2 \setminus E^{\mathfrak{M}_\kappa}, \qquad \overline{R}^{\mathfrak{M}_\kappa} := M_\kappa^2 \setminus R^{\mathfrak{M}_\kappa}, \qquad N^{\mathfrak{M}_\kappa} := \{(x, y) \in M_\kappa^2 : x \neq y\}.$$

In particular, for $\kappa = 2^\omega$, we have $|M_{2^\omega}| = 2^\omega = (2^\omega)^\omega$. Notice that in $\mathfrak{M}_\kappa$, every element $x$ has a unique $E$-successor, denoted $s(x)$; elements of $A^{\mathfrak{M}_\kappa}$ (the roots of $\omega$-components) have no $E$-predecessor; and every element $y \in \overline{A}^{\mathfrak{M}_\kappa}$ has a unique $E$-predecessor, denoted $p(y)$.

### 2.2 Explicit First-Order Axiomatization $T_0$

Let $T_0$ be the first-order $\tau$-theory consisting of the following five axiom groups:

- **(A1) Complement and inclusion axioms:**
  $$\forall x\,\bigl(A(x) \leftrightarrow \neg \overline{A}(x)\bigr), \qquad \forall x, y\,\bigl(N(x, y) \leftrightarrow x \neq y\bigr),$$
  $$\forall x, y\,\bigl(E(x, y) \leftrightarrow \neg \overline{E}(x, y)\bigr), \qquad \forall x, y\,\bigl(R(x, y) \leftrightarrow \neg \overline{R}(x, y)\bigr), \qquad \forall x, y\,\bigl(R(x, y) \to E(x, y)\bigr).$$
- **(A2) Functional successor/predecessor axioms:**
  $$\forall x\,\exists! y\,E(x, y), \qquad \forall x, y\,\bigl(E(x, y) \to \overline{A}(y)\bigr), \qquad \forall y\,\bigl(\overline{A}(y) \to \exists! x\,E(x, y)\bigr).$$
- **(A3) Acyclicity scheme:** For every integer $k \ge 1$,
  $$\forall x_0, \dots, x_{k-1}\,\neg\Bigl(\bigwedge_{i=0}^{k-1} E(x_i, x_{i+1 \bmod k})\Bigr).$$
- **(A4) At-most-one-missing-or-all-missing $R$-edge scheme:** For every integer $L \ge 3$, every $0 \le p < q < L$, and every $r \in \{0, \dots, L - 1\} \setminus \{p, q\}$,
  $$\forall x_0, \dots, x_L\,\neg\Bigl(\bigwedge_{t=0}^{L-1} E(x_t, x_{t+1}) \wedge \overline{R}(x_p, x_{p+1}) \wedge \overline{R}(x_q, x_{q+1}) \wedge R(x_r, x_{r+1})\Bigr).$$
- **(A5) Infinity axioms for isolated $\omega$-component types:**
  - For every $m \ge 1$, there exist at least $m$ pairwise distinct elements satisfying
    $$\psi_0(x) := A(x) \wedge \exists y, z\,\bigl(E(x, y) \wedge E(y, z) \wedge \overline{R}(x, y) \wedge \overline{R}(y, z)\bigr).$$
  - For every $j \ge 1$ and every $m \ge 1$, there exist at least $m$ pairwise distinct elements satisfying
    $$\psi_j(x) := A(x) \wedge \exists y_1, \dots, y_{j+1}\,\Bigl(E(x, y_1) \wedge \bigwedge_{t=1}^{j} E(y_t, y_{t+1}) \wedge \overline{R}(y_{j-1}, y_j) \wedge R(y_j, y_{j+1})\Bigr)$$
    (with $y_0 := x$).

**Observation.** Clearly $\mathfrak{M}_\kappa \models T_0$ for every infinite cardinal $\kappa$. Conversely, in any model $\mathfrak{B} \models T_0$:
1. By (A2)–(A3), every connected component of the directed $E$-graph of $\mathfrak{B}$ is either an $\omega$-chain starting at a unique element of $A^{\mathfrak{B}}$ or a $\mathbb{Z}$-chain contained in $\overline{A}^{\mathfrak{B}}$.
2. By (A1) and (A4), if a connected component contains two distinct $E$-edges in $\overline{R}^{\mathfrak{B}}$, then no $E$-edge on that component can lie in $R^{\mathfrak{B}}$ (so every $E$-edge on that component lies in $\overline{R}^{\mathfrak{B}}$). Hence every connected component of $\mathfrak{B}$ is isomorphic to a member of $\mathcal{T}$.
3. By (A4) and (A5), $\psi_0(x)$ holds iff $x$ is the root of an $\omega_0$-component, and $\psi_j(x)$ ($j \ge 1$) holds iff $x$ is the root of an $\omega_j$-component; thus $\mathfrak{B}$ contains infinitely many copies of $\omega_0$ and infinitely many copies of $\omega_j$ for every $j \ge 1$.

---

## 3. Model-Theoretic Properties of $T_0$ and $\mathfrak{M}_{2^\omega}$

### 3.1 $T_0$ Is a Complete Model-Complete Core Theory

**Lemma 1.** *$T_0$ is a complete, model-complete core theory. In particular, $T_0$ axiomatizes $\mathrm{Th}(\mathfrak{M}_{2^\omega})$, and every model of $T_0$ (including $\mathfrak{M}_{2^\omega}$) is epc for $\mathrm{Th}(\mathfrak{M}_{2^\omega})$ and for $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$.*

*Proof.*
**Core theory:** Let $h : \mathfrak{B}_1 \to \mathfrak{B}_2$ be any homomorphism between models of $T_0$. By (A1), every negated atomic formula is equivalent modulo $T_0$ to a positive atomic formula ($\neg(x = y) \equiv N(x, y)$, $\neg N \equiv =$, $\neg A \equiv \overline{A}$, $\neg \overline{A} \equiv A$, $\neg E \equiv \overline{E}$, $\neg \overline{E} \equiv E$, $\neg R \equiv \overline{R}$, $\neg \overline{R} \equiv R$). Since $h$ preserves all positive atomic formulas, $h$ preserves all negated atomic formulas as well, so $h$ is an embedding. Thus $T_0$ is a core theory.

**Model-completeness:** We apply Robinson's model-completeness test (Hodges, *Model Theory*, Theorem 8.3.1): it suffices to show that whenever $\mathfrak{B}_1 \subseteq \mathfrak{B}_2$ are models of $T_0$, $\bar{a} = (a_1, \dots, a_k) \in B_1^k$, and $\theta(\bar{x}, \bar{y})$ is a finite conjunction of atomic and negated atomic $\tau$-formulas with $\mathfrak{B}_2 \models \theta(\bar{a}, \bar{b})$ for some $\bar{b} = (b_1, \dots, b_r) \in B_2^r$, there exists $\bar{c} \in B_1^r$ with $\mathfrak{B}_1 \models \theta(\bar{a}, \bar{c})$.

Because both $\mathfrak{B}_1$ and $\mathfrak{B}_2$ satisfy (A2), every element $u \in B_1$ already has its unique $E$-successor $s(u)$ in $B_1$; if $u \in \overline{A}^{\mathfrak{B}_1}$, it already has its unique $E$-predecessor $p(u)$ in $B_1$; and if $u \in A^{\mathfrak{B}_1}$, it has no $E$-predecessor in $\mathfrak{B}_2$. Hence $B_1$ is closed under $E$-connected components inside $\mathfrak{B}_2$, so $\mathfrak{B}_1$ is a union of connected components of $\mathfrak{B}_2$.

Partition the witness elements $\{b_1, \dots, b_r\}$ by the connected components of the $E$-graph of $\mathfrak{B}_2$:

- **Components meeting $\{a_1, \dots, a_k\}$:** Any $b_s$ lying in the same connected component of $\mathfrak{B}_2$ as some $a_i$ already belongs to $B_1$. Set $c_s := b_s \in B_1$.
- **Fresh components $K_1, \dots, K_q$ disjoint from $\{a_1, \dots, a_k\}$:** For each $\ell \in \{1, \dots, q\}$, let $S_\ell := K_\ell \cap \{b_1, \dots, b_r\}$ (a nonempty finite subset of $K_\ell$). Identify the vertices of $K_\ell$ with $\omega$ (if $K_\ell$ is an $\omega$-component) or $\mathbb{Z}$ (if $K_\ell$ is a $\mathbb{Z}$-component, with $(0, 1)$ the unique $\overline{R}$-edge when $K_\ell \cong \mathbb{Z}_1$). We embed the finite induced substructure $S_\ell$ isomorphically into a fresh connected component $K'_\ell$ of $\mathfrak{B}_1$ (chosen disjoint from all components meeting $\{a_1, \dots, a_k\}$ and all previously chosen $K'_{\ell'}$; this is always possible because $\mathfrak{B}_1$ has infinitely many copies of $\omega_0$ and of every $\omega_j$, $j \ge 1$):
  1. If $K_\ell \cong \omega_0$: pick a fresh $\omega_0$-component $K'_\ell \subseteq \mathfrak{B}_1$ and map $t \mapsto t$.
  2. If $K_\ell \cong \omega_j$ ($j \ge 1$): pick a fresh $\omega_j$-component $K'_\ell \subseteq \mathfrak{B}_1$ and map $t \mapsto t$.
  3. If $K_\ell \cong \omega_\infty$: let $D := \max(S_\ell)$ and pick a fresh $\omega_j$-component $K'_\ell \subseteq \mathfrak{B}_1$ with $j := D + 2$. Map $t \mapsto t$. For all $t \in S_\ell$, $t = 0$ iff $t \in A$, and for every pair $(t, t+1) \in S_\ell^2$ we have $t < D < j - 1$, so $(t, t+1) \in R^{K'_\ell}$.
  4. If $K_\ell \cong \mathbb{Z}_0$: let $M := 1 - \min(S_\ell)$, pick a fresh $\omega_0$-component $K'_\ell \subseteq \mathfrak{B}_1$, and map $t \mapsto t + M$. Every image lies in $\omega \setminus \{0\} = \overline{A}^{K'_\ell}$, $E$ is preserved and reflected, and $R$ is empty on both.
  5. If $K_\ell \cong \mathbb{Z}_\infty$: let $M := 1 - \min(S_\ell)$ and $j := \max(S_\ell) + M + 2$. Pick a fresh $\omega_j$-component $K'_\ell \subseteq \mathfrak{B}_1$ and map $t \mapsto t + M$. Every image lies in $[1, j - 2] \subseteq \overline{A}^{K'_\ell}$, and every $E$-edge between elements of $S_\ell + M$ has first coordinate $\le j - 3 < j - 1$, hence lies in $R^{K'_\ell}$.
  6. If $K_\ell \cong \mathbb{Z}_1$ (missing $R$-edge $(0, 1)$): let $M := 1 - \min(S_\ell)$.
     - If $\min(S_\ell) \le 0$, set $j := M + 1 \ge 2$, pick a fresh $\omega_j$-component $K'_\ell \subseteq \mathfrak{B}_1$, and map $t \mapsto t + M$. Every image lies in $\omega \setminus \{0\} = \overline{A}^{K'_\ell}$, and for $(t, t+1) \in S_\ell^2$, $(t + M, t + M + 1) = (j - 1, j) = (M, M + 1)$ iff $t = 0$, matching $R^{\mathbb{Z}_1}$ exactly.
     - If $\min(S_\ell) > 0$, then $(0, 1) \notin S_\ell^2$, so every $E$-edge in $S_\ell^2$ belongs to $R^{\mathbb{Z}_1}$; set $j := \max(S_\ell) + M + 2$, pick a fresh $\omega_j$-component $K'_\ell \subseteq \mathfrak{B}_1$, and map $t \mapsto t + M$, again matching all relations on $S_\ell$ identically.

Since all cross-component pairs in both $\mathfrak{B}_2$ and $\mathfrak{B}_1$ fail $=, E, R$ and satisfy $N, \overline{E}, \overline{R}$, the resulting map $(\bar{a}, \bar{b}) \mapsto (\bar{a}, \bar{c})$ is a partial isomorphism. Thus $\mathfrak{B}_1 \models \theta(\bar{a}, \bar{c})$, proving that $T_0$ is model-complete.

**Completeness and epc:** Let $\mathfrak{M}_{\mathrm{prime}}$ be the countable model of $T_0$ consisting of $\aleph_0$ copies of $\omega_0$ and $\aleph_0$ copies of $\omega_j$ for each $j \ge 1$ (and no $\omega_\infty, \mathbb{Z}_0, \mathbb{Z}_1, \mathbb{Z}_\infty$ components). By Observation (3), $\mathfrak{M}_{\mathrm{prime}}$ embeds into every model of $T_0$. Since $T_0$ is model-complete, every such embedding is elementary, so every model of $T_0$ is elementarily equivalent to $\mathfrak{M}_{\mathrm{prime}}$. Hence $T_0$ is complete and axiomatizes $\mathrm{Th}(\mathfrak{M}_{2^\omega})$. By Theorem 4.15 (p. 17 of the paper), every model of $T_0$ is epc for $T_0 = \mathrm{Th}(\mathfrak{M}_{2^\omega})$, and by Proposition 4.17 (p. 18), $T_0$ is equivalent to $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$, so $\mathfrak{M}_{2^\omega}$ is also epc for $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$. $\square$

---

### 3.2 Saturation and Homomorphism Lifting in Pure ZFC

**Lemma 2.** *For every infinite cardinal $\kappa$, the structure $\mathfrak{M}_\kappa$ is saturated (i.e., $\kappa$-saturated). In particular, $\mathfrak{M}_{2^\omega}$ is saturated of cardinality $2^\omega = (2^\omega)^\omega$, is $\omega$-saturated, and has the homomorphism lifting property.*

*Proof.* Let $B \subseteq M_\kappa$ have cardinality $|B| < \kappa$, and let $q(x)$ be any complete $1$-type over $B$ in $\mathrm{Th}(\mathfrak{M}_\kappa, B)$. Choose an elementary extension $\mathfrak{N} \succ \mathfrak{M}_\kappa$ realizing $q(x)$ by an element $d \in N$.

Let $\mathcal{C}(B)$ be the union of all $E$-connected components of $\mathfrak{M}_\kappa$ that intersect $B$. Since each element of $B$ lies in a single connected component of $\mathfrak{M}_\kappa$, at most $|B| < \kappa$ connected components of $\mathfrak{M}_\kappa$ belong to $\mathcal{C}(B)$, and $\mathcal{C}(B)$ is a union of connected components of $\mathfrak{N}$ (as in Lemma 1, $\mathfrak{M}_\kappa$ is closed under $s$ and $p$ inside $\mathfrak{N}$).

- **Case 1 ($d \in \mathcal{C}(B)$):** Then $d \in M_\kappa$, and since $\mathfrak{M}_\kappa \prec \mathfrak{N}$, the element $d$ already realizes $q(x)$ in $\mathfrak{M}_\kappa$.
- **Case 2 ($d \notin \mathcal{C}(B)$):** Let $K$ be the $E$-connected component of $d$ in $\mathfrak{N}$; then $K$ is disjoint from $\mathcal{C}(B)$ and has some isomorphism type $\tau_{\mathrm{c}} \in \mathcal{T}$. Because $\mathfrak{M}_\kappa$ contains $\kappa$ pairwise disjoint copies of $\tau_{\mathrm{c}}$ and fewer than $\kappa$ of them intersect $B$, there exists a component $K' \subseteq M_\kappa \setminus \mathcal{C}(B)$ of the exact same type $\tau_{\mathrm{c}}$ (possibly $K' = K$ if $K \subseteq M_\kappa$). Pick an isomorphism $\iota : K \xrightarrow{\sim} K'$ and let $d' := \iota(d) \in K' \subseteq M_\kappa$.
  Define a bijection $\sigma : N \to N$ by
  $$\sigma(u) := \begin{cases} \iota(u) & \text{if } u \in K,\\ \iota^{-1}(u) & \text{if } u \in K',\\ u & \text{if } u \notin K \cup K' \end{cases}$$
  (or $\sigma = \mathrm{id}_N$ if $K = K'$). Because $K$ and $K'$ are connected components of $\mathfrak{N}$ disjoint from $\mathcal{C}(B) \supseteq B$, $\sigma$ is an automorphism of $\mathfrak{N}$ fixing $B$ pointwise with $\sigma(d) = d'$. Therefore $\mathrm{tp}^{\mathfrak{M}_\kappa}(d' / B) = \mathrm{tp}^{\mathfrak{N}}(d' / B) = \mathrm{tp}^{\mathfrak{N}}(d / B) = q(x)$, so $d' \in M_\kappa$ realizes $q(x)$.

Thus $\mathfrak{M}_\kappa$ is $\kappa$-saturated. Taking $\kappa = 2^\omega$, since $(2^\omega)^\omega = 2^\omega$, Lemma 3.2 (p. 7 of the paper) yields that $\mathfrak{M}_{2^\omega}$ is $\omega$-saturated and has the homomorphism lifting property. $\square$

---

### 3.3 $\mathfrak{M}_{2^\omega}$ Is Also EPC for $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$

In case "epc" in Section 6 is read in the stronger sense of Proposition 4.7 (p. 14, epc for $\mathrm{Th}_{\forall^-}(\mathfrak{A})$), we verify that $\mathfrak{M}_{2^\omega}$ satisfies this condition as well.

**Lemma 3.** *$\mathfrak{M}_{2^\omega}$ is existential-positively closed for $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$.*

*Proof.* Let $\mathfrak{B} \models \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$, let $h : \mathfrak{M}_{2^\omega} \to \mathfrak{B}$ be a homomorphism, let $\bar{a} = (a_1, \dots, a_k) \in M_{2^\omega}^k$, and let $\phi(\bar{x})$ be an existential-positive $\tau$-formula such that $\mathfrak{B} \models \phi(h(\bar{a}))$. Putting the quantifier-free matrix of $\phi$ into disjunctive normal form, some primitive positive disjunct $\exists y_1 \dots y_r\,\theta(\bar{x}, \bar{y})$ holds on $h(\bar{a})$ in $\mathfrak{B}$, witnessed by $\bar{b} = (b_1, \dots, b_r) \in B^r$. Here $\theta$ is a finite conjunction of positive atomic $\tau$-formulas (including equalities). We construct $\bar{c} \in M_{2^\omega}^r$ with $\mathfrak{M}_{2^\omega} \models \theta(\bar{a}, \bar{c})$.

Let $W := \{x_1, \dots, x_k, y_1, \dots, y_r\}$ with valuation $\beta(x_i) := h(a_i)$ and $\beta(y_s) := b_s$. Define an auxiliary finite graph $H_\theta$ on $W$ with:
- undirected weight-$0$ edges $\{u, v\}$ whenever $(u = v)$ occurs in $\theta$ or $\beta(u) = \beta(v)$;
- directed weight-$+1$ edges $u \to v$ (with reverse weight $-1$) whenever $E(u, v)$ or $R(u, v)$ occurs in $\theta$.

For any undirected walk $\pi$ in $H_\theta$, let $\Delta(\pi) \in \mathbb{Z}$ denote the sum of its signed edge weights. We claim that any two walks in $H_\theta$ between the same endpoints $u, v$ have the same $\Delta$-weight. Indeed, otherwise $H_\theta$ contains a closed walk $\gamma$ with $\Delta(\gamma) \neq 0$; the finite conjunction $\sigma_\gamma$ of all $E$-, $R$-, and $=$-atoms along $\gamma$ (using $u = v$ for every weight-$0$ edge $\{u, v\}$, valid under $\beta$ whether present in $\theta$ or induced by $\beta(u) = \beta(v)$, or equivalently identifying variables with equal $\beta$-value), existentially quantified, holds in $\mathfrak{B}$ (via $\beta$), yet fails in $\mathfrak{M}_{2^\omega}$ (where every $E$- or $R$-edge increments component index by $+1$), so $\neg\sigma_\gamma \in \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$, contradicting $\mathfrak{B} \models \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$.

Thus each connected component $K$ of $H_\theta$ carries a well-defined relative offset function $\Delta(u, v) \in \mathbb{Z}$ for all $u, v \in K$. We define $\gamma : W \to M_{2^\omega}$ component by component:

1. **Type I ($K$ contains at least one parameter $x_i$):**
   Fix $x_i \in K$ and set $\gamma(w) := s^{\Delta(x_i, w)}(a_i)$ for every $w \in K$.
   - *Existence in $M_{2^\omega}$:* If $a_i$ sits at offset $d_i \ge 0$ in an $\omega$-component with root $r_i \in A^{\mathfrak{M}_{2^\omega}}$, we must have $\Delta(x_i, w) \ge -d_i$: otherwise, combining the $d_i$ $E$-edges $h(r_i) \to \dots \to h(a_i)$ in $\mathfrak{B}$ with the walk from $x_i$ to $w$ yields a finite positive configuration in $\mathfrak{B}$ containing an $A$-vertex and an undirected $E/R$-walk of strictly negative net displacement from it, which is impossible in $\mathfrak{M}_{2^\omega}$, contradicting $\mathfrak{B} \models \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$.
   - *Agreement on all parameters $x_j \in K$:* If $x_j \in K$ and $a_j \neq s^{\Delta(x_i, x_j)}(a_i)$, then $N(a_j, s^{\Delta(x_i, x_j)}(a_i))$ holds in $\mathfrak{M}_{2^\omega}$ and hence $N(h(a_j), h(s^{\Delta(x_i, x_j)}(a_i)))$ holds in $\mathfrak{B}$. Combining the $E$-path in $\mathfrak{M}_{2^\omega}$ (mapped by $h$) between $a_i$ and $s^{\Delta(x_i, x_j)}(a_i)$ with the walk in $H_\theta$ between $x_i$ and $x_j$ produces an undirected $E/R$-walk in $\mathfrak{B}$ of net displacement $0$ between two $N$-related elements, impossible in $\mathfrak{M}_{2^\omega}$ and hence ruled out by $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$. Thus $\gamma(x_j) = a_j$ for all $x_j \in K$.

2. **Type II ($K$ is disjoint from $\{x_1, \dots, x_k\}$):**
   Fix $w_0 \in K$, let $t_{\min} := \min_{w \in K} \Delta(w_0, w)$, and set $\delta(w) := \Delta(w_0, w) - t_{\min} \ge 0$.
   - If some $w \in K$ satisfies $A(w)$ in $\theta$, then $\delta(w) = 0$ (otherwise $H_\theta$ yields a walk of negative displacement from an $A$-vertex, contradicting $\mathrm{Th}_{\forall^-}$), and no $w' \in K$ with $\delta(w') = 0$ satisfies $\overline{A}(w')$ in $\theta$ (since a walk of displacement $0$ connecting $A$ and $\overline{A}$ is forbidden by $\mathrm{Th}_{\forall^-}$). In this case set $\delta'(w) := \delta(w)$.
   - If no $w \in K$ satisfies $A(w)$ in $\theta$, set $\delta'(w) := \delta(w) + 1 \ge 1$.
   - Let $S_{\overline{R}}(K)$ be the set of indices $t \ge 0$ for which $\theta$ contains $\overline{R}(u, v)$ with $u, v \in K$, $\delta'(u) = t$, and $\delta'(v) = t + 1$.
     - If $|S_{\overline{R}}(K)| \ge 2$: then $\theta$ cannot contain $R(u', v')$ for any $u', v' \in K$ (a finite connected $E/R$-walk containing two $\overline{R}$-edges at distinct $+1$ steps and one $R$-edge is impossible in $\mathfrak{M}_{2^\omega}$, hence ruled out by $\mathrm{Th}_{\forall^-}$). Embed $K$ via $w \mapsto \delta'(w)$ into a **fresh** $\omega_0$-component of $\mathfrak{M}_{2^\omega}$ (disjoint from all $a_i$ and all previously chosen components).
     - If $S_{\overline{R}}(K) = \{t_0\}$: then $\theta$ cannot contain $R(u', v')$ at step $(t_0, t_0 + 1)$ (ruled out by $\mathrm{Th}_{\forall^-}$). Embed $K$ via $w \mapsto \delta'(w)$ into a **fresh** $\omega_{t_0 + 1}$-component of $\mathfrak{M}_{2^\omega}$.
     - If $S_{\overline{R}}(K) = \emptyset$: embed $K$ via $w \mapsto \delta'(w)$ into a **fresh** $\omega_\infty$-component of $\mathfrak{M}_{2^\omega}$.

**Verification that $\mathfrak{M}_{2^\omega} \models \theta(\gamma(W))$:**
- *Within any Type-II component $K$:* By construction of $\delta'$ and the choice of target component ($\omega_0$, $\omega_{t_0+1}$, or $\omega_\infty$), every $A$, $\overline{A}$, $E$, $R$ atom of $\theta$ holds. For any $N(u, v)$ in $\theta$ with $u, v \in K$, $\delta'(u) \neq \delta'(v)$ (displacement $0$ with $N$ is forbidden by $\mathrm{Th}_{\forall^-}$); for any $\overline{E}(u, v)$ in $\theta$, $\delta'(v) \neq \delta'(u) + 1$ (displacement $+1$ with $\overline{E}$ is forbidden by $\mathrm{Th}_{\forall^-}$); for any $\overline{R}(u, v)$ in $\theta$, either $\delta'(v) \neq \delta'(u) + 1$ (so $\overline{R}$ holds automatically) or $\delta'(v) = \delta'(u) + 1$ (so $\delta'(u) \in S_{\overline{R}}(K)$ and $\overline{R}$ holds by the target component choice).
- *Within or between Type-I components:* Suppose a conjunct $\alpha(u, v)$ (or unary $\alpha(u)$) of $\theta$ fails on $(\gamma(u), \gamma(v))$ in $\mathfrak{M}_{2^\omega}$, where $u \in K_1$ (containing $x_i$) and $v \in K_2$ (containing $x_j$; possibly $K_1 = K_2$). By (A1), the complementary positive atom $\overline{\alpha}(\gamma(u), \gamma(v))$ holds in $\mathfrak{M}_{2^\omega}$! Since $\gamma(u) = s^{\Delta(x_i, u)}(a_i)$ and $\gamma(v) = s^{\Delta(x_j, v)}(a_j)$, the finite $E$-chains connecting $a_i$ to $\gamma(u)$ and $a_j$ to $\gamma(v)$ in $\mathfrak{M}_{2^\omega}$ together with $\overline{\alpha}(\gamma(u), \gamma(v))$ are carried by the homomorphism $h$ into $\mathfrak{B}$. Combined with the walks $x_i \leadsto u$ and $x_j \leadsto v$ in $H_\theta$ and $\alpha(\beta(u), \beta(v))$ in $\mathfrak{B}$, they form a finite positive existential configuration holding in $\mathfrak{B}$ that is unsatisfiable in $\mathfrak{M}_{2^\omega}$ (since in $\mathfrak{M}_{2^\omega}$ the endpoint of a walk of fixed displacement from $a_i$ is uniquely determined, forcing $\alpha$ and $\overline{\alpha}$ to hold on the same tuple!). Its negation belongs to $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$, contradicting $\mathfrak{B} \models \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$.
- *Between any Type-II component $K$ and any other component $K' \neq K$:* By definition of $H_\theta$, $\theta$ contains no $=$, $E$, or $R$ atom between $K$ and $K'$; it can only contain $N$, $\overline{E}$, or $\overline{R}$, all of which hold between disjoint components of $\mathfrak{M}_{2^\omega}$.

Setting $c_s := \gamma(y_s)$ gives $\mathfrak{M}_{2^\omega} \models \theta(\bar{a}, \bar{c})$, hence $\mathfrak{M}_{2^\omega} \models \phi(\bar{a})$. $\square$

---

## 4. Separating Finitary Polymorphisms from PP-Definability

Define the first-order $\tau$-formula
$$P(x) := A(x) \wedge \Bigl(\exists y\,R(x, y) \;\vee\; \exists y, z\,\bigl(E(x, y) \wedge R(y, z)\bigr)\Bigr).$$

Let $P^{\mathfrak{M}_{2^\omega}} \subseteq M_{2^\omega}$ be the unary relation it defines in $\mathfrak{M}_{2^\omega}$.

- If $x \in \overline{A}^{\mathfrak{M}_{2^\omega}}$, then $P(x)$ is false.
- If $x$ is the root of an $\omega_0$-component, then neither $(x, s(x))$ nor $(s(x), s^2(x))$ is in $R$, so $P(x)$ is false.
- If $x$ is the root of an $\omega_1$-component, then $(s(x), s^2(x)) \in R$, so $P(x)$ is true (witnessed by $y = s(x), z = s^2(x)$).
- If $x$ is the root of an $\omega_j$-component ($j \ge 2$) or an $\omega_\infty$-component, then $(x, s(x)) \in R$, so $P(x)$ is true (witnessed by $y = s(x)$).

Thus $P^{\mathfrak{M}_{2^\omega}}$ consists of **precisely** the roots of all components of types $\omega_1, \omega_2, \dots, \omega_\infty$.

---

### 4.1 $P$ Is Preserved by All Finitary Polymorphisms

**Lemma 4.** *$P^{\mathfrak{M}_{2^\omega}} \in \mathrm{Inv}(\mathrm{Pol}(\mathfrak{M}_{2^\omega})) \cap \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{fo}}$.*

*Proof.* First note that if $0$-ary polymorphisms are considered, $\mathrm{Pol}^{(0)}(\mathfrak{M}_{2^\omega}) = \emptyset$ because the empty direct product $\mathfrak{M}_{2^\omega}^0$ has a single element satisfying $N(e, e)$ while $\mathfrak{M}_{2^\omega} \models \forall x\,\neg N(x, x)$.

Now let $m \ge 1$, let $f : \mathfrak{M}_{2^\omega}^m \to \mathfrak{M}_{2^\omega}$ be an arbitrary $m$-ary polymorphism, and let $a_1, \dots, a_m \in P^{\mathfrak{M}_{2^\omega}}$. Put $b := f(a_1, \dots, a_m)$.

1. Since $a_i \in A^{\mathfrak{M}_{2^\omega}}$ for every $i \in \{1, \dots, m\}$, we have $(a_1, \dots, a_m) \in A^{\mathfrak{M}_{2^\omega}^m}$, and preservation of $A$ gives $b \in A^{\mathfrak{M}_{2^\omega}}$. Thus $b$ is the root of some $\omega$-component of $\mathfrak{M}_{2^\omega}$.
2. We prove by induction on $t \ge 0$ that $f(s^t(a_1), \dots, s^t(a_m)) = s^t(b)$. The base case $t = 0$ is the definition of $b$. For the inductive step $t \to t + 1$, we have $(s^t(a_i), s^{t+1}(a_i)) \in E^{\mathfrak{M}_{2^\omega}}$ for all $i \in \{1, \dots, m\}$, so preservation of $E$ gives
   $$\bigl(s^t(b),\, f(s^{t+1}(a_1), \dots, s^{t+1}(a_m))\bigr) = \bigl(f(s^t(a_1), \dots, s^t(a_m)),\, f(s^{t+1}(a_1), \dots, s^{t+1}(a_m))\bigr) \in E^{\mathfrak{M}_{2^\omega}}.$$
   Because every element of $\mathfrak{M}_{2^\omega}$ has a unique $E$-successor, $f(s^{t+1}(a_1), \dots, s^{t+1}(a_m)) = s^{t+1}(b)$.
3. For each $i \in \{1, \dots, m\}$, since $a_i \in P^{\mathfrak{M}_{2^\omega}}$ is the root of an $\omega_{j_i}$ ($j_i \ge 1$) or $\omega_\infty$ component, there is **at most one** nonnegative integer $t$ for which $(s^t(a_i), s^{t+1}(a_i)) \notin R^{\mathfrak{M}_{2^\omega}}$ (namely $t = j_i - 1$ for $\omega_{j_i}$, and none for $\omega_\infty$).
4. By the pigeonhole principle, among the $m + 1$ indices $\{0, 1, \dots, m\}$ there exists at least one index $t^*$ such that $(s^{t^*}(a_i), s^{t^*+1}(a_i)) \in R^{\mathfrak{M}_{2^\omega}}$ for **every** $i \in \{1, \dots, m\}$.
5. Because $f$ preserves $R$, step (2) yields
   $$\bigl(s^{t^*}(b),\, s^{t^*+1}(b)\bigr) = \bigl(f(s^{t^*}(a_1), \dots, s^{t^*}(a_m)),\, f(s^{t^*+1}(a_1), \dots, s^{t^*+1}(a_m))\bigr) \in R^{\mathfrak{M}_{2^\omega}}.$$

Hence the $\omega$-component rooted at $b$ contains at least one $R$-edge, so it cannot have type $\omega_0$. Therefore $b$ is the root of an $\omega_j$ ($j \ge 1$) or $\omega_\infty$ component, i.e., $b \in P^{\mathfrak{M}_{2^\omega}}$. $\square$

---

### 4.2 $P$ Is Not PP-Definable (Explicit $\omega$-Polymorphism)

**Lemma 5.** *There exists an injective $\omega$-polymorphism $F : \mathfrak{M}_{2^\omega}^\omega \to \mathfrak{M}_{2^\omega}$ that does not preserve $P^{\mathfrak{M}_{2^\omega}}$. Consequently, $P^{\mathfrak{M}_{2^\omega}} \notin \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{pp}}$.*

*Proof.* Set $\mathfrak{P} := \mathfrak{M}_{2^\omega}^\omega$, with domain $M_{2^\omega}^\omega$ of cardinality $(2^\omega)^\omega = 2^\omega$.

**Structure of the $E^{\mathfrak{P}}$-graph:**
In the direct product $\mathfrak{P}$, two sequences $u = (u_n)_{n<\omega}$ and $v = (v_n)_{n<\omega}$ satisfy $(u, v) \in E^{\mathfrak{P}}$ iff $v_n = s(u_n)$ for all $n < \omega$. Thus:
- every $u \in M_{2^\omega}^\omega$ has a unique $E^{\mathfrak{P}}$-successor $s(u) := (s(u_n))_{n<\omega}$;
- $u$ has an $E^{\mathfrak{P}}$-predecessor iff $u_n \in \overline{A}^{\mathfrak{M}_{2^\omega}}$ for all $n < \omega$ (i.e., $u \in \overline{A}^{\mathfrak{P}}$), in which case its unique $E^{\mathfrak{P}}$-predecessor is $p(u) := (p(u_n))_{n<\omega}$;
- the $E^{\mathfrak{P}}$-graph has no finite cycles (a cycle in coordinate $0$ is impossible in $\mathfrak{M}_{2^\omega}$).

Therefore $M_{2^\omega}^\omega$ partitions into pairwise disjoint $E^{\mathfrak{P}}$-connected components, at most $2^\omega$ in number, each of which is either:
- an **$\omega$-chain** $K = \{s^t(u) : t \in \omega\}$ starting at a unique initial element $u \notin \overline{A}^{\mathfrak{P}}$ (with $s^t(u) \in \overline{A}^{\mathfrak{P}}$ for every $t \ge 1$), or
- a **$\mathbb{Z}$-chain** $K = \{s^t(u) : t \in \mathbb{Z}\}$ (choosing any fixed origin $u \in K$), all of whose elements lie in $\overline{A}^{\mathfrak{P}}$.

**Definition of $F$:**
For each $E^{\mathfrak{P}}$-component $K$ (with index set $I_K = \omega$ or $\mathbb{Z}$ and origin $u \in K$), let $e_t := (s^t(u), s^{t+1}(u))$ for $t \in I_K$, and let
$$S_{\overline{R}}(K) := \{t \in I_K : e_t \in \overline{R}^{\mathfrak{P}}\}, \qquad S_R(K) := \{t \in I_K : e_t \in R^{\mathfrak{P}}\}.$$
Since $\mathfrak{M}_{2^\omega}$ contains $2^\omega$ pairwise disjoint copies of every component type in $\mathcal{T}$ and $\mathfrak{P}$ has at most $2^\omega$ components, we assign to distinct components $K$ pairwise disjoint target components $K' \subseteq \mathfrak{M}_{2^\omega}$ as follows:

- **Case 1 ($|S_{\overline{R}}(K)| \ge 2$):** Pick two distinct indices $t_1, t_2 \in S_{\overline{R}}(K)$. For every coordinate $n < \omega$, the component of $u_n$ in $\mathfrak{M}_{2^\omega}$ has two distinct $\overline{R}$-edges, so by (A4) it must have type $\omega_0$ or $\mathbb{Z}_0$, whence $S_R(K) = \emptyset$. Assign $K$ to a fresh copy of $\omega_0$ (if $I_K = \omega$) or $\mathbb{Z}_0$ (if $I_K = \mathbb{Z}$), setting $F(s^t(u)) := t$.
- **Case 2 ($S_{\overline{R}}(K) = \{t_0\}$):** Note $t_0 \notin S_R(K)$ since $R \cap \overline{R} = \emptyset$.
  - If $I_K = \omega$: assign $K$ to a fresh copy of $\omega_{t_0 + 1}$, setting $F(s^t(u)) := t$ (matching the unique $\overline{R}$-edge $(t_0, t_0 + 1)$ to $e_{t_0}$).
  - If $I_K = \mathbb{Z}$: assign $K$ to a fresh copy of $\mathbb{Z}_1$, setting $F(s^t(u)) := t - t_0$ (matching the unique $\overline{R}$-edge $(0, 1)$ to $e_{t_0}$).
- **Case 3 ($S_{\overline{R}}(K) = \emptyset$ and $S_R(K) \neq \emptyset$):** Assign $K$ to a fresh copy of $\omega_\infty$ (if $I_K = \omega$) or $\mathbb{Z}_\infty$ (if $I_K = \mathbb{Z}$), setting $F(s^t(u)) := t$.
- **Case 4 ($S_{\overline{R}}(K) = \emptyset$ and $S_R(K) = \emptyset$):** Assign $K$ to a fresh copy of $\omega_0$ (if $I_K = \omega$) or $\mathbb{Z}_0$ (if $I_K = \mathbb{Z}$), setting $F(s^t(u)) := t$.

**Verification that $F$ is an injective homomorphism $\mathfrak{P} \to \mathfrak{M}_{2^\omega}$:**
1. *Injectivity and $N$:* Distinct $E^{\mathfrak{P}}$-components map into pairwise disjoint components of $\mathfrak{M}_{2^\omega}$, and on each component $F$ is bijective; hence $F$ is injective. If $(v, w) \in N^{\mathfrak{P}}$, then $v_n \neq w_n$ for all $n < \omega$, so $v \neq w$, hence $F(v) \neq F(w)$, i.e., $(F(v), F(w)) \in N^{\mathfrak{M}_{2^\omega}}$.
2. *$A$:* If $v \in A^{\mathfrak{P}}$, then $v_n \in A^{\mathfrak{M}_{2^\omega}}$ for all $n < \omega$, so $v$ has no $E^{\mathfrak{P}}$-predecessor and is the initial vertex $t = 0$ of an $\omega$-chain $K$, which maps to the root $0 \in A^{\mathfrak{M}_{2^\omega}}$ of an $\omega$-component.
3. *$\overline{A}$:* If $v \in \overline{A}^{\mathfrak{P}}$, then $v$ has an $E^{\mathfrak{P}}$-predecessor $p(v)$, so $v$ lies either in a $\mathbb{Z}$-chain or at index $t \ge 1$ of an $\omega$-chain; in all four cases $F(v) \in \overline{A}^{\mathfrak{M}_{2^\omega}}$.
4. *$E$:* If $(v, w) \in E^{\mathfrak{P}}$, then $w = s(v)$ in the same component $K$, and $F$ satisfies $F(s(v)) = s(F(v))$, so $(F(v), F(w)) \in E^{\mathfrak{M}_{2^\omega}}$.
5. *$\overline{E}$:* If $(v, w) \in \overline{E}^{\mathfrak{P}}$, then $w_n \neq s(v_n)$ for all $n < \omega$, so $w \neq s(v)$ in $\mathfrak{P}$. Because $F$ maps distinct components to disjoint components and maps each component $E$-isomorphically, $F(w) \neq s(F(v))$, whence $(F(v), F(w)) \in \overline{E}^{\mathfrak{M}_{2^\omega}}$.
6. *$R$:* If $(v, w) \in R^{\mathfrak{P}}$, then since $R \subseteq E$, $(v, w) = e_t$ for some component $K$ and index $t \in S_R(K)$. Hence $K$ falls in Case 2 (with $t \neq t_0$) or Case 3, and in both cases $(F(v), F(w)) \in R^{\mathfrak{M}_{2^\omega}}$.
7. *$\overline{R}$:* Let $(v, w) \in \overline{R}^{\mathfrak{P}}$. If $w \neq s(v)$, then as in (5) we have $F(w) \neq s(F(v))$, so $(F(v), F(w)) \notin E^{\mathfrak{M}_{2^\omega}}$, hence $(F(v), F(w)) \notin R^{\mathfrak{M}_{2^\omega}}$, hence $(F(v), F(w)) \in \overline{R}^{\mathfrak{M}_{2^\omega}}$. If $w = s(v)$, then $(v, w) = e_t$ with $t \in S_{\overline{R}}(K)$, so $K$ falls in Case 1 (all $E$-edges map to $\overline{R}$) or Case 2 with $t = t_0$ ($e_{t_0}$ maps to the unique $\overline{R}$-edge of $\omega_{t_0+1}$ or $\mathbb{Z}_1$); in both cases $(F(v), F(w)) \in \overline{R}^{\mathfrak{M}_{2^\omega}}$.

**Refutation of $P$-preservation:**
For each $j \ge 1$, choose the root $v_j$ of a copy of $\omega_j$ in $\mathfrak{M}_{2^\omega}$, and form the sequence
$$w^* := (v_1, v_2, v_3, \dots) \in (P^{\mathfrak{M}_{2^\omega}})^\omega.$$
Since every coordinate $v_j \in A^{\mathfrak{M}_{2^\omega}}$, $w^*$ is the initial vertex ($t = 0$) of an $\omega$-chain component $K^*$ of $\mathfrak{P}$. For every $t \ge 0$:
- coordinate $n = t$ is $v_{t+1}$ (root of $\omega_{t+1}$), whose $t$-th edge $(s^t(v_{t+1}), s^{t+1}(v_{t+1}))$ lies in $\overline{R}^{\mathfrak{M}_{2^\omega}}$, so $e_t \notin R^{\mathfrak{P}}$;
- coordinate $n = t + 1$ is $v_{t+2}$ (root of $\omega_{t+2}$), whose $t$-th edge $(s^t(v_{t+2}), s^{t+1}(v_{t+2}))$ lies in $R^{\mathfrak{M}_{2^\omega}}$, so $e_t \notin \overline{R}^{\mathfrak{P}}$.

Hence $S_{\overline{R}}(K^*) = S_R(K^*) = \emptyset$, placing $K^*$ in **Case 4**. Therefore $F$ maps $K^*$ onto a copy of $\omega_0$, sending $w^*$ to the root $0$ of $\omega_0$, which does **not** belong to $P^{\mathfrak{M}_{2^\omega}}$.

By Lemma 3.4 (p. 9 of the paper), every pp-definable relation is preserved by all $\omega$-polymorphisms; therefore $P^{\mathfrak{M}_{2^\omega}} \notin \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{pp}}$. $\square$

Combining Lemmas 1–5 establishes Theorem 1. $\square$

---

## 5. Remark: Simpler Countable-Signature Counterexample

If a countable relational signature (matching the verbatim statement of Theorem 3.5, p. 9) is allowed, an even shorter counterexample exists over $\tau_{\mathrm{cnt}} = \{N\} \cup \{U_i, V_i : i \ge 1\}$: take $M := C_0 \uplus \biguplus_{k=1}^\infty C_k \uplus C_\infty$ with $|C_0| = |C_k| = |C_\infty| = 2^\omega$, interpret $N$ as $\neq$, $V_k := C_0 \cup C_k$, and $U_k := M \setminus (C_0 \cup C_k)$. This structure has quantifier elimination, is saturated of cardinality $2^\omega$ in ZFC, has a complete model-complete core theory (all negated atoms are positive atoms), and is epc for $\mathrm{Th}$, $\mathrm{Th}_{\forall\exists^+}$, and $\mathrm{Th}_{\forall^-}$. The first-order relation $P(x) := U_1(x) \vee U_2(x)$ (selecting $M \setminus C_0$) is preserved by every finitary polymorphism (pigeonhole over $U_1, \dots, U_{m+1}$), yet fails to be preserved by the injective $\omega$-polymorphism sending tuples with $\ge 2$ satisfied $V_k$'s to $C_0$, unique $V_k$ to $C_k$, no $V_k$ and some $U_i$ to $C_\infty$, and neither $V_k$ nor $U_i$ (such as $(d_1, d_2, \dots)$ with $d_k \in C_k$) to $C_0$. Theorem 1 shows that the same separation persists over a **finite** relational signature of seven relations.

---

## Scope and Non-Claims

- Answers the Section 6 open question (p. 29) of Bodirsky, Hils, and Martin (*LMCS* **8**(3:13):1–30, 2012) negatively (**NO**) in pure ZFC, simultaneously under every strengthening mentioned in the question (epc, epc and saturated, model-complete core theory) and over both finite and countable relational signatures.
- Does **not** contradict Theorem 3.5 (which quantifies over $\omega$-polymorphisms) or Theorem 2.3 (for finite or $\omega$-categorical structures; $\mathfrak{M}_{2^\omega}$ has infinitely many $1$-types and is not $\omega$-categorical).
- Does **not** claim minimality of the seven-relation signature $\tau$ or classify all non-$\omega$-categorical model-complete core theories whose finitary polymorphisms capture pp-definability of fo-definable relations.
- Not external peer review and not formalized in Lean 4.
