# Improved Bounds $8 \le \operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 9$ and Complete Singular-Slice Classification for $4 \times 4 \times 4$ Complex Tensors

- **Target:** `targets/atkinson-1980-max-rank-4x4x4-c`
- **Primary Sources:**
  - M. D. Atkinson and N. M. Stephens, *"On the maximal multiplicative complexity of a family of bilinear forms"*, *Linear Algebra Appl.* 27 (1979), 1–8.
  - M. D. Atkinson and S. Lloyd, *"Bounds on the ranks of some 3-tensors"*, *Linear Algebra Appl.* 31 (1980), 19–31.
  - T. Sumi, M. Miyazaki, and T. Sakata, *"About the maximal rank of 3-tensors over the real and the complex number field"*, *Ann. Inst. Stat. Math.* 62 (2010), 807–822 (`arXiv:0806.4048v2`), Theorem 4.5.
  - W. Bruzda, S. Friedland, and K. Życzkowski, *"Tensor rank and entanglement of pure quantum states"*, *Linear and Multilinear Algebra* (`arXiv:1912.06854v4`), §4.6, eq. (4.28) (`\label{maxgenrank4}`, `rank_KZ22.tex` L1512).
  - J. Buczyński and M. Michałek, *"The asymptotics of maximal rank of three-way tensors"*, `arXiv:2611.34052v1` (Nov 2026), eq. (1.2).
  - J. Yang, *"Maximal rank of $4 \times 4 \times 4$ and $k \times 4 \times 3$ tensors over $\mathbb{F}_2$"*, `arXiv:2609.05648v1` (Sep 2026).
  - M. Bläser, *"Lower bounds for the bilinear complexity of associative algebras"*, *Comput. Complex.* 9 (2000), 73–112 (and *CCC* 2002; cf. W. Büchi & M. Clausen 1985; P. Bürgisser, M. Clausen, & M. A. Shokrollahi, *Algebraic Complexity Theory*, 1997, Ch. 17).
- **Label:** Written proof, verified by exact pure-stdlib symbolic/integer computation (`verify.py`, pure Python standard library, zero floating-point/complex/division operations). Note: this is an internal mathematical proof and mechanical verification, not external peer review.

---

## 1. Exact Problem Statement, Main Results, and Honest Scope

### 1.1 Exact Quoted Statement from the Primary Sources

In `arXiv:1912.06854v4` (§4.6, eq. (4.28), `rank_KZ22.tex` L1503–1512), Bruzda, Friedland, and Życzkowski record the classical upper bound of Atkinson–Stephens (1979) and Atkinson–Lloyd (1980) alongside the generic rank of Lickteig (1985):

> *"The papers [AS79, AL80] give the following upper bounds on the rank of $3$-tensors ... These results and the known results that $r(m,m,m) = \lceil \frac{m^3}{3m-2} \rceil$ for $m > 3$ [Lik85] yield:*
> $$r_{\textrm{max}}(4,4,4) \le 10, \quad r_{\textrm{gen}}(4,4,4) = 7.\text{"}$$

This same upper bound $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 10$ is cited as the sharpest known bound at $n = 4$ in Buczyński–Michałek (`arXiv:2611.34052v1`, Nov 2026, eq. (1.2)), leaving the exact value $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \in \{7, 8, 9, 10\}$ open since 1980 (in contrast to $\mathbb{F}_2$, where Yang `arXiv:2609.05648v1` settled $\operatorname{MaxR}_{\mathbb{F}_2}(4,4,4) = 9$ in September 2026).

### 1.2 Main Theorems

We strictly improve **both** endpoints of the classical interval $[7, 10]$, narrowing $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4)$ to $\{8, 9\}$, and completely resolve the singular-slice regime at rank $\le 8$:

> **Theorem 1 (Improved Upper Bound: $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 9$).**
> Every complex $4 \times 4 \times 4$ tensor $T \in \mathbb{C}^4 \otimes \mathbb{C}^4 \otimes \mathbb{C}^4$ satisfies
> $$\operatorname{rank}_{\mathbb{C}}(T) \le 9.$$
> In particular, $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 9$, unconditionally improving the 1980 Atkinson–Lloyd upper bound of $10$.

> **Theorem 2 (Exact Rank-$8$ Witness over Every Field $\mathbb{F}$).**
> Let $T^* = (A_1; A_2; A_3; A_4) \in \mathbb{F}^{4 \times 4 \times 4}$ be the explicit $\{-1, 0, 1\}$-tensor with frontal slices
> $$A_1 = I_4, \qquad A_2 = E_{13} + E_{24}, \qquad A_3 = E_{14}, \qquad A_4 = E_{12} - E_{34}.$$
> Then over **every** field $\mathbb{F}$ (of arbitrary characteristic, including $\mathbb{C}, \mathbb{R}, \mathbb{Q}, \mathbb{F}_p$),
> $$\operatorname{rank}_{\mathbb{F}}(T^*) = 8.$$
> In particular, $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \ge 8 > 7 = r_{\mathrm{gen}}(4, 4, 4)$.

> **Corollary.** $8 \le \operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 9$.

> **Theorem 3 (Complete Singular-Slice Theorem).**
> Let $T \in \mathbb{C}^4 \otimes \mathbb{C}^4 \otimes \mathbb{C}^4$. If the $4$-variable slice-span determinant polynomial vanishes identically in at least one of the three modes (i.e., $f_A \equiv 0$, $f_B \equiv 0$, or $f_C \equiv 0$), then
> $$\operatorname{rank}_{\mathbb{C}}(T) \le 8.$$

### 1.3 Scope, Attribution, and What Is Not Established

To avoid any overclaiming:
- **Exact determination between $8$ and $9$ remains open:** We narrow the 46-year-old interval $\{7, 8, 9, 10\}$ to $\{8, 9\}$ (improving both endpoints and ruling out $7$ and $10$), but we do **not** establish whether $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4)$ equals $8$ or $9$. By Theorem 3 and standard reductions (Sections 2–3), any hypothetical rank-$9$ complex $4 \times 4 \times 4$ tensor must be concise in all three modes, have no rank-$1$ slice in any mode, have nonzero non-square-free determinant polynomials $f_A, f_B, f_C \not\equiv 0$ in all three modes, and admit no simultaneously diagonalizable regular pencil in any mode.
- **Historical attribution for Theorem 2:** As verified in Section 4, $T^*$ is $GL_4^3$-equivalent to the multiplication tensor of the $4$-dimensional exterior (Grassmann) algebra $\Lambda(\mathbb{F}^2) = \mathbb{F}\langle x, y \rangle / (x^2, y^2, xy + yx)$. Over $\mathbb{C}$, $\Lambda(\mathbb{C}^2)$ is a non-commutative local associative algebra of dimension $4$ with $t = 1$ maximal two-sided ideal, so the strict inequality $\operatorname{rank}_{\mathbb{C}}(\Lambda(\mathbb{C}^2)) > 2 \cdot 4 - 1 = 7$ is also an implicit corollary of minimal-rank algebra characterizations (Büchi–Clausen 1985; Bürgisser–Clausen–Shokrollahi 1997, Ch. 17; Bläser 2000, 2002). However, this implication $\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \ge 8$ was not noted in the tensor-rank surveys (`arXiv:1912.06854v4` §4.6 eq. (4.28), `arXiv:2611.34052v1` eq. (1.2)), which record the range $[7, 10]$. Our proof of Theorem 2 is completely elementary, self-contained, valid over **every** field $\mathbb{F}$ of any characteristic (including $\operatorname{char}(\mathbb{F}) = 2$, where $\Lambda(\mathbb{F}^2) = \mathbb{F}[x,y]/(x^2, y^2)$ becomes commutative yet retains rank $8$), and accompanied by an explicit $\{-1, 0, 1\}$ rank-$8$ decomposition over $\mathbb{Z}$.
- **Single external ingredient in Theorems 1 and 3:** Our proofs of Theorems 1 and 3 are completely elementary and self-contained apart from the single classical theorem $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 3) \le 7$ (stated by Atkinson–Stephens 1979 and proved in full detail by Sumi–Miyazaki–Sakata 2010, `arXiv:0806.4048v2` Theorem 4.5: $\operatorname{MaxR}_{\mathbb{C}}(n, n, 3) \le 2n - 1$). Theorem 2 uses zero external theorems.

---

## 2. Preliminaries and Notation

Let $\mathbb{F}$ be a field and let $T \in \mathbb{F}^m \otimes \mathbb{F}^n \otimes \mathbb{F}^p$ be a $3$-tensor. We identify $T$ with the $p$-tuple of $m \times n$ frontal slices $T = (A_1; \dots; A_p)$, where $(A_k)_{ij} = T_{ijk}$. The *tensor rank* $\operatorname{rank}_{\mathbb{F}}(T)$ is the smallest $r \ge 0$ such that
$$T = \sum_{\ell=1}^{r} u_\ell \otimes v_\ell \otimes w_\ell \qquad (u_\ell \in \mathbb{F}^m,\; v_\ell \in \mathbb{F}^n,\; w_\ell \in \mathbb{F}^p),$$
equivalently the minimum number $r$ of rank-$1$ matrices $R_1, \dots, R_r \in \mathbb{F}^{m \times n}$ whose linear span contains $W := \operatorname{span}_{\mathbb{F}}(A_1, \dots, A_p)$.

We write $E_{ij}$ for the standard matrix unit with $1$ in entry $(i, j)$ and $0$ elsewhere, and $e_1, \dots, e_4$ for the standard basis of $\mathbb{F}^4$. We record four elementary invariance and upper-bound facts:

1. **$GL^3$- and mode-permutation invariance:** For any $(P, Q, R) \in GL_m(\mathbb{F}) \times GL_n(\mathbb{F}) \times GL_p(\mathbb{F})$, replacing $(A_1; \dots; A_p)$ by $\bigl(\sum_{s=1}^p R_{ks} P A_s Q\bigr)_{k=1}^p$ preserves tensor rank, as does permuting the three modes (e.g., transposing all slices, or viewing mode-$1$ slices $(M^{(A)}_i)_{jk} = T_{ijk}$ or mode-$2$ slices $(M^{(B)}_j)_{ik} = T_{ijk}$).
2. **Mode determinants:** For $T \in \mathbb{C}^{4 \times 4 \times 4}$, define the three homogeneous quartics
   $$f_C(x) = \det\!\Bigl(\sum_{k=1}^4 x_k A_k\Bigr), \quad f_A(x) = \det\!\Bigl(\sum_{i=1}^4 x_i M^{(A)}_i\Bigr), \quad f_B(x) = \det\!\Bigl(\sum_{j=1}^4 x_j M^{(B)}_j\Bigr).$$
   The condition $f_C \equiv 0$ is $GL_4(\mathbb{C})^3$-invariant (and similarly for $f_A, f_B$).
3. **Simultaneously diagonalizable pencils:** If $B_1, B_2 \in M_4(\mathbb{F})$ with $B_2$ invertible and $B_2^{-1} B_1$ diagonalizable over $\mathbb{F}$, i.e., $B_2^{-1} B_1 = S \Lambda S^{-1}$ for diagonal $\Lambda \in M_4(\mathbb{F})$ and $S \in GL_4(\mathbb{F})$, then $(B_2 S)^{-1} B_2 S = I_4$ and $(B_2 S)^{-1} B_1 S = \Lambda$ are both diagonal, so $\operatorname{rank}_{\mathbb{F}}(B_1; B_2) \le 4$ (and $= 4$).
4. **Classical $4 \times 4 \times 3$ bound:** By Sumi–Miyazaki–Sakata (2010, Theorem 4.5; stated in Atkinson–Stephens 1979), $\operatorname{MaxR}_{\mathbb{C}}(4, 4, 3) \le 2 \cdot 4 - 1 = 7$. By mode symmetry, $\operatorname{MaxR}_{\mathbb{C}}(4, 3, 4) = \operatorname{MaxR}_{\mathbb{C}}(3, 4, 4) \le 7$. Consequently, if $T \in \mathbb{C}^{4 \times 4 \times 4}$ is non-concise in some mode, then $\operatorname{rank}_{\mathbb{C}}(T) \le 7$; and if some row, column, or frontal slice of $T$ (viewed as a $4 \times 4$ matrix) has rank $k \le 2$, subtracting it yields $\operatorname{rank}_{\mathbb{C}}(T) \le k + 7$.

---

## 3. Proof of Theorem 1 ($\operatorname{MaxR}_{\mathbb{C}}(4, 4, 4) \le 9$)

We begin with three completely self-contained linear-algebraic lemmas.

### Lemma 3.1 (Universal Diagonal Perturbation of $4 \times 4 \times 2$ Pencils)

*For every pair of complex matrices $B_1, B_2 \in M_4(\mathbb{C})$, there exist diagonal matrices $D_1, D_2 \in M_4(\mathbb{C})$ such that $B_2 - D_2$ is invertible and $(B_2 - D_2)^{-1}(B_1 - D_1)$ has four distinct eigenvalues; in particular,*
$$\operatorname{rank}_{\mathbb{C}}(B_1 - D_1;\; B_2 - D_2) = 4.$$

**Proof.** For $t \in \mathbb{C} \setminus \{0\}$, set $D_1(t) := t \operatorname{diag}(1, 2, 3, 4)$ and $D_2(t) := -t I_4$. Consider the polynomial
$$p_t(\lambda) := \det\!\bigl((B_1 - D_1(t)) + \lambda (B_2 - D_2(t))\bigr) = t^4 \det\!\Bigl(\operatorname{diag}(\lambda - 1, \lambda - 2, \lambda - 3, \lambda - 4) + t^{-1}(B_1 + \lambda B_2)\Bigr).$$
Write $q_\epsilon(\lambda) := t^{-4} p_t(\lambda)$ with $\epsilon := t^{-1}$. The leading $\lambda^4$-coefficient of $q_\epsilon(\lambda)$ is $\det(I_4 + \epsilon B_2)$, which equals $1$ at $\epsilon = 0$. Moreover, $q_0(\lambda) = (\lambda - 1)(\lambda - 2)(\lambda - 3)(\lambda - 4)$ has four distinct roots, so its discriminant satisfies
$$\operatorname{disc}_\lambda(q_0) = \prod_{1 \le i < j \le 4} (i - j)^2 = (1 \cdot 2 \cdot 3 \cdot 1 \cdot 2 \cdot 1)^2 = 144 \neq 0.$$
Since $\det(I_4 + \epsilon B_2)$ and $\operatorname{disc}_\lambda(q_\epsilon)$ are polynomials in $\epsilon$ that are nonzero at $\epsilon = 0$ (equivalently, $\det(B_2 - D_2(t))$ is monic of degree $4$ in $t$ and $\operatorname{disc}_\lambda(p_t)$ has leading term $144 t^{24}$), both are nonzero for all sufficiently large $t \in \mathbb{C}$. Choosing any such $t$, $B_2 - D_2(t)$ is invertible and $(B_2 - D_2(t))^{-1}(B_1 - D_1(t))$ has four distinct eigenvalues, hence is diagonalizable over $\mathbb{C}$. By Section 2(3), $\operatorname{rank}_{\mathbb{C}}(B_1 - D_1(t); B_2 - D_2(t)) = 4$. $\square$

### Lemma 3.2 (Rank-$1$ Diagonalizable Perturbation)

*Let $M \in M_4(\mathbb{C})$. If $M$ is **not** similar to $J_2(\alpha) \oplus J_2(\alpha)$ for any $\alpha \in \mathbb{C}$, then there exists a matrix $R \in M_4(\mathbb{C})$ of $\operatorname{rank}(R) \le 1$ such that $M - R$ is diagonalizable over $\mathbb{C}$.*

**Proof.** Conjugating $M$ into Jordan canonical form preserves rank-$1$ perturbations and diagonalizability. We treat each possible Jordan block partition of $4$:

1. **Partition $(1, 1, 1, 1)$:** $M$ is already diagonalizable; take $R = 0$.
2. **Partition $(4)$, $M = J_4(\alpha)$:** Take $R = -E_{41}$ ($\operatorname{rank}(R) = 1$). Then
   $$\det\bigl(\lambda I_4 - (M - R)\bigr) = (\lambda - \alpha)^4 - 1,$$
   which has four distinct roots $\alpha + 1, \alpha + i, \alpha - 1, \alpha - i$ (discriminant $-256 \neq 0$), so $M - R$ is diagonalizable.
3. **Partition $(3, 1)$, $M = J_3(\alpha) \oplus J_1(\beta)$:** Take $R = -E_{31}$ ($\operatorname{rank}(R) = 1$). The top-left $3 \times 3$ block $J_3(\alpha) + E_{31}$ has characteristic polynomial $(\lambda - \alpha)^3 - 1$ with three distinct roots (discriminant $-27 \neq 0$), hence is diagonalizable, and the $1 \times 1$ block $J_1(\beta)$ is already diagonal. Thus their direct sum $M - R$ is diagonalizable (even if $\beta$ coincides with one of the three roots).
4. **Partition $(2, 1, 1)$, $M = J_2(\alpha) \oplus J_1(\beta) \oplus J_1(\gamma)$:** Take $R = -E_{21}$ ($\operatorname{rank}(R) = 1$). The top-left $2 \times 2$ block $J_2(\alpha) + E_{21}$ has characteristic polynomial $(\lambda - \alpha)^2 - 1$ with distinct roots $\alpha \pm 1$, hence is diagonalizable, and $J_1(\beta) \oplus J_1(\gamma)$ is diagonal. Thus $M - R$ is diagonalizable.
5. **Partition $(2, 2)$ with distinct eigenvalues, $M = J_2(\alpha) \oplus J_2(\beta)$, $\alpha \neq \beta$:** Set $\delta := (\alpha - \beta)/2 \neq 0$ and take the rank-$1$ matrix
   $$R := -\delta^2 (e_2 + e_4)(e_1 + e_3)^T = -\delta^2 \begin{pmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 \end{pmatrix}.$$
   Setting $\mu := \lambda - (\alpha + \beta)/2$ (so $\lambda - \alpha = \mu - \delta$ and $\lambda - \beta = \mu + \delta$), direct expansion (or the matrix determinant lemma applied to $A = \lambda I_4 - M$) gives
   $$\det\bigl(\lambda I_4 - (M - R)\bigr) = (\mu - \delta)^2(\mu + \delta)^2 - \delta^2\bigl((\mu + \delta)^2 + (\mu - \delta)^2\bigr) = \mu^4 - 4\delta^2 \mu^2 - \delta^4.$$
   Its roots satisfy $\mu^2 = (2 \pm \sqrt{5})\delta^2$. Since $2 + \sqrt{5} > 0$ and $2 - \sqrt{5} < 0$ are distinct and nonzero, there are four distinct complex roots $\mu \in \bigl\{\pm \delta\sqrt{2 + \sqrt{5}},\; \pm i\delta\sqrt{\sqrt{5} - 2}\bigr\}$ (equivalently, the quartic discriminant with respect to $\lambda$ is $-\frac{25}{16}(\alpha - \beta)^{12} \neq 0$). Hence $M - R$ is diagonalizable. $\square$

### Lemma 3.3 (Non-Existence of a $3$-Dimensional Space of $J_2(\alpha) \oplus J_2(\alpha)$ Matrices in $\mathfrak{sl}_4(\mathbb{C})$)

*No $3$-dimensional linear subspace $V_3 \subset \mathfrak{sl}_4(\mathbb{C})$ has the property that every nonzero matrix $M \in V_3 \setminus \{0\}$ is similar to $J_2(\alpha) \oplus J_2(\alpha)$ for some $\alpha \in \mathbb{C}$.*

**Proof.** Suppose for contradiction that such a $3$-dimensional subspace $V_3 \subset \mathfrak{sl}_4(\mathbb{C})$ exists. For any $M \in V_3 \setminus \{0\}$ similar to $J_2(\alpha) \oplus J_2(\alpha)$, we have $0 = \operatorname{tr}(M) = 4\alpha$, so $\alpha = 0$. Thus every $M \in V_3 \setminus \{0\}$ satisfies $M^2 = 0$ and $\operatorname{rank}(M) = 2$.

Pick any nonzero $A_1 \in V_3$ and conjugate $V_3$ so that $A_1 = \begin{pmatrix} 0 & I_2 \\ 0 & 0 \end{pmatrix}$. Write an arbitrary $B \in V_3$ in $2 \times 2$ blocks as $B = \begin{pmatrix} X & Y \\ Z & W \end{pmatrix}$. Because $(A_1 + t B)^2 = 0$ for all $t \in \mathbb{C}$ while $A_1^2 = B^2 = 0$, the coefficient of $t$ yields
$$0 = A_1 B + B A_1 = \begin{pmatrix} Z & X + W \\ 0 & Z \end{pmatrix},$$
whence $Z = 0$ and $W = -X$. Then $0 = B^2 = \begin{pmatrix} X^2 & XY - YX \\ 0 & X^2 \end{pmatrix}$ forces $X^2 = 0$.

Thus the linear map $\varphi : V_3 \to M_2(\mathbb{C})$ defined by $\varphi(B) = X$ takes values inside a linear subspace $N := \operatorname{im}(\varphi) \subseteq M_2(\mathbb{C})$ consisting solely of nilpotent $2 \times 2$ matrices. We claim $\dim N \le 1$: if $X_1 \in N \setminus \{0\}$, conjugate $N$ in $GL_2(\mathbb{C})$ so $X_1 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$; then for any $X_2 = \begin{pmatrix} a & b \\ c & -a \end{pmatrix} \in N$, $(X_1 + t X_2)^2 = 0$ implies $X_1 X_2 + X_2 X_1 = \begin{pmatrix} c & 0 \\ 0 & c \end{pmatrix} = 0$, so $c = 0$, and $X_2^2 = a^2 I_2 = 0$ forces $a = 0$, giving $X_2 = b X_1 \in \mathbb{C} X_1$.

By rank-nullity, $\dim \ker(\varphi) = \dim V_3 - \dim N \ge 3 - 1 = 2$. Every element of $\ker(\varphi)$ has the form $\begin{pmatrix} 0 & Y \\ 0 & 0 \end{pmatrix}$ with rank equal to $\operatorname{rank}(Y)$. Choosing two linearly independent matrices $Y_1, Y_2$ arising from $\ker(\varphi)$, the binary quadratic form $\det(s Y_1 + t Y_2)$ has a nonzero root $(s_0, t_0) \in \mathbb{C}^2 \setminus \{(0, 0)\}$ because $\mathbb{C}$ is algebraically closed. Then $Y_0 := s_0 Y_1 + t_0 Y_2 \neq 0$ satisfies $\det(Y_0) = 0$, so $\operatorname{rank}(Y_0) = 1$, and $B_0 := \begin{pmatrix} 0 & Y_0 \\ 0 & 0 \end{pmatrix} \in V_3 \setminus \{0\}$ has $\operatorname{rank}(B_0) = 1 \neq 2$, a contradiction. $\square$

### Proof of Theorem 1

Let $T = (A_1; A_2; A_3; A_4) \in \mathbb{C}^{4 \times 4 \times 4}$, and let $W = \operatorname{span}_{\mathbb{C}}(A_1, A_2, A_3, A_4)$. If $\dim W \le 3$, then $\operatorname{rank}_{\mathbb{C}}(T) \le \operatorname{MaxR}_{\mathbb{C}}(4, 4, 3) \le 7 \le 9$. Assume $\dim W = 4$. We split into two exhaustive branches according to $f_C(x) = \det(\sum_{k=1}^4 x_k A_k)$.

**Branch 1: $f_C \equiv 0$ (every matrix in $W$ is singular).**
Let $r := \max_{M \in W} \operatorname{rank}(M) \in \{1, 2, 3\}$.
- If $r \le 2$, then $\operatorname{rank}_{\mathbb{C}}(T) \le \sum_{k=1}^4 \operatorname{rank}(A_k) \le 8 \le 9$.
- If $r = 3$, choose a basis $(A_1, A_2, A_3, A_4)$ of $W$ with $\operatorname{rank}(A_4) = 3$, and apply $GL_4(\mathbb{C}) \times GL_4(\mathbb{C})$ so that $A_4 = \operatorname{diag}(I_3, 0)$. Write
  $$A_k = \begin{pmatrix} M_k & u_k \\ v_k^T & c_k \end{pmatrix} \qquad (k = 1, 2, 3),$$
  with $M_k \in M_3(\mathbb{C})$, $u_k, v_k \in \mathbb{C}^3$, $c_k \in \mathbb{C}$. Set $U := [u_1, u_2, u_3] \in M_3(\mathbb{C})$, $V := [v_1, v_2, v_3] \in M_3(\mathbb{C})$, $M(t) := \sum_{k=1}^3 t_k M_k$, $u(t) := U t$, $v(t) := V t$, and $c(t) := \sum_{k=1}^3 t_k c_k$. For all sufficiently small $t = (t_1, t_2, t_3)^T \in \mathbb{C}^3$, $I_3 + M(t)$ is invertible, so the Schur complement identity yields
  $$0 \equiv \det\bigl(A_4 + t_1 A_1 + t_2 A_2 + t_3 A_3\bigr) = \det(I_3 + M(t)) \Bigl(c(t) - v(t)^T (I_3 + M(t))^{-1} u(t)\Bigr).$$
  Expanding in powers of $t$ near $0$:
  - Degree $1$: $c(t) \equiv 0$, so $c_1 = c_2 = c_3 = 0$.
  - Degree $2$: $t^T (V^T U) t = v(t)^T u(t) \equiv 0$, so the $3 \times 3$ matrix $V^T U$ is **skew-symmetric**.
  Because every $3 \times 3$ skew-symmetric matrix has determinant $0$ (odd order), $\det(V)\det(U) = \det(V^T U) = 0$, so $\operatorname{rank}(U) \le 2$ or $\operatorname{rank}(V) \le 2$.
  - If $\operatorname{rank}(U) \le 2$, then Column $4$ of $T$ is supported in slices $1, 2, 3$ as $u_1, u_2, u_3$ (with $c_k = 0$ and Column $4$ of $A_4$ zero), so Column $4$ of $T$ has tensor rank $\operatorname{rank}(U) \le 2$. Subtracting Column $4$ leaves a $4 \times 3 \times 4$ tensor of rank $\le \operatorname{MaxR}_{\mathbb{C}}(4, 3, 4) \le 7$, giving $\operatorname{rank}_{\mathbb{C}}(T) \le 2 + 7 = 9$.
  - Symmetrically, if $\operatorname{rank}(V) \le 2$, subtracting Row $4$ leaves a $3 \times 4 \times 4$ tensor of rank $\le 7$, giving $\operatorname{rank}_{\mathbb{C}}(T) \le 2 + 7 = 9$.

*(Note: Theorem 3 in Section 5 sharpens Branch 1 all the way to $\operatorname{rank}_{\mathbb{C}}(T) \le 8$.)*

**Branch 2: $f_C \not\equiv 0$ ($W$ contains an invertible matrix).**
Choose a basis of $W$ whose fourth matrix $A_4$ is invertible, and left-multiply all slices by $A_4^{-1}$ so that $A_4 = I_4$. Since $\operatorname{tr}(I_4) = 4 \neq 0$, the traceless subspace $V_3 := W \cap \mathfrak{sl}_4(\mathbb{C})$ has dimension $3$, and $W = V_3 \oplus \mathbb{C} I_4$.

By Lemma 3.3, there exists a nonzero matrix $M \in V_3 \setminus \{0\}$ that is **not** similar to $J_2(\alpha) \oplus J_2(\alpha)$ for any $\alpha \in \mathbb{C}$. By Lemma 3.2, there exist $R \in M_4(\mathbb{C})$ with $\operatorname{rank}(R) \le 1$, $S \in GL_4(\mathbb{C})$, and a diagonal matrix $D_3 \in M_4(\mathbb{C})$ such that
$$S^{-1}(M - R)S = D_3.$$
Complete $\{M, I_4\}$ to a basis $\{B_1, B_2, M, I_4\}$ of $W$. Conjugating all four slices by $S$ (which preserves $I_4$ and tensor rank), $T$ is $GL_4(\mathbb{C})^3$-equivalent to
$$\widetilde{T} = \bigl(\widetilde{B}_1;\; \widetilde{B}_2;\; D_3 + \widetilde{R};\; I_4\bigr),$$
where $\widetilde{B}_k := S^{-1} B_k S$ ($k = 1, 2$) and $\widetilde{R} := S^{-1} R S$ satisfies $\operatorname{rank}(\widetilde{R}) \le 1$.

Apply Lemma 3.1 to the pair $(\widetilde{B}_1, \widetilde{B}_2)$ to obtain diagonal matrices $D_1, D_2 \in M_4(\mathbb{C})$ with $\operatorname{rank}_{\mathbb{C}}(\widetilde{B}_1 - D_1;\; \widetilde{B}_2 - D_2) = 4$. Decompose $\widetilde{T}$ as
$$\widetilde{T} = \underbrace{(\widetilde{B}_1 - D_1;\; \widetilde{B}_2 - D_2;\; 0;\; 0)}_{\text{rank } = 4} \;+\; \underbrace{(D_1;\; D_2;\; D_3;\; I_4)}_{\text{all diagonal } \implies \text{rank } \le 4} \;+\; \underbrace{(0;\; 0;\; \widetilde{R};\; 0)}_{\text{rank } \le 1}.$$
By subadditivity of tensor rank, $\operatorname{rank}_{\mathbb{C}}(T) = \operatorname{rank}_{\mathbb{C}}(\widetilde{T}) \le 4 + 4 + 1 = 9$. $\square$

---

## 4. Proof of Theorem 2 (Exact Rank-$8$ Witness over Every Field $\mathbb{F}$)

Let $\mathbb{F}$ be an arbitrary field, and let $T^* = (A_1; A_2; A_3; A_4) \in \mathbb{F}^{4 \times 4 \times 4}$ have slices
$$A_1 = \begin{pmatrix} 1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1 \end{pmatrix}, \quad A_2 = \begin{pmatrix} 0&0&1&0\\0&0&0&1\\0&0&0&0\\0&0&0&0 \end{pmatrix}, \quad A_3 = \begin{pmatrix} 0&0&0&1\\0&0&0&0\\0&0&0&0\\0&0&0&0 \end{pmatrix}, \quad A_4 = \begin{pmatrix} 0&1&0&0\\0&0&0&0\\0&0&0&-1\\0&0&0&0 \end{pmatrix}.$$
*(Remark on algebra structure: in the basis $(1, x, y, xy)$ of the exterior algebra $\Lambda(\mathbb{F}^2) = \mathbb{F}\langle x, y \rangle / (x^2, y^2, xy + yx)$, the left-multiplication matrices are $L_1 = I_4$, $L_x = E_{21} + E_{43}$, $L_y = E_{31} - E_{42}$, $L_{xy} = E_{41}$. Transposing all four matrices and conjugating by the permutation matrix swapping indices $2 \leftrightarrow 3$ yields precisely $(A_1, A_2, A_4, A_3)$.)*

### Lemma 4.1 (Substitution Method for Two Slices)

*Let $T = (A_1; A_2; A_3; A_4) \in \mathbb{F}^{4 \times 4 \times 4}$ with $A_3, A_4$ linearly independent. Then there exist scalars $\alpha_1, \alpha_2, \beta_1, \beta_2 \in \mathbb{F}$ such that*
$$\operatorname{rank}_{\mathbb{F}}(T) \ge 2 + \operatorname{rank}_{\mathbb{F}}\bigl(A_1 + \alpha_1 A_3 + \beta_1 A_4;\; A_2 + \alpha_2 A_3 + \beta_2 A_4\bigr).$$

**Proof.** Let $T = \sum_{\ell=1}^r u_\ell \otimes v_\ell \otimes w_\ell$ be an optimal rank-$r$ decomposition over $\mathbb{F}$, where $w_\ell = (w_{\ell 1}, w_{\ell 2}, w_{\ell 3}, w_{\ell 4})^T \in \mathbb{F}^4$. Since $A_3 = \sum_{\ell=1}^r w_{\ell 3} u_\ell v_\ell^T$ and $A_4 = \sum_{\ell=1}^r w_{\ell 4} u_\ell v_\ell^T$ are linearly independent, the $2 \times r$ matrix $\begin{pmatrix} w_{13} & \cdots & w_{r3} \\ w_{14} & \cdots & w_{r4} \end{pmatrix}$ has rank $2$. Reindexing the $r$ rank-$1$ terms so that its last two columns are linearly independent, there exist unique scalars $\alpha_1, \beta_1, \alpha_2, \beta_2 \in \mathbb{F}$ such that for $k \in \{1, 2\}$ and $\ell \in \{r - 1, r\}$,
$$w_{\ell k} + \alpha_k w_{\ell 3} + \beta_k w_{\ell 4} = 0.$$
Then $A_1 + \alpha_1 A_3 + \beta_1 A_4$ and $A_2 + \alpha_2 A_3 + \beta_2 A_4$ both lie in the span of the first $r - 2$ rank-$1$ matrices $u_1 v_1^T, \dots, u_{r-2} v_{r-2}^T$, proving $\operatorname{rank}_{\mathbb{F}}(A_1 + \alpha_1 A_3 + \beta_1 A_4;\; A_2 + \alpha_2 A_3 + \beta_2 A_4) \le r - 2$. $\square$

### Lemma 4.2 (Exact Rank of $(I_4; J_2(0) \oplus J_2(0))$ over Every Field)

*Let $\mathbb{F}$ be any field and let $N \in M_4(\mathbb{F})$ satisfy $N^2 = 0$ and $\operatorname{rank}(N) = 2$. Then $\operatorname{rank}_{\mathbb{F}}(I_4; N) \ge 6$.*

**Proof.** Suppose for contradiction that $\operatorname{rank}_{\mathbb{F}}(I_4; N) \le 5$. Write $I_4 = \sum_{\ell=1}^r c_\ell u_\ell v_\ell^T$ and $N = \sum_{\ell=1}^r d_\ell u_\ell v_\ell^T$ with $r \le 5$, $u_\ell, v_\ell \in \mathbb{F}^4$, $c_\ell, d_\ell \in \mathbb{F}$. Clearly $r \ge \operatorname{rank}(I_4) = 4$.

**Step 1: Reduction to $N - R$ diagonalizable with $\operatorname{rank}(R) \le 1$.**
- If $r = 4$, then $I_4 = U \operatorname{diag}(c_1, \dots, c_4) V^T$ forces $U, V \in GL_4(\mathbb{F})$ and all $c_\ell \neq 0$, so $N = U \operatorname{diag}(d_1, \dots, d_4) V^T = U \operatorname{diag}(d_1/c_1, \dots, d_4/c_4) U^{-1}$ is diagonalizable, impossible since $N^2 = 0$ and $N \neq 0$.
- Thus $r = 5$. If some $c_\ell = 0$ (say $c_5 = 0$), then $I_4 = \sum_{\ell=1}^4 c_\ell u_\ell v_\ell^T$ forces $U_{1..4}, V_{1..4} \in GL_4(\mathbb{F})$ and $c_1, \dots, c_4 \neq 0$, so $N - d_5 u_5 v_5^T = U_{1..4} \operatorname{diag}(d_1/c_1, \dots, d_4/c_4) U_{1..4}^{-1}$ is diagonalizable.
- If all $c_1, \dots, c_5 \neq 0$, absorb $c_\ell$ into $u_\ell$ and set $\mu_\ell := d_\ell / c_\ell$, so $I_4 = \sum_{\ell=1}^5 u_\ell v_\ell^T = U V^T$ and $N = \sum_{\ell=1}^5 \mu_\ell u_\ell v_\ell^T$ ($U, V \in \mathbb{F}^{4 \times 5}$). By the Cauchy–Binet formula,
  $$1 = \det(U V^T) = \sum_{1 \le i_1 < i_2 < i_3 < i_4 \le 5} \det(U_{\{i_1,i_2,i_3,i_4\}}) \det(V_{\{i_1,i_2,i_3,i_4\}}),$$
  so after reindexing, $U_{1..4}, V_{1..4} \in GL_4(\mathbb{F})$. Setting $G := U_{1..4} V_{1..4}^T = I_4 - u_5 v_5^T \in GL_4(\mathbb{F})$, the matrix
  $$D := G^{-1}(N - \mu_5 u_5 v_5^T) = (V_{1..4}^T)^{-1} \operatorname{diag}(\mu_1, \mu_2, \mu_3, \mu_4) V_{1..4}^T$$
  is diagonalizable over $\mathbb{F}$, and satisfies
  $$N = G D + \mu_5 u_5 v_5^T = (I_4 - u_5 v_5^T) D + \mu_5 u_5 v_5^T = D + u_5 (\mu_5 v_5^T - v_5^T D).$$
  Thus in every case there exists $R = u v^T \in M_4(\mathbb{F})$ of $\operatorname{rank}(R) \le 1$ such that $D := N - u v^T$ is diagonalizable over $\mathbb{F}$.

**Step 2: No rank-$1$ perturbation of $N$ is diagonalizable.**
Since $N^2 = 0$ and $\operatorname{rank}(N) = 2$, we have $\operatorname{im}(N) = \ker(N)$ and $\dim \ker(N) = 2$. Define
$$W_0 := \ker(N) \cap \ker(v^T), \qquad U_0 := N^{-1}(W_0) = \{y \in \mathbb{F}^4 : N y \in W_0\}, \qquad Z := U_0 \cap \ker(v^T).$$
1. Because $\dim \ker(N) = 2$ and $\operatorname{codim} \ker(v^T) \le 1$, we have $\dim W_0 \ge 1$. For every $w \in W_0$, $D w = N w - u(v^T w) = 0$, so $W_0 \subseteq \ker(D)$.
2. Because $W_0 \subseteq \ker(N) = \operatorname{im}(N)$, the map $N : U_0 \twoheadrightarrow W_0$ is surjective with kernel $\ker(N)$, so $\dim U_0 = \dim \ker(N) + \dim W_0 = 2 + \dim W_0$.
3. Intersecting with $\ker(v^T)$ (codimension $\le 1$) gives $\dim Z \ge \dim U_0 - 1 = 1 + \dim W_0$.
4. On the other hand, $Z \cap \ker(N) = \ker(N) \cap \ker(v^T) = W_0$ has dimension $\dim W_0 < 1 + \dim W_0 \le \dim Z$.

Hence there exists $y \in Z \setminus \ker(N)$. Since $y \in \ker(v^T)$, $D y = N y - u(v^T y) = N y$; since $y \notin \ker(N)$, $D y \neq 0$; and since $y \in U_0$, $D y = N y \in W_0 \subseteq \ker(D)$, so $D^2 y = 0$. Therefore $D$ has a nonzero vector in $\operatorname{im}(D) \cap \ker(D)$, contradicting diagonalizability of $D$. $\square$

### Proof of Theorem 2

**Lower bound ($\operatorname{rank}_{\mathbb{F}}(T^*) \ge 8$):**
Observe that $A_3 = E_{14}$ and $A_4 = E_{12} - E_{34}$ are linearly independent over every field $\mathbb{F}$, and the matrices $A_2, A_3, A_4$ satisfy the universal relations over $\mathbb{Z}$:
$$A_2^2 = A_3^2 = A_4^2 = 0, \qquad A_2 A_3 = A_3 A_2 = A_3 A_4 = A_4 A_3 = 0, \qquad A_2 A_4 + A_4 A_2 = -E_{14} + E_{14} = 0.$$
By Lemma 4.1, there exist $\alpha_1, \alpha_2, \beta_1, \beta_2 \in \mathbb{F}$ such that
$$\operatorname{rank}_{\mathbb{F}}(T^*) \ge 2 + \operatorname{rank}_{\mathbb{F}}(X;\; Y), \qquad X := I_4 + \alpha_1 A_3 + \beta_1 A_4, \quad Y := A_2 + \alpha_2 A_3 + \beta_2 A_4.$$
Because $(\alpha_1 A_3 + \beta_1 A_4)^2 = 0$, $X$ is invertible with exact inverse $X^{-1} = I_4 - \alpha_1 A_3 - \beta_1 A_4$. Set
$$M := X^{-1} Y = (I_4 - \alpha_1 A_3 - \beta_1 A_4)(A_2 + \alpha_2 A_3 + \beta_2 A_4) = A_2 + (\alpha_2 - \beta_1) A_3 + \beta_2 A_4 = \begin{pmatrix} 0 & \beta_2 & 1 & \alpha_2 - \beta_1 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & -\beta_2 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
(Here we used $-A_4 A_2 = -E_{14} = -A_3$ and $A_3 A_k = A_4^2 = 0$.) Direct computation (and the anticommutation relations above) shows:
- $M^2 = \bigl(A_2 + (\alpha_2 - \beta_1) A_3 + \beta_2 A_4\bigr)^2 = \beta_2 (A_2 A_4 + A_4 A_2) = 0$;
- The $2 \times 2$ submatrix of $M$ on rows $\{1, 2\}$ and columns $\{3, 4\}$ is $\begin{pmatrix} 1 & \alpha_2 - \beta_1 \\ 0 & 1 \end{pmatrix}$, which has determinant $1 \neq 0$, so $\operatorname{rank}(M) \ge 2$. Since $M^2 = 0$ implies $\operatorname{rank}(M) \le 2$, we have $\operatorname{rank}(M) = 2$.

Because $\operatorname{rank}_{\mathbb{F}}(X; Y) = \operatorname{rank}_{\mathbb{F}}(I_4; X^{-1} Y) = \operatorname{rank}_{\mathbb{F}}(I_4; M)$, Lemma 4.2 gives $\operatorname{rank}_{\mathbb{F}}(X; Y) \ge 6$, hence $\operatorname{rank}_{\mathbb{F}}(T^*) \ge 2 + 6 = 8$ over every field $\mathbb{F}$.

**Upper bound ($\operatorname{rank}_{\mathbb{F}}(T^*) \le 8$):**
The following $8$ explicit $\{-1, 0, 1\}$ rank-$1$ tensors sum to $T^*$ identically over $\mathbb{Z}$ (hence over every field $\mathbb{F}$):
$$\begin{aligned}
T^* &= (0, 1, -1, 0)^T \otimes (0, 0, 1, 1)^T \otimes (0, 1, 0, 0)^T \\
&\quad + (1, -1, 1, 0)^T \otimes (0, 0, 1, 0)^T \otimes (1, 1, 0, 0)^T \\
&\quad + (-1, 1, 0, 0)^T \otimes (0, 1, 1, 0)^T \otimes (1, 0, 0, 0)^T \\
&\quad + (1, 0, 0, 0)^T \otimes (0, 1, 0, 0)^T \otimes (1, 0, 0, 1)^T \\
&\quad + (0, 0, 1, 0)^T \otimes (0, 0, 0, 1)^T \otimes (0, 1, 0, -1)^T \\
&\quad + (1, 0, 0, 0)^T \otimes (1, 0, 0, 0)^T \otimes (1, 0, 0, 0)^T \\
&\quad + (0, 0, 0, 1)^T \otimes (0, 0, 0, 1)^T \otimes (1, 0, 0, 0)^T \\
&\quad + (1, 0, 0, 0)^T \otimes (0, 0, 0, 1)^T \otimes (0, 0, 1, 0)^T.
\end{aligned}$$
Checking each frontal slice:
- Slice $1$: $(E_{13} - E_{23} + E_{33}) + (-E_{12} - E_{13} + E_{22} + E_{23}) + E_{12} + E_{11} + E_{44} = I_4 = A_1$.
- Slice $2$: $(E_{23} + E_{24} - E_{33} - E_{34}) + (E_{13} - E_{23} + E_{33}) + E_{34} = E_{13} + E_{24} = A_2$.
- Slice $3$: $E_{14} = A_3$.
- Slice $4$: $E_{12} - E_{34} = A_4$.

Hence $\operatorname{rank}_{\mathbb{F}}(T^*) = 8$ over every field $\mathbb{F}$. $\square$

---

## 5. Proof of Theorem 3 (Complete Singular-Slice Theorem: $\operatorname{rank}_{\mathbb{C}}(T) \le 8$)

By mode permutation invariance, assume $f_C(x) = \det(\sum_{k=1}^4 x_k A_k) \equiv 0$. Let $W = \operatorname{span}_{\mathbb{C}}(A_1, A_2, A_3, A_4)$ and $r = \max_{M \in W} \operatorname{rank}(M) \in \{0, 1, 2, 3\}$.

- If $\dim W \le 3$, then $\operatorname{rank}_{\mathbb{C}}(T) \le \operatorname{MaxR}_{\mathbb{C}}(4, 4, 3) \le 7 \le 8$.
- If $r \le 2$, then $\operatorname{rank}_{\mathbb{C}}(T) \le \sum_{k=1}^4 \operatorname{rank}(A_k) \le 8$.

Assume henceforth that $\dim W = 4$ and $r = 3$. Following Branch 1 of Theorem 1, normalize $A_4 = \operatorname{diag}(I_3, 0)$ and $A_k = \begin{pmatrix} M_k & u_k \\ v_k^T & 0 \end{pmatrix}$ ($k = 1, 2, 3$), with $M_k = (m^{(k)}_{ij})_{1 \le i, j \le 3}$, $U = [u_1, u_2, u_3]$, $V = [v_1, v_2, v_3]$, and $V^T U$ skew-symmetric.

- If $\operatorname{rank}(U) \le 1$, then Column $4$ of $T$ has rank $\le 1$; subtracting it leaves a $4 \times 3 \times 4$ tensor of rank $\le 7$, so $\operatorname{rank}_{\mathbb{C}}(T) \le 1 + 7 = 8$.
- Symmetrically, if $\operatorname{rank}(V) \le 1$, then Row $4$ of $T$ has rank $\le 1$, so $\operatorname{rank}_{\mathbb{C}}(T) \le 1 + 7 = 8$.

Assume therefore that $\operatorname{rank}(U) \ge 2$ and $\operatorname{rank}(V) \ge 2$. Since $\det(V^T U) = 0$, at least one of $U, V$ has rank $2$; transposing all slices if necessary, assume $\operatorname{rank}(U) = 2$ and $\operatorname{rank}(V) \in \{2, 3\}$.

### Step 1: Canonical Normalization of $U$ and $V$

Perform an invertible basis change on $(A_1, A_2, A_3)$ so that $u_1, u_2$ are linearly independent and $u_3 = 0$. Conjugate the top-left $3 \times 3$ block by $S \in GL_3(\mathbb{C})$ (which preserves $A_4 = \operatorname{diag}(I_3, 0)$) so that $u_1 = e_1$, $u_2 = e_2$, $u_3 = 0$. Since $V^T U$ is skew-symmetric,
$$v_1 = (0, a, b)^T, \qquad v_2 = (-a, 0, c)^T, \qquad v_3 = (0, 0, d)^T \qquad (a, b, c, d \in \mathbb{C}).$$
If $a = 0$, then $v_1, v_2, v_3$ are all multiples of $e_3$, contradicting $\operatorname{rank}(V) \ge 2$. Thus $a \neq 0$. Rescaling Row $4$ by $a^{-1}$ sets $a = 1$, and conjugating the top-left $3 \times 3$ block by $S_0 = \begin{pmatrix} 1 & 0 & -c \\ 0 & 1 & b \\ 0 & 0 & 1 \end{pmatrix}$ preserves $u_1 = e_1, u_2 = e_2, u_3 = 0$ and $A_4 = \operatorname{diag}(I_3, 0)$, while transforming $v_k^T \mapsto v_k^T S_0^{-1}$ to
$$v_1 = (0, 1, 0)^T, \qquad v_2 = (-1, 0, 0)^T, \qquad v_3 = (0, 0, d)^T.$$
Thus $u(t) = (t_1, t_2, 0)^T$ and $v(t)^T = (-t_2, t_1, d t_3)$.

Now expand the polynomial $\det(A_4 + t_1 A_1 + t_2 A_2 + t_3 A_3) \equiv 0$ in homogeneous degrees in $t = (t_1, t_2, t_3)$:
- **Degree $3$:** $v(t)^T M(t) u(t) \equiv 0$.
- **Degree $4$:** $\det\!\begin{pmatrix} M(t) & u(t) \\ v(t)^T & 0 \end{pmatrix} = -v(t)^T \operatorname{adj}(M(t)) u(t) \equiv 0$.

### Step 2: Case $d = 0$

Here $u(t) = (t_1, t_2, 0)^T$ and $v(t)^T = (-t_2, t_1, 0)$. Equating all $7$ monomials of $v(t)^T M(t) u(t) \equiv 0$ to $0$ yields:
$$m^{(1)}_{21} = m^{(2)}_{12} = m^{(3)}_{21} = m^{(3)}_{12} = 0, \qquad m^{(3)}_{11} = m^{(3)}_{22}, \qquad m^{(1)}_{11} = m^{(1)}_{22} + m^{(2)}_{21}, \qquad m^{(1)}_{12} = m^{(2)}_{22} - m^{(2)}_{11}.$$
Substituting these relations into the degree-$4$ identity (or expanding $\det\begin{pmatrix} M(t) & u(t) \\ v(t)^T & 0 \end{pmatrix}$ along Row $4$ and Column $4$ and noting the $m_{33}(t)$ term multiplies $v(t)^T M(t) u(t) \equiv 0$) yields the exact factorization in $\mathbb{C}[t_1, t_2, t_3]$ (verified in `verify.py` Suite 3a):
$$v(t)^T \operatorname{adj}(M(t)) u(t) = \bigl(-t_2 m_{13}(t) + t_1 m_{23}(t)\bigr)\bigl(t_1 m_{31}(t) + t_2 m_{32}(t)\bigr) \equiv 0,$$
where $m_{ij}(t) = \sum_{k=1}^3 t_k m^{(k)}_{ij}$. Since $\mathbb{C}[t_1, t_2, t_3]$ is an integral domain, one of the two factors vanishes identically:
- If $-t_2 m_{13}(t) + t_1 m_{23}(t) \equiv 0$, then $m_{13}(t) = \lambda t_1$ and $m_{23}(t) = \lambda t_2$ for some $\lambda \in \mathbb{C}$. Applying the column operation $C_3 \leftarrow C_3 - \lambda C_4$ zeroes entries $(1, 3)$ and $(2, 3)$ in all four slices (while $(4, 3)$ is already $0$ since $d = 0$). Hence Column $3$ of $T$ is supported solely in Row $3$, so it has tensor rank $\le 1$, giving $\operatorname{rank}_{\mathbb{C}}(T) \le 1 + 7 = 8$.
- If $t_1 m_{31}(t) + t_2 m_{32}(t) \equiv 0$, then $m_{31}(t) = -\mu t_2$ and $m_{32}(t) = \mu t_1$ for some $\mu \in \mathbb{C}$. Applying the row operation $R_3 \leftarrow R_3 - \mu R_4$ zeroes entries $(3, 1)$ and $(3, 2)$ in all four slices (while $(3, 4)$ is already $0$). Hence Row $3$ of $T$ is supported solely in Column $3$, so it has tensor rank $\le 1$, giving $\operatorname{rank}_{\mathbb{C}}(T) \le 1 + 7 = 8$.

### Step 3: Case $d \neq 0$

Rescaling $A_3$ by $d^{-1}$ sets $d = 1$, so $u(t) = (t_1, t_2, 0)^T$ and $v(t)^T = (-t_2, t_1, t_3)$. Equating all $9$ monomials of $v(t)^T M(t) u(t) \equiv 0$ to $0$ yields the exact linear relations:
$$\begin{gathered}
m^{(1)}_{21} = m^{(2)}_{12} = m^{(3)}_{31} = m^{(3)}_{32} = 0, \qquad m^{(1)}_{11} = m^{(1)}_{22} + m^{(2)}_{21}, \qquad m^{(1)}_{12} = m^{(2)}_{22} - m^{(2)}_{11}, \\
m^{(1)}_{31} = -m^{(3)}_{21}, \qquad m^{(2)}_{32} = m^{(3)}_{12}, \qquad m^{(1)}_{32} = -m^{(2)}_{31} + m^{(3)}_{11} - m^{(3)}_{22}.
\end{gathered}$$
Set $\alpha := m^{(3)}_{21}$, $\beta := m^{(3)}_{12}$, $\gamma := m^{(3)}_{11} - m^{(3)}_{22}$, and define
$$\begin{gathered}
q(t_1, t_2) := \alpha t_1^2 - \gamma t_1 t_2 - \beta t_2^2, \\
P := m^{(1)}_{22} - m^{(1)}_{33} - m^{(3)}_{23}, \qquad Q := m^{(2)}_{11} - m^{(2)}_{33} + m^{(3)}_{13}, \qquad K := m^{(2)}_{31} - m^{(3)}_{11} + m^{(3)}_{33}, \\
R(t_1, t_2, t_3) := -m^{(1)}_{23} t_1^2 - \bigl(m^{(2)}_{23} - m^{(1)}_{13}\bigr) t_1 t_2 + m^{(2)}_{13} t_2^2 + P t_1 t_3 + Q t_2 t_3 - K t_3^2.
\end{gathered}$$
Substituting the $9$ degree-$3$ relations into $v(t)^T \operatorname{adj}(M(t)) u(t)$ gives the exact polynomial identity in $\mathbb{C}[t_1, t_2, t_3]$ (verified in `verify.py` Suite 3b):
$$v(t)^T \operatorname{adj}(M(t)) u(t) = q(t_1, t_2) \cdot R(t_1, t_2, t_3) \equiv 0.$$
Again, since $\mathbb{C}[t_1, t_2, t_3]$ is an integral domain, either $q \equiv 0$ or $R \equiv 0$.

**Subcase 3A: $q \equiv 0$, i.e., $(\alpha, \beta, \gamma) = (0, 0, 0)$.**
Then the degree-$3$ relations give $m^{(1)}_{31} = m^{(2)}_{32} = m^{(3)}_{31} = m^{(3)}_{32} = 0$ and $m^{(1)}_{32} = -m^{(2)}_{31}$. Setting $\mu := m^{(2)}_{31}$, Row $3$ of $t_1 A_1 + t_2 A_2 + t_3 A_3 + t_4 A_4$ is
$$\bigl(\mu t_2,\; -\mu t_1,\; t_4 + m_{33}(t),\; 0\bigr),$$
while Row $4$ is $(-t_2, t_1, t_3, 0)$. Applying the row operation $R_3 \leftarrow R_3 + \mu R_4$ zeroes entries $(3, 1)$, $(3, 2)$, and $(3, 4)$ across all four slices! Thus Row $3$ of $T$ is supported solely in Column $3$ (tensor rank $\le 1$), giving $\operatorname{rank}_{\mathbb{C}}(T) \le 1 + 7 = 8$.

**Subcase 3B: $q \not\equiv 0$ and $R \equiv 0$.**
Vanishing of every coefficient of $R(t_1, t_2, t_3)$ forces:
$$m^{(1)}_{23} = m^{(2)}_{13} = 0, \quad m^{(1)}_{13} = m^{(2)}_{23} =: \lambda, \quad m^{(3)}_{23} = a_1 - c_1, \quad m^{(3)}_{13} = c_2 - a_2, \quad m^{(2)}_{31} = m + \gamma - c_3,$$
where we abbreviate $a_1 := m^{(1)}_{22}$, $a_2 := m^{(2)}_{11}$, $b_1 := m^{(2)}_{21}$, $b_2 := m^{(2)}_{22}$, $c_k := m^{(k)}_{33}$ ($k = 1, 2, 3$), and $m := m^{(3)}_{22}$. Thus the four slices are
$$A_1 = \begin{pmatrix} a_1 + b_1 & b_2 - a_2 & \lambda & 1 \\ 0 & a_1 & 0 & 0 \\ -\alpha & c_3 - m & c_1 & 0 \\ 0 & 1 & 0 & 0 \end{pmatrix}, \quad
A_2 = \begin{pmatrix} a_2 & 0 & 0 & 0 \\ b_1 & b_2 & \lambda & 1 \\ m + \gamma - c_3 & \beta & c_2 & 0 \\ -1 & 0 & 0 & 0 \end{pmatrix}, \quad
A_3 = \begin{pmatrix} m + \gamma & \beta & c_2 - a_2 & 0 \\ \alpha & m & a_1 - c_1 & 0 \\ 0 & 0 & c_3 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix}, \quad
A_4 = \begin{pmatrix} 1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&0 \end{pmatrix}.$$

Apply the following explicit invertible $GL_4(\mathbb{C})^3$ transformation:
1. Replace $A_k \leftarrow A_k - c_k A_4$ for $k = 1, 2, 3$.
2. Left-multiply all slices by $P_1 := I_4 + (a_2 - c_2) E_{14} - (a_1 - c_1) E_{24}$.
3. Right-multiply all slices by $Q_{12} := I_4 - (a_1 + b_1 - c_1) E_{41} - (b_2 - c_2) E_{42} - \lambda E_{43}$.

Setting $\widehat{m} := m - c_3$ and $B := \begin{pmatrix} \widehat{m} + \gamma & \beta \\ \alpha & \widehat{m} \end{pmatrix} \in M_2(\mathbb{C})$, every auxiliary parameter cancels identically (verified symbolically in `verify.py` Suite 3c), reducing $T$ to the canonical one-matrix family $T(B) = (D_1; D_2; D_3; D_4)$ given by
$$x_1 D_1 + x_2 D_2 + x_3 D_3 + x_4 D_4 = \begin{pmatrix} x_3 B + x_4 I_2 & 0 & \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \\ -(-x_2, x_1) B & x_4 & 0 \\ (-x_2, x_1) & x_3 & 0 \end{pmatrix}.$$

**$SL_2(\mathbb{C})$-equivariance:** Let $J := \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, so that $(J \binom{x_1}{x_2})^T = (-x_2, x_1)$. For any $g \in SL_2(\mathbb{C})$, the symplectic identity $(g^{-1})^T J^T g^{-1} = \det(g^{-1}) J^T = J^T$ yields
$$\bigl(J g^{-1} \tbinom{x_1}{x_2}\bigr)^T g^{-1} = \tbinom{x_1}{x_2}^T (g^{-1})^T J^T g^{-1} = \tbinom{x_1}{x_2}^T J^T = (-x_2, x_1).$$
Setting $P_g := \operatorname{diag}(g, 1, 1)$ and $Q_g := \operatorname{diag}(g^{-1}, 1, 1)$, it follows directly that substituting $\binom{x_1}{x_2} \mapsto g^{-1}\binom{x_1}{x_2}$ in $T(B)$ and multiplying on the left by $P_g$ and on the right by $Q_g$ yields $T(g B g^{-1})$ (verified symbolically on all generators of $SL_2(\mathbb{C})$ in `verify.py` Suite 3d). Since $\mathbb{C}$ is algebraically closed, any $g \in GL_2(\mathbb{C})$ may be rescaled by $(\det g)^{-1/2} \in \mathbb{C}^*$ to lie in $SL_2(\mathbb{C})$ without altering $g B g^{-1}$, so $T(B)$ depends up to $GL_4(\mathbb{C})^3$-equivalence only on the Jordan canonical form of $B$:

1. **$B$ is diagonalizable, $B \sim \operatorname{diag}(\lambda_1, \lambda_2)$:** Then $T(\operatorname{diag}(\lambda_1, \lambda_2))$ admits the explicit $8$-term rank-$1$ decomposition (verified symbolically over $\mathbb{Z}[\lambda_1, \lambda_2]$ in `verify.py` Suite 3e):
   $$\begin{aligned}
   T(\operatorname{diag}(\lambda_1, \lambda_2)) &= e_1 \otimes e_1 \otimes (0, 0, \lambda_1, 1)^T + e_2 \otimes e_2 \otimes (0, 0, \lambda_2, 1)^T + e_3 \otimes e_3 \otimes e_4 + e_4 \otimes e_3 \otimes e_3 \\
   &\quad + e_1 \otimes e_4 \otimes e_1 + (0, 0, -\lambda_2, 1)^T \otimes e_2 \otimes e_1 + e_2 \otimes e_4 \otimes e_2 + (0, 0, \lambda_1, -1)^T \otimes e_1 \otimes e_2.
   \end{aligned}$$
   Hence $\operatorname{rank}_{\mathbb{C}}(T) \le 8$.

2. **$B$ is non-diagonalizable, $B \sim J_2(\lambda) = \begin{pmatrix} \lambda & 1 \\ 0 & \lambda \end{pmatrix}$:** Replacing $D_3 \leftarrow D_3 - \lambda D_4$ and left-multiplying all four slices by $I_4 + \lambda E_{34}$ eliminates $\lambda$ completely (verified symbolically over $\mathbb{Z}[\lambda]$ in `verify.py` Suite 3f), reducing $T(J_2(\lambda))$ to the single fixed tensor $S = (S_1; S_2; S_3; S_4)$:
   $$S_1 = E_{14} + E_{42}, \qquad S_2 = E_{24} + E_{32} - E_{41}, \qquad S_3 = E_{12} + E_{43}, \qquad S_4 = E_{11} + E_{22} + E_{33}.$$
   Viewing $S$ in mode $2$ (slices $B_j$ with $(B_j)_{ik} = (S_k)_{ij}$), $B_2$ is invertible and $B_2^{-1}(B_3 + B_4)$ is diagonalizable with eigenvalues $\{-1, -1, 1, 1\}$, immediately yielding $\operatorname{rank}_{\mathbb{C}}(S) \le 8$ by Lemma 3.1. Explicitly, $2S$ admits the exact $8$-term integer rank-$1$ decomposition (verified entry-by-entry in `verify.py` Suite 3f):
   $$\begin{aligned}
   2 S &= (1, 0, 0, -1)^T \otimes (1, 1, 1, -2)^T \otimes (-1, 0, 1, 0)^T \\
   &\quad + (0, 1, -1, 0)^T \otimes (2, 1, 1, -2)^T \otimes (0, -1, 0, 1)^T \\
   &\quad + (1, 0, 0, 1)^T \otimes (0, 1, 1, 0)^T \otimes (1, 0, 1, 0)^T \\
   &\quad + (0, 1, 1, 0)^T \otimes (0, 1, 1, 0)^T \otimes (0, 1, 0, 1)^T \\
   &\quad + (-2, 0, 0, 0)^T \otimes (0, 0, 1, -1)^T \otimes (1, 0, 0, 1)^T \\
   &\quad + (-2, -2, 0, 4)^T \otimes (0, 0, 1, -1)^T \otimes (0, 1, 0, 0)^T \\
   &\quad + (-1, 0, 0, 1)^T \otimes (1, 0, 2, -2)^T \otimes (-1, -2, 1, 0)^T \\
   &\quad + (2, -2, 2, 0)^T \otimes (1, 0, 1, -1)^T \otimes (0, -1, 0, 1)^T.
   \end{aligned}$$
   Dividing by $2$ gives $\operatorname{rank}_{\mathbb{C}}(T) = \operatorname{rank}_{\mathbb{C}}(S) \le 8$.

This exhausts all cases and completes the proof of Theorem 3. $\square$

---

## 6. Exact Mechanical Verification

All algebraic identities, symbolic polynomial factorizations, exact discriminants, $GL_4^3$ reductions, $SL_2$-equivariance checks, finite-field consistency checks, explicit rank-$8$ decompositions, and adversarial negative tests are verified in exact integer/polynomial arithmetic (pure Python standard library only; zero `float`, `complex`, `ast.Div`, or negative exponents) by:

```bash
.venv/bin/python -W error -u targets/atkinson-1980-max-rank-4x4x4-c/verify.py
```

Running this command exits with code `0` and prints `ALL SUITES PASS`.
