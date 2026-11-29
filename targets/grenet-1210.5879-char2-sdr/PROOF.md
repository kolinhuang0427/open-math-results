# Proof: Exact Pfaffian Characterization & Enumeration for Characteristic-2 Multilinear Symmetric Determinantal Representations (`L1211`)

## 1. Preliminaries

Let $\mathbb{F}$ be a field of characteristic $2$, let $V_1 := \bigoplus_{i=1}^m \mathbb{F} x_i$, and let $\mathcal{R}_0 := \mathbb{F}[x_1,\dots,x_m]/\mathcal{I}_0$, where $\mathcal{I}_0 := (x_1^2,\dots,x_m^2)$. Every multilinear polynomial in $\mathbb{F}[x_1,\dots,x_m]$ projects injectively onto $\mathcal{R}_0$, and in $\mathcal{R}_0$ every homogeneous linear element $h \in V_1$ satisfies $h^2 = 0$.

---

## 2. Theorem 1: Exact Pfaffian Structure Theorem for Multilinear SDRs

For a finite-dimensional $\mathbb{F}$-vector space $U$ with ordered basis $e_1, \dots, e_n$ and an alternating $2$-form $\omega = \sum_{1 \le i < j \le n} c_{ij} e_i e_j \in \bigwedge^2 U$ (identified with the symmetric zero-diagonal matrix $C = (c_{ij})$ where $c_{ji} = c_{ij}$), define for each subset $I \subseteq [n]$ of even size $|I| = 2r$ the **characteristic-$2$ Pfaffian**
$$\operatorname{Pf}_I(\omega) := \sum_{\pi \in \mathcal{M}(I)} \prod_{\{i < j\} \in \pi} c_{ij}, \qquad \operatorname{Pf}_\emptyset(\omega) := 1,$$
where $\mathcal{M}(I)$ is the set of perfect matchings of $I$. Define the **matching-Pfaffian series** in $\Lambda(U) := \mathbb{F}[e_1,\dots,e_n]/(e_1^2,\dots,e_n^2)$ by
$$\operatorname{Pf}(\omega) := \sum_{\substack{I \subseteq [n] \\ |I| \text{ even}}} \operatorname{Pf}_I(\omega) \, e_I, \qquad e_I := \prod_{i \in I} e_i.$$

**Lemma 1 (Pfaffian Exponential Identities in Characteristic 2).** *In $\Lambda(U) = \mathbb{F}[e_1,\dots,e_n]/(e_1^2,\dots,e_n^2)$:*
1. *(Multiplicativity): For all $\omega_1, \omega_2 \in \bigwedge^2 U$, $\operatorname{Pf}(\omega_1) \cdot \operatorname{Pf}(\omega_2) = \operatorname{Pf}(\omega_1 + \omega_2)$.*
2. *(Decomposable $2$-forms): For any $a, b \in U$, letting $\omega = a b \bmod (e_1^2,\dots,e_n^2) \in \bigwedge^2 U$, we have $\operatorname{Pf}(a b) = 1 + a b$.*

*Proof.*
(1) For each even $I \subseteq [n]$, expanding $\prod_{e \in \pi} (A_e + B_e)$ in $\operatorname{Pf}_I(\omega_1 + \omega_2) = \sum_{\pi \in \mathcal{M}(I)} \prod_{e \in \pi} (A_e + B_e)$ partitions $\pi$ into a perfect matching $\pi_1 \in \mathcal{M}(S)$ (choosing $A_e$) and $\pi_2 \in \mathcal{M}(I \setminus S)$ (choosing $B_e$) over all even subsets $S \subseteq I$:
$$\operatorname{Pf}_I(\omega_1 + \omega_2) = \sum_{\substack{S \subseteq I \\ |S|\text{ even}}} \operatorname{Pf}_S(\omega_1)\,\operatorname{Pf}_{I \setminus S}(\omega_2),$$
which is the coefficient of $e_I$ in $\operatorname{Pf}(\omega_1) \cdot \operatorname{Pf}(\omega_2)$ (since $e_S e_{I \setminus S} = e_I$ for $S \cap (I \setminus S) = \emptyset$).

(2) Write $a = \sum_{i=1}^n \alpha_i e_i$ and $b = \sum_{i=1}^n \beta_i e_i$, so $c_{ij} = \alpha_i \beta_j + \alpha_j \beta_i$. For $|I| = 2r \ge 4$, expanding $\prod_{\{i<j\} \in \pi} (\alpha_i \beta_j + \alpha_j \beta_i)$ over each $\pi \in \mathcal{M}(I)$ selects an orientation $\{i \to j\}$ (term $\alpha_i \beta_j$) or $\{j \to i\}$ (term $\alpha_j \beta_i$) for every matched edge. Grouping by the $r$-subset $A \subset I$ of $\alpha$-sources and its complement $B = I \setminus A$ of $\beta$-sinks, every bijection $A \to B$ arises from a unique oriented matching $\pi$, so the coefficient of $\prod_{i \in A} \alpha_i \prod_{j \in B} \beta_j$ equals $r! \equiv 0 \pmod 2$ (as $r \ge 2$). Hence $\operatorname{Pf}_I(a b) = 0$ for all $|I| \ge 4$, so $\operatorname{Pf}(a b) = 1 + a b$. $\blacksquare$

**Theorem 1 (Exact Pfaffian Structure Theorem).** *Let $\mathbb{F}$ be a perfect field of characteristic $2$ (in particular, any finite field $\mathbb{F}_q$ with $q = 2^r$). A multilinear polynomial $P \in \mathbb{F}[x_1,\dots,x_m]$ admits an SDR over $\mathbb{F}$ if and only if $P = 0$ or there exist $\alpha \in \mathbb{F}^\times$, a linear subspace $W \subseteq V_1$ of dimension $k \in \{0,\dots,m\}$ with basis $h_1,\dots,h_k$, a linear form $\ell \in U$, and an alternating $2$-form $\omega \in \bigwedge^2 U$ (where $U \subseteq V_1$ is any fixed complement $V_1 = W \oplus U$ with basis $e_1,\dots,e_{m-k}$) such that in $\mathcal{R}_0 = \mathbb{F}[x_1,\dots,x_m]/\mathcal{I}_0$,*
$$P \equiv \alpha \cdot (h_1 \cdots h_k) \cdot (1 + \ell) \cdot \operatorname{Pf}(\omega) \pmod{\mathcal{I}_0}.$$
*Moreover, for fixed basis-complement choices per subspace $W$, the tuple $(W, \alpha, \ell, \omega)$ is uniquely determined by $P \neq 0$.*

### Proof of Theorem 1

By Theorem `thm:multilin` (`char2.tex` lines 762–802; for finite $\mathbb{F}$ directly, and for any perfect characteristic-$2$ field $\mathbb{F}$ since every element is a square), a multilinear polynomial $P \in \mathbb{F}[x_1,\dots,x_m]$ has an SDR over $\mathbb{F}$ if and only if $P$ is factorizable modulo $\mathcal{I}_0$: $P \equiv L_1 \cdots L_s \pmod{\mathcal{I}_0}$ with $L_j \in \mathbb{F} + V_1$. For $P \neq 0$, write $P$ as a product of homogeneous factors $h_1, \dots, h_k \in V_1$ and affine factors $c_j (1 + u_j)$ ($c_j \in \mathbb{F}^\times$, $u_j \in V_1$), absorbing $\prod c_j$ into $\alpha \in \mathbb{F}^\times$.

- **($\Rightarrow$):** If $h_1, \dots, h_k$ were linearly dependent, say $h_k = \sum_{i < k} \lambda_i h_i$, then $h_1 \cdots h_k = \sum_{i<k} \lambda_i h_1 \cdots h_i^2 \cdots h_{k-1} \equiv 0 \pmod{\mathcal{I}_0}$, contradicting $P \neq 0$. Hence $W := \mathrm{span}_{\mathbb{F}}(h_1,\dots,h_k)$ has dimension $k$. Fixing a complement $U$ with $V_1 = W \oplus U$, decompose each $u_j = w_j + \tilde{u}_j$ ($w_j \in W, \tilde{u}_j \in U$). Since $h_1 \cdots h_k \cdot w_j \equiv 0 \pmod{\mathcal{I}_0}$, we have
  $$h_1 \cdots h_k \cdot \prod_j (1 + u_j) \equiv h_1 \cdots h_k \cdot \prod_j (1 + \tilde{u}_j) \pmod{\mathcal{I}_0}.$$
  Next, for any $u, v \in U$, since $(u+v)uv = u^2 v + u v^2 \equiv 0 \pmod{\mathcal{I}_0}$,
  $$(1 + u)(1 + v) = 1 + u + v + uv = (1 + u + v)(1 + uv) \pmod{\mathcal{I}_0}.$$
  Repeatedly applying this identity reduces $\prod_j (1 + \tilde{u}_j)$ to $(1 + \ell) \prod_r (1 + a_r b_r)$ with $\ell = \sum_j \tilde{u}_j \in U$ and $a_r, b_r \in U$. By Lemma 1(1)–(2), $\prod_r (1 + a_r b_r) = \prod_r \operatorname{Pf}(a_r b_r) = \operatorname{Pf}(\omega)$ where $\omega = \sum_r a_r b_r \in \bigwedge^2 U$. Changing $(h_1,\dots,h_k)$ to a canonical basis of $W$ only multiplies $h_1 \cdots h_k$ by $\operatorname{perm}(A) = \det(A) \in \mathbb{F}^\times$ (in characteristic $2$), which is absorbed into $\alpha$.

- **($\Leftarrow$):** Conversely, for any $\omega = \sum_{1 \le i < j \le m-k} c_{ij} e_i e_j \in \bigwedge^2 U$, Lemma 1(1)–(2) gives $\operatorname{Pf}(\omega) = \prod_{1 \le i < j \le m-k} (1 + c_{ij} e_i e_j)$. Each factor with $c_{ij} \neq 0$ equals the product of three affine linear polynomials in $\mathcal{R}_0$:
  $$(1 + c_{ij} e_i)(1 + e_j)(1 + c_{ij} e_i + e_j) = 1 + c_{ij} e_i e_j + c_{ij} e_i^2(1 + e_j) + c_{ij} e_j^2(1 + c_{ij} e_i) \equiv 1 + c_{ij} e_i e_j \pmod{\mathcal{I}_0}.$$
  Hence $\alpha (h_1 \cdots h_k)(1 + \ell)\operatorname{Pf}(\omega)$ is a product of linear elements modulo $\mathcal{I}_0$, so $P$ admits an SDR over $\mathbb{F}$.

- **Uniqueness:** Suppose $P \equiv \alpha (h_1 \cdots h_k)(1 + \ell)\operatorname{Pf}(\omega) \equiv \alpha' (h'_1 \cdots h'_{k'})(1 + \ell')\operatorname{Pf}(\omega') \pmod{\mathcal{I}_0}$ is nonzero. In $\mathcal{R}_0$, the lowest-degree nonzero homogeneous component of $\alpha (h_1 \cdots h_k)(1 + \ell)\operatorname{Pf}(\omega)$ has degree $k$ and equals $\alpha h_1 \cdots h_k$. Thus $k = k'$ and $\alpha h_1 \cdots h_k = \alpha' h'_1 \cdots h'_k$ in the degree-$k$ subspace of $\mathcal{R}_0$ (which is naturally isomorphic to $\bigwedge^k V_1$ over characteristic $2$). Because a nonzero pure wedge $h_1 \wedge \cdots \wedge h_k$ uniquely determines its annihilator $W = \{v \in V_1 : v \cdot (h_1 \cdots h_k) \equiv 0 \pmod{\mathcal{I}_0}\}$, we obtain $W = W'$. Fixing the canonical basis $(h_1,\dots,h_k)$ of $W$ and complement $U$ then gives $\alpha = \alpha'$, and because $\{h_1 \cdots h_k e_I : I \subseteq [m-k]\}$ is $\mathbb{F}$-linearly independent in $\mathcal{R}_0$ (as $h_1,\dots,h_k, e_1,\dots,e_{m-k}$ form a basis of $V_1$), we get $(1+\ell)\operatorname{Pf}(\omega) = (1+\ell')\operatorname{Pf}(\omega')$ in $\Lambda(U)$. Extracting degree $1$ yields $\ell = \ell'$; multiplying by $(1+\ell)^{-1} = 1+\ell$ yields $\operatorname{Pf}(\omega) = \operatorname{Pf}(\omega')$, and extracting degree $2$ yields $\omega = \omega'$. $\blacksquare$

---

## 3. Theorem 2: Exact Enumeration & Doubly-Exponential Density Decay (`L1211`)

**Theorem 2.** *For every $m \ge 1$ and every finite field $\mathbb{F}_q$ ($q = 2^r$), the exact number of $m$-variable multilinear polynomials over $\mathbb{F}_q$ admitting an SDR over $\mathbb{F}_q$ is*
$$N(m, q) = 1 + (q - 1) \sum_{k=0}^{m} \begin{bmatrix} m \\ k \end{bmatrix}_q q^{\binom{m - k + 1}{2}},$$
*where $\begin{bmatrix} m \\ k \end{bmatrix}_q = \frac{\prod_{j=0}^{k-1} (q^{m-j}-1)}{\prod_{j=1}^k (q^j - 1)}$ is the $q$-binomial coefficient. Moreover, as $m \to \infty$ (with fixed $q$),*
$$\frac{N(m, q)}{q^{2^m}} = C_q (1 + o(1)) \, q^{\binom{m+1}{2} - 2^m}, \qquad C_q := (q - 1) \prod_{r=1}^\infty (1 + q^{-r}) \in (0, \infty).$$

### Proof of Theorem 2

**Exact Count.** By Theorem 1, the nonzero representable multilinear polynomials in $\mathbb{F}_q[x_1,\dots,x_m]$ are in bijection with tuples $(W, \alpha, \ell, \omega)$ where $0 \le k \le m$, $W \subseteq \mathbb{F}_q^m$ is one of the $\begin{bmatrix} m \\ k \end{bmatrix}_q$ subspaces of dimension $k$, $\alpha \in \mathbb{F}_q^\times$ has $q - 1$ choices, $\ell \in U \cong \mathbb{F}_q^{m-k}$ has $q^{m-k}$ choices, and $\omega \in \bigwedge^2 U$ has $q^{\binom{m-k}{2}}$ choices. Since $(m-k) + \binom{m-k}{2} = \binom{m-k+1}{2}$ and $P = 0$ adds $1$, summing over $k = 0,\dots,m$ yields $N(m,q)$. (For $m=1$, $N(1,q) = 1 + (q-1)(q + 1) = q^2 = q^{2^1}$; for $m=2$, $N(2,q) = 1 + (q-1)(q^3 + (q+1)q + 1) = q^4 = q^{2^2}$, explaining `char2.tex` line 1211.)

**Asymptotic Limit.** Using $k(m-k) + \binom{m-k+1}{2} = \binom{m+1}{2} - \binom{k+1}{2}$, we rewrite the $k$-th summand as
$$\begin{bmatrix} m \\ k \end{bmatrix}_q q^{\binom{m-k+1}{2}} = q^{\binom{m+1}{2} - \binom{k+1}{2}} \cdot \frac{\prod_{j=0}^{k-1} (1 - q^{-(m-j)})}{\prod_{j=1}^k (1 - q^{-j})}.$$
For every $0 \le k \le m$, the numerator product is at most $1$ and converges monotonically to $1$ as $m \to \infty$ for each fixed $k$, while the denominator $\prod_{j=1}^k (1 - q^{-j}) \ge \prod_{j=1}^\infty (1 - q^{-j}) > 0$ is bounded below independently of $k$ and $m$, and $\sum_{k=0}^\infty q^{-\binom{k+1}{2}} < \infty$. By dominated convergence,
$$\lim_{m \to \infty} \frac{N(m, q)}{q^{\binom{m+1}{2}}} = (q - 1) \sum_{k=0}^\infty \frac{q^{-\binom{k+1}{2}}}{\prod_{j=1}^k (1 - q^{-j})}.$$
Applying Euler's $q$-binomial identity $\sum_{k=0}^\infty \frac{t^k z^{\binom{k}{2}}}{\prod_{j=1}^k (1 - z^j)} = \prod_{r=0}^\infty (1 + t z^r)$ with $z = t = q^{-1}$ evaluates the infinite series to $\prod_{r=1}^\infty (1 + q^{-r}) = C_q / (q - 1)$. Dividing by $q^{2^m}$ completes the proof. $\blacksquare$
