# First-Order Extension of Avron–Lahav (LMCS 2010) to Constructive $(n, k)$-ary Quantifiers

**Target:** `targets/avron-lahav-lmcs2010-constructive-connectives`  
**Source:** Arnon Avron and Ori Lahav, *On Constructive Connectives and Systems*, *Logical Methods in Computer Science* **6**(4:12), 2010, pp. 1–20 (`doi:10.2168/LMCS-6(4:12)2010`, `arXiv:1011.4384v2`, `lmcs:967`), §8 p. 19, **Part 2**:
> *"Another future goal is to extend our results to first-order logic, and identify constructive quantifiers as well (for semi-classical quantifiers this was done in [5])."*

Here `[5]` is Arnon Avron and Anna Zamansky, *Canonical calculi with $(n, k)$-ary quantifiers*, *Logical Methods in Computer Science* **4**(3:2), 2008, pp. 1–23 (`doi:10.2168/LMCS-4(3:2)2008`, `lmcs:1139`).

## Summary of Results and Exact Scope

We resolve **§8 Part 2** completely—in fact for **all** $(n, k)$-ary quantifiers with $n \ge 1, k \ge 0$ (and propositional constants $n = k = 0$), strictly bypassing the $k \ge 2$ obstruction encountered by the distributional 2Nmatrices of `[5]` §5 by using direct **relational** rule-fulfilment in expanding-domain non-deterministic Kripke-style frames.

**Main Theorems proved below:**
1. **Decidability of Coherence (Theorem 2.1):** For every finite canonical first-order system $G$ with $(n, k)$-ary quantifiers, coherence (classical unsatisfiability of $\mathrm{Rnm}(S_1 \cup S_2 \cup S_3)$ for every dual pair of rules for $Q$) is decidable (bounded model property of size $\le \max(1, |\mathrm{Con}(\mathrm{Rnm})|)$).
2. **Strong Soundness and Strong Completeness (Theorems 4.1 & 4.2):** Every coherent first-order canonical system $G$ is strongly sound and strongly complete with respect to the class of $G$-legal expanding-domain non-deterministic Kripke $\mathcal{L}$-frames $\mathcal{W} = \langle W, \le, \{D_a\}_{a \in W}, I, v \rangle$.
3. **Equivalence of Strong Consistency, Coherence, and Strong Cut-Elimination (Theorem 4.3 & Corollary 4.4):** For every first-order canonical system $G$ over $\mathcal{L}$ containing $\mathcal{L}^n_k(\mathrm{Con})$ for every $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$ (i.e., at least $n$ distinct $k$-ary predicate symbols and enough constants for $\mathrm{Con}(\mathrm{Rnm})$; or stating (1) over $\mathcal{L} \cup \mathcal{L}^n_k(\mathrm{Con})$ as in `[5]` Def. 2.1 / Thm. 4.7), the following are equivalent:
   - (1) $G$ is **atomically strongly consistent** (no classically satisfiable set $\Theta$ of atomic clauses over $\mathcal{L}$, closed under substitution, derives $\Rightarrow$ in $G$);
   - (2) $G$ is **coherent**;
   - (3) $G$ admits **strong cut-elimination** (whenever $S$ is closed under substitution and $S \vdash_G^{\mathrm{seq}} s$, there is an $S$-proof of $s$ from $S$).
4. **Analyticity and Strong Conservativity (Theorems 5.1 & 5.2):** Every $G$-legal $U_1$-semiframe extends to a $G$-legal $U_2$-semiframe (for $U_1 \subseteq U_2$ closed under term-instance subformulas, congruence, and persistence); consequently, extending a coherent system $G_1$ by coherent canonical rules for fresh connectives/quantifiers yields a strongly conservative extension $G_2$.
5. **Sharpness and Exact Boundaries (Section 6):**
   - **Propositional strong consistency is strictly weaker than coherence for $k \ge 1$** (Section 6.1, Proposition 6.1: explicit incoherent $(1, 1)$-ary counterexample validated by all singleton-domain frames).
   - **Expanding domains are essential** for standard intuitionistic quantifier rules (Section 6.2: constant domains validate $\forall x(p(x) \lor q) \to (\forall x\, p(x)) \lor q$, which is refuted on a 2-world expanding-domain frame).
   - **Relational vs. distributional semantics at $k = 2$** (Section 6.3, Proposition 6.2: the $(1, 2)$-ary rule pair from `[5]` §5 that breaks distributional 2Nmatrices satisfies all our theorems cleanly under relational Kripke rule-fulfilment).
   - **Standard non-deterministic constructive quantifiers:** $\forall, \exists$, bounded $\forall, \exists$, weak universal $\forall^w$, and weak existential $\tilde\exists$ (with hard negative premises) are captured modularly; $\forall^w$ and $\tilde\exists$ are strictly non-deterministic.

**Explicit Non-Claims / Out of Scope:**
- **§8 Part 1** (*an independent semantic characterization of basic constructive connectives* without reference to canonical rules) is **not** claimed or proved here.
- **Strong decidability** (AL2010 Theorem 7.4) holds for $k = 0$ (propositional) and **fails** for $k \ge 1$, because first-order intuitionistic logic $\mathbf{LJ}$ (with $\supset, \bot, \forall, \exists$) is a coherent canonical system with $k \le 1$ and is undecidable.
- **Equality and second-order quantifiers** (e.g. Henkin quantifiers $Q_H$, which require function variables rather than finite first-order canonical rules) are outside this framework.
- **Algorithmic cut-elimination** is not claimed (following AL2010 Def. 6.7 and `[5]` fn. 3, cut-elimination means existence of $S$-proofs / cut-free proofs).
- **Empty domains** are excluded ($D_a \neq \emptyset$ for all $a \in W$, matching classical FOL and `[5]` Def. 3.2).
- **Necessary condition for standard (weak) cut-elimination:** coherence is sufficient but not necessary (AL2010 Example 4.7 / Remark 6.15 for $k = 0$; `[5]` Example 4.11 for $k = 1$).
- Proofs are not formalized in Lean 4 and not externally peer-reviewed.

---

## 1. First-Order Canonical Systems with $(n, k)$-ary Quantifiers

Let $\mathcal{L}$ be a first-order language consisting of individual constants, function symbols, predicate symbols, a countably infinite set of variables $\mathrm{Var} = \{v_1, v_2, \dots\}$, and a set of quantifiers $Q$, each having an arity $(n, k)$ with either $n \ge 1, k \ge 0$ or $n = k = 0$ (propositional constants such as $\bot$). We write $\vec{v} = (v_1, \dots, v_k)$ and $\vec{z} = (z_1, \dots, z_k)$ for tuples of distinct variables; when $k = 0$, $Q$ is an $n$-ary propositional connective and the tuple is empty.

**Conventions on $\alpha$-equivalence and variables.** Let $\equiv_\alpha$ denote $\alpha$-equivalence of formulas (as in `[5]` Lemma 1.2). Throughout this paper, we **identify $\alpha$-equivalent formulas**—i.e., formulas are taken as $\equiv_\alpha$-equivalence classes, and all substitutions $\sigma$ are capture-avoiding (bound variables are renamed fresh whenever needed, so every term $t$ is free for $z_j$ in every formula class). Consequently, the free-variable condition is automatically satisfied for every finite sequent/rule application and imposes no extra restriction on assumption sets $S$ or target sequents $s_0$.

A *non-strict single-conclusion sequent* (henceforth *sequent*) is $\Gamma \Rightarrow E$, where $\Gamma$ is a finite set of $\mathcal{L}$-formulas and $E$ is a set of $\mathcal{L}$-formulas with $|E| \le 1$. We write $\Gamma \Rightarrow$ for $\Gamma \Rightarrow \emptyset$ (*negative*) and $\Gamma \Rightarrow \phi$ for $\Gamma \Rightarrow \{\phi\}$ (*definite*).

### Definition 1.1 (Simplified language $\mathcal{L}^n_k(\mathrm{Con})$, cf. `[5]` Def. 2.1)
For $n \ge 0, k \ge 0$ (with $k = 0$ if $n = 0$) and a set of constants $\mathrm{Con}$ disjoint from $\mathrm{Var}$, $\mathcal{L}^n_k(\mathrm{Con})$ is the quantifier-free, function-free first-order language with $n$ $k$-ary predicate symbols $p_1, \dots, p_n$, constants $\mathrm{Con}$, and variables $\mathrm{Var}$. A *clause* over $\mathcal{L}^n_k(\mathrm{Con})$ is a non-strict single-conclusion sequent $\Pi \Rightarrow E$ ($|E| \le 1$) consisting solely of atomic formulas of $\mathcal{L}^n_k(\mathrm{Con})$.

### Definition 1.2 (Canonical quantificational rules, combining AL2010 Def. 3.1–3.2 & `[5]` Def. 2.2)
Let $Q$ be an $(n, k)$-ary quantifier of $\mathcal{L}$, and abbreviate $A_Q := Q\vec{v}(p_1(\vec{v}), \dots, p_n(\vec{v}))$.
1. A *canonical right-introduction rule* for $Q$ is an expression
   $$r = \{\Pi_i \Rightarrow E_i\}_{1 \le i \le m} \;/\; \Rightarrow A_Q \qquad (m \ge 0),$$
   where each $\Pi_i \Rightarrow E_i$ is a clause over $\mathcal{L}^n_k(\mathrm{Con})$ (called a *premise*, or *hard premise*, of $r$).
2. A *canonical left-introduction rule* for $Q$ is an expression
   $$r = \langle \{\Pi_i \Rightarrow E_i\}_{1 \le i \le m},\; \{\Sigma_j \Rightarrow\}_{1 \le j \le \ell} \rangle \;/\; A_Q \Rightarrow \qquad (m, \ell \ge 0),$$
   where each $\Pi_i \Rightarrow E_i$ is a clause over $\mathcal{L}^n_k(\mathrm{Con})$ (*hard premises*) and each $\Sigma_j \Rightarrow$ is a negative clause over $\mathcal{L}^n_k(\mathrm{Con})$ (*soft premises*).

Write $\mathrm{Con}(r)$ and $\mathrm{Var}(r)$ for the finite sets of constants and variables occurring in the premises of $r$.

### Definition 1.3 (Rule mappings and applications, cf. `[5]` Def. 2.3–2.4 & AL2010 Def. 3.1–3.2)
Let $r$ be an $(n, k)$-ary canonical rule for $Q$, let $\Delta$ be a finite set of $\mathcal{L}$-formulas, and let $\vec{z} = (z_1, \dots, z_k)$ be distinct variables of $\mathcal{L}$. An *$\langle r, \Delta, \vec{z} \rangle$-mapping* $\chi$ assigns:
- to each $1 \le i \le n$, an $\mathcal{L}$-formula $\chi[p_i]$;
- to each $y \in \mathrm{Var}(r)$, a variable $\chi[y] \in \mathrm{Var}$, with $\chi[x] \neq \chi[y]$ for $x \neq y$;
- to each $c \in \mathrm{Con}(r)$, an $\mathcal{L}$-term $\chi[c]$ containing no variable $\chi[y]$ for any $y \in \mathrm{Var}(r)$;

such that whenever $p_i(t_1, \dots, t_k)$ occurs in $r$ and $1 \le j \le k$: (i) $\chi[t_j]$ is free for $z_j$ in $\chi[p_i]$, and (ii) if $t_j \in \mathrm{Var}(r)$, then $\chi[t_j] \notin \mathrm{FV}(\Delta \cup \{Q\vec{z}(\chi[p_1], \dots, \chi[p_n])\})$. We extend $\chi$ to atoms by simultaneous substitution $\chi[p_i(t_1, \dots, t_k)] := \chi[p_i]\{\chi[t_1]/z_1, \dots, \chi[t_k]/z_k\}$ and pointwise to sets of atoms.

- An *application* of a right rule $r = \{\Pi_i \Rightarrow E_i\}_{i=1}^m / \Rightarrow A_Q$, with $\chi$ an $\langle r, \Gamma, \vec{z} \rangle$-mapping, is:
  $$\frac{\{\Gamma, \chi[\Pi_i] \Rightarrow \chi[E_i]\}_{1 \le i \le m}}{\Gamma \Rightarrow Q\vec{z}(\chi[p_1], \dots, \chi[p_n])}.$$
- An *application* of a left rule $r = \langle \{\Pi_i \Rightarrow E_i\}_{i=1}^m, \{\Sigma_j \Rightarrow\}_{j=1}^\ell \rangle / A_Q \Rightarrow$, with $\chi$ an $\langle r, \Gamma \cup E, \vec{z} \rangle$-mapping, is:
  $$\frac{\{\Gamma, \chi[\Pi_i] \Rightarrow \chi[E_i]\}_{1 \le i \le m} \qquad \{\Gamma, \chi[\Sigma_j] \Rightarrow E\}_{1 \le j \le \ell}}{\Gamma, Q\vec{z}(\chi[p_1], \dots, \chi[p_n]) \Rightarrow E}.$$

### Definition 1.4 (Canonical system and $S$-proofs)
A *canonical system* $G$ over $\mathcal{L}$ has:
1. Axioms $\phi \Rightarrow \phi$ (on $\equiv_\alpha$-equivalence classes);
2. Weakening and cut rules:
   $$\frac{\Gamma \Rightarrow E}{\Gamma, \Delta \Rightarrow E} \qquad \frac{\Gamma \Rightarrow}{\Gamma \Rightarrow \psi} \qquad \frac{\Gamma \Rightarrow \phi \qquad \Delta, \phi \Rightarrow E}{\Gamma, \Delta \Rightarrow E};$$
3. Only canonical right- and left-introduction rules (Definition 1.2) as logical rules.

For a set of sequents $S$, we write $S \vdash_G^{\mathrm{seq}} s$ if $s$ is derivable from $S$ in $G$. A derivation is an *$S$-proof* (cf. AL2010 Def. 6.2, `[5]` Def. 4.5) if the cut formula $\phi$ of every cut in it occurs in some sequent of $S$.

### Examples 1.5 (Constructive quantifiers)
1. **Intuitionistic $\forall$** ($(1, 1)$-ary): $\{\Rightarrow p_1(v_1)\} / \Rightarrow \forall v_1 p_1(v_1)$ and $\langle \emptyset, \{p_1(c) \Rightarrow\} \rangle / \forall v_1 p_1(v_1) \Rightarrow$.
2. **Intuitionistic $\exists$** ($(1, 1)$-ary): $\{\Rightarrow p_1(c)\} / \Rightarrow \exists v_1 p_1(v_1)$ and $\langle \emptyset, \{p_1(v_1) \Rightarrow\} \rangle / \exists v_1 p_1(v_1) \Rightarrow$.
3. **Bounded intuitionistic $\forall, \exists$** ($(2, 1)$-ary):
   - $\forall$: $\{p_1(v_1) \Rightarrow p_2(v_1)\} / \Rightarrow \forall v_1(p_1(v_1), p_2(v_1))$ and $\langle \{\Rightarrow p_1(c)\}, \{p_2(c) \Rightarrow\} \rangle / \forall v_1(p_1(v_1), p_2(v_1)) \Rightarrow$.
   - $\exists$: $\{\Rightarrow p_1(c), \Rightarrow p_2(c)\} / \Rightarrow \exists v_1(p_1(v_1), p_2(v_1))$ and $\langle \emptyset, \{p_1(v_1), p_2(v_1) \Rightarrow\} \rangle / \exists v_1(p_1(v_1), p_2(v_1)) \Rightarrow$.
4. **Weak universal $\forall^w$** ($(1, 1)$-ary, hard negative left premise): $\{\Rightarrow p_1(v_1)\} / \Rightarrow \forall^w v_1 p_1(v_1)$ and $\langle \{p_1(c) \Rightarrow\}, \emptyset \rangle / \forall^w v_1 p_1(v_1) \Rightarrow$.
5. **Weak existential $\tilde\exists$** ($(1, 1)$-ary, hard negative left premise with eigenvariable): $\{\Rightarrow p_1(c)\} / \Rightarrow \tilde\exists v_1 p_1(v_1)$ and $\langle \{p_1(v_1) \Rightarrow\}, \emptyset \rangle / \tilde\exists v_1 p_1(v_1) \Rightarrow$.
6. **Absurdity $\bot$** ($(0, 0)$-ary): no right rule, and $\langle \emptyset, \emptyset \rangle / \bot \Rightarrow$.
7. **Propositional connectives** ($(n, 0)$-ary): exact AL2010 Def. 3.1–3.2 rules.

---

## 2. Coherence and Its Decidability

For two sets of clauses $\Theta_1, \Theta_2$ over $\mathcal{L}^n_k(\mathrm{Con})$, write $\mathrm{Rnm}(\Theta_1 \cup \Theta_2) := \Theta_1 \cup \Theta_2'$, where $\Theta_2'$ is obtained from $\Theta_2$ by bijectively renaming all constants and variables occurring in $\Theta_2$ that also occur in $\Theta_1$ to fresh constants and variables disjoint from $\Theta_1$ (cf. `[5]` Def. 2.8). Note that $\Theta_1$ and $\Theta_2'$ share no constants and no variables.

### Definition 2.1 (Coherence, combining AL2010 Def. 4.3 & `[5]` Def. 2.9)
A set $R$ of canonical rules for an $(n, k)$-ary quantifier $Q$ is *coherent* iff for every left rule $\langle S_1, S_2 \rangle / A_Q \Rightarrow$ in $R$ and every right rule $S_3 / \Rightarrow A_Q$ in $R$, the set of clauses $\mathrm{Rnm}((S_1 \cup S_2) \cup S_3)$ is classically unsatisfiable (i.e., has no classical $\mathcal{L}^n_k$-structure with nonempty domain in which all clauses hold under all variable assignments). A canonical system $G$ is *coherent* iff the rule set for every connective/quantifier $Q$ in $G$ is coherent.

*(Remark: when $k = 0$, $\mathrm{Rnm}(S_1 \cup S_2 \cup S_3) = S_1 \cup S_2 \cup S_3$, recovering AL2010 Def. 4.3 verbatim. Notice that for classical satisfaction, a left rule's hard premises $S_1$ and soft premises $S_2$ collapse into $S_1 \cup S_2$, because in a single classical world absolute truth and local truth coincide.)*

### Theorem 2.1 (Decidability of Coherence)
For every finite set of clauses $\Phi$ over $\mathcal{L}^n_k(\mathrm{Con})$, $\Phi$ is classically satisfiable iff $\Phi$ is satisfiable in a structure $\mathcal{N} = \langle D, I \rangle$ with $1 \le |D| \le \max(1, |\mathrm{Con}(\Phi)|)$. Hence coherence of any finite canonical system $G$ is decidable for all $n, k \ge 0$.

**Proof.** The $(\Leftarrow)$ direction is trivial. For $(\Rightarrow)$, let $\mathcal{N} = \langle D, I \rangle$ ($D \neq \emptyset$) satisfy $\Phi$. Set $D_0 := \{I[c] \mid c \in \mathrm{Con}(\Phi)\}$ if $\mathrm{Con}(\Phi) \neq \emptyset$, and pick any singleton $D_0 = \{d_0\} \subseteq D$ otherwise. Then $1 \le |D_0| \le \max(1, |\mathrm{Con}(\Phi)|)$. Define $\mathcal{N}_0 = \langle D_0, I_0 \rangle$ by keeping $I_0[c] = I[c] \in D_0$ and restricting $I_0[p_i] := I[p_i]|_{D_0^k}$. Since $\mathcal{L}^n_k(\mathrm{Con})$ has no function symbols and every clause $\Pi \Rightarrow E \in \Phi$ is universally quantified over its variables, any assignment $\eta : \mathrm{Var} \to D_0$ is also an assignment into $D$ and evaluates every atom identically in $\mathcal{N}_0$ and $\mathcal{N}$. Thus $\mathcal{N}_0$ satisfies $\Phi$. (If $\Phi$ contains the empty clause $\Rightarrow$, neither direction holds in any nonempty structure.) $\square$

### Definition 2.2 (Atomic Strong Consistency)
A canonical system $G$ is *atomically strongly consistent* iff for every set $\Theta$ of atomic clauses over $\mathcal{L}$ (with $|E| \le 1$, no bound variables) that is classically satisfiable and closed under substitution, $\Theta \not\vdash_G^{\mathrm{seq}} \Rightarrow$.

*(When $G$ is purely propositional, taking $\Theta = \{\Rightarrow p_1, p_2 \Rightarrow\}$ recovers AL2010 Def. 4.8. Section 6.1 proves that the propositional condition alone is strictly weaker than coherence when $k \ge 1$.)*

---

## 3. Expanding-Domain Non-Deterministic Kripke Semantics

### Definition 3.1 (Expanding-domain $\mathcal{L}$-frame and $U$-semiframe)
An *expanding-domain Kripke structure* for $\mathcal{L}$ is a tuple $\langle W, \le, \{D_a\}_{a \in W}, I \rangle$ such that:
1. $(W, \le)$ is a nonempty partially ordered set.
2. For each $a \in W$, $D_a$ is a nonempty set, and $a \le b \implies D_a \subseteq D_b$.
3. $I = \{I_a\}_{a \in W}$ interprets:
   - each constant $c$ of $\mathcal{L}$ as $I_a[c] \in D_a$, with $I_a[c] = I_b[c]$ for $a \le b$;
   - each $m$-ary function symbol $f$ as $I_a[f] : D_a^m \to D_a$, with $I_b[f]|_{D_a^m} = I_a[f]$ for $a \le b$;
   - each $m$-ary predicate symbol $P$ as $I_a[P] : D_a^m \to \{t, f\}$, persistently: $a \le b$ and $I_a[P](\vec{d}) = t \implies I_b[P](\vec{d}) = t$.

For each $a \in W$, let $\mathcal{L}(D_a)$ expand $\mathcal{L}$ with fresh individual constants $\{\bar{d} \mid d \in D_a\}$ interpreted by $I_a[\bar{d}] := d$, and extend $I_a$ to all closed terms $\mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_a)}$ inductively via $I_a[f(t_1, \dots, t_m)] := I_a[f](I_a[t_1], \dots, I_a[t_m])$. By (2)–(3), $a \le b$ implies $\mathcal{L}(D_a) \subseteq \mathcal{L}(D_b)$ and $I_b[t] = I_a[t] \in D_a$ for every $t \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_a)}$.

Define the world-local congruence $\sim_a$ on $\mathcal{L}(D_a)$-terms and formulas exactly as in `[5]` Def. 3.5 (generated by $I_a[t] = I_a[t']$ for closed terms $t, t' \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_a)}$, term/predicate congruence, and $\alpha$-equivalence for all quantifiers $Q$). Notice:
- $\equiv_\alpha \;\subseteq\; \sim_a$;
- if $\psi \sim_a \psi'$ and $t \sim_a t'$ ($t, t'$ closed), then $\psi\{t/x\} \sim_a \psi'\{t'/x\}$ (`[5]` Lemma 3.6);
- if $a \le b$ and $\psi \sim_a \psi'$, then $\psi \sim_b \psi'$.

Let $U = \{U_a\}_{a \in W}$ be a family of sets of closed sentences $U_a \subseteq \mathrm{Sent}(\mathcal{L}(D_a))$ closed under: (i) $\sim_a$; (ii) immediate term-instance subformulas ($Q\vec{z}(\psi_1, \dots, \psi_n) \in U_a \implies \psi_i\{\overline{d_1}/z_1, \dots, \overline{d_k}/z_k\} \in U_a$ for all $1 \le i \le n$ and $d_1, \dots, d_k \in D_a$); and (iii) persistence ($a \le b \implies U_a \subseteq U_b$).

A *$U$-semiframe* is a tuple $\mathcal{W} = \langle W, \le, \{D_a\}_{a \in W}, I, v \rangle$ where $v$ assigns a truth value $v(a, \phi) \in \{t, f\}$ to every $a \in W$ and $\phi \in U_a$, satisfying:
- **(Congruence)** $\phi \sim_a \phi' \implies v(a, \phi) = v(a, \phi')$;
- **(Atomic)** $v(a, P(t_1, \dots, t_m)) = I_a[P](I_a[t_1], \dots, I_a[t_m])$;
- **(Persistence)** $a \le b$, $\phi \in U_a$, and $v(a, \phi) = t \implies v(b, \phi) = t$.

When $U_a = \mathrm{Sent}(\mathcal{L}(D_a))$ for all $a \in W$, $\mathcal{W}$ is called an *$\mathcal{L}$-frame*.

### Definition 3.2 (Truth of sequents in $\mathcal{W}$)
An *$a$-substitution* is a map $\sigma : \mathrm{Var} \to \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_a)}$, extended to formulas by replacing every free variable $x$ by $\sigma[x]$ (capture-free because $\sigma[x]$ is closed).
1. A sequent $\Gamma \Rightarrow E$ is *locally true in $a \in W$ under $\sigma$* iff $\sigma[\Gamma] \cup \sigma[E] \subseteq U_a$, and either $v(a, \sigma[\psi]) = f$ for some $\psi \in \Gamma$, or $E = \{\phi\}$ and $v(a, \sigma[\phi]) = t$.
2. $\Gamma \Rightarrow E$ is *locally true in $a$* iff it is locally true in $a$ under every $a$-substitution $\sigma$.
3. $\mathcal{W}$ is a *model* of $\Gamma \Rightarrow E$ iff $\Gamma \Rightarrow E$ is locally true in every $a \in W$ (equivalently: for every $a \in W$, every $a$-substitution $\sigma$, and every $b \ge a$, $\sigma[\Gamma] \Rightarrow \sigma[E]$ is locally true in $b$, since every $a$-substitution is also a $b$-substitution). $\mathcal{W}$ is a model of a set $S$ of sequents if it is a model of every $s \in S$.

### Definition 3.3 (Rule fulfilment and $G$-legality — relational formulation)
Let $\mathcal{W} = \langle W, \le, \{D_a\}_{a \in W}, I, v \rangle$ be a $U$-semiframe, let $a \in W$, let $r$ be an $(n, k)$-ary canonical rule for $Q$, and let $\theta = Q\vec{z}(\psi_1, \dots, \psi_n) \in U_a$ (so each $\psi_i$ is an $\mathcal{L}(D_a)$-formula with $\mathrm{FV}(\psi_i) \subseteq \{z_1, \dots, z_k\}$).

For any $b \ge a$, any constant assignment $\mu : \mathrm{Con}(r) \to D_a$, and any variable assignment $\eta : \mathrm{Var}(r) \to D_b$, define the Boolean evaluation $\mathrm{ev}_{b, \mu, \eta}$ on atoms of $\mathcal{L}^n_k(\mathrm{Con}(r))$ by:
$$\mathrm{ev}_{b, \mu, \eta}\bigl(p_i(t_1, \dots, t_k)\bigr) := v\bigl(b,\; \psi_i\{\overline{t_1^*}/z_1, \dots, \overline{t_k^*}/z_k\}\bigr),$$
where $t_j^* = \mu(t_j)$ if $t_j \in \mathrm{Con}(r)$ and $t_j^* = \eta(t_j)$ if $t_j \in \mathrm{Var}(r)$. (Well-defined because $\mu(t_j) \in D_a \subseteq D_b$, $\eta(t_j) \in D_b$, and $U_b$ is closed under immediate term-instance subformulas and persistence.)

We say $\mu : \mathrm{Con}(r) \to D_a$ *fulfils $r$ at $(a, \theta)$* iff:
- For every **hard premise** $\Pi \Rightarrow E$ of $r$, every $b \ge a$, and every $\eta : \mathrm{Var}(r) \to D_b$, the clause $\Pi \Rightarrow E$ is classically satisfied by $\mathrm{ev}_{b, \mu, \eta}$; and
- (If $r$ is a left rule) for every **soft premise** $\Sigma \Rightarrow$ of $r$ and every $\eta : \mathrm{Var}(r) \to D_a$, the clause $\Sigma \Rightarrow$ is classically satisfied by $\mathrm{ev}_{a, \mu, \eta}$.

We say $\mathcal{W}$ *respects* $r$ iff for every $a \in W$ and every $\theta = Q\vec{z}(\psi_1, \dots, \psi_n) \in U_a$: whenever some $\mu : \mathrm{Con}(r) \to D_a$ fulfils $r$ at $(a, \theta)$, we have $v(a, \theta) = t$ if $r$ is a right rule, and $v(a, \theta) = f$ if $r$ is a left rule. A $U$-semiframe $\mathcal{W}$ is *$G$-legal* iff it respects every canonical rule of $G$.

*(Sanity check: for $k = 0$, $\mathrm{Con}(r) = \mathrm{Var}(r) = \emptyset$, so $\mu, \eta$ are empty and Definition 3.3 reduces verbatim to AL2010 Def. 5.6. For $\forall$ and $\exists$ of Example 1.5, respecting their rules matches exact standard intuitionistic expanding-domain Kripke semantics: $v(a, \forall z\psi) = t \iff \forall b \ge a\,\forall d \in D_b\, v(b, \psi\{\bar{d}/z\}) = t$, and $v(a, \exists z\psi) = t \iff \exists d \in D_a\, v(a, \psi\{\bar{d}/z\}) = t$.)*

Write $S \models_G^{\mathrm{seq}} s$ iff every $G$-legal $\mathcal{L}$-frame that is a model of $S$ is also a model of $s$.

---

## 4. Soundness, Completeness, Coherence, and Strong Cut-Elimination

### Theorem 4.1 (Strong Soundness)
For every canonical system $G$ and every set of sequents $S \cup \{s\}$: if $S \vdash_G^{\mathrm{seq}} s$, then $S \models_G^{\mathrm{seq}} s$.

**Proof.** Let $\mathcal{W} = \langle W, \le, \{D_a\}, I, v \rangle$ be a $G$-legal $\mathcal{L}$-frame that models $S$. We show by induction on derivation height that every derived sequent is locally true in every $a \in W$ under every $a$-substitution $\sigma$. Axioms, assumptions in $S$, weakening, and cut are immediate.

Let $r$ be a canonical left rule $\langle \{\Pi_i \Rightarrow E_i\}_{i=1}^m, \{\Sigma_j \Rightarrow\}_{j=1}^\ell \rangle / A_Q \Rightarrow$ of arity $(n, k)$ applied via an $\langle r, \Gamma \cup E, \vec{z} \rangle$-mapping $\chi$ to derive $\Gamma, Q\vec{z}(\chi[p_1], \dots, \chi[p_n]) \Rightarrow E$, and assume all premises hold everywhere in $\mathcal{W}$. Fix $a \in W$ and an $a$-substitution $\sigma$. If $v(a, \sigma[\gamma]) = f$ for some $\gamma \in \Gamma$, or $E = \{\theta_0\}$ and $v(a, \sigma[\theta_0]) = t$, the conclusion is already locally true in $a$ under $\sigma$. Otherwise, $v(a, \sigma[\gamma]) = t$ for all $\gamma \in \Gamma$ (hence $v(b, \sigma[\gamma]) = t$ for all $b \ge a$ by persistence), and $E$ is either empty or $\{\theta_0\}$ with $v(a, \sigma[\theta_0]) = f$.

For each $1 \le i \le n$, let $\psi_i$ be obtained from $\chi[p_i]$ by substituting $\sigma[w]$ for every $w \in \mathrm{FV}(\chi[p_i]) \setminus \{z_1, \dots, z_k\}$. Since each $\sigma[w]$ is closed, no capture occurs, and $\theta := \sigma[Q\vec{z}(\chi[p_1], \dots, \chi[p_n])] = Q\vec{z}(\psi_1, \dots, \psi_n)$. Define $\mu : \mathrm{Con}(r) \to D_a$ by $\mu(c) := I_a[\sigma[\chi[c]]] \in D_a$.

- **Hard premises.** Fix $1 \le i \le m$, $b \ge a$, and $\eta : \mathrm{Var}(r) \to D_b$. Define the $b$-substitution $\sigma'$ by $\sigma'(\chi[y]) := \overline{\eta(y)}$ for each $y \in \mathrm{Var}(r)$ (well-defined because $\chi$ is injective on $\mathrm{Var}(r)$) and $\sigma'(w) := \sigma(w)$ for all other variables $w$ (valid since $D_a \subseteq D_b$).
  - For every $\gamma \in \Gamma$, since $\chi[y] \notin \mathrm{FV}(\Gamma)$, $\sigma'[\gamma] = \sigma[\gamma]$, so $v(b, \sigma'[\gamma]) = t$.
  - For every atom $p_q(t_1, \dots, t_k)$ in $\Pi_i \cup E_i$, we have $\chi[p_q(t_1, \dots, t_k)] = \chi[p_q]\{\chi[t_1]/z_1, \dots, \chi[t_k]/z_k\}$. By Definition 1.3, each $\chi[t_j]$ is free for $z_j$ in $\chi[p_q]$; for each $t_j \in \mathrm{Con}(r)$, $\chi[t_j]$ contains no $\chi[y]$ ($y \in \mathrm{Var}(r)$), so $\sigma'[\chi[t_j]] = \sigma[\chi[t_j]] \sim_b \overline{I_a[\sigma[\chi[t_j]]]} = \overline{\mu(t_j)}$; for each $t_j \in \mathrm{Var}(r)$, $\sigma'[\chi[t_j]] = \overline{\eta(t_j)}$. Furthermore, no $\chi[y]$ ($y \in \mathrm{Var}(r)$) belongs to $\mathrm{FV}(\chi[p_q]) \setminus \{z_1, \dots, z_k\}$ (as $\chi[y] \notin \mathrm{FV}(Q\vec{z}(\chi[\vec{p}]))$). Because simultaneous substitution replaces all free $z_1, \dots, z_k$ at once and all $\sigma[w], \overline{\eta(y)}$ are closed,
    $$\sigma'\bigl[\chi[p_q(t_1, \dots, t_k)]\bigr] = \psi_q\bigl\{\sigma'[\chi[t_1]]/z_1, \dots, \sigma'[\chi[t_k]]/z_k\bigr\} \sim_b \psi_q\bigl\{\overline{t_1^*}/z_1, \dots, \overline{t_k^*}/z_k\bigr\}.$$
    (This holds even if some $\chi[y]$ equals some $z_j$: any free $z_j$ in $\chi[p_q]$ was replaced simultaneously by $\chi[t_j]$ before $\sigma'$ acts.) By congruence invariance, $v(b, \sigma'[\chi[p_q(t_1, \dots, t_k)]]) = \mathrm{ev}_{b, \mu, \eta}(p_q(t_1, \dots, t_k))$.
  - Since $\Gamma, \chi[\Pi_i] \Rightarrow \chi[E_i]$ is locally true in $b$ under $\sigma'$ and all of $\sigma'[\Gamma]$ evaluate to $t$ at $b$, the clause $\Pi_i \Rightarrow E_i$ is satisfied by $\mathrm{ev}_{b, \mu, \eta}$.

- **Soft premises.** Fix $1 \le j \le \ell$ and $\eta : \mathrm{Var}(r) \to D_a$. Define the $a$-substitution $\sigma'$ identically (with $b = a$). Since $\chi[y] \notin \mathrm{FV}(\Gamma \cup E)$ for all $y \in \mathrm{Var}(r)$, we have $\sigma'[\Gamma] = \sigma[\Gamma]$ (all $t$ at $a$) and $\sigma'[E] = \sigma[E]$ (empty or $f$ at $a$). The exact same atom-evaluation identity shows that since $\Gamma, \chi[\Sigma_j] \Rightarrow E$ is locally true in $a$ under $\sigma'$, the clause $\Sigma_j \Rightarrow$ is satisfied by $\mathrm{ev}_{a, \mu, \eta}$.

Hence $\mu$ fulfils $r$ at $(a, \theta)$. Since $\mathcal{W}$ respects $r$, $v(a, \theta) = f$, so the conclusion is locally true in $a$ under $\sigma$.

The proof for a right rule $r = \{\Pi_i \Rightarrow E_i\}_{i=1}^m / \Rightarrow A_Q$ is identical (omitting $E$ and the soft premises), concluding $v(a, \theta) = t$. $\square$

### Theorem 4.2 (Key Completeness / $S$-Proof Lemma)
Let $G$ be a coherent canonical system over $\mathcal{L}$. Let $S$ be a set of $\mathcal{L}$-sequents closed under capture-avoiding $\mathcal{L}$-substitution, and let $s_0 = (\Gamma_0 \Rightarrow E_0)$ be an $\mathcal{L}$-sequent. Then either $s_0$ has an $S$-proof from $S$ in $G$, or there exists a $G$-legal expanding-domain $\mathcal{L}$-frame that is a model of $S$ but not a model of $s_0$.

**Proof.** Assume $s_0$ has no $S$-proof from $S$ in $G$.

**Step 1: Constant expansion and transfer.**  
Let $\kappa := \max(|\mathcal{L}|, \aleph_0)$ (where $|\mathcal{L}|$ is the cardinality of the non-logical signature plus quantifiers of $\mathcal{L}$). Choose pairwise disjoint sets of fresh individual constants $C_0, C_1, C_2, \dots$ not in $\mathcal{L}$, each of cardinality $\kappa$. Set $\mathcal{L}_m := \mathcal{L} \cup \bigcup_{r=0}^m C_r$ and $\mathcal{L}^+ := \mathcal{L} \cup \bigcup_{r=0}^\infty C_r$. Let $S^+$ be the closure of $S$ under capture-avoiding $\mathcal{L}^+$-substitutions.

Let $\mathrm{FV}(s_0) = \{x_1, \dots, x_q\}$, pick distinct constants $a_1, \dots, a_q \in C_0$, and let $s^* = (\Gamma_0^* \Rightarrow E_0^*)$ be obtained from $s_0$ by replacing each free $x_i$ with $a_i$ (capture-free since $a_i$ are constants).

*Claim 1 (Transfer).* $s^*$ has no $S^+$-proof from $S^+$ in $G(\mathcal{L}^+)$.  
*Proof of Claim 1.* Suppose $P$ is a (finite) $S^+$-proof of $s^*$ from $S^+$ in $G(\mathcal{L}^+)$. Working on $\equiv_\alpha$-equivalence classes, pick distinct fresh variables $u_1, \dots, u_q$ not occurring free in $P$ and replace every free occurrence of $x_i$ inside $P$ by $u_i$ (capture-avoidingly; this preserves axioms, rule applications, $S^+$-assumptions, and $S^+$-cut formulas since $S^+$ is closed under capture-avoiding substitution, and leaves $s^*$ fixed since $x_i \notin \mathrm{FV}(s^*)$). Next, apply the replacement $\rho$ mapping $a_i \mapsto x_i$ ($1 \le i \le q$) and mapping every other constant $c \in \bigcup_r C_r$ occurring in $P'$ to a distinct fresh variable $y_c \in \mathrm{Var}$ not occurring free in $P'$. Because $\rho$ acts capture-avoidingly on $\equiv_\alpha$-classes (renaming bound variables fresh as needed) and is injective on constants with image disjoint from $\mathrm{FV}(P')$, it preserves every canonical rule side condition (for every $\chi[c]$, $\rho(\chi[c])$ contains no $\chi[y]$; for every $\chi[y]$, $\chi[y]$ remains fresh for the conclusion and free for $\vec{z}$), maps every $S^+$-assumption $\tau(s')$ ($s' \in S$) to $(\rho \circ \tau)(s') \in S$ (since $\rho \circ \tau$ maps into $\mathrm{Trm}_{\mathcal{L}}$ and $S$ is closed under capture-avoiding $\mathcal{L}$-substitution), maps every $S^+$-cut formula to an $S$-cut formula, and yields an $S$-proof of $\rho(s^*) = s_0$ from $S$ in $G(\mathcal{L})$, a contradiction. $\dashv$

**Step 2: Saturated theories and expanding-domain canonical frame.**  
For $m \ge 0$, a set $T \subseteq \mathrm{Sent}(\mathcal{L}_m)$ and a set $E \subseteq \mathrm{Sent}(\mathcal{L}_m)$ with $|E| \le 1$, call $T$ *$(m, E)$-saturated* iff:
- **(S1) Consistency:** For no finite $\Gamma \subseteq T$ does $\Gamma \Rightarrow E$ have an $S^+$-proof from $S^+$ in $G(\mathcal{L}^+)$.
- **(S2) Maximality:** For every sentence $\psi \in \mathrm{Sent}(\mathcal{L}_m)$, if no finite $\Gamma \subseteq T$ yields an $S^+$-proof of $\Gamma, \psi \Rightarrow E$ from $S^+$, then $\psi \in T$.
- **(S3) Witnessing (Henkin property):** For every finite nonempty set $\Sigma(\vec{y})$ of $\mathcal{L}_m$-formulas with distinct free variables $\vec{y} = (y_1, \dots, y_r)$ (not occurring in any closed sentence), either there exists a finite $\Gamma \subseteq T$ such that $\Gamma, \Sigma(\vec{y}) \Rightarrow E$ has an $S^+$-proof from $S^+$ in $G(\mathcal{L}^+)$, or there exists a tuple $\vec{d} \in (\mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_m})^r$ such that $\Sigma(\vec{d}) \subseteq T$.

*(Remark: (S2) is actually the $r = 0$, $|\Sigma| = 1$ special case of (S3).)*

*Claim 2 (Extension Lemma).* Let $m \ge 0$, $\Gamma_{\mathrm{init}} \cup E \subseteq \mathrm{Sent}(\mathcal{L}_m)$ with $|E| \le 1$, and suppose $C_{\mathrm{wit}} \subseteq C_m$ is a set of cardinality $\kappa$ disjoint from all constants occurring in $\Gamma_{\mathrm{init}} \cup E$. If no finite $\Gamma \subseteq \Gamma_{\mathrm{init}}$ yields an $S^+$-proof of $\Gamma \Rightarrow E$ from $S^+$, then $\Gamma_{\mathrm{init}}$ extends to an $(m, E)$-saturated theory $T \subseteq \mathrm{Sent}(\mathcal{L}_m)$.  
*Proof of Claim 2.* Since $|\mathrm{Fml}(\mathcal{L}_m)| = \kappa$, enumerate as $\{(\Sigma_\alpha, \vec{y}_\alpha)\}_{\alpha < \kappa}$ all pairs consisting of a finite nonempty set $\Sigma_\alpha$ of $\mathcal{L}_m$-formulas and a finite tuple $\vec{y}_\alpha = (y_1, \dots, y_r)$ of distinct variables with $\mathrm{FV}(\Sigma_\alpha) \subseteq \{y_1, \dots, y_r\}$ (including $r = 0$). Define increasing chains $T^{(\alpha)} \subseteq \mathrm{Sent}(\mathcal{L}_m)$ and $U^{(\alpha)} \subseteq C_{\mathrm{wit}}$ by transfinite recursion with $T^{(0)} := \Gamma_{\mathrm{init}}$ and $U^{(0)} := \emptyset$, maintaining the invariants that (i) no finite $\Gamma \subseteq T^{(\alpha)}$ yields an $S^+$-proof of $\Gamma \Rightarrow E$, (ii) every constant of $C_{\mathrm{wit}}$ appearing in $T^{(\alpha)}$ lies in $U^{(\alpha)}$, and (iii) $|U^{(\alpha)}| < \kappa$ for all $\alpha < \kappa$.
- At step $\alpha < \kappa$: if there exists a finite $\Gamma \subseteq T^{(\alpha)}$ such that $\Gamma, \Sigma_\alpha(\vec{y}_\alpha) \Rightarrow E$ has an $S^+$-proof from $S^+$, set $T^{(\alpha+1)} := T^{(\alpha)}$ and $U^{(\alpha+1)} := U^{(\alpha)}$. Otherwise, since $|U^{(\alpha)}| < \kappa$ and $\Sigma_\alpha$ mentions only finitely many constants, pick $r$ distinct constants $\vec{d}_\alpha \in C_{\mathrm{wit}} \setminus (U^{(\alpha)} \cup \mathrm{const}(\Sigma_\alpha))$ and set $T^{(\alpha+1)} := T^{(\alpha)} \cup \Sigma_\alpha(\vec{d}_\alpha)$ and $U^{(\alpha+1)} := U^{(\alpha)} \cup \{\vec{d}_\alpha\} \cup (\mathrm{const}(\Sigma_\alpha) \cap C_{\mathrm{wit}})$. None of $\vec{d}_\alpha$ occurs in $T^{(\alpha)} \cup E \cup \mathrm{const}(\Sigma_\alpha)$ (by invariant (ii) and disjointness of $C_{\mathrm{wit}}$ from $\Gamma_{\mathrm{init}} \cup E$). In any hypothetical (finite) $S^+$-proof $P$ of $\Gamma, \Sigma_\alpha(\vec{d}_\alpha) \Rightarrow E$ ($\Gamma \subseteq T^{(\alpha)}$ finite), pick distinct fresh variables $\vec{u}$ not occurring free in $P$, replace $\vec{d}_\alpha \mapsto \vec{u}$ capture-avoidingly (on $\equiv_\alpha$-classes) to obtain an $S^+$-proof of $\Gamma, \Sigma_\alpha(\vec{u}) \Rightarrow E$, and then rename the free variables $\vec{u} \mapsto \vec{y}_\alpha$ capture-avoidingly (first renaming any colliding internal eigenvariables of the derivation away from $\vec{y}_\alpha$, and leaving the closed sets $\Gamma, E$ fixed) to obtain an $S^+$-proof of $\Gamma, \Sigma_\alpha(\vec{y}_\alpha) \Rightarrow E$, a contradiction. Thus invariant (i) holds; invariant (ii) holds because every constant of $C_{\mathrm{wit}}$ appearing in $T^{(\alpha+1)} = T^{(\alpha)} \cup \Sigma_\alpha(\vec{d}_\alpha)$ lies in $U^{(\alpha)} \cup (\mathrm{const}(\Sigma_\alpha) \cap C_{\mathrm{wit}}) \cup \{\vec{d}_\alpha\} = U^{(\alpha+1)}$; and invariant (iii) holds because only finitely many constants are added.
- At limit ordinals $\lambda \le \kappa$: take unions $T^{(\lambda)} := \bigcup_{\alpha < \lambda} T^{(\alpha)}$ and $U^{(\lambda)} := \bigcup_{\alpha < \lambda} U^{(\alpha)}$. Any finite $\Gamma \subseteq T^{(\lambda)}$ lies in some $T^{(\alpha)}$ ($\alpha < \lambda$), preserving (i); (ii) is immediate; for $\lambda < \kappa$, $|U^{(\lambda)}| \le \sum_{\alpha < \lambda} \aleph_0 < \kappa$ (indeed finite if $\lambda < \omega$, and $|\lambda| < \kappa$ if $\lambda \ge \omega$), preserving (iii).

Set $T := T^{(\kappa)}$. Then (S1) holds by (i), and for every $(\Sigma_\alpha, \vec{y}_\alpha)$ either $\Gamma, \Sigma_\alpha(\vec{y}_\alpha) \Rightarrow E$ is $S^+$-provable for some finite $\Gamma \subseteq T^{(\alpha)} \subseteq T$, or $\Sigma_\alpha(\vec{d}_\alpha) \subseteq T^{(\alpha+1)} \subseteq T$ with $\vec{d}_\alpha \in (\mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_m})^r$. This establishes (S3) and (taking $r = 0, \Sigma_\alpha = \{\psi\}$) (S2). $\dashv$

By Claim 1 and Claim 2 (with $m = 0$, $\Gamma_{\mathrm{init}} = \Gamma_0^*$, $E = E_0^*$, and $C_{\mathrm{wit}} = C_0 \setminus \{a_1, \dots, a_q\}$, which has cardinality $\kappa$), extend $\Gamma_0^*$ to a $(0, E_0^*)$-saturated theory $T_0 \subseteq \mathrm{Sent}(\mathcal{L}_0)$.

Define the poset $(W, \le)$ by:
- $W := \{\langle m, T \rangle \mid m \ge 0,\; T_0 \subseteq T \subseteq \mathrm{Sent}(\mathcal{L}_m),\; T \text{ is } (m, E)\text{-saturated for some } E \subseteq \mathrm{Sent}(\mathcal{L}_m) \text{ with } |E| \le 1\}$;
- $\langle m, T \rangle \le \langle m', T' \rangle \iff (m \le m' \text{ and } T \subseteq T')$.

Then $\langle 0, T_0 \rangle \in W$ (so $W \neq \emptyset$) and $\le$ is a partial order. For each $w = \langle m, T \rangle \in W$, set:
- $D_w := \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_m}$ (nonempty since $C_0 \subseteq \mathcal{L}_m$, and $w \le w' \implies D_w \subseteq D_{w'}$);
- $I_w[c] := c$, $I_w[f](t_1, \dots, t_r) := f(t_1, \dots, t_r)$ (independent of $w$, persistent);
- $I_w[P](t_1, \dots, t_r) := t \iff P(t_1, \dots, t_r) \in T$ (persistent since $T \subseteq T'$).

For each $w = \langle m, T \rangle \in W$ and $\psi \in \mathrm{Sent}(\mathcal{L}(D_w))$, let $\hat{\psi} \in \mathrm{Sent}(\mathcal{L}_m)$ replace every domain constant $\bar{t}$ ($t \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_m}$) by $t$. Because $D_w$ is the free term algebra $\mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_m}$, two closed $\mathcal{L}(D_w)$-terms $t_1, t_2$ satisfy $I_w[t_1] = I_w[t_2]$ iff $\hat{t}_1 = \hat{t}_2$, so $\psi_1 \sim_w \psi_2 \iff \hat{\psi}_1 \equiv_\alpha \hat{\psi}_2$. Moreover, $\widehat{\psi\{\overline{t_1}/z_1, \dots, \overline{t_k}/z_k\}} = \hat{\psi}\{t_1/z_1, \dots, t_k/z_k\}$ (capture-free since $t_j$ are closed).

Define $\hat{v}(w, \phi) \in \{t, f\}$ for all $w = \langle m, T \rangle \in W$ and $\phi \in \mathrm{Sent}(\mathcal{L}_m)$ by induction on $\mathrm{rank}(\phi)$ (the number of connectives and quantifiers in $\phi$, which is invariant under $\equiv_\alpha$ and term substitution):
- If $\phi = P(t_1, \dots, t_r)$ is atomic: $\hat{v}(w, \phi) := t \iff \phi \in T$.
- If $\phi = Q\vec{z}(\psi_1, \dots, \psi_n)$ (where $\hat{v}(w', \psi_i\{t_1/z_1, \dots, t_k/z_k\})$ is already defined for all $w' \in W$ and all $t_1, \dots, t_k \in D_{w'}$, because $\mathrm{rank}(\psi_i\{\vec{t}/\vec{z}\}) = \mathrm{rank}(\psi_i) < \mathrm{rank}(\phi)$): set $\hat{v}(w, \phi) := t$ iff at least one of the following holds (evaluated using the values of $\hat{v}$ already defined on strictly lower rank):
  1. There exist a right rule $r$ for $Q$ and a map $\mu : \mathrm{Con}(r) \to D_w$ that fulfils $r$ at $(w, \phi)$;
  2. $\phi \in T$, and there do not exist $w' \in W$ with $w \le w'$, a left rule $r$ for $Q$, and a map $\mu : \mathrm{Con}(r) \to D_{w'}$ that fulfils $r$ at $(w', \phi)$.

Finally, set $v(w, \psi) := \hat{v}(w, \hat{\psi})$ for all $\psi \in \mathrm{Sent}(\mathcal{L}(D_w))$. Since $\hat{v}$ is defined directly on $\equiv_\alpha$-equivalence classes, $v$ satisfies **(Congruence)** and **(Atomic)**.

**Step 3: Persistence.**  
We verify $\hat{v}(w, \phi) = t \land w \le w' \implies \hat{v}(w', \phi) = t$ by induction on $\mathrm{rank}(\phi)$. Atomic: $T \subseteq T'$. Inductive step for $\phi = Q\vec{z}(\psi_1, \dots, \psi_n)$:
- If (1) holds at $w$ via $(r, \mu)$: then $\mu(\mathrm{Con}(r)) \subseteq D_w \subseteq D_{w'}$, and by transitivity of $\le$, every $w'' \ge w'$ is also $\ge w$, so $\mu$ still fulfils $r$ at $(w', \phi)$.
- If (2) holds at $w$: then $\phi \in T \subseteq T'$, and by transitivity of $\le$, no $w'' \ge w'$ can fulfil any left rule for $(w'', \phi)$ (otherwise $w'' \ge w$ would contradict (2) at $w$).

Thus $\mathcal{W} = \langle W, \le, \{D_w\}_{w \in W}, I, v \rangle$ is an expanding-domain $\mathcal{L}$-frame.

**Step 4: $G$-legality.**  
Right rules are respected directly by condition (1). For a left rule $r_L = \langle S_1, S_2 \rangle / A_Q \Rightarrow$, suppose $\mu_L : \mathrm{Con}(r_L) \to D_w$ fulfils $r_L$ at $(w, \phi)$ where $w = \langle m, T \rangle$ and $\phi = Q\vec{z}(\psi_1, \dots, \psi_n)$.
- Condition (2) fails immediately (take $w' = w$).
- Suppose condition (1) also held via some right rule $r_R = S_3 / \Rightarrow A_Q$ and $\mu_R : \mathrm{Con}(r_R) \to D_w$. Form $\mathrm{Rnm}((S_1 \cup S_2) \cup S_3) = (S_1 \cup S_2) \cup S_3'$ with disjoint constants and variables. Build the classical $\mathcal{L}^n_k$-structure $\mathcal{N} = \langle D_w, I_{\mathcal{N}} \rangle$ ($D_w \neq \emptyset$) with $I_{\mathcal{N}}[c] := \mu_L(c)$ for $c \in \mathrm{Con}(r_L)$, $I_{\mathcal{N}}[c'] := \mu_R(\pi^{-1}(c'))$ for $c' \in \mathrm{Con}(S_3')$ (where $\pi$ is the renaming bijection), and $I_{\mathcal{N}}[p_i](d_1, \dots, d_k) := \hat{v}(w, \psi_i\{d_1/z_1, \dots, d_k/z_k\})$ for all $d_1, \dots, d_k \in D_w$. Because $\mu_L$ fulfils $r_L$ at $w$ (both hard premises evaluated at $b = w$ and soft premises evaluated at $w$) and $\mu_R$ fulfils $r_R$ at $w$ (evaluated at $b = w$), every clause in $(S_1 \cup S_2) \cup S_3'$ holds in $\mathcal{N}$ under every variable assignment $\eta : \mathrm{Var} \to D_w$. This contradicts coherence of $G$.

Hence $\hat{v}(w, \phi) = f$, and $\mathcal{W}$ is $G$-legal.

**Step 5: Truth Lemma.**  
We prove simultaneously by induction on $\mathrm{rank}(\phi)$ that for every $w = \langle m, T \rangle \in W$ and every $\phi \in \mathrm{Sent}(\mathcal{L}_m)$:
- **(a)** If $\phi \in T$, then $\hat{v}(w, \phi) = t$.
- **(b)** If $T$ is $(m, \{\phi\})$-saturated, then $\hat{v}(w, \phi) = f$.

*Base case ($\phi$ atomic):* (a) holds by definition. For (b), if $\phi \in T$ then $\phi \Rightarrow \phi$ is an axiom, contradicting (S1) for $E = \{\phi\}$; hence $\phi \notin T$, so $\hat{v}(w, \phi) = f$.

*Inductive step ($\phi = Q\vec{z}(\psi_1, \dots, \psi_n)$):*
- **(a):** Assume $\phi \in T$ and suppose for contradiction $\hat{v}(w, \phi) = f$. By condition (2), there exist $w' = \langle m', T' \rangle \ge w$ (say $T'$ is $(m', E')$-saturated), a left rule $r = \langle \{\Pi_i \Rightarrow E_i\}_{i=1}^p, \{\Sigma_j \Rightarrow\}_{j=1}^\ell \rangle / A_Q \Rightarrow$, and $\mu : \mathrm{Con}(r) \to D_{m'}$ fulfilling $r$ at $(w', \phi)$. Note $\phi \in T \subseteq T' \subseteq \mathrm{Sent}(\mathcal{L}_{m'})$.
  - For each soft premise $\Sigma_j \Rightarrow$ ($1 \le j \le \ell$), note $\Sigma_j \neq \emptyset$ (otherwise $\mathrm{ev}_{w', \mu, \eta}$ could never satisfy the empty clause). Let $\vec{y}_j$ be the distinct variables in $\Sigma_j$, and let $\Sigma_j[\mu, \vec{y}_j]$ be the finite nonempty set of $\mathcal{L}_{m'}$-formulas obtained from $\Sigma_j$ by replacing each $p_a(t_1, \dots, t_k)$ with $\psi_a\{t_1^\circ/z_1, \dots, t_k^\circ/z_k\}$ where $t_q^\circ = \mu(t_q)$ if $t_q \in \mathrm{Con}(r)$ and $t_q^\circ = t_q$ if $t_q \in \mathrm{Var}(r)$. (Using fresh variable names not bound in $\psi_a$.) By **(S3)** for $T'$, either $\Sigma_j[\mu, \vec{d}_j] \subseteq T'$ for some tuple $\vec{d}_j$ in $D_{m'}$, or there is a finite $\Delta_j \subseteq T'$ with an $S^+$-proof of $\Delta_j, \Sigma_j[\mu, \vec{y}_j] \Rightarrow E'$ from $S^+$. The first alternative is impossible: by IH **(a)** on each formula (strictly smaller rank), $\mathrm{ev}_{w', \mu, \eta}(A) = t$ for every $A \in \Sigma_j$ (where $\eta(\vec{y}_j) = \vec{d}_j$), contradicting that $\mu$ satisfies $\Sigma_j \Rightarrow$ at $w'$. Thus the second alternative holds for every $1 \le j \le \ell$.
  - For each hard premise $\Pi_i \Rightarrow E_i$ ($1 \le i \le p$), pick distinct fresh constants $\vec{d}_i$ from $C_{m'+1}$ matching $\mathrm{Var}(\Pi_i \Rightarrow E_i)$, and form $\Pi_i[\mu, \vec{d}_i] \Rightarrow E_i[\mu, \vec{d}_i]$ over $\mathcal{L}_{m'+1}$. We claim there exists $i_0 \in \{1, \dots, p\}$ such that no finite $\Gamma \subseteq T'$ yields an $S^+$-proof of $\Gamma, \Pi_{i_0}[\mu, \vec{d}_{i_0}] \Rightarrow E_{i_0}[\mu, \vec{d}_{i_0}]$ from $S^+$.
    Suppose for contradiction that for every $1 \le i \le p$, some finite $\Gamma_i \subseteq T'$ yields such an $S^+$-proof $P_i$. Replace $\vec{d}_i$ in each $P_i$ (and $\vec{y}_j$ in each soft-premise proof $Q_j$) by a single shared injective map $\rho_{\mathrm{var}} : \mathrm{Var}(r) \to \mathrm{Var}$ assigning distinct fresh variables not occurring in any of $P_1, \dots, P_p, Q_1, \dots, Q_\ell$ (nor bound in $\psi_1, \dots, \psi_n$). Set $\Gamma^* := \bigcup_{i=1}^p \Gamma_i \cup \bigcup_{j=1}^\ell \Delta_j$ (a finite subset of $T'$), apply left weakening to all premises, and define $\chi[p_a] := \psi_a$, $\chi[c] := \mu(c)$ (closed, hence free of all $\rho_{\mathrm{var}}(y)$), and $\chi[y] := \rho_{\mathrm{var}}(y)$ (not free in $\Gamma^* \cup E' \cup \{\phi\}$ since all are closed!). Then $\chi$ is a valid $\langle r, \Gamma^* \cup E', \vec{z} \rangle$-mapping, and applying $r$ yields an $S^+$-proof of $\Gamma^*, \phi \Rightarrow E'$ from $S^+$. Since $\Gamma^* \cup \{\phi\} \subseteq T'$, this contradicts **(S1)** for $T'$.
  - Using this $i_0$, apply Claim 2 with $m = m' + 1$, $\Gamma_{\mathrm{init}} := T' \cup \Pi_{i_0}[\mu, \vec{d}_{i_0}]$, $E := E_{i_0}[\mu, \vec{d}_{i_0}]$, and $C_{\mathrm{wit}} := C_{m'+1} \setminus \{\vec{d}_{i_0}\}$ (cardinality $\kappa$, disjoint from $\Gamma_{\mathrm{init}} \cup E$) to obtain an $(m'+1, E_{i_0}[\mu, \vec{d}_{i_0}])$-saturated theory $T'' \supseteq T' \cup \Pi_{i_0}[\mu, \vec{d}_{i_0}]$. Then $w'' := \langle m'+1, T'' \rangle \in W$ satisfies $w' \le w''$. By IH **(a)**, $\mathrm{ev}_{w'', \mu, \eta}(A) = t$ for all $A \in \Pi_{i_0}$ (where $\eta(\vec{y}) = \vec{d}_{i_0} \in D_{m'+1}$); if $E_{i_0} = \{B\}$, then by IH **(b)**, $\mathrm{ev}_{w'', \mu, \eta}(B) = f$ (and if $E_{i_0} = \emptyset$, the succedent is empty). Hence $\Pi_{i_0} \Rightarrow E_{i_0}$ fails under $\mathrm{ev}_{w'', \mu, \eta}$, contradicting that $\mu$ fulfils $r$ at $(w', \phi)$.

- **(b):** Assume $T$ is $(m, \{\phi\})$-saturated and suppose for contradiction $\hat{v}(w, \phi) = t$. By the axiom $\phi \Rightarrow \phi$ and **(S1)**, $\phi \notin T$, so condition (2) fails and condition (1) must hold via some right rule $r = \{\Pi_i \Rightarrow E_i\}_{i=1}^p / \Rightarrow A_Q$ and $\mu : \mathrm{Con}(r) \to D_m$ fulfilling $r$ at $(w, \phi)$. By the exact same argument as for hard premises above (with $E' = \{\phi\}$, no soft premises, and applying $r$ directly to $\Gamma^*$ to derive $\Gamma^* \Rightarrow \phi$), there exists $i_0 \in \{1, \dots, p\}$ such that for distinct fresh constants $\vec{d}_{i_0} \in C_{m+1}$, no finite $\Gamma \subseteq T$ yields an $S^+$-proof of $\Gamma, \Pi_{i_0}[\mu, \vec{d}_{i_0}] \Rightarrow E_{i_0}[\mu, \vec{d}_{i_0}]$ from $S^+$. Extending $T \cup \Pi_{i_0}[\mu, \vec{d}_{i_0}]$ via Claim 2 (with $C_{\mathrm{wit}} = C_{m+1} \setminus \{\vec{d}_{i_0}\}$) to an $(m+1, E_{i_0}[\mu, \vec{d}_{i_0}])$-saturated theory $T''$ gives $w'' = \langle m+1, T'' \rangle \ge w$ at which $\Pi_{i_0} \Rightarrow E_{i_0}$ fails by IH **(a)** and **(b)**, contradicting that $\mu$ fulfils $r$ at $(w, \phi)$.

From **(b)** and persistence, we also obtain:
- **(c)** For every $w = \langle m, T \rangle \in W$ and $\phi \in \mathrm{Sent}(\mathcal{L}_m)$: if no finite $\Gamma \subseteq T$ yields an $S^+$-proof of $\Gamma \Rightarrow \phi$ from $S^+$, then $\hat{v}(w, \phi) = f$.  
  *(Proof: apply Claim 2 with $m+1$, $\Gamma_{\mathrm{init}} = T$, $E = \{\phi\}$, and $C_{\mathrm{wit}} = C_{m+1}$ to get $w' = \langle m+1, T' \rangle \ge w$ with $\hat{v}(w', \phi) = f$ by (b); persistence gives $\hat{v}(w, \phi) = f$.)*

**Step 6: $\mathcal{W}$ refutes $s_0$ and models $S$.**  
- *Refutes $s_0$:* At $w_0 = \langle 0, T_0 \rangle$, pick any element $a_0 \in D_{w_0}$ (e.g., $a_1$ if $q \ge 1$, or any constant in $C_0$) and take the $w_0$-substitution $\sigma_0(x_i) := \overline{a_i} \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_{w_0})}$ ($1 \le i \le q$) and $\sigma_0(w) := \overline{a_0}$ for $w \notin \mathrm{FV}(s_0)$. Then $\widehat{\sigma_0[\Gamma_0]} = \Gamma_0^* \subseteq T_0$, so $v(w_0, \sigma_0[\psi]) = \hat{v}(w_0, \widehat{\sigma_0[\psi]}) = t$ for all $\psi \in \Gamma_0$ by **(a)**; if $E_0 = \{\theta\}$, then $E_0^* = \{\widehat{\sigma_0[\theta]}\}$ and $T_0$ is $(0, \{\widehat{\sigma_0[\theta]}\})$-saturated, so $v(w_0, \sigma_0[\theta]) = f$ by **(b)** (and if $E_0 = \emptyset$, the succedent is empty). Thus $\mathcal{W}$ is not a model of $s_0$.
- *Models $S$:* Let $\psi_1, \dots, \psi_r \Rightarrow E \in S$, let $w = \langle m, T \rangle \in W$ (with $T$ being $(m, F)$-saturated), and let $\sigma : \mathrm{Var} \to \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_w)}$ be any $w$-substitution. Write $\phi_i := \widehat{\sigma[\psi_i]} \in \mathrm{Sent}(\mathcal{L}_m)$ and $\hat{E} := \widehat{\sigma[E]}$. Then $\phi_1, \dots, \phi_r \Rightarrow \hat{E} \in S^+$. Suppose for contradiction that $\sigma[\psi_1, \dots, \psi_r] \Rightarrow \sigma[E]$ is not locally true in $w$. Then $\hat{v}(w, \phi_i) = t$ for all $1 \le i \le r$. By **(c)**, for each $i$ there is a finite $\Gamma_i \subseteq T$ with an $S^+$-proof of $\Gamma_i \Rightarrow \phi_i$ from $S^+$.
  - If $\hat{E} = \emptyset$: $r$ cuts on $\phi_1, \dots, \phi_r$ (each occurring in $\phi_1, \dots, \phi_r \Rightarrow \in S^+$) produce an $S^+$-proof of $\Gamma_1, \dots, \Gamma_r \Rightarrow$, and right weakening (if $F \neq \emptyset$) gives $\Gamma_1, \dots, \Gamma_r \Rightarrow F$, contradicting **(S1)** for $T$.
  - If $\hat{E} = \{\theta\}$: then $\hat{v}(w, \theta) = f$, so $\theta \notin T$ by **(a)**. By **(S2)**, there is a finite $\Delta \subseteq T$ with an $S^+$-proof of $\Delta, \theta \Rightarrow F$ from $S^+$. Cutting $\Gamma_1 \Rightarrow \phi_1, \dots, \Gamma_r \Rightarrow \phi_r$ and $\Delta, \theta \Rightarrow F$ with $\phi_1, \dots, \phi_r \Rightarrow \theta \in S^+$ ($r + 1$ cuts on formulas in $S^+$) produces an $S^+$-proof of $\Gamma_1, \dots, \Gamma_r, \Delta \Rightarrow F$, contradicting **(S1)** for $T$.

Thus $\mathcal{W}$ is a $G$-legal $\mathcal{L}$-frame modeling $S$ and refuting $s_0$. $\square$

### Theorem 4.3 (Strong Soundness and Completeness)
For every coherent canonical system $G$, every set $S$ of $\mathcal{L}$-sequents closed under capture-avoiding $\mathcal{L}$-substitution, and every $\mathcal{L}$-sequent $s_0$: $S \vdash_G^{\mathrm{seq}} s_0 \iff S \models_G^{\mathrm{seq}} s_0$.

**Proof.** Immediate from Theorems 4.1 and 4.2. $\square$

### Corollary 4.4 (Equivalence of Atomic Strong Consistency, Coherence, and Strong Cut-Elimination)
Let $G$ be a first-order canonical system over $\mathcal{L}$, and assume that for every $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$ we have $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ (i.e., $\mathcal{L}$ contains at least $n$ distinct $k$-ary predicate symbols and at least $|\mathrm{Con}(\mathrm{Rnm})|$ distinct constants for every dual pair of rules for $Q$, as in `[5]` Def. 2.1 / Thm. 4.7). Then the following are equivalent:
1. $G$ is atomically strongly consistent (Definition 2.2);
2. $G$ is coherent (Definition 2.1);
3. $G$ admits strong cut-elimination (for every $S$ closed under capture-avoiding $\mathcal{L}$-substitution and every $s_0$, $S \vdash_G^{\mathrm{seq}} s_0$ implies $s_0$ has an $S$-proof from $S$).

**Proof.**
- **(2) $\implies$ (3):** If $S \vdash_G^{\mathrm{seq}} s_0$, then $S \models_G^{\mathrm{seq}} s_0$ by Theorem 4.1, so by Theorem 4.2 there exists an $S$-proof of $s_0$ from $S$.
- **(3) $\implies$ (1):** Let $\Theta$ be a classically satisfiable set of atomic clauses over $\mathcal{L}$ closed under substitution, and fix a classical model $\mathcal{N}$ of $\Theta$. We prove by induction on derivation height that every sequent $\Gamma \Rightarrow E$ occurring in a $\Theta$-proof from $\Theta$ satisfies: *either $\Gamma \cup E$ contains a non-atomic formula, or $\mathcal{N} \models (\Gamma \Rightarrow E)$.*
  - Assumption in $\Theta$: all atomic, and $\mathcal{N} \models (\Gamma \Rightarrow E)$.
  - Axiom $\phi \Rightarrow \phi$: if $\phi$ is non-atomic, the first disjunct holds; if $\phi$ is atomic, $\mathcal{N} \models (\phi \Rightarrow \phi)$.
  - Weakening: if the premise has a non-atomic formula, so does the conclusion; otherwise the premise is atomic and valid in $\mathcal{N}$, so the conclusion either adds a non-atomic formula or stays atomic and valid in $\mathcal{N}$.
  - Cut on $\phi \in \Theta$: $\phi$ is **atomic**. If either premise contains a non-atomic formula, that formula is not $\phi$ and thus persists into the conclusion; otherwise both premises are atomic and valid in $\mathcal{N}$, so their cut is atomic and valid in $\mathcal{N}$.
  - Canonical logical rule: introduces a non-atomic principal formula $Q\vec{z}(\chi[\vec{p}])$ directly into the conclusion, so the first disjunct holds automatically.
  Applying this invariant to the end-sequent $\Rightarrow$ (which contains no non-atomic formula) yields $\mathcal{N} \models (\Rightarrow)$, a contradiction. Hence $\Rightarrow$ has no $\Theta$-proof from $\Theta$, so by (3), $\Theta \not\vdash_G^{\mathrm{seq}} \Rightarrow$.
- **(1) $\implies$ (2):** Suppose $G$ is incoherent. Then there exist a left rule $r_L = \langle S_1, S_2 \rangle / A_Q \Rightarrow$ and a right rule $r_R = S_3 / \Rightarrow A_Q$ for some $(n, k)$-ary quantifier $Q$ such that $\Phi := \mathrm{Rnm}((S_1 \cup S_2) \cup S_3)$ is classically satisfiable. Since $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$, pick $n$ distinct $k$-ary predicate symbols $P_1, \dots, P_n \in \mathcal{L}$ and distinct constants of $\mathcal{L}$ for $\mathrm{Con}(\Phi)$, instantiate each $p_i$ in $\Phi$ to $P_i$, and let $\Theta$ be the closure of this finite clause set under capture-avoiding $\mathcal{L}$-substitution. Then $\Theta$ is classically satisfiable (any model of $\Phi$ extends to a model of $\Theta$, keeping predicates $P_i$ unchanged and interpreting unused symbols arbitrarily) and consists solely of atomic clauses. Applying $r_R$ directly to $\Theta$ derives $\Rightarrow Q\vec{v}(P_1(\vec{v}), \dots, P_n(\vec{v}))$, applying $r_L$ directly to $\Theta$ derives $Q\vec{v}(P_1(\vec{v}), \dots, P_n(\vec{v})) \Rightarrow$, and one cut derives $\Rightarrow$. Thus $\Theta \vdash_G^{\mathrm{seq}} \Rightarrow$, contradicting (1). $\square$

*(Remark: If $\mathcal{L}$ does not contain $\mathcal{L}^n_k(\mathrm{Con})$—for instance, $\mathcal{L} = \{P^{(1)}; Q^{(2,1)}\}$ or $\{P^{(1)}; Q^{(1,1)}\}$ with no constants—then `(1) ⇒ (2)` and `(1) ⇒ (3)` fail, since every classically satisfiable atomic $\Theta$ admits a $1$-element model, on which incoherent systems such as $G_{\mathrm{inc}}$ of §6.1 hold trivially. As in `[5]` Thm. 4.7 fn. 11, without assuming $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ one simply states condition (1) over the conservative expansion $\mathcal{L} \cup \mathcal{L}^n_k(\mathrm{Con})$.)*

*(Remark on hyper-cut, cf. AL2010 Remark 6.9: Step 6 of Theorem 4.2 uses cuts only in the two hyper-cut forms with nuclei in $S^+$, so every $S$-proof produced by Corollary 4.4 uses only axioms, canonical rules, weakenings, and hyper-cuts with nuclei in $S$.)*

---

## 5. Analyticity and Strong Conservativity

### Theorem 5.1 (Analyticity, cf. AL2010 Thm. 7.1)
Let $G$ be a coherent canonical system over $\mathcal{L}$, let $\langle W, \le, \{D_a\}_{a \in W}, I \rangle$ be an expanding-domain $\mathcal{L}$-structure, and let $U^{(1)}, U^{(2)}$ be families of sentence sets satisfying the closure conditions of Definition 3.1 with $U^{(1)}_a \subseteq U^{(2)}_a$ for all $a \in W$. If $\mathcal{W}_1 = \langle W, \le, \{D_a\}, I, v_1 \rangle$ is a $G$-legal $U^{(1)}$-semiframe, then $v_1$ extends to $v_2$ on $U^{(2)}$ so that $\mathcal{W}_2 = \langle W, \le, \{D_a\}, I, v_2 \rangle$ is a $G$-legal $U^{(2)}$-semiframe.

**Proof.** Define $v_2(a, \phi)$ for all $a \in W$ and $\phi \in U^{(2)}_a$ by induction on $\mathrm{rank}(\phi)$:
- If $\phi \in U^{(1)}_a$, set $v_2(a, \phi) := v_1(a, \phi)$.
- If $\phi \in U^{(2)}_a \setminus U^{(1)}_a$ and $\phi$ is atomic, set $v_2(a, \phi) := I_a[P](I_a[t_1], \dots, I_a[t_m])$ (matching **(Atomic)** and **(Persistence)**).
- If $\phi = Q\vec{z}(\psi_1, \dots, \psi_n) \in U^{(2)}_a \setminus U^{(1)}_a$, set $v_2(a, \phi) := t$ iff there exist a right rule $r$ for $Q$ and $\mu : \mathrm{Con}(r) \to D_a$ fulfilling $r$ at $(a, \phi)$ with respect to the values of $v_2$ already defined on strictly smaller rank.

We verify well-definedness and persistence by induction on $\mathrm{rank}(\phi)$. If $\phi \in U^{(2)}_a \setminus U^{(1)}_a$ and $\phi \sim_a \phi'$, then $\phi' \notin U^{(1)}_a$ because $U^{(1)}_a$ is closed under $\sim_a$, and by IH $v_2$ respects $\sim_b$ for all $b \ge a$ on strictly smaller rank, so $v_2(a, \phi) = v_2(a, \phi')$. For persistence, suppose $a \le b$ and $v_2(a, \phi) = t$. If $\phi \in U^{(1)}_a$, persistence of $v_1$ gives $v_2(b, \phi) = v_1(b, \phi) = t$. If $\phi \in U^{(2)}_a \setminus U^{(1)}_a$ and $\phi \notin U^{(1)}_b$, then any right rule $r$ fulfilled at $(a, \phi)$ remains fulfilled at $(b, \phi)$ by transitivity of $\le$ (and for atomic $\phi$, persistence of $I$ applies). Finally, if $\phi \in U^{(2)}_a \setminus U^{(1)}_a$ and $\phi \in U^{(1)}_b$ (with $\phi$ non-atomic), then every immediate term-instance subformula $\psi_i\{\overline{\vec{d}}/\vec{z}\}$ ($d_j \in D_c$, $c \ge b$) lies in $U^{(1)}_c$; hence any right rule $r$ fulfilled at $(a, \phi)$ with respect to $v_2$ is also fulfilled at $(b, \phi)$ with respect to $v_1$, and since $\mathcal{W}_1$ respects $r$, we conclude $v_2(b, \phi) = v_1(b, \phi) = t$. (For atomic $\phi$, $v_1(b, \phi) = I_b[P](I_b[\vec{t}]) = t$ by **(Atomic)** and persistence of $I$.)

For $G$-legality: if $\phi \in U^{(1)}_a$, $\mathcal{W}_1$ already respects every rule for $\phi$ (since $v_2$ agrees with $v_1$ on $U^{(1)}_b \ni \psi_i\{\overline{d}/\vec{z}\}$ for all $b \ge a$). If $\phi \in U^{(2)}_a \setminus U^{(1)}_a$, right rules hold by construction, and if a left rule $r_L$ is fulfilled at $(a, \phi)$, no right rule $r_R$ can also be fulfilled at $(a, \phi)$—otherwise the classical $\mathcal{L}^n_k$-structure $\langle D_a, I_{\mathcal{N}} \rangle$ with $I_{\mathcal{N}}[p_i](\vec{d}) = v_2(a, \psi_i\{\overline{\vec{d}}/\vec{z}\})$ satisfies $\mathrm{Rnm}(\Theta_L \cup \Theta_R)$, contradicting coherence of $G$. Hence $v_2(a, \phi) = f$. $\square$

### Theorem 5.2 (Strong Conservativity, cf. AL2010 Thm. 7.3)
Let $G_1$ be a coherent canonical system over $\mathcal{L}_1$, and let $G_2$ be a coherent canonical system over $\mathcal{L}_2 \supseteq \mathcal{L}_1$ obtained from $G_1$ by adding canonical rules for quantifiers/connectives in $\mathcal{L}_2 \setminus \mathcal{L}_1$ (and possibly new non-logical symbols). Then for every set $S$ of $\mathcal{L}_1$-sequents closed under capture-avoiding $\mathcal{L}_1$-substitution and every $\mathcal{L}_1$-sequent $s_0$: $S \vdash_{G_1}^{\mathrm{seq}} s_0 \iff S \vdash_{G_2}^{\mathrm{seq}} s_0$.

**Proof.** $(\Rightarrow)$ is trivial. For $(\Leftarrow)$, assume $S \not\vdash_{G_1}^{\mathrm{seq}} s_0$. By Theorem 4.2, there exists a $G_1$-legal $\mathcal{L}_1$-frame $\mathcal{W}_1 = \langle W, \le, \{D_a\}, I_1, v_1 \rangle$ modeling $S$ and refuting $s_0$, whose poset $(W, \le)$ has the least element $w_0 = \langle 0, T_0 \rangle$. Pick a fixed element $d_0 \in D_{w_0}$ (so $d_0 \in D_a$ for every $a \in W$), and extend $I_1$ to $I_2$ on $\mathcal{L}_2$ persistently by setting $I_2[c]_a := d_0$ for new constants $c$, $I_2[f]_a(\vec{d}) := d_0$ for new function symbols $f$, and $I_2[P]_a(\vec{d}) := f$ for new predicate symbols $P$.

For each $a \in W$, let $\sim_a^{\mathcal{L}_1}$ and $\sim_a^{\mathcal{L}_2}$ denote the world-local congruences of Definition 3.1 for $(\{D_a\}, I_1)$ and $(\{D_a\}, I_2)$, respectively. Define:
$$U^{(1)}_a := \{\phi' \in \mathrm{Sent}(\mathcal{L}_2(D_a)) \mid \exists \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a)).\; \phi' \sim_a^{\mathcal{L}_2} \phi\}, \qquad U^{(2)}_a := \mathrm{Sent}(\mathcal{L}_2(D_a)).$$
We verify that the family $U^{(1)} = \{U^{(1)}_a\}_{a \in W}$ satisfies Definition 3.1(i)–(iii) directly:
- **(i)** Closure under $\sim_a^{\mathcal{L}_2}$ is immediate from transitivity of $\sim_a^{\mathcal{L}_2}$.
- **(ii)** If $\phi' = Q\vec{z}(\psi_1', \dots, \psi_n') \in U^{(1)}_a$, pick $\phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ with $\phi' \sim_a^{\mathcal{L}_2} \phi$. By `[5]` Def. 3.5, $\phi$ has the form $Q\vec{y}(\psi_1, \dots, \psi_n)$ (so $Q \in \mathcal{L}_1$) with $\psi_i'\{\vec{u}/\vec{z}\} \sim_a^{\mathcal{L}_2} \psi_i\{\vec{u}/\vec{y}\}$ for fresh distinct variables $\vec{u}$; hence by `[5]` Lemma 3.6(2), for all $1 \le i \le n$ and $\vec{d} \in D_a^k$, $\psi_i'\{\overline{\vec{d}}/\vec{z}\} \sim_a^{\mathcal{L}_2} \psi_i\{\overline{\vec{d}}/\vec{y}\} \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, so $\psi_i'\{\overline{\vec{d}}/\vec{z}\} \in U^{(1)}_a$.
- **(iii)** If $a \le b$ and $\phi' \in U^{(1)}_a$, pick $\phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ with $\phi' \sim_a^{\mathcal{L}_2} \phi$; then $\phi \in \mathrm{Sent}(\mathcal{L}_1(D_b))$ and $\phi' \sim_b^{\mathcal{L}_2} \phi$, so $\phi' \in U^{(1)}_b$.

Clearly $U^{(1)}_a \subseteq U^{(2)}_a$ for all $a \in W$.

Moreover, for any $\phi_1, \phi_2 \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, we have $\phi_1 \sim_a^{\mathcal{L}_2} \phi_2 \iff \phi_1 \sim_a^{\mathcal{L}_1} \phi_2$ (since $I_{2,a}$ agrees with $I_{1,a}$ on $\mathcal{L}_1(D_a)$, so the equivalence relation generated by $I_{2,a}$-equal closed terms restricts on $\mathcal{L}_1(D_a)$-formulas to that generated by $I_{1,a}$-equal closed terms). Hence setting $v_1'(a, \phi') := v_1(a, \phi)$ whenever $\phi' \sim_a^{\mathcal{L}_2} \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ is well-defined and agrees with $v_1$ on $\mathrm{Sent}(\mathcal{L}_1(D_a))$. It inherits **(Congruence)**, **(Atomic)** (for all $\phi' \in U^{(1)}_a$, whose predicate lies in $\mathcal{L}_1$), and **(Persistence)** (since $a \le b$ implies $\phi' \sim_b^{\mathcal{L}_2} \phi$). Furthermore, $\mathcal{W}_1' := \langle W, \le, \{D_a\}, I_2, v_1' \rangle$ is $G_2$-legal on $U^{(1)}$: no formula in $U^{(1)}_a$ has a top-level connective or quantifier in $\mathcal{L}_2 \setminus \mathcal{L}_1$, so the new rules in $G_2 \setminus G_1$ hold vacuously on $U^{(1)}$; and for any $\phi' = Q\vec{z}(\psi_1', \dots, \psi_n') \in U^{(1)}_a$ with $Q \in \mathcal{L}_1$, choosing $\phi = Q\vec{z}(\psi_1, \dots, \psi_n) \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ (on $\equiv_\alpha$-classes) with $\phi' \sim_a^{\mathcal{L}_2} \phi$ gives $\phi' \sim_b^{\mathcal{L}_2} \phi$ and hence (by `[5]` Lemma 3.6(2)) $\psi_i'\{\overline{\vec{d}}/\vec{z}\} \sim_b^{\mathcal{L}_2} \psi_i\{\overline{\vec{d}}/\vec{z}\}$ for all $b \ge a$ and $\vec{d} \in D_b^k$, so any $G_1$-rule fulfilled at $(a, \phi')$ in $\mathcal{W}_1'$ is fulfilled identically at $(a, \phi)$ in $\mathcal{W}_1$, yielding $v_1'(a, \phi') = v_1(a, \phi)$.

By Theorem 5.1, $v_1'$ extends to $v_2$ on $U^{(2)}$, yielding a $G_2$-legal $\mathcal{L}_2$-frame $\mathcal{W}_2 = \langle W, \le, \{D_a\}, I_2, v_2 \rangle$. Finally, $\mathcal{W}_2$ models $S$ under all $\mathcal{L}_2(D_a)$-substitutions: given any $a \in W$ and any $a$-substitution $\sigma : \mathrm{Var} \to \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_2(D_a)}$, define the $\mathcal{L}_1(D_a)$-substitution $\sigma_1(x) := \overline{I_{2,a}[\sigma(x)]}$; then $\sigma[\psi] \sim_a^{\mathcal{L}_2} \sigma_1[\psi] \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ for every $\mathcal{L}_1$-formula $\psi$, so by **(Congruence)** $v_2(a, \sigma[\psi]) = v_1'(a, \sigma[\psi]) = v_1(a, \sigma_1[\psi])$, reducing local truth of $S$ at $a$ under $\sigma$ to local truth in $\mathcal{W}_1$ under $\sigma_1$. Likewise, $\mathcal{W}_2$ refutes $s_0$ (since $v_2$ agrees with $v_1$ on $\mathrm{Sent}(\mathcal{L}_1(D_a))$). Since Theorem 4.1 requires no substitution-closure hypothesis on $S$, it follows that $S \not\vdash_{G_2}^{\mathrm{seq}} s_0$. $\square$

---

## 6. Sharpness, Non-Determinism, and Separation Examples

All finite claims in this section are exhaustively verified by [verify.py](verify.py).

### 6.1 Propositional strong consistency is strictly weaker than coherence for $k \ge 1$ (Proposition 6.1)
Consider the $(1, 1)$-ary system $G_{\mathrm{inc}}$ with:
$$r_R = \{p_1(c) \Rightarrow,\; \Rightarrow p_1(c')\} \;/\; \Rightarrow Q v_1 p_1(v_1), \qquad r_L = \langle \{p_1(c'') \Rightarrow,\; \Rightarrow p_1(c)\}, \emptyset \rangle \;/\; Q v_1 p_1(v_1) \Rightarrow$$
(from `[5]` Remark p. 13).
- Without renaming clashing constant $c$, $\{p_1(c) \Rightarrow, \Rightarrow p_1(c'), p_1(c'') \Rightarrow, \Rightarrow p_1(c)\}$ is falsely unsatisfiable. With renaming, $\mathrm{Rnm}$ is satisfied on $D = \{0, 1\}$ with $I[p_1](0) = f, I[p_1](1) = t$, so $G_{\mathrm{inc}}$ is **incoherent**.
- Its substitution-closed atomic set $\Theta = \mathrm{Sub}(\mathrm{Rnm})$ derives $\Rightarrow Qx\,P(x)$ (by $r_R$), $Qx\,P(x) \Rightarrow$ (by $r_L$), and $\Rightarrow$ (by cut), violating atomic strong consistency (Definition 2.2).
- **Yet** AL2010's propositional strong consistency $(\Rightarrow p_1), (p_2 \Rightarrow) \not\vdash_{G_{\mathrm{inc}}} \Rightarrow$ holds! Indeed, on any expanding-domain frame with singleton domains $|D_a| = 1$ (e.g., $W = \{0\}, D_0 = \{0\}$), for every formula $\psi(z)$, the truth values $v(a, \psi\{\bar{0}/z\})$ cannot be both $f$ and $t$, so neither $r_R$ nor $r_L$ can ever be fulfilled; thus every singleton-domain frame is $G_{\mathrm{inc}}$-legal, and setting $v(0, p_1) = t, v(0, p_2) = f$ validates $\{(\Rightarrow p_1), (p_2 \Rightarrow)\}$ while refuting $\Rightarrow$.

### 6.2 Expanding vs. constant domains & non-deterministic constructive quantifiers
- On $W = \{0 < 1\}$ with $D_0 = \{0\}, D_1 = \{0, 1\}$:
  - Constant-domain shift **CD**: $\forall x(p(x) \lor q) \Rightarrow (\forall x\, p(x)) \lor q$ fails ($p(0) = t$ at $0, 1$; $p(1) = f$ at $1$; $q = f$ at $0$, $q = t$ at $1$), whereas CD holds on all constant-domain frames ($D_0 = D_1 = \{0, 1\}$).
  - **Markov's Principle**: $\neg\forall x\,\neg p(x) \Rightarrow \exists x\, p(x)$ fails ($p(0) = f$ at $0, 1$; $p(1) = t$ at $1$).
- **Strict non-determinism of $\forall^w$ and $\tilde\exists$:** On $W = \{0 < 1\}$ with $D_0 = D_1 = \{0\}$, $p(0) = f$ at $0$, $p(0) = t$ at $1$, both $v(0, \forall^w x\, p(x)) = f$ and $v(0, \forall^w x\, p(x)) = t$ yield $G$-legal frames; hence $\forall^w x\, p(x) \Rightarrow p(c_0)$ fails, while $\forall^w x\, p(x) \Rightarrow \neg\neg p(c_0)$ holds on every legal frame. Dually, on $W = \{0 < 1\}$, $D_0 = \{0\}, D_1 = \{0, 1\}$, $p(0) = f$ at $0, 1$, $p(1) = t$ at $1$, both $v(0, \tilde\exists x\, p(x)) = f$ and $v(0, \tilde\exists x\, p(x)) = t$ yield $G$-legal frames; hence $\tilde\exists x\, p(x) \Rightarrow \exists x\, p(x)$ fails, while $\tilde\exists x\, p(x) \Rightarrow \neg\forall x\,\neg p(x)$ holds on every legal frame.

### 6.3 Relational Kripke semantics succeeds at $k = 2$ (Proposition 6.2; bypassing `[5]` §5)
Consider the $(1, 2)$-ary quantifier from `[5]` §5:
$$r_R = \{p_1(c, v_1) \Rightarrow\} \;/\; \Rightarrow Q v_1 v_2 p_1(v_1, v_2), \qquad r_L = \langle \{\Rightarrow p_1(v_1, d)\}, \emptyset \rangle \;/\; Q v_1 v_2 p_1(v_1, v_2) \Rightarrow.$$
It is coherent ($\mathrm{Rnm} = \{p_1(c, v_1) \Rightarrow, \Rightarrow p_1(v_2, d)\}$ yields $p_1(c, d) \Rightarrow$ and $\Rightarrow p_1(c, d)$). Distributional 2Nmatrices fail because two relations on $\{0, 1\}^2$ with the exact same distribution $\{t, f\}$ force opposite truth values (one has an all-false row, forcing $\{t\}$; the other has an all-true column, forcing $\{f\}$). Under our relational Kripke semantics (Definition 3.3), no conflict occurs on any of the $16$ relations on $\{0, 1\}^2$ or any of the $24$ persistent expanding-domain frames on $W = \{0 < 1\}, D_0 = \{0\}, D_1 = \{0, 1\}$, and Theorems 4.1–5.2 hold for all $k \ge 0$.
