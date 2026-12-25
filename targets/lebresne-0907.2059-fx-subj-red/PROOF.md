# Subject Reduction for Full Second-Order $Fx$ (Exact Dichotomy: Literal Figure 4 vs. Repaired `ex-cctx`)

**Target:** Sylvain Lebresne, *"A Type System For Call-By-Name Exceptions"*, *LMCS* **5**(4:1):1–25 (2009), `doi:10.2168/LMCS-5(4:1)2009`, `arXiv:0907.2059`, Section 7, p. 23.

**Main Theorem (Exact Dichotomy for $Fx$).**
Let $Fx_{\mathrm{lit}}$ be the calculus defined by Figures 1–4 (pp. 7–10) as literally printed, and let $Fx_{\mathrm{rep}} := Fx_{\mathrm{lit}} + (\text{`ex-cctx`})$ be obtained by adding Lebresne's intended corruption-congruence rule
$$\frac{A \le B}{A^\Delta \le B^\Delta}\quad(\text{`ex-cctx`})$$
(which makes Theorem 3.11, p. 11, derivable and is semantically valid by Lemma 5.17, pp. 19–20). Then:

1. **Literal $Fx_{\mathrm{lit}}$ — `FALSE` (Part 1 below):** Theorem 3.11 ($A \le B \implies A^\Delta \le B^\Delta$) is **false** in literal Figure 4, and **Subject Reduction fails** in literal Figures 3–4 — both for an open term $w : T_1 \vdash (\lambda y.\, y)\, w : T_2 \succ w$ and for the closed term $\vdash \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N} \succ \lambda w.\, \lambda f.\, f\ w$.
2. **Repaired $Fx_{\mathrm{rep}}$ — `TRUE` (Part 2 below):** For every typing context $\Gamma$, every pair of (open or closed) terms $M, M'$, and every type $A$ of $Fx_{\mathrm{rep}}$,
   $$\Gamma \vdash M : A \;\wedge\; M \succ M' \;\implies\; \Gamma \vdash M' : A.$$

*(Conventions: types and terms are identified up to $\alpha$-equivalence; substitution $T\{\alpha := W\}$ and $M\{x := N\}$ are capture-avoiding; typing contexts $\Gamma$ are finite sets of bindings $x_i : A_i$ with distinct term variables, and writing $\Gamma, x : B$ assumes $x \notin \mathrm{dom}(\Gamma)$ after $\alpha$-renaming bound term variables. The paper writes $A \cup \emptyset$ and $A \cup \{\star\varepsilon\}$ for $A \cup_\star \emptyset$ and $A \cup_\star \{\varepsilon\}$; we use $\cup_\star$ uniformly. Note the minor prose typo in Theorem 3.14(1), p. 12, where "two terms $B$ and $C$" means "two types $B$ and $C$", and on p. 9 where the prose swaps the names `ex-lcor` and `ex-lctx` relative to Figure 4. Note also that Definition 3.2 defines regular values as closed terms; our proof handles both closed and open terms satisfying the grammar of Definition 3.2.)*

The 19 printed subtyping rules of Figure 4 (p. 10; counting each `.=` equality rule in both directions, i.e., 23 directed rules) are:
- System $\mathrm{F}_\eta$: `st-id`, `st-trans`, `st-arrow`, `f-gen`, `f-inst`, `f-distr`.
- Exception rules: `ex-uni`, `ex-corrupt`, `ex-noexc`, `ex-ctx`, `ex-arru`, `ex-fallc`, `ex-fallu`, `ex-lcor`, `ex-lctx`.
- Equality rules (both directions): `eq-uu`, `eq-cc`, `eq-uc`, `eq-arrc`.

For $Fx_{\mathrm{rep}}$ we add the 20th rule `ex-cctx` (24 directed rules total). We write $T_1 \le_{\mathrm{lit}} T_2$ for derivability in literal Figure 4, $T_1 \le T_2$ for derivability in $Fx_{\mathrm{rep}}$, and $T_1 \le_h T_2$ when there is a derivation of $T_1 \le T_2$ of height at most $h \in \mathbb{N}$ (each rule application increases height by $1$ over the maximum height of its premises; axioms have height $0$).

*(Note on Theorem 3.11: On p. 11, Lebresne's proof sketch of Theorem 3.11 states that "corruption commutes with all type constructions", overlooking that Figure 4 only includes one-way `ex-lcor` ($A^\Delta\ \mathrm{list} \le (A\ \mathrm{list})^\Delta$) and uncorrupted `ex-lctx` ($A \le B \implies A\ \mathrm{list} \le B\ \mathrm{list}$), with no congruence rule `ex-cctx` under $(\cdot)^\Delta$. Adding `ex-cctx` restores Theorem 3.11 directly, and Lemma 5.17 (pp. 19–20) already validates `ex-cctx` semantically in the paper's realizability model.)*

---

# Part 1: Refutation of Theorem 3.11 and Subject Reduction in Literal $Fx_{\mathrm{lit}}$

Fix two distinct exception names $\varepsilon_1 \neq \varepsilon_2$ in $\mathcal{E}$, and set
$$T_1 := (\mathbb{N}\ \mathrm{list})^{\{\varepsilon_2\}}, \qquad T_2 := ((\mathbb{N} \cup_\star \{\varepsilon_1\})\ \mathrm{list})^{\{\varepsilon_2\}}.$$

Define the predicate $Q(T, \Gamma_c) \in \{\mathrm{true}, \mathrm{false}\}$ on types $T$ and finite exception sets $\Gamma_c \subseteq \mathcal{E}$ by structural recursion on $T$:
$$Q(\mathbb{N}\ \mathrm{list}, \Gamma_c) := (\varepsilon_2 \in \Gamma_c), \quad Q(T \cup_\star \Delta, \Gamma_c) := Q(T, \Gamma_c), \quad Q(T^\Delta, \Gamma_c) := Q(T, \Gamma_c \cup \Delta), \quad Q(\forall \alpha.\, T, \Gamma_c) := Q(T, \Gamma_c),$$
and $Q(T, \Gamma_c) := \mathrm{false}$ for all other $T$ ($\alpha$, $\mathbb{N}$, $U \to V$, or $A\ \mathrm{list}$ with $A \neq \mathbb{N}$). Clearly $Q$ is monotone in $\Gamma_c$, and if $Q(T, \Gamma_c) = \mathrm{true}$, then the head under $\forall, \cup_\star, (\cdot)^\Delta$ is the closed type $\mathbb{N}\ \mathrm{list}$, so $Q(T\{\alpha := W\}, \Gamma_c) = \mathrm{true}$ for every $\alpha, W$.

**Proposition 1 (Invariant of literal Figure 4).**
For all types $U, V$, if $U \le_{\mathrm{lit}} V$ and $Q(U, \emptyset) = \mathrm{true}$, then $Q(V, \emptyset) = \mathrm{true}$.

*Proof.* Induction on the derivation of $U \le_{\mathrm{lit}} V$, inspecting all 23 directed rules of literal Figure 4:
- `st-id`, `st-trans`: trivial / IH twice.
- `st-arrow`, `f-distr`, `ex-arru`, `eq-arrc` (both ways): $Q(\mathrm{LHS}, \emptyset) = \mathrm{false}$ (vacuous).
- `f-gen`: $Q(U, \emptyset) \implies Q(V, \emptyset) = Q(\forall \alpha.\, V, \emptyset)$.
- `f-inst`: $\forall \alpha.\, T \le_{\mathrm{lit}} T\{\alpha := W\}$; $Q(T, \emptyset) = \mathrm{true} \implies Q(T\{\alpha := W\}, \emptyset) = \mathrm{true}$ as noted above.
- `ex-uni`: $Q(A, \emptyset) = Q(A \cup_\star \Delta, \emptyset)$.
- `ex-corrupt`: $Q(A \cup_\star \Delta, \emptyset) = Q(A, \emptyset) \implies Q(A, \Delta) = Q(A^\Delta, \emptyset)$ by monotonicity of $Q$.
- `ex-noexc`: $Q(A^\emptyset, \emptyset) = Q(A, \emptyset)$.
- `ex-ctx`: $Q(A \cup_\star \Delta, \emptyset) = Q(A, \emptyset) \implies Q(B, \emptyset) = Q(B \cup_\star \Delta, \emptyset)$ by IH.
- `ex-fallc`, `ex-fallu`, `eq-uu` (both ways), `eq-cc` (both ways), `eq-uc` (both ways): exact equality of $Q(\mathrm{LHS}, \emptyset)$ and $Q(\mathrm{RHS}, \emptyset)$.
- `ex-lcor`: $\mathrm{LHS} = A^\Delta\ \mathrm{list}$ with $A^\Delta \neq \mathbb{N}$, so $Q(\mathrm{LHS}, \emptyset) = \mathrm{false}$.
- `ex-lctx`: $\mathrm{LHS} = A\ \mathrm{list}$ with $\Gamma_c = \emptyset$; even when $A = \mathbb{N}$, $\varepsilon_2 \notin \emptyset$, so $Q(\mathrm{LHS}, \emptyset) = \mathrm{false}$. $\square$

**Corollary 1 (Refutation of Theorem 3.11 in literal Figure 4).**
We have $\mathbb{N}\ \mathrm{list} \le_{\mathrm{lit}} (\mathbb{N} \cup_\star \{\varepsilon_1\})\ \mathrm{list}$ (by `ex-uni` and `ex-lctx`), yet $Q(T_1, \emptyset) = \mathrm{true}$ and $Q(T_2, \emptyset) = \mathrm{false}$. By Proposition 1, **$T_1 \not\le_{\mathrm{lit}} T_2$**. $\square$

**Proposition 2 (Open and closed counterexamples to Subject Reduction in literal $Fx_{\mathrm{lit}}$).**
1. *(Open term.)* We have $w : T_1 \vdash_{\mathrm{lit}} (\lambda y.\, y)\, w : T_2$ and $(\lambda y.\, y)\, w \succ w$, yet $w : T_1 \not\vdash_{\mathrm{lit}} w : T_2$.
2. *(Closed term.)* We have $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ and $\lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) \succ \lambda w.\, \lambda f.\, f\ w$, yet $\not\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ w : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$.

*Proof.*
First, note that in $Fx_{\mathrm{lit}}$, $\vdash_{\mathrm{lit}} \lambda y.\, y : \mathbb{N}\ \mathrm{list} \to (\mathbb{N} \cup_\star \{\varepsilon_1\})\ \mathrm{list}$ (by `ax`, `ex-uni`, `ex-lctx`, `subs`, `abs`). Applying `ex-uni` and `ex-corrupt` with $\{\varepsilon_2\}$ and `eq-arrc` yields
$$\vdash_{\mathrm{lit}} \lambda y.\, y : T_1 \to T_2.$$

**(1):** By `ax` and `app`, $w : T_1 \vdash_{\mathrm{lit}} (\lambda y.\, y)\, w : T_2$. Clearly $(\lambda y.\, y)\, w > w$, so $(\lambda y.\, y)\, w \succ w$. Every derivation of $w : T_1 \vdash_{\mathrm{lit}} w : T$ consists solely of `ax` (yielding $T_1$, with $Q(T_1, \emptyset) = \mathrm{true}$), `gen` (preserving $Q$), and `subs` (preserving $Q$ by Proposition 1). Thus $Q(T, \emptyset) = \mathrm{true}$, contradicting $Q(T_2, \emptyset) = \mathrm{false}$.

**(2):** By `ax`, `app`, and `abs`, $w : T_1, f : T_2 \to \mathbb{N} \vdash_{\mathrm{lit}} f\ ((\lambda y.\, y)\, w) : \mathbb{N}$, hence $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$. By Figures 1–2, this reduces in one step to $\lambda w.\, \lambda f.\, f\ w$.

Suppose for contradiction that $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ w : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$. Define three literal-Figure-4 predicates (using no Theorem 3.11) by structural recursion on $T$ for any type environment $\rho$:
- $S^0_\rho(T) := \bigl(\mathrm{TopExc}(\rho(T)) \neq \emptyset\bigr)$ (where $\mathrm{TopExc}$ is defined in Part 2 §2, and Lemma 2(1) holds in literal Figure 4 without `ex-cctx`);
- $S^1_\rho(U \to V) := \bigl((T_2 \to \mathbb{N}) \le_{\mathrm{lit}} \rho(U) \implies S^0_\rho(V)\bigr)$, with $S^1_\rho(\forall \alpha.\, V) := \forall W.\, S^1_{\rho[\alpha \mapsto W]}(V)$, $S^1_\rho(V \cup_\star \Delta) = S^1_\rho(V^\Delta) := (\Delta \neq \emptyset) \lor S^1_\rho(V)$, and $\mathrm{false}$ on $\alpha, \mathbb{N}, S\ \mathrm{list}$;
- $S^2_\rho(U \to V) := \bigl(T_1 \le_{\mathrm{lit}} \rho(U) \implies S^1_\rho(V)\bigr)$, with the same clauses for $\forall, \cup_\star, (\cdot)^\Delta$, and base types;
- $P_{\mathrm{arr}}(\rho, U \to V) := \bigl(Q(\rho(U), \emptyset) \implies \mathrm{TopExc}(\rho(V)) \neq \emptyset\bigr)$, with the same clauses for $\forall, \cup_\star, (\cdot)^\Delta$, and base types.

Direct check of all 23 directed rules of literal Figure 4 (with height-preserving type substitution in $\le_{\mathrm{lit}}$, Lemma 1(1) without `ex-cctx`) shows that $S^0_\rho, S^1_\rho, S^2_\rho, P_{\mathrm{arr}}(\rho, -)$ are all preserved by $\le_{\mathrm{lit}}$! (Specifically:
- `st-arrow`: uses transitivity of $\le_{\mathrm{lit}}$, Lemma 2(1), and Proposition 1;
- `f-inst`: uses the substitution property $F(\rho[\alpha \mapsto \rho(W)], T) \implies F(\rho, T\{\alpha := W\})$, vacuous on base types;
- `f-gen`: immediate since $\alpha \notin \mathrm{FV}(T_1)$;
- `f-distr`: swaps $\forall W$ past the premise, and for $S^1$/$P_{\mathrm{arr}}$ (after $\alpha$-renaming $\alpha$ fresh away from $\mathrm{FV}(\mathrm{rng}(\rho))$) instantiates $W := \alpha$ so that $\mathrm{TopExc}(\rho[\alpha \mapsto \alpha](V)) = \mathrm{TopExc}(\rho(\forall \alpha.\, V))$;
- `ex-uni`, `ex-corrupt`, `ex-noexc`, `ex-ctx`, `ex-fallc`, `ex-fallu`, `eq-uu`, `eq-cc`, `eq-uc`: immediate from the $(\Delta \neq \emptyset)$ disjunct;
- `ex-arru`: if $\Delta \neq \emptyset$, then $\mathrm{TopExc}(\rho(V) \cup_\star \Delta) \neq \emptyset$, making the RHS codomain true; if $\Delta = \emptyset$, both sides coincide;
- `ex-lcor`, `ex-lctx`: both sides are `false`;
- `eq-arrc` (both ways): if $\Delta \neq \emptyset$, LHS is `true` and RHS codomain $V^\Delta$ makes RHS `true`; if $\Delta = \emptyset$, `ex-noexc` and `ex-uni`+`ex-corrupt` give $\rho(U)^\emptyset \mathrel{.=.}_{\mathrm{lit}} \rho(U)$, so the domain premises and codomains match identically.)

Now invert $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ w : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ via Theorem 3.14(1)–(2) (which rely on Figure 3 plus literal Figure 4 rules `st-id`, `st-trans`, `st-arrow`, `f-inst`, `f-gen`, `f-distr`, with zero `ex-cctx`):
1. $\exists \vec{\alpha}, A_1, B_1$ with $\forall \vec{\alpha}.\, (A_1 \to B_1) \le_{\mathrm{lit}} T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ and $w : A_1 \vdash_{\mathrm{lit}} \lambda f.\, f\ w : B_1$.
2. $\exists \vec{\beta} \notin \mathrm{FV}(A_1), A_2, B_2$ with $\forall \vec{\beta}.\, (A_2 \to B_2) \le_{\mathrm{lit}} B_1$ and $w : A_1, f : A_2 \vdash_{\mathrm{lit}} f\ w : B_2$.
3. $\exists C$ with $w : A_1, f : A_2 \vdash_{\mathrm{lit}} f : C \to B_2$ and $w : A_1, f : A_2 \vdash_{\mathrm{lit}} w : C$. By `ax`/`gen`/`subs` inversion, $A_2 \le_{\mathrm{lit}} C \to B_2$ and $A_1 \le_{\mathrm{lit}} C$.

Since $S^2_{\mathrm{id}}(T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N})$ is `false` (as $T_1 \le_{\mathrm{lit}} T_1$, $T_2 \to \mathbb{N} \le_{\mathrm{lit}} T_2 \to \mathbb{N}$, and $\mathrm{TopExc}(\mathbb{N}) = \emptyset$), preservation of $S^2_{\mathrm{id}}$ applied to $\forall \vec{\alpha}.\, (A_1 \to B_1) \le_{\mathrm{lit}} T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ yields types $\vec{W}$ such that, setting $\rho_1 := \mathrm{id}[\vec{\alpha} \mapsto \vec{W}]$, we have $T_1 \le_{\mathrm{lit}} \rho_1(A_1)$ and $\neg S^1_{\rho_1}(B_1)$. Using Lemma 1(1) for $\le_{\mathrm{lit}}$ to $\alpha$-rename $\vec{\beta}$ fresh away from $\vec{\alpha} \cup \mathrm{FV}(A_1) \cup \mathrm{FV}(\vec{W})$ throughout $\vec{\beta}$'s scope (including $A_1 \le_{\mathrm{lit}} C$ and $A_2 \le_{\mathrm{lit}} C \to B_2$, leaving $A_1$ fixed since $\vec{\beta} \notin \mathrm{FV}(A_1)$), apply preservation of $S^1_{\rho_1}$ directly to $\forall \vec{\beta}.\, (A_2 \to B_2) \le_{\mathrm{lit}} B_1$ to obtain types $\vec{V}$ such that, for the simultaneous substitution $\rho_2 := \rho_1[\vec{\beta} \mapsto \vec{V}]$, we have $T_2 \to \mathbb{N} \le_{\mathrm{lit}} \rho_2(A_2)$ and $\mathrm{TopExc}(\rho_2(B_2)) = \emptyset$. (Because $\vec{\beta} \notin \mathrm{FV}(A_1)$ and $\vec{\beta}$ is fresh for $\mathrm{FV}(\vec{W})$, $\rho_2(A_1) = \rho_1(A_1)$.)

Applying the simultaneous substitution $\rho_2$ (iterated Lemma 1(1) for $\le_{\mathrm{lit}}$) to $A_1 \le_{\mathrm{lit}} C$ and $A_2 \le_{\mathrm{lit}} C \to B_2$ yields
$$T_1 \le_{\mathrm{lit}} \rho_2(C) \qquad \text{and} \qquad T_2 \to \mathbb{N} \le_{\mathrm{lit}} \rho_2(C) \to \rho_2(B_2).$$
By Proposition 1, $Q(T_1, \emptyset) = \mathrm{true}$ gives $Q(\rho_2(C), \emptyset) = \mathrm{true}$. On the other hand, $Q(T_2, \emptyset) = \mathrm{false}$ gives $P_{\mathrm{arr}}(\mathrm{id}, T_2 \to \mathbb{N}) = \mathrm{true}$, so preservation of $P_{\mathrm{arr}}$ yields $P_{\mathrm{arr}}(\mathrm{id}, \rho_2(C) \to \rho_2(B_2)) = \mathrm{true}$, forcing $\mathrm{TopExc}(\rho_2(B_2)) \neq \emptyset$ — contradiction! $\square$

---

# Part 2: Proof of Subject Reduction for Repaired $Fx_{\mathrm{rep}} = Fx_{\mathrm{lit}} + (\text{`ex-cctx`})$

For the remainder of the proof, $\le$ denotes subtyping in $Fx_{\mathrm{rep}}$ (all 19 printed rules of Figure 4 plus `ex-cctx`: $\frac{A \le B}{A^\Delta \le B^\Delta}$, i.e., 24 directed rules), and $\vdash$ denotes Figure 3 typing over $\le$. Note that `ex-cctx` directly yields Theorem 3.11 ($A \le B \implies A^\Delta \le B^\Delta$) and is semantically sound in Lebresne's realizability model (Lemma 5.17, pp. 19–20).

## 1. Basic Structural Lemmas on Subtyping and Typing

**Lemma 1 (Stability of $\le$ and $\vdash$ under type substitution, corruption, context subtyping, and term substitution).**
1. *(Height-preserving type substitution in $\le$.)* If $T_1 \le_h T_2$, then for every type variable $\alpha$ and type $W$, $T_1\{\alpha := W\} \le_h T_2\{\alpha := W\}$.
2. *(Type substitution in $\vdash$.)* If $\Gamma \vdash M : A$, then $\Gamma\{\alpha := W\} \vdash M : A\{\alpha := W\}$ (applying $\{\alpha := W\}$ pointwise to the types in $\Gamma$).
3. *(Corruption of typing derivations.)* For every finite $\Delta \subseteq E$, if $\Gamma \vdash M : A$, then $\Gamma^\Delta \vdash M : A^\Delta$ (applying $(\cdot)^\Delta$ pointwise to $\Gamma$).
4. *(Context subtyping and weakening.)* If $\Gamma \vdash M : A$ and $\Gamma' \le \Gamma$ (meaning $\mathrm{dom}(\Gamma) \subseteq \mathrm{dom}(\Gamma')$, $\forall (x : T) \in \Gamma.\, \exists (x : T') \in \Gamma'.\, T' \le T$, and $\mathrm{FV}(\Gamma') = \mathrm{FV}(\Gamma)$), then $\Gamma' \vdash M : A$. In particular, for any finite $\Delta \subseteq E$, $\Gamma^\Delta \vdash M : A^\Delta$ implies $\Gamma \vdash M : A^\Delta$ (since $T \le T^\Delta$ by `ex-uni`, `ex-corrupt`, `st-trans`, and $\mathrm{FV}(\Gamma^\Delta) = \mathrm{FV}(\Gamma)$). Also, if $x \notin \mathrm{dom}(\Gamma)$ and $\Gamma \vdash M : A$, then $\Gamma, x : B \vdash M : A$ (renaming any type variables generalized by `gen` away from $\mathrm{FV}(B)$).
5. *(Term substitution.)* If $\Gamma, x : B \vdash M : A$ and $\Gamma \vdash N : B$, then $\Gamma \vdash M\{x := N\} : A$.
6. *(Empty union and exception monotonicity.)* For every type $A$ and finite $\Delta_1 \subseteq \Delta_2$, $\Delta_{u1} \subseteq \Delta_{u2}$:
   - $A \cup_\star \emptyset \mathrel{.=.} A$ (by `ex-uni` and Theorem 3.12);
   - $A^{\Delta_1} \cup_\star \Delta_{u1} \le A^{\Delta_2} \cup_\star \Delta_{u2}$ (by `ex-uni`, `ex-corrupt`, `eq-uu`, `eq-cc`, `eq-uc`, `ex-cctx`, `ex-ctx`, `st-trans`);
   - $A^{\Delta} \cup_\star (\Delta_u \cup \Delta') \le A^{\Delta \cup \Delta'} \cup_\star \Delta_u$ (since $A^\Delta \cup_\star (\Delta_u \cup \Delta') \mathrel{.=.} (A^\Delta \cup_\star \Delta') \cup_\star \Delta_u \le (A^\Delta)^{\Delta'} \cup_\star \Delta_u \mathrel{.=.} A^{\Delta \cup \Delta'} \cup_\star \Delta_u$);
   - if $\varepsilon \in \Delta$, then $A^\Delta \cup_\star \{\varepsilon\} \mathrel{.=.} A^\Delta$ (since $A^\Delta \le A^\Delta \cup_\star \{\varepsilon\}$ by `ex-uni`, and $A^\Delta \cup_\star \{\varepsilon\} \mathrel{.=.} (A \cup_\star \{\varepsilon\})^\Delta \le (A \cup_\star \Delta)^\Delta \le (A^\Delta)^\Delta \mathrel{.=.} A^\Delta$ by `eq-uc`, `ex-uni` + `eq-uu` [when $\Delta \neq \{\varepsilon\}$], `ex-corrupt`, `ex-cctx`, `eq-cc`).

*Proof.*
- **(1):** Induction on $h$. All rules without binders (including `ex-cctx`, since $(A^\Delta)\{\alpha := W\} = (A\{\alpha := W\})^\Delta$) commute directly with $\{\alpha := W\}$. For `f-gen`, `f-inst`, `f-distr`, `ex-fallc`, and `ex-fallu`, first $\alpha$-rename the bound variable $\beta$ to a fresh $\beta' \notin \{\alpha\} \cup \mathrm{FV}(W)$ (and outside the free variables of the premises), using the inductive hypothesis on the premise derivation to obtain a same-height derivation with $\beta'$; then apply $\{\alpha := W\}$ (which preserves all side conditions, e.g., $\beta' \notin \mathrm{FV}(A\{\alpha := W\})$) and re-apply the same rule.
- **(2):** Induction on the derivation of $\Gamma \vdash M : A$. For `gen` ($\Gamma \vdash M : A$ with $\beta \notin \mathrm{FV}(\Gamma)$), pick $\beta' \notin \{\alpha\} \cup \mathrm{FV}(W) \cup \mathrm{FV}(\Gamma) \cup \mathrm{FV}(A)$, apply the IH first to rename $\beta \mapsto \beta'$ (leaving $\Gamma$ fixed), then apply the IH with $\{\alpha := W\}$ to get $\Gamma\{\alpha := W\} \vdash M : A\{\beta := \beta'\}\{\alpha := W\}$, note $\beta' \notin \mathrm{FV}(\Gamma\{\alpha := W\})$, and apply `gen` to obtain $(\forall \beta.\, A)\{\alpha := W\}$. For `subs`, use (1). All constant rules have closed types (in `rec` and `fold`, the schemes are closed for fixed $\Delta, \Delta'$). All remaining rules commute with $\{\alpha := W\}$.
- **(3):** Induction on the derivation of $\Gamma \vdash M : A$:
  - `ax`: $(x : A) \in \Gamma \implies (x : A^\Delta) \in \Gamma^\Delta \implies \Gamma^\Delta \vdash x : A^\Delta$.
  - `abs`: $\Gamma^\Delta, x : A^\Delta \vdash M : B^\Delta \implies \Gamma^\Delta \vdash \lambda x.\, M : A^\Delta \to B^\Delta \mathrel{.=.} (A \to B)^\Delta$ (by `eq-arrc`, `subs`).
  - `app`: $\Gamma^\Delta \vdash M : (A \to B)^\Delta \mathrel{.=.} A^\Delta \to B^\Delta$ and $\Gamma^\Delta \vdash N : A^\Delta \implies \Gamma^\Delta \vdash M N : B^\Delta$.
  - `gen`: since $\mathrm{FV}(\Gamma^\Delta) = \mathrm{FV}(\Gamma)$, $\alpha \notin \mathrm{FV}(\Gamma^\Delta)$, so $\Gamma^\Delta \vdash M : \forall \alpha.\, A^\Delta \le (\forall \alpha.\, A)^\Delta$ (by `ex-fallc`, `subs`).
  - `subs`: uses `ex-cctx` ($A \le B \implies A^\Delta \le B^\Delta$).
  - `try`: $\Gamma^\Delta \vdash M : (A \cup_\star \{\varepsilon\})^\Delta \mathrel{.=.} A^\Delta \cup_\star \{\varepsilon\}$ (by `eq-uc`) and $\Gamma^\Delta \vdash N : A^\Delta \implies \Gamma^\Delta \vdash \mathrm{try}\ M\ \mathrm{with}\ \varepsilon \mapsto N : A^\Delta$.
  - `zero`, `succ`, `rec`, `nil`, `cons`, `fold`, `raise`: derive the uncorrupted axiom in $\Gamma^\Delta$, then apply `ex-uni`, `ex-corrupt`, and `subs`.
- **(4):** Direct induction on the typing derivation. For weakening with fresh $x : B$, $\alpha$-rename any `gen`-bound variable away from $\mathrm{FV}(B)$ using (2).
- **(5):** Standard induction on the derivation of $\Gamma, x : B \vdash M : A$; in `abs` ($\alpha$-rename bound $y \notin \mathrm{dom}(\Gamma) \cup \{x\} \cup \mathrm{FV}(N)$ and use weakening (4)); in `gen` ($\alpha \notin \mathrm{FV}(\Gamma, x : B) \implies \alpha \notin \mathrm{FV}(\Gamma)$).
- **(6):** Immediate from the rules cited in each bullet (for monotonicity: $A^{\Delta_1} \le (A^{\Delta_1})^{\Delta_2 \setminus \Delta_1} \mathrel{.=.} A^{\Delta_2}$ via `ex-uni`, `ex-corrupt`, `eq-cc`; then `ex-ctx`, `ex-uni`, `eq-uu`). $\square$

---

## 2. Top-Level Exceptions, Bare Head Variables, and $\varepsilon$-Stripping

Define $\mathrm{TopExc}(T) \subseteq E$, $\mathrm{HasBareVar}(T) \in \{\mathrm{true}, \mathrm{false}\}$, and (for any fixed $\varepsilon \in E$) $\mathrm{Strip}_\varepsilon(T)$ by structural recursion on types:
$$\mathrm{TopExc}(\alpha) = \mathrm{TopExc}(\mathbb{N}) = \mathrm{TopExc}(S\ \mathrm{list}) = \emptyset, \quad \mathrm{TopExc}(U \to V) = \mathrm{TopExc}(V),$$
$$\mathrm{TopExc}(\forall \alpha.\, T) = \mathrm{TopExc}(T), \quad \mathrm{TopExc}(T \cup_\star \Delta) = \mathrm{TopExc}(T^\Delta) = \mathrm{TopExc}(T) \cup \Delta.$$

$$\mathrm{HasBareVar}(\alpha) = \mathrm{true}, \quad \mathrm{HasBareVar}(\mathbb{N}) = \mathrm{HasBareVar}(S\ \mathrm{list}) = \mathrm{HasBareVar}(U \to V) = \mathrm{false},$$
$$\mathrm{HasBareVar}(\forall \alpha.\, T) = \mathrm{HasBareVar}(T \cup_\star \Delta) = \mathrm{HasBareVar}(T^\Delta) = \mathrm{HasBareVar}(T).$$

$$\mathrm{Strip}_\varepsilon(T) = T \quad \text{for } T \in \{\alpha,\, \mathbb{N},\, S\ \mathrm{list},\, U \to V\},$$
$$\mathrm{Strip}_\varepsilon(\forall \alpha.\, T) = \forall \alpha.\, \mathrm{Strip}_\varepsilon(T), \qquad \mathrm{Strip}_\varepsilon(T \cup_\star \Delta) = \mathrm{Strip}_\varepsilon(T) \cup_\star (\Delta \setminus \{\varepsilon\}),$$
$$\mathrm{Strip}_\varepsilon(T^\Delta) = \begin{cases} T^\Delta & \text{if } \varepsilon \in \Delta, \\ \mathrm{Strip}_\varepsilon(T)^\Delta & \text{if } \varepsilon \notin \Delta. \end{cases}$$

**Lemma 2 (Top-level exceptions and `raise`).**
1. If $T_1 \le T_2$, then $\mathrm{TopExc}(T_1) \subseteq \mathrm{TopExc}(T_2)$. (Also holds for $\le_{\mathrm{lit}}$.)
2. If $\Gamma \vdash \mathrm{raise}\ \varepsilon : T$, then $\varepsilon \in \mathrm{TopExc}(T)$.
3. For every type $A$ and $\varepsilon \in E$, if $\varepsilon \in \mathrm{TopExc}(A)$, then $A \cup_\star \{\varepsilon\} \le A$, and hence $\Gamma \vdash \mathrm{raise}\ \varepsilon : A$ for every $\Gamma$.

*Proof.*
- **(1):** Induction on the derivation of $T_1 \le T_2$. `st-arrow`: $\mathrm{TopExc}(V) \subseteq \mathrm{TopExc}(V')$. `f-gen`: equal. `f-inst`: $\mathrm{TopExc}(T) \subseteq \mathrm{TopExc}(T\{\alpha := W\})$ by trivial structural induction on $T$. `f-distr`, `ex-arru`, `ex-fallc`, `ex-fallu`, `eq-uu`, `eq-cc`, `eq-uc`, `eq-arrc`: exact equality. `ex-uni`, `ex-noexc`, `ex-lcor`, `ex-lctx`: immediate inclusion. `ex-cctx` ($A \le B \implies A^\Delta \le B^\Delta$): $\mathrm{TopExc}(A^\Delta) = \mathrm{TopExc}(A) \cup \Delta \subseteq \mathrm{TopExc}(B) \cup \Delta = \mathrm{TopExc}(B^\Delta)$ by IH. `ex-corrupt`, `ex-ctx`, `st-id`, `st-trans`: immediate.
- **(2):** Induction on the typing derivation of $\Gamma \vdash \mathrm{raise}\ \varepsilon : T$ (`raise` gives $\mathrm{TopExc}(\forall \alpha.\, \alpha \cup_\star \{\varepsilon\}) = \{\varepsilon\}$; `gen` preserves $\mathrm{TopExc}$; `subs` uses (1)).
- **(3):** Structural induction on $A$:
  - $\alpha, \mathbb{N}, S\ \mathrm{list}$: vacuous ($\mathrm{TopExc} = \emptyset$).
  - $U \to V$: IH gives $V \cup_\star \{\varepsilon\} \le V$; then $(U \to V) \cup_\star \{\varepsilon\} \le U \to (V \cup_\star \{\varepsilon\}) \le U \to V$ by `ex-arru` and `st-arrow`.
  - $\forall \alpha.\, V$: IH gives $V \cup_\star \{\varepsilon\} \le V$; then $(\forall \alpha.\, V) \cup_\star \{\varepsilon\} \le \forall \alpha.\, (V \cup_\star \{\varepsilon\})$ (Theorem 3.12), and $\forall \alpha.\, (V \cup_\star \{\varepsilon\}) \le V \cup_\star \{\varepsilon\} \le V$ (`f-inst` with $\alpha := \alpha$), whence $\forall \alpha.\, (V \cup_\star \{\varepsilon\}) \le \forall \alpha.\, V$ by `f-gen`.
  - $V \cup_\star \Delta$: if $\varepsilon \in \Delta$, then $(V \cup_\star \Delta) \cup_\star \{\varepsilon\} \mathrel{.=.} V \cup_\star \Delta$ by `eq-uu`; else $\varepsilon \in \mathrm{TopExc}(V)$, so $(V \cup_\star \Delta) \cup_\star \{\varepsilon\} \mathrel{.=.} (V \cup_\star \{\varepsilon\}) \cup_\star \Delta \le V \cup_\star \Delta$ by `eq-uu`, IH, `ex-ctx`.
  - $V^\Delta$: if $\varepsilon \in \Delta$, use Lemma 1(6); else $\varepsilon \in \mathrm{TopExc}(V)$, so $V^\Delta \cup_\star \{\varepsilon\} \mathrel{.=.} (V \cup_\star \{\varepsilon\})^\Delta \le V^\Delta$ by `eq-uc`, IH, `ex-cctx`.
  Finally, $\Gamma \vdash \mathrm{raise}\ \varepsilon : \forall \alpha.\, \alpha \cup_\star \{\varepsilon\} \le A \cup_\star \{\varepsilon\} \le A$ by `raise`, `f-inst` ($\alpha := A$), and `subs`. $\square$

**Lemma 3 (Bare head variables).**
If $T_1 \le T_2$ and $\neg \mathrm{HasBareVar}(T_1)$, then $\neg \mathrm{HasBareVar}(T_2)$.

*Proof.* Equivalent contrapositive: $T_1 \le T_2 \wedge \mathrm{HasBareVar}(T_2) \implies \mathrm{HasBareVar}(T_1)$. Induct on the derivation of $T_1 \le T_2$. Every rule whose conclusion RHS is $\to$ or $\mathrm{list}$ (`st-arrow`, `f-distr`, `ex-arru`, `eq-arrc` both ways, `ex-lcor`, `ex-lctx`) is vacuous. For `f-inst` ($\forall \alpha.\, T \le T\{\alpha := W\}$), structural induction on $T$ shows $\mathrm{HasBareVar}(T\{\alpha := W\}) \implies \mathrm{HasBareVar}(T)$ (if the head of $T$ is $\alpha$, then $\mathrm{HasBareVar}(T) = \mathrm{true}$; if $\mathbb{N}$, $\mathrm{list}$, or $\to$, then $T\{\alpha := W\}$ has the same head so $\mathrm{HasBareVar} = \mathrm{false}$). For `ex-cctx`, $\mathrm{HasBareVar}(A^\Delta) = \mathrm{HasBareVar}(A)$ and $\mathrm{HasBareVar}(B^\Delta) = \mathrm{HasBareVar}(B)$, immediate by IH. All remaining rules ignore $\forall, \cup_\star, (\cdot)^\Delta$ and preserve `HasBareVar`. $\square$

**Lemma 4 (Properties of $\mathrm{Strip}_\varepsilon$).**
1. For every type $A$, $\mathrm{Strip}_\varepsilon(A) \le A$ and $\mathrm{Strip}_\varepsilon(A \cup_\star \{\varepsilon\}) \le A$.
2. If $\neg \mathrm{HasBareVar}(T)$, then for every type variable $\alpha$ and type $W$, $\mathrm{Strip}_\varepsilon(T\{\alpha := W\}) = \mathrm{Strip}_\varepsilon(T)\{\alpha := W\}$.
3. If $T_1 \le T_2$ and $\neg \mathrm{HasBareVar}(T_1)$, then $\mathrm{Strip}_\varepsilon(T_1) \le \mathrm{Strip}_\varepsilon(T_2)$.

*Proof.*
- **(1):** Structural induction on $A$: base cases use `st-id`; $\forall \alpha.\, T$ uses `f-inst` ($\alpha := \alpha$), IH, and `f-gen`; $T \cup_\star \Delta$ uses IH, `ex-ctx`, and `ex-uni` (`eq-uu`); $T^\Delta$ is `st-id` if $\varepsilon \in \Delta$, and IH + `ex-cctx` if $\varepsilon \notin \Delta$. Then $\mathrm{Strip}_\varepsilon(A \cup_\star \{\varepsilon\}) = \mathrm{Strip}_\varepsilon(A) \cup_\star \emptyset \le \mathrm{Strip}_\varepsilon(A) \le A$ by Theorem 3.12 and the first inequality.
- **(2):** Structural induction on $T$: for $\mathbb{N}$, $S\ \mathrm{list}$, $U \to V$, substitution preserves the head constructor so both sides equal $T\{\alpha := W\}$; $\alpha$ is excluded by $\neg \mathrm{HasBareVar}(T)$; $\forall \beta.\, T'$ (with $\beta \neq \alpha$, $\beta \notin \mathrm{FV}(W)$), $T' \cup_\star \Delta$, and $T'^\Delta$ follow by IH (noting $\varepsilon \in \Delta$ is unchanged by type substitution).
- **(3):** Induction on the derivation of $T_1 \le T_2$:
  - `st-id`: `st-id`.
  - `st-trans` ($T_1 \le T_2 \le T_3$): Lemma 3 gives $\neg \mathrm{HasBareVar}(T_2)$, so both premises yield IH.
  - `st-arrow`, `f-distr`, `ex-lcor`, `ex-lctx`: $\mathrm{Strip}_\varepsilon$ is the identity on $\to$, $\forall \alpha.\,(U \to V)$, $U \to \forall \alpha.\, V$, $A^\Delta\ \mathrm{list}$, $A\ \mathrm{list}$, and $A\ \mathrm{list}^\Delta$.
  - `f-gen` ($T_1 \le T_2$, $\alpha \notin \mathrm{FV}(T_1)$): IH gives $\mathrm{Strip}_\varepsilon(T_1) \le \mathrm{Strip}_\varepsilon(T_2)$; since $\mathrm{FV}(\mathrm{Strip}_\varepsilon(T_1)) \subseteq \mathrm{FV}(T_1)$, `f-gen` gives $\mathrm{Strip}_\varepsilon(T_1) \le \forall \alpha.\, \mathrm{Strip}_\varepsilon(T_2) = \mathrm{Strip}_\varepsilon(\forall \alpha.\, T_2)$.
  - `f-inst` ($\forall \alpha.\, T \le T\{\alpha := W\}$): $\neg \mathrm{HasBareVar}(T)$, so $\mathrm{Strip}_\varepsilon(\forall \alpha.\, T) = \forall \alpha.\, \mathrm{Strip}_\varepsilon(T) \le \mathrm{Strip}_\varepsilon(T)\{\alpha := W\} = \mathrm{Strip}_\varepsilon(T\{\alpha := W\})$ by `f-inst` and (2).
  - `ex-uni` ($A \le A \cup_\star \Delta$): $\mathrm{Strip}_\varepsilon(A) \le \mathrm{Strip}_\varepsilon(A) \cup_\star (\Delta \setminus \{\varepsilon\})$ by `ex-uni`.
  - `ex-corrupt` ($A \cup_\star \Delta \le A^\Delta$): if $\varepsilon \in \Delta$, then $\mathrm{Strip}_\varepsilon(A) \cup_\star (\Delta \setminus \{\varepsilon\}) \le A \cup_\star \Delta \le A^\Delta = \mathrm{Strip}_\varepsilon(A^\Delta)$ by (1), `ex-ctx`, `ex-uni`, `ex-corrupt`; if $\varepsilon \notin \Delta$, then $\mathrm{Strip}_\varepsilon(A) \cup_\star \Delta \le \mathrm{Strip}_\varepsilon(A)^\Delta = \mathrm{Strip}_\varepsilon(A^\Delta)$ by `ex-corrupt`.
  - `ex-noexc` ($A^\emptyset \le A$): $\varepsilon \notin \emptyset$, so $\mathrm{Strip}_\varepsilon(A)^\emptyset \le \mathrm{Strip}_\varepsilon(A)$.
  - `ex-ctx` ($A \le B \implies A \cup_\star \Delta \le B \cup_\star \Delta$): IH + `ex-ctx` with $\Delta \setminus \{\varepsilon\}$.
  - `ex-cctx` ($A \le B \implies A^\Delta \le B^\Delta$): if $\varepsilon \in \Delta$, then $\mathrm{Strip}_\varepsilon(A^\Delta) = A^\Delta \le B^\Delta = \mathrm{Strip}_\varepsilon(B^\Delta)$ by `ex-cctx`; if $\varepsilon \notin \Delta$, then $\mathrm{Strip}_\varepsilon(A^\Delta) = \mathrm{Strip}_\varepsilon(A)^\Delta \le \mathrm{Strip}_\varepsilon(B)^\Delta = \mathrm{Strip}_\varepsilon(B^\Delta)$ by IH and `ex-cctx`.
  - `ex-arru` ($(U \to V) \cup_\star \Delta \le U \to (V \cup_\star \Delta)$): $(U \to V) \cup_\star (\Delta \setminus \{\varepsilon\}) \le U \to (V \cup_\star (\Delta \setminus \{\varepsilon\})) \le U \to (V \cup_\star \Delta)$ by `ex-arru`, `ex-uni`, `st-arrow`.
  - `ex-fallc` ($\forall \alpha.\, A^\Delta \le (\forall \alpha.\, A)^\Delta$): `ex-fallc` directly if $\varepsilon \in \Delta$, or on $\mathrm{Strip}_\varepsilon(A)$ if $\varepsilon \notin \Delta$.
  - `ex-fallu` ($\forall \alpha.\,(A \cup_\star \Delta) \le (\forall \alpha.\, A) \cup_\star \Delta$): `ex-fallu` on $\mathrm{Strip}_\varepsilon(A)$ and $\Delta \setminus \{\varepsilon\}$.
  - `eq-uu`: $(\Delta_1 \cup \Delta_2) \setminus \{\varepsilon\} = (\Delta_1 \setminus \{\varepsilon\}) \cup (\Delta_2 \setminus \{\varepsilon\})$.
  - `eq-cc`: if $\varepsilon \in \Delta_1 \cup \Delta_2$, both sides equal $A^{\Delta_1 \cup \Delta_2}$ (up to `.=.`); if $\varepsilon \notin \Delta_1 \cup \Delta_2$, both sides equal $\mathrm{Strip}_\varepsilon(A)^{\Delta_1 \cup \Delta_2}$ (up to `.=.`).
  - `eq-uc` ($(A \cup_\star \Delta_1)^{\Delta_2} \mathrel{.=.} A^{\Delta_2} \cup_\star \Delta_1$): if $\varepsilon \notin \Delta_2$, both sides equal $\mathrm{Strip}_\varepsilon(A)^{\Delta_2} \cup_\star (\Delta_1 \setminus \{\varepsilon\})$ (up to `.=.`); if $\varepsilon \in \Delta_2$, LHS is $(A \cup_\star \Delta_1)^{\Delta_2} \mathrel{.=.} A^{\Delta_2} \cup_\star \Delta_1$ and RHS is $A^{\Delta_2} \cup_\star (\Delta_1 \setminus \{\varepsilon\})$, which are `.=`-equivalent by Lemma 1(6) ($A^{\Delta_2} \cup_\star \{\varepsilon\} \mathrel{.=.} A^{\Delta_2}$).
  - `eq-arrc` ($(U \to V)^\Delta \mathrel{.=.} U^\Delta \to V^\Delta$): whether $\varepsilon \in \Delta$ or $\varepsilon \notin \Delta$, $\mathrm{Strip}_\varepsilon((U \to V)^\Delta) = (U \to V)^\Delta \mathrel{.=.} U^\Delta \to V^\Delta = \mathrm{Strip}_\varepsilon(U^\Delta \to V^\Delta)$. $\square$

---

## 3. Master Predicate-Transformer Inversion Lemma

Fix a typing context $\Gamma$, an integer $m \ge 0$, terms $N_1, \dots, N_m$ of $Fx_{\mathrm{rep}}$, and a $\rho$-parameterized base predicate $R^0_\rho(\Delta, \Delta_u, T)$ (where $\rho : \mathcal{A} \to \mathrm{Type}$, $\Delta, \Delta_u \subseteq E$ are finite sets, and $T$ is a type) satisfying the four **base-interface laws**:
- **(B-ax):** $R^0_\rho$ satisfies **(P-uni)** ($R^0_\rho(\Delta, \Delta_u, T \cup_\star \Delta') \iff R^0_\rho(\Delta, \Delta_u \cup \Delta', T)$), **(P-cor)** ($R^0_\rho(\Delta, \Delta_u, T^{\Delta'}) \iff R^0_\rho(\Delta \cup \Delta', \Delta_u, T)$), **(P-mono)** ($\Delta \subseteq \Delta' \wedge \Delta_u \subseteq \Delta_u' \wedge R^0_\rho(\Delta, \Delta_u, T) \implies R^0_\rho(\Delta', \Delta_u', T)$), **(P-exc)** ($R^0_\rho(\Delta, \Delta_u \cup \Delta', T) \implies R^0_\rho(\Delta \cup \Delta', \Delta_u, T)$), and **(P-gen)** ($(\forall W.\, R^0_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T)) \implies R^0_\rho(\Delta, \Delta_u, \forall \alpha.\, T)$).
- **(B-subst):** $R^0_{\rho[\alpha \mapsto \rho(W)]}(\Delta, \Delta_u, T) \implies R^0_\rho(\Delta, \Delta_u, T\{\alpha := W\})$.
- **(B-sub):** $T_1 \le T_2 \wedge R^0_\rho(\Delta, \Delta_u, T_1) \implies R^0_\rho(\Delta, \Delta_u, T_2)$.
- **(B-fresh):** if $\alpha \notin \mathrm{FV}(T)$, then $R^0_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T) \iff R^0_\rho(\Delta, \Delta_u, T)$.

In particular, any $\rho$-independent predicate $P(\Delta, \Delta_u, T)$ satisfying the six axioms:
- **(P-sub):** $T_1 \le T_2 \wedge P(\Delta, \Delta_u, T_1) \implies P(\Delta, \Delta_u, T_2)$,
- **(P-uni):** $P(\Delta, \Delta_u, T \cup_\star \Delta') \iff P(\Delta, \Delta_u \cup \Delta', T)$,
- **(P-cor):** $P(\Delta, \Delta_u, T^{\Delta'}) \iff P(\Delta \cup \Delta', \Delta_u, T)$,
- **(P-mono):** $\Delta \subseteq \Delta' \wedge \Delta_u \subseteq \Delta_u' \wedge P(\Delta, \Delta_u, T) \implies P(\Delta', \Delta_u', T)$,
- **(P-exc):** $P(\Delta, \Delta_u \cup \Delta', T) \implies P(\Delta \cup \Delta', \Delta_u, T)$,
- **(P-gen):** $(\forall W.\, P(\Delta, \Delta_u, T\{\alpha := W\})) \implies P(\Delta, \Delta_u, \forall \alpha.\, T)$ (where $W$ ranges over all types of $Fx_{\mathrm{rep}}$),

yields a valid base case $R^0_\rho(\Delta, \Delta_u, T) := P(\Delta, \Delta_u, \rho(T))$ (using Lemma 1(1) for **(B-sub)**, $\rho(T\{\alpha := W\}) = (\rho[\alpha \mapsto \rho(W)])(T)$ for **(B-subst)**, and $(\rho[\alpha \mapsto W])(T) = \rho(T)$ for $\alpha \notin \mathrm{FV}(T)$ for **(B-fresh)**).

Define $R^k_\rho(\Delta, \Delta_u, T)$ for $1 \le k \le m$ by outer recursion on $k$ and strict structural recursion on the syntax tree of $T$:
- $R^k_\rho(\Delta, \Delta_u, U \to T) \;\stackrel{\mathrm{def}}{=}\; \forall \Delta' \subseteq_{\mathrm{fin}} E.\; \bigl(\Gamma \vdash N_{m - k + 1} : (\rho(U))^{\Delta'} \implies R^{k-1}_\rho(\Delta \cup \Delta', \Delta_u, T)\bigr)$,
- $R^k_\rho(\Delta, \Delta_u, \forall \alpha.\, T) \;\stackrel{\mathrm{def}}{=}\; \forall W.\; R^k_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T)$,
- $R^k_\rho(\Delta, \Delta_u, T \cup_\star \Delta') \;\stackrel{\mathrm{def}}{=}\; R^k_\rho(\Delta, \Delta_u \cup \Delta', T)$,
- $R^k_\rho(\Delta, \Delta_u, T^{\Delta'}) \;\stackrel{\mathrm{def}}{=}\; R^k_\rho(\Delta \cup \Delta', \Delta_u, T)$,
- $R^k_\rho(\Delta, \Delta_u, T) \;\stackrel{\mathrm{def}}{=}\; \mathrm{false}$ for $T \in \{\alpha,\, \mathbb{N},\, S\ \mathrm{list}\}$.

*(The recursion is strictly structural on $T$ with no circularity, and $R^k_\rho(\Delta, \Delta_u, \forall \alpha.\, T)$ is invariant under $\alpha$-renaming of $\alpha$ since $\rho[\alpha \mapsto W](T) = \rho[\alpha' \mapsto W](T\{\alpha := \alpha'\})$ for fresh $\alpha' \notin \mathrm{FV}(T)$.)*

**Lemma 5 (Master Inversion Lemma).**
For every $0 \le k \le m$ and any base predicate $R^0_\rho$ satisfying **(B-ax)**–**(B-fresh)**:
1. $R^k_\rho$ satisfies **(P-uni)**, **(P-cor)**, **(P-mono)**, **(P-exc)**, **(P-gen)** (in the form $(\forall W.\, R^k_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T)) \implies R^k_\rho(\Delta, \Delta_u, \forall \alpha.\, T)$), and **(B-fresh)**.
2. *(Substitution monotonicity.)* For every $\rho$, $\alpha$, $W$, $T$, $\Delta$, $\Delta_u$:
   $$R^k_{\rho[\alpha \mapsto \rho(W)]}(\Delta, \Delta_u, T) \;\implies\; R^k_\rho(\Delta, \Delta_u, T\{\alpha := W\}).$$
3. *(Subtyping preservation.)* For every derivation $T_1 \le_h T_2$, every $\rho$, and all finite $\Delta, \Delta_u \subseteq E$:
   $$R^k_\rho(\Delta, \Delta_u, T_1) \;\implies\; R^k_\rho(\Delta, \Delta_u, T_2).$$

*Proof.*
- **(1):** For $k = 0$, this is **(B-ax)** and **(B-fresh)**. For $k \ge 1$: **(P-uni)**, **(P-cor)**, and **(P-gen)** hold by definition; **(P-mono)**, **(P-exc)**, and **(B-fresh)** follow by immediate structural induction on $T$ (in the $U \to T'$ case, using the IH on $T'$, and for **(B-fresh)** noting $\rho[\alpha \mapsto W](U) = \rho(U)$ when $\alpha \notin \mathrm{FV}(U)$).
- **(2):** For $k = 0$, this is **(B-subst)**. For $k \ge 1$, proceed by structural induction on $T$:
  - $T \in \{\beta, \mathbb{N}, S\ \mathrm{list}\}$: the premise is `false`, so the implication holds vacuously (in particular, when $T = \alpha$, `false ⇒ R^k_ρ(Δ, Δ_u, W)` holds unconditionally).
  - $T = U \to T'$: uses $\rho(U\{\alpha := W\}) = (\rho[\alpha \mapsto \rho(W)])(U)$ and the IH on $T'$ at $k - 1$.
  - $T = \forall \beta.\, T'$: $\alpha$-rename $\beta \neq \alpha$ with $\beta \notin \mathrm{FV}(W)$ (and outside the free variables of $\rho(\gamma)$ for $\gamma \in \mathrm{FV}(T') \setminus \{\beta\}$), and apply the IH on $T'$.
  - $T = T' \cup_\star \Delta'$ or $T'^{\Delta'}$: immediate by IH on $T'$.
- **(3):** For $k = 0$, this is **(B-sub)**. For $k \ge 1$, proceed by induction on $h$:
  - `f-inst` ($\forall \alpha.\, T \le T\{\alpha := W\}$): assume $R^k_\rho(\Delta, \Delta_u, \forall \alpha.\, T)$, i.e., $\forall V.\, R^k_{\rho[\alpha \mapsto V]}(\Delta, \Delta_u, T)$. Instantiate $V := \rho(W)$ to obtain $R^k_{\rho[\alpha \mapsto \rho(W)]}(\Delta, \Delta_u, T)$, which implies $R^k_\rho(\Delta, \Delta_u, T\{\alpha := W\})$ by (2).
  - `f-gen` ($T_1 \le_{h'} T_2$, $\alpha \notin \mathrm{FV}(T_1)$): fix any type $W$. By (1) **(B-fresh)**, $R^k_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T_1) \iff R^k_\rho(\Delta, \Delta_u, T_1)$. Applying the IH at height $h'$ with environment $\rho[\alpha \mapsto W]$ yields $R^k_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T_2)$. Since $W$ is arbitrary, $R^k_\rho(\Delta, \Delta_u, \forall \alpha.\, T_2)$.
  - `st-trans` ($T_1 \le T_2 \le T_3$): immediate by IH on both premises.
  - `st-id`: trivial.
  - `st-arrow` ($U' \le U$, $T \le T'$): assume $R^k_\rho(\Delta, \Delta_u, U \to T)$ and $\Gamma \vdash N_{m-k+1} : (\rho(U'))^{\Delta'}$. By Lemma 1(1) and `ex-cctx`, $(\rho(U'))^{\Delta'} \le (\rho(U))^{\Delta'}$, so $\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta'}$ and thus $R^{k-1}_\rho(\Delta \cup \Delta', \Delta_u, T)$. Applying the IH on $T \le T'$ at $k - 1$ (which holds unconditionally, using **(B-sub)** when $k - 1 = 0$) gives $R^{k-1}_\rho(\Delta \cup \Delta', \Delta_u, T')$.
  - `f-distr` ($\alpha \notin \mathrm{FV}(U) \implies \forall \alpha.\,(U \to T) \le U \to \forall \alpha.\, T$): assume $\forall W.\, \forall \Delta'.\, (\Gamma \vdash N_{m-k+1} : (\rho[\alpha \mapsto W](U))^{\Delta'} \implies R^{k-1}_{\rho[\alpha \mapsto W]}(\Delta \cup \Delta', \Delta_u, T))$. Since $\alpha \notin \mathrm{FV}(U)$, $\rho[\alpha \mapsto W](U) = \rho(U)$. Thus for any $\Delta'$ with $\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta'}$, we have $\forall W.\, R^{k-1}_{\rho[\alpha \mapsto W]}(\Delta \cup \Delta', \Delta_u, T)$, whence by (1) **(P-gen)** for $R^{k-1}$ we get $R^{k-1}_\rho(\Delta \cup \Delta', \Delta_u, \forall \alpha.\, T)$.
  - `ex-uni` ($A \le A \cup_\star \Delta'$): by (1) **(P-mono)** ($\Delta_u \subseteq \Delta_u \cup \Delta'$).
  - `ex-corrupt` ($A \cup_\star \Delta' \le A^{\Delta'}$): by (1) **(P-exc)**.
  - `ex-noexc` ($A^\emptyset \le A$): $\Delta \cup \emptyset = \Delta$.
  - `ex-ctx` ($A \le B \implies A \cup_\star \Delta' \le B \cup_\star \Delta'$): IH on $A \le B$ at $(\Delta, \Delta_u \cup \Delta')$.
  - `ex-cctx` ($A \le B \implies A^{\Delta'} \le B^{\Delta'}$): IH on $A \le B$ at $(\Delta \cup \Delta', \Delta_u)$.
  - `ex-arru` ($(U \to T) \cup_\star \Delta' \le U \to (T \cup_\star \Delta')$): both sides equal $\forall \Delta''.\, (\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta''} \implies R^{k-1}_\rho(\Delta \cup \Delta'', \Delta_u \cup \Delta', T))$ by (1) **(P-uni)** for $R^{k-1}$.
  - `ex-fallc` ($\forall \alpha.\, A^{\Delta'} \le (\forall \alpha.\, A)^{\Delta'}$): both sides equal $\forall W.\, R^k_{\rho[\alpha \mapsto W]}(\Delta \cup \Delta', \Delta_u, A)$.
  - `ex-fallu` ($\forall \alpha.\,(A \cup_\star \Delta') \le (\forall \alpha.\, A) \cup_\star \Delta'$): both sides equal $\forall W.\, R^k_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u \cup \Delta', A)$.
  - `ex-lcor`, `ex-lctx`: both sides are `false` (since $k \ge 1$).
  - `eq-uu`, `eq-cc`, `eq-uc`: exact equality of union/corruption set arguments.
  - `eq-arrc` ($(U \to T)^{\Delta'} \mathrel{.=.} U^{\Delta'} \to T^{\Delta'}$):
    - ($\to$): assume $R^k_\rho(\Delta \cup \Delta', \Delta_u, U \to T)$ and $\Gamma \vdash N_{m-k+1} : (\rho(U)^{\Delta'})^{\Delta''}$. By `eq-cc`, $\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta' \cup \Delta''}$. Instantiate $\Delta' \cup \Delta''$ to get $R^{k-1}_\rho(\Delta \cup \Delta' \cup \Delta'', \Delta_u, T)$, which by (1) **(P-cor)** equals $R^{k-1}_\rho(\Delta \cup \Delta'', \Delta_u, T^{\Delta'})$.
    - ($\leftarrow$): assume $R^k_\rho(\Delta, \Delta_u, U^{\Delta'} \to T^{\Delta'})$ and $\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta''}$. By Lemma 1(6) and `eq-cc`, $\Gamma \vdash N_{m-k+1} : (\rho(U))^{\Delta' \cup \Delta''} \mathrel{.=.} (\rho(U)^{\Delta'})^{\Delta''}$. Instantiate $\Delta''$ to get $R^{k-1}_\rho(\Delta \cup \Delta'', \Delta_u, T^{\Delta'})$, which by (1) **(P-cor)** equals $R^{k-1}_\rho(\Delta \cup \Delta' \cup \Delta'', \Delta_u, T)$. $\square$

*(In the applications below we take $\rho = \mathrm{id}$ and write $R^k(\Delta, \Delta_u, T) = R^k_{\mathrm{id}}(\Delta, \Delta_u, T)$; note that for any closed type $T_0$ with $\mathrm{FV}(T_0) = \emptyset$, $\mathrm{id}(T_0) = T_0$. Note also that for $k \ge 1$, $\mathrm{HasBareVar}(T) \implies R^k_\rho(\Delta, \Delta_u, T) = \mathrm{false}$ by trivial structural induction on $T$.)*

---

## 4. Four Instantiations of $R^0_\rho(\Delta, \Delta_u, T)$

All four base predicates below satisfy the interface laws of Section 3 (for a fixed $\Gamma$):

1. **$P_{\mathrm{term}}(\mathrm{Red})(\Delta, \Delta_u, T) \;\stackrel{\mathrm{def}}{=}\; \bigl(\Gamma \vdash \mathrm{Red} : T^\Delta \cup_\star \Delta_u\bigr)$** (checked against **(P-sub)**–**(P-gen)**):
   - **(P-sub):** $T_1 \le T_2 \implies T_1^\Delta \cup_\star \Delta_u \le T_2^\Delta \cup_\star \Delta_u$ (`ex-cctx` + `ex-ctx`), apply `subs`.
   - **(P-uni), (P-cor):** `eq-uc`, `eq-uu`, `eq-cc`.
   - **(P-mono), (P-exc):** Lemma 1(6) + `subs`.
   - **(P-gen):** Pick $\alpha' \notin \mathrm{FV}(\Gamma) \cup \mathrm{FV}(T)$; instantiate $W := \alpha'$ to obtain $\Gamma \vdash \mathrm{Red} : (T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u$. By `gen`, `ex-fallu`, `ex-fallc`, `ex-ctx`, and `subs`, $\Gamma \vdash \mathrm{Red} : (\forall \alpha'.\, T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u = (\forall \alpha.\, T)^\Delta \cup_\star \Delta_u$.

2. **$P_{\mathrm{nat}}(N_0)(\Delta, \Delta_u, T) \;\stackrel{\mathrm{def}}{=}\; \tilde{P}_{\mathrm{id}}(\Delta, \Delta_u, T)$**, where by structural recursion on $T$:
   - $\tilde{P}_\rho(\Delta, \Delta_u, \mathbb{N}) = (\Gamma \vdash N_0 : \mathbb{N}^\Delta)$,
   - $\tilde{P}_\rho(\Delta, \Delta_u, \forall \alpha.\, T) = \forall W.\, \tilde{P}_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T)$,
   - $\tilde{P}_\rho(\Delta, \Delta_u, T \cup_\star \Delta') = \tilde{P}_\rho(\Delta, \Delta_u \cup \Delta', T)$,
   - $\tilde{P}_\rho(\Delta, \Delta_u, T^{\Delta'}) = \tilde{P}_\rho(\Delta \cup \Delta', \Delta_u, T)$,
   - $\tilde{P}_\rho(\Delta, \Delta_u, T) = \mathrm{false}$ for $T \in \{\alpha, S\ \mathrm{list}, U \to V\}$.
   *Interface laws **(B-ax)**–**(B-fresh)** for $R^0_\rho := \tilde{P}_\rho$:* **(B-ax)** and **(B-fresh)** follow identically to Lemma 5(1) (with Lemma 1(6) on $\mathbb{N}^\Delta$ for **(P-mono)**/**(P-exc)**); **(B-subst)** is vacuous on $\{\alpha, S\ \mathrm{list}, U \to V\}$ and immediate by IH on $\mathbb{N}, \forall, \cup_\star, (\cdot)^\Delta$; **(B-sub)** follows by height induction on all 24 directed rules — identical to Lemma 5(3), with `ex-cctx` handled by IH at $(\Delta \cup \Delta', \Delta_u)$, and `ex-lcor`, `ex-lctx`, `st-arrow`, `ex-arru`, `eq-arrc`, `f-distr` `false` on both sides.

3. **$P_{\mathrm{list}}(E, L)(\Delta, \Delta_u, T) \;\stackrel{\mathrm{def}}{=}\; \tilde{L}_{\mathrm{id}}(\Delta, \Delta_u, T)$**, where by structural recursion on $T$:
   - $\tilde{L}_\rho(\Delta, \Delta_u, U\ \mathrm{list}) = \bigl(\Gamma \vdash E : (\rho(U))^\Delta \;\wedge\; \Gamma \vdash L : (\rho(U)\ \mathrm{list})^\Delta\bigr)$,
   - $\tilde{L}_\rho(\Delta, \Delta_u, \forall \alpha.\, T) = \forall W.\, \tilde{L}_{\rho[\alpha \mapsto W]}(\Delta, \Delta_u, T)$,
   - $\tilde{L}_\rho(\Delta, \Delta_u, T \cup_\star \Delta') = \tilde{L}_\rho(\Delta, \Delta_u \cup \Delta', T)$,
   - $\tilde{L}_\rho(\Delta, \Delta_u, T^{\Delta'}) = \tilde{L}_\rho(\Delta \cup \Delta', \Delta_u, T)$,
   - $\tilde{L}_\rho(\Delta, \Delta_u, T) = \mathrm{false}$ for $T \in \{\alpha, \mathbb{N}, U \to V\}$.
   *Interface laws **(B-ax)**–**(B-fresh)** for $R^0_\rho := \tilde{L}_\rho$:* **(B-ax)**, **(B-fresh)**, and **(B-subst)** follow as for $\tilde{P}_\rho$ (using $\rho(U\{\alpha := W\}) = (\rho[\alpha \mapsto \rho(W)])(U)$ on $U\ \mathrm{list}$); **(B-sub)** matches Lemma 5(3) across all 24 directed rules, with:
   - `ex-cctx` ($A \le B \implies A^{\Delta'} \le B^{\Delta'}$): IH on $A \le B$ at $(\Delta \cup \Delta', \Delta_u)$.
   - `ex-lcor` ($A^{\Delta'}\ \mathrm{list} \le A\ \mathrm{list}^{\Delta'}$): assume $\Gamma \vdash E : (\rho(A)^{\Delta'})^\Delta$ and $\Gamma \vdash L : (\rho(A)^{\Delta'}\ \mathrm{list})^\Delta$. By `eq-cc`, $\Gamma \vdash E : \rho(A)^{\Delta \cup \Delta'}$; by `ex-lcor`, `ex-cctx`, and `eq-cc`, $(\rho(A)^{\Delta'}\ \mathrm{list})^\Delta \le (\rho(A)\ \mathrm{list}^{\Delta'})^\Delta \mathrel{.=.} (\rho(A)\ \mathrm{list})^{\Delta \cup \Delta'}$, so $\Gamma \vdash L : (\rho(A)\ \mathrm{list})^{\Delta \cup \Delta'}$, giving $\tilde{L}_\rho(\Delta \cup \Delta', \Delta_u, A\ \mathrm{list}) = \tilde{L}_\rho(\Delta, \Delta_u, A\ \mathrm{list}^{\Delta'})$.
   - `ex-lctx` ($A \le B \implies A\ \mathrm{list} \le B\ \mathrm{list}$): by Lemma 1(1) and `ex-cctx`, $\rho(A)^\Delta \le \rho(B)^\Delta$, and by `ex-lctx` and `ex-cctx`, $(\rho(A)\ \mathrm{list})^\Delta \le (\rho(B)\ \mathrm{list})^\Delta$.

4. **$P_{\mathrm{strip}}(\mathrm{RV}, \varepsilon)(\Delta, \Delta_u, T) \;\stackrel{\mathrm{def}}{=}\; \bigl(\neg\mathrm{HasBareVar}(T) \;\wedge\; \Gamma \vdash \mathrm{RV} : \mathrm{Strip}_\varepsilon(T^\Delta \cup_\star \Delta_u)\bigr)$** (checked against **(P-sub)**–**(P-gen)**):
   - **(P-sub):** If $T_1 \le T_2$ and $\neg\mathrm{HasBareVar}(T_1)$, then $\neg\mathrm{HasBareVar}(T_2)$ by Lemma 3, $\neg\mathrm{HasBareVar}(T_1^\Delta \cup_\star \Delta_u)$, $T_1^\Delta \cup_\star \Delta_u \le T_2^\Delta \cup_\star \Delta_u$ (`ex-cctx` + `ex-ctx`), and hence $\mathrm{Strip}_\varepsilon(T_1^\Delta \cup_\star \Delta_u) \le \mathrm{Strip}_\varepsilon(T_2^\Delta \cup_\star \Delta_u)$ by Lemma 4(3).
   - **(P-uni), (P-cor), (P-mono), (P-exc):** Each preserves $\neg\mathrm{HasBareVar}(T)$ and induces `≤` on $T^\Delta \cup_\star \Delta_u$ (by `eq-uc`, `eq-uu`, `eq-cc`, and Lemma 1(6)), so Lemma 4(3) and `subs` apply immediately.
   - **(P-gen):** Pick $\alpha' \notin \mathrm{FV}(\Gamma) \cup \mathrm{FV}(T)$ and instantiate $W := \alpha'$. This gives $\neg\mathrm{HasBareVar}(T\{\alpha := \alpha'\})$ (hence $\neg\mathrm{HasBareVar}(\forall \alpha.\, T)$) and $\Gamma \vdash \mathrm{RV} : \mathrm{Strip}_\varepsilon((T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u)$. Apply `gen` to get $\Gamma \vdash \mathrm{RV} : \forall \alpha'.\, \mathrm{Strip}_\varepsilon((T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u) = \mathrm{Strip}_\varepsilon(\forall \alpha'.\,((T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u))$. Since $\forall \alpha'.\,((T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u) \le (\forall \alpha'.\, T\{\alpha := \alpha'\})^\Delta \cup_\star \Delta_u = (\forall \alpha.\, T)^\Delta \cup_\star \Delta_u$ (by `ex-fallu`, `ex-fallc`, `ex-ctx`), Lemma 4(3) and `subs` give $\Gamma \vdash \mathrm{RV} : \mathrm{Strip}_\varepsilon((\forall \alpha.\, T)^\Delta \cup_\star \Delta_u)$.

---

## 5. Inversion of Constants and Regular Values

**Lemma 6 (Constant inversion and regular-value `try`-stripping).**
1. For each constant $c \in \{0, S, \mathrm{rec}, [\,], \mathrm{cons}, \mathrm{list\ rec}, \mathrm{raise}\ \varepsilon\}$, if $\Gamma \vdash c : T$, then there exists an axiom instance type $T_0$ (closed, $\mathrm{FV}(T_0) = \emptyset$) of the corresponding rule in Figure 3 (`zero`, `succ`, `rec`, `nil`, `cons`, `fold`, `raise`) such that $T_0 \le T$.
2. If $\mathrm{RV}$ matches the grammar of Definition 3.2 (p. 6) and $\Gamma \vdash \mathrm{RV} : A \cup_\star \{\varepsilon\}$, then $\Gamma \vdash \mathrm{RV} : A$.

*Proof.*
- **(1):** Induction on the derivation of $\Gamma \vdash c : T$. The axiom rule gives `st-id`; `subs` uses `st-trans`; `gen` ($\Gamma \vdash c : A \implies \Gamma \vdash c : \forall \alpha.\, A$) uses `f-gen` (valid because $\mathrm{FV}(T_0) = \emptyset$, so $\alpha \notin \mathrm{FV}(T_0)$).
- **(2):** By Lemma 4(1), $\mathrm{Strip}_\varepsilon(A \cup_\star \{\varepsilon\}) \le A$, so it suffices to show $P_{\mathrm{strip}}(\mathrm{RV}, \varepsilon)(\emptyset, \emptyset, A \cup_\star \{\varepsilon\})$. We check all 14 forms of $\mathrm{RV}$:
  - $\mathrm{RV} = \lambda x.\, M$: by Theorem 3.14(1), $\exists \vec{\alpha} \notin \mathrm{FV}(\Gamma), B, C$ with $T_0 = \forall \vec{\alpha}.\, (B \to C) \le A \cup_\star \{\varepsilon\}$ and $\Gamma, x : B \vdash M : C$. By `abs` and `gen`, $\Gamma \vdash \lambda x.\, M : T_0$. Since $\neg\mathrm{HasBareVar}(T_0)$ and $\mathrm{Strip}_\varepsilon(T_0) = T_0$, Lemma 4(3) gives $T_0 \le \mathrm{Strip}_\varepsilon(A \cup_\star \{\varepsilon\}) \le A$.
  - $\mathrm{RV} \in \{0, S, \mathrm{rec}, [\,], \mathrm{cons}, \mathrm{list\ rec}\}$: by (1), $T_0 \le A \cup_\star \{\varepsilon\}$ where $T_0$ is $\mathbb{N}$, $\mathbb{N} \to \mathbb{N}$, $\forall \alpha.\, \alpha\ \mathrm{list}$, or a (universally quantified) arrow type. In every case $\neg\mathrm{HasBareVar}(T_0)$ and $\mathrm{Strip}_\varepsilon(T_0) = T_0$, so Lemma 4(3) gives $T_0 \le \mathrm{Strip}_\varepsilon(A \cup_\star \{\varepsilon\}) \le A$, and $\Gamma \vdash \mathrm{RV} : T_0 \le A$.
  - $\mathrm{RV} = S N_0$: by Theorem 3.14(2) and (1), $\exists C_1$ with $\Gamma \vdash N_0 : C_1$ and $\mathbb{N} \to \mathbb{N} \le C_1 \to (A \cup_\star \{\varepsilon\})$. Apply Lemma 5 with $m = k = 1$, $N_1 = N_0$, $P = P_{\mathrm{strip}}(S N_0, \varepsilon)$: for every $\Delta'$ with $\Gamma \vdash N_0 : \mathbb{N}^{\Delta'}$, Lemma 1(3),(4) and `eq-arrc` give $\Gamma \vdash S : \mathbb{N}^{\Delta'} \to \mathbb{N}^{\Delta'}$, so $\Gamma \vdash S N_0 : \mathbb{N}^{\Delta'} = \mathrm{Strip}_\varepsilon(\mathbb{N}^{\Delta'})$ and $\neg\mathrm{HasBareVar}(\mathbb{N})$. Thus $R^1(\emptyset, \emptyset, \mathbb{N} \to \mathbb{N})$ holds, hence $R^1(\emptyset, \emptyset, C_1 \to (A \cup_\star \{\varepsilon\}))$ holds; instantiating $\Delta' = \emptyset$ gives $P_{\mathrm{strip}}(S N_0, \varepsilon)(\emptyset, \emptyset, A \cup_\star \{\varepsilon\})$.
  - $\mathrm{RV} = \mathrm{cons}\ E$ ($m = k = 1$) and $\mathrm{RV} = \mathrm{cons}\ E\ L$ ($m = k = 2$): same argument using $\forall \alpha.\, \alpha \to \alpha\ \mathrm{list} \to \alpha\ \mathrm{list}$ and $P_{\mathrm{strip}}(\mathrm{RV}, \varepsilon)$. For any $W, \Delta_1$ (and $\Delta_2$), Lemma 1(3),(4),(6) and `eq-arrc` give $\Gamma \vdash \mathrm{cons}\ E : (W\ \mathrm{list} \to W\ \mathrm{list})^{\Delta_1}$ (resp. $\Gamma \vdash \mathrm{cons}\ E\ L : (W\ \mathrm{list})^{\Delta_1 \cup \Delta_2}$); both types satisfy $\neg\mathrm{HasBareVar}$ and are fixed by $\mathrm{Strip}_\varepsilon$.
  - $\mathrm{RV} \in \{\mathrm{rec}\ X,\, \mathrm{rec}\ X\ Y,\, \mathrm{list\ rec}\ X,\, \mathrm{list\ rec}\ X\ Y\}$ ($m = k \in \{1, 2\}$): same argument using the axiom type of `rec` / `list rec` (for some fixed $\Delta, \Delta'$). For any $W_\alpha$ (and $W_\beta$), $\Delta_1$ (and $\Delta_2$), Lemma 1(3),(4),(6), `eq-arrc`, `eq-uc`, and `eq-cc` type $\mathrm{RV}$ at a $\Delta_1$- (resp. $(\Delta_1 \cup \Delta_2)$-) corrupted arrow type, which satisfies $\neg\mathrm{HasBareVar}$ and is fixed by $\mathrm{Strip}_\varepsilon$.

*(Corollary: iterating (2) over a finite set $\Delta_0 \subseteq E$ using `eq-uu` shows that if $\mathrm{RV}$ is a regular value and $\Gamma \vdash \mathrm{RV} : A \cup_\star \Delta_0$, then $\Gamma \vdash \mathrm{RV} : A$.)* $\square$

---

## 6. Proof of the Subject Reduction Theorem (for $Fx_{\mathrm{rep}}$)

We assume $\Gamma \vdash M : A$ and $M \succ M'$, and prove $\Gamma \vdash M' : A$ by structural induction on the derivation of $M \succ M'$ (Figure 2, p. 7).

### Part A: Base Reductions $M > M'$ (Figure 1, p. 7)

1. **$M = (\lambda x.\, M_0)\, N \to M_0\{x := N\}$.**
   By Theorem 3.14(2), $\exists C$ with $\Gamma \vdash \lambda x.\, M_0 : C \to A$ and $\Gamma \vdash N : C$.
   By Theorem 3.14(1), $\exists \vec{\alpha} \notin \mathrm{FV}(\Gamma)$ and types $B, D$ with $\forall \vec{\alpha}.\, (B \to D) \le C \to A$ and $\Gamma, x : B \vdash M_0 : D$.
   Apply Lemma 5 with $m = k = 1$, $N_1 = N$, and $P = P_{\mathrm{term}}(M_0\{x := N\})$.
   To verify $R^1(\emptyset, \emptyset, \forall \vec{\alpha}.\, (B \to D))$: take any types $\vec{W}$ (for $\vec{\alpha}$) and any finite $\Delta' \subseteq E$ with $\Gamma \vdash N : (B\{\vec{\alpha} := \vec{W}\})^{\Delta'}$.
   - By Lemma 1(2) (since $\vec{\alpha} \notin \mathrm{FV}(\Gamma)$), $\Gamma, x : B\{\vec{\alpha} := \vec{W}\} \vdash M_0 : D\{\vec{\alpha} := \vec{W}\}$.
   - By Lemma 1(3),(4), $\Gamma, x : (B\{\vec{\alpha} := \vec{W}\})^{\Delta'} \vdash M_0 : (D\{\vec{\alpha} := \vec{W}\})^{\Delta'}$.
   - By Lemma 1(5), $\Gamma \vdash M_0\{x := N\} : (D\{\vec{\alpha} := \vec{W}\})^{\Delta'}$, which is $P_{\mathrm{term}}(M_0\{x := N\})(\Delta', \emptyset, D\{\vec{\alpha} := \vec{W}\})$.
   By Lemma 5(3), $R^1(\emptyset, \emptyset, C \to A)$ holds. Instantiating $\Delta' = \emptyset$ (since $\Gamma \vdash N : C = C^\emptyset$) yields $P_{\mathrm{term}}(M_0\{x := N\})(\emptyset, \emptyset, A)$, i.e., $\Gamma \vdash M_0\{x := N\} : A \cup_\star \emptyset \le A$ (Lemma 1(6)).

2. **$M = (\mathrm{raise}\ \varepsilon)\, N \to \mathrm{raise}\ \varepsilon$.**
   By Theorem 3.14(2), $\Gamma \vdash \mathrm{raise}\ \varepsilon : C \to A$. By Lemma 2(2), $\varepsilon \in \mathrm{TopExc}(C \to A) = \mathrm{TopExc}(A)$. By Lemma 2(3), $\Gamma \vdash \mathrm{raise}\ \varepsilon : A$.

3. **$M = \mathrm{try}\ (\mathrm{raise}\ \varepsilon)\ \mathrm{with}\ \varepsilon \mapsto N \to N$.**
   By Theorem 3.14(3), $\Gamma \vdash N : A$.

4. **$M = \mathrm{try}\ (\mathrm{raise}\ \varepsilon')\ \mathrm{with}\ \varepsilon \mapsto N \to \mathrm{raise}\ \varepsilon'$ ($\varepsilon' \neq \varepsilon$).**
   By Theorem 3.14(3), $\Gamma \vdash \mathrm{raise}\ \varepsilon' : A \cup_\star \{\varepsilon\}$. By Lemma 2(2), $\varepsilon' \in \mathrm{TopExc}(A \cup_\star \{\varepsilon\}) = \mathrm{TopExc}(A) \cup \{\varepsilon\}$. Since $\varepsilon' \neq \varepsilon$, $\varepsilon' \in \mathrm{TopExc}(A)$, so $\Gamma \vdash \mathrm{raise}\ \varepsilon' : A$ by Lemma 2(3).

5. **$M = \mathrm{try}\ V\ \mathrm{with}\ \varepsilon \mapsto N \to V$ ($V$ a regular value).**
   By Theorem 3.14(3), $\Gamma \vdash V : A \cup_\star \{\varepsilon\}$. By Lemma 6(2), $\Gamma \vdash V : A$.

6. **$M = \mathrm{rec}\ X\ Y\ 0 \to X$.**
   By Theorem 3.14(2) three times and Lemma 6(1), there exist $C_1, C_2, C_3$ and finite $\Delta, \Delta' \subseteq E$ such that $\Gamma \vdash X : C_1$, $\Gamma \vdash Y : C_2$, $\Gamma \vdash 0 : C_3$, and
   $$T_{\mathrm{rec}} \;\stackrel{\mathrm{def}}{=}\; \forall \alpha.\; (\alpha \cup_\star \Delta) \to (\mathbb{N}^\Delta \to \alpha \cup_\star \Delta \to \alpha \cup_\star \Delta) \to (\mathbb{N}^\Delta \cup_\star \Delta') \to (\alpha \cup_\star (\Delta \cup \Delta')) \;\le\; C_1 \to C_2 \to C_3 \to A.$$
   Apply Lemma 5 with $m = k = 3$, $(N_1, N_2, N_3) = (X, Y, 0)$, and $P = P_{\mathrm{term}}(X)$. For any type $W$ and finite $\Delta_1, \Delta_2, \Delta_3 \subseteq E$, setting $\Delta_{\mathrm{tot}} = \Delta_1 \cup \Delta_2 \cup \Delta_3$, if $\Gamma \vdash X : (W \cup_\star \Delta)^{\Delta_1}$, then by Lemma 1(6) and `subs`, $\Gamma \vdash X : (W \cup_\star (\Delta \cup \Delta'))^{\Delta_{\mathrm{tot}}}$. Hence $R^3(\emptyset, \emptyset, T_{\mathrm{rec}})$ holds, so Lemma 5(3) yields $R^3(\emptyset, \emptyset, C_1 \to C_2 \to C_3 \to A)$. Instantiating $\Delta_1 = \Delta_2 = \Delta_3 = \emptyset$ gives $\Gamma \vdash X : A$.

7. **$M = \mathrm{rec}\ X\ Y\ (S N) \to Y\ N\ (\mathrm{rec}\ X\ Y\ N)$.**
   As in (6), we obtain $C_1, C_2, C_3, \Delta, \Delta'$ with $\Gamma \vdash X : C_1$, $\Gamma \vdash Y : C_2$, $\Gamma \vdash S N : C_3$, and $T_{\mathrm{rec}} \le C_1 \to C_2 \to C_3 \to A$. Apply Lemma 5 with $m = k = 3$, $(N_1, N_2, N_3) = (X, Y, S N)$, and $P = P_{\mathrm{term}}(Y\ N\ (\mathrm{rec}\ X\ Y\ N))$. For any $W$ and finite $\Delta_1, \Delta_2, \Delta_3 \subseteq E$, assume:
   - $\Gamma \vdash X : (W \cup_\star \Delta)^{\Delta_1}$,
   - $\Gamma \vdash Y : (\mathbb{N}^\Delta \to W \cup_\star \Delta \to W \cup_\star \Delta)^{\Delta_2}$,
   - $\Gamma \vdash S N : (\mathbb{N}^\Delta \cup_\star \Delta')^{\Delta_3}$.
   Let $\Delta_{\mathrm{tot}} = \Delta_1 \cup \Delta_2 \cup \Delta_3$.
   - By `eq-uc` and `eq-cc`, $(\mathbb{N}^\Delta \cup_\star \Delta')^{\Delta_3} \mathrel{.=.} \mathbb{N}^{\Delta \cup \Delta_3} \cup_\star \Delta'$. Since $S N$ is a regular value, Lemma 6(2) (iterated over $\Delta'$) gives $\Gamma \vdash S N : \mathbb{N}^{\Delta \cup \Delta_3}$.
   - By Theorem 3.14(2) and Lemma 6(1), $\exists C_s$ with $\Gamma \vdash N : C_s$ and $\mathbb{N} \to \mathbb{N} \le C_s \to \mathbb{N}^{\Delta \cup \Delta_3}$. Apply Lemma 5 with $m = k = 1$, $N_1 = N$, and $R^0_\rho := P_{\mathrm{nat}}(N)$: $R^1(\emptyset, \emptyset, \mathbb{N} \to \mathbb{N})$ holds trivially, so $R^1(\emptyset, \emptyset, C_s \to \mathbb{N}^{\Delta \cup \Delta_3})$ holds; instantiating $\Delta' = \emptyset$ yields $P_{\mathrm{nat}}(N)(\emptyset, \emptyset, \mathbb{N}^{\Delta \cup \Delta_3})$, i.e., $\Gamma \vdash N : \mathbb{N}^{\Delta \cup \Delta_3} \le \mathbb{N}^{\Delta \cup \Delta_{\mathrm{tot}}}$.
   - By Lemma 1(6) and `eq-arrc`, `eq-cc`:
     $$\Gamma \vdash X : (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}, \qquad \Gamma \vdash Y : \mathbb{N}^{\Delta \cup \Delta_{\mathrm{tot}}} \to (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}} \to (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}.$$
   - By `rec` with the same $\Delta$ and with $\Delta' := \emptyset$, instantiated at $\alpha := W$ (`f-inst`), corrupted by $\Delta_{\mathrm{tot}}$ (`ex-cctx`), and simplified via `eq-arrc`, `eq-cc`, `eq-uc`, and Lemma 1(6) ($A \cup_\star \emptyset \mathrel{.=.} A$):
     $$\Gamma \vdash \mathrm{rec} : (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}} \to \bigl(\mathbb{N}^{\Delta \cup \Delta_{\mathrm{tot}}} \to (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}} \to (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}\bigr) \to \mathbb{N}^{\Delta \cup \Delta_{\mathrm{tot}}} \to (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}.$$
   - Three applications of `app` give $\Gamma \vdash \mathrm{rec}\ X\ Y\ N : (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}$, and two more give $\Gamma \vdash Y\ N\ (\mathrm{rec}\ X\ Y\ N) : (W \cup_\star \Delta)^{\Delta_{\mathrm{tot}}} \le (W \cup_\star (\Delta \cup \Delta'))^{\Delta_{\mathrm{tot}}}$.
   Thus $R^3(\emptyset, \emptyset, T_{\mathrm{rec}})$ holds, so Lemma 5(3) yields $\Gamma \vdash Y\ N\ (\mathrm{rec}\ X\ Y\ N) : A$.

8. **$M = \mathrm{rec}\ X\ Y\ (\mathrm{raise}\ \varepsilon) \to \mathrm{raise}\ \varepsilon$.**
   Same setup as (6) with $P = P_{\mathrm{term}}(\mathrm{raise}\ \varepsilon)$ and $N_3 = \mathrm{raise}\ \varepsilon$. If $\Gamma \vdash \mathrm{raise}\ \varepsilon : (\mathbb{N}^\Delta \cup_\star \Delta')^{\Delta_3}$, then by Lemma 2(2), $\varepsilon \in \Delta \cup \Delta' \cup \Delta_3 \subseteq \Delta \cup \Delta' \cup \Delta_{\mathrm{tot}} \subseteq \mathrm{TopExc}((W \cup_\star (\Delta \cup \Delta'))^{\Delta_{\mathrm{tot}}})$. By Lemma 2(3), $\Gamma \vdash \mathrm{raise}\ \varepsilon : (W \cup_\star (\Delta \cup \Delta'))^{\Delta_{\mathrm{tot}}}$. Lemma 5(3) gives $\Gamma \vdash \mathrm{raise}\ \varepsilon : A$.

9. **$M = \mathrm{list\ rec}\ X\ Y\ [\,] \to X$.**
   By Theorem 3.14(2) three times and Lemma 6(1), there exist $C_1, C_2, C_3, \Delta, \Delta'$ with $\Gamma \vdash X : C_1$, $\Gamma \vdash Y : C_2$, $\Gamma \vdash [\,] : C_3$, and
   $$T_{\mathrm{fold}} \;\stackrel{\mathrm{def}}{=}\; \forall \alpha.\,\forall \beta.\; (\alpha \cup_\star \Delta) \to (\beta^\Delta \to \beta\ \mathrm{list}^\Delta \to \alpha \cup_\star \Delta \to \alpha \cup_\star \Delta) \to (\beta\ \mathrm{list}^\Delta \cup_\star \Delta') \to (\alpha \cup_\star (\Delta \cup \Delta')) \;\le\; C_1 \to C_2 \to C_3 \to A.$$
   Identical to (6) with $P = P_{\mathrm{term}}(X)$ (quantifying over both $W_\alpha$ and $W_\beta$).

10. **$M = \mathrm{list\ rec}\ X\ Y\ (\mathrm{cons}\ E\ L) \to Y\ E\ L\ (\mathrm{list\ rec}\ X\ Y\ L)$.**
    Same setup as (9) with $N_3 = \mathrm{cons}\ E\ L$ and $P = P_{\mathrm{term}}(Y\ E\ L\ (\mathrm{list\ rec}\ X\ Y\ L))$. For any types $W_\alpha, W_\beta$ and finite $\Delta_1, \Delta_2, \Delta_3 \subseteq E$, let $\Delta_{\mathrm{tot}} = \Delta_1 \cup \Delta_2 \cup \Delta_3$ and assume:
    - $\Gamma \vdash X : (W_\alpha \cup_\star \Delta)^{\Delta_1}$,
    - $\Gamma \vdash Y : (W_\beta^\Delta \to W_\beta\ \mathrm{list}^\Delta \to W_\alpha \cup_\star \Delta \to W_\alpha \cup_\star \Delta)^{\Delta_2}$,
    - $\Gamma \vdash \mathrm{cons}\ E\ L : (W_\beta\ \mathrm{list}^\Delta \cup_\star \Delta')^{\Delta_3}$.
    - By `eq-uc`, `eq-cc`, and Lemma 6(2) (since $\mathrm{cons}\ E\ L$ is a regular value), $\Gamma \vdash \mathrm{cons}\ E\ L : (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_3}$.
    - By Theorem 3.14(2) twice and Lemma 6(1), $\exists C_a, C_b$ with $\Gamma \vdash E : C_a$, $\Gamma \vdash L : C_b$, and $\forall \gamma.\, \gamma \to \gamma\ \mathrm{list} \to \gamma\ \mathrm{list} \le C_a \to C_b \to (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_3}$.
    - Apply Lemma 5 with $m = k = 2$, $(N_1, N_2) = (E, L)$, and base predicate $R^0_\rho := \tilde{L}_\rho = P_{\mathrm{list}}(E, L)$: for any $W_\gamma, \Delta_a, \Delta_b$, if $\Gamma \vdash E : W_\gamma^{\Delta_a}$ and $\Gamma \vdash L : (W_\gamma\ \mathrm{list})^{\Delta_b}$, then by Lemma 1(6) both hold at $\Delta_a \cup \Delta_b$, establishing $\tilde{L}(\Delta_a \cup \Delta_b, \emptyset, W_\gamma\ \mathrm{list})$. Hence $R^2(\emptyset, \emptyset, \forall \gamma.\, \gamma \to \gamma\ \mathrm{list} \to \gamma\ \mathrm{list})$ holds, so Lemma 5(3) gives $R^2(\emptyset, \emptyset, C_a \to C_b \to (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_3})$. Instantiating $\Delta_a = \Delta_b = \emptyset$ yields $\tilde{L}(\emptyset, \emptyset, (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_3})$, i.e.:
      $$\Gamma \vdash E : W_\beta^{\Delta \cup \Delta_3} \le W_\beta^{\Delta \cup \Delta_{\mathrm{tot}}}, \qquad \Gamma \vdash L : (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_3} \le (W_\beta\ \mathrm{list})^{\Delta \cup \Delta_{\mathrm{tot}}}.$$
    - By `fold` with the same $\Delta$ and with $\Delta' := \emptyset$, instantiated at $\alpha := W_\alpha, \beta := W_\beta$, corrupted by $\Delta_{\mathrm{tot}}$ (`ex-cctx`), and simplified via `eq-arrc`, `eq-cc`, `eq-uc`, and Lemma 1(6):
      $$\Gamma \vdash \mathrm{list\ rec}\ X\ Y\ L : (W_\alpha \cup_\star \Delta)^{\Delta_{\mathrm{tot}}}.$$
    - By `app` three times (using Lemma 1(6), `eq-arrc`, `eq-cc` on $Y$),
      $$\Gamma \vdash Y\ E\ L\ (\mathrm{list\ rec}\ X\ Y\ L) : (W_\alpha \cup_\star \Delta)^{\Delta_{\mathrm{tot}}} \le (W_\alpha \cup_\star (\Delta \cup \Delta'))^{\Delta_{\mathrm{tot}}}.$$
    By Lemma 5(3), $\Gamma \vdash Y\ E\ L\ (\mathrm{list\ rec}\ X\ Y\ L) : A$.

11. **$M = \mathrm{list\ rec}\ X\ Y\ (\mathrm{raise}\ \varepsilon) \to \mathrm{raise}\ \varepsilon$.**
    Identical to (8) with $T_{\mathrm{fold}}$ and `list rec`.

### Part B: Context Congruence Rules (Figure 2, p. 7)

- **$M_1 N \succ M_1' N$ ($M_1 \succ M_1'$):** Theorem 3.14(2) gives $\Gamma \vdash M_1 : C \to A$ and $\Gamma \vdash N : C$; IH gives $\Gamma \vdash M_1' : C \to A$; `app` gives $\Gamma \vdash M_1' N : A$.
- **$M_1 N \succ M_1 N'$ ($N \succ N'$):** symmetric by Theorem 3.14(2), IH, and `app`.
- **$\lambda x.\, M_0 \succ \lambda x.\, M_0'$ ($M_0 \succ M_0'$):** Theorem 3.14(1) gives $\vec{\alpha} \notin \mathrm{FV}(\Gamma)$, $B$, $C$ with $\forall \vec{\alpha}.\, (B \to C) \le A$ and $\Gamma, x : B \vdash M_0 : C$. IH gives $\Gamma, x : B \vdash M_0' : C$. Applying `abs`, `gen` (for each $\alpha \in \vec{\alpha}$), and `subs` gives $\Gamma \vdash \lambda x.\, M_0' : A$.
- **$\mathrm{try}\ M_0\ \mathrm{with}\ \varepsilon \mapsto N \succ \mathrm{try}\ M_0'\ \mathrm{with}\ \varepsilon \mapsto N$ ($M_0 \succ M_0'$):** Theorem 3.14(3), IH, and `try`.
- **$\mathrm{try}\ M_0\ \mathrm{with}\ \varepsilon \mapsto N \succ \mathrm{try}\ M_0\ \mathrm{with}\ \varepsilon \mapsto N'$ ($N \succ N'$):** Theorem 3.14(3), IH, and `try`.

This completes the proof of the exact dichotomy for Subject Reduction in $Fx$. $\square$

---

## Verification

[verify.py](verify.py) (zero floats, zero `complex`, zero `/` or `//`, checked by its own static AST self-audit) executes:
- **Part 1 (literal Figure 3–4 refutation):** checks all 23 directed rules of strict `check_sub` (rejecting `ex-cctx`), checks non-vacuous $Q(T, \Gamma_c)$-preservation on all 16 literal-Figure-4 rules where $Q(\mathrm{LHS}, \emptyset)$ can be true (`q_true_hits >= 16`), checks $S^0$/$P_{\mathrm{arr}}$ preservation across literal-Figure-4 proofs (`p_arr_true_hits >= 12`), checks $Q(T_1, \emptyset) = \mathrm{true}$ vs. $Q(T_2, \emptyset) = \mathrm{false}$ and bounded `S^1`/`S^2` evaluation on $T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ and related closed types, verifies both the open term $w : T_1 \vdash_{\mathrm{lit}} (\lambda y.\, y)\, w : T_2$ and the closed term $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$ under strict `check_ty_lit` (no `ex-cctx`), and confirms their reducts are derivable once `ex-cctx` is added (and rejected by `check_ty_lit`).
- **Part 2 (repaired $Fx_{\mathrm{rep}} = Fx_{\mathrm{lit}} + \text{`ex-cctx`}$):** checks explicit proof objects covering all 24 directed rules of repaired Figure 4 (incl. `ex-cctx` and overlapping `eq-uc`) and all 13 typing rules of Figure 3; checks `TopExc` monotonicity and constructive Lemma 2(3) absorption; checks `HasBareVar` preservation; checks constructive Lemma 4(1), substitution commutation (4(2)), and **constructive Lemma 4(3) (`Strip_ε(a) ≤ Strip_ε(b)`)** across all non-bare-var subtyping proofs (incl. `ex-cctx` and overlapping `eq-uc` in both directions); checks substitution identity and Lemma 1(1)/(6) proofs; runs bounded symbolic clause checks of `r0_nat` (`ex-cctx`/`ex-uni`/`ex-corrupt`/`ex-noexc`), `r0_list` (`ex-lcor`/`ex-lctx` + `ex-cctx`), and `r1_eval` (`ex-arru`/`eq-arrc`/`f-distr`/`ex-cctx`); and builds + verifies explicit typing derivations of both $M$ and $M'$ across all 11 Figure 1 + 5 Figure 2 reduction pairs plus Section 4's `pred` example.
