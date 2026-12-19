# Disproof of Živný–Cohen–Jeavons Conjecture 20 for All `k ≥ 5`

## Conjecture Statement (`arXiv:0811.1885v1`, `main.tex` L1188–1190; *DAM* 2009, Conjecture 20)

> **Conjecture 20.** *For all $k$, $\Gamma_{\sf sub, k} \cap \langle \Gamma_{\sf sub, 2} \rangle = \mathrm{Cone}(\Gamma_{\sf fans, k})$.*

Here, on the Boolean lattice $D = \{0, 1\}$:
- $\Gamma_{\sf sub, k}$ is the set of finite-valued submodular functions $f : \{0, 1\}^k \to \mathbb{R}$, i.e., $f(x \wedge y) + f(x \vee y) \le f(x) + f(y)$ for all $x, y \in \{0, 1\}^k$.
- $\langle \Gamma_{\sf sub, 2} \rangle$ is the set of functions expressible as $f(x) = \min_{y \in \{0, 1\}^m} \phi'(x, y) + \kappa$ for some $\phi' \in \mathrm{Cone}(\Gamma_{\sf sub, 2})$ (a nonnegative linear combination of binary submodular functions on $\{x_1, \dots, x_k, y_1, \dots, y_m\}$) and $\kappa \in \mathbb{R}$.
- $\Gamma_{\sf fans, k}$ (`def:upperfan`, L515–556) consists of all **upper fans** and **lower fans** on $\{0, 1\}^k$:
  - For an antichain $F = \{a_1, \dots, a_m\} \subseteq \{0, 1\}^k$ such that all pairs of distinct elements in $F$ share the same join $v = \bigvee F$ (allowing $F = \emptyset$, yielding the constant $-2$, and $|F| = 1$, yielding $-2$ if $x \ge a_1$ and $0$ otherwise),
    $$\phi_F(x) := \begin{cases} -2 & \text{if } x \ge v, \\ -1 & \text{if } x \not\ge v \text{ and } \exists i,\, x \ge a_i, \\ 0 & \text{otherwise.} \end{cases}$$
  - For an antichain $G = \{a_1, \dots, a_m\} \subseteq \{0, 1\}^k$ such that all pairs of distinct elements in $G$ share the same meet $u = \bigwedge G$, the dual lower fan $\phi_G(x) := \phi_{1 - G}(1 - x)$ takes value $-2$ if $x \le u$, $-1$ if $x \not\le u$ and $\exists i,\, x \le a_i$, and $0$ otherwise.
- $\mathrm{Cone}(\Gamma_{\sf fans, k}) := \{\sum_{r=1}^R \alpha_r \phi_r : R \ge 1,\; \phi_r \in \Gamma_{\sf fans, k},\; \alpha_r \ge 0\}$.

*(Our counterexample $f^*_k$ fails to lie even in $\mathrm{Cone}(\Gamma_{\sf fans, k}) + \mathrm{Mod}_k$, where $\mathrm{Mod}_k$ is the space of all modular/affine functions $c_0 + \sum_{i=1}^k c_i x_i$, covering both literal $\mathrm{Cone}(\Gamma_{\sf fans, k})$ and the "up to additive constants/linear terms" reading.)*

---

## Theorem 1 (Counterexample at the Exact Minimum Arity `k = 5`, and for All `k ≥ 5`)

Define $f^* : \{0, 1\}^5 \to \mathbb{R}$ by
$$f^*(x_1, x_2, x_3, x_4, x_5) := -x_5 \cdot \max\bigl(0,\; x_1 + x_2 + x_3 + x_4 - 1\bigr).$$
For every integer $k \ge 5$, define $f^*_k : \{0, 1\}^k \to \mathbb{R}$ by $f^*_k(x_1, \dots, x_k) := f^*(x_1, \dots, x_5)$. Then for every $k \ge 5$:
$$f^*_k \in \Gamma_{\sf sub, k} \cap \langle \Gamma_{\sf sub, 2} \rangle, \qquad \text{yet} \qquad f^*_k \notin \mathrm{Cone}(\Gamma_{\sf fans, k}) + \mathrm{Mod}_k.$$
*(Conjecture 20 holds for $k \le 4$ by Promislow–Young 2005 and `0811.1885` Theorem 19, so $k = 5$ is the exact minimum counterexample arity.)*

---

## Proof

### Step 1: $f^*_k \in \langle \Gamma_{\sf sub, 2} \rangle$ (with just 1 auxiliary variable and finite weights)

Consider the finite-valued quadratic pseudo-Boolean function on $\{0, 1\}^{k+1}$ (with one auxiliary variable $y \in \{0, 1\}$):
$$g(x_1, \dots, x_k, y) := y(5 - x_1 - x_2 - x_3 - x_4 - 4 x_5) = 5 y - y x_1 - y x_2 - y x_3 - y x_4 - 4 y x_5.$$
Every term depends on at most two variables, and every quadratic term has negative coefficient ($-1$ or $-4$): explicitly, $5y$ is modular (hence binary submodular, e.g., $5y + 0 \cdot x_1$), and each $-c\, y x_i$ ($c \in \{1, 4\}$) is a nonnegative multiple of the binary submodular function $-y x_i$ (whose second difference is $(-1) - 0 - 0 + 0 = -1 \le 0$). Thus $g \in \mathrm{Cone}(\Gamma_{\sf sub, 2})$ (using only finite-valued functions, zero $\infty$-valued relations).

For any $x \in \{0, 1\}^k$, let $w := x_1 + x_2 + x_3 + x_4 \in \{0, 1, 2, 3, 4\}$. Evaluating $\min_{y \in \{0, 1\}} g(x, y) = \min(0,\, 5 - w - 4 x_5)$:
- If $x_5 = 0$: $5 - w \ge 1 > 0$, so the minimum is $0 = f^*(x)$.
- If $x_5 = 1$: $5 - w - 4 = 1 - w$, so the minimum is $\min(0, 1 - w) = -\max(0, w - 1) = f^*(x)$.

Hence $f^*_k(x) = \min_{y \in \{0, 1\}} g(x, y) \in \langle \Gamma_{\sf sub, 2} \rangle$.

### Step 2: $f^*_k \in \Gamma_{\sf sub, k}$

Since $f^*_k$ is finite-valued and expressible over $\Gamma_{\sf sub, 2}$, submodularity is preserved immediately because $\langle \wedge, \vee \rangle$ is a multimorphism of $\Gamma_{\sf sub, 2}$ (`0811.1885`, §2.1): for all $x, x' \in \{0, 1\}^k$, picking optimal $y, y' \in \{0, 1\}$ for $g(x, y) = f^*_k(x)$ and $g(x', y') = f^*_k(x')$,
$$f^*_k(x \wedge x') + f^*_k(x \vee x') \le g(x \wedge x', y \wedge y') + g(x \vee x', y \vee y') \le g(x, y) + g(x', y') = f^*_k(x) + f^*_k(x').$$
(Verified also by direct check on all $32^2 = 1{,}024$ pairs of $\{0, 1\}^5$ in `verify.py`.)

### Step 3: $f^* \notin \mathrm{Cone}(\Gamma_{\sf fans, 5}) + \mathrm{Mod}_5$ (Exact $S_4$-Symmetric Farkas Certificate)

Define the integer-valued weight function $\tilde{\lambda} : \{0, 1\}^5 \to \mathbb{Z}$ by
$$\tilde{\lambda}(x_1, x_2, x_3, x_4, x_5) := \frac{12\, W(x_5,\; x_1 + x_2 + x_3 + x_4)}{\binom{4}{x_1 + x_2 + x_3 + x_4}},$$
where $W : \{0, 1\} \times \{0, 1, 2, 3, 4\} \to \mathbb{Z}$ is given by:

| $w = x_1 + x_2 + x_3 + x_4$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| $W(0, w)$ | $-1$ | $-1$ | $+4$ | $-1$ | $-1$ |
| $W(1, w)$ | $+1$ | $-4$ | $+4$ | $0$ | $-1$ |
| Per-point $\tilde{\lambda}(0, w)$ | $-12$ | $-3$ | $+8$ | $-3$ | $-12$ |
| Per-point $\tilde{\lambda}(1, w)$ | $+12$ | $-12$ | $+8$ | $0$ | $-12$ |

Since $\binom{4}{w} \in \{1, 4, 6\}$ divides $12$ for all $w \in \{0, 1, 2, 3, 4\}$, every $\tilde{\lambda}(x)$ is an integer, and for each $(z, w)$ the sum of $\tilde{\lambda}(x)$ over all $\binom{4}{w}$ points with $(x_5, w)$ equals $12\, W(z, w)$.

1. **Vanishing on all modular (affine) functions:**
   - $\sum_{x : x_5 = 0} \tilde{\lambda}(x) = 12(-1 - 1 + 4 - 1 - 1) = 0$.
   - $\sum_{x : x_5 = 1} \tilde{\lambda}(x) = 12(1 - 4 + 4 + 0 - 1) = 0$.
   Hence $\sum_x \tilde{\lambda}(x) = 0$ and $\sum_x \tilde{\lambda}(x) x_5 = 0$.
   - For each $i \in \{1, 2, 3, 4\}$, by $S_4$-symmetry of $\tilde{\lambda}$,
     $$\sum_x \tilde{\lambda}(x) x_i = \frac{1}{4}\sum_{z \in \{0, 1\}} \sum_{w=0}^4 w \cdot 12\, W(z, w) = 3\bigl((-1 + 8 - 3 - 4) + (-4 + 8 + 0 - 4)\bigr) = 0.$$
   Thus $\langle \tilde{\lambda}, \ell \rangle = 0$ for every $\ell \in \mathrm{Mod}_5$.

2. **Strictly negative on $f^*$:**
   Since $f^*(x) = 0$ when $x_5 = 0$ and $f^*(x) = -\max(0, w - 1)$ when $x_5 = 1$,
   $$\langle \tilde{\lambda}, f^* \rangle = 12\bigl(1 \cdot 0 + (-4) \cdot 0 + 4 \cdot (-1) + 0 \cdot (-2) + (-1) \cdot (-3)\bigr) = 12(-4 + 3) = -12 < 0.$$

3. **Nonnegative on every fan $\phi \in \Gamma_{\sf fans, 5}$:**
   We verify $\langle \tilde{\lambda}, \phi \rangle \ge 0$ for every upper fan and every lower fan on $\{0, 1\}^5$ (all $925$ distinct functions — $463$ upper fans and $463$ lower fans sharing the constant $-2$, comprising $111$ distinct $S_4$-orbit class-sum vectors; exact zero-float integer check in `verify.py`, taking $< 0.2$s).

   *(Cross-check note: In fact $\tilde{\lambda}$ equals $12$ times the $S_4$-average of the even simpler $\{-1, 0, +1\}$-valued certificate $\lambda_0 \in \{-1, 0, +1\}^{32}$ recorded in `verify.py`, which also satisfies $\langle \lambda_0, 1 \rangle = \langle \lambda_0, x_i \rangle = 0$, $\langle \lambda_0, f^* \rangle = -1$, and $\langle \lambda_0, \phi \rangle \ge 0$ for all $\phi \in \Gamma_{\sf fans, 5}$.)*

   If $f^* = \sum_{r=1}^R \alpha_r \phi_r + \ell$ with $\alpha_r \ge 0$, $\phi_r \in \Gamma_{\sf fans, 5}$, and $\ell \in \mathrm{Mod}_5$, then taking the inner product with $\tilde{\lambda}$ yields
   $$-12 = \langle \tilde{\lambda}, f^* \rangle = \sum_{r=1}^R \alpha_r \underbrace{\langle \tilde{\lambda}, \phi_r \rangle}_{\ge 0} + \underbrace{\langle \tilde{\lambda}, \ell \rangle}_{= 0} \ge 0,$$
   a contradiction! Hence $f^* \notin \mathrm{Cone}(\Gamma_{\sf fans, 5}) + \mathrm{Mod}_5$.

### Step 4: Extension to All $k \ge 5$

For any integer $k \ge 5$, define the restriction operator $(R\psi)(x_1, \dots, x_5) := \psi(x_1, \dots, x_5, 0, \dots, 0)$. Clearly $R(f^*_k) = f^*$ and $R(\mathrm{Mod}_k) = \mathrm{Mod}_5$. We claim that for every $\phi \in \Gamma_{\sf fans, k}$, we have $R\phi \in \mathrm{Cone}(\Gamma_{\sf fans, 5}) \cup \{0\}$:

- **Constant ($F = \emptyset$):** $R(-2) = -2 \in \Gamma_{\sf fans, 5}$.
- **Single-element upper fan ($F = \{a\}$):** if $a|_{6..k} \ne 0$, then $(x, 0) \ge a$ never holds so $R\phi_F = 0$; else $R\phi_F = \phi_{\{a|_{1..5}\}} \in \Gamma_{\sf fans, 5}$.
- **Single-element lower fan ($G = \{a\}$):** since $(x, 0) \le a \iff x \le a|_{1..5}$, $R\phi_G = \phi_{\{a|_{1..5}\}} \in \Gamma_{\sf fans, 5}$.
- **Upper fan with $|F| \ge 2$ (common pairwise join $v = \bigvee F$):** let $F' := \{a|_{1..5} : a \in F,\; a|_{6..k} = 0\}$.
  - If $|F'| = 0$: neither $(x, 0) \ge a$ (for any $a \in F$) nor $(x, 0) \ge v$ ever holds, so $R\phi_F = 0$.
  - If $|F'| = 1$, say $F' = \{a_1'\}$: since $|F| \ge 2$, some $a_2 \in F$ has $a_2|_{6..k} \ne 0$, so $v|_{6..k} \ne 0$ and $(x, 0) \ge v$ never holds. Thus $(R\phi_F)(x) = -1$ if $x \ge a_1'$ and $0$ otherwise, i.e., $R\phi_F = \frac{1}{2}\phi_{\{a_1'\}} \in \mathrm{Cone}(\Gamma_{\sf fans, 5})$.
  - If $|F'| \ge 2$: pick distinct $a_1, a_2 \in F$ with $a_1|_{6..k} = a_2|_{6..k} = 0$. Then $v = a_1 \vee a_2$ also has $v|_{6..k} = 0$, so $F'$ is an antichain in $\{0, 1\}^5$ with every pair having join $v' := v|_{1..5}$, and $R\phi_F = \phi_{F'} \in \Gamma_{\sf fans, 5}$.
- **Lower fan with $|G| \ge 2$ (common pairwise meet $u = \bigwedge G$):** let $u' := u|_{1..5}$ and $a' := a|_{1..5}$ for each $a \in G$. For all distinct $a, b \in G$, $a' \wedge b' = (a \wedge b)|_{1..5} = u'$, so the sets $a' \setminus u'$ are pairwise disjoint. Let $G' := \{a' : a \in G,\; a' \ne u'\}$; then the elements of $G'$ are pairwise distinct and incomparable, with every pair having meet $u'$. Note $(x, 0) \le a \iff x \le a'$ and $(x, 0) \le u \iff x \le u'$.
  - If $|G'| = 0$: every $a' = u'$, so $(R\phi_G)(x) = -2$ if $x \le u'$ and $0$ otherwise, i.e., $R\phi_G = \phi_{\{u'\}} \in \Gamma_{\sf fans, 5}$.
  - If $|G'| = 1$, say $G' = \{a_1'\}$: since $u' < a_1'$, $(R\phi_G)(x)$ equals $-2$ if $x \le u'$, $-1$ if $x \le a_1' \land x \not\le u'$, and $0$ otherwise; thus $R\phi_G = \frac{1}{2}\phi_{\{u'\}} + \frac{1}{2}\phi_{\{a_1'\}} \in \mathrm{Cone}(\Gamma_{\sf fans, 5})$.
  - If $|G'| \ge 2$: any $a \in G$ with $a' = u'$ affects no $x \not\le u'$, so $R\phi_G = \phi_{G'} \in \Gamma_{\sf fans, 5}$.

Consequently, if $f^*_k \in \mathrm{Cone}(\Gamma_{\sf fans, k}) + \mathrm{Mod}_k$, applying $R$ would yield $f^* \in \mathrm{Cone}(\Gamma_{\sf fans, 5}) + \mathrm{Mod}_5$, contradicting Step 3. $\square$
