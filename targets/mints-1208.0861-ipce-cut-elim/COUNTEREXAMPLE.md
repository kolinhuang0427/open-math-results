# Counterexample: `e↓`-Cuts Alone Are Incomplete for $\mathrm{IPC}\varepsilon$ (`arXiv:1208.0861`)

## Target Statement (`arXiv:1208.0861`, `einstantiation.tex` L636–639, L669–674, L796)
Mints writes (`L636–639`):
> *"As our examples above show, complete cut-elimination is impossible. One has to admit cuts for formulas of the form $\epsilon x A(x)\downarrow$ where $\epsilon x A(x)$ occurs in the conclusion."*

where for any $\epsilon$-term $u := \epsilon x A(x)$,
$$u\downarrow \;:=\; \exists y\,(\exists x A(x) \to A(y)) \qquad (y \text{ fresh}),$$
and for any variable or constant $t$, $t\downarrow := \top$.

Let $\mathrm{IPC}\varepsilon^-$ denote the multi-succedent sequent calculus with:
- **Axioms:** $\Gamma, A \Rightarrow A, \Delta$, $\Gamma, \bot \Rightarrow \Delta$, and $\Gamma \Rightarrow \top, \Delta$ (representing $t\downarrow$ for variables/constants $t$);
- **Structural rules:** weakening, contraction, exchange (sets $\Gamma, \Delta$);
- **Propositional rules:** $(\Rightarrow\&), (\&\Rightarrow), (\vee\Rightarrow), (\Rightarrow\vee), (\rightarrow\Rightarrow), (\Rightarrow\rightarrow)$ (with standard intuitionistic single-succedent restriction on $(\Rightarrow\rightarrow)$);
- **Quantifier rules:**
  - $(\forall\Rightarrow)$: $\Gamma \Rightarrow t\downarrow, \Delta$ and $F(t), \Gamma \Rightarrow \Delta \;\vdash\; \forall z F(z), \Gamma \Rightarrow \Delta$;
  - $(\Rightarrow\forall)$: $\Gamma \Rightarrow A(b)$ ($b$ fresh) $\;\vdash\; \Gamma \Rightarrow \forall x A(x), \Delta$;
  - $(\Rightarrow\exists)$: $\Gamma \Rightarrow \Delta, t\downarrow$ and $\Gamma \Rightarrow \Delta, F(t) \;\vdash\; \Gamma \Rightarrow \Delta, \exists z F(z)$;
  - $(\exists\Rightarrow)$: $A(b), \Gamma \Rightarrow \Delta$ ($b$ fresh) $\;\vdash\; \exists x A(x), \Gamma \Rightarrow \Delta$;
  - $(\exists_\varepsilon\Rightarrow)$: $A(\epsilon x A(x)), \Gamma \Rightarrow \Delta \;\vdash\; \exists x A(x), \Gamma \Rightarrow \Delta$;
- **Restricted cut (`Cut↓`):**
  $$\frac{\Gamma \Rightarrow \Delta, u\downarrow \qquad u\downarrow, \Gamma \Rightarrow \Delta}{\Gamma \Rightarrow \Delta}$$
  for any $\epsilon$-term $u$ occurring as a subterm in $\Gamma \cup \Delta$ (strictly more liberal than requiring $u$ to occur in the conclusion sequent!).

*(Note: we include the standard $(\exists\Rightarrow)$ rule alongside $(\exists_\varepsilon\Rightarrow)$ — making $\mathrm{IPC}\varepsilon^-$ strictly stronger than the literal text of `L209–214` — so our counterexample does NOT exploit any omission of $(\exists\Rightarrow)$! Notice also that in $\mathrm{IPC}\varepsilon^-$ with $(\exists\Rightarrow)$, Mints's own example `L641` $\forall x \neg P(x), P(e) \Rightarrow$ IS derivable via a single `Cut↓` on $e\downarrow$: the left premise follows from `∀x ¬P(x), P(e), P(b) ⇒ P(0)` by `(∀⇒)` on `b`, `(∃⇒)`, `(⇒→)`, `(⇒∃)` on `0`; the right premise follows by `(∀⇒)` on `e` using axiom `e↓ ⇒ e↓`.)*

## Counterexample Sequent
Let $P$ be a unary predicate symbol, $c$ a constant symbol, and write $e := \epsilon x\, P(x)$. Consider the sequent:
$$S_0 \;:\quad P(c) \;\Longrightarrow\; P(e).$$

## Part 1: $S_0$ Is Derivable in $\mathrm{IPC}\varepsilon$
With a single `Cut` on $\exists x\, P(x)$:
$$\frac{\dfrac{\Gamma_0 \Rightarrow c\downarrow \quad \Gamma_0 \Rightarrow P(c)}{P(c) \Rightarrow \exists x\, P(x)}\;(\Rightarrow\exists) \qquad \dfrac{P(e) \Rightarrow P(e)}{\exists x\, P(x) \Rightarrow P(e)}\;(\exists_\varepsilon\Rightarrow)}{P(c) \Rightarrow P(e)}\;(\mathrm{Cut})$$
(Equivalently, in the Hilbert system `L219–225`, $c\downarrow \land P(c) \to \exists x\, P(x)$ by $(\varepsilon Q2)$ and $\exists x\, P(x) \to P(e)$ by $(\varepsilon)$, with $c\downarrow = \top$.)

## Part 2: $S_0$ Is NOT Derivable in $\mathrm{IPC}\varepsilon^-$
We define mutually inductively a set of **safe terms** $\mathcal{T}$, a set of **safe body formulas** $\mathcal{B}(z)$ (indexed by a distinguished variable $z$), and a set of **safe left formulas** $\mathcal{L}$ (closed under $\alpha$-renaming of bound variables):
1. Every variable and every constant belongs to $\mathcal{T}$.
2. If $H(z) \in \mathcal{B}(z)$, then $\epsilon z\, H(z) \in \mathcal{T}$.
3. $(\exists x\, P(x) \to P(z)) \in \mathcal{B}(z)$.
4. If $F \in \mathcal{L}$ with $z \notin \mathrm{FV}(F)$ and $H(z) \in \mathcal{B}(z)$, then $(F \to H(z)) \in \mathcal{B}(z)$.
5. For every $t \in \mathcal{T}$, $P(t) \in \mathcal{L}$.
6. For every $H(z) \in \mathcal{B}(z)$ and every $t \in \mathcal{T}$, $H[z := t] \in \mathcal{L}$.
7. For every $H(z) \in \mathcal{B}(z)$, $\exists z\, H(z) \in \mathcal{L}$.

Observe immediately:
- **Observation A ($e \notin \mathcal{T}$):** Every $\epsilon$-term in $\mathcal{T}$ has body $H(z) \in \mathcal{B}(z)$, which is always an implication ($\to$), whereas $e = \epsilon x\, P(x)$ has atomic body $P(x)$. Hence $e \notin \mathcal{T}$ and $P(e) \notin \mathcal{L}$.
- **Observation B ($\perp \notin \mathcal{L}$):** Every formula in $\mathcal{L}$ has top-level symbol $P$, $\to$, or $\exists$ (never $\perp$, $\&$, $\vee$, or $\forall$).
- **Observation C ($\exists x\, P(x) \notin \mathcal{L}$):** Every existential formula in $\mathcal{L}$ has body in $\mathcal{B}(z)$ (always an implication), never atomic $P(x)$.
- **Observation D ($\mathcal{T}$ is closed under $\epsilon$-subterms except $e$, and $u\downarrow \in \mathcal{L}$ for every $\epsilon$-term $u$ occurring in $\mathcal{L} \cup \{P(e)\}$):**
  - If $u = e$, then $e\downarrow = \exists y\,(\exists x\, P(x) \to P(y)) \in \mathcal{L}$ by (3) and (7).
  - If $u = \epsilon z\, H(z) \in \mathcal{T}$ with $H(z) \in \mathcal{B}(z)$, then $\exists z\, H(z) \in \mathcal{L}$ by (7), so for a fresh variable $w$ (not in $\mathrm{FV}(\exists z\, H(z))$), $((\exists z\, H(z)) \to H(w)) \in \mathcal{B}(w)$ by (4), hence $u\downarrow = \exists w\,(\exists z\, H(z) \to H(w)) \in \mathcal{L}$ by (7).
  - By structural induction on (1)–(7), every $\epsilon$-term occurring as a subterm of any formula in $\mathcal{L}$ lies in $\mathcal{T}$ (clause (3) introduces $\exists x\, P(x)$ with no $\epsilon$-term, and (2) places $\epsilon z\, H(z)$ in $\mathcal{T}$), so every $\epsilon$-term occurring in $\mathcal{L} \cup \{P(e)\}$ lies in $\mathcal{T} \cup \{e\}$.
  - *(Note: if $b\downarrow = \top$ is treated as a primitive constant rather than $\bot \to \bot$, a cut on $\top$ trivially leaves the right premise $\top, \Gamma \Rightarrow \Delta$ unchanged; adding $\top$ to $\mathcal{L}$ with no left-elimination rule preserves all checks below.)*

**Definition (`TRAP`):** Call a finite sequent $\Gamma \Rightarrow \Delta$ a **trap sequent** if $\Gamma \subseteq \mathcal{L}$ and $\Delta \subseteq \{P(e)\}$.

**Lemma.** *No trap sequent is derivable in $\mathrm{IPC}\varepsilon^-$.*

*Proof.* By induction on the height of a derivation in $\mathrm{IPC}\varepsilon^-$, checking every possible last rule applied to a trap sequent $\Gamma \Rightarrow \Delta$:
- **Axioms:** $\Gamma, A \Rightarrow A, \Delta$ is impossible since $P(e) \notin \mathcal{L}$ (Observation A); $\Gamma, \bot \Rightarrow \Delta$ is impossible since $\bot \notin \mathcal{L}$ (Observation B); $\Gamma \Rightarrow \top, \Delta$ is impossible since $\top \neq P(e)$.
- **Structural rules** (weakening, contraction, exchange): deleting or duplicating formulas preserves $\Gamma' \subseteq \mathcal{L}$ and $\Delta' \subseteq \{P(e)\}$.
- **Right rules** $(\Rightarrow\&), (\Rightarrow\vee), (\Rightarrow\rightarrow), (\Rightarrow\forall), (\Rightarrow\exists)$: none applies, because $\Delta \subseteq \{P(e)\}$ and $P(e)$ is atomic.
- **Left rules $(\&\Rightarrow), (\vee\Rightarrow), (\forall\Rightarrow)$:** none applies, because no formula in $\mathcal{L}$ has top-level connective $\&$, $\vee$, or $\forall$ (Observation B).
- **Left rule $(\rightarrow\Rightarrow)$:** any implication in $\mathcal{L}$ arises from (6) as $H[z := t]$ for some $H(z) \in \mathcal{B}(z)$ and $t \in \mathcal{T}$. By (3)–(4), either:
  - $H[z := t] = (\exists x\, P(x) \to P(t))$, whose right premise is $P(t), \Gamma \Rightarrow \Delta$ — still a trap sequent since $P(t) \in \mathcal{L}$ by (5); or
  - $H[z := t] = (F \to H'[z := t])$ with $F \in \mathcal{L}$ and $H'(z) \in \mathcal{B}(z)$ (capture-avoiding since $z \notin \mathrm{FV}(F)$), whose right premise is $H'[z := t], \Gamma \Rightarrow \Delta$ — still a trap sequent since $H'[z := t] \in \mathcal{L}$ by (6).
  By the induction hypothesis, this right premise is underivable.
- **Left rule $(\exists\Rightarrow)$:** any existential formula in $\mathcal{L}$ arises from (7) as $\exists z\, H(z)$ with $H(z) \in \mathcal{B}(z)$. Its premise is $H[z := b], \Gamma \Rightarrow \Delta$ for a fresh variable $b \in \mathcal{T}$. Since $H[z := b] \in \mathcal{L}$ by (6), this premise is a trap sequent, hence underivable.
- **Left rule $(\exists_\varepsilon\Rightarrow)$:** again the principal formula is $\exists z\, H(z)$ with $H(z) \in \mathcal{B}(z)$. Set $u := \epsilon z\, H(z)$; by (2), $u \in \mathcal{T}$. Its premise is $H[z := u], \Gamma \Rightarrow \Delta$, which is a trap sequent since $H[z := u] \in \mathcal{L}$ by (6), hence underivable.
- **Restricted cut (`Cut↓`):** for any $\epsilon$-term $u$ occurring in $\Gamma \cup \Delta$, Observation D yields $u\downarrow \in \mathcal{L}$. Thus the right premise $u\downarrow, \Gamma \Rightarrow \Delta$ is a trap sequent, hence underivable.

Since every premise rule either does not apply or possesses a trap premise, no trap sequent has an $\mathrm{IPC}\varepsilon^-$ derivation. $\square$

Applying the Lemma to $S_0 : P(c) \Rightarrow P(e)$ (where $c \in \mathcal{T}$, so $P(c) \in \mathcal{L}$, and $\Delta = \{P(e)\}$) shows $P(c) \Rightarrow P(e)$ is **underivable in $\mathrm{IPC}\varepsilon^-$** (and a fortiori underivable in the one-succedent version, and underivable when `Cut↓` is restricted to $\epsilon$-terms occurring in the conclusion sequent, and underivable without $(\exists\Rightarrow)$). $\blacksquare$

## Diagnosis of Mints's Sketch (`L662–678`)
In the Fitting-style canonical construction starting at $w_0 = (\{P(c)\} \Rightarrow \{P(e)\})$, the formula $\exists x\, P(x)$ forms a **clash**:
- $P(c) \Rightarrow P(e), \exists x\, P(x)$ is cut-free derivable (by $(\Rightarrow\exists)$ with $t = c$, $c\downarrow = \top$);
- $\exists x\, P(x), P(c) \Rightarrow P(e)$ is cut-free derivable (by $(\exists_\varepsilon\Rightarrow)$ from axiom $P(e) \Rightarrow P(e)$).

Thus $\exists x\, P(x)$ enters neither $w_a$ nor $w_s$, so Mints's Lemma `linvertible` fails to force $P(e) \in w_a$ from $w \models \exists x\, P(x)$ (which holds because $w \models P(c)$ and $c \in D(w)$), breaking the $\varepsilon$-axiom $\exists x\, P(x) \to P(e)$ in the canonical model.
