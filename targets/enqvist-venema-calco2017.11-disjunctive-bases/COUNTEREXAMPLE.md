# Counterexample: Expressive Completeness Does Not Entail Lyndon Completeness

**Answer: NO.** There exists a finitary polynomial `Set`-functor $T$ preserving weak pullbacks (in fact, all limits) and a finite, separating, dual-closed monotone modal signature $\Lambda$ for $T$ such that $\Lambda$ is **expressively complete** for $T$, yet $\Lambda$ is **not Lyndon complete**.

This refutes the general implication left open in Enqvist and Venema, *CALCO 2017*, p. `11:11` (after Corollary 16), and still noted as unguaranteed in the journal version, *LMCS* **15**(1:30) (2022), p. `30:25` (before Corollary 5.3).

---

## 1. Exact Definitions from the Source Papers

The following definitions faithfully match both *CALCO 2017* (§2, pp. `11:3–11:4`) and *LMCS* **15**(1:30) (Definitions 2.3–2.8, pp. `30:5–30:8`):

1. **Predicate lifting (*LMCS* Def. 2.3; *CALCO* p. `11:3`).** For a covariant endofunctor $T : \mathbf{Set} \to \mathbf{Set}$ and an integer $n \ge 0$, an $n$-ary *predicate lifting* is a natural transformation $\lambda : \check{\mathcal{P}}^n \Rightarrow \check{\mathcal{P}}T$, where $\check{\mathcal{P}}$ is the contravariant powerset functor (so for every function $f : S \to S'$ and all $X_1, \dots, X_n \subseteq S'$, $(Tf)^{-1}(\lambda_{S'}(X_1, \dots, X_n)) = \lambda_S(f^{-1}(X_1), \dots, f^{-1}(X_n))$). It is *monotone* if for every set $S$, the map $\lambda_S : (\mathcal{P}S)^n \to \mathcal{P}TS$ preserves $\subseteq$ in each coordinate. Its *Boolean dual* is $\lambda^\partial_S(X_1, \dots, X_n) := TS \setminus \lambda_S(S \setminus X_1, \dots, S \setminus X_n)$. *(Note: both PDFs contain a harmless typographical slip printing $S \setminus X_1$ twice at the end of the tuple; the intended definition is $S \setminus X_1, \dots, S \setminus X_n$.)*
2. **Monotone modal signature (*LMCS* Def. 2.4; *CALCO* p. `11:3`).** A *monotone modal signature* (briefly: *signature*) for $T$ is a set $\Lambda$ of finitary monotone predicate liftings for $T$ that is closed under taking Boolean duals ($\lambda \in \Lambda \implies \lambda^\partial \in \Lambda$). There is no restriction to unary liftings, no closure under one-step negation, no constant requirement, and no disjunctive-basis assumption.
3. **One-step languages and semantics (*LMCS* Defs. 2.5 & 2.8; *CALCO* p. `11:4`).** Given a signature $\Lambda$ and a set $A$ of variables:
   - $\mathrm{Bool}(A) \ni \pi ::= a \mid \bot \mid \top \mid \pi \lor \pi \mid \pi \land \pi \mid \neg\pi$,
   - $1\mathrm{ML}_\Lambda(A) \ni \alpha ::= \heartsuit_\lambda \bar{\pi} \mid \bot \mid \top \mid \alpha \lor \alpha \mid \alpha \land \alpha \mid \neg\alpha$,
   where $a \in A$, $\lambda \in \Lambda$ has arity $n$, and $\bar{\pi} = (\pi_1, \dots, \pi_n) \in \mathrm{Bool}(A)^n$.
   - $\mathrm{Latt}(A)$ and $1\mathrm{ML}^+_\Lambda(A)$ are the positive (negation-free) fragments of $\mathrm{Bool}(A)$ and $1\mathrm{ML}_\Lambda(A)$, respectively:
     $$\mathrm{Latt}(A) \ni \pi ::= a \mid \bot \mid \top \mid \pi \lor \pi \mid \pi \land \pi, \qquad 1\mathrm{ML}^+_\Lambda(A) \ni \alpha ::= \heartsuit_\lambda \bar{\pi} \mid \bot \mid \top \mid \alpha \lor \alpha \mid \alpha \land \alpha,$$
     with $\bar{\pi} \in \mathrm{Latt}(A)^n$ in $1\mathrm{ML}^+_\Lambda(A)$.
   - A *one-step $T$-model* over $A$ is a triple $(S, \sigma, m)$ with $\sigma \in TS$ and $m : S \to \mathcal{P}A$. The $0$-step interpretation $[[\pi]]^0_m \subseteq S$ sends $a \mapsto \{v \in S \mid a \in m(v)\}$, $\top \mapsto S$, $\bot \mapsto \emptyset$, with standard Boolean clauses for $\land, \lor, \neg$. The $1$-step interpretation $[[\alpha]]^1_m \subseteq TS$ sends $\heartsuit_\lambda(\pi_1, \dots, \pi_n) \mapsto \lambda_S([[\pi_1]]^0_m, \dots, [[\pi_n]]^0_m)$, with standard Boolean clauses for $\bot, \top, \land, \lor, \neg$. Two one-step formulas $\alpha, \beta$ (over $A$, possibly using any predicate liftings for $T$) are *one-step equivalent* ($\alpha \equiv_1 \beta$) if $[[\alpha]]^1_m = [[\beta]]^1_m$ for every set $S$ and every marking $m : S \to \mathcal{P}A$.
4. **Expressive completeness (*LMCS* Def. 2.6; *CALCO* p. `11:4`).** $\Lambda$ is *expressively complete* if for every $n$-place predicate lifting $\lambda$ (not necessarily in $\Lambda$ or monotone) and all variables $a_1, \dots, a_n$, there exists $\alpha \in 1\mathrm{ML}_\Lambda(\{a_1, \dots, a_n\})$ such that $\alpha \equiv_1 \heartsuit_\lambda(a_1, \dots, a_n)$.
5. **Lyndon completeness (*LMCS* Def. 2.7; *CALCO* p. `11:4`).** $\Lambda$ is *Lyndon complete* if for every **monotone** $n$-place predicate lifting $\lambda$ and all variables $a_1, \dots, a_n$, there exists a positive formula $\alpha \in 1\mathrm{ML}^+_\Lambda(\{a_1, \dots, a_n\})$ such that $\alpha \equiv_1 \heartsuit_\lambda(a_1, \dots, a_n)$.

*(Note: in Defs. 2.6–2.7, the source papers treat the variables $a_1, \dots, a_n$ as distinct; our counterexample uses $n = 1$ with a single variable $a$, so distinctness is vacuous, and we also confirm failure for every larger variable set $V \ni a$.)*

---

## 2. Construction of the Counterexample

Define the covariant endofunctor $T : \mathbf{Set} \to \mathbf{Set}$ by
$$T(S) := S \times S, \qquad (Tf)(x, y) := (f(x), f(y)) \quad \text{for } f : S \to S'.$$
Define two binary predicate liftings $\mu, \mu^\partial : \check{\mathcal{P}}^2 \Rightarrow \check{\mathcal{P}}T$ by setting, for every set $S$ and all $X, Y \subseteq S$:
$$\mu_S(X, Y) := \{(x, y) \in S^2 \mid (x \in X \land y \in Y) \lor (x \in X \land x \in Y) \lor (y \in X \land y \in Y)\},$$
$$\mu^\partial_S(X, Y) := S^2 \setminus \mu_S(S \setminus X, S \setminus Y).$$
Equivalently, by De Morgan's laws:
$$\mu^\partial_S(X, Y) = \{(x, y) \in S^2 \mid (x \in X \lor y \in Y) \land (x \in X \lor x \in Y) \land (y \in X \lor y \in Y)\}.$$
Set $\Lambda := \{\mu, \mu^\partial\}$.

Also define the two unary projection predicate liftings $\lambda_1, \lambda_2 : \check{\mathcal{P}} \Rightarrow \check{\mathcal{P}}T$ by
$$(\lambda_1)_S(X) := \{(x, y) \in S^2 \mid x \in X\}, \qquad (\lambda_2)_S(X) := \{(x, y) \in S^2 \mid y \in X\}.$$

*(Intuition: $\mu$ is deliberately asymmetric on incomparable pairs $(X, Y)$ — e.g. for $S = \{0, 1\}$, $X = \{0\}$, $Y = \{1\}$, we have $(0, 1) \in \mu_S(X, Y)$ but $(1, 0) \notin \mu_S(X, Y)$ — allowing $\mu(\pi, \neg\pi)$ to break coordinate symmetry and isolate the first coordinate $x$. Yet whenever $X$ and $Y$ are $\subseteq$-comparable, the two cross-terms collapse into the symmetric condition $(x \in X \land y \in Y)$ or vanish, making both $\mu_S(X, Y)$ and $\mu^\partial_S(X, Y)$ completely invariant under swapping $(x, y) \mapsto (y, x)$.)*

---

## 3. Complete Proof

### Claim 1. $T$ is a finitary polynomial functor that preserves weak pullbacks (and inclusions).

*Proof.* $T = \mathrm{Id} \times \mathrm{Id}$ is manifestly a finitary polynomial `Set`-functor and preserves inclusions ($S \subseteq S' \implies S^2 \subseteq (S')^2$). For weak pullbacks, let $P$ with projections $p_1 : P \to S_1$ and $p_2 : P \to S_2$ be a weak pullback of $f_1 : S_1 \to C$ and $f_2 : S_2 \to C$ (meaning for any $u_1 \in S_1, u_2 \in S_2$ with $f_1(u_1) = f_2(u_2)$, there exists $w \in P$ with $p_1(w) = u_1$ and $p_2(w) = u_2$). Now take any $(x_1, y_1) \in TS_1$ and $(x_2, y_2) \in TS_2$ with $(Tf_1)(x_1, y_1) = (Tf_2)(x_2, y_2)$. Then $f_1(x_1) = f_2(x_2)$ and $f_1(y_1) = f_2(y_2)$, so there exist $w_x, w_y \in P$ with $(p_1(w_x), p_2(w_x)) = (x_1, x_2)$ and $(p_1(w_y), p_2(w_y)) = (y_1, y_2)$. Setting $w := (w_x, w_y) \in TP$ gives $(Tp_1)(w) = (x_1, y_1)$ and $(Tp_2)(w) = (x_2, y_2)$. (Moreover, the standard pullback in $\mathbf{Set}$ has unique $w_x, w_y$, so $T$ preserves pullbacks as well.) $\square$

### Claim 2. $\Lambda = \{\mu, \mu^\partial\}$ is a valid finite, dual-closed monotone modal signature for $T$.

*Proof.*
- **Naturality.** Let $f : S \to S'$ be any function, $X', Y' \subseteq S'$, and $(x, y) \in S^2$. Then
  $$(x, y) \in \mu_S(f^{-1}(X'), f^{-1}(Y'))$$
  $$\iff (f(x) \in X' \land f(y) \in Y') \lor (f(x) \in X' \land f(x) \in Y') \lor (f(y) \in X' \land f(y) \in Y')$$
  $$\iff (f(x), f(y)) \in \mu_{S'}(X', Y') \iff (x, y) \in (Tf)^{-1}(\mu_{S'}(X', Y')).$$
  Hence $\mu : \check{\mathcal{P}}^2 \Rightarrow \check{\mathcal{P}}T$ is natural. Since taking complements commutes with preimages ($f^{-1}(S' \setminus X') = S \setminus f^{-1}(X')$ and $(Tf)^{-1}((S')^2 \setminus Z') = S^2 \setminus (Tf)^{-1}(Z')$), $\mu^\partial$ is also natural. (Note: when $S = \emptyset$, $S^2 = \emptyset$ and both sides equal $\emptyset$.)
- **Monotonicity.** Let $S$ be any set, $X \subseteq X' \subseteq S$, $Y \subseteq Y' \subseteq S$, and $(x, y) \in \mu_S(X, Y)$. Each of the three disjuncts defining $\mu_S(X, Y)$ is preserved when enlarging $X$ to $X'$ and $Y$ to $Y'$, so $(x, y) \in \mu_S(X', Y')$. For $\mu^\partial$, $X \subseteq X'$ and $Y \subseteq Y'$ imply $S \setminus X' \subseteq S \setminus X$ and $S \setminus Y' \subseteq S \setminus Y$, so $\mu_S(S \setminus X', S \setminus Y') \subseteq \mu_S(S \setminus X, S \setminus Y)$, and taking complements in $S^2$ yields $\mu^\partial_S(X, Y) \subseteq \mu^\partial_S(X', Y')$.
- **Closure under Boolean duals.** By definition, $\mu^\partial$ is the Boolean dual of $\mu$. Conversely, for all $S$ and $X, Y \subseteq S$:
  $$(\mu^\partial)^\partial_S(X, Y) = S^2 \setminus \mu^\partial_S(S \setminus X, S \setminus Y) = S^2 \setminus \bigl(S^2 \setminus \mu_S(S \setminus (S \setminus X), S \setminus (S \setminus Y))\bigr) = \mu_S(X, Y).$$
  Thus $(\mu^\partial)^\partial = \mu$, so $\Lambda = \{\mu, \mu^\partial\}$ is closed under taking Boolean duals.
- **Finite arity and finiteness.** Both $\mu$ and $\mu^\partial$ have arity $2$, and $|\Lambda| = 2$. (Notice $\mu \neq \mu^\partial$: already on the singleton $S = \{0\}$ with $X = \{0\}$ and $Y = \emptyset$, we have $\mu_S(\{0\}, \emptyset) = \emptyset$ whereas $\mu^\partial_S(\{0\}, \emptyset) = S^2 \setminus \mu_S(\emptyset, \{0\}) = \{(0, 0)\}$; similarly on $S = \{0, 1\}$ with $X = \{0\}$ and $Y = \{1\}$, $(0, 0) \notin \mu_S(\{0\}, \{1\})$ whereas $(0, 0) \in \mu^\partial_S(\{0\}, \{1\})$ because $(0, 0) \notin \mu_S(\{1\}, \{0\})$, while $(0, 1)$ lies in both and $(1, 0)$ lies in neither.) $\square$

*(Remark: $\Lambda$ is also **separating** — i.e., if $\sigma_1, \sigma_2 \in TS$ are distinct, some lifting in $\Lambda$ separates them — because Claim 3 expresses each projection $\lambda_1(X), \lambda_2(X)$ as a union $A \cup B$ of one $\mu$-set and one $\mu^\partial$-set; since $(x_1, y_1) \neq (x_2, y_2)$ implies either $x_1 \neq x_2$ or $y_1 \neq y_2$, separated by $(\lambda_1)_S(\{x_1\})$ or $(\lambda_2)_S(\{y_1\})$, and $\sigma_1 \in A \cup B$ with $\sigma_2 \notin A \cup B$ entails that at least one of the individual liftings $A$ or $B$ separates $\sigma_1$ from $\sigma_2$.)*

### Claim 3. $\Lambda$ is expressively complete for $T$.

*Proof.* First, we show that $\heartsuit_{\lambda_1}(\pi)$ and $\heartsuit_{\lambda_2}(\pi)$ are one-step definable in $1\mathrm{ML}_\Lambda(A)$ for every formula $\pi \in \mathrm{Bool}(A)$:
$$\heartsuit_{\lambda_1}(\pi) \equiv_1 \heartsuit_\mu(\pi, \neg\pi) \lor \heartsuit_{\mu^\partial}(\pi, \bot), \qquad \heartsuit_{\lambda_2}(\pi) \equiv_1 \heartsuit_\mu(\neg\pi, \pi) \lor \heartsuit_{\mu^\partial}(\pi, \bot).$$
Indeed, fix any set $S$, marking $m : S \to \mathcal{P}A$, write $X := [[\pi]]^0_m \subseteq S$, and take any $(x, y) \in S^2$:
- Since $X \cap (S \setminus X) = \emptyset$, the second and third disjuncts of $\mu_S(X, S \setminus X)$ are always false, so
  $$(x, y) \in \mu_S(X, S \setminus X) \iff (x \in X \land y \notin X),$$
  and symmetrically $(x, y) \in \mu_S(S \setminus X, X) \iff (x \notin X \land y \in X)$.
- For $\mu^\partial_S(X, \emptyset) = S^2 \setminus \mu_S(S \setminus X, S)$, note that for $Y = S$ the disjunct $(x \in S \setminus X \land y \in S)$ is $x \notin X$, the second is $x \notin X$, and the third is $y \notin X$; hence $\mu_S(S \setminus X, S) = \{(x, y) \in S^2 \mid x \notin X \lor y \notin X\}$, so its complement is
  $$(x, y) \in \mu^\partial_S(X, \emptyset) \iff (x \in X \land y \in X).$$
- Combining these:
  $$(x \in X \land y \notin X) \lor (x \in X \land y \in X) \iff x \in X \iff (x, y) \in (\lambda_1)_S(X),$$
  $$(x \notin X \land y \in X) \lor (x \in X \land y \in X) \iff y \in X \iff (x, y) \in (\lambda_2)_S(X).$$
(When $S = \emptyset$, $S^2 = \emptyset$ and both sides are $\emptyset$.)

Now let $\lambda : \check{\mathcal{P}}^n \Rightarrow \check{\mathcal{P}}T$ be **any** $n$-ary predicate lifting for $T$ ($n \ge 0$, not necessarily monotone) and let $A = \{a_1, \dots, a_n\}$ be distinct variables (with $A = \emptyset$ if $n = 0$). Let $U := \mathcal{P}(A)$, and for each $i \in \{1, \dots, n\}$ define $\hat{X}_i := \{u \in U \mid a_i \in u\} \subseteq U$. Set
$$K_\lambda := \lambda_U(\hat{X}_1, \dots, \hat{X}_n) \subseteq U \times U.$$
(For $n = 0$, $U = \{\emptyset\}$, $U^2 = \{(\emptyset, \emptyset)\}$, and $K_\lambda$ is either $\emptyset$ or $\{(\emptyset, \emptyset)\}$.) For each $u \in U$, define the characteristic Boolean formula
$$\chi_u := \bigwedge_{a \in u} a \land \bigwedge_{a \in A \setminus u} \neg a \in \mathrm{Bool}(A)$$
(taking the empty conjunction to be $\top$, so $\chi_\emptyset = \top$ when $n = 0$). Define $\alpha_\lambda \in 1\mathrm{ML}_\Lambda(A)$ by
$$\alpha_\lambda := \bigvee_{(u, v) \in K_\lambda} \Bigl(\bigl(\heartsuit_\mu(\chi_u, \neg\chi_u) \lor \heartsuit_{\mu^\partial}(\chi_u, \bot)\bigr) \land \bigl(\heartsuit_\mu(\neg\chi_v, \chi_v) \lor \heartsuit_{\mu^\partial}(\chi_v, \bot)\bigr)\Bigr),$$
taking the empty disjunction to be $\bot$. (For $n = 0$, this simplifies up to $\equiv_1$ to $\bot$ if $K_\lambda = \emptyset$, and to $\top$ if $K_\lambda = \{(\emptyset, \emptyset)\}$, since $\heartsuit_\mu(\top, \bot) \lor \heartsuit_{\mu^\partial}(\top, \bot) \equiv_1 \top$ and $\heartsuit_\mu(\bot, \top) \lor \heartsuit_{\mu^\partial}(\top, \bot) \equiv_1 \top$.)

We verify $[[\alpha_\lambda]]^1_m = \lambda_S([[a_1]]^0_m, \dots, [[a_n]]^0_m)$ for every set $S$ and every marking $m : S \to \mathcal{P}A = U$. Note that $m^{-1}(\hat{X}_i) = \{s \in S \mid a_i \in m(s)\} = [[a_i]]^0_m$ for every $i \in \{1, \dots, n\}$, and $m^{-1}(\{u\}) = \{s \in S \mid m(s) = u\} = [[\chi_u]]^0_m$ for every $u \in U$. By naturality of $\lambda$ along $m : S \to U$:
$$(x, y) \in \lambda_S([[a_1]]^0_m, \dots, [[a_n]]^0_m) = \lambda_S(m^{-1}(\hat{X}_1), \dots, m^{-1}(\hat{X}_n)) = (Tm)^{-1}(\lambda_U(\hat{X}_1, \dots, \hat{X}_n))$$
$$\iff (m(x), m(y)) \in K_\lambda \iff \exists (u, v) \in K_\lambda \bigl(x \in [[\chi_u]]^0_m \land y \in [[\chi_v]]^0_m\bigr) \iff (x, y) \in [[\alpha_\lambda]]^1_m,$$
using the verified definitions of $\lambda_1$ and $\lambda_2$ in the last equivalence. (For $n = 0$, $m : S \to \{\emptyset\}$ is the unique constant map, so $(x, y) \in \lambda_S() \iff (\emptyset, \emptyset) \in K_\lambda \iff (x, y) \in [[\alpha_\lambda]]^1_m$, and if $S = \emptyset$ both sides are $\emptyset$.)

Thus $\alpha_\lambda \equiv_1 \heartsuit_\lambda(a_1, \dots, a_n)$, proving $\Lambda$ is expressively complete. *(Note: if any variables among $a_1, \dots, a_n$ coincide, first construct $\alpha_\lambda \in 1\mathrm{ML}_\Lambda(\{b_1, \dots, b_n\})$ over distinct fresh variables $b_1, \dots, b_n$ and then apply the substitution $b_i \mapsto a_i$, which yields an equivalent formula in $1\mathrm{ML}_\Lambda(\{a_1, \dots, a_n\})$ by substitution invariance — *LMCS* **15**(1:30), Proposition 2.2.)* $\square$

### Claim 4. $\Lambda$ is NOT Lyndon complete for $T$.

*Proof.* First observe a **swap-invariance lemma**: for any set $S$ and any two subsets $X, Y \subseteq S$ that are $\subseteq$-comparable (i.e., $X \subseteq Y$ or $Y \subseteq X$), both $\mu_S(X, Y)$ and $\mu^\partial_S(X, Y)$ are invariant under the coordinate swap $\tau(x, y) = (y, x)$:
$$(x, y) \in \mu_S(X, Y) \iff (y, x) \in \mu_S(X, Y), \qquad (x, y) \in \mu^\partial_S(X, Y) \iff (y, x) \in \mu^\partial_S(X, Y).$$
To check $\mu_S(X, Y)$: suppose $X \subseteq Y$. Then every element $z \in X$ automatically lies in $Y$, so $(x \in X \land y \in Y) \implies (x \in X \land x \in Y)$. Therefore:
  $$\mu_S(X, Y) = \{(x, y) \in S^2 \mid x \in X \lor y \in X\} \quad \text{whenever } X \subseteq Y.$$
By the exact same argument, whenever $Y \subseteq X$, $(x \in X \land y \in Y) \implies (y \in X \land y \in Y)$, so:
  $$\mu_S(X, Y) = \{(x, y) \in S^2 \mid x \in Y \lor y \in Y\} \quad \text{whenever } Y \subseteq X.$$
In both cases, $\mu_S(X, Y) = \{(x, y) \in S^2 \mid x \in (X \cap Y) \lor y \in (X \cap Y)\}$, which is manifestly symmetric in $x$ and $y$!
Moreover, $X \subseteq Y \implies S \setminus Y \subseteq S \setminus X$ (and symmetrically $Y \subseteq X \implies S \setminus X \subseteq S \setminus Y$), so $S \setminus X$ and $S \setminus Y$ are also $\subseteq$-comparable. Therefore $\mu_S(S \setminus X, S \setminus Y)$ is swap-invariant, and hence its complement $\mu^\partial_S(X, Y) = S^2 \setminus \mu_S(S \setminus X, S \setminus Y)$ is swap-invariant as well. (Explicitly, $\mu^\partial_S(X, Y) = \{(x, y) \in S^2 \mid x \in (X \cup Y) \land y \in (X \cup Y)\}$ whenever $X$ and $Y$ are comparable.)

Now consider the **monotone** unary predicate lifting $\lambda_1$ (monotone since $X \subseteq X' \implies (\lambda_1)_S(X) \subseteq (\lambda_1)_S(X')$; natural since $(Tf)^{-1}((\lambda_1)_{S'}(X')) = \{(x, y) \in S^2 \mid f(x) \in X'\} = (\lambda_1)_S(f^{-1}(X'))$) and the singleton variable set $A = \{a\}$.

Fix the concrete one-step $T$-model $(S, \sigma, m)$ where $S := \{0, 1\}$, $\sigma \in TS$ is arbitrary (for instance $\sigma := (1, 0)$), and $m : S \to \mathcal{P}(\{a\})$ is defined by $m(0) := \emptyset$, $m(1) := \{a\}$ (so $[[a]]^0_m = \{1\}$).

1. **Induction over $\mathrm{Latt}(\{a\})$.** We claim that for every $\pi \in \mathrm{Latt}(\{a\})$, $[[\pi]]^0_m \in \{\emptyset, \{1\}, \{0, 1\}\}$.
   - *Base cases:* $[[\bot]]^0_m = \emptyset$, $[[a]]^0_m = \{1\}$, $[[\top]]^0_m = \{0, 1\}$.
   - *Inductive step:* The family $\mathcal{C} := \{\emptyset, \{1\}, \{0, 1\}\}$ is a totally ordered chain ($\emptyset \subsetneq \{1\} \subsetneq \{0, 1\}$), hence closed under binary union $\cup$ and binary intersection $\cap$. Therefore $[[\pi_1 \lor \pi_2]]^0_m, [[\pi_1 \land \pi_2]]^0_m \in \mathcal{C}$.
   In particular, for any $\pi_1, \pi_2 \in \mathrm{Latt}(\{a\})$, the subsets $[[\pi_1]]^0_m$ and $[[\pi_2]]^0_m$ are $\subseteq$-comparable.

2. **Induction over $1\mathrm{ML}^+_\Lambda(\{a\})$.** We claim that for every $\alpha \in 1\mathrm{ML}^+_\Lambda(\{a\})$,
   $$(1, 0) \in [[\alpha]]^1_m \iff (0, 1) \in [[\alpha]]^1_m.$$
   - *Constants:* $[[\bot]]^1_m = \emptyset$ and $[[\top]]^1_m = S^2$ both contain $(1, 0)$ iff they contain $(0, 1)$.
   - *Atomic modal formulas:* For $\alpha = \heartsuit_\nu(\pi_1, \pi_2)$ with $\nu \in \{\mu, \mu^\partial\}$ and $\pi_1, \pi_2 \in \mathrm{Latt}(\{a\})$, the sets $[[\pi_1]]^0_m$ and $[[\pi_2]]^0_m$ lie in the chain $\mathcal{C}$ and are therefore $\subseteq$-comparable. By the swap-invariance lemma, $(1, 0) \in \nu_S([[\pi_1]]^0_m, [[\pi_2]]^0_m) \iff (0, 1) \in \nu_S([[\pi_1]]^0_m, [[\pi_2]]^0_m)$.
   - *Conjunction and disjunction:* Immediate from the inductive hypothesis on subformulas.

3. **Separation.** On the same model $(S, \cdot, m)$,
   $$(1, 0) \in (\lambda_1)_S([[a]]^0_m) = (\lambda_1)_S(\{1\}) \quad \text{whereas} \quad (0, 1) \notin (\lambda_1)_S(\{1\}).$$
   Hence no formula $\alpha \in 1\mathrm{ML}^+_\Lambda(\{a\})$ satisfies $[[\alpha]]^1_m = [[\heartsuit_{\lambda_1}(a)]]^1_m$, so no $\alpha \in 1\mathrm{ML}^+_\Lambda(\{a\})$ is one-step equivalent to $\heartsuit_{\lambda_1}(a)$.

Therefore $\Lambda$ is **not** Lyndon complete. $\square$

*(Multi-variable remark: for any larger variable set $V$ containing $a$, define $m_V : \{0, 1\} \to \mathcal{P}V$ by $m_V(0) := \emptyset$ and $m_V(1) := V$. Every variable $v \in V$ still denotes $\{1\}$, so every $\pi \in \mathrm{Latt}(V)$ still lies in the chain $\{\emptyset, \{1\}, \{0, 1\}\}$, every $\alpha \in 1\mathrm{ML}^+_\Lambda(V)$ still agrees on $(1, 0)$ and $(0, 1)$, and $\heartsuit_{\lambda_1}(a)$ still separates them. Thus no positive formula in $1\mathrm{ML}^+_\Lambda(V)$ defines $\heartsuit_{\lambda_1}(a)$ either.)*

*(Consistency check with Corollary 16 / Corollary 5.3: because $\Lambda$ is expressively complete yet not Lyndon complete, Corollary 16 of CALCO 2017 / Corollary 5.3 of LMCS 15(1:30) implies that $\Lambda$ cannot admit a disjunctive basis. This yields no contradiction with any result in either paper.)*

---

## 4. Computational Verification Summary

[`verify.py`](verify.py) (SHA-256 `fd0032cf...`) independently checks every finite component of Claims 1–4 using pure integer arithmetic (`ast`, `signal`, `sys` only; `signal.alarm(30)`, hardened `ast_self_audit()`):
- Weak-pullback preservation of $T(S) = S^2$ for all pairs of maps $f_1 : A \to C, f_2 : B \to C$ with $|A|, |B|, |C| \le 2$ (testing both the canonical pullback and a non-canonical weak pullback obtained by duplicating an element when nonempty).
- Naturality of $\mu, \mu^\partial, \lambda_1, \lambda_2$ across all functions $f : S \to S'$ with $|S|, |S'| \le 3$ (`6412` checks).
- Monotonicity, exact Boolean duality, involution $(\mu^\partial)^\partial = \mu$, distinctness witnesses for $\mu \neq \mu^\partial$ (both $S = \{0\}, X = \{0\}, Y = \emptyset$ and $S = \{0, 1\}, X = \{0\}, Y = \{1\}$), and the $\lambda_1, \lambda_2$ defining identities across all subsets of $|S| \le 4$.
- Exhaustive Yoneda generation of all $n$-ary predicate liftings of $T$ for $n = 0$ ($2$ liftings) and $n = 1$ ($16$ liftings) on $|S| \le 3$, plus exact indicator separation of all $16$ pairs $(u, v) \in \mathcal{P}(\{a_1, a_2\})^2$ and $128$ deterministic $n = 2$ liftings on $|S| \le 3$ (`10880` checks).
- Swap-invariance of $\mu_S(X, Y)$ and $\mu^\partial_S(X, Y)$ on all $\subseteq$-comparable pairs for $|S| \le 4$, exact closure of $\mathrm{Latt}(\{a\})$ to $\{\emptyset, A, S\}$, and full semantic lattice closure of all $18$ atomic $1\mathrm{ML}^+_\Lambda(\{a\})$ formulas for all valuations on $|S| \in \{2, 3, 4\}$, confirming zero match with $\lambda_1(a)$ on every non-trivial valuation $\emptyset \subsetneq A \subsetneq S$.
- Concrete separation witness ($S = \{0, 1\}$, $m(0) = \emptyset$, $m(1) = \{a\}$, plus multi-variable $V = \{a, b\}$) and asymmetry negative control ($\mu_S(\{0\}, \{1\})$ is not swap-invariant).
