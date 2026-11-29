# Proof: Refuting Tightness of Cohen–Tal's Subspace Partition Bound for All $d \ge 4$ and All $\mathbb{F}_q$, Quadratic-Root-Factorial Bounds over $\mathbb{F}_2$ and $\mathbb{F}_3$, and Exact $d = 2$ Determination

## 1. Problem Statement and Main Results

### 1.1 Primary Source and Verbatim Statement

**Primary source:** Gil Cohen and Avishay Tal, *"Two Structural Results for Low Degree Polynomials and Applications"*, `arXiv:1404.0654v1` (2 April 2014; ECCC `TR13-145` rev. 1; published in *APPROX/RANDOM 2015*, LIPIcs Vol. 40, pp. 680–709, `doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680`).

For a prime power $q$ and positive integers $n, d$, let $k_q(n, d)$ denote the largest integer $k$ such that every polynomial $f : \mathbb{F}_q^n \to \mathbb{F}_q$ of total degree at most $d$ is constant on some affine subspace of $\mathbb{F}_q^n$ of dimension $k$, and let $\mathcal{K}_q(n, d)$ denote the largest integer $k$ such that every polynomial $f : \mathbb{F}_q^n \to \mathbb{F}_q$ of total degree at most $d$ induces a *partition* of $\mathbb{F}_q^n$ into affine subspaces (not necessarily parallel shifts of the same subspace), each of dimension $k$, on each of which $f$ is constant. Clearly $0 \le \mathcal{K}_q(n, d) \le k_q(n, d)$.

In `arXiv:1404.0654v1`, Section 1.1 (`introduction.tex`, lines 68–77; *APPROX/RANDOM 2015*, p. 682), Cohen and Tal prove:

> **Theorem 2 (Structural Result II).** *There exists a universal constant $c_2 > 0$ such that the following holds. Let $q$ be a prime power. Let $f : \mathbb{F}_q^n \to \mathbb{F}_q$ be a degree $d$ polynomial. Then, there exists a partition of $\mathbb{F}_q^n$ to affine subspaces (not necessarily shifts of the same subspace), each of dimension $c_2 \cdot n^{1/(d-1)!}$, such that $f$ is constant on each part.*

and immediately pose:

> *We do not know whether the lower bound in Theorem 2 for $\mathcal{K}_q(n,d)$ is tight or not for all $d$ (note that it is tight for $d \le 3$), and leave this as an open problem.*
>
> **Open Problem 1.** *What is the asymptotic behavior of $\mathcal{K}_q(n,d)$? Does it depend on $q$ for, say, constant $d$?*

The existing bounds for $d \ge 4$ were $\Omega(n^{1/(d-1)!}) \le \mathcal{K}_q(n, d) \le k_q(n, d) = O(d \cdot n^{1/(d-1)})$; at the first open degree $d = 4$, this was $\Omega(n^{1/6}) \le \mathcal{K}_q(n, 4) \le O(n^{1/3})$.

### 1.2 Summary of Results and Scope

We refute the tightness of Cohen–Tal's Theorem 2 lower bound $\Omega(n^{1/(d-1)!})$ for **every degree $d \ge 4$ and every prime power $q$**, achieve a **square-root-of-factorial** exponent improvement over $\mathbb{F}_2$ and $\mathbb{F}_3$ for all $d \ge 4$ via adaptive linear decision trees that drop polynomial degree by two in a single stage, improve Cohen–Tal's $\mathbb{F}_2$ algorithmic bound from $\Omega(n^{1/(d-1)!})$ to $\Omega(n^{1/a_d})$, and completely determine the exact values of $k_q(n, 2)$ and $\mathcal{K}_q(n, 2)$ for every prime power $q$ and every $n \ge 1$.

- **Theorem 1 (All Finite Fields $\mathbb{F}_q$, All $d \ge 4$ — Refutation of Theorem 2 Tightness).**
  1. *(Degree $d = 4$, all prime powers $q$.)* For every prime power $q$ and every integer $n \ge 1$,
     $$\mathcal{K}_q(n, 4) \;\ge\; \left\lfloor \frac{1}{20}\, n^{1/5} \right\rfloor,$$
     and asymptotically $\mathcal{K}_q(n, 4) \ge \left(\frac{5}{28}\right)^{1/5} n^{1/5} - O(1)$ with constants completely independent of $q$. Moreover, the partition is realized by an $\mathbb{F}_q$-linear decision tree.
  2. *(All degrees $d \ge 4$, all prime powers $q$.)* For every prime power $q$, every integer $d \ge 4$, and every integer $n \ge 1$,
     $$\mathcal{K}_q(n, d) \;\ge\; \left\lfloor \frac{1}{40}\, n^{\frac{6}{5 \cdot (d-1)!}} \right\rfloor,$$
     strictly improving Cohen–Tal's exponent $\frac{1}{(d-1)!}$ by a factor of $\frac{6}{5}$ for every $d \ge 4$ and every prime power $q$, with a universal constant independent of both $q$ and $d$.

- **Theorem 2 (Quadratic-Root-Factorial Exponents over $\mathbb{F}_2$ and $\mathbb{F}_3$, All $d \ge 4$).**
  1. *(Over $\mathbb{F}_2$, all $d \ge 4$, with efficient PDT.)* Define the sequence $(a_d)_{d \ge 1}$ by $a_1 = a_2 = 1$, $a_3 = 2$, and $a_d = (2d - 3)\, a_{d-2}$ for $d \ge 4$ (so $a_4 = 5$, $a_5 = 14$, $a_6 = 45$, $a_7 = 154$, and $a_d < 2^{(d-1)/2} \sqrt{(d-1)!}$ for all $d \ge 4$, strictly smaller than $(d-1)!$ for every $d \ge 4$). For every $d \ge 2$ and every $n \ge 1$,
     $$\mathcal{K}_2(n, d) \;\ge\; \left\lfloor \frac{1}{12}\, n^{1/a_d} \right\rfloor.$$
     The partition is induced by an explicit parity decision tree (PDT) of depth at most $n - \lfloor \frac{1}{12} n^{1/a_d} \rfloor$. Furthermore, for every fixed $d \ge 4$, given explicit or black-box access to $f : \mathbb{F}_2^n \to \mathbb{F}_2$ and any point $x \in \mathbb{F}_2^n$, a constant affine subspace $x + U$ of dimension at least $\lfloor \frac{1}{12} n^{1/a_d} \rfloor$ is found in deterministic $\mathrm{poly}(n)$ time and $\mathrm{poly}(n)$ queries, strictly improving Cohen–Tal's algorithmic $\Omega(n^{1/(d-1)!})$ bound.
  2. *(Over $\mathbb{F}_3$, all $d \ge 4$.)* Define the sequence $(b_d)_{d \ge 1}$ by $b_1 = b_2 = 1$, $b_3 = 2$, and $b_d = (3d - 7)\, b_{d-2}$ for $d \ge 4$ (so $b_4 = 5$, $b_5 = 16$, $b_6 = 55$, $b_7 = 224$, and $b_d < \frac{1}{4}\cdot 3^{d/2}\sqrt{(d-1)!}$ for all $d \ge 4$, strictly smaller than $(d-1)!$ for every $d \ge 4$). For every $d \ge 2$ and every $n \ge 1$,
     $$\mathcal{K}_3(n, d) \;\ge\; \left\lfloor \frac{1}{96}\, n^{1/b_d} \right\rfloor,$$
     realized by an $\mathbb{F}_3$-linear decision tree.

- **Theorem 3 (Exact Determination and Exact $q$-Dependence at $d = 2$).**
  For every integer $n \ge 1$ and every prime power $q$:
  $$k_2(n, 2) = \left\lfloor \frac{n}{2} \right\rfloor, \qquad \mathcal{K}_2(n, 2) = \left\lfloor \frac{n - 1}{2} \right\rfloor,$$
  and for every prime power $q \ge 3$ (both odd $q$ and even $q = 2^t$ with $t \ge 2$),
  $$k_q(n, 2) = \max\!\left(0,\, \left\lfloor \frac{n - 2}{2} \right\rfloor\right), \qquad \mathcal{K}_q(n, 2) = \max\!\left(0,\, \left\lfloor \frac{n - 3}{2} \right\rfloor\right).$$
  In particular, for every $n \ge 3$ and every prime power $q \ge 3$, $\mathcal{K}_q(n, 2) = \mathcal{K}_2(n, 2) - 1$ (an exact additive-constant $q$-dependence separating $q = 2$ from all $q \ge 3$), and for every even $n = 2m$ ($m \ge 2$ for $q \ge 3$; $m \ge 1$ for $q = 2$), $\mathcal{K}_q(2m, 2) = k_q(2m, 2) - 1$.

**Remaining open aspects of Open Problem 1:** While Theorems 1 and 2 refute the tightness of $\Omega(n^{1/(d-1)!})$ for all $d \ge 4$ and all prime powers $q$, and Theorem 3 settles exact $q$-dependence at $d = 2$, the following questions from Open Problem 1 remain open: (i) determining the exact asymptotic exponent of $\mathcal{K}_q(n, d)$ for $d \ge 4$ (e.g., closing the gap $\Omega(n^{1/5}) \le \mathcal{K}_q(n, 4) \le O(n^{1/3})$, and deciding whether $\mathcal{K}_q(n, d) = o(n^{1/(d-1)})$ for any $d \ge 4$); (ii) extending the $\sqrt{(d-1)!}$-scale exponent from $q \in \{2, 3\}$ to all prime powers $q \ge 4$; and (iii) deciding whether $\mathcal{K}_q(n, d)$ exhibits *asymptotic* $q$-dependence for any constant $d \ge 3$.

---

## 2. Preliminaries and Characteristic-Free Algebraic Lemmas

Throughout, $q$ denotes a prime power and $p = \mathrm{char}(\mathbb{F}_q)$ its characteristic. We distinguish carefully between **formal polynomials** in $\mathbb{F}_q[x_1, \dots, x_n]$ and **functions** $\mathbb{F}_q^n \to \mathbb{F}_q$. Every function $f : \mathbb{F}_q^n \to \mathbb{F}_q$ has a unique reduced polynomial representative of individual degree at most $q - 1$ in each variable, whose total degree $\deg(f)$ is at most the total degree of any formal polynomial representing $f$. In particular, if a formal polynomial $f(x + \sum_{i=1}^k z_i \Delta_i) \in \mathbb{F}_q[z_1, \dots, z_k]$ has total degree at most $r$, then the restricted function $f|_{x + \mathrm{span}(\Delta_1, \dots, \Delta_k)}$ has degree at most $r$.

For a multi-index $\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}_{\ge 0}^m$, we write $|\alpha| := \sum_{i=1}^m \alpha_i$ and $z^\alpha := \prod_{i=1}^m z_i^{\alpha_i}$. The $r$-th standard basis vector in $\mathbb{Z}^m$ is $e_r$. Given a formal polynomial $P \in \mathbb{F}_q[z_1, \dots, z_m]$, we denote by $[z^\alpha]\, P$ the coefficient of $z^\alpha$ in $P$.

An **$\mathbb{F}_q$-linear decision tree** (called a **parity decision tree** or **PDT** when $q = 2$) on $\mathbb{F}_q^n$ is a rooted $q$-ary tree whose internal nodes are labeled by linear functionals $\ell \in (\mathbb{F}_q^n)^*$ with $q$ outgoing edges labeled by the elements of $\mathbb{F}_q$. Each non-empty leaf corresponds to the affine subspace $A = \{x \in \mathbb{F}_q^n : \ell_1(x) = b_1, \dots, \ell_r(x) = b_r\} = x_0 + W$ where $W = \bigcap_{t=1}^r \ker(\ell_t)$ satisfies $\dim(W) \ge n - r$. The non-empty leaves form an exact partition of $\mathbb{F}_q^n$. If a leaf $A = x_0 + W$ carries a $k$-dimensional linear subspace $U \subseteq W$, then $A$ is partitioned into $q^{\dim(W) - k}$ parallel cosets $x + U$ ($x \in A$).

We use the standard **Chevalley–Warning Theorem**: if $P_1, \dots, P_R \in \mathbb{F}_q[y_1, \dots, y_D]$ are polynomials with $\sum_{i=1}^R \deg(P_i) < D$, then $p \mid |\{y \in \mathbb{F}_q^D : P_1(y) = \dots = P_R(y) = 0\}|$; in particular, if $y = 0$ is a common zero, there exists a **nonzero** common zero $y \in \mathbb{F}_q^D \setminus \{0\}$ (where any identically zero equation $P_i \equiv 0$ may be omitted without increasing the degree sum).

### 2.1 Simultaneous Formal-Zero Subspace Lemma

Let $V$ be a finite-dimensional $\mathbb{F}_q$-vector space and let $g \in \mathbb{F}_q[V]$ be a homogeneous formal polynomial of degree $r \ge 1$ (fixed in any linear coordinates on $V$). We say that $g$ **vanishes formally** on a linear subspace $U = \mathrm{span}(u_1, \dots, u_m) \subseteq V$ if the formal polynomial $g(\sum_{a=1}^m \lambda_a u_a) \in \mathbb{F}_q[\lambda_1, \dots, \lambda_m]$ is the zero polynomial. This property is independent of the choice of basis of $U$, because any invertible linear change of variables on $\mathbb{F}_q[\lambda_1, \dots, \lambda_m]$ maps the zero polynomial to the zero polynomial.

**Lemma 2.1 (Simultaneous Formal-Zero Subspace via Chevalley–Warning).**
*Let $q$ be any prime power, $V$ a finite-dimensional $\mathbb{F}_q$-vector space, and $g_1, \dots, g_M \in \mathbb{F}_q[V]$ homogeneous formal polynomials of positive degrees $r_1, \dots, r_M \ge 1$ (some $g_\ell$ may be identically zero). Let $m \ge 1$ be an integer. If*
$$\dim(V) \;>\; (m - 1) \;+\; \sum_{\ell=1}^{M} \binom{m + r_\ell - 1}{r_\ell - 1},$$
*then there exists an $m$-dimensional linear subspace $U \subseteq V$ on which $g_1, \dots, g_M$ all vanish formally.*

*Proof.* We first record the exact combinatorial identity, valid for all integers $s \ge 1$ and $r \ge 1$:
$$\sum_{t=1}^{r} t \cdot N_{s-1, r-t} \;=\; \binom{s + r - 1}{r - 1},$$
where $N_{a, j} := |\{\mu \in \mathbb{Z}_{\ge 0}^a : |\mu| = j\}|$ (with $N_{0, 0} = 1$, $N_{0, j} = 0$ for $j \ge 1$, and $N_{a, j} = \binom{a + j - 1}{j}$ for $a \ge 1$). For $s = 1$, the only nonzero term is $t = r$, giving $r \cdot 1 = r = \binom{r}{r - 1}$. For $s \ge 2$, substituting $j = r - t$ and applying the hockey-stick identity twice yields:
$$\sum_{t=1}^{r} t \binom{s - 2 + r - t}{r - t} = \sum_{j=0}^{r-1} (r - j) \binom{s - 2 + j}{j} = \sum_{u=0}^{r-1} \sum_{j=0}^{u} \binom{s - 2 + j}{j} = \sum_{u=0}^{r-1} \binom{s - 1 + u}{u} = \binom{s + r - 1}{r - 1}.$$

We construct linearly independent vectors $u_1, \dots, u_m \in V$ by induction on $s = 0, 1, \dots, m$ such that every $g_\ell$ vanishes formally on $U_s := \mathrm{span}(u_1, \dots, u_s)$. The base case $s = 0$ ($U_0 = \{0\}$) is vacuous.

For the inductive step, assume $1 \le s \le m$ and $u_1, \dots, u_{s-1}$ have been chosen. Pick a linear complement $C \subseteq V$ with $V = U_{s-1} \oplus C$, so $\dim(C) = \dim(V) - (s - 1)$. For $w \in C$ and each $\ell \in [M]$, expand formally in indeterminates $\lambda_1, \dots, \lambda_s$:
$$g_\ell\!\left(\sum_{a=1}^{s-1} \lambda_a u_a + \lambda_s w\right) = g_\ell\!\left(\sum_{a=1}^{s-1} \lambda_a u_a\right) + \sum_{t=1}^{r_\ell} \lambda_s^t \sum_{\substack{\mu \in \mathbb{Z}_{\ge 0}^{s-1} \\ |\mu| = r_\ell - t}} P_{\ell, \mu, t}(w)\, \lambda^\mu.$$
By the induction hypothesis, $g_\ell(\sum_{a=1}^{s-1} \lambda_a u_a) = 0$ formally. Each coefficient $P_{\ell, \mu, t}(w)$ is either identically zero or a homogeneous polynomial of degree $t$ in the coordinates of $w \in C$; in particular $P_{\ell, \mu, t}(0) = 0$. Omitting any identically zero polynomials $P_{\ell, \mu, t}$, the sum of the degrees of all remaining equations $P_{\ell, \mu, t}(w) = 0$ is at most
$$\sum_{\ell=1}^{M} \sum_{t=1}^{r_\ell} t \cdot N_{s-1, r_\ell - t} \;=\; \sum_{\ell=1}^{M} \binom{s + r_\ell - 1}{r_\ell - 1} \;\le\; \sum_{\ell=1}^{M} \binom{m + r_\ell - 1}{r_\ell - 1} \;<\; \dim(V) - (m - 1) \;\le\; \dim(C).$$
By the Chevalley–Warning Theorem, there exists a nonzero vector $u_s \in C \setminus \{0\}$ such that $P_{\ell, \mu, t}(u_s) = 0$ for all $\ell, \mu, t$. Since $u_s \in C \setminus \{0\}$ and $U_{s-1} \cap C = \{0\}$, the vectors $u_1, \dots, u_s$ are linearly independent, and every $g_\ell$ vanishes formally on $\mathrm{span}(u_1, \dots, u_s)$. $\square$

**Corollary 2.2 (Self-Contained $d \to d - 1$ Degree Drop over Any $\mathbb{F}_q$).**
*Let $q$ be any prime power, $d \ge 4$, and $f \in \mathbb{F}_q[x_1, \dots, x_n]$ a polynomial of total degree at most $d$. For any integer $m \ge 1$ with $n \ge (2m)^{d-1}$, there exists an $m$-dimensional linear subspace $U \subseteq \mathbb{F}_q^n$ such that on every parallel coset $a + U$ ($a \in \mathbb{F}_q^n$), the restriction $f|_{a+U}$ has formal degree at most $d - 1$.*

*Proof.* For all integers $m \ge 1$ and $d \ge 4$,
$$\binom{m + d - 1}{d - 1} = \prod_{j=1}^{d-1} \frac{m + j}{j} = \prod_{j=1}^{d-1}\!\left(1 + \frac{m}{j}\right) \le \prod_{j=1}^{d-1}\!\left(m + \frac{m}{j}\right) = m^{d-1} \prod_{j=1}^{d-1}\frac{j+1}{j} = d \cdot m^{d-1}.$$
Since $m - 1 < m^{d-1}$ and $d + 1 \le 2^{d-1}$ for all $d \ge 4$ (at $d = 4$: $5 < 8$; increasing $d$ by $1$ adds $1$ to $d+1$ and doubles $2^{d-1}$), we have
$$(m - 1) + \binom{m + d - 1}{d - 1} \;<\; (d + 1)\, m^{d-1} \;\le\; (2m)^{d-1} \;\le\; n.$$
Applying Lemma 2.1 to the single homogeneous degree-$d$ part $f_d$ of $f$ yields an $m$-dimensional subspace $U = \mathrm{span}(u_1, \dots, u_m) \subseteq \mathbb{F}_q^n$ on which $f_d$ vanishes formally. For any $a \in \mathbb{F}_q^n$, the degree-$d$ homogeneous part of $f(a + \sum_{i=1}^m z_i u_i) \in \mathbb{F}_q[z_1, \dots, z_m]$ equals $f_d(\sum_{i=1}^m z_i u_i) = 0$, so $f|_{a+U}$ has formal degree at most $d - 1$. $\square$

**Corollary 2.3 (Quadratic Partition Lower Bounds over Any $\mathbb{F}_q$).**
*Let $q$ be any prime power and $n \ge 1$.*
1. *For every prime power $q$ and every $n \ge 3$, $\mathcal{K}_q(n, 2) \ge \lfloor (n - 3)/2 \rfloor$ (and trivially $\ge 0$ for $n = 1, 2$), realized by an adaptive $\mathbb{F}_q$-linear decision tree (first partitioning $\mathbb{F}_q^n$ into parallel cosets $a + U$ on which $Q|_{a+U}$ is affine, then splitting each coset along a coset-dependent hyperplane direction).*
2. *For $q = 2$ and every $n \ge 1$, $\mathcal{K}_2(n, 2) \ge \lfloor (n - 1)/2 \rfloor$, realized by an adaptive parity decision tree (PDT).*

*Proof.*
1. Write $Q = Q_2 + Q_1 + Q_0$ with $\deg(Q_i) = i$ homogeneous. Set $r := \lfloor (n - 1)/2 \rfloor \ge 1$. Then $(r - 1) + \binom{r + 1}{1} = 2r < n$. By Lemma 2.1 applied to $Q_2$, there is an $r$-dimensional subspace $U \subseteq \mathbb{F}_q^n$ on which $Q_2$ vanishes formally. On every parallel coset $a + U$, $Q|_{a+U}$ is affine (degree $\le 1$), hence constant on parallel hyperplanes (or all of $a + U$) of dimension at least $r - 1 = \lfloor (n - 3)/2 \rfloor$.
2. Over $\mathbb{F}_2$, write $Q(x) = \sum_{1 \le i < j \le n} c_{ij} x_i x_j + \ell(x) + c$, with alternating bilinear polarization $B(u, v) := Q(u + v) + Q(u) + Q(v) + Q(0)$ (satisfying $B(u, u) = 0$). Set $r := \lfloor (n + 1)/2 \rfloor \ge 1$. We inductively pick linearly independent $u_1, \dots, u_r \in \mathbb{F}_2^n$ with $B(u_a, u_b) = 0$ for all $1 \le a < b \le r$: given $u_1, \dots, u_{s-1}$ ($1 \le s \le r$), the subspace $Z_s = \{w \in \mathbb{F}_2^n : B(u_a, w) = 0 \;\forall a < s\}$ has dimension at least $n - (s - 1) > s - 1$ (since $2s - 1 \le 2r - 1 \le n$), so there exists $u_s \in Z_s \setminus \mathrm{span}(u_1, \dots, u_{s-1})$. On $U := \mathrm{span}(u_1, \dots, u_r)$, $B|_U \equiv 0$, so $Q(a + u + v) + Q(a + u) + Q(a + v) + Q(a) = B(u, v) = 0$ for all $u, v \in U$ and all $a \in \mathbb{F}_2^n$; thus $Q|_{a+U}$ is affine on every parallel coset $a + U$, partitioning each coset into constant affine subspaces of dimension at least $r - 1 = \lfloor (n - 1)/2 \rfloor$. $\square$

### 2.2 Characteristic-Free Formal Coefficient Extraction and Shift Identities

Let $f \in \mathbb{F}_q[x_1, \dots, x_n]$ be a formal polynomial of total degree at most $d$, with homogeneous decomposition $f = \sum_{r=0}^d f_r$. For any $x \in \mathbb{F}_q^n$ and vectors $v_1, \dots, v_m \in \mathbb{F}_q^n$, define $C_\alpha(x; v_1, \dots, v_m) \in \mathbb{F}_q$ ($\alpha \in \mathbb{Z}_{\ge 0}^m$, $|\alpha| \le d$) by the formal identity in indeterminates $z_1, \dots, z_m$:
$$f\!\left(x + \sum_{i=1}^m z_i v_i\right) \;=\; \sum_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^m \\ |\alpha| \le d}} C_\alpha(x; v_1, \dots, v_m)\, z^\alpha.$$
For a homogeneous degree-$d$ polynomial $h \in \mathbb{F}_q[x_1, \dots, x_n]$ and a multi-index $\gamma \in \mathbb{Z}_{\ge 0}^r$ with $|\gamma| = d$, define
$$H_\gamma(h;\, u_1, \dots, u_r) \;:=\; [t_1^{\gamma_1} \cdots t_r^{\gamma_r}]\, h\!\left(\sum_{i=1}^r t_i u_i\right).$$

**Lemma 2.4 (Characteristic-Free Extraction and Shift Identities).**
*For every prime power $q$, every formal polynomial $f = \sum_{r=0}^d f_r \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$, and all vectors $x, w, u, v_1, \dots, v_m, w_1, \dots, w_M \in \mathbb{F}_q^n$:*
1. *(Degree-$d$ shift-invariance.)* For every $\alpha \in \mathbb{Z}_{\ge 0}^m$ with $|\alpha| = d$,
   $$C_\alpha(x; v_1, \dots, v_m) \;=\; H_\alpha(f_d;\, v_1, \dots, v_m).$$
2. *(Degree-$(d-1)$ affine shift identity.)* For every $\alpha \in \mathbb{Z}_{\ge 0}^m$ with $|\alpha| = d - 1$,
   $$C_\alpha(x; v_1, \dots, v_m) \;=\; C_\alpha(0; v_1, \dots, v_m) \;+\; H_{(\alpha, 1)}(f_d;\, v_1, \dots, v_m, x),$$
   and consequently
   $$C_\alpha(x + w; v_1, \dots, v_m) \;=\; C_\alpha(x; v_1, \dots, v_m) \;+\; H_{(\alpha, 1)}(f_d;\, v_1, \dots, v_m, w).$$
   Moreover, $x \mapsto H_{(\alpha, 1)}(f_d;\, v_1, \dots, v_m, x)$ is an $\mathbb{F}_q$-linear functional on $\mathbb{F}_q^n$.
3. *(Homogeneity and basis expansion.)* For any $\beta \in \mathbb{Z}_{\ge 0}^m$ and integer $r \ge 1$ with $|\beta| + r = d - 1$, the map $u \mapsto C_{(\beta, r)}(x; v_1, \dots, v_m, u)$ is a homogeneous polynomial of degree $r$ in $u$. Writing $u = \sum_{a=1}^M \lambda_a w_a$, we have the formal polynomial identity in $\lambda_1, \dots, \lambda_M$:
   $$H_{(\beta, r, 1)}\!\left(f_d;\, v_1, \dots, v_m, \sum_{a=1}^M \lambda_a w_a, x\right) \;=\; \sum_{\substack{\nu \in \mathbb{Z}_{\ge 0}^M \\ |\nu| = r}} \lambda^\nu \cdot H_{(\beta, \nu, 1)}\!\left(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M, x\right).$$
4. *(Basis-vector substitution.)* For any $\beta \in \mathbb{Z}_{\ge 0}^m$, $\nu \in \mathbb{Z}_{\ge 0}^M$ with $|\beta| + |\nu| = d - 1$, and any $i \in \{1, \dots, m\}$,
   $$H_{(\beta, \nu, 1)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M, v_i) \;=\; (\beta_i + 1) \cdot H_{(\beta + e_i, \nu)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M).$$
5. *(Formal-vanishing annihilation.)* Let $\beta \in \mathbb{Z}_{\ge 0}^m$ and $r \ge 1$ satisfy $|\beta| + r + 1 = d$, and define the homogeneous degree-$(r+1)$ polynomial $h_{\beta, r}(u) := H_{(\beta, r+1)}(f_d;\, v_1, \dots, v_m, u)$. If $h_{\beta, r}$ vanishes formally on a subspace $S = \mathrm{span}(w_1, \dots, w_M)$, then for every $\nu \in \mathbb{Z}_{\ge 0}^M$ with $|\nu| = r$ and every $u \in S$,
   $$H_{(\beta, \nu, 1)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M, u) \;=\; 0.$$

*Proof.*
1. Expanding $f(x + \sum_{i=1}^m z_i v_i)$, any term of degree $d$ in $z$ must arise solely from the degree-$d$ homogeneous part $f_d$ with zero factors of $x$, yielding $[z^\alpha]\, f_d(\sum_{i=1}^m z_i v_i) = H_\alpha(f_d;\, v_1, \dots, v_m)$.
2. Consider $P(s_1, s_2; z) := f(s_1 x + s_2 w + \sum_{i=1}^m z_i v_i) \in \mathbb{F}_q[s_1, s_2, z_1, \dots, z_m]$. Since $\deg(f) \le d$ and $|\alpha| = d - 1$, the coefficient $[z^\alpha]\, P(s_1, s_2; z)$ has total degree at most $1$ in $(s_1, s_2)$, so it equals $a_0 + a_1 s_1 + a_2 s_2$ where $a_0 = [z^\alpha]\, f(\sum z_i v_i) = C_\alpha(0; v_1, \dots, v_m)$, $a_1 = [z^\alpha s_1]\, f_d(s_1 x + \sum z_i v_i) = H_{(\alpha, 1)}(f_d; v_1, \dots, v_m, x)$, and $a_2 = H_{(\alpha, 1)}(f_d; v_1, \dots, v_m, w)$. Setting $(s_1, s_2) = (1, 0)$ and $(1, 1)$ gives both formulas; linearity in $x$ follows because $s_1$ enters with exponent $1$ alongside $x$.
3. In $f(x + \sum_{i=1}^m z_i v_i + t u)$, every factor of $u$ is accompanied by $t$, so $[z^\beta t^r]$ is homogeneous of degree $r$ in $u$. For the expansion identity, set $\tau_a = t \lambda_a$ in $f_d(\sum_{i=1}^m z_i v_i + \sum_{a=1}^M t \lambda_a w_a + s x)$: collecting the coefficient of $z^\beta t^r s$ sums $[z^\beta \tau^\nu s] \cdot \lambda^\nu$ over all $|\nu| = r$.
4. In $f_d(\sum_{j \neq i} z_j v_j + (z_i + s) v_i + \sum_{a=1}^M \tau_a w_a)$, a term $z_i^{\beta_i} s$ arises exclusively from expanding $(z_i + s)^{\beta_i + 1} = \dots + (\beta_i + 1) z_i^{\beta_i} s + \dots$, so its coefficient equals $(\beta_i + 1)$ times the coefficient of $z^{\beta + e_i} \tau^\nu$ in $f_d(\sum_{j=1}^m z_j v_j + \sum_{a=1}^M \tau_a w_a)$.
5. Write $u = \sum_{b=1}^M c_b w_b$. By linearity in the last argument and Identity 4 (applied to the argument $w_b$ in place of $v_i$),
   $$H_{(\beta, \nu, 1)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M, u) = \sum_{b=1}^M c_b (\nu_b + 1)\, H_{(\beta, \nu + e_b)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M).$$
   Since $|\nu + e_b| = r + 1$, each $H_{(\beta, \nu + e_b)}(f_d;\, v_1, \dots, v_m, w_1, \dots, w_M)$ equals $[\tau^{\nu + e_b}]\, h_{\beta, r}(\sum_{a=1}^M \tau_a w_a)$ (by the same substitution $\tau_a = t \lambda_a$ as in Identity 3), which is $0$ because $h_{\beta, r}$ vanishes formally on $S$. $\square$

---

## 3. Proof of Theorem 1: Breaking $\Omega(n^{1/(d-1)!})$ Over All Finite Fields $\mathbb{F}_q$

The key idea is to replace Cohen–Tal's *non-adaptive* one-degree-at-a-time reduction ($4 \to 3 \to 2$) with an **adaptive $\mathbb{F}_q$-linear decision tree** that drops degree directly from **$4 \to 2$** by building a basis $\Delta_1, \dots, \Delta_k$ one vector at a time while querying linear functionals of $x$ that determine the cubic terms $C_\alpha(x; \Delta_1, \dots, \Delta_{j+1})$ ($|\alpha| = 3$). Because $\Delta_1, \dots, \Delta_{j+1}$ must stay inside the kernel $W_{j+1}$ of all queried linear functionals, we organize each step $j$ into a **three-stage nested subspace ladder** $S_j \supseteq K_1 \supseteq K_2 \supseteq K_3$ chosen via Lemma 2.1, matching the polynomial degrees $1, 2, 3$ of the cubic equations in $\Delta_{j+1}$ while keeping the ambient dimension requirement $O(k^5)$ completely independent of $q$.

### 3.1 Direct $4 \to 2$ Adaptive Linear-Query Partition over Any $\mathbb{F}_q$

**Proposition 3.1 (Direct $4 \to 2$ Partition over Any $\mathbb{F}_q$).**
*For every integer $j \ge 0$, define:*
$$N_1(j) := \binom{j + 1}{2}, \qquad m_1(j) := 40 j + 39, \qquad d_j := N_1(j) + m_1(j) = \frac{j(j+1)}{2} + 40 j + 39,$$
$$D_{\mathrm{need}}(j) := (d_j - 1) + N_1(j)(d_j + 1) + j \binom{d_j + 2}{2}, \qquad q_{\mathrm{step}}(j) := N_1(j)\, d_j + j \binom{m_1(j) + 1}{2} + 20,$$
*and for every integer $k \ge 1$, define:*
$$N_4(k) \;:=\; (k - 1) \;+\; D_{\mathrm{need}}(k - 1) \;+\; \sum_{j=0}^{k-2} q_{\mathrm{step}}(j).$$
*Let $q$ be any prime power, $f \in \mathbb{F}_q[x_1, \dots, x_n]$ a formal polynomial of total degree at most $4$, and $k \ge 1$ an integer such that $n > N_4(k)$. Then there exists an $\mathbb{F}_q$-linear decision tree partitioning $\mathbb{F}_q^n$ into non-empty affine leaves $A = x_0 + W$, each carrying a $k$-dimensional linear subspace $U \subseteq W$ such that for every $x \in A$, the formal polynomial $f(x + \sum_{i=1}^k z_i \Delta_i) \in \mathbb{F}_q[z_1, \dots, z_k]$ has total degree at most $2$ (and hence $\deg(f|_{x + U}) \le 2$ on every coset $x + U \subseteq A$).*

*Proof.* Write $f = \sum_{r=0}^4 f_r$ with $f_r$ homogeneous of degree $r$. We construct the $\mathbb{F}_q$-linear decision tree iteratively in phases $j = 0, 1, \dots, k$, maintaining the following **Invariant $\mathcal{I}(j)$** at every non-empty node $A_j = x_0 + W_j$ at the end of phase $j$:

1. The total number of linear functionals queried along the root-to-$A_j$ path is at most $Q_{\mathrm{prev}}(j) := \sum_{t=0}^{j-1} q_{\mathrm{step}}(t)$, so $\dim(W_j) \ge n - Q_{\mathrm{prev}}(j)$.
2. The node $A_j$ carries $j$ linearly independent vectors $\Delta_1, \dots, \Delta_j \in W_j$. Let $U_j := \mathrm{span}(\Delta_1, \dots, \Delta_j) \subseteq W_j$.
3. *(Formal degree-$4$ and degree-$3$ vanishing.)* For every $x \in A_j$ and every multi-index $\alpha \in \mathbb{Z}_{\ge 0}^j$ with $|\alpha| \in \{3, 4\}$,
   $$C_\alpha(x; \Delta_1, \dots, \Delta_j) \;=\; 0.$$
4. *(Kernel invariance for degree-$3$ shifts.)* For every multi-index $\mu \in \mathbb{Z}_{\ge 0}^j$ with $|\mu| = 3$ and every $w \in W_j$,
   $$H_{(\mu, 1)}(f_4;\, \Delta_1, \dots, \Delta_j, w) \;=\; 0.$$

**Base case $j = 0$:** At the root $A_0 = \mathbb{F}_q^n$ ($W_0 = \mathbb{F}_q^n$, $U_0 = \{0\}$, $Q_{\mathrm{prev}}(0) = 0$), $\mathcal{I}(0)$ holds vacuously (there are no multi-indices in $\mathbb{Z}_{\ge 0}^0$ of weight $3$ or $4$).

**Inductive step ($j \to j + 1$, for $0 \le j \le k - 1$):** Fix a non-empty node $A_j = x_0 + W_j$ satisfying $\mathcal{I}(j)$. Choose a linear complement $W_j' \subseteq W_j$ so that $W_j = U_j \oplus W_j'$. Since $j \le k - 1$ and $j$, $Q_{\mathrm{prev}}(j)$, and $D_{\mathrm{need}}(j)$ are non-decreasing in $j$,
$$\dim(W_j') = \dim(W_j) - j \ge n - Q_{\mathrm{prev}}(j) - j > N_4(k) - Q_{\mathrm{prev}}(j) - j \ge D_{\mathrm{need}}(j).$$

Let $\mathcal{B}_j := \{\beta \in \mathbb{Z}_{\ge 0}^j : |\beta| = 2\}$, so $|\mathcal{B}_j| = \binom{j+1}{2} = N_1(j)$. On $W_j'$, consider the following homogeneous formal polynomials in $u \in W_j'$:
- for each $\beta \in \mathcal{B}_j$, the homogeneous degree-$2$ polynomial $q_\beta(u) := H_{(\beta, 2)}(f_4;\, \Delta_1, \dots, \Delta_j, u)$;
- for each $i \in \{1, \dots, j\}$, the homogeneous degree-$3$ polynomial $c_i(u) := H_{(e_i, 3)}(f_4;\, \Delta_1, \dots, \Delta_j, u) = [z_i t^3]\, f_4(z_i \Delta_i + t u)$.

Since $\dim(W_j') > D_{\mathrm{need}}(j) = (d_j - 1) + N_1(j)\binom{d_j + 1}{1} + j \binom{d_j + 2}{2}$, **Lemma 2.1** yields a $d_j$-dimensional subspace $S_j = \mathrm{span}(e_1, \dots, e_{d_j}) \subseteq W_j'$ on which all $N_1(j)$ quadratics $q_\beta$ and all $j$ cubics $c_i$ vanish formally. Note that $S_j \cap U_j = \{0\}$ because $S_j \subseteq W_j'$.

We now extend the linear decision tree below $A_j$ in three adaptive query stages:

- **Stage 1 (Eliminating $|\alpha| = 3$ terms linear in $\Delta_{j+1}$).**
  For every $\beta \in \mathcal{B}_j$ and every $s \in \{1, \dots, d_j\}$, query the linear functional
  $$\ell_{\beta, s}^{(1)}(x) \;:=\; H_{(\beta, 1, 1)}(f_4;\, \Delta_1, \dots, \Delta_j, e_s, x).$$
  This adds $N_1(j)\, d_j$ linear queries. Fix any non-empty child branch $A_j^{(1)} = x_1 + W_j^{(1)}$ produced by Stage 1. By Lemma 2.4(2)–(3), for every $\beta \in \mathcal{B}_j$ and $u = \sum_{s=1}^{d_j} \lambda_s e_s \in S_j$,
  $$C_{(\beta, 1)}(x; \Delta_1, \dots, \Delta_j, u) = C_{(\beta, 1)}(0; \Delta_1, \dots, \Delta_j, u) + \sum_{s=1}^{d_j} \lambda_s\, \ell_{\beta, s}^{(1)}(x)$$
  is an $\mathbb{F}_q$-linear functional in $u \in S_j$ that is **constant across all $x \in A_j^{(1)}$** (determined by the Stage 1 query outcomes). Let $K_1 \subseteq S_j$ be an $m_1(j)$-dimensional subspace contained in the common kernel of these $N_1(j)$ linear functionals on $S_j$; such a subspace exists because $\dim(S_j) - N_1(j) = d_j - N_1(j) = m_1(j)$. Fix a basis $v_1, \dots, v_{m_1(j)}$ of $K_1$.

- **Stage 2 (Eliminating $|\alpha| = 3$ terms quadratic in $\Delta_{j+1}$).**
  For every $i \in \{1, \dots, j\}$ and every $\nu \in \mathbb{Z}_{\ge 0}^{m_1(j)}$ with $|\nu| = 2$ (there are $\binom{m_1(j) + 1}{2}$ such $\nu$), query the linear functional
  $$\ell_{i, \nu}^{(2)}(x) \;:=\; H_{(e_i, \nu, 1)}(f_4;\, \Delta_1, \dots, \Delta_j, v_1, \dots, v_{m_1(j)}, x).$$
  This adds $j \binom{m_1(j) + 1}{2}$ linear queries. Fix any non-empty child branch $A_j^{(2)} = x_2 + W_j^{(2)}$ produced by Stage 2. By Lemma 2.4(2)–(3), for every $i \in \{1, \dots, j\}$ and $u = \sum_{a=1}^{m_1(j)} \lambda_a v_a \in K_1$,
  $$Q_{i}(u) \;:=\; C_{(e_i, 2)}(x; \Delta_1, \dots, \Delta_j, u) = C_{(e_i, 2)}(0; \Delta_1, \dots, \Delta_j, u) + \sum_{|\nu| = 2} \lambda^\nu\, \ell_{i, \nu}^{(2)}(x)$$
  is a homogeneous quadratic polynomial in $u \in K_1$ that is **constant across all $x \in A_j^{(2)}$**. Since $\dim(K_1) = 40 j + 39 > 38 + j \binom{39 + 2 - 1}{1} = 38 + 40 j$, **Lemma 2.1** yields a $39$-dimensional subspace $K_2 \subseteq K_1$ on which all $j$ quadratics $Q_1, \dots, Q_j$ vanish formally.

  Inside $K_2$, apply **Lemma 2.1** to the single homogeneous degree-$4$ polynomial $f_4|_{K_2}$: since $\dim(K_2) = 39 > 3 + \binom{4 + 4 - 1}{3} = 3 + 35 = 38$, there exists a $4$-dimensional subspace $K_3 = \mathrm{span}(w_1, w_2, w_3, w_4) \subseteq K_2$ on which $f_4$ vanishes formally.

- **Stage 3 (Eliminating the $|\alpha| = 3$ term cubic in $\Delta_{j+1}$).**
  For every $\nu \in \mathbb{Z}_{\ge 0}^4$ with $|\nu| = 3$ (there are $\binom{4 + 3 - 1}{3} = 20$ such $\nu$), query the linear functional
  $$\ell_{\nu}^{(3)}(x) \;:=\; H_{(\nu, 1)}(f_4;\, w_1, w_2, w_3, w_4, x).$$
  This adds $20$ linear queries, bringing the total queries in phase $j$ to $q_{\mathrm{step}}(j)$. Fix any non-empty child branch $A_{j+1} = x_3 + W_{j+1}$ produced by Stage 3. By Lemma 2.4(2)–(3), for $u = \sum_{a=1}^4 \lambda_a w_a \in K_3$,
  $$C(u) \;:=\; C_{(0, \dots, 0, 3)}(x; \Delta_1, \dots, \Delta_j, u) = C_{(0, \dots, 0, 3)}(0; \Delta_1, \dots, \Delta_j, u) + \sum_{|\nu| = 3} \lambda^\nu\, \ell_{\nu}^{(3)}(x)$$
  is a homogeneous degree-$3$ polynomial in $u \in K_3$ that is **constant across all $x \in A_{j+1}$**. Since $\dim(K_3) = 4 > 3$ and $C(0) = 0$, the Chevalley–Warning Theorem yields a nonzero vector
  $$\Delta_{j+1} \;\in\; K_3 \setminus \{0\} \;\subseteq\; K_2 \subseteq K_1 \subseteq S_j \subseteq W_j'$$
  such that $C(\Delta_{j+1}) = 0$.

**Verification of Invariant $\mathcal{I}(j + 1)$ on $A_{j+1} = x_3 + W_{j+1}$:**

- *Condition (1):* Total queries along the path are at most $Q_{\mathrm{prev}}(j) + q_{\mathrm{step}}(j) = Q_{\mathrm{prev}}(j + 1)$, so $\dim(W_{j+1}) \ge n - Q_{\mathrm{prev}}(j + 1)$.

- *Condition (2) — Linear independence and $\Delta_1, \dots, \Delta_{j+1} \in W_{j+1}$:*
  Since $\Delta_{j+1} \in S_j \setminus \{0\} \subseteq W_j' \setminus \{0\}$ and $W_j = U_j \oplus W_j'$, the vectors $\Delta_1, \dots, \Delta_{j+1}$ are linearly independent. Because $W_{j+1}$ is the intersection of $W_j$ with the kernels of all Stage 1, 2, 3 queries, and $\Delta_1, \dots, \Delta_{j+1} \in W_j$, it suffices to show that every Stage 1, 2, 3 query functional annihilates both $\Delta_r$ ($1 \le r \le j$) and $\Delta_{j+1}$:
  - *Stage 1 queries $\ell_{\beta, s}^{(1)}$ ($\beta \in \mathcal{B}_j$, $e_s \in S_j$):*
    - At $x = \Delta_r$ ($1 \le r \le j$): by Lemma 2.4(4), $\ell_{\beta, s}^{(1)}(\Delta_r) = (\beta_r + 1)\, H_{(\beta + e_r, 1)}(f_4;\, \Delta_1, \dots, \Delta_j, e_s)$. Since $|\beta + e_r| = 3$ and $e_s \in W_j$, Invariant $\mathcal{I}(j)$(4) gives $H_{(\beta + e_r, 1)}(f_4;\, \Delta_1, \dots, \Delta_j, e_s) = 0$.
    - At $x = \Delta_{j+1} \in S_j$: since $q_\beta(u) = H_{(\beta, 2)}(f_4; \Delta_1, \dots, \Delta_j, u)$ vanishes formally on $S_j$, Lemma 2.4(5) (with $r = 1$) gives $\ell_{\beta, s}^{(1)}(\Delta_{j+1}) = 0$.
  - *Stage 2 queries $\ell_{i, \nu}^{(2)}$ ($1 \le i \le j$, $|\nu| = 2$, $v_1, \dots, v_{m_1(j)} \in K_1 \subseteq S_j$):*
    - At $x = \Delta_r$ ($1 \le r \le j$): by Lemma 2.4(4), $\ell_{i, \nu}^{(2)}(\Delta_r) = (\delta_{i, r} + 1)\, H_{(e_i + e_r, \nu)}(f_4;\, \Delta_1, \dots, \Delta_j, v_1, \dots, v_{m_1(j)})$. Since $\beta := e_i + e_r \in \mathcal{B}_j$ and $q_\beta$ vanishes formally on $S_j \supseteq K_1$, every formal coefficient $[\lambda^\nu]\, q_\beta(\sum \lambda_a v_a) = H_{(\beta, \nu)}(f_4; \Delta_1, \dots, \Delta_j, v_1, \dots, v_{m_1(j)})$ is $0$.
    - At $x = \Delta_{j+1} \in S_j$: since $c_i(u) = H_{(e_i, 3)}(f_4; \Delta_1, \dots, \Delta_j, u)$ vanishes formally on $S_j \supseteq K_1$, Lemma 2.4(5) (with $r = 2$) gives $\ell_{i, \nu}^{(2)}(\Delta_{j+1}) = 0$.
  - *Stage 3 queries $\ell_{\nu}^{(3)}$ ($|\nu| = 3$, $w_1, \dots, w_4 \in K_3 \subseteq S_j$):*
    - At $x = \Delta_r$ ($1 \le r \le j$): by symmetry of arguments in $H$, $\ell_{\nu}^{(3)}(\Delta_r) = H_{(e_r, \nu)}(f_4;\, \Delta_1, \dots, \Delta_j, w_1, \dots, w_4) = [\lambda^\nu]\, c_r(\sum_{a=1}^4 \lambda_a w_a) = 0$ because $c_r$ vanishes formally on $S_j \supseteq K_3$.
    - At $x = \Delta_{j+1} \in K_3$: since $f_4$ vanishes formally on $K_3$, Lemma 2.4(5) (with $m = 0, r = 3$) gives $\ell_{\nu}^{(3)}(\Delta_{j+1}) = 0$.

- *Condition (4) — Kernel invariance for all $\mu \in \mathbb{Z}_{\ge 0}^{j+1}$ with $|\mu| = 3$ and all $w \in W_{j+1}$:*
  Write $\mu = (\gamma, r)$ with $\gamma \in \mathbb{Z}_{\ge 0}^j$ and $r = \mu_{j+1} \in \{0, 1, 2, 3\}$.
  - If $r = 0$: $|\gamma| = 3$, so $H_{(\gamma, 0, 1)}(f_4; \Delta_1, \dots, \Delta_{j+1}, w) = H_{(\gamma, 1)}(f_4; \Delta_1, \dots, \Delta_j, w) = 0$ by $\mathcal{I}(j)$(4) since $w \in W_{j+1} \subseteq W_j$.
  - If $r = 1$: $\gamma \in \mathcal{B}_j$ and $\Delta_{j+1} = \sum_{s=1}^{d_j} \lambda_s e_s \in S_j$, so by Lemma 2.4(3), $H_{(\gamma, 1, 1)}(f_4; \Delta_1, \dots, \Delta_{j+1}, w) = \sum_s \lambda_s\, \ell_{\gamma, s}^{(1)}(w) = 0$ since $w \in W_{j+1} \subseteq \bigcap \ker(\ell_{\gamma, s}^{(1)})$.
  - If $r = 2$: $\gamma = e_i$ ($1 \le i \le j$) and $\Delta_{j+1} = \sum_{a=1}^{m_1(j)} \lambda_a v_a \in K_1$, so by Lemma 2.4(3), $H_{(e_i, 2, 1)}(f_4; \Delta_1, \dots, \Delta_{j+1}, w) = \sum_{|\nu|=2} \lambda^\nu\, \ell_{i, \nu}^{(2)}(w) = 0$ since $w \in W_{j+1} \subseteq \bigcap \ker(\ell_{i, \nu}^{(2)})$.
  - If $r = 3$: $\gamma = 0$ and $\Delta_{j+1} = \sum_{a=1}^4 \lambda_a w_a \in K_3$, so by Lemma 2.4(3), $H_{(0, 3, 1)}(f_4; \Delta_1, \dots, \Delta_{j+1}, w) = \sum_{|\nu|=3} \lambda^\nu\, \ell_{\nu}^{(3)}(w) = 0$ since $w \in W_{j+1} \subseteq \bigcap \ker(\ell_{\nu}^{(3)})$.

- *Condition (3) — Formal degree-$3$ and degree-$4$ vanishing for all $x \in A_{j+1}$:*
  - For $|\alpha| = 3$, write $\alpha = (\gamma, r)$ with $r = \alpha_{j+1} \in \{0, 1, 2, 3\}$:
    - $r = 0$: holds by $\mathcal{I}(j)$(3) since $A_{j+1} \subseteq A_j$.
    - $r = 1$: holds since $\Delta_{j+1} \in K_1$ and $A_{j+1} \subseteq A_j^{(1)}$.
    - $r = 2$: holds since $\Delta_{j+1} \in K_2$ (so $Q_i(\Delta_{j+1}) = 0$) and $A_{j+1} \subseteq A_j^{(2)}$.
    - $r = 3$: holds by choice of $\Delta_{j+1} \in K_3$ with $C(\Delta_{j+1}) = 0$.
  - For $|\alpha| = 4$, write $\alpha = (\gamma, r)$ with $r = \alpha_{j+1} \in \{0, 1, 2, 3, 4\}$ (by Lemma 2.4(1), $C_\alpha = H_\alpha(f_4; \Delta_1, \dots, \Delta_{j+1})$ is independent of $x$):
    - $r = 0$: holds by $\mathcal{I}(j)$(3).
    - $r = 1$: $|\gamma| = 3$ and $\Delta_{j+1} \in W_j$, so $H_{(\gamma, 1)}(f_4; \Delta_1, \dots, \Delta_j, \Delta_{j+1}) = 0$ by $\mathcal{I}(j)$(4).
    - $r = 2$: $\gamma \in \mathcal{B}_j$ and $\Delta_{j+1} \in S_j$, so $H_{(\gamma, 2)} = q_\gamma(\Delta_{j+1}) = 0$.
    - $r = 3$: $\gamma = e_i$ and $\Delta_{j+1} \in S_j$, so $H_{(e_i, 3)} = c_i(\Delta_{j+1}) = 0$.
    - $r = 4$: $\gamma = 0$ and $\Delta_{j+1} \in K_3$, so $H_{(0, 4)} = f_4(\Delta_{j+1}) = 0$.

This completes the induction. At $j = k$, Invariant $\mathcal{I}(k)$(2)–(3) gives the claimed partition. $\square$

### 3.2 Proof of Theorem 1

*Proof of Theorem 1(1) ($d = 4$, all $\mathbb{F}_q$).*
Using standard power-sum identities $\sum_{j=0}^{m-1} j = \frac{m(m-1)}{2}$, $\sum_{j=0}^{m-1} j^2 = \frac{m(m-1)(2m-1)}{6}$, $\sum_{j=0}^{m-1} j^3 = \frac{m^2(m-1)^2}{4}$, and $\sum_{j=0}^{m-1} j^4 = \frac{m(m-1)(2m-1)(3m^2 - 3m - 1)}{30}$ (with $m = k - 1$), expanding $N_4(k)$ directly yields the exact degree-$5$ polynomial identity valid for every integer $k \ge 1$:
$$N_4(k) \;=\; \frac{7}{40}\, k^5 \;+\; \frac{1797}{8}\, k^4 \;+\; \frac{723}{8}\, k^3 \;-\; \frac{1157}{8}\, k^2 \;-\; \frac{2191}{20}\, k \;-\; 23.$$
*Explicit term-by-term verification:* With $d_{k-1} = \frac{1}{2} k^2 + \frac{79}{2} k - 1$ and $N_1(k-1) = \frac{1}{2}k^2 - \frac{1}{2}k$, direct expansion yields
$$D_{\mathrm{need}}(k - 1) \;=\; \frac{1}{8}\, k^5 + \frac{159}{8}\, k^4 + \frac{6241}{8}\, k^3 - \frac{6239}{8}\, k^2 + \frac{79}{4}\, k - 2,$$
while $q_{\mathrm{step}}(j) = \frac{1}{4} j^4 + \frac{1641}{2} j^3 + \frac{6479}{4} j^2 + \frac{1599}{2} j + 20$ sums over $0 \le j \le k - 2$ to
$$\sum_{j=0}^{k-2} q_{\mathrm{step}}(j) \;=\; \frac{1}{20}\, k^5 + \frac{819}{4}\, k^4 - \frac{2759}{4}\, k^3 + \frac{2541}{4}\, k^2 - \frac{1303}{10}\, k - 20.$$
Adding $(k - 1)$ to these two exact polynomials gives the stated formula for $N_4(k)$ (independently verified for all $1 \le k \le 50$ in `verify.py`).

Dropping the negative terms for all $k \ge 1$ yields the immediate upper bound:
$$N_4(k) \;<\; \left(\frac{7}{40} + \frac{1797}{8} + \frac{723}{8}\right) k^5 \;=\; \frac{12607}{40}\, k^5 \;<\; 316\, k^5 \;<\; 1024\, k^5 \;=\; (4k)^5.$$
Now let $n \ge 1$ and $x := n^{1/5}$. If $x < 20$, then $\lfloor x / 20 \rfloor = 0 \le \mathcal{K}_q(n, 4)$ holds trivially. Assume $x \ge 20$, and set $k := \lfloor x / 4 \rfloor \ge 5$. Then $(4k)^5 \le x^5 = n$, so $N_4(k) < (4k)^5 \le n$. By Proposition 3.1, an $\mathbb{F}_q$-linear decision tree partitions $\mathbb{F}_q^n$ into affine leaves $A = x_0 + W$ with $k$-dimensional subspaces $U \subseteq W$ such that $\deg(f|_{y + U}) \le 2$ on every parallel coset $y + U \subseteq A$. Applying Corollary 2.3(1) independently to each coset $y + U \cong \mathbb{F}_q^k$ partitions $\mathbb{F}_q^n$ into constant affine subspaces of dimension at least $\lfloor (k - 3)/2 \rfloor$. We verify $\lfloor (k - 3)/2 \rfloor \ge \lfloor x / 20 \rfloor$ for all $x \ge 20$:
- If $20 \le x < 28$: $k = \lfloor x / 4 \rfloor \ge 5$, so $\lfloor (k - 3)/2 \rfloor \ge 1 = \lfloor x / 20 \rfloor$.
- If $x \ge 28$: $k > x/4 - 1$, so $(k - 3)/2 > x/8 - 2 = x/20 + \frac{3}{40} x - 2 \ge x/20 + \frac{84}{40} - 2 > x/20$, hence $\lfloor (k - 3)/2 \rfloor \ge \lfloor x/20 \rfloor$.

This proves $\mathcal{K}_q(n, 4) \ge \lfloor \frac{1}{20} n^{1/5} \rfloor$ for every prime power $q$ and every $n \ge 1$. For the asymptotic leading constant, since $N_4(k) = \frac{7}{40} k^5 + O(k^4)$, taking the largest $k$ with $N_4(k) < n$ yields $k = (40/7)^{1/5} n^{1/5} - O(1)$, and Corollary 2.3(1) gives $\lfloor (k - 3)/2 \rfloor = \frac{1}{2}(40/7)^{1/5} n^{1/5} - O(1) = \left(\frac{5}{28}\right)^{1/5} n^{1/5} - O(1)$. $\square$

*Proof of Theorem 1(2) (All $d \ge 4$, all $\mathbb{F}_q$).*
Define the decreasing sequence $(\beta_d)_{d \ge 4}$ by $\beta_4 := \frac{1}{20}$ and $\beta_d := \beta_{d-1} \cdot 4^{-\frac{6}{5 \cdot (d-2)!}}$ for $d \ge 5$. Unrolling this recurrence from $d = 5$ to $d$ yields $\beta_d = \frac{1}{20} \cdot 4^{-\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!}}$ (with the empty sum $0$ when $d = 4$). For every $d \ge 4$,
$$\sum_{r=3}^{d-2} \frac{1}{r!} \;<\; \frac{1}{6} + \frac{1}{24} \sum_{t=0}^{\infty} \frac{1}{5^t} \;=\; \frac{1}{6} + \frac{1}{24} \cdot \frac{5}{4} \;=\; \frac{21}{96} \;=\; \frac{7}{32},$$
so $\frac{6}{5} \sum_{r=3}^{d-2} \frac{1}{r!} < \frac{6}{5} \cdot \frac{7}{32} = \frac{21}{80} < \frac{1}{2}$, and therefore
$$\beta_d \;=\; \frac{1}{20} \cdot 4^{-\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!}} \;>\; \frac{1}{20} \cdot 4^{-21/80} \;>\; \frac{1}{20} \cdot 4^{-1/2} \;=\; \frac{1}{40}.$$

We prove by induction on $d \ge 4$ that $\mathcal{K}_q(n, d) \ge \lfloor \beta_d \cdot n^{\frac{6}{5(d-1)!}} \rfloor$ for all prime powers $q$ and all $n \ge 1$. The base case $d = 4$ is Theorem 1(1). For $d \ge 5$, if $\beta_d \cdot n^{\frac{6}{5(d-1)!}} < 1$, the floor is $0 \le \mathcal{K}_q(n, d)$ trivially. Otherwise, $\beta_d \cdot n^{\frac{6}{5(d-1)!}} \ge 1$; since $\beta_d \le \frac{1}{20}$, we have $n^{\frac{6}{5(d-1)!}} \ge 20$, and thus
$$n^{\frac{1}{d-1}} \;=\; \left(n^{\frac{6}{5(d-1)!}}\right)^{\frac{5(d-2)!}{6}} \;\ge\; 20^{\frac{5 \cdot 6}{6}} \;=\; 20^5 \;>\; 4.$$
Set $m := \lfloor \frac{1}{2} n^{\frac{1}{d-1}} \rfloor$. Then $m \ge \frac{1}{2} n^{\frac{1}{d-1}} - 1 \ge \frac{1}{4} n^{\frac{1}{d-1}} \ge 1$, and $(2m)^{d-1} \le n$. By Corollary 2.2, there exists an $m$-dimensional subspace $U \subseteq \mathbb{F}_q^n$ such that on every parallel coset $a + U$, $f|_{a+U}$ has degree at most $d - 1$. Applying the induction hypothesis to $f|_{a+U}$ on each coset $a + U \cong \mathbb{F}_q^m$ partitions $\mathbb{F}_q^n$ into constant affine subspaces of dimension at least
$$\left\lfloor \beta_{d-1} \cdot m^{\frac{6}{5(d-2)!}} \right\rfloor \;\ge\; \left\lfloor \beta_{d-1} \cdot \left(\frac{1}{4} n^{\frac{1}{d-1}}\right)^{\frac{6}{5(d-2)!}} \right\rfloor \;=\; \left\lfloor \beta_d \cdot n^{\frac{6}{5(d-1)!}} \right\rfloor \;\ge\; \left\lfloor \frac{1}{40}\, n^{\frac{6}{5(d-1)!}} \right\rfloor.$$
$\square$

---

## 4. Proof of Theorem 2: Quadratic-Root-Factorial Exponents over $\mathbb{F}_2$ and $\mathbb{F}_3$

Over small fields $\mathbb{F}_q$ ($q = 2, 3$), the reduction $z_i^q = z_i$ eliminates all powers $z_i^r$ with $r \ge q$, allowing a **direct $d \to d - 2$ adaptive linear-query drop at every degree $d \ge 4$** without the degree-$3$ and higher stages of Proposition 3.1. This replaces the recursive factor $(d-1)(d-2)$ by $2d - 3$ over $\mathbb{F}_2$ and by $3d - 7$ over $\mathbb{F}_3$, reducing the exponent denominator from $(d-1)!$ to $O(q^{d/2}\sqrt{(d-1)!})$.

### 4.1 Direct $d \to d - 2$ Parity Decision Tree over $\mathbb{F}_2$ (Proof of Theorem 2(1))

For $f : \mathbb{F}_2^n \to \mathbb{F}_2$ and $v \in \mathbb{F}_2^n$, let $(D_v f)(x) := f(x + v) + f(x)$ be the discrete directional derivative over $\mathbb{F}_2$. The operators $D_v$ commute, satisfy $D_v D_v = 0$, and strictly decrease $\deg(f)$ by at least $1$ whenever $\deg(f) \ge 1$. For any $x \in \mathbb{F}_2^n$ and vectors $\Delta_1, \dots, \Delta_k \in \mathbb{F}_2^n$, the unique multilinear representation of $g_x(z) := f(x + \sum_{i=1}^k z_i \Delta_i)$ on $\mathbb{F}_2^k$ is given by Möbius inversion:
$$g_x(z) \;=\; \sum_{I \subseteq [k]} c_I(x) \prod_{i \in I} z_i, \qquad c_I(x) \;=\; \left(\prod_{i \in I} D_{\Delta_i} f\right)(x).$$
If $\deg(f) \le d$, then $c_I(x) \equiv 0$ for all $|I| > d$, and:
1. For $|I| = d$, the function $T_d(v_1, \dots, v_d) := (D_{v_1} \cdots D_{v_d} f)(0)$ satisfies $c_I(x) = T_d(\Delta_{i_1}, \dots, \Delta_{i_d})$ (independent of $x$), and $T_d : (\mathbb{F}_2^n)^d \to \mathbb{F}_2$ is symmetric, $\mathbb{F}_2$-multilinear, and alternating (vanishing whenever two arguments coincide): indeed, fixing $v_1, \dots, v_{d-1}$, the polynomial $h := D_{v_1} \cdots D_{v_{d-1}} f$ has degree at most $1$, so $T_d(v_1, \dots, v_{d-1}, v_d) = h(v_d) + h(0)$ is linear in $v_d$, and $D_v D_v = 0$ gives alternatingness.
2. For $|I| = d - 1$ ($I = \{i_1, \dots, i_{d-1}\}$), $h := D_{\Delta_{i_1}} \cdots D_{\Delta_{i_{d-1}}} f$ has degree at most $1$, so for all $x, w \in \mathbb{F}_2^n$,
   $$c_I(x) = c_I(0) + T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-1}}, x), \qquad c_I(x + w) = c_I(x) + T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-1}}, w).$$
3. Fixing $v_1, \dots, v_{d-2} \in \mathbb{F}_2^n$, let $g := D_{v_1} \cdots D_{v_{d-2}} f$ ($\deg(g) \le 2$) and $\phi_{v_1, \dots, v_{d-2}}(u) := (D_u g)(0) = g(u) + g(0)$. Then for all $u, v \in \mathbb{F}_2^n$,
   $$\phi_{v_1, \dots, v_{d-2}}(u + v) + \phi_{v_1, \dots, v_{d-2}}(u) + \phi_{v_1, \dots, v_{d-2}}(v) = (D_u D_v g)(0) = T_d(v_1, \dots, v_{d-2}, u, v).$$
   Hence, if $S \subseteq \mathbb{F}_2^n$ is a linear subspace on which the alternating bilinear form $(u, v) \mapsto T_d(v_1, \dots, v_{d-2}, u, v)$ vanishes identically, then $\phi_{v_1, \dots, v_{d-2}}|_S$ is an **exact $\mathbb{F}_2$-linear functional** on $S$.

**Proposition 4.1 (Direct $d \to d - 2$ PDT over $\mathbb{F}_2$).**
*Let $d \ge 4$, $f : \mathbb{F}_2^n \to \mathbb{F}_2$ have degree at most $d$, and let $k \ge 1$ be any integer satisfying*
$$n \;>\; (k - 1) \;+\; \sum_{j=0}^{k-1} \binom{j}{d-2}\left(\binom{j}{d-2} + 1\right).$$
*Then there exists a parity decision tree of depth at most $\sum_{j=0}^{k-1} \binom{j}{d-2}(\binom{j}{d-2} + 1)$ whose affine leaves $A = x_0 + W$ each carry a $k$-dimensional linear subspace $U \subseteq W$ such that $\deg(f|_{x + U}) \le d - 2$ for every $x \in A$. Moreover, for any fixed $d$, given $x \in \mathbb{F}_2^n$ and black-box (or explicit) access to $f$, the path containing $x$ and a basis of $U$ are computed in deterministic $\mathrm{poly}(n)$ time and $\mathrm{poly}(n)$ queries.*

*Proof.* Set $t_j := \binom{j}{d-2}$, $d_j := t_j + 1$, and $Q_j := \sum_{m=0}^{j-1} t_m (t_m + 1)$ for $0 \le j \le k$. We construct the PDT in phases $j = 0, 1, \dots, k$, maintaining the following **Invariant $\mathcal{J}(j)$** at every non-empty node $A_j = x_0 + W_j$:
1. At most $Q_j$ parities have been queried along the path to $A_j$, so $\dim(W_j) \ge n - Q_j$.
2. $A_j$ carries $j$ linearly independent vectors $\Delta_1, \dots, \Delta_j \in W_j$ (spanning $U_j \subseteq W_j$).
3. For all $x \in A_j$ and all $I \subseteq [j]$ with $|I| \in \{d - 1, d\}$, $c_I(x) = 0$.
4. For all $I \subseteq [j]$ with $|I| = d - 1$ and all $w \in W_j$, $T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-1}}, w) = 0$.

The base case $j = 0$ is vacuous. For phase $j$ ($0 \le j \le k - 1$), choose a complement $W_j'$ with $W_j = U_j \oplus W_j'$. By hypothesis,
$$\dim(W_j') = \dim(W_j) - j \ge n - Q_j - j > (k - 1 - j) + \sum_{m=j}^{k-1} t_m(t_m + 1) \ge t_j (t_j + 1).$$
We inductively select linearly independent $e_1, \dots, e_{d_j} \in W_j'$ such that $T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-2}}, e_a, e_b) = 0$ for all $1 \le i_1 < \dots < i_{d-2} \le j$ and all $1 \le a < b \le d_j$ (and hence all $a, b \le d_j$, since $T_d$ is alternating): given $e_1, \dots, e_{s-1}$ ($1 \le s \le d_j$), requiring $T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-2}}, e_a, e_s) = 0$ for all $1 \le a \le s - 1$ and all $t_j$ tuples $(i_1, \dots, i_{d-2})$ imposes at most $(s - 1) t_j$ homogeneous linear equations on $e_s \in W_j'$, leaving a solution subspace of dimension at least $\dim(W_j') - (s - 1) t_j > t_j(t_j + 1) - (s - 1) t_j \ge (s - 1)(t_j + 1) - (s - 1) t_j = s - 1$ (since $s - 1 \le d_j - 1 = t_j$); thus a vector $e_s \in W_j' \setminus \mathrm{span}(e_1, \dots, e_{s-1})$ exists and is found by Gaussian elimination. Set $S_j := \mathrm{span}(e_1, \dots, e_{d_j}) \subseteq W_j'$.

Now query the $t_j \cdot d_j = t_j(t_j + 1)$ linear functionals
$$\ell_{I, s}(x) \;:=\; T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-2}}, e_s, x) \qquad (I = \{i_1 < \dots < i_{d-2}\} \subseteq [j],\; 1 \le s \le d_j).$$
Fix any non-empty child leaf $A_{j+1} = x_1 + W_{j+1}$ produced by these queries. For every $(d-2)$-subset $I \subseteq [j]$, the map $\psi_I : S_j \to \mathbb{F}_2$ defined by $\psi_I(u) := \phi_{\Delta_{i_1}, \dots, \Delta_{i_{d-2}}}(u) + T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-2}}, u, x)$ ($x \in A_{j+1}$) is:
- independent of $x \in A_{j+1}$ (for $x, x' \in A_{j+1}$, $x - x' \in W_{j+1} \subseteq \bigcap \ker(\ell_{I, s})$, so $T_d(\dots, u, x - x') = 0$ for all $u \in S_j$);
- $\mathbb{F}_2$-linear on $S_j$ (by property (3) above, since $T_d(\Delta_{i_1}, \dots, \Delta_{i_{d-2}}, \cdot, \cdot)|_{S_j} \equiv 0$).

Since $\dim(S_j) = t_j + 1 > t_j$, Gaussian elimination finds a nonzero vector $\Delta_{j+1} \in S_j \cap \bigcap_{|I| = d - 2} \ker(\psi_I)$.

We verify $\mathcal{J}(j + 1)$ on $A_{j+1}$:
- *(1)* Total queries are at most $Q_j + t_j(t_j + 1) = Q_{j+1}$.
- *(2)* $\Delta_{j+1} \in S_j \setminus \{0\} \subseteq W_j' \setminus \{0\}$ is independent of $\Delta_1, \dots, \Delta_j$. For every query $\ell_{I, s}$:
  - At $x = \Delta_r$ ($1 \le r \le j$): if $r \in I$, then $\ell_{I, s}(\Delta_r) = 0$ because $T_d$ is alternating; if $r \notin I$, then $I' := I \cup \{r\} \subseteq [j]$ has $|I'| = d - 1$ and $e_s \in W_j$, so $\ell_{I, s}(\Delta_r) = T_d(\Delta_{I'}, e_s) = 0$ by $\mathcal{J}(j)$(4).
  - At $x = \Delta_{j+1} \in S_j$: $\ell_{I, s}(\Delta_{j+1}) = T_d(\Delta_I, e_s, \Delta_{j+1}) = 0$ by construction of $S_j$.
  Hence $\Delta_1, \dots, \Delta_{j+1} \in W_{j+1}$.
- *(4)* For $J \subseteq [j+1]$ with $|J| = d - 1$ and $w \in W_{j+1}$: if $j + 1 \notin J$, this holds by $\mathcal{J}(j)$(4) since $W_{j+1} \subseteq W_j$; if $J = I \cup \{j+1\}$, write $\Delta_{j+1} = \sum_s \lambda_s e_s \in S_j$, so $T_d(\Delta_I, \Delta_{j+1}, w) = \sum_s \lambda_s\, \ell_{I, s}(w) = 0$.
- *(3)* For $J \subseteq [j+1]$ with $|J| = d - 1$: if $j + 1 \notin J$, holds by $\mathcal{J}(j)$(3); if $J = I \cup \{j+1\}$, $c_J(x) = \psi_I(\Delta_{j+1}) = 0$. For $|J| = d$: if $j + 1 \notin J$, holds by $\mathcal{J}(j)$(3); if $J = J' \cup \{j+1\}$, then $|J'| = d - 1$ and $\Delta_{j+1} \in W_j$, so $T_d(\Delta_{J'}, \Delta_{j+1}) = 0$ by $\mathcal{J}(j)$(4).

Finally, for fixed $d$ and any input $x \in \mathbb{F}_2^n$, evaluating $T_d(v_1, \dots, v_d)$ requires $2^d = O(1)$ evaluations of $f$, finding each linear functional vector requires $n \cdot 2^d$ evaluations, and solving the linear systems at each of the $k \le n$ phases takes $\mathrm{poly}(n)$ bit operations over $\mathbb{F}_2$, so computing the leaf $A_k \ni x$ and basis $\Delta_1, \dots, \Delta_k$ takes deterministic $\mathrm{poly}(n)$ time and $\mathrm{poly}(n)$ queries. $\square$

*Proof of Theorem 2(1) ($\mathbb{F}_2$, all $d \ge 4$).*
We first show that for every $d \ge 4$ and every $k \ge 1$,
$$(k - 1) + \sum_{j=0}^{k-1} \binom{j}{d-2}\left(\binom{j}{d-2} + 1\right) \;<\; k^{2d - 3}.$$
For $k = 1$, the left-hand side is $0 < 1$. For $2 \le k \le d - 2$, the sum is $0$ and $k - 1 < k < k^{2d - 3}$. For $k \ge d - 1$, every term with $j \ge d - 2$ satisfies $\binom{j}{d-2} \ge 1$, hence $\binom{j}{d-2} + 1 \le 2 \binom{j}{d-2} \le \frac{2 j^{d-2}}{(d-2)!}$, and therefore
$$\sum_{j=0}^{k-1} \binom{j}{d-2}\left(\binom{j}{d-2} + 1\right) \le \frac{2}{((d-2)!)^2} \sum_{j=0}^{k-1} j^{2d-4} < \frac{2}{((d-2)!)^2} \int_0^k t^{2d-4}\, dt = \frac{2\, k^{2d-3}}{(2d - 3)((d - 2)!)^2}.$$
Since $(2d - 3)((d - 2)!)^2 \ge 5 \cdot 4 = 20$ for all $d \ge 4$, the sum is $< \frac{1}{10} k^{2d - 3}$, while $k - 1 < \frac{1}{2} k^{2d - 3}$ (as $k \ge 3$ and $2d - 3 \ge 5$), so the left-hand side is $< \frac{6}{10} k^{2d - 3} < k^{2d - 3}$. Thus $k := \lfloor n^{\frac{1}{2d-3}} \rfloor$ satisfies the hypothesis of Proposition 4.1 for all $n \ge 1$.

Now define $\gamma_2 := \frac{1}{4}$, $\gamma_3 := \frac{1}{4}$, and $\gamma_d := \gamma_{d-2} \cdot 2^{-1/a_{d-2}}$ for $d \ge 4$. We prove by induction on $d \ge 2$ that every degree-$d$ polynomial $f : \mathbb{F}_2^n \to \mathbb{F}_2$ admits a PDT-induced constant affine partition of dimension at least $\lfloor \gamma_d \cdot n^{1/a_d} \rfloor$:
- *Base $d = 2$:* By Corollary 2.3(2), $\mathcal{K}_2(n, 2) \ge \lfloor (n - 1)/2 \rfloor \ge \lfloor n / 4 \rfloor$ for all $n \ge 1$ (check $n \le 3$: RHS $= 0$; $n \ge 4$: $(n - 1)/2 - n/4 = (n - 2)/4 \ge 1/2$, so $\lfloor(n-1)/2\rfloor \ge \lfloor n/4 \rfloor$).
- *Base $d = 3$:* For any cubic $f : \mathbb{F}_2^n \to \mathbb{F}_2$, inductively pick linearly independent $u_1, \dots, u_m \in \mathbb{F}_2^n$ with $T_3(u_a, u_b, u_c) = 0$ for all $1 \le a < b < c \le m$: step $s$ needs $n > (s - 1) + \binom{s - 1}{2} = \frac{s(s-1)}{2}$ (linear equations in $u_s$!). Setting $m := \lfloor \sqrt{2n} \rfloor$ satisfies $\frac{m(m-1)}{2} < \frac{m^2}{2} \le n$ for all $n \ge 1$. On every parallel coset $a + U$ ($U = \mathrm{span}(u_1, \dots, u_m)$), $\deg(f|_{a+U}) \le 2$, so Corollary 2.3(2) gives a PDT-induced partition of dimension $\ge \lfloor m / 4 \rfloor$. If $n < 16$, $\lfloor \frac{1}{4} n^{1/2} \rfloor = 0$; if $n \ge 16$, $\sqrt{2n} - 1 \ge \sqrt{n}$, so $m \ge \sqrt{n}$ and $\lfloor m / 4 \rfloor \ge \lfloor \frac{1}{4} n^{1/2} \rfloor$.
- *Inductive step $d \ge 4$:* If $\gamma_d \cdot n^{1/a_d} < 1$, the bound is $0$. Otherwise, since $\gamma_d \le 1/4$, we have $n^{1/a_d} \ge 4$, hence $n^{\frac{1}{2d-3}} = (n^{1/a_d})^{a_{d-2}} \ge 4^{a_{d-2}} \ge 4$, so $k := \lfloor n^{\frac{1}{2d-3}} \rfloor \ge \frac{1}{2} n^{\frac{1}{2d-3}}$. Applying Proposition 4.1 followed by the induction hypothesis on each $k$-dimensional coset $x + U$ yields a PDT-induced constant affine partition of dimension at least
  $$\left\lfloor \gamma_{d-2} \cdot k^{\frac{1}{a_{d-2}}} \right\rfloor \;\ge\; \left\lfloor \gamma_{d-2} \cdot \left(\frac{1}{2} n^{\frac{1}{2d-3}}\right)^{\frac{1}{a_{d-2}}} \right\rfloor \;=\; \left\lfloor \gamma_d \cdot n^{\frac{1}{a_d}} \right\rfloor.$$

For the universal constant: when $d = 2m$ is even, $\sum_{r=1}^{m-1} \frac{1}{a_{2r}} = 1 + \frac{1}{5} + \frac{1}{45} + \dots < 1 + \frac{1}{5}\sum_{t=0}^\infty 9^{-t} = 1 + \frac{9}{40} < \frac{3}{2}$, so $\gamma_{2m} > \frac{1}{4} \cdot 2^{-3/2} > \frac{1}{12}$ (as $12^2 = 144 > 128 = (4 \cdot 2^{3/2})^2$). When $d = 2m + 1$ is odd, $\sum_{r=1}^{m-1} \frac{1}{a_{2r+1}} = \frac{1}{2} + \frac{1}{14} + \frac{1}{154} + \dots < \frac{1}{2} + \frac{1}{14}\sum_{t=0}^\infty 11^{-t} < 1$, so $\gamma_{2m+1} > \frac{1}{8} > \frac{1}{12}$. Hence $\mathcal{K}_2(n, d) \ge \lfloor \frac{1}{12} n^{1/a_d} \rfloor$ for all $d \ge 2, n \ge 1$. Pruning any parity query along a root-to-leaf path that lies in the $\mathbb{F}_2$-linear span of earlier queries on that path (whose outcome is forced on every non-empty branch) preserves the exact affine leaf partition and guarantees that every leaf of dimension $k' \ge \lfloor \frac{1}{12} n^{1/a_d} \rfloor$ is reached at depth $n - k' \le n - \lfloor \frac{1}{12} n^{1/a_d} \rfloor$. Moreover, since the base cases $d = 2, 3$ and Proposition 4.1 use only Gaussian elimination over $\mathbb{F}_2$, the algorithmic claim follows directly by recursing $\lfloor d/2 \rfloor = O(1)$ times on the leaf coset $x + U$.

Finally, we verify $a_d < (d-1)!$ and $a_d < 2^{(d-1)/2} \sqrt{(d-1)!}$ for all $d \ge 4$:
- $a_4 = 5 < 6$, $a_5 = 14 < 24$, and for $d \ge 6$, $2d - 3 < (d-1)(d-2)$ (since $(d-1)(d-2) - (2d-3) = d^2 - 5d + 5 > 0$), giving $a_d < (d-1)!$ by induction.
- We prove the stronger inequality $a_d^2 \le \left(\frac{1}{2} - \frac{1}{2d}\right) 2^d (d-1)!$ for all $d \ge 4$: at $d = 4$, $25 \le \frac{3}{8} \cdot 96 = 36$; at $d = 5$, $196 \le \frac{2}{5} \cdot 768 = \frac{1536}{5}$. For $d \ge 6$, multiplying by $\frac{(2d-3)^2}{4(d-1)(d-2)}$ preserves the inequality provided
  $$d(d-3)(2d-3)^2 \;\le\; 4(d-1)^2 (d-2)^2,$$
  which holds for all $d \ge 3$ because $4(d-1)^2(d-2)^2 - d(d-3)(2d-3)^2 = 7d^2 - 21d + 16 = 7d(d-3) + 16 > 0$. Thus $a_d^2 < 2^{d-1}(d-1)!$ for all $d \ge 4$. $\square$

### 4.2 Direct $d \to d - 2$ Linear Decision Tree over $\mathbb{F}_3$ (Proof of Theorem 2(2))

Over $\mathbb{F}_3$, reducing a formal polynomial $P(z_1, \dots, z_k) \in \mathbb{F}_3[z_1, \dots, z_k]$ modulo the ideal $(z_1^3 - z_1, \dots, z_k^3 - z_k)$ replaces each $z_i^3$ by $z_i$, strictly decreasing total degree by $2$. Consequently, any formal monomial $z^\alpha$ of total degree $|\alpha| \le d$ that has $\max_i \alpha_i \ge 3$ reduces to a polynomial of total degree at most $|\alpha| - 2 \le d - 2$. Therefore:

> **Observation ($\mathbb{F}_3$ Degree Reduction).** *If $f \in \mathbb{F}_3[x_1, \dots, x_n]$ has formal degree at most $d$, and $C_\alpha(x; \Delta_1, \dots, \Delta_k) = 0$ for every $\alpha \in \{0, 1, 2\}^k$ with $|\alpha| \in \{d - 1, d\}$, then the reduced function $f|_{x + \mathrm{span}(\Delta_1, \dots, \Delta_k)}$ on $\mathbb{F}_3^k$ has degree at most $d - 2$.*

**Proposition 4.2 (Direct $d \to d - 2$ Linear Decision Tree over $\mathbb{F}_3$).**
*Let $d \ge 4$ and $j \ge 0$. Set $\mathcal{M}_1(j) := \{\beta \in \{0, 1, 2\}^j : |\beta| = d - 2\}$, $\mathcal{M}_2(j) := \{\gamma \in \{0, 1, 2\}^j : |\gamma| = d - 3\}$, $N_1(j) := |\mathcal{M}_1(j)|$, $N_2(j) := |\mathcal{M}_2(j)|$, $m_1(j) := 2 N_2(j) + 1$, $d_j := N_1(j) + m_1(j)$,*
$$D_{\mathrm{need}}^{(3)}(j) := (d_j - 1) + N_1(j)(d_j + 1) + N_2(j)\binom{d_j + 2}{2}, \qquad q_{\mathrm{step}}^{(3)}(j) := N_1(j)\, d_j + N_2(j)\binom{m_1(j) + 1}{2},$$
*and for $k \ge 1$,*
$$N_{\mathbb{F}_3}(k, d) \;:=\; (k - 1) \;+\; D_{\mathrm{need}}^{(3)}(k - 1) \;+\; \sum_{j=0}^{k-2} q_{\mathrm{step}}^{(3)}(j).$$
*If $f \in \mathbb{F}_3[x_1, \dots, x_n]$ has formal degree at most $d$ and $n > N_{\mathbb{F}_3}(k, d)$, then there exists an $\mathbb{F}_3$-linear decision tree partitioning $\mathbb{F}_3^n$ into affine leaves $A = x_0 + W$, each carrying a $k$-dimensional linear subspace $U \subseteq W$ such that $\deg(f|_{x + U}) \le d - 2$ for every $x \in A$.*

*Proof.* Write $f = \sum_{r=0}^d f_r$. We build the $\mathbb{F}_3$-linear decision tree in phases $j = 0, 1, \dots, k$, maintaining **Invariant $\mathcal{I}_3(j)$** at every non-empty node $A_j = x_0 + W_j$:
1. Total queries along the path are at most $Q_3(j) := \sum_{t=0}^{j-1} q_{\mathrm{step}}^{(3)}(t)$, so $\dim(W_j) \ge n - Q_3(j)$.
2. $A_j$ carries linearly independent $\Delta_1, \dots, \Delta_j \in W_j$ (spanning $U_j \subseteq W_j$).
3. For all $x \in A_j$ and all $\alpha \in \{0, 1, 2\}^j$ with $|\alpha| \in \{d - 1, d\}$, $C_\alpha(x; \Delta_1, \dots, \Delta_j) = 0$.
4. For all $\mu \in \{0, 1, 2\}^j$ with $|\mu| = d - 1$ and all $w \in W_j$, $H_{(\mu, 1)}(f_d;\, \Delta_1, \dots, \Delta_j, w) = 0$.

Base case $j = 0$ is vacuous (since $d - 1 \ge 3 > 0$). For phase $j$ ($0 \le j \le k - 1$), choose a complement $W_j'$ with $W_j = U_j \oplus W_j'$; as $j, Q_3(j), D_{\mathrm{need}}^{(3)}(j)$ are non-decreasing in $j$, $\dim(W_j') = \dim(W_j) - j > D_{\mathrm{need}}^{(3)}(j)$.

By **Lemma 2.1**, there exists a $d_j$-dimensional subspace $S_j = \mathrm{span}(e_1, \dots, e_{d_j}) \subseteq W_j'$ on which:
- all $N_1(j)$ homogeneous quadratics $q_\beta(u) := H_{(\beta, 2)}(f_d;\, \Delta_1, \dots, \Delta_j, u)$ ($\beta \in \mathcal{M}_1(j)$), and
- all $N_2(j)$ homogeneous cubics $c_\gamma(u) := H_{(\gamma, 3)}(f_d;\, \Delta_1, \dots, \Delta_j, u)$ ($\gamma \in \mathcal{M}_2(j)$)
vanish formally. We now execute two adaptive query stages:

- **Stage 1:** For all $\beta \in \mathcal{M}_1(j)$ and $1 \le s \le d_j$, query $\ell_{\beta, s}^{(1)}(x) := H_{(\beta, 1, 1)}(f_d;\, \Delta_1, \dots, \Delta_j, e_s, x)$ ($N_1(j)\, d_j$ queries). On each non-empty branch $A_j^{(1)}$, Lemma 2.4(2)–(3) ensures that the $N_1(j)$ linear functionals $u \mapsto C_{(\beta, 1)}(x; \Delta_1, \dots, \Delta_j, u)$ on $S_j$ are independent of $x \in A_j^{(1)}$. Pick an $m_1(j)$-dimensional subspace $K_1 = \mathrm{span}(v_1, \dots, v_{m_1(j)}) \subseteq S_j$ inside their common kernel (possible since $d_j - N_1(j) = m_1(j) = 2 N_2(j) + 1$).

- **Stage 2:** For all $\gamma \in \mathcal{M}_2(j)$ and all $\nu \in \mathbb{Z}_{\ge 0}^{m_1(j)}$ with $|\nu| = 2$, query $\ell_{\gamma, \nu}^{(2)}(x) := H_{(\gamma, \nu, 1)}(f_d;\, \Delta_1, \dots, \Delta_j, v_1, \dots, v_{m_1(j)}, x)$ ($N_2(j)\binom{m_1(j)+1}{2}$ queries). On each non-empty branch $A_{j+1} = x_1 + W_{j+1}$, Lemma 2.4(2)–(3) ensures that the $N_2(j)$ homogeneous quadratic polynomials $Q_\gamma(u) := C_{(\gamma, 2)}(x; \Delta_1, \dots, \Delta_j, u)$ on $K_1$ are independent of $x \in A_{j+1}$. Since $\dim(K_1) = 2 N_2(j) + 1 > 2 N_2(j)$ and $Q_\gamma(0) = 0$, Chevalley–Warning yields a nonzero vector $\Delta_{j+1} \in K_1 \setminus \{0\} \subseteq S_j \subseteq W_j'$ with $Q_\gamma(\Delta_{j+1}) = 0$ for all $\gamma \in \mathcal{M}_2(j)$.

**Verification of $\mathcal{I}_3(j + 1)$ on $A_{j+1}$:**
The crucial characteristic-$3$ cancellation appears in checking $\Delta_r \in W_{j+1}$ ($1 \le r \le j$):
- *Stage 1 queries at $x = \Delta_r$:* By Lemma 2.4(4), $\ell_{\beta, s}^{(1)}(\Delta_r) = (\beta_r + 1)\, H_{(\beta + e_r, 1)}(f_d; \Delta_1, \dots, \Delta_j, e_s)$.
  - If $\beta_r = 2$: then $\beta_r + 1 = 3 \equiv 0 \pmod{3}$, so $\ell_{\beta, s}^{(1)}(\Delta_r) = 0$ identically!
  - If $\beta_r \in \{0, 1\}$: then $\mu := \beta + e_r \in \{0, 1, 2\}^j$ with $|\mu| = d - 1$, and since $e_s \in W_j$, $\mathcal{I}_3(j)$(4) gives $H_{(\mu, 1)}(f_d; \Delta_1, \dots, \Delta_j, e_s) = 0$.
- *Stage 2 queries at $x = \Delta_r$:* By Lemma 2.4(4), $\ell_{\gamma, \nu}^{(2)}(\Delta_r) = (\gamma_r + 1)\, H_{(\gamma + e_r, \nu)}(f_d; \Delta_1, \dots, \Delta_j, v_1, \dots, v_{m_1(j)})$.
  - If $\gamma_r = 2$: then $\gamma_r + 1 = 3 \equiv 0 \pmod{3}$, so $\ell_{\gamma, \nu}^{(2)}(\Delta_r) = 0$ identically!
  - If $\gamma_r \in \{0, 1\}$: then $\beta := \gamma + e_r \in \mathcal{M}_1(j)$, so $H_{(\beta, \nu)} = [\lambda^\nu]\, q_\beta(\sum \lambda_a v_a) = 0$ because $q_\beta$ vanishes formally on $S_j \supseteq K_1$.
- *Stage 1 and Stage 2 queries at $x = \Delta_{j+1} \in S_j$:* Both vanish by Lemma 2.4(5) because $q_\beta$ and $c_\gamma$ vanish formally on $S_j$.
- *Conditions (4) and (3):* For $\mu = (\mu', r) \in \{0, 1, 2\}^{j+1}$ with $|\mu| = d - 1$ and $w \in W_{j+1}$, $r = 0$ follows from $\mathcal{I}_3(j)$(4), $r = 1$ from Stage 1 via Lemma 2.4(3), and $r = 2$ from Stage 2 via Lemma 2.4(3). Similarly, for $\alpha = (\alpha', r) \in \{0, 1, 2\}^{j+1}$ with $|\alpha| = d - 1$, $r = 0, 1, 2$ vanish by $\mathcal{I}_3(j)$(3), Stage 1 ($K_1$), and Stage 2 ($Q_\gamma(\Delta_{j+1}) = 0$). For $\alpha = (\alpha', r) \in \{0, 1, 2\}^{j+1}$ with $|\alpha| = d$, $r = 0$ vanishes by $\mathcal{I}_3(j)$(3), $r = 1$ vanishes by $\mathcal{I}_3(j)$(4) (since $|\alpha'| = d - 1$, $\alpha' \in \{0, 1, 2\}^j$, and $\Delta_{j+1} \in W_j$), and $r = 2$ vanishes because $\alpha' \in \mathcal{M}_1(j)$ and $q_{\alpha'}(\Delta_{j+1}) = 0$.

At $j = k$, the Observation above yields $\deg(f|_{x + U_k}) \le d - 2$ for every $x \in A_k$. $\square$

*Proof of Theorem 2(2) ($\mathbb{F}_3$, all $d \ge 4$).*
First, for all integers $j \ge 1$ and $r \ge 1$, every factor in $\binom{j + r - 1}{r} = \prod_{t=1}^r \frac{j + t - 1}{t}$ satisfies $j + t - 1 \le t j$ (since $t j - (j + t - 1) = (t - 1)(j - 1) \ge 0$), hence $\binom{j + r - 1}{r} \le j^r$. Therefore, for all $d \ge 4$ and $j \ge 1$:
- $N_1(j) \le \binom{j + d - 3}{d - 2} \le j^{d - 2}$ and $N_2(j) \le \binom{j + d - 4}{d - 3} \le j^{d - 3}$;
- $m_1(j) = 2 N_2(j) + 1 \le 3 j^{d - 3}$ and $d_j = N_1(j) + 2 N_2(j) + 1 \le 4 j^{d - 2}$;
- $\binom{d_j + 2}{2} \le \frac{(4 j^{d-2} + 2)(4 j^{d-2} + 1)}{2} \le \frac{6 \cdot 5}{2} j^{2d - 4} = 15 j^{2d - 4}$, so
  $$D_{\mathrm{need}}^{(3)}(j) \le 4 j^{d-2} + 5 j^{2d-4} + 15 j^{3d-7} \le 24 j^{3d - 7};$$
- $\binom{m_1(j) + 1}{2} \le \frac{4 \cdot 3}{2} j^{2d - 6} = 6 j^{2d - 6}$, and since $2d - 4 \le 3d - 8$ for all $d \ge 4$,
  $$q_{\mathrm{step}}^{(3)}(j) \le 4 j^{2d - 4} + 6 j^{3d - 9} \le 10 j^{3d - 8}.$$
Also $N_1(0) = N_2(0) = 0$ (since $d - 3 \ge 1$), so $q_{\mathrm{step}}^{(3)}(0) = 0$ and $D_{\mathrm{need}}^{(3)}(0) = 0$. For $k = 1$, $N_{\mathbb{F}_3}(1, d) = 0 < (2 \cdot 1)^{3d - 7}$. For $k \ge 2$, using $\sum_{j=1}^{k-2} j^{3d - 8} < \int_0^{k-1} t^{3d - 8}\, dt = \frac{(k-1)^{3d-7}}{3d-7} \le \frac{1}{5}(k - 1)^{3d - 7}$, we obtain:
$$N_{\mathbb{F}_3}(k, d) \;\le\; (k - 1) + 24(k - 1)^{3d - 7} + 2(k - 1)^{3d - 7} \;\le\; 27(k - 1)^{3d - 7} \;<\; 27\, k^{3d - 7} \;<\; (2k)^{3d - 7},$$
where the last inequality holds because $2^{3d - 7} \ge 2^5 = 32 > 27$ for all $d \ge 4$. Thus $k := \lfloor \frac{1}{2} n^{\frac{1}{3d-7}} \rfloor$ satisfies $n > N_{\mathbb{F}_3}(k, d)$ whenever $n \ge 2^{3d - 7}$.

Define $\delta_2 := \frac{1}{6}$, $\delta_3 := \frac{1}{24}$, and $\delta_d := \delta_{d-2} \cdot 4^{-1/b_{d-2}}$ for $d \ge 4$. We prove $\mathcal{K}_3(n, d) \ge \lfloor \delta_d \cdot n^{1/b_d} \rfloor$ by induction on $d \ge 2$:
- *Base $d = 2$:* By Corollary 2.3(1), $\mathcal{K}_3(n, 2) \ge \max(0, \lfloor (n - 3)/2 \rfloor) \ge \lfloor n / 6 \rfloor$ for all $n \ge 1$: for $1 \le n \le 5$, $\lfloor n / 6 \rfloor = 0$; for $n \ge 6$, writing $n = 6 q + r$ with $q \ge 1$ and $0 \le r \le 5$ gives $\lfloor (n - 3)/2 \rfloor = 3 q - 2 + \lfloor (r + 1)/2 \rfloor \ge 3 q - 2 \ge q = \lfloor n / 6 \rfloor$ (equivalently, $(n - 3)/2 - n/6 = (2n - 9)/6$, which is $\ge 1/2$ for $n \ge 6$ and yields the exact integer comparison at $n = 6$: $\lfloor 3/2 \rfloor = 1 = \lfloor 6/6 \rfloor$).
- *Base $d = 3$:* For any cubic $f \in \mathbb{F}_3[x_1, \dots, x_n]$ and $m \ge 1$, $(m - 1) + \binom{m + 2}{2} = \frac{m^2 + 5m}{2} < 4 m^2 = (2m)^2$. By Lemma 2.1, setting $m := \lfloor \frac{1}{2} n^{1/2} \rfloor$ yields an $m$-dimensional subspace $U$ on which $f_3$ vanishes formally, so on every parallel coset $a + U$, $\deg(f|_{a+U}) \le 2$, giving $\mathcal{K}_3(n, 3) \ge \lfloor m / 6 \rfloor$. If $n^{1/2} < 24$, $\lfloor \frac{1}{24} n^{1/2} \rfloor = 0$; if $n^{1/2} \ge 24$, $m \ge \frac{1}{2} n^{1/2} - 1 \ge \frac{1}{4} n^{1/2}$, so $\lfloor m / 6 \rfloor \ge \lfloor \frac{1}{24} n^{1/2} \rfloor$.
- *Inductive step $d \ge 4$:* If $\delta_d \cdot n^{1/b_d} < 1$, the bound is $0$. Otherwise, $n^{1/b_d} \ge 1/\delta_d \ge 6$, so $n^{\frac{1}{3d-7}} = (n^{1/b_d})^{b_{d-2}} \ge 6^{b_{d-2}} \ge 6 > 4$, hence $k := \lfloor \frac{1}{2} n^{\frac{1}{3d-7}} \rfloor \ge \frac{1}{4} n^{\frac{1}{3d-7}} \ge 1$ and $(2k)^{3d-7} \le n$. Proposition 4.2 and the induction hypothesis give
  $$\mathcal{K}_3(n, d) \;\ge\; \left\lfloor \delta_{d-2} \cdot k^{\frac{1}{b_{d-2}}} \right\rfloor \;\ge\; \left\lfloor \delta_{d-2} \cdot \left(\frac{1}{4} n^{\frac{1}{3d-7}}\right)^{\frac{1}{b_{d-2}}} \right\rfloor \;=\; \left\lfloor \delta_d \cdot n^{\frac{1}{b_d}} \right\rfloor.$$

For the universal constant: when $d = 2m$ is even, $\sum_{r=1}^{m-1} \frac{1}{b_{2r}} = 1 + \frac{1}{5} + \frac{1}{55} + \dots < 1 + \frac{1}{5}\sum_{t=0}^\infty 11^{-t} = 1 + \frac{11}{50} < \frac{3}{2}$, so $\delta_{2m} > \frac{1}{6} \cdot 4^{-3/2} = \frac{1}{48} > \frac{1}{96}$. When $d = 2m + 1$ is odd, $\sum_{r=1}^{m-1} \frac{1}{b_{2r+1}} = \frac{1}{2} + \frac{1}{16} + \frac{1}{224} + \dots < \frac{1}{2} + \frac{1}{16}\sum_{t=0}^\infty 14^{-t} < 1$, so $\delta_{2m+1} > \frac{1}{24} \cdot 4^{-1} = \frac{1}{96}$. Thus $\mathcal{K}_3(n, d) \ge \lfloor \frac{1}{96} n^{1/b_d} \rfloor$ for all $d \ge 2, n \ge 1$.

Finally, $b_4 = 5 < 6$, $b_5 = 16 < 24$, and for $d \ge 6$, $(d-1)(d-2) - (3d-7) = (d - 3)^2 > 0$, giving $b_d < (d - 1)!$ for all $d \ge 4$. For the quadratic-root-factorial bound, $b_4^2 / (3^4 \cdot 3!) = \frac{25}{486} < \frac{1}{16}$ and $b_5^2 / (3^5 \cdot 4!) = \frac{256}{5832} < \frac{1}{16}$; for all $d \ge 6$,
$$\frac{b_d^2 / (3^d (d-1)!)}{b_{d-2}^2 / (3^{d-2} (d-3)!)} \;=\; \frac{(3d - 7)^2}{9(d-1)(d-2)} \;=\; 1 - \frac{15 d - 31}{9(d-1)(d-2)} \;<\; 1,$$
so by induction $b_d^2 < \frac{1}{16} \cdot 3^d (d-1)!$, i.e. $b_d < \frac{1}{4} \cdot 3^{d/2} \sqrt{(d-1)!}$ for every $d \ge 4$. $\square$

---

## 5. Proof of Theorem 3: Exact Values and Exact $q$-Dependence at $d = 2$

We establish all four exact formulas of Theorem 3 completely from first principles.

### 5.1 Binary Field $q = 2$: $k_2(n, 2) = \lfloor n / 2 \rfloor$ and $\mathcal{K}_2(n, 2) = \lfloor (n - 1) / 2 \rfloor$

*Lower bounds:* Corollary 2.3(2) already gives $\mathcal{K}_2(n, 2) \ge \lfloor (n - 1)/2 \rfloor$ for all $n \ge 1$, which also gives $k_2(2m + 1, 2) \ge \mathcal{K}_2(2m + 1, 2) \ge m = \lfloor (2m + 1)/2 \rfloor$. It remains to prove $k_2(2m, 2) \ge m$ for all $m \ge 1$.

Let $Q : \mathbb{F}_2^{2m} \to \mathbb{F}_2$ have degree at most $2$, with alternating bilinear polarization $B(u, v) = Q(u + v) + Q(u) + Q(v) + Q(0)$. Recall that any non-degenerate alternating bilinear form on an $\mathbb{F}_2$-vector space $W$ forces $\dim(W)$ to be even: pick any $w_1 \in W \setminus \{0\}$; by non-degeneracy there exists $w_2 \in W$ with $B(w_1, w_2) = 1$, whence $w_2 \notin \mathrm{span}(w_1)$ (as $B(w_1, w_1) = 0$) and $W = \mathrm{span}(w_1, w_2) \oplus \mathrm{span}(w_1, w_2)^\perp$ with $B$ non-degenerate on the complement; induction on $\dim(W)$ yields $\dim(W)$ even.

Decompose $\mathbb{F}_2^{2m} = \ker(B) \oplus W$, where $r := \dim(\ker(B))$ and $\dim(W) = 2m - r = 2t$ is even (hence $r$ is even), with $B|_W$ non-degenerate.
- If $t = 0$: then $B \equiv 0$, so $Q$ is affine on $\mathbb{F}_2^{2m}$ and constant on a $(2m - 1)$-flat; since $2m - 1 \ge m$ for $m \ge 1$, we are done.
- If $t \ge 1$: by the inductive isotropic construction in Corollary 2.3(2) applied to $B|_W$ on $W$ (dim $2t$), there exists a $t$-dimensional subspace $U_W \subseteq W$ with $B|_{U_W} \equiv 0$. Since $B|_W$ is non-degenerate and $\dim(U_W) = t$, the linear map $a \mapsto B(a, \cdot)|_{U_W}$ from $W$ to $U_W^*$ has kernel $U_W^\perp \cap W = U_W$ (dim $t$), so its image has dimension $2t - t = t = \dim(U_W^*)$, i.e. it is surjective. Because $u \mapsto Q(u) + Q(0)$ is linear on $U_W$ (as $B|_{U_W} \equiv 0$), there exists $a \in W$ such that $B(a, u) = Q(u) + Q(0)$ for all $u \in U_W$. Then for every $u \in U_W$, $Q(a + u) = Q(a) + Q(u) + Q(0) + B(a, u) = Q(a)$, so $Q|_{a + U_W} \equiv Q(a)$.
  - If $r = 0$, then $t = m$ and $a + U_W$ is a constant $m$-flat.
  - If $r \ge 2$ (even), the restriction $v \mapsto Q(v) + Q(0)$ is linear on $\ker(B)$, so $K_0 := \{v \in \ker(B) : Q(v) = Q(0)\}$ is a subspace of dimension at least $r - 1$. For every $u \in U_W$ and $v \in K_0$, $Q(a + u + v) = Q(a + u) + Q(v) + Q(0) + B(a + u, v) = Q(a)$ (since $v \in \ker(B)$). Thus $Q$ is constant on $a + (U_W \oplus K_0)$, whose dimension is $t + \dim(K_0) \ge (m - r/2) + (r - 1) = m + r/2 - 1 \ge m$.

*Matching upper bounds for $q = 2$:*
- *Even $n = 2m$ ($m \ge 1$):* Let $Q_{2m}(x) := \sum_{i=1}^m x_{2i-1} x_{2i}$. Its polarization $B(u, v) = \sum_{i=1}^m (u_{2i-1} v_{2i} + u_{2i} v_{2i-1})$ is non-degenerate. On any constant flat $a + V$ of $Q_{2m}$, $B|_V \equiv 0$, so $V \subseteq V^\perp$, giving $\dim(V) \le m$; thus $k_2(2m, 2) \le m$. Moreover, letting $N_c(m) := |Q_{2m}^{-1}(c)|$, adding one pair $(x_{2m-1}, x_{2m})$ satisfies $N_0(m) - N_1(m) = 2(N_0(m - 1) - N_1(m - 1))$ with $N_0(0) - N_1(0) = 1$, hence $N_0(m) - N_1(m) = 2^m$ and $N_1(m) = 2^{2m-1} - 2^{m-1} = 2^{m-1}(2^m - 1)$. Since $2^m \nmid N_1(m)$, $Q_{2m}^{-1}(1)$ cannot be partitioned into $m$-flats, proving $\mathcal{K}_2(2m, 2) \le m - 1$.
- *Odd $n = 2m + 1$ ($m \ge 0$):* Let $Q(x) := \sum_{i=1}^m x_{2i-1} x_{2i} + x_{2m+1}$. If $Q$ is constant on $a + V$, let $\pi : \mathbb{F}_2^{2m+1} \to \mathbb{F}_2^{2m}$ drop $x_{2m+1}$. Then $B(\pi(u), \pi(v)) = 0$ for all $u, v \in V$, so $\dim(\pi(V)) \le m$. Also $e_{2m+1} \notin V$ (otherwise $Q(a + e_{2m+1}) = Q(a) + 1 \neq Q(a)$), so $\pi|_V$ is injective and $\dim(V) = \dim(\pi(V)) \le m$. Thus $\mathcal{K}_2(2m + 1, 2) \le k_2(2m + 1, 2) \le m$.

### 5.2 All Prime Powers $q \ge 3$: $k_q(n, 2) = \max(0, \lfloor (n - 2)/2 \rfloor)$ and $\mathcal{K}_q(n, 2) = \max(0, \lfloor (n - 3)/2 \rfloor)$

*Lower bounds:* Corollary 2.3(1) already proves $\mathcal{K}_q(n, 2) \ge \max(0, \lfloor (n - 3)/2 \rfloor)$ for all $n \ge 1$, which immediately gives $k_q(2m + 1, 2) \ge \mathcal{K}_q(2m + 1, 2) \ge m - 1$ for all $m \ge 1$. For even $n = 2m$ ($m \ge 2$), let $Q = Q_2 + L + c$ on $\mathbb{F}_q^{2m}$ ($\deg Q_2 = 2$, $\deg L \le 1$). Restrict $Q$ to the linear subspace $H := \ker(L)$, which has dimension $\dim(H) \ge 2m - 1$. Since $(m - 2) + \binom{(m - 1) + 2 - 1}{1} = 2m - 2 < 2m - 1 \le \dim(H)$, **Lemma 2.1** applied to $Q_2|_H$ yields an $(m - 1)$-dimensional linear subspace $V \subseteq H$ on which $Q_2|_V \equiv 0$, and hence $Q|_V \equiv c$ is constant! Thus $k_q(2m, 2) \ge m - 1$ for all $m \ge 2$ (and $\ge 0$ for $m = 1$).

*Anisotropic binary form and Witt index Lemma (valid for ALL $q \ge 3$, both odd and even):*
First, we construct a homogeneous degree-$2$ polynomial $\alpha(u, v) \in \mathbb{F}_q[u, v]$ with $\alpha(u, v) = 0 \iff u = v = 0$:
- If $q$ is odd: the squaring map on $\mathbb{F}_q^\times$ has kernel $\{\pm 1\}$ of size $2$, so $|(\mathbb{F}_q^\times)^2| = (q - 1)/2 < q - 1$. Pick $\varepsilon \in \mathbb{F}_q^\times \setminus (\mathbb{F}_q^\times)^2$ and set $\alpha(u, v) := u^2 - \varepsilon v^2$. If $\alpha(u, v) = 0$ and $v \neq 0$, then $(u/v)^2 = \varepsilon$, contradiction; hence $u = v = 0$.
- If $q = 2^t$ ($t \ge 2$): the $\mathbb{F}_2$-linear Artin–Schreier map $\wp : \mathbb{F}_q \to \mathbb{F}_q$, $\wp(x) = x^2 + x$, has kernel $\{0, 1\}$ of size $2$, so $|\mathrm{im}(\wp)| = q / 2 < q$. Pick $\varepsilon \in \mathbb{F}_q \setminus \mathrm{im}(\wp)$ (note $\varepsilon \neq 0$) and set $\alpha(u, v) := u^2 + u v + \varepsilon v^2$. If $\alpha(u, v) = 0$ and $v \neq 0$, then $(u/v)^2 + (u/v) = \varepsilon \in \mathrm{im}(\wp)$, contradiction; hence $u = v = 0$.

For every $m \ge 1$, define the elliptic quadratic form on $\mathbb{F}_q^{2m}$:
$$E_{2m}(x_1, \dots, x_{2m}) \;:=\; \sum_{i=1}^{m-1} x_{2i-1} x_{2i} \;+\; \alpha(x_{2m-1}, x_{2m}),$$
with bilinear polarization $B_{2m}(u, v) := E_{2m}(u + v) - E_{2m}(u) - E_{2m}(v)$.

**Claim 5.1 (Witt Index of $E_{2m}$).** *For every prime power $q \ge 3$ and every $m \ge 1$, every linear subspace $W \subseteq \mathbb{F}_q^{2m}$ on which $E_{2m}|_W \equiv 0$ satisfies $\dim(W) \le m - 1$.*

*Proof by induction on $m \ge 1$.* For $m = 1$, $E_2 = \alpha$ vanishes only at $(0, 0)$, so $\dim(W) = 0$. For $m \ge 2$, suppose for contradiction that $E_{2m}|_W \equiv 0$ with $\dim(W) = m$. Let $W' := W \cap \{x_1 = 0\}$, so $\dim(W') \ge m - 1$. Notice that $B_{2m}(e_2, w) = w_1$ for all $w \in \mathbb{F}_q^{2m}$.
- *Case 1: $e_2 \in W'$.* Since $B_{2m}|_W \equiv 0$ and $e_2 \in W$, every $w \in W$ satisfies $w_1 = B_{2m}(e_2, w) = 0$. Thus $W \subseteq \{x_1 = 0\}$. Under the projection $\pi_{3..2m} : \{x_1 = 0\} \to \mathbb{F}_q^{2m-2}$ onto $(x_3, \dots, x_{2m})$, $\ker(\pi_{3..2m}) = \mathrm{span}(e_2) \subseteq W$, so $\pi_{3..2m}(W)$ has dimension $m - 1$ and satisfies $E_{2m-2}|_{\pi_{3..2m}(W)} \equiv 0$, contradicting the induction hypothesis for $m - 1$.
- *Case 2: $e_2 \notin W'$.* Then $\ker(\pi_{3..2m}) \cap W' = \mathrm{span}(e_2) \cap W' = \{0\}$, so $\pi_{3..2m}(W')$ has dimension $\dim(W') \ge m - 1$ and satisfies $E_{2m-2}|_{\pi_{3..2m}(W')} \equiv 0$, again contradicting the induction hypothesis for $m - 1$. $\square$

*Matching upper bounds for all $q \ge 3$:*
Note that for any quadratic polynomial $Q(x) = Q_2(x) + L(x) + c$ over $\mathbb{F}_q$ with $q \ge 3$, if $Q$ is constant on an affine subspace $u + V$, then for every $v \in V$ the univariate polynomial $t \mapsto Q(u + t v) = Q(u) + t(B_{Q_2}(u, v) + L(v)) + t^2 Q_2(v)$ is constant on all $q \ge 3$ elements of $\mathbb{F}_q$; since a polynomial of degree at most $2$ with $q \ge 3$ roots vanishes identically, we must have $Q_2(v) = 0$ and $B_{Q_2}(u, v) + L(v) = 0$ for all $v \in V$.
- *Even $n = 2m$ ($m \ge 1$):* Take $Q = E_{2m}$. On any constant flat $u + V$, $E_{2m}|_V \equiv 0$, so Claim 5.1 gives $\dim(V) \le m - 1$; hence $k_q(2m, 2) \le m - 1$ (and for $m = 1$, $k_q(2, 2) = \mathcal{K}_q(2, 2) = 0$). Now suppose $m \ge 2$ and $u + V \subseteq E_{2m}^{-1}(0)$ is an $(m - 1)$-flat. Then $E_{2m}(u) = 0$, $B_{2m}(u, v) = 0$, and $E_{2m}(v) = 0$ for all $v \in V$, so $E_{2m}(s u + t v) = s^2 E_{2m}(u) + s t B_{2m}(u, v) + t^2 E_{2m}(v) = 0$ for all $s, t \in \mathbb{F}_q$ and $v \in V$. Thus $E_{2m}$ vanishes on $\mathrm{span}(u, V)$. By Claim 5.1, $\dim(\mathrm{span}(u, V)) \le m - 1 = \dim(V)$, forcing $u \in V$, i.e. $0 \in u + V$. Consequently, **every** $(m - 1)$-flat inside $E_{2m}^{-1}(0)$ contains the origin $0$, so at most one $(m - 1)$-flat can appear in a disjoint partition of $E_{2m}^{-1}(0)$. However, $|E_{2m}^{-1}(0)| > q^{m-1}$: setting $x_1 = x_3 = \dots = x_{2m-3} = x_{2m-1} = x_{2m} = 0$ gives $q^{m-1}$ zeros with $x_1 = 0$, while setting $x_1 = 1$, $x_2 = -\alpha(1, 0)$, $x_3 = \dots = x_{2m-2} = 0$, $x_{2m-1} = 1$, $x_{2m} = 0$ gives an additional zero with $x_1 = 1 \neq 0$. Thus $E_{2m}^{-1}(0)$ cannot be partitioned into $(m - 1)$-flats, proving $\mathcal{K}_q(2m, 2) \le m - 2$.
- *Odd $n = 2m + 1$ ($m \ge 1$):* Take $Q(x) := E_{2m}(x_1, \dots, x_{2m}) + x_{2m+1}$. Let $\pi : \mathbb{F}_q^{2m+1} \to \mathbb{F}_q^{2m}$ drop $x_{2m+1}$. If $Q|_{u + V}$ is constant, then $E_{2m}(\pi(v)) = 0$ for all $v \in V$, so Claim 5.1 yields $\dim(\pi(V)) \le m - 1$. Moreover, $e_{2m+1} \notin V$ (otherwise $Q(u + t e_{2m+1}) = Q(u) + t$ is non-constant in $t$), so $\pi|_V$ is injective and $\dim(V) = \dim(\pi(V)) \le m - 1$. Thus $\mathcal{K}_q(2m + 1, 2) \le k_q(2m + 1, 2) \le m - 1$. (For $n = 1$, trivially $k_q(1, 2) = \mathcal{K}_q(1, 2) = 0$ via $x_1$.)

This completes the proof of Theorem 3. $\square$

---

## 6. Verification Summary

All algebraic identities, exact threshold polynomials, exponent inequalities, and concrete finite-field executions of the algorithms in Theorems 1, 2, and 3 are independently checked with exact integer/rational/finite-field arithmetic (zero floating-point operations) in `verify.py`:
1. Exact verification of the combinatorial identities in Lemma 2.1 and Corollary 2.2, and the exact degree-$5$ polynomial expansion of $N_4(k)$ and floor bounds for Theorem 1(1)–(2).
2. Full end-to-end execution of the $\mathbb{F}_2$ direct $d \to d - 2$ PDT algorithm (Proposition 4.1) on dense random polynomials for $d = 4$ and $d = 5$ (plus Dickson/quadratic completion to constant flats for $d = 4$), and exact verification of all threshold and asymptotic inequalities for Theorem 2(1).
3. Full end-to-end execution of the $\mathbb{F}_3$ direct $d \to d - 2$ two-stage linear decision tree algorithm (Proposition 4.2) on random degree-$4$ polynomials over $\mathbb{F}_3$, and exact verification of all threshold and asymptotic inequalities for Theorem 2(2).
4. Exact verification of all characteristic-free shift, substitution, and annihilation identities of Lemma 2.4 and Proposition 3.1 across $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$ (characteristic $2$, non-prime), and $\mathbb{F}_5$.
5. Exhaustive finite-field verification of the exact $d = 2$ witnesses and Witt-index / origin-forcing obstructions of Theorem 3 across $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5$.
