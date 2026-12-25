# Proof of the Conjecture on $\mathrm{IZF}_R^-$ in Moczydłowski (2008)

**Theorem.** Assuming $\mathrm{IZF}_R^-$ is consistent ($\mathrm{Con}(\mathrm{IZF}_R^-)$), there exist a natural number $n$, a closed term $t$ of $\mathrm{IZF}_R^-$, and a formula $\phi(x)$ of $\mathrm{IZF}_R^-$ (with one free variable $x$) such that:
1. $\mathrm{IZF}_R^- \vdash \phi(t) \land t = \overline{n}$ (and moreover $\mathrm{IZF}_R^- \vdash \exists x \in \omega.\ \phi(x)$, witnessed by $t$);
2. $\mathrm{IZF}_R^- \nvdash \phi(\overline{n})$.

Specifically, take $n = 0$ (so $\overline{n} = \emptyset$), $t \equiv \bigcup\emptyset$, and
$$\phi(x) \;\equiv\; \forall z.\ x \in z \to (\bigcup\emptyset) \in z.$$

*(Remark: The consistency hypothesis $\mathrm{Con}(\mathrm{IZF}_R^-)$ is necessary, since an inconsistent theory proves every formula including $\phi(\overline{n})$. Our independence proof is completely constructive: it builds an inner model $M$ inside extensional $\mathrm{IZF}_R$ without Excluded Middle, Collection, or Choice, and invokes Moczydłowski's own interpretability result, Lemma 8.13 (VoR p. 27), in *LMCS* **4**(2:1):1–29, 2008.)*

---

## 1. Proof of (1): $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \land (\bigcup\emptyset = \emptyset)$

All derivations use the IFOL natural-deduction rules of Section 2 and the axioms of $\mathrm{IZF}_R^-$ of Section 3 (`EMPTY`, `UNION`, `INF`), with zero uses of the Leibniz schema `L`:

1. **Proof of $\bigcup\emptyset = \emptyset$** (i.e., $\forall c.\ (c \in \bigcup\emptyset \to c \in \emptyset) \land (c \in \emptyset \to c \in \bigcup\emptyset)$):
   Fix an arbitrary variable $c$.
   - ($\to$) Assume $c \in \bigcup\emptyset$. By `UNION` instantiated at $a := \emptyset, c := c$, we obtain $\exists b \in \emptyset.\ c \in b$ (i.e., $\exists b.\ b \in \emptyset \land c \in b$). By $\exists$-elim with fresh $b$, assume $b \in \emptyset \land c \in b$, project $b \in \emptyset$, apply `EMPTY` instantiated at $c := b$ to get $\bot$, and apply $\bot$-elim to deduce $c \in \emptyset$.
   - ($\leftarrow$) Assume $c \in \emptyset$. By `EMPTY` instantiated at $c := c$, we get $\bot$, and by $\bot$-elim we deduce $c \in \bigcup\emptyset$.
   Apply $\land$-intro and $\forall$-intro on $c$.
2. **Proof of $\phi(\bigcup\emptyset)$** (i.e., $\forall z.\ (\bigcup\emptyset) \in z \to (\bigcup\emptyset) \in z$):
   Immediate by $\forall$-intro on $z$ and $\to$-intro assuming $(\bigcup\emptyset) \in z$.
3. **Conjunction:** By $\land$-intro, $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \land (\bigcup\emptyset = \emptyset)$.
4. **Bonus (NEP premise):** By `INF` instantiated at $c := \bigcup\emptyset$, $(\bigcup\emptyset) \in \omega \leftrightarrow (\bigcup\emptyset = \emptyset \lor \exists b \in \omega.\ \bigcup\emptyset = S(b))$. From $\bigcup\emptyset = \emptyset$, $\lor$-intro and $\to$-elim give $(\bigcup\emptyset) \in \omega$. Pairing with $\phi(\bigcup\emptyset)$ and applying $\exists$-intro at $t = \bigcup\emptyset$ yields $\mathrm{IZF}_R^- \vdash \exists x \in \omega.\ \phi(x)$.

*(All four proof trees are formally represented and type-checked in `verify.py` against the exact IFOL rules of Section 2.)*

---

## 2. The Inner Model $M$ in Extensional $\mathrm{IZF}_R$

We work in extensional $\mathrm{IZF}_R$ (Section 3, including the full Leibniz schema `L` and $\in$-induction `IND`, using intuitionistic logic only). Write:
- $0 \equiv \emptyset$, $1 \equiv S(0) = \bigcup\{0, \{0, 0\}\}$ (so $\forall c.\ c \in 1 \leftrightarrow c = 0$, hence $\emptyset \in 1$ and $1 \neq 0$ by `EMPTY`), and $2 \equiv \{0, 1\}$.
- $(a, b) \equiv \{\{a\}, \{a, b\}\}$ for Kuratowski pairing.

**Lemma 1 (Constructive pairing injectivity).** $\mathrm{IZF}_R \vdash \forall a, b, c, d.\ (a, b) = (c, d) \leftrightarrow (a = c \land b = d)$.

*Proof.* ($\leftarrow$) is immediate by `L`. For ($\to$), assume $\{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$.
- Since $\{a\} \in \{\{c\}, \{c, d\}\}$, by `PAIR`, $\{a\} = \{c\}$ or $\{a\} = \{c, d\}$. In the first case $a \in \{c\}$ gives $a = c$; in the second case $c \in \{a\}$ gives $c = a$. So $a = c$.
- Now $\{\{a\}, \{a, b\}\} = \{\{a\}, \{a, d\}\}$, so $\{a, b\} = \{a\}$ or $\{a, b\} = \{a, d\}$.
  - If $\{a, b\} = \{a\}$, then $b \in \{a\}$ gives $b = a$; also $\{a, d\} \in \{\{a\}, \{a, b\}\} = \{\{a\}\}$ gives $\{a, d\} = \{a\}$, so $d \in \{a\}$ gives $d = a$, hence $b = d$.
  - If $\{a, b\} = \{a, d\}$, then $b \in \{a, d\}$ gives $b = a \lor b = d$. If $b = d$ we are done; if $b = a$, then $\{a, d\} = \{a, a\} = \{a\}$, so $d \in \{a\}$ gives $d = a = b$. $\square$

### 2.1. Hereditarily $2$-tagged sets

Define the formulas in $\mathrm{IZF}_R$:
$$\begin{aligned}
\mathrm{Closed}(s) &\;\equiv\; \forall x \in s.\ \forall b, X.\ x = (b, X) \to X \subseteq s, \\
\mathrm{MClosed}(s) &\;\equiv\; \forall x \in s.\ \exists b \in 2.\ \exists X.\ x = (b, X) \land X \subseteq s, \\
\mathrm{isMTC}(u, t) &\;\equiv\; u \in t \land \mathrm{MClosed}(t) \land \forall s.\ (u \in s \land \mathrm{Closed}(s)) \to t \subseteq s, \\
\mathrm{isM}(u) &\;\equiv\; \exists t.\ \mathrm{isMTC}(u, t).
\end{aligned}$$
Write $\forall x \in M.\ \psi$ for $\forall x.\ \mathrm{isM}(x) \to \psi$, and $\exists x \in M.\ \psi$ for $\exists x.\ \mathrm{isM}(x) \land \psi$.

**Lemma 2 (Closure properties of $M$).** $\mathrm{IZF}_R$ proves:
1. *(Uniqueness of $\mathrm{MTC}$)* $\mathrm{isMTC}(u, t_1) \land \mathrm{isMTC}(u, t_2) \to t_1 = t_2$.
2. *(Downward closure)* $\mathrm{isM}((b, X)) \to \forall v \in X.\ \mathrm{isM}(v)$.
3. *(Introduction)* $b \in 2 \land (\forall v \in X.\ \mathrm{isM}(v)) \to \mathrm{isM}((b, X))$.
4. *(Decomposition)* $\mathrm{isM}(u) \to \exists b \in 2.\ \exists X.\ u = (b, X) \land \forall v \in X.\ \mathrm{isM}(v)$.

*Proof.*
1. By Lemma 1, $\mathrm{MClosed}(t_2) \to \mathrm{Closed}(t_2)$. By minimality of $t_1$ applied to $s = t_2$, $t_1 \subseteq t_2$; symmetrically $t_2 \subseteq t_1$.
2. Let $t$ witness $\mathrm{isMTC}((b, X), t)$. Then $(b, X) \in t$ and $\mathrm{MClosed}(t)$ yield (with Lemma 1) $X \subseteq t$. For any $v \in X$, we have $v \in t$; set $t_v \equiv S_{\forall s.\ (v \in s \land \mathrm{Closed}(s)) \to y \in s}(t)$ (by `SEP`). Clearly $v \in t_v$ and minimality holds by definition. For $\mathrm{MClosed}(t_v)$, take $x \in t_v \subseteq t$: $\mathrm{MClosed}(t)$ gives $b' \in 2, X'$ with $x = (b', X')$ and $X' \subseteq t$. For any $w \in X'$ and any $s$ with $v \in s \land \mathrm{Closed}(s)$, we have $x \in s$ (since $x \in t_v$), hence $w \in s$ (by $\mathrm{Closed}(s)$); thus $w \in t_v$, so $X' \subseteq t_v$. Therefore $\mathrm{isMTC}(v, t_v)$, so $\mathrm{isM}(v)$.
3. Assume $b \in 2$ and $\forall v \in X.\ \mathrm{isM}(v)$. By (1), $\forall v \in X.\ \exists! t_v.\ \mathrm{isMTC}(v, t_v)$. By `REPL`, let $F = R_{\mathrm{isMTC}(v, t_v)}(X)$, and let $t = \{(b, X)\} \cup \bigcup F$. Then $(b, X) \in t$. To check $\mathrm{MClosed}(t)$: for $x = (b, X)$, $b \in 2$ and each $v \in X$ satisfies $v \in t_v \in F$ so $X \subseteq t$; for $x \in t_v \in F$, $\mathrm{MClosed}(t_v)$ gives $b' \in 2, X'$ with $x = (b', X')$ and $X' \subseteq t_v \subseteq t$. For minimality, suppose $(b, X) \in s$ and $\mathrm{Closed}(s)$: then $X \subseteq s$, so for each $v \in X$, $v \in s \land \mathrm{Closed}(s)$ gives $t_v \subseteq s$, hence $t \subseteq s$. Thus $\mathrm{isMTC}((b, X), t)$, so $\mathrm{isM}((b, X))$.
4. Immediate from $u \in t$, $\mathrm{MClosed}(t)$, and (2). $\square$

### 2.2. Interpreted membership, equality, and equivalence classes

Define the interpreted membership and equality relations:
$$\begin{aligned}
u \in_M v &\;\equiv\; \exists b \in 2.\ \exists X.\ v = (b, X) \land u \in X, \\
u =_M v &\;\equiv\; \forall z \in M.\ (z \in_M u \leftrightarrow z \in_M v).
\end{aligned}$$
By Lemma 1 and Lemma 2(4), for all $u = (b_1, X_1), v = (b_2, X_2) \in M$:
$$u =_M v \;\iff\; \forall z \in M.\ (z \in X_1 \leftrightarrow z \in X_2) \;\iff\; X_1 = X_2$$
(since $X_1, X_2 \subseteq M$). For any $u = (b, X) \in M$, define its exact $=_M$-equivalence class
$$\mathrm{eqC}(u) \;\equiv\; \{(0, X), (1, X)\}.$$
(Formally, for $u \in M$, $X$ is unique by Lemma 1, and $\mathrm{eqC}(u)$ is formed by `PAIR`.) By Lemma 2(3), $\mathrm{eqC}(u) \subseteq M$, and for all $z \in M$,
$$z \in \mathrm{eqC}(u) \;\iff\; z =_M u.$$

---

## 3. Simultaneous Translation of Terms and Formulas

For every $\mathrm{IZF}_R^-$ term $t(\vec{a})$ we define a formula $\Gamma_t(\vec{a}, y)$ of $\mathrm{IZF}_R$ representing its functional graph on $M$, and for every $\mathrm{IZF}_R^-$ formula $\phi(\vec{a})$ we define a formula $\phi^M(\vec{a})$ of $\mathrm{IZF}_R$, by simultaneous structural induction:

- **Formulas:**
  - $(t_1 \in t_2)^M \equiv \exists y_1, y_2.\ \Gamma_{t_1}(\vec{a}, y_1) \land \Gamma_{t_2}(\vec{a}, y_2) \land y_1 \in_M y_2$.
  - $\bot^M \equiv \bot$; $(\psi_1 \circ \psi_2)^M \equiv \psi_1^M \circ \psi_2^M$ for $\circ \in \{\land, \lor, \to\}$.
  - $(\forall x.\ \psi)^M \equiv \forall x \in M.\ \psi^M$; $(\exists x.\ \psi)^M \equiv \exists x \in M.\ \psi^M$.
  (By induction, $(t_1 = t_2)^M \iff \exists y_1, y_2.\ \Gamma_{t_1}(\vec{a}, y_1) \land \Gamma_{t_2}(\vec{a}, y_2) \land y_1 =_M y_2$.)

- **Terms:**
  1. **Variable $a$:** $\Gamma_a(\vec{a}, y) \equiv (y = a)$.
  2. **$\emptyset$:** $\Gamma_\emptyset(y) \equiv (y = (0, \emptyset))$.
  3. **$\{t_1, t_2\}$:** $\Gamma_{\{t_1, t_2\}}(\vec{a}, y) \equiv \exists y_1, y_2.\ \Gamma_{t_1}(\vec{a}, y_1) \land \Gamma_{t_2}(\vec{a}, y_2) \land y = (0, \mathrm{eqC}(y_1) \cup \mathrm{eqC}(y_2))$.
  4. **$\bigcup t_1$:** Let $\mathrm{snd}_M(w, Z) \equiv \exists i \in 2.\ w = (i, Z)$. Define
     $$\Gamma_{\bigcup t_1}(\vec{a}, y) \equiv \exists b \in 2, X.\ \Gamma_{t_1}(\vec{a}, (b, X)) \land y = (1, \bigcup R_{\mathrm{snd}_M}(X)).$$
     **Crucially, the root tag is always $1$** (no case split, no Excluded Middle!). In particular, for $t_1 \equiv \emptyset$, $X = \emptyset$, so $R_{\mathrm{snd}_M}(\emptyset) = \emptyset$, and $\Gamma_{\bigcup\emptyset}(y) \iff y = (1, \emptyset)$.
  5. **$P(t_1)$:** Let $\mathrm{tag}_2(Y, E) \equiv (E = \{(0, Y), (1, Y)\})$. Define
     $$\Gamma_{P(t_1)}(\vec{a}, y) \equiv \exists b \in 2, X.\ \Gamma_{t_1}(\vec{a}, (b, X)) \land y = (0, \bigcup R_{\mathrm{tag}_2}(P(X))).$$
  6. **$S_{\psi(x, \vec{f})}(t_1, \vec{u})$:**
     $$\Gamma_{S_\psi(t_1, \vec{u})}(\vec{a}, y) \equiv \exists b \in 2, X, \vec{f}.\ \Gamma_{t_1}(\vec{a}, (b, X)) \land \bigwedge_j \Gamma_{u_j}(\vec{a}, f_j) \land y = (0, S_{\psi^M(x, \vec{f})}(X, \vec{f})).$$
  7. **$R_{\psi(x, w, \vec{f})}(t_1, \vec{u})$:** Define
     $$\theta_\psi(x, C, \vec{f}) \;\equiv\; (\exists! w \in M.\ \psi^M(x, w, \vec{f}))_M \land \forall c.\ c \in C \leftrightarrow (\mathrm{isM}(c) \land \psi^M(x, c, \vec{f})),$$
     where $(\exists! w \in M.\ \alpha(w))_M \equiv \exists w \in M.\ \alpha(w) \land \forall w' \in M.\ \alpha(w') \to w' =_M w$ (using $=_M$, matching the translation of $\exists!$ in $\mathrm{IZF}_R^-$). Define
     $$\Gamma_{R_\psi(t_1, \vec{u})}(\vec{a}, y) \equiv \exists b \in 2, X, \vec{f}.\ \Gamma_{t_1}(\vec{a}, (b, X)) \land \bigwedge_j \Gamma_{u_j}(\vec{a}, f_j) \land y = (0, \bigcup R_{\theta_\psi}(X, \vec{f})).$$
  8. **$\omega$:** Define $\mathrm{Step}(Z) \equiv Z \cup \{(0, Z), (1, Z)\}$. For $n \in \omega$, define
     $$\mathrm{Approx}(n, g) \;\equiv\; \mathrm{Func}(g, S(n)) \land g(0) = \emptyset \land \forall k \in n.\ g(S(k)) = \mathrm{Step}(g(k)),$$
     and $\eta(n, Z) \equiv \exists g.\ \mathrm{Approx}(n, g) \land g(n) = Z$. Set
     $$\Gamma_\omega(y) \;\equiv\; y = (0, \bigcup R_{\mathrm{tag}_2}(R_\eta(\omega))).$$
     *(In $\mathrm{IZF}_R$, $\mathrm{Func}(g, D)$ asserts that $g$ is a set of Kuratowski pairs $(k, v)$ with $k \in D$ such that $\forall k \in D.\ \exists! v.\ (k, v) \in g$; note $\mathrm{IZF}_R$ proves $\forall a.\ a \notin a$ by `IND`, so $S(m) \notin S(m)$, and proves $\forall n \in \omega.\ \exists! g.\ \mathrm{Approx}(n, g)$ by `IND` and `INF`: uniqueness/agreement on $S(n_1) \cap S(n_2)$ follows by `IND` + `INF`, and existence at $n = 0$ is $\{(0, \emptyset)\}$ while at $n = S(m)$ we take $g_m \cup \{(S(m), \mathrm{Step}(g_m(m)))\}$. By `IND` + `INF`, $\forall n \in \omega.\ \forall Z.\ \eta(n, Z) \to Z \subseteq M$.)*

*(Note on syntactic variables: fresh bound variables $b, X, \vec{f}, y_i, g, C$ are chosen disjoint from $\vec{a}$ and free variables of subformulas. By standard structural induction, substitution satisfies $\Gamma_t(\vec{a}, y)[a_i := v] \leftrightarrow \Gamma_{t[a_i := u]}(\vec{a}', y)$ and $\phi^M[a_i := v] \leftrightarrow (\phi[a_i := u])^M$ whenever $\Gamma_u(\vec{a}', v)$ holds and all parameters are in $M$.)*

**Lemma 3 (Functionality and closure in $M$).** For every term $t(\vec{a})$ of $\mathrm{IZF}_R^-$,
$$\mathrm{IZF}_R \vdash \forall \vec{a} \in M.\ \exists! y.\ \mathrm{isM}(y) \land \Gamma_t(\vec{a}, y).$$

*Proof.* By simultaneous structural induction on $t$, using Lemma 1, Lemma 2(3–4), and `L` in $\mathrm{IZF}_R$:
- Variables: $y = a \in M$.
- $\emptyset$: $y = (0, \emptyset) \in M$ (since $0 \in 2$ and $\forall v \in \emptyset.\ \mathrm{isM}(v)$ holds vacuously).
- $\{t_1, t_2\}$: given unique $y_1, y_2 \in M$, $\mathrm{eqC}(y_1) \cup \mathrm{eqC}(y_2) \subseteq M$, so $(0, \mathrm{eqC}(y_1) \cup \mathrm{eqC}(y_2)) \in M$ by Lemma 2(3).
- $\bigcup t_1$: given unique $(b, X) \in M$, for each $w \in X$, Lemma 2(4) gives a unique $Z$ with $\mathrm{snd}_M(w, Z)$ and $Z \subseteq M$. Thus $R_{\mathrm{snd}_M}(X)$ is a set of subsets of $M$, so $\bigcup R_{\mathrm{snd}_M}(X) \subseteq M$. Since $1 \in 2$, Lemma 2(3) gives $(1, \bigcup R_{\mathrm{snd}_M}(X)) \in M$.
- $P(t_1)$: given unique $(b, X) \in M$, every $Y \in P(X)$ satisfies $Y \subseteq X \subseteq M$, so $\{(0, Y), (1, Y)\} \subseteq M$ by Lemma 2(3). Hence $\bigcup R_{\mathrm{tag}_2}(P(X)) \subseteq M$, and $(0, \cdot) \in M$.
- $S_\psi(t_1, \vec{u})$: $S_{\psi^M}(X, \vec{f}) \subseteq X \subseteq M$, so $(0, \cdot) \in M$.
- $R_\psi(t_1, \vec{u})$: every $C \in R_{\theta_\psi}(X, \vec{f})$ satisfies $C \subseteq M$ by definition of $\theta_\psi$, so $\bigcup R_{\theta_\psi}(X, \vec{f}) \subseteq M$, and $(0, \cdot) \in M$.
- $\omega$: every $Z \in R_\eta(\omega)$ satisfies $Z \subseteq M$ (noted above), so $\bigcup R_{\mathrm{tag}_2}(R_\eta(\omega)) \subseteq M$, and $(0, \cdot) \in M$.
Uniqueness in every case follows directly from uniqueness of the IH outputs and `L` in $\mathrm{IZF}_R$. $\square$

---

## 4. Soundness of $\mathrm{IZF}_R^-$ in $M$

**Theorem 4 (Soundness).** For every formula $\psi(\vec{a})$ of $\mathrm{IZF}_R^-$ and finite context $\Gamma$ (with free variables among $\vec{a}$), if $\Gamma \vdash_{\mathrm{IZF}_R^-} \psi$ then
$$\mathrm{IZF}_R \vdash \forall \vec{a} \in M.\ \left(\bigwedge_{\chi \in \Gamma} \chi^M\right) \to \psi^M.$$

*Proof.* First verify the translation of all 8 axiom schemas of $\mathrm{IZF}_R^-$ (`EMPTY`, `PAIR`, `INF`, `SEP`, `UNION`, `POWER`, `REPL`, `IND`) for all parameters in $M$:

- **`EMPTY`:** For $c \in M$, $c \in_M (0, \emptyset) \leftrightarrow c \in \emptyset \leftrightarrow \bot$.
- **`PAIR`:** For $u, v, c \in M$, $c \in_M (0, \mathrm{eqC}(u) \cup \mathrm{eqC}(v)) \leftrightarrow c \in \mathrm{eqC}(u) \lor c \in \mathrm{eqC}(v) \leftrightarrow c =_M u \lor c =_M v$.
- **`UNION`:** For $u = (b, X) \in M$ and $c \in M$:
  $c \in_M (1, \bigcup R_{\mathrm{snd}_M}(X)) \leftrightarrow \exists Z.\ (\exists w \in X.\ \mathrm{snd}_M(w, Z)) \land c \in Z \leftrightarrow \exists w \in M.\ w \in_M u \land c \in_M w$.
- **`POWER`:** For $u = (b, X) \in M$ and $c = (j, Y) \in M$ (with $j \in 2, Y \subseteq M$):
  $c \in_M (0, \bigcup R_{\mathrm{tag}_2}(P(X))) \leftrightarrow Y \in P(X) \leftrightarrow Y \subseteq X \leftrightarrow \forall r \in M.\ r \in_M c \to r \in_M u$.
- **`SEP`$_ψ$:** For $u = (b, X) \in M$, $\vec{f} \in M$, and $c \in M$:
  $c \in_M (0, S_{\psi^M}(X, \vec{f})) \leftrightarrow c \in X \land \psi^M(c, \vec{f}) \leftrightarrow c \in_M u \land \psi^M(c, \vec{f})$.
- **`REPL`$_ψ$:** For $u = (b, X) \in M$, $\vec{f} \in M$, and $c \in M$:
  We must show $c \in \bigcup R_{\theta_\psi}(X, \vec{f}) \leftrightarrow (\forall x \in X.\ (\exists! w \in M.\ \psi^M(x, w, \vec{f}))_M) \land (\exists x \in X.\ \psi^M(x, c, \vec{f}))$.
  - ($\to$) By `REPL` in $\mathrm{IZF}_R$, $\forall x \in X.\ \exists! C.\ \theta_\psi(x, C, \vec{f})$ (which directly implies $\forall x \in X.\ (\exists! w \in M.\ \psi^M(x, w, \vec{f}))_M$), and $\exists x \in X, C.\ \theta_\psi(x, C, \vec{f}) \land c \in C$ (which implies $\exists x \in X.\ \psi^M(x, c, \vec{f})$).
  - ($\leftarrow$) Assume $\forall x \in X.\ (\exists! w \in M.\ \psi^M(x, w, \vec{f}))_M$ and $\exists x_0 \in X.\ \psi^M(x_0, c, \vec{f})$. For each $x \in X$, take $w = (j, Y) \in M$ witnessing $(\exists! w \in M.\ \psi^M(x, w, \vec{f}))_M$. Any $z \in M$ satisfying $\psi^M(x, z, \vec{f})$ satisfies $z =_M w$, hence $z \in \{(0, Y), (1, Y)\}$. Therefore $C \equiv S_{\psi^M(x, z, \vec{f})}(\{(0, Y), (1, Y)\})$ (by `SEP`) satisfies $\forall z.\ z \in C \leftrightarrow (\mathrm{isM}(z) \land \psi^M(x, z, \vec{f}))$, hence $\theta_\psi(x, C, \vec{f})$. Uniqueness of $C$ is immediate by extensionality (`L` in $\mathrm{IZF}_R$). So $\forall x \in X.\ \exists! C.\ \theta_\psi(x, C, \vec{f})$. Applying this to $x_0$ yields $C_0$ with $\theta_\psi(x_0, C_0, \vec{f})$ and $c \in C_0$ (since $c \in M$ and $\psi^M(x_0, c, \vec{f})$), so $c \in \bigcup R_{\theta_\psi}(X, \vec{f})$.
- **`INF`:** First compute $S^M(w)$ for any $w = (i, Z) \in M$ (recall $S(t) \equiv \bigcup\{t, \{t, t\}\}$):
  - $\{w, w\}^M = (0, \mathrm{eqC}(w))$,
  - $\{w, \{w, w\}^M\}^M = (0, \mathrm{eqC}(w) \cup \mathrm{eqC}((0, \mathrm{eqC}(w))))$,
  - $S^M(w) = \bigcup^M(\{w, \{w, w\}^M\}^M) = (1, Z \cup \mathrm{eqC}(w)) = (1, Z \cup \{(0, Z), (1, Z)\}) = (1, \mathrm{Step}(Z))$.
  Thus for any $c = (j, Y) \in M$:
  - $c \in_M \omega^M \leftrightarrow \exists n \in \omega.\ \eta(n, Y)$,
  - $c =_M \emptyset^M \leftrightarrow Y = \emptyset$,
  - $\exists w \in_M \omega^M.\ c =_M S^M(w) \leftrightarrow \exists m \in \omega, Z.\ \eta(m, Z) \land Y = \mathrm{Step}(Z)$.
  Now:
  - If $\eta(n, Y)$ with $n \in \omega$, by `INF` in $\mathrm{IZF}_R$, either $n = 0$ (giving $Y = \emptyset$) or $n = S(m)$ with $m \in \omega$ (restricting the witnessing $g$ to $S(m)$ gives $\eta(m, g(m))$ and $Y = g(S(m)) = \mathrm{Step}(g(m))$).
  - Conversely, $Y = \emptyset \Rightarrow \eta(0, Y)$; and if $\eta(m, Z)$ (witnessed by $g_m$) with $m \in \omega$ and $Y = \mathrm{Step}(Z)$, then $g_m \cup \{(S(m), \mathrm{Step}(Z))\}$ witnesses $\mathrm{Approx}(S(m), \cdot)$, giving $\eta(S(m), Y)$ with $S(m) \in \omega$.
  Hence `INF`$^M$ holds!
- **`IND`$_ψ$:** Fix $\vec{f} \in M$ and assume $\forall a \in M.\ (\forall b \in M.\ b \in_M a \to \psi^M(b, \vec{f})) \to \psi^M(a, \vec{f})$. Define
  $$\Theta(x) \;\equiv\; (\mathrm{isM}(x) \to \psi^M(x, \vec{f})) \land (\forall v \in x.\ \mathrm{isM}(v) \to \psi^M(v, \vec{f})) \land (\forall w \in x.\ \forall v \in w.\ \mathrm{isM}(v) \to \psi^M(v, \vec{f})).$$
  We prove $\forall x.\ \Theta(x)$ by `IND` in $\mathrm{IZF}_R$. Assume $\forall y \in x.\ \Theta(y)$:
  1. Third conjunct: for $w \in x$ and $v \in w$, apply the second conjunct of $\Theta(w)$.
  2. Second conjunct: for $v \in x$, apply the first conjunct of $\Theta(v)$.
  3. First conjunct: assume $\mathrm{isM}(x)$, so by Lemma 2(4), $x = (b, X) = \{\{b\}, \{b, X\}\}$ with $b \in 2$ and $\forall v \in X.\ \mathrm{isM}(v)$. For any $v \in M$ with $v \in_M x$, Lemma 1 gives $v \in X$. Since $\{b, X\} \in x$ and $X \in \{b, X\}$ and $v \in X$, applying the third conjunct of $\Theta(\{b, X\})$ to $w = X$ and $v \in X$ gives $\mathrm{isM}(v) \to \psi^M(v, \vec{f})$, hence $\psi^M(v, \vec{f})$. Thus $\forall v \in M.\ v \in_M x \to \psi^M(v, \vec{f})$, so the `IND`$_ψ^M$ hypothesis yields $\psi^M(x, \vec{f})$.
  Therefore $\forall x.\ \Theta(x)$, and its first conjunct gives $\forall a \in M.\ \psi^M(a, \vec{f})$.

Finally, induction on IFOL natural-deduction derivations is routine, using Lemma 3 and the substitution lemma for the `∀`-elim and `∃`-intro rules (note $\mathrm{isM}(\emptyset^M)$ ensures $M$ is inhabited, though `∀`-intro and `∃`-elim only need $\mathrm{isM}(a)$ added to/discharged from the context). $\square$

---

## 5. Proof of (2): $\mathrm{Con}(\mathrm{IZF}_R^-) \implies \mathrm{IZF}_R^- \nvdash \phi(\emptyset)$

In $\mathrm{IZF}_R$, recall $\Gamma_\emptyset(y) \iff y = (0, \emptyset)$ and $\Gamma_{\bigcup\emptyset}(y) \iff y = (1, \emptyset)$. Thus:
$$(\phi(\emptyset))^M \;\leftrightarrow\; \forall z \in M.\ (0, \emptyset) \in_M z \to (1, \emptyset) \in_M z.$$
Set $z_0 \equiv (0, \{(0, \emptyset)\})$. Since $(0, \emptyset) \in M$ (Lemma 2(3)) and $0 \in 2$, Lemma 2(3) gives $\mathrm{isM}(z_0)$. Moreover:
- $(0, \emptyset) \in_M z_0$ holds because $(0, \emptyset) \in \{(0, \emptyset)\}$.
- If $(1, \emptyset) \in_M z_0$, then $(1, \emptyset) \in \{(0, \emptyset)\}$, so $(1, \emptyset) = (0, \emptyset)$ by `PAIR`, so $1 = 0$ by Lemma 1, so $\emptyset \in 0 = \emptyset$ (since $\emptyset \in 1$), contradicting `EMPTY`.

Hence $\mathrm{IZF}_R \vdash \neg(\phi(\emptyset))^M$.

Now suppose for contradiction that $\mathrm{IZF}_R^- \vdash \phi(\emptyset)$. By Theorem 4, $\mathrm{IZF}_R \vdash (\phi(\emptyset))^M$, hence $\mathrm{IZF}_R \vdash \bot$. By Lemma 8.13 (VoR p. 27) of Moczydłowski (*LMCS* **4**(2:1):1–29, 2008, `doi:10.2168/LMCS-4(2:1)2008`, `https://lmcs.episciences.org/1235/pdf`, `CC-BY-ND 2.0`: $\mathrm{IZF}_R \vdash \psi \iff \mathrm{IZF}_R^- \vdash \psi^T$, with $\bot^T \equiv \bot$), this yields $\mathrm{IZF}_R^- \vdash \bot$, contradicting $\mathrm{Con}(\mathrm{IZF}_R^-)$.

Therefore $\mathrm{IZF}_R^- \nvdash \phi(\emptyset)$, completing the proof of (1) and (2). $\blacksquare$

---

## 6. Non-Claims & Scope Notes

- **Terms in $\phi$:** Our witness $\phi(x) \equiv \forall z.\ x \in z \to (\bigcup\emptyset) \in z$ contains the closed term $\bigcup\emptyset$. This is strictly permitted in $\mathrm{IZF}_R^-$ (Section 3, VoR p. 4; Section 7, VoR p. 22, where "term-free" is omitted, unlike Section 1, VoR p. 1, and Section 8, Corollary 8.15, VoR p. 27, which specify "term-free" for SEP). For the specific choice $(t, \overline{n}) = (\bigcup\emptyset, \emptyset)$ in **classical** models $\mathcal{M} \models \mathrm{IZF}_R^- + \mathrm{LEM}$, swapping $\emptyset^{\mathcal{M}'} := (\bigcup\emptyset)^{\mathcal{M}}$ and setting $\bigcup^{\mathcal{M}'}(a) := \emptyset^{\mathcal{M}}$ whenever $a =_{\mathcal{M}} \emptyset^{\mathcal{M}}$ (leaving all other constructors and $\in$ unchanged, and realizing $S_\psi^{\mathcal{M}'} := S_{\psi^*}^{\mathcal{M}}$, $R_\psi^{\mathcal{M}'} := R_{\psi^*}^{\mathcal{M}}$ via the classical finite guarded case-split translation $\psi \mapsto \psi^*$ splitting on $u = \emptyset \lor u \neq \emptyset$) yields a classical model $\mathcal{M}' \models \mathrm{IZF}_R^- + \mathrm{LEM}$ with $(\bigcup\emptyset)^{\mathcal{M}'} = \emptyset^{\mathcal{M}}$; thus $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \implies \mathrm{IZF}_R^- + \mathrm{LEM} \vdash \phi(\emptyset)$ for every term-free $\phi$ (no classical countermodel refutes $\phi(\emptyset)$). Because classical Tarski models are not complete for intuitionistic $\mathrm{IZF}_R^-$ (without $\mathrm{LEM}$), we do **not** claim to resolve whether a term-free $\phi$ exists in intuitionistic $\mathrm{IZF}_R^-$.
- **Other theories:** We do not address the informal remark in Section 7 (VoR p. 22) ("only version which holds in non-extensional set theories" in general).
- **Role of `verify.py`:** `verify.py` mechanically checks (a) the exact IFOL natural-deduction proof trees for $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \land (\bigcup\emptyset = \emptyset)$, $\mathrm{IZF}_R^- \vdash \exists x \in \omega.\ \phi(x)$, and $\mathrm{IZF}_R \vdash \neg\phi(\emptyset)^M$, and (b) a finite hereditary $2$-tagged model simulator verifying all constructors (`EMPTY`, `PAIR`, `UNION`, `POWER`, `SEP`, `REPL`, `S^M`, `ω^M` prefix, `IND` 3-part reduction, `eqC`, `isM`, and refutation of $\phi(\emptyset)^M$ at $z_0 = (0, \{(0, \emptyset)\})$). The universal proof over the full universe is the constructive argument in Sections 1–5 above.
