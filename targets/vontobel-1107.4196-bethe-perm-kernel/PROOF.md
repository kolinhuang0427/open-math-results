# Disproof of the Huang–Jebara (2009) / Vontobel (2011/2013) Bethe-Permanent Kernel Conjecture

## 1. Statement and Main Result

Recall Conjecture (`con:Bethe:perm:based:kernel:1`) of Pascal O. Vontobel, *"The Bethe Permanent of a Non-Negative Matrix"* (`arXiv:1107.4196v3`, 2011; *IEEE Trans. Inf. Theory* **59**(3):1866–1901, 2013, `doi:10.1109/TIT.2012.2227109`, §IX.B `\label{sec:perm:kernels:1}`), formalizing the question of Bert Huang and Tony Jebara (`arXiv:0908.1769v1`, 2009, §4):

> Let $n$ be a positive integer and let $\mathcal{X}$ be a set endowed with a (non-negative positive definite) kernel $\kappa$. For $X = \{x_1, \dots, x_n\} \in \mathcal{X}^n$ and $Y = \{y_1, \dots, y_n\} \in \mathcal{X}^n$, is
> $$\kappa_{\mathrm{perm}_{\mathrm{B}}}(X, Y) := \mathrm{perm}_{\mathrm{B}}\!\Big(\big[\kappa(x_i, y_j)\big]_{1 \le i \le n,\, 1 \le j \le n}\Big)$$
> a positive definite kernel on $\mathcal{X}^n \times \mathcal{X}^n$?

Here, for $\theta = [\theta_{i,j}] \in \mathbb{R}_{\ge 0}^{n \times n}$, the Bethe permanent is defined (Vontobel, `cor:FBethe:as:function:of:gamma:1`) by
$$\mathrm{perm}_{\mathrm{B}}(\theta) := \exp\!\left(-\min_{\gamma \in \Gamma_n} F_{\mathrm{B}}(\gamma; \theta)\right),$$
where $\Gamma_n = \{\gamma \in [0, 1]^{n \times n} : \sum_j \gamma_{i,j} = 1\;\forall i,\; \sum_i \gamma_{i,j} = 1\;\forall j\}$ is the Birkhoff polytope,
$$F_{\mathrm{B}}(\gamma; \theta) = U_{\mathrm{B}}(\gamma; \theta) - H_{\mathrm{B}}(\gamma), \qquad U_{\mathrm{B}}(\gamma; \theta) = -\sum_{i,j=1}^n \gamma_{i,j} \log \theta_{i,j},$$
$$H_{\mathrm{B}}(\gamma) = -\sum_{i,j=1}^n \gamma_{i,j} \log \gamma_{i,j} + \sum_{i,j=1}^n (1 - \gamma_{i,j}) \log(1 - \gamma_{i,j}),$$
with the standard conventions $0 \log 0 := 0$ and $\gamma_{i,j} = 0$ whenever $\theta_{i,j} = 0$ (and $\mathrm{perm}_{\mathrm{B}}(\theta) = 0$ if no such $\gamma \in \Gamma_n$ exists, i.e., if $\mathrm{perm}(\theta) = 0$).

*(Note: For $n = 1$, $\mathrm{perm}_{\mathrm{B}}([\theta_{1,1}]) = \theta_{1,1}$, so $\kappa_{\mathrm{perm}_{\mathrm{B}}} = \kappa$ holds trivially. The conjecture fails for **every** $n \ge 2$.)*

**Theorem 1 (Disproof for all $n \ge 2$, including strictly PD strictly positive unit-diagonal kernels and Gaussian RBF kernels).**
*For every integer $n \ge 2$, the conjecture is **false** — indeed, $\kappa_{\mathrm{perm}_{\mathrm{B}}}$ fails even to be positive **semi**definite:*
1. *(Rational / strictly PD / strictly positive / unit-diagonal, all $n \ge 2$.)* *There exists a finite set $\mathcal{X}$ of size $n + 2$, a strictly positive definite, strictly entrywise positive, unit-diagonal ($\kappa(x, x) = 1$) kernel $\kappa : \mathcal{X} \times \mathcal{X} \to (0, 1]$, six pairwise distinct $n$-element subsets $X_1, \dots, X_6 \subset \mathcal{X}$, and $u = (1, 1, 1, 1, -2, -2)^\top \in \mathbb{Z}^6$ such that*
   $$\sum_{i,j=1}^6 u_i u_j\, \kappa_{\mathrm{perm}_{\mathrm{B}}}(X_i, X_j) < 0.$$
   *At $n = 2$, taking $\mathcal{X} = \{0, 1\}^2$ and $\kappa_r(x, y) = r^{\|x - y\|_1}$ gives $u^\top K_r u = 4(r - 1)(5r - 3) < 0$ for **every** $r \in (3/5, 1)$ (in particular, $u^\top K_{4/5} u = -4/5$ at $r = 4/5$).*
2. *(Standard Gaussian RBF kernel on $\mathbb{R}^2$, all $n \ge 2$.)* *For $\mathcal{X} = \mathbb{R}^2$ endowed with the standard Gaussian RBF kernel $\kappa(x, y) = \exp(-\frac{1}{2}\|x - y\|_2^2)$, there exist six pairwise distinct $n$-element subsets $X_1, \dots, X_6 \subset \mathbb{R}^2$ such that $u^\top K^{(n)} u < 0$ for $u = (1, 1, 1, 1, -2, -2)^\top$.*
3. *(Smaller $4$-element witness at $n = 2$.)* *There exists a $4 \times 4$ strictly positive definite, strictly entrywise positive integer Gram matrix $G = B B^\top$ and four pairwise distinct $2$-element subsets $Y_1, \dots, Y_4 \subset [4]$ such that $v^\top K v = -22 < 0$ for $v = (5, -6, 5, -4)^\top \in \mathbb{Z}^4$ (and by scaling invariance of $\mathrm{perm}_{\mathrm{B}}$, the normalized correlation kernel $\tilde{G}_{a,b} = G_{a,b}/\sqrt{G_{a,a} G_{b,b}}$ also fails positive semidefiniteness).*

*(Note: The matrix $\mathrm{perm}_{\mathrm{B}}(A)$ is evaluated via the Birkhoff-polytope minimum above for all $n \ge 2$; for $n = 2$, $H_{\mathrm{B}}$ vanishes identically on $\Gamma_2$.)*

---

## 2. Exact $n = 2$ Formula (Self-Contained)

**Lemma 2.1 (Vontobel `lemma:permanent:Bethe:permanent:n:2:1`).** *For any $\theta = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathbb{R}_{\ge 0}^{2 \times 2}$,*
$$\mathrm{perm}_{\mathrm{B}}(\theta) = \max(ad,\; bc).$$

*Proof.* Every $\gamma \in \Gamma_2$ has the form $\gamma(p) = \begin{pmatrix} p & 1-p \\ 1-p & p \end{pmatrix}$ for $p \in [0, 1]$. Therefore
$$H_{\mathrm{B}}(\gamma(p)) = 2\bigl(-p \log p + (1-p)\log(1-p)\bigr) + 2\bigl(-(1-p)\log(1-p) + p \log p\bigr) = 0$$
identically for all $p \in [0, 1]$. If $ad = bc = 0$, no valid $\gamma \in \Gamma_2$ is supported on $\mathrm{supp}(\theta)$ and $\mathrm{perm}_{\mathrm{B}}(\theta) = 0 = \max(ad, bc)$. Otherwise,
$$F_{\mathrm{B}}(\gamma(p); \theta) = -p \log(ad) - (1-p)\log(bc)$$
(restricted to $p = 1$ if $bc = 0$, $p = 0$ if $ad = 0$, and $p \in [0, 1]$ if $ad, bc > 0$). In every case, minimizing this affine function of $p$ over its feasible domain yields $-\log \max(ad, bc)$, so $\mathrm{perm}_{\mathrm{B}}(\theta) = \max(ad, bc)$. $\square$

---

## 3. Exact Unit-Square Counterexample at $n = 2$

Fix any real number $r \in (3/5, 1)$. Let $\mathcal{X}_0 = \{0, 1\}^2$ with the four points ordered as
$$p_0 = (0, 0), \qquad p_1 = (1, 0), \qquad p_2 = (1, 1), \qquad p_3 = (0, 1),$$
and define the kernel $\kappa_r(x, y) := r^{\|x - y\|_1}$, with Gram matrix
$$G_r = \begin{pmatrix} 1 & r & r^2 & r \\ r & 1 & r & r^2 \\ r^2 & r & 1 & r \\ r & r^2 & r & 1 \end{pmatrix}.$$

**Claim 3.1 ($G_r$ is strictly positive definite, strictly positive, and unit-diagonal).**
Reordering the vertices as $((0,0), (0,1), (1,0), (1,1))$ expresses $G_r$ as the Kronecker product
$$P G_r P^\top = \begin{pmatrix} 1 & r \\ r & 1 \end{pmatrix} \otimes \begin{pmatrix} 1 & r \\ r & 1 \end{pmatrix}$$
(since $\|x - y\|_1 = |x_1 - y_1| + |x_2 - y_2|$). The factor $\begin{pmatrix} 1 & r \\ r & 1 \end{pmatrix}$ is symmetric with eigenvalues $1 + r$ and $1 - r$, so the eigenvalues of $G_r$ are $(1+r)^2$, $(1+r)(1-r)$, $(1+r)(1-r)$, and $(1-r)^2$. Since $r \in (0, 1)$, all four eigenvalues are strictly positive (with minimum eigenvalue $(1 - r)^2 > 0$), every entry of $G_r$ lies in $\{r^2, r, 1\} \subset (0, 1]$, and $(G_r)_{a,a} = 1$ for all $a$. $\square$

Now list the six pairwise distinct $2$-element subsets of $\mathcal{X}_0$ as the four edges followed by the two diagonals of the square:
$$X_1 = (p_0, p_1), \quad X_2 = (p_1, p_2), \quad X_3 = (p_2, p_3), \quad X_4 = (p_3, p_0), \quad X_5 = (p_0, p_2), \quad X_6 = (p_1, p_3).$$
Let $K_r \in \mathbb{R}^{6 \times 6}$ have entries $(K_r)_{i,j} = \kappa_{r, \mathrm{perm}_{\mathrm{B}}}(X_i, X_j) = \max(a c, b d)$ for $\begin{pmatrix} a & b \\ d & c \end{pmatrix} = [\kappa_r(X_{i,\alpha}, X_{j,\beta})]_{\alpha,\beta=1}^2$. By Lemma 2.1 and direct case inspection (using $0 < r < 1$ so $r^k \ge r^\ell$ whenever $k \le \ell$):
- **Diagonal entries ($i = j$):**
  - Edge–edge: $\begin{pmatrix} 1 & r \\ r & 1 \end{pmatrix} \mapsto \max(1, r^2) = 1$.
  - Diagonal–diagonal: $\begin{pmatrix} 1 & r^2 \\ r^2 & 1 \end{pmatrix} \mapsto \max(1, r^4) = 1$.
- **Two distinct edges ($1 \le i \ne j \le 4$):**
  - Adjacent edges, e.g. $(p_0, p_1)$ vs. $(p_1, p_2)$: $\begin{pmatrix} r & r^2 \\ 1 & r \end{pmatrix} \mapsto \max(r^2, r^2) = r^2$. (All 4 adjacent pairs are equivalent under the dihedral group $D_4$ of the square.)
  - Opposite edges, e.g. $(p_0, p_1)$ vs. $(p_2, p_3)$: $\begin{pmatrix} r^2 & r \\ r & r^2 \end{pmatrix} \mapsto \max(r^4, r^2) = r^2$. (Both opposite pairs are equivalent under $D_4$.)
- **Two distinct diagonals ($X_5$ vs. $X_6$):**
  - $(p_0, p_2)$ vs. $(p_1, p_3)$: $\begin{pmatrix} r & r \\ r & r \end{pmatrix} \mapsto \max(r^2, r^2) = r^2$.
- **One edge and one diagonal ($i \in \{1,2,3,4\}$, $j \in \{5,6\}$):**
  - By $D_4$-symmetry, all $8$ pairs are equivalent to $(p_0, p_1)$ vs. $(p_0, p_2)$: $\begin{pmatrix} 1 & r^2 \\ r & r \end{pmatrix} \mapsto \max(r, r^3) = r$.

Thus, in exact closed form,
$$K_r = \begin{pmatrix} 1 & r^2 & r^2 & r^2 & r & r \\ r^2 & 1 & r^2 & r^2 & r & r \\ r^2 & r^2 & 1 & r^2 & r & r \\ r^2 & r^2 & r^2 & 1 & r & r \\ r & r & r & r & 1 & r^2 \\ r & r & r & r & r^2 & 1 \end{pmatrix}.$$
(Note that $\kappa_{r, \mathrm{perm}_{\mathrm{B}}}(X, Y)$ is invariant under permuting the elements inside $X$ or inside $Y$, so the same matrix $K_r$ holds regardless of whether $X_i$ are viewed as ordered pairs in $\mathcal{X}_0^2$ or unordered $2$-element subsets.)

Evaluating the quadratic form at $u = (1, 1, 1, 1, -2, -2)^\top \in \mathbb{Z}^6$:
- The top-left $4 \times 4$ block has row sums $1 + 3r^2$, contributing $4(1 + 3r^2)$.
- The bottom-right $2 \times 2$ block has row sums $1 + r^2$, contributing $2(-2)^2(1 + r^2) = 8(1 + r^2)$.
- The two off-diagonal blocks ($4 \times 2$ and $2 \times 4$) each have all entries equal to $r$, contributing $2 \cdot (4 \cdot 1) \cdot (2 \cdot (-2)) \cdot r = -32r$.

Therefore,
$$u^\top K_r u = 4(1 + 3r^2) + 8(1 + r^2) - 32r = 20r^2 - 32r + 12 = 4(r - 1)(5r - 3).$$
For every $r \in (3/5, 1)$, we have $r - 1 < 0$ and $5r - 3 > 0$, hence $u^\top K_r u < 0$.
- In particular, for the rational value **$r = 4/5$**, $u^\top K_{4/5} u = 4(-1/5)(1) = -4/5 < 0$.
- For the **standard Gaussian RBF kernel** $\kappa(x, y) = \exp(-\frac{1}{2}\|x - y\|_2^2)$ on $\mathbb{R}^2$, for any $x, y \in \{0, 1\}^2$ we have $\|x - y\|_2^2 = \|x - y\|_1$ (since $|x_k - y_k| \in \{0, 1\}$), so $\kappa|_{\{0,1\}^2} = \kappa_r$ with $r = e^{-1/2}$. Since $e = \sum_{k=0}^\infty \frac{1}{k!} < \sum_{k=0}^5 \frac{1}{k!} + \frac{1}{720}\sum_{j=0}^\infty \frac{1}{7^j} = \frac{163}{60} + \frac{7}{4320} = \frac{11743}{4320} < \frac{25}{9}$ (as $11743 \cdot 9 = 105687 < 108000 = 25 \cdot 4320$), we have $r^2 = e^{-1} > 9/25 = (3/5)^2$, hence $r \in (3/5, 1)$ and $u^\top K_{e^{-1/2}} u = 4(e^{-1/2} - 1)(5e^{-1/2} - 3) < 0$. $\square$

*(Remark: By contrast, Cuturi (2007) proved that the exact permanent kernel $\kappa_{\mathrm{perm}}$ is positive definite for every positive definite kernel $\kappa$; on the same unit square $\{0, 1\}^2$, $\mathrm{perm}(M_{i,j})$ yields $1+r^2$ on edge diagonals, $1+r^4$ on diagonal-pair diagonals, $2r^2$ on adjacent edges and opposite diagonals, $r^2+r^4$ on opposite edges, and $r+r^3$ on edge–diagonal pairs, giving a strictly positive definite matrix at $r = 4/5$.)*

---

## 4. Extension to ALL $n \ge 2$ (Strictly PD, Strictly Positive, Unit-Diagonal, and Gaussian RBF)

**Lemma 4.1 (Continuity to block-diagonal $\mathrm{diag}(M, I_{n-2})$).** *Let $n \ge 3$ and let $M \in [c, 1]^{2 \times 2}$ with $0 < c \le 1$. Set $A(0) := \mathrm{diag}(M, I_{n-2}) \in \mathbb{R}_{\ge 0}^{n \times n}$. Suppose $\{A(t)\}_{t=1}^\infty \subset \mathbb{R}_{>0}^{n \times n}$ is any sequence of strictly positive $n \times n$ matrices converging entrywise to $A(0)$ as $t \to \infty$. Then*
$$\lim_{t \to \infty} \mathrm{perm}_{\mathrm{B}}(A(t)) = \mathrm{perm}_{\mathrm{B}}(M) = \max(M_{11} M_{22},\; M_{12} M_{21}).$$
*(For $n = 2$, $Z = \emptyset$ and the same limit holds immediately from Lemma 2.1 by continuity of $\max(ad, bc)$.)*

*Proof.* Let $P := \{1, 2\}^2 \cup \{(k, k) : 3 \le k \le n\}$ be the support of $A(0)$, and let $Z := [n]^2 \setminus P$. Notice that for every $(p, q) \in P$, $A(0)_{p,q} \in [c, 1]$. For each $t \ge 1$, let $\hat{\gamma}^{(t)} \in \Gamma_n$ attain $\min_{\gamma \in \Gamma_n} F_{\mathrm{B}}(\gamma; A(t))$ (which exists since $\Gamma_n$ is compact and $F_{\mathrm{B}}(\cdot; A(t))$ is continuous on $\Gamma_n$ for $A(t) > 0$).

First, observe that for every $\gamma \in \Gamma_n$, since $1 - \gamma_{p,q} \in [0, 1]$ implies $(1 - \gamma_{p,q})\log(1 - \gamma_{p,q}) \le 0$ and each row of $\gamma$ is a probability distribution on $n$ elements (so $-\sum_{q=1}^n \gamma_{p,q}\log\gamma_{p,q} \le \log n$), we have
$$H_{\mathrm{B}}(\gamma) \le n \log n.$$

Next, let $\beta^* \in \{I_2, \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\}$ be the $2 \times 2$ permutation matrix maximizing $\sum_{p,q=1}^2 \beta_{p,q} \log M_{p,q}$ (so $-\sum_{p,q=1}^2 \beta^*_{p,q} \log M_{p,q} = -\log \max(M_{11} M_{22}, M_{12} M_{21}) =: f^* \le 2\log(1/c)$), and set $\gamma^* := \mathrm{diag}(\beta^*, I_{n-2}) \in \Gamma_n$. Since $\gamma^*$ is a permutation matrix, $H_{\mathrm{B}}(\gamma^*) = 0$, and since $\mathrm{supp}(\gamma^*) \subseteq P$ where $A(t)_{p,q} \to A(0)_{p,q} > 0$,
$$\limsup_{t \to \infty} F_{\mathrm{B}}(\hat{\gamma}^{(t)}; A(t)) \le \lim_{t \to \infty} F_{\mathrm{B}}(\gamma^*; A(t)) = \lim_{t \to \infty} \left(-\sum_{(p,q) \in P} \gamma^*_{p,q} \log A(t)_{p,q}\right) = f^*. \qquad (*)$$

For the matching lower bound, consider any convergent subsequence $\hat{\gamma}^{(t_m)} \to \bar{\gamma} \in \Gamma_n$ (by compactness of $\Gamma_n$). Set $\mu_t := \max_{(p,q) \in Z} A(t)_{p,q} \to 0$ and $\eta_t := \max_{(p,q) \in P} A(t)_{p,q} \to \max_{(p,q) \in P} A(0)_{p,q} = 1$ (since $n \ge 3$ implies $(3, 3) \in P$ with $A(0)_{3,3} = 1$). For all $t$ large enough that $\mu_t < 1$, every $(p, q) \in Z$ satisfies $-\log A(t)_{p,q} \ge \log(1/\mu_t) > 0$, while every $(p, q) \in P$ satisfies $-\log A(t)_{p,q} \ge -\log(1 + \eta_t)$. Writing $\delta_t := \sum_{(p,q) \in Z} \hat{\gamma}^{(t)}_{p,q} \ge 0$ and using $\sum_{(p,q)\in P} \hat{\gamma}^{(t)}_{p,q} \le n$ and $H_{\mathrm{B}}(\hat{\gamma}^{(t)}) \le n \log n$,
$$F_{\mathrm{B}}(\hat{\gamma}^{(t)}; A(t)) \ge \delta_t \log(1/\mu_t) - n \log(1 + \eta_t) - n \log n.$$
Combined with $(*)$, which gives $F_{\mathrm{B}}(\hat{\gamma}^{(t)}; A(t)) \le f^* + 1$ for all sufficiently large $t$, we obtain
$$0 \le \delta_t \le \frac{f^* + 1 + n \log(1 + \eta_t) + n \log n}{\log(1/\mu_t)} \xrightarrow[t \to \infty]{} 0.$$
Hence $\bar{\gamma}_{p,q} = 0$ for every $(p, q) \in Z$. Since $\bar{\gamma} \in \Gamma_n$, for every $k \in \{3, \dots, n\}$ the only possibly nonzero entry in row $k$ is $(k, k)$, forcing $\bar{\gamma}_{k,k} = 1$; thus $\bar{\gamma} = \mathrm{diag}(\beta, I_{n-2})$ for some $\beta \in \Gamma_2$. By the $n = 2$ entropy cancellation $H_{\mathrm{B}}(\beta) = 0$ (Lemma 2.1) and $0 \log 0 = (1-1)\log(1-1) = 0$ on the $I_{n-2}$ block, $H_{\mathrm{B}}(\bar{\gamma}) = 0$. Finally, dropping the non-negative terms $-\hat{\gamma}^{(t_m)}_{p,q} \log A(t_m)_{p,q} \ge 0$ for $(p, q) \in Z$ (valid once $\mu_{t_m} < 1$) and using continuity of $H_{\mathrm{B}}$ on $\Gamma_n$ and positivity of $A(0)_{p,q}$ on $P$:
$$\liminf_{m \to \infty} F_{\mathrm{B}}(\hat{\gamma}^{(t_m)}; A(t_m)) \ge \lim_{m \to \infty} \left(-\sum_{(p,q) \in P} \hat{\gamma}^{(t_m)}_{p,q} \log A(t_m)_{p,q} - H_{\mathrm{B}}(\hat{\gamma}^{(t_m)})\right) = -\sum_{p,q=1}^2 \beta_{p,q} \log M_{p,q} \ge f^*.$$
Since every sequence has a convergent subsequence in $\Gamma_n$ whose $\liminf$ is at least $f^*$, combining with $(*)$ yields $\lim_{t \to \infty} F_{\mathrm{B}}(\hat{\gamma}^{(t)}; A(t)) = f^*$, hence $\lim_{t \to \infty} \mathrm{perm}_{\mathrm{B}}(A(t)) = e^{-f^*} = \max(M_{11} M_{22}, M_{12} M_{21})$. $\square$

**Proof of Theorem 1.**
- **Part 1 (All $n \ge 2$, rational/strictly PD/strictly positive/unit-diagonal):** Fix $n \ge 2$ and $r = 4/5$. Set $\mathcal{X} = \{0, 1\}^2 \sqcup \{z_1, \dots, z_{n-2}\}$ ($|\mathcal{X}| = n + 2$). For any $\varepsilon > 0$, define the symmetric $(n + 2) \times (n + 2)$ matrix
  $$\tilde{G}_\varepsilon := \frac{1}{1 + \varepsilon}\Bigl(\mathrm{diag}(G_r, I_{n-2}) + \varepsilon J_{n+2}\Bigr),$$
  where $J_{n+2} = \mathbf{1}\mathbf{1}^\top$ is the all-ones matrix. Since $\lambda_{\min}(\mathrm{diag}(G_r, I_{n-2})) = \min((1-r)^2, 1) = 1/25 > 0$ (Claim 3.1) and $J_{n+2} \succeq 0$, $\tilde{G}_\varepsilon$ is strictly positive definite ($\lambda_{\min}(\tilde{G}_\varepsilon) \ge \frac{1}{25(1+\varepsilon)} > 0$), strictly entrywise positive ($\min \tilde{G}_\varepsilon = \frac{\varepsilon}{1+\varepsilon} > 0$), and unit-diagonal ($(\tilde{G}_\varepsilon)_{x,x} = 1$ for all $x \in \mathcal{X}$). Define the six pairwise distinct $n$-element subsets $X_i := (a_i, b_i, z_1, \dots, z_{n-2}) \subset \mathcal{X}$ for $i = 1, \dots, 6$, where $(a_i, b_i)$ are the six pairs of Section 3. For every $(i, j) \in [6]^2$, the matrix $A_{i,j}(\varepsilon) := [(\tilde{G}_\varepsilon)_{X_{i,\alpha}, X_{j,\beta}}]_{\alpha,\beta=1}^n$ is strictly positive and converges entrywise to $\mathrm{diag}(M_{i,j}, I_{n-2})$ as $\varepsilon \to 0^+$. By Lemma 4.1, $(K^{(n)}(\varepsilon))_{i,j} = \mathrm{perm}_{\mathrm{B}}(A_{i,j}(\varepsilon)) \to (K_r)_{i,j}$ for all $i, j \in [6]$. Therefore, for $u = (1, 1, 1, 1, -2, -2)^\top$,
  $$\lim_{\varepsilon \to 0^+} u^\top K^{(n)}(\varepsilon) u = u^\top K_r u = -\frac{4}{5} < 0.$$
  Hence there exists rational $\varepsilon > 0$ (yielding a purely rational kernel $\kappa_\varepsilon$) such that $u^\top K^{(n)}(\varepsilon) u < 0$. *(For $n = 2$, no padding is needed and $G_{4/5}$ works directly; for $\varepsilon = 0$, the exact equality $\mathrm{perm}_{\mathrm{B}}(\mathrm{diag}(M_{i,j}, I_{n-2})) = \mathrm{perm}_{\mathrm{B}}(M_{i,j})$ holds immediately since $\gamma_{k,k} = 1$ for $k \ge 3$.)*

- **Part 2 (All $n \ge 2$, standard Gaussian RBF kernel on $\mathbb{R}^2$):** Fix $n \ge 2$ and let $\kappa(x, y) = \exp(-\frac{1}{2}\|x - y\|_2^2)$ on $\mathbb{R}^2$ (which is strictly positive definite, strictly positive, and unit-diagonal). For $L > 2$, set $z_k(L) := (Lk, 0) \in \mathbb{R}^2$ ($k = 1, \dots, n - 2$) and $X_i(L) := (a_i, b_i, z_1(L), \dots, z_{n-2}(L))$ using the four vertices of $\{0, 1\}^2 \subset \mathbb{R}^2$. As $L \to \infty$, every distance between two distinct elements among $z_1(L), \dots, z_{n-2}(L)$ or between a $z_k(L)$ and $\{0, 1\}^2$ is at least $L - 1 \to \infty$, so every matrix $A_{i,j}(L) = [\kappa(X_{i,\alpha}(L), X_{j,\beta}(L))]$ is strictly positive and converges entrywise to $\mathrm{diag}(M_{i,j}, I_{n-2})$ with $r = e^{-1/2}$. By Lemma 4.1 and Section 3,
  $$\lim_{L \to \infty} u^\top K^{(n)}(L) u = u^\top K_{e^{-1/2}} u = 4(e^{-1/2} - 1)(5e^{-1/2} - 3) < 0,$$
  so $u^\top K^{(n)}(L) u < 0$ for all sufficiently large $L$. *(At $n = 2$, $\{0, 1\}^2 \subset \mathbb{R}^2$ itself works directly; at $n = 3$, numerical optimization confirms $L = 3$ already achieves $u^\top K^{(3)}(3) u \approx -0.0207 < 0$.)*

- **Part 3 (Smaller $4$-subset exact integer witness at $n = 2$):** Take
  $$B = \begin{pmatrix} 0 & 1 & 2 & 3 \\ 0 & 1 & 3 & 3 \\ 0 & 2 & 3 & 0 \\ 1 & 1 & 3 & 3 \end{pmatrix}, \qquad G = B B^\top = \begin{pmatrix} 14 & 16 & 8 & 16 \\ 16 & 19 & 11 & 19 \\ 8 & 11 & 13 & 11 \\ 16 & 19 & 11 & 20 \end{pmatrix}.$$
  Then $\det(B) = 6 \ne 0$ (leading principal minors of $G$ are $14, 10, 36, 36 > 0$), so $G$ is strictly positive definite and strictly entrywise positive. On the four pairs $Y_1 = (0, 2), Y_2 = (0, 3), Y_3 = (1, 3), Y_4 = (2, 3)$, Lemma 2.1 gives
  $$K = \begin{pmatrix} 182 & 154 & 176 & 208 \\ 154 & 280 & 320 & 176 \\ 176 & 320 & 380 & 220 \\ 208 & 176 & 220 & 260 \end{pmatrix},$$
  whose leading principal minors are $182,\; 27244,\; 389200,\; -1014144 < 0$, and $v = (5, -6, 5, -4)^\top \in \mathbb{Z}^4$ satisfies $v^\top K v = -22 < 0$. Finally, for the normalized correlation kernel $\tilde{G}_{a,b} = G_{a,b} / \sqrt{G_{a,a} G_{b,b}}$, scaling invariance $\mathrm{perm}_{\mathrm{B}}(D_1 A D_2) = (\det D_1)(\det D_2)\mathrm{perm}_{\mathrm{B}}(A)$ (which follows directly from Lemma 2.1 for $n = 2$, and from $\sum_{p,q} \gamma_{p,q} (\log d_{1,p} + \log d_{2,q}) = \sum_p \log d_{1,p} + \sum_q \log d_{2,q}$ for all $n$) gives $K(\tilde{G}) = \Delta^{-1} K \Delta^{-1}$ where $\Delta = \mathrm{diag}(\sqrt{G_{a_i, a_i} G_{b_i, b_i}})$, so $(\Delta v)^\top K(\tilde{G}) (\Delta v) = v^\top K v = -22 < 0$. $\square$

---

## 5. Exact Verification

The pure-stdlib zero-float script [`verify.py`](verify.py) (using only `fractions.Fraction`, `int`, `ast`, and `sys`; zero `float`, `complex`, `random`, `numpy`, `scipy`, or `ast.Div`) verifies:
1. Exact unit-square matrix $G_{4/5}$: symmetry, strict positivity, unit diagonal, exact leading principal minors, exact Kronecker-product identity and eigenvalues $\{(9/5)^2, 9/25, 9/25, (1/5)^2\}$, all $36$ entries of $K_{4/5}$ via $\max(ad, bc)$, and $u^\top K_{4/5} u = -4/5 < 0$.
2. Exact symbolic verification of $K_r$ across five rational points $r \in \{13/20, 7/10, 3/4, 4/5, 9/10\}$ and the polynomial identity $u^\top K_r u = 4(r - 1)(5r - 3) < 0$.
3. Exact rational proof that $e < 163/60 + 7/4320 < 25/9$ (using $e = \sum_{k=0}^5 \frac{1}{k!} + \sum_{k=6}^\infty \frac{1}{k!} < \sum_{k=0}^5 \frac{1}{k!} + \frac{1}{720} \cdot \frac{1}{1 - 1/7} = \frac{163}{60} + \frac{7}{4320}$), certifying $e^{-1/2} \in (3/5, 1)$ and hence $u^\top K_{e^{-1/2}} u < 0$ for the standard Gaussian RBF kernel on $\{0, 1\}^2 \subset \mathbb{R}^2$.
4. Exact verification of the Part 1 padded matrices $\tilde{G}_\varepsilon$ for $n = 2, 3, 4, 5$ and $\varepsilon = 1/100$: symmetry, strict positivity, unit diagonal, strict positive definiteness via Sylvester's criterion (all leading principal minors $> 0$), and the spectral lower bound $\tilde{G}_\varepsilon \succeq \frac{1}{25(1+\varepsilon)} I_{n+2}$ certified by checking **all** $2^{n+2} - 1$ nonempty principal minors of $\tilde{G}_\varepsilon - \frac{1}{25(1+\varepsilon)} I_{n+2}$ are $\ge 0$.
5. Exact verification of Part 3 ($B$, $G = B B^\top$, $\det(B) = 6$, all $4$ leading principal minors of $G$ and $K$, all $16$ entries of $K$, $v^\top K v = -22 < 0$, and the scaling-invariance identity for $\tilde{G}$).
