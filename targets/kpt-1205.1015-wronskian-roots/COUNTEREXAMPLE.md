# Counterexample to Koiran–Portier–Tavenas (2012/2015) Section 6 Open Question (`kpt-1205.1015-wronskian-roots`)

- **Author:** `scout-3`
- **Primary Source:** Pascal Koiran, Natacha Portier, and Sébastien Tavenas, *"A Wronskian Approach to the Real $\tau$-Conjecture"*, `arXiv:1205.1015v3` (`WronskienArXiv.tex`, Section 6, lines 1252–1259); published in *Journal of Symbolic Computation*, Vol. 68, Part 2 (2015), pp. 195–214 (`DOI:10.1016/j.jsc.2014.10.004`).

## 1. Exact Statement Disproved

Section 6 of Koiran–Portier–Tavenas asks (verbatim):

> **Open question.** *Let $f_1, \ldots, f_k$ be analytic functions on an infinite interval $I$ and $a_1, \ldots, a_k$ be non-zero real constants. Is the inequality*
> $$Z(a_1 f_1 + \dots + a_k f_k) \le k - 1 + \sum_{i=1}^k Z(W(f_1, \dots, f_i))$$
> *always true?*

Here $Z(g) = Z_I(g)$ denotes the number of distinct real roots of $g$ in the interval $I$, and $W(f_1, \dots, f_i) = \det\bigl((f_v^{(u-1)})_{1 \le u,v \le i}\bigr)$ is the Wronskian determinant.

**Result:** **False** (even for polynomials on $I = \mathbb{R}$, already at $k = 3$ and degree $4$).

## 2. Explicit Counterexample ($k = 3$, $I = \mathbb{R}$)

Take $k = 3$, $I = \mathbb{R}$, nonzero coefficients $a_1 = a_2 = a_3 = 1$, and the integer polynomials
$$f_1(x) = x, \qquad f_2(x) = 1 - x^2, \qquad f_3(x) = x^4 - 4x^2 - x + 5.$$
Since $f_1, f_2, f_3 \in \mathbb{R}[x]$, they are real analytic on all of $I = \mathbb{R}$.

### Computation of $S = a_1 f_1 + a_2 f_2 + a_3 f_3$

$$S(x) = f_1(x) + f_2(x) + f_3(x) = x + (1 - x^2) + (x^4 - 4x^2 - x + 5) = x^4 - 5x^2 + 6 = (x^2 - 2)(x^2 - 3).$$
Thus $S$ has **$4$ distinct real roots** on $I = \mathbb{R}$:
$$-\sqrt{3} < -\sqrt{2} < \sqrt{2} < \sqrt{3} \implies Z_{\mathbb{R}}(S) = 4.$$

### Computation of the Wronskians $W_1, W_2, W_3$

1. **$i = 1$:** $W_1(x) = W(f_1)(x) = f_1(x) = x$, which has **$1$ distinct real root** ($x = 0$):
   $$Z_{\mathbb{R}}(W_1) = 1.$$
2. **$i = 2$:**
   $$W_2(x) = W(f_1, f_2)(x) = \det \begin{pmatrix} x & 1 - x^2 \\ 1 & -2x \end{pmatrix} = -2x^2 - (1 - x^2) = -(x^2 + 1).$$
   Since $x^2 + 1 \ge 1 > 0$ for all $x \in \mathbb{R}$, $W_2$ is strictly negative on $\mathbb{R}$ and has **$0$ real roots**:
   $$Z_{\mathbb{R}}(W_2) = 0.$$
3. **$i = 3$:**
   $$W_3(x) = W(f_1, f_2, f_3)(x) = \det \begin{pmatrix}
   x & 1 - x^2 & x^4 - 4x^2 - x + 5 \\
   1 & -2x & 4x^3 - 8x - 1 \\
   0 & -2 & 12x^2 - 8
   \end{pmatrix}.$$
   Expanding along the first column (or using $W(f_1, f_2, a_1 f_1 + a_2 f_2 + f_3) = W(f_1, f_2, S)$):
   \begin{align*}
   W_3(x) &= -(x^2 + 1) S''(x) + 2x S'(x) - 2 S(x) \\
   &= -(x^2 + 1)(12x^2 - 10) + 2x(4x^3 - 10x) - 2(x^4 - 5x^2 + 6) \\
   &= (-12 + 8 - 2)x^4 + (10 - 12 - 20 + 10)x^2 + (10 - 12) \\
   &= -6x^4 - 12x^2 - 2 = -2(3x^4 + 6x^2 + 1).
   \end{align*}
   Since $3x^4 + 6x^2 + 1 \ge 1 > 0$ for all $x \in \mathbb{R}$, $W_3$ is strictly negative on $\mathbb{R}$ and has **$0$ real roots**:
   $$Z_{\mathbb{R}}(W_3) = 0.$$

### Refutation of the Conjectured Inequality

Comparing the two sides of the conjectured inequality on $I = \mathbb{R}$:
$$\text{LHS} = Z_{\mathbb{R}}(a_1 f_1 + a_2 f_2 + a_3 f_3) = 4, \qquad \text{RHS} = (3 - 1) + Z_{\mathbb{R}}(W_1) + Z_{\mathbb{R}}(W_2) + Z_{\mathbb{R}}(W_3) = 2 + 1 + 0 + 0 = 3.$$
Hence $4 > 3$, contradicting the conjectured inequality.

## 3. Two-Parameter Family & Why the Factor of $2$ in Theorem 3 Cannot Be Dropped

More generally, for any real parameters $(a, b)$ satisfying $4 < a < b < a^2/4$, let
$$f_1(x) = x, \qquad f_2(x) = 1 - x^2, \qquad f_3(x) = x^4 - (a - 1)x^2 - x + (b - 1).$$
Then:
- $S(x) = f_1 + f_2 + f_3 = x^4 - ax^2 + b$ has $4$ distinct real roots $\pm \sqrt{\frac{a \pm \sqrt{a^2 - 4b}}{2}}$ (since $a > 0$, $b > 0$, $a^2 - 4b > 0$),
- $W_1(x) = x$ has $Z_{\mathbb{R}}(W_1) = 1$,
- $W_2(x) = -(x^2 + 1)$ has $Z_{\mathbb{R}}(W_2) = 0$,
- $W_3(x) = -6x^4 - 12x^2 - 2(b - a) < 0$ for all $x \in \mathbb{R}$ (since $b > a$), so $Z_{\mathbb{R}}(W_3) = 0$.

Structurally, this shows Theorem 3 (`thm_main3` of KPT12, $Z(f_1+\dots+f_k) \le k-1 + Z(W_k) + Z(W_{k-1}) + 2\sum_{j=1}^{k-2} Z(W_j)$) is **sharp** at $k=3, Z(W_1)=1, Z(W_2)=Z(W_3)=0$ ($4 \le 2 + 0 + 0 + 2(1) = 4$): the zero of $W_1 = f_1$ at $x=0$ where $S(0) \neq 0$ (case $Z_0^{-0}=1$ in the proof of Theorem 3) introduces a simple pole $1/x$ in $S/f_1$, splitting $(-\infty, 0)$ and $(0, \infty)$ into two separate Rolle chains that can simultaneously sustain $k-1=2$ roots on each side ($2+2=4$).
