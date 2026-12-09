# Unconditional Read-$k$ and Rank-$k$ Determinantal Lower Bounds for Elementary Symmetric Polynomials

**Label:** Written proof, internally audited (mechanically verified by exact arithmetic in `verify.py` and independent `notes/check-65-verify.py`; blind Pro adversarial audit PASS by `audit-105`; Gate 3 novelty check PASS; not externally peer-reviewed).

## 1. Exact Problem Statement and Main Results

### 1.1 Primary Source (Verbatim)

From N. R. Aravind and Pushkar S. Joglekar, *"On the expressive power of read-once determinants"*, FCT 2015 (LNCS 9210, pp. 95–105) / `arXiv:1508.06511v1` (`fct-finaljunenew.tex`, Section 1, lines 97–101; Section 3.1, Remark 13; Section 5, lines 615–622):

> **Definition 1 (lines 97–101).** We say that a matrix $M_{m \times m}$ is a *read-$k$ matrix* over $X \cup \mathbb{F}$ if the entries of $M$ are from $X \cup \mathbb{F}$ and for every $x \in X$, there are at most $k$ pairs of indices $(i,j)$ such that $M_{i,j} = x$. We say that a polynomial $f \in \mathbb{F}[X]$ is *read-$k$ projection of $\mathrm{Det}_m$* if there exists a read-$k$ matrix $M_{m \times m}$ over $X$ such that $f = \det(M)$.

> **Open Question (Section 5, lines 615–616).** For the elementary symmetric polynomial of degree $d$ on $n$ variables, Shpilka and Wigderson gave an $O(n d^3 \log d)$ arithmetic formula \cite{SW01}. Using universality of determinant, we get an $O(n d^3 \log d)$ upper bound on $dc(S_n^d)$, in fact for non constant $d$ this is the best known upper bound on $dc(S_n^d)$ as noted in \cite{J09}. Answering the following question in either direction is interesting: Is $S_n^d$ expressible as read-$k$ determinant for $k>1$? If the answer is NO, it is a nontrivial non-expressibility result and if the answer is YES, for say $k=O(n^2)$, it gives an $O(n^3)$ upper bound on $dc(S_n^d)$, which is asymptotically better than $O(n d^3 \log d)$ for $d=\frac{n}{2}$.

> **Remark 13 (Section 3.1, lines 508–510).** We speculate that it should be possible to prove $S_6^2 \notin \mathrm{ROD}$ over any field using similar technique as in the proof of Theorem 12 and that would immediately give us (slightly weaker) non-expressibility results for the general elementary symmetric polynomials and the permanent polynomial as compared to the Theorems 14, 3. But we haven't worked out the details in the current work.

Let $X = \{x_1, \dots, x_n\}$ and let $S_n^d(x_1, \dots, x_n) = \sum_{I \subseteq [n],\, |I| = d} \prod_{i \in I} x_i$ denote the elementary symmetric polynomial of degree $d$ ($0 \le d \le n$, with $S_n^0 = 1$ and $S_n^d = 0$ for $d < 0$ or $d > n$).

We work in the strictly more general **rank-$k$ determinantal representation** model (also introduced in `arXiv:1508.06511v1` §5 for $k = 1$ and studied in Ikenmeyer–Landsberg `arXiv:1610.00159`):

**Definition 1.1 (Rank-$k$ determinantal representation).** Let $R$ be a commutative ring with $1$ (in particular, a field $\mathbb{F}$, or $R = \mathbb{Z}$) and $k \ge 1$. A polynomial $f \in R[x_1, \dots, x_n]$ admits a *rank-$k$ determinantal representation* over $R$ if there exist an integer $m \ge 1$ and matrices $M_0, E_1, \dots, E_n \in R^{m \times m}$ such that
$$f(x_1, \dots, x_n) = \det\!\left(M_0 + \sum_{i=1}^n x_i E_i\right)$$
in $R[x_1, \dots, x_n]$, and for every $i \in [n]$, every $(k+1) \times (k+1)$ minor of $E_i$ vanishes in $R$ (when $R = \mathbb{F}$ is a field, equivalently $\operatorname{rank}_{\mathbb{F}}(E_i) \le k$).

Clearly, every read-$k$ matrix $M_{m \times m}$ over $X \cup R$ has $M(x) = M_0 + \sum_{i=1}^n x_i E_i$ where each $E_i$ has at most $k$ nonzero entries (hence at most $k$ nonzero rows, so all $(k+1) \times (k+1)$ minors vanish). Therefore, every lower bound on rank-$k$ determinantal representations immediately implies the same lower bound on read-$k$ determinantal representations of **any** dimension $m$.

### 1.2 Context and Related Work

Over $\mathbb{R}$ and finite fields in which $-3$ is a quadratic non-residue, Aravind and Joglekar (`AJ15`, `arXiv:1508.06511v1` / FCT 2015, Theorem 14) proved that $S_n^d$ is not expressible as a read-once determinant for $2 \le d \le n - 2$, leaving $\mathbb{C}$ (Remark 13) and all $k \ge 2$ (§5) open. Ikenmeyer and Landsberg (`IL16`, `arXiv:1610.00159` / *Chicago J. Theor. Comput. Sci.* 2017) proved that neither $\operatorname{Perm}_m$ nor $\operatorname{Det}_m$ ($m \ge 3$) admits a regular rank-$1$ determinantal representation over $\mathbb{C}$, without addressing $S_n^d$ or $k \ge 2$. Hrubeš and Joglekar (`ECCC TR24-125` / `LIPIcs.STACS.2025.53`) proved $k = \Omega(\sqrt{n}/\log n)$ for read-$k$ determinantal representations of $\operatorname{Perm}_n$ (in $\operatorname{char}(\mathbb{F}) \ne 2$) and an explicit $n$-variate multilinear polynomial $U_n$ via a Nechiporuk/Kalorkoti-style restriction argument; that method cannot apply directly to $S_n^d$, because fixing variables outside any subset $Z$ of $r$ variables yields only symmetric polynomials in $Z$ (a vector space of dimension $r + 1$ rather than $2^r$). Recent work (`arXiv:2612.09083v1`, *"The permanent as a sum of read-once determinants"*) proves exponential lower bounds on *sums* of read-once determinants computing $\operatorname{Perm}_m$, while leaving read-$k$ and rank-$k$ representations of $S_n^d$ open.

On the upper-bound side, the literal $k = O(n^2)$ / $dc(S_n^d) \ll O(n d^3 \log d)$ motivation in `AJ15` §5 is already met by an elementary folklore construction (Valiant's determinant reduction applied to the pruned layered DP algebraic branching program): $S_n^d$ admits a read-$\min(d, n - d + 1)$ integer matrix of dimension at most $(d + 1)(n - d + 1) - 1$ over $\mathbb{Z}$ (hence over every field), and $S_n^2$ admits an exact read-$2$ integer matrix of dimension $n + 1$ (even $n$) or $n + 2$ (odd $n$) via a unimodular tournament matrix (both proved self-containedly in Section 5). The genuinely open question is therefore the **asymptotic minimum read count** $k_{\min}(S_n^d)$ over $\mathbb{F}$ (and $\mathbb{Z}$): does $S_n^d$ admit a constant-$k$ (or $o(\min(d, n-d))$) read-$k$ or rank-$k$ determinantal representation as $\min(d, n-d) \to \infty$, or must $k_{\min}(S_n^d) \to \infty$?

### 1.3 Main Theorems

We prove two complementary unconditional non-expressibility theorems.

---

**Theorem A (Unconditional $k = \omega(1)$ Lower Bound Over Every Finite Field $\mathbb{F}_q$ and Over $\mathbb{Z}$, $\mathbb{Z}[1/N]$, $\mathcal{O}_K$).**
Let $\mathbb{F}_q$ be any finite field of cardinality $q$ and let $k \ge 1$ be an integer.

1. **(General / balanced degree regime.)** Set $s := \binom{2k}{k}$ and let $q' := q^t$ be the smallest power of $q$ satisfying $q' \ge 2s + 2$ (so $2s + 2 \le q' \le q(2s + 1)$). Whenever
   $$d \ge s + (q' - 2)(q' - 1) \qquad \text{and} \qquad n - d \ge (s - 1)(q')^{2k^2 s} + s + 1,$$
   the polynomial $S_n^d(x_1, \dots, x_n)$ admits **no** rank-$k$ (and hence **no** read-$k$) determinantal representation of any dimension over $\mathbb{F}_q$.

2. **(Fixed-degree regime, zero field extension.)** Whenever
   $$d \ge \binom{2k}{k} \qquad \text{and} \qquad n - d \ge (d - 1) q^{2k^2 d} + d + 1,$$
   the polynomial $S_n^d(x_1, \dots, x_n)$ admits **no** rank-$k$ (and hence **no** read-$k$) determinantal representation of any dimension over $\mathbb{F}_q$.

3. **(Asymptotic and integral corollaries.)**
   - *(Fixed finite field, balanced degree.)* For every fixed finite field $\mathbb{F}_q$, every rank-$k$ (hence every read-$k$) determinantal representation of $S_n^{\lfloor n/2 \rfloor}$ over $\mathbb{F}_q$ satisfies
     $$k \ge \left(\frac{1}{2} - o(1)\right) \log_2 \log_2 n = \omega(1) \qquad (n \to \infty).$$
   - *(Growing finite field.)* For every fixed integer $k \ge 1$, there is an explicit constant $c_k > 0$ such that $S_n^{\lfloor n/2 \rfloor}$ admits no rank-$k$ (hence no read-$k$) determinantal representation over any finite field $\mathbb{F}_q$ of cardinality $q \le c_k \, n^{\frac{1}{2k^2 \binom{2k}{k}}}$.
   - *(Fixed degree, large $n$.)* For every fixed $\mathbb{F}_q$ and $d \ge 2$, once $n \ge (d-1)q^{2 d^3} + 2d + 1$, every rank-$k$ (hence every read-$k$) determinantal representation of $S_n^d$ over $\mathbb{F}_q$ satisfies $\binom{2k}{k} > d$, hence $k > \frac{1}{2}\log_2 d$.
   - *(Integers and algebraic integers.)* Let $R$ be any commutative ring admitting a ring homomorphism $\varphi : R \to \mathbb{F}_q$ to a finite field $\mathbb{F}_q$ — in particular $R = \mathbb{Z}$ ($q = 2$), $R = \mathbb{Z}[1/N]$ ($q = p$ any prime $p \nmid N$), or $R = \mathcal{O}_K$ the ring of integers of any algebraic number field $K$ ($q = |\mathcal{O}_K/\mathfrak{p}|$). Then all bounds in (1)–(3) hold for rank-$k$ (and read-$k$) determinantal representations over $R$; in particular, $S_n^{\lfloor n/2 \rfloor}$ admits no constant-$k$ read-$k$ or rank-$k$ determinantal representation over $\mathbb{Z}$, requiring $k \ge (\frac{1}{2} - o(1))\log_2\log_2 n$.

---

**Theorem B (Unconditional $k = 1$ and $k = 2$ Non-Expressibility Over Every Field $\mathbb{F}$).**
Let $\mathbb{F}$ be **any** field (arbitrary characteristic and cardinality, including $\mathbb{C}, \mathbb{R}, \mathbb{Q}$, and all finite fields).

1. **(Rank-$1$ / read-once non-expressibility, settling Remark 13 of `1508.06511`.)** For all integers $d \ge 2$ and $n \ge d + 4$ (and in fact for all $d \ge 2$ and $n \ge d + 3$ whenever $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) > n$, which is sharp at $S_4^2 \in \mathrm{ROD}(\mathbb{C})$ vs. $S_5^2 \notin \mathrm{ROD}(\mathbb{C})$), $S_n^d(x_1, \dots, x_n)$ admits **no** rank-$1$ (hence **no** read-once) determinantal representation of any dimension over $\mathbb{F}$.

2. **(Rank-$2$ / read-$2$ non-expressibility.)** For all integers $d \ge 3$ and $n \ge d + 7$, $S_n^d(x_1, \dots, x_n)$ admits **no** rank-$2$ (hence **no** read-$2$) determinantal representation of any dimension over $\mathbb{F}$.

3. **(Exact optimal read count for $d \in \{1, 2, 3\}$ over every field.)** Combining Parts (1)–(2) with the upper bounds in Section 5, the minimum read count $k_{\min}(S_n^d)$ (and minimum rank bound) over **every** field $\mathbb{F}$ (and over $\mathbb{Z}$) is:
   - $k_{\min}(S_n^1) = 1$ for all $n \ge 1$;
   - $k_{\min}(S_n^2) = 2$ for all $n \ge 6$ (and $n \ge 5$ if $\operatorname{char}(\mathbb{F}) = 0$ or $> n$);
   - $k_{\min}(S_n^3) = 3$ for all $n \ge 10$.

---

**Scope Note (What Remains Open).** Over infinite fields (such as $\mathbb{C}, \mathbb{R}, \mathbb{Q}$), Theorem B unconditionally excludes $k \in \{1, 2\}$ for all $3 \le d \le n - 7$, whereas proving $k = \omega(1)$ (or even $k \ge 4$ for $d \ge 4$) over $\mathbb{C}$ without finiteness/integrality constraints remains open.

---

## 2. Preliminaries: Bilinear Coefficient Rank and Augmented-Matrix Laplace Bound

Let $K$ be any field, and let $U, V$ be disjoint finite variable sets with $|U| = u$, $|V| = v$. For a polynomial $P(x_U, x_V) \in K[x_U, x_V]$, its *bilinear cut-rank* across $U \mid V$, denoted $\operatorname{rank}_{U \mid V}(P)$, is the smallest integer $R \ge 0$ such that $P$ can be written as
$$P(x_U, x_V) = \sum_{\ell = 1}^R f_\ell(x_U) \, g_\ell(x_V)$$
with $f_\ell \in K[x_U]$ and $g_\ell \in K[x_V]$. Equivalently, $\operatorname{rank}_{U \mid V}(P)$ equals the rank over $K$ of the coefficient matrix $\mathcal{M}_{U \mid V}(P)$ whose rows are indexed by monomials in $x_U$, columns are indexed by monomials in $x_V$, and entry $(m_1, m_2)$ is the coefficient of $m_1 m_2$ in $P$. In particular, for any lists of monomials $m_1, \dots, m_L$ in $x_U$ and $m'_1, \dots, m'_L$ in $x_V$, $\operatorname{rank}_{U \mid V}(P)$ is at least the rank of the $L \times L$ submatrix $\big([m_\alpha m'_\beta]\, P\big)_{1 \le \alpha, \beta \le L}$.

### Lemma 2.1 (Augmented-Matrix Laplace Cut-Rank Bound)

Let $K$ be any field, let $U, V$ be disjoint finite variable sets, and let $n_U, n_V, R_1, R_2 \ge 0$ be integers. Let:
- $M_U \in K[x_U]^{n_U \times n_U}$ and $P_1 \in K[x_U]^{n_U \times R_1}$;
- $M_V \in K[x_V]^{n_V \times n_V}$ and $P_2 \in K[x_V]^{n_V \times R_2}$;
- $Q_1^T \in K[x_V]^{R_1 \times n_V}$ and $Q_2^T \in K[x_U]^{R_2 \times n_U}$.

Then the polynomial
$$P(x_U, x_V) := \det\!\begin{pmatrix} M_U & P_1 Q_1^T \\ P_2 Q_2^T & M_V \end{pmatrix} \in K[x_U, x_V]$$
satisfies
$$\operatorname{rank}_{U \mid V}(P) \le \binom{R_1 + R_2}{R_1}.$$

*Proof.* Consider the $(n_U + n_V + R_1 + R_2) \times (n_U + n_V + R_1 + R_2)$ block matrix over $K[x_U, x_V]$:
$$\mathcal{N} := \begin{pmatrix} M_U & 0 & P_1 & 0 \\ 0 & M_V & 0 & P_2 \\ 0 & -Q_1^T & I_{R_1} & 0 \\ -Q_2^T & 0 & 0 & I_{R_2} \end{pmatrix}.$$
Multiplying $\mathcal{N}$ on the right by the block lower-triangular matrix of determinant $1$,
$$\mathcal{R} := \begin{pmatrix} I_{n_U} & 0 & 0 & 0 \\ 0 & I_{n_V} & 0 & 0 \\ 0 & Q_1^T & I_{R_1} & 0 \\ Q_2^T & 0 & 0 & I_{R_2} \end{pmatrix},$$
yields
$$\mathcal{N} \mathcal{R} = \begin{pmatrix} M_U & P_1 Q_1^T & P_1 & 0 \\ P_2 Q_2^T & M_V & 0 & P_2 \\ 0 & 0 & I_{R_1} & 0 \\ 0 & 0 & 0 & I_{R_2} \end{pmatrix}.$$
Taking determinants gives $\det(\mathcal{N}) = \det(\mathcal{N}\mathcal{R}) = P(x_U, x_V)$ identically in $K[x_U, x_V]$ (requiring no matrix inverses).

Now permute the column blocks of $\mathcal{N}$ from $(1, 2, 3, 4)$ to $(1, 3, 2, 4)$ (moving the $R_1$ columns of block $3$ past the $n_V$ columns of block $2$, which introduces the sign $(-1)^{n_V R_1}$):
$$\widetilde{\mathcal{N}} := \left(\begin{array}{cc|cc} M_U & P_1 & 0 & 0 \\ 0 & 0 & M_V & P_2 \\ \hline 0 & I_{R_1} & -Q_1^T & 0 \\ -Q_2^T & 0 & 0 & I_{R_2} \end{array}\right), \qquad P(x_U, x_V) = (-1)^{n_V R_1} \det(\widetilde{\mathcal{N}}).$$
Partition the columns of $\widetilde{\mathcal{N}}$ into the left column block $C_L$ of size $n_U + R_1$ (whose entries lie entirely in $K[x_U]$) and the right column block $C_R$ of size $n_V + R_2$ (whose entries lie entirely in $K[x_V]$). Partition the rows of $\widetilde{\mathcal{N}}$ into three blocks:
- $B_1$ (the top $n_U$ rows), which is identically zero on $C_R$;
- $B_2$ (the next $n_V$ rows), which is identically zero on $C_L$;
- $B_3$ (the bottom $R_1 + R_2$ rows).

Apply the generalized Laplace expansion of $\det(\widetilde{\mathcal{N}})$ along the column set $C_L$:
$$\det(\widetilde{\mathcal{N}}) = \sum_{\substack{I \subseteq B_1 \cup B_2 \cup B_3 \\ |I| = n_U + R_1}} \varepsilon(I) \det\!\big(\widetilde{\mathcal{N}}[I,\, C_L]\big) \det\!\big(\widetilde{\mathcal{N}}[\bar{I},\, C_R]\big),$$
where $\bar{I} = (B_1 \cup B_2 \cup B_3) \setminus I$ and $\varepsilon(I) \in \{\pm 1\}$.
- If $I \cap B_2 \ne \emptyset$, then $\widetilde{\mathcal{N}}[I, C_L]$ has an identically zero row, so $\det(\widetilde{\mathcal{N}}[I, C_L]) = 0$.
- If $\bar{I} \cap B_1 \ne \emptyset$, then $\widetilde{\mathcal{N}}[\bar{I}, C_R]$ has an identically zero row, so $\det(\widetilde{\mathcal{N}}[\bar{I}, C_R]) = 0$.

Hence every nonzero summand satisfies $I = B_1 \cup J$ and $\bar{I} = B_2 \cup (B_3 \setminus J)$ for a subset $J \subseteq B_3$ of cardinality $|J| = R_1$. There are exactly $\binom{R_1 + R_2}{R_1}$ such subsets $J$. For each $J$, the minor $f_J(x_U) := \det(\widetilde{\mathcal{N}}[B_1 \cup J, C_L])$ lies in $K[x_U]$ and the minor $g_J(x_V) := \det(\widetilde{\mathcal{N}}[B_2 \cup (B_3 \setminus J), C_R])$ lies in $K[x_V]$. Thus $P(x_U, x_V)$ is a sum of at most $\binom{R_1 + R_2}{R_1}$ products $f_J(x_U) g_J(x_V)$, giving $\operatorname{rank}_{U \mid V}(P) \le \binom{R_1 + R_2}{R_1}$. $\square$

### Lemma 2.2 (Weinstein–Aronszajn over Commutative Rings)

For any commutative ring $S$ and matrices $P \in S^{a \times b}$ and $Q \in S^{b \times a}$, $\det(I_a + P Q) = \det(I_b + Q P)$.

*Proof.* In $S^{(a+b)\times(a+b)}$, direct block multiplication gives
$$\begin{pmatrix} I_a & -P \\ 0 & I_b \end{pmatrix} \begin{pmatrix} I_a & P \\ -Q & I_b \end{pmatrix} = \begin{pmatrix} I_a + P Q & 0 \\ -Q & I_b \end{pmatrix}, \qquad \begin{pmatrix} I_a & P \\ -Q & I_b \end{pmatrix} \begin{pmatrix} I_a & -P \\ 0 & I_b \end{pmatrix} = \begin{pmatrix} I_a & 0 \\ -Q & I_b + Q P \end{pmatrix}.$$
Since $\det\!\begin{pmatrix} I_a & -P \\ 0 & I_b \end{pmatrix} = 1$, taking determinants yields $\det(I_a + P Q) = \det\!\begin{pmatrix} I_a & P \\ -Q & I_b \end{pmatrix} = \det(I_b + Q P)$. $\square$

---

## 3. Proof of Theorem A (Finite Fields $\mathbb{F}_q$ and Rings $R \to \mathbb{F}_q$)

### 3.1 Lemma 3.1 (Splitting Specialization Polynomial over $\mathbb{F}_{q'}$)

Let $\mathbb{F}_q$ be a finite field of characteristic $p$ and size $q$, and let $s \ge 1$ be an integer. Let $t \ge 1$ be the smallest integer such that $q' := q^t \ge 2s + 2$, and set $M_1 := q' - 1$ and $M_2 := q'$. Then:
1. $2s + 2 \le q' \le q(2s + 1)$.
2. For every integer $d \ge s + (q' - 2)(q' - 1)$, there exist non-negative integers $a, b \ge 0$ such that $s + a M_1 + b M_2 = d$.
3. For any such $(a, b)$, the degree-$d$ polynomial
   $$Q(z) := (1 - z)^s (1 - z^{M_1})^a (1 - z^{M_2})^b \in \mathbb{F}_{q'}[z]$$
   splits completely into linear factors $Q(z) = \prod_{i=1}^d (1 + a_i z)$ with $a_1, \dots, a_d \in \mathbb{F}_{q'}^\times$.
4. Setting $c_j := S_d^{d - j}(a_1, \dots, a_d) = [z^{d - j}]\, Q(z)$ for $0 \le j \le 2s$, we have $c_0 = (-1)^{s + a + b} \in \{\pm 1\} \subseteq \mathbb{F}_{q'}^\times$, and the normalized coefficients $\tilde{c}_j := c_0^{-1} c_j \in \mathbb{F}_{q'}$ satisfy
   $$\tilde{c}_j = \begin{cases} (-1)^j \binom{s}{j} & \text{if } 0 \le j \le s, \\ 0 & \text{if } s + 1 \le j \le 2s. \end{cases}$$

*Proof.*
1. By minimality of $t$: if $t = 1$, then $q' = q \le q(2s + 1)$ since $2s + 1 \ge 3$; if $t \ge 2$, then $q^{t - 1} \le 2s + 1$, so $q' = q \cdot q^{t - 1} \le q(2s + 1)$.
2. Let $N := d - s \ge (M_1 - 1)(M_2 - 1)$. Choose $a \in \{0, 1, \dots, M_2 - 1\}$ with $a \equiv -N \pmod{M_2}$. Since $M_1 = M_2 - 1 \equiv -1 \pmod{M_2}$, we have $a M_1 \equiv N \pmod{M_2}$, so $M_2 \mid (N - a M_1)$. Moreover, because $a \le M_2 - 1 = M_1$,
   $$N - a M_1 \ge (M_1 - 1)(M_2 - 1) - M_1(M_2 - 1) = -(M_2 - 1) > -M_2.$$
   Since $N - a M_1$ is an integer multiple of $M_2$ strictly greater than $-M_2$, it satisfies $N - a M_1 \ge 0$. Setting $b := (N - a M_1)/M_2 \in \mathbb{Z}_{\ge 0}$ gives $s + a M_1 + b M_2 = d$.
3. In $\mathbb{F}_{q'}[z]$:
   - $(1 - z)^s = \prod_{i=1}^s (1 + (-1)z)$ splits with nonzero coefficients $-1 \in \mathbb{F}_{q'}^\times$.
   - The polynomial $F(z) := \prod_{\alpha \in \mathbb{F}_{q'}^\times} (1 - \alpha z)$ has degree $q' - 1 = M_1$, constant term $F(0) = 1$, and vanishes at $z = \alpha^{-1}$ for every $\alpha \in \mathbb{F}_{q'}^\times$ — the exact same $M_1$ distinct roots as $1 - z^{M_1}$ (since $\alpha^{q' - 1} = 1$ for all $\alpha \in \mathbb{F}_{q'}^\times$). Since both polynomials have degree $M_1$, the same $M_1$ distinct roots, and value $1$ at $z = 0$, they are identically equal: $1 - z^{M_1} = \prod_{\alpha \in \mathbb{F}_{q'}^\times} (1 + (-\alpha) z)$.
   - Since $q' = M_2$ is a power of $p = \operatorname{char}(\mathbb{F}_{q'})$, the Frobenius endomorphism gives $1 - z^{M_2} = (1 - z)^{M_2}$.

   Multiplying these linear factorizations gives $Q(z) = \prod_{i=1}^d (1 + a_i z)$ with all $a_i \in \mathbb{F}_{q'}^\times$.
4. Consider the reversed polynomial $\widetilde{Q}(w) := w^d Q(w^{-1}) = \sum_{j=0}^d ([z^{d - j}] Q(z)) w^j = \sum_{j=0}^d c_j w^j$. Expanding directly:
   $$\widetilde{Q}(w) = (w - 1)^s (w^{M_1} - 1)^a (w^{M_2} - 1)^b = (-1)^{s + a + b} (1 - w)^s (1 - w^{M_1})^a (1 - w^{M_2})^b.$$
   Because $M_2 > M_1 = q' - 1 \ge 2s + 1$, both $(1 - w^{M_1})^a$ and $(1 - w^{M_2})^b$ are congruent to $1$ modulo $w^{2s + 1}$. Therefore
   $$\widetilde{Q}(w) \equiv (-1)^{s + a + b} (1 - w)^s \pmod{w^{2s + 1}},$$
   which yields $c_0 = (-1)^{s + a + b} \in \{\pm 1\}$ and $\tilde{c}_j = c_0^{-1} [w^j] \widetilde{Q}(w) = [w^j](1 - w)^s = (-1)^j \binom{s}{j}$ for $0 \le j \le s$, and $0$ for $s + 1 \le j \le 2s$. $\square$

### 3.2 Proof of Theorem A, Parts (1), (2), and (3)

**Proof of Part (1).** Suppose for contradiction that $S_n^d(x_1, \dots, x_n) = \det\big(M_0 + \sum_{i=1}^n x_i E_i\big)$ for matrices $M_0, E_1, \dots, E_n \in \mathbb{F}_q^{m \times m}$ with $\operatorname{rank}(E_i) \le k$ for every $i \in [n]$, where $d \ge s + (q' - 2)(q' - 1)$ and $r := n - d \ge (s - 1)(q')^{2k^2 s} + s + 1$ with $s = \binom{2k}{k}$ and $q' = q^t \in [2s + 2, q(2s + 1)]$.

*Step 1 (Specialization).* Embed $\mathbb{F}_q \subseteq \mathbb{F}_{q'}$ and let $\mathbf{a} = (a_1, \dots, a_d) \in (\mathbb{F}_{q'}^\times)^d$ be the tuple from Lemma 3.1. Set $x_{r + i} := a_i$ for $1 \le i \le d$. By the addition formula for elementary symmetric polynomials,
$$f(x_1, \dots, x_r) := S_n^d(x_1, \dots, x_r, a_1, \dots, a_d) = \sum_{j = 0}^{\min(r, d)} S_d^{d - j}(\mathbf{a}) \, S_r^j(x_1, \dots, x_r) = \sum_{j = 0}^{\min(r, d)} c_j S_r^j(x_1, \dots, x_r).$$
Note that $d \ge s + (q' - 2)(q' - 1) \ge s + 2s(2s + 1) > 2s$, and $r \ge (s - 1)(q')^{2k^2 s} + s + 1 \ge 2s$ (since $(q')^{2k^2 s} \ge 1$ gives $(s - 1)(q')^{2k^2 s} + s + 1 \ge 2s$ for every $k \ge 1$ and $s \ge 2$), so $\min(r, d) \ge 2s$.

*Step 2 (Sylvester / Weinstein–Aronszajn reduction).* Define the constant matrix $A := M_0 + \sum_{i=1}^d a_i E_{r + i} \in \mathbb{F}_{q'}^{m \times m}$. Evaluating at $x_1 = \dots = x_r = 0$ gives $\det(A) = f(0, \dots, 0) = c_0 = \pm 1 \ne 0$, so $A$ is invertible over $\mathbb{F}_{q'}$.

For each $i \in [r]$, since $\operatorname{rank}_{\mathbb{F}_{q'}}(E_i) = \operatorname{rank}_{\mathbb{F}_q}(E_i) \le k$, we can factor $E_i = U_i V_i^T$ with $U_i, V_i \in \mathbb{F}_q^{m \times k}$ (padding with zero columns if $\operatorname{rank}(E_i) < k$). Assemble the $m \times kr$ block matrices $U_{\mathrm{all}} = [U_1 \mid \dots \mid U_r]$ and $V_{\mathrm{all}} = [V_1 \mid \dots \mid V_r]$, and set $X^{(k)} := \operatorname{diag}(x_1 I_k, \dots, x_r I_k)$. Then
$$M(x_1, \dots, x_r, a_1, \dots, a_d) = A + U_{\mathrm{all}} X^{(k)} V_{\mathrm{all}}^T.$$
Multiplying by $A^{-1}$ and applying Lemma 2.2 twice (first with $P = A^{-1} U_{\mathrm{all}} X^{(k)}$, $Q = V_{\mathrm{all}}^T$, then with $P = W$, $Q = X^{(k)}$), we obtain in $\mathbb{F}_{q'}[x_1, \dots, x_r]$:
$$c_0^{-1} f(x_1, \dots, x_r) = \det\!\big(I_m + A^{-1} U_{\mathrm{all}} X^{(k)} V_{\mathrm{all}}^T\big) = \det\!\big(I_{kr} + W X^{(k)}\big) = \det\!\big(I_{kr} + X^{(k)} W\big),$$
where $W := V_{\mathrm{all}}^T A^{-1} U_{\mathrm{all}} \in \mathbb{F}_{q'}^{(kr) \times (kr)}$.

*Step 3 (Pigeonhole extraction of rank-$\le k$ off-diagonal blocks).* Partition $W$ into $r \times r$ blocks $W_{a, b} \in \mathbb{F}_{q'}^{k \times k}$ ($1 \le a, b \le r$). Fix $V := \{1, 2, \dots, s\} \subset [r]$. For each $a \in \{s + 1, \dots, r\}$, define its signature relative to $V$:
$$\sigma(a) := \big(W_{a, 1}, \dots, W_{a, s},\; W_{1, a}, \dots, W_{s, a}\big) \in \big(\mathbb{F}_{q'}^{k \times k}\big)^{2s}.$$
The codomain of $\sigma$ has cardinality $(q')^{2 k^2 s}$. Because the domain $\{s + 1, \dots, r\}$ has cardinality
$$r - s \ge (s - 1)(q')^{2k^2 s} + 1,$$
by the Pigeonhole Principle there exists a subset $U \subseteq \{s + 1, \dots, r\}$ of cardinality $|U| = s$ on which $\sigma$ is constant: there exist matrices $B_1, \dots, B_s, C_1, \dots, C_s \in \mathbb{F}_{q'}^{k \times k}$ such that for all $a \in U$ and all $b \in V = \{1, \dots, s\}$,
$$W_{a, b} = B_b \qquad \text{and} \qquad W_{b, a} = C_b.$$
Consequently, the $(ks) \times (ks)$ off-diagonal block submatrices $W[U, V]$ and $W[V, U]$ factor through dimension $k$:
$$W[U, V] = (\mathbf{1}_s \otimes I_k) \begin{pmatrix} B_1 & \dots & B_s \end{pmatrix}, \qquad W[V, U] = \begin{pmatrix} C_1 \\ \vdots \\ C_s \end{pmatrix} (\mathbf{1}_s^T \otimes I_k).$$

*Step 4 (Cut-rank contradiction).* Set $x_i = 0$ for all $i \in [r] \setminus (U \cup V)$. Setting $x_i = 0$ removes row-block $i$ and column-block $i$ from $\det(I_{kr} + X^{(k)} W)$ (since row-block $i$ becomes the identity block $I_k$ on the diagonal and $0$ elsewhere). Hence on the $2s$ remaining variables $(x_U, x_V)$:
$$P_{2s}(x_U, x_V) := \sum_{j = 0}^{2s} \tilde{c}_j S_{2s}^j(x_U, x_V) = \det\!\begin{pmatrix} M_U(x_U) & P_1(x_U) Q_1^T \\ P_2(x_V) Q_2^T & M_V(x_V) \end{pmatrix},$$
where:
- $M_U(x_U) = I_{ks} + X_U^{(k)} W[U, U] \in \mathbb{F}_{q'}[x_U]^{ks \times ks}$, $P_1(x_U) = X_U^{(k)}(\mathbf{1}_s \otimes I_k) \in \mathbb{F}_{q'}[x_U]^{ks \times k}$, $Q_1^T = [B_1 \mid \dots \mid B_s] \in \mathbb{F}_{q'}^{k \times ks}$;
- $M_V(x_V) = I_{ks} + X_V^{(k)} W[V, V] \in \mathbb{F}_{q'}[x_V]^{ks \times ks}$, $P_2(x_V) = X_V^{(k)} [C_1^T \mid \dots \mid C_s^T]^T \in \mathbb{F}_{q'}[x_V]^{ks \times k}$, $Q_2^T = \mathbf{1}_s^T \otimes I_k \in \mathbb{F}_{q'}^{k \times ks}$.

By Lemma 2.1 with $R_1 = R_2 = k$, we obtain the upper bound
$$\operatorname{rank}_{U \mid V}(P_{2s}) \le \binom{2k}{k} = s.$$

On the other hand, write $U = \{u_1, \dots, u_s\}$ and $V = \{v_1, \dots, v_s\}$, and consider the $s + 1$ monomials $m_\alpha(x_U) := \prod_{i=1}^\alpha x_{u_i}$ ($0 \le \alpha \le s$, with $m_0 = 1$) and $m'_\beta(x_V) := \prod_{j=1}^\beta x_{v_j}$ ($0 \le \beta \le s$). Since $m_\alpha(x_U) m'_\beta(x_V)$ is a squarefree monomial of degree $\alpha + \beta \le 2s$ in the variables $U \cup V$, its coefficient in $P_{2s}(x_U, x_V) = \sum_{j=0}^{2s} \tilde{c}_j S_{2s}^j(x_U, x_V)$ is exactly $H_{\alpha, \beta} := \tilde{c}_{\alpha + \beta}$. By Lemma 3.1(4), the $(s + 1) \times (s + 1)$ matrix $H = (H_{\alpha, \beta})_{0 \le \alpha, \beta \le s}$ satisfies:
- $H_{\alpha, \beta} = 0$ whenever $\alpha + \beta > s$;
- $H_{\alpha, s - \alpha} = \tilde{c}_s = (-1)^s \ne 0$ for all $0 \le \alpha \le s$.

Hence $H$ is anti-upper-triangular with nonzero entries $(-1)^s$ on the entire anti-diagonal, so $\det(H) = \pm ((-1)^s)^{s+1} = \pm 1 \ne 0$, and therefore
$$\operatorname{rank}_{U \mid V}(P_{2s}) \ge \operatorname{rank}(H) = s + 1 > s,$$
a contradiction. This proves Part (1). $\square$

---

**Proof of Part (2).** Suppose $d \ge \binom{2k}{k}$ and $r := n - d \ge (d - 1) q^{2k^2 d} + d + 1$. Set $x_{r+1} = \dots = x_n = -1 \in \mathbb{F}_q$ (no field extension is needed: $Q(z) = (1 - z)^d \in \mathbb{F}_q[z]$). Then
$$f(x_1, \dots, x_r) := S_n^d(x_1, \dots, x_r, -1, \dots, -1) = \sum_{j = 0}^d (-1)^{d - j} \binom{d}{d - j} S_r^j(x_1, \dots, x_r).$$
Thus $c_0 = (-1)^d \in \{\pm 1\} \subseteq \mathbb{F}_q^\times$, and the normalized coefficients are $\tilde{c}_j = (-1)^j \binom{d}{j}$ for $0 \le j \le d$ and $\tilde{c}_j = 0$ for $j > d$. Repeating Steps 2–4 with $V = \{1, \dots, d\}$ and $|U| = d$ (using $r - d \ge (d - 1) q^{2k^2 d} + 1$ over $\mathbb{F}_q$ directly), Lemma 2.1 gives $\operatorname{rank}_{U \mid V}(P_{2d}) \le \binom{2k}{k}$, while the $(d + 1) \times (d + 1)$ monomial submatrix $H_{\alpha, \beta} = \tilde{c}_{\alpha + \beta}$ ($0 \le \alpha, \beta \le d$) is anti-upper-triangular with $(-1)^d \ne 0$ on the anti-diagonal $\alpha + \beta = d$ and $0$ below it, giving $\operatorname{rank}_{U \mid V}(P_{2d}) \ge d + 1 > \binom{2k}{k}$, a contradiction. $\square$

---

**Proof of Part (3).**
- *Fixed finite field, $d = \lfloor n/2 \rfloor$:* For any $k \ge 1$, $s = \binom{2k}{k} \le 4^k$ and $q' \le q(2s + 1) \le 3 q \cdot 4^k$. Note that since $k \ge 1$, $s \ge 2$, and $q' \ge 6$, we have $2 k^2 s \ge 4$ and therefore
  $$(s - 1)(q')^{2k^2 s} + s + 1 \ge (q')^4 + 3 > (q')^2 + s + 1 > s + (q' - 2)(q' - 1) + 1.$$
  Since $d = \lfloor n/2 \rfloor \ge n/2 - 1/2$ and $n - d = \lceil n/2 \rceil \ge n/2$, whenever $n/2 \ge (s - 1)(q')^{2k^2 s} + s + 1$, both hypotheses of Part (1) hold simultaneously and no rank-$k$ representation exists. Hence any rank-$k$ representation of $S_n^{\lfloor n/2 \rfloor}$ over $\mathbb{F}_q$ satisfies
  $$\frac{n}{2} < (s - 1)(q')^{2k^2 s} + s + 1 \le (3q \cdot 4^k)^{2k^2 \cdot 4^k + 2}.$$
  Taking $\log_2$ twice gives
  $$\log_2 \log_2(n/2) < \log_2\!\big((2k^2 \cdot 4^k + 2)(2k + \log_2(3q))\big) = 2k + O(\log k + \log\log q),$$
  so $k \ge (\frac{1}{2} - o(1))\log_2\log_2 n$ as $n \to \infty$ for fixed $q$.
- *Growing finite field, fixed $k$:* Fix $k \ge 1$ and $s = \binom{2k}{k}$, and set $c_k := (2s + 1)^{-1}(2s)^{-\frac{1}{2k^2 s}}$. For any prime power $q \ge 2$ satisfying $q \le c_k n^{\frac{1}{2k^2 s}}$, Lemma 3.1(1) gives $q' \le q(2s + 1) \le (2s)^{-\frac{1}{2k^2 s}} n^{\frac{1}{2k^2 s}}$, hence $s (q')^{2k^2 s} \le n/2$. Since $q' \ge 2s + 2 \ge 6$ and $2k^2 s \ge 4$, we have $(q')^{2k^2 s} \ge (2s + 2)^4 > s + 1$, so $(s - 1)(q')^{2k^2 s} + s + 1 < s(q')^{2k^2 s} \le n/2 \le n - d$ (and as above $d = \lfloor n/2 \rfloor \ge s + (q' - 2)(q' - 1)$). Thus Part (1) applies unconditionally to $S_n^{\lfloor n/2 \rfloor}$ over $\mathbb{F}_q$.
- *Fixed degree $d$, large $n$:* If $k \ge d$, then $\binom{2k}{k} \ge \binom{2d}{d} > d$ and $k > \frac{1}{2}\log_2 d$ hold trivially; if $k < d$, then $(d-1)q^{2k^2 d} + 2d + 1 \le (d-1)q^{2 d^3} + 2d + 1 \le n$, so Part (2) forces $\binom{2k}{k} > d$, hence $4^k > \binom{2k}{k} > d$, i.e., $k > \frac{1}{2}\log_2 d$.
- *Rings $R$ with homomorphism $\varphi : R \to \mathbb{F}_q$:* If $S_n^d(x) = \det(M_0 + \sum_{i=1}^n x_i E_i)$ over $R$ with all $(k+1) \times (k+1)$ minors of every $E_i$ vanishing in $R$, applying $\varphi$ entrywise yields $S_n^d(x) = \det(\varphi(M_0) + \sum_{i=1}^n x_i \varphi(E_i))$ in $\mathbb{F}_q[x_1, \dots, x_n]$ (since $\varphi(1) = 1$ preserves the coefficients of $S_n^d$ and the determinant polynomial), and every $(k+1) \times (k+1)$ minor of $\varphi(E_i)$ equals $\varphi(0) = 0$, so $\operatorname{rank}_{\mathbb{F}_q}(\varphi(E_i)) \le k$. Thus Parts (1)–(3) transfer immediately from $\mathbb{F}_q$ to $R$. For $R = \mathbb{Z}$, take $\varphi : \mathbb{Z} \to \mathbb{F}_2$; for $R = \mathbb{Z}[1/N]$, pick any prime $p \nmid N$ and take $\mathbb{Z}[1/N] \to \mathbb{F}_p$; for $R = \mathcal{O}_K$ (ring of integers of a number field $K$), pick any nonzero prime ideal $\mathfrak{p} \subset \mathcal{O}_K$, whose residue field $\mathcal{O}_K / \mathfrak{p}$ is finite. $\square$

---

## 4. Proof of Theorem B (All Fields $\mathbb{F}$, $k = 1$ and $k = 2$)

Throughout this section, let $\mathbb{F}$ be an arbitrary field and let $\overline{\mathbb{F}}$ be an algebraic closure of $\mathbb{F}$. Any rank-$k$ determinantal representation of $S_n^d$ over $\mathbb{F}$ remains a rank-$k$ determinantal representation of $S_n^d$ over $\overline{\mathbb{F}}$.

For any polynomial $f \in \overline{\mathbb{F}}[x_1, \dots, x_n]$, define its *singular locus* (first-order critical variety)
$$\operatorname{Sing}(f) := \left\{ a \in \overline{\mathbb{F}}^n \;\middle|\; \frac{\partial f}{\partial x_i}(a) = 0 \text{ for all } 1 \le i \le n \right\}.$$

### 4.1 Lemma 4.1 (Dimension of $\operatorname{Sing}(S_n^d)$ in Every Characteristic)

Let $\overline{\mathbb{F}}$ be an algebraically closed field and let $1 \le d \le n$.
1. *(Arbitrary characteristic.)* Every point $a \in \operatorname{Sing}(S_n^d)$ has at most $d - 1$ distinct coordinate values. Consequently, $\dim \operatorname{Sing}(S_n^d) \le d - 1$.
2. *(Characteristic $0$ or $> n$.)* If $\operatorname{char}(\overline{\mathbb{F}}) = 0$ or $\operatorname{char}(\overline{\mathbb{F}}) > n$, then every point $a \in \operatorname{Sing}(S_n^d)$ has at most $d - 2$ distinct nonzero coordinate values. Consequently, $\dim \operatorname{Sing}(S_n^d) \le d - 2$.

*Proof.*
**(1)** For $t \ge 0$ and $m \ge 1$, let $\mathcal{S}_t^{(m)} \subseteq \overline{\mathbb{F}}^m$ denote the set of tuples $(a_1, \dots, a_m)$ having at most $t$ distinct coordinate values. Since $\mathcal{S}_t^{(m)}$ is the finite union over all partitions $\pi$ of $[m]$ into at most $t$ parts of the linear subspaces $\{a \in \overline{\mathbb{F}}^m : a_i = a_j \text{ whenever } i, j \text{ lie in the same part of } \pi\}$ (each of dimension at most $t$), we have $\dim \mathcal{S}_t^{(m)} \le t$.

We prove by induction on $t \ge 0$ (following Orzel, `arXiv:2509.05009`, Claim 3.5) that for every $m > t$ and every $(\alpha_0, \dots, \alpha_t) \in \overline{\mathbb{F}}^{t+1}$ with $\alpha_t = 1$,
$$Z(m, t, \alpha) := \left\{ a \in \overline{\mathbb{F}}^m \;\middle|\; \forall i \in [m],\; \sum_{r = 0}^t \alpha_r \frac{\partial S_m^{r+1}}{\partial x_i}(a) = 0 \right\} \subseteq \mathcal{S}_t^{(m)}.$$
- *Base case $t = 0$:* Since $\frac{\partial S_m^1}{\partial x_i} = 1$ and $\alpha_0 = 1$, the defining equation is $1 = 0$, so $Z(m, 0, \alpha) = \emptyset \subseteq \mathcal{S}_0^{(m)}$.
- *Inductive step ($t \ge 1$):* Let $a \in Z(m, t, \alpha)$. For any distinct $i, j \in [m]$ and any $r \ge 0$, using $\frac{\partial S_m^{r+1}}{\partial x_i} = S_{m-1}^r(x_{-i}) = x_j S_{m-2}^{r-1}(x_{-\{i,j\}}) + S_{m-2}^r(x_{-\{i,j\}})$, we obtain
  $$0 = \sum_{r=0}^t \alpha_r \!\left(\frac{\partial S_m^{r+1}}{\partial x_j}(a) - \frac{\partial S_m^{r+1}}{\partial x_i}(a)\right) = (a_i - a_j) \sum_{r=1}^t \alpha_r S_{m-2}^{r-1}(a_{-\{i,j\}}).$$
  Let $I := \{u \in [m-1] : a_u = a_m\}$ and $K := [m-1] \setminus I$, with $\ell := |K|$. If $\ell \le t - 1$, then $a$ takes at most $\ell + 1 \le t$ distinct values (namely $a_m$ and $\{a_k : k \in K\}$), so $a \in \mathcal{S}_t^{(m)}$. Assume now that $\ell \ge t$. For each $k \in K$, we have $a_k \ne a_m$, so the difference identity for $(i, j) = (k, m)$ forces
  $$0 = \sum_{r=1}^t \alpha_r S_{m-2}^{r-1}(a_{-\{k, m\}}).$$
  Since $[m] \setminus \{k, m\} = (K \setminus \{k\}) \sqcup I$ and $a_u = a_m$ for all $u \in I$, the addition formula gives
  $$S_{m-2}^{r-1}(a_{-\{k, m\}}) = \sum_{u = 0}^{r - 1} S_{|I|}^{r - 1 - u}(a_m, \dots, a_m) \, S_{\ell - 1}^u(a_{K \setminus \{k\}}),$$
  where $S_{|I|}^0(a_m, \dots, a_m) = 1$ (even if $a_m = 0$). Interchanging the order of summation yields, for every $k \in K$:
  $$0 = \sum_{u = 0}^{t - 1} \alpha'_u \, \frac{\partial S_\ell^{u + 1}}{\partial x_k}(a_K), \qquad \alpha'_u := \sum_{r = u + 1}^t \alpha_r S_{|I|}^{r - 1 - u}(a_m, \dots, a_m).$$
  The top coefficient is $\alpha'_{t - 1} = \alpha_t S_{|I|}^0(a_m, \dots, a_m) = 1 \cdot 1 = 1$. Since $\ell \ge t > t - 1$, the inductive hypothesis gives $a_K \in \mathcal{S}_{t-1}^{(\ell)}$. Together with the single value $a_m$ on $I \cup \{m\}$, $a$ has at most $t$ distinct values, so $a \in \mathcal{S}_t^{(m)}$.

Setting $t = d - 1$, $m = n \ge d > d - 1$, $\alpha_{d-1} = 1$, and $\alpha_0 = \dots = \alpha_{d-2} = 0$ yields $\operatorname{Sing}(S_n^d) \subseteq \mathcal{S}_{d-1}^{(n)}$, hence $\dim \operatorname{Sing}(S_n^d) \le d - 1$.

**(2)** If $d = 1$, then $\frac{\partial S_n^1}{\partial x_i} = 1 \ne 0$, so $\operatorname{Sing}(S_n^1) = \emptyset$ and the claim holds vacuously. Assume now $2 \le d \le n$, $\operatorname{char}(\overline{\mathbb{F}}) = 0$ or $\operatorname{char}(\overline{\mathbb{F}}) > n$, and let $a \in \operatorname{Sing}(S_n^d)$. By Part (1), $a$ has $r \le d - 1$ distinct coordinate values. If either $r \le d - 2$ or one of the $r$ distinct values is $0$, then $a$ has at most $d - 2$ distinct nonzero coordinate values. Suppose for contradiction that $r = d - 1$ and all $d - 1$ distinct coordinate values $v_1, \dots, v_{d-1} \in \overline{\mathbb{F}}^\times$ are nonzero, occurring with multiplicities $m_1, \dots, m_{d-1} \ge 1$ ($\sum_{j=1}^{d-1} m_j = n$).

By Euler's identity for the degree-$d$ homogeneous polynomial $S_n^d$, $d \cdot S_n^d(a) = \sum_{i=1}^n a_i \frac{\partial S_n^d}{\partial x_i}(a) = 0$; since $1 \le d \le n$ and $\operatorname{char}(\overline{\mathbb{F}}) \notin \{1, \dots, n\}$, we have $S_n^d(a) = 0$. Let $F(t) := \prod_{i=1}^n (1 + a_i t) = \prod_{j=1}^{d-1} (1 + v_j t)^{m_j} = \sum_{s=0}^n S_n^s(a) t^s \in \overline{\mathbb{F}}[t]$. For each $j \in [d-1]$, choosing an index $i$ with $a_i = v_j$, we have
$$0 = \frac{\partial S_n^d}{\partial x_i}(a) = [t^{d-1}]\, \frac{F(t)}{1 + v_j t} = \sum_{\ell = 0}^{d - 1} (-1)^\ell S_n^{d - 1 - \ell}(a) \, v_j^\ell.$$
Consider the degree-$(d-1)$ polynomial $h(u) := \sum_{\ell = 0}^{d-1} (-1)^\ell S_n^{d - 1 - \ell}(a) u^\ell \in \overline{\mathbb{F}}[u]$. Its leading coefficient is $(-1)^{d-1} S_n^0(a) = (-1)^{d-1}$, and $h(v_j) = 0$ for all $d - 1$ distinct values $v_1, \dots, v_{d-1}$. Hence
$$h(u) = (-1)^{d-1} \prod_{j=1}^{d-1} (u - v_j) = \sum_{\ell = 0}^{d-1} (-1)^\ell S_{d-1}^{d - 1 - \ell}(v_1, \dots, v_{d-1}) u^\ell.$$
Comparing coefficients yields $S_n^s(a) = S_{d-1}^s(v_1, \dots, v_{d-1})$ for all $0 \le s \le d - 1$; combined with $S_n^d(a) = 0$, this gives $F(t) \equiv \prod_{j=1}^{d-1} (1 + v_j t) \pmod{t^{d+1}}$. Dividing both sides in $\overline{\mathbb{F}}[[t]]$ by the unit $\prod_{j=1}^{d-1} (1 + v_j t)$ gives
$$G(t) := \prod_{j=1}^{d-1} (1 + v_j t)^{m_j - 1} \equiv 1 \pmod{t^{d+1}}.$$
Taking the formal logarithmic derivative $G'(t) / G(t) \equiv 0 \pmod{t^d}$ yields
$$\sum_{j=1}^{d-1} \frac{(m_j - 1) v_j}{1 + v_j t} = \sum_{s = 0}^\infty (-1)^s \left(\sum_{j=1}^{d-1} (m_j - 1) v_j^{s+1}\right) t^s \equiv 0 \pmod{t^d}.$$
Extracting the coefficients of $t^0, t^1, \dots, t^{d-2}$ gives the $(d - 1) \times (d - 1)$ linear system $\sum_{j=1}^{d-1} (m_j - 1) v_j^{s+1} = 0$ ($0 \le s \le d - 2$). Because $v_1, \dots, v_{d-1}$ are pairwise distinct and nonzero, the Vandermonde determinant $\det(v_j^{s+1}) = (\prod_{j=1}^{d-1} v_j) \prod_{1 \le \alpha < \beta \le d-1} (v_\beta - v_\alpha) \ne 0$, forcing $m_j - 1 = 0$ in $\overline{\mathbb{F}}$ for every $j$. Since $0 \le m_j - 1 < n$ and $\operatorname{char}(\overline{\mathbb{F}}) = 0$ or $> n$, we conclude $m_j = 1$ in $\mathbb{Z}$ for all $j$, so $n = \sum_{j=1}^{d-1} m_j = d - 1 < d$, a contradiction. Thus every $a \in \operatorname{Sing}(S_n^d)$ lies in a finite union of coordinate-partition subspaces of dimension at most $d - 2$, so $\dim \operatorname{Sing}(S_n^d) \le d - 2$. $\square$

### 4.2 Lemma 4.2 (Everywhere Corank-$\le 1$ Regularity, All Characteristics)

Let $\overline{\mathbb{F}}$ be an algebraically closed field and let $M : \overline{\mathbb{F}}^n \to \overline{\mathbb{F}}^{m \times m}$ be an affine linear map with $f(x) = \det(M(x))$. If $\dim \operatorname{Sing}(f) < n - 4$, then $\operatorname{rank}(M(a)) \ge m - 1$ for every $a \in \overline{\mathbb{F}}^n$.

*Proof.* For $m = 1$ the conclusion $\operatorname{rank}(M(a)) \ge 0$ is vacuous, so assume $m \ge 2$. Let $D_{m-2} := \{Y \in \overline{\mathbb{F}}^{m \times m} : \operatorname{rank}(Y) \le m - 2\}$. Since $\frac{\partial \det_m}{\partial y_{i,j}}(Y) = (-1)^{i+j} \det(Y^{(i,j)})$ holds in $\mathbb{Z}[Y]$ (hence over $\overline{\mathbb{F}}$ in every characteristic), we have $\operatorname{Sing}(\det_m) = D_{m-2}$. The determinantal variety $D_{m-2}$ is an irreducible closed subvariety of $\overline{\mathbb{F}}^{m^2}$ of dimension $2m(m-2) - (m-2)^2 = m^2 - 4$ (for $m = 2$, $D_0 = \{0\}$ has dimension $0 = 2^2 - 4$; for $m \ge 3$, $D_{m-2}$ is the closure of the image of $(U, V) \mapsto U V$ on $\mathbb{A}^{m(m-2)} \times \mathbb{A}^{(m-2)m}$ with generic fiber $GL_{m-2}(\overline{\mathbb{F}})$).

By the formal polynomial chain rule, for every $a \in M^{-1}(D_{m-2})$ and every $r \in [n]$,
$$\frac{\partial f}{\partial x_r}(a) = \sum_{i, j = 1}^m \frac{\partial \det_m}{\partial y_{i, j}}(M(a)) \cdot \frac{\partial M_{i, j}}{\partial x_r}(a) = 0,$$
so $M^{-1}(D_{m-2}) \subseteq \operatorname{Sing}(f)$. On the other hand, in $\mathbb{A}^{n + m^2}$, the graph $\Gamma_M = \{(x, M(x)) : x \in \overline{\mathbb{F}}^n\}$ has dimension $n$, the cylinder $\overline{\mathbb{F}}^n \times D_{m-2}$ has dimension $n + m^2 - 4$, and their intersection is isomorphic to $M^{-1}(D_{m-2})$. By the Affine Dimension Theorem over $\overline{\mathbb{F}}$ (Hartshorne, Prop. I.7.1; valid in every characteristic), if $M^{-1}(D_{m-2}) \ne \emptyset$, then
$$\dim M^{-1}(D_{m-2}) \ge n + (n + m^2 - 4) - (n + m^2) = n - 4,$$
contradicting $\dim M^{-1}(D_{m-2}) \le \dim \operatorname{Sing}(f) < n - 4$. Hence $M^{-1}(D_{m-2}) = \emptyset$, i.e., $\operatorname{rank}(M(a)) \ge m - 1$ for all $a \in \overline{\mathbb{F}}^n$. $\square$

### 4.3 Lemma 4.3 (Specialization-to-$1$ and Normal-Form Power-Series Extraction)

Let $2 \le d_0 \le d \le n$ with $\dim \operatorname{Sing}(S_n^d) < n - 4$ over $\overline{\mathbb{F}}$ (which holds whenever $n \ge d + 4$ in any characteristic, or $n \ge d + 3$ if $\operatorname{char}(\overline{\mathbb{F}}) = 0$ or $> n$, by Lemma 4.1). Suppose $S_n^d(x_1, \dots, x_n) = \det\big(M_0 + \sum_{i=1}^n x_i E_i\big)$ with $M_0, E_i \in \overline{\mathbb{F}}^{m \times m}$ and $\operatorname{rank}(E_i) \le k$. Set $n' := n - d + d_0$ and $h := m - 1$. Then there exist row vectors $b_i \in \overline{\mathbb{F}}^{1 \times h}$, column vectors $c_i \in \overline{\mathbb{F}}^{h \times 1}$, and matrices $D_i \in \overline{\mathbb{F}}^{h \times h}$ ($i \in [n']$) such that, setting $b(x) := \sum_{i=1}^{n'} x_i b_i$, $c(x) := \sum_{i=1}^{n'} x_i c_i$, and $D(x) := \sum_{i=1}^{n'} x_i D_i$:
1. $\operatorname{rank}\!\begin{pmatrix} 0 & -b_i \\ c_i & -D_i \end{pmatrix} \le k$ for every $i \in [n']$;
2. $b(x) D(x)^r c(x) = 0$ identically in $\overline{\mathbb{F}}[x_1, \dots, x_{n'}]$ for all $0 \le r \le d_0 - 3$;
3. $b(x) D(x)^{d_0 - 2} c(x) = S_{n'}^{d_0}(x_1, \dots, x_{n'})$ identically in $\overline{\mathbb{F}}[x_1, \dots, x_{n'}]$.

*Proof.* Note $m \ge d \ge 2$, so $h = m - 1 \ge 1$. Set $r := d - d_0 \ge 0$, so $n' = n - r$, and specialize $x_{n'+1} = \dots = x_n = 1$. Define $M'(x_1, \dots, x_{n'}) := M(x_1, \dots, x_{n'}, 1, \dots, 1) = M'_0 + \sum_{i=1}^{n'} x_i E_i$. Then
$$\det(M'(x_1, \dots, x_{n'})) = S_n^d(x_1, \dots, x_{n'}, \underbrace{1, \dots, 1}_r) = \sum_{j = 0}^r \binom{r}{j} S_{n'}^{d - j}(x_1, \dots, x_{n'}) = S_{n'}^{d_0}(x_1, \dots, x_{n'}) + \sum_{t = d_0 + 1}^d \binom{r}{d - t} S_{n'}^t(x_1, \dots, x_{n'}).$$
At $x = 0$, $\det(M'_0) = 0$ (since $d_0 \ge 2$), so $\operatorname{rank}(M'_0) \le m - 1$. Because $M'_0 = M(0, \dots, 0, 1, \dots, 1) \in \operatorname{Im}(M)$, Lemma 4.2 gives $\operatorname{rank}(M'_0) \ge m - 1$, hence $\operatorname{rank}(M'_0) = m - 1 = h$.

Choose $P, Q \in GL_m(\overline{\mathbb{F}})$ such that $P M'_0 Q = \operatorname{diag}(0, I_h)$. Rescaling the first row of $P$ by $(\det(P)\det(Q))^{-1}$ leaves row $1$ of $\operatorname{diag}(0, I_h)$ unchanged (it is identically zero) and produces $G_1, G_2 \in GL_m(\overline{\mathbb{F}})$ with $\det(G_1)\det(G_2) = 1$ and $G_1 M'_0 G_2 = \operatorname{diag}(0, I_h)$. Put $\widetilde{M}'(x) := G_1 M'(x) G_2$ and $\widetilde{E}_i := G_1 E_i G_2$ ($i \in [n']$). Then $\det(\widetilde{M}'(x)) = \det(M'(x))$, $\operatorname{rank}(\widetilde{E}_i) = \operatorname{rank}(E_i) \le k$, and we may partition
$$\widetilde{M}'(x) = \begin{pmatrix} \ell(x) & -b(x) \\ c(x) & I_h - D(x) \end{pmatrix}, \qquad \widetilde{E}_i = \begin{pmatrix} \ell_i & -b_i \\ c_i & -D_i \end{pmatrix},$$
where $\ell(x) = \sum_{i=1}^{n'} x_i \ell_i$, $b(x) = \sum_{i=1}^{n'} x_i b_i$, $c(x) = \sum_{i=1}^{n'} x_i c_i$, and $D(x) = \sum_{i=1}^{n'} x_i D_i$ are homogeneous of degree $1$.

Work in the formal power series ring $\mathcal{P} := \overline{\mathbb{F}}[[x_1, \dots, x_{n'}]]$ with maximal ideal $\mathfrak{m} = (x_1, \dots, x_{n'})$. Since every entry of $D(x)$ lies in $\mathfrak{m}$, the matrix $I_h - D(x)$ is invertible in $\mathcal{P}^{h \times h}$ with inverse $\sum_{s = 0}^\infty D(x)^s$, and $\det(I_h - D(x)) \in 1 + \mathfrak{m}$ is a unit in $\mathcal{P}$. From the block factorization in $\mathcal{P}^{m \times m}$,
$$\begin{pmatrix} \ell(x) & -b(x) \\ c(x) & I_h - D(x) \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -(I_h - D(x))^{-1} c(x) & I_h \end{pmatrix} = \begin{pmatrix} \ell(x) + b(x)(I_h - D(x))^{-1} c(x) & -b(x) \\ 0 & I_h - D(x) \end{pmatrix},$$
taking determinants and dividing by the unit $\det(I_h - D(x)) \in 1 + \mathfrak{m}$ gives
$$\ell(x) + \sum_{s = 0}^\infty b(x) D(x)^s c(x) = \frac{S_{n'}^{d_0}(x) + \sum_{t = d_0 + 1}^d \binom{r}{d - t} S_{n'}^t(x)}{\det(I_h - D(x))} \in S_{n'}^{d_0}(x) + \mathfrak{m}^{d_0 + 1}.$$
Because $\ell(x)$ is homogeneous of degree $1$ and $b(x) D(x)^s c(x)$ is homogeneous of degree $s + 2$, comparing homogeneous components of degrees $1, 2, \dots, d_0$ yields $\ell(x) = 0$ (hence $\ell_i = 0$ for every $i \in [n']$, establishing (1)), $b(x) D(x)^s c(x) = 0$ for $0 \le s \le d_0 - 3$ (establishing (2)), and $b(x) D(x)^{d_0 - 2} c(x) = S_{n'}^{d_0}(x)$ (establishing (3)). $\square$

### 4.4 Proof of Theorem B, Part (1) ($k = 1$, All Fields)

Assume $d \ge 2$ and $n \ge d + 4$ (or $n \ge d + 3$ when $\operatorname{char}(\mathbb{F}) = 0$ or $> n$), and suppose $S_n^d$ admits a rank-$1$ determinantal representation over $\mathbb{F}$. Apply Lemma 4.3 with $d_0 = 2$ and $k = 1$; note $n' = n - d + 2 \ge 5$ (and $n' \ge 6$ in general characteristic). We obtain $b(x) c(x) = S_{n'}^2(x)$ and $\operatorname{rank}\!\begin{pmatrix} 0 & -b_i \\ c_i & -D_i \end{pmatrix} \le 1$ for every $i \in [n']$.

For any $i \in [n']$, if both $b_i \ne 0$ (say $b_{i, q} \ne 0$) and $c_i \ne 0$ (say $c_{i, p} \ne 0$), then the $2 \times 2$ submatrix on rows $\{1, p + 1\}$ and columns $\{1, q + 1\}$ is $\begin{pmatrix} 0 & -b_{i, q} \\ c_{i, p} & -(D_i)_{p, q} \end{pmatrix}$, whose determinant is $b_{i, q} c_{i, p} \ne 0$, contradicting rank $\le 1$. Thus for every $i \in [n']$, either $b_i = 0$ or $c_i = 0$.

Set $I_b := \{i \in [n'] : b_i = 0\}$ and $I_c := \{i \in [n'] : c_i = 0\}$, so $I_b \cup I_c = [n']$. Setting $x_j = 0$ for all $j \notin I_b$ makes $b(x) \equiv 0$, forcing $S_{|I_b|}^2(x_{I_b}) \equiv 0$, so $|I_b| \le 1$. Symmetrically, $|I_c| \le 1$. Therefore $n' = |I_b \cup I_c| \le |I_b| + |I_c| \le 2$, contradicting $n' \ge 5$. $\square$

### 4.5 Proof of Theorem B, Part (2) ($k = 2$, All Fields)

Assume $d \ge 3$ and $n \ge d + 7$, and suppose $S_n^d$ admits a rank-$2$ determinantal representation over $\mathbb{F}$. Since $n \ge d + 7 > d + 4$, Lemma 4.3 applies in **every** characteristic with $d_0 = 3$, $k = 2$, and $n' = n - d + 3 \ge 10$, giving $b_i, c_i, D_i$ ($i \in [n']$) such that:
- $\operatorname{rank}(R_i) \le 2$ where $R_i := \begin{pmatrix} 0 & -b_i \\ c_i & -D_i \end{pmatrix}$ for all $i \in [n']$;
- $b(x) c(x) = 0$;
- $b(x) D(x) c(x) = S_{n'}^3(x_1, \dots, x_{n'})$.

*Step 1 (Restricting to variables with $b_i \ne 0$ and $c_i \ne 0$).* Set $I_b := \{i \in [n'] : b_i = 0\}$ and $I_c := \{i \in [n'] : c_i = 0\}$. Setting $x_j = 0$ for all $j \notin I_b$ forces $S_{|I_b|}^3(x_{I_b}) = b(x_{I_b}) D(x_{I_b}) c(x_{I_b}) \equiv 0$, hence $|I_b| \le 2$. Symmetrically $|I_c| \le 2$. Let $J := [n'] \setminus (I_b \cup I_c)$; then $|J| \ge n' - 4 \ge 6$.

*Step 2 (Rank-$2$ structural factorization).* For every $i \in J$, both $b_i \ne 0$ and $c_i \ne 0$. Pick an index $q \in [h]$ with $-b_{i, q} \ne 0$, and define $u_i \in \overline{\mathbb{F}}^h$ so that the $(q + 1)$-st column of $R_i$ divided by $-b_{i, q}$ is $\begin{pmatrix} 1 \\ u_i \end{pmatrix}$. Then the two columns $\begin{pmatrix} 0 \\ c_i \end{pmatrix}$ and $\begin{pmatrix} 1 \\ u_i \end{pmatrix}$ of $\operatorname{Col}(R_i)$ are linearly independent (their first coordinates are $0$ and $1$, and $c_i \ne 0$). Because $\operatorname{rank}(R_i) \le 2$, these two vectors form a basis of $\operatorname{Col}(R_i)$. Hence every column $\begin{pmatrix} -b_{i, j} \\ -(D_i)_{*, j} \end{pmatrix}$ ($1 \le j \le h$) is a linear combination of $\begin{pmatrix} 1 \\ u_i \end{pmatrix}$ and $\begin{pmatrix} 0 \\ c_i \end{pmatrix}$; matching the first entry forces the coefficient of $\begin{pmatrix} 1 \\ u_i \end{pmatrix}$ to be $-b_{i, j}$, so there exists $v_{i, j} \in \overline{\mathbb{F}}$ with $-(D_i)_{*, j} = -b_{i, j} u_i - v_{i, j} c_i$. Setting $v_i^T := (v_{i, 1}, \dots, v_{i, h}) \in \overline{\mathbb{F}}^{1 \times h}$, we obtain
$$D_i = u_i b_i + c_i v_i^T \qquad \text{for every } i \in J.$$

*Step 3 (Collapse of $S_{|J|}^3$ via skew-symmetry).* Set $x_r = 0$ for all $r \notin J$. From $b(x_J) c(x_J) = 0$, define $K_{i, j} := b_i c_j \in \overline{\mathbb{F}}$ for $i, j \in J$. Comparing coefficients of $x_i^2$ and $x_i x_j$ ($i \ne j$) in $\sum_{i, j \in J} K_{i, j} x_i x_j = 0$ gives, in **every** characteristic (including $\operatorname{char}(\overline{\mathbb{F}}) = 2$):
$$K_{i, i} = 0 \quad (\forall i \in J), \qquad K_{i, j} + K_{j, i} = 0 \quad (\forall i, j \in J).$$
In particular, for every $i \in J$,
$$b(x_J) c_i = \sum_{r \in J} K_{r, i} x_r = -\sum_{r \in J} K_{i, r} x_r = -b_i c(x_J).$$
Substituting $D_i = u_i b_i + c_i v_i^T$ into $S_{|J|}^3(x_J) = b(x_J) D(x_J) c(x_J)$ gives
$$S_{|J|}^3(x_J) = \sum_{i \in J} x_i \Big((b(x_J) u_i)(b_i c(x_J)) + (b(x_J) c_i)(v_i^T c(x_J))\Big) = \sum_{i \in J} x_i (b_i c(x_J))\big(b(x_J) u_i - v_i^T c(x_J)\big).$$
Define $A_{p, s} := b_s u_p - v_p^T c_s \in \overline{\mathbb{F}}$ for $p, s \in J$. Then
$$S_{|J|}^3(x_J) = \sum_{p \in J} x_p \left(\sum_{r \in J} K_{p, r} x_r\right) \left(\sum_{s \in J} A_{p, s} x_s\right).$$

*Step 4 (Multilinearity + Ramsey $R(3, 3) = 6$ contradiction).* For any distinct $i, j \in J$, the monomial $x_i x_j^2$ has coefficient $0$ in $S_{|J|}^3(x_J)$. In the right-hand side above, $x_i x_j^2$ arises only from:
- $p = i, r = j, s = j$: contributing $K_{i, j} A_{i, j}$;
- $p = j, (r, s) = (i, j)$: contributing $K_{j, i} A_{j, j}$;
- $p = j, (r, s) = (j, i)$: contributing $K_{j, j} A_{j, i} = 0$ (since $K_{j, j} = 0$).

Using $K_{j, i} = -K_{i, j}$ (valid in every characteristic), we get
$$0 = K_{i, j} A_{i, j} + K_{j, i} A_{j, j} = K_{i, j}(A_{i, j} - A_{j, j}) \qquad \text{for all distinct } i, j \in J.$$
Thus, whenever $K_{i, j} \ne 0$, we have $A_{i, j} = A_{j, j}$ (and symmetrically $K_{j, i} = -K_{i, j} \ne 0 \implies A_{j, i} = A_{i, i}$).

Define the simple undirected graph $G = (J, E)$ with $\{i, j\} \in E \iff K_{i, j} \ne 0$ (well-defined since $K_{j, i} = -K_{i, j}$). Because $|J| \ge 6$, $G$ contains either a triangle $K_3$ or an independent set $\overline{K_3}$ of size $3$: indeed, fix $v \in J$; among the $|J| - 1 \ge 5$ remaining vertices, either at least $3$ are adjacent to $v$ (if any two of these $3$ are adjacent they form a $K_3$ with $v$, otherwise they form a $\overline{K_3}$) or at least $3$ are non-adjacent to $v$ (if any two are non-adjacent they form a $\overline{K_3}$ with $v$, otherwise they form a $K_3$).

Let $\{i, j, \ell\} \subseteq J$ be such a triangle or independent $3$-set, and extract the coefficient of $x_i x_j x_\ell$ (which equals $1$ in $S_{|J|}^3(x_J)$):
$$1 = K_{i, j} A_{i, \ell} + K_{i, \ell} A_{i, j} + K_{j, i} A_{j, \ell} + K_{j, \ell} A_{j, i} + K_{\ell, i} A_{\ell, j} + K_{\ell, j} A_{\ell, i}.$$
- If $\{i, j, \ell\}$ is an independent set in $G$, all six $K$-factors vanish, giving $1 = 0$, a contradiction.
- If $\{i, j, \ell\}$ is a triangle in $G$, all six $K$-factors are nonzero, forcing $A_{i, \ell} = A_{j, \ell} = A_{\ell, \ell}$, $A_{i, j} = A_{\ell, j} = A_{j, j}$, and $A_{j, i} = A_{\ell, i} = A_{i, i}$. Substituting yields
  $$1 = (K_{i, j} + K_{j, i}) A_{\ell, \ell} + (K_{i, \ell} + K_{\ell, i}) A_{j, j} + (K_{j, \ell} + K_{\ell, j}) A_{i, i} = 0 + 0 + 0 = 0,$$
  a contradiction in every characteristic. This proves Theorem B(2). $\square$

---

## 5. Matching Upper Bounds Over $\mathbb{Z}$ (Proof of Corollary B(3))

For completeness we record the matching upper bounds over $\mathbb{Z}$ (hence over every field $\mathbb{F}$).

### 5.1 Read-$\min(d, n - d + 1)$ Upper Bound via Pruned DP-ABP (Folklore)

Let $1 \le d < n$, and let $G = (V, E)$ be the pruned layered DAG with vertices
$$V := \{(i, j) \in \mathbb{Z}^2 : 0 \le i \le n,\; \max(0, d - (n - i)) \le j \le \min(i, d)\},$$
source $s = (0, 0)$, sink $t = (n, d)$, constant edges $(i - 1, j) \to (i, j)$ of weight $1$, and variable edges $(i - 1, j - 1) \to (i, j)$ of weight $x_i$ ($1 \le i \le n$). Every $s \to t$ path chooses a $d$-subset of $[n]$ along its diagonal steps, so the sum of weights of all $s \to t$ paths equals $S_n^d(x_1, \dots, x_n)$. For each $i \in [n]$, $x_i$ appears on $\min(i, d) - \max(1, d - n + i) + 1 \le \min(d, n - d + 1)$ edges, and $|V| - 1 \le (d + 1)(n - d + 1) - 1$.

Order $V = \{v_0, v_1, \dots, v_m\}$ ($m = |V| - 1$) in topological order with $v_0 = s$ and $v_m = t$, let $A(G)$ be the weighted adjacency matrix (strictly upper triangular), and define the $m \times m$ read-$\min(d, n - d + 1)$ matrix $B := (A(G) - I)_{V \setminus \{t\},\, V \setminus \{s\}}$ with entries in $X \cup \{-1, 0, 1\}$. Then $B$ is upper Hessenberg with every subdiagonal entry equal to $-1$ ($B_{r, r - 1} = (A(G) - I)_{r, r} = -1$ for $1 \le r \le m - 1$). By induction on $m$: for $m = 1$, $\det(B) = w_{0, 1}$; for $m \ge 2$, expanding along row $0$ gives
$$\det(B) = \sum_{j = 1}^m (-1)^{1 + j} w_{0, j} \det\!\big(B^{(0, j - 1)}\big).$$
The $(m - 1) \times (m - 1)$ submatrix $B^{(0, j - 1)}$ is block upper triangular whose top-left $(j - 1) \times (j - 1)$ block is upper triangular with $-1$ on the diagonal (determinant $(-1)^{j - 1}$) and whose bottom-right $(m - j) \times (m - j)$ block is the corresponding upper Hessenberg matrix for the subgraph on $\{v_j, \dots, v_m\}$ (determinant equal to the sum of weights of all $v_j \to v_m$ paths by induction, with the empty $0 \times 0$ block at $j = m$ having determinant $1$, matching the direct edge $v_0 \to v_m$). Since $(-1)^{1 + j}(-1)^{j - 1} = +1$, we get $\det(B) = S_n^d(x_1, \dots, x_n)$ identically in $\mathbb{Z}[x_1, \dots, x_n]$.

### 5.2 Exact Read-$2$ Integer Matrix for $S_n^2$

For $n = 2$, $S_2^2 = \det(\operatorname{diag}(x_1, x_2))$ is read-$1$. For $n \ge 3$, define $T \in \{0, 1\}^{n \times n}$ by $T_{i, j} = 1$ for $0 \le i < j \le n - 1$ except $T_{0, n - 1} = 0$, $T_{n - 1, 0} = 1$, and all other entries $0$. Then $T + T^T = J_n - I_n$, so $x^T T x = \sum_{i < j} (T_{i, j} + T_{j, i}) x_i x_j = S_n^2(x)$ in $\mathbb{Z}[x_1, \dots, x_n]$. Expanding $\det(T)$ along column $0$ (whose sole nonzero entry is $T_{n - 1, 0} = 1$) leaves an $(n - 1) \times (n - 1)$ upper-triangular matrix with all $1$'s on the diagonal, so $\det(T) = (-1)^{n - 1}$ and $A := T^{-1} \in \mathbb{Z}^{n \times n}$ has $\det(A) = (-1)^{n - 1}$. Setting
$$M_0 := \begin{pmatrix} 0 & x^T \\ x & A \end{pmatrix}, \qquad M := \begin{cases} M_0 & \text{if } n \text{ is even}, \\ \operatorname{diag}(-1, M_0) & \text{if } n \text{ is odd}, \end{cases}$$
yields a read-$2$ integer matrix with $\det(M_0) = \det(A)(-x^T A^{-1} x) = (-1)^n S_n^2(x)$, hence $\det(M) = S_n^2(x)$ in $\mathbb{Z}[x_1, \dots, x_n]$.

Combining Sections 4 and 5 yields Corollary B(3): over every field $\mathbb{F}$ (and $\mathbb{Z}$), $k_{\min}(S_n^1) = 1$ ($n \ge 1$), $k_{\min}(S_n^2) = 2$ ($n \ge 6$, and $n \ge 5$ if $\operatorname{char}(\mathbb{F}) = 0$ or $> n$), and $k_{\min}(S_n^3) = 3$ ($n \ge 10$). $\square$

---

## 6. Verification

All key lemmas, polynomial factorizations, finite-field splitting constructions, augmented-matrix Laplace identities, rank-$2$ structural factorizations, Ramsey $R(3,3) = 6$ exhaustion, singular-locus bounds, and integer upper-bound constructions are verified by exact integer and finite-field arithmetic (zero floating-point operations) in `verify.py`:

```bash
.venv/bin/python -B -W error -u targets/aravind-1508.06511-snd-readk-det/verify.py
```

---

## 7. References

- **`AJ15`** — N. R. Aravind and Pushkar S. Joglekar, *"On the expressive power of read-once determinants"*, FCT 2015, LNCS 9210, pp. 95–105 / `arXiv:1508.06511v1`.
- **`IL16`** — Christian Ikenmeyer and J. M. Landsberg, *"On the complexity of the permanent in various computational models"*, `arXiv:1610.00159` / *Chicago J. Theor. Comput. Sci.* 2017, Article 1.
- **`TR24-125` / `STACS 2025`** — Pavel Hrubeš and Pushkar S. Joglekar, *"On Read-$k$ Projections of the Determinant"*, ECCC `TR24-125` (2024) / `LIPIcs.STACS.2025.53`.
- **`arXiv:2612.09083v1`** — *"The permanent as a sum of read-once determinants"* (Dec 2026).
- **`KV22`** — Mrinal Kumar and Ben Lee Volk, *"A Lower Bound on Determinantal Complexity"*, `arXiv:2009.02452` / *Comput. Complex.* 31 (2022).
- **`Orz25`** — Ian Orzel, *"Computing the Elementary Symmetric Polynomials in Positive Characteristics"*, `arXiv:2509.05009` (2025/2026).
- **`Har77`** — Robin Hartshorne, *Algebraic Geometry*, Springer GTM 52 (1977), Proposition I.7.1.

