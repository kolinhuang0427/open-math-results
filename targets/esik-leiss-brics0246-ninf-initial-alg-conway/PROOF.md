# Disproof of Initiality of $\mathbb{N}_\infty$ in Algebraic Conway Semirings with $1^* = 1^{**}$

**Target:** `esik-leiss-brics0246-ninf-initial-alg-conway`  
**Source:** Z. Ésik and H. Leiß, *Greibach Normal Form in Algebraically Complete Semirings*, BRICS Report Series RS-02-46 (December 2002; inner title page dated Dec 28, 2002), §8, printed pp. 35–36 / PDF pp. 37–38; journal version *Algebraically complete semirings and Greibach normal form*, *Annals of Pure and Applied Logic* 133(1–3), pp. 173–203 (2005), `doi:10.1016/j.apal.2004.10.008` (**24.0 yr**).  
**Exact Open Problem (printed pp. 35–36 / PDF pp. 37–38):**
> *"It is known that $\mathbb{N}_\infty$ is initial in the class of all Conway semirings satisfying $1^* = 1^{**}$.*  
> *PROBLEM 8.3 Is $\mathbb{N}_\infty$ initial in the class of all algebraic Conway semirings satisfying $1^* = 1^{**}$?"*

**Outcome:** **NO (DISPROVED).** We exhibit a **4-element** finite commutative idempotent strong ordered algebraic Conway semiring $H_4 = \{0, 1, a, \infty\}$ satisfying $1^* = 1^{**}$ (and even $n^* = 1^* = 1^* + 1 = 1^* 1^* = 1^{**} = 1$ for all $n \ge 1$) in which the closed $\mu$-term $\mu x.(x^2 + 1)$ (equivalently $\mu x. x^*$) evaluates to $\infty \neq 1 = 1^*$, whereas in $\mathbb{N}_\infty$ it evaluates to $\infty = 1^*$. Consequently, no $\mu$-semiring morphism $\mathbb{N}_\infty \to H_4$ exists.

*(Remark: Taking the direct product $\mathbb{N}_\infty \times H_4$ — a valid algebraic Conway semiring because nonempty direct products with componentwise term interpretation $t_{A \times B}(\langle \rho_1, \rho_2 \rangle) = (t_A(\rho_1), t_B(\rho_2))$ preserve Definitions 2.1, 2.2, 2.5, and 4.1, and $\mathbb{N}_\infty$ is algebraically complete by Example 3.4 of `BRICS-RS-02-46` — yields a non-idempotent counterexample in which all numerals $0, 1, 2, \dots, \infty = 1^*$ are pairwise distinct, $1^* = (\infty, 1) = 1^{**}$, and $\mu x.(x^2 + 1) = (\infty, \infty) \neq (\infty, 1) = 1^*$. This also shows that Lemmas 7.7 and 7.8 of `BRICS-RS-02-46` fail in algebraic Conway semirings satisfying $1^* = 1^{**}$.)*

---

## 1. Definitions (from `BRICS-RS-02-46`, §§2–4)

Recall the grammar of $\mu$-terms over a countable variable set $X$:
$$T ::= x \mid 0 \mid 1 \mid (T + T) \mid (T \cdot T) \mid \mu x. T \qquad (x \in X).$$
- A **$\mu$-semiring** (Def. 2.1) is a semiring $(S, +, \cdot, 0, 1)$ with an interpretation $(\cdot)_S$ assigning to each term $t$ a function $t_S : S^X \to S$ such that:
  1. (a) $0_S(\rho) = 0$, $1_S(\rho) = 1$, $x_S(\rho) = \rho(x)$, $(t + t')_S(\rho) = t_S(\rho) + t'_S(\rho)$, $(t \cdot t')_S(\rho) = t_S(\rho) \cdot t'_S(\rho)$;  
     (b) *(substitution lemma)* $(t[t'/x])_S(\rho) = t_S(\rho[x \mapsto t'_S(\rho)])$;
  2. *(extensionality)* if $t_S = t'_S$, then $(\mu x. t)_S = (\mu x. t')_S$.
- A $\mu$-semiring equipped with a partial order $\le$ preserved by $+, \cdot$ is *weak ordered* if every term function $t_S$ is monotone in $\rho$, *ordered* if additionally $t_S \le t'_S$ implies $(\mu x. t)_S \le (\mu x. t')_S$, and **strong ordered** (Def. 2.2) if it is a strong $\mu$-semiring where $t_S(\rho[x \mapsto v]) \le t'_S(\rho[x \mapsto v])$ for all $v \in S$ implies $(\mu x. t)_S(\rho) \le (\mu x. t')_S(\rho)$ (for equality: $\forall x(t = t') \to \mu x. t = \mu x. t'$). (Note: Def. 4.1 requires only the unordered axioms below, though $H_4$ is in fact strong ordered.)
- A **Conway $\mu$-semiring** (Def. 2.5) is a $\mu$-semiring satisfying the composition and diagonal identities for all terms $t, t'$ and variables $x, y$:
  $$\mu x. t[t'/x] = t[\mu x. t'[t/x]/x] \tag{3}$$
  $$\mu x. \mu y. t = \mu x. t[x/y]. \tag{4}$$
  (Notice (3) with $t' = x$ yields the fixed-point identity $\mu x. t = t[\mu x. t / x]$.)
- Defining $t^\ell := \mu z.(zt + 1)$ and $t^r := \mu z.(tz + 1)$ ($z \notin \mathrm{free}(t)$), an **algebraic Conway semiring** (Def. 4.1) is a Conway $\mu$-semiring satisfying (with $z \notin \{x, y\}$ fresh):
  $$x^r y = \mu z.(xz + y), \qquad y x^\ell = \mu z.(zx + y), \qquad x^r = x^\ell. \tag{10–12}$$
  We then write $x^* := x^r = x^\ell$.
- A **morphism** of algebraic Conway semirings is a $\mu$-semiring morphism $h : A \to B$ (a function commuting with all term functions, i.e., $t_B \circ h^X = h \circ t_A$ for all $\mu$-terms $t$). A semiring $A$ is **initial** in a class $\mathcal{C}$ if for every $B \in \mathcal{C}$ there is a unique morphism $h : A \to B$.

---

## 2. Construction of the 4-Element Counterexample $H_4$

Let $H_4 := \{0, 1, a, \infty\}$ with the total order $0 < 1 < a < \infty$. Define:
- **Addition:** $x + y := \max(x, y)$ (so $0$ is the additive identity and $+$ is commutative, associative, and idempotent).
- **Multiplication:** commutative, with $0 \cdot x = 0$, $1 \cdot x = x$, and
  $$a \cdot a \;=\; a \cdot \infty \;=\; \infty \cdot \infty \;=\; \infty.$$
  Explicitly:

  | $\cdot$ | $0$ | $1$ | $a$ | $\infty$ |
  |---|---|---|---|---|
  | $0$ | $0$ | $0$ | $0$ | $0$ |
  | $1$ | $0$ | $1$ | $a$ | $\infty$ |
  | $a$ | $0$ | $a$ | $\infty$ | $\infty$ |
  | $\infty$ | $0$ | $\infty$ | $\infty$ | $\infty$ |

  Check associativity: for any $x, y, z \in H_4$, $x \cdot y \cdot z = 0$ if any factor is $0$, else $1$ if all three are $1$, else $a$ if exactly one factor is $a$ and the others are $1$, else $\infty$. Thus multiplication is associative and commutative with identity $1$ and absorbing element $0$. Since multiplication is monotone in both arguments and $+$ is $\max$ on a chain, both distributive laws $x \cdot (y + z) = x \cdot y + x \cdot z$ and $(y + z) \cdot x = y \cdot x + z \cdot x$ hold automatically. Hence $(H_4, +, \cdot, 0, 1)$ is a finite commutative idempotent ordered semiring.

  Observe that **$x^3 = x^2$** for every $x \in H_4$: $0^3 = 0 = 0^2$, $1^3 = 1 = 1^2$, $a^3 = \infty = a^2$, $\infty^3 = \infty = \infty^2$.

- **The $\mu$-operator:** For any unary function $f : H_4 \to H_4$, define
  $$\mu(f) \;:=\; \begin{cases} 0 & \text{if } f(0) = 0, \\ f(0) & \text{if } f(0) \in \{1, a\} \text{ and } f(a) \le a, \\ \infty & \text{if } f(0) = \infty, \text{ or } \big(f(0) \in \{1, a\} \text{ and } f(a) = \infty\big). \end{cases}$$
  Interpret $\mu$-terms over $H_4$ inductively by Definition 2.1(1a) and
  $$(\mu x. t)_{H_4}(\rho) \;:=\; \mu\big(v \mapsto t_{H_4}(\rho[x \mapsto v])\big).$$
  Note that $\mu(g) \ge g(0)$ for every $g : H_4 \to H_4$ and $\mu(f)$ is monotone in $f$ on **all** $H_4^{H_4}$ (if $f(v) \le g(v)$ for all $v \in H_4$, then $\mu(f) \le \mu(g)$): if $f(0) = 0$ then $\mu(f) = 0 \le \mu(g)$; if $f(0) \in \{1, a\}$ and $f(a) \le a$ then $\mu(f) = f(0) \le g(0) \le \mu(g)$; if $f(0) = \infty$ then $g(0) = \infty$ so $\mu(g) = \infty$; and if $f(0) \in \{1, a\}$ and $f(a) = \infty$ then $g(0) \ge f(0) \ge 1$ and $g(a) = \infty$, so $\mu(g) = \infty$.

---

## 3. Verification of All Axioms

### 3.1 Polynomial Closure
**Claim 1.** For all $p_0, p_1, p_2 \in H_4$, letting $f(v) := p_0 + p_1 v + p_2 v^2$, we have
$$\mu(f) \;=\; p_0 \cdot (1 + p_1^2 + \infty \cdot p_2). \tag{$\star$}$$

*Proof.* We have $f(0) = p_0$ and $f(a) = p_0 + p_1 a + p_2 a^2 = p_0 + p_1 a + \infty p_2$.
- If $p_0 = 0$: LHS $= 0$ and RHS $= 0$.
- If $p_0 = \infty$: LHS $= \infty$ and RHS $= \infty \cdot (1 + \cdots) = \infty$ (since $1 + p_1^2 + \infty p_2 \ge 1$).
- If $p_0 \in \{1, a\}$:
  - If $p_2 \ge 1$ or $p_1 \ge a$: then $f(a) = \infty$ (so LHS $= \infty$), and $1 + p_1^2 + \infty p_2 = \infty$ (so RHS $= p_0 \cdot \infty = \infty$).
  - If $p_2 = 0$ and $p_1 \le 1$: then $p_1 a \le a$ so $f(a) = \max(p_0, p_1 a) \le a$ (so LHS $= p_0$), and $p_1^2 \le 1$ so $1 + p_1^2 + 0 = 1$ (so RHS $= p_0 \cdot 1 = p_0$). $\square$

**Corollary 2.** For every $\mu$-term $t$, the function $t_{H_4} : H_4^X \to H_4$ is represented by a finite polynomial over $H_4$ in the variables $\mathrm{free}(t)$ (with every variable exponent in $\{0, 1, 2\}$). In particular, for any fixed $\rho \in H_4^X$ and variable $x \in X$, the unary slice $v \mapsto t_{H_4}(\rho[x \mapsto v])$ belongs to the 15-element set
$$\mathcal{U} := \big\{\, v \mapsto c_0 + c_1 v + c_2 v^2 \;:\; c_0, c_1, c_2 \in H_4 \,\big\}.$$

*Proof.* Structural induction on $t$. Base cases $0, 1, x$ and operations $+, \cdot$ are immediate (reducing exponents $\ge 3$ to $2$ via $v^3 = v^2$, and merging duplicate monomials via distributivity $c_1 m + c_2 m = (c_1 + c_2) m$). For $\mu x. t$, write $t_{H_4}(\rho[x \mapsto v]) = p_0(\rho_{-x}) + p_1(\rho_{-x}) v + p_2(\rho_{-x}) v^2$ where $p_0, p_1, p_2$ are polynomials in $\mathrm{free}(t) \setminus \{x\}$; by Claim 1, $(\mu x. t)_{H_4}(\rho) = p_0(\rho_{-x}) \cdot (1 + p_1(\rho_{-x})^2 + \infty \cdot p_2(\rho_{-x}))$, which is again a polynomial in $\mathrm{free}(t) \setminus \{x\}$. $\square$

### 3.2 Strong Ordered $\mu$-Semiring Axioms (Defs. 2.1 & 2.2)
- Condition 2.1(1a) holds by definition.
- **$\alpha$-Invariance, Irrelevant Variables, and Substitution Lemma 2.1(1b):** By structural induction on $t$ (or Corollary 2), $t_{H_4}(\rho)$ depends only on $\rho|_{\mathrm{free}(t)}$ (so $t'_{H_4}(\rho[y \mapsto v]) = t'_{H_4}(\rho)$ for $y \notin \mathrm{free}(t')$) and is invariant under $\alpha$-renaming of bound variables. The substitution lemma then follows by structural induction on $t$: atomic, $+$, and $\cdot$ cases are immediate; for $t = \mu y. s$ (renaming bound $y$ so $y \neq x$ and $y \notin \mathrm{free}(t')$),
  $$((\mu y. s)[t'/x])_{H_4}(\rho) = \mu\big(v \mapsto (s[t'/x])_{H_4}(\rho[y \mapsto v])\big) \stackrel{\text{IH}}{=} \mu\big(v \mapsto s_{H_4}(\rho[y \mapsto v][x \mapsto t'_{H_4}(\rho)])\big) = (\mu y. s)_{H_4}(\rho[x \mapsto t'_{H_4}(\rho)]).$$
- **Strong Extensionality (Def. 2.2, hence Def. 2.1(2)) and Monotonicity:** Every term function $t_{H_4}(\rho)$ is monotone in $\rho$ (by structural induction, since $+, \cdot, \mu$ are monotone, or directly from Corollary 2). Moreover, since $\mu(f)$ depends only on the pointwise function $f : H_4 \to H_4$ and is monotone in $f$, whenever $t_{H_4}(\rho[x \mapsto v]) \le t'_{H_4}(\rho[x \mapsto v])$ for all $v \in H_4$ we have $(\mu x. t)_{H_4}(\rho) \le (\mu x. t')_{H_4}(\rho)$ (and similarly for equality). Thus $H_4$ is a strong ordered $\mu$-semiring.

### 3.3 Conway Identities (3) and (4) (Def. 2.5)
- **Diagonal identity (4):** Let $s$ be any term, $x, y \in X$, and $\rho \in H_4^X$. If $x = y$, putting $c := (\mu x. s)_{H_4}(\rho)$ gives $(\mu x. \mu x. s)_{H_4}(\rho) = \mu(\mathrm{const}_c) = c = (\mu x. s[x/x])_{H_4}(\rho)$, since $\mu(\mathrm{const}_c) = c$ for every $c \in H_4$. Now assume $x \neq y$. By Corollary 2, write $H(u, v) := s_{H_4}(\rho[x \mapsto u, y \mapsto v]) = \sum_{i=0}^2 \sum_{j=0}^2 c_{ij} u^i v^j$ with $c_{ij} \in H_4$. Put $D(u) := H(u, u)$ and $M(u) := \mu(v \mapsto H(u, v))$.
  - $D(0) = c_{00}$, and $D(a) = c_{00} + (c_{10} + c_{01}) a + \infty \cdot (c_{20} + c_{11} + c_{02} + c_{21} + c_{12} + c_{22})$.
  - By Claim 1, with $p_j(u) := c_{0j} + c_{1j} u + c_{2j} u^2$, we have $M(u) = p_0(u) \cdot (1 + p_1(u)^2 + \infty p_2(u))$.
    - Thus $M(0) = c_{00} (1 + c_{01}^2 + \infty c_{02})$.
    - And $M(a) = (c_{00} + c_{10} a + \infty c_{20})(1 + c_{01}^2 + \infty c_{11} + \infty c_{21} + \infty c_{02} + \infty c_{12} + \infty c_{22})$ (using $(c_{01} + c_{11} a + \infty c_{21})^2 = c_{01}^2 + \infty c_{11} + \infty c_{21}$ and $\infty(c_{02} + c_{12} a + \infty c_{22}) = \infty(c_{02} + c_{12} + c_{22})$).
  - Compare $\mu(D)$ and $\mu(M)$:
    - If $c_{00} = 0$: $D(0) = 0$ and $M(0) = 0$, so $\mu(D) = 0 = \mu(M)$.
    - If $c_{00} = \infty$: $D(0) = \infty$ and $M(0) = \infty$, so $\mu(D) = \infty = \mu(M)$.
    - If $c_{00} \in \{1, a\}$: let $E$ be the condition
      $$c_{10} \ge a \;\lor\; c_{01} \ge a \;\lor\; \max(c_{20}, c_{11}, c_{02}, c_{21}, c_{12}, c_{22}) \ge 1.$$
      Note $D(0) = c_{00} \in \{1, a\}$ and $M(0) = c_{00}(1 + c_{01}^2 + \infty c_{02}) \ge c_{00} \ge 1$. If $E$ holds, then $D(a) = \infty$ (with $D(0) \in \{1, a\}$, so $\mu(D) = \infty$), and either $c_{01} \ge a$ or $c_{02} \ge 1$ (giving $M(0) = \infty$) or else $c_{10} \ge a$ or $\max(c_{20}, c_{11}, c_{21}, c_{12}, c_{22}) \ge 1$ (giving $M(a) = \infty$ since $c_{00} \ge 1$, together with $M(0) \ge 1$); hence $\mu(M) = \infty$. If $E$ fails, then $c_{01}, c_{10} \le 1$ and all six remaining coefficients are $0$, so $D(a) = \max(c_{00}, c_{10} a, c_{01} a) \le a$, $M(0) = c_{00}$, and $M(a) = \max(c_{00}, c_{10} a) \le a$; hence $\mu(D) = c_{00} = \mu(M)$.
  (This identity in fact holds on all $24{,}696$ monotone binary functions $H : H_4^2 \to H_4$ and is also verified exhaustively in [`verify.py`](verify.py).)

- **Composition identity (3):** For any terms $t, t'$, variable $x$, and environment $\rho$, by Corollary 2 let $f(v) := t_{H_4}(\rho[x \mapsto v])$ and $g(v) := t'_{H_4}(\rho[x \mapsto v])$, so $f, g \in \mathcal{U}$. We need $\mu(f \circ g) = f(\mu(g \circ f))$ for all $f, g \in \mathcal{U}$. Write $f(v) = p_0 + p_1 v + p_2 v^2$ and $g(v) = q_0 + q_1 v + q_2 v^2$, and note the exact characterization of $\mu(f \circ g)$:
  $$\mu(f \circ g) = \begin{cases} 0 & \text{if } f(q_0) = 0, \\ f(q_0) & \text{if } f(q_0) \in \{1, a\} \text{ and } f(g(a)) \le a, \\ \infty & \text{if } f(q_0) = \infty, \text{ or } \big(f(q_0) \in \{1, a\} \text{ and } f(g(a)) = \infty\big), \end{cases}$$
  and similarly for $\beta := \mu(g \circ f)$. Notice we can verify $\mu(f \circ g) = f(\mu(g \circ f))$ cleanly by cases on $f(q_0)$ and $g(p_0)$ (and exhaustively for all $15 \times 15 = 225$ pairs $(f, g) \in \mathcal{U}^2$ in [`verify.py`](verify.py)):
  - *Case 1: $f(q_0) = 0$.* Then $p_0 = 0$ (since $p_0 \le f(q_0)$), so $g(p_0) = q_0$. Also $f(q_0) = 0$ gives either $q_0 = 0$ (so $\beta = 0$ and $f(\beta) = f(0) = p_0 = 0$) or $q_0 \ge 1$ and $p_1 = p_2 = 0$ (so $f \equiv 0$ and $f(\beta) = 0$). In both cases $\mu(f \circ g) = 0 = f(\beta)$.
  - *Case 2: $f(q_0) \in \{1, a\}$ and $f(g(a)) \le a$.* Then $\mu(f \circ g) = f(q_0) \in \{1, a\}$. Note $p_0 \le f(q_0) \le a$.
    - Subcase 2a: $g(p_0) = 0$. Then $q_0 = 0$, so $\beta = 0$ and $f(\beta) = f(0) = p_0$. Since $f(0) \le f(q_0)$ and $q_0 = 0$, $f(0) = f(q_0)$! Thus $f(\beta) = f(q_0)$.
    - Subcase 2b: $g(p_0) \in \{1, a\}$. Check $g(f(a))$: since $f(g(a)) \le a$ and $g(a) \ge a$ (if $q_1 \ge 1$ or $q_2 \ge 1$ or $q_0 \ge a$), we check whether $g(f(a))$ can be $\infty$:
      - If $q_2 \ge 1$: then $g(a) = \infty$, so $f(\infty) \le a$, which forces $p_1 = p_2 = 0$ (i.e., $f \equiv p_0$), so $f(\beta) = p_0 = f(q_0)$!
      - If $q_1 \ge a$: then $g(a) = \infty$, again forcing $f \equiv p_0$, so $f(\beta) = p_0 = f(q_0)$!
      - If $q_2 = 0$ and $q_1 \le 1$: then $g(v) = q_0 + q_1 v$.
        - If $q_1 = 0$: $g \equiv q_0$, so $\beta = q_0$ and $f(\beta) = f(q_0)$!
        - If $q_1 = 1$: $g(v) = q_0 + v$ (with $q_0 \le a$ since $q_0 \le g(p_0) \le a$). Then $f(g(a)) = f(a) \le a$ (so $p_2 = 0$ and $p_1 \le 1$), whence $f(v) = p_0 + p_1 v$, $g(f(a)) = q_0 + p_0 + p_1 a \le a$, so $\beta = g(p_0) = q_0 + p_0$, and $f(\beta) = p_0 + p_1(q_0 + p_0) = p_0 + p_1 q_0 = f(q_0)$ (since $p_1 \le 1 \implies p_1 p_0 \le p_0$)!
    - Subcase 2c: $g(p_0) = \infty$. Then $\beta = \infty$, and either $q_0 = \infty$ (contradicting $f(q_0) \le a$ unless $f \equiv p_0$, in which case $f(\infty) = p_0 = f(q_0)$), or $p_0 \ge 1$ and $q_2 \ge 1$ or $q_1 \ge a$ (all forcing $g(a) = \infty$, hence $f(\infty) \le a$, hence $f \equiv p_0$, so $f(\infty) = p_0 = f(q_0)$)!
  - *Case 3: $f(q_0) = \infty$, or ($f(q_0) \in \{1, a\}$ and $f(g(a)) = \infty$).* Then $\mu(f \circ g) = \infty$.
    - If $f(q_0) = \infty$: since $\beta \ge g(p_0) \ge q_0$ (as $g(p_0) \ge q_0$ and $\mu(h) \ge h(0)$ for every $h \in \mathcal{U}$!), monotonicity of $f$ gives $f(\beta) \ge f(q_0) = \infty$, so $f(\beta) = \infty$!
    - If $f(q_0) \in \{1, a\}$ and $f(g(a)) = \infty$: then $f$ is not constant (so $p_1 \ge 1$ or $p_2 \ge 1$), and $f(\max(q_0, q_1 a, \infty q_2)) = \infty$.
      - If $q_2 \ge 1$ or $q_1 \ge a$: then $g(a) = \infty$.
        - If $p_0 = 0$: since $f(q_0) \ge 1$ (Case 1 is excluded), we must have $q_0 \ge 1$, whence $g(p_0) = q_0 \ge 1$. Moreover $f(a) \ge a$ (since $p_1 \ge 1$ or $p_2 \ge 1$), so $g(f(a)) \ge g(a) = \infty$. Hence $\beta = \infty$ and $f(\beta) = f(\infty) = \infty$.
        - If $p_0 \ge 1$: since $q_2 \ge 1$ or $q_1 \ge a$, we have $g(1) = q_0 + q_1 + q_2 \ge 1$ and hence $g(p_0) \ge g(1) \ge 1$. Moreover $f(a) \ge \max(p_1 a, \infty p_2) \ge a$ (since $p_1 \ge 1$ or $p_2 \ge 1$), so $g(f(a)) \ge g(a) = \infty$. Hence $\beta = \infty$ and $f(\beta) = f(\infty) = \infty$.
      - If $q_2 = 0$ and $q_1 \le 1$: then $g(a) = \max(q_0, q_1 a)$. Since $f(q_0) \le a$ and $f(g(a)) = \infty$, we must have $q_1 = 1$, $q_0 \le a$, and $f(a) = \infty$ (i.e., $p_2 \ge 1$ or $p_1 \ge a$). Then $g(f(a)) = g(\infty) = \infty$. Since $f(q_0) \ge 1$ and $f(0) = p_0$: if $p_0 \ge 1$ then $g(p_0) = q_0 + p_0 \ge 1$, so $\beta = \infty$ and $f(\beta) = f(\infty) = \infty$; if $p_0 = 0$ then $q_0 \ge 1$ (else $f(q_0) = 0$), so $g(p_0) = q_0 \ge 1$, so $\beta = \infty$ and $f(\beta) = f(\infty) = \infty$!

Every single case holds! Thus **(3)** and **(4)** hold for all terms $t, t'$ and all variables $x, y$, so $H_4$ is a **Conway $\mu$-semiring**.

*(Remark: In particular, setting $t' = x$ in (3) yields the fixed-point equation $\mu(f) = f(\mu(f))$ for every $f \in \mathcal{U}$, which is also immediate from Claim 1.)*

### 3.4 Equations (10), (11), (12) and $1^* = 1^{**}$ (Def. 4.1)
For any $x, y \in H_4$, apply Claim 1 to $z \mapsto x z + y$ ($p_0 = y$, $p_1 = x$, $p_2 = 0$):
$$\mu z.(xz + y) \;=\; y \cdot (1 + x^2).$$
Setting $y = 1$ gives $x^r = 1 + x^2$, i.e.,
$$0^* = 1, \qquad 1^* = 1, \qquad a^* = \infty, \qquad \infty^* = \infty.$$
By commutativity of multiplication, $\mu z.(zx + y) = y \cdot (1 + x^2) = \mu z.(xz + y)$, so $x^\ell = x^r = x^*$ (**equation (12)**), $\mu z.(xz + y) = x^r y$ (**equation (10)**), and $\mu z.(zx + y) = y x^\ell$ (**equation (11)**).

Hence $H_4$ is an **algebraic Conway semiring**. Moreover,
$$1^* \;=\; 1 + 1^2 \;=\; 1, \qquad 1^{**} \;=\; 1^* \;=\; 1,$$
so $H_4$ satisfies **$1^* = 1^{**}$**.

*(Also note: $1^* = n^* = 1^* + 1 = 1^* \cdot 1^* = 1^{**} = 1$ for all $n \ge 1$, and $0^* = 1$.)*

---

## 4. Refutation of Initiality of $\mathbb{N}_\infty$

Consider the closed $\mu$-term
$$t \;:=\; \mu x.(x \cdot x + 1).$$
1. In $\mathbb{N}_\infty$, $t_{\mathbb{N}_\infty} = \infty = 1^*_{\mathbb{N}_\infty}$ (by Lemma 7.8 of `BRICS-RS-02-46`, or directly since $\infty$ is the least fixed point of $x \mapsto x^2 + 1$ in $\mathbb{N}_\infty$).
2. In $H_4$, applying Claim 1 with $p_0 = 1$, $p_1 = 0$, $p_2 = 1$ yields
   $$t_{H_4} \;=\; 1 \cdot (1 + 0^2 + \infty \cdot 1) \;=\; \infty,$$
   whereas $1^*_{H_4} = \mu z.(1 \cdot z + 1)_{H_4} = 1$.
3. Suppose for contradiction that there existed a $\mu$-semiring morphism $h : \mathbb{N}_\infty \to H_4$. Since $h$ commutes with all closed term interpretations, we would have
   $$1 \;=\; 1^*_{H_4} \;=\; h(1^*_{\mathbb{N}_\infty}) \;=\; h(\infty) \;=\; h(t_{\mathbb{N}_\infty}) \;=\; t_{H_4} \;=\; \infty,$$
   a contradiction (since $1 \neq \infty$ in $H_4$).

Therefore **no** morphism of algebraic Conway semirings $\mathbb{N}_\infty \to H_4$ exists, so $\mathbb{N}_\infty$ is **not** initial in the class of all algebraic Conway semirings satisfying $1^* = 1^{**}$. This answers **Problem 8.3** of `BRICS-RS-02-46` in the negative. $\blacksquare$

---

## 5. Verification

[`verify.py`](verify.py) (pure Python stdlib, zero floats, zero banned operators, AST-self-audited) exhaustively verifies:
1. All semiring axioms on $H_4$ (commutativity, associativity, distributivity, identities, idempotence, $x^3 = x^2$).
2. Monotonicity of $\mu$ on all $256^2 = 65{,}536$ pairs of arbitrary unary functions $H_4 \to H_4$ (including all 35 monotone ones), $\mu(f) \ge f(0)$, $\mu(\mathrm{const}_c) = c$, and the exact polynomial identity ($\star$) on all $4^3 = 64$ triples $(p_0, p_1, p_2) \in H_4^3$.
3. Closure of $\mathcal{U}$ ($|\mathcal{U}| = 15$) under $+, \cdot$, and composition, fixed-point equation (5) on all 15 functions in $\mathcal{U}$, composition identity (3) on all $15^2 = 225$ pairs in $\mathcal{U}^2$.
4. Diagonal identity (4) on all $15^3 = 3{,}375$ coefficient-function triples $(p_0, p_1, p_2) \in \mathcal{U}^3$ (yielding all $204$ distinct binary polynomial functions $H_4^2 \to H_4$), as well as all $24{,}696$ monotone binary functions $H_4^2 \to H_4$.
5. Parameter equations (10)–(12) on all $4^2 = 16$ pairs $(x, y) \in H_4^2$, $1^* = 1^{**} = 1$, Propositions 4.2 (21)–(27) and 4.3 (28)–(29), and Theorem 5.8 (40) ($T^r = T^*$, via left pairing `mu_vec2`) on all $4^4 = 256$ $2 \times 2$ matrices over $H_4$.
6. The separation witness: $(\mu x.(x^2 + 1))_{H_4} = \infty \neq 1 = 1^*_{H_4}$ and $(\mu x. x^*)_{H_4} = \infty \neq 1 = 1^*_{H_4}$, plus a genuine check of the 16-element truncated non-idempotent product $C_4 \times H_4$ (where $C_4 = \{0, 1, 2, \infty\}$ has capped $+, \cdot$ and least pre-fixed point $\mu$, verifying $C_4$'s semiring/order/least-pre-fixed-point axioms, 4 distinct product numerals $(0, 0), (1, 1), (2, 1), (\infty, 1)$ (encoded with $\infty = 3$), $1^* = 1^{**} = (\infty, 1)$, and $\mu x.(x^2 + 1) = (\infty, \infty) \neq 1^*$).

---

## 6. Scope & Non-Claims

- **Internal proof and audit only:** This write-up has undergone internal checking and exact finite verification, not external peer review and not mechanization in Lean 4 or another proof assistant.
- **Primary source inspected:** The problem statement and definitions were checked directly against `BRICS-RS-02-46` (December 2002); the *APAL* 2005 journal version (`doi:10.1016/j.apal.2004.10.008`, pp. 173–203) was checked via bibliographic metadata only (its full text was not inspected).
- **Stronger algebraic classes not claimed:** $H_4$ is **not** a Park $\mu$-semiring or an algebraically complete semiring (Park induction fails at $1^2 + 1 \le 1$ since $\mu x.(x^2 + 1) = \infty \not\le 1$, consistent with Corollary 7.3 of `BRICS-RS-02-46`). Neither $H_4$ nor $C_4 \times H_4$ is claimed to satisfy the Bloom–Ésik commutative/iteration identities for $\mu$ or to be minimal over all closed separating $\mu$-terms.
- **Other problems untouched:** Problems 8.1, 8.2, 8.4, and 8.5 of `BRICS-RS-02-46` are not addressed.
