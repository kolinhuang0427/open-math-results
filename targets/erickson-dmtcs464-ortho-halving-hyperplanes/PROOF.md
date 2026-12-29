# Disproof — Balanced Opposite Orthants from $d$ Mutually Orthogonal Halving Hyperplanes in $\mathbb{R}^d$ (`erickson-dmtcs464-ortho-halving-hyperplanes`)

**Target:** Jeff Erickson, Ferran Hurtado, and Pat Morin, *Centerpoint Theorems for Wedges*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* **11:1** (2009), pp. 45–54 (`doi:10.46298/dmtcs.464`, `hal:hal-00988186`), Section 5, Open Problem 4, p. 53.

**Exact Question (Section 5, Open Problem 4, p. 53):**
> *"Given a set $S$ of $n$ points in $\mathbb{R}^d$ is it the case that we can always find an arrangement of $d$ mutually orthogonal halving hyperplanes of $S$ such that cells with opposite sign vectors in the arrangement contain the same number of points of $S$?"*

**Answer:** **NO** — for **every dimension $d \ge 5$**, there exists a finite point set $S \subset \mathbb{R}^d$ of even cardinality $n = |S|$ in general position (no $d + 1$ points lie on an affine hyperplane; indeed $S$ may be chosen in $\mathbb{Q}^d$, or scaled to $\mathbb{Z}^d$) admitting **no** arrangement of $d$ mutually orthogonal halving hyperplanes whose opposite orthants contain equal numbers of points of $S$. This failure holds simultaneously under **every** boundary convention (open orthants, closed orthants, hyperplanes forbidden to contain points of $S$, hyperplanes allowed to contain points of $S$, and arbitrary assignment of points lying on hyperplanes).

*(Remark: The answer is YES for $d = 2$ [elementary] and $d = 3$ [Fekete–Meijer]; the single dimension $d = 4$ remains open between $d = 3$ and our theorem for all $d \ge 5$.)*

---

## Main Theorem

Let $d \ge 5$ be an integer. An arrangement of $d$ mutually orthogonal affine hyperplanes in $\mathbb{R}^d$ is specified by an orthogonal matrix $U \in O(d)$ with orthonormal rows $u_1, \dots, u_d \in \mathbb{R}^d$ and an offset vector $t = (t_1, \dots, t_d) \in \mathbb{R}^d$, defining
$$H_i(U, t) := \{x \in \mathbb{R}^d : u_i \cdot x = t_i\}, \qquad H_i^\pm(U, t_i) := \{x \in \mathbb{R}^d : \pm(u_i \cdot x - t_i) > 0\}.$$
For each sign vector $s = (s_1, \dots, s_d) \in \{-1, +1\}^d$, define the open orthant and closed orthant
$$O_s(U, t) := \bigcap_{i=1}^d H_i^{s_i}(U, t_i), \qquad \overline{O}_s(U, t) := \{x \in \mathbb{R}^d : s_i(u_i \cdot x - t_i) \ge 0 \;\forall i \in [d]\}.$$
A hyperplane $H_i(U, t)$ is a **halving hyperplane** of a finite point set $S \subset \mathbb{R}^d$ if
$$|H_i^+(U, t_i) \cap S| \le \frac{|S|}{2} \qquad\text{and}\qquad |H_i^-(U, t_i) \cap S| \le \frac{|S|}{2}.$$
(When $|S|$ is even and $H_i \cap S = \emptyset$, this reduces to $|H_i^+ \cap S| = |H_i^- \cap S| = |S|/2$.)

**Theorem 1.** *For every integer $d \ge 5$, there exists a finite set $S \subset \mathbb{R}^d$ (in fact $S \subset \mathbb{Q}^d$, and by rescaling $S \subset \mathbb{Z}^d$) of even cardinality $n = |S|$ in general position such that for **every** $(U, t) \in O(d) \times \mathbb{R}^d$ for which $H_1(U, t), \dots, H_d(U, t)$ are halving hyperplanes of $S$, there exists a sign vector $s \in \{-1, +1\}^d$ with*
$$\bigl|\,|O_s(U, t) \cap S| - |O_{-s}(U, t) \cap S|\,\bigr| > d^2.$$
*Because $S$ is in general position, each hyperplane contains at most $d$ points of $S$, so $\bigl|S \cap \bigcup_{i=1}^d H_i(U, t)\bigr| \le d^2$. Consequently, no arrangement of $d$ mutually orthogonal halving hyperplanes balances opposite orthants under open-orthant counts, closed-orthant counts, or any assignment of points lying on the hyperplanes.*

*(Note: Adding any single point $p$—chosen in $\mathbb{Q}^d \setminus \bigcup_{T \subseteq S,\, 1 \le |T| \le d} \mathrm{aff}(T)$ to preserve general position—changes each orthant count by at most $1$ and every halving hyperplane of $S \cup \{p\}$ remains halving for $S$ since $n$ is even; by choosing $\frac{\varepsilon_0}{8} N > d^2 + 1$ so the open-orthant gap exceeds $d^2 + 1$, the conclusion also holds for odd cardinality $n + 1$.)*

---

## Proof

Fix any integer $d \ge 5$. Write $S_+ := \{s \in \{-1, +1\}^d : s_1 = +1\}$ (so $|S_+| = 2^{d-1}$) and
$$\mathcal{I}_d := \{I \subseteq [d] : |I| \text{ is odd and } |I| \ge 3\}, \qquad K := |\mathcal{I}_d|.$$
For $I \subseteq [d]$ and $s \in \{-1, +1\}^d$, write $\chi_I(s) := \prod_{i \in I} s_i$. We use the convention $\mathrm{sgn}(r) := +1$ for $r > 0$, $-1$ for $r < 0$, and $0$ for $r = 0$.

The proof proceeds in four completely self-contained steps:
1. Reduce opposite-orthant balance to the simultaneous vanishing of $K = 2^{d-1} - d$ odd character moments, observing $K > \dim O(d) = \binom{d}{2}$ for all $d \ge 5$.
2. Construct a finite set $A = \{a_1, \dots, a_m\} \subset [-1, 1]^d$ and a smooth Gaussian-mixture family $\mu_u$ ($u \in (0, \eta_0)^m$) whose moment Jacobian $D_u c(u, U)$ has full row rank $K$ for all $(u, U) \in (0, \eta_0)^m \times O(d)$.
3. Apply the Regular Value Theorem (and the elementary fact that a $C^1$ image of a lower-dimensional manifold has measure zero) to obtain a strictly positive $C^\infty$ probability measure $\mu = \mu_{u^*}$ for which $\varepsilon_0 := \min_{U \in O(d)} \max_{s \in S_+} |\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))| > 0$, and prove uniform stability of the median offsets $t(U)$.
4. Deterministically discretize $\mu$ into a finite general-position set $S \subset \mathbb{Q}^d$ (or $\mathbb{Z}^d$) of even cardinality using an axis-aligned cube grid, inheriting a strict imbalance $> d^2$ for every orthogonal halving arrangement.

---

### Lemma 1 (Dimension Count and Odd Character Moments)

1. $K = |\mathcal{I}_d| = 2^{d-1} - d$, and $K > \binom{d}{2} = \dim O(d)$ for every integer $d \ge 5$.
2. Let $\mu$ be any finite Borel measure on $\mathbb{R}^d$ assigning measure $0$ to every affine hyperplane. For every $(U, t) \in O(d) \times \mathbb{R}^d$ and every $I \in \mathcal{I}_d$, define
   $$c_I(\mu, U, t) := \int_{\mathbb{R}^d} \Bigl(\prod_{i \in I} \mathrm{sgn}(u_i \cdot x - t_i)\Bigr)\,d\mu(x).$$
   Then
   $$c_I(\mu, U, t) = \sum_{s \in S_+} \chi_I(s)\,\bigl(\mu(O_s(U, t)) - \mu(O_{-s}(U, t))\bigr),$$
   and hence
   $$\max_{s \in S_+} \bigl|\mu(O_s(U, t)) - \mu(O_{-s}(U, t))\bigr| \ge \frac{1}{2^{d-1}} \max_{I \in \mathcal{I}_d} |c_I(\mu, U, t)|.$$

**Proof.**
(1) By the binomial theorem, the total number of odd-cardinality subsets of $[d]$ is $\sum_{j \text{ odd}} \binom{d}{j} = \frac{1}{2}((1+1)^d - (1-1)^d) = 2^{d-1}$. Removing the $d$ singleton subsets gives $K = 2^{d-1} - d$. We show $2^{d-1} - d > \binom{d}{2}$ for all $d \ge 5$ by induction: at $d = 5$, $2^4 - 5 = 11 > 10 = \binom{5}{2}$. Assuming the inequality holds for $d \ge 5$, advancing to $d + 1$ increases the left-hand side by $(2^d - (d+1)) - (2^{d-1} - d) = 2^{d-1} - 1$ and the right-hand side by $\binom{d+1}{2} - \binom{d}{2} = d$. Since $2^{d-1} - 1 \ge d$ for all $d \ge 5$ (at $d = 5$, $15 > 5$, and each step increases the left side by $2^{d-1} \ge 16$ and the right side by $1$), the inequality holds for all $d \ge 5$.

(2) Since $\mu\bigl(\bigcup_{i=1}^d H_i(U, t)\bigr) = 0$, the integrand equals $\chi_I(s)$ on each open orthant $O_s(U, t)$, giving
$$c_I(\mu, U, t) = \sum_{s \in \{-1, +1\}^d} \chi_I(s)\,\mu(O_s(U, t)) = \sum_{s \in S_+} \bigl(\chi_I(s)\,\mu(O_s(U, t)) + \chi_I(-s)\,\mu(O_{-s}(U, t))\bigr).$$
Because $|I|$ is odd, $\chi_I(-s) = (-1)^{|I|} \chi_I(s) = -\chi_I(s)$, yielding the stated formula. Since $|\chi_I(s)| = 1$ and $|S_+| = 2^{d-1}$, the triangle inequality gives $|c_I(\mu, U, t)| \le 2^{d-1} \max_{s \in S_+} |\mu(O_s(U, t)) - \mu(O_{-s}(U, t))|$ for every $I \in \mathcal{I}_d$. $\blacksquare$

*(Remark: The $d$ odd characters with $|I| = 1$ encode the $d$ halving constraints $\mu(H_i^+) - \mu(H_i^-) = 0$, so the $2^{d-1}$ characters $\{\chi_I : |I| \text{ odd}\}$ form an orthogonal Walsh–Hadamard basis of $\mathbb{R}^{S_+}$, and $\mathcal{I}_d$ spans the $(2^{d-1} - d)$-dimensional subspace of halving-compatible opposite-orthant imbalances.)*

---

### Lemma 2 (Gaussian Mixture Family and Full-Rank Perturbation Set)

Let $\varphi_d(x) := (2\pi)^{-d/2} e^{-\|x\|_2^2/2}$ and $\varphi_1(r) := (2\pi)^{-1/2} e^{-r^2/2}$ denote the standard Gaussian densities on $\mathbb{R}^d$ and $\mathbb{R}$, and define
$$h(r) := \int_{-\infty}^{\infty} \mathrm{sgn}(z)\,\varphi_1(z - r)\,dz = \sqrt{\frac{2}{\pi}} \int_0^r e^{-y^2/2}\,dy.$$
Then $h : \mathbb{R} \to (-1, 1)$ is $C^\infty$, odd, strictly increasing, with $h(0) = 0$ and $h'(r) = 2\varphi_1(r) = \sqrt{\frac{2}{\pi}} e^{-r^2/2} > 0$.

There exists a finite set $A = \{a_1, \dots, a_m\} \subset [-1, 1]^d$ such that the $K \times m$ matrix $M(U)$ with entries
$$M(U)_{I, j} := \prod_{i \in I} h(u_i \cdot a_j) \qquad (I \in \mathcal{I}_d,\; j \in \{1, \dots, m\})$$
has full row rank $K$ for **every** $U \in O(d)$ (where $u_1, \dots, u_d$ are the rows of $U$).

**Proof.**
First verify the formula for $h$: substituting $y = z - r$ and using $\varphi_1(-y) = \varphi_1(y)$,
$$h(r) = \int_{-r}^{\infty} \varphi_1(y)\,dy - \int_{-\infty}^{-r} \varphi_1(y)\,dy = \int_{-r}^{\infty} \varphi_1(y)\,dy - \int_{r}^{\infty} \varphi_1(y)\,dy = \int_{-r}^{r} \varphi_1(y)\,dy = 2\int_0^r \varphi_1(y)\,dy.$$
The stated regularity, parity, monotonicity, and derivative follow immediately (and $|h(r)| < \int_{-\infty}^\infty \varphi_1(y)\,dy = 1$).

Now let $S^{K-1} := \{\alpha \in \mathbb{R}^{\mathcal{I}_d} : \|\alpha\|_2 = 1\}$. Define the continuous functions
$$G(U, \alpha, a) := \left(\sum_{I \in \mathcal{I}_d} \alpha_I \prod_{i \in I} h(u_i \cdot a)\right)^2, \qquad F(U, \alpha) := \int_{[-1, 1]^d} G(U, \alpha, a)\,da.$$
We claim $F(U, \alpha) > 0$ for every $(U, \alpha) \in O(d) \times S^{K-1}$. Suppose to the contrary that $F(U, \alpha) = 0$. Since $G \ge 0$ is continuous on $[-1, 1]^d$, we have $\sum_{I \in \mathcal{I}_d} \alpha_I \prod_{i \in I} h(u_i \cdot a) = 0$ for all $a \in [-1, 1]^d$. Choose $I_0 \in \mathcal{I}_d$ of **minimal cardinality** such that $\alpha_{I_0} \ne 0$ (which exists because $\|\alpha\|_2 = 1$). Define $y \in \mathbb{R}^d$ by $y_i := d^{-1/2}$ if $i \in I_0$ and $y_i := 0$ if $i \notin I_0$, and set $a := U^T y$. Since $U \in O(d)$,
$$\|a\|_\infty \le \|a\|_2 = \|y\|_2 = \sqrt{|I_0| / d} \le 1,$$
so $a \in [-1, 1]^d$, and $u_i \cdot a = (U a)_i = y_i$ for every $i \in [d]$. Evaluating at this $a$:
- For every $I \in \mathcal{I}_d$ with $I \not\subseteq I_0$, there is some $i \in I \setminus I_0$, giving $h(y_i) = h(0) = 0$ and hence $\prod_{i \in I} h(y_i) = 0$.
- For every $I \in \mathcal{I}_d$ with $I \subsetneq I_0$, we have $\alpha_I = 0$ by minimality of $|I_0|$.
Hence only the term $I = I_0$ remains, giving $\alpha_{I_0} h(d^{-1/2})^{|I_0|} = 0$, a contradiction because $\alpha_{I_0} \ne 0$ and $h(d^{-1/2}) > 0$.

Thus $F(U, \alpha) > 0$ everywhere on the compact set $O(d) \times S^{K-1}$, so $c_0 := \min_{(U, \alpha) \in O(d) \times S^{K-1}} F(U, \alpha) > 0$. Since $G$ is continuous on the compact set $O(d) \times S^{K-1} \times [-1, 1]^d$, it is uniformly continuous there; choose $\delta_G > 0$ such that $\|a - a'\|_\infty \le \delta_G \implies |G(U, \alpha, a) - G(U, \alpha, a')| \le c_0 / 2^{d+1}$ for all $(U, \alpha) \in O(d) \times S^{K-1}$. Partition $[-1, 1]^d$ into $m = L^d$ congruent subcubes $C_1, \dots, C_m$ of side length $2/L \le \delta_G$ (each of volume $2^d / m$), and let $a_j \in C_j$ be the center of $C_j$ (so $\|a - a_j\|_\infty \le 1/L < \delta_G$ for all $a \in C_j$). Then for every $(U, \alpha) \in O(d) \times S^{K-1}$,
$$\left|\frac{2^d}{m}\sum_{j=1}^m G(U, \alpha, a_j) - F(U, \alpha)\right| \le \sum_{j=1}^m \int_{C_j} |G(U, \alpha, a_j) - G(U, \alpha, a)|\,da \le 2^d \cdot \frac{c_0}{2^{d+1}} = \frac{c_0}{2}.$$
Hence $\|\alpha^T M(U)\|_2^2 = \sum_{j=1}^m G(U, \alpha, a_j) \ge \frac{m c_0}{2^{d+1}} > 0$ for every unit vector $\alpha \in S^{K-1}$ and every $U \in O(d)$. Therefore the rows of $M(U)$ are linearly independent, i.e., $\mathrm{rank}(M(U)) = K$ for all $U \in O(d)$. $\blacksquare$

---

### Lemma 3 (Existence of an Unbalanceable Smooth Measure and Median Stability)

There exists a strictly positive $C^\infty$ probability density $p : \mathbb{R}^d \to (0, \infty)$ (defining a Borel probability measure $\mu$ on $\mathbb{R}^d$) with $p_{\max} := \sup_{x \in \mathbb{R}^d} p(x) \le (2\pi)^{-d/2}$, a unique smooth median vector $t(U) = (t_1(U), \dots, t_d(U)) \in \mathbb{R}^d$ satisfying $\mu(H_i^+(U, t_i(U))) = \frac{1}{2}$ for all $U \in O(d)$ and $i \in [d]$, and constants $\varepsilon_0 \in (0, 1]$ and $\gamma_0 \in (0, \frac{1}{4}]$ such that:
1. For every $U \in O(d)$, $\max_{s \in S_+} |\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))| \ge \varepsilon_0$.
2. For every $(U, t') \in O(d) \times \mathbb{R}^d$, if $\max_{1 \le i \le d} |\mu(H_i^+(U, t'_i)) - \frac{1}{2}| \le \gamma_0$, then
   $$\max_{s \in S_+} |\mu(O_s(U, t')) - \mu(O_{-s}(U, t'))| \ge \frac{\varepsilon_0}{2}.$$

**Proof.**
Fix $A = \{a_1, \dots, a_m\} \subset [-1, 1]^d$ from Lemma 2. For any $u = (u_1, \dots, u_m) \in \mathbb{R}^m$, define
$$p_u(x) := \Bigl(1 - \sum_{j=1}^m u_j\Bigr)\varphi_d(x) + \sum_{j=1}^m u_j \varphi_d(x - a_j).$$
Then $\int_{\mathbb{R}^d} p_u(x)\,dx = 1$ for all $u \in \mathbb{R}^m$. Whenever $u \in (0, 1/m)^m$, all coefficients are strictly positive, so $p_u$ is a strictly positive $C^\infty$ probability density bounded above by $\varphi_d(0) = (2\pi)^{-d/2}$ (as a convex combination of translates of $\varphi_d$).

For any $(u, U, t) \in \mathbb{R}^m \times O(d) \times \mathbb{R}^d$, making the orthogonal change of variables $y = U x$ (so $|\det U| = 1$ and $\varphi_d(U^T y - a_j) = \varphi_d(y - U a_j) = \prod_{i=1}^d \varphi_1(y_i - u_i \cdot a_j)$) yields exact closed-form $C^\infty$ expressions:
$$H_i(u, U, t) := \int_{\mathbb{R}^d} \mathrm{sgn}(u_i \cdot x - t_i)\,p_u(x)\,dx = \Bigl(1 - \sum_{j=1}^m u_j\Bigr) h(-t_i) + \sum_{j=1}^m u_j h(u_i \cdot a_j - t_i) \quad (i \in [d]),$$
$$\tilde{c}_I(u, U, t) := \int_{\mathbb{R}^d} \Bigl(\prod_{i \in I} \mathrm{sgn}(u_i \cdot x - t_i)\Bigr)\,p_u(x)\,dx = \Bigl(1 - \sum_{j=1}^m u_j\Bigr) \prod_{i \in I} h(-t_i) + \sum_{j=1}^m u_j \prod_{i \in I} h(u_i \cdot a_j - t_i) \quad (I \in \mathcal{I}_d).$$
(Both formulas are obtained by substituting $z_i = y_i - t_i$ and applying Fubini's theorem to the independent Gaussian coordinates.) When $u \in (0, 1/m)^m$, letting $\mu_u$ denote the measure with density $p_u$, we have $H_i(u, U, t) = 2\mu_u(H_i^+(U, t_i)) - 1$ and $\tilde{c}_I(u, U, t) = c_I(\mu_u, U, t)$.

*Smooth median vector:* Fix $\eta_1 := \frac{h(1)}{4m} \in (0, \frac{1}{4m})$ (since $0 < h(1) < 1$). For any $u \in (-\eta_1, \eta_1)^m$, we have $\bigl|\sum_{j=1}^m u_j\bigr| \le \sum_{j=1}^m |u_j| < m \eta_1 = \frac{h(1)}{4} < \frac{1}{4}$, and since $|h(r)| < 1$:
- $H_i(u, U, -1) > \bigl(1 - \frac{h(1)}{4}\bigr) h(1) - \frac{h(1)}{4} > \frac{3}{4} h(1) - \frac{1}{4} h(1) = \frac{1}{2} h(1) > 0$,
- $H_i(u, U, +1) < -\bigl(1 - \frac{h(1)}{4}\bigr) h(1) + \frac{h(1)}{4} < -\frac{1}{2} h(1) < 0$,
- for every $t_i \in [-1, 1]$, since $h'(-t_i) \ge \sqrt{\frac{2}{\pi}} e^{-1/2} > \frac{1}{2}\sqrt{\frac{2}{\pi}}$ (as $e < 4$) and $h'(r) \le \sqrt{\frac{2}{\pi}}$ everywhere,
  $$\frac{\partial H_i}{\partial t_i}(u, U, t) = -\Bigl(1 - \sum_{j=1}^m u_j\Bigr) h'(-t_i) - \sum_{j=1}^m u_j h'(u_i \cdot a_j - t_i) < -\Bigl(\frac{3}{4}\cdot\frac{1}{2} - \frac{1}{4}\Bigr)\sqrt{\frac{2}{\pi}} = -\frac{1}{8}\sqrt{\frac{2}{\pi}} < 0.$$
Notice also $\frac{\partial H_i}{\partial t_k} = 0$ for $k \ne i$. Therefore, for every $(u, U) \in (-\eta_1, \eta_1)^m \times O(d)$ and every $i \in [d]$, the equation $H_i(u, U, t_i) = 0$ has a **unique** root $t_i(u, U) \in (-1, 1)$. By the Implicit Function Theorem (since the Jacobian $\bigl(\frac{\partial H_i}{\partial t_k}\bigr)$ is diagonal with strictly negative diagonal entries everywhere), the map $t : (-\eta_1, \eta_1)^m \times O(d) \to (-1, 1)^d$ is $C^\infty$. At $u = 0$, $H_i(0, U, 0) = h(0) = 0$, so $t(0, U) = 0$ for all $U \in O(d)$. For $u \in (0, \eta_1)^m$, since $p_u(x) > 0$ everywhere, $t_i \mapsto \mu_u(H_i^+(U, t_i))$ is strictly decreasing on all of $\mathbb{R}$, so $t_i(u, U)$ is the unique global median on $\mathbb{R}$.

*Full-rank Jacobian and regular value:* Define the $C^\infty$ map $c : (-\eta_1, \eta_1)^m \times O(d) \to \mathbb{R}^K$ by $c_I(u, U) := \tilde{c}_I(u, U, t(u, U))$. At $u = 0$, since $t(0, U) = 0$, $h(0) = 0$, and every $I \in \mathcal{I}_d$ has $|I| \ge 3$:
- $\frac{\partial \tilde{c}_I}{\partial u_j}(0, U, 0) = -\prod_{i \in I} h(0) + \prod_{i \in I} h(u_i \cdot a_j) = M(U)_{I, j}$,
- $\frac{\partial \tilde{c}_I}{\partial t_k}(0, U, 0) = 0$ for every $k \in [d]$ (if $k \notin I$ the term does not depend on $t_k$; if $k \in I$, differentiating produces $-h'(0) \prod_{i \in I \setminus \{k\}} h(0) = 0$ since $|I \setminus \{k\}| \ge 2$).

By the chain rule, $D_u c(0, U) = M(U)$, which by Lemma 2 has full rank $K$ for every $U \in O(d)$. Thus the continuous function $(u, U) \mapsto \det\bigl(D_u c(u, U)\, D_u c(u, U)^T\bigr)$ is strictly positive on $\{0\} \times O(d)$. By compactness of $O(d)$, there exists $\eta_0 \in (0, \eta_1)$ such that $\mathrm{rank}(D_u c(u, U)) = K$ for all $(u, U) \in W := (0, \eta_0)^m \times O(d)$.

In particular, the full differential $D c(u, U) : \mathbb{R}^m \times T_U O(d) \to \mathbb{R}^K$ is surjective at every point of $W$, so $0 \in \mathbb{R}^K$ is a regular value of $c|_W$. Note $W$ is a smooth boundaryless manifold of dimension $m + \binom{d}{2}$ (both connected components of $O(d)$ are compact smooth boundaryless manifolds of dimension $\binom{d}{2}$). By the Regular Value Theorem, $Z := (c|_W)^{-1}(0)$ is either empty or a smooth (second-countable) submanifold of $W$ of dimension
$$r := \dim Z = m + \binom{d}{2} - K \le m - 1 < m$$
(by Lemma 1(1); note $r \ge \binom{d}{2} > 0$ since $\mathrm{rank}(M(U)) = K$ forces $m \ge K$). Let $\pi : Z \to (0, \eta_0)^m$ be the smooth projection $\pi(u, U) = u$. If $Z = \emptyset$ then $\pi(Z) = \emptyset$; if $Z \ne \emptyset$, because $Z$ is second-countable and $r < m$, $\pi(Z)$ has $m$-dimensional Lebesgue measure $0$: cover $Z$ by countably many smooth coordinate charts $\psi_\nu : (-1, 1)^r \to Z$, subdivide each $(-1, 1)^r$ into countably many compact cubes $B$, and extend each $C^1$ map $\pi \circ \psi_\nu|_B$ to $B \times \{0\}^{m-r} \subset \mathbb{R}^m$ (which has measure $0$); being Lipschitz on the compact set $B$, its image has $m$-dimensional Lebesgue measure $0$, and a countable union of null sets is null.

Since $(0, \eta_0)^m$ has positive Lebesgue measure $\eta_0^m > 0$, choose $u^* \in (0, \eta_0)^m \setminus \pi(Z)$, and set $p := p_{u^*}$, $\mu := \mu_{u^*}$, and $t(U) := t(u^*, U)$. Then $c(u^*, U) \ne 0$ for every $U \in O(d)$. By continuity of $U \mapsto \max_{I \in \mathcal{I}_d} |c_I(u^*, U)|$ on the compact manifold $O(d)$, its minimum is strictly positive; since $U \mapsto \max_{s \in S_+} |\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))|$ is also continuous on compact $O(d)$ (by continuity of $t$ and the dominated-convergence argument in the proof of (2) below), Lemma 1(2) yields
$$\varepsilon_0 := \min_{U \in O(d)} \max_{s \in S_+} \bigl|\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))\bigr| > 0.$$
Clearly $\varepsilon_0 \le 1$ since $\mu$ is a probability measure. This proves (1).

*Proof of (2) (Median Stability):* Choose $R > 0$ so that $\mu(\mathbb{R}^d \setminus B_R(0)) < \frac{1}{4}$ (where $B_R(0) = \{x : \|x\|_2 \le R\}$). For any $(U, t') \in O(d) \times \mathbb{R}^d$, if $|t'_i| > R$ for some $i$, then either $H_i^+(U, t'_i) \cap B_R(0) = \emptyset$ (so $\mu(H_i^+(U, t'_i)) < \frac{1}{4}$) or $H_i^-(U, t'_i) \cap B_R(0) = \emptyset$ (so $\mu(H_i^+(U, t'_i)) > \frac{3}{4}$). Thus whenever $\phi(U, t') := \max_{1 \le i \le d} |\mu(H_i^+(U, t'_i)) - \frac{1}{2}| \le \frac{1}{4}$, we automatically have $(U, t') \in \mathcal{K} := O(d) \times [-R, R]^d$.

Since $\mu$ has an integrable density $p$ and every affine hyperplane has Lebesgue measure $0$, dominated convergence implies that both $\phi(U, t')$ and $\psi(U, t') := \max_{s \in S_+} |\mu(O_s(U, t')) - \mu(O_{-s}(U, t'))|$ are continuous on the compact set $\mathcal{K}$. Suppose for contradiction that no $\gamma_0 \in (0, \frac{1}{4}]$ satisfies (2). Then for each integer $k \ge 4$ there exists $(U_k, t^{(k)}) \in \mathcal{K}$ with $\phi(U_k, t^{(k)}) \le 1/k$ and $\psi(U_k, t^{(k)}) < \varepsilon_0 / 2$. By compactness of $\mathcal{K}$, passing to a subsequence yields a limit $(U_\infty, t_\infty) \in \mathcal{K}$ with $\phi(U_\infty, t_\infty) = 0$ and $\psi(U_\infty, t_\infty) \le \varepsilon_0 / 2$. By uniqueness of the global median for $\mu$, $\phi(U_\infty, t_\infty) = 0$ forces $t_\infty = t(U_\infty)$, so $\psi(U_\infty, t(U_\infty)) \le \varepsilon_0 / 2 < \varepsilon_0$, contradicting (1). $\blacksquare$

---

### Proof of Theorem 1 (Deterministic Finite Discretization)

Let $\mu$, $p$, $p_{\max} \le (2\pi)^{-d/2}$, $\varepsilon_0 \in (0, 1]$, and $\gamma_0 \in (0, \frac{1}{4}]$ be as in Lemma 3. Set
$$\eta := \frac{1}{2}\min\!\left(\frac{\gamma_0}{2},\; \frac{\varepsilon_0}{8}\right) \in \left(0,\; \frac{1}{16}\right].$$
Choose three parameters in order:
1. $R' > 0$ such that $\mu(\mathbb{R}^d \setminus [-R', R']^d) \le \frac{\eta}{4}$.
2. An integer $M \ge 1$ such that $\frac{d(d+2)\, p_{\max}\, (2R')^d}{M} \le \frac{\eta}{4}$.
3. An integer $N \ge 1$ such that $\frac{M^d + 1}{N} \le \frac{\eta}{4}$, $N \ge \frac{8d}{\gamma_0}$, and $\frac{\varepsilon_0}{8} N > d^2$.

Partition $[-R', R']^d$ into $M^d$ congruent closed axis-aligned cubes $Q_1, \dots, Q_{M^d}$ of side length $s := 2R' / M$, indexed by $(i_1, \dots, i_d) \in \{1, \dots, M\}^d$ via
$$Q_{i_1, \dots, i_d} := \prod_{j=1}^d \bigl[-R' + (i_j - 1)s,\; -R' + i_j s\bigr].$$
Set $m_r := \lfloor N \mu(Q_r) \rfloor$ for $r = 1, \dots, M^d$, and let $n_0 := \sum_{r=1}^{M^d} m_r$. Define $m_1' := m_1 + 1$ if $n_0$ is odd and $m_1' := m_1$ if $n_0$ is even, and $m_r' := m_r$ for $r \ge 2$; let $n := \sum_{r=1}^{M^d} m_r' \in \{n_0, n_0 + 1\}$, which is **even**.

Construct $S$ of cardinality $n$ by placing $m_r'$ points sequentially inside the open cube interior $\mathrm{int}(Q_r)$ for each $r = 1, \dots, M^d$: when choosing the $q$-th point ($q = 1, \dots, n$), let $S_{q-1}$ be the set of the $q - 1$ previously chosen points and maintain inductively that every subset of $S_{q-1}$ of size at most $d + 1$ is affinely independent: for each subset $T \subseteq S_{q-1}$ with $1 \le |T| \le d$, its affine hull $\mathrm{aff}(T)$ has dimension at most $|T| - 1 \le d - 1$, hence is a proper affine subspace of $\mathbb{R}^d$. Since a finite union of proper affine subspaces is closed with empty interior (and contains every point of $S_{q-1}$ via $|T| = 1$), the complement of $\bigcup_{T \subseteq S_{q-1},\, 1 \le |T| \le d} \mathrm{aff}(T)$ in the nonempty open cube $\mathrm{int}(Q_r)$ is nonempty and open, hence meets dense $\mathbb{Q}^d$. Picking the $q$-th point $p_q$ in this complement and setting $S_q := S_{q-1} \cup \{p_q\}$ preserves affine independence of every subset of size at most $d + 1$ (if $T \cup \{p_q\}$ with $1 \le |T| \le d$ were affinely dependent, affine independence of $T$ would force $p_q \in \mathrm{aff}(T)$, contradiction). Hence $S = S_n \subset \mathbb{Q}^d$ has even cardinality $n$ and is in general position. (Multiplying all points of $S$ by a common positive integer denominator places $S \subset \mathbb{Z}^d$ without changing any orthogonal halving arrangement or orthant count.)

*Bound on $n$:* Using $N\mu(Q_r) - 1 \le m_r \le N\mu(Q_r)$ and $\sum_{r=1}^{M^d} \mu(Q_r) = \mu([-R', R']^d) \in [1 - \frac{\eta}{4}, 1]$:
$$N\Bigl(1 - \frac{\eta}{2}\Bigr) \le N\Bigl(1 - \frac{\eta}{4}\Bigr) - M^d \le n_0 \le n \le N + 1 \le N\Bigl(1 + \frac{\eta}{4}\Bigr).$$
Since $\eta \le \frac{1}{16}$, this implies $n \ge \frac{N}{2}$ and $\bigl|1 - \frac{n}{N}\bigr| \le \frac{\eta}{2}$.

*Cube–hyperplane intersection bound:* Let $H = \{x \in \mathbb{R}^d : u \cdot x = t\}$ be any affine hyperplane with $\|u\|_2 = 1$. Since $\sum_{j=1}^d u_j^2 = 1$, some index $\ell \in [d]$ satisfies $|u_\ell| \ge d^{-1/2}$. Fix any of the $M^{d-1}$ choices of indices $(i_j)_{j \ne \ell} \in \{1, \dots, M\}^{d-1}$, and write $c_j := -R' + (i_j - 1)s$. If $x \in Q_{i_1, \dots, i_d} \cap H$, then $x_j \in [c_j, c_j + s]$ for all $j \ne \ell$, so $u_\ell x_\ell = t - \sum_{j \ne \ell} u_j x_j$ ranges over an interval of length at most
$$s \sum_{j \ne \ell} |u_j| \le s\sqrt{d - 1}\,\sqrt{\sum_{j \ne \ell} u_j^2} \le s\sqrt{d}$$
by Cauchy–Schwarz. Dividing by $|u_\ell| \ge d^{-1/2}$, $x_\ell$ lies in a closed interval $[a, b]$ of length $b - a \le d s$. If two grid intervals with indices $i_{\min} \le i_{\max}$ both intersect $[a, b]$, then $-R' + (i_{\max} - 1)s \le b$ and $-R' + i_{\min} s \ge a$, so $(i_{\max} - i_{\min} - 1)s \le b - a \le d s$, giving $i_{\max} - i_{\min} \le d + 1$ and hence at most $d + 2$ choices of $i_\ell$. Thus $H$ intersects at most $(d + 2) M^{d-1}$ cubes $Q_r$.

*Discretization accuracy:* Let $E \subset \mathbb{R}^d$ be any open halfspace or any open orthant (so $E$ is open and $\partial E \subseteq \bigcup_{i=1}^k H_i$ for $k \le d$ hyperplanes). Partition $\{Q_1, \dots, Q_{M^d}\}$ into $\mathcal{Q}_{\mathrm{in}} := \{Q_r : Q_r \subseteq E\}$, $\mathcal{Q}_{\mathrm{out}} := \{Q_r : Q_r \cap E = \emptyset\}$, and $\mathcal{Q}_{\mathrm{cut}} := \{Q_r : Q_r \cap E \ne \emptyset \text{ and } Q_r \not\subseteq E\}$. Every cube $Q_r \in \mathcal{Q}_{\mathrm{cut}}$ is connected and meets both $E$ and $\mathbb{R}^d \setminus E$, so it intersects $\partial E \subseteq \bigcup_{i=1}^k H_i$; thus $|\mathcal{Q}_{\mathrm{cut}}| \le k(d+2)M^{d-1} \le d(d+2)M^{d-1}$. Since every cube satisfies $\mu(Q_r) \le p_{\max} s^d = p_{\max}(2R'/M)^d$ and every point of $S$ lies in $\bigcup_{r=1}^{M^d} \mathrm{int}(Q_r)$ (and the parity point adds at most $+1$):
- *Lower bound:*
  $$|E \cap S| \ge \sum_{Q_r \in \mathcal{Q}_{\mathrm{in}}} m_r \ge N \sum_{Q_r \in \mathcal{Q}_{\mathrm{in}}} \mu(Q_r) - M^d \ge N\mu(E) - N\mu(\mathbb{R}^d \setminus [-R', R']^d) - N \sum_{Q_r \in \mathcal{Q}_{\mathrm{cut}}} \mu(Q_r) - M^d.$$
- *Upper bound:*
  $$|E \cap S| \le 1 + \sum_{Q_r \in \mathcal{Q}_{\mathrm{in}} \cup \mathcal{Q}_{\mathrm{cut}}} m_r \le 1 + N\mu(E) + N \sum_{Q_r \in \mathcal{Q}_{\mathrm{cut}}} \mu(Q_r).$$
Combining both with our choices of $R'$, $M$, and $N$ yields
$$\bigl|\,|E \cap S| - N\mu(E)\,\bigr| \le N\Bigl(\frac{\eta}{4} + \frac{d(d+2)p_{\max}(2R')^d}{M} + \frac{M^d + 1}{N}\Bigr) \le \frac{3\eta}{4} N.$$
Since $0 \le |E \cap S| / n \le 1$ and $|1 - n/N| \le \eta/2$, the triangle inequality gives
$$\left|\frac{|E \cap S|}{n} - \mu(E)\right| \le \left|\frac{|E \cap S|}{n} - \frac{|E \cap S|}{N}\right| + \left|\frac{|E \cap S|}{N} - \mu(E)\right| = \frac{|E \cap S|}{n}\left|1 - \frac{n}{N}\right| + \frac{\bigl|\,|E \cap S| - N\mu(E)\,\bigr|}{N} \le \frac{\eta}{2} + \frac{3\eta}{4} = \frac{5\eta}{4} < 2\eta = \min\!\left(\frac{\gamma_0}{2},\; \frac{\varepsilon_0}{8}\right).$$

*Conclusion:* Let $(U, t) \in O(d) \times \mathbb{R}^d$ define any $d$ mutually orthogonal halving hyperplanes $H_1(U, t), \dots, H_d(U, t)$ of $S$. For each $i \in [d]$, since $S$ is in general position, $|H_i(U, t) \cap S| \le d$. Combining $|H_i^+ \cap S| \le n/2$, $|H_i^- \cap S| \le n/2$, and $|H_i^+ \cap S| + |H_i^- \cap S| + |H_i \cap S| = n$ gives $\frac{n}{2} - d \le |H_i^+ \cap S| \le \frac{n}{2}$, so
$$\left|\frac{|H_i^+(U, t_i) \cap S|}{n} - \frac{1}{2}\right| \le \frac{d}{n} \le \frac{2d}{N} \le \frac{\gamma_0}{4} < \frac{\gamma_0}{2}.$$
By the discretization bound applied to $E = H_i^+(U, t_i)$,
$$\left|\mu(H_i^+(U, t_i)) - \frac{1}{2}\right| < \frac{\gamma_0}{2} + \frac{\gamma_0}{2} = \gamma_0 \qquad \forall i \in [d].$$
By Lemma 3(2), there exists $s \in S_+$ such that $|\mu(O_s(U, t)) - \mu(O_{-s}(U, t))| \ge \frac{\varepsilon_0}{2}$. Applying the discretization bound to $E = O_s(U, t)$ and $E = O_{-s}(U, t)$ yields
$$\left|\frac{|O_s(U, t) \cap S|}{n} - \frac{|O_{-s}(U, t) \cap S|}{n}\right| > \frac{\varepsilon_0}{2} - 2\cdot\frac{\varepsilon_0}{8} = \frac{\varepsilon_0}{4},$$
and therefore
$$\bigl|\,|O_s(U, t) \cap S| - |O_{-s}(U, t) \cap S|\,\bigr| > \frac{\varepsilon_0}{4} n \ge \frac{\varepsilon_0}{8} N > d^2.$$
Finally, because $S$ is in general position, $|S \cap \bigcup_{i=1}^d H_i(U, t)| \le d^2$:
- For open orthants, $|O_s \cap S| = |O_{-s} \cap S|$ fails immediately (difference $> d^2 > 0$).
- For closed orthants, each point $x \in S \cap \bigcup_{i=1}^d H_i(U, t)$ adds at most $1$ to $\bigl||\overline{O}_s \cap S| - |\overline{O}_{-s} \cap S|\bigr|$ relative to $\bigl||O_s \cap S| - |O_{-s} \cap S|\bigr|$, so $\bigl||\overline{O}_s \cap S| - |\overline{O}_{-s} \cap S|\bigr| > d^2 - d^2 = 0$.
- Under any arbitrary assignment of points in $S \cap \bigcup_{i=1}^d H_i(U, t)$ to orthants, the two counts can shift by at most $d^2$ total, so equality remains impossible. $\blacksquare$

---

## Scope, Exact Assumptions, and Open Refinements

- **Assumptions:** Pure $\mathsf{ZFC}$ (in fact elementary real analysis: Implicit Function Theorem, Regular Value Theorem, compactness, Cauchy–Schwarz; zero large cardinals, zero probabilistic black boxes, zero computer-assisted interval arithmetic).
- **What remains open (not claimed here):** The single dimension **$d = 4$** (where $\dim O(4) = 6 \ge 4 = 2^3 - 4$ leaves the dimension count non-obstructive) remains open between Fekete–Meijer ($d = 3$, YES) and our Theorem 1 ($d \ge 5$, NO). Also open is the minimum counterexample cardinality $n_{\min}(d)$ for $d \ge 5$.
- **Verification and status (non-claims):** The companion script [verify.py](verify.py) (see [TARGET.md](TARGET.md)) checks only the finite algebraic, combinatorial, and cube–hyperplane core using exact integer arithmetic; a finite script does not formalize the Implicit Function Theorem, Regular Value Theorem, compactness, or Lebesgue measure zero. This proof is not externally peer reviewed and is not formalized in Lean 4 or another proof assistant.
- **References:**
  - J. Erickson, F. Hurtado, and P. Morin, *Centerpoint Theorems for Wedges*, *DMTCS* **11:1** (2009), pp. 45–54 (`doi:10.46298/dmtcs.464`).
  - S. P. Fekete and H. Meijer, *On minimum stars and maximum matchings*, *Discrete and Computational Geometry* **23** (2000), 389–407 (cited as `[8]` in Erickson–Hurtado–Morin 2009).
  - J. W. Milnor, *Topology from the Differentiable Viewpoint*, University Press of Virginia, 1965 (Regular Value Theorem and measure-zero image of lower-dimensional smooth manifolds).
