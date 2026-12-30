# Proof: Exact Behavior of `KC` on Nested Conditionals (`arXiv:cs/0207032`)

## 1. Preliminaries

Let $\mathcal{L}_{\mathrm{full}}$ be the full propositional language built from a countably infinite set of atoms $\mathcal{V}$, constants $\bot, \top$, and connectives $\wedge, \vee, \to, \neg$, where we write $\neg \varphi$ as primitive (equivalently $\varphi \to \bot$).

- **Kripke semantics.** A finite Kripke model is $M = (W, \le, V)$ with $(W, \le)$ a finite poset and $V : W \to \mathcal{P}(\mathcal{V})$ monotone ($w \le v \implies V(w) \subseteq V(v)$). Satisfaction $w \models_M \varphi$ is standard:
  - $w \models_M p \iff p \in V(w)$; $w \not\models_M \bot$; $w \models_M \top$;
  - $w \models_M \varphi \wedge \psi \iff w \models_M \varphi$ and $w \models_M \psi$;
  - $w \models_M \varphi \vee \psi \iff w \models_M \varphi$ or $w \models_M \psi$;
  - $w \models_M \varphi \to \psi \iff \forall v \ge w,\; (v \not\models_M \varphi \text{ or } v \models_M \psi)$;
  - $w \models_M \neg \varphi \iff \forall v \ge w,\; v \not\models_M \varphi$.
  We write $M \models \varphi$ if $w \models_M \varphi$ for all $w \in W$, and $M \models \Pi$ if $M \models \varphi$ for all $\varphi \in \Pi$.
- **Logics `IPL`, `KC`, `G3` (`HT`), `CPL`.** An *intermediate logic* is a set of $\mathcal{L}_{\mathrm{full}}$-formulas containing `IPL`, contained in `CPL`, and closed under modus ponens and uniform substitution of arbitrary $\mathcal{L}_{\mathrm{full}}$-formulas for atoms (so the deduction theorem holds: $\Pi \vdash_{\mathbf{L}} \varphi \iff \vdash_{\mathbf{L}} \bigwedge \Pi \to \varphi$ for finite $\Pi$).
  - `IPL` is sound and complete for all finite Kripke models.
  - `KC` = `IPL + (¬A ∨ ¬¬A)` is sound and complete for all finite (rooted) Kripke models with a **unique maximal (terminal) world** $t$ (Jankov 1968; Chagrov & Zakharyaschev 1997; de Jongh & Hendriks `cs/0206005`, §2).
  - `G3` (Here-and-There, `HT`) is sound and complete for the 2-world frame $\langle \{h, t\}, h < t \rangle$ (we write $\langle Y, X \rangle$ for $V(h) = Y \subseteq X = V(t)$), and is axiomatized over `IPL` by Hosoi's axiom $A \vee (A \to B) \vee \neg B$ (`cs/0206005`, §2, axiom 3).
  - Clearly `IPL ⊆ KC ⊆ G3 ⊆ CPL`.
- **Answer sets and strong equivalence on $\mathcal{L}_{\mathrm{full}}$.** Following Lifschitz–Pearce–Valverde (2001) and Ferraris (2005), for a finite theory $\Pi \subseteq \mathcal{L}_{\mathrm{full}}$ and atom set $X$, the Ferraris reduct $\Pi^X$ replaces every maximal subformula $\psi$ with $\langle X \rangle \not\models \psi$ by $\bot$; equivalently (Ferraris 2005, Prop. 1; Pearce 1997), $X$ is an *answer set* (equilibrium model) of $\Pi$ iff $\langle X, X \rangle \models \Pi$ and there is no $Y \subsetneq X$ with $\langle Y, X \rangle \models \Pi$.
  *(Note: For $\Pi$ in the nested-expression fragment $\{A \to B \mid A, B \in [\wedge, \vee, \neg, \bot, \top]\}$, this agrees with Definition `as2` of `cs/0206005` and Section 4 of `cs/0207032`.)*
  Two finite theories $\Pi_1, \Pi_2 \subseteq \mathcal{L}$ are *strongly equivalent in $\mathcal{L}$* ($\Pi_1 \equiv_{\mathrm{SE}}^{\mathcal{L}} \Pi_2$) iff for every finite $\Pi \subseteq \mathcal{L}$, $\Pi_1 \cup \Pi$ and $\Pi_2 \cup \Pi$ have the same answer sets.

### Lemma 1 (LPV characterization for sublanguages containing facts and simple rules)
Let $\mathcal{L} \subseteq \mathcal{L}_{\mathrm{full}}$ contain all atomic facts $p$ and all atomic rules $p \to q$ ($p, q \in \mathcal{V}$). Then for all finite $\Pi_1, \Pi_2 \subseteq \mathcal{L}$:
$$\Pi_1 \equiv_{\mathrm{SE}}^{\mathcal{L}} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{G3}} \Pi_2.$$

*Proof.* ($\Leftarrow$) Immediate from the `G3` characterization of answer sets: if $\langle Y, X \rangle \models \Pi_1 \iff \langle Y, X \rangle \models \Pi_2$ for all $Y \subseteq X$, then adding any $\Pi$ preserves the set of pairs $\langle Y, X \rangle$ satisfying $\Pi_i \cup \Pi$, hence preserves all answer sets.

($\Rightarrow$) Suppose $\Pi_1 \not\equiv_{\mathbf{G3}} \Pi_2$; by symmetry assume some $\langle Y, X \rangle$ ($Y \subseteq X$) satisfies $\langle Y, X \rangle \models \Pi_1$ and $\langle Y, X \rangle \not\models \Pi_2$.
- *Case 1: $Y = X$.* Put $\Pi = X$ (facts for all atoms in $X$). For any $Z \subseteq X$, $\langle Z, X \rangle \models \Pi$ forces $Z = X$. Hence $X$ is an answer set of $\Pi_1 \cup \Pi$ (since $\langle X, X \rangle \models \Pi_1 \cup \Pi$ and no $Z \subsetneq X$ satisfies $\Pi$), whereas $X$ is not an answer set of $\Pi_2 \cup \Pi$ (since $\langle X, X \rangle \not\models \Pi_2$).
- *Case 2: $Y \subsetneq X$.* By Case 1 applied to $\langle X, X \rangle$, we may assume $\langle X, X \rangle \models \Pi_1$ and $\langle X, X \rangle \models \Pi_2$ (otherwise $\Pi = X$ already separates them). Put $\Pi = Y \cup \{p \to q \mid p, q \in X \setminus Y\} \subseteq \mathcal{L}$. For any $Z \subseteq X$, $\langle Z, X \rangle \models Y$ holds iff $Y \subseteq Z$, and (assuming $\langle X, X \rangle \models \Pi$, which holds trivially since $X \setminus Y \subseteq X$) $\langle Z, X \rangle \models p \to q$ for all $p, q \in X \setminus Y$ holds iff $Z \setminus Y$ is either $\emptyset$ or $X \setminus Y$, i.e., $Z \in \{Y, X\}$. Since $\langle Y, X \rangle \models \Pi_1 \cup \Pi$, $X$ is *not* an answer set of $\Pi_1 \cup \Pi$. Since $\langle Y, X \rangle \not\models \Pi_2$ and $\langle X, X \rangle \models \Pi_2 \cup \Pi$, $X$ *is* an answer set of $\Pi_2 \cup \Pi$. $\square$

*(Remark: Note that in Case 2, `t` satisfies every atom in `X`, so `⟨Z, X⟩ ⊨ p → q` for `p, q ∈ X \ Y` holds iff `(p ∈ Z ⇒ q ∈ Z)`. Since this holds for all pairs `p, q ∈ X \ Y`, `Z ∩ (X \ Y)` is either `∅` or `X \ Y`.)*

---

## 2. Theorem 1: Positive Side — Right-Nested Conditionals and Negated Arbitrary Formulas

Define the two syntactic classes inside $\mathcal{L}_{\mathrm{full}}$:
$$E ::= p \mid \bot \mid \top \mid (E \wedge E) \mid (E \vee E) \mid \neg \varphi \qquad (\varphi \in \mathcal{L}_{\mathrm{full}},\, p \in \mathcal{V}),$$
$$R ::= E \mid (R \wedge R) \mid (E \to R).$$
Notice that $R$ strictly extends the nested-expression logic programming language $\mathcal{L}_{\mathrm{LP}} = \{A \to B \mid A, B \in [\wedge, \vee, \neg, \bot, \top]\}$ (identifying $E$ with $\top \to E$), and contains **both** of Cabalar's examples from `cs/0207032` §6:
- $(a \leftarrow b) \leftarrow c \equiv c \to (b \to a) \in R$, and
- $\neg(a \leftarrow b) \equiv \neg(b \to a) \in R$.

### Lemma 2 (Classical collapse under negation in `KC`)
Define recursively two maps $\nu, \mu : \mathcal{L}_{\mathrm{full}} \to [\wedge, \vee, \neg, \bot, \top]$ by:
- $\nu(p) = \neg p$, $\mu(p) = \neg\neg p$ (for $p \in \mathcal{V}$);
- $\nu(\bot) = \top$, $\mu(\bot) = \bot$; $\quad \nu(\top) = \bot$, $\mu(\top) = \top$;
- $\nu(\neg\alpha) = \mu(\alpha)$, $\mu(\neg\alpha) = \nu(\alpha)$;
- $\nu(\alpha \vee \beta) = \nu(\alpha) \wedge \nu(\beta)$, $\mu(\alpha \vee \beta) = \mu(\alpha) \vee \mu(\beta)$;
- $\nu(\alpha \wedge \beta) = \nu(\alpha) \vee \nu(\beta)$, $\mu(\alpha \wedge \beta) = \mu(\alpha) \wedge \mu(\beta)$;
- $\nu(\alpha \to \beta) = \mu(\alpha) \wedge \nu(\beta)$, $\mu(\alpha \to \beta) = \nu(\alpha) \vee \mu(\beta)$.

Then for every $\varphi \in \mathcal{L}_{\mathrm{full}}$:
$$\vdash_{\mathbf{KC}} \neg \varphi \leftrightarrow \nu(\varphi) \qquad \text{and} \qquad \vdash_{\mathbf{KC}} \neg\neg \varphi \leftrightarrow \mu(\varphi).$$

*Proof.* Let $M = (W, \le, V)$ be any finite rooted `KC` model with unique terminal world $t$. For any formula $\gamma$ and any world $w \in W$, since $w \le t$ and $t$ is the unique maximal world above $w$, persistence yields:
$$w \models_M \neg \gamma \iff \forall v \ge w,\, v \not\models_M \gamma \iff t \not\models_M \gamma,$$
and applying this to $\neg\gamma$ yields:
$$w \models_M \neg\neg \gamma \iff t \not\models_M \neg\gamma \iff t \models_M \gamma.$$
We prove simultaneously by structural induction on $\varphi$ that for all $w \in W$:
$$w \models_M \nu(\varphi) \iff t \not\models_M \varphi \qquad \text{and} \qquad w \models_M \mu(\varphi) \iff t \models_M \varphi.$$
- **Atom $p$:** $w \models_M \neg p \iff t \not\models_M p$; $w \models_M \neg\neg p \iff t \models_M p$.
- **Constants $\bot, \top$:** $t \not\models_M \bot$ (always true, matches $\top$); $t \models_M \bot$ (false, matches $\bot$); symmetrically for $\top$.
- **Negation $\neg\alpha$:** $t \not\models_M \neg\alpha \iff t \models_M \alpha \stackrel{\text{IH}}{\iff} w \models_M \mu(\alpha) = \nu(\neg\alpha)$; and $t \models_M \neg\alpha \iff t \not\models_M \alpha \stackrel{\text{IH}}{\iff} w \models_M \nu(\alpha) = \mu(\neg\alpha)$.
- **Disjunction $\alpha \vee \beta$:** $t \not\models_M \alpha \vee \beta \iff (t \not\models_M \alpha \text{ and } t \not\models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \nu(\alpha) \wedge \nu(\beta)$; and $t \models_M \alpha \vee \beta \iff (t \models_M \alpha \text{ or } t \models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \mu(\alpha) \vee \mu(\beta)$.
- **Conjunction $\alpha \wedge \beta$:** $t \not\models_M \alpha \wedge \beta \iff (t \not\models_M \alpha \text{ or } t \not\models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \nu(\alpha) \vee \nu(\beta)$; and $t \models_M \alpha \wedge \beta \iff (t \models_M \alpha \text{ and } t \models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \mu(\alpha) \wedge \mu(\beta)$.
- **Implication $\alpha \to \beta$:** Since $t$ is maximal ($v \ge t \iff v = t$), $t \models_M \alpha \to \beta \iff (t \not\models_M \alpha \text{ or } t \models_M \beta)$. Hence:
  - $t \not\models_M \alpha \to \beta \iff (t \models_M \alpha \text{ and } t \not\models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \mu(\alpha) \wedge \nu(\beta)$;
  - $t \models_M \alpha \to \beta \iff (t \not\models_M \alpha \text{ or } t \models_M \beta) \stackrel{\text{IH}}{\iff} w \models_M \nu(\alpha) \vee \mu(\beta)$.

Therefore, at every world $w \in W$, $w \models_M \neg\varphi \leftrightarrow \nu(\varphi)$ and $w \models_M \neg\neg\varphi \leftrightarrow \mu(\varphi)$. By completeness of `KC` for finite rooted Kripke models with a unique terminal world, both equivalences are theorems of `KC`. $\square$

### Lemma 3 (`KC`–`G3` conservativity for $\mathcal{L}_{\mathrm{LP}}$ with $\bot, \top$)
Let $\mathcal{L}_{\mathrm{LP}} = \{A \to B \mid A, B \in [\wedge, \vee, \neg, \bot, \top]\}$. For all finite $\Pi_1, \Pi_2 \subseteq \mathcal{L}_{\mathrm{LP}}$,
$$\Pi_1 \equiv_{\mathbf{KC}} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{G3}} \Pi_2.$$

*Proof.* ($\Rightarrow$) Holds since `KC ⊆ G3`. ($\Leftarrow$) This is the Lemma preceding Corollary `colkc` of de Jongh & Hendriks (`cs/0206005`), extended trivially to include $\bot, \top$: if $M$ is a finite rooted `KC` model with unique terminal world $t$ and $w \in W$ satisfies $w \models_M \Pi_1$ and $w \not\models_M A \to B$ (for some $A \to B \in \Pi_2$), then structural induction shows $w \models_M C \iff \langle w, t \rangle \models C$ for all $C \in [\wedge, \vee, \neg, \bot, \top]$ (the base cases $\bot, \top$ are identical in both models; $\neg C$ satisfies $w \models_M \neg C \iff t \not\models_M C \iff \langle t \rangle \not\models C \iff \langle w, t \rangle \models \neg C$). For any $C \to D \in \mathcal{L}_{\mathrm{LP}}$: if $w \models_M C \to D$, then $t \models_M C \to D$ (so $\langle t \rangle \models C \to D$), and if $\langle w, t \rangle \models C$ then $w \models_M C$, hence $w \models_M D$, hence $\langle w, t \rangle \models D$, giving $\langle w, t \rangle \models C \to D$. Moreover, $w \not\models_M A \to B$ means there exists $v \ge w$ with $v \models_M A$ and $v \not\models_M B$; by persistence $v \models_M \Pi_1$, and applying the above equivalence at $v$ gives $\langle v, t \rangle \models \Pi_1$ and $\langle v, t \rangle \not\models A \to B$. Thus $\Pi_1 \not\equiv_{\mathbf{G3}} \Pi_2$. $\square$

### Theorem 1 (Exact characterization on $R$)
`KC` is the unique weakest intermediate logic characterizing strong equivalence on $R$:
1. For all finite $\Pi_1, \Pi_2 \subseteq R$, $\;\Pi_1 \equiv_{\mathrm{SE}}^{R} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{KC}} \Pi_2$.
2. Every intermediate logic $\mathbf{L}$ satisfying ($\Pi_1 \equiv_{\mathrm{SE}}^{R} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{L}} \Pi_2$ for all finite $\Pi_1, \Pi_2 \subseteq R$) satisfies $\mathbf{KC} \subseteq \mathbf{L}$.
3. Since `KC ⊆ G3`, `KC`-models are sound for strong equivalence on *all* of $\mathcal{L}_{\mathrm{full}}$ (in particular, `KC`-equivalence always implies strong equivalence, and adding any `KC`-valid rule never creates spurious non-subtotal models as `L_3` does in `cs/0207032` §6).

*Proof.*
For (1), define a translation $\tau$ from $R$ to finite sets of formulas in $\mathcal{L}_{\mathrm{LP}}$:
- First replace every maximal subformula $\neg\varphi$ ($\varphi \in \mathcal{L}_{\mathrm{full}}$) in $E$-expressions by $\nu(\varphi) \in [\wedge, \vee, \neg, \bot, \top]$. Let $e(A) \in [\wedge, \vee, \neg, \bot, \top]$ denote the result; by Lemma 2 and replacement of equivalents in `KC` (valid in every intermediate logic via the congruence rules of `IPL`), $\vdash_{\mathbf{KC}} A \leftrightarrow e(A)$ for all $A \in E$.
- Then define $\tau$ on $R$ recursively:
  - $\tau(A) = \{\top \to e(A)\}$ for $A \in E$;
  - $\tau(S_1 \wedge S_2) = \tau(S_1) \cup \tau(S_2)$;
  - $\tau(A \to S) = \{(e(A) \wedge B) \to C \mid (B \to C) \in \tau(S)\}$ for $A \in E, S \in R$.
By structural induction on $S \in R$, using the `IPL` tautologies $A \leftrightarrow (\top \to A)$, $A \to (S_1 \wedge S_2) \leftrightarrow (A \to S_1) \wedge (A \to S_2)$, and $A \to (B \to C) \leftrightarrow (A \wedge B) \to C$, we have $\vdash_{\mathbf{KC}} S \leftrightarrow \bigwedge \tau(S)$, and every formula of $\tau(S)$ lies in $\mathcal{L}_{\mathrm{LP}}$.

Setting $\Pi'_i = \bigcup_{S \in \Pi_i} \tau(S) \subseteq \mathcal{L}_{\mathrm{LP}}$, we have $\Pi_i \equiv_{\mathbf{KC}} \Pi'_i$, hence also $\Pi_i \equiv_{\mathbf{G3}} \Pi'_i$ (since `KC ⊆ G3`). Therefore, using Lemma 1 (since $R$ contains all $p$ and $p \to q$) and Lemma 3:
$$\Pi_1 \equiv_{\mathrm{SE}}^{R} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{G3}} \Pi_2 \iff \Pi'_1 \equiv_{\mathbf{G3}} \Pi'_2 \iff \Pi'_1 \equiv_{\mathbf{KC}} \Pi'_2 \iff \Pi_1 \equiv_{\mathbf{KC}} \Pi_2.$$

For (2), $R$ contains the theories $\{q\}$ and $\{\neg p \to q, \neg\neg p \to q\}$. By `cs/0206005` (Corollary following `colkc`), these are strongly equivalent, and any intermediate logic $\mathbf{L}$ proving them equivalent satisfies $\vdash_{\mathbf{L}} ((\neg A \to B) \wedge (\neg\neg A \to B)) \to B$; substituting $B := \neg A \vee \neg\neg A$ yields $\vdash_{\mathbf{L}} \neg A \vee \neg\neg A$, so $\mathbf{KC} \subseteq \mathbf{L}$.

For (3), `KC ⊆ G3` implies that if $\Pi_1 \equiv_{\mathbf{KC}} \Pi_2$ then $\Pi_1 \equiv_{\mathbf{G3}} \Pi_2$, hence $\Pi_1 \equiv_{\mathrm{SE}}^{\mathcal{L}_{\mathrm{full}}} \Pi_2$. In particular, for Cabalar's examples:
- $(a \leftarrow b) \leftarrow c \equiv_{\mathbf{IPL}} (b \wedge c) \to a$, and
- $\neg(a \leftarrow b) \equiv_{\mathbf{KC}} \neg\neg b \wedge \neg a$. $\square$

---

## 3. Theorem 2: Negative Side — Left-Nested Conditionals Collapse Uniquely to `G3 = HT`

Define the depth-1 left-nested conditional fragment:
$$\mathcal{L}_{\mathrm{body}} = \mathcal{L}_{\mathrm{LP}} \cup \{(A \to B) \to C \mid A, B, C \in [\wedge, \vee, \neg, \bot, \top]\}.$$
Consider the two finite theories in $\mathcal{L}_{\mathrm{body}}$ (using only three atoms $a, b, c$):
$$T_1 = \{(a \to b) \to c\}, \qquad T_2 = \{\neg a \to c,\; b \to c,\; a \vee \neg b \vee c\}.$$
(Here $a \vee \neg b \vee c$ is the fact-headed rule $\top \to (a \vee \neg b \vee c) \in \mathcal{L}_{\mathrm{LP}}$.)

### Theorem 2 (Failure of `KC` and uniqueness of `G3` on $\mathcal{L}_{\mathrm{body}}$)
1. $T_1 \equiv_{\mathbf{G3}} T_2$, hence $T_1 \equiv_{\mathrm{SE}}^{\mathcal{L}_{\mathrm{full}}} T_2$ (and in particular $T_1 \equiv_{\mathrm{SE}}^{\mathcal{L}_{\mathrm{body}}} T_2$).
2. $T_1 \not\equiv_{\mathbf{KC}} T_2$. In fact, **every** finite rooted `KC` frame $(W, \le)$ with height $\ge 3$ (i.e., containing a strict chain $r < w_1 < t$, where $r$ is the root and $t$ is the unique terminal world) refutes $T_1 \models T_2$. Concrete witnesses include the 3-element chain $C_3 = (0 < 1 < t)$ and the 4-element diamond $D_4 = (r < u < t,\; r < v < t)$.
3. Let $\mathcal{L}$ be **any** sublanguage of $\mathcal{L}_{\mathrm{full}}$ containing $\{p, \neg\neg p, p \to q \mid p, q \in \mathcal{V}\} \cup T_1 \cup T_2$ (in particular, $\mathcal{L} = \mathcal{L}_{\mathrm{body}}$ or $\mathcal{L} = \mathcal{L}_{\mathrm{full}}$). Then **`G3` (`HT`) is the *unique* intermediate logic $\mathbf{L}$** such that for all finite $\Pi_1, \Pi_2 \subseteq \mathcal{L}$, $\;\Pi_1 \equiv_{\mathrm{SE}}^{\mathcal{L}} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{L}} \Pi_2$.

*Proof.*
**(1)** Let $\langle Y, X \rangle$ be any `G3` model ($Y \subseteq X$). First note that $\vdash_{\mathbf{IPL}} ((a \to b) \to c) \to (\neg a \to c)$ (since $\neg a \vdash_{\mathbf{IPL}} a \to b$) and $\vdash_{\mathbf{IPL}} ((a \to b) \to c) \to (b \to c)$ (since $b \vdash_{\mathbf{IPL}} a \to b$). Thus $T_1$ implies $\neg a \to c$ and $b \to c$ in every Kripke model.
- *($T_1 \Rightarrow T_2$ in `G3`):* Assume $\langle Y, X \rangle \models (a \to b) \to c$. At $t$: if $a \in X$ then $t \models a$; if $b \notin X$ then $t \models \neg b$; if $a \notin X$ and $b \in X$ then $t \models a \to b$, so $t \models c$. At $h$: suppose for contradiction $h \not\models a$, $h \not\models \neg b$ (so $b \in X$), and $h \not\models c$. Since $h \not\models a$ and $t \models b$ (hence $t \models a \to b$), we have $h \models a \to b$; because $\langle Y, X \rangle \models (a \to b) \to c$, this forces $h \models c$, contradiction. Thus $\langle Y, X \rangle \models a \vee \neg b \vee c$, so $\langle Y, X \rangle \models T_2$.
- *($T_2 \Rightarrow T_1$ in `G3`):* Assume $\langle Y, X \rangle \models T_2$. At $t$: if $t \models a \to b$, then either $t \not\models a$ (so $t \models \neg a$, and $\neg a \to c$ gives $t \models c$) or $t \models b$ (and $b \to c$ gives $t \models c$). At $h$: suppose $h \models a \to b$ (so also $t \models a \to b$, hence $t \models c$). From $h \models a \vee \neg b \vee c$: if $h \models c$ we are done; if $h \models a$, then $h \models a \to b$ gives $h \models b$ and $b \to c$ gives $h \models c$; if $h \models \neg b$, then $b \notin X$, which together with $t \models a \to b$ forces $a \notin X$, so $h \models \neg a$ and $\neg a \to c$ gives $h \models c$. Hence $h \models c$, so $\langle Y, X \rangle \models (a \to b) \to c$.

By Lemma 1 (or LPV/Ferraris), $T_1 \equiv_{\mathrm{SE}}^{\mathcal{L}_{\mathrm{full}}} T_2$.

**(2)** Let $(W, \le)$ be any finite rooted `KC` frame with root $r$, unique terminal world $t$, and a strict chain $r < w_1 < t$. Define the valuation $V$ by making:
- $a$ true on $\uparrow w_1 = \{v \in W \mid w_1 \le v\}$ (upward-closed; contains $w_1, t$, omits $r$),
- $b$ true on $\{t\}$ (upward-closed since $t$ is maximal; contains $t$, omits $r, w_1$),
- $c$ true on $W \setminus \downarrow w_1 = \{v \in W \mid v \not\le w_1\}$ (upward-closed: if $x \not\le w_1$ and $x \le y$, then $y \not\le w_1$ by transitivity; contains $t$, omits $r, w_1$).

Let $M = (W, \le, V)$. Check $M \models T_1$: take any $u \in W$ and any $v \ge u$.
- If $v \le w_1$, then $w_1 \ge v$ has $w_1 \models_M a$ and $w_1 \not\models_M b$, so $v \not\models_M a \to b$.
- If $v \not\le w_1$, then $v \in W \setminus \downarrow w_1$, so $v \models_M c$.
Hence $u \models_M (a \to b) \to c$ for all $u \in W$, i.e., $M \models T_1$.

Check $r \not\models_M T_2$: $r \not\models_M a$ (since $r < w_1$ and $\le$ is antisymmetric), $r \not\models_M \neg b$ (since $r \le t$ and $t \models_M b$), and $r \not\models_M c$ (since $r \le w_1$). Thus $r \not\models_M a \vee \neg b \vee c$, so $M \not\models T_2$. (Note that $M \models \neg a \to c$ and $M \models b \to c$ also hold: $t \models_M a$ makes $\neg a$ everywhere false, and $V(b) = \{t\} \subseteq V(c)$.)

On $C_3 = (0 < 1 < t)$ with $w_1 = 1$, this gives $V(0) = \emptyset$, $V(1) = \{a\}$, $V(t) = \{a, b, c\}$. On $D_4 = (r < u < t,\; r < v < t)$ with $w_1 = u$, this gives $V(r) = \emptyset$, $V(u) = \{a\}$, $V(v) = \{c\}$, $V(t) = \{a, b, c\}$.

**(3)** Suppose $\mathbf{L}$ is an intermediate logic such that $\Pi_1 \equiv_{\mathrm{SE}}^{\mathcal{L}} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{L}} \Pi_2$ for all finite $\Pi_1, \Pi_2 \subseteq \mathcal{L}$.
- **Lower bound ($\mathbf{G3} \subseteq \mathbf{L}$):** By (1), $T_1 \equiv_{\mathrm{SE}}^{\mathcal{L}} T_2$, so $T_1 \equiv_{\mathbf{L}} T_2$. In particular $T_1 \vdash_{\mathbf{L}} a \vee \neg b \vee c$. By the deduction theorem in $\mathbf{L}$,
  $$\vdash_{\mathbf{L}} ((a \to b) \to c) \to (a \vee \neg b \vee c).$$
  Since $\mathbf{L}$ is closed under uniform substitution of arbitrary $\mathcal{L}_{\mathrm{full}}$-formulas, substitute $c := (a \to b)$ to obtain:
  $$\vdash_{\mathbf{L}} ((a \to b) \to (a \to b)) \to (a \vee \neg b \vee (a \to b)).$$
  Since $(a \to b) \to (a \to b)$ is a theorem of `IPL ⊆ L`, modus ponens yields:
  $$\vdash_{\mathbf{L}} a \vee (a \to b) \vee \neg b,$$
  which is Hosoi's axiom for `G3`. Hence $\mathbf{G3} \subseteq \mathbf{L}$.
- **Upper bound ($\mathbf{L} = \mathbf{G3}$):** Suppose for contradiction that $\mathbf{G3} \subsetneq \mathbf{L}$, and pick $\varphi \in \mathbf{L} \setminus \mathbf{G3}$. Since $\mathbf{L} \subseteq \mathbf{CPL}$, $\varphi$ is classically valid. Since $\varphi \notin \mathbf{G3}$, there is a `G3` model $\langle Y, X \rangle$ with $\langle Y, X \rangle \not\models \varphi$ (hence $h \not\models \varphi$, while $t \models \varphi$ because $\varphi \in \mathbf{CPL}$). Apply the uniform substitution $\sigma$ mapping each atom $q$ to:
  - $\bot$ if $q \notin X$;
  - $\top$ if $q \in Y$;
  - a single fresh atom $p$ if $q \in X \setminus Y$.
  Let $\psi(p) = \sigma(\varphi) \in \mathbf{L}$ (since $\mathbf{L}$ is closed under uniform substitution). On any `G3` valuation for $p$, the induced truth value of $\psi(p)$ matches $\varphi$ at a `G3` model:
  - for $p \mapsto (0, 0)$ (i.e. $p \notin X'$): $\psi(\bot)$ is classically valid ($\psi \in \mathbf{CPL}$), so $\langle \emptyset, \emptyset \rangle \models \psi$;
  - for $p \mapsto (1, 1)$: $\langle \{p\}, \{p\} \rangle \models \psi$ (same reason);
  - for $p \mapsto (0, 1)$: the truth value of every atom under $\sigma$ equals its truth value in $\langle Y, X \rangle$, so $\langle \emptyset, \{p\} \rangle \not\models \psi$ (while $t \models \psi$).
  Check $p \vee \neg p$ on the three `G3` valuations of $p$: $(0,0) \mapsto 1$, $(1,1) \mapsto 1$, $(0,1) \mapsto 0$. Since $\psi(p)$ and $p \vee \neg p$ agree at *both* worlds $h$ and $t$ on all three `G3` valuations of $p$ (at $t$ both are always $1$; at $h$ both are $1$ on $(0,0), (1,1)$ and $0$ on $(0,1)$), we have $\vdash_{\mathbf{G3}} \psi(p) \leftrightarrow (p \vee \neg p)$. Because $\mathbf{G3} \subseteq \mathbf{L}$ and $\psi(p) \in \mathbf{L}$, modus ponens gives $\vdash_{\mathbf{L}} p \vee \neg p$, so $\mathbf{L} = \mathbf{CPL}$.
  Finally, $\{p\}$ and $\{\neg\neg p\}$ belong to $\mathcal{L}$ and satisfy $\{p\} \equiv_{\mathbf{CPL}} \{\neg\neg p\}$. Since $\langle \{p\}, \{p\} \rangle \models \{p\}$ and $\langle \emptyset, \{p\} \rangle \not\models \{p\}$, $\{p\}$ is an answer set of $\{p\}$; whereas $\langle \{p\}, \{p\} \rangle \models \{\neg\neg p\}$ and $\langle \emptyset, \{p\} \rangle \models \{\neg\neg p\}$, so $\{p\}$ is *not* an answer set of $\{\neg\neg p\}$. Thus $\{p\} \not\equiv_{\mathrm{SE}}^{\mathcal{L}} \{\neg\neg p\}$, contradicting $\mathbf{L} = \mathbf{CPL}$.
  Therefore $\mathbf{L} = \mathbf{G3} = \mathbf{HT}$. $\square$

---

## 4. Remark: Disjunction with a Conditional (`c ∨ (a → b)`)

Similarly, putting a conditional inside a head disjunction breaks `KC`: let
$$U_1 = \{c \vee (a \to b)\}, \qquad U_2 = \{a \to (b \vee c),\; \neg b \to (\neg a \vee c)\}.$$
- $U_1 \equiv_{\mathbf{G3}} U_2$ (verified exhaustively in `verify.py` across all $3^3 = 27$ `G3` valuations and both worlds $h, t$), hence $U_1 \equiv_{\mathrm{SE}}^{\mathcal{L}_{\mathrm{full}}} U_2$.
- $U_1 \not\equiv_{\mathbf{KC}} U_2$: refuted on $C_3 = (0 < 1 < t)$ by $V(0) = \emptyset$, $V(1) = \{a, c\}$, $V(t) = \{a, b, c\}$ (and also on $D_4$, verified in `verify.py`). Indeed, at $0$: $0 \not\models c$ and $0 \not\models a \to b$ (since $1 \models a, 1 \not\models b$), so $0 \not\models U_1$; whereas $M \models U_2$ (at $0, 1$, $a \to (b \vee c)$ holds since $1 \models c$ and $t \models b \vee c$; $t \models b$ makes $\neg b$ everywhere false).

Thus, the syntactic boundary where `KC` ceases to characterize strong equivalence is when a conditional $\to$ leaves the right-hand spine of implications and negation scopes (entering either an implication antecedent or a positive disjunction). Note also that for Cabalar's `¬(a ← b)` specifically, the equivalence `¬(b → a) ↔ (¬¬b ∧ ¬a)` actually holds already in `IPL` (it is the nested `¬¬(a → b) ↔ (¬a ∨ ¬¬b)` and `¬(a ∧ b) ↔ (¬a ∨ ¬b)` cases in Lemma 2 that genuinely use `KC`).
