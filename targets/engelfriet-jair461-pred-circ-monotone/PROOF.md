# Proof: Complete Dichotomy for Monotonicity vs. Downward Persistence in Full Predicate Circumscription

## Main Theorem

Let $\mathcal{L}$ be any finite relational first-order language with equality $=$, containing no function or constant symbols (per Engelfriet, *JAIR* **8**, 1998, §2.3, p. 7), and let $P \in \mathcal{L}$ be a predicate symbol of arity $d \ge 1$. Consider (non-finite) predicate circumscription $\mathrm{PC}(P)$ over $\mathcal{L}$ (Definition 12(1), p. 7), where $M \le_P N$ iff $\mathrm{dom}(M) = \mathrm{dom}(N)$ (nonempty, per standard first-order semantics), $Q^M = Q^N$ for all $Q \in \mathcal{L} \setminus \{P\}$, and $P^M \subseteq P^N$.

Then every sentence $\varphi \in \mathcal{L}$ that respects monotonicity in $\mathrm{PC}(P)$ is downward persistent in $\mathrm{PC}(P)$ **if and only if** $\mathcal{L}$ is purely monadic (every predicate symbol in $\mathcal{L}$ has arity $1$).

In particular, in the general setting of Engelfriet (1998, Section 3, p. 12), the answer is **no** — mirroring Proposition 24 for domain circumscription, there exists a sentence $\varphi \in \mathcal{L}$ that respects monotonicity in $\mathrm{PC}(P)$ yet is not downward persistent whenever $\mathcal{L}$ contains any predicate symbol of arity at least $2$ (including the exact analog $\mathcal{L} = \{<, =, P\}$ of Proposition 24's $\{<, =\}$).

*(Conventions:* If $\mathcal{L}$ is allowed to contain $0$-ary proposition symbols distinct from $P$, our proof handles them identically by conjoining $\neg Q$ in Theorem 1 and conditioning on the truth values of $Q$ in Theorem 2. Throughout, sentences are closed first-order $\mathcal{L}$-formulas with standard connectives $\neg, \land, \lor, \to, \leftrightarrow$ and quantifiers $\forall, \exists$.)

---

## Theorem 1: Non-Monadic $\mathcal{L}$ (Counterexample)

Suppose $\mathcal{L}$ contains at least one predicate symbol $R \in \mathcal{L}$ of arity $k \ge 2$. We construct a single first-order sentence $\varphi \in \mathcal{L}$ that:
1. is satisfiable,
2. is **not** downward persistent in $\mathrm{PC}(P)$,
3. generates a **complete** first-order theory in $\mathcal{L}$ (for every sentence $\psi \in \mathcal{L}$, either $\varphi \models \psi$ or $\varphi \models \neg\psi$), and
4. has **no** $\le_P$-minimal models (of any cardinality).

### Construction of $\varphi$

Define two $\mathcal{L}$-formulas $x < y$ (two free variables) and $S(x)$ (one free variable) according to two exhaustive subcases:

- **Subcase 1a ($\mathcal{L} \setminus \{=, P\}$ contains a predicate $R$ of arity $k \ge 2$):**
  Set
  $$x < y \;:\equiv\; R(x, \underbrace{y, \dots, y}_{k-1}), \qquad S(x) \;:\equiv\; P(\underbrace{x, \dots, x}_{d}).$$
  Let $\varphi \in \mathcal{L}$ be the conjunction of:
  - *(A1 — Strict linear order without endpoints, nonempty):*
    $$\exists x\,(x = x) \;\land\; \forall x\,\neg(x < x) \;\land\; \forall x \forall y \forall z\,\bigl((x < y \land y < z) \to x < z\bigr)$$
    $$\land\; \forall x \forall y\,(x < y \lor y < x \lor x = y) \;\land\; \forall x\,\exists y\,(y < x) \;\land\; \forall x\,\exists y\,(x < y).$$
  - *(A2 — Density and co-density of $S$ in $<$):*
    $$\forall x \forall y\,\bigl(x < y \to \exists z\,(x < z \land z < y \land S(z))\bigr) \;\land\; \forall x \forall y\,\bigl(x < y \to \exists z\,(x < z \land z < y \land \neg S(z))\bigr).$$
  - *(A3 — Canonical restriction of $R$):*
    $$\forall x_1 \dots \forall x_k\,\Bigl(R(x_1, \dots, x_k) \to \bigwedge_{i=2}^{k-1} (x_i = x_{i+1})\Bigr)$$
    (taken as $\top$ when $k = 2$).
  - *(A4 — Canonical restriction of $P$):*
    $$\forall x_1 \dots \forall x_d\,\Bigl(P(x_1, \dots, x_d) \to \bigwedge_{i=1}^{d-1} (x_i = x_{i+1})\Bigr)$$
    (taken as $\top$ when $d = 1$).
  - *(A5 — Trivialization of all other predicates):*
    $$\bigwedge_{Q \in \mathcal{L} \setminus \{=, R, P\}} \forall \bar{x}\,\neg Q(\bar{x})$$
    (taken as $\top$ if $\mathcal{L} = \{=, R, P\}$).

- **Subcase 1b (Every predicate in $\mathcal{L} \setminus \{=, P\}$ has arity $1$, and $P$ has arity $d \ge 2$):**
  Set
  $$x < y \;:\equiv\; (x \neq y) \land P(x, \underbrace{y, \dots, y}_{d-1}), \qquad S(x) \;:\equiv\; P(\underbrace{x, \dots, x}_{d}).$$
  Let $\varphi \in \mathcal{L}$ be the conjunction of (A1), (A2),
  - *(A3' — Canonical restriction of $P$):*
    $$\forall x_1 \dots \forall x_d\,\Bigl(P(x_1, \dots, x_d) \to \bigwedge_{i=2}^{d-1} (x_i = x_{i+1})\Bigr)$$
    (taken as $\top$ when $d = 2$), and
  - *(A5' — Trivialization of all other predicates):*
    $$\bigwedge_{Q \in \mathcal{L} \setminus \{=, P\}} \forall \bar{x}\,\neg Q(\bar{x})$$
    (taken as $\top$ if $\mathcal{L} = \{=, P\}$).

Notice that in **both** subcases, the structure $M$ is completely and uniquely determined by its reduct $(D, <^M, S^M)$:
- In Subcase 1a: $R^M = \{(x, y, \dots, y) \mid x <^M y\}$, $P^M = \{(x, \dots, x) \mid x \in S^M\}$, and $Q^M = \emptyset$ for all other $Q$.
- In Subcase 1b: $P^M = \{(x, y, \dots, y) \mid x <^M y\} \sqcup \{(x, \dots, x) \mid x \in S^M\}$ (disjoint since $<^M$ is irreflexive), and $Q^M = \emptyset$ for all other $Q$.

In particular, any bijection $f : \mathrm{dom}(M) \to \mathrm{dom}(N)$ between two models of $\varphi$ that preserves $<$ and $S$ (i.e., $x <^M y \iff f(x) <^N f(y)$ and $x \in S^M \iff f(x) \in S^N$) is automatically an $\mathcal{L}$-isomorphism $M \cong N$.

### Verification of Properties (1)–(4)

**Property (1) (Satisfiability):** Take $D = \mathbb{Q}$ with the usual order $<$, and let $S_{\mathbb{Q}} := \{a / 2^n \mid a \in \mathbb{Z},\, n \in \mathbb{N}\}$ be the dyadic rationals. Clearly $(\mathbb{Q}, <)$ satisfies (A1). For any rationals $r < s$, pick $n \in \mathbb{N}$ such that $2^n (s - r) > 2$; then the open interval $(2^n r, 2^n s)$ has length $> 2$ and thus contains an integer $a$, giving $a / 2^n \in (r, s) \cap S_{\mathbb{Q}}$. Similarly, pick $m \in \mathbb{N}$ such that $2^m (s - r) > 4$; then there exists an integer $b$ with $2^m r < b < 2^m s - 1$, so $u := b / 2^m + 1 / (3 \cdot 2^m) = (3b + 1) / (3 \cdot 2^m)$ satisfies $r < b / 2^m < u < (b + 1) / 2^m < s$. Since $3 \nmid (3b + 1)$, the fraction $u$ in lowest terms has denominator divisible by $3$, hence $u \notin S_{\mathbb{Q}}$. Thus (A2) holds. Defining $R^M, P^M, Q^M$ from $(\mathbb{Q}, <, S_{\mathbb{Q}})$ as above yields a model $M_{\mathbb{Q}} \models \varphi$.

**Property (2) (Not downward persistent):** Form $N$ from $M_{\mathbb{Q}}$ by removing all diagonal tuples $\{(x, \dots, x) \mid x \in S_{\mathbb{Q}}\}$ from $P^{M_{\mathbb{Q}}}$ (leaving $\mathrm{dom}(N) = \mathbb{Q}$ and all other interpretations — including all off-diagonal tuples of $P$ in Subcase 1b, and $R^{M_{\mathbb{Q}}}$ in Subcase 1a — unchanged). Then $N \le_P M_{\mathbb{Q}}$ and $M_{\mathbb{Q}} \models \varphi$. However, $S^N = \emptyset$ while $0 <^N 1$ (since $0 <^N 1$ holds in both subcases), so (A2)'s first conjunct fails in $N$; thus $N \not\models \varphi$. Hence $\varphi$ is not downward persistent in $\mathrm{PC}(P)$.

**Property (3) (Completeness in $\mathcal{L}$):** We show $\varphi$ has no finite models and is $\aleph_0$-categorical; completeness then follows by the Łoś–Vaught test.

- *No finite models:* Every model $M \models \varphi$ is nonempty by (A1). If $\mathrm{dom}(M)$ were finite, its irreflexive transitive total order $<^M$ would have a maximum element, contradicting $\forall x\,\exists y\,(x < y)$.
- *$\aleph_0$-categoricity (Cantor back-and-forth):* Let $M, N \models \varphi$ be any two countably infinite models, with enumerations $\mathrm{dom}(M) = \{m_0, m_1, \dots\}$ and $\mathrm{dom}(N) = \{n_0, n_1, \dots\}$. Construct an increasing chain of finite partial bijections $f_0 \subseteq f_1 \subseteq \dots$ preserving both $<$ and $S$, starting with $f_0 = \emptyset$:
  - At step $2j$: let $a$ be the first element of $M$ not in $\mathrm{dom}(f_{2j})$. Order $\mathrm{dom}(f_{2j}) = \{x_1 <^M \dots <^M x_r\}$ and set $y_i := f_{2j}(x_i)$ (so $y_1 <^N \dots <^N y_r$). We find $b \in \mathrm{dom}(N)$ with $S^N(b) \iff S^M(a)$ in the right interval:
    - If $r = 0$: pick any $u \in \mathrm{dom}(N)$ and $v >^N u$ by (A1); apply (A2) to $(u, v)$ to pick $b \in (u, v)$ with the required $S^N$-value.
    - If $a <^M x_1$: pick $u <^N y_1$ by (A1), then apply (A2) to $(u, y_1)$ to get $b \in (u, y_1)$ (hence $b <^N y_1$) with the required $S^N$-value.
    - If $x_r <^M a$: pick $u >^N y_r$ by (A1), then apply (A2) to $(y_r, u)$ to get $b \in (y_r, u)$ (hence $y_r <^N b$) with the required $S^N$-value.
    - If $x_i <^M a <^M x_{i+1}$ ($1 \le i < r$): since $y_i <^N y_{i+1}$, apply (A2) directly to $(y_i, y_{i+1})$ to get $b \in (y_i, y_{i+1})$ with the required $S^N$-value.
    Notice $b \notin \mathrm{ran}(f_{2j})$ by irreflexivity and transitivity of $<^N$. Set $f_{2j+1} := f_{2j} \cup \{(a, b)\}$; this preserves both $<$ and $S$.
  - At step $2j + 1$: symmetrically take the first element of $N$ not in $\mathrm{ran}(f_{2j+1})$ and extend $f_{2j+1}^{-1}$ into $M$.
  The union $f := \bigcup_{t \ge 0} f_t : \mathrm{dom}(M) \to \mathrm{dom}(N)$ is a bijection preserving $<$ and $S$, hence an $\mathcal{L}$-isomorphism $M \cong N$.
- *Completeness (Łoś–Vaught):* If some sentence $\psi \in \mathcal{L}$ had models of both $\varphi \land \psi$ and $\varphi \land \neg\psi$, then by the downward Löwenheim–Skolem theorem (as $\mathcal{L}$ is finite, hence countable) there would exist countable models $M \models \varphi \land \psi$ and $N \models \varphi \land \neg\psi$. Since $\varphi$ has no finite models, both are countably infinite, so $M \cong N$, contradicting $M \models \psi$ and $N \models \neg\psi$.

**Property (4) (No $\le_P$-minimal models):** Let $M \models \varphi$ be an arbitrary model (of any cardinality, finite, countable, or uncountable). By (A1), pick $x \in \mathrm{dom}(M)$ and $y >^M x$; by (A2), pick $a \in \mathrm{dom}(M)$ with $x <^M a <^M y$ and $a \in S^M$, so $(a, \dots, a) \in P^M$. Define $M'$ from $M$ by keeping $\mathrm{dom}(M') = \mathrm{dom}(M)$ and all predicates $Q \neq P$ unchanged, and setting:
$$P^{M'} := P^M \setminus \{(a, \dots, a)\}.$$
Clearly $P^{M'} \subsetneq P^M$, so $M' \le_P M$ and $M' \neq M$. We verify $M' \models \varphi$:
- In Subcase 1a, $R^{M'} = R^M$, so $<^{M'} = <^M$. In Subcase 1b, the formula $x < y \equiv (x \neq y) \land P(x, y, \dots, y)$ only queries tuples with $x \neq y$, none of which equals $(a, \dots, a)$, so again $<^{M'} = <^M$.
- Hence (A1), (A3)/(A3'), and (A5)/(A5') all remain satisfied in $M'$ (since $P^{M'} \subseteq P^M$ and $Q^{M'} = Q^M$).
- For (A2), note $S^{M'} = S^M \setminus \{a\}$. Co-density of $S^{M'}$ holds immediately since $\mathrm{dom}(M) \setminus S^M \subseteq \mathrm{dom}(M) \setminus S^{M'}$. For density of $S^{M'}$, take any $u <^M v$ in $\mathrm{dom}(M)$:
  - If it is not the case that $u <^M a <^M v$: by (A2) in $M$, there exists $z \in S^M$ with $u <^M z <^M v$; necessarily $z \neq a$, so $z \in S^{M'}$.
  - If $u <^M a <^M v$: by (A2) in $M$ applied to $u <^M a$, there exists $z \in S^M$ with $u <^M z <^M a$. By transitivity, $u <^M z <^M v$; by irreflexivity, $z \neq a$, so $z \in S^{M'}$.

Therefore $M' \models \varphi$ and $M' <_P M$, showing $M$ is not a $\le_P$-minimal model of $\varphi$.

### Conclusion of Theorem 1

Let $\psi, \beta \in \mathcal{L}$ be any sentences with $\psi \models_{\mathrm{PC}(P)} \beta$. By Property (3), either $\varphi \models \neg\psi$ or $\varphi \models \psi$.
- If $\varphi \models \neg\psi$, then $\psi \land \varphi$ is unsatisfiable and hence has no $\le_P$-minimal models, so $\psi \land \varphi \models_{\mathrm{PC}(P)} \beta$ holds vacuously.
- If $\varphi \models \psi$, then $\psi \land \varphi$ is logically equivalent to $\varphi$, which by Property (4) has no $\le_P$-minimal models, so $\psi \land \varphi \models_{\mathrm{PC}(P)} \beta$ again holds vacuously.

Thus $\varphi$ respects monotonicity in $\mathrm{PC}(P)$ while failing to be downward persistent (Property (2)). $\square$

---

## Theorem 2: Purely Monadic $\mathcal{L}$ (Converse)

Suppose $\mathcal{L} = \{=, P, U_1, \dots, U_t\}$ ($t \ge 0$) consists solely of equality and unary predicate symbols ($P$ of arity $1$, and $t$ other unary predicates $U_1, \dots, U_t$). We prove that every sentence $\varphi \in \mathcal{L}$ that respects monotonicity in $\mathrm{PC}(P)$ is downward persistent in $\mathrm{PC}(P)$.

### Lemma 1 (Monadic $\mathrm{FO}_q$-Equivalence via Ehrenfeucht–Fraïssé)

For any sentence $\varphi \in \mathcal{L}$, define its quantifier rank $\mathrm{qd}(\varphi) \in \mathbb{N}$ inductively by $\mathrm{qd}(\text{atomic}) = 0$, $\mathrm{qd}(\neg\alpha) = \mathrm{qd}(\alpha)$, $\mathrm{qd}(\alpha \circ \beta) = \max(\mathrm{qd}(\alpha), \mathrm{qd}(\beta))$ for $\circ \in \{\land, \lor, \to, \leftrightarrow\}$, and $\mathrm{qd}(\exists x\,\alpha) = \mathrm{qd}(\forall x\,\alpha) = 1 + \mathrm{qd}(\alpha)$.

For each *color* $c = (c_1, \dots, c_t) \in \{0, 1\}^t$ (with the single empty tuple $c = ()$ when $t = 0$) and any $\mathcal{L}$-structure $K$, partition $\mathrm{dom}(K)$ into the $2^{t+1}$ disjoint *refined cells*:
$$c_+^K := \{x \in \mathrm{dom}(K) \mid \forall i\,(x \in U_i^K \iff c_i = 1) \land x \in P^K\},$$
$$c_-^K := \{x \in \mathrm{dom}(K) \mid \forall i\,(x \in U_i^K \iff c_i = 1) \land x \notin P^K\}.$$
Write $\mathrm{cap}_q(\kappa) := \kappa$ if $\kappa$ is a finite cardinal with $\kappa < q$, and $\mathrm{cap}_q(\kappa) := q$ otherwise (i.e., if $\kappa \ge q$ or $\kappa$ is infinite).

**Claim.** If two $\mathcal{L}$-structures $A, B$ satisfy $\mathrm{cap}_q(|c_\sigma^A|) = \mathrm{cap}_q(|c_\sigma^B|)$ for every $c \in \{0, 1\}^t$ and every $\sigma \in \{+, -\}$, then $A$ and $B$ agree on all sentences of $\mathcal{L}$ of quantifier rank at most $q$.

*Proof.* We show Duplicator has a winning strategy in the $q$-round Ehrenfeucht–Fraïssé game on $(A, B)$: after $j$ rounds ($0 \le j \le q$), the chosen tuples $(a_1, \dots, a_j)$ in $A$ and $(b_1, \dots, b_j)$ in $B$ satisfy:
1. $a_u = a_v \iff b_u = b_v$ for all $1 \le u, v \le j$; and
2. for every $1 \le u \le j$, $a_u$ and $b_u$ lie in the same refined cell $c_\sigma$.

For $j = 0$ this holds vacuously. At round $j + 1 \le q$, suppose Spoiler picks $a_{j+1} \in c_\sigma^A$ (the case where Spoiler picks in $B$ is identical).
- If $a_{j+1} = a_u$ for some $u \le j$, Duplicator sets $b_{j+1} := b_u$; invariants (1) and (2) hold immediately.
- Otherwise $a_{j+1}$ is distinct from all previously chosen elements in $c_\sigma^A$. Let $r \le j \le q - 1$ be the number of previously chosen distinct elements in $c_\sigma^A$; by (1)–(2), exactly $r$ distinct elements of $c_\sigma^B$ have been chosen previously. Since $|c_\sigma^A| \ge r + 1$, we have $\mathrm{cap}_q(|c_\sigma^B|) = \mathrm{cap}_q(|c_\sigma^A|) \ge \min(r + 1, q) = r + 1$ (as $r + 1 \le q$), hence $|c_\sigma^B| \ge r + 1$. Thus Duplicator can choose an unchosen $b_{j+1} \in c_\sigma^B$, preserving (1) and (2).

At the end of round $q$, (1)–(2) imply that the map $a_u \mapsto b_u$ is a partial isomorphism preserving $=$, $P$, and all $U_1, \dots, U_t$ (as $\mathcal{L}$ has no function/constant symbols and only unary predicates besides $=$). By the standard Ehrenfeucht–Fraïssé theorem (proved by induction on quantifier rank $q - j$), $A \models \varphi \iff B \models \varphi$ for every sentence $\varphi$ with $\mathrm{qd}(\varphi) \le q$. $\square$

### Lemma 2 (Finite Truncated-Count Shrinking)

Suppose $\varphi \in \mathcal{L}$ is **not** downward persistent in $\mathrm{PC}(P)$, witnessed by $\mathcal{L}$-structures $N \le_P M$ with $M \models \varphi$ and $N \not\models \varphi$. Let $q := \mathrm{qd}(\varphi)$. (Note $q \ge 1$ since a constant-free relational language has no quantifier-free sentences; if $\top, \bot$ are included with $q = 0$, they are trivially downward persistent.)

Then there exist **finite** $\mathcal{L}$-structures $N^* <_P M^*$ such that $M^* \models \varphi$ and $N^* \not\models \varphi$.

*Proof.* For each color $c \in \{0, 1\}^t$, write $p_1 := |c_+^M|$, $r_1 := |c_-^M|$, $p_0 := |c_+^N|$, $r_0 := |c_-^N|$. Because $N \le_P M$, the color class $c^M = c_+^M \sqcup c_-^M$ equals $c^N = c_+^N \sqcup c_-^N$, and $P^N \subseteq P^M$, so:
$$p_0 \le p_1, \qquad r_1 \le r_0, \qquad p_0 + r_0 = p_1 + r_1 = |c^M|.$$
Define finite nonnegative integers $(p_0^*(c), p_1^*(c), s^*(c))$ as follows:
- If $|c^M|$ is finite: set $p_0^*(c) := p_0$, $p_1^*(c) := p_1$, and $s^*(c) := |c^M|$.
- If $|c^M|$ is infinite: set $a_0 := \mathrm{cap}_q(p_0)$, $a_1 := \mathrm{cap}_q(p_1)$, $b_0 := \mathrm{cap}_q(r_0)$, $b_1 := \mathrm{cap}_q(r_1)$, and define
  $$p_0^*(c) := a_0, \qquad p_1^*(c) := \max(a_1,\; a_0 + b_0 - b_1), \qquad s^*(c) := p_1^*(c) + b_1.$$

We verify all required conditions for every color $c \in \{0, 1\}^t$ (immediate when $|c^M|$ is finite; check when $|c^M|$ is infinite):
1. **Valid subset sizes ($0 \le p_0^* \le p_1^* \le s^*$):** Since $p_0 \le p_1$, we have $0 \le a_0 \le a_1 \le p_1^*$, and since $b_1 \ge 0$, $p_1^* \le p_1^* + b_1 = s^*$.
2. **$\mathrm{cap}_q(p_1^*) = a_1$:** By definition, $p_1^* \ge a_1$. If $p_1 \ge q$ (or infinite), then $a_1 = q$, so $\mathrm{cap}_q(p_1^*) = q = a_1$. If $p_1 < q$, then since $p_1 + r_1 = \infty$, we must have $r_1 = \infty$; since $r_0 \ge r_1$, also $r_0 = \infty$, giving $b_0 = b_1 = q$. Thus $a_0 + b_0 - b_1 = a_0 \le a_1$, so $p_1^* = a_1 = p_1$ and $\mathrm{cap}_q(p_1^*) = a_1$.
3. **$\mathrm{cap}_q(s^* - p_1^*) = b_1$:** By definition, $s^* - p_1^* = b_1 \le q$, so $\mathrm{cap}_q(b_1) = b_1$.
4. **$\mathrm{cap}_q(p_0^*) = a_0$:** By definition, $p_0^* = a_0 \le q$, so $\mathrm{cap}_q(a_0) = a_0$.
5. **$\mathrm{cap}_q(s^* - p_0^*) = b_0$:** By definition, $s^* - p_0^* = p_1^* + b_1 - a_0 \ge (a_0 + b_0 - b_1) + b_1 - a_0 = b_0$. If $r_0 \ge q$ (or infinite), then $b_0 = q$, so $\mathrm{cap}_q(s^* - p_0^*) = q = b_0$. If $r_0 < q$, then since $r_1 \le r_0 < q$ and $p_1 + r_1 = p_0 + r_0 = \infty$, we must have $p_1 = p_0 = \infty$, so $a_0 = a_1 = q$, $b_0 = r_0$, and $b_1 = r_1$. Because $r_0 \ge r_1$, we get $p_1^* = \max(q, q + r_0 - r_1) = q + r_0 - r_1$, and thus $s^* - p_0^* = (q + r_0 - r_1) + r_1 - q = r_0 = b_0$, giving $\mathrm{cap}_q(s^* - p_0^*) = b_0$.
6. **Nonempty domain:** Since $\mathrm{dom}(M) \neq \emptyset$, some color $c$ has $|c^M| \ge 1$. If $|c^M|$ is finite, $s^*(c) = |c^M| \ge 1$. If $|c^M|$ is infinite, at least one of $p_1, r_1$ is infinite, so either $a_1 = q \ge 1$ or $b_1 = q \ge 1$, giving $s^*(c) \ge 1$.

Now construct finite structures $M^*, N^*$ on the shared disjoint union domain $D^* := \bigsqcup_{c \in \{0, 1\}^t} \{v_{c, 1}, \dots, v_{c, s^*(c)}\}$, where $v_{c, j} \in U_i^{M^*} = U_i^{N^*} \iff c_i = 1$, and:
$$P^{M^*} := \bigsqcup_{c \in \{0, 1\}^t} \{v_{c, 1}, \dots, v_{c, p_1^*(c)}\}, \qquad P^{N^*} := \bigsqcup_{c \in \{0, 1\}^t} \{v_{c, 1}, \dots, v_{c, p_0^*(c)}\}.$$
By (1), $N^* \le_P M^*$. By (2)–(5) and Lemma 1, $M^* \models \varphi$ (since $M \models \varphi$) and $N^* \not\models \varphi$ (since $N \not\models \varphi$). In particular, $M^* \neq N^*$, so $P^{N^*} \subsetneq P^{M^*}$ and hence $N^* <_P M^*$. $\square$

### Proof of Theorem 2

Suppose $\varphi \in \mathcal{L}$ is not downward persistent in $\mathrm{PC}(P)$. By Lemma 2, obtain finite $\mathcal{L}$-structures $N^* <_P M^*$ with $M^* \models \varphi$ and $N^* \not\models \varphi$ (note $|P^{N^*}| < |P^{M^*}|$ since $P^{N^*} \subsetneq P^{M^*}$ are finite sets).

As in Proposition 23 of Engelfriet (1998, p. 11), let $\varphi_{M^*}, \varphi_{N^*} \in \mathcal{L}$ be the finite-structure characteristic sentences pinning exact isomorphism types (for a finite structure $K$ with domain $\{e_1, \dots, e_m\}$, $\varphi_K$ asserts $\exists x_1 \dots \exists x_m$ that the $x_j$ are pairwise distinct, $\forall y \bigvee_{j=1}^m (y = x_j)$, and the exact truth value of every unary predicate $Q(x_j)$ for $Q \in \mathcal{L}$). Define:
$$\psi := \varphi_{M^*} \lor \varphi_{N^*}, \qquad \beta := \varphi_{N^*}.$$

1. **$\psi \models_{\mathrm{PC}(P)} \beta$:** Let $K$ be any model of $\psi$, so either $K \cong M^*$ or $K \cong N^*$. If $K \cong M^*$ via an isomorphism $f : M^* \to K$, define $K'$ on $\mathrm{dom}(K)$ with $U_i^{K'} = U_i^K$ and $P^{K'} = f(P^{N^*})$. Then $K' \cong N^*$ (so $K' \models \varphi_{N^*}$, hence $K' \models \psi$) and $P^{K'} = f(P^{N^*}) \subsetneq f(P^{M^*}) = P^K$ (so $K' <_P K$). Thus no model isomorphic to $M^*$ is minimal in $\psi$. Hence every $\le_P$-minimal model of $\psi$ is isomorphic to $N^*$, and therefore satisfies $\beta = \varphi_{N^*}$.
2. **$\psi \land \varphi \not\models_{\mathrm{PC}(P)} \beta$:** Because $M^* \models \varphi$ and $N^* \not\models \varphi$, a structure $K$ satisfies $\psi \land \varphi$ iff $K \cong M^*$. Every such $K$ has $|P^K| = |P^{M^*}|$, so no $K' <_P K$ can satisfy $\psi \land \varphi$ (as $K' <_P K$ implies $|P^{K'}| < |P^K|$). Thus $M^*$ is a $\le_P$-minimal model of $\psi \land \varphi$. Since $M^* \not\cong N^*$ (as $M^* \models \varphi$ and $N^* \not\models \varphi$), we have $M^* \not\models \varphi_{N^*} = \beta$.

Therefore $\varphi$ does not respect monotonicity in $\mathrm{PC}(P)$. $\blacksquare$

---

## Scope and Non-Claims

1. **Exact problem settled:** Completely resolves Engelfriet (*JAIR* **8**, 1998, Section 3, p. 12): *"It is still an open question whether it holds for predicate circumscription."* Over finite relational first-order languages with equality and a circumscribed predicate $P$ of arity $d \ge 1$ (matching §2.3, p. 7 verbatim), only downward persistent sentences respect monotonicity **if and only if** $\mathcal{L}$ is purely monadic. In particular, the general claim is **false** for every non-monadic language (including $\mathcal{L} = \{<, =, P\}$, the direct analog of Proposition 24).
2. **Out of scope:** Does not address parallel circumscription of multiple predicates with varying predicates, second-order circumscription axioms, languages containing constant or function symbols, or infinite signatures.
3. **Minor note on the empty-domain / $q = 0$ conventions:** Classical first-order semantics assumes nonempty domains (and axiom (A1) explicitly enforces $\exists x\,(x = x)$); if $0$-ary tautology/contradiction symbols $\top, \bot$ are included, they are trivially downward persistent.
