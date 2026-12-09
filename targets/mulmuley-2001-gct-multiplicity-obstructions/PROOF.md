# No Unpadded Occurrence Obstructions for Iterated Matrix Multiplication, Matrix Powering, and Border Waring Rank

**Target:** `targets/mulmuley-2001-gct-multiplicity-obstructions` (Problem 2: Bürgisser, *Completeness classes in algebraic complexity theory*, `arXiv:2406.06217v1`, §7, line 3505; Dutta–Gesmundo–Ikenmeyer–Jindal–Lysikov, *Homogeneous Algebraic Complexity Theory and Algebraic Formulas*, ITCS 2024 / `arXiv:2311.17019`, §1, line 270; orbit-closure upgrade of Gesmundo–Ikenmeyer–Panova, *Diff. Geom. Appl.* 55 (2017), `arXiv:1611.00827`).

**Scope Note:** This document gives a complete, unconditional negative resolution of **Problem 2** of `TARGET.md` (unpadded occurrence obstructions for $\mathrm{IMM}_{n,m} = \mathrm{tr}(X_1 \cdots X_m)$ vs. $\mathrm{per}_m$). **Problem 1** of `TARGET.md` (whether GCT *multiplicity* obstructions can separate $\mathrm{VNP}$ from $\overline{\mathrm{VBP}}$) is not established here and remains open.

---

## 1. Exact Statement and Main Theorem

### 1.1 Verbatim Open Problem from the Primary Source
From Peter Bürgisser, *Completeness classes in algebraic complexity theory* (`arXiv:2406.06217v1`, §7, lines 3502–3506):
> *"Let $\mathrm{IMM}_{n,m} = \mathrm{tr}(X_1 \cdots X_m)$, where the $X_i$ are $n \times n$-matrices of independent variables. The goal is to show that the smallest $n$, for which $\mathrm{per}_m$ lies in the orbit closure of $\mathrm{IMM}_{n,m}$, grows superpolynomially in $m$. It is unknown whether the method of occurrence obstructions can achieve this. We refer to [DuttaGIJL:24] for details on this homogeneous setting."*

Equivalently, in Dutta–Gesmundo–Ikenmeyer–Jindal–Lysikov (`arXiv:2311.17019`, §1, lines 242–270), using the $(1,1)$-entry iterated matrix multiplication polynomial $\mathrm{IMM}^{\mathrm{entry}}_{n,m} = v^T X_2 \cdots X_{m-1} w$ in $2n + (m-2)n^2$ variables:
> *"There are no no-go results known for this approach."*

In both formulations, let $N \ge m^2$ be the ambient number of variables (for $n \ge m$, $N = m n^2$ for $\mathrm{IMM}_{n,m}$ and, for $m \ge 2$, $N = 2n + (m-2)n^2$ for $\mathrm{IMM}^{\mathrm{entry}}_{n,m}$), let $V = \mathbb{C}^N$, and let $\mathrm{GL}_N(\mathbb{C})$ act on $V^*$ and $\mathrm{Sym}^m V^*$ by the standard left contragredient action $(g \cdot f)(x) = f(g^{-1} x)$. View $\mathrm{per}_m \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^* \subseteq \mathrm{Sym}^m V^*$. An **occurrence obstruction** proving $\mathrm{per}_m \notin \overline{\mathrm{GL}_N \cdot \mathrm{IMM}_{n,m}}$ is a partition $\lambda \vdash dm$ (for some degree $d \ge 1$) such that the irreducible $\mathrm{GL}_N$-module $V_\lambda$ occurs with strictly positive multiplicity in $\mathbb{C}[\overline{\mathrm{GL}_N \cdot \mathrm{per}_m}]_d$ and with multiplicity zero in $\mathbb{C}[\overline{\mathrm{GL}_N \cdot \mathrm{IMM}_{n,m}}]_d$.

### 1.2 Main Result

Let $\Sigma_n^m := \sigma_n(\nu_m(\mathbb{P}^{N-1})) = \overline{\{ \varphi_1^m + \dots + \varphi_n^m : \varphi_1, \dots, \varphi_n \in V^* \}} \subseteq \mathrm{Sym}^m V^*$ denote the $n$-th secant variety of the $m$-th Veronese variety (the variety of homogeneous degree-$m$ polynomials of border Waring rank at most $n$). Let $a_\lambda(d[m]) := \mathrm{mult}_{V_\lambda}(\mathrm{Sym}^d(\mathrm{Sym}^m V))$ denote the symmetric plethysm coefficient.

**Theorem 1.1 (No Unpadded Occurrence Obstructions).**
*Set $m_0 := 20{,}000$.*
1. *For every integer $m \ge m_0$, every integer $n \ge m^{61}$, every integer $d \ge 1$, and every partition $\lambda \vdash dm$ with $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$, the irreducible $\mathrm{GL}_N$-module $V_\lambda$ occurs with strictly positive multiplicity in $\mathbb{C}[\Sigma_n^m]_d$ (for any $N \ge m^2$).*
2. *Consequently, setting $C_0 := \max_{1 \le m < m_0} \binom{m^2 + m - 1}{m}$, for **every** $m \ge 1$, every $n \ge C_0 m^{61}$, every $d \ge 1$, every homogeneous degree-$m$ polynomial $f \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^*$ (in particular $f = \mathrm{per}_m$), and every partition $\lambda \vdash dm$:*
   $$\mathrm{mult}_{V_\lambda}\big(\mathbb{C}[\overline{\mathrm{GL}_N \cdot f}]_d\big) > 0 \;\Longrightarrow\; \mathrm{mult}_{V_\lambda}\big(\mathbb{C}[\Sigma_n^m]_d\big) > 0.$$
3. *In particular, for every $m \ge 2$ and $n \ge C_0 m^{61}$, there are **no occurrence obstructions** separating $\mathrm{per}_m$ (or any $f \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^*$) from:*
   - *$\Sigma_n^m$ (unpadded border Waring rank $\le n$),*
   - *$\overline{\mathrm{GL}_{n^2} \cdot \mathrm{Pow}_n^m}$ where $\mathrm{Pow}_n^m = \mathrm{tr}(X^m)$ (upgrading Gesmundo–Ikenmeyer–Panova 2017 from orbit to orbit closure),*
   - *$\overline{\mathrm{GL}_{m n^2} \cdot \mathrm{IMM}_{n,m}}$ where $\mathrm{IMM}_{n,m} = \mathrm{tr}(X_1 \cdots X_m)$ (resolving Bürgisser `arXiv:2406.06217` §7, l. 3505 in the negative),*
   - *$\overline{\mathrm{GL}_{2n + (m-2)n^2} \cdot \mathrm{IMM}^{\mathrm{entry}}_{n,m}}$ (resolving the no-go question of `DGIJL24` §1, l. 270 in the negative).*
   *(At $m = 1$, $\Sigma_n^1 = \overline{\mathrm{GL}_{n^2} \cdot \mathrm{Pow}_n^1} = \overline{\mathrm{GL}_{n^2} \cdot \mathrm{IMM}_{n,1}} = V^*$ for all $n \ge 1$, so the first three bullets hold trivially for $m = 1$ as well, while $\mathrm{IMM}^{\mathrm{entry}}_{n,m}$ is defined for $m \ge 2$.)*

*Therefore, the method of occurrence obstructions cannot prove even an $\Omega(m^{61})$ lower bound (let alone a superpolynomial lower bound) on the smallest $n$ for which $\mathrm{per}_m \in \overline{\mathrm{GL} \cdot \mathrm{IMM}_{n,m}}$, $\mathrm{per}_m \in \overline{\mathrm{GL} \cdot \mathrm{Pow}_n^m}$, or $\underline{R}(\mathrm{per}_m) \le n$.*

### 1.3 Why Padding-Free Fails Naive `BIP19` Extensions, and Our Proof Overview
In the padded setting of Bürgisser–Ikenmeyer–Panova (`BIP19`, *J. Amer. Math. Soc.* 32 (2019), 163–193), padding $t^{n-m}\mathrm{per}_m$ forces every relevant partition $\lambda \vdash dn$ to satisfy $|\bar\lambda| = |\lambda| - \lambda_1 \le m d$ (an enormous first row) and allows raising the inner degree $n \ge m^{25} \gg m^2$. Without padding, the inner degree is fixed at $m$, partitions can be full rectangles $m^2 \times w$ with zero first-row slack, and `BIP19`'s single-column building blocks $(b \times 1) + (K \times i) + (1 \times j)$ actually **vanish identically** for all $i, j \ge 0$ whenever $K = 2, b > m$ or $K = 3, b > \binom{m+1}{2}$ (because the Jacobian quotient $\mathrm{Sym}^{m-1}(\mathbb{C}^K)^* / J_{m-1}(f)$ has dimension $\binom{K+m-2}{K-1} - K$).

We overcome all of these unpadded obstructions via four completely self-contained ingredients:
1. **$K$-Row Tail-Saturation Theorem (Section 2, Theorem 2.2):** Generalizing polarization (`BIP19` Prop. 3.2) and outer degree lifting (`BIP19` Prop. 5.6), we prove in 10 lines that every nonzero $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V)$ is nonvanishing on $\Sigma_n^m$ whenever $n \ge \binom{K + m - 1}{K - 1} + \sum_{i = K + 1}^{m^2} \lambda_i$. Setting $K_0 = 60$ eliminates every small-row pathology ($K \le 60$) at once, preserving full multiplicities, and forces any remaining partition $\lambda$ to have a huge column multiplicity $c_K \ge n / m^4$ at some height $K \in \{61, \dots, m^2\}$.
2. **Closed-Form Rectangle Generators for All $m \ge 3$ (Section 3, Theorem 3.1):** Pulling back Howe's fundamental invariant $F_{2m, k}$ along the squaring map $q \mapsto q^2$, we prove the exact closed-form identity
   $$\big\langle F_{2m, k}, \, \big((X_1^m + \dots + X_k^m)^2\big)^{\otimes k} \big\rangle = (k!)^2 \left(\frac{(-1)^{m+1} 2}{\binom{2m}{m}}\right)^k \binom{(-1)^{m+1}\frac{1}{2}\binom{2m}{m}}{k},$$
   which is nonzero for all $1 \le k \le m^2$ and all $m \ge 3$ (since $\frac{1}{2}\binom{2m}{m} > m^2$). Thus $(2k, k \times 2m)$ lies in the occurrence semigroup $\mathcal{S}(\Sigma_k^m)$ for all $m \ge 3$ and $1 \le k \le m^2$.
3. **Exact $U(K) \times U(t)$ Weyl Branching Identity (Section 4.1, Lemma 4.1):** For any partition $\tilde\rho = (\mu, \tau)$ of length $\le K + t$ with $\mu = (\mu_1, \dots, \mu_K)$, $\tau = (\tau_1, \dots, \tau_t)$, $\mu_K \ge \tau_1$, we prove the exact integral identity
   $$a_{(\mu, \tau)}(d[m]) = \frac{1}{K! \, t!} \int_{T_K \times T_t} \chi_{d, m}(u, w) \prod_{a=1}^K \prod_{b=1}^t \Big(1 - \frac{w_b}{u_a}\Big) \, \overline{s_\mu(u)} |\Delta(u)|^2 \, \overline{s_\tau(w)} |\Delta(w)|^2 \, d\mu(u) d\mu(w).$$
4. **Effective Saddle-Point Plethysm Positivity (Section 4.2–4.5, Theorem 4.5):** After peeling off multiples of $(k \times 2m)$ from $\lambda$, we are left with $\tilde\rho = \sigma + B \cdot (K \times 2m)$ of degree $d \in [m^{20}, 2 m^{20}]$ with $K \ge 61$ and $|\sigma| \le 2 m^5$. Because $K \ge 61$ ensures $M = \binom{K + m - 1}{m} \gg d^2$ (Poisson regime $r = d/M \ll 1$) while $r D = \frac{dm}{K+m-1} \gg |\sigma|^3$, an explicit, completely non-asymptotic saddle-point analysis of the exact Weyl integral establishes $a_{\tilde\rho}(d[m]) > 0$ for all $m \ge m_0 = 20{,}000$. By Proposition 2.1 ($d \le n$), $\tilde\rho$ occurs in $\mathbb{C}[\Sigma_n^m]_d$, and the semigroup property yields $\lambda \in \mathcal{S}_d(\Sigma_n^m)$.

---

## 2. Preliminaries, Nesting, and $K$-Row Tail-Saturation

### 2.1 Nesting of Varieties and the Occurrence Semigroup
Let $N \ge m^2$ and $V = \mathbb{C}^N$ with basis $e_1, \dots, e_N$ and dual basis $X_1, \dots, X_N \in V^*$. We identify $\mathbb{C}[\mathrm{Sym}^m V^*]_d \cong \mathrm{Sym}^d(\mathrm{Sym}^m V)$ via the standard $\mathrm{GL}_N$-invariant contraction pairing $\langle \cdot, \cdot \rangle$ on $(\mathrm{Sym}^m V)^{\otimes d} \times (\mathrm{Sym}^m V^*)^{\otimes d}$, so $h \in \mathrm{Sym}^d(\mathrm{Sym}^m V)$ evaluates on $p \in \mathrm{Sym}^m V^*$ by $p \mapsto \langle h, p^{\otimes d} \rangle$.

For any $\mathrm{GL}_N$-stable irreducible affine cone $Z \subseteq \mathrm{Sym}^m V^*$, let
$$\mathcal{S}(Z) := \Big\{ (d, \lambda) \in \mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 0}^N : \lambda \vdash dm, \;\; \mathrm{mult}_{V_\lambda}\big(\mathbb{C}[Z]_d\big) > 0 \Big\}.$$
A partition $\lambda \vdash dm$ lies in $\mathcal{S}_d(Z)$ if and only if there exists a highest weight vector $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V)$ (i.e., invariant under the upper unitriangular subgroup $U_N \subset \mathrm{GL}_N$ and of diagonal weight $\lambda$) that does not vanish identically on $Z$. Since $Z$ is irreducible, the product of two nonvanishing highest weight vectors of weights $\lambda^{(1)}, \lambda^{(2)}$ and degrees $d_1, d_2$ is a nonvanishing highest weight vector of weight $\lambda^{(1)} + \lambda^{(2)}$ and degree $d_1 + d_2$. Hence **$\mathcal{S}(Z)$ is a subsemigroup of $\mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 0}^N$**.

**Lemma 2.0 (Nested Orbit Closures and Variable Bound).**
1. *For all $m \ge 2$ and $n \ge m$: $\Sigma_n^m$ is an irreducible $\mathrm{GL}_N$-invariant cone contained in $\overline{\mathrm{GL}_{n^2} \cdot \mathrm{Pow}_n^m}$ (for $N = n^2$), in $\overline{\mathrm{GL}_{m n^2} \cdot \mathrm{IMM}_{n,m}}$ (for $N = m n^2$), and in $\overline{\mathrm{GL}_{2n + (m-2)n^2} \cdot \mathrm{IMM}^{\mathrm{entry}}_{n,m}}$ (for $N = 2n + (m-2)n^2$).*
2. *For any $f \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^* \subseteq \mathrm{Sym}^m V^*$, if $\mathrm{mult}_{V_\lambda}(\mathbb{C}[\overline{\mathrm{GL}_N \cdot f}]_d) > 0$, then $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$.*
3. *If $n \ge \binom{m^2 + m - 1}{m}$, then $\Sigma_n^m$ contains $\mathrm{Sym}^m(\mathbb{C}^{m^2})^*$, so every $\lambda \vdash dm$ with $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$ lies in $\mathcal{S}_d(\Sigma_n^m)$.*

*Proof.*
(1) $\Sigma_n^m$ is the closure of the image of the polynomial map $(V^*)^n \to \mathrm{Sym}^m V^*$, $(\varphi_1, \dots, \varphi_n) \mapsto \sum_{i=1}^n \varphi_i^m$, hence is irreducible and $\mathrm{GL}_N$-invariant. Setting $X = \mathrm{diag}(\varphi_1, \dots, \varphi_n)$ gives $\mathrm{Pow}_n^m(X) = \mathrm{tr}(X^m) = \sum_{i=1}^n \varphi_i^m$. Setting $X_1 = \dots = X_m = \mathrm{diag}(\varphi_1, \dots, \varphi_n)$ gives $\mathrm{IMM}_{n,m}(X_1, \dots, X_m) = \sum_{i=1}^n \varphi_i^m$. Setting $v = w = (\varphi_1, \dots, \varphi_n)^T$ and $X_2 = \dots = X_{m-1} = \mathrm{diag}(\varphi_1, \dots, \varphi_n)$ gives $\mathrm{IMM}^{\mathrm{entry}}_{n,m} = \sum_{i=1}^n \varphi_i^m$. Each substitution is a homogeneous linear specialization, hence lies in the $\mathrm{GL}_N$-orbit closure (since $\overline{\mathrm{GL}_N \cdot q} = \overline{\mathrm{End}_N \cdot q}$).

(2) Since $f$ depends only on $X_1, \dots, X_{m^2}$, the closure $\overline{\mathrm{GL}_N \cdot f}$ is contained in the subspace variety $\mathrm{Sub}_{m^2}(\mathrm{Sym}^m V^*) = \overline{\mathrm{GL}_N \cdot \mathrm{Sym}^m(\mathbb{C}^{m^2})^*}$ of forms depending on at most $m^2$ linear forms. Under the diagonal torus $h_t := \mathrm{diag}(1, \dots, 1, t, \dots, t)$ (with $m^2$ ones and $N - m^2$ entries $t$), every element of $\mathrm{Sym}^m(\mathbb{C}^{m^2})^*$ has $h_t$-weight $0$, whereas in any irreducible $\mathrm{GL}_N$-module $V_\lambda \subseteq \mathrm{Sym}^d(\mathrm{Sym}^m V)$ with $\ell(\lambda) > m^2$, strict column increase of semistandard Young tableaux of shape $\lambda$ forces every weight vector in $V_\lambda$ to have strictly positive $h_t$-weight at least $\sum_{i > m^2} \lambda_i \ge 1$. By $\mathrm{GL}_N$-invariance of the contraction pairing, every vector in $V_\lambda$ vanishes identically on $\mathrm{Sym}^m(\mathbb{C}^{m^2})^*$, hence (since $V_\lambda$ is $\mathrm{GL}_N$-stable) on $\mathrm{GL}_N \cdot \mathrm{Sym}^m(\mathbb{C}^{m^2})^*$ and its closure $\mathrm{Sub}_{m^2}(\mathrm{Sym}^m V^*) \supseteq \overline{\mathrm{GL}_N \cdot f}$ (cf. `BIP19`, `arXiv:1604.06431v3`, §1(a) / Theorem 2.1). Thus every $V_\lambda$ occurring in $\mathbb{C}[\overline{\mathrm{GL}_N \cdot f}]_d$ satisfies $\ell(\lambda) \le m^2$, and surjectivity of $\mathrm{Sym}^d(\mathrm{Sym}^m V) \twoheadrightarrow \mathbb{C}[\overline{\mathrm{GL}_N \cdot f}]_d$ gives $a_\lambda(d[m]) > 0$.

(3) Over $\mathbb{C}$, the $m$-th powers $\{ \varphi^m : \varphi \in (\mathbb{C}^{m^2})^* \}$ span $\mathrm{Sym}^m(\mathbb{C}^{m^2})^*$. Extracting a basis of size $\dim \mathrm{Sym}^m(\mathbb{C}^{m^2})^* = \binom{m^2 + m - 1}{m} \le n$ shows every $p \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^*$ is a sum of at most $n$ $m$-th powers, so $\mathrm{Sym}^m(\mathbb{C}^{m^2})^* \subseteq \Sigma_n^m$. Any nonzero $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m \mathbb{C}^{m^2})$ (which exists iff $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$) cannot vanish on $\mathrm{Sym}^m(\mathbb{C}^{m^2})^*$, hence cannot vanish on $\Sigma_n^m$. $\square$

### 2.2 Polarization and Small-Degree Saturation

**Lemma 2.1 (Polarization; cf. `BIP19` Lemma 3.1).**
*Let $W$ be a complex vector space, let $F : W \to \mathbb{C}$ be a homogeneous polynomial of degree $s \ge 1$, and let $w_1, \dots, w_R \in W$ satisfy $F(w_1 + \dots + w_R) \ne 0$. Then there exist a subset $J \subseteq \{1, \dots, R\}$ of size $|J| \le s$ and scalars $(c_r)_{r \in J} \subset \mathbb{C}$ such that $F(\sum_{r \in J} c_r w_r) \ne 0$.*

*Proof.* Let $\widetilde{F} : W^s \to \mathbb{C}$ be the unique symmetric $s$-linear polarization of $F$, so $F(w) = \widetilde{F}(w, \dots, w)$. Expanding $0 \ne F(\sum_{r=1}^R w_r) = \sum_{1 \le r_1, \dots, r_s \le R} \widetilde{F}(w_{r_1}, \dots, w_{r_s})$, there exists a tuple $(r_1, \dots, r_s) \in [R]^s$ with $\widetilde{F}(w_{r_1}, \dots, w_{r_s}) \ne 0$. Set $J := \{r_1, \dots, r_s\}$; then $|J| \le s$. For indeterminates $(c_r)_{r \in J}$, the coefficient of the monomial $\prod_{i=1}^s c_{r_i}$ in the polynomial $F(\sum_{r \in J} c_r w_r)$ is a positive integer multiple of $\widetilde{F}(w_{r_1}, \dots, w_{r_s}) \ne 0$. Hence this polynomial is not identically zero, so there exist scalars $(c_r)_{r \in J} \subset \mathbb{C}$ with $F(\sum_{r \in J} c_r w_r) \ne 0$. $\square$

**Proposition 2.1 (Small-Degree Saturation; cf. `BIP19` Prop. 3.2).**
*For every $m \ge 1$, $d \le n$, and every $\lambda \vdash dm$ with $\ell(\lambda) \le N$, $\mathrm{mult}_{V_\lambda}(\mathbb{C}[\Sigma_n^m]_d) = a_\lambda(d[m])$. In particular, if $d \le n$ and $a_\lambda(d[m]) > 0$, then $(d, \lambda) \in \mathcal{S}(\Sigma_n^m)$.*

*Proof.* Let $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V)$ be nonzero, viewed as a homogeneous degree-$d$ polynomial $F(p) = \langle h, p^{\otimes d} \rangle$ on $W = \mathrm{Sym}^m V^*$. Since $\{ \varphi^m : \varphi \in V^* \}$ spans $\mathrm{Sym}^m V^*$ and $F \not\equiv 0$, there exist $\varphi_1, \dots, \varphi_R \in V^*$ with $F(\varphi_1^m + \dots + \varphi_R^m) \ne 0$. By Lemma 2.1, there exist $J \subseteq [R]$ with $|J| \le d \le n$ and $c_r \in \mathbb{C}$ with $F(\sum_{r \in J} c_r \varphi_r^m) \ne 0$. Setting $\psi_r := c_r^{1/m} \varphi_r \in V^*$, we have $p := \sum_{r \in J} \psi_r^m \in \Sigma_n^m$ and $\langle h, p^{\otimes d} \rangle \ne 0$. Thus the restriction map $\mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V) \to \mathrm{HWV}_\lambda(\mathbb{C}[\Sigma_n^m]_d)$ is injective (hence an isomorphism). $\square$

### 2.3 The $K$-Row Tail-Saturation Theorem

**Theorem 2.2 ($K$-Row Tail-Saturation).**
*Let $m, d \ge 1$, $1 \le L \le N$, and $\lambda = (\lambda_1, \dots, \lambda_L) \vdash dm$ with $\ell(\lambda) \le L$. For any integer $K \in \{0, 1, \dots, L\}$, set*
$$S_K(\lambda) := \sum_{i = K + 1}^{L} \lambda_i.$$
*If $n \ge \binom{K + m - 1}{K - 1} + S_K(\lambda)$ (where $\binom{m-1}{-1} := 0$ for $K = 0$), then every nonzero highest weight vector $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V)$ is nonvanishing on $\Sigma_n^m$. In particular, $\mathrm{mult}_{V_\lambda}(\mathbb{C}[\Sigma_n^m]_d) = a_\lambda(d[m])$.*

*Proof.* The case $K = 0$ is weaker than Proposition 2.1 since $S_0(\lambda) = dm \ge d$, so assume $K \ge 1$. Decompose $V = U \oplus W$ where $U = \mathrm{span}(e_1, \dots, e_K)$ and $W = \mathrm{span}(e_{K+1}, \dots, e_N)$, with dual decomposition $V^* = U^* \oplus W^*$ where $U^* = \mathrm{span}(X_1, \dots, X_K)$ and $W^* = \mathrm{span}(X_{K+1}, \dots, X_N)$. Then
$$\mathrm{Sym}^m V^* = \mathrm{Sym}^m U^* \oplus \mathcal{W}_+, \qquad \mathcal{W}_+ := \bigoplus_{j = 1}^{m} \mathrm{Sym}^{m - j} U^* \otimes \mathrm{Sym}^j W^*.$$
Let $h \in \mathrm{HWV}_\lambda(\mathrm{Sym}^d \mathrm{Sym}^m V)$ be nonzero, and consider the diagonal torus element $g_t := \mathrm{diag}(\underbrace{1, \dots, 1}_K, \underbrace{t, \dots, t}_{N - K}) \in \mathrm{GL}_N(\mathbb{C})$. Since $h$ has weight $\lambda$ (with $\lambda_i = 0$ for $i > L$), $g_t \cdot h = t^{S_K(\lambda)} h$.

For any $p_0 \in \mathrm{Sym}^m U^*$ and $p_+ \in \mathcal{W}_+$, expand
$$F_{p_0}(p_+) := \langle h, \, (p_0 + p_+)^{\otimes d} \rangle = \sum_{s = 0}^{d} \binom{d}{s} \langle h, \, p_0^{\otimes (d - s)} \otimes p_+^{\otimes s} \rangle.$$
Under the contragredient left action $(g_t \cdot f)(x) = f(g_t^{-1} x)$, we have $g_t \cdot X_i = X_i$ for $i \le K$ and $g_t \cdot X_i = t^{-1} X_i$ for $i > K$. Thus every monomial in $p_0 \in \mathrm{Sym}^m U^*$ has $g_t$-weight $0$, while every monomial in $p_+ \in \mathcal{W}_+$ contains $j \ge 1$ factors from $W^*$ and hence has $g_t$-weight $-j \le -1$. Consequently, $p_0^{\otimes (d - s)} \otimes p_+^{\otimes s}$ is a sum of $g_t$-weight vectors of weight $-r$ with $r \ge s$. Since $h$ has $g_t$-weight $S := S_K(\lambda)$, $\mathrm{GL}_N$-invariance of the contraction pairing gives $\langle h, q \rangle = \langle g_t \cdot h, g_t \cdot q \rangle = t^{S - r} \langle h, q \rangle$ for any $g_t$-weight-$(-r)$ tensor $q$, forcing $\langle h, q \rangle = 0$ whenever $r \ne S$. In particular, whenever $s > S$ (so $r \ge s > S$), we obtain $\langle h, p_0^{\otimes (d - s)} \otimes p_+^{\otimes s} \rangle = 0$. Thus, for every fixed $p_0 \in \mathrm{Sym}^m U^*$, $F_{p_0}(p_+)$ is a polynomial in $p_+ \in \mathcal{W}_+$ of total degree at most $S$:
$$F_{p_0}(p_+) = \sum_{s = 0}^{\min(d, S)} F_{p_0, s}(p_+), \qquad F_{p_0, s}(p_+) := \binom{d}{s} \langle h, \, p_0^{\otimes (d - s)} \otimes p_+^{\otimes s} \rangle.$$

Since $h \ne 0$, the function $(p_0, p_+) \mapsto F_{p_0}(p_+)$ is not identically zero on $\mathrm{Sym}^m U^* \oplus \mathcal{W}_+$. Fix $p_0 \in \mathrm{Sym}^m U^*$ such that $F_{p_0} \not\equiv 0$ on $\mathcal{W}_+$, and let $s^* \in \{0, 1, \dots, \min(d, S)\}$ be the largest index with $F_{p_0, s^*} \not\equiv 0$.
- If $s^* = 0$, then $\langle h, p_0^{\otimes d} \rangle = F_{p_0}(0) = F_{p_0, 0} \ne 0$. Since $p_0 \in \mathrm{Sym}^m U^*$ is a linear combination of at most $\dim \mathrm{Sym}^m U^* = \binom{K + m - 1}{K - 1} \le n$ $m$-th powers of forms in $U^*$, we have $p_0 \in \Sigma_n^m$ and we are done.
- If $s^* \ge 1$, let $\pi_+ : \mathrm{Sym}^m V^* \to \mathcal{W}_+$ be the linear projection along $\mathrm{Sym}^m U^*$. For any $\psi \in V^*$, write $\psi = \psi_U + \psi_W$ ($\psi_U \in U^*, \psi_W \in W^*$); then $q(\psi) := \pi_+(\psi^m) = \psi^m - \psi_U^m \in \mathcal{W}_+$. Since $\{ \psi^m : \psi \in V^* \}$ spans $\mathrm{Sym}^m V^*$, the set $\{ q(\psi) : \psi \in V^* \}$ spans $\mathcal{W}_+$. Because $F_{p_0, s^*}$ is a nonzero homogeneous polynomial of degree $s^*$ on $\mathcal{W}_+$, there exist $\psi_1, \dots, \psi_R \in V^*$ with $F_{p_0, s^*}(\sum_{r=1}^R q(\psi_r)) \ne 0$. By Lemma 2.1, there exist $J \subseteq [R]$ with $|J| \le s^* \le S$ and scalars $c_r \in \mathbb{C}$ such that, setting $Q := \sum_{r \in J} c_r q(\psi_r) \in \mathcal{W}_+$, we have $F_{p_0, s^*}(Q) \ne 0$.

Now consider the univariate polynomial $\Lambda(z) := F_{p_0}(z Q) = \sum_{s = 0}^{s^*} z^s F_{p_0, s}(Q)$. Its leading coefficient $F_{p_0, s^*}(Q)$ is nonzero, so there exists $z_0 \in \mathbb{C}^*$ such that $F_{p_0}(z_0 Q) \ne 0$. Set $p := p_0 + z_0 Q$; then $\langle h, p^{\otimes d} \rangle = F_{p_0}(z_0 Q) \ne 0$, and
$$p = \underbrace{\Big(p_0 - z_0 \sum_{r \in J} c_r \psi_{r, U}^m\Big)}_{\in\, \mathrm{Sym}^m U^*} \;+\; \sum_{r \in J} \big((z_0 c_r)^{1/m} \psi_r\big)^m.$$
The first term lies in $\mathrm{Sym}^m U^*$, hence is a sum of at most $\dim \mathrm{Sym}^m U^* = \binom{K + m - 1}{K - 1}$ $m$-th powers; the second term is a sum of $|J| \le S_K(\lambda)$ $m$-th powers. Therefore $p \in \Sigma_n^m$ for every $n \ge \binom{K + m - 1}{K - 1} + S_K(\lambda)$, completing the proof. $\square$

---

## 3. Closed-Form Rectangle Generators for All $m \ge 3$

We construct explicit rectangular elements $(2k, k \times 2m) \in \mathcal{S}(\Sigma_k^m)$ uniformly for every $m \ge 3$ (both even and odd) and every $1 \le k \le m^2$.

Let $k \ge 1$ and $m \ge 1$, and let $F_{2m, k} \in \mathrm{HWV}_{k \times 2m}(\mathrm{Sym}^k \mathrm{Sym}^{2m} \mathbb{C}^k)$ be Howe's fundamental $\mathrm{SL}_k$-invariant (`BIP19`, `arXiv:1604.06431v3`, §4(b) & Corollary 4.8), defined explicitly as $F_{2m, k} := v_T$ for the tableau $T$ of shape $k \times 2m$ in which every box in row $r \in \{1, \dots, k\}$ is labeled $r$. Concretely, if $p \in \mathrm{Sym}^{2m}(\mathbb{C}^k)^*$ is written as a symmetric tensor in $((\mathbb{C}^k)^*)^{\otimes 2m}$, then by `BIP19` Theorem 4.7,
$$\langle F_{2m, k}, \, p^{\otimes k} \rangle = \Big\langle \bigotimes_{c=1}^{2m} (e_1 \wedge \dots \wedge e_k), \;\; \text{rearranged } p^{\otimes k} \Big\rangle,$$
where the $r$-th tensor copy of $p$ supplies the $2m$ entries of row $r$ across the $2m$ columns $c = 1, \dots, 2m$ (normalized so that $\langle F_{2m, k}, (\sum_{i=1}^k c_i X_i^{2m})^{\otimes k} \rangle = k! \, c_1 \cdots c_k$).

Consider the $\mathrm{GL}_k$-equivariant quadratic map $\Phi : \mathrm{Sym}^m(\mathbb{C}^k)^* \to \mathrm{Sym}^{2m}(\mathbb{C}^k)^*$, $q \mapsto q^2$. Its pullback $H_{m, k}(q) := \langle F_{2m, k}, (q^2)^{\otimes k} \rangle$ is a $\mathrm{GL}_k$-highest weight vector of degree $2k$ and weight $k \times 2m$ in $\mathrm{Sym}^{2k}(\mathrm{Sym}^m \mathbb{C}^k)$.

**Theorem 3.1 (Closed-Form Evaluation of $H_{m, k}$ on Power Sums).**
*For all integers $k \ge 1$ and $m \ge 1$, let $q := X_1^m + \dots + X_k^m \in \mathrm{Sym}^m(\mathbb{C}^k)^*$ and $C := \binom{2m}{m}$. Then:*
$$H_{m, k}(q) = \big\langle F_{2m, k}, \, (q^2)^{\otimes k} \big\rangle = (k!)^2 \left(\frac{(-1)^{m+1} 2}{C}\right)^k \binom{(-1)^{m+1} \frac{C}{2}}{k}.$$
*In particular, for every $m \ge 3$ and every $1 \le k \le m^2$, $H_{m, k}(q) \ne 0$, and hence $(2k, k \times 2m) \in \mathcal{S}(\Sigma_k^m)$.*

*Proof.* Expand $q^2 = \sum_{(a, b) \in [k]^2} X_a^m X_b^m$, where $X_a^m X_b^m \in \mathrm{Sym}^{2m}(\mathbb{C}^k)^*$ is represented as the symmetric tensor
$$X_a^m X_b^m = \frac{1}{C} \sum_{\substack{A \subseteq [2m] \\ |A| = m}} \bigotimes_{c=1}^{2m} Y_c(a, b; A), \qquad Y_c(a, b; A) := \begin{cases} X_a & c \in A, \\ X_b & c \notin A. \end{cases}$$
(Note this formula holds identically when $a = b$ as well, since all $C$ summands equal $X_a^{\otimes 2m}$.) Expanding $(q^2)^{\otimes k}$ gives
$$H_{m, k}(q) = \sum_{\mathbf{p} = ((a_1, b_1), \dots, (a_k, b_k)) \in ([k]^2)^k} \frac{1}{C^k} \sum_{\substack{A_1, \dots, A_k \subseteq [2m] \\ |A_r| = m}} \prod_{c=1}^{2m} \det\big(Y_c(a_1, b_1; A_1), \dots, Y_c(a_k, b_k; A_k)\big).$$

Fix a tuple of ordered pairs $\mathbf{p} = ((a_1, b_1), \dots, (a_k, b_k))$. In every column $c \in [2m]$, the determinant is nonzero if and only if the $k$ symbols appearing in column $c$ form a permutation of $[k]$, in which case it equals the sign of that permutation. Summing the symbol counts over all $2m$ columns shows that each symbol $i \in [k]$ must appear exactly $2m$ times in total across the $k$ rows, i.e., **each $i \in [k]$ must appear exactly twice in the multiset $\{a_1, b_1, \dots, a_k, b_k\}$**.

Consider the bipartite $2$-regular multigraph $G(\mathbf{p})$ with vertex set $R \sqcup S$, where $R = [k]$ (the rows) and $S = [k]$ (the symbols), and each row $r \in R$ has two edges connecting $r$ to $a_r$ and $b_r$ (forming a double edge if $a_r = b_r$). Since every vertex in $R$ and every vertex in $S$ has degree $2$, $G(\mathbf{p})$ decomposes uniquely into vertex-disjoint alternating cycles of lengths $2 L_1, \dots, 2 L_s$ ($\sum L_j = k$), where a component of size $L \ge 1$ consists of $L$ rows $R_0 \subseteq R$ and $L$ symbols $S_0 \subseteq S$.

Analyze the contribution of a single component $(R_0, S_0)$ of size $L$:
- **Case $L = 1$:** The unique row $r \in R_0$ has $(a_r, b_r) = (i, i)$ for the unique symbol $i \in S_0$. Every choice of $A_r$ places $i$ in row $r$ of every column; the factor $C / C = 1$, and there is $1$ ordered pair $(i, i)$.
- **Case $L \ge 2$:** Relabel $R_0 = \{r_1, \dots, r_L\}$ and $S_0 = \{i_1, \dots, i_L\}$ so that row $r_j$ carries the unordered pair $\{i_j, i_{j+1}\}$ (indices mod $L$). In each column $c \in [2m]$, the $L$ rows of $R_0$ must map bijectively onto $S_0$. Since the edges of $G(\mathbf{p})|_{R_0 \cup S_0}$ form a single $2L$-cycle, there are **exactly two** perfect matchings between $R_0$ and $S_0$:
  - $M_+$: row $r_j \mapsto i_j$ for all $j = 1, \dots, L$;
  - $M_-$: row $r_j \mapsto i_{j+1}$ for all $j = 1, \dots, L$.
  These two matchings differ by an $L$-cycle, hence their signs differ by $(-1)^{L - 1}$. Let $T_+ \subseteq [2m]$ be the set of columns choosing $M_+$ and $T_- = [2m] \setminus T_+$ be the set of columns choosing $M_-$. For each row $r_j$, symbol $i_j$ appears $|T_+|$ times and symbol $i_{j+1}$ appears $|T_-|$ times. Because $|A_{r_j}| = m$, we must have $|T_+| = |T_-| = m$, which uniquely determines $A_{r_1}, \dots, A_{r_L}$ from $T_+$! There are exactly $C = \binom{2m}{m}$ choices for $T_+$, and every such choice produces the **same** product of column signs on $(R_0, S_0)$:
  $$\sigma_0^{2m} \cdot \big((-1)^{L - 1}\big)^m = (-1)^{m(L - 1)},$$
  where $\sigma_0 \in \{\pm 1\}$ is the sign of $M_+$ (so $\sigma_0^{2m} = +1$). Dividing by $C^L$, each valid tuple $\mathbf{p}$ on the component contributes $\frac{C}{C^L} (-1)^{m(L-1)} = (-1)^{m(L-1)} C^{-(L-1)}$.

Now count the number of tuples $\mathbf{p}|_{R_0}$ realizing a connected $2L$-cycle on fixed $L$-element subsets $R_0, S_0$:
- For $L = 1$: $1$ tuple, weight $w_1 := 1$.
- For $L = 2$: both rows in $R_0$ carry the unordered pair $S_0 = \{i_1, i_2\}$; each row has $2$ orderings $(i_1, i_2)$ or $(i_2, i_1)$, giving $2^2 = 4$ tuples, so total weight $w_2 := 4 (-1)^m C^{-1}$.
- For $L \ge 3$: there are $\frac{(L - 1)!}{2}$ undirected cyclic orders of $S_0$, $L!$ bijections from the $L$ cycle edges to the $L$ labeled rows $R_0$, and $2^L$ choices of ordering $(a_r, b_r)$ vs $(b_r, a_r)$ for each row $r \in R_0$, giving total weight
  $$w_L := \frac{L! \, (L - 1)!}{2} \cdot 2^L \cdot (-1)^{m(L - 1)} C^{-(L - 1)} = (L!)^2 \cdot \frac{(-1)^{m(L - 1)} \, 2^{L - 1}}{L \, C^{L - 1}}.$$
Observe that this single formula matches $w_1 = 1$ (at $L = 1$) and $w_2 = 4 (-1)^m C^{-1}$ (at $L = 2$) as well!

Since components partition $R = [k]$ and $S = [k]$ simultaneously into blocks of matching sizes $(L_1, \dots, L_s)$, the exponential generating function of $H_{m, k}(q) / (k!)^2$ is (by the exponential formula for bi-labeled assemblies)
$$\sum_{k = 0}^{\infty} \frac{H_{m, k}(q)}{(k!)^2} x^k = \exp\left(\sum_{L = 1}^{\infty} \frac{w_L}{(L!)^2} x^L\right) = \exp\left(\sum_{L = 1}^{\infty} \frac{(-1)^{m(L-1)} 2^{L-1}}{L \, C^{L-1}} x^L\right).$$
Let $\eta := (-1)^m \frac{2}{C}$. Then the exponent is
$$\frac{1}{\eta} \sum_{L = 1}^{\infty} \frac{(\eta x)^L}{L} = -\frac{1}{\eta} \log(1 - \eta x) \;\Longrightarrow\; \sum_{k=0}^\infty \frac{H_{m, k}(q)}{(k!)^2} x^k = (1 - \eta x)^{-1/\eta}.$$
Extracting the coefficient of $x^k$ yields
$$H_{m, k}(q) = (k!)^2 (-\eta)^k \binom{-1/\eta}{k} = (k!)^2 \left(\frac{(-1)^{m+1} 2}{C}\right)^k \binom{(-1)^{m+1} \frac{C}{2}}{k}.$$

Finally, we check nonvanishing for $m \ge 3$ and $1 \le k \le m^2$:
- If $m$ is even, $(-1)^{m+1} \frac{C}{2} = -\frac{C}{2} < 0$, so $\binom{-C/2}{k} = (-1)^k \binom{C/2 + k - 1}{k} \ne 0$ for every $k \ge 1$.
- If $m \ge 3$ is odd, $\binom{C/2}{k} \ne 0$ whenever $k \le \frac{C}{2} = \frac{1}{2}\binom{2m}{m}$. We verify $\frac{1}{2}\binom{2m}{m} > m^2$ for all $m \ge 3$ by induction: at $m = 3$, $\frac{1}{2}\binom{6}{3} = 10 > 9$; for $m \ge 3$,
  $$\frac{\binom{2(m+1)}{m+1}}{\binom{2m}{m}} = \frac{2(2m + 1)}{m + 1} \ge \frac{14}{4} = \frac{7}{2} > \frac{16}{9} \ge \left(\frac{m + 1}{m}\right)^2.$$
Hence $H_{m, k}(q) \ne 0$ for all $m \ge 3$ and $1 \le k \le m^2$, so $(2k, k \times 2m) \in \mathcal{S}(\Sigma_k^m)$. $\square$

---

## 4. Exact $U(K) \times U(t)$ Branching and Effective Plethysm Positivity

### 4.1 Exact $U(K) \times U(t)$ Weyl Branching Identity

Let $L = K + t$ ($K \ge 1$, $t \ge 0$). Denote by $T_K = (S^1)^K$ the maximal torus of $U(K)$ with normalized Haar measure $d\mu(u) = \prod_{a=1}^K \frac{d\theta_a}{2\pi}$ ($u_a = e^{i\theta_a}$), and $\Delta(u) := \prod_{1 \le a < b \le K} (u_a - u_b)$. For any integer $m \ge 1$ and $d \ge 0$, let $\chi_{d, m}(u, w)$ be the character of $\mathrm{Sym}^d(\mathrm{Sym}^m(\mathbb{C}^K \oplus \mathbb{C}^t))$, whose generating series is
$$\sum_{d = 0}^{\infty} z^d \chi_{d, m}(u, w) = \prod_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^K, \, \beta \in \mathbb{Z}_{\ge 0}^t \\ |\alpha| + |\beta| = m}} \frac{1}{1 - z u^\alpha w^\beta} = \Phi_0(z, u) \, \Psi_+(z, u, w),$$
where
$$\Phi_0(z, u) := \prod_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^K \\ |\alpha| = m}} \frac{1}{1 - z u^\alpha}, \qquad \Psi_+(z, u, w) := \prod_{j = 1}^{m} \prod_{\substack{|\alpha| = m - j \\ |\beta| = j}} \frac{1}{1 - z u^\alpha w^\beta}.$$

**Lemma 4.1 (Exact $U(K) \times U(t)$ Integral Formula).**
*Let $\mu = (\mu_1, \dots, \mu_K)$ and $\tau = (\tau_1, \dots, \tau_t)$ be partitions with $\mu_K \ge \tau_1$ and $|\mu| + |\tau| = dm$. Define*
$$P_\tau(z, u) := \frac{1}{t!} \int_{T_t} \Psi_+(z, u, w) \prod_{a=1}^K \prod_{b=1}^t \Big(1 - \frac{w_b}{u_a}\Big) \, \overline{s_\tau(w)} \, |\Delta(w)|^2 \, d\mu(w)$$
*(with $P_\emptyset(z, u) \equiv 1$ when $t = 0$). Then for every radius $r \in (0, 1)$,*
$$a_{(\mu, \tau)}(d[m]) = \frac{1}{2\pi i} \oint_{|z| = r} \frac{dz}{z^{d + 1}} \cdot \frac{1}{K!} \int_{T_K} \Phi_0(z, u) \, P_\tau(z, u) \, \overline{s_\mu(u)} \, |\Delta(u)|^2 \, d\mu(u).$$

*Proof.* Set $\lambda := (\mu_1, \dots, \mu_K, \tau_1, \dots, \tau_t)$ and $x = (u_1, \dots, u_K, w_1, \dots, w_t) \in T_L$. By Weyl's orthogonality formula on $U(L)$ and the Weyl character formula $s_\lambda(x) = \det(x_j^{\lambda_i + L - i}) / \Delta(x)$,
$$a_\lambda(d[m]) = \frac{1}{L!} \int_{T_L} \chi_{d, m}(x) \, \overline{s_\lambda(x)} \, |\Delta(x)|^2 \, d\mu(x) = \frac{1}{L!} \int_{T_L} \chi_{d, m}(x) \, \overline{\det(x_j^{\lambda_i + L - i})} \, \Delta(x) \, d\mu(x).$$
Because $\chi_{d, m}(x)$ is $S_L$-symmetric and $\Delta(x)$ is $S_L$-antisymmetric, all $L!$ terms in $\overline{\det(x_j^{\lambda_i + L - i})}$ have identical integrals, leaving the identity permutation term:
$$a_\lambda(d[m]) = \int_{T_K \times T_t} \chi_{d, m}(u, w) \left(\prod_{a=1}^K u_a^{-(\mu_a + K + t - a)}\right) \left(\prod_{b=1}^t w_b^{-(\tau_b + t - b)}\right) \Delta(u, w) \, d\mu(u) d\mu(w).$$
Now factor the Vandermonde determinant identically:
$$\Delta(u, w) = \Delta(u) \, \Delta(w) \prod_{a=1}^K \prod_{b=1}^t (u_a - w_b) = \Delta(u) \, \Delta(w) \left(\prod_{a=1}^K u_a^t\right) \prod_{a=1}^K \prod_{b=1}^t \Big(1 - \frac{w_b}{u_a}\Big).$$
The factor $\prod_{a=1}^K u_a^t$ cancels $u_a^{-t}$ in $u_a^{-(\mu_a + K + t - a)}$, yielding
$$a_\lambda(d[m]) = \int_{T_K \times T_t} \chi_{d, m}(u, w) \prod_{a=1}^K \prod_{b=1}^t \Big(1 - \frac{w_b}{u_a}\Big) \left(\prod_{a=1}^K u_a^{-(\mu_a + K - a)} \Delta(u)\right) \left(\prod_{b=1}^t w_b^{-(\tau_b + t - b)} \Delta(w)\right) d\mu(u) d\mu(w).$$
Since $\chi_{d, m}(u, w) \prod_{a, b} (1 - w_b / u_a)$ is invariant under $S_K \times S_t$, averaging the integrand over $S_K \times S_t$ replaces $\prod_{a=1}^K u_a^{-(\mu_a + K - a)} \Delta(u)$ by $\frac{1}{K!} \overline{s_\mu(u)} |\Delta(u)|^2$ and $\prod_{b=1}^t w_b^{-(\tau_b + t - b)} \Delta(w)$ by $\frac{1}{t!} \overline{s_\tau(w)} |\Delta(w)|^2$. Writing $\chi_{d, m}(u, w) = \frac{1}{2\pi i} \oint_{|z| = r} z^{-(d+1)} \Phi_0(z, u) \Psi_+(z, u, w) \, dz$ and applying Fubini's theorem (the integrand is smooth and uniformly bounded on $|z| = r$ and $T_K \times T_t$) gives the stated identity. $\square$

### 4.2 Exact Moment and Universal Character Decay Bounds on $T_K$

Let $M := \binom{K + m - 1}{m} = \dim \mathrm{Sym}^m \mathbb{C}^K$ and $D := \binom{K + m - 2}{m - 1} = \frac{m}{K + m - 1} M = \dim \mathrm{Sym}^{m-1} \mathbb{C}^K$. For $u = (e^{i\theta_1}, \dots, e^{i\theta_K}) \in T_K$, define the normalized character
$$g(\theta) := \frac{h_m(e^{i\theta_1}, \dots, e^{i\theta_K})}{M} = \frac{1}{M} \sum_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^K \\ |\alpha| = m}} e^{i \alpha \cdot \theta} = \mathbb{E}_\alpha\big[e^{i \alpha \cdot \theta}\big],$$
where $\alpha$ is uniformly distributed over all $M$ weak compositions of $m$ into $K$ parts. Set
$$H_0 := \Big\{ v \in \mathbb{R}^K : \sum_{j=1}^K v_j = 0 \Big\}, \qquad \delta(\theta) := \max_{1 \le a < b \le K} \big|e^{i\theta_a} - e^{i\theta_b}\big| \in [0, 2].$$

**Lemma 4.2 (Exact Second Moment and Universal Character Decay).**
1. *For every $v \in H_0$, $\mathbb{E}_\alpha[\alpha \cdot v] = 0$ and*
   $$\mathbb{E}_\alpha\big[(\alpha \cdot v)^2\big] = \frac{m(m + K)}{K(K + 1)} \|v\|_2^2.$$
2. *For every $K \ge 3$, $m \ge 1$, and $\theta \in \mathbb{R}^K$,*
   $$|g(\theta)| \;\le\; 1 - \frac{m}{12(K + m)} \, \delta(\theta)^2.$$

*Proof.*
(1) By symmetry, $\mathbb{E}[\alpha_j] = m/K$, so $\mathbb{E}[\alpha \cdot v] = \frac{m}{K} \sum v_j = 0$. Comparing coefficients of $x^m$ in $\frac{x^2}{(1-x)^3} \cdot \frac{1}{(1-x)^{K-1}} = \frac{x^2}{(1-x)^{K+2}}$ and $\big(\frac{x}{(1-x)^2}\big)^2 \cdot \frac{1}{(1-x)^{K-2}} = \frac{x^2}{(1-x)^{K+2}}$ gives
$$\mathbb{E}[\alpha_1(\alpha_1 - 1)] = \frac{2 \binom{K + m - 1}{m - 2}}{\binom{K + m - 1}{m}} = \frac{2 m(m - 1)}{K(K + 1)}, \qquad \mathbb{E}[\alpha_1 \alpha_2] = \frac{m(m - 1)}{K(K + 1)}.$$
Hence $\mathbb{E}[\alpha_1^2] - \mathbb{E}[\alpha_1 \alpha_2] = \frac{m(m - 1)}{K(K + 1)} + \frac{m}{K} = \frac{m(m + K)}{K(K + 1)}$. Since $\sum_{j \ne \ell} v_j v_\ell = (\sum v_j)^2 - \|v\|_2^2 = -\|v\|_2^2$, we obtain $\mathbb{E}[(\alpha \cdot v)^2] = (\mathbb{E}[\alpha_1^2] - \mathbb{E}[\alpha_1 \alpha_2]) \|v\|_2^2 = \frac{m(m + K)}{K(K + 1)} \|v\|_2^2$.

(2) First we claim that for every integer $s \ge 1$ and every $\psi \in [-\pi, \pi]$, writing $\delta := |e^{i\psi} - 1| = 2|\sin(\psi/2)|$,
$$D_s(\psi) := \left|\frac{1}{s + 1} \sum_{r = 0}^s e^{i r \psi}\right| \;\le\; 1 - \frac{\delta^2}{12}.$$
Indeed, for $s = 1$, $D_1(\psi) = \cos(\psi/2) = \sqrt{1 - \delta^2/4} \le 1 - \delta^2/8 \le 1 - \delta^2/12$. For $s \ge 2$, set $N := s + 1 \ge 3$ and $x := |\psi|/2 \in [0, \pi/2]$, so $D_s(\psi) = \frac{|\sin(Nx)|}{N \sin x}$.
- If $x \in [0, \frac{\pi}{2N}]$, set $h(x) := N \sin x \cos x - \sin(Nx)$; then $h(0) = 0$ and $h'(x) = N(\cos(2x) - \cos(Nx)) > 0$ on $(0, \frac{\pi}{2N})$ (since $0 < 2x < Nx < \pi/2$), so $D_s(\psi) \le \cos x = \sqrt{1 - \delta^2/4} \le 1 - \delta^2/12$.
- If $x \in [\frac{\pi}{2N}, \frac{\pi}{2}]$, since $y \mapsto \frac{\sin y}{y}$ is decreasing on $(0, \pi/2]$ and $\frac{\pi}{2N} \le \frac{\pi}{6}$, we have $N \sin x \ge N \sin(\frac{\pi}{2N}) \ge N \cdot \frac{\pi}{2N} \cdot \frac{\sin(\pi/6)}{\pi/6} = \frac{3}{2}$, hence $D_s(\psi) \le \frac{2}{3} \le 1 - \frac{\delta^2}{12}$ (as $\delta \le 2$).

Now pick indices $a < b$ attaining $|e^{i\theta_a} - e^{i\theta_b}| = \delta(\theta)$, and let $\psi \in [-\pi, \pi]$ be congruent to $\theta_a - \theta_b \pmod{2\pi}$. Conditioning $\alpha$ on the value of $s := \alpha_a + \alpha_b$ and all remaining coordinates $(\alpha_j)_{j \ne a, b}$, the coordinate $\alpha_a$ is uniform on $\{0, 1, \dots, s\}$, so
$$\Big|\mathbb{E}\big[e^{i \alpha \cdot \theta} \mid s, (\alpha_j)_{j \ne a, b}\big]\Big| = D_s(\psi) \;\le\; \begin{cases} 1 & s = 0, \\ 1 - \delta(\theta)^2/12 & s \ge 1. \end{cases}$$
Taking expectation over $(s, (\alpha_j)_{j \ne a, b})$ gives $|g(\theta)| \le 1 - \mathbb{P}(\alpha_a + \alpha_b \ge 1) \cdot \frac{\delta(\theta)^2}{12}$. Since $K \ge 3$,
$$\mathbb{P}(\alpha_a + \alpha_b = 0) = \frac{\binom{K + m - 3}{m}}{\binom{K + m - 1}{m}} = \frac{(K - 1)(K - 2)}{(K + m - 1)(K + m - 2)} \le \frac{K - 1}{K + m - 1} \le 1 - \frac{m}{K + m},$$
so $\mathbb{P}(\alpha_a + \alpha_b \ge 1) \ge \frac{m}{K + m}$, establishing (2). $\square$

### 4.3 Uniform Control of $P_\tau(z, u)$

**Lemma 4.3 (Uniform Approximation and Bound for $P_\tau(z, u)$).**
*Let $K \ge 61$, $m \ge 20{,}000$, $0 \le t \le m^2 - K$, $d \in [m^{20}, 2 m^{20}]$, $r := d / M$, and let $\tau$ be a partition of length $\le t$ and size $S := |\tau| \le 2 m^5$. Set $P_0 := r^S \dim \mathbb{S}_\tau(\mathbb{C}^D)$ (with $P_0 := 1$ if $S = 0$). Then:*
1. *(Exact scaling symmetry)* *For every $\omega \in \mathbb{R}$, $|z| = r$, and $u \in T_K$,*
   $$P_\tau(e^{-i m \omega} z, \, e^{i \omega} u) = e^{-i S \omega} P_\tau(z, u).$$
2. *(Uniform global bound)* *For every $|z| = r$ and every $u \in T_K$,*
   $$\big|P_\tau(z, u) - z^S s_\tau(\mathrm{Sym}^{m - 1} U)(u)\big| \;\le\; 10^{-3} \, P_0, \qquad \big|P_\tau(z, u)\big| \;\le\; 2 \, P_0,$$
   *where $s_\tau(\mathrm{Sym}^{m-1} U)(u)$ is the character of $\mathbb{S}_\tau(\mathrm{Sym}^{m-1} \mathbb{C}^K)$ evaluated at $u \in T_K$ (so $s_\tau(\mathrm{Sym}^{m-1} U)(1^K) = \dim \mathbb{S}_\tau(\mathbb{C}^D)$).*

*Proof.* If $S = 0$ (which includes $t = 0$), then $P_\tau(z, u) \equiv 1$ and both claims are trivial. Assume $S \ge 1$.

(1) In $\Psi_+(z, u, w) \prod_{a, b} (1 - w_b / u_a)$, replacing $(z, u)$ by $(e^{-i m \omega} z, e^{i \omega} u)$ replaces $z u^\alpha w^\beta$ (with $|\alpha| = m - j, |\beta| = j$) by $z u^\alpha (e^{-i \omega} w)^\beta$ and $w_b / u_a$ by $(e^{-i \omega} w_b) / u_a$. Changing variables $w \mapsto e^{i \omega} w$ in the $T_t$-integral multiplies $\overline{s_\tau(w)}$ by $e^{-i S \omega}$ and preserves $|\Delta(w)|^2 d\mu(w)$, giving (1).

(2) Expand $\Psi_+(z, u, w) = \sum_\nu A_\nu(z, u) s_\nu(w)$ and (by the dual Cauchy identity) $\prod_{a=1}^K \prod_{b=1}^t (1 - w_b / u_a) = \sum_\gamma (-1)^{|\gamma|} s_{\gamma'}(u^{-1}) s_\gamma(w)$. By Schur orthogonality and the Littlewood–Richardson rule,
$$P_\tau(z, u) = A_\tau(z, u) + \sum_{\substack{\nu, \gamma \\ |\gamma| \ge 1}} (-1)^{|\gamma|} c^\tau_{\nu, \gamma} A_\nu(z, u) s_{\gamma'}(u^{-1}).$$
Further split $\Psi_+(z, u, w) = \Psi_1(z, u, w) \cdot \Psi_{\ge 2}(z, u, w)$ where $\Psi_1$ contains the $j = 1$ factors and $\Psi_{\ge 2}$ contains all $j \ge 2$ factors. By the Cauchy identity, $\Psi_1(z, u, w) = \sum_\kappa z^{|\kappa|} s_\kappa(\mathrm{Sym}^{m-1} U)(u) s_\kappa(w)$, and $\Psi_{\ge 2}(z, u, w) = \sum_\eta B_\eta(z, u) s_\eta(w)$ with $B_\emptyset \equiv 1$ and $B_\eta \equiv 0$ for $|\eta| = 1$. Since $\Psi_1$ and $\Psi_{\ge 2}$ are characters of polynomial $\mathrm{GL}_K \times \mathrm{GL}_t$-representations, every $A_\nu(z, u)$ and $B_\eta(z, u)$ is a polynomial in $z, u_1, \dots, u_K$ with **nonnegative integer coefficients**. Therefore, for all $|z| = r$ and $u \in T_K$,
$$|A_\nu(z, u)| \le A_\nu(r, 1^K), \qquad |B_\eta(z, u)| \le B_\eta(r, 1^K), \qquad |s_{\gamma'}(u^{-1})| \le \dim \mathbb{S}_{\gamma'}(\mathbb{C}^K).$$

**Step 2a ($j \ge 2$ bound on $A_\nu(r, 1^K)$ for any partition $\nu$ of size $S' := |\nu| \le S$).**
By the Littlewood–Richardson rule applied to $\Psi_+ = \Psi_1 \Psi_{\ge 2}$ at $(r, 1^K)$,
$$0 \le A_\nu(r, 1^K) - r^{S'} \dim \mathbb{S}_\nu(\mathbb{C}^D) = \sum_{q = 2}^{S'} \sum_{\substack{\kappa \vdash S' - q \\ \eta \vdash q}} c^\nu_{\kappa, \eta} \, r^{S' - q} \dim \mathbb{S}_\kappa(\mathbb{C}^D) \, B_\eta(r, 1^K).$$
First observe the exact parameter bounds for $m \ge 20{,}000$, $61 \le K \le m^2$, $d \in [m^{20}, 2 m^{20}]$:
$$M = \binom{K + m - 1}{K - 1} \ge \binom{m + 60}{60} > \frac{m^{60}}{60!}, \qquad D = \frac{m}{K + m - 1} M \ge \frac{M}{2m} > \frac{m^{59}}{2 \cdot 60!}, \qquad r D = \frac{d m}{K + m - 1} \ge \frac{1}{2} m^{19}.$$
By the hook-content formula, for any partition $\theta \vdash n_0$ with $n_0 \le S$, every box $\square \in \theta$ has content $|c(\square)| < S$, so $\frac{f^\theta}{n_0!} (D - S)^{n_0} \le \dim \mathbb{S}_\theta(\mathbb{C}^D) \le \frac{f^\theta}{n_0!} (D + S)^{n_0}$, where $f^\theta = \dim [\theta]$ is the number of standard Young tableaux of shape $\theta$. Since $S \le 2 m^5$ and $D > m^{59} / (2 \cdot 60!)$, we have $S/D \le 10^{-100}$ and $\frac{(1 + S/D)^{S' - q}}{(1 - S/D)^{S'}} \le \exp(3 S^2 / D) \le 2$.

Next, restricting the $S_{S'}$-representation $[\nu]$ to $S_{S' - q} \times S_q$ yields $\sum_{\kappa \vdash S'-q, \, \eta \vdash q} c^\nu_{\kappa, \eta} f^\kappa f^\eta = f^\nu$. Since every term is nonnegative and $f^\eta \ge 1$, for each fixed $\eta \vdash q$ we have $\sum_{\kappa \vdash S'-q} c^\nu_{\kappa, \eta} f^\kappa \le f^\nu / f^\eta \le f^\nu f^\eta$.

To bound $\sum_{\eta \vdash q} B_\eta(r, 1^K) f^\eta$, view $\Psi_{\ge 2}(r, 1^K, w) = \prod_{j=2}^m \prod_{|\beta|=j} (1 - r w^\beta)^{-D_j} = \sum_\eta B_\eta(r, 1^K) s_\eta(w)$ (where $D_j := \binom{K + m - j - 1}{m - j} \le D$) as a symmetric function in $q$ variables $w_1, \dots, w_q$, and extract the multilinear coefficient $[w_1 w_2 \cdots w_q]$. On the Schur side, $[w_1 \cdots w_q] s_\eta(w_1, \dots, w_q) = f^\eta$ (and $B_\eta(r, 1^K) \ge 0$), so $[w_1 \cdots w_q] \Psi_{\ge 2}(r, 1^K, w_1, \dots, w_q) \ge \sum_{\eta \vdash q} B_\eta(r, 1^K) f^\eta$ (equality for $t \ge q$, upper bound for $t < q$). On the product side, writing $\Psi_{\ge 2} = \exp\big(\sum_{j=2}^m \sum_{|\beta|=j} D_j \sum_{p \ge 1} \frac{r^p}{p} w^{p \beta}\big)$, only terms with $p = 1$ and squarefree $\beta$ can contribute to the squarefree monomial $w_1 \cdots w_q$. Hence
$$\sum_{\eta \vdash q} B_\eta(r, 1^K) f^\eta \;\le\; [w_1 \cdots w_q] \exp\left(\sum_{j=2}^m r D_j e_j(w_1, \dots, w_q)\right) = \sum_{\sum_{j=2}^m j b_j = q} \frac{q!}{\prod_{j=2}^m (j!)^{b_j} b_j!} \prod_{j=2}^m (r D_j)^{b_j}.$$
Using $D_j \le D$ and extending the sum to all $j \ge 2$, the right-hand side is at most $q! \, [y^q] \exp\big(r D (e^y - 1 - y)\big)$. Since every coefficient of $\exp(r D (e^y - 1 - y))$ is nonnegative and $e^y - 1 - y \le \frac{e}{2} y^2 < 2 y^2$ on $[0, 1]$, substituting $y := \sqrt{q / (r D)} < 1$ yields
$$\sum_{\eta \vdash q} B_\eta(r, 1^K) f^\eta \;\le\; q! \, \frac{\exp(2 r D y^2)}{y^q} = q! \, e^{2 q} \left(\frac{r D}{q}\right)^{q / 2}.$$
Using $q! \le e \sqrt{q} (q / e)^q$ and $(S')! / (S' - q)! \le S^q$, we obtain
$$\frac{A_\nu(r, 1^K) - r^{S'} \dim \mathbb{S}_\nu(\mathbb{C}^D)}{r^{S'} \dim \mathbb{S}_\nu(\mathbb{C}^D)} \;\le\; \sum_{q = 2}^{S'} 2 \cdot \frac{S^q}{(r D)^q} \cdot e \sqrt{q} \left(\frac{q}{e}\right)^q e^{2 q} \left(\frac{r D}{q}\right)^{q / 2} \;\le\; 2 e \sqrt{S} \sum_{q = 2}^{\infty} \left(\frac{e S^{3/2}}{\sqrt{r D}}\right)^q.$$
Since $\rho_{j2} := \frac{e S^{3/2}}{\sqrt{r D}} \le \frac{e (2 m^5)^{3/2}}{\sqrt{m^{19}/2}} = 4 e \, m^{-2} \le 12 m^{-2}$, at $m \ge 20{,}000$ this geometric tail is bounded by $1200 \, m^{-3/2} < 5 \times 10^{-4}$. In particular, $A_\nu(r, 1^K) \le 2 r^{S'} \dim \mathbb{S}_\nu(\mathbb{C}^D)$ for every $\nu \subseteq \tau$. Moreover, because $A_\tau(z, u) - z^S s_\tau(\mathrm{Sym}^{m-1} U)(u) = \sum_{q=2}^S \sum_{\kappa, \eta} c^\tau_{\kappa, \eta} z^{|\kappa|} s_\kappa(\mathrm{Sym}^{m-1} U)(u) B_\eta(z, u)$ is a polynomial in $z, u_1, \dots, u_K$ with nonnegative integer coefficients, the triangle inequality gives $|A_\tau(z, u) - z^S s_\tau(\mathrm{Sym}^{m-1} U)(u)| \le A_\tau(r, 1^K) - r^S \dim \mathbb{S}_\tau(\mathbb{C}^D) < 5 \times 10^{-4} P_0$ for all $|z| = r$ and $u \in T_K$.

**Step 2b ($|\gamma| \ge 1$ bound).**
For every $q = |\gamma| \ge 1$, $\dim \mathbb{S}_{\gamma'}(\mathbb{C}^K) = \frac{f^\gamma}{q!} \prod_{\square \in \gamma'} (K + c(\square)) \le \frac{f^\gamma}{q!} (K + q)^q$. Combining this with $A_\nu(r, 1^K) \le 2 r^{S - q} \dim \mathbb{S}_\nu(\mathbb{C}^D)$, the dimension ratio $\le 2$, and $\sum_{\nu \vdash S - q, \, \gamma \vdash q} c^\tau_{\nu, \gamma} f^\nu f^\gamma = f^\tau$:
$$\frac{1}{P_0} \sum_{q = 1}^{S} \sum_{\substack{\nu \vdash S - q \\ \gamma \vdash q}} c^\tau_{\nu, \gamma} A_\nu(r, 1^K) \dim \mathbb{S}_{\gamma'}(\mathbb{C}^K) \;\le\; 4 \sum_{q = 1}^{S} \binom{S}{q} \left(\frac{K + q}{r D}\right)^q \;\le\; 4 \sum_{q = 1}^{\infty} \left(\frac{S (K + S)}{r D}\right)^q.$$
Since $\frac{S(K + S)}{r D} \le \frac{(2 m^5)(3 m^5)}{m^{19}/2} = 12 m^{-9} < 10^{-37}$, this sum is $< 10^{-36}$. Combining Steps 2a and 2b yields $|P_\tau(z, u) - z^S s_\tau(\mathrm{Sym}^{m-1} U)(u)| \le (5 \times 10^{-4} + 10^{-36}) P_0 < 10^{-3} P_0$, and since $|z^S s_\tau(\mathrm{Sym}^{m-1} U)(u)| \le P_0$, also $|P_\tau(z, u)| \le 2 P_0$. $\square$

### 4.4 Mehta Integral Normalization and Tail Bound

**Lemma 4.4 (Mehta Integral on $H_0$ and Explicit Tail Bound).**
*Equip the $(K - 1)$-dimensional hyperplane $H_0 = \{ x \in \mathbb{R}^K : \sum_{j=1}^K x_j = 0 \}$ with $(K - 1)$-dimensional Euclidean Lebesgue measure $d\mathcal{H}^{K-1}(x)$. Then:*
1. *(Exact Mehta integral)*
   $$J_K := \int_{H_0} e^{-\frac{1}{2} \|x\|_2^2} \prod_{1 \le a < b \le K} (x_a - x_b)^2 \, d\mathcal{H}^{K-1}(x) = (2\pi)^{\frac{K - 1}{2}} \prod_{j = 1}^{K} j!.$$
2. *(Explicit tail bound)* *For every $K \ge 61$,*
   $$\int_{\substack{x \in H_0 \\ \|x\|_2 > 4 K}} e^{-0.48 \|x\|_2^2} \prod_{1 \le a < b \le K} (x_a - x_b)^2 \, d\mathcal{H}^{K-1}(x) \;\le\; e^{-3.5 K^2} \, J_K.$$

*Proof.*
(1) Every $y \in \mathbb{R}^K$ decomposes orthogonally as $y = \frac{s}{\sqrt{K}} \mathbf{1} + x$ with $s \in \mathbb{R}$ and $x \in H_0$, satisfying $\|y\|_2^2 = s^2 + \|x\|_2^2$, $\Delta(y) = \Delta(x)$, and $dy = ds \, d\mathcal{H}^{K-1}(x)$. By the classical Mehta integral (e.g. Mehta, *Random Matrices*, Eq. (17.6.7); Macdonald, *Symmetric Functions*, Ch. VII),
$$\int_{\mathbb{R}^K} e^{-\frac{1}{2}\|y\|_2^2} |\Delta(y)|^2 \, dy = (2\pi)^{K / 2} \prod_{j = 1}^{K} j!.$$
Factoring out $\int_{-\infty}^{\infty} e^{-s^2 / 2} ds = \sqrt{2\pi}$ yields $J_K = (2\pi)^{(K-1)/2} \prod_{j=1}^K j!$.

(2) For any $x \in H_0$, $\sum_{1 \le a < b \le K} (x_a - x_b)^2 = K \|x\|_2^2 - (\sum x_j)^2 = K \|x\|_2^2$. By the AM–GM inequality applied to the $N_K := \binom{K}{2}$ nonnegative terms $(x_a - x_b)^2$,
$$|\Delta(x)|^2 \;\le\; \left(\frac{K \|x\|_2^2}{N_K}\right)^{N_K} = \left(\frac{2}{K - 1}\right)^{N_K} \|x\|_2^{K(K - 1)}.$$
Passing to spherical coordinates on $H_0 \cong \mathbb{R}^{K - 1}$ with unit sphere area $\omega_{K - 2} = \frac{2 \pi^{(K - 1)/2}}{\Gamma((K - 1)/2)} \le 2 \pi^{(K-1)/2}$ (since $\Gamma((K-1)/2) \ge 1$ for $K \ge 5$),
$$\int_{\|x\|_2 > 4 K} e^{-0.48 \|x\|_2^2} |\Delta(x)|^2 \, d\mathcal{H}^{K-1}(x) \;\le\; 2 \pi^{\frac{K - 1}{2}} \left(\frac{2}{K - 1}\right)^{N_K} \int_{4 K}^{\infty} e^{-0.48 \rho^2} \rho^{K^2 - 2} \, d\rho.$$
On $\rho \ge 4 K$, the function $\rho \mapsto -0.40 \rho^2 + (K^2 - 2)\log \rho$ has derivative $-0.80 \rho + \frac{K^2 - 2}{\rho} \le -3.2 K + 0.25 K < 0$, hence attains its maximum at $\rho = 4 K$. Therefore
$$\int_{4 K}^{\infty} e^{-0.48 \rho^2} \rho^{K^2 - 2} \, d\rho \;\le\; e^{-6.4 K^2} (4 K)^{K^2 - 2} \int_{0}^{\infty} e^{-0.08 \rho^2} \, d\rho \;\le\; 4 \, e^{-6.4 K^2} (4 K)^{K^2 - 2}$$
(since $\int_0^\infty e^{-0.08 \rho^2} d\rho = \frac{\sqrt{\pi}}{2\sqrt{0.08}} < 3.14 < 4$).
For the denominator, $e^j = \sum_{n \ge 0} \frac{j^n}{n!} > \frac{j^j}{j!}$ gives $\log(j!) \ge j \log j - j$ for all $j \ge 1$. Since $f(t) = t \log t - t$ is increasing on $[1, \infty)$,
$$\log \prod_{j=1}^K j! \;\ge\; f(1) + \int_1^K (t \log t - t) \, dt = \frac{K^2}{2} \log K - \frac{3}{4} K^2 - \frac{1}{4}.$$
Dividing the upper bound by $J_K$ (noting $\pi^{(K-1)/2} / (2\pi)^{(K-1)/2} = 2^{-(K-1)/2} \le 1$ and $\frac{K}{K - 1} \le \frac{61}{60}$ for $K \ge 61$), the logarithm of the ratio is at most
$$\log 8 + \frac{1}{4} - 6.4 K^2 + \frac{3}{4} K^2 + \frac{K(K-1)}{2} \log\Big(\frac{122}{60}\Big) + (K^2 - 2) \log 4 + \Big(\frac{K}{2} - 2\Big) \log K.$$
Since $-6.4 + 0.75 + \frac{1}{2}\log(122/60) + \log 4 < -3.90$ and $\log 8 + \frac{1}{4} + \frac{K}{2}\log K < 0.40 K^2$ for all $K \ge 61$, the logarithm of the ratio is at most $-3.5 K^2$. $\square$

### 4.5 Effective Saddle-Point Plethysm Positivity Theorem

**Theorem 4.5 (Effective Asymptotic Plethysm Positivity).**
*Let $m \ge m_0 = 20{,}000$, $K \in \{61, \dots, m^2\}$, $t \in \{0, 1, \dots, m^2 - K\}$, and let $\sigma = (\alpha, \tau)$ be any partition of length $\le K + t$ with $|\sigma| \le 2 m^5$ and $m \mid |\sigma|$, where $\alpha = (\sigma_1, \dots, \sigma_K)$ and $\tau = (\sigma_{K+1}, \dots, \sigma_{K+t})$. Let $B \ge 1$ be any integer such that*
$$d := \frac{|\sigma|}{m} + 2 K B \;\in\; [m^{20}, \, 2 m^{20}],$$
*and set $\mu := (\alpha_1 + 2mB, \dots, \alpha_K + 2mB)$ and $\tilde\rho := \sigma + B \cdot (K \times 2m) = (\mu, \tau)$. Then $a_{\tilde\rho}(d[m]) > 0$.*

*Proof.* Note first that $\mu_K \ge 2 m B = \frac{m(d - |\sigma|/m)}{K} \ge \frac{m^{21}}{2 m^2} = \frac{1}{2} m^{19} > 2 m^5 \ge \tau_1$, so $\tilde\rho = (\mu, \tau)$ is a valid partition and Lemma 4.1 applies.

Set $r := d / M \in (0, 1/2)$, $P_0 := r^S \dim \mathbb{S}_\tau(\mathbb{C}^D)$ ($S := |\tau| \le 2 m^5$, $P_0 := 1$ if $S = 0$), $V_0 := \dim V_\alpha \ge 1$, and $\gamma := \frac{d m (m + K)}{K(K + 1)}$. Starting from Lemma 4.1, parametrize $z = r e^{i \phi}$ ($\phi \in [-\pi, \pi]$) and $u = (e^{i\theta_1}, \dots, e^{i\theta_K}) \in T_K$. Observe that under the simultaneous shift $(\phi, \theta_1, \dots, \theta_K) \mapsto (\phi - m \omega, \theta_1 + \omega, \dots, \theta_K + \omega)$, $\Phi_0(z, u)$ and $|\Delta(u)|^2$ are invariant, $z^{-d}$ acquires $e^{i d m \omega}$, $P_\tau(z, u)$ acquires $e^{-i S \omega}$ (Lemma 4.3(1)), and $\overline{s_\mu(u)}$ acquires $e^{-i |\mu| \omega}$. Since $d m - S - |\mu| = 0$, the entire integrand is invariant under this diagonal shift. Changing variables $(\theta_1, \dots, \theta_K) = (\varphi_1 + \omega, \dots, \varphi_{K-1} + \omega, \omega)$ with $\omega \in [-\pi, \pi]$ and $\varphi = (\varphi_1, \dots, \varphi_{K-1}, 0) \in [-\pi, \pi]^{K-1} \times \{0\}$ (Jacobian $1$) and integrating out $\omega$ yields
$$a_{\tilde\rho}(d[m]) = \frac{1}{r^d K! (2\pi)^{K - 1}} \int_{[-\pi, \pi]^{K - 1}} \left(\frac{1}{2\pi} \int_{-\pi}^{\pi} e^{-i d \phi} \Phi_0(r e^{i\phi}, e^{i\varphi}) P_\tau(r e^{i\phi}, e^{i\varphi}) \, d\phi\right) \overline{s_\mu(e^{i\varphi})} |\Delta(e^{i\varphi})|^2 \, d\varphi.$$

**Step 1 (Poisson approximation of $\Phi_0$).**
For every $|z| = r$ and $u \in T_K$, since $|h_m(u^k)| \le M$ and $r = d/M \le 1/2$,
$$\left|\log \Phi_0(z, u) - z h_m(u)\right| = \left|\sum_{k = 2}^{\infty} \frac{z^k}{k} h_m(u^k)\right| \;\le\; M \sum_{k = 2}^{\infty} \frac{r^k}{k} \;\le\; M r^2 = \frac{d^2}{M}.$$
Because $\frac{d^2}{M} \le \frac{4 m^{40}}{m^{60}/60!} = \frac{4 \cdot 60!}{m^{20}} < 3.2 \times 10^{-4}$ (at $m \ge 20{,}000$), using $|e^w - 1| \le 2 |w|$ for $|w| \le 1/2$ gives
$$\Phi_0(z, u) = e^{z h_m(u)} \big(1 + E(z, u)\big), \qquad |E(z, u)| \;\le\; \frac{2 d^2}{M} \;\le\; \frac{8 \cdot 60!}{m^{20}} \;<\; 6.4 \times 10^{-4}.$$

**Step 2 (Domain decomposition).**
Define the reference positive scale
$$\mathcal{M} := \frac{\sqrt{K}}{K! (2\pi)^{K - 1}} \cdot \frac{e^d}{r^d \sqrt{2\pi d}} \cdot P_0 \, V_0 \cdot \frac{J_K}{\gamma^{(K^2 - 1)/2}} \;>\; 0.$$
Define the ball $\mathcal{B} := \{ \varphi \in [-\pi, \pi]^{K - 1} : \delta(\varphi) \le \frac{1}{30 m} \}$ (with $\varphi_K := 0$). On $\mathcal{B}$, for every $1 \le a, b \le K$ we have $|e^{i\varphi_a} - e^{i\varphi_b}| \le \delta(\varphi) \le \frac{1}{30 m}$, so every $|\varphi_j| \le \frac{\pi}{2} |e^{i\varphi_j} - 1| \le \frac{\pi}{60 m} < \frac{1}{19 m}$ ($1 \le j \le K$); since $|\varphi_a - \varphi_b| \le \frac{2}{19 m} < \pi$, the chord bound also gives $|\varphi_a - \varphi_b| \le \frac{\pi}{2} |e^{i\varphi_a} - e^{i\varphi_b}| \le \frac{\pi}{60 m} < \frac{1}{19 m}$ for all $1 \le a, b \le K$. Define the linear bijection $\varphi \mapsto v \in H_0$ by $v_j := \varphi_j - \bar\varphi = \frac{1}{K} \sum_{b=1}^{K} (\varphi_j - \varphi_b)$ ($1 \le j \le K$, where $\bar\varphi := \frac{1}{K} \sum_{j=1}^{K-1} \varphi_j$). Its Gram matrix on $\mathbb{R}^{K-1}$ is $I_{K-1} - \frac{1}{K} \mathbf{1}\mathbf{1}^T$ (determinant $1/K$), so $d\varphi_1 \cdots d\varphi_{K-1} = \sqrt{K} \, d\mathcal{H}^{K-1}(v)$. By the pairwise bound above, every $v$ in the image of $\mathcal{B}$ satisfies $|v_j| \le \max_{1 \le b \le K} |\varphi_j - \varphi_b| \le \frac{1}{19 m}$, so $\|v\|_\infty \le \frac{1}{19 m} < \frac{1}{10 m}$.

Inside $\mathcal{B}$, define the core region $\mathcal{C} := \{ \varphi \in \mathcal{B} : \|v\|_2 \le R_{\mathrm{core}} \}$, where $R_{\mathrm{core}} := \frac{4 K}{\sqrt{\gamma}}$. Note that $\gamma \ge \frac{d m}{2 K} \ge \frac{m^{21}}{2 K}$, so
$$R_{\mathrm{core}} \;\le\; \frac{4\sqrt{2} K^{3/2}}{\sqrt{d m}} \;\le\; 4\sqrt{2} \, m^{-15/2}.$$
Hence for any $v \in H_0$ with $\|v\|_2 \le R_{\mathrm{core}}$, $\max_{a, b} |v_a - v_b| \le \sqrt{2} R_{\mathrm{core}} \le 8 m^{-15/2} < \frac{1}{30 m}$, so the entire ball $\{ v \in H_0 : \|v\|_2 \le R_{\mathrm{core}} \}$ lies strictly inside the image of $\mathcal{B}$.

By the diagonal shift invariance noted above (replacing $\phi$ by $\phi - m \bar\varphi$ inside the $\phi$-integral), for every $\varphi \in \mathcal{B}$ we may replace $\varphi$ by $v \in H_0$ in the entire integrand! Moreover, since $\sum_{j=1}^K v_j = 0$, we have $\prod_{j=1}^K e^{i v_j} = 1$, so $s_\mu(e^{i v}) = s_\alpha(e^{i v})$ (completely independent of $B$!).

We now bound the three regions $\mathcal{C}$ (Core), $\mathcal{B} \setminus \mathcal{C}$ (Intermediate), and $[-\pi, \pi]^{K-1} \setminus \mathcal{B}$ (Far).

**Step 3 (Far region: $\varphi \notin \mathcal{B}$).**
For $\varphi \notin \mathcal{B}$, $\delta(\varphi) > \frac{1}{30 m}$. By Lemma 4.2(2),
$$|g(\varphi)| \;\le\; 1 - \frac{m}{12(K + m)} \cdot \frac{1}{900 m^2} = 1 - \frac{1}{10{,}800 \, m (K + m)}.$$
Therefore $|\Phi_0(r e^{i\phi}, e^{i\varphi})| \le 2 e^{d |g(\varphi)|} \le 2 e^d \exp\big(-\frac{d}{10{,}800 m (K + m)}\big)$. Using $|P_\tau| \le 2 P_0$ (Lemma 4.3(2)), $|s_\mu(e^{i\varphi})| \le V_0$, and $\frac{1}{K!(2\pi)^{K-1}} \int_{[-\pi, \pi]^{K-1}} |\Delta(e^{i\varphi})|^2 d\varphi = \frac{1}{K!} \int_{T_K} |\Delta(u)|^2 d\mu(u) = 1$, the magnitude of the Far contribution is at most
$$|\mathrm{Far}| \;\le\; 4 \, \frac{e^d}{r^d} P_0 V_0 \, \exp\Big(-\frac{d}{10{,}800 \, m (K + m)}\Big) = 4 \, \mathcal{M} \cdot \frac{\sqrt{2\pi d} \, K! (2\pi)^{K-1} \gamma^{(K^2-1)/2}}{\sqrt{K} J_K} \exp\Big(-\frac{d}{10{,}800 \, m (K + m)}\Big).$$
Since $J_K = (2\pi)^{(K-1)/2} \prod_{j=1}^K j! \ge (2\pi)^{(K-1)/2} K!$ and $\gamma \le 4 m^{23} \le m^{24}$, we have
$$\frac{\sqrt{2\pi d} \, K! (2\pi)^{K-1} \gamma^{(K^2-1)/2}}{\sqrt{K} J_K} \;\le\; 4 m^{10} \cdot (2\pi)^{(K-1)/2} \cdot m^{12 K^2} \;\le\; \exp\big(13 m^4 \log m\big),$$
while $\frac{d}{10{,}800 m(K + m)} \ge \frac{m^{17}}{21{,}600}$. At $m \ge 20{,}000$, $\frac{m^{17}}{21{,}600} - 13 m^4 \log m > 10^{60}$, so $|\mathrm{Far}| \le 10^{-100} \mathcal{M}$.

**Step 4 (Intermediate region: $\varphi \in \mathcal{B} \setminus \mathcal{C}$).**
On $\mathcal{B}$, $\|v\|_\infty \le \frac{1}{19 m}$, so $|\alpha \cdot v| \le m \|v\|_\infty \le \frac{1}{19} < \frac{1}{10}$ for every $|\alpha| = m$. By Taylor's theorem on $[-1/10, 1/10]$, $\cos x \le 1 - \frac{x^2}{2} + \frac{x^4}{24} \le 1 - 0.499 x^2$, $\cos x \ge 1 - \frac{x^2}{2}$, and $|\sin x - x| \le \frac{|x|^3}{6} \le \frac{1}{60} x^2$. Taking expectation over $\alpha$ and using Lemma 4.2(1) ($\mathbb{E}[\alpha \cdot v] = 0$, $u_0 := \mathbb{E}[(\alpha \cdot v)^2] = \frac{\gamma}{d} \|v\|_2^2 \le \frac{1}{100}$):
$$1 - \frac{1}{2} u_0 \;\le\; \mathrm{Re}\, g(v) \;\le\; 1 - 0.499 u_0, \qquad |\mathrm{Im}\, g(v)| \;\le\; \frac{1}{60} u_0.$$
Hence $|g(v)| \ge \mathrm{Re}\, g(v) \ge 1 - \frac{1}{200} > \frac{1}{2}$, and since $0.499^2 + \frac{1}{3600} - 0.48^2 < 0.02$ while $0.998 - 0.96 = 0.038 > 0.02 u_0$,
$$|g(v)|^2 \;\le\; (1 - 0.499 u_0)^2 + \Big(\frac{u_0}{60}\Big)^2 \;\le\; (1 - 0.48 u_0)^2 \quad \Longrightarrow \quad \frac{1}{2} \;\le\; |g(v)| \;\le\; 1 - 0.48 \frac{\gamma}{d} \|v\|_2^2.$$
For any real $x > 0$, using $1 - \cos t = 2 \sin^2(t/2) \ge 2 t^2 / \pi^2$ on $[0, \pi]$ gives the elementary Bessel bound
$$\frac{1}{2\pi} \int_{-\pi}^{\pi} e^{x \cos t} \, dt = \frac{1}{\pi} \int_0^\pi e^{x \cos t} \, dt \;\le\; \frac{e^x}{\pi} \int_0^\infty e^{-2 x t^2 / \pi^2} \, dt = \sqrt{\frac{\pi}{8}} \, \frac{e^x}{\sqrt{x}} \;<\; \frac{e^x}{\sqrt{x}}.$$
Applying this with $x = d |g(v)| \ge d/2$ gives $\frac{1}{2\pi} \int_{-\pi}^\pi |e^{r e^{i\phi} h_m(e^{i v})}| d\phi \le \frac{\sqrt{2} e^{d |g(v)|}}{\sqrt{d}} \le \frac{\sqrt{2} e^d}{\sqrt{d}} e^{-0.48 \gamma \|v\|_2^2}$. Also $|1 + E| \le 2$, $|P_\tau| \le 2 P_0$, $|s_\alpha(e^{i v})| \le V_0$, and $|\Delta(e^{i v})|^2 \le |\Delta(v)|^2$ (since $|e^{ia} - e^{ib}| = 2|\sin((a-b)/2)| \le |a - b|$). Rescaling $x := \sqrt{\gamma} v \in H_0$ (so $\|x\|_2 > 4 K$ on $\mathcal{B} \setminus \mathcal{C}$) and applying Lemma 4.4(2) gives
$$|\mathrm{Inter}| \;\le\; 4 \sqrt{4\pi} \, \mathcal{M} \cdot e^{-3.5 K^2} \;\le\; 10^{-100} \mathcal{M}.$$

**Step 5 (Core region: $\varphi \in \mathcal{C}$, $\|v\|_2 \le R_{\mathrm{core}}$).**
Write $g(v) = R(v) e^{i \eta(v)}$ with $R(v) = |g(v)| \ge \frac{1}{2}$ and $\eta(v) \in (-\pi/2, \pi/2)$. On $\mathcal{C}$, $|\alpha \cdot v| \le m R_{\mathrm{core}}$, so $\mathbb{E}[|\alpha \cdot v|^3] \le m R_{\mathrm{core}} \frac{\gamma}{d} \|v\|_2^2$ and $\mathbb{E}[(\alpha \cdot v)^4] \le m^2 R_{\mathrm{core}}^2 \frac{\gamma}{d} \|v\|_2^2$. Since $\gamma R_{\mathrm{core}}^2 = 16 K^2$ and $\mathrm{Re}\, g(v) \ge 1/2$:
- $|\mathrm{Im}\, g(v)| \le \frac{1}{6} \mathbb{E}[|\alpha \cdot v|^3] \le \frac{8}{3 d} m K^2 R_{\mathrm{core}}$, so $|d \eta(v)| \le d |\tan \eta(v)| \le 2 d |\mathrm{Im}\, g(v)| \le \frac{16}{3} m K^2 R_{\mathrm{core}} \le 32 m^{-5/2} < 10^{-8}$.
- Using $\mathrm{Re}\, g(v) \le R(v) = \sqrt{(\mathrm{Re}\, g(v))^2 + (\mathrm{Im}\, g(v))^2} \le \mathrm{Re}\, g(v) + (\mathrm{Im}\, g(v))^2 / (2\,\mathrm{Re}\, g(v)) \le \mathrm{Re}\, g(v) + (\mathrm{Im}\, g(v))^2$, we have
  $$0 \;\le\; d R(v) - \Big(d - \frac{\gamma}{2} \|v\|_2^2\Big) \;\le\; \frac{d}{24} \mathbb{E}[(\alpha \cdot v)^4] + d (\mathrm{Im}\, g(v))^2 \;\le\; \frac{2}{3} m^2 K^2 R_{\mathrm{core}}^2 + \frac{64}{9 d} m^2 K^4 R_{\mathrm{core}}^2 \;\le\; 22 m^{-9} < 10^{-30}.$$

Change variables $\psi := \phi + \eta(v)$ in the inner $\phi$-integral on $\mathcal{C}$, so $e^{r e^{i\phi} h_m(e^{i v}) - i d \phi} = e^{i d \eta(v)} e^{d(R(v) e^{i\psi} - i\psi)}$. Split $[-\pi, \pi]$ into $|\psi| \le \frac{20}{\sqrt{d}}$ and $|\psi| > \frac{20}{\sqrt{d}}$.
- **$\psi$-tail ($|\psi| > \frac{20}{\sqrt{d}}$):** Since $R(v) \ge 1/2$ and $\cos\psi \le 1 - 2\psi^2 / \pi^2$, we have $|e^{d R(v) e^{i\psi}}| \le e^{d R(v) - d\psi^2/\pi^2} \le e^{d R(v)} e^{-200/\pi^2} e^{-d\psi^2/(2\pi^2)}$. Integrating $\frac{1}{2\pi} \int_{-\infty}^\infty e^{-d\psi^2/(2\pi^2)} d\psi = \frac{\sqrt{2\pi^3/d}}{2\pi} = \frac{\pi}{\sqrt{2\pi d}}$ and using $e^{d R(v)} \le 2 e^{d - \gamma \|v\|_2^2/2}$, $|1+E| \le 2$, $|P_\tau| \le 2 P_0$, $|s_\alpha| \le V_0$, and $|\Delta(e^{i v})|^2 \le |\Delta(v)|^2$, the $\psi$-tail contributes at most $8 \pi e^{-200/\pi^2} \mathcal{M} < 10^{-6} \mathcal{M}$.
- **$\psi$-core ($|\psi| \le \frac{20}{\sqrt{d}}$):** Here every multiplicative factor is within $10^{-2}$ of its value at $(v, \psi) = (0, 0)$:
  1. $|E(r e^{i(\psi - \eta)}, e^{i v})| < 6.4 \times 10^{-4}$ (Step 1).
  2. By Lemma 4.3(2) and $|e^{i S(\psi - \eta)} - 1| \le S(\frac{20}{\sqrt{d}} + \frac{|d \eta|}{d}) \le 41 m^{-5}$ and $|s_\tau(\mathrm{Sym}^{m-1} U)(e^{i v}) - \dim \mathbb{S}_\tau(\mathbb{C}^D)| \le (m - 1) S R_{\mathrm{core}} \dim \mathbb{S}_\tau(\mathbb{C}^D) \le 12 m^{-3/2} \dim \mathbb{S}_\tau(\mathbb{C}^D)$ (since every weight $\beta$ of $\mathbb{S}_\tau(\mathrm{Sym}^{m-1} U)$ has $|\beta| = (m-1) S$, so $|\beta \cdot v| \le (m-1) S R_{\mathrm{core}}$), we obtain
     $$\left|\frac{P_\tau(r e^{i(\psi - \eta)}, e^{i v})}{P_0} - 1\right| \;\le\; 10^{-3} + 41 m^{-5} + 12 m^{-3/2} \;<\; 2 \times 10^{-3}.$$
  3. Similarly, since every weight $\beta$ of $V_\alpha$ has $|\beta| = |\alpha| \le 2 m^5$, $\big|\frac{\overline{s_\alpha(e^{i v})}}{V_0} - 1\big| \le 2 m^5 R_{\mathrm{core}} \le 12 m^{-5/2} < 10^{-8}$.
  4. Since $\big(\frac{\sin(x/2)}{x/2}\big)^2 \ge 1 - \frac{x^2}{12}$ for $|x| \le 1$ and $|v_a - v_b| \le \sqrt{2} R_{\mathrm{core}}$, we have $1 \ge \frac{|\Delta(e^{i v})|^2}{|\Delta(v)|^2} \ge (1 - \frac{R_{\mathrm{core}}^2}{6})^{\binom{K}{2}} \ge 1 - \frac{K^2 R_{\mathrm{core}}^2}{12} \ge 1 - 3 m^{-11} > 1 - 10^{-40}$.
  5. For the exponential phase/amplitude in $\psi$, set
     $$w := i d \eta(v) + d(R(v) e^{i\psi} - i\psi) - \Big(d - \frac{\gamma}{2} \|v\|_2^2 - \frac{d}{2} \psi^2\Big) = i d \eta(v) + \big(d R(v) - d + \frac{\gamma}{2}\|v\|_2^2\big) + i d(R(v) - 1)\psi + \frac{d}{2}(1 - R(v))\psi^2 + d R(v)\Big(e^{i\psi} - 1 - i\psi + \frac{\psi^2}{2}\Big).$$
     On $\mathcal{C} \times [-\frac{20}{\sqrt{d}}, \frac{20}{\sqrt{d}}]$, the last four terms are bounded in magnitude by $22 m^{-9}$, $9 K^2 \cdot \frac{20}{\sqrt{d}} \le 180 m^{-6}$, $9 K^2 \cdot \frac{400}{d} \le 3600 m^{-16}$, and $d \cdot \frac{8000}{6 d^{3/2}} \le 1400 m^{-10}$, respectively; together with $|d \eta(v)| \le 32 m^{-5/2} < 6 \times 10^{-10}$ (at $m \ge 20{,}000$), the total exponent deviation satisfies $|w| < 10^{-8}$, so applying $|e^w - 1| \le 2 |w|$ (valid for $|w| \le 1/2$) gives $|z_5| := |e^w - 1| \le 2 |w| < 10^{-7}$.

  Multiplying these five factors (with $|(1+z_1)\cdots(1+z_5) - 1| \le 0.01$ since $\sum |z_i| < 3 \times 10^{-3}$), the real part of the integrand on $\mathcal{C} \times [-\frac{20}{\sqrt{d}}, \frac{20}{\sqrt{d}}]$ is at least $0.99$ times the positive reference integrand
  $$\frac{\sqrt{K}}{r^d K! (2\pi)^{K-1}} e^d P_0 V_0 \, e^{-\frac{\gamma}{2}\|v\|_2^2} |\Delta(v)|^2 \, \frac{e^{-\frac{d}{2}\psi^2}}{2\pi}.$$
  Since $\frac{1}{2\pi} \int_{-20/\sqrt{d}}^{20/\sqrt{d}} e^{-d\psi^2/2} d\psi \ge (1 - 10^{-10}) \frac{1}{\sqrt{2\pi d}}$ and $\int_{\|x\|_2 \le 4 K} e^{-\|x\|_2^2/2} |\Delta(x)|^2 d\mathcal{H}^{K-1}(x) \ge (1 - e^{-3.5 K^2}) J_K \ge 0.999 J_K$ (Lemma 4.4(2)), the $\psi$-core real part is at least $0.98 \, \mathcal{M}$.

**Step 6 (Conclusion).**
Combining Steps 3, 4, and 5,
$$a_{\tilde\rho}(d[m]) = \mathrm{Re}\, a_{\tilde\rho}(d[m]) \;\ge\; \big(0.98 - 10^{-6} - 10^{-100} - 10^{-100}\big) \, \mathcal{M} \;\ge\; \frac{1}{2} \mathcal{M} \;>\; 0. \qquad \square$$

---

## 5. Proof of the Main Theorem (Theorem 1.1)

*Proof of Theorem 1.1.*
First prove part (1): let $m \ge m_0 = 20{,}000$, $n \ge m^{61}$, $d \ge 1$, and let $\lambda \vdash dm$ satisfy $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$. Set $K_0 := 60$.

- **Case 1: $\sum_{i = K_0 + 1}^{m^2} \lambda_i \le \frac{n}{2}$.**
  Since $K_0 = 60$ and $m \ge 20{,}000$,
  $$\binom{K_0 + m - 1}{K_0 - 1} = \binom{m + 59}{59} \;\le\; m^{59} \;<\; \frac{1}{2} m^{61} \;\le\; \frac{n}{2}.$$
  Hence $\binom{K_0 + m - 1}{K_0 - 1} + S_{K_0}(\lambda) \le \frac{n}{2} + \frac{n}{2} = n$. By Theorem 2.2 ($K$-Row Tail-Saturation), $\mathrm{mult}_{V_\lambda}(\mathbb{C}[\Sigma_n^m]_d) = a_\lambda(d[m]) > 0$.

- **Case 2: $\sum_{i = K_0 + 1}^{m^2} \lambda_i > \frac{n}{2}$.**
  Write $\lambda = \sum_{k=1}^{m^2} c_k (k \times 1)$ in column multiplicities $c_k := \lambda_k - \lambda_{k+1} \ge 0$ (with $\lambda_{m^2 + 1} := 0$). Then
  $$\frac{n}{2} < \sum_{i = K_0 + 1}^{m^2} \lambda_i = \sum_{k = K_0 + 1}^{m^2} (k - K_0) c_k \;\le\; \left(\max_{K_0 + 1 \le k \le m^2} c_k\right) \cdot \frac{m^4}{2}.$$
  Pick $K \in \{61, \dots, m^2\}$ maximizing $c_k$; then $c_K \ge \frac{n}{m^4} \ge m^{57}$.

  For every $k \in \{1, \dots, m^2\}$, divide $c_k$ by $2m$: write $c_k = q_k (2m) + r_k$ with $q_k \in \mathbb{Z}_{\ge 0}$ and $0 \le r_k < 2m$. Set
  $$\sigma := \sum_{k = 1}^{m^2} r_k (k \times 1).$$
  Then $\ell(\sigma) \le m^2$, $|\sigma| = \sum_{k=1}^{m^2} k r_k \le (2m - 1) \frac{m^2(m^2 + 1)}{2} \le m^5 + m^3 \le 2 m^5$, and $|\sigma| = |\lambda| - 2m \sum_{k=1}^{m^2} k q_k$ is divisible by $m$, so $d_\sigma := |\sigma|/m \le 2 m^4$.

  Choose the positive integer
  $$B := \left\lceil \frac{m^{20} - d_\sigma}{2 K} \right\rceil \;\ge\; 1.$$
  Then $\tilde d := d_\sigma + 2 K B$ satisfies $m^{20} \le \tilde d < m^{20} + 2 K \le m^{20} + 2 m^2 \le 2 m^{20} < n$, and
  $$B \;\le\; \frac{m^{20}}{2 K} + 1 \;\le\; m^{20} \;<\; \frac{m^{57}}{2m} - 1 \;\le\; \left\lfloor \frac{c_K}{2m} \right\rfloor = q_K.$$
  Define $\tilde\rho := \sigma + B \cdot (K \times 2m) \vdash \tilde d m$. By Theorem 4.5, $a_{\tilde\rho}(\tilde d[m]) > 0$. Since $\tilde d \le 2 m^{20} < n$, Proposition 2.1 implies $(\tilde d, \tilde\rho) \in \mathcal{S}(\Sigma_n^m)$.

  Moreover, by Theorem 3.1, for every $k \in \{1, \dots, m^2\}$ we have $(2k, k \times 2m) \in \mathcal{S}(\Sigma_k^m) \subseteq \mathcal{S}(\Sigma_n^m)$ (since $k \le m^2 < n$). Because $q_K - B \ge 0$ and $\mathcal{S}(\Sigma_n^m)$ is a semigroup,
  $$(d, \lambda) = (\tilde d, \tilde\rho) + \sum_{\substack{1 \le k \le m^2 \\ k \ne K}} q_k \, (2k, k \times 2m) + (q_K - B) \, (2K, K \times 2m) \;\in\; \mathcal{S}(\Sigma_n^m).$$
  This proves part (1).

For part (2): for $m \ge m_0$, $C_0 m^{61} \ge m^{61}$, so part (1) and Lemma 2.0(2) apply; for $1 \le m < m_0$, $n \ge C_0 m^{61} \ge \binom{m^2 + m - 1}{m}$, so Lemma 2.0(3) and Lemma 2.0(2) apply. Part (3) follows immediately from part (2) and the inclusions of Lemma 2.0(1) for $m \ge 2$ (and at $m = 1$, $\Sigma_n^1 = \overline{\mathrm{GL}_{n^2} \cdot \mathrm{Pow}_n^1} = \overline{\mathrm{GL}_{n^2} \cdot \mathrm{IMM}_{n,1}} = V^*$ directly). $\square$

---

## 6. Mechanical Verification Summary and What Is Not Established

- **Mechanical Verification (`verify.py`):** The pure-stdlib exact-arithmetic script `verify.py` (zero `float`, zero `complex`, zero `/` division, zero negative exponents, verified by self-AST inspection) passes `.venv/bin/python -B -W error -u verify.py` and independently checks:
  1. Exact equality of the $U(K) \times U(t)$ branching formula (Lemma 4.1) against Murnaghan–Nakayama plethysm across zero, multiplicity-$1$, and higher-multiplicity partitions;
  2. Exact equality of the closed-form rectangle evaluation $H_{m,k}(q)$ (Theorem 3.1) against brute-force tensor contraction, plus $\frac{1}{2}\binom{2m}{m} > m^2$ for $3 \le m \le 200$;
  3. Exact rational verification of the second moment formula $\mathbb{E}[(\alpha \cdot v)^2] = \frac{m(m+K)}{K(K+1)} \|v\|_2^2$ (Lemma 4.2(1));
  4. Exact rational verification of the trigonometric kernel bound $D_s(\psi) \le 1 - \delta^2/12$ (Lemma 4.2(2)) on dense rational grids;
  5. Exact rational/integer verification of every explicit numerical threshold inequality in Lemmas 4.3, 4.4, Theorem 4.5, and Theorem 1.1 at $m_0 = 20{,}000$, $K_0 = 60$, $E = 20$.
- **What Is Not Established:**
  - **Problem 1 of `TARGET.md` (GCT multiplicity obstructions):** Theorem 1.1 rules out *occurrence* obstructions ($\mathrm{mult}_\lambda(\mathbb{C}[\overline{\mathrm{GL} \cdot \mathrm{IMM}_{n,m}}]_d) = 0$) in the unpadded setting, just as `BIP19` ruled them out in the padded setting. It does **not** rule out *multiplicity* obstructions ($\mathrm{mult}_\lambda(\mathbb{C}[\overline{\mathrm{GL}\cdot \mathrm{per}_m}]_d) > \mathrm{mult}_\lambda(\mathbb{C}[\overline{\mathrm{GL}\cdot \mathrm{IMM}_{n,m}}]_d) > 0$) for either padded $\det_n$ or unpadded $\mathrm{IMM}_{n,m}$ (note that our Theorem 4.5 establishes positivity $a_{\tilde\rho} > 0$, not full multiplicity saturation for $d > n$).
  - The exponent $61$ in $n \ge C_0 m^{61}$ is not optimized; splitting $d$ across $K \le m$ vs. $K > m$ can lower it further.
