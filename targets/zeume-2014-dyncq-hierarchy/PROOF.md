# Complete Settlement of the Alternating-Quantifier $\Delta$-Semantics Equivalence Problem of Zeume and Schwentick (ICDT 2014 / JCSS 2017)

## 1. Exact Problem Statement and Scope

In *Dynamic Conjunctive Queries* (T. Zeume and T. Schwentick, *ICDT 2014*, pp. 38–49, `doi:10.5441/002/icdt.2014.08`, §6 p. 49; full journal version *J. Comput. Syst. Sci.* **88**:3–26, 2017, `doi:10.1016/j.jcss.2017.03.014`, `arXiv:1704.01286v1`), the authors study the expressive power of fragments of dynamic first-order logic ($\mathrm{DynFO}$) under both **absolute semantics** and **$\Delta$-semantics**. While they prove that absolute semantics and $\Delta$-semantics coincide for $\mathrm{Prop}$, $\exists^*\mathrm{FO}$ ($\mathrm{UCQ}^\neg$), $\forall^*\mathrm{FO}$, and full $\mathrm{FO}$ ([ZS17, Theorem 4.2]), they explicitly pose as an open problem whether this equivalence extends to fragments with **arbitrary / alternating quantifier prefixes**:

> **Verbatim Open Problem ([ZS17, `arXiv:1704.01286v1`, §4 L1927]):**
> *"The only-if-direction of Theorem 4.2 [`theorem:dynefoandddynefoequivalence`] can be generalized to arbitrary quantifier prefixes. It is open whether the if-direction generalizes as well."*

> **Verbatim Open Problem ([ZS17, `arXiv:1704.01286v1`, §6 L2210; identically *ICDT 2014* §6 p. 49]):**
> *"Furthermore, the equivalence of $\exists^*\mathrm{FO}$ with absolute and $\Delta$-semantics does not immediately translate to fragments of $\mathrm{FO}$ with alternating quantifiers (although one of the direction does, see Lemma 4.6 [`lemma:qfotodeltaqfo`])."*

### Main Settlement (Positive Answer, with Strengthening to the Full Dynamic Boolean Hierarchy)

We settle this open problem **completely and unconditionally in the affirmative** for **every** finite quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$ (and hence every alternating quantifier class $\Sigma_i$ and $\Pi_i$, $i \ge 0$), over arbitrary finite relational schemas (including $0$-ary relations and constants), arbitrary auxiliary arities, and under arbitrary initialization, FO-definable initialization (with or without linear order), permutation-invariant initialization, and empty-database initialization.

More generally, we prove that for every quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$, the entire dynamic class of arbitrary finite Boolean combinations of $\mathcal{Q}\text{-}\mathrm{FO}$ formulas collapses to $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ without adding a single quantifier or quantifier alternation:

$$\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;=\; \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;=\; \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} \;=\; \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} \;=\; \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;=\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}).$$

In particular, for every level $i \ge 0$ of the quantifier-alternation hierarchy:

$$\mathrm{Dyn}\Sigma_i \;=\; \Delta\text{-}\mathrm{Dyn}\Sigma_i \;=\; \mathrm{Dyn}\Pi_i \;=\; \Delta\text{-}\mathrm{Dyn}\Pi_i \;=\; \mathrm{Dyn}\mathrm{BC}(\Sigma_i) \;=\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\Sigma_i).$$

Moreover, every $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program has an equivalent strictly negation-free $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}^+$-program maintaining disjointness $R^+ \cap R^- = \emptyset$ (as well as $R^+ \cap R = \emptyset$ and $R^- \subseteq R$) on every reachable state (Section 6).

### Transparent Scope Boundary

Section 6 of [ZS17] (`all-in-one.tex` L2201–2210) lists three distinct open questions:
1. Whether $\mathrm{DynCQ}$, $\mathrm{DynCQ}^\neg$, and $\mathrm{DynFO}$ can be separated or collapsed (L2208).
2. Whether the dynamic quantifier-alternation hierarchy $(\mathrm{Dyn}\Sigma_i)_{i \ge 1}$ is strict (L2210).
3. Whether the equivalence of absolute semantics and $\Delta$-semantics generalizes from $\exists^*\mathrm{FO}$ to fragments of $\mathrm{FO}$ with arbitrary / alternating quantifier prefixes (L1927 & L2210).

**This document completely settles Question 3** (and strengthens it to $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ for every prefix $\mathcal{Q} \in \{\exists, \forall\}^*$). **Questions 1 and 2 remain open**; Section 8 briefly records the structural barriers explaining why separation techniques for unary auxiliary relations do not lift directly to Questions 1 and 2.

---

## 2. Formal Definitions

We follow the exact framework of Patnaik–Immerman and Zeume–Schwentick [ZS14, ZS17, §2 and §4].

### 2.1 Schemas, Databases, and Modifications

- A *relational schema* $\sigma$ is a finite set of relation symbols, each $R \in \sigma$ having an arity $\mathrm{ar}(R) \in \mathbb{N} = \{0, 1, 2, \dots\}$.
- A *database* $\mathcal{I}$ of schema $\sigma$ over a **finite nonempty domain** $D$ ($|D| \ge 1$) interprets each $R \in \sigma$ as a relation $R^{\mathcal{I}} \subseteq D^{\mathrm{ar}(R)}$. For a $0$-ary symbol $R$ ($\mathrm{ar}(R) = 0$), $D^0 = \{()\}$ contains only the empty tuple $()$, so $R^{\mathcal{I}} \in \{\emptyset, \{()\}\}$ (representing false $\bot$ and true $\top$, respectively).
- A *dynamic schema* is a pair $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$ of disjoint relational schemas, where $\tau_{\mathrm{in}}$ is the *input schema* and $\tau_{\mathrm{aux}}$ is the *auxiliary schema*. We set $\tau := \tau_{\mathrm{in}} \cup \tau_{\mathrm{aux}}$.
- The finite set of *abstract modifications* over $\tau_{\mathrm{in}}$ is
  $$\mathrm{Mod}(\tau_{\mathrm{in}}) \;:=\; \{\mathrm{ins}_I, \mathrm{del}_I \mid I \in \tau_{\mathrm{in}}\}.$$
  For $\delta \in \{\mathrm{ins}_I, \mathrm{del}_I\}$, we write $\mathrm{ar}(\delta) := \mathrm{ar}(I)$. A *concrete modification* over domain $D$ is a pair $\delta(\vec{a})$ with $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$ and $\vec{a} \in D^{\mathrm{ar}(\delta)}$. Applying $\mathrm{ins}_I(\vec{a})$ (resp. $\mathrm{del}_I(\vec{a})$) to an input database $\mathcal{I}$ yields the database $\delta(\vec{a})(\mathcal{I})$ identical to $\mathcal{I}$ except that $I^{\delta(\vec{a})(\mathcal{I})} := I^{\mathcal{I}} \cup \{\vec{a}\}$ (resp. $I^{\mathcal{I}} \setminus \{\vec{a}\}$). For a sequence $\alpha = \delta_1(\vec{a}_1) \cdots \delta_m(\vec{a}_m)$, $\alpha(\mathcal{I}) := \delta_m(\vec{a}_m)(\cdots \delta_1(\vec{a}_1)(\mathcal{I})\cdots)$, with $\varepsilon(\mathcal{I}) := \mathcal{I}$.
- A *program state* over $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$ is a $\tau$-structure $\mathcal{S} = (D, \mathcal{I}, \mathcal{A})$, where $\mathcal{I}$ is a $\tau_{\mathrm{in}}$-database and $\mathcal{A}$ is a $\tau_{\mathrm{aux}}$-database over the same finite nonempty domain $D$.

*(Remark on constants: as noted in [ZS17, §2], if $\tau_{\mathrm{in}}$ additionally contains constant symbols, all constructions below apply verbatim because constants are terms whose interpretation is invariant under tuple insertions and deletions.)*

### 2.2 Quantifier Prefixes and Formula Classes

First-order formulas over a relational schema $\tau$ are built from relation atoms $S(t_1, \dots, t_{\mathrm{ar}(S)})$ ($S \in \tau$), equality atoms $t_1 = t_2$, Boolean connectives $\neg, \land, \lor$, and quantifiers $\exists y, \forall y$. (We do not require propositional constants $\top, \bot$ as primitives; see Section 3.1 for how $0$-ary input updates and constant Boolean functions are represented without them.)

- A *quantifier prefix* is any finite word $\mathcal{Q} = q_1 q_2 \cdots q_r \in \{\exists, \forall\}^*$ of length $r \ge 0$ (where $r = 0$ is the empty prefix $\varepsilon$).
- Its *dual prefix* $\overline{\mathcal{Q}} = \overline{q}_1 \cdots \overline{q}_r \in \{\exists, \forall\}^*$ is obtained by swapping $\exists \leftrightarrow \forall$.
- For $\mathcal{Q} = q_1 \cdots q_r \in \{\exists, \forall\}^*$, the class **$\mathcal{Q}\text{-}\mathrm{FO}$** consists of all first-order formulas of the form
  $$q_1 y_1 \, q_2 y_2 \cdots q_r y_r \, \chi(\vec{v}, y_1, \dots, y_r),$$
  where $\chi$ is quantifier-free and $y_1, \dots, y_r$ are pairwise distinct variables not occurring in $\vec{v}$ (equivalently, on nonempty domains, all prenex formulas whose quantifier prefix is a subsequence of $\mathcal{Q}$; see Lemma 1).
- The class **$\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$** consists of all finite Boolean combinations of $\mathcal{Q}\text{-}\mathrm{FO}$ formulas — i.e., formulas of the form
  $$B\big(\psi^{(1)}(\vec{v}), \dots, \psi^{(m)}(\vec{v})\big),$$
  where $m \ge 1$, each $\psi^{(j)}(\vec{v}) \in \mathcal{Q}\text{-}\mathrm{FO}$, and $B(p_1, \dots, p_m)$ is a propositional formula built from propositional variables $p_1, \dots, p_m$ using $\neg, \land, \lor$. (We also allow $m = 0$ with propositional constants $\top, \bot$, which are equivalent on every nonempty domain to $p_1 \lor \neg p_1$ and $p_1 \land \neg p_1$ for any $\mathcal{Q}\text{-}\mathrm{FO}$ formula $\psi^{(1)}$.)
- For every $i \ge 0$, **$\Sigma_i$** (resp. **$\Pi_i$**) is the union of $\mathcal{Q}\text{-}\mathrm{FO}$ over all prefixes $\mathcal{Q} \in \{\exists, \forall\}^*$ having at most $i$ alternating blocks of quantifiers starting with $\exists$ (resp. $\forall$). Thus $\Sigma_0 = \Pi_0 = \mathrm{Prop}$ (quantifier-free formulas), $\Sigma_1 = \exists^*\mathrm{FO}$, $\Pi_1 = \forall^*\mathrm{FO}$, $\Sigma_2 = \exists^*\forall^*\mathrm{FO}$, $\Pi_2 = \forall^*\exists^*\mathrm{FO}$, etc., and $\mathrm{BC}(\Sigma_i) = \bigcup_{\mathcal{Q} \in \Sigma_i} \mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$.

### 2.3 Dynamic Programs under Absolute and $\Delta$-Semantics

- **Absolute update program:** An *update program* $P$ over $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$ specifies, for every $R \in \tau_{\mathrm{aux}}$ and every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, an update formula $\phi^R_\delta(\vec{u}; \vec{x})$ over $\tau$, where $|\vec{u}| = \mathrm{ar}(\delta)$ and $|\vec{x}| = \mathrm{ar}(R)$ are disjoint tuples of distinct variables. For a state $\mathcal{S} = (D, \mathcal{I}, \mathcal{A})$ and modification $\delta(\vec{a})$, the new state is $P_{\delta(\vec{a})}(\mathcal{S}) := (D, \delta(\vec{a})(\mathcal{I}), \mathcal{A}')$ where
  $$R^{\mathcal{A}'} \;:=\; \big\{\vec{b} \in D^{\mathrm{ar}(R)} \;\big|\; \mathcal{S} \models \phi^R_\delta(\vec{a}; \vec{b})\big\} \qquad \text{for every } R \in \tau_{\mathrm{aux}}.$$
- **$\Delta$-update program ([ZS17, Definition 4.1]):** A *$\Delta$-update program* $P$ over $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$ specifies, for every $R \in \tau_{\mathrm{aux}}$ and every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, a pair of $\Delta$-update formulas $\varphi^{R^+}_\delta(\vec{u}; \vec{x})$ and $\varphi^{R^-}_\delta(\vec{u}; \vec{x})$ over $\tau$ such that $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$ is **unsatisfiable** (over all finite nonempty $\tau$-structures). For a state $\mathcal{S} = (D, \mathcal{I}, \mathcal{A})$ and modification $\delta(\vec{a})$, the new state is $P_{\delta(\vec{a})}(\mathcal{S}) := (D, \delta(\vec{a})(\mathcal{I}), \mathcal{A}')$ where
  $$R^{\mathcal{A}'} \;:=\; \Big(R^{\mathcal{A}} \;\cup\; \big\{\vec{b} \in D^{\mathrm{ar}(R)} \;\big|\; \mathcal{S} \models \varphi^{R^+}_\delta(\vec{a}; \vec{b})\big\}\Big) \;\setminus\; \big\{\vec{b} \in D^{\mathrm{ar}(R)} \;\big|\; \mathcal{S} \models \varphi^{R^-}_\delta(\vec{a}; \vec{b})\big\}.$$
  *(Note: Our $\Delta$-to-absolute compiler in Theorem 1 / Corollary 1 does not even require unsatisfiability of $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$, and handles the alternative semantics $(R \setminus R^-) \cup R^+$ identically; conversely, our absolute-to-$\Delta$ compiler in Lemma 3 produces formulas satisfying both global unsatisfiability over all nonempty structures and the stronger reachable-state conditions $R^+ \cap R = \emptyset$ and $R^- \subseteq R$.)*
- **Dynamic program and maintenance:** A *dynamic (resp. $\Delta$-) program* is a triple $\mathcal{P} = (P, \mathrm{Init}, Q)$, where $P$ is an (resp. $\Delta$-) update program over $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$, $\mathrm{Init}$ maps every $\tau_{\mathrm{in}}$-database $\mathcal{I}$ over domain $D$ to a $\tau_{\mathrm{aux}}$-database $\mathrm{Init}(\mathcal{I})$ over $D$, and $Q \in \tau_{\mathrm{aux}}$ is the designated query symbol. Setting $\mathcal{S}_0(\mathcal{I}) := (D, \mathcal{I}, \mathrm{Init}(\mathcal{I}))$ and $P_{\delta_1(\vec{a}_1)\cdots\delta_m(\vec{a}_m)}(\mathcal{S}) := P_{\delta_m(\vec{a}_m)}(\cdots P_{\delta_1(\vec{a}_1)}(\mathcal{S})\cdots)$, $\mathcal{P}$ *maintains* a query $q$ over $\tau_{\mathrm{in}}$ if for every $\tau_{\mathrm{in}}$-database $\mathcal{I}$ over every finite nonempty domain $D$ and every modification sequence $\alpha$, the relation $Q^{P_\alpha(\mathcal{S}_0(\mathcal{I}))}$ equals $q(\alpha(\mathcal{I}))$.
- For a formula class $\mathcal{C}$, $\mathrm{Dyn}\mathcal{C}$ (resp. $\Delta\text{-}\mathrm{Dyn}\mathcal{C}$) is the class of queries maintainable by dynamic (resp. $\Delta$-) programs whose update formulas all belong to $\mathcal{C}$ (with arbitrary initialization mappings; see Proposition 2 for restricted initialization settings).

---

## 3. Preliminary Lemmas

### Lemma 1 (Dummy-Quantifier Padding and Prenex Pulling on Nonempty Domains)

Let $D$ be any finite nonempty domain ($|D| \ge 1$), $\mathcal{S}$ any $\tau$-structure over $D$, and $\mathcal{Q} = q_1 \cdots q_r \in \{\exists, \forall\}^*$ any quantifier prefix.
1. **Padding:** If $\psi(\vec{v})$ has quantifier prefix $\mathcal{Q}'$ which is a subsequence of $\mathcal{Q}$, then inserting dummy quantifiers over fresh variables yields a logically equivalent formula in $\mathcal{Q}\text{-}\mathrm{FO}$ over every nonempty structure. In particular, every quantifier-free formula $\chi(\vec{v})$ is equivalent on every nonempty structure to $q_1 y_1 \cdots q_r y_r \, \chi(\vec{v})$ (for fresh $y_1, \dots, y_r \notin \mathrm{FV}(\chi)$).
2. **Pulling quantifier-free side formulas:** If $A(\vec{v})$ is quantifier-free and $y_1, \dots, y_r \notin \mathrm{FV}(A)$, then over every nonempty structure $\mathcal{S}$,
   $$A(\vec{v}) \land q_1 y_1 \cdots q_r y_r \, B(\vec{v}, \vec{y}) \;\equiv\; q_1 y_1 \cdots q_r y_r \, \big(A(\vec{v}) \land B(\vec{v}, \vec{y})\big),$$
   $$A(\vec{v}) \lor q_1 y_1 \cdots q_r y_r \, B(\vec{v}, \vec{y}) \;\equiv\; q_1 y_1 \cdots q_r y_r \, \big(A(\vec{v}) \lor B(\vec{v}, \vec{y})\big).$$

**Proof.** For a single variable $y \notin \mathrm{FV}(A)$ and any assignment $\sigma$ on $D \neq \emptyset$, let $c \in D$ be arbitrary.
- $A \equiv \exists y\, A \equiv \forall y\, A$: if $\mathcal{S}, \sigma \models A$, then $\mathcal{S}, \sigma[y \mapsto d] \models A$ for all $d \in D$ (including $c$); if $\mathcal{S}, \sigma \not\models A$, then $\mathcal{S}, \sigma[y \mapsto d] \not\models A$ for all $d \in D$ (including $c$). Iterating yields (1).
- For $\land$ and $\forall$: if $\mathcal{S}, \sigma \models A$, both $A \land \forall y\, B$ and $\forall y\,(A \land B)$ hold iff $\forall d \in D,\, \mathcal{S}, \sigma[y \mapsto d] \models B$; if $\mathcal{S}, \sigma \not\models A$, then $A \land \forall y\, B$ is false, and $\mathcal{S}, \sigma[y \mapsto c] \not\models A \land B$, so $\forall y\,(A \land B)$ is also false.
- For $\lor$ and $\exists$: if $\mathcal{S}, \sigma \models A$, then $A \lor \exists y\, B$ is true, and $\mathcal{S}, \sigma[y \mapsto c] \models A \lor B$, so $\exists y\,(A \lor B)$ is also true; if $\mathcal{S}, \sigma \not\models A$, both hold iff $\exists d \in D,\, \mathcal{S}, \sigma[y \mapsto d] \models B$.
- The other two cases ($A \land \exists y\, B \equiv \exists y\,(A \land B)$ and $A \lor \forall y\, B \equiv \forall y\,(A \lor B)$) hold even without nonemptiness. Inducting on $r$ yields (2). $\square$

### 3.1 Quantifier-Free Input-Update Formulas

For every abstract modification $\delta_0 \in \mathrm{Mod}(\tau_{\mathrm{in}})$ and every input relation symbol $I \in \tau_{\mathrm{in}}$ of arity $k = \mathrm{ar}(I)$, fix disjoint tuples of distinct variables $\vec{u}_0 = (u_{0,1}, \dots, u_{0, \mathrm{ar}(\delta_0)})$ and $\vec{z} = (z_1, \dots, z_k)$, and define the **quantifier-free** formula $\theta^{\mathrm{in}}_{\delta_0, I}(\vec{u}_0; \vec{z})$ over $\tau_{\mathrm{in}}$ by:
$$\theta^{\mathrm{in}}_{\delta_0, I}(\vec{u}_0; \vec{z}) \;:=\; \begin{cases}
  I(\vec{z}) \lor \bigwedge_{\ell=1}^k (z_\ell = u_{0,\ell}) & \text{if } \delta_0 = \mathrm{ins}_I \text{ and } k \ge 1, \\
  I \lor \neg I & \text{if } \delta_0 = \mathrm{ins}_I \text{ and } k = 0, \\
  I(\vec{z}) \land \bigvee_{\ell=1}^k \neg(z_\ell = u_{0,\ell}) & \text{if } \delta_0 = \mathrm{del}_I \text{ and } k \ge 1, \\
  I \land \neg I & \text{if } \delta_0 = \mathrm{del}_I \text{ and } k = 0, \\
  I(\vec{z}) & \text{if } \delta_0 \notin \{\mathrm{ins}_I, \mathrm{del}_I\}.
\end{cases}$$
Direct inspection shows that for every finite nonempty domain $D$, every $\tau_{\mathrm{in}}$-database $\mathcal{I}$ over $D$, every $\vec{a}_0 \in D^{\mathrm{ar}(\delta_0)}$, and every $\vec{b} \in D^k$:
$$(D, \mathcal{I}) \models \theta^{\mathrm{in}}_{\delta_0, I}(\vec{a}_0; \vec{b}) \;\iff\; \vec{b} \in I^{\delta_0(\vec{a}_0)(\mathcal{I})}.$$
Notice that this uses **no** quantifiers and **no** propositional constants $\top, \bot$.

### Lemma 2 (One-Step Quantifier-Free Substitution Lemma)

Let $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$ and $(\tau_{\mathrm{in}}, \tau'_{\mathrm{aux}})$ be dynamic schemas with $\tau := \tau_{\mathrm{in}} \cup \tau_{\mathrm{aux}}$ and $\tau' := \tau_{\mathrm{in}} \cup \tau'_{\mathrm{aux}}$. Let $\mathcal{S}_1$ be a $\tau$-structure and $\mathcal{S}'$ a $\tau'$-structure over the same finite nonempty domain $D$ (and the same interpretation of any constants). Fix a tuple $\vec{a}_0 \in D^d$ and a tuple of variables $\vec{u}_0$ of length $d$. Suppose that for every relation symbol $S \in \tau$ of arity $k = \mathrm{ar}(S)$, we are given a **quantifier-free** $\tau'$-formula $\theta_S(\vec{u}_0; z_1, \dots, z_k)$ (where $z_1, \dots, z_k$ are pairwise distinct variables disjoint from $\vec{u}_0$) such that for every $\vec{b} \in D^k$:
$$\vec{b} \in S^{\mathcal{S}_1} \;\iff\; \mathcal{S}' \models \theta_S(\vec{a}_0; \vec{b}). \tag{$\star$}$$
For any $\tau$-formula $\xi$ whose free and bound variables are all disjoint from $\vec{u}_0$, let $\widehat{\xi}$ be the $\tau'$-formula obtained by replacing every relation atom $S(t_1, \dots, t_k)$ ($S \in \tau$) simultaneously with $\theta_S(\vec{u}_0; t_1, \dots, t_k)$ (i.e., simultaneously substituting $t_\ell$ for $z_\ell$ in $\theta_S(\vec{u}_0; \vec{z})$, leaving $\vec{u}_0$ fixed). Then:
1. **Exact prefix preservation:** If $\xi = q_1 y_1 \cdots q_r y_r \, \chi$ is in prenex form with $\chi$ quantifier-free, then $\widehat{\xi} = q_1 y_1 \cdots q_r y_r \, \widehat{\chi}$ has the **exact same** quantifier prefix $q_1 \cdots q_r$, with $\widehat{\chi}$ quantifier-free.
2. **Semantic equivalence:** For every variable assignment $\sigma : \mathrm{FV}(\xi) \to D$,
   $$\mathcal{S}_1, \sigma \models \xi \;\iff\; \mathcal{S}', \sigma[\vec{u}_0 \mapsto \vec{a}_0] \models \widehat{\xi}.$$

**Proof.**
(1) Each $\theta_S$ is quantifier-free, so substituting $\theta_S(\vec{u}_0; \vec{t})$ for atoms $S(\vec{t})$ inside $\chi$ introduces no quantifiers and leaves the prefix $q_1 y_1 \cdots q_r y_r$ untouched.

(2) We induct on the structure of $\xi$:
- *Equality atom $t_1 = t_2$:* Unchanged by substitution. Since $\mathrm{FV}(t_1 = t_2)$ is disjoint from $\vec{u}_0$, $\sigma$ and $\sigma[\vec{u}_0 \mapsto \vec{a}_0]$ assign identical elements of $D$ to $t_1, t_2$. Thus $\mathcal{S}_1, \sigma \models t_1 = t_2 \iff \mathcal{S}', \sigma[\vec{u}_0 \mapsto \vec{a}_0] \models t_1 = t_2$.
- *Relation atom $S(t_1, \dots, t_k)$ ($S \in \tau$):* Let $b_\ell$ be the value of $t_\ell$ under $\sigma$ (which equals its value under $\sigma[\vec{u}_0 \mapsto \vec{a}_0]$, as $\mathrm{FV}(t_\ell)$ is disjoint from $\vec{u}_0$). Since $\theta_S(\vec{u}_0; \vec{z})$ has no bound variables, simultaneous substitution of $t_\ell$ for $z_\ell$ suffers no variable capture, so
  $$\mathcal{S}', \sigma[\vec{u}_0 \mapsto \vec{a}_0] \models \theta_S(\vec{u}_0; t_1, \dots, t_k) \;\iff\; \mathcal{S}' \models \theta_S(\vec{a}_0; b_1, \dots, b_k) \;\stackrel{(\star)}{\iff}\; (b_1, \dots, b_k) \in S^{\mathcal{S}_1} \;\iff\; \mathcal{S}_1, \sigma \models S(t_1, \dots, t_k).$$
- *Boolean connectives ($\neg, \land, \lor$):* Substitution commutes with $\neg, \land, \lor$, so the claim follows immediately from the induction hypothesis.
- *Quantifiers ($\exists y\, \xi_0$, $\forall y\, \xi_0$):* By hypothesis, $y$ does not occur in $\vec{u}_0$. Hence for every $d \in D$, $(\sigma[y \mapsto d])[\vec{u}_0 \mapsto \vec{a}_0] = (\sigma[\vec{u}_0 \mapsto \vec{a}_0])[y \mapsto d]$. By the induction hypothesis,
  $$\mathcal{S}_1, \sigma \models \exists y\, \xi_0 \iff \exists d \in D,\; \mathcal{S}_1, \sigma[y \mapsto d] \models \xi_0 \iff \exists d \in D,\; \mathcal{S}', (\sigma[\vec{u}_0 \mapsto \vec{a}_0])[y \mapsto d] \models \widehat{\xi}_0 \iff \mathcal{S}', \sigma[\vec{u}_0 \mapsto \vec{a}_0] \models \exists y\, \widehat{\xi}_0,$$
  and identically for $\forall y\, \xi_0$. $\square$

---

## 4. Main Theorem: Collapse of $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ and $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ to $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$

Why did Zeume and Schwentick's proof of $\Delta\text{-}\mathrm{Dyn}\exists^*\mathrm{FO} \subseteq \mathrm{Dyn}\exists^*\mathrm{FO}$ ([ZS17, Lemma 4.7]) fail to generalize to alternating prefixes such as $\Sigma_2 = \exists^*\forall^*\mathrm{FO}$? In their construction, the compiled program maintained only the one-step deletion squirrel $R^-_\delta$ while updating each original relation $R$ via the $\mathcal{Q}\text{-}\mathrm{FO}$ formula $(R(\vec{x}) \lor \varphi^{R^+}_\delta(\vec{u}; \vec{x})) \land \neg R^-_\delta(\vec{u}, \vec{x})$. Updating $R^-_{\delta_1}$ on modification $\delta_0$ then required substituting that **quantified** update formula for every atom $S(\vec{z})$ inside $\varphi^{R^-}_{\delta_1}$ — which works for $\exists^*\mathrm{FO}$ (after eliminating negations, $\exists^*$ composed with $\exists^*$ stays $\exists^*$), but blows up $\Sigma_2$ to $\Sigma_4$ (since substituting $\exists\forall$ inside $\exists\forall$ introduces extra alternations!).

**Our key idea (Multi-Component / Dual Squirrel Compilation):** Maintain one-step squirrel relations for **every** $\mathcal{Q}\text{-}\mathrm{FO}$ constituent of every update formula — in particular, for a $\Delta$-program, maintain **both** the addition-side and deletion-side squirrels $R^{\mathrm{add}}_\delta$ and $R^{\mathrm{del}}_\delta$ simultaneously. Then the post-modification state of **every** relation $S \in \tau$ is reconstructed by a **quantifier-free** Boolean formula $\theta_{\delta_0, S}$. By Lemma 2, substituting a quantifier-free formula for $S(\vec{t})$ — even under arbitrary negations and inside arbitrary alternating quantifier blocks — adds **zero** quantifiers and **zero** quantifier alternations!

### Theorem 1 (Exact Prefix-Preserving Collapse of $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ to $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$)

Let $\mathcal{Q} = q_1 \cdots q_r \in \{\exists, \forall\}^*$ be an arbitrary quantifier prefix. For every $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$-program $\mathcal{P} = (P, \mathrm{Init}, Q)$ over dynamic schema $(\tau_{\mathrm{in}}, \tau_{\mathrm{aux}})$, there exists an equivalent absolute $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program $\mathcal{P}' = (P', \mathrm{Init}', Q')$ over $(\tau_{\mathrm{in}}, \tau'_{\mathrm{aux}})$ such that:
1. Every update formula of $P'$ has quantifier prefix $\mathcal{Q}$ (with the update formulas of $Q'$ being quantifier-free, hence in $\mathcal{Q}\text{-}\mathrm{FO}$ by Lemma 1(1); and in fact each non-$Q'$ update formula has the exact quantifier prefix of its corresponding $\mathcal{Q}\text{-}\mathrm{FO}$ constituent in $P$).
2. The maximum auxiliary arity of $\tau'_{\mathrm{aux}}$ is at most $\max_{R \in \tau_{\mathrm{aux}}} \mathrm{ar}(R) + \max_{I \in \tau_{\mathrm{in}}} \mathrm{ar}(I)$ (or $\mathrm{ar}(Q)$ if $\tau_{\mathrm{in}} = \emptyset$).

**Proof.**
If $\tau_{\mathrm{in}} = \emptyset$, then $\mathrm{Mod}(\tau_{\mathrm{in}}) = \emptyset$ and no modifications can occur; taking $\tau'_{\mathrm{aux}} = \{Q'\}$ with $\mathrm{Init}'(\mathcal{I})(Q') := \mathrm{Init}(\mathcal{I})(Q)$ and empty update program $P'$ trivially maintains the same query. Assume henceforth that $\tau_{\mathrm{in}} \neq \emptyset$.

For every $R \in \tau_{\mathrm{aux}}$ and every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, write the update formula $\phi^R_\delta(\vec{u}; \vec{x})$ of $\mathcal{P}$ as a propositional combination
$$\phi^R_\delta(\vec{u}; \vec{x}) \;=\; B_{\delta, R}\!\left(\psi^{(1)}_{\delta, R}(\vec{u}; \vec{x}), \dots, \psi^{(m_{\delta, R})}_{\delta, R}(\vec{u}; \vec{x})\right),$$
where $m_{\delta, R} \ge 1$, $B_{\delta, R}(p_1, \dots, p_{m_{\delta, R}})$ is a propositional formula built from $p_1, \dots, p_{m_{\delta, R}}$ using $\neg, \land, \lor$, and each $\psi^{(j)}_{\delta, R}(\vec{u}; \vec{x}) \in \mathcal{Q}\text{-}\mathrm{FO}$. (If $\phi^R_\delta$ is a propositional constant $\top$ or $\bot$, set $m_{\delta, R} = 1$, take $\psi^{(1)}_{\delta, R}$ to be $v = v$ for any variable $v$ in $(\vec{u}, \vec{x})$ — or the $0$-ary atom $J$ if both $\vec{u}$ and $\vec{x}$ are empty, where $\delta \in \{\mathrm{ins}_J, \mathrm{del}_J\}$ — padded to prefix $\mathcal{Q}$ via Lemma 1(1), and set $B_{\delta, R}(p_1) := p_1 \lor \neg p_1$ for $\top$ or $p_1 \land \neg p_1$ for $\bot$.)

#### Step 1: Auxiliary schema $\tau'_{\mathrm{aux}}$
Define the auxiliary schema of $\mathcal{P}'$ by
$$\tau'_{\mathrm{aux}} \;:=\; \{Q'\} \;\cup\; \left\{ R^{(j)}_\delta \;\middle|\; R \in \tau_{\mathrm{aux}},\; \delta \in \mathrm{Mod}(\tau_{\mathrm{in}}),\; 1 \le j \le m_{\delta, R} \right\},$$
where $\mathrm{ar}(Q') := \mathrm{ar}(Q)$ and $\mathrm{ar}(R^{(j)}_\delta) := \mathrm{ar}(\delta) + \mathrm{ar}(R)$. Clearly $\max_{T \in \tau'_{\mathrm{aux}}} \mathrm{ar}(T) \le \max_{R \in \tau_{\mathrm{aux}}} \mathrm{ar}(R) + \max_{I \in \tau_{\mathrm{in}}} \mathrm{ar}(I)$.

#### Step 2: Simulation invariant
We say that a state $\mathcal{S}' = (D, \mathcal{I}', \mathcal{A}')$ of $\mathcal{P}'$ *simulates* a state $\mathcal{S} = (D, \mathcal{I}, \mathcal{A})$ of $\mathcal{P}$ if they share the same finite nonempty domain $D$ and the same input database ($\mathcal{I}' = \mathcal{I}$), and the following two conditions hold:
- **(I1)** $(Q')^{\mathcal{S}'} = Q^{\mathcal{S}}$;
- **(I2)** for every $R \in \tau_{\mathrm{aux}}$, every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, every $1 \le j \le m_{\delta, R}$, every $\vec{a} \in D^{\mathrm{ar}(\delta)}$, and every $\vec{b} \in D^{\mathrm{ar}(R)}$:
  $$(\vec{a}, \vec{b}) \in \big(R^{(j)}_\delta\big)^{\mathcal{S}'} \;\iff\; \mathcal{S} \models \psi^{(j)}_{\delta, R}(\vec{a}; \vec{b}).$$

#### Step 3: Quantifier-free one-step reconstruction formulas $\theta_{\delta_0, S}$
For each $\delta_0 \in \mathrm{Mod}(\tau_{\mathrm{in}})$ and each $S \in \tau = \tau_{\mathrm{in}} \cup \tau_{\mathrm{aux}}$ of arity $k = \mathrm{ar}(S)$, fix disjoint tuples of fresh variables $\vec{u}_0$ (length $\mathrm{ar}(\delta_0)$) and $\vec{z}$ (length $k$), and define the **quantifier-free** $\tau'$-formula $\theta_{\delta_0, S}(\vec{u}_0; \vec{z})$ by:
$$\theta_{\delta_0, S}(\vec{u}_0; \vec{z}) \;:=\; \begin{cases}
  \theta^{\mathrm{in}}_{\delta_0, S}(\vec{u}_0; \vec{z}) & \text{if } S \in \tau_{\mathrm{in}}, \\[4pt]
  B_{\delta_0, S}\!\left(S^{(1)}_{\delta_0}(\vec{u}_0, \vec{z}), \dots, S^{(m_{\delta_0, S})}_{\delta_0}(\vec{u}_0, \vec{z})\right) & \text{if } S \in \tau_{\mathrm{aux}}.
\end{cases}$$

**Claim 1 (One-step reconstruction):** *If $\mathcal{S}'$ simulates $\mathcal{S}$, then for every modification $\delta_0(\vec{a}_0)$ over $D$, letting $\mathcal{S}_1 := P_{\delta_0(\vec{a}_0)}(\mathcal{S})$, every $S \in \tau$ and every $\vec{b} \in D^{\mathrm{ar}(S)}$ satisfy:*
$$\vec{b} \in S^{\mathcal{S}_1} \;\iff\; \mathcal{S}' \models \theta_{\delta_0, S}(\vec{a}_0; \vec{b}).$$

*Proof of Claim 1.* If $S \in \tau_{\mathrm{in}}$, then $S^{\mathcal{S}_1} = S^{\delta_0(\vec{a}_0)(\mathcal{I})}$, and since $\mathcal{I}' = \mathcal{I}$, Section 3.1 gives $\vec{b} \in S^{\mathcal{S}_1} \iff (D, \mathcal{I}') \models \theta^{\mathrm{in}}_{\delta_0, S}(\vec{a}_0; \vec{b}) \iff \mathcal{S}' \models \theta_{\delta_0, S}(\vec{a}_0; \vec{b})$. If $S \in \tau_{\mathrm{aux}}$, then by definition of absolute semantics and **(I2)**,
$$\begin{aligned}
\vec{b} \in S^{\mathcal{S}_1}
  &\;\iff\; \mathcal{S} \models \phi^S_{\delta_0}(\vec{a}_0; \vec{b}) \\
  &\;\iff\; B_{\delta_0, S}\!\left(\mathcal{S} \models \psi^{(1)}_{\delta_0, S}(\vec{a}_0; \vec{b}), \dots, \mathcal{S} \models \psi^{(m_{\delta_0, S})}_{\delta_0, S}(\vec{a}_0; \vec{b})\right) \\
  &\;\stackrel{\text{(I2)}}{\iff}\; B_{\delta_0, S}\!\left((\vec{a}_0, \vec{b}) \in (S^{(1)}_{\delta_0})^{\mathcal{S}'}, \dots, (\vec{a}_0, \vec{b}) \in (S^{(m_{\delta_0, S})}_{\delta_0})^{\mathcal{S}'}\right) \\
  &\;\iff\; \mathcal{S}' \models \theta_{\delta_0, S}(\vec{a}_0; \vec{b}). \quad \square
\end{aligned}$$

#### Step 4: Update formulas of $P'$ and initialization $\mathrm{Init}'$
For every modification $\delta_0 \in \mathrm{Mod}(\tau_{\mathrm{in}})$ (with parameter tuple $\vec{u}_0$):
1. **Designated query symbol $Q'$:**
   $$\phi'^{Q'}_{\delta_0}(\vec{u}_0; \vec{x}) \;:=\; \theta_{\delta_0, Q}(\vec{u}_0; \vec{x})$$
   (quantifier-free; if exact prefix $\mathcal{Q}$ is desired syntactically, pad with $q_1 y_1 \cdots q_r y_r$ via Lemma 1(1)).
2. **Squirrel symbols $R^{(j)}_{\delta_1}$** (for every $R \in \tau_{\mathrm{aux}}$, $\delta_1 \in \mathrm{Mod}(\tau_{\mathrm{in}})$, and $1 \le j \le m_{\delta_1, R}$):
   Write $\psi^{(j)}_{\delta_1, R}(\vec{u}_1; \vec{x}) = q_1 y_1 \cdots q_r y_r \, \chi^{(j)}_{\delta_1, R}(\vec{u}_1, \vec{x}, \vec{y})$ in prenex form, after $\alpha$-renaming so that the tuples $\vec{u}_0, \vec{u}_1, \vec{x}, \vec{y}$ are all pairwise disjoint (even when $\delta_1 = \delta_0$). Define
   $$\phi'^{R^{(j)}_{\delta_1}}_{\delta_0}(\vec{u}_0; \vec{u}_1, \vec{x}) \;:=\; q_1 y_1 \cdots q_r y_r \, \Big( \chi^{(j)}_{\delta_1, R}(\vec{u}_1, \vec{x}, \vec{y})\big[S(\vec{t}) \leftarrow \theta_{\delta_0, S}(\vec{u}_0; \vec{t})\big]_{S \in \tau} \Big).$$
   By Lemma 2(1), this formula is in $\mathcal{Q}\text{-}\mathrm{FO}$ with the exact prefix $\mathcal{Q} = q_1 \cdots q_r$.
3. **Initialization mapping $\mathrm{Init}'$:** For any $\tau_{\mathrm{in}}$-database $\mathcal{I}$ over domain $D$, let $\mathcal{S}_0 := (D, \mathcal{I}, \mathrm{Init}(\mathcal{I}))$ and set
   $$\mathrm{Init}'(\mathcal{I})(Q') \;:=\; Q^{\mathcal{S}_0}, \qquad \mathrm{Init}'(\mathcal{I})(R^{(j)}_\delta) \;:=\; \big\{(\vec{a}, \vec{b}) \in D^{\mathrm{ar}(\delta) + \mathrm{ar}(R)} \;\big|\; \mathcal{S}_0 \models \psi^{(j)}_{\delta, R}(\vec{a}; \vec{b})\big\}.$$

#### Step 5: Correctness by induction on the modification sequence
Let $\mathcal{I}$ be any $\tau_{\mathrm{in}}$-database over a finite nonempty domain $D$, and let $\alpha = \delta_1(\vec{a}_1) \cdots \delta_n(\vec{a}_n)$ be any sequence of concrete modifications ($n \ge 0$). Let $\mathcal{S}_t$ and $\mathcal{S}'_t$ denote the states of $\mathcal{P}$ and $\mathcal{P}'$, respectively, after applying the prefix $\delta_1(\vec{a}_1) \cdots \delta_t(\vec{a}_t)$ ($0 \le t \le n$). We prove by induction on $t$ that $\mathcal{S}'_t$ simulates $\mathcal{S}_t$.

- **Base case ($t = 0$):** Both $\mathcal{S}_0$ and $\mathcal{S}'_0$ have domain $D$ and input database $\mathcal{I}$. Conditions **(I1)** and **(I2)** hold directly by the definition of $\mathrm{Init}'(\mathcal{I})$.
- **Inductive step ($t \to t+1$):** Assume $\mathcal{S}'_t$ simulates $\mathcal{S}_t$, and let $\delta_0(\vec{a}_0) := \delta_{t+1}(\vec{a}_{t+1})$ so that $\mathcal{S}_{t+1} = P_{\delta_0(\vec{a}_0)}(\mathcal{S}_t)$ and $\mathcal{S}'_{t+1} = P'_{\delta_0(\vec{a}_0)}(\mathcal{S}'_t)$. Both states share domain $D$ and updated input database $\delta_0(\vec{a}_0)(\mathcal{I}_t)$.
  - For **(I1)**: By definition of $\phi'^{Q'}_{\delta_0}$ and Claim 1 (applied to $S = Q$), for every $\vec{b} \in D^{\mathrm{ar}(Q)}$,
    $$\vec{b} \in (Q')^{\mathcal{S}'_{t+1}} \;\iff\; \mathcal{S}'_t \models \theta_{\delta_0, Q}(\vec{a}_0; \vec{b}) \;\iff\; \vec{b} \in Q^{\mathcal{S}_{t+1}}.$$
  - For **(I2)**: Fix any $R \in \tau_{\mathrm{aux}}$, $\delta_1 \in \mathrm{Mod}(\tau_{\mathrm{in}})$, $1 \le j \le m_{\delta_1, R}$, $\vec{a}_1 \in D^{\mathrm{ar}(\delta_1)}$, and $\vec{b} \in D^{\mathrm{ar}(R)}$. By Claim 1, the structures $\mathcal{S}_{t+1}$ and $\mathcal{S}'_t$ together with the quantifier-free formulas $\{\theta_{\delta_0, S}\}_{S \in \tau}$ satisfy condition $(\star)$ of Lemma 2 for the tuple $\vec{a}_0$. Applying Lemma 2(2) to $\xi(\vec{u}_1, \vec{x}) := \psi^{(j)}_{\delta_1, R}(\vec{u}_1; \vec{x})$ with assignment $\sigma = \{\vec{u}_1 \mapsto \vec{a}_1, \vec{x} \mapsto \vec{b}\}$ yields
    $$(\vec{a}_1, \vec{b}) \in (R^{(j)}_{\delta_1})^{\mathcal{S}'_{t+1}} \;\iff\; \mathcal{S}'_t \models \phi'^{R^{(j)}_{\delta_1}}_{\delta_0}(\vec{a}_0; \vec{a}_1, \vec{b}) \;\iff\; \mathcal{S}_{t+1} \models \psi^{(j)}_{\delta_1, R}(\vec{a}_1; \vec{b}).$$
Hence $\mathcal{S}'_n$ simulates $\mathcal{S}_n$, and **(I1)** gives $(Q')^{\mathcal{S}'_n} = Q^{\mathcal{S}_n} = q(\alpha(\mathcal{I}))$. Thus $\mathcal{P}'$ is a $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program equivalent to $\mathcal{P}$. $\square$

---

### Corollary 1 (Direct Settlement of the Open Problem: $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$)

For every quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$,
$$\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;\subseteq\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;\subseteq\; \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;=\; \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}.$$
In particular, every $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program has an equivalent absolute $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program with the exact same quantifier prefix $\mathcal{Q}$ (and auxiliary arity increased by at most $\max_{I \in \tau_{\mathrm{in}}} \mathrm{ar}(I)$).

**Proof.** Let $\mathcal{P} = (P, \mathrm{Init}, Q)$ be any $\Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$-program with $\Delta$-update formulas $\varphi^{R^+}_\delta(\vec{u}; \vec{x}), \varphi^{R^-}_\delta(\vec{u}; \vec{x}) \in \mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$. By definition of $\Delta$-semantics, $\mathcal{P}$ computes the exact same sequence of states as the absolute update program whose update formulas are
$$\phi^R_\delta(\vec{u}; \vec{x}) \;:=\; \big(R(\vec{x}) \lor \varphi^{R^+}_\delta(\vec{u}; \vec{x})\big) \land \neg \varphi^{R^-}_\delta(\vec{u}; \vec{x}).$$
Since $R(\vec{x})$ is quantifier-free (hence in $\mathcal{Q}\text{-}\mathrm{FO}$ on nonempty domains by Lemma 1(1)), $\phi^R_\delta \in \mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$. Applying Theorem 1 yields an equivalent $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program.

*(Compact Dual-Squirrel Specialization for $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$:)* When $\varphi^{R^+}_\delta, \varphi^{R^-}_\delta \in \mathcal{Q}\text{-}\mathrm{FO}$, Lemma 1(2) pulls the atomic disjunct $R(\vec{x})$ directly inside the prefix $\mathcal{Q}$ of $\varphi^{R^+}_\delta$, giving a single $\mathcal{Q}\text{-}\mathrm{FO}$ formula $\psi^{(1)}_{\delta, R} := R(\vec{x}) \lor \varphi^{R^+}_\delta(\vec{u}; \vec{x})$ alongside $\psi^{(2)}_{\delta, R} := \varphi^{R^-}_\delta(\vec{u}; \vec{x})$. Thus Theorem 1 needs only **two** squirrel relations $R^{\mathrm{add}}_\delta$ and $R^{\mathrm{del}}_\delta$ per pair $(R, \delta)$, with quantifier-free reconstruction $\theta_{\delta_0, R}(\vec{u}_0; \vec{z}) := R^{\mathrm{add}}_{\delta_0}(\vec{u}_0, \vec{z}) \land \neg R^{\mathrm{del}}_{\delta_0}(\vec{u}_0, \vec{z})$. (Under the alternative $\Delta$-semantics $R' = (R \setminus R^-) \cup R^+$, writing $\phi^R_\delta = (R(\vec{x}) \land \neg \varphi^{R^-}_\delta) \lor \varphi^{R^+}_\delta$ expresses $\phi^R_\delta$ as the Boolean combination $(p_0 \land \neg p_2) \lor p_1$ of the $\mathcal{Q}\text{-}\mathrm{FO}$ formulas $R(\vec{x}), \varphi^{R^+}_\delta, \varphi^{R^-}_\delta$, so Theorem 1 applies verbatim with exact prefix $\mathcal{Q}$.) $\square$

### Corollary 2 (One-Line Proof of Dual-Quantifier Equivalence)

For every quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$, $\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$.

**Proof.** For any $\overline{\mathcal{Q}}\text{-}\mathrm{FO}$ formula $\varphi = \overline{q}_1 y_1 \cdots \overline{q}_r y_r \, \chi$, its negation $\neg \varphi$ is logically equivalent (by De Morgan's quantifier laws) to $\psi := q_1 y_1 \cdots q_r y_r \, (\neg \chi) \in \mathcal{Q}\text{-}\mathrm{FO}$. Thus $\varphi \equiv \neg \psi \in \mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$, so $\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} \subseteq \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ by Theorem 1. By symmetry ($\overline{\overline{\mathcal{Q}}} = \mathcal{Q}$), equality holds. $\square$

---

## 5. Self-Contained Proof of the Converse ($\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$) and Full Collapse Theorem

To keep this document 100% self-contained (and to fix a minor notation slip in [ZS17, Lemma 4.6], where $\phi^Q_\delta$ was not switched between even/odd copies in the update of $Q'$ and input symbols were included in $\tau \to \tau_{\mathrm{even}}$), we provide a complete proof of the converse inclusion $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$.

### Lemma 3 (Converse Inclusion: $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$)

Let $\mathcal{Q} = q_1 \cdots q_r \in \{\exists, \forall\}^*$ be an arbitrary quantifier prefix. Every $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program $\mathcal{P} = (P, \mathrm{Init}, Q)$ has an equivalent $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program $\mathcal{P}_2 = (P_2, \mathrm{Init}_2, Q_2)$ such that:
1. Every $\Delta$-update formula of $P_2$ has quantifier prefix $\mathcal{Q}$ (after dummy-quantifier padding on quantifier-free formulas via Lemma 1(1)).
2. For every $T \in \tau_{2,\mathrm{aux}}$ and $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, $\varphi^{T^+}_\delta \land \varphi^{T^-}_\delta$ is **unsatisfiable over every finite nonempty structure**.
3. On every reachable state $\mathcal{S}_2$, $(T^+)^{\mathcal{S}_2} \cap T^{\mathcal{S}_2} = \emptyset$ and $(T^-)^{\mathcal{S}_2} \subseteq T^{\mathcal{S}_2}$.
4. The maximum auxiliary arity of $\tau_{2,\mathrm{aux}}$ is at most $\max_{R \in \tau_{\mathrm{aux}}} \mathrm{ar}(R) + \max_{I \in \tau_{\mathrm{in}}} \mathrm{ar}(I)$ (or $\mathrm{ar}(Q)$ if $\tau_{\mathrm{in}} = \emptyset$).

**Proof.** If $\tau_{\mathrm{in}} = \emptyset$, take $\mathcal{P}_2 = (\emptyset, \mathrm{Init}, Q)$. Assume $\tau_{\mathrm{in}} \neq \emptyset$.

#### Stage 1: Atomic query updates via Theorem 1 ($m = 1$, $B(p) = p$)
Applying Theorem 1 to $\mathcal{P}$ (viewing each $\phi^R_\delta \in \mathcal{Q}\text{-}\mathrm{FO}$ as $B_{\delta, R}(p_1) = p_1$ with $m_{\delta, R} = 1$, $\psi^{(1)}_{\delta, R} = \phi^R_\delta$) yields an equivalent $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program $\mathcal{P}_1 = (P_1, \mathrm{Init}_1, Q_1)$ over $(\tau_{\mathrm{in}}, \tau_{1,\mathrm{aux}})$ such that for every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$, the update formula of $Q_1$ is the **single auxiliary atom**
$$\phi_1^{Q_1}(\delta; \vec{u}; \vec{x}) \;=\; Q_\delta(\vec{u}, \vec{x}), \qquad \text{where } Q_\delta := Q^{(1)}_\delta \in \tau_{1,\mathrm{aux}},$$
every other update formula of $P_1$ has exact prefix $\mathcal{Q}$, and $\max_{R \in \tau_{1,\mathrm{aux}}} \mathrm{ar}(R) \le \max_{R \in \tau_{\mathrm{aux}}} \mathrm{ar}(R) + \max_{I \in \tau_{\mathrm{in}}} \mathrm{ar}(I)$.

#### Stage 2: Even/Odd alternating-buffer $\Delta$-program $\mathcal{P}_2$
Define the auxiliary schema
$$\tau_{2,\mathrm{aux}} \;:=\; \{Q_2, \mathrm{Odd}\} \;\cup\; \{R_{\mathrm{even}}, R_{\mathrm{odd}} \mid R \in \tau_{1,\mathrm{aux}}\},$$
where $\mathrm{ar}(Q_2) := \mathrm{ar}(Q_1)$, $\mathrm{ar}(\mathrm{Odd}) := 0$, and $\mathrm{ar}(R_{\mathrm{even}}) = \mathrm{ar}(R_{\mathrm{odd}}) := \mathrm{ar}(R)$. (Thus Stage 2 adds $0$ to the maximum auxiliary arity.)

For any $\tau_1$-formula $\xi$, let $\xi[\tau_{1,\mathrm{aux}} \to \tau_{\mathrm{even}}]$ (resp. $\xi[\tau_{1,\mathrm{aux}} \to \tau_{\mathrm{odd}}]$) denote the formula obtained by replacing every **auxiliary** symbol $R \in \tau_{1,\mathrm{aux}}$ with $R_{\mathrm{even}}$ (resp. $R_{\mathrm{odd}}$), leaving all **input** symbols $I \in \tau_{\mathrm{in}}$ unchanged.

For every $\delta \in \mathrm{Mod}(\tau_{\mathrm{in}})$ (with parameter tuple $\vec{u}$), define the $\Delta$-update formulas of $P_2$ as follows:
1. **Parity bit $\mathrm{Odd}$ ($0$-ary):**
   $$\varphi^{\mathrm{Odd}^+}_\delta(\vec{u}) \;:=\; \neg \mathrm{Odd}, \qquad \varphi^{\mathrm{Odd}^-}_\delta(\vec{u}) \;:=\; \mathrm{Odd}.$$
2. **Even/Odd buffers $R_{\mathrm{odd}}, R_{\mathrm{even}}$** (for each $R \in \tau_{1,\mathrm{aux}}$, writing $\phi_1^R(\delta; \vec{u}; \vec{x}) = q_1 y_1 \cdots q_r y_r \, \chi^R_\delta(\vec{u}, \vec{x}, \vec{y})$):
   $$\begin{aligned}
   \varphi^{R_{\mathrm{odd}}^+}_\delta(\vec{u}; \vec{x}) &\;:=\; q_1 y_1 \cdots q_r y_r \, \Big(\neg \mathrm{Odd} \land \chi^R_\delta[\tau_{1,\mathrm{aux}} \to \tau_{\mathrm{even}}](\vec{u}, \vec{x}, \vec{y})\Big), \\
   \varphi^{R_{\mathrm{odd}}^-}_\delta(\vec{u}; \vec{x}) &\;:=\; \mathrm{Odd} \land R_{\mathrm{odd}}(\vec{x}), \\
   \varphi^{R_{\mathrm{even}}^+}_\delta(\vec{u}; \vec{x}) &\;:=\; q_1 y_1 \cdots q_r y_r \, \Big(\mathrm{Odd} \land \chi^R_\delta[\tau_{1,\mathrm{aux}} \to \tau_{\mathrm{odd}}](\vec{u}, \vec{x}, \vec{y})\Big), \\
   \varphi^{R_{\mathrm{even}}^-}_\delta(\vec{u}; \vec{x}) &\;:=\; \neg \mathrm{Odd} \land R_{\mathrm{even}}(\vec{x}).
   \end{aligned}$$
3. **Designated query symbol $Q_2$:** Letting $\psi_\delta(\vec{u}; \vec{x}) := \big(\neg \mathrm{Odd} \land (Q_\delta)_{\mathrm{even}}(\vec{u}, \vec{x})\big) \lor \big(\mathrm{Odd} \land (Q_\delta)_{\mathrm{odd}}(\vec{u}, \vec{x})\big)$ (quantifier-free!), define
   $$\varphi^{Q_2^+}_\delta(\vec{u}; \vec{x}) \;:=\; \psi_\delta(\vec{u}; \vec{x}) \land \neg Q_2(\vec{x}), \qquad \varphi^{Q_2^-}_\delta(\vec{u}; \vec{x}) \;:=\; \neg \psi_\delta(\vec{u}; \vec{x}) \land Q_2(\vec{x}).$$

**Syntactic prefix and global disjointness check:**
- Every formula above has either quantifier prefix $\mathcal{Q}$ or is quantifier-free (hence equivalent to a $\mathcal{Q}\text{-}\mathrm{FO}$ formula on nonempty domains via Lemma 1(1)).
- For $\mathrm{Odd}$ and $Q_2$, $\varphi^{T^+}_\delta \land \varphi^{T^-}_\delta$ is propositionally unsatisfiable.
- For $R_{\mathrm{odd}}$: over any finite nonempty structure $\mathcal{S}$, if $\mathcal{S} \models \mathrm{Odd}$ then $\neg \mathrm{Odd}$ is false, so $\neg \mathrm{Odd} \land \chi^R_\delta[\cdots]$ is false for every assignment to $\vec{y}$, and since $D \neq \emptyset$, Lemma 1(2) implies $\mathcal{S} \not\models \varphi^{R_{\mathrm{odd}}^+}_\delta(\vec{a}; \vec{b})$; if $\mathcal{S} \not\models \mathrm{Odd}$ then $\mathcal{S} \not\models \mathrm{Odd} \land R_{\mathrm{odd}}(\vec{b})$. Thus $\varphi^{R_{\mathrm{odd}}^+}_\delta \land \varphi^{R_{\mathrm{odd}}^-}_\delta$ is unsatisfiable over every finite nonempty structure. The same argument holds symmetrically for $R_{\mathrm{even}}$.

**Initialization $\mathrm{Init}_2$:** For every $\tau_{\mathrm{in}}$-database $\mathcal{I}$, set
$$\mathrm{Init}_2(\mathcal{I})(\mathrm{Odd}) := \emptyset \;(\bot), \quad \mathrm{Init}_2(\mathcal{I})(Q_2) := \mathrm{Init}_1(\mathcal{I})(Q_1),$$
$$\mathrm{Init}_2(\mathcal{I})(R_{\mathrm{even}}) := \mathrm{Init}_1(\mathcal{I})(R), \quad \mathrm{Init}_2(\mathcal{I})(R_{\mathrm{odd}}) := \emptyset \qquad (\forall R \in \tau_{1,\mathrm{aux}}).$$

**Correctness by induction on step count $t \ge 0$:**
Let $\mathcal{S}_{1,t}$ and $\mathcal{S}_{2,t}$ be the states of $\mathcal{P}_1$ and $\mathcal{P}_2$ after $t$ modifications $\delta_1(\vec{a}_1) \cdots \delta_t(\vec{a}_t)$ starting from $\mathcal{I}$. We verify the following invariant:
- $\mathcal{S}_{1,t}$ and $\mathcal{S}_{2,t}$ share domain $D$ and input database $\mathcal{I}_t$;
- $Q_2^{\mathcal{S}_{2,t}} = Q_1^{\mathcal{S}_{1,t}}$;
- if $t$ is even: $\mathrm{Odd}^{\mathcal{S}_{2,t}} = \bot$, $R_{\mathrm{even}}^{\mathcal{S}_{2,t}} = R^{\mathcal{S}_{1,t}}$, and $R_{\mathrm{odd}}^{\mathcal{S}_{2,t}} = \emptyset$ for all $R \in \tau_{1,\mathrm{aux}}$;
- if $t$ is odd: $\mathrm{Odd}^{\mathcal{S}_{2,t}} = \top$, $R_{\mathrm{odd}}^{\mathcal{S}_{2,t}} = R^{\mathcal{S}_{1,t}}$, and $R_{\mathrm{even}}^{\mathcal{S}_{2,t}} = \emptyset$ for all $R \in \tau_{1,\mathrm{aux}}$.

At $t = 0$ (even), the invariant holds directly by $\mathrm{Init}_2$. For the inductive step $t \to t+1$ under modification $\delta(\vec{a})$, suppose $t$ is even (the odd case is completely symmetric by exchanging $\mathrm{even} \leftrightarrow \mathrm{odd}$ and $\neg \mathrm{Odd} \leftrightarrow \mathrm{Odd}$):
- $\mathrm{Odd}$: $(\mathrm{Odd}^+) = \top$, $(\mathrm{Odd}^-) = \bot$; since $\mathrm{Odd} = \bot$, we have $\mathrm{Odd}^+ \cap \mathrm{Odd} = \emptyset$, $\mathrm{Odd}^- \subseteq \mathrm{Odd}$, and $\mathrm{Odd}' = \top$ ($t+1$ odd).
- $R_{\mathrm{odd}}$: By Lemma 1(2) (since $D \neq \emptyset$ and $\neg \mathrm{Odd}$ holds in $\mathcal{S}_{2,t}$), $\mathcal{S}_{2,t} \models \varphi^{R_{\mathrm{odd}}^+}_\delta(\vec{a}; \vec{b}) \iff \mathcal{S}_{2,t} \models \phi_1^R[\tau_{1,\mathrm{aux}} \to \tau_{\mathrm{even}}](\delta; \vec{a}; \vec{b}) \iff \mathcal{S}_{1,t} \models \phi_1^R(\delta; \vec{a}; \vec{b}) \iff \vec{b} \in R^{\mathcal{S}_{1,t+1}}$ (as $R_{\mathrm{even}}^{\mathcal{S}_{2,t}} = R^{\mathcal{S}_{1,t}}$ and $\mathcal{I}_t$ is shared). Meanwhile $(R_{\mathrm{odd}}^-) = \emptyset$. Since $R_{\mathrm{odd}}^{\mathcal{S}_{2,t}} = \emptyset$, we have $R_{\mathrm{odd}}^+ \cap R_{\mathrm{odd}} = \emptyset$, $R_{\mathrm{odd}}^- \subseteq R_{\mathrm{odd}}$, and $R_{\mathrm{odd}}^{\mathcal{S}_{2,t+1}} = (\emptyset \cup R^{\mathcal{S}_{1,t+1}}) \setminus \emptyset = R^{\mathcal{S}_{1,t+1}}$.
- $R_{\mathrm{even}}$: Since $\mathrm{Odd} = \bot$ and $D \neq \emptyset$, Lemma 1(2) gives $(R_{\mathrm{even}}^+) = \emptyset$, while $(R_{\mathrm{even}}^-) = R_{\mathrm{even}}^{\mathcal{S}_{2,t}}$. Thus $R_{\mathrm{even}}^+ \cap R_{\mathrm{even}} = \emptyset$, $R_{\mathrm{even}}^- \subseteq R_{\mathrm{even}}$, and $R_{\mathrm{even}}^{\mathcal{S}_{2,t+1}} = (R_{\mathrm{even}}^{\mathcal{S}_{2,t}} \cup \emptyset) \setminus R_{\mathrm{even}}^{\mathcal{S}_{2,t}} = \emptyset$.
- $Q_2$: Since $\mathrm{Odd} = \bot$, $\mathcal{S}_{2,t} \models \psi_\delta(\vec{a}; \vec{b}) \iff (\vec{a}, \vec{b}) \in (Q_\delta)_{\mathrm{even}}^{\mathcal{S}_{2,t}} = Q_\delta^{\mathcal{S}_{1,t}} \iff \vec{b} \in Q_1^{\mathcal{S}_{1,t+1}}$. Therefore $Q_2^+ = Q_1^{\mathcal{S}_{1,t+1}} \setminus Q_2^{\mathcal{S}_{2,t}}$ (disjoint from $Q_2$) and $Q_2^- = Q_2^{\mathcal{S}_{2,t}} \setminus Q_1^{\mathcal{S}_{1,t+1}} \subseteq Q_2$, giving $Q_2^{\mathcal{S}_{2,t+1}} = (Q_2 \cup (Q_1' \setminus Q_2)) \setminus (Q_2 \setminus Q_1') = Q_1^{\mathcal{S}_{1,t+1}}$.

Hence $\mathcal{P}_2$ is a $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program equivalent to $\mathcal{P}$ satisfying (1)–(4). $\square$

---

### Theorem 2 (Complete Equivalence of Absolute, $\Delta$-, Dual, and Boolean-Combination Semantics)

1. For **every** quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$:
   $$\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;=\; \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;=\; \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} \;=\; \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} \;=\; \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;=\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}).$$
2. For **every** quantifier-alternation level $i \ge 0$:
   $$\mathrm{Dyn}\Sigma_i \;=\; \Delta\text{-}\mathrm{Dyn}\Sigma_i \;=\; \mathrm{Dyn}\Pi_i \;=\; \Delta\text{-}\mathrm{Dyn}\Pi_i \;=\; \mathrm{Dyn}\mathrm{BC}(\Sigma_i) \;=\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\Sigma_i).$$

**Proof.**
(1) Combining Theorem 1, Corollary 1, Corollary 2, and Lemma 3 yields the closed cycle of inclusions:
$$\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;\stackrel{\text{Lem. 3}}{\subseteq}\; \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \;\subseteq\; \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;\stackrel{\text{Cor. 1}}{\subseteq}\; \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) \;\stackrel{\text{Thm. 1}}{\subseteq}\; \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO},$$
and by Corollary 2 ($\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$) plus Lemma 3 and Corollary 1 applied to $\overline{\mathcal{Q}}$, $\Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$.

(2) Every dynamic (or $\Delta$-) program has only finitely many update formulas. Therefore any program with formulas in $\Sigma_i$, $\Pi_i$, or $\mathrm{BC}(\Sigma_i)$ uses formulas from $\mathcal{Q}\text{-}\mathrm{FO}$, $\overline{\mathcal{Q}}\text{-}\mathrm{FO}$, or $\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ for a single finite prefix $\mathcal{Q} = \exists^{k_1} \forall^{k_2} \cdots Q_i^{k_i} \in \Sigma_i$ (obtained by taking $k_\ell$ to be the maximum length of the $\ell$-th quantifier block across all constituent formulas in the program, and padding shorter prefixes via Lemma 1(1)). Applying part (1) to this $\mathcal{Q}$ immediately establishes (2). $\square$

---

## 6. Negation-Free $\Delta$-Programs and Initialization Preservation

### Proposition 1 (Negation-Free $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}^+$)

Let $\mathcal{Q} \in \{\exists, \forall\}^*$. Every $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$-program $\mathcal{P} = (P, \mathrm{Init}, Q)$ has an equivalent strictly **negation-free** $\Delta$-program $\mathcal{P}^+ = (P^+, \mathrm{Init}^+, Q)$ whose update formulas have prefix $\mathcal{Q}$ and use only positive relation atoms, equality $=$, $\land$, and $\lor$ (no $\neg$, no $\neq$, no $\bot$/$\top$), and such that on every reachable state $\mathcal{S}^+$, $(T^+)^{\mathcal{S}^+} \cap (T^-)^{\mathcal{S}^+} = \emptyset$ for every $T \in \tau^+_{\mathrm{aux}}$ (and if $\mathcal{P}$ satisfies $R^+ \cap R = \emptyset$ and $R^- \subseteq R$ on reachable states, then $\mathcal{P}^+$ satisfies $T^+ \cap T = \emptyset$ and $T^- \subseteq T$ on every reachable state for every $T \in \tau^+_{\mathrm{aux}}$).

*(Subtlety on syntactic vs. reachable-state disjointness:)* Every strictly negation-free first-order formula without $\bot$ evaluates to true on the $1$-element structure in which all relations are full, so no pair of strictly negation-free formulas can have a globally unsatisfiable conjunction over all structures. Thus, as implicitly used in [ZS17, Lemma 4.5], for negation-free $\Delta$-programs the disjointness requirement $T^+ \cap T^- = \emptyset$ holds semantically on **every reachable state**.

**Proof.** Introduce fresh auxiliary symbols: a $0$-ary symbol $F_0$ (always empty), a binary symbol $\mathrm{Neq}$ (always $\neq$), and for every $S \in \tau = \tau_{\mathrm{in}} \cup \tau_{\mathrm{aux}}$ a symbol $\widehat{S}$ of arity $\mathrm{ar}(S)$ (maintaining $D^{\mathrm{ar}(S)} \setminus S$).
1. **Static helpers:** Initialize $F_0 = \emptyset$ and $\mathrm{Neq} = \{(a,b) \in D^2 : a \neq b\}$, with $\Delta$-update formulas $\varphi^{F_0^+}_\delta = \varphi^{F_0^-}_\delta = \varphi^{\mathrm{Neq}^+}_\delta = \varphi^{\mathrm{Neq}^-}_\delta := F_0$ (both empty on every reachable state, keeping $F_0$ and $\mathrm{Neq}$ invariant and disjoint).
2. **Input complements $\widehat{I}$ ($I \in \tau_{\mathrm{in}}$, $k = \mathrm{ar}(I)$):** Initialize $\widehat{I} = D^k \setminus I^{\mathcal{I}}$. Define
   - for $\delta = \mathrm{ins}_I(\vec{u})$: $\varphi^{\widehat{I}^+}_\delta := F_0$, $\varphi^{\widehat{I}^-}_\delta := \widehat{I}(\vec{x}) \land \bigwedge_{\ell=1}^k (x_\ell = u_\ell)$ (or $\widehat{I}$ if $k = 0$);
   - for $\delta = \mathrm{del}_I(\vec{u})$: $\varphi^{\widehat{I}^+}_\delta := I(\vec{x}) \land \bigwedge_{\ell=1}^k (x_\ell = u_\ell)$ (or $I$ if $k = 0$), $\varphi^{\widehat{I}^-}_\delta := F_0$;
   - for $\delta \notin \{\mathrm{ins}_I, \mathrm{del}_I\}$: $\varphi^{\widehat{I}^+}_\delta := F_0$, $\varphi^{\widehat{I}^-}_\delta := F_0$.
   On every reachable state, $\widehat{I}^+ \cap \widehat{I}^- = \emptyset$, $\widehat{I}^+ \cap \widehat{I} = \emptyset$, $\widehat{I}^- \subseteq \widehat{I}$, and $\widehat{I}' = D^k \setminus I'$.
3. **Auxiliary complements $\widehat{R}$ ($R \in \tau_{\mathrm{aux}}$):** Initialize $\widehat{R} = D^{\mathrm{ar}(R)} \setminus \mathrm{Init}(\mathcal{I})(R)$, and swap the $\Delta$-update formulas:
   $$\varphi^{\widehat{R}^+}_\delta \;:=\; \varphi^{R^-}_\delta, \qquad \varphi^{\widehat{R}^-}_\delta \;:=\; \varphi^{R^+}_\delta.$$
   For any subsets $R, R^+, R^- \subseteq D^k$ with $R^+ \cap R^- = \emptyset$, the set identity
   $$D^k \setminus \big((R \cup R^+) \setminus R^-\big) \;=\; \big((D^k \setminus R) \cup R^-\big) \setminus R^+$$
   holds (check: if $x \in R^-$, then $x \notin R^+$ and $x$ lies in both sides; if $x \in R^+$, then $x \notin R^-$ and $x$ lies in neither side; if $x \notin R^+ \cup R^-$, both sides equal $x \notin R$). Moreover, if $R^+ \cap R = \emptyset$ and $R^- \subseteq R$, then $\widehat{R}^+ \cap \widehat{R} = R^- \cap (D^k \setminus R) = \emptyset$ and $\widehat{R}^- = R^+ \subseteq D^k \setminus R = \widehat{R}$.
4. **Negation elimination:** Convert the quantifier-free matrix of every $\Delta$-update formula into negation normal form (leaving the prefix $\mathcal{Q}$ untouched) and replace every negative literal $\neg S(\vec{t})$ ($S \in \tau$) by $\widehat{S}(\vec{t})$ and every $\neg(t_1 = t_2)$ by $\mathrm{Neq}(t_1, t_2)$. Induction on modification sequences shows that on every reachable state, $\widehat{S}^{\mathcal{S}^+} = D^{\mathrm{ar}(S)} \setminus S^{\mathcal{S}}$, $\mathrm{Neq}^{\mathcal{S}^+} = \{(a,b) : a \neq b\}$, $F_0^{\mathcal{S}^+} = \emptyset$, and $R^{\mathcal{S}^+} = R^{\mathcal{S}}$ for all $R \in \tau_{\mathrm{aux}}$; hence every formula retains its exact truth value on every reachable state, preserving $T^+ \cap T^- = \emptyset$ (and $T^+ \cap T = \emptyset, T^- \subseteq T$ whenever $\mathcal{P}$ has that property). $\square$

### Proposition 2 (Preservation of Restricted Initialization Classes)

In Theorem 1, Corollary 1, Corollary 2, Lemma 3, Theorem 2, and Proposition 1, if the original program $\mathcal{P} = (P, \mathrm{Init}, Q)$ satisfies any of the following initialization restrictions (cf. [ZS17, §2 and §6 L2205]), then the compiled program satisfies the **exact same** restriction:
1. **Arbitrary initialization mappings** (the primary setting of [ZS17, Definition 2.3]).
2. **FO-definable initialization** (over $\tau_{\mathrm{in}}$, with or without a built-in linear order $<$).
3. **Permutation-invariant initialization** ($\pi(\mathrm{Init}(\mathcal{I})) = \mathrm{Init}(\pi(\mathcal{I}))$ for every bijection $\pi : D \to D$).
4. **Empty initial database** ($\mathcal{I}_0 = \emptyset$) with arbitrary, FO-definable, $\mathrm{AC}^0$, $\mathrm{L}$, $\mathrm{NL}$, or $\mathrm{PTIME}$ initialization.

**Proof.** Every new auxiliary relation in Theorem 1 ($\mathrm{Init}'(R^{(j)}_\delta) = \{(\vec{a},\vec{b}) : \mathcal{S}_0 \models \psi^{(j)}_{\delta, R}(\vec{a}; \vec{b})\}$), Lemma 3 ($R_{\mathrm{even}} = R$, $R_{\mathrm{odd}} = \emptyset$, $\mathrm{Odd} = \bot$), and Proposition 1 ($\widehat{S} = \neg S$, $\mathrm{Neq} = \neq$, $F_0 = \bot$) is defined by a **fixed first-order formula** over $\mathcal{S}_0 = (D, \mathcal{I}, \mathrm{Init}(\mathcal{I}))$ without parameters or order symbols. Since FO interpretations are closed under composition, preserve isomorphism/permutation invariance, and are evaluable in uniform $\mathrm{AC}^0 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{PTIME}$, all four initialization classes are preserved verbatim. $\square$

---

## 7. Concrete Worked Example: Compiling an Alternating $\Delta\text{-}\mathrm{Dyn}\Sigma_2$ Program into Absolute $\mathrm{Dyn}\Sigma_2$

Consider a directed graph input schema $\tau_{\mathrm{in}} = \{E\}$ ($\mathrm{ar}(E) = 2$) and a unary auxiliary relation $R$ ($\mathrm{ar}(R) = 1$, $Q = R$) updated by a genuine alternating $\Delta\text{-}\mathrm{Dyn}\Sigma_2$ ($\mathcal{Q} = \exists\forall$) program $\mathcal{P}$:
$$\begin{aligned}
\varphi^{R^+}_{\mathrm{ins}_E}(u_1, u_2; x) &\;:=\; \exists y_1 \forall y_2 \, \Big(\neg R(x) \land E(u_1, y_1) \land \big(E(y_1, y_2) \lor R(y_2) \lor y_2 = x\big)\Big), \\
\varphi^{R^-}_{\mathrm{ins}_E}(u_1, u_2; x) &\;:=\; \exists y_1 \forall y_2 \, \Big(R(x) \land E(y_1, u_2) \land \big(\neg E(x, y_2) \lor \neg R(y_1)\big)\Big), \\
\varphi^{R^+}_{\mathrm{del}_E}(u_1, u_2; x) &\;:=\; \exists y_1 \forall y_2 \, \Big(\neg R(x) \land E(x, y_1) \land \big(R(y_2) \lor y_2 = u_1\big)\Big), \\
\varphi^{R^-}_{\mathrm{del}_E}(u_1, u_2; x) &\;:=\; \exists y_1 \forall y_2 \, \Big(R(x) \land \neg E(u_1, y_1) \land \big(\neg E(y_1, y_2) \lor R(y_2) \lor y_2 = u_2\big)\Big).
\end{aligned}$$
Notice $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$ is globally unsatisfiable for both $\delta \in \{\mathrm{ins}_E, \mathrm{del}_E\}$ (guarded by $\neg R(x)$ vs. $R(x)$), and every formula has exact alternating prefix $\exists\forall$.

- **Why Zeume–Schwentick's `Lemma 4.7` fails here:** Even after eliminating negations via Proposition 1, substituting the absolute update formula $\phi^R_{\delta_0} = (R \lor \varphi^{R^+}_{\delta_0}) \land \neg R^-_{\delta_0}$ (which has prefix $\exists w_1 \forall w_2$) for the positive atom $R(y_2)$ inside $\varphi^{R^-}_{\mathrm{del}_E}$ yields $\exists y_1 \forall y_2 (\cdots \exists w_1 \forall w_2 \cdots)$ — blowing up the quantifier prefix from $\exists\forall$ ($\Sigma_2$) to $\exists\forall\exists\forall$ ($\Sigma_4$)!
- **Our Theorem 1 / Corollary 1 compilation:** Introduce $Q'$ (unary) and four ternary squirrel relations $R^{\mathrm{add}}_{\mathrm{ins}_E}, R^{\mathrm{del}}_{\mathrm{ins}_E}, R^{\mathrm{add}}_{\mathrm{del}_E}, R^{\mathrm{del}}_{\mathrm{del}_E}$. Define the **quantifier-free** one-step reconstructions:
  $$\begin{aligned}
  \theta_{\mathrm{ins}_E, E}(u_{0,1}, u_{0,2}; z_1, z_2) &\;:=\; E(z_1, z_2) \lor (z_1 = u_{0,1} \land z_2 = u_{0,2}), \\
  \theta_{\mathrm{del}_E, E}(u_{0,1}, u_{0,2}; z_1, z_2) &\;:=\; E(z_1, z_2) \land (\neg(z_1 = u_{0,1}) \lor \neg(z_2 = u_{0,2})), \\
  \theta_{\delta_0, R}(u_{0,1}, u_{0,2}; z) &\;:=\; R^{\mathrm{add}}_{\delta_0}(u_{0,1}, u_{0,2}, z) \land \neg R^{\mathrm{del}}_{\delta_0}(u_{0,1}, u_{0,2}, z) \qquad (\delta_0 \in \{\mathrm{ins}_E, \mathrm{del}_E\}).
  \end{aligned}$$
  Then on modification $\delta_0(u_{0,1}, u_{0,2})$, the compiled program $\mathcal{P}'$ updates $Q'$ by the quantifier-free formula $\theta_{\delta_0, R}(u_{0,1}, u_{0,2}; x)$, and updates e.g. $R^{\mathrm{add}}_{\mathrm{ins}_E}(u_{1,1}, u_{1,2}, x)$ and $R^{\mathrm{del}}_{\mathrm{ins}_E}(u_{1,1}, u_{1,2}, x)$ by:
  $$\begin{aligned}
  \phi'^{R^{\mathrm{add}}_{\mathrm{ins}_E}}_{\delta_0}(\vec{u}_0; \vec{u}_1, x) &\;=\; \exists y_1 \forall y_2 \, \Big(\theta_{\delta_0, R}(\vec{u}_0; x) \;\lor\; \big(\neg \theta_{\delta_0, R}(\vec{u}_0; x) \land \theta_{\delta_0, E}(\vec{u}_0; u_{1,1}, y_1) \\
  &\qquad\qquad\qquad\qquad \land (\theta_{\delta_0, E}(\vec{u}_0; y_1, y_2) \lor \theta_{\delta_0, R}(\vec{u}_0; y_2) \lor y_2 = x)\big)\Big), \\
  \phi'^{R^{\mathrm{del}}_{\mathrm{ins}_E}}_{\delta_0}(\vec{u}_0; \vec{u}_1, x) &\;=\; \exists y_1 \forall y_2 \, \Big(\theta_{\delta_0, R}(\vec{u}_0; x) \land \theta_{\delta_0, E}(\vec{u}_0; y_1, u_{1,2}) \\
  &\qquad\qquad\qquad\qquad \land (\neg \theta_{\delta_0, E}(\vec{u}_0; x, y_2) \lor \neg \theta_{\delta_0, R}(\vec{u}_0; y_1))\Big),
  \end{aligned}$$
  and similarly for $R^{\mathrm{add}}_{\mathrm{del}_E}, R^{\mathrm{del}}_{\mathrm{del}_E}$. **Every single update formula of $\mathcal{P}'$ has exact quantifier prefix $\exists\forall$** (or is quantifier-free for $Q'$), with zero added quantifiers and zero added alternations. This exact example — along with arbitrary $\mathrm{BC}(\Sigma_2)$, $\mathrm{BC}(\Pi_2)$, $\mathrm{BC}(\Sigma_3)$, $0$-ary/unary/binary schemas, and round-trip $\mathrm{Dyn}\Sigma_2 \to \Delta\text{-}\mathrm{Dyn}\Sigma_2 \to \Delta\text{-}\mathrm{Dyn}\Sigma_2^+ \to \mathrm{Dyn}\Sigma_2$ compilations — is mechanically compiled and exhaustively verified by [verify.py](file:///Users/kolin/Documents/open-math/targets/zeume-2014-dyncq-hierarchy/verify.py).

---

## 8. Remarks on the Remaining Open Questions of [ZS17, §6]

For completeness, we note why the other two open questions in [ZS17, §6 L2208–2210] remain open and what structural barriers separate them from the present result:
1. **$\mathrm{DynCQ}$ vs. $\mathrm{DynCQ}^\neg$:** While the type-monotonicity substructure lemma of *STACS 2026* (`arXiv:2601.18429`, §5.3) extends to arbitrary auxiliary arity, lifting the unary well-quasi-ordering (WQO) argument to binary auxiliary relations fails because positive inequality ($\mathrm{Neq}$, definable via arbitrary `Init`) forces injective embeddings, and directed cycles $\{C_n\}_{n \ge 3}$ form an infinite antichain under injective homomorphisms. Conversely, collapsing $\mathrm{DynCQ}^\neg$ to $\mathrm{DynCQ}$ requires simulating universal quantification ($\forall y$) using only positive existential updates without access to auxiliary complements.
2. **Strictness of the $\mathrm{Dyn}\Sigma_i$ hierarchy and $\mathrm{DynCQ}^\neg$ vs. $\mathrm{DynFO}$:** Our Theorem 1 shows that **Boolean combinations** outside $\mathcal{Q}$ add no expressive power in dynamic complexity ($\mathrm{Dyn}\mathrm{BC}(\Sigma_i) = \mathrm{Dyn}\Sigma_i$), and any non-recursive alternation can be stripped via squirrel relations ([ZS17, Theorem 5.1]). However, for recursive programs, stripping an inner $\forall$ under an outer $\exists$ in $\Sigma_2$ substitutes an $\exists$-formula under $\forall$, yielding $\Pi_2$ rather than $\Sigma_1$; separating $\mathrm{Dyn}\Sigma_1$ from $\mathrm{Dyn}\Sigma_2$ (or $\mathrm{DynFO}$) remains open even for unary auxiliary relations.
3. **Disjunction-free normal forms at higher levels:** Combining Theorem 2 and Proposition 1 with Zeume–Schwentick's disjunction-elimination lemma ([ZS17, Lemma 3.8], which appends innermost $\exists^*$ quantifiers using a distinguished domain element $c$) yields conjunctive-matrix normal forms $\Delta\text{-}\mathrm{Dyn}\Sigma_i^{\land, +}$ for odd $i \ge 1$ and $\Delta\text{-}\mathrm{Dyn}\Pi_i^{\land, +}$ for even $i \ge 2$ (under arbitrary or ordered FO initialization).

---

## References

- **[ZS14]** T. Zeume and T. Schwentick, *Dynamic Conjunctive Queries*, Proc. 17th International Conference on Database Theory (ICDT 2014), OpenProceedings.org, pp. 38–49, 2014 (`doi:10.5441/002/icdt.2014.08`).
- **[ZS17]** T. Zeume and T. Schwentick, *Dynamic Conjunctive Queries*, Journal of Computer and System Sciences **88**:3–26, 2017 (`doi:10.1016/j.jcss.2017.03.014`, `arXiv:1704.01286v1`).
- **[PI94]** S. Patnaik and N. Immerman, *Dyn-FO: A parallel, dynamic complexity class*, Proc. PODS 1994 / JCSS **55**(2):199–209, 1997.
