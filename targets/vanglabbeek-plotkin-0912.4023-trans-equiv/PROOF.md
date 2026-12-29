# Proof: Transition-Equivalence-Preserving Maps Between 1-Occurrence Nets and Event Structures (van Glabbeek–Plotkin 2009)

**Target:** Rob J. van Glabbeek and Gordon D. Plotkin, *Configuration Structures, Event Structures and Petri Nets*, `arXiv:0912.4023` (*Theoretical Computer Science* 410(41):4111–4159, 2009, `doi:10.1016/j.tcs.2009.06.014`; **17.0 yr** on arXiv, conference origin CONCUR 1995), Section `computational` (`conf.tex`, subsection `ES computational` / `def{multiset-transition system}`):
> *"We conjecture that there exist maps between 1-occurrence nets and event structures that preserve transition equivalence. However, the set-up of the present paper, that uses propositional theories up to logical equivalence as a stepping stone in the translation from event structures to Petri nets, is insufficient to establish this beyond the pure case."*

**Main Theorem (Affirmative).**
Following the standing assumptions of Section `four models` of `arXiv:0912.4023` (*"we therefore restrict attention to rooted structures, and ignore infinite configurations"*), define the finitary truncation of a multiset transition system $\mathcal{M} = (E, C, \to)$ by $\mathcal{F}^+(\mathcal{M}) = (E, C_{\mathrm{fin}}, \to \cap (C_{\mathrm{fin}} \times C_{\mathrm{fin}}))$, where $C_{\mathrm{fin}} = \{x \in C \mid x \text{ finite}\}$. Write $\mathcal{C}^+(\mathcal{N}) = (E, C(\mathcal{N}), \to_{\mathcal{N}})$ and $\mathcal{C}^+(\mathcal{E}) = (E, L(\mathcal{E}), \to_{\mathcal{E}})$.

1. **($\mathcal{N} \mapsto \mathcal{E}(\mathcal{N})$, exact without truncation.)** For every 1-occurrence Petri net $\mathcal{N} = (S, E, F, I)$ (finite or infinite, pure or impure, with or without arcweights), there is a rooted event structure $\mathcal{E}(\mathcal{N}) = (E, \vdash_{\mathcal{N}})$ such that
   $$\mathcal{C}^+(\mathcal{E}(\mathcal{N})) = \mathcal{C}^+(\mathcal{N})$$
   (hence $\mathcal{E}(\mathcal{N})$ and $\mathcal{N}$ are transition equivalent, with $L(\mathcal{E}(\mathcal{N})) = C(\mathcal{N})$ containing no infinite configurations).
2. **($\mathcal{E} \mapsto \mathcal{N}(\mathcal{E})$, exact up to finitary truncation and exact outright for finitary $\mathcal{E}$.)** For every rooted event structure $\mathcal{E} = (E, \vdash)$ (finite or infinite, pure or impure), there is a 1-occurrence Petri net $\mathcal{N}(\mathcal{E}) = (S, E, F, I)$ **without arcweights** ($F : (S \times E \cup E \times S) \to \{0, 1\}$, finite whenever $E$ is finite) such that
   $$\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{F}^+(\mathcal{C}^+(\mathcal{E})).$$
   In particular, for every rooted finitary event structure $\mathcal{E}$ (including every rooted finite-event event structure), $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{C}^+(\mathcal{E})$ holds outright.
3. **Characterization of the common image.** A triple $\mathcal{M} = (E, C, \to)$ with $C$ consisting of finite subsets of $E$ equals $\mathcal{C}^+(\mathcal{N})$ for some 1-occurrence net $\mathcal{N}$ (equivalently, $\mathcal{C}^+(\mathcal{N})$ for some 1-occurrence net without arcweights, equivalently $\mathcal{F}^+(\mathcal{C}^+(\mathcal{E}))$ for some rooted event structure $\mathcal{E}$) if and only if:
   - **(A1)** $\emptyset \in C$, $x \to x$ for all $x \in C$, and $x \to y \implies x \subseteq y$;
   - **(A2)** $x \to y \land x \subseteq z \subseteq y \implies z \in C$;
   - **(A3)** $x \to y \land x \subseteq x' \subseteq y' \subseteq y \implies x' \to y'$.

*(Remark on the two excluded edge cases: as in the pure case of Section `four models`, no Petri net $\mathcal{N}$ can match a non-rooted $\mathcal{E}$ with $\emptyset \not\vdash \emptyset$ since $0 \in C(\mathcal{N})$ always holds from $I \ge 0$, nor can $C(\mathcal{N})$ contain an infinite configuration since `def{configurations}` restricts $C(\mathcal{N})$ to finite multisets.)*

---

## 1. Definitions Recalled Verbatim from `arXiv:0912.4023`

- **Petri net (`def{petri}`):** $\mathcal{N} = (S, E, F, I)$ with disjoint sets $S$ (places) and $E$ (transitions/events), $F : (S \times E \cup E \times S) \to \mathbb{N}$, and $I : S \to \mathbb{N}$. It is *without arcweights* if $\mathrm{ran}(F) \subseteq \{0, 1\}$.
- **Pre-/postplaces (`def{firing}`):** For a finite multiset $U : E \to \mathbb{N}$ and $s \in S$,
  $${}^\bullet U(s) = \sum_{e \in E} F(s, e)\, U(e), \qquad U^\bullet(s) = \sum_{e \in E} U(e)\, F(e, s).$$
  Both sums are finite natural numbers since $U$ is finite.
- **Configurations and 1-occurrence (`def{configurations}`, `def{1-occurrence}`):** A configuration is a finite multiset $X : E \to \mathbb{N}$ such that $M_X := I - {}^\bullet X + X^\bullet \ge 0$ pointwise on $S$. Let $C(\mathcal{N})$ be the set of all configurations. $\mathcal{N}$ is a *1-occurrence net* if every $X \in C(\mathcal{N})$ is a set (i.e., $X(e) \in \{0, 1\}$ for all $e \in E$).
- **Net step transition (`def{transitions-PN}`):** For $x, y \in C(\mathcal{N})$,
  $$x \to_{\mathcal{N}} y \iff \big(x \le y \land {}^\bullet(y - x) \le M_x\big).$$
  Note that for any two **finite sets** $x, y \subseteq E$ with $x \subseteq y$, we have $x + (y - x) = y$ as multisets, so ${}^\bullet x(s) + {}^\bullet(y - x)(s) = {}^\bullet y(s)$ (all finite in $\mathbb{N}$). Therefore, for all finite sets $x \subseteq y \subseteq E$ and all $s \in S$,
  $${}^\bullet(y - x)(s) \le M_x(s) \iff {}^\bullet y(s) \le I(s) + x^\bullet(s) \iff I(s) + x^\bullet(s) - {}^\bullet y(s) \ge 0. \tag{$\star$}$$
  In particular, taking $x = y = X$ gives $X \in C(\mathcal{N}) \iff \forall s \in S,\, {}^\bullet X(s) \le I(s) + X^\bullet(s)$ for every finite set $X \subseteq E$.
- **Event structure (`def{event structure}`, `def{EtoC}`, `def{rooted}`, `def{transitions-ES}`):** A pair $\mathcal{E} = (E, \vdash)$ with $\vdash \subseteq \mathcal{P}(E) \times \mathcal{P}(E)$. It is *rooted* if $\emptyset \vdash \emptyset$. Its left-closed configurations are
  $$L(\mathcal{E}) = \{X \subseteq E \mid \forall Y \subseteq X.\, \exists W \subseteq X.\, W \vdash Y\},$$
  and for $x, y \in L(\mathcal{E})$,
  $$x \to_{\mathcal{E}} y \iff \big(x \subseteq y \land \forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z\big).$$

---

## 2. Direction 1: From 1-Occurrence Nets to Event Structures ($\mathcal{N} \mapsto \mathcal{E}(\mathcal{N})$)

Let $\mathcal{N} = (S, E, F, I)$ be any 1-occurrence net. Define $\mathcal{E}(\mathcal{N}) = (E, \vdash_{\mathcal{N}})$ by setting, for all $W, Z \subseteq E$:
$$W \vdash_{\mathcal{N}} Z \iff \big(W \text{ and } Z \text{ are finite, and } \forall s \in S.\; {}^\bullet Z(s) \le I(s) + W^\bullet(s)\big).$$

- **Well-defined and rooted:** For $W = Z = \emptyset$, ${}^\bullet \emptyset(s) = 0 \le I(s) = I(s) + \emptyset^\bullet(s)$ for all $s \in S$ (since $I(s) \in \mathbb{N}$), so $\emptyset \vdash_{\mathcal{N}} \emptyset$.
- **$C(\mathcal{N}) \subseteq L(\mathcal{E}(\mathcal{N}))$:** Let $X \in C(\mathcal{N})$. Since $\mathcal{N}$ is a 1-occurrence net, $X$ is a finite subset of $E$, and by $(\star)$ we have ${}^\bullet X(s) \le I(s) + X^\bullet(s)$ for all $s \in S$. Given any $Y \subseteq X$, $Y$ is finite and ${}^\bullet Y(s) \le {}^\bullet X(s) \le I(s) + X^\bullet(s)$ (as $F \ge 0$). Choosing $W = X \subseteq X$ (finite) yields $W \vdash_{\mathcal{N}} Y$. Hence $X \in L(\mathcal{E}(\mathcal{N}))$.
- **$L(\mathcal{E}(\mathcal{N})) \subseteq C(\mathcal{N})$:** Let $X \in L(\mathcal{E}(\mathcal{N}))$. Applying the definition of $L(\mathcal{E}(\mathcal{N}))$ to $Y = X$ yields a subset $W \subseteq X$ with $W \vdash_{\mathcal{N}} X$. Thus $X$ is finite, and for every $s \in S$,
  $${}^\bullet X(s) \le I(s) + W^\bullet(s) \le I(s) + X^\bullet(s)$$
  (as $W \subseteq X$ and $F \ge 0$). By $(\star)$, $M_X \ge 0$, so $X \in C(\mathcal{N})$.
- **$\to_{\mathcal{N}} = \to_{\mathcal{E}(\mathcal{N})}$:** Let $x, y \in C(\mathcal{N}) = L(\mathcal{E}(\mathcal{N}))$. Both are finite subsets of $E$.
  - If $x \to_{\mathcal{N}} y$, then $x \subseteq y$ and ${}^\bullet y(s) \le I(s) + x^\bullet(s)$ for all $s \in S$ by $(\star)$. For every $Z \subseteq y$, $Z$ is finite and ${}^\bullet Z(s) \le {}^\bullet y(s) \le I(s) + x^\bullet(s)$, so taking $W = x \subseteq x$ gives $W \vdash_{\mathcal{N}} Z$. Hence $x \to_{\mathcal{E}(\mathcal{N})} y$.
  - Conversely, if $x \to_{\mathcal{E}(\mathcal{N})} y$, then $x \subseteq y$ and applying the definition to $Z = y$ yields $W \subseteq x$ with $W \vdash_{\mathcal{N}} y$. Thus for every $s \in S$, ${}^\bullet y(s) \le I(s) + W^\bullet(s) \le I(s) + x^\bullet(s)$. By $(\star)$, $x \to_{\mathcal{N}} y$.

Therefore $\mathcal{C}^+(\mathcal{E}(\mathcal{N})) = \mathcal{C}^+(\mathcal{N})$. $\square$

---

## 3. Direction 2: From Event Structures to 1-Occurrence Nets ($\mathcal{E} \mapsto \mathcal{N}(\mathcal{E})$)

Let $\mathcal{E} = (E, \vdash)$ be any rooted event structure (so $\emptyset \vdash \emptyset$ and $\emptyset \in L(\mathcal{E})$). Writing $L_f(\mathcal{E}) = \{x \in L(\mathcal{E}) \mid x \text{ finite}\}$, we construct a 1-occurrence Petri net $\mathcal{N}(\mathcal{E}) = (S, E, F, I)$ without arcweights. (This directly generalizes `def{TtoN}` of `arXiv:0912.4023` by retaining *impure* clause places $y \Rightarrow (E \setminus x)$ where $x \subseteq y$.)

Let the place set $S = S_1 \sqcup S_2$ (chosen disjoint from $E$) be the disjoint union of:
1. **1-occurrence guard places:** $S_1 = \{g_e \mid e \in E\}$.
   For each $g_e \in S_1$, set $I(g_e) = 1$, $F(g_e, e) = 1$, and all other arcs incident to $g_e$ equal to $0$.
2. **Enabling/configuration places:**
   $$S_2 = \big\{s_{x, y} \;\big|\; x, y \subseteq E \text{ finite},\; x \subseteq y,\; y \neq \emptyset,\; \neg\big(\forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z\big)\big\}.$$
   For each $s = s_{x_0, y_0} \in S_2$, set:
   - $I(s) = |y_0| - 1$ (non-negative since $y_0 \neq \emptyset$);
   - $F(s, e) = 1$ if $e \in y_0$, and $0$ otherwise;
   - $F(e, s) = 1$ if $e \in E \setminus x_0$, and $0$ otherwise.

(Whenever $y_0 \setminus x_0 \neq \emptyset$, each $e \in y_0 \setminus x_0$ forms a self-loop with $F(s, e) = F(e, s) = 1$; this is permitted because $\mathcal{N}(\mathcal{E})$ is not required to be pure.)

Note that $F$ takes values in $\{0, 1\}$ and $I$ takes values in $\mathbb{N}$, so $\mathcal{N}(\mathcal{E})$ is a well-defined Petri net without arcweights. If $E$ is finite, then $|S_1| = |E|$ and $|S_2| \le 3^{|E|}$, so $\mathcal{N}(\mathcal{E})$ is finite.

For any place $s = s_{x_0, y_0} \in S_2$ and any finite sets $x, y \subseteq E$, the key quantity of $(\star)$ evaluates to:
$$g_s(x, y) := I(s) + x^\bullet(s) - {}^\bullet y(s) = (|y_0| - 1) + |x \setminus x_0| - |y \cap y_0|. \tag{$\dagger$}$$

**Key Claim.** For any $s = s_{x_0, y_0} \in S_2$ and any finite sets $x, y \subseteq E$ with $x \subseteq y$ and $\forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z$, we have $g_s(x, y) \ge 0$.

*Proof of Key Claim.*
- If $x \not\subseteq x_0$, then $|x \setminus x_0| \ge 1$ and $|y \cap y_0| \le |y_0|$, so $g_s(x, y) \ge (|y_0| - 1) + 1 - |y_0| = 0$.
- If $y_0 \not\subseteq y$, then $|y \cap y_0| \le |y_0| - 1$ and $|x \setminus x_0| \ge 0$, so $g_s(x, y) \ge (|y_0| - 1) + 0 - (|y_0| - 1) = 0$.
- The remaining case $x \subseteq x_0$ and $y_0 \subseteq y$ is impossible: for every $Z \subseteq y_0$, we have $Z \subseteq y$, so by hypothesis there exists $W \subseteq x \subseteq x_0$ with $W \vdash Z$, contradicting the defining condition of $s_{x_0, y_0} \in S_2$. $\square$

Now verify all three required properties of $\mathcal{N}(\mathcal{E})$:

1. **$\mathcal{N}(\mathcal{E})$ is a 1-occurrence net:** Let $X \in C(\mathcal{N}(\mathcal{E}))$ be any finite multiset over $E$ with $M_X \ge 0$. For every $e \in E$, $M_X(g_e) = 1 - X(e) \ge 0$, so $X(e) \le 1$. Hence $X$ is a finite set.
2. **$C(\mathcal{N}(\mathcal{E})) = L_f(\mathcal{E})$:**
   - Let $X \in C(\mathcal{N}(\mathcal{E}))$. By (1), $X$ is a finite subset of $E$. If $X \notin L(\mathcal{E})$, then $X \neq \emptyset$ (since $\mathcal{E}$ is rooted, $\emptyset \vdash \emptyset \implies \emptyset \in L(\mathcal{E})$) and $\neg(\forall Z \subseteq X.\, \exists W \subseteq X.\, W \vdash Z)$. Thus $s = s_{X, X} \in S_2$, and by $(\dagger)$,
     $$M_X(s) = g_s(X, X) = (|X| - 1) + |X \setminus X| - |X \cap X| = -1 < 0,$$
     contradicting $X \in C(\mathcal{N}(\mathcal{E}))$. Hence $X \in L_f(\mathcal{E})$.
   - Conversely, let $X \in L_f(\mathcal{E})$. For every $g_e \in S_1$, $M_X(g_e) = 1 - X(e) \ge 0$ since $X$ is a set. For every $s \in S_2$, since $X \in L(\mathcal{E})$ means $\forall Z \subseteq X.\, \exists W \subseteq X.\, W \vdash Z$, the Key Claim applied to $(x, y) = (X, X)$ yields $M_X(s) = g_s(X, X) \ge 0$. Hence $X \in C(\mathcal{N}(\mathcal{E}))$.
3. **$\to_{\mathcal{N}(\mathcal{E})} = \to_{\mathcal{E}} \cap (L_f(\mathcal{E}) \times L_f(\mathcal{E}))$:** Let $x, y \in C(\mathcal{N}(\mathcal{E})) = L_f(\mathcal{E})$. Both definitions require $x \subseteq y$, so assume $x \subseteq y$.
   - If $x \to_{\mathcal{E}} y$, then $\forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z$. For every $g_e \in S_1$, $I(g_e) + x^\bullet(g_e) - {}^\bullet y(g_e) = 1 - y(e) \ge 0$ (as $y$ is a set). For every $s \in S_2$, the Key Claim gives $g_s(x, y) \ge 0$. By $(\star)$, $x \to_{\mathcal{N}(\mathcal{E})} y$.
   - Conversely, if $x \not\to_{\mathcal{E}} y$, then $\neg(\forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z)$. Note that $y \neq \emptyset$ (otherwise $x = y = \emptyset$ and $\emptyset \vdash \emptyset$ holds). Hence $s = s_{x, y} \in S_2$, and by $(\dagger)$,
     $$g_s(x, y) = (|y| - 1) + |x \setminus x| - |y \cap y| = -1 < 0.$$
     By $(\star)$, $x \not\to_{\mathcal{N}(\mathcal{E})} y$.

Therefore $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{F}^+(\mathcal{C}^+(\mathcal{E}))$, and if $\mathcal{E}$ is finitary then $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{C}^+(\mathcal{E})$. $\square$

---

## 4. Characterization of Upgraded Configuration Structures (A1)–(A3)

- **Necessity:** For any 1-occurrence net $\mathcal{N}$, (A1) holds since $I \ge 0$ and ${}^\bullet 0 = 0 \le M_x$; (A2) holds since $x \to_{\mathcal{N}} y$ and $x \subseteq z \subseteq y$ give ${}^\bullet z \le {}^\bullet y \le I + x^\bullet \le I + z^\bullet$; (A3) holds since $x \subseteq x' \subseteq y' \subseteq y$ gives ${}^\bullet y' \le {}^\bullet y \le I + x^\bullet \le I + (x')^\bullet$.
- **Sufficiency:** Given $(E, C, \to)$ with $C$ consisting of finite subsets of $E$ satisfying (A1)–(A3), define $\mathcal{E} = (E, \vdash)$ by $W \vdash Z \iff (W \text{ finite and } \exists y \in C.\, W \subseteq y \land Z \subseteq y \land W \to y)$.
  - By (A1), $\emptyset \in C$ and $\emptyset \to \emptyset$, so $\emptyset \vdash \emptyset$ (rooted).
  - If $X \in C$, then $X$ is finite and $X \to X$ (by (A1)), so for every $Y \subseteq X$ we have $X \vdash Y$; hence $X \in L_f(\mathcal{E})$.
  - If $X \in L(\mathcal{E})$, taking $Y = X$ yields finite $W \subseteq X$ with $W \vdash X$, so $X$ is finite and there exists $y \in C$ with $W \subseteq X \subseteq y$ and $W \to y$. By (A2), $X \in C$. Thus $L(\mathcal{E}) = L_f(\mathcal{E}) = C$.
  - For $x, y \in C$: if $x \to y$, then for all $Z \subseteq y$, $x \vdash Z$, so $x \to_{\mathcal{E}} y$. Conversely, if $x \to_{\mathcal{E}} y$, taking $Z = y$ yields $W \subseteq x$ with $W \vdash y$, i.e., there exists $y' \in C$ with $W \subseteq y \subseteq y'$ and $W \to y'$. Since $W \subseteq x \subseteq y \subseteq y'$, (A3) yields $x \to y$.
  - Applying Section 3 to $\mathcal{E}$ yields a 1-occurrence net $\mathcal{N}(\mathcal{E})$ without arcweights with $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{C}^+(\mathcal{E}) = (E, C, \to)$. $\square$

---

## 5. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/vanglabbeek-plotkin-0912.4023-trans-equiv/verify.py
```
This pure-stdlib, zero-float, zero-div/floordiv/mod/pow/shift/bitop, AST-self-audited script verifies Directions 1 and 2, closure axioms (A1)–(A3), absence of arcweights, 1-occurrence over $\{0, 1, 2\}^E$, and round-trips $\mathcal{N} \mapsto \mathcal{E}(\mathcal{N}) \mapsto \mathcal{N}(\mathcal{E}(\mathcal{N}))$ and $\mathcal{E} \mapsto \mathcal{N}(\mathcal{E}) \mapsto \mathcal{E}(\mathcal{N}(\mathcal{E}))$ over all rooted event structures on $|E| = 1$, empty structures, 8 hand-crafted impure 1-occurrence nets (incl. self-loops and arcweights $> 1$), 3 hand-crafted tricky impure event structures, 200 LCG-sampled impure 1-occurrence nets, and 270 LCG-sampled rooted event structures.
