# Proof that the Positive Semidefinite Rank of the $10 \times 10$ Intersection Matrix $A$ Equals $4$

## Theorem

Let $A \in \mathbb{R}_+^{10 \times 10}$ be the matrix with rows indexed by $I \in \binom{[5]}{2}$, columns indexed by $J \in \binom{[5]}{3}$ (where $[5] := \{1, 2, 3, 4, 5\}$), and entries
$$A_{I, J} \;=\; |I \cap J|.$$
Then the (real symmetric) positive semidefinite rank of $A$ is
$$\operatorname{rank}_{\mathrm{psd}}(A) \;=\; 4.$$
In particular, since $A$ is (up to a positive scalar factor) a submatrix of the slack matrix of the $4$-dimensional Euclidean unit ball $B^4 \subset \mathbb{R}^4$, the unit ball $B^4$ (equivalently the $5$-dimensional Lorentz cone) admits no $\mathcal{S}_+^3$-lift.

By contrast (Proposition 2), the complex Hermitian positive semidefinite rank of $A$ equals $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) = 3$.

---

## 1. Reformulation and Upper Bound ($\operatorname{rank}_{\mathrm{psd}}(A) \le 4$)

Re-indexing the columns of $A$ by the bijection $J \mapsto K := [5] \setminus J \in \binom{[5]}{2}$ permutes the columns without changing the psd rank and yields the symmetric $10 \times 10$ matrix (still denoted $A$):
$$A_{I, K} \;=\; |I \cap ([5] \setminus K)| \;=\; 2 - |I \cap K| \qquad \left(I, K \in \binom{[5]}{2}\right).$$

Let $H_0 := \{y \in \mathbb{R}^5 : \sum_{i=1}^5 y_i = 0\}$ equipped with the standard Euclidean inner product $x \cdot y = \sum_{i=1}^5 x_i y_i$ and squared norm $S_2(y) := \|y\|^2 = \sum_{i=1}^5 y_i^2$. For each $I \in \binom{[5]}{2}$, let $\chi_I \in \{0, 1\}^5$ be its indicator vector and define
$$d_I \;:=\; 5 \chi_I - 2 \mathbf{1} \;\in\; H_0,$$
where $\mathbf{1} = (1, 1, 1, 1, 1)^T$. Each $d_I$ has two entries equal to $+3$ and three entries equal to $-2$, so
$$\sum_{i=1}^5 (d_I)_i = 0, \qquad S_2(d_I) = 2(9) + 3(4) = 30, \qquad S_3(d_I) := \sum_{i=1}^5 (d_I)_i^3 = 2(27) + 3(-8) = 30.$$
For all $I, K \in \binom{[5]}{2}$,
$$d_I \cdot d_K \;=\; 25|I \cap K| - 10(2) - 10(2) + 4(5) \;=\; 25|I \cap K| - 20 \;=\; 30 - 25(2 - |I \cap K|),$$
and therefore
$$A_{I, K} \;=\; \frac{6}{5}\left(1 - \frac{d_I \cdot d_K}{30}\right). \tag{1}$$
Because $\operatorname{span}\{d_I : I \in \binom{[5]}{2}\} = H_0$ has dimension $4$ and $\sum_{I \in \binom{[5]}{2}} d_I = 0$, the vectors $\{(1, d_I)\}_{I \in \binom{[5]}{2}}$ span $\mathbb{R} \oplus H_0 \cong \mathbb{R}^5$. Since the symmetric bilinear pairing $((c, y), (c', y')) \mapsto \frac{6}{5}(c c' - \frac{1}{30} y \cdot y')$ is nondegenerate on $\mathbb{R} \oplus H_0$, it follows that $\operatorname{rank}(A) = 5$.

### Proposition 1 (Real Upper Bound $\operatorname{rank}_{\mathrm{psd}}(A) \le 4$)

There exist $X_I, Y_K \in \mathcal{S}_+^4$ (in fact over $\mathbb{Q}$) such that $\langle X_I, Y_K \rangle = A_{I, K}$ for all $I, K \in \binom{[5]}{2}$.

*Proof.* Take the orthogonal basis of $H_0$ given by
$$e_0 = (3, 3, -2, -2, -2)^T,\quad e_1 = (1, -1, 0, 0, 0)^T,\quad e_2 = (0, 0, 1, -1, 0)^T,\quad e_3 = (0, 0, 1, 1, -2)^T,$$
with squared norms $n_0 = 30$, $n_1 = 2$, $n_2 = 2$, $n_3 = 6$. For each $I \in \binom{[5]}{2}$, set $c_m(I) := d_I \cdot e_m$ ($m = 0, 1, 2, 3$) and $u_0(I) := c_0(I)/30 \in [-1, 1]$. By Parseval's identity in $H_0$,
$$u_0(I)^2 + \sum_{m=1}^3 \frac{c_m(I)^2}{30 n_m} \;=\; \frac{\|d_I\|^2}{30} \;=\; 1, \qquad u_0(I) u_0(K) + \sum_{m=1}^3 \frac{c_m(I) c_m(K)}{30 n_m} \;=\; \frac{d_I \cdot d_K}{30}. \tag{2}$$
Define the $4 \times 4$ real symmetric matrix
$$X_I \;:=\; \begin{pmatrix} 1 + u_0(I) & c_1(I) & c_2(I) & c_3(I) \\ c_1(I) & 60(1 - u_0(I)) & 0 & 0 \\ c_2(I) & 0 & 60(1 - u_0(I)) & 0 \\ c_3(I) & 0 & 0 & 180(1 - u_0(I)) \end{pmatrix}.$$
If $I = \{1, 2\}$, then $d_I = e_0$, so $u_0(I) = 1$, $c_1(I) = c_2(I) = c_3(I) = 0$, and $X_{\{1,2\}} = \operatorname{diag}(2, 0, 0, 0) \in \mathcal{S}_+^4$. If $I \neq \{1, 2\}$, then $u_0(I) < 1$ (since $e_0 = d_{\{1,2\}}$ and $d_I \cdot d_{\{1,2\}} < 30$), so the lower-right $3 \times 3$ diagonal block is positive definite, and its Schur complement into the $(1, 1)$ entry is
$$(1 + u_0(I)) - \sum_{m=1}^3 \frac{c_m(I)^2}{30 n_m (1 - u_0(I))} \;=\; \frac{1}{1 - u_0(I)}\left(1 - u_0(I)^2 - \sum_{m=1}^3 \frac{c_m(I)^2}{30 n_m}\right) \;=\; 0$$
by (2). Thus $X_I \in \mathcal{S}_+^4$ for all $I \in \binom{[5]}{2}$.

Now define $Y_{\{1,2\}} := \operatorname{diag}(0, \frac{1}{50}, 0, 0) \in \mathcal{S}_+^4$, and for every $K \neq \{1, 2\}$ define
$$w_K \;:=\; \left(1 - u_0(K),\; -\frac{c_1(K)}{60},\; -\frac{c_2(K)}{60},\; -\frac{c_3(K)}{180}\right)^T, \qquad Y_K \;:=\; \frac{3}{5(1 - u_0(K))}\, w_K w_K^T \;\in\; \mathcal{S}_+^4.$$
For $K = \{1, 2\}$ and any $I$, $\langle X_I, Y_{\{1,2\}} \rangle = \frac{1}{50} \cdot 60(1 - u_0(I)) = \frac{6}{5}(1 - \frac{d_I \cdot d_{\{1,2\}}}{30}) = A_{I, \{1,2\}}$. For $K \neq \{1, 2\}$ and any $I$, expanding $w_K^T X_I w_K$ and using $\sum_{m=1}^3 \frac{c_m(K)^2}{30 n_m} = 1 - u_0(K)^2 = (1 - u_0(K))(1 + u_0(K))$ from (2) gives
$$\begin{aligned}
\langle X_I, Y_K \rangle &= \frac{3}{5(1 - u_0(K))}\left[(1+u_0(I))(1-u_0(K))^2 - 2(1-u_0(K))\sum_{m=1}^3 \frac{c_m(I)c_m(K)}{30 n_m} + (1-u_0(I))(1 - u_0(K)^2)\right] \\
&= \frac{3}{5}\left[2 - 2 u_0(I) u_0(K) - 2\sum_{m=1}^3 \frac{c_m(I)c_m(K)}{30 n_m}\right] \;=\; \frac{6}{5}\left(1 - \frac{d_I \cdot d_K}{30}\right) \;=\; A_{I, K}.
\end{aligned}$$
Hence $\operatorname{rank}_{\mathrm{psd}}(A) \le 4$. $\square$

---

## 2. Lower Bound ($\operatorname{rank}_{\mathrm{psd}}(A) \ge 4$)

Suppose for the sake of contradiction that $A$ admits a real symmetric PSD factorization of size $3$:
$$A_{I, K} \;=\; \langle X_I, Y_K \rangle, \qquad X_I, Y_K \in \mathcal{S}_+^3 \quad \text{for all } I, K \in \binom{[5]}{2}.$$

### Lemma 1 (Reduction to a Monic $3 \times 3$ Pencil and Tangent Cubic)

After possibly swapping $\{X_I\} \leftrightarrow \{Y_K\}$ and applying a congruence $X_I \mapsto G X_I G^T$, $Y_K \mapsto G^{-T} Y_K G^{-1}$ ($G \in \mathrm{GL}_3(\mathbb{R})$), there exists a linear map $M : H_0 \to \mathcal{S}^3$ such that
$$X_I \;=\; I_3 - M(d_I) \;\in\; \mathcal{S}_+^3, \qquad \operatorname{Tr}(Y_K) \;=\; \frac{6}{5}, \qquad \langle M(y), Y_K \rangle \;=\; \frac{1}{25}(y \cdot d_K) \tag{3}$$
for all $I, K \in \binom{[5]}{2}$ and all $y \in H_0$. Consequently, the degree-$\le 3$ polynomial $P(y) := \det(I_3 - M(y))$ on $H_0$ satisfies $P(0) = 1$, and for every $K \in \binom{[5]}{2}$ there exists $\gamma_K \ge 0$ such that
$$P(d_K) \;=\; 0 \qquad \text{and} \qquad D_v P(d_K) \;=\; -\gamma_K (v \cdot d_K) \quad \forall\, v \in H_0. \tag{4}$$

*Proof.* Let $V_X := \operatorname{span}\{X_I\} \subseteq \mathcal{S}^3$ and $V_Y := \operatorname{span}\{Y_K\} \subseteq \mathcal{S}^3$. Since $\operatorname{rank}(A) = 5$ and $\dim \mathcal{S}^3 = 6$, we have $5 \le \dim V_X, \dim V_Y \le 6$. If both $\dim V_X = 6$ and $\dim V_Y = 6$, then the map $\Psi_Y : \mathcal{S}^3 \to \mathbb{R}^{10}$, $\Psi_Y(X) = (\langle X, Y_K \rangle)_K$, has kernel $V_Y^\perp = \{0\}$ (by nondegeneracy of the trace pairing on $\mathcal{S}^3$), forcing $\operatorname{rank}(A) = \dim \Psi_Y(V_X) = 6$, a contradiction. Hence $\min(\dim V_X, \dim V_Y) = 5$. Because $A$ is symmetric, swapping $\{X_I\} \leftrightarrow \{Y_K\}$ if necessary yields $\dim V_X = 5$.

Now $\Psi_Y|_{V_X} : V_X \to \operatorname{rowspan}(A)$ is a linear surjection between $5$-dimensional vector spaces, hence an isomorphism. By (1), the linear map $\Theta : \mathbb{R} \oplus H_0 \to \operatorname{rowspan}(A)$ sending $(c, y)$ to $\big(\frac{6}{5}(c - \frac{1}{30} y \cdot d_K)\big)_K$ is also an isomorphism mapping $(1, d_I)$ to row $I$ of $A$. Composing $(\Psi_Y|_{V_X})^{-1} \circ \Theta$ yields a unique linear isomorphism $\Phi : \mathbb{R} \oplus H_0 \to V_X$ with $\Phi(1, d_I) = X_I$ for all $I \in \binom{[5]}{2}$. Write $Z := \Phi(1, 0)$ and $L(y) := -\Phi(0, y)$, so $X_I = Z - L(d_I)$.

Since $\sum_{I \in \binom{[5]}{2}} d_I = 0$, we have $Z = \frac{1}{10} \sum_I \Phi(1, d_I) = \frac{1}{10} \sum_I X_I \in \mathcal{S}_+^3$. If $Z$ were singular ($\operatorname{rank} Z \le 2$), then for every $w \in \ker(Z)$ and every $I$, $0 \le w^T X_I w \le 10 w^T Z w = 0$ would imply $X_I w = 0$ (as $X_I \succeq 0$), placing $V_X$ inside $\{X \in \mathcal{S}^3 : X(\ker Z) = 0\} \cong \mathcal{S}^{\operatorname{rank} Z}$ of dimension $\le \binom{3}{2} = 3 < 5 = \dim V_X$, a contradiction. Therefore $Z \succ 0$.

Applying the congruence $X_I \mapsto Z^{-1/2} X_I Z^{-1/2}$, $Y_K \mapsto Z^{1/2} Y_K Z^{1/2}$, and setting $M(y) := Z^{-1/2} L(y) Z^{-1/2}$ yields $X_I = I_3 - M(d_I) \in \mathcal{S}_+^3$ and
$$\operatorname{Tr}(Y_K) \;=\; \langle I_3, Y_K \rangle \;=\; \frac{1}{10} \sum_{I \in \binom{[5]}{2}} A_{I, K} \;=\; \frac{0 + 6(1) + 3(2)}{10} \;=\; \frac{6}{5}.$$
Combining this with $\langle I_3 - M(d_I), Y_K \rangle = A_{I, K} = \frac{6}{5}(1 - \frac{d_I \cdot d_K}{30})$ gives $\langle M(d_I), Y_K \rangle = \frac{1}{25}(d_I \cdot d_K)$ for all $I, K \in \binom{[5]}{2}$, and linearity over $H_0 = \operatorname{span}\{d_I\}$ gives (3).

Finally, set $P(y) := \det(I_3 - M(y))$. Clearly $P(0) = \det(I_3) = 1$. For every $K \in \binom{[5]}{2}$, $\langle X_K, Y_K \rangle = A_{K, K} = 0$ with $X_K, Y_K \in \mathcal{S}_+^3$ and $Y_K \neq 0$ (as $\operatorname{Tr}(Y_K) = \frac{6}{5} > 0$), so $X_K Y_K = 0$. Thus $X_K$ is singular ($\operatorname{rank} X_K \le 2$), giving $P(d_K) = \det(X_K) = 0$. By Jacobi's formula, for every $v \in H_0$,
$$D_v P(d_K) \;=\; \left.\frac{d}{d\epsilon}\right|_{\epsilon=0} \det\big(X_K - \epsilon M(v)\big) \;=\; -\big\langle \operatorname{adj}(X_K),\, M(v) \big\rangle.$$
If $\operatorname{rank}(X_K) \le 1$, then $\operatorname{adj}(X_K) = 0$, so $D_v P(d_K) = 0$ and (4) holds with $\gamma_K = 0$. If $\operatorname{rank}(X_K) = 2$, write $X_K = \lambda_1 u_1 u_1^T + \lambda_2 u_2 u_2^T$ with $\lambda_1, \lambda_2 > 0$ and an orthonormal basis $\{u_1, u_2, u_3\}$ of $\mathbb{R}^3$. Then $\operatorname{adj}(X_K) = \lambda_1 \lambda_2 u_3 u_3^T$, while $X_K Y_K = 0$ and $Y_K \in \mathcal{S}_+^3$ force $\operatorname{im}(Y_K) \subseteq \ker(X_K) = \mathbb{R} u_3$, so $Y_K = \frac{6}{5} u_3 u_3^T$. Hence $\operatorname{adj}(X_K) = \alpha_K Y_K$ with $\alpha_K := \frac{5}{6}\lambda_1 \lambda_2 > 0$, and (3) yields $D_v P(d_K) = -\alpha_K \langle Y_K, M(v) \rangle = -\gamma_K (v \cdot d_K)$ with $\gamma_K := \alpha_K / 25 > 0$. $\square$

---

### Lemma 2 (Exact Classification of Tangent Cubics)

Every polynomial $P : H_0 \to \mathbb{R}$ of degree at most $3$ satisfying $P(0) = 1$ and (4) for all $K \in \binom{[5]}{2}$ (with some $\gamma_K \ge 0$) has the unique form
$$P(y) \;=\; \left(1 - \frac{S_2(y)}{30}\right)(1 - a \cdot y) \;+\; \frac{t}{30}\big(S_3(y) - S_2(y)\big) \tag{5}$$
for some $a = (a_1, \dots, a_5)^T \in H_0$ and $t \in \mathbb{R}$. Moreover, the nonnegativity conditions $\gamma_K \ge 0$ are equivalent to
$$10(a_i + a_j) + t - 2 \;\le\; 0 \qquad \text{for all } \{i, j\} \in \binom{[5]}{2}, \tag{6}$$
which in particular implies $t \le 2$.

*Proof.* Introduce orthogonal coordinates $u = (u_1, u_2, u_3, u_4) \in \mathbb{R}^4$ on $H_0$ via
$$y(u) \;=\; \frac{5}{2}\big(u_1 v_1 + u_2 v_2 + u_3 v_3\big) + \frac{1}{2} u_4 v_4,$$
where $v_1 = (1, 1, -1, -1, 0)^T$, $v_2 = (1, -1, 1, -1, 0)^T$, $v_3 = (1, -1, -1, 1, 0)^T$, and $v_4 = (1, 1, 1, 1, -4)^T$. Direct expansion confirms $\sum_{i=1}^5 y_i(u) = 0$,
$$Q_2(u) \;:=\; \frac{S_2(y(u))}{30} \;=\; \frac{5(u_1^2 + u_2^2 + u_3^2) + u_4^2}{6},$$
$$\frac{S_3(y(u))}{30} \;=\; \frac{5}{4}(u_1^2 + u_2^2 + u_3^2) u_4 + \frac{25}{2} u_1 u_2 u_3 - \frac{1}{4} u_4^3,$$
and the $10$ vertices $d_K$ correspond to the $6$ octahedral points $\{(\pm 1, 0, 0, 1),\, (0, \pm 1, 0, 1),\, (0, 0, \pm 1, 1)\}$ (for $5 \notin K$) and the $4$ tetrahedral points $\{(\frac{\epsilon_1}{2}, \frac{\epsilon_2}{2}, \frac{\epsilon_3}{2}, -\frac{3}{2}) : \epsilon_1, \epsilon_2, \epsilon_3 \in \{\pm 1\},\, \epsilon_1 \epsilon_2 \epsilon_3 = +1\}$ (for $5 \in K$). Under this correspondence, $v \cdot d_K = 0$ becomes $\langle v, u_K \rangle := \frac{1}{6}(5 v_1 u_{K,1} + 5 v_2 u_{K,2} + 5 v_3 u_{K,3} + v_4 u_{K,4}) = 0$.

Consider the real vector space $\mathcal{V}$ of all polynomials $W(u)$ of degree $\le 3$ satisfying the homogeneous linear equations $W(u_K) = 0$ and $D_v W(u_K) = 0$ whenever $\langle v, u_K \rangle = 0$ (for all $10$ vertices $u_K$). First observe that the $6$ linearly independent polynomials $1 - Q_2(u)$, $(1 - Q_2(u)) u_r$ ($r = 1, 2, 3, 4$), and $\frac{1}{30} S_3(y(u)) - Q_2(u)$ all lie in $\mathcal{V}$: at every $y = d_K$, we have $S_2(d_K) = S_3(d_K) = 30$, $\nabla_{\mathbb{R}^5} S_2(d_K) = 2 d_K$, and $\nabla_{\mathbb{R}^5} S_3(d_K) = 3((d_K)_1^2, \dots, (d_K)_5^2)^T = 3 d_K + 18 \mathbf{1} \equiv 3 d_K \pmod{\mathbf{1}}$ (since $3 \cdot 3^2 = 27 = 3 \cdot 3 + 18$ and $3 \cdot (-2)^2 = 12 = 3 \cdot (-2) + 18$), so their gradients along $H_0$ are scalar multiples of $d_K$.

To show that $\dim \mathcal{V} \le 6$ (hence equality holds), let the Klein four-group $K_4 = \{\mathrm{id}, \sigma_1, \sigma_2, \sigma_3\}$ act on $\mathbb{R}^4$ by $\sigma_1(u) = (u_1, -u_2, -u_3, u_4)$, $\sigma_2(u) = (-u_1, u_2, -u_3, u_4)$, and $\sigma_3(u) = (-u_1, -u_2, u_3, u_4)$. Every $\sigma \in K_4$ preserves both the $10$-point set $\{u_K\}$ and the inner product $\langle \cdot, \cdot \rangle$, so $W \mapsto W \circ \sigma$ preserves $\mathcal{V}$. Decomposing $\mathcal{V}$ into its four $K_4$-eigenspaces:
- **Eigenspace $\mathcal{V}_{(+,-,-)}$** ($\sigma_1$-even, $\sigma_2, \sigma_3$-odd; $8$ monomials):
  $$W(u) = c_0 u_1 + c_1 u_1 u_4 + c_2 u_2 u_3 + c_3 u_1^3 + c_4 u_1 u_2^2 + c_5 u_1 u_3^2 + c_6 u_1 u_4^2 + c_7 u_2 u_3 u_4.$$
  At $(0, 1, 0, 1)$ and $(0, 0, 1, 1)$, the tangency conditions $\partial_{u_1} W(0, 1, 0, 1) = 0$, $\partial_{u_1} W(0, 0, 1, 1) = 0$, and $\partial_{u_2} W(0, 0, 1, 1) = 0$ give
  $$c_0 + c_1 + c_4 + c_6 = 0, \qquad c_0 + c_1 + c_5 + c_6 = 0, \qquad c_2 + c_7 = 0.$$
  At $(1, 0, 0, 1)$, $W(1, 0, 0, 1) = 0$ gives $c_0 + c_1 + c_3 + c_6 = 0$ (hence $c_3 = c_4 = c_5$ and $c_0 = -c_1 - c_3 - c_6$), while $D_{(1, 0, 0, -5)} W(1, 0, 0, 1) = 0$ gives $5(c_1 + 2 c_6) = c_0 + c_1 + 3 c_3 + c_6 = 2 c_3$, i.e., $5 c_1 + 10 c_6 = 2 c_3$. Substituting these into $W$ and evaluating at $u_* = (\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{3}{2})$:
  $$W(u_*) = \frac{1}{8}(-10 c_1 - c_3 + 5 c_6 + 5 c_2) = 0, \qquad (\partial_{u_1} - \partial_{u_2}) W(u_*) = \frac{1}{4}(-10 c_1 - c_3 + 5 c_6 - 5 c_2) = 0.$$
  Subtracting yields $c_2 = 0$ (so $c_7 = 0$) and $-10 c_1 - c_3 + 5 c_6 = 0$. Adding $2(5 c_1 + 10 c_6 - 2 c_3) = 0$ gives $25 c_6 = 5 c_3$, so $c_3 = 5 c_6$, $c_1 = 0$, and $c_0 = -6 c_6$. Hence $\dim \mathcal{V}_{(+,-,-)} = 1$.
- **Eigenspaces $\mathcal{V}_{(-,+,-)}$ and $\mathcal{V}_{(-,-,+)}$**: By cyclic permutation of $(u_1, u_2, u_3)$, each has dimension $1$.
- **Eigenspace $\mathcal{V}_{(+,+,+)}$** ($K_4$-invariant; $11$ monomials):
  $$W(u) = d_0 + d_1 u_4 + d_2 u_1^2 + d_3 u_2^2 + d_4 u_3^2 + d_5 u_4^2 + d_6 u_1 u_2 u_3 + d_7 u_1^2 u_4 + d_8 u_2^2 u_4 + d_9 u_3^2 u_4 + d_{10} u_4^3.$$
  At $(1, 0, 0, 1)$, $(0, 1, 0, 1)$, $(0, 0, 1, 1)$, setting $A_0 := d_0 + d_1 + d_5 + d_{10}$, the conditions $W = 0$ give $d_2 + d_7 = d_3 + d_8 = d_4 + d_9 = -A_0$, and the conditions $5 \partial_{u_4} W = \partial_{u_k} W$ give
  $$5(d_1 + 2 d_5 + 3 d_{10} + d_{6+k}) \;=\; 2(d_{1+k} + d_{6+k}) \;=\; -2 A_0 \qquad (k = 1, 2, 3),$$
  which forces $d_7 = d_8 = d_9$ and therefore $d_2 = d_3 = d_4$. Thus $W$ reduces to $7$ parameters $(d_0, d_1, d_2, d_5, d_6, d_7, d_{10})$ subject to four linear equations:
  $$\begin{aligned}
  \text{(i)}\quad & d_0 + d_1 + d_2 + d_5 + d_7 + d_{10} = 0 && \big(W(1,0,0,1) = 0\big), \\
  \text{(ii)}\quad & 5 d_1 - 2 d_2 + 10 d_5 + 3 d_7 + 15 d_{10} = 0 && \big(5\partial_{u_4} W - \partial_{u_1} W = 0 \text{ at } (1,0,0,1)\big), \\
  \text{(iii)}\quad & 8 d_0 - 12 d_1 + 6 d_2 + 18 d_5 + d_6 - 9 d_7 - 27 d_{10} = 0 && \big(8 W(u_*) = 0\big), \\
  \text{(iv)}\quad & 20 d_1 + 12 d_2 - 60 d_5 + 3 d_6 - 3 d_7 + 135 d_{10} = 0 && \big(20\partial_{u_4} W + 12\partial_{u_1} W = 0 \text{ at } u_*\big).
  \end{aligned}$$
  Eliminating $d_6$ via $3\text{(iii)} - \text{(iv)}$ leaves the three equations (i), (ii), and $24 d_0 - 56 d_1 + 6 d_2 + 114 d_5 - 24 d_7 - 216 d_{10} = 0$. The $3 \times 3$ coefficient matrix of $(d_1, d_2, d_5)$ in these three equations has determinant
  $$\det \begin{pmatrix} 1 & 1 & 1 \\ 5 & -2 & 10 \\ -56 & 6 & 114 \end{pmatrix} \;=\; -1500 \;\neq\; 0,$$
  so (i)–(iv) have rank $4$, giving $\dim \mathcal{V}_{(+,+,+)} \le 7 - 4 = 3$.

Therefore $\dim \mathcal{V} \le 3 + 1 + 1 + 1 = 6$, so $\mathcal{V}$ is spanned by our $6$ explicit polynomials. Imposing $P(0) = 1$ fixes the coefficient of $1 - Q_2(u)$ to $1$, yielding (5) uniquely for $a \in H_0$ and $t \in \mathbb{R}$.

Finally, for $K = \{i, j\} \in \binom{[5]}{2}$, we have $a \cdot d_K = \sum_{r=1}^5 a_r(5 \mathbf{1}_{r \in K} - 2) = 5(a_i + a_j)$ (as $\sum a_r = 0$), so $g(s) := P(s d_K) = (1 - s^2)(1 - 5(a_i + a_j) s) + t(s^3 - s^2)$. Differentiating at $s = 1$ gives
$$D_{d_K} P(d_K) \;=\; g'(1) \;=\; -2\big(1 - 5(a_i + a_j)\big) + t(3 - 2) \;=\; 10(a_i + a_j) + t - 2.$$
Since $D_{d_K} P(d_K) = -\gamma_K \|d_K\|^2 = -30 \gamma_K$, the condition $\gamma_K \ge 0$ is equivalent to (6). Summing (6) over all $10$ pairs $\{i, j\} \in \binom{[5]}{2}$ gives $40 \sum_{i=1}^5 a_i + 10(t - 2) = 10(t - 2) \le 0$, so $t \le 2$. $\square$

---

### Lemma 3 (Traceless Reduction and Exclusion of $t \le -1$ and $t = 0$)

Let $\widetilde{M}(y) := M(y) - \frac{a \cdot y}{3} I_3 \in \mathcal{S}_0^3$ (the $5$-dimensional space of traceless $3 \times 3$ real symmetric matrices). Then for all $y \in H_0$:
$$\operatorname{Tr}\big(\widetilde{M}(y)^2\big) \;=\; q(y) \;:=\; \frac{2}{3}(a \cdot y)^2 + \frac{1 + t}{15} S_2(y), \tag{7}$$
$$\det\big(\widetilde{M}(y)\big) \;=\; R(y) \;:=\; \frac{2}{27}(a \cdot y)^3 + \frac{t - 2}{90}(a \cdot y) S_2(y) - \frac{t}{30} S_3(y). \tag{8}$$
Furthermore, $t \in (-1, 0) \cup (0, 2]$, so $q$ is strictly positive definite on $H_0$ and $\widetilde{M} : H_0 \to \mathcal{S}_0^3$ is injective.

*Proof.* For every $3 \times 3$ matrix $M$,
$$\det(I_3 - M) \;=\; 1 - \operatorname{Tr}(M) + \frac{1}{2}\big((\operatorname{Tr} M)^2 - \operatorname{Tr}(M^2)\big) - \det(M).$$
Matching homogeneous terms of degrees $1, 2, 3$ in $\det(I_3 - M(y)) = P(y)$ from (5) yields:
- Degree $1$: $\operatorname{Tr}(M(y)) = a \cdot y$.
- Degree $2$: $\frac{1}{2}((a \cdot y)^2 - \operatorname{Tr}(M(y)^2)) = -\frac{1 + t}{30} S_2(y)$, so $\operatorname{Tr}(M(y)^2) = (a \cdot y)^2 + \frac{1 + t}{15} S_2(y)$.
- Degree $3$: $-\det(M(y)) = \frac{1}{30}(a \cdot y) S_2(y) + \frac{t}{30} S_3(y)$.

Writing $s := a \cdot y$ and $M(y) = \widetilde{M}(y) + \frac{s}{3} I_3$ with $\operatorname{Tr}(\widetilde{M}(y)) = 0$, we have $\operatorname{Tr}(\widetilde{M}(y)^2) = \operatorname{Tr}(M(y)^2) - \frac{1}{3} s^2 = \frac{2}{3} s^2 + \frac{1 + t}{15} S_2(y)$, proving (7). Moreover, for any traceless $3 \times 3$ matrix $\widetilde{M}$ with eigenvalues $\mu_1, \mu_2, \mu_3$ ($\sum \mu_i = 0$, $\sum_{i < j} \mu_i \mu_j = -\frac{1}{2}\operatorname{Tr}(\widetilde{M}^2)$),
$$\det\left(\widetilde{M} + \frac{s}{3} I_3\right) \;=\; \prod_{i=1}^3\left(\mu_i + \frac{s}{3}\right) \;=\; \det(\widetilde{M}) - \frac{s}{6}\operatorname{Tr}(\widetilde{M}^2) + \frac{s^3}{27}.$$
Substituting $\det(M(y)) = -\frac{1}{30} s S_2(y) - \frac{t}{30} S_3(y)$ and (7) yields
$$\det(\widetilde{M}(y)) \;=\; -\frac{s}{30} S_2(y) - \frac{t}{30} S_3(y) + \frac{s}{6}\left(\frac{2}{3} s^2 + \frac{1 + t}{15} S_2(y)\right) - \frac{s^3}{27} \;=\; \frac{2}{27} s^3 + \frac{t - 2}{90} s S_2(y) - \frac{t}{30} S_3(y),$$
proving (8).

Let $V_3 := \{y \in H_0 : a \cdot y = 0\}$, which has $\dim V_3 \ge 3$. For all $y \in V_3$, (7) reads $\frac{1 + t}{15} S_2(y) = \operatorname{Tr}(\widetilde{M}(y)^2) \ge 0$, so $t \ge -1$.
- **Exclusion of $t = -1$:** If $t = -1$, then $\operatorname{Tr}(\widetilde{M}(y)^2) = 0$ on $V_3$, so $\widetilde{M}(y) = 0$ on $V_3$ (as $\widetilde{M}(y)$ is real symmetric), and (8) forces $S_3(y) = 0$ for all $y \in V_3$. Choose a nonzero $b \in H_0$ such that $V_3 \supseteq \{y \in H_0 : b \cdot y = 0\}$. Then $S_3(y) = (b \cdot y) Q(y)$ on $H_0$ for some homogeneous quadratic form $Q$ on $H_0$. Over $\mathbb{C}$, the $3$-dimensional complex subspace $\{y \in H_0 \otimes \mathbb{C} : b \cdot y = 0\}$ contains a nonzero vector $y^*$ with $Q(y^*) = 0$ (since any homogeneous quadratic form in $\ge 2$ complex variables has a nontrivial zero). By the product rule, $D_v S_3(y^*) = 0$ for all $v \in H_0 \otimes \mathbb{C}$, so $3 (y_i^*)^2 = \mu$ is independent of $i \in [5]$. Since $y^* \neq 0$, this forces $y_i^* = \pm c$ ($c \in \mathbb{C}^*$) for all $i \in [5]$, contradicting $\sum_{i=1}^5 y_i^* = 0$ (as an odd sum of $\pm 1$ is nonzero). Thus $t > -1$, so $q$ is positive definite on $H_0$ and $\widetilde{M}$ is injective.
- **Exclusion of $t = 0$:** If $t = 0$, choose three orthonormal vectors $w_1, w_2, w_3 \in V_3$ and set $D_k := \sqrt{30}\,\widetilde{M}(w_k) \in \mathcal{S}_0^3$ ($k = 1, 2, 3$). By (7) and (8) on $V_3$, we have $\operatorname{Tr}(D_k) = 0$, $\operatorname{Tr}(D_k^2) = 2$, $\operatorname{Tr}(D_i D_j) = 0$ ($i \neq j$), and $\det(x_1 D_1 + x_2 D_2 + x_3 D_3) \equiv 0$ identically for all $(x_1, x_2, x_3) \in \mathbb{R}^3$. Since $\operatorname{Tr}(D_1) = 0$, $\operatorname{Tr}(D_1^2) = 2$, and $\det(D_1) = 0$, orthogonal conjugation sets $D_1 = \operatorname{diag}(1, -1, 0)$. For any $B = \begin{pmatrix} p & q' & r \\ q' & s' & \tau \\ r & \tau & -(p+s') \end{pmatrix} \in \mathcal{S}_0^3$ with $\operatorname{Tr}(D_1 B) = p - s' = 0$ and $\det(x_1 D_1 + x_2 B) \equiv 0$, the coefficient of $x_1^2 x_2$ is $(p + s') = 0$, so $p = s' = 0$; then
  $$\det(x_1 D_1 + x_2 B) \;=\; (r^2 - \tau^2) x_1 x_2^2 + 2 q' r \tau x_2^3 \;\equiv\; 0,$$
  forcing $r^2 = \tau^2$ and $q' r \tau = 0$. Applying this to $D_2$ and $D_3$ (with $\operatorname{Tr}(D_k^2) = 2$ and $\operatorname{Tr}(D_2 D_3) = 0$):
  1. If one of $D_2, D_3$ (say $D_2$) has $r = \tau = 0$, then $q' = \pm 1$, so $D_2 = \pm(E_{12} + E_{21})$. Orthogonality to $D_1, D_2$ forces $D_3$ to have $p = s' = q' = 0$, so
     $$\det(x_1 D_1 + x_2 D_2 + x_3 D_3) \;=\; (r_3^2 - \tau_3^2) x_1 x_3^2 \pm 2 r_3 \tau_3 x_2 x_3^2 \;\equiv\; 0,$$
     which gives $r_3^2 = \tau_3^2$ and $r_3 \tau_3 = 0$, hence $D_3 = 0$, a contradiction.
  2. Otherwise both $D_2$ and $D_3$ have $q' = 0$ and $r_k = \pm \tau_k \neq 0$ ($k = 2, 3$). Since $\operatorname{Tr}(D_k^2) = 4 r_k^2 = 2$ and $\operatorname{Tr}(D_2 D_3) = 2(r_2 r_3 + \tau_2 \tau_3) = 0$, after possible sign changes of $D_2, D_3$ we have $D_2 = \frac{1}{\sqrt{2}}(E_{13}+E_{31}+E_{23}+E_{32})$ and $D_3 = \frac{1}{\sqrt{2}}(E_{13}+E_{31}-E_{23}-E_{32})$. Setting $u = \frac{x_2 + x_3}{\sqrt{2}}$ and $v = \frac{x_2 - x_3}{\sqrt{2}}$ gives
     $$\det(x_1 D_1 + x_2 D_2 + x_3 D_3) \;=\; \det \begin{pmatrix} x_1 & 0 & u \\ 0 & -x_1 & v \\ u & v & 0 \end{pmatrix} \;=\; x_1(u^2 - v^2) \;=\; 2 x_1 x_2 x_3 \;\not\equiv\; 0,$$
     a contradiction.

Therefore $t \in (-1, 0) \cup (0, 2]$. $\square$

---

### Lemma 4 (Classification of $W_4 = \widetilde{M}(H_0) \subset \mathcal{S}_0^3$ and Final Contradiction)

No linear map $\widetilde{M} : H_0 \to \mathcal{S}_0^3$, $a \in H_0$, and $t \in (-1, 0) \cup (0, 2]$ can satisfy (6), (7), and (8) simultaneously.

*Proof.* By Lemma 3, $W_4 := \widetilde{M}(H_0)$ is a $4$-dimensional subspace of the $5$-dimensional Euclidean space $(\mathcal{S}_0^3, \operatorname{Tr}(\cdot\cdot))$, so $W_4 = N^\perp$ for a unit matrix $N \in \mathcal{S}_0^3$ ($\operatorname{Tr}(N) = 0$, $\operatorname{Tr}(N^2) = 1$). Conjugating $\widetilde{M}$ by an orthogonal matrix $U \in O(3)$ (preserving $\operatorname{Tr}$, $\operatorname{Tr}(\cdot^2)$, and $\det$), we may assume $N = \operatorname{diag}(\nu_1, \nu_2, \nu_3)$ with $\nu_1 + \nu_2 + \nu_3 = 0$ and $\nu_1^2 + \nu_2^2 + \nu_3^2 = 1$. Let $(\delta_1, \delta_2, \delta_3) \in \mathbb{R}^3$ be a unit vector orthogonal to both $(1, 1, 1)$ and $(\nu_1, \nu_2, \nu_3)$ (so $\delta_1 + \delta_2 + \delta_3 = 0$ and $\delta_1^2 + \delta_2^2 + \delta_3^2 = 1$). Then every $X \in W_4$ has the form
$$X(z, u, v, w) \;=\; \begin{pmatrix} \delta_1 z & u & v \\ u & \delta_2 z & w \\ v & w & \delta_3 z \end{pmatrix} \qquad (z, u, v, w \in \mathbb{R}),$$
with orthonormal coordinates $(z, \tilde{u}, \tilde{v}, \tilde{w}) := (z, \sqrt{2}\,u, \sqrt{2}\,v, \sqrt{2}\,w)$ satisfying $\operatorname{Tr}(X^2) = z^2 + \tilde{u}^2 + \tilde{v}^2 + \tilde{w}^2$ and
$$L(X) \;:=\; \det(X) \;=\; \delta_1 \delta_2 \delta_3 z^3 - z(\delta_3 u^2 + \delta_2 v^2 + \delta_1 w^2) + 2 u v w \;=\; \delta_1 \delta_2 \delta_3 z^3 - \frac{z}{2}(\delta_3 \tilde{u}^2 + \delta_2 \tilde{v}^2 + \delta_1 \tilde{w}^2) + \frac{1}{\sqrt{2}} \tilde{u}\tilde{v}\tilde{w}. \tag{9}$$
The linear map $\widetilde{M} : (H_0, q) \to (W_4, \operatorname{Tr}(\cdot^2))$ is a linear isometry satisfying $L(\widetilde{M}(y)) = R(y)$ for all $y \in H_0$, and hence its $\mathbb{C}$-linear extension $\widetilde{M} : H_0 \otimes \mathbb{C} \xrightarrow{\sim} W_4 \otimes \mathbb{C}$ carries the quadratic form $q$ to $\operatorname{Tr}(X^2)$ and the cubic form $R$ to $L$.

For any critical point $y \in H_0 \otimes \mathbb{C}$ of $R$ (meaning $D_v R(y) = 0$ for all $v \in H_0 \otimes \mathbb{C}$), Lagrange multipliers yield a scalar $\mu \in \mathbb{C}$ such that $\frac{\partial R}{\partial y_i}(y) = \mu$ for all $i \in [5]$; writing $s := a \cdot y$ and $\rho_2 := S_2(y)$, this reads
$$\frac{t}{10} y_i^2 - B y_i - A a_i + \mu \;=\; 0 \qquad (i = 1, \dots, 5), \qquad A := \frac{2}{9} s^2 + \frac{t - 2}{90} \rho_2,\quad B := \frac{t - 2}{45} s. \tag{10}$$

We split into two exhaustive cases according to whether $\delta_1 \delta_2 \delta_3 \neq 0$ or $\delta_1 \delta_2 \delta_3 = 0$.

---

#### Case 4A: $\delta_1 \delta_2 \delta_3 \neq 0$

Fix square roots $\sqrt{\delta_1}, \sqrt{\delta_2}, \sqrt{\delta_3} \in \mathbb{C}^*$, and consider the four rank-$1$ complex symmetric matrices $X_\epsilon := \xi_\epsilon \xi_\epsilon^T \in W_4 \otimes \mathbb{C}$ where $\xi_\epsilon := (\sqrt{\delta_1},\, \epsilon_1 \sqrt{\delta_2},\, \epsilon_2 \sqrt{\delta_3})^T$ for the four sign tuples $\epsilon = (\epsilon_1, \epsilon_2, \epsilon_3) \in \{(+,+,+), (+,-,-), (-,+,-), (-,-,+)\}$ ($\epsilon_3 := \epsilon_1 \epsilon_2$).
- Since $\operatorname{diag}(X_\epsilon) = (\delta_1, \delta_2, \delta_3)$, we have $X_\epsilon \in W_4 \otimes \mathbb{C}$ with $(z, u, v, w) = (1, \epsilon_1 \sqrt{\delta_1\delta_2}, \epsilon_2 \sqrt{\delta_1\delta_3}, \epsilon_3 \sqrt{\delta_2\delta_3})$.
- Since $\operatorname{rank}(X_\epsilon) = 1$, $\operatorname{adj}(X_\epsilon) = 0$, so every $X_\epsilon$ is a critical point of $L = \det|_{W_4 \otimes \mathbb{C}}$.
- Since $\xi_\epsilon^T \xi_\epsilon = \delta_1 + \delta_2 + \delta_3 = 0$, we have $\operatorname{Tr}(X_\epsilon^2) = (\xi_\epsilon^T \xi_\epsilon)^2 = 0$.
- The $4 \times 4$ matrix of $(z, u, v, w)$-coordinates of the four $X_\epsilon$ has determinant $\pm 16 \delta_1 \delta_2 \delta_3 \neq 0$, so these four matrices are $\mathbb{C}$-linearly independent.

Pulling back via $\widetilde{M}^{-1}$, we obtain four $\mathbb{C}$-linearly independent vectors $y^{(1)}, y^{(2)}, y^{(3)}, y^{(4)} \in H_0 \otimes \mathbb{C}$ satisfying both (10) and $q(y^{(m)}) = 0$. For each $y = y^{(m)}$:
1. **$s = a \cdot y \neq 0$:** From $q(y) = \frac{2}{3} s^2 + \frac{1 + t}{15} \rho_2 = 0$ (and $1 + t > 0$), we get
   $$\rho_2 \;=\; -\frac{10}{1 + t} s^2, \qquad A \;=\; \left(\frac{2}{9} - \frac{t - 2}{9(1 + t)}\right) s^2 \;=\; \frac{t + 4}{9(1 + t)} s^2.$$
   If $s = 0$, then $A = B = 0$, so (10) gives $\frac{t}{10} y_i^2 = -\mu$ for all $i \in [5]$. Since $t \neq 0$ and $y \neq 0$, this forces $y_i = \pm c$ ($c \in \mathbb{C}^*$) for all $i$, contradicting $\sum_{i=1}^5 y_i = 0$. Thus $s \neq 0$ (and in particular $a \neq 0$).
2. **Coordinate completion of the square:** Rescale each $y^{(m)}$ so that $s = a \cdot y^{(m)} = 1$. Then $\rho_2 = -\frac{10}{1 + t}$, $A = \frac{t + 4}{9(1 + t)}$, and $B = \frac{t - 2}{45}$. Summing (10) over $i = 1, \dots, 5$ (using $\sum y_i = \sum a_i = 0$ and $\sum y_i^2 = \rho_2 = -\frac{10}{1+t}$) yields $\mu = \frac{t}{5(1 + t)}$. Completing the square in (10) gives, for every $i \in [5]$ and $m \in [4]$,
   $$(y_i^{(m)} - \sigma)^2 \;=\; c_i \;\in\; \mathbb{R}, \qquad \sigma := \frac{t - 2}{9 t}, \qquad c_i := \sigma^2 - \frac{2}{1 + t} + \frac{10(t + 4)}{9 t(1 + t)} a_i. \tag{11}$$
   Partition $[5] = R \sqcup I \sqcup Z$ according to $c_i > 0$ ($R$), $c_i < 0$ ($I$), and $c_i = 0$ ($Z$). For each $i \in R$, let $r_i := \sqrt{c_i} > 0$; for each $i \in I$, let $r_i := i \sqrt{-c_i} \in i \mathbb{R}_{>0}$; for $i \in Z$, set $r_i := 0$. Then for every $m \in [4]$, there is a sign vector $\varepsilon^{(m)} \in \{\pm 1\}^5$ such that $y_i^{(m)} = \sigma + \varepsilon_i^{(m)} r_i$ for all $i \in [5]$.
3. **Rank count on $R \sqcup I$:** Because $y^{(1)}, \dots, y^{(4)}$ are $\mathbb{C}$-linearly independent, the three differences $y^{(m)} - y^{(1)}$ ($m = 2, 3, 4$) are $\mathbb{C}$-linearly independent. Their coordinates vanish on $Z$ and equal $2 r_i v_i^{(m)}$ on $R \sqcup I$, where $v^{(m)} := \frac{1}{2}(\varepsilon^{(m)} - \varepsilon^{(1)}) \in \{-1, 0, 1\}^5$ is real. Hence the restrictions $v^{(2)}|_{R\sqcup I}, v^{(3)}|_{R\sqcup I}, v^{(4)}|_{R\sqcup I}$ span a $3$-dimensional subspace of $\mathbb{R}^{|R| + |I|}$.
   Moreover, for each $m \in [4]$, we have $\sum_{i \in R \sqcup I} \varepsilon_i^{(m)} r_i = -5\sigma \in \mathbb{R}$ (from $\sum y_i^{(m)} = 0$) and $\sum_{i \in R \sqcup I} a_i \varepsilon_i^{(m)} r_i = 1 \in \mathbb{R}$ (from $a \cdot y^{(m)} = 1$). By (11), $a_i = \alpha_0 + \alpha_1 r_i^2$ with $\alpha_1 = \frac{9t(1+t)}{10(t+4)} \in \mathbb{R} \setminus \{0\}$ (since $t > -1$ and $t \neq 0$). Subtracting the equations for $m = 1$ from $m = 2, 3, 4$ and separating real and imaginary parts (as $v^{(m)} \in \mathbb{R}^5$, $r_i \in \mathbb{R}_{>0}$ on $R$, and $r_i \in i\mathbb{R}_{>0}$ on $I$) shows that every $v \in \operatorname{span}_{\mathbb{R}}\{v^{(2)}, v^{(3)}, v^{(4)}\}$ satisfies:
   $$\sum_{i \in R} v_i r_i = 0, \qquad \sum_{i \in R} v_i r_i^3 = 0, \qquad \sum_{i \in I} v_i |r_i| = 0, \qquad \sum_{i \in I} v_i |r_i|^3 = 0.$$
   Let $\rho_R$ and $\rho_I$ be the ranks of the $2 \times |R|$ matrix $\binom{r_i}{r_i^3}_{i \in R}$ and the $2 \times |I|$ matrix $\binom{|r_i|}{|r_i|^3}_{i \in I}$, respectively. Then $3 \le (|R| - \rho_R) + (|I| - \rho_I) \le 5 - \rho_R - \rho_I$, so $Z = \emptyset$ ($|R| + |I| = 5$) and $\rho_R + \rho_I \le 2$.
   - If $|I| = 0$, every $y^{(m)}$ is real and nonzero, contradicting $q(y^{(m)}) = 0$ (as $q$ is positive definite on $H_0$).
   - If $|R| = 0$, then $a \cdot y^{(m)} = \sum_{i \in I} a_i \varepsilon_i^{(m)} r_i \in i\mathbb{R}$, contradicting $a \cdot y^{(m)} = 1$.
   - Hence $|R| \ge 1$ and $|I| \ge 1$, so $\rho_R \ge 1$ and $\rho_I \ge 1$. Together with $\rho_R + \rho_I \le 2$, this forces $\rho_R = \rho_I = 1$, meaning all $r_i$ on $R$ are equal to a single $r > 0$ (so $a_i$ is constant on $R$) and all $|r_i|$ on $I$ are equal to a single $\rho > 0$ (so $a_i$ is constant on $I$).
4. **Solving the two remaining partitions:** From the imaginary part of $\sum_{i=1}^5 \varepsilon_i^{(m)} r_i = -5\sigma$, we get $\rho \sum_{i \in I} \varepsilon_i^{(m)} = 0$, so $|I|$ is even; thus $(|R|, |I|) \in \{(1, 4),\, (3, 2)\}$.
   From the real part, $r \sum_{i \in R} \varepsilon_i^{(m)} = -5\sigma$. Since $|R| \in \{1, 3\}$ is odd, $\sum_{i \in R} \varepsilon_i^{(m)} \neq 0$, which rules out $\sigma = 0$ (i.e., $t = 2$).
   - If $(|R|, |I|) = (1, 4)$ (WLOG $R = \{5\}, I = \{1, 2, 3, 4\}$): write $a = (-\kappa, -\kappa, -\kappa, -\kappa, 4\kappa)^T$ ($\kappa \neq 0$). Then $\varepsilon_5^{(m)} r = -5\sigma$, so $c_5 = r^2 = 25\sigma^2$, $y_5^{(m)} = \sigma - 5\sigma = -4\sigma$, $\sum_{i=1}^4 y_i^{(m)} = 4\sigma$, and $1 = a \cdot y^{(m)} = -\kappa(4\sigma) + 4\kappa(-4\sigma) = -20 \kappa \sigma$, giving $a_5 = 4\kappa = -\frac{1}{5\sigma} = -\frac{9t}{5(t-2)}$.
   - If $(|R|, |I|) = (3, 2)$ (WLOG $R = \{1, 2, 3\}, I = \{4, 5\}$): write $a = (2\kappa, 2\kappa, 2\kappa, -3\kappa, -3\kappa)^T$ ($\kappa \neq 0$). If $|\sum_{i=1}^3 \varepsilon_i^{(m)}| = 3$, there is only $1$ choice of $(\varepsilon_1, \varepsilon_2, \varepsilon_3)$ and $2$ choices of $(\varepsilon_4, \varepsilon_5)$ with $\varepsilon_4 + \varepsilon_5 = 0$, giving at most $2 < 4$ vectors $y^{(m)}$, impossible. Thus $|\sum_{i=1}^3 \varepsilon_i^{(m)}| = 1$ for all $m$, so $c_1 = r^2 = 25\sigma^2$, $\sum_{i=1}^3 y_i^{(m)} = 3\sigma - 5\sigma = -2\sigma$, $\sum_{i=4}^5 y_i^{(m)} = 2\sigma$, and $1 = a \cdot y^{(m)} = 2\kappa(-2\sigma) - 3\kappa(2\sigma) = -10 \kappa \sigma$, giving $a_1 = 2\kappa = -\frac{1}{5\sigma} = -\frac{9t}{5(t-2)}$.

   In **both** subcases, substituting $a_{\text{real}} = -\frac{9t}{5(t-2)}$ into (11) for $c_{\text{real}} - 25\sigma^2 = 0$ gives the identical equation
   $$c_{\text{real}} - 25\sigma^2 \;=\; -24\frac{(t - 2)^2}{81 t^2} - \frac{2}{1 + t} - \frac{2(t + 4)}{(t - 2)(1 + t)} \;=\; -\frac{4(t + 4)^2(2t - 1)}{27 t^2 (t - 2)} \;=\; 0.$$
   Since $t \in (-1, 0) \cup (0, 2)$, the unique root is $t = \frac{1}{2}$. At $t = \frac{1}{2}$:
   - In $(|R|, |I|) = (1, 4)$, $\kappa = -\frac{9(1/2)}{20(1/2 - 2)} = \frac{3}{20}$, so $a_1 = -\frac{3}{20}$, $a_5 = \frac{3}{5}$, and $10(a_1 + a_5) + t - 2 = \frac{9}{2} - \frac{3}{2} = 3 > 0$, contradicting (6).
   - In $(|R|, |I|) = (3, 2)$, $\kappa = -\frac{9(1/2)}{10(1/2 - 2)} = \frac{3}{10}$, so $a_1 = a_2 = \frac{3}{5}$, and $10(a_1 + a_2) + t - 2 = 12 - \frac{3}{2} = \frac{21}{2} > 0$, contradicting (6).

This rules out Case 4A completely.

---

#### Case 4B: $\delta_1 \delta_2 \delta_3 = 0$

Without loss of generality $\delta_3 = 0$ and $(\delta_1, \delta_2) = (\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}})$, so (9) becomes
$$L(X) \;=\; \frac{1}{\sqrt{2}} z(v^2 - w^2) + 2 u v w \;=\; \frac{1}{2\sqrt{2}} z(\tilde{v}^2 - \tilde{w}^2) + \frac{1}{\sqrt{2}} \tilde{u}\tilde{v}\tilde{w}.$$
We exploit two exact properties of $L$ on $(W_4, \operatorname{Tr}(\cdot^2))$:
1. **Harmonicity:** In the orthonormal coordinates $(z, \tilde{u}, \tilde{v}, \tilde{w})$, the Laplacian of $L$ vanishes identically:
   $$\Delta_{W_4} L \;=\; \big(\partial_z^2 + \partial_{\tilde{u}}^2 + \partial_{\tilde{v}}^2 + \partial_{\tilde{w}}^2\big) L \;=\; \frac{1}{\sqrt{2}} z - \frac{1}{\sqrt{2}} z \;=\; 0.$$
2. **Real singular $2$-plane:** Every matrix in the $2$-dimensional real subspace $\Pi := \{X \in W_4 : v = w = 0\}$ satisfies $\nabla_{W_4} L(X) = 0$.

Pulling back via the linear isometry $\widetilde{M} : (H_0, q) \xrightarrow{\sim} (W_4, \operatorname{Tr}(\cdot^2))$, the cubic $R$ must be harmonic on $(H_0, q)$ and must vanish with its gradient on the $2$-dimensional real subspace $\widetilde{M}^{-1}(\Pi) \subset H_0$.

First, compute the Laplacian $\Delta_{(H_0, q)} R(y) = \operatorname{Tr}_{H_0}(G^{-1} \nabla^2_{H_0} R(y))$, where $G = \lambda^2 I_{H_0} + \frac{2}{3} a a^T$ is the metric operator of $q$ on $H_0$ with $\lambda^2 := \frac{1 + t}{15} > 0$. Setting $\alpha^2 := \|a\|^2$ and $\sigma^2 := \lambda^2 + \frac{2}{3}\alpha^2 = \frac{10\alpha^2 + t + 1}{15} > 0$, the Sherman–Morrison formula gives
$$G^{-1} \;=\; \frac{1}{\lambda^2}\left(I_{H_0} - \frac{2/3}{\sigma^2} a a^T\right), \qquad \operatorname{Tr}_{H_0}(G^{-1}) = \frac{3}{\lambda^2} + \frac{1}{\sigma^2}, \qquad G^{-1} a = \frac{1}{\sigma^2} a.$$
Evaluating $\operatorname{Tr}_{H_0}(G^{-1} \nabla^2_{H_0} f(y))$ on each of the three terms of $R(y)$ from (8):
- For $(a \cdot y)^3$: $\nabla^2_{H_0}((a \cdot y)^3) = 6(a \cdot y) a a^T$, contributing $\frac{6\alpha^2}{\sigma^2}(a \cdot y)$.
- For $(a \cdot y) S_2(y)$: $\nabla^2_{H_0}((a \cdot y) S_2(y)) = 2(a \cdot y) I_{H_0} + 2(a y^T + y a^T)$, contributing $\big(\frac{6}{\lambda^2} + \frac{6}{\sigma^2}\big)(a \cdot y)$.
- For $S_3(y)$: $\nabla^2_{\mathbb{R}^5}(S_3(y)) = 6 \operatorname{diag}(y_1, \dots, y_5)$, whose trace on $H_0 = \mathbf{1}^\perp$ is $6\sum y_i - \frac{6}{5}\sum y_i = 0$, while $a^T \nabla^2_{H_0} S_3(y) a = 6 \sum_{i=1}^5 a_i^2 y_i$; thus it contributes $-\frac{4}{\lambda^2 \sigma^2} \sum_{i=1}^5 a_i^2 y_i$.

Combining these three terms with $\lambda^2 = \frac{t + 1}{15}$ and $\sigma^2 = \frac{10\alpha^2 + t + 1}{15}$ yields, for all $y \in H_0$,
$$\Delta_{(H_0, q)} R(y) \;=\; c_{ay} (a \cdot y) + c_{a^2 y} \sum_{i=1}^5 a_i^2 y_i, \tag{12}$$
where
$$c_{ay} \;=\; \frac{2(25\alpha^2 t - 20\alpha^2 + 3 t^2 - 3 t - 6)}{3(t + 1)(10\alpha^2 + t + 1)}, \qquad c_{a^2 y} \;=\; \frac{30 t}{(t + 1)(10\alpha^2 + t + 1)}.$$

If $a = 0$, then $R(y) = -\frac{t}{30} S_3(y)$ ($t \neq 0$), which has no nonzero critical points in $H_0$ (as $3 y_i^2 = \mu$ forces $y_i = \pm c$, contradicting $\sum y_i = 0$), whereas $\widetilde{M}^{-1}(\Pi)$ is a $2$-dimensional subspace of critical points; hence $a \neq 0$.

Since $\Delta_{(H_0, q)} R(y) \equiv 0$ for all $y \in H_0$, the vector $\omega_i := c_{ay} a_i + c_{a^2 y} a_i^2$ ($i \in [5]$) must be orthogonal to $H_0$, hence constant in $i$. Because $t \neq 0$, we have $c_{a^2 y} \neq 0$, so the nonconstant quadratic $x \mapsto c_{a^2 y} x^2 + c_{ay} x$ takes the same value at all five coordinates $a_1, \dots, a_5$. Thus $\{a_1, \dots, a_5\}$ contains at most two distinct values. Since $\sum_{i=1}^5 a_i = 0$ and $a \neq 0$, up to permuting coordinates in $[5]$, $a$ takes one of two patterns ($\kappa \neq 0$):
- **Pattern $(1, 4)$:** $a = (-\kappa, -\kappa, -\kappa, -\kappa, 4\kappa)^T$ (so $\alpha^2 = 20 \kappa^2$), where $\omega_1 - \omega_5 = 0$ reduces to
  $$3 t^2 + 500 t \kappa^2 + 135 t \kappa - 3 t - 400 \kappa^2 - 6 \;=\; 0; \tag{13}$$
- **Pattern $(3, 2)$:** $a = (2\kappa, 2\kappa, 2\kappa, -3\kappa, -3\kappa)^T$ (so $\alpha^2 = 30 \kappa^2$), where $\omega_1 - \omega_4 = 0$ reduces to
  $$t^2 + 250 t \kappa^2 - 15 t \kappa - t - 200 \kappa^2 - 2 \;=\; 0. \tag{14}$$

Next, inside the $4$-dimensional real space $H_0$, the $2$-dimensional singular subspace $\widetilde{M}^{-1}(\Pi)$ and the $3$-dimensional hyperplane $\{y \in H_0 : a \cdot y = 0\}$ intersect in a subspace of dimension at least $2 + 3 - 4 = 1$, so there exists a **nonzero real** critical point $y^* \in H_0 \setminus \{0\}$ of $R$ with $s = a \cdot y^* = 0$ and $\rho_2 = \|y^*\|^2 > 0$. Setting $s = 0$ in (10) gives $B = 0$, $A = \frac{t - 2}{90} \rho_2$, and
$$\frac{t}{10} (y_i^*)^2 \;=\; A a_i - \mu \qquad (i = 1, \dots, 5). \tag{15}$$
If $t = 2$, then $A = 0$, so $(y_i^*)^2$ is constant across $i \in [5]$, forcing $y_i^* = \pm c \neq 0$ and contradicting $\sum_{i=1}^5 y_i^* = 0$. Hence $t \neq 2$ (so $t \in (-1, 0) \cup (0, 2)$).
- **In Pattern $(1, 4)$:** From $a \cdot y^* = 0$ and $\sum y_i^* = 0$ we get $5 \kappa y_5^* = 0$, so $y_5^* = 0$. By (15), $(y_1^*)^2 = \dots = (y_4^*)^2 =: c^2 > 0$ (since $y^* \neq 0$), so $\rho_2 = 4 c^2$. Equation (15) at $i = 5$ gives $\mu = 4 A \kappa$, and at $i = 1$ gives
  $$\frac{t}{10} c^2 \;=\; -5 A \kappa \;=\; -5 \cdot \frac{t - 2}{90}(4 c^2) \kappa \;=\; -\frac{2(t - 2)}{9} \kappa c^2 \quad\Longrightarrow\quad \kappa \;=\; -\frac{9 t}{20(t - 2)}.$$
  Substituting $\kappa = -\frac{9 t}{20(t - 2)}$ into (13) and clearing $400(t - 2)^2$ yields
  $$600(t + 1)(t + 4)^2(2t - 1) \;=\; 0.$$
  In $(-1, 0) \cup (0, 2)$ the unique root is $t = \frac{1}{2}$, which gives $\kappa = \frac{3}{20}$, $a_1 = -\frac{3}{20}$, $a_5 = \frac{3}{5}$, and $10(a_1 + a_5) + t - 2 = 3 > 0$, contradicting (6).
- **In Pattern $(3, 2)$:** From $a \cdot y^* = 0$ and $\sum y_i^* = 0$ we get $y_1^* + y_2^* + y_3^* = 0$ and $y_4^* + y_5^* = 0$. By (15), $(y_1^*)^2 = (y_2^*)^2 = (y_3^*)^2 =: c_1^2$; since $y_1^* + y_2^* + y_3^* = 0$ and $3$ is odd, we must have $c_1 = 0$, so $y_1^* = y_2^* = y_3^* = 0$. Since $y^* \neq 0$, $y_4^* = -y_5^* = c \neq 0$, so $\rho_2 = 2 c^2$. Equation (15) at $i = 1$ gives $\mu = 2 A \kappa$, and at $i = 4$ gives
  $$\frac{t}{10} c^2 \;=\; -5 A \kappa \;=\; -5 \cdot \frac{t - 2}{90}(2 c^2) \kappa \;=\; -\frac{t - 2}{9} \kappa c^2 \quad\Longrightarrow\quad \kappa \;=\; -\frac{9 t}{10(t - 2)}.$$
  Substituting $\kappa = -\frac{9 t}{10(t - 2)}$ into (14) and clearing $100(t - 2)^2$ yields $100\, g(t) = 0$, where
  $$g(t) \;:=\; t^4 + 211 t^3 - 183 t^2 + 4 t - 8 \;=\; 0.$$
  We bound $g(t)$ on $(-1, \frac{1}{2}]$:
  - For $t \in (-1, 0]$, write $r = -t \in [0, 1)$; then $g(t) = r^3(r - 211) - 183 r^2 - 4 r - 8 \le -8 < 0$.
  - For $t \in (0, \frac{1}{2}]$, we have $t^2 + 211 t - 183 \le \frac{1}{4} + \frac{211}{2} - 183 < 0$ and $4 t - 8 \le -6 < 0$, so $g(t) = t^2(t^2 + 211 t - 183) + (4 t - 8) < -6 < 0$.
  Hence every real root of $g(t)$ in $(-1, 2)$ satisfies $t \in (\frac{1}{2}, 2)$. For any $t \in (\frac{1}{2}, 2)$, we have $\kappa = \frac{9 t}{10(2 - t)} > 0$, $a_1 = a_2 = 2\kappa$, and
  $$10(a_1 + a_2) + t - 2 \;=\; \frac{36 t}{2 - t} - (2 - t) \;=\; \frac{40 t - t^2 - 4}{2 - t} \;>\; \frac{20 - 4 - 4}{2 - t} \;=\; \frac{12}{2 - t} \;>\; 0,$$
  contradicting (6).

This rules out Case 4B and completes the proof of Lemma 4. $\square$

### Proof of the Theorem

Proposition 1 gives $\operatorname{rank}_{\mathrm{psd}}(A) \le 4$. Combining Lemmas 1–4 shows that $A$ admits no real symmetric PSD factorization of size $3$, so $\operatorname{rank}_{\mathrm{psd}}(A) \ge 4$. Hence $\operatorname{rank}_{\mathrm{psd}}(A) = 4$.

For the geometric corollary, the $10$ unit vectors $p_I := d_I / \sqrt{30} \in S^3 \subset \mathbb{R}^4 \cong H_0$ are the vertices of a rectified $5$-cell inscribed in the $3$-sphere, and by (1) their generalized slack matrix with respect to the tangent hyperplanes $\{x \in \mathbb{R}^4 : x \cdot p_K \le 1\}$ of $B^4$ is $S_{I, K} = 1 - p_I \cdot p_K = \frac{5}{6} A_{I, K}$. Any $\mathcal{S}_+^3$-lift of $B^4$ would induce a size-$3$ real symmetric PSD factorization of $S$ (and hence of $A$), which is impossible. $\square$

---

## 3. Remark: Complex Hermitian PSD Rank Separation ($\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) = 3$)

### Proposition 2

The complex Hermitian positive semidefinite rank of $A$ is $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) = 3$.

*Proof.* For the lower bound, the real vector space $\mathcal{H}^2$ of $2 \times 2$ complex Hermitian matrices has $\dim_{\mathbb{R}} \mathcal{H}^2 = 4 < 5 = \operatorname{rank}(A)$, so $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) \ge 3$.

For the upper bound, in the orthogonal basis $\{e_0, e_1, e_2, e_3\}$ of Proposition 1, since $n_1 = n_2 = 2$, combine $(c_1, c_2)$ into $c_1 + i c_2$ and define for each $I \in \binom{[5]}{2}$:
$$H_I \;:=\; \begin{pmatrix} 1 + u_0(I) & c_1(I) + i c_2(I) & c_3(I) \\ c_1(I) - i c_2(I) & 60(1 - u_0(I)) & 0 \\ c_3(I) & 0 & 180(1 - u_0(I)) \end{pmatrix} \;\in\; \mathcal{H}_+^3,$$
together with $G_{\{1,2\}} := \operatorname{diag}(0, \frac{1}{50}, 0) \in \mathcal{H}_+^3$ and, for $K \neq \{1, 2\}$,
$$\tilde{w}_K \;:=\; \left(1 - u_0(K),\; \frac{-c_1(K) + i c_2(K)}{60},\; -\frac{c_3(K)}{180}\right)^T, \qquad G_K \;:=\; \frac{3}{5(1 - u_0(K))}\, \tilde{w}_K \tilde{w}_K^* \;\in\; \mathcal{H}_+^3.$$
Positive semidefiniteness of $H_I$ follows from the same Schur complement identity (2) using $|c_1(I) + i c_2(I)|^2 = c_1(I)^2 + c_2(I)^2$, and for $K \neq \{1, 2\}$ the cross-term satisfies $\operatorname{Re}\big((c_1(I) + i c_2(I))(-c_1(K) + i c_2(K))\big) = -c_1(I) c_1(K) - c_2(I) c_2(K)$, so $\operatorname{Tr}(H_I G_K) = A_{I, K}$ identically for all $I, K \in \binom{[5]}{2}$. $\square$

*(Remark: This also shows that the $4$-dimensional Euclidean unit ball $B^4$ does admit a complex Hermitian $\mathcal{H}_+^3$-lift via $H(u) \succeq 0$, sharply illustrating why our lower-bound proof had to exploit $\dim_{\mathbb{R}} \mathcal{S}^3 = 6$ rather than $\dim_{\mathbb{R}} \mathcal{H}^3 = 9$, and explaining why complex-valid lower bounds cannot prove $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{R}}(A) = 4$.)*
