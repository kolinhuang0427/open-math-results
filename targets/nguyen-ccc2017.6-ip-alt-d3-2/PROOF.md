# Proof: `(1, 2, 2)` Alternating Integer Programming is `NP`-Complete

**Target:** Danny Nguyen and Igor Pak, *The Computational Complexity of Integer Programming with Alternations*, *CCC 2017*, *LIPIcs* **79**:6:1–6:18 (`doi:10.4230/LIPIcs.CCC.2017.6`, `arXiv:1702.08662v4`, *Math. Oper. Res.* **45**(1):191–204, 2020, `doi:10.1287/moor.2018.0988`), Section 7.8 (p. 6:16; `KannanNPC5.tex`, `\label{ss:finrem-dim}`, ll. 2339–2347).

## Theorem

The decision problem $\mathrm{IP}_{(1,2,2)}$:

> **Input:** Rational/integer H-representations of bounded convex polytopes $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$, and $U \subset \mathbb{R}^5$ (equivalently, systems of linear inequalities with integer coefficients and binary-encoded right-hand sides).
>
> **Question:** Does there hold
> $$\exists x \in P \cap \mathbb{Z} \quad \forall y \in Q \cap \mathbb{Z}^2 \quad \exists z \in \mathbb{Z}^2 : (x, y, z) \in U\,?$$

is **`NP`-complete**. Moreover, `NP`-hardness holds even when $P$, $Q$, and $U$ are all **full-dimensional**, **bounded** convex polytopes with integer H-representations, and $z$ is automatically restricted to a bounded box $[0, N] \times [0, 1] \subset \mathbb{R}^2$ (so the theorem holds identically whether the inner quantifier is $\exists z \in \mathbb{Z}^2$ or $\exists z \in R \cap \mathbb{Z}^2$ for a polytope $R \subset \mathbb{R}^2$).

---

## Proof

### Part 1: Membership in `NP`

Since $P \subset \mathbb{R}$ is a bounded convex polytope given by a rational H-representation, its endpoints $p_{\min} \le p_{\max}$ are computable in polynomial time and have bit-length polynomial in the input size (in fact, for an integer system $A x \le b$ with $x \in \mathbb{R}$, each endpoint is $b_i / a_i$ for some row with $a_i \neq 0$). If $P \cap \mathbb{Z} = \emptyset$ (i.e., $\lceil p_{\min} \rceil > \lfloor p_{\max} \rfloor$), reject immediately.

Otherwise, a nondeterministic polynomial-time verifier guesses an integer $x \in P \cap \mathbb{Z}$ (which has bit-length bounded by $\max(\mathrm{size}(p_{\min}), \mathrm{size}(p_{\max})) + 1$, polynomial in the input size) and substitutes $x$ into the defining system of $U$, obtaining a rational H-representation of the slice polytope $U_x = \{(y, z) \in \mathbb{R}^4 : (x, y, z) \in U\}$ of polynomial bit-size. Clearing each row's positive denominator (multiplying by the product or lcm of its denominators, which keeps bit-length polynomial in the input size) gives integer systems $C y \le \gamma$ for $Q$ and $A'(y, z) \le b'$ for $U_x$, and the verifier decides the two-quantifier sentence
$$\forall y \in Q \cap \mathbb{Z}^2 \quad \exists z \in \mathbb{Z}^2 : (y, z) \in U_x.$$
By Kannan's theorem (Kannan 1990, 1992; cited as Theorem 1 of Nguyen–Pak, *CCC 2017*, p. 6:1), deciding $\forall y \in Q \cap \mathbb{Z}^{d_2} \;\exists z \in \mathbb{Z}^{d_3} : A'(y, z) \le b'$ runs in deterministic polynomial time for every fixed pair $(d_2, d_3)$ — in particular, for $(d_2, d_3) = (2, 2)$. (Note that the matrix $A'$ obtained from $U$ by dropping the $x$-column is independent of $x$ and only the right-hand side changes to $b' - A_x x$.) Therefore $\mathrm{IP}_{(1,2,2)} \in \mathrm{NP}$.

---

### Part 2: `NP`-Hardness (Reduction from `GSA`)

Recall Lagarias's `NP`-complete problem **Good Simultaneous Approximation (`GSA`)** (Lagarias 1985; Theorem 10 of Nguyen–Pak, *CCC 2017*, p. 6:7):

- **Input:** A rational vector $\alpha = (\alpha_1, \dots, \alpha_d) \in \mathbb{Q}^d$, a positive integer $N \in \mathbb{N}$ (in binary), and a rational number $\varepsilon \in \mathbb{Q}$.
- **Question:** Does there exist an integer $x \in [1, N]$ such that
  $$\{\!\{x \alpha_k\}\!\} := \min_{w \in \mathbb{Z}} |x \alpha_k - w| \le \varepsilon \qquad \text{for all } k \in \{1, \dots, d\}\,?$$

*(We may check the degenerate cases in polynomial time: if $\varepsilon < 0$ or $N < 1$, it is a `NO` instance; if $\varepsilon \ge \frac{1}{2}$, it is a `YES` instance since $\{\!\{\beta\}\!\} \le \frac{1}{2}$ for all $\beta \in \mathbb{R}$; if $N = 1$, directly evaluate whether $\{\!\{\alpha_k\}\!\} \le \varepsilon$ for all $k \in \{1, \dots, d\}$ in polynomial time. In each trivial case, output a fixed constant-size full-dimensional `YES` or `NO` instance of $\mathrm{IP}_{(1,2,2)}$: e.g., for `YES`, take $P = [0, 1]$, $Q = [0, 1]^2$, $U = [0, 1]^5$; for `NO`, take $P = [0, 1]$, $Q = [0, 1]^2$, $U = [2, 3] \times [0, 1]^4$.)*

Assume now that $N \ge 2$ and $0 \le \varepsilon < \frac{1}{2}$. Notice that adding any integer to $\alpha_k$ leaves $\{\!\{x \alpha_k\}\!\}$ unchanged for every $x \in \mathbb{Z}$, so replace each $\alpha_k$ by its fractional part
$$\alpha_k' := \alpha_k - \lfloor \alpha_k \rfloor \in [0, 1) \cap \mathbb{Q},$$
which is computed in polynomial time via integer Euclidean division. If $d < 4$, pad $\alpha'$ with $4 - d$ zeros (since $\{\!\{x \cdot 0\}\!\} = 0 \le \varepsilon$ holds for every $x \in \mathbb{Z}$, this preserves the answer identically), so we may assume $d \ge 4$.

Write in lowest terms (or any positive integer denominators):
$$\alpha_k' = \frac{a_k}{q_k} \quad (a_k, q_k \in \mathbb{Z},\; q_k \ge 1,\; 0 \le a_k < q_k), \qquad \varepsilon = \frac{r}{s} \quad (r, s \in \mathbb{Z},\; s \ge 1,\; 0 \le 2r < s).$$
Set
$$M := N + 1.$$

#### Construction of $P$, $Q$, and $U$

1. **Polytope $P \subset \mathbb{R}$:**
   $$P := [1, N] = \{x \in \mathbb{R} : -x \le -1,\; x \le N\}.$$
   Clearly $P$ is a bounded, full-dimensional interval in $\mathbb{R}$ (since $N \ge 2$), with $P \cap \mathbb{Z} = \{1, \dots, N\}$.

2. **Polytope $Q \subset \mathbb{R}^2$:** Define $Q$ by the $d + 2$ integer linear inequalities in $y = (y_1, y_2)$:
   $$\begin{aligned}
   1 \le y_1 &\le d, \\
   y_2 &\le (d + 1) y_1 - d, \\
   (2k + 1) y_1 - y_2 &\le k(k + 1) \qquad \text{for all } k \in \{1, \dots, d - 1\}.
   \end{aligned}$$
   *(Geometrically, $Q = \operatorname{conv}\{(1, 1), (2, 4), \dots, (d, d^2)\}$ is the convex $d$-gon whose vertices lie on the parabola $y_2 = y_1^2$; the lower boundary consists of the chords joining $(k, k^2)$ to $(k + 1, (k + 1)^2)$, and the upper boundary is the chord joining $(1, 1)$ to $(d, d^2)$.)*

3. **Supporting functionals $L_k$:** For each $k \in \{1, \dots, d\}$, define the integer affine functional
   $$L_k(y_1, y_2) := y_2 - 2k y_1 + k^2.$$

4. **Polytope $U \subset \mathbb{R}^5$:** Write $z = (w, z') \in \mathbb{R}^2$, and define $U$ in variables $(x, y_1, y_2, w, z') \in \mathbb{R}^5$ by the $4d + 8$ integer linear inequalities:
   $$\begin{aligned}
   \text{(U1)} &\quad 1 \le x \le N, \\
   \text{(U2)} &\quad (y_1, y_2) \in Q, \\
   \text{(U3)} &\quad 0 \le w \le N, \\
   \text{(U4)} &\quad 0 \le z' \le 1, \\
   \text{(U5)} &\quad 2k y_1 - y_2 - z' \le k^2 - 1 && \text{for all } k \in \{1, \dots, d\}, \\
   \text{(U6}^+\text{)} &\quad s a_k x - q_k s w + 2k q_k s M y_1 - q_k s M y_2 + q_k s M z' \le q_k r + q_k s M (1 + k^2) && \text{for all } k \in \{1, \dots, d\}, \\
   \text{(U6}^-\text{)} &\quad -s a_k x + q_k s w + 2k q_k s M y_1 - q_k s M y_2 + q_k s M z' \le q_k r + q_k s M (1 + k^2) && \text{for all } k \in \{1, \dots, d\}.
   \end{aligned}$$
   Note that (U5) is algebraically identical to $L_k(y_1, y_2) \ge 1 - z'$, and dividing (U6$^\pm$) by $q_k s \ge 1$ shows that (U6$^+$)$\land$(U6$^-$) is algebraically identical to
   $$|\alpha_k' x - w| \le \varepsilon + M(1 - z') + M L_k(y_1, y_2). \tag{$\star_k$}$$

#### Polynomial Size, Boundedness, and Full-Dimensionality

- **Polynomial size:** There are $2$ inequalities for $P$, $d + 2$ for $Q$, and $4d + 8$ for $U$. Every coefficient and right-hand side is an integer whose absolute value is bounded by $O(d^2 \cdot q_{\max} \cdot s \cdot N)$ (where $q_{\max} = \max_k q_k$), so its bit-length is $O(\log d + \log q_{\max} + \log s + \log N)$, polynomial in the input size of $(\alpha, N, \varepsilon)$. Clearly $P, Q, U$ are constructed in polynomial time.
- **Boundedness:** For every $(y_1, y_2) \in Q$, we have $1 \le y_1 \le d$, $y_2 \le (d + 1) d - d = d^2$, and (from $k = 1$) $y_2 \ge 3 y_1 - 2 \ge 1$. Thus $Q \subseteq [1, d] \times [1, d^2]$ is a bounded convex polytope. Together with (U1)–(U4), $U \subseteq [1, N] \times [1, d] \times [1, d^2] \times [0, N] \times [0, 1]$ is a bounded convex polytope.
- **Full-dimensionality:** Since $N \ge 2$ and $d \ge 4$, consider the point $p_0 = (x, y_1, y_2, w, z') = (\frac{3}{2}, 2, \frac{51}{10}, \frac{1}{2}, \frac{1}{20})$:
  - $1 < \frac{3}{2} < 2 \le N$, $0 < \frac{1}{2} < 2 \le N$, $0 < \frac{1}{20} < 1$.
  - $1 < 2 < 4 \le d$, and $(d + 1)\cdot 2 - d = d + 2 \ge 6 > \frac{51}{10}$.
  - For every $k \in \{1, \dots, d - 1\}$, $y_2 - (2k + 1) y_1 + k(k + 1) = \frac{51}{10} - 4k - 2 + k^2 + k = (k - 1)(k - 2) + \frac{11}{10} > 0$ (since $k \in \mathbb{Z}$ implies $(k - 1)(k - 2) \ge 0$). Hence $(2, \frac{51}{10})$ lies in the interior of $Q$!
  - For every $k \in \{1, \dots, d\}$, $L_k(2, \frac{51}{10}) = \frac{51}{10} - 4k + k^2 = (k - 2)^2 + \frac{11}{10} \ge \frac{11}{10} > \frac{19}{20} = 1 - z'$, so (U5) holds strictly!
  - For every $k \in \{1, \dots, d\}$, $\varepsilon + M(1 - z') + M L_k(2, \frac{51}{10}) \ge 0 + M(\frac{19}{20} + \frac{11}{10}) = \frac{41}{20} M > N \ge |\alpha_k' x - w|$ (since $0 \le \alpha_k' x < N$ and $0 < w < N$), so (U6$^\pm$) hold strictly!
  Thus $P$, $Q$, and $U$ are all full-dimensional.

#### Key Lattice-Point Lemma

**Lemma.** Let $S := \{(j, j^2) : j \in \{1, \dots, d\}\}$. Then:
1. $S \subseteq Q \cap \mathbb{Z}^2$.
2. For every $y = (y_1, y_2) \in Q \cap \mathbb{Z}^2$ and every $k \in \{1, \dots, d\}$, we have $L_k(y) \in \mathbb{Z}_{\ge 0}$, and
   $$L_k(y) = 0 \iff y = (k, k^2).$$
   In particular, for every $y \in (Q \cap \mathbb{Z}^2) \setminus S$ and every $k \in \{1, \dots, d\}$, $L_k(y) \ge 1$.

*Proof.*
1. Fix $j \in \{1, \dots, d\}$. Clearly $1 \le j \le d$ and $j, j^2 \in \mathbb{Z}$. For the upper inequality, $(d + 1)j - d - j^2 = (j - 1)(d - j) \ge 0$. For each $k \in \{1, \dots, d - 1\}$,
   $$j^2 - (2k + 1)j + k(k + 1) = (j - k)(j - k - 1) \ge 0,$$
   because for any integers $j, k$, the quantity $m = j - k \in \mathbb{Z}$ satisfies $m(m - 1) \ge 0$. Hence $(j, j^2) \in Q \cap \mathbb{Z}^2$.
2. Let $y = (y_1, y_2) \in Q \cap \mathbb{Z}^2$. Then $y_1 \in \{1, \dots, d\}$ and $y_2 \in \mathbb{Z}$. We first show $y_2 \ge y_1^2$:
   - If $1 \le y_1 \le d - 1$, apply the chord inequality for $k = y_1$:
     $$y_2 \ge (2y_1 + 1)y_1 - y_1(y_1 + 1) = y_1^2.$$
   - If $y_1 = d$, apply the chord inequality for $k = d - 1$ (valid since $d \ge 2$):
     $$y_2 \ge (2d - 1)d - (d - 1)d = d^2 = y_1^2.$$
   Now rewrite
   $$L_k(y_1, y_2) = y_2 - 2k y_1 + k^2 = (y_2 - y_1^2) + (y_1 - k)^2.$$
   Both summands are non-negative integers, so $L_k(y) \in \mathbb{Z}_{\ge 0}$, and $L_k(y) = 0$ if and only if $y_2 = y_1^2$ and $y_1 = k$, i.e., if and only if $y = (k, k^2)$. Consequently, if $y \neq (k, k^2)$ then $L_k(y) \ge 1$. $\square$

#### Correctness of the Reduction

We prove:
$$(\exists x \in [1, N] \cap \mathbb{Z},\; \forall k \in \{1, \dots, d\},\; \{\!\{x \alpha_k'\}\!\} \le \varepsilon) \iff (\exists x \in P \cap \mathbb{Z},\; \forall y \in Q \cap \mathbb{Z}^2,\; \exists z \in \mathbb{Z}^2 : (x, y, z) \in U).$$

**($\Longrightarrow$)** Suppose $x \in [1, N] \cap \mathbb{Z} = P \cap \mathbb{Z}$ satisfies $\{\!\{x \alpha_k'\}\!\} \le \varepsilon$ for every $k \in \{1, \dots, d\}$. For each $k$, choose $w_k \in \mathbb{Z}$ with $|\alpha_k' x - w_k| \le \varepsilon$. Since $0 \le \alpha_k' < 1$, $1 \le x \le N$, and $0 \le \varepsilon < \frac{1}{2}$, we have
$$-\tfrac{1}{2} < \alpha_k' x - \varepsilon \le w_k \le \alpha_k' x + \varepsilon < N + \tfrac{1}{2},$$
and since $w_k \in \mathbb{Z}$, it follows that $0 \le w_k \le N$.

Let $y = (y_1, y_2) \in Q \cap \mathbb{Z}^2$ be arbitrary.
- *Case 1: $y = (j, j^2) \in S$ for some $j \in \{1, \dots, d\}$.* Set $z = (w, z') := (w_j, 1) \in \mathbb{Z}^2$.
  - (U1)–(U4) hold since $x \in [1, N]$, $y \in Q$, $w_j \in [0, N]$, and $z' = 1 \in [0, 1]$.
  - (U5) holds for all $k \in \{1, \dots, d\}$ since $L_k(y) \ge 0 = 1 - z'$ by the Lemma.
  - ($\star_k$) for $k = j$: $1 - z' = 0$ and $L_j(y) = 0$, and $|\alpha_j' x - w_j| \le \varepsilon$ by choice of $w_j$.
  - ($\star_k$) for $k \neq j$: $y \neq (k, k^2)$, so $L_k(y) \ge 1$ by the Lemma. Thus $\varepsilon + M(1 - z') + M L_k(y) \ge M = N + 1 > N \ge |\alpha_k' x - w_j|$ (as both $\alpha_k' x$ and $w_j$ lie in $[0, N]$).
  Hence $(x, y, z) \in U$.
- *Case 2: $y \in (Q \cap \mathbb{Z}^2) \setminus S$.* Set $z = (w, z') := (0, 0) \in \mathbb{Z}^2$.
  - (U1)–(U4) hold trivially.
  - (U5) holds for all $k \in \{1, \dots, d\}$ since $y \neq (k, k^2)$ gives $L_k(y) \ge 1 = 1 - z'$ by the Lemma.
  - ($\star_k$) holds for all $k \in \{1, \dots, d\}$ since $\varepsilon + M(1 - 0) + M L_k(y) \ge M = N + 1 > N \ge |\alpha_k' x - 0|$.
  Hence $(x, y, z) \in U$.

**($\Longleftarrow$)** Suppose $x \in P \cap \mathbb{Z} = [1, N] \cap \mathbb{Z}$ satisfies $\forall y \in Q \cap \mathbb{Z}^2 \;\exists z \in \mathbb{Z}^2 : (x, y, z) \in U$. Fix any $k \in \{1, \dots, d\}$. By part 1 of the Lemma, $y = (k, k^2) \in Q \cap \mathbb{Z}^2$, so there exists $z = (w, z') \in \mathbb{Z}^2$ such that $(x, k, k^2, w, z') \in U$.
- By (U4), $z' \in \{0, 1\}$.
- By (U5) at index $k$, $1 - z' \le L_k(k, k^2) = 0$, so $z' \ge 1$. Therefore $z' = 1$.
- Substituting $z' = 1$ and $L_k(k, k^2) = 0$ into ($\star_k$) yields $|\alpha_k' x - w| \le \varepsilon$.
Since $w \in \mathbb{Z}$, we obtain $\{\!\{x \alpha_k'\}\!\} \le \varepsilon$. As this holds for every $k \in \{1, \dots, d\}$, $x \in [1, N] \cap \mathbb{Z}$ is a `YES` witness for the `GSA` instance.

Combining Parts 1 and 2, $\mathrm{IP}_{(1,2,2)}$ is **`NP`-complete**. $\square$
