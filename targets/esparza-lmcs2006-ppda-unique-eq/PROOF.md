# Unique-Solution Modification of Probabilistic Pushdown Automata Equation Systems

## Summary of Results

We give a multi-part resolution of the open question in Section 3 (p. 9) of Esparza, Kučera, and Mayr (*Logical Methods in Computer Science* **2**(1:2), 2006, pp. 1–31; `doi:10.2168/LMCS-2(1:2)2006`, `arXiv:cs/0508003v5`, `Zbl 1126.68053`), asking whether the monotone quadratic equation system $x = P(x)$ of Theorem 3.5 (p. 10) for a probabilistic pushdown automaton (pPDA) *"can be further modified so that they have a unique solution"*:

| Formulation | Answer | Statement & Novelty Status |
| :--- | :---: | :--- |
| **(1) Exact Theorem 3.5 format:** same variables $\mathcal{V}$, one equation $v = Q_v(x)$ per variable with $Q_v \in \mathbb{Q}_{\ge 0}[\mathcal{V}]$, $\deg(Q_v) \le 2$ | **NO** | **Theorem A** *(novel)* — 2-symbol supercritical pBPA $\Delta_0$ (lifts to full 4-variable system retaining $\langle X,\bullet\rangle=\langle Y,\bullet\rangle=0$) |
| **(2) Row-sum constraints on $\mathcal{D}$** & unconditional auxiliary slack $R_{pX}(x)+\sigma_{pX}=1-q_{pX}$ | **YES** *(outside Thm. 3.5 format)* | **Theorem B(1)** *(prior art: Etessami & Yannakakis `[EY12]`, ACM TOCL 2012, Thm. 18 — **not** claimed novel)*; **Theorem B(2)(i)** *(immediate corollary after mandatory $0$-variable pre-elimination + `[EY12]` Lem. 35)* |
| **(3) Same variables $\mathcal{V}$, non-monotone $\mathbb{Q}$-polynomials** | **YES** *(on $\Delta_0$ in $\mathbb{R}^2$; in $\mathcal{D}$ for isolated boundary)* | **Theorem B(2)(ii)** — explicit $g_1 = g_3 = 0$ on $\Delta_0$ has unique real root in $\mathbb{R}^2$ |
| **(4) Auxiliary variables in $[0, 1]$, monotone quadratic** ($Q_i \in \mathbb{Q}_{\ge 0}$, $\deg \le 2$) | **YES** *on $\Delta_0$* *(general case open)* | **Theorem C** *(novel)* — 5-variable monotone quadratic system with unique fixed point in $[0, 1]^5$ (strictly convex $q(y) - y$, $Q_y(\mathbf{1}) = 97/100 < 1$, other four rows sum to $1$) |

> **Prior-Art Credit (`[EY12]`):** Theorem B(1)'s row-sum uniqueness characterization on the row-substochastic polytope $\mathcal{D}$ is **prior art** due to K. Etessami and M. Yannakakis, *Model Checking of Recursive Probabilistic Systems*, *ACM Trans. Comput. Log.* **13**(2), Article 12, 2012 (`doi:10.1145/2159531.2159534`), **Theorem 18 ("Unique Fixed Point Theorem")** and **Lemma 35** (as cited by Pontiggia, Bartocci, and Chiari, *ACM TOCL* **27**(4), Article 24, Sept. 2026, `arXiv:2404.03515`, p. 26; direct `[EY12]` PDF is ACM-paywalled). Theorem B(1) is included here only as a self-contained prerequisite for Theorem B(2) and is **not** claimed as a new result. Our novel contributions are **Theorem A** and **Theorem C**.

---

## 1. Theorem A — Impossibility of Same-Variable Monotone Quadratic Modification

**Theorem A.** *Consider the 1-state, 2-symbol supercritical pBPA $\Delta_0$ with rules*
$$X \xrightarrow{2/3} YY, \qquad X \xrightarrow{1/3} \varepsilon, \qquad Y \xrightarrow{3/4} XX, \qquad Y \xrightarrow{1/4} \varepsilon.$$
*Its termination probabilities $(x^*, y^*) := ([X, \varepsilon], [Y, \varepsilon]) \in (0, 1)^2$ are the least fixed point of*
$$x = \tfrac{2}{3} y^2 + \tfrac{1}{3}, \qquad y = \tfrac{3}{4} x^2 + \tfrac{1}{4}.$$
1. *There is **no** pair of polynomials $Q_1, Q_2 \in \mathbb{Q}_{\ge 0}[x, y]$ of total degree $\le 2$ such that $(x^*, y^*)$ is the unique solution of $x = Q_1(x, y),\; y = Q_2(x, y)$ in $[0, 1]^2$. Every such pair admits at least one other real solution $(u, v) \in [0, 1]^2 \setminus \{(x^*, y^*)\}$ (with no restriction $Q_i(1, 1) \le 1$, and allowing arbitrary constant, linear, and quadratic terms).*
2. *The same impossibility holds for the full 4-variable Theorem 3.5 system on $(x, y, x_\bullet, y_\bullet) := (\langle X, \varepsilon\rangle, \langle Y, \varepsilon\rangle, \langle X, \bullet\rangle, \langle Y, \bullet\rangle)$ retaining the zero variables $x_\bullet^* = y_\bullet^* = 0$ (e.g., $\mathcal{C}_1 = \Gamma^*, \mathcal{C}_2 = \emptyset$): no quadruple $(Q_x, Q_y, Q_{x_\bullet}, Q_{y_\bullet})$ of degree-$\le 2$ polynomials in $\mathbb{Q}_{\ge 0}[x, y, x_\bullet, y_\bullet]$ has $(x^*, y^*, 0, 0)$ as its unique solution in $[0, 1]^4$.*

### Proof

Set
$$g_1 := 3x - 2y^2 - 1, \qquad g_2 := 4y - 3x^2 - 1, \qquad g_3 := x + y + xy - 1,$$
$p(y) := y^3 + y^2 + 2y - 1$, and $q(x) := 3x^3 + 3x^2 + 5x - 3$.

**Step 1 (Vanishing ideal and degree-$\le 2$ basis).** Direct polynomial identities (verified in `verify.py`) give
$$\begin{aligned}
3g_3 - (1 + y)g_1 &= 2p(y), &
3g_2 + (3x + 2y^2 + 1)g_1 &= -4(y - 1)p(y) = -2(y - 1)(3g_3 - (1 + y)g_1), \\
4g_3 - (1 + x)g_2 &= q(x), &
8g_1 + (4y + 3x^2 + 1)g_2 &= -3(x - 1)q(x).
\end{aligned}$$
By the rational root test ($p(1) = 3,\; p(-1) = -3$), $p(y)$ is irreducible over $\mathbb{Q}$. Moreover, $3p'(y) = (3y + 1)^2 + 5 \ge 5 > 0$ for all $y \in \mathbb{R}$, with $p(0) = -1 < 0$ and $p(1/2) = 3/8 > 0$. Thus $p$ has a unique real root $y^* \in (0, 1/2)$ and a pair of non-real complex-conjugate roots $y_2, \overline{y_2}$. Since $3x = 2y^2 + 1$ determines $x$ as a polynomial in $y$, the quotient $\mathbb{Q}[x, y]/\langle g_1, g_3 \rangle \cong \mathbb{Q}[y]/\langle p(y) \rangle$ is a field of degree $3$ over $\mathbb{Q}$, and $g_2 \in \langle g_1, g_3 \rangle$. Hence $I := I_{\mathbb{Q}}(x^*, y^*) = \langle g_1, g_3 \rangle = \langle g_1, g_2, g_3 \rangle$ is a maximal ideal whose three complex zeros are $(x^*, y^*)$ and two non-real conjugates $(x_2, y_2), (\overline{x_2}, \overline{y_2})$ with $x_i = (2y_i^2 + 1)/3$. Note that $x^* \in (1/3, 1/2)$ and $(x^*, y^*)$ is indeed the least fixed point of $\Delta_0$ (since $g_1 = g_2 = 0$ yields $-4(y - 1)p(y) = 0$, whose only real roots are $(x^*, y^*)$ and $(1, 1)$).

The evaluation map $\mathbb{Q}[x, y]_{\le 2} \to \mathbb{Q}(y^*)$ is surjective (as $1, y^*, y^{*2} = (3x^* - 1)/2$ span $\mathbb{Q}(y^*)$), so $\dim_{\mathbb{Q}} I_{\le 2} = 6 - 3 = 3$. Since $g_1, g_2, g_3$ contain the distinct monomials $y^2, x^2, xy$ uniquely, $\{g_1, g_2, g_3\}$ is a $\mathbb{Q}$-basis of $I_{\le 2}$. Note also that $1, x^*, y^*$ are $\mathbb{Q}$-linearly independent (any nontrivial relation $a + bx^* + cy^* = 0$ substitutes to $(3a + b) + 3cy^* + 2by^{*2} = 0$, contradicting the irreducibility of cubic $p$).

**Step 2 (Exact cone constraints and degenerate cases).** Suppose $Q_1, Q_2 \in \mathbb{Q}_{\ge 0}[x, y]$ have total degree $\le 2$ and satisfy $Q_1(x^*, y^*) = x^*$, $Q_2(x^*, y^*) = y^*$. Write $Q_1 = a_1 + a_2 x + a_3 y + a_4 x^2 + a_5 xy + a_6 y^2$ and $Q_2 = b_1 + b_2 x + b_3 y + b_4 x^2 + b_5 xy + b_6 y^2$ with $a_i, b_i \in \mathbb{Q}_{\ge 0}$. Then $x - Q_1 = c_1 g_1 + c_2 g_2 - t g_3$ and $y - Q_2 = d_1 g_1 + d_2 g_2 - s g_3$ for unique $c_1, c_2, t, d_1, d_2, s \in \mathbb{Q}$.

If $Q_1 \equiv x$ and $Q_2 \equiv y$, every point of $[0, 1]^2$ is a solution. If $Q_1 \equiv x$ and $f := y - Q_2 \not\equiv 0$ (or symmetrically $Q_2 \equiv y$ and $f := x - Q_1 \not\equiv 0$), then $f \in I_{\le 2} \setminus \{0\}$ is a smooth real conic at $(x^*, y^*) \in (0, 1)^2$: indeed, $\nabla f(x, y) = 0$ is a $\mathbb{Q}$-linear system whose zero set in $\mathbb{R}^2$ is either empty, a point in $\mathbb{Q}^2$, or a line with $\mathbb{Q}$-coefficients, none of which can contain $(x^*, y^*)$ because $1, x^*, y^*$ are $\mathbb{Q}$-linearly independent. By the implicit function theorem, $\{f = 0\}$ contains a non-degenerate smooth real arc through $(x^*, y^*)$ lying inside $(0, 1)^2$, giving infinitely many solutions in $[0, 1]^2$.

Assume now that neither $(c_1, c_2, t)$ nor $(d_1, d_2, s)$ is $(0, 0, 0)$. Matching all six monomial coefficients gives:
- For $Q_1$: $c_1 = a_6/2 \ge 0$, $c_2 = a_4/3 \ge 0$, $t = a_5 \ge 0$, $a_1 = c_1 + c_2 - t \ge 0$, $a_2 = 1 - 3c_1 + t \ge 0$, $a_3 = t - 4c_2 \ge 0$, i.e.,
  $$c_1 + c_2 \ge t, \qquad 3c_1 \le 1 + t, \qquad 4c_2 \le t.$$
  In particular, if $t = 0$ then $c_2 = 0$ and $c_1 > 0$; if $t > 0$ then $c_1 \ge \frac{3}{4} t > 0$ and $0 \le c_2 \le \frac{1}{4} t$.
- For $Q_2$: $d_1 = b_6/2 \ge 0$, $d_2 = b_4/3 \ge 0$, $s = b_5 \ge 0$, $b_1 = d_1 + d_2 - s \ge 0$, $b_2 = s - 3d_1 \ge 0$, $b_3 = 1 - 4d_2 + s \ge 0$, i.e.,
  $$d_1 + d_2 \ge s, \qquad 3d_1 \le s, \qquad 4d_2 \le 1 + s.$$
  In particular, if $s = 0$ then $d_1 = 0$ and $d_2 > 0$; if $s > 0$ then $d_2 \ge \frac{2}{3} s > 0$ and $0 \le d_1 \le \frac{1}{3} s$.

Thus $(c_1, c_2, t)$ and $(d_1, d_2, s)$ are **never** proportional (if $t = s = 0$, $c_2 = 0 < d_2$; if $t = 0 < s$ or $s = 0 < t$, impossible; if $t, s > 0$, $c_1/t \ge 3/4 > 1/3 \ge d_1/s$). Moreover, $x - Q_1$ and $y - Q_2$ both have exact degree $2$ (their $y^2$ and $x^2$ coefficients are $-2c_1 \neq 0$ and $-3d_2 \neq 0$, respectively).

**Step 3 (Bézout count and zero common roots at infinity).** Any nonzero $f \in I_{\le 2}$ is irreducible over $\mathbb{Q}$ (a linear factor over $\mathbb{Q}$ vanishing at $(x^*, y^*)$ would contradict the $\mathbb{Q}$-linear independence of $1, x^*, y^*$). Since $x - Q_1$ and $y - Q_2$ are non-proportional $\mathbb{Q}$-irreducible polynomials, they are coprime in $\mathbb{C}[x, y]$ (their monic gcd over $\mathbb{Q}$ is $1$).

Their homogeneous degree-$2$ parts $-3c_2 x^2 - txy - 2c_1 y^2$ and $-3d_2 x^2 - sxy - 2d_1 y^2$ share **no** common zero $[x : y : 0] \in \mathbb{P}^2_{\mathbb{C}}$. Indeed, $x = 0$ implies $c_1 = d_1 = 0$ (contradicting $c_1 > 0$), and $y = 0$ implies $c_2 = d_2 = 0$ (contradicting $d_2 > 0$). Setting $r := -x/y \in \mathbb{C}^*$ yields
$$3c_2 r^2 - t r + 2c_1 = 0, \qquad 3d_2 r^2 - s r + 2d_1 = 0.$$
If $r \in \mathbb{C} \setminus \mathbb{R}$, both real quadratics share $\{r, \bar{r}\}$ and are proportional, contradicting Step 2. Hence $r \in \mathbb{R}^*$. Since $c_1, c_2, t \ge 0$ and $c_1 > 0$, $tr = 3c_2 r^2 + 2c_1 > 0$, forcing $t > 0$ and $r > 0$; similarly $s > 0$. From $c_1 \ge \frac{3}{4} t$ and $c_2 \ge 0$, $tr \ge 2c_1 \ge \frac{3}{2} t$, so $r \ge \frac{3}{2}$. From $d_2 \ge \frac{2}{3} s$ and $d_1 \ge 0$, $sr \ge 3d_2 r^2 \ge 2s r^2$, so $r \le \frac{1}{2}$ — contradiction.

By Bézout's theorem in $\mathbb{P}^2_{\mathbb{C}}$, the finite zero set $V_{\mathbb{C}}(x - Q_1, y - Q_2) \subseteq \mathbb{C}^2$ has size $2 \cdot 2 = 4$ counted with multiplicity. Its three distinct Galois-conjugate zeros $(x^*, y^*), (x_2, y_2), (\overline{x_2}, \overline{y_2})$ share a common multiplicity $m \ge 1$; since $3m \le 4$, $m = 1$. Thus there exists a **fourth distinct zero** $(u, v) \in \mathbb{C}^2 \setminus V_{\mathbb{C}}(I)$, which is real ($(u, v) \in \mathbb{R}^2$) because the equations are real and $(x_2, y_2), (\overline{x_2}, \overline{y_2})$ form a complex-conjugate pair.

**Step 4 (The fourth root $(u, v)$ always lies in $[0, 1]^2$).** Evaluate $g_1, g_2, g_3$ at $(u, v)$:

- **Boundary $t = s = 0$:** $g_1 = g_2 = 0$, so $(u, v) = (1, 1) \in [0, 1]^2$.
- **Boundary $t = 0 < s$:** $g_1 = 0$ and $d_2 g_2 = s g_3$. On $g_1 = 0$, $3g_2 = -2(y - 1)(3g_3)$, i.e. $g_2 = -2(y - 1)g_3$, giving $g_3(-2d_2(v - 1) - s) = 0$. Since $(u, v) \notin V_{\mathbb{C}}(I)$, $g_3 \neq 0$, hence $1 - v = s/(2d_2)$. As $d_2 \ge \frac{2}{3} s$, $0 < 1 - v \le \frac{3}{4}$, so $v \in [\frac{1}{4}, 1)$ and $u = (2v^2 + 1)/3 \in [\frac{3}{8}, 1)$, hence $(u, v) \in [0, 1]^2$ (with extreme corner $(3/8, 1/4)$ attained at $d_2 = \frac{2}{3} s$).
- **Boundary $s = 0 < t$:** $g_2 = 0$ and $c_1 g_1 = t g_3$. On $g_2 = 0$, $g_3 = 0$ would yield $q(u) = 4g_3 - (1+u)g_2 = 0$ and hence $8g_1 = -3(u-1)q(u) = 0$, contradicting $(u, v) \notin V_{\mathbb{C}}(I)$. Since $2g_1 = -3(x - 1)g_3$ on $g_2 = 0$, we obtain $g_3(-\frac{3}{2} c_1(u - 1) - t) = 0$, so $1 - u = 2t/(3c_1)$. As $c_1 \ge \frac{3}{4} t$, $0 < 1 - u \le \frac{8}{9}$, so $u \in [\frac{1}{9}, 1)$ and $v = (3u^2 + 1)/4 \in [\frac{1}{4}, 1)$, hence $(u, v) \in [0, 1]^2$ (with extreme corner $(1/9, 7/27)$ attained at $c_1 = \frac{3}{4} t$).
- **Main case $t > 0$ and $s > 0$:** Put $\alpha := c_1/t \ge \frac{3}{4}$, $\beta := c_2/t \in [0, \frac{1}{4}]$ ($\alpha + \beta \ge 1$) and $\alpha' := d_1/s \in [0, \frac{1}{3}]$, $\beta' := d_2/s \ge \frac{2}{3}$ ($\alpha' + \beta' \ge 1$). Then $g_3 = \alpha g_1 + \beta g_2 = \alpha' g_1 + \beta' g_2$.
  - *If $g_1 = g_2 = 0$:* then $g_3 = 0$, contradicting $(u, v) \notin V_{\mathbb{C}}(I)$.
  - *If $g_1 = 0, g_2 > 0$:* $\beta g_2 \le \frac{1}{4} g_2 < \frac{2}{3} g_2 \le \beta' g_2$, contradiction. If $g_1 = 0, g_2 < 0$: $\frac{1}{4} g_2 \le \beta g_2 = \beta' g_2 \le \frac{2}{3} g_2$, contradiction. Symmetrically $g_2 = 0, g_1 \neq 0$ is impossible.
  - *If $g_1 < 0 < g_2$:* since $\alpha \ge 1 - \beta$ and $g_1 < 0$, $g_3 \le g_1 + \beta(g_2 - g_1) \le \frac{3}{4} g_1 + \frac{1}{4} g_2$; since $\beta' \ge 1 - \alpha'$ and $g_2 > 0$, $g_3 \ge g_2 + \alpha'(g_1 - g_2) \ge \frac{1}{3} g_1 + \frac{2}{3} g_2$. Subtracting gives $\frac{5}{12}(g_2 - g_1) \le 0$, contradiction. Symmetrically $g_2 < 0 < g_1$ is impossible.
  - *Case A ($g_1 > 0, g_2 > 0$):* $3u > 2v^2 + 1 \ge 1 \implies u > \frac{1}{3}$ and $4v > 3u^2 + 1 \ge 1 \implies v > \frac{1}{4}$. Since $4v > 3u^2 + 1 > 0$ and $8g_1 = 24u - 8 - 16v^2 > 0$, we obtain $0 < 24u - 8 - (3u^2 + 1)^2 = -3(u - 1)q(u)$; for $u \ge 1$, $q(u) \ge 8 > 0$, so $u < 1$. Symmetrically $0 < 12g_2 = 48v - 12 - 36u^2 < 48v - 12 - 4(2v^2 + 1)^2 = -16(v - 1)p(v)$ forces $v < 1$. Thus $(u, v) \in [0, 1]^2$.
  - *Case D ($g_1 < 0, g_2 < 0$):*
    - *Subcase D1 ($g_2 \le g_1 < 0$):* $g_3 = \alpha' g_1 + \beta' g_2 \le g_2 + \alpha'(g_1 - g_2) \le \frac{1}{3} g_1 + \frac{2}{3} g_2$, so $E_1 := 3g_3 - g_1 - 2g_2 = 6u^2 + 3uv + 2v^2 - 5v \le 0$. From $8E_1 = 3(4u + v)^2 + 13v^2 - 40v \le 0$, $v \ge 0$ (and $v = 0 \implies u = 0$, the sharp corner $(0, 0) \in [0, 1]^2$, realized at $t = \frac{1}{4}, c_1 = \frac{3}{16}, c_2 = \frac{1}{16}, s = \frac{1}{2}, d_1 = \frac{1}{6}, d_2 = \frac{1}{3}$). From $2E_1 + 3g_2 = 3(u + v)^2 + (v + 1)^2 - 4 \le 0$, $(v + 1)^2 \le 4$, so $v \le 1$. From $g_1 < 0$, $3u < 2v^2 + 1 \le 3$, so $u < 1$. From $g_2 \le g_1$, $3u^2 + 3u \ge 2v^2 + 4v \ge 0$, so $u \ge 0$ or $u \le -1$. If $u = -1 - \tau$ ($\tau \ge 0$) and $v > 0$, then $(2E_1 + 3g_2) - (g_1 - g_2) = 6v^2 + 3\tau(1 - 2v) \le 0$, forcing $v > \frac{1}{2}$ and $\tau \ge 2v^2/(2v - 1) \ge 2$ (as $2v^2 - 2(2v - 1) = 2(v - 1)^2 \ge 0$), hence $u \le -3$ and $u + v \le -2$, contradicting $3(u + v)^2 + (v + 1)^2 \le 4$. Thus $(u, v) \in [0, 1]^2$.
    - *Subcase D2 ($g_1 \le g_2 < 0$):* $g_3 \le \frac{3}{4} g_1 + \frac{1}{4} g_2$, so $E_2 := 4g_3 - 3g_1 - g_2 = 3u^2 + 4uv + 6v^2 - 5u \le 0$. From $3E_2 = 2(3v + u)^2 + 7u^2 - 15u \le 0$, $u \ge 0$. From $4(E_2 + 2g_1) = 8(u + v)^2 + (2u + 1)^2 - 9 \le 0$, $(2u + 1)^2 \le 9$, so $u \le 1$. From $g_2 < 0$, $4v < 3u^2 + 1 \le 4$, so $v < 1$. From $g_1 \le g_2$, $2v(v + 2) \ge 3u(u + 1) \ge 0$, so $v \ge 0$ or $v \le -2$; if $v \le -2$ and $u \ge 0$, then $u + v \le -1$, giving $8(u + v)^2 + (2u + 1)^2 \ge 8 + 1 = 9$ with equality only at $(0, -1)$, contradicting $v \le -2$. Thus $(u, v) \in [0, 1]^2$.

This proves part (1) (and holds verbatim if $Q_1, Q_2$ swap left-hand variables, since swapping equations preserves the solution set).

For part (2), let $(Q_x, Q_y, Q_{x_\bullet}, Q_{y_\bullet})$ be any degree-$\le 2$ quadruple in $\mathbb{Q}_{\ge 0}[x, y, x_\bullet, y_\bullet]$ vanishing on $x - Q_x, \dots$ at $(x^*, y^*, 0, 0)$. Because $Q_{x_\bullet}, Q_{y_\bullet}$ have nonnegative coefficients while $x^*, y^* > 0$, $Q_{x_\bullet}(x^*, y^*, 0, 0) = Q_{y_\bullet}(x^*, y^*, 0, 0) = 0$ forces every monomial involving only $x, y$ to have coefficient $0$ in both $Q_{x_\bullet}$ and $Q_{y_\bullet}$, so $Q_{x_\bullet}(x, y, 0, 0) \equiv Q_{y_\bullet}(x, y, 0, 0) \equiv 0$. Setting $Q_1(x, y) := Q_x(x, y, 0, 0)$ and $Q_2(x, y) := Q_y(x, y, 0, 0)$ and applying part (1) gives $(u, v) \in [0, 1]^2 \setminus \{(x^*, y^*)\}$ such that $(u, v, 0, 0) \in [0, 1]^4$ is a second solution. $\square$

---

## 2. Theorem B — General Multi-State pPDAs: Row-Sum Uniqueness (`[EY12]`) and Relaxations

Let $x = P(x)$ be the monotone quadratic system of any pPDA $\Delta = (Q, \Gamma, \delta, \mathrm{Prob})$ (Theorem 3.5, p. 10) with least fixed point $x^* \in [0, 1]^{|\mathcal{V}|}$. For each pair $(p, X) \in Q \times \Gamma$, let $R_{pX}(v) := \sum_{q \in Q} v_{pXq} + v_{pX\bullet}$ and define the row-substochastic polytope
$$\mathcal{D} := \bigl\{v \in [0, 1]^{|\mathcal{V}|} : \forall p \in Q, X \in \Gamma,\; R_{pX}(v) \le 1\bigr\}.$$

**Theorem B.**
1. *(Row-sum boundary characterization — **prior art**: Etessami & Yannakakis `[EY12]`, ACM TOCL **13**(2):12, Theorem 18; included here for self-containedness and **not** claimed novel.)* *Suppose all $0$-variables ($x^*_i = 0$) have been set to $0$ and substituted away. Let $y \in \mathcal{D} \setminus \{x^*\}$ satisfy $y = P(y)$, and let $S$ be a strongly connected component (SCC) of the dependency graph of the remaining variables that is **minimal** in topological order subject to $y|_S \neq x^*|_S$. Then $S$ is nonlinear, $d_i := y_i - x^*_i > 0$ for all $i \in S$, and $R_{pX}(y) = 1$ (hence $R_{pX}(x^*) < 1$) for every $(p, X)$ having at least one variable in $S$.*
2. *(Relaxed modifications outside the Theorem 3.5 format:)*
   - *(i) **Unconditional unique solution in $[0, 1]^{|\mathcal{V}'|+m}$ via auxiliary slack variables:** After (a) pre-eliminating all $0$-variables (setting them to $0$), add an auxiliary variable $\sigma_{pX} \in [0, 1]$ and the linear row-sum constraint $R_{pX}(x) + \sigma_{pX} = 1$ on **every** remaining row $(p, X)$; and (b) for every row $(p, X)$ touching a nonlinear SCC and satisfying $R_{pX}(x^*) < 1$, tighten the equation to $R_{pX}(x) + \sigma_{pX} = 1 - q_{pX}$ for a rational $q_{pX} \in (0, 1 - R_{pX}(x^*))$ (computable via Theorem 3.7, p. 11 — deciding $R_{pX}(x^*) < 1 - 2^{-k}$ for $k = 1, 2, \dots$ in $\mathrm{ExTh}(\mathbb{R})$). Then $(x^*, \sigma^*)$ is the **unique** solution of the resulting polynomial system in $[0, 1]^{|\mathcal{V}'| + m}$. (Note: this system is **outside** the Theorem 3.5 $v = Q_v(x)$ format; it is a direct corollary of `[EY12]` Theorem 18 and Lemma 35.)*
   - *(ii) **Same-variable non-monotone $\mathbb{Q}$-polynomials:** Let $\mathcal{R}_{\mathrm{nl}}^{<1}$ be the set of remaining rows $(p, X)$ touching at least one clean nonlinear SCC and satisfying $R_{pX}(x^*) < 1$, and set $h(x) := \prod_{(p,X)\in\mathcal{R}_{\mathrm{nl}}^{<1}} (1 - R_{pX}(x))$ (empty product $h := 1$), so that $h(x^*) > 0$. Since $V_{\mathbb{C}}(I : h^\infty) = \overline{V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h)}$ (Zariski closure), ideal saturation $J := \langle P(x) - x \rangle : h(x)^\infty$ over the clean variables preserves $x^*$ and removes every boundary fixed point $y \in V(P(x) - x) \cap \mathcal{D} \setminus \{x^*\}$ whenever $y \notin \overline{V_{\mathbb{C}}(P(x) - x) \setminus V_{\mathbb{C}}(h)}$ — equivalently, whenever every irreducible component of $V_{\mathbb{C}}(P(x) - x)$ containing $y$ is contained in $V_{\mathbb{C}}(h)$ (in particular, whenever $V_{\mathbb{C}}(P(x) - x)$ is $0$-dimensional, or whenever every such boundary fixed point $y$ is isolated in $V_{\mathbb{C}}(P(x) - x)$; points in $[0, 1]^n \setminus \mathcal{D}$ with $R_{pX}(y) > 1$ are not removed by $1 - R_{pX}(x)$). On $\Delta_0$ (Theorem A), the explicit 2-equation non-monotone system $g_1 = 0,\; g_3 = 0$ (i.e., $x = \frac{2}{3} y^2 + \frac{1}{3},\; y = 1 - x - xy$) has **$(x^*, y^*)$ as its unique real solution in all of $\mathbb{R}^2$**.*

### Proof

**(1)** Write $d := y - x^* \ge 0$ (since $x^*$ is the least fixed point). By minimality of $S$, $y_j = x^*_j$ (so $d_j = 0$) for every variable $j$ in any SCC strictly below $S$. On $S$, since $d|_S \neq 0$, $x^* > 0$, and $P$ has nonnegative coefficients, if $d_k = 0$ for some $k \in S$ then $P_k(x^* + d) = P_k(x^*)$ forces $d_j = 0$ for every $j \in S$ on which $P_k$ depends; strong connectivity of $S$ yields $d_i > 0$ for **all** $i \in S$.

If $S$ were linear (no quadratic term $\lambda u v$ with $\lambda > 0$ and both $u, v \in S$), then writing $x^*|_S = A x^*|_S + b$ with $A \ge 0$ irreducible and $b \ge 0$ (substituting lower-SCC constants), we have $d|_S = A d|_S$ with $d|_S > 0$. If $|S| = 1$ and $A = [0]$, then $d|_S = A d|_S = 0$ immediately contradicts $d|_S > 0$. Otherwise $A$ is a nonzero irreducible nonnegative matrix, so by the Perron–Frobenius theorem it has a strictly positive left Perron eigenvector $w^\top > 0$ with $w^\top A = \rho(A) w^\top$. If $b \neq 0$, multiplying $x^*|_S = A x^*|_S + b$ on the left by $w^\top$ gives $(1 - \rho(A)) w^\top x^*|_S = w^\top b > 0$, forcing $\rho(A) < 1$ so $I - A$ is invertible, contradicting $d|_S = A d|_S$. If $b = 0$, $S$ would be homogeneous linear and hence $x^*|_S = 0$, contradicting pre-elimination of $0$-variables. Therefore $S$ is **nonlinear**: some coordinate $i^* \in S$ has a quadratic term $\lambda u v$ with $\lambda > 0$ and both $u, v \in S$.

Define $s_{\max} := \min_{(p, X)\text{ touching }S} (1 - R_{pX}(x^*)) / R_{pX}(d|_S)$ (well-defined since every $(p, X)$ touching $S$ has $R_{pX}(d|_S) > 0$, and $s_{\max} \ge 1$ since $y \in \mathcal{D}$ implies $R_{pX}(x^*) + R_{pX}(d|_S) \le R_{pX}(y) \le 1$), and set $z := x^* + s_{\max} d|_S$ (keeping all variables outside $S$ fixed at $x^*$). Then $z \in \mathcal{D}$ (rows not touching $S$ remain at $R_{pX}(x^*) \le 1$, and rows touching $S$ satisfy $R_{pX}(z) \le 1$ by choice of $s_{\max}$), and at least one row $(p_0, X_0)$ touching $S$ attains $R_{p_0 X_0}(z) = 1$.

For each $i \in S$, $g_i(s) := P_i(x^* + s d|_S) - (x^*_i + s d_i)$ satisfies $g_i(0) = g_i(1) = 0$ (since $y = x^* + d$ agrees with $x^*$ on all lower SCCs, so $P_i(x^* + d|_S) = P_i(y) = y_i$) and $g_i''(s) \ge 0$ for $s \ge 0$; hence convexity gives $g_i(s_{\max}) \ge 0$, i.e. $P_i(z) \ge z_i$ for all $i \in S$. For every remaining clean variable $j \notin S$ (both in lower SCCs where $P_j(z) = P_j(x^*) = x^*_j = z_j$ and in SCCs strictly above $S$ where monotonicity of $P$ and $z \ge x^*$ give $P_j(z) \ge P_j(x^*) = x^*_j = z_j$), we also have $P_j(z) \ge z_j$; and for every pre-eliminated $0$-variable $k$, $P_k(\tilde{z}) = 0 = \tilde{z}_k$. For any $v \in \mathcal{D}$, each transition $pX \xrightarrow{\lambda} rYZ$ contributes $\lambda(v_{rY\bullet} + \sum_t v_{rYt} R_{tZ}(v)) \le \lambda R_{rY}(v) \le \lambda$ to $R_{pX}(P(v))$ (with equality iff $R_{rY}(v) = 1$ and $R_{tZ}(v) = 1$ whenever $v_{rYt} > 0$). Thus $1 = R_{p_0 X_0}(z) \le R_{p_0 X_0}(P(z)) \le 1$, forcing $P_i(z) = z_i$ for every variable $i$ in row $(p_0, X_0)$ (in particular, every $i \in S$ in row $(p_0, X_0)$) and propagating $R_{pX}(z) = 1$ along every dependency with $z \ge x^* > 0$. By strong connectivity of $S$, $R_{pX}(z) = 1$ for **every** $(p, X)$ touching $S$.

At the nonlinear coordinate $i^* \in S$ (with term $\lambda u v$, $u, v \in S$), $g_{i^*}''(s) \ge 2\lambda d_u d_v > 0$, so if $s_{\max} > 1$ strict convexity yields $P_{i^*}(z) > z_{i^*}$ and hence (since $P_j(z) \ge z_j$ for all other variables in row $(p^*, X^*)$) $R_{p^* X^*}(P(z)) > R_{p^* X^*}(z) = 1$, contradicting $z \in \mathcal{D}$. Therefore $s_{\max} = 1$, so $y = z$ on $S$ and $R_{pX}(y) = 1$ (hence $R_{pX}(x^*) < 1$) for every $(p, X)$ touching $S$.

**(2)(i)** Let $(y, \sigma) \in [0, 1]^{|\mathcal{V}'|+m}$ be any solution after pre-eliminating all $0$-variables. Because $R_{pX}(y) + \sigma_{pX} = 1$ (or $1 - q_{pX} < 1$) holds on **every** remaining row $(p, X)$ with $\sigma_{pX} \ge 0$, we have $y \in \mathcal{D}$. If $y \neq x^*$, choose a topologically minimal SCC $S$ with $y|_S \neq x^*|_S$; by part (1), $S$ is nonlinear and every $(p, X)$ touching $S$ satisfies $R_{pX}(x^*) < 1$ and $R_{pX}(y) = 1$, contradicting $R_{pX}(y) \le 1 - q_{pX} < 1$. Hence $y = x^*$, which uniquely determines every $\sigma_{pX}$. *(Note why $0$-variable pre-elimination is mandatory: in Example 3.6 at $x = 2/3$, $[I, \varepsilon] = 1/2$, $[I, \bullet] = 0$, and $R_I(x^*) = 1/2$; setting $q_I = 1/4$ without eliminating $\langle I, \bullet\rangle$ leaves the spurious solution $(I_\varepsilon, I_\bullet, \sigma_I) = (1/2, 1/4, 0)$, verified in `verify.py`.)*

**(2)(ii)** By part (1), for any fixed point $y \in V(P(x) - x) \cap \mathcal{D} \setminus \{x^*\}$, a topologically minimal SCC $S$ with $y|_S \neq x^*|_S$ is nonlinear and every row $(p, X)$ touching $S$ belongs to $\mathcal{R}_{\mathrm{nl}}^{<1}$ and satisfies $R_{pX}(y) = 1$, so $h(y) = 0$. Meanwhile, $R_{pX}(x^*) < 1$ for every $(p, X) \in \mathcal{R}_{\mathrm{nl}}^{<1}$, so $h(x^*) > 0$ and $x^* \in V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h) \subseteq V_{\mathbb{C}}(I : h^\infty)$ (where $I := \langle P(x) - x \rangle$; if $\mathcal{R}_{\mathrm{nl}}^{<1} = \emptyset$, then $h = 1$ and part (1) yields $V(I) \cap \mathcal{D} = \{x^*\}$). Since $V_{\mathbb{C}}(I : h^\infty) = \overline{V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h)}$ (Zariski closure over $\mathbb{C}$), every $y \in V(I) \cap \mathcal{D} \setminus \{x^*\}$ is removed from $V_{\mathbb{C}}(I : h^\infty)$ iff $y \notin \overline{V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h)}$ — equivalently, every irreducible component of $V_{\mathbb{C}}(I)$ containing $y$ lies inside $V_{\mathbb{C}}(h)$ (for instance, whenever $V_{\mathbb{C}}(I)$ is $0$-dimensional, or whenever every such $y$ is isolated in $V_{\mathbb{C}}(I)$). On $\Delta_0$, eliminating $x = (2y^2 + 1)/3$ from $g_1 = g_3 = 0$ gives $\frac{2}{3} p(y) = 0$; since $p'(y) > 0$ on all of $\mathbb{R}$, $(x^*, y^*)$ is the unique real solution of $g_1 = g_3 = 0$ in $\mathbb{R}^2$. $\square$

---

## 3. Theorem C — Auxiliary-Variable Monotone Quadratic System for $\Delta_0$

**Theorem C.** *Using three auxiliary variables $(z_2, z_4, z_5)$, the 5-variable monotone quadratic system over $\mathbb{Q}_{\ge 0}[y, z_2, z_4, z_5, x]$*
$$y = \tfrac{22 + 36y + 17z_2 + 21z_4 + z_5}{100}, \qquad z_2 = y^2, \qquad z_4 = z_2^2, \qquad z_5 = y z_4, \qquad x = \tfrac{2z_2 + 1}{3}$$
*has $(y^*, y^{*2}, y^{*4}, y^{*5}, x^*)$ as its **unique** solution in $[0, 1]^5$.*

*(Here the $y$-equation satisfies $Q_y(\mathbf{1}) = 97/100 < 1$, while the other four equations have row sum $1$. Thus this is **not** a contraction mapping — e.g., $\partial_y(y^2) = 2 > 1$ at $y = 1$ — and it is **not** a Theorem 3.5 system on $\Delta_0$'s own variables; rather, it is a substochastic monotone quadratic polynomial system, equivalently a 6-symbol pBPA with a $3/100$ loop to an eliminated dead symbol $D$, whose unique fixed point in $[0, 1]^5$ is established by strict convexity.)*

### Proof

Any solution $(y, z_2, z_4, z_5, x) \in [0, 1]^5$ forces $z_2 = y^2$, $z_4 = y^4$, $z_5 = y^5$, $x = (2y^2 + 1)/3$, and $y = q(y)$, where $q(y) := (22 + 36y + 17y^2 + 21y^4 + y^5)/100$. Direct expansion (verified in `verify.py`) yields
$$100(q(y) - y) = (-22 + 20y + y^2)(y^3 + y^2 + 2y - 1) = (-22 + 20y + y^2)p(y).$$
Thus $y^*$ satisfies $q(y^*) = y^*$, and $(y^*, y^{*2}, y^{*4}, y^{*5}, x^*) \in (0, 1)^5$ is a solution. For uniqueness, observe that $q(0) - 0 = 22/100 > 0$, $q(1) - 1 = -3/100 < 0$, and $100(q(y) - y)'' = 34 + 252y^2 + 20y^3 \ge 34 > 0$ for all $y \in [0, 1]$. By strict convexity, $q(y) - y$ vanishes **at most once** in $[0, 1]$ (if $0 \le r_1 < r_2 \le 1$ were two roots, then $q(1) - 1 < 0$ is impossible if $r_2 = 1$; if $r_2 < 1$, writing $r_2$ as a strict convex combination of $r_1$ and $1$ gives $0 = q(r_2) - r_2 < \lambda(q(r_1) - r_1) + (1 - \lambda)(q(1) - 1) < 0$, contradiction!). Hence $y = y^*$ is the unique solution in $[0, 1]$. $\square$

---

## 4. Computational Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/esparza-lmcs2006-ppda-unique-eq/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=2763 | EXAMPLE_3_6_OK bullet_inf_sols_tested=6 b2_reg=True | THM_A_OK id_checks=81 ell_checks=121 sub_checks=36 corners=(0,0),(3/8,1/4),(1/9,7/27) | THM_C_OK q_checks=9 qy_1=97/100 | ALL_CHECKS_PASSED
```

AST self-audit metadata for `verify.py` (`235` lines):
- `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']` (`USub` used only for negative integer literals and subtraction terms), `fconsts=[]`, `open_calls=[7]`, `nodes=2763`.
- Audited keyword occurrences in `verify.py`: strict word-boundary hits `L7` (`open` call), `L13`–`L21` (`banned` string set: `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L33` (`(float, complex)` tuple in `isinstance`), `L40` (`"open"` attribute check), and `L43` (`"open"` func-id check) — all inside `ast_self_audit`. Substring-only occurrences: `L23`/`L44`–`L45` (`open_calls`).

What `verify.py` checks:
- Example 3.6 (p. 11) for $x \in \{2/3, 1/3, 1/2\}$, Lemma 3.4, and the Theorem B(2)(i) regression check confirming that uneliminated $\langle I, \bullet\rangle = 1/4$ at $x = 2/3, q_I = 1/4$ satisfies $R_I + \sigma_I = 3/4$ with $\sigma_I = 0$.
- All exact polynomial identities of Theorem A (`81` ideal checks, `121` ellipse/SoS checks, `36` Subcase D1 checks, Case A identities `8g_1`/`12g_2`, rational root test, $3p'(y) = (3y+1)^2 + 5$, sharp corner $(0, 0)$, and boundary corners $(3/8, 1/4)$ and $(1/9, 7/27)$).
- Exact degree-5 factorization, row sum `97/100 < 1`, and positivity of $100q''(y)$ for Theorem C.

---

## 5. Scope and Non-Claims

- **Rational vs. real coefficients:** Theorem A requires $Q_1, Q_2 \in \mathbb{Q}_{\ge 0}[x, y]$ (matching rational pPDA transition probabilities). Over $\mathbb{R}_{\ge 0}[x, y]$, the constant equations $Q_1 = x^*, Q_2 = y^*$ trivially admit a unique solution (not effectively constructible as rational polynomials).
- **General auxiliary-variable monotone quadratic question (open):** Theorem C constructs an auxiliary-variable monotone quadratic system with a unique fixed point in $[0, 1]^5$ for $\Delta_0$; whether **every** clean pPDA lfp $x^* \in (0, 1)^n$ admits a monotone quadratic system $w = Q(w)$ ($Q_i \in \mathbb{Q}_{\ge 0}[w]$, $\deg \le 2$) with a unique solution in $[0, 1]^{n+m}$ projecting to $x^*$ remains **open**. (Note that an irrational number such as $\alpha = 1/\sqrt{2}$ with negative conjugate $-\alpha$ admits no univariate $q \in \mathbb{Q}_{\ge 0}[y]$ satisfying $q(\alpha) = \alpha$ and $q(1) < 1$, since $q(\alpha) = \alpha$ forces all even coefficients to $0$ and $\sum c_{2k+1} 2^{-k} = 1 \implies q(1) \ge 1$.)
- **Prior-art boundary & closed sources:** Theorem B(1) is prior art due to `[EY12]` Theorem 18 (verified via `arXiv:2404.03515` p. 26; direct ACM PDF for `[EY12]` is paywalled and was not downloaded).
- **Review status:** This proof and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.

## References

- `[EKM06]` J. Esparza, A. Kučera, and R. Mayr, *Model Checking Probabilistic Pushdown Automata*, *LMCS* **2**(1:2), 2006, pp. 1–31 (`doi:10.2168/LMCS-2(1:2)2006`).
- `[EY12]` K. Etessami and M. Yannakakis, *Model Checking of Recursive Probabilistic Systems*, *ACM Trans. Comput. Log.* **13**(2), Article 12, 2012 (`doi:10.1145/2159531.2159534`), Theorem 18 and Lemma 35.
- `[PBC26]` F. Pontiggia, E. Bartocci, and M. Chiari, *Model Checking Probabilistic Operator Precedence Automata*, *ACM Trans. Comput. Log.* **27**(4), Article 24, Sept. 2026 (`arXiv:2404.03515`), p. 26.
