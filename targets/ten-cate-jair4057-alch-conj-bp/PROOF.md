# Proof: $\mathcal{ALCH}$ Extended with Role Conjunction Has the Beth Definability Property

**Target:** Balder ten Cate, Enrico Franconi, and İnanç Seylan, *Beth Definability in Expressive Description Logics*, *Journal of Artificial Intelligence Research* **48** (2013), 347–414, Section 5 (p. 394 / PDF p. 48), `doi:10.1613/jair.4057`.

**Verdict:** **YES.** The description logic $\mathcal{ALCH}(\cap)$—extending $\mathcal{ALCH}$ with the role conjunction constructor $R_1 \sqcap R_2$—enjoys the projective Beth definability property (BP, Definition 4.7, p. 380). The proof holds **both** when role inclusion axioms (RIAs) are restricted to atomic role names ($P_1 \sqsubseteq P_2$) **and** when RIAs allow arbitrary role conjunctions ($R_1 \sqsubseteq R_2$).

---

## 1. Syntax, Semantics, and Definitions

Let $N_C$ and $N_R$ be countably infinite disjoint sets of concept names and role names, respectively (Section 2.1, pp. 352–353). Define **$\mathcal{ALCH}(\cap)$** as follows:

- **Roles:** $R ::= P \mid R_1 \sqcap R_2$, where $P \in N_R$.
- **Concepts:** $C, D ::= \top \mid A \mid \neg C \mid C \sqcap D \mid \exists R.C$, where $A \in N_C$ and $R$ is a role. We abbreviate $\bot := \neg\top$, $C \sqcup D := \neg(\neg C \sqcap \neg D)$, and $\forall R.C := \neg\exists R.\neg C$.
- **TBox:** A finite set $T$ of concept inclusion axioms (CIAs) $C \sqsubseteq D$ and role inclusion axioms (RIAs) $R_1 \sqsubseteq R_2$ (covering both atomic RIAs $P_1 \sqsubseteq P_2$ and general conjunctive RIAs $R_1 \sqsubseteq R_2$ simultaneously).

An **interpretation** is a pair $\mathcal{I} = \langle \Delta^{\mathcal{I}}, \cdot^{\mathcal{I}} \rangle$ with $\Delta^{\mathcal{I}} \neq \emptyset$, mapping each $A \in N_C$ to $A^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}$ and each $P \in N_R$ to $P^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}} \times \Delta^{\mathcal{I}}$, extended inductively by
$$(R_1 \sqcap R_2)^{\mathcal{I}} = R_1^{\mathcal{I}} \cap R_2^{\mathcal{I}},$$
together with the standard clauses from Table 2 (p. 353): $\top^{\mathcal{I}} = \Delta^{\mathcal{I}}$, $(\neg C)^{\mathcal{I}} = \Delta^{\mathcal{I}} \setminus C^{\mathcal{I}}$, $(C \sqcap D)^{\mathcal{I}} = C^{\mathcal{I}} \cap D^{\mathcal{I}}$, and $(\exists R.C)^{\mathcal{I}} = \{s \in \Delta^{\mathcal{I}} \mid \exists t \in \Delta^{\mathcal{I}}.\,\langle s, t \rangle \in R^{\mathcal{I}} \wedge t \in C^{\mathcal{I}}\}$. An interpretation satisfies $C \sqsubseteq D$ iff $C^{\mathcal{I}} \subseteq D^{\mathcal{I}}$, satisfies $R_1 \sqsubseteq R_2$ iff $R_1^{\mathcal{I}} \subseteq R_2^{\mathcal{I}}$, and satisfies $T$ ($\mathcal{I} \models T$) iff it satisfies every axiom in $T$.

For any role term $R$, let $\mathrm{atoms}(R) \subseteq N_R$ be the finite **nonempty** set of role names occurring in $R$. By associativity, commutativity, and idempotence of set intersection, $R^{\mathcal{I}} = \bigcap_{P \in \mathrm{atoms}(R)} P^{\mathcal{I}}$ in every interpretation $\mathcal{I}$. For any finite nonempty set $\Gamma \subseteq N_R$, we write $\sqcap \Gamma$ for the conjunction of the elements of $\Gamma$ (in any fixed order).

The **standard first-order translation** $\pi$ (Definition 2.2, pp. 355–356) extends directly to $\mathcal{ALCH}(\cap)$ by setting
$$\pi_{xy}(R) = \bigwedge_{P \in \mathrm{atoms}(R)} P(x, y), \qquad \pi_x(\exists R.C) = \exists y\,\bigl[\pi_{xy}(R) \wedge \pi_y(C)\bigr],$$
and $\pi(R_1 \sqsubseteq R_2) = \forall x \forall y\,[\pi_{xy}(R_1) \to \pi_{xy}(R_2)]$. Clearly $\pi$ is model-preserving: $s \in C^{\mathcal{I}} \iff \mathcal{I} \models \pi_x(C)[s]$, and $\mathcal{I} \models T \iff \mathcal{I} \models \pi(T)$.

For any signature $\Sigma \subseteq N_C \cup N_R$, let $\mathcal{L}(\Sigma)$ denote the set of all $\mathcal{ALCH}(\cap)$-concepts with $\mathrm{sig}(D) \subseteq \Sigma$. For an interpretation $\mathcal{I}$ and $s \in \Delta^{\mathcal{I}}$, define the **$\Sigma$-concept type**
$$\mathrm{tp}_\Sigma(\mathcal{I}, s) := \{E \in \mathcal{L}(\Sigma) \mid s \in E^{\mathcal{I}}\}.$$

**Definitions (implicit/explicit definability and BP; Section 4, pp. 378–380).** Let $C$ be an $\mathcal{ALCH}(\cap)$-concept, $T$ an $\mathcal{ALCH}(\cap)$-TBox, and $\Sigma \subseteq \mathrm{sig}(C, T)$.
- $C$ is *implicitly definable* from $\Sigma$ under $T$ if for every two models $\mathcal{I}, \mathcal{J} \models T$ with $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}}$ and $P^{\mathcal{I}} = P^{\mathcal{J}}$ for all $P \in \Sigma$, we have $C^{\mathcal{I}} = C^{\mathcal{J}}$.
- $C$ is *explicitly definable* from $\Sigma$ under $T$ if there exists $D \in \mathcal{L}(\Sigma)$ such that $T \models C \equiv D$.
- $\mathcal{ALCH}(\cap)$ has the *Beth definability property (BP)* if every $C, T, \Sigma \subseteq \mathrm{sig}(C, T)$ for which $C$ is implicitly definable from $\Sigma$ under $T$ also admits an explicit definition of $C$ from $\Sigma$ under $T$.

---

## 2. Main Theorem and Proof

**Theorem 1.** $\mathcal{ALCH}(\cap)$ (both with atomic RIAs $P_1 \sqsubseteq P_2$ and with general conjunctive RIAs $R_1 \sqsubseteq R_2$) has the Beth definability property (BP).

### Step 1: Implicit-Definability Characterization (Lemma 4.2)

Fix an $\mathcal{ALCH}(\cap)$-concept $C$, a finite $\mathcal{ALCH}(\cap)$-TBox $T$, and a signature $\Sigma \subseteq \mathrm{sig}(C, T)$ such that $C$ is implicitly definable from $\Sigma$ under $T$. Note that $\Sigma$ is finite because $\mathrm{sig}(C, T)$ is finite.

Set $\Sigma_1 := \mathrm{sig}(C, T) \setminus \Sigma$ (finite and disjoint from $\Sigma$), and choose a finite set $\Sigma_2 = \{P' \mid P \in \Sigma_1\}$ of fresh predicate names disjoint from $\Sigma \cup \Sigma_1$ (mapping concept names to concept names and role names to role names). Let $\varphi : \Sigma \cup \Sigma_1 \to \Sigma \cup \Sigma_2$ be the bijection fixing $\Sigma$ pointwise and sending each $P \in \Sigma_1$ to $P' \in \Sigma_2$. Write $T_1 := T$, $C_1 := C$, $T_2 := \varphi(T)$, and $C_2 := \varphi(C)$.

**Claim 1.** $T_1 \cup T_2 \models C_1 \equiv C_2$.

*Proof.* Suppose $\mathcal{M} \models T_1 \cup T_2$. Define interpretations $\mathcal{I}$ and $\mathcal{J}$ with $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}} = \Delta^{\mathcal{M}}$ by letting $P^{\mathcal{I}} = P^{\mathcal{M}}$ for all $P \in N_C \cup N_R$, $P^{\mathcal{J}} = P^{\mathcal{M}}$ for all $P \in \Sigma$, $P^{\mathcal{J}} = \varphi(P)^{\mathcal{M}}$ for all $P \in \Sigma_1$, and $P^{\mathcal{J}} = \emptyset$ otherwise. Then $\mathcal{I} \models T$ and $\mathcal{J} \models T$, and $\mathcal{I}, \mathcal{J}$ agree on $\Delta$ and all predicates in $\Sigma$. By implicit definability, $C_1^{\mathcal{M}} = C^{\mathcal{I}} = C^{\mathcal{J}} = C_2^{\mathcal{M}}$. $\square$

### Step 2: Separating Elementary Pair

Assume for the sake of contradiction that $C_1$ is **not** explicitly definable from $\Sigma$ under $T_1$, i.e., there is no $D \in \mathcal{L}(\Sigma)$ with $T_1 \models C_1 \equiv D$. In particular, $T_1$ is satisfiable (otherwise $T_1 \models C_1 \equiv \top$ with $\top \in \mathcal{L}(\Sigma)$).

**Claim 2.** There exist models $\mathcal{I}_0 \models T_1$ and $\mathcal{J}_0 \models T_2$ and elements $s_0 \in \Delta^{\mathcal{I}_0}$, $w_0 \in \Delta^{\mathcal{J}_0}$ such that $s_0 \in C_1^{\mathcal{I}_0}$, $w_0 \notin C_2^{\mathcal{J}_0}$, and $\mathrm{tp}_\Sigma(\mathcal{I}_0, s_0) = \mathrm{tp}_\Sigma(\mathcal{J}_0, w_0)$.

*Proof.* Define $\Phi := \{D \in \mathcal{L}(\Sigma) \mid T_1 \models C_1 \sqsubseteq D\}$. Note that $\top \in \Phi$. We first show that the first-order theory
$$\Gamma_2 := \pi(T_2) \cup \{\pi_x(\neg C_2)\} \cup \{\pi_x(D) \mid D \in \Phi\}$$
is satisfiable. Otherwise, by compactness of first-order logic, there exist $D_1, \dots, D_k \in \Phi$ ($k \ge 0$) such that $T_2 \models D \sqsubseteq C_2$, where $D := D_1 \sqcap \dots \sqcap D_k \in \mathcal{L}(\Sigma)$ (taking $D := \top$ if $k = 0$). Applying the inverse renaming $\varphi^{-1}$ (which fixes $\Sigma$ pointwise) yields $T_1 \models D \sqsubseteq C_1$. Since each $D_i \in \Phi$, we also have $T_1 \models C_1 \sqsubseteq D$, so $T_1 \models C_1 \equiv D$ with $D \in \mathcal{L}(\Sigma)$, contradicting our assumption.

Thus there exist a model $\mathcal{J}_0 \models T_2$ and an element $w_0 \in \Delta^{\mathcal{J}_0}$ such that $w_0 \notin C_2^{\mathcal{J}_0}$ and $w_0 \in D^{\mathcal{J}_0}$ for all $D \in \Phi$. Next, set $\Psi := \mathrm{tp}_\Sigma(\mathcal{J}_0, w_0)$ and consider
$$\Gamma_1 := \pi(T_1) \cup \{\pi_x(C_1)\} \cup \{\pi_x(E) \mid E \in \Psi\}.$$
If $\Gamma_1$ were unsatisfiable, compactness would yield $E_1, \dots, E_m \in \Psi$ ($m \ge 0$) such that $T_1 \models C_1 \sqcap E \sqsubseteq \bot$ (with $E := E_1 \sqcap \dots \sqcap E_m$, or $E := \top$ if $m = 0$). Then $T_1 \models C_1 \sqsubseteq \neg E$, so $\neg E \in \Phi$. Hence $w_0 \in (\neg E)^{\mathcal{J}_0}$, contradicting $w_0 \in E^{\mathcal{J}_0}$.

Therefore there exist $\mathcal{I}_0 \models T_1$ and $s_0 \in \Delta^{\mathcal{I}_0}$ with $s_0 \in C_1^{\mathcal{I}_0}$ and $\Psi \subseteq \mathrm{tp}_\Sigma(\mathcal{I}_0, s_0)$. Because $\mathcal{L}(\Sigma)$ is closed under negation, $\Psi$ contains either $E$ or $\neg E$ for every $E \in \mathcal{L}(\Sigma)$, so $\mathrm{tp}_\Sigma(\mathcal{I}_0, s_0) = \Psi = \mathrm{tp}_\Sigma(\mathcal{J}_0, w_0)$. $\square$

### Step 3: Disjoint-Union Closure and Componentwise $\omega$-Saturation

First observe **disjoint-union invariance** of $\mathcal{ALCH}(\cap)$: if $\mathcal{U} = \bigsqcup_{\alpha} \mathcal{K}_\alpha$ is a disjoint union of interpretations (with $\Delta^{\mathcal{U}} = \bigsqcup_\alpha \Delta^{\mathcal{K}_\alpha}$, $A^{\mathcal{U}} = \bigsqcup_\alpha A^{\mathcal{K}_\alpha}$, and $P^{\mathcal{U}} = \bigsqcup_\alpha P^{\mathcal{K}_\alpha}$, so no role edge crosses between distinct summands), then:
1. For every $\mathcal{ALCH}(\cap)$-concept $D$, every $\alpha$, and every $a \in \Delta^{\mathcal{K}_\alpha}$, we have $a \in D^{\mathcal{U}} \iff a \in D^{\mathcal{K}_\alpha}$ (by structural induction on $D$, since every role $R$ has $\mathrm{atoms}(R) \neq \emptyset$, so all $R$-successors of $a$ in $\mathcal{U}$ lie in $\Delta^{\mathcal{K}_\alpha}$).
2. For every RIA $R_1 \sqsubseteq R_2$, any pair $\langle a, b \rangle$ from distinct summands fails $R_1^{\mathcal{U}}$ (as $\mathrm{atoms}(R_1) \neq \emptyset$), while pairs inside a single summand $\mathcal{K}_\alpha$ satisfy $R_i^{\mathcal{U}}$ iff they satisfy $R_i^{\mathcal{K}_\alpha}$.

Hence a disjoint union satisfies a TBox $T_i$ iff every summand satisfies $T_i$.

**Claim 3 ($\Sigma$-type transfer).** For any model $\mathcal{I} \models T_1$ and any $s \in \Delta^{\mathcal{I}}$, there exists an $\omega$-saturated model $\mathcal{J}_s \models T_2$ (in the finite first-order signature $\Sigma \cup \Sigma_2$) and a point $w_s \in \Delta^{\mathcal{J}_s}$ with $\mathrm{tp}_\Sigma(\mathcal{J}_s, w_s) = \mathrm{tp}_\Sigma(\mathcal{I}, s)$. Symmetrically, for any $\mathcal{J} \models T_2$ and $w \in \Delta^{\mathcal{J}}$, there exists an $\omega$-saturated model $\mathcal{I}_w \models T_1$ (in $\Sigma \cup \Sigma_1$) and a point $s_w \in \Delta^{\mathcal{I}_w}$ with $\mathrm{tp}_\Sigma(\mathcal{I}_w, s_w) = \mathrm{tp}_\Sigma(\mathcal{J}, w)$.

*Proof.* Let $\Psi := \mathrm{tp}_\Sigma(\mathcal{I}, s)$. If $\pi(T_2) \cup \{\pi_x(E) \mid E \in \Psi\}$ were unsatisfiable, compactness would yield $E_1, \dots, E_m \in \Psi$ ($m \ge 0$) with $T_2 \models E_1 \sqcap \dots \sqcap E_m \sqsubseteq \bot$ (empty conjunction $\top$). Applying $\varphi^{-1}$ gives $T_1 \models E_1 \sqcap \dots \sqcap E_m \sqsubseteq \bot$, contradicting $s \in (E_1 \sqcap \dots \sqcap E_m)^{\mathcal{I}}$. Take a model $\mathcal{J}_s^0 \models T_2$ (in the finite signature $\Sigma \cup \Sigma_2$, with predicates outside $\Sigma \cup \Sigma_2$ interpreted as $\emptyset$) and a point $w_s \in \Delta^{\mathcal{J}_s^0}$ realizing $\Psi$. By the standard existence theorem for saturated models (Chang & Keisler, *Model Theory*, Corollary 5.1.5 / Theorem 5.1.14), $\mathcal{J}_s^0$ admits an $\omega$-saturated elementary extension $\mathcal{J}_s$ in $\Sigma \cup \Sigma_2$ (again extending outside $\Sigma \cup \Sigma_2$ by $\emptyset$). Elementarity preserves $\pi(T_2)$ and $\mathrm{tp}_\Sigma(\mathcal{J}_s, w_s) = \Psi$. The symmetric statement follows identically via $\varphi$. $\square$

Now build two growing disjoint unions $\mathcal{I}^{(0)} \subseteq \mathcal{I}^{(1)} \subseteq \cdots$ and $\mathcal{J}^{(0)} \subseteq \mathcal{J}^{(1)} \subseteq \cdots$ of $\omega$-saturated models of $T_1$ and $T_2$:
- Let $\mathcal{I}^{(0)}$ be an $\omega$-saturated elementary extension of $\mathcal{I}_0$ (in $\Sigma \cup \Sigma_1$) and $\mathcal{J}^{(0)}$ an $\omega$-saturated elementary extension of $\mathcal{J}_0$ (in $\Sigma \cup \Sigma_2$). Then $s_0 \in C_1^{\mathcal{I}^{(0)}}$, $w_0 \notin C_2^{\mathcal{J}^{(0)}}$, and $\mathrm{tp}_\Sigma(\mathcal{I}^{(0)}, s_0) = \mathrm{tp}_\Sigma(\mathcal{J}^{(0)}, w_0)$.
- Given $\mathcal{I}^{(n)}$ and $\mathcal{J}^{(n)}$, let $\mathcal{S}_1^{(n)} := \{\mathrm{tp}_\Sigma(\mathcal{I}^{(n)}, s) \mid s \in \Delta^{\mathcal{I}^{(n)}}\}$ and $\mathcal{S}_2^{(n)} := \{\mathrm{tp}_\Sigma(\mathcal{J}^{(n)}, w) \mid w \in \Delta^{\mathcal{J}^{(n)}}\}$ (both are sets of size at most $2^{\aleph_0}$). For each $\Psi \in \mathcal{S}_2^{(n)}$, apply Claim 3 to obtain an $\omega$-saturated model $\mathcal{I}_\Psi \models T_1$ realizing $\Psi$; for each $\Psi \in \mathcal{S}_1^{(n)}$, apply Claim 3 to obtain an $\omega$-saturated model $\mathcal{J}_\Psi \models T_2$ realizing $\Psi$. Set (with pairwise disjoint domains):
  $$\mathcal{I}^{(n+1)} := \mathcal{I}^{(n)} \sqcup \bigsqcup_{\Psi \in \mathcal{S}_2^{(n)}} \mathcal{I}_\Psi, \qquad \mathcal{J}^{(n+1)} := \mathcal{J}^{(n)} \sqcup \bigsqcup_{\Psi \in \mathcal{S}_1^{(n)}} \mathcal{J}_\Psi.$$
- Define $\mathcal{I}_\infty := \bigcup_{n=0}^\infty \mathcal{I}^{(n)}$ (the union of the increasing chain of disjoint unions, keeping each summand added at stage $n$ disjoint from all others) and similarly $\mathcal{J}_\infty := \bigcup_{n=0}^\infty \mathcal{J}^{(n)}$.

Define the relation
$$Z := \bigl\{(s, w) \in \Delta^{\mathcal{I}_\infty} \times \Delta^{\mathcal{J}_\infty} \;\big|\; \mathrm{tp}_\Sigma(\mathcal{I}_\infty, s) = \mathrm{tp}_\Sigma(\mathcal{J}_\infty, w)\bigr\}.$$

**Claim 4.** $\mathcal{I}_\infty \models T_1$, $\mathcal{J}_\infty \models T_2$, $s_0 \in C_1^{\mathcal{I}_\infty}$, $w_0 \notin C_2^{\mathcal{J}_\infty}$, and $Z$ satisfies:
1. *(Root)* $(s_0, w_0) \in Z$.
2. *(Totality)* For every $s \in \Delta^{\mathcal{I}_\infty}$ there exists $w \in \Delta^{\mathcal{J}_\infty}$ with $(s, w) \in Z$, and for every $w \in \Delta^{\mathcal{J}_\infty}$ there exists $s \in \Delta^{\mathcal{I}_\infty}$ with $(s, w) \in Z$.
3. *(Forth for $\Sigma$-conjunctions)* For every $(s, w) \in Z$, every **nonempty** set $\Gamma \subseteq \Sigma \cap N_R$, and every $s' \in \Delta^{\mathcal{I}_\infty}$ with $\langle s, s' \rangle \in (\sqcap \Gamma)^{\mathcal{I}_\infty}$, there exists $w' \in \Delta^{\mathcal{J}_\infty}$ such that $\langle w, w' \rangle \in (\sqcap \Gamma)^{\mathcal{J}_\infty}$ and $(s', w') \in Z$.
4. *(Back for $\Sigma$-conjunctions)* Symmetrically, for every $(s, w) \in Z$, every nonempty $\Gamma \subseteq \Sigma \cap N_R$, and every $w' \in \Delta^{\mathcal{J}_\infty}$ with $\langle w, w' \rangle \in (\sqcap \Gamma)^{\mathcal{J}_\infty}$, there exists $s' \in \Delta^{\mathcal{I}_\infty}$ such that $\langle s, s' \rangle \in (\sqcap \Gamma)^{\mathcal{I}_\infty}$ and $(s', w') \in Z$.

*Proof.* Disjoint-union invariance gives $\mathcal{I}_\infty \models T_1$, $\mathcal{J}_\infty \models T_2$, $s_0 \in C_1^{\mathcal{I}_\infty}$, $w_0 \notin C_2^{\mathcal{J}_\infty}$, and (1). For (2), any $s \in \Delta^{\mathcal{I}_\infty}$ lies in $\Delta^{\mathcal{I}^{(n)}}$ for some $n$, so $\Psi = \mathrm{tp}_\Sigma(\mathcal{I}_\infty, s) = \mathrm{tp}_\Sigma(\mathcal{I}^{(n)}, s) \in \mathcal{S}_1^{(n)}$ is realized by some $w \in \Delta^{\mathcal{J}_\Psi} \subseteq \Delta^{\mathcal{J}_\infty}$, whence $\mathrm{tp}_\Sigma(\mathcal{J}_\infty, w) = \mathrm{tp}_\Sigma(\mathcal{J}_\Psi, w) = \Psi$ and $(s, w) \in Z$; symmetrically for every $w \in \Delta^{\mathcal{J}_\infty}$.

For (3), let $(s, w) \in Z$, $\emptyset \neq \Gamma \subseteq \Sigma \cap N_R$, and $\langle s, s' \rangle \in (\sqcap \Gamma)^{\mathcal{I}_\infty}$. Let $\mathcal{L}$ be the unique $\omega$-saturated component of $\mathcal{J}_\infty$ containing $w$. Consider the 1-variable first-order type over the finite parameter set $\{w\}$ in $\Sigma \cup \Sigma_2$:
$$\Theta(y) := \Bigl\{\bigwedge_{R \in \Gamma} R(w, y)\Bigr\} \cup \bigl\{\pi_y(E) \;\big|\; E \in \mathrm{tp}_\Sigma(\mathcal{I}_\infty, s')\bigr\}.$$
Note $\Gamma$ is finite (since $\Sigma$ is finite). Let $\Theta_0(y) \subseteq \Theta(y)$ be any finite subset, mentioning concepts $E_1, \dots, E_m \in \mathrm{tp}_\Sigma(\mathcal{I}_\infty, s')$ ($m \ge 0$), and put $E := E_1 \sqcap \dots \sqcap E_m \in \mathcal{L}(\Sigma)$ (with $E := \top$ if $m = 0$). Then $s' \in E^{\mathcal{I}_\infty}$ and $\langle s, s' \rangle \in (\sqcap \Gamma)^{\mathcal{I}_\infty}$, so $s \in (\exists(\sqcap \Gamma).E)^{\mathcal{I}_\infty}$. Because $\exists(\sqcap \Gamma).E \in \mathcal{L}(\Sigma)$ and $(s, w) \in Z$, we have $w \in (\exists(\sqcap \Gamma).E)^{\mathcal{J}_\infty}$, and by disjoint-union invariance $w \in (\exists(\sqcap \Gamma).E)^{\mathcal{L}}$. Hence $\Theta_0(y)$ is realized in $\mathcal{L}$. By $\omega$-saturation of $\mathcal{L}$, some $w' \in \Delta^{\mathcal{L}} \subseteq \Delta^{\mathcal{J}_\infty}$ realizes all of $\Theta(y)$. Then $\langle w, w' \rangle \in (\sqcap \Gamma)^{\mathcal{J}_\infty}$ and $\mathrm{tp}_\Sigma(\mathcal{I}_\infty, s') \subseteq \mathrm{tp}_\Sigma(\mathcal{J}_\infty, w')$; closure of $\mathcal{L}(\Sigma)$ under negation yields equality, so $(s', w') \in Z$. Property (4) is symmetric. $\square$

### Step 4: Tree-Amalgamation Model $\mathcal{M} \models T_1 \cup T_2$

For any finite set $\Gamma \subseteq \Sigma \cap N_R$ and $i \in \{1, 2\}$, define the **role-entailment closure** in $\Sigma_i$:
$$\mathrm{cl}_{T_i}^{\Sigma_i}(\Gamma) := \begin{cases} \emptyset & \text{if } \Gamma = \emptyset, \\ \bigl\{P \in \Sigma_i \cap N_R \;\big|\; T_i \models (\sqcap \Gamma) \sqsubseteq P\bigr\} & \text{if } \Gamma \neq \emptyset. \end{cases}$$

We construct a rooted tree interpretation $\mathcal{M} = \langle \Delta^{\mathcal{M}}, \cdot^{\mathcal{M}} \rangle$ inductively by levels $\Delta_0, \Delta_1, \dots$, assigning each node $u \in \Delta^{\mathcal{M}}$ a pair $(s(u), w(u)) \in Z$, and each parent-child edge $(u, v)$ a role-label set $Q(u, v) \subseteq (\Sigma \cup \Sigma_1 \cup \Sigma_2) \cap N_R$:

- **Level $0$:** $\Delta_0 := \{u_0\}$ with $(s(u_0), w(u_0)) := (s_0, w_0) \in Z$.
- **Level $n + 1$:** For each $u \in \Delta_n$ with $(s, w) := (s(u), w(u)) \in Z$, add the following fresh, pairwise distinct children to $\Delta_{n+1}$:
  - *(Left children)* For every $s' \in \Delta^{\mathcal{I}_\infty}$ such that
    $$Q_1(s, s') := \{P \in (\Sigma \cup \Sigma_1) \cap N_R \mid \langle s, s' \rangle \in P^{\mathcal{I}_\infty}\} \neq \emptyset,$$
    create a fresh child $v$ of $u$. Let $\Gamma := Q_1(s, s') \cap \Sigma$. If $\Gamma \neq \emptyset$, use Claim 4(3) to pick $w' \in \Delta^{\mathcal{J}_\infty}$ with $\langle w, w' \rangle \in (\sqcap \Gamma)^{\mathcal{J}_\infty}$ and $(s', w') \in Z$; if $\Gamma = \emptyset$, use Claim 4(2) to pick $w' \in \Delta^{\mathcal{J}_\infty}$ with $(s', w') \in Z$. Set $(s(v), w(v)) := (s', w')$ and
    $$Q(u, v) := Q_1(s, s') \cup \mathrm{cl}_{T_2}^{\Sigma_2}(\Gamma).$$
  - *(Right children)* Symmetrically, for every $w' \in \Delta^{\mathcal{J}_\infty}$ such that
    $$Q_2(w, w') := \{P \in (\Sigma \cup \Sigma_2) \cap N_R \mid \langle w, w' \rangle \in P^{\mathcal{J}_\infty}\} \neq \emptyset,$$
    create a fresh child $v$ of $u$. Let $\Gamma' := Q_2(w, w') \cap \Sigma$. If $\Gamma' \neq \emptyset$, use Claim 4(4) to pick $s' \in \Delta^{\mathcal{I}_\infty}$ with $\langle s, s' \rangle \in (\sqcap \Gamma')^{\mathcal{I}_\infty}$ and $(s', w') \in Z$; if $\Gamma' = \emptyset$, use Claim 4(2) to pick $s' \in \Delta^{\mathcal{I}_\infty}$ with $(s', w') \in Z$. Set $(s(v), w(v)) := (s', w')$ and
    $$Q(u, v) := Q_2(w, w') \cup \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma').$$

Set $\Delta^{\mathcal{M}} := \bigsqcup_{n=0}^\infty \Delta_n$ (nonempty as $u_0 \in \Delta_0$), and interpret predicates by:
- For $A \in N_C$:
  - if $A \in \Sigma \cup \Sigma_1$, then $u \in A^{\mathcal{M}} \iff s(u) \in A^{\mathcal{I}_\infty}$;
  - if $A \in \Sigma_2$, then $u \in A^{\mathcal{M}} \iff w(u) \in A^{\mathcal{J}_\infty}$;
  - otherwise, $A^{\mathcal{M}} := \emptyset$.
  (Notice that if $A \in \Sigma$, then $(s(u), w(u)) \in Z$ implies $s(u) \in A^{\mathcal{I}_\infty} \iff w(u) \in A^{\mathcal{J}_\infty}$, so both sides agree on $\Sigma$.)
- For $P \in N_R$:
  $$P^{\mathcal{M}} := \bigl\{\langle u, v \rangle \;\big|\; v \text{ is a child of } u \text{ in } \mathcal{M} \text{ and } P \in Q(u, v)\bigr\}.$$

*(Remark: Because $\Sigma$, $\Sigma_1$, and $\Sigma_2$ are pairwise disjoint, for every left child $v$ of $u$ we have $Q(u, v) \cap (\Sigma \cup \Sigma_1) = Q_1(s(u), s(v))$ and $Q(u, v) \cap (\Sigma \cup \Sigma_2) = \Gamma \cup \mathrm{cl}_{T_2}^{\Sigma_2}(\Gamma)$; symmetrically, for every right child $v$ of $u$, $Q(u, v) \cap (\Sigma \cup \Sigma_2) = Q_2(w(u), w(v))$ and $Q(u, v) \cap (\Sigma \cup \Sigma_1) = \Gamma' \cup \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma')$.)*

### Step 5: Verification That $\mathcal{M} \models T_1 \cup T_2$ and Contradiction

**Claim 5 (RIAs).** $\mathcal{M}$ satisfies every RIA in $T_1 \cup T_2$ (including arbitrary conjunctive RIAs $R_1 \sqsubseteq R_2$).

*Proof.* Let $R_1 \sqsubseteq R_2$ be an RIA in $T_1$ (the case $T_2$ is completely symmetric), and suppose $\langle u, v \rangle \in R_1^{\mathcal{M}}$, so $\mathrm{atoms}(R_1) \subseteq Q(u, v) \cap (\Sigma \cup \Sigma_1)$. By definition of $P^{\mathcal{M}}$ and $\mathrm{atoms}(R_1) \neq \emptyset$, $v$ is a child of $u$. We check both child types:
- *Left child:* Here $Q(u, v) \cap (\Sigma \cup \Sigma_1) = Q_1(s(u), s(v))$, so $\langle s(u), s(v) \rangle \in R_1^{\mathcal{I}_\infty}$. Since $\mathcal{I}_\infty \models T_1$, we have $\langle s(u), s(v) \rangle \in R_2^{\mathcal{I}_\infty}$, hence $\mathrm{atoms}(R_2) \subseteq Q_1(s(u), s(v)) \subseteq Q(u, v)$, so $\langle u, v \rangle \in R_2^{\mathcal{M}}$.
- *Right child:* Here $Q(u, v) \cap (\Sigma \cup \Sigma_1) = \Gamma' \cup \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma')$ with $\Gamma' = Q_2(w(u), w(v)) \cap \Sigma$. Since $\mathrm{atoms}(R_1)$ is nonempty, $\Gamma' \neq \emptyset$. Every $P \in \mathrm{atoms}(R_1)$ satisfies $T_1 \models (\sqcap \Gamma') \sqsubseteq P$ (trivially if $P \in \Gamma'$, and by definition if $P \in \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma')$), whence $T_1 \models (\sqcap \Gamma') \sqsubseteq R_1$. Because $R_1 \sqsubseteq R_2 \in T_1$, we get $T_1 \models (\sqcap \Gamma') \sqsubseteq R_2$, and hence $T_1 \models (\sqcap \Gamma') \sqsubseteq P'$ for every $P' \in \mathrm{atoms}(R_2)$.
  - If $P' \in \Sigma_1$, then $P' \in \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma') \subseteq Q(u, v)$ by definition.
  - If $P' \in \Sigma$, then applying the renaming $\varphi$ (which fixes $\Sigma$ pointwise and maps $T_1$ to $T_2$) yields $T_2 \models (\sqcap \Gamma') \sqsubseteq P'$. Since $\langle w(u), w(v) \rangle \in (\sqcap \Gamma')^{\mathcal{J}_\infty}$ and $\mathcal{J}_\infty \models T_2$, we obtain $\langle w(u), w(v) \rangle \in (P')^{\mathcal{J}_\infty}$, so $P' \in Q_2(w(u), w(v)) \cap \Sigma = \Gamma' \subseteq Q(u, v)$.

  Therefore $\mathrm{atoms}(R_2) \subseteq Q(u, v)$, i.e., $\langle u, v \rangle \in R_2^{\mathcal{M}}$. $\square$

*(Notice how this covers atomic RIAs $P_1 \sqsubseteq P_2$ directly as the special case $|\mathrm{atoms}(R_1)| = |\mathrm{atoms}(R_2)| = 1$, and even catches purely semantic role inclusions forced by axioms such as $\top \sqsubseteq \forall R.\bot$.)*

**Claim 6 (Truth Lemma).** For every $u \in \Delta^{\mathcal{M}}$:
1. For every $\mathcal{ALCH}(\cap)$-concept $D$ with $\mathrm{sig}(D) \subseteq \Sigma \cup \Sigma_1$: $u \in D^{\mathcal{M}} \iff s(u) \in D^{\mathcal{I}_\infty}$.
2. For every $\mathcal{ALCH}(\cap)$-concept $D$ with $\mathrm{sig}(D) \subseteq \Sigma \cup \Sigma_2$: $u \in D^{\mathcal{M}} \iff w(u) \in D^{\mathcal{J}_\infty}$.

*Proof.* We prove (1) by structural induction on $D$; (2) is completely symmetric.
- $D = \top$: both sides hold universally.
- $D = A \in (\Sigma \cup \Sigma_1) \cap N_C$: holds by definition of $A^{\mathcal{M}}$.
- $D = \neg D_1$ and $D = D_1 \sqcap D_2$: immediate from the induction hypothesis.
- $D = \exists R.E$ with $\mathrm{sig}(D) \subseteq \Sigma \cup \Sigma_1$ (so $\emptyset \neq \mathrm{atoms}(R) \subseteq (\Sigma \cup \Sigma_1) \cap N_R$):
  - **($\Leftarrow$)** Suppose $s(u) \in (\exists R.E)^{\mathcal{I}_\infty}$. Pick $s' \in \Delta^{\mathcal{I}_\infty}$ with $\langle s(u), s' \rangle \in R^{\mathcal{I}_\infty}$ and $s' \in E^{\mathcal{I}_\infty}$. Since $\emptyset \neq \mathrm{atoms}(R) \subseteq Q_1(s(u), s')$, $u$ has a left child $v$ with $s(v) = s'$ and $\mathrm{atoms}(R) \subseteq Q_1(s(u), s') \subseteq Q(u, v)$, so $\langle u, v \rangle \in R^{\mathcal{M}}$. By the induction hypothesis, $v \in E^{\mathcal{M}}$. Hence $u \in (\exists R.E)^{\mathcal{M}}$.
  - **($\Rightarrow$)** Suppose $u \in (\exists R.E)^{\mathcal{M}}$, so there is a child $v$ of $u$ with $\mathrm{atoms}(R) \subseteq Q(u, v) \cap (\Sigma \cup \Sigma_1)$ and $v \in E^{\mathcal{M}}$. By the induction hypothesis, $s(v) \in E^{\mathcal{I}_\infty}$.
    - If $v$ is a left child: $\mathrm{atoms}(R) \subseteq Q_1(s(u), s(v))$, so $\langle s(u), s(v) \rangle \in R^{\mathcal{I}_\infty}$, hence $s(u) \in (\exists R.E)^{\mathcal{I}_\infty}$.
    - If $v$ is a right child: $\mathrm{atoms}(R) \subseteq \Gamma' \cup \mathrm{cl}_{T_1}^{\Sigma_1}(\Gamma')$ with $\Gamma' = Q_2(w(u), w(v)) \cap \Sigma$. Since $\mathrm{atoms}(R) \neq \emptyset$, $\Gamma' \neq \emptyset$, and every $P \in \mathrm{atoms}(R)$ satisfies $T_1 \models (\sqcap \Gamma') \sqsubseteq P$, so $T_1 \models (\sqcap \Gamma') \sqsubseteq R$. By construction of the right child, $\langle s(u), s(v) \rangle \in (\sqcap \Gamma')^{\mathcal{I}_\infty}$. Since $\mathcal{I}_\infty \models T_1$, we deduce $\langle s(u), s(v) \rangle \in R^{\mathcal{I}_\infty}$, hence $s(u) \in (\exists R.E)^{\mathcal{I}_\infty}$. $\square$

**Conclusion.** For every CIA $D_1 \sqsubseteq D_2 \in T_1$ and every $u \in \Delta^{\mathcal{M}}$, Claim 6(1) and $\mathcal{I}_\infty \models T_1$ yield $u \in D_1^{\mathcal{M}} \implies s(u) \in D_1^{\mathcal{I}_\infty} \implies s(u) \in D_2^{\mathcal{I}_\infty} \implies u \in D_2^{\mathcal{M}}$. Symmetrically, Claim 6(2) and $\mathcal{J}_\infty \models T_2$ show that $\mathcal{M}$ satisfies every CIA in $T_2$. Together with Claim 5, we obtain $\mathcal{M} \models T_1 \cup T_2$.

Finally, at the root $u_0 \in \Delta^{\mathcal{M}}$, since $(s(u_0), w(u_0)) = (s_0, w_0)$ with $s_0 \in C_1^{\mathcal{I}_\infty}$ and $w_0 \notin C_2^{\mathcal{J}_\infty}$, Claim 6 yields $u_0 \in C_1^{\mathcal{M}}$ and $u_0 \notin C_2^{\mathcal{M}}$, contradicting Claim 1 ($T_1 \cup T_2 \models C_1 \equiv C_2$). Hence $C_1$ is explicitly definable from $\Sigma$ under $T_1$. $\square$

---

## 3. Remarks

- **Why Theorem 4.18 fails to block $\mathcal{ALCH}(\cap)$:** In Theorem 4.18 (pp. 385–386) of ten Cate, Franconi, and Seylan (2013), $T$ consists of $S \sqsubseteq R_1$, $S \sqsubseteq R_2$, $\exists R_1.A \sqcap \forall S.\bot \sqsubseteq \forall R_2.\neg A$, and $\exists R_1.\neg A \sqcap \forall S.\bot \sqsubseteq \forall R_2.A$, with $\Sigma = \{R_1, R_2\}$. Their two models $\mathcal{I}, \mathcal{J}$ are $\Sigma$-$\mathcal{ALCH}$-bisimilar (so $\exists S.\top$ has no explicit $\mathcal{ALCH}(\Sigma)$-definition), but in $\mathcal{ALCH}(\cap)$ they are immediately separated by the explicit definition $D = \exists(R_1 \sqcap R_2).\top$, since $s \in (\exists(R_1 \sqcap R_2).\top)^{\mathcal{I}}$ while $w \notin (\exists(R_1 \sqcap R_2).\top)^{\mathcal{J}}$.
- **Non-constructive nature:** Like the model-theoretic proof of CBP for $\mathcal{ALCQ}$ cited in Section 5 (p. 394), this proof uses $\omega$-saturation and compactness and establishes existence of an explicit definition without giving an effective algorithm or size upper bound.

---

## 4. Scope and Non-Claims

- This proof resolves the exact open question in Section 5 (p. 394) of ten Cate, Franconi, and Seylan (*JAIR* **48**, 2013) affirmatively: $\mathcal{ALCH}$ extended with the role conjunction constructor $\sqcap$ has the projective Beth definability property (BP), both for atomic role inclusions $P_1 \sqsubseteq P_2$ and for conjunctive role inclusions $R_1 \sqsubseteq R_2$.
- It does **not** settle: (a) Beth definability in the finite (BPF) or the finite model property (FMP) for $\mathcal{ALCH}(\cap)$; (b) BP for extensions of $\mathcal{ALCH}(\cap)$ with transitive roles ($\mathcal{S}$), inverse roles ($\mathcal{I}$), functionality/number restrictions ($\mathcal{F}, \mathcal{Q}$), or nominals ($\mathcal{O}$); (c) the other open questions in Section 5 (a minimal extension of $\mathcal{ALCFI}$ having BPF, or an exponential lower bound for first-order explicit definitions); or (d) effective computation, interpolant-size bounds, or Craig interpolation for arbitrary distinct TBox pairs $\langle T_1, T_2 \rangle$.
- It uses standard first-order model theory (compactness and existence of $\omega$-saturated elementary extensions in finite signatures; Chang & Keisler, *Model Theory*, Corollary 5.1.5 / Theorem 5.1.14).
- `verify.py` provides finitary pure-integer checks illustrating Theorem 4.18's repair by $\exists(R_1 \sqcap R_2).\top$ (across all $16{,}400$ interpretations of domain sizes $1$ and $2$, including self-loops), disjoint-union invariance, the role-entailment closure $\mathrm{cl}_{T_i}^{\Sigma_i}(\Gamma)$, the finite-depth tree-amalgamation construction across $6$ cases (atomic RIAs, complex conjunctive RIAs, $\Gamma = \emptyset$, semantic role inclusion via $\top \sqsubseteq \forall P.\bot$, accidental extra $\Sigma$-roles, and a cyclic depth-$3$ amalgamation with conjunctive RIAs and mixed CIAs), the Truth Lemma on concepts of role depth $\le 1$ across all $6$ cases and on nested depth-$2$ concepts on the cyclic depth-$3$ tree, and necessity of $\mathrm{cl}_{T_i}^{\Sigma_i}(\Gamma)$; the universal theorem over infinite interpretations is established by the proof above.
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
