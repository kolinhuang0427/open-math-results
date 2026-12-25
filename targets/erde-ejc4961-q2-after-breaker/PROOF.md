# Proof of an Affirmative Answer to Erde–Walters (2016), Question 4

**Target:** Question 4 of Joshua Erde and Mark Walters, *"An $n$-in-a-row type game"*, *The Electronic Journal of Combinatorics* **23(3)** (2016), #P3.7, Section 7, p. 14 (see [TARGET.md](TARGET.md)).

**Label:** Written proof with exact pure-integer verification of key structural claims ([verify.py](verify.py)); not peer-reviewed and not formalized in a proof assistant.

---

## 1. Setup and Main Results

We work in the $(m, b)$-$n$-in-a-row game played on $\mathbb{Q}^2$ with $m(t) = b(t) = t$ as defined in Erde–Walters (2016, Sections 1, 2, 6, and 7):

- The game proceeds in rounds $t = 1, 2, 3, \dots$. In round $t$, Maker first claims $t$ previously unclaimed points of $\mathbb{Q}^2$, and then Breaker claims $t$ previously unclaimed points of $\mathbb{Q}^2$. No point may be claimed more than once.
- A *straight line* in $\mathbb{Q}^2$ is a set of the form $\ell \cap \mathbb{Q}^2$, where $\ell = \{(X, Y) \in \mathbb{R}^2 : a X + b Y = c\}$ with $(a, b) \in \mathbb{Q}^2 \setminus \{(0, 0)\}$ and $c \in \mathbb{Q}$.
- Breaker's claimed points split each straight line $\ell \cap \mathbb{Q}^2$ into maximal Breaker-free *line segments* (open intervals between consecutive Breaker points, rays, or the entire line if $\ell$ contains no point claimed by Breaker). Equivalently, after Breaker's turn-$T$ move, Maker has a line segment containing $n$ points if there exist $n$ distinct points $p_1, \dots, p_n \in \mathbb{Q}^2$ claimed by Maker on a common straight line $\ell$ such that no point claimed by Breaker lies on the closed segment between the two extreme points of $\{p_1, \dots, p_n\}$ along $\ell$.

Let $T^*(n) \in \mathbb{N} \cup \{\infty\}$ denote the earliest round $T \geqslant 1$ by which Maker has a strategy guaranteeing a Breaker-free line segment containing $n$ of Maker's points after Breaker's turn-$T$ move.

**Theorem 1 (Main Result).** *For every integer $n \geqslant 1$, in the $(t, t)$-$n$-in-a-row game on $\mathbb{Q}^2$, Maker can guarantee to have a Breaker-free line segment containing $n$ of Maker's points after Breaker's move. Specifically:*
1. *For $n = 1$ and $n = 2$, the exact minimum times are $T^*(1) = 1$ and $T^*(2) = 2$.*
2. *For every integer $n \geqslant 2$, Maker has an explicit strategy that, after Breaker's move on round $t := n^{2n + 1}$, produces at least $n^{2n} \geqslant 1$ entire straight lines in $\mathbb{Q}^2$ each containing $n$ of Maker's points and zero points of Breaker anywhere on the line. In particular,*
   $$T^*(n) \leqslant n^{2n + 1} \qquad \text{for all } n \geqslant 2.$$
3. *For $n \geqslant 3$, the strategy of part (2) claims only points on the parabola $Y = X^2$ during rounds $1, \dots, t - 1$, so Maker never has three collinear points before round $t$; thus the guarantee holds even under the convention that the game terminates if Maker forms a pre-Breaker winning segment on an earlier round.*

**Remark (Lower Bound).** If Maker has a Breaker-free $n$-point line segment after Breaker's move on round $T$, then Maker already had that same winning line segment before Breaker's move on round $T$. Hence $T^*(n) \geqslant \tau_n^{\mathbb{Q}^2}(t, t)$, where $\tau_n^{\mathbb{Q}^2}(t, t)$ is the ordinary winning time on $\mathbb{Q}^2$. By Theorem 1, Theorem 2(1) ($\alpha = 1$, $b(t) = t = \omega(\log t)$), and Section 6 of Erde–Walters (2016), $\tau_n^{\mathbb{Q}^2}(t, t) = (1 - o(1)) n$, so $T^*(n) \geqslant (1 - o(1)) n$. Unconditionally for every $n \geqslant 1$, Maker claims $\sum_{s=1}^T s = T(T + 1)/2$ points in $T$ rounds, so $T^*(n)(T^*(n) + 1) / 2 \geqslant n$.

---

## 2. Exact Small Cases: $T^*(1) = 1$ and $T^*(2) = 2$

**Proposition 1.** *$T^*(1) = 1$ and $T^*(2) = 2$.*

*Proof.*
- **Case $n = 1$.** On round $1$, Maker claims $m_1 := (0, 0)$ and Breaker claims some $b_1 \in \mathbb{Q}^2 \setminus \{(0, 0)\}$. After Breaker's move, the $1$-point set $\{m_1\}$ lies on a straight line (e.g., $Y = 0$) with no point of Breaker between its first and last point ($m_1$ itself). Thus $T^*(1) = 1$.
- **Case $n = 2$, lower bound.** After round $1$, Maker has claimed only $1$ point in total and therefore cannot have $2$ distinct points on any line. Hence $T^*(2) \geqslant 2$.
- **Case $n = 2$, upper bound ($T^*(2) \leqslant 2$).**
  - *Round 1:* Maker claims $m_1 := (0, 0)$. Breaker claims some $b_1 \in \mathbb{Q}^2 \setminus \{m_1\}$.
  - *Round 2 (Maker's turn):* The two distinct lines $\{Y = X\}$ and $\{Y = 2X\}$ intersect only at $m_1 \neq b_1$, so $b_1$ lies on at most one of them. Pick $s_1 \in \{1, 2\}$ such that $b_1 \notin \{Y = s_1 X\}$, and set $m_2 := (1, s_1)$. Clearly $m_2 \notin \{m_1, b_1\}$.

    Similarly, the two lines $\{Y = 3X\}$ and $\{Y = 4X\}$ intersect only at $m_1 \neq b_1$, so pick $s_2 \in \{3, 4\}$ such that $b_1 \notin \{Y = s_2 X\}$. Define two candidate points on $\{Y = s_2 X\}$:
    $$q_1 := (1, s_2), \qquad q_2 := (2, 2 s_2).$$
    Because $s_2 \in \{3, 4\}$ and $s_1 \in \{1, 2\}$, we have $s_2 \neq s_1$, so $m_2 \notin \{Y = s_2 X\} = \overline{q_1 q_2}$. Hence $m_2, q_1, q_2$ are not collinear, and the two distinct lines $\overline{m_2 q_1}$ and $\overline{m_2 q_2}$ intersect only at $m_2 \neq b_1$. Thus $b_1$ lies on at most one of $\overline{m_2 q_1}$ and $\overline{m_2 q_2}$. Pick $m_3 \in \{q_1, q_2\}$ such that $b_1 \notin \overline{m_2 m_3}$. Since $m_3 \in \{Y = s_2 X\}$ with nonzero $X$-coordinate and $b_1, m_2 \notin \{Y = s_2 X\}$, the points $m_1, m_2, m_3, b_1$ are pairwise distinct. Maker claims $\{m_2, m_3\}$ on turn $2$.
  - *Round 2 (after Breaker's turn):* Because $m_2 = (1, s_1)$ and $m_3 = (k, k s_2)$ ($k \in \{1, 2\}$) satisfy $s_1 \neq s_2$, the determinant $\det\begin{pmatrix} 1 & k \\ s_1 & k s_2 \end{pmatrix} = k(s_2 - s_1) \neq 0$, so $\triangle m_1 m_2 m_3$ is non-degenerate. Its three sidelines intersect pairwise only at the vertices $m_1, m_2, m_3$, so the three open line segments
    $$e_{ab} := \{(1 - \lambda) m_a + \lambda m_b : \lambda \in (0, 1) \cap \mathbb{Q}\} \qquad (1 \leqslant a < b \leqslant 3)$$
    are pairwise disjoint. By construction, $b_1$ does not lie on any of the three sidelines $\overline{m_1 m_2}, \overline{m_1 m_3}, \overline{m_2 m_3}$, so $b_1 \notin e_{12} \cup e_{13} \cup e_{23}$. On Breaker's turn $2$, Breaker claims $2$ points $b_2, b_3 \in \mathbb{Q}^2 \setminus \{m_1, m_2, m_3, b_1\}$, which can intersect at most $2$ of the $3$ pairwise disjoint open segments $e_{12}, e_{13}, e_{23}$. Hence at least one pair $\{m_a, m_b\}$ has no point of $\{b_1, b_2, b_3\}$ strictly between $m_a$ and $m_b$ (and neither $m_a$ nor $m_b$ belongs to Breaker). Thus Maker has a Breaker-free $2$-point line segment after Breaker's turn-$2$ move, giving $T^*(2) = 2$. $\blacksquare$

---

## 3. The Projected Hypercube Theorem

To beat Breaker for arbitrary $n \geqslant 2$, we construct a finite point set $P \subset \mathbb{Z}^2 \subset \mathbb{Q}^2$ together with a family $\mathcal{L}$ of $n$-point lines in $P$ such that every point of $P$ has high line degree ($d = 2n + 1$), while every point of $\mathbb{R}^2 \setminus P$ lies on **at most two** lines of $\mathcal{L}$.

### 3.1. Signed Base-$B$ Uniqueness

**Lemma 1 (Signed Base-$B$ Uniqueness).** *Let $B \geqslant 2$ and $M \geqslant 1$ be integers satisfying $M \leqslant B - 1$. Let $E \subset \mathbb{Z}_{\geqslant 0}$ be a finite set of distinct nonnegative integers, and let $(\alpha_e)_{e \in E}$ be integers with $|\alpha_e| \leqslant M$ for all $e \in E$. If*
$$\sum_{e \in E} \alpha_e B^e = 0,$$
*then $\alpha_e = 0$ for every $e \in E$.*

*Proof.* Suppose for contradiction that $E' := \{e \in E : \alpha_e \neq 0\}$ is nonempty, and let $e^* := \max E' \geqslant 0$. Since $\alpha_{e^*} \in \mathbb{Z} \setminus \{0\}$, we have $|\alpha_{e^*}| \geqslant 1$. Rearranging the sum gives
$$B^{e^*} \leqslant |\alpha_{e^*}| B^{e^*} = \left| - \sum_{e \in E' \setminus \{e^*\}} \alpha_e B^e \right| \leqslant \sum_{e = 0}^{e^* - 1} M B^e = M \frac{B^{e^*} - 1}{B - 1} \leqslant B^{e^*} - 1 < B^{e^*},$$
where the geometric sum identity holds both for $e^* \geqslant 1$ and for $e^* = 0$ (when the sum is empty and both sides equal $0$). This contradiction forces $E' = \emptyset$. $\blacksquare$

### 3.2. Construction and Incidence Properties

Fix integers $n \geqslant 2$ and $d \geqslant 2$, and set
$$B := d n.$$
Note that $B \geqslant 4$ and
$$d(n - 1) = d n - d = B - d \leqslant B - 1.$$
For each $r \in \{0, 1, \dots, d - 1\}$, define
$$y_r := B^{2^r} \in \mathbb{Z}_{> 0}, \qquad \mathbf{v}_r := (1, y_r) \in \mathbb{Z}^2.$$
Since $B \geqslant 4$ and $0 < 2^0 < 2^1 < \dots < 2^{d - 1}$, we have $1 < y_0 < y_1 < \dots < y_{d - 1}$.

Let $Q := \{0, 1, \dots, n - 1\}^d$, and define the projection $\pi : Q \to \mathbb{Z}^2$ by
$$\pi(x_0, \dots, x_{d - 1}) := \sum_{r = 0}^{d - 1} x_r \mathbf{v}_r = \left( \sum_{r = 0}^{d - 1} x_r,\; \sum_{r = 0}^{d - 1} x_r y_r \right).$$
Let $P := \pi(Q) \subset \mathbb{Z}^2$. For each direction $i \in \{0, 1, \dots, d - 1\}$ and each base vector $c = (c_0, \dots, c_{d - 1}) \in Q_i := \{x \in Q : x_i = 0\}$, let
$$L_{i, c} := \{c + s \mathbf{e}_i : s \in \{0, 1, \dots, n - 1\}\} \subset Q,$$
where $\mathbf{e}_i$ is the $i$-th standard basis vector, and define the affine line in $\mathbb{R}^2$
$$\ell_{i, c} := \left\{ (X, Y) \in \mathbb{R}^2 : y_i X - Y = C_{i, c} \right\}, \qquad C_{i, c} := \sum_{\substack{0 \leqslant r \leqslant d - 1 \\ r \neq i}} c_r (y_i - y_r) = \sum_{r = 0}^{d - 1} c_r (y_i - y_r).$$
(The last equality holds because $y_i - y_i = 0$, and also $c_i = 0$.) Define the family of lines
$$\mathcal{L} := \left\{ \ell_{i, c} : 0 \leqslant i \leqslant d - 1,\; c \in Q_i \right\}.$$

Observe that for every $x = c + s \mathbf{e}_i \in L_{i, c}$ ($s \in \{0, \dots, n - 1\}$), the point $(X, Y) = \pi(x)$ has $X = s + \sum_{r \neq i} c_r$ and $Y = s y_i + \sum_{r \neq i} c_r y_r$, so
$$y_i X - Y = y_i s + \sum_{r \neq i} c_r y_i - s y_i - \sum_{r \neq i} c_r y_r = \sum_{r \neq i} c_r (y_i - y_r) = C_{i, c}.$$
Therefore $\pi(L_{i, c}) \subset \ell_{i, c} \cap P$.

**Theorem 2 (Projected Hypercube Theorem).** *For all integers $n \geqslant 2$ and $d \geqslant 2$, the point set $P \subset \mathbb{Z}^2$ and line family $\mathcal{L}$ defined above satisfy:*
1. *(Injectivity) $\pi : Q \to P$ is a bijection, so $|P| = n^d$ and every line $\ell_{i, c} \in \mathcal{L}$ contains the $n$ distinct points $\pi(L_{i, c}) \subset P$.*
2. *(Line distinctness) The map $(i, c) \mapsto \ell_{i, c}$ is injective, so $|\mathcal{L}| = d n^{d - 1}$.*
3. *(No triple concurrency outside $P$) Every point $p \in \mathbb{R}^2 \setminus P$ lies on at most two distinct lines of $\mathcal{L}$. Equivalently, if three distinct lines of $\mathcal{L}$ are concurrent at $p \in \mathbb{R}^2$, then $p \in P$.*

*Proof.*

**Proof of (1).** Suppose $\pi(x) = \pi(x')$ for $x, x' \in Q$. Comparing $Y$-coordinates gives
$$\sum_{r = 0}^{d - 1} (x_r - x'_r) B^{2^r} = 0.$$
The exponents $2^0 < 2^1 < \dots < 2^{d - 1}$ are pairwise distinct nonnegative integers, and every coefficient satisfies $|x_r - x'_r| \leqslant n - 1 \leqslant d(n - 1) \leqslant B - 1$. By Lemma 1, $x_r = x'_r$ for all $r$, so $x = x'$. Hence $|P| = |Q| = n^d$, and $|\pi(L_{i, c})| = |L_{i, c}| = n$.

**Proof of (2).** Suppose $\ell_{i, c} = \ell_{j, c'}$ with $0 \leqslant i, j \leqslant d - 1$, $c \in Q_i$, and $c' \in Q_j$. The slope of $\ell_{i, c}$ is $y_i$ and the slope of $\ell_{j, c'}$ is $y_j$. Since $y_0 < y_1 < \dots < y_{d - 1}$, equality of lines forces $y_i = y_j$, hence $i = j$. Then equality of $Y$-intercepts forces $C_{i, c} = C_{i, c'}$, which expands as
$$\left( \sum_{\substack{0 \leqslant r \leqslant d - 1 \\ r \neq i}} (c_r - c'_r) \right) B^{2^i} + \sum_{\substack{0 \leqslant r \leqslant d - 1 \\ r \neq i}} (c'_r - c_r) B^{2^r} = 0.$$
The exponents $\{2^r : 0 \leqslant r \leqslant d - 1\}$ are pairwise distinct nonnegative integers. Every coefficient has absolute value bounded by:
- for $r \neq i$: $|c'_r - c_r| \leqslant n - 1 \leqslant B - 1$;
- for $r = i$: $\left|\sum_{r \neq i} (c_r - c'_r)\right| \leqslant (d - 1)(n - 1) \leqslant d(n - 1) \leqslant B - 1$.

By Lemma 1, every coefficient vanishes, so $c_r = c'_r$ for all $r \neq i$. Since also $c_i = c'_i = 0$, we conclude $c = c'$. Thus $|\mathcal{L}| = \sum_{i = 0}^{d - 1} |Q_i| = d n^{d - 1}$.

**Proof of (3).** Let $\ell_1 = \ell_{i, c}$, $\ell_2 = \ell_{j, c'}$, $\ell_3 = \ell_{k, c''}$ be three distinct lines in $\mathcal{L}$ passing through a common point $p = (X, Y) \in \mathbb{R}^2$. Two distinct lines in $\mathcal{L}$ with the same direction index have equal slopes and distinct $Y$-intercepts (by part (2)), so they are parallel and disjoint. Hence $i, j, k$ must be pairwise distinct. Reordering $\ell_1, \ell_2, \ell_3$ if necessary, assume $0 \leqslant i < j < k \leqslant d - 1$.

Since $p = (X, Y)$ satisfies the three equations
$$y_i X - Y = C_{i, c}, \qquad y_j X - Y = C_{j, c'}, \qquad y_k X - Y = C_{k, c''},$$
taking their linear combination with weights $(y_k - y_j)$, $(y_i - y_k)$, and $(y_j - y_i)$ eliminates both $X$ and $Y$ (as $y_i(y_k - y_j) + y_j(y_i - y_k) + y_k(y_j - y_i) = 0$ and $(y_k - y_j) + (y_i - y_k) + (y_j - y_i) = 0$), yielding
$$\Delta := (y_k - y_j) C_{i, c} + (y_i - y_k) C_{j, c'} + (y_j - y_i) C_{k, c''} = 0.$$

Using $C_{i, c} = \sum_{r = 0}^{d - 1} c_r (y_i - y_r)$ and the analogous formulas for $C_{j, c'}$ and $C_{k, c''}$, write $\Delta = \sum_{r = 0}^{d - 1} T_r$, where
$$T_r := c_r (y_i - y_r)(y_k - y_j) + c'_r (y_j - y_r)(y_i - y_k) + c''_r (y_k - y_r)(y_j - y_i).$$
We expand $T_r$ directly into degree-$2$ monomials $y_a y_b$ ($0 \leqslant a \leqslant b \leqslant d - 1$):

- **For each $r \notin \{i, j, k\}$:**
  $$T_r = (c'_r - c_r) y_r y_k + (c_r - c''_r) y_r y_j + (c''_r - c'_r) y_r y_i + (c'_r - c_r) y_i y_j + (c_r - c''_r) y_i y_k + (c''_r - c'_r) y_j y_k.$$
- **For $r = i$** (recalling $c_i = 0$):
  $$T_i = c'_i (y_j - y_i)(y_i - y_k) + c''_i (y_k - y_i)(y_j - y_i) = (c''_i - c'_i)(y_i - y_j)(y_i - y_k) = (c''_i - c'_i)(y_i^2 - y_i y_j - y_i y_k + y_j y_k).$$
- **For $r = j$** (recalling $c'_j = 0$):
  $$T_j = c_j (y_i - y_j)(y_k - y_j) + c''_j (y_k - y_j)(y_j - y_i) = (c_j - c''_j)(y_j - y_i)(y_j - y_k) = (c_j - c''_j)(y_j^2 - y_i y_j - y_j y_k + y_i y_k).$$
- **For $r = k$** (recalling $c''_k = 0$):
  $$T_k = c_k (y_i - y_k)(y_k - y_j) + c'_k (y_j - y_k)(y_i - y_k) = (c'_k - c_k)(y_k - y_i)(y_k - y_j) = (c'_k - c_k)(y_k^2 - y_i y_k - y_j y_k + y_i y_j).$$

Now substitute $y_a y_b = B^{2^a + 2^b}$ for $0 \leqslant a \leqslant b \leqslant d - 1$. First, we verify that all $\binom{d + 1}{2}$ exponents $e(a, b) := 2^a + 2^b$ ($0 \leqslant a \leqslant b \leqslant d - 1$) are pairwise distinct:
- If $a = b$, then $e(a, a) = 2^{a + 1}$ has binary Hamming weight $1$ (a single $1$-bit at position $a + 1$), uniquely determining $a$.
- If $a < b$, then $e(a, b) = 2^a + 2^b$ has binary Hamming weight $2$ (exactly two $1$-bits at positions $a$ and $b$), uniquely determining the ordered pair $(a, b)$.

Next, collect the coefficient of every monomial $y_a y_b$ appearing in $\Delta = \sum_{r = 0}^{d - 1} T_r$:
- For each $r \notin \{i, j, k\}$, the monomials $y_r y_k$, $y_r y_j$, $y_r y_i$ appear only in $T_r$, with coefficients $c'_r - c_r$, $c_r - c''_r$, and $c''_r - c'_r$, each of absolute value at most $n - 1 \leqslant B - 1$.
- The squared monomials $y_i^2$, $y_j^2$, $y_k^2$ appear only in $T_i$, $T_j$, $T_k$ respectively, with coefficients $c''_i - c'_i$, $c_j - c''_j$, and $c'_k - c_k$, each of absolute value at most $n - 1 \leqslant B - 1$.
- The three mixed monomials $y_i y_j$, $y_i y_k$, $y_j y_k$ have coefficients:
  $$\alpha_{ij} = \sum_{r \notin \{i, j, k\}} (c'_r - c_r) - (c''_i - c'_i) - (c_j - c''_j) + (c'_k - c_k),$$
  $$\alpha_{ik} = \sum_{r \notin \{i, j, k\}} (c_r - c''_r) - (c''_i - c'_i) + (c_j - c''_j) - (c'_k - c_k),$$
  $$\alpha_{jk} = \sum_{r \notin \{i, j, k\}} (c''_r - c'_r) + (c''_i - c'_i) - (c_j - c''_j) - (c'_k - c_k).$$
  Each of $\alpha_{ij}, \alpha_{ik}, \alpha_{jk}$ is a sum of $(d - 3) + 3 = d$ differences of integers in $\{0, \dots, n - 1\}$, so each has absolute value at most $d(n - 1) \leqslant B - 1$.

No other monomials occur in $\Delta$. Because all exponents $2^a + 2^b$ are pairwise distinct nonnegative integers and every coefficient has absolute value at most $B - 1$, Lemma 1 applied to $\Delta = 0$ forces every coefficient to be $0$. In particular:
- for every $r \notin \{i, j, k\}$, $c'_r - c_r = 0$ and $c_r - c''_r = 0$, hence $c_r = c'_r = c''_r$;
- from the coefficients of $y_i^2, y_j^2, y_k^2$, we have $c'_i = c''_i$, $c_j = c''_j$, and $c_k = c'_k$.

Define $w = (w_0, \dots, w_{d - 1}) \in \{0, \dots, n - 1\}^d = Q$ by setting
$$w_r := c_r = c'_r = c''_r \quad (r \notin \{i, j, k\}), \qquad w_i := c'_i = c''_i, \qquad w_j := c_j = c''_j, \qquad w_k := c_k = c'_k.$$
Then $w$ agrees with $c$ in every coordinate except possibly $i$ (where $c_i = 0$), so $w = c + w_i \mathbf{e}_i \in L_{i, c}$. Similarly, $w = c' + w_j \mathbf{e}_j \in L_{j, c'}$ and $w = c'' + w_k \mathbf{e}_k \in L_{k, c''}$. Therefore $\pi(w) \in \ell_1 \cap \ell_2 \cap \ell_3$. Since $\ell_1$ and $\ell_2$ have distinct slopes $y_i \neq y_j$, their intersection $\ell_1 \cap \ell_2$ consists of a unique point in $\mathbb{R}^2$. As both $p$ and $\pi(w)$ lie in $\ell_1 \cap \ell_2$, we conclude that $p = \pi(w) \in P$. $\blacksquare$

---

## 4. Explicit Winning Strategy for Maker (Proof of Theorem 1)

Part (1) of Theorem 1 is Proposition 1. We now prove parts (2) and (3) for every integer $n \geqslant 2$.

Set $d := 2n + 1 \geqslant 5$ and $t := n^d = n^{2n + 1}$. Let $P \subset \mathbb{Z}^2$ and $\mathcal{L}$ be the projected hypercube configuration of Theorem 2 for parameters $(n, d)$, so $|P| = n^d = t$ and $|\mathcal{L}| = d n^{d - 1} = (2n + 1) n^{2n}$.

### Phase 1: Rounds $1, 2, \dots, t - 1$

On each turn $s \in \{1, \dots, t - 1\}$, Maker claims the points $(x, x^2) \in \mathbb{Z}^2 \subset \mathbb{Q}^2$ for the $s$ smallest positive integers $x \in \mathbb{Z}_{> 0}$ such that $(x, x^2)$ is currently unclaimed. (This is always possible because only finitely many points have been claimed before Maker's turn $s$, while $\{(x, x^2) : x \in \mathbb{Z}_{> 0}\}$ is infinite.)

**Non-collinearity before round $t$ (Part (3)).** For any three integers $0 < x_1 < x_2 < x_3$, the slopes between consecutive points on $Y = X^2$ satisfy
$$\frac{x_2^2 - x_1^2}{x_2 - x_1} = x_1 + x_2 < x_2 + x_3 = \frac{x_3^2 - x_2^2}{x_3 - x_2},$$
so no three of Maker's points from rounds $1, \dots, t - 1$ are collinear. In particular, for $n \geqslant 3$, Maker never forms an $n$-point collinear set prior to round $t$.

### Phase 2: Round $t$ (Shift Selection and Single-Turn Deployment)

Immediately before Maker's turn $t$, let $S_{\mathrm{prev}} \subset \mathbb{Q}^2$ denote the finite set of all points claimed by either player during rounds $1, \dots, t - 1$. Then
$$|S_{\mathrm{prev}}| = 2 \sum_{s = 1}^{t - 1} s = t(t - 1).$$

For each integer $R \in \mathbb{Z}$, consider the horizontal translate
$$P + (R, 0) := \{(X + R, Y) : (X, Y) \in P\} \subset \mathbb{Z}^2, \qquad \mathcal{L} + (R, 0) := \{\ell + (R, 0) : \ell \in \mathcal{L}\}.$$
Fix a line $\ell_{i, c} = \{y_i X - Y = C_{i, c}\} \in \mathcal{L}$ and a point $q = (X_0, Y_0) \in S_{\mathrm{prev}}$. Then
$$q \in \ell_{i, c} + (R, 0) \iff (X_0 - R, Y_0) \in \ell_{i, c} \iff y_i (X_0 - R) - Y_0 = C_{i, c} \iff R = X_0 - \frac{Y_0 + C_{i, c}}{y_i}.$$
Because $y_i = B^{2^i} > 0$ is nonzero, for each pair $(\ell, q) \in \mathcal{L} \times S_{\mathrm{prev}}$ there is **at most one** integer $R \in \mathbb{Z}$ such that $q \in \ell + (R, 0)$. Hence the set of forbidden shifts
$$\mathcal{R}_{\mathrm{bad}} := \{R \in \mathbb{Z} : \exists\, \ell \in \mathcal{L},\; \exists\, q \in S_{\mathrm{prev}} \text{ with } q \in \ell + (R, 0)\}$$
has cardinality at most $|\mathcal{L}| \cdot |S_{\mathrm{prev}}|$.

Therefore the finite set $\{0, 1, \dots, |\mathcal{L}| \cdot |S_{\mathrm{prev}}|\}$ (which contains $|\mathcal{L}| \cdot |S_{\mathrm{prev}}| + 1$ integers) contains at least one integer $R^* \notin \mathcal{R}_{\mathrm{bad}}$. Define
$$P' := P + (R^*, 0) \subset \mathbb{Z}^2 \subset \mathbb{Q}^2, \qquad \mathcal{L}' := \mathcal{L} + (R^*, 0).$$

1. **Legality of Maker's turn-$t$ move.** Every point $p = \pi(x) \in P$ lies on at least one line of $\mathcal{L}$ (for instance, letting $c \in Q_0$ agree with $x$ on all coordinates $r \geqslant 1$ and $c_0 = 0$, we have $x = c + x_0 \mathbf{e}_0 \in L_{0, c}$ and hence $\pi(x) \in \ell_{0, c}$). Thus $P' \subset \bigcup_{\ell' \in \mathcal{L}'} \ell'$. Because $R^* \notin \mathcal{R}_{\mathrm{bad}}$, every line $\ell' \in \mathcal{L}'$ is disjoint from $S_{\mathrm{prev}}$; in particular, $P' \cap S_{\mathrm{prev}} = \emptyset$. By Theorem 2(1), $|P'| = |P| = n^d = t$. Maker therefore legally claims all $t$ points of $P'$ on turn $t$.

2. **Survival after Breaker's turn-$t$ move.** Let $B_t \subset \mathbb{Q}^2$ be the set of $t$ points claimed by Breaker on Breaker's turn $t$. Since points cannot be claimed twice, $B_t \cap P' = \emptyset$, so $B_t \subset \mathbb{Q}^2 \setminus P' \subset \mathbb{R}^2 \setminus P'$.

   Translation by $(R^*, 0)$ is a bijection of $\mathbb{R}^2$ preserving lines and incidences, so by Theorem 2(3) every point $b \in B_t \subset \mathbb{R}^2 \setminus P'$ lies on **at most two** lines of $\mathcal{L}'$. Counting incidences between $B_t$ and $\mathcal{L}'$, the number of lines in $\mathcal{L}'$ that contain at least one point of $B_t$ is at most
   $$\sum_{b \in B_t} |\{\ell' \in \mathcal{L}' : b \in \ell'\}| \leqslant 2 |B_t| = 2 t = 2 n^{2n + 1}.$$
   By Theorem 2(2),
   $$|\mathcal{L}'| = |\mathcal{L}| = (2n + 1) n^{2n} = 2 n^{2n + 1} + n^{2n}.$$
   Consequently, at least
   $$|\mathcal{L}'| - 2 t = n^{2n} \geqslant 1$$
   lines $\ell' \in \mathcal{L}'$ contain no point of $B_t$. Because $R^* \notin \mathcal{R}_{\mathrm{bad}}$, no line of $\mathcal{L}'$ contains any point of $S_{\mathrm{prev}}$ either (in particular, none of Breaker's points from rounds $1, \dots, t - 1$).

   Every such surviving line $\ell' \in \mathcal{L}'$ is therefore an entire straight line in $\mathbb{Q}^2$ containing $n$ distinct points claimed by Maker (namely $\pi(L_{i, c}) + (R^*, 0) \subset P'$) and zero points claimed by Breaker anywhere on $\ell'$. In particular, after Breaker's move on round $t = n^{2n + 1}$, Maker has at least $n^{2n} \geqslant 1$ Breaker-free line segments (indeed, entire Breaker-free lines) each containing $n$ of Maker's points. This completes the proof of Theorem 1. $\blacksquare$

---

## 5. Scope and Non-Claims

- **Established:**
  1. Complete affirmative answer to the existence question of Erde–Walters (2016, Question 4) for every integer $n \geqslant 1$.
  2. Exact optimal minimum rounds $T^*(1) = 1$ and $T^*(2) = 2$.
  3. Explicit finite upper bound $T^*(n) \leqslant n^{2n + 1}$ for all $n \geqslant 2$ (yielding at least $n^{2n}$ completely Breaker-free straight lines of $n$ Maker points after Breaker's turn-$t$ move, simultaneously valid on $\mathbb{Q}^2$, $\mathbb{Z}^2$, and $\mathbb{R}^2$, and avoiding premature pre-Breaker wins for all $n \geqslant 3$).
- **Not claimed:**
  1. We do **not** determine the exact value or asymptotic growth rate of $T^*(n)$ between $(1 - o(1)) n$ and $n^{2n + 1}$ for $n \geqslant 3$.
  2. We do **not** address Questions 1, 2, 3, or 5 of Erde–Walters (2016, Section 7).
  3. This proof has not undergone external peer review or formal verification in a proof assistant.

---

## 6. Mechanical Verification

The exact pure-integer script [verify.py](verify.py) (zero floating point, zero division, zero exponentiation operators, verified by its own AST self-audit) checks:

1. Proposition 1 ($T^*(2) = 2$) exhaustively across all $2{,}688$ rational Turn-1 Breaker coordinate tuples $b_1 = (p_x / q_x, p_y / q_y) \neq (0, 0)$ with $q_x, q_y \in \{1, 2, 3, 4\}$ and $p_x, p_y \in \{-6, \dots, 6\}$, verifying distinctness, non-collinearity, and complete sideline avoidance via exact integer cross-products.
2. The exact symbolic monomial expansion of $\Delta$ in Theorem 2(3) ($420$ extremal/varied cases across $3 \leqslant d \leqslant 7$, $n \in \{2, 3, 4\}$), uniqueness of all $\binom{d+1}{2}$ exponents $2^a + 2^b$ up to $d = 12$, and the coefficient bound $|\alpha| \leqslant d(n - 1) \leqslant B - 1$.
3. Theorem 2 exhaustively on $(n, d) \in \{(2, 5), (3, 3), (3, 4), (4, 3)\}$ (including the exact $n = 2$, $d = 2n + 1 = 5$ Theorem 1 parameters with $|P| = 32$, $|\mathcal{L}| = 80$, and all $40{,}960$ direction-distinct triples, plus $(3, 4)$ with $|P| = 81$, $|\mathcal{L}| = 108$, and all $78{,}732$ triples), confirming zero triple intersections outside $P$.
4. Parabola non-collinearity (all $\binom{40}{3} = 9{,}880$ triples), explicit horizontal shift $R^*$ avoidance against adversarial $S_{\mathrm{prev}}$ of size $t(t - 1) = 992$ for $(n, d) = (2, 5)$, and adversarial Turn-$32$ Breaker play leaving at least $16 = 2^4$ Breaker-free lines.

Run command:

```bash
.venv/bin/python -B -W error -u targets/erde-ejc4961-q2-after-breaker/verify.py
```
