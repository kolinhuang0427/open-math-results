# Disproof of $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$ (Non-Closure of Rank-2 Symbolic Determinants Under Approximation)

## 1. Exact Open Question and Scope

### Primary Sources (Verbatim)

1. **Dutta & Lysikov (2025), *Debordering in Algebraic Complexity* (`arXiv:2510.13049v1`, `online.tex` line 2040 & lines 2149–2151):**
   $$\mathsf{VBP}_{[k]} \;:=\; \left\{ (f_n)_n \;\middle|\; f_n = \det\!\left(A_0 + \sum_{i=1}^n A_i x_i\right),\; A_i \in \mathbb{C}^{\mathrm{poly}(n)\times \mathrm{poly}(n)},\; \operatorname{rank}(A_i) = k \right\}\;.$$
   > **Question (`online.tex` line 2150):** *"Is $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$?"*

2. **Chatterjee, Ghosh, Gurjar & Raj (CCC 2023 / *Comput. Complex.* 36(1), 2026; `arXiv:2305.09973v1`, §1 Discussion, lines 214–215):**
   After proving $\overline{\mathsf{VBP}_{[1]}} = \mathsf{VBP}_{[1]}$ (and that the $A_0 = 0$ fixed-size rank-1 determinantal image is closed), the authors explicitly pose:
   > *"Another natural class of polynomials for which we can study the closure question is that of symbolic determinant under rank 2 (or higher) restriction."*

3. **Target file (`targets/burgisser-2004-bvp-vs-vp/TARGET.md`, line 19):**
   Explicitly lists *"Is $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$?"* among the verbatim open questions of `arXiv:2510.13049v1`.

### Scope Statement

- **What is settled here:** We answer the verbatim open question **NO**:
  $$\mathsf{VBP}_{[2]} \;\subsetneq\; \overline{\mathsf{VBP}_{[2]}}$$
  over $\mathbb{C}$ (and in fact over every field $\mathbb{F}$ of characteristic $\notin \{2, 3\}$, including $\mathbb{R}$ and $\mathbb{Q}$). The counterexample holds for **arbitrary** matrix size $m \times m$ (not merely polynomial size), for **both** affine ($A_0 \neq 0$) and homogeneous ($A_0 = 0$) symbolic determinants, and with exact rank $\operatorname{rank}(A_i(\varepsilon)) = 2$ for every variable.
- **What is NOT settled here:** This result does **not** settle $\overline{\mathsf{VP}} \stackrel{?}{=} \mathsf{VP}$, $\overline{\mathsf{VBP}} \stackrel{?}{=} \mathsf{VBP}$, or $\overline{\mathsf{VF}} \stackrel{?}{=} \overline{\mathsf{VBP}_2}$ over characteristic $2$ (partial structural theorems on the characteristic-$2$ question are documented separately in `notes/attempt-2.md`).
- **Label:** Written proof & explicit counterexample, mechanically verified by exact integer-ring polynomial arithmetic in pure-stdlib `verify.py` (no peer review).

---

## 2. Main Theorem

**Theorem 1 ($\overline{\mathsf{VBP}_{[2]}} \neq \mathsf{VBP}_{[2]}$).**
Let $\mathbb{F}$ be any field with $\operatorname{char}(\mathbb{F}) \notin \{2, 3\}$ (in particular $\mathbb{F} = \mathbb{C}$ or $\mathbb{R}$). Consider the $3$-variate polynomial
$$f(x_1, x_2, x_3) \;:=\; 1 + x_1^2 x_2^2 x_3 + x_1^2 x_2 x_3^2 + x_1 x_2^2 x_3^2 \;\in\; \mathbb{F}[x_1, x_2, x_3],$$
its $n$-variate extension ($n \ge 3$)
$$f_n(x_1, \dots, x_n) \;:=\; f(x_1, x_2, x_3)\prod_{i=4}^n (1 + x_i^2),$$
and the $6$-variate homogeneous degree-$6$ polynomial (and its $n$-variate extension $F^{\mathrm{hom}}_n := F^{\mathrm{hom}} \prod_{i=7}^n x_i^2$ for $n \ge 6$)
$$F^{\mathrm{hom}}(x_1, x_2, x_3, z_1, z_2, z_3) \;:=\; z_1^2 z_2^2 z_3^2 + x_1^2 x_2^2 x_3 z_3 + x_1^2 x_2 z_2 x_3^2 + x_1 z_1 x_2^2 x_3^2.$$

1. **(Upper Bound — Border Rank-2 Determinant of Size $6 \times 6$):**
   There exist $A_1(\varepsilon), A_2(\varepsilon), A_3(\varepsilon) \in \mathbb{F}[\varepsilon, \varepsilon^{-1}]^{6 \times 6}$ each of **exact rank $2$** over $\mathbb{F}(\varepsilon)$ such that
   $$\det\!\left(I_6 + \sum_{i=1}^3 A_i(\varepsilon) x_i\right) \;=\; f(x_1, x_2, x_3) + \varepsilon (x_1 x_3 + x_2 x_3 - x_1 x_2) - \varepsilon^2 (x_1^2 x_2 x_3 + x_1 x_2^2 x_3),$$
   and with $Z = \operatorname{diag}(z_1, z_1, z_2, z_2, z_3, z_3)$ (homogeneous pencil, $A_0 = 0$, all six variable matrices of exact rank $2$),
   $$\lim_{\varepsilon \to 0} \det\!\left(Z + \sum_{i=1}^3 A_i(\varepsilon) x_i\right) \;=\; F^{\mathrm{hom}}(x_1, x_2, x_3, z_1, z_2, z_3).$$
   In particular, $(f_n)_{n \ge 3} \in \overline{\mathsf{VBP}_{[2]}}$ (size $2n \times 2n$) and $(F^{\mathrm{hom}}_n)_{n \ge 6} \in \overline{\mathsf{VBP}_{[2]}^{\mathrm{hom}}} \subseteq \overline{\mathsf{VBP}_{[2]}}$ (size $(2n-6) \times (2n-6)$).

2. **(Lower Bound — Exact Non-Expressibility in Arbitrary Matrix Size):**
   For **every** integer $m \ge 1$, there do **not** exist matrices $B_0, B_1, B_2, B_3 \in \mathbb{F}^{m \times m}$ with $\operatorname{rank}(B_i) \le 2$ ($i = 1, 2, 3$) such that
   $$f(x_1, x_2, x_3) \;=\; \det\!\left(B_0 + B_1 x_1 + B_2 x_2 + B_3 x_3\right).$$
   Consequently, neither $(f_n)$ nor $(F^{\mathrm{hom}}_n)$ belongs to $\mathsf{VBP}_{[2]}$ (even allowing unbounded matrix size $m(n)$). Hence $\mathsf{VBP}_{[2]} \subsetneq \overline{\mathsf{VBP}_{[2]}}$.

3. **(Sharpness Remark over $\mathbb{F}_3$):**
   The hypothesis $\operatorname{char}(\mathbb{F}) \neq 3$ is tight for this specific witness $f$: over $\mathbb{Z}$, the explicit $6 \times 6$ integer matrix $M_{\mathbb{F}_3}$ in Section 5.2 satisfies
   $$\det\!\big(M_{\mathbb{F}_3} + \operatorname{diag}(y_1, y_1, y_2, y_2, y_3, y_3)\big) \;=\; 3 + y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2,$$
   so over $\mathbb{F}_3$, $f(x_1, x_2, x_3)$ *does* admit an exact $6 \times 6$ rank-2 determinantal representation.

---

## 3. Proof of Part 1 (Explicit Border Witness)

Define the $6 \times 6$ matrix $M_{\mathrm{eo}}(\varepsilon) \in \mathbb{Z}[\varepsilon, \varepsilon^{-1}]^{6 \times 6}$ indexed in even–odd order $(1_E, 2_E, 3_E, 1_O, 2_O, 3_O)$ by
$$M_{\mathrm{eo}}(\varepsilon) \;:=\; \begin{pmatrix}
0 & 1 & 0 & 0 & 0 & 0 \\
\varepsilon & 0 & 1 & 0 & 0 & 0 \\
\varepsilon^{-1} & 0 & 0 & \varepsilon^{-1} & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 1 \\
-\varepsilon^{-1} & 0 & 0 & -\varepsilon^{-1} & 0 & -\varepsilon \\
0 & 0 & 0 & -\varepsilon & 1 & 0
\end{pmatrix},$$
and let $X_{\mathrm{eo}} := \operatorname{diag}(x_1, x_2, x_3, x_1, x_2, x_3)$. Equivalently, conjugating by the permutation $(1_E, 1_O, 2_E, 2_O, 3_E, 3_O)$ puts the variable matrix in block form $X_{\mathrm{blk}} = \operatorname{diag}(x_1, x_1, x_2, x_2, x_3, x_3)$ and yields $I_6 + M_{\mathrm{blk}}(\varepsilon) X_{\mathrm{blk}} = I_6 + A_1(\varepsilon) x_1 + A_2(\varepsilon) x_2 + A_3(\varepsilon) x_3$.

**Exact ranks over $\mathbb{F}(\varepsilon)$:** Each $A_i(\varepsilon)$ has only two nonzero columns (columns $i$ and $i+3$ in even–odd order):
- $A_1(\varepsilon)$: columns $1$ and $4$ restrict on rows $\{2, 6\}$ to $\operatorname{diag}(\varepsilon, -\varepsilon)$ (det $-\varepsilon^2 \neq 0$), so $\operatorname{rank}(A_1(\varepsilon)) = 2$.
- $A_2(\varepsilon)$: columns $2$ and $5$ restrict on rows $\{1, 6\}$ to $I_2$ (det $1 \neq 0$), so $\operatorname{rank}(A_2(\varepsilon)) = 2$.
- $A_3(\varepsilon)$: columns $3$ and $6$ restrict on rows $\{2, 4\}$ to $I_2$ (det $1 \neq 0$), so $\operatorname{rank}(A_3(\varepsilon)) = 2$.

**Exact determinant expansion:** Consider the cycle decomposition of $\det(I_6 + M_{\mathrm{eo}}(\varepsilon) X_{\mathrm{eo}})$. Rows $3_E$ and $2_O$ contain all $\varepsilon^{-1}$ entries, and their $\varepsilon^{-1}$-parts are proportional: row $3_E$ is $\varepsilon^{-1}(x_1, 0, 0, x_1, 0, 0)$ (plus diagonal $1$ at $3_E$), while row $2_O$ is $-\varepsilon^{-1}(x_1, 0, 0, x_1, 0, 0)$ (plus diagonal $1$ at $2_O$ and $-\varepsilon x_3$ at $3_O$). Hence any cycle cover using *both* an $\varepsilon^{-1}$-edge from $3_E$ and an $\varepsilon^{-1}$-edge from $2_O$ cancels identically (the two ways of pairing $\{3_E, 2_O\} \to \{1_E, 1_O\}$ have opposite signs and equal weight!). Meanwhile, the two $\varepsilon^{-1}$-weight $3$-cycles $1_E \to 2_E \to 3_E \to 1_E$ ($+\varepsilon^{-1} x_1 x_2 x_3$) and $1_O \to 3_O \to 2_O \to 1_O$ ($-\varepsilon^{-1} x_1 x_2 x_3$) cancel at order $\varepsilon^{-1}$, leaving their products with the three $O(\varepsilon)$ $2$-cycles ($1_E \leftrightarrow 2_E$ of weight $-\varepsilon x_1 x_2$; $1_O \leftrightarrow 3_O$ of weight $+\varepsilon x_1 x_3$; $2_O \leftrightarrow 3_O$ of weight $+\varepsilon x_2 x_3$) at order $\varepsilon^0$. Direct expansion (mechanically verified in `verify.py`, Suite 1) gives the exact polynomial identity in $\mathbb{Z}[\varepsilon, x_1, x_2, x_3]$:
$$\det\!\big(I_6 + M_{\mathrm{eo}}(\varepsilon) X_{\mathrm{eo}}\big) \;=\; 1 + x_1^2 x_2^2 x_3 + x_1^2 x_2 x_3^2 + x_1 x_2^2 x_3^2 + \varepsilon(x_1 x_3 + x_2 x_3 - x_1 x_2) - \varepsilon^2(x_1^2 x_2 x_3 + x_1 x_2^2 x_3).$$
Similarly, replacing $I_6$ by $Z_{\mathrm{eo}} = \operatorname{diag}(z_1, z_2, z_3, z_1, z_2, z_3)$ gives a homogeneous ($A_0 = 0$) $6 \times 6$ pencil in which all six variable matrices have exact rank $2$, with zero negative powers of $\varepsilon$ and exact $\varepsilon = 0$ limit $F^{\mathrm{hom}}(x_1, x_2, x_3, z_1, z_2, z_3)$ (`verify.py`, Suite 1).

For $n \ge 4$, taking the block-diagonal direct sum of $I_6 + M_{\mathrm{blk}}(\varepsilon) X_{\mathrm{blk}}$ with $n - 3$ blocks $\begin{pmatrix} 1 & x_i \\ -x_i & 1 \end{pmatrix}$ (each with determinant $1 + x_i^2$ and exact $x_i$-rank $2$) places $(f_n)_{n \ge 3} \in \overline{\mathsf{VBP}_{[2]}}$ in size $2n \times 2n$. (For $F^{\mathrm{hom}}_n$, append $n - 6$ blocks $\operatorname{diag}(x_i, x_i)$ of determinant $x_i^2$ and exact $x_i$-rank $2$.) $\square$

---

## 4. Proof of Part 2: Exact Size Collapse & Schur-Complement Reduction

We first observe that for any $n$-variate polynomial with nonzero constant term, arbitrary-size rank-$k$ determinantal representations collapse **without loss of generality** to size $kn \times kn$.

**Lemma 2 (Exact Size Collapse via Weinstein–Aronszajn).**
*Let $\mathbb{F}$ be any field, $n, k \ge 1$, and $g \in \mathbb{F}[x_1, \dots, x_n]$ satisfy $g(0, \dots, 0) = 1$. If there exist $m \ge 1$ and $B_0, B_1, \dots, B_n \in \mathbb{F}^{m \times m}$ with $\operatorname{rank}(B_i) \le k$ ($1 \le i \le n$) such that $g(\mathbf{x}) = \det(B_0 + \sum_{i=1}^n B_i x_i)$, then there exists a matrix $M \in \mathbb{F}^{kn \times kn}$ such that*
$$g(x_1, \dots, x_n) \;=\; \det\!\big(I_{kn} + M \cdot \operatorname{diag}(\underbrace{x_1, \dots, x_1}_{k}, \dots, \underbrace{x_n, \dots, x_n}_{k})\big).$$

*Proof.* Evaluating at $\mathbf{x} = 0$ gives $\det(B_0) = g(0) = 1 \neq 0$, so $B_0 \in \mathrm{GL}_m(\mathbb{F})$. Since $\operatorname{rank}(B_i) \le k$, write $B_i = U_i V_i^T$ with $U_i, V_i \in \mathbb{F}^{m \times k}$ for each $i \in [n]$, and assemble $U = [U_1 \mid \dots \mid U_n] \in \mathbb{F}^{m \times kn}$, $V = [V_1 \mid \dots \mid V_n] \in \mathbb{F}^{m \times kn}$, and $X_k = \operatorname{diag}(x_1 I_k, \dots, x_n I_k)$. Then $\sum_{i=1}^n B_i x_i = U X_k V^T$. By the Weinstein–Aronszajn (Sylvester) determinant identity $\det(I_m + P Q) = \det(I_{kn} + Q P)$ over $\mathbb{F}[\mathbf{x}]$,
$$g(\mathbf{x}) = \det(B_0)\det\!\big(I_m + (B_0^{-1} U X_k) V^T\big) = \det\!\big(I_{kn} + V^T B_0^{-1} U X_k\big).$$
Setting $M := V^T B_0^{-1} U \in \mathbb{F}^{kn \times kn}$ completes the proof. $\square$

*(Remark: Over an infinite field $\mathbb{F}$ such as $\mathbb{C}$ or $\mathbb{R}$, because $\mathsf{VBP}_{[k]}$ is closed under variable shifts $x_i \mapsto x_i + c_i$ and any rank-$<k$ block $x_i$ can be padded to exact rank $k$ via direct sums with $\begin{pmatrix} 1 & x_i \\ 0 & 1 \end{pmatrix}$ of determinant $1$, shifting any nonzero $g \in \mathsf{VBP}_{[k]}$ to a non-vanishing point $\mathbf{c} \in \mathbb{F}^n$ collapses its determinantal size to $kn \times kn$. Hence over $\mathbb{C}$, $\overline{\mathsf{VBP}_{[k]}} = \mathsf{VBP}_{[k]}$ holds if and only if the image of the map $\Psi_{n,k} : \mathbb{C}^{kn \times kn} \to \mathbb{C}[x_1,\dots,x_n]$, $M \mapsto \det(I_{kn} + M X_k)$ — a linear projection of the $kn \times kn$ affine principal minor variety — is Zariski-closed for every $n \ge 1$.)*

Now suppose for contradiction that $f(x_1, x_2, x_3) = \det(B_0 + B_1 x_1 + B_2 x_2 + B_3 x_3)$ for some $m \ge 1$ and $B_i \in \mathbb{F}^{m \times m}$ with $\operatorname{rank}(B_i) \le 2$ ($i=1,2,3$). (For $(f_n)$ or $(F^{\mathrm{hom}}_n)$, first set $x_4 = \dots = x_n = 0$, or $z_1 = z_2 = z_3 = 1$ and $x_7 = \dots = x_n = 1$, to reduce to $f(x_1, x_2, x_3)$.) By Lemma 2, there exists $M \in \mathbb{F}^{6 \times 6}$ such that $\det(I_6 + M \operatorname{diag}(x_1, x_1, x_2, x_2, x_3, x_3)) = f(x_1, x_2, x_3)$. Substituting $x_i \mapsto y_i^{-1}$ and multiplying by $y_1^2 y_2^2 y_3^2$ yields the equivalent reciprocal identity in $\mathbb{F}[y_1, y_2, y_3]$:
$$\det\!\big(M + \operatorname{diag}(y_1, y_1, y_2, y_2, y_3, y_3)\big) \;=\; y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2. \tag{$\star$}$$

Partition $M = (M_{ij})_{1 \le i, j \le 3}$ into $2 \times 2$ blocks. Note that $(\star)$ is invariant under:
- **Block-diagonal conjugation:** $M \mapsto \operatorname{diag}(G_1, G_2, G_3)\, M\, \operatorname{diag}(G_1^{-1}, G_2^{-1}, G_3^{-1})$ for any $G_1, G_2, G_3 \in \mathrm{GL}_2(\mathbb{F})$; and
- **Block permutation:** simultaneous $S_3$-permutation of the three blocks $\{1, 2, 3\}$ and the variables $(y_1, y_2, y_3)$.

**Lemma 3 (Nilpotent Blocks, Schur Matrix $H$, and Rank-3 Rigidity).**
*Any matrix $M \in \mathbb{F}^{6 \times 6}$ satisfying $(\star)$ obeys:*
1. *Each diagonal $2 \times 2$ block $M_{ii}$ is nilpotent ($\operatorname{tr}(M_{ii}) = \det(M_{ii}) = 0$), hence similar in $\mathrm{GL}_2(\mathbb{F})$ to either $0$ or $J := \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.*
2. *For any $2$-block/1-block partition $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix}$ with $A = M_{\{1,2\}} \in \mathbb{F}^{4 \times 4}$, $D = M_{33} \in \mathbb{F}^{2 \times 2}$, and $Y := \operatorname{diag}(y_1, y_1, y_2, y_2)$, we have*
   $$\det(A + Y) = y_1^2 y_2^2,$$
   *and the $2 \times 2$ polynomial matrix*
   $$H(y_1, y_2) \;:=\; y_1^2 y_2^2 D - C \operatorname{adj}(A + Y) B \;\in\; \mathbb{F}[y_1, y_2]^{2 \times 2}$$
   *satisfies the two exact identities*
   $$\operatorname{tr}\!\big(H(y_1, y_2)\big) \;=\; 1 \qquad \text{and} \qquad \det\!\big(H(y_1, y_2)\big) \;=\; y_1^2 y_2^2 (y_1 + y_2). \tag{$\dagger$}$$
3. *Every $4 \times 4$ principal block submatrix $M_{\{1,2\}}, M_{\{1,3\}}, M_{\{2,3\}}$ has **exact rank $3$**.*

*Proof.*
(1) Taking the coefficient of $y_2^2 y_3^2$ in $(\star)$ gives $\det(M_{11} + y_1 I_2) = y_1^2$, so $\operatorname{tr}(M_{11}) = \det(M_{11}) = 0$; similarly for $M_{22}, M_{33}$.
(2) Taking the coefficient of $y_3^2$ in $(\star)$ gives $\det(A + Y) = y_1^2 y_2^2$. Over $\mathbb{F}(y_1, y_2)$, $A + Y$ is invertible with $(A + Y)^{-1} = (y_1^2 y_2^2)^{-1} \operatorname{adj}(A + Y)$. By Schur's determinant identity,
$$\begin{aligned}
y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2
&= \det\!\begin{pmatrix} A + Y & B \\ C & D + y_3 I_2 \end{pmatrix}
= \det(A + Y) \det\!\Big(y_3 I_2 + D - C(A + Y)^{-1} B\Big) \\
&= y_1^2 y_2^2 \det\!\Big(y_3 I_2 + \frac{1}{y_1^2 y_2^2} H(y_1, y_2)\Big) \\
&= y_1^2 y_2^2 y_3^2 + \operatorname{tr}\!\big(H(y_1, y_2)\big)\, y_3 + \frac{1}{y_1^2 y_2^2}\det\!\big(H(y_1, y_2)\big).
\end{aligned}$$
Equating coefficients of $y_3^1$ and $y_3^0$ yields $(\dagger)$.
(3) Evaluating $\operatorname{tr}(H(0, 0)) = 1$ gives $\operatorname{tr}(-C \operatorname{adj}(A) B) = 1 \neq 0$, hence $\operatorname{adj}(A) \neq 0$, so $\operatorname{rank}(A) \ge 3$. Since $\det(A) = 0$ (setting $y_1 = y_2 = 0$ in $\det(A + Y) = y_1^2 y_2^2$), we conclude $\operatorname{rank}(A) = 3$. By $S_3$ symmetry, the same holds for $M_{\{1,3\}}$ and $M_{\{2,3\}}$. $\square$

---

## 5. Proof of Part 2 (Exhaustive Elimination of All Four Jordan Types)

By Lemma 3(1), up to $(\mathrm{GL}_2)^3$-conjugation and $S_3$-permutation of $(y_1, y_2, y_3)$, the triple of diagonal blocks $(M_{11}, M_{22}, M_{33})$ falls into **exactly four cases**:
- **Case 0:** $(0, 0, 0)$;
- **Case 1:** $(0, 0, J)$;
- **Case 2:** $(J, 0, J)$ (putting $A = M_{\{1,2\}}$ of type $(J, 0)$ and $D = M_{33} = J$);
- **Case 3:** $(J, J, J)$.

Throughout, write $B = \begin{pmatrix} B_1 \\ B_2 \end{pmatrix} = \begin{pmatrix} b_0 & b_1 \\ b_2 & b_3 \\ b_4 & b_5 \\ b_6 & b_7 \end{pmatrix}$ and $C = \begin{pmatrix} C_1 & C_2 \end{pmatrix} = \begin{pmatrix} c_0 & c_1 & c_2 & c_3 \\ c_4 & c_5 & c_6 & c_7 \end{pmatrix}$. We use the notation $[y_1^i y_2^j] P$ for the coefficient of $y_1^i y_2^j$ in a polynomial (or polynomial matrix) $P(y_1, y_2)$.

### 5.1 Cases 0 and 1: $(M_{11}, M_{22}) = (0, 0)$

Here $A = \begin{pmatrix} 0 & M_{12} \\ M_{21} & 0 \end{pmatrix}$ has $\operatorname{rank}(A) = \operatorname{rank}(M_{12}) + \operatorname{rank}(M_{21}) = 3$. Thus $\{\operatorname{rank}(M_{12}), \operatorname{rank}(M_{21})\} = \{2, 1\}$. Swapping $y_1 \leftrightarrow y_2$ if needed (preserving $(0, 0, D)$), assume $\operatorname{rank}(M_{12}) = 2$ and $\operatorname{rank}(M_{21}) = 1$. Conjugating block $2$ by $G_2 = M_{12}$ sets $M_{12} = I_2$; then $\det(A + Y) = \det(y_1 y_2 I_2 - M_{21}) = y_1^2 y_2^2$ forces $\operatorname{tr}(M_{21}) = \det(M_{21}) = 0$. Conjugating blocks $1$ and $2$ by the same $G \in \mathrm{GL}_2(\mathbb{F})$ fixes $M_{12} = I_2$ and brings $M_{21}$ to Jordan form $J$. Thus $A = \begin{pmatrix} 0 & I_2 \\ J & 0 \end{pmatrix}$ uniquely.

Direct calculation (`verify.py`, Suite 2) gives
$$\operatorname{adj}(A + Y) \;=\; \begin{pmatrix} y_1 y_2^2 I_2 + y_2 J & -y_1 y_2 I_2 - J \\ -y_1 y_2 J & y_1^2 y_2 I_2 + y_1 J \end{pmatrix}.$$
Hence $H_{\le 3}(y_1, y_2) := -C \operatorname{adj}(A + Y) B$ has **zero** $y_1^2$ and $y_2^2$ coefficients, and expands as:
$$H_{\le 3}(y_1, y_2) = \underbrace{C_1 J B_2}_{H_0} + y_1 \underbrace{(-C_2 J B_2)}_{L_1} + y_2 \underbrace{(-C_1 J B_1)}_{L_2} + y_1 y_2 \underbrace{(C_1 B_2 + C_2 J B_1)}_{W} + y_1^2 y_2 \underbrace{(-C_2 B_2)}_{U} + y_1 y_2^2 \underbrace{(-C_1 B_1)}_{V}.$$
Note that since $J = e_1 e_2^T$, setting $\mathbf{p}_1 := C_1 e_1 = (c_0, c_4)^T$, $\mathbf{p}_2 := C_2 e_1 = (c_2, c_6)^T$, $\mathbf{q}_1^T := e_2^T B_1 = (b_2, b_3)$, $\mathbf{q}_2^T := e_2^T B_2 = (b_6, b_7)$, we have the three rank-$\le 1$ matrices $H_0 = \mathbf{p}_1 \mathbf{q}_2^T$, $L_1 = -\mathbf{p}_2 \mathbf{q}_2^T$, $L_2 = -\mathbf{p}_1 \mathbf{q}_1^T$.

#### Subcase 0: $D = 0$ (works over every field $\mathbb{F}$)
Here $H = H_{\le 3}$ has degree $\le 3$.
1. From $\operatorname{tr}(H) = 1$, we have $\operatorname{tr}(U) = \operatorname{tr}(V) = \operatorname{tr}(L_1) = \operatorname{tr}(L_2) = \operatorname{tr}(W) = 0$ and $\operatorname{tr}(H_0) = 1$.
2. The degree-$6$ part of $\det(H) = y_1^2 y_2^2 (y_1 + y_2)$ vanishes: $\det(y_1 U + y_2 V) \equiv 0$. Since $U, V$ are $2 \times 2$ trace-zero matrices, $\det(U) = \det(V) = 0$ makes both nilpotent; conjugating block $3$ by $\mathrm{GL}_2(\mathbb{F})$ puts $U$ (or $V$) into $\mathbb{F} \cdot J$, and $\det(y_1 U + y_2 V) \equiv 0$ then forces **both** $U = \alpha J$ and $V = \beta J$ for the same $J = e_1 e_2^T$.
3. The degree-$5$ part of $\det(H)$ is exclusively the cross-term between $H_3 = (\alpha y_1^2 y_2 + \beta y_1 y_2^2) J$ and $y_1 y_2 W$, namely $-W_{21}(\alpha y_1^3 y_2^2 + \beta y_1^2 y_2^3)$. Equating to $y_1^3 y_2^2 + y_1^2 y_2^3$ forces $-W_{21} \alpha = -W_{21} \beta = 1$, hence $\alpha = \beta \neq 0$ and $W_{21} \neq 0$.
4. The degree-$4$ part of $\det(H)$ vanishes:
   - $[y_1^3 y_2]\det H = -\alpha (L_1)_{21} = 0 \implies (L_1)_{21} = 0$;
   - $[y_1 y_2^3]\det H = -\alpha (L_2)_{21} = 0 \implies (L_2)_{21} = 0$;
   - $[y_1^2 y_2^2]\det H = \det(W) = 0$.
5. Since $L_1, L_2$ have trace $0$ and $(2, 1)$ entry $0$, the vanishing of $[y_1^2]\det H = \det(L_1)$ and $[y_2^2]\det H = \det(L_2)$ forces their diagonal entries to vanish as well, so $L_1 = \gamma_1 J$ and $L_2 = \gamma_2 J$.
6. Now $[y_1]\det H = -\gamma_1 (H_0)_{21} = 0$, $[y_2]\det H = -\gamma_2 (H_0)_{21} = 0$, and $[y_1^2 y_2]\det H = -\alpha (H_0)_{21} - \gamma_1 W_{21} = 0$ (and similarly $-\alpha (H_0)_{21} - \gamma_2 W_{21} = 0$). If $(H_0)_{21} \neq 0$ then $\gamma_1 = 0$, giving $\alpha (H_0)_{21} = 0$, impossible; hence $(H_0)_{21} = 0$, and since $W_{21} \neq 0$, $\gamma_1 = \gamma_2 = 0$, i.e., $L_1 = L_2 = 0$.
7. Since $\operatorname{tr}(H_0) = \mathbf{q}_2^T \mathbf{p}_1 = 1$, both $\mathbf{p}_1 \neq 0$ and $\mathbf{q}_2 \neq 0$. Thus $L_1 = -\mathbf{p}_2 \mathbf{q}_2^T = 0 \implies \mathbf{p}_2 = 0$ (column $1$ of $C_2$ is zero, so $C_2 = \mathbf{c} e_2^T$), and $L_2 = -\mathbf{p}_1 \mathbf{q}_1^T = 0 \implies \mathbf{q}_1 = 0$ (row $2$ of $B_1$ is zero, so $B_1 = e_1 \mathbf{b}^T$).
8. Consequently:
   - $U = -C_2 B_2 = -\mathbf{c}(e_2^T B_2) = -\mathbf{c} \mathbf{q}_2^T = \alpha e_1 e_2^T$ with $\alpha \neq 0 \implies \mathbf{q}_2^T \propto e_2^T = (0, 1)$;
   - $V = -C_1 B_1 = -(C_1 e_1)\mathbf{b}^T = -\mathbf{p}_1 \mathbf{b}^T = \alpha e_1 e_2^T$ with $\alpha \neq 0 \implies \mathbf{p}_1 \propto e_1 = (1, 0)^T$.
   Then $\operatorname{tr}(H_0) = \mathbf{q}_2^T \mathbf{p}_1 = 0$, contradicting $\operatorname{tr}(H_0) = 1$! $\square$

#### Subcase 1: $D = J$ (uses $\operatorname{char}(\mathbb{F}) \neq 2$)
Write $H_{\le 3} = \begin{pmatrix} p & q \\ r & 1 - p \end{pmatrix}$ (using $\operatorname{tr}(H) = 1$), so $H = \begin{pmatrix} p & q + y_1^2 y_2^2 \\ r & 1 - p \end{pmatrix}$ and
$$\det(H) \;=\; p(1 - p) - q r - y_1^2 y_2^2 r \;=\; y_1^2 y_2^2 (y_1 + y_2). \tag{$\ddagger$}$$
Recall that $p, q, r$ lie in $\operatorname{span}\{1, y_1, y_2, y_1 y_2, y_1^2 y_2, y_1 y_2^2\}$ (no $y_1^2$ or $y_2^2$ terms). Comparing homogeneous parts of $(\ddagger)$ from top degree down (`verify.py`, Suite 2):
1. **Degree 7:** $[y_1^4 y_2^3]\det H = -r_{21} = 0$ and $[y_1^3 y_2^4]\det H = -r_{12} = 0$, so $r_3 = 0$.
2. **Degree 6:** Writing $p_3 = \alpha y_1^2 y_2 + \beta y_1 y_2^2$, since $r_3 = 0$ and $r_{20} = r_{02} = 0$, we get $[y_1^4 y_2^2]\det H = -\alpha^2 = 0$, $[y_1^2 y_2^4]\det H = -\beta^2 = 0$, and $[y_1^3 y_2^3]\det H = -2\alpha\beta - r_{11} = 0$. Hence $\alpha = \beta = r_{11} = 0$, so $p_3 = 0$ and $r_2 = 0$.
3. **Degree 5:** With $r_3 = r_2 = p_3 = 0$, $[y_1^3 y_2^2]\det H = -r_{10} = 1$ and $[y_1^2 y_2^3]\det H = -r_{01} = 1$, so $r = r_0 - y_1 - y_2$.
4. **Degree 4:** $[y_1^3 y_2]\det H = q_{21} = 0$, $[y_1 y_2^3]\det H = q_{12} = 0$, and $[y_1^2 y_2^2]\det H = -p_{11}^2 - r_0 = 0$, so $r_0 = -p_{11}^2$.
5. **Degree 3:** $[y_1^2 y_2]\det H = -2 p_{10} p_{11} + q_{11} = 0$ and $[y_1 y_2^2]\det H = -2 p_{01} p_{11} + q_{11} = 0$, subtracting gives $2 p_{11}(p_{10} - p_{01}) = 0$.
6. Reading the entries of $H_0 = C_1 J B_2$, $L_1 = -C_2 J B_2$, $L_2 = -C_1 J B_1$:
   $$r_{10} = -c_6 b_6 = -1, \quad r_{01} = -c_4 b_2 = -1, \quad r_0 = c_4 b_6, \quad p_{10} = -c_2 b_6, \quad p_{01} = -c_0 b_2,$$
   and $\operatorname{tr}(L_1) = -(c_2 b_6 + c_6 b_7) = 0$. From $c_6 b_6 = 1$ and $c_4 b_2 = 1$, all four scalars $c_4, c_6, b_2, b_6$ are nonzero, so $r_0 = c_4 b_6 \neq 0$, hence $p_{11} \neq 0$. Since $\operatorname{char}(\mathbb{F}) \neq 2$, step 5 forces $p_{10} = p_{01}$.
7. Finally, we have the exact polynomial identity (`verify.py`, Suite 2):
   $$(c_0 b_6 + c_4 b_7) - b_6 c_4\big((-c_2 b_6) - (-c_0 b_2)\big) - b_6 c_4(c_2 b_6 + c_6 b_7) + (b_6 c_6 - 1) c_4 b_7 + (b_2 c_4 - 1) c_0 b_6 \;\equiv\; 0.$$
   Substituting $c_0 b_6 + c_4 b_7 = \operatorname{tr}(H_0) = 1$, $p_{10} - p_{01} = 0$, $c_2 b_6 + c_6 b_7 = 0$, $b_6 c_6 = 1$, and $b_2 c_4 = 1$ yields $1 = 0$, contradiction! $\square$

---

### 5.2 Case 2: $(M_{11}, M_{22}, M_{33}) = (J, 0, J)$ (works over every field $\mathbb{F}$)

Here $A = \begin{pmatrix} J & M_{12} \\ M_{21} & 0 \end{pmatrix}$ has $\operatorname{rank}(A) = 3$ and $\det(A + Y) = y_1^2 y_2^2$. Expanding $\det(A + Y)$ gives
$$\det(A + Y) = y_1^2 y_2^2 - y_1 y_2 \operatorname{tr}(M_{12} M_{21}) + y_2 (M_{12} M_{21})_{21} + \det(M_{12})\det(M_{21}) = y_1^2 y_2^2,$$
so $\operatorname{tr}(M_{12} M_{21}) = (M_{12} M_{21})_{21} = \det(M_{12})\det(M_{21}) = 0$, equivalently $M_{12} M_{21} = \alpha J$ for some $\alpha \in \mathbb{F}$ and $\det(M_{12})\det(M_{21}) = 0$. Since $\operatorname{rank}(A) = 3 \le \min(2 + \operatorname{rank}(M_{12}),\, 2 + \operatorname{rank}(M_{21}))$, both $M_{12}$ and $M_{21}$ have rank $\ge 1$, leaving three exhaustive rank pairs:

- **Subcase 2a ($\operatorname{rank}(M_{12}) = 2, \operatorname{rank}(M_{21}) = 1$):** Conjugating block $2$ by $G_2 = M_{12}$ gives $M_{12} = I_2$ and $M_{21} = \alpha J$ ($\alpha \neq 0$). Direct computation (`verify.py`, Suite 3) shows that the matrix coefficients of $\operatorname{adj}(A + Y)$ satisfy the exact linear dependence
  $$[y_1^0 y_2^0]\operatorname{adj}(A+Y) + \alpha\,[y_1^0 y_2^1]\operatorname{adj}(A+Y) + \alpha^2\,[y_1^0 y_2^2]\operatorname{adj}(A+Y) \;=\; 0.$$
  Applying the linear functional $X \mapsto \operatorname{tr}(-C X B)$ (and noting $y_1^2 y_2^2 D$ has no terms of degree $\le 2$) gives
  $$[y_1^0 y_2^0]\operatorname{tr}(H) + \alpha\,[y_1^0 y_2^1]\operatorname{tr}(H) + \alpha^2\,[y_1^0 y_2^2]\operatorname{tr}(H) \;=\; 1 + 0 + 0 \;=\; 0,$$
  contradicting $1 \neq 0$!

- **Subcase 2b ($\operatorname{rank}(M_{12}) = 1, \operatorname{rank}(M_{21}) = 2$):** Conjugating block $2$ by $G_2 = M_{21}^{-1}$ gives $M_{21} = I_2$ and $M_{12} = \alpha J$ ($\alpha \neq 0$). The **exact same** identity $[y_1^0 y_2^0]\operatorname{adj}(A+Y) + \alpha\,[y_1^0 y_2^1]\operatorname{adj}(A+Y) + \alpha^2\,[y_1^0 y_2^2]\operatorname{adj}(A+Y) = 0$ holds (`verify.py`, Suite 3), yielding $1 = 0$!

- **Subcase 2c ($\operatorname{rank}(M_{12}) = 1, \operatorname{rank}(M_{21}) = 1$):** For $\operatorname{rank}(A) = 3$, the first two rows of $A$ must have rank $2$ (so row $2$ of $M_{12}$ is nonzero) and the first two columns of $A$ must have rank $2$ (so column $1$ of $M_{21}$ is nonzero). Choose $G_2 \in \mathrm{GL}_2(\mathbb{F})$ mapping row $2$ of $M_{12}$ to $(1, 0)$, so $M_{12} G_2^{-1} = \begin{pmatrix} t & 0 \\ 1 & 0 \end{pmatrix}$; then conjugate block $1$ by $\begin{pmatrix} 1 & -t \\ 0 & 1 \end{pmatrix} \in \operatorname{Stab}(J)$ to set $M_{12} = E_{21} = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Since $\operatorname{rank}(M_{21}) = 1$ with nonzero first column $\mathbf{v} = (v_1, v_2)^T$, write $M_{21} = \mathbf{v}(1, s)$. Then $(M_{12} M_{21})_{21} = v_1 = 0$, so $v_2 \neq 0$; conjugating block $2$ by $\operatorname{diag}(1, v_2^{-1})$ fixes $M_{12} = E_{21}$ and sets $M_{21} = \begin{pmatrix} 0 & 0 \\ 1 & s \end{pmatrix}$.

  Direct computation (`verify.py`, Suite 3) gives $[y_1^1 y_2^0]\operatorname{adj}(A+Y) + s\,[y_1^0 y_2^0]\operatorname{adj}(A+Y) = 0$. Applying $X \mapsto \operatorname{tr}(-C X B)$ gives $0 + s \cdot 1 = 0 \implies s = 0$. At $s = 0$, $\operatorname{adj}(A + Y)$ has **zero** $y_1^1 y_2^0$ and **zero** $y_1^2 y_2^0$ matrix coefficients (`verify.py`, Suite 3), so $p, q, r$ all have $p_{20} = r_{20} = r_{10} = 0$. Now apply $(\ddagger)$ with $D = J$:
  - Degree 7: $r_3 = 0$.
  - Degree 6: $p_3 = \alpha y_1^2 y_2 + \beta y_1 y_2^2$ and $r_2 = -(\alpha y_1 + \beta y_2)^2$. Since $r_{20} = 0$, $\alpha = 0$, so $p_3 = \beta y_1 y_2^2$ and $r_2 = -\beta^2 y_2^2$.
  - Degree 5, coefficient of $y_1^3 y_2^2$: in $p(1-p)$, $p_3 = \beta y_1 y_2^2$ multiplies $p_2$ (which has $p_{20} = 0$, only $y_1 y_2$ and $y_2^2$), yielding zero $y_1^3 y_2^2$ term; in $-q r$, $q_3$ multiplies $r_2 = -\beta^2 y_2^2$, yielding zero $y_1^3 y_2^2$ term; in $-y_1^2 y_2^2 r_1$, since $r_{10} = 0$, $r_1$ is a multiple of $y_2$, yielding zero $y_1^3 y_2^2$ term. Thus $[y_1^3 y_2^2]\det H = 0 \neq 1$, contradiction! $\square$

---

### 5.3 Case 3: $(M_{11}, M_{22}, M_{33}) = (J, J, J)$

For any $4 \times 4$ matrix $A = \begin{pmatrix} J & B' \\ C' & J \end{pmatrix}$ with $B' = \begin{pmatrix} b'_{11} & b'_{12} \\ b'_{21} & b'_{22} \end{pmatrix}$, $C' = \begin{pmatrix} c'_{11} & c'_{12} \\ c'_{21} & c'_{22} \end{pmatrix}$, exact expansion (`verify.py`, Suite 4) shows that $\det(A + Y) = y_1^2 y_2^2$ holds if and only if
$$(1)\;\operatorname{tr}(B' C') = 0, \qquad (2)\; b'_{21} c'_{11} + b'_{22} c'_{21} = 0, \qquad (3)\; c'_{21} b'_{11} + c'_{22} b'_{21} = 0, \qquad (4)\; \det(B')\det(C') - b'_{21} c'_{21} = 0. \tag{$\S$}$$
Recall that $\operatorname{Stab}_{\mathrm{GL}_2}(J) = \left\{\begin{pmatrix} \lambda & u \\ 0 & \lambda \end{pmatrix} : \lambda \in \mathbb{F}^\times,\, u \in \mathbb{F}\right\}$. Conjugating $A$ by $\operatorname{diag}(G_1, G_2)$ with $G_i = \begin{pmatrix} \lambda_i & u_i \\ 0 & \lambda_i \end{pmatrix}$ scales $b'_{21} \mapsto (\lambda_1/\lambda_2) b'_{21}$ and $c'_{21} \mapsto (\lambda_2/\lambda_1) c'_{21}$, so the vanishing of $b'_{21}$ and $c'_{21}$ is an invariant of the block pair. We classify $A = M_{\{1,2\}}$ into four exhaustive subcases:

#### Subcase 3.1 ($b'_{21} = 0$ and $c'_{21} = 0$; works over every field $\mathbb{F}$)
Equations (2) and (3) of $(\S)$ vanish identically, while (1) and (4) read
$$b'_{11} c'_{11} + b'_{22} c'_{22} = 0 \qquad \text{and} \qquad (b'_{11} c'_{11})(b'_{22} c'_{22}) = 0.$$
Since $(b'_{11} c'_{11})^2 = (b'_{11} c'_{11})(b'_{11} c'_{11} + b'_{22} c'_{22}) - (b'_{11} c'_{11})(b'_{22} c'_{22}) = 0$, we obtain $b'_{11} c'_{11} = b'_{22} c'_{22} = 0$.
- If $b'_{22} = c'_{22} = 0$, then Rows $2$ and $4$ of $A$ are identically zero, so $\operatorname{rank}(A) \le 2 < 3$, contradicting Lemma 3(3).
- Hence **exactly one** of $b'_{22}, c'_{22}$ is nonzero. Swapping blocks $1 \leftrightarrow 2$ ($y_1 \leftrightarrow y_2$) if needed, assume $b'_{22} \neq 0$ and $c'_{22} = 0$.
- If $b'_{11} = c'_{11} = 0$, then Columns $1$ and $3$ of $A$ are identically zero, so $\operatorname{rank}(A) \le 2 < 3$, again contradicting Lemma 3(3).
- Since $b'_{11} c'_{11} = 0$, this leaves **exactly two** rank-$3$ families, both immediately contradicting $\operatorname{tr}(H) = 1$ over **every** field $\mathbb{F}$ (`verify.py`, Suite 4):
  1. **Family 3.1a ($b'_{11} = 0,\; c'_{11} \neq 0,\; b'_{22} \neq 0,\; c'_{22} = 0$):** At $y_2 = 0$, Row $4$ and Column $3$ of $A + Y$ are both identically zero, so the sole nonzero entry of $\operatorname{adj}(A + Y)|_{y_2 = 0}$ is the $(3, 4)$ cofactor:
     $$\operatorname{adj}(A + Y)\big|_{y_2 = 0} \;=\; -\big(y_1^2 - (b'_{22} c'_{12} + b'_{12} c'_{11}) y_1 + b'_{22} c'_{11}\big)\, E_{34}.$$
     Hence $[y_1^0 y_2^0]\operatorname{adj}(A + Y) - (b'_{22} c'_{11})\,[y_1^2 y_2^0]\operatorname{adj}(A + Y) = 0$ identically. Applying the linear functional $X \mapsto \operatorname{tr}(-C X B)$ (noting $y_1^2 y_2^2 D$ has no $y_2^0$ terms) gives $[y_1^0 y_2^0]\operatorname{tr}(H) - (b'_{22} c'_{11})\,[y_1^2 y_2^0]\operatorname{tr}(H) = 1 - 0 = 0$, contradiction!
  2. **Family 3.1b ($c'_{11} = 0,\; b'_{11} \neq 0,\; b'_{22} \neq 0,\; c'_{22} = 0$):** At $y_1 = 0$, Column $1$ of $A + Y$ is zero and Rows $2, 4$ of its remaining $4 \times 3$ submatrix are proportional ($(0, 0, b'_{22})$ and $(0, 0, y_2)$), so only the $(1, 2)$ and $(1, 4)$ cofactors can be nonzero:
     $$\operatorname{adj}(A + Y)\big|_{y_1 = 0} \;=\; (y_2 - b'_{11} c'_{12})\big(-y_2 E_{12} + b'_{22} E_{14}\big).$$
     This matrix polynomial has degree $\le 2$ in $y_2$ and vanishes identically at $y_2 = \alpha := b'_{11} c'_{12}$, giving $[y_1^0 y_2^0]\operatorname{adj}(A + Y) + \alpha\,[y_1^0 y_2^1]\operatorname{adj}(A + Y) + \alpha^2\,[y_1^0 y_2^2]\operatorname{adj}(A + Y) = 0$. Applying $X \mapsto \operatorname{tr}(-C X B)$ (noting $y_1^2 y_2^2 D$ has no $y_1^0$ terms) yields $1 + 0 + 0 = 0$, contradiction!

#### Subcase 3.2 ($b'_{21} \neq 0$ and $c'_{21} = 0$; uses $\operatorname{char}(\mathbb{F}) \notin \{2, 3\}$)
Using $\operatorname{Stab}(J) \times \operatorname{Stab}(J)$, scale $b'_{21} = 1$ and shear $u_1 = -b'_{11}, u_2 = b'_{22}$ to put $B' = \begin{pmatrix} 0 & b \\ 1 & 0 \end{pmatrix}$. Then $(\S)$ forces $c'_{11} = 0$ (from (2)), $c'_{22} = 0$ (from (3)), and $c'_{12} = 0$ (from (1)), so $C' = 0$ identically! Thus
$$A = \begin{pmatrix} J & \begin{pmatrix} 0 & b \\ 1 & 0 \end{pmatrix} \\ 0 & J \end{pmatrix}, \qquad D = J.$$
In $H(y_1, y_2) = y_1^2 y_2^2 J - C \operatorname{adj}(A + Y) B$, we have $[y_1^0 y_2^0]\operatorname{tr}(H) = b_6 c_0 + b_7 c_4 = 1$, so $(c_0, c_4) \neq (0, 0)$. Using $\operatorname{Stab}(J)$ on block $3$ (acting on $(c_0, c_4)^T$ as $(\lambda c_0 + u c_4, \lambda c_4)^T$), there are exactly two gauges:

- **Edge gauge ($c_4 = 0$):** Then $b_6 c_0 = 1$, so scaling block $3$ sets $c_0 = 1$, hence $b_6 = 1$. The remaining seven monomial equations of $\operatorname{tr}(H) = 1$ solve linearly and uniquely (`verify.py`, Suite 4) for:
  $$b_4 = 0,\quad b_2 = 0,\quad c_1 = -b_7 c_5,\quad b = -b_5 c_5,\quad c_2 = -b_7 c_6,\quad b_0 = -b_3 c_5,\quad c_3 = -b_5 c_6 - b_7 c_7.$$
  Substituting into $\det(H) - y_1^2 y_2^2(y_1 + y_2) = 0$ gives (`verify.py`, Suite 4):
  - $[y_1^4 y_2^3] = c_7 = 0$;
  - $[y_1^2 y_2^4] = -(b_3 c_5)^2 = 0 \implies b_3 c_5 = 0$;
  - $[y_1^2 y_2^3] = 2(b_3 c_5) b_5 c_5 + b_3 c_7 - 1 = -1 = 0$, contradiction!

- **Generic gauge ($c_4 \neq 0$):** Scaling and shearing block $3$ sets $c_4 = 1$ and $c_0 = 0$. The eight monomial equations of $\operatorname{tr}(H) = 1$ solve linearly and uniquely (`verify.py`, Suite 4) for:
  $$b_7 = 1,\quad b_5 = 0,\quad b_3 = 0,\quad c_5 = -b_6 c_1,\quad b = -b_4 c_1,\quad c_6 = -b_6 c_2,\quad b_1 = -b_2 c_1,\quad c_7 = -b_4 c_2 - b_6 c_3.$$
  Substituting into $\det(H) - y_1^2 y_2^2(y_1 + y_2) = 0$ yields eight exact polynomial equations (`verify.py`, Suite 4):
  1. $[y_1^3 y_2^4]:\; b_0 - b_2 b_6 c_1 = 0 \implies b_0 = b_2 b_6 c_1$;
  2. $[y_1^4 y_2^3]:\; -b_6(2 b_4 c_2 + b_6 c_3) = 0$;
  3. $[y_1^2 y_2^4]:\; -b_2(b_2 c_1^2 + 1) = 0$;
  4. $[y_1^3 y_2^3]:\; -b_0 c_3 - 2 b_2 b_4 c_1 c_2 - b_2 b_6 c_1 c_3 + 2 b_4 b_6 c_1 = 0$;
  5. $[y_1^4 y_2^2]:\; -c_2(b_4^2 c_2 - b_6^2) = 0$;
  6. $[y_1^2 y_2^3]:\; 2 b_2 b_4 c_1^2 + b_2 c_3 + b_4 - 1 = 0$;
  7. $[y_1^3 y_2^2]:\; b_0 c_2 + b_2 b_6 c_1 c_2 + 2 b_4^2 c_1 c_2 - b_6^2 c_1 - 1 = 0$;
  8. $[y_1^2 y_2^2]:\; -b_0 c_1 - b_2 b_6 c_1^2 - b_2 c_2 - b_4^2 c_1^2 - b_4 c_3 - b_6 = 0$.

  Now analyze the three tiny branches:
  - *If $b_6 = 0$:* (1) gives $b_0 = 0$; (5) gives $-(b_4 c_2)^2 = 0 \implies b_4 c_2 = 0$; then (7) reduces to $0 + 0 + 2(b_4 c_2) b_4 c_1 - 0 - 1 = -1 = 0$, contradiction.
  - *If $b_6 \neq 0$ and $b_4 = 0$:* (5) gives $b_6^2 c_2 = 0 \implies c_2 = 0$; (2) gives $b_6^2 c_3 = 0 \implies c_3 = 0$; then (6) reduces to $-1 = 0$, contradiction.
  - *If $b_6 \neq 0$ and $b_4 \neq 0$:* From (1) into (7), $2 b_2 b_6 c_1 c_2 + 2 b_4^2 c_1 c_2 - b_6^2 c_1 = 1$, so $c_1 \neq 0$. From (2), $b_6 c_3 = -2 b_4 c_2$. Substituting (1) and $b_6 c_3 = -2 b_4 c_2$ into (4) gives
    $$2 b_2 c_1(-b_6 c_3 - b_4 c_2) + 2 b_4 b_6 c_1 = 2 b_4 c_1(b_2 c_2 + b_6) = 0.$$
    Since $\operatorname{char}(\mathbb{F}) \neq 2$ and $b_4, c_1 \neq 0$, we get $b_2 c_2 = -b_6 \neq 0$, hence $b_2 \neq 0$ and $c_2 \neq 0$.
    Therefore:
    - (3) gives $b_2 c_1^2 = -1$;
    - (5) gives $b_4^2 c_2 = b_6^2$;
    - $b_2 c_3 = b_2(-2 b_4 c_2 / b_6) = -2 b_4(b_2 c_2)/b_6 = 2 b_4$, so (6) gives $2(-1)b_4 + 2 b_4 + b_4 - 1 = b_4 - 1 = 0 \implies b_4 = 1$;
    - hence $c_2 = b_6^2$, $b_2 = -b_6 / c_2 = -b_6^{-1}$, and $c_3 = -2 b_4 c_2 / b_6 = -2 b_6$;
    - plugging into (7) gives $2(-b_6) b_6 c_1 + 2 b_6^2 c_1 - b_6^2 c_1 - 1 = -b_6^2 c_1 - 1 = 0 \implies c_1 = -b_6^{-2}$;
    - plugging $b_2 = -b_6^{-1}$ and $c_1 = -b_6^{-2}$ into $b_2 c_1^2 = -1$ gives $-b_6^{-5} = -1 \implies b_6^5 = 1$, and $b_0 = b_2 b_6 c_1 = b_6^{-2}$;
    - finally, plugging all values into (8) (using $b_6^{-4} = b_6$) yields
      $$-2(b_2 c_1^2) b_6 - (b_2 c_2) - c_1^2 - c_3 - b_6 = 2 b_6 + b_6 - b_6 + 2 b_6 - b_6 = 3 b_6 = 0.$$
    Since $b_6 \neq 0$ and $\operatorname{char}(\mathbb{F}) \neq 3$, this is a contradiction!

  *(Sharpness over $\mathbb{F}_3$: Setting $b_6 = 1$ in the above formulas produces the exact integer matrix*
  $$M_{\mathbb{F}_3} = \begin{pmatrix} 0 & 1 & 0 & 1 & 1 & -1 \\ 0 & 0 & 1 & 0 & -1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 \\ 0 & -1 & 1 & -2 & 0 & 1 \\ 1 & 1 & -1 & 1 & 0 & 0 \end{pmatrix},$$
  *whose exact determinant over $\mathbb{Z}[y_1, y_2, y_3]$ is $3 + y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2$, verified in `verify.py`, Suite 4!)*

#### Subcase 3.3 ($b'_{21} = 0$ and $c'_{21} \neq 0$)
Swapping blocks $1 \leftrightarrow 2$ ($y_1 \leftrightarrow y_2$) reduces identically to Subcase 3.2.

#### Subcase 3.4 ($b'_{21} \neq 0$ and $c'_{21} \neq 0$; uses $\operatorname{char}(\mathbb{F}) \neq 2$)
Because Subcases 3.1–3.3 are eliminated, by $S_3$ symmetry **all three** $4 \times 4$ block pairs $M_{\{1,2\}}, M_{\{1,3\}}, M_{\{2,3\}}$ must belong to Type 3.4 — i.e., $(M_{ij})_{21} \neq 0$ for every ordered pair $i \neq j \in \{1, 2, 3\}$.

First, solve $(\S)$ for any Type 3.4 pair $(B', C')$ with $B' = \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}$, $C' = \begin{pmatrix} w & x \\ y & z \end{pmatrix}$, $\gamma \neq 0$, $y \neq 0$:
- From (2) and (3): $w = -(\delta/\gamma) y$ and $z = -(\alpha/\gamma) y$.
- From (1): $x = (y/\gamma^2)(2\alpha\delta - \beta\gamma)$.
- Then $\det(C') = wz - xy = -(y^2/\gamma^2)(\alpha\delta - \beta\gamma) = -(y^2/\gamma^2)\det(B')$, so (4) becomes $-(y^2/\gamma^2)(\det B')^2 = \gamma y$, i.e.,
  $$\det(B') \neq 0 \qquad \text{and} \qquad y \;=\; -\frac{\gamma^3}{(\det B')^2}.$$

Now put all three pairs into exact canonical coordinates using $\operatorname{Stab}(J)^3$:
1. **Pair $(1, 2)$:** Scale $b'_{21} = 1$ and shear $b'_{11} = b'_{22} = 0$ so $M_{12} = \begin{pmatrix} 0 & b \\ 1 & 0 \end{pmatrix}$ ($b \neq 0$), $M_{21} = \begin{pmatrix} 0 & b^{-1} \\ -b^{-2} & 0 \end{pmatrix}$. Conjugating block $2$ by $b I_2 \in \operatorname{Stab}(J)$ and setting $s := b^{-1} \neq 0$ gives
   $$M_{12} = \begin{pmatrix} 0 & 1 \\ s & 0 \end{pmatrix}, \qquad M_{21} = \begin{pmatrix} 0 & 1 \\ -s & 0 \end{pmatrix}.$$
2. **Pair $(1, 3)$:** Using $\operatorname{Stab}(J)$ on block $3$, scale $(M_{13})_{21} = 1$ and shear $(M_{13})_{22} = 0$, so $M_{13} = \begin{pmatrix} a_1 & q_1^{-1} \\ 1 & 0 \end{pmatrix}$ for $a_1 \in \mathbb{F}, q_1 \in \mathbb{F}^\times$ (here $\det M_{13} = -q_1^{-1}$). By the Type 3.4 formula, $M_{31} = \begin{pmatrix} 0 & q_1 \\ -q_1^2 & a_1 q_1^2 \end{pmatrix}$.
3. **Pair $(2, 3)$:** Since $g_2 := (M_{23})_{21} \neq 0$ and $\det(M_{23}) \neq 0$, write $(M_{23})_{11} = g_2 A_2$, $(M_{23})_{22} = g_2 E_2$, and $\det(M_{23}) = g_2 q_2^{-1}$ ($q_2 \in \mathbb{F}^\times$). Then $(M_{23})_{12} = g_2 A_2 E_2 - q_2^{-1}$ and the Type 3.4 formula yields
   $$M_{23} = \begin{pmatrix} g_2 A_2 & g_2 A_2 E_2 - q_2^{-1} \\ g_2 & g_2 E_2 \end{pmatrix}, \qquad M_{32} = \begin{pmatrix} g_2 E_2 q_2^2 & -(g_2 A_2 E_2 + q_2^{-1}) q_2^2 \\ -g_2 q_2^2 & g_2 A_2 q_2^2 \end{pmatrix}.$$

Every step above is an exact bijection with $s, q_1, q_2, g_2 \in \mathbb{F}^\times$ (`verify.py`, Suite 5 verifies $\det(M_{\{i,j\}} + Y_{ij}) = y_i^2 y_j^2$ identically for all three pairs).

Now compute $q_1 q_2 \big(\operatorname{tr}(H(y_1, y_2)) - 1\big) = 0$ (`verify.py`, Suite 5): its $(2,0), (0,2), (2,1), (1,2)$ coefficients vanish identically, leaving **exactly four** polynomial equations:
- $[y_1^0 y_2^1]:\; q_1 s (q_1 + q_2)\big(A_2 E_2 g_2 q_2(q_1 - q_2) - (q_1 + q_2)\big) = 0$;
- $[y_1^1 y_2^0]:\; -g_2 q_2 s (q_1 + q_2)\big(E_2 a_1 q_1(q_1 - q_2) + (q_1 + q_2)\big) = 0$;
- $[y_1^0 y_2^0]:\; s^2\Big(A_2 g_2 q_2 \cdot a_1 q_1 \cdot E_2(q_1^2 - q_2^2) + (A_2 g_2 q_2 - a_1 q_1)(q_1 + q_2)^2\Big) - q_1 q_2 = 0$;
- $[y_1^1 y_2^1]:\; s\Big(A_2 g_2 q_2 \cdot a_1 q_1 \cdot E_2(q_1^2 + q_2^2) + (A_2 g_2 q_2 - a_1 q_1)(q_1^2 - q_2^2)\Big) - E_2 g_2 q_1 q_2(q_1^2 - q_2^2) = 0$.

Split into two exhaustive branches:
- **Branch A ($q_1 + q_2 = 0$, i.e., $q_2 = -q_1$):** In $[y_1^0 y_2^0]$, both $(q_1^2 - q_2^2)$ and $(q_1 + q_2)^2$ vanish, leaving $-q_1 q_2 = q_1^2 = 0$, contradicting $q_1 \neq 0$!
- **Branch B ($q_1 + q_2 \neq 0$):** Since $s, q_1, q_2, g_2, q_1 + q_2$ are all nonzero, $[y_1^0 y_2^1]$ and $[y_1^1 y_2^0]$ force $q_1 - q_2 \neq 0$, $E_2 \neq 0$, and
  $$A_2 g_2 q_2 \;=\; -a_1 q_1 \;=\; \frac{q_1 + q_2}{E_2(q_1 - q_2)} \;=:\; X \neq 0.$$
  Substituting $A_2 g_2 q_2 = X$, $a_1 q_1 = -X$, and $E_2(q_1 - q_2) = (q_1 + q_2)/X$ into $[y_1^0 y_2^0]$ gives
  $$s^2\Big(-X(q_1 + q_2)^2 + 2 X(q_1 + q_2)^2\Big) = q_1 q_2 \;\implies\; X \;=\; \frac{q_1 q_2}{s^2 (q_1 + q_2)^2}.$$
  Substituting the same expressions into $[y_1^1 y_2^1]$ gives
  $$s X \frac{q_1 + q_2}{q_1 - q_2}\big(q_1^2 - 4 q_1 q_2 + q_2^2\big) - \frac{g_2 q_1 q_2 (q_1 + q_2)^2}{X} \;=\; 0.$$
  Since $g_2, q_1, q_2, q_1 + q_2 \neq 0$, this forces $K := q_1^2 - 4 q_1 q_2 + q_2^2 \neq 0$ and uniquely determines all four variables $(a_1, E_2, g_2, A_2)$ as rational functions of $(s, q_1, q_2)$:
  $$a_1 = -\frac{q_2}{s^2(q_1+q_2)^2}, \quad E_2 = \frac{s^2(q_1+q_2)^3}{q_1 q_2(q_1 - q_2)}, \quad g_2 = \frac{q_1 q_2 K}{s^3(q_1 - q_2)(q_1+q_2)^5}, \quad A_2 = \frac{s(q_1 - q_2)(q_1+q_2)^3}{q_2 K}.$$
  Now substitute into $\det(H(y_1, y_2)) = y_1^2 y_2^2(y_1 + y_2)$. Direct cleared-denominator evaluation (`verify.py`, Suite 5) gives:
  $$[y_1^3 y_2^3]\det(H) \;=\; \frac{2 q_1 q_2 (q_1^2 - 3 q_1 q_2 + q_2^2)}{s^3 (q_1 - q_2)(q_1 + q_2)^3} \;=\; 0,$$
  $$[y_1^2 y_2^2]\det(H) \;=\; -\frac{q_1^4 - 5 q_1^3 q_2 + 3 q_1^2 q_2^2 - 5 q_1 q_2^3 + q_2^4}{s^2 (q_1 - q_2)^2 (q_1 + q_2)^2} \;=\; 0.$$
  Since $\operatorname{char}(\mathbb{F}) \neq 2$ and $q_1, q_2 \neq 0$, both numerators vanish:
  $$P_2 := q_1^2 - 3 q_1 q_2 + q_2^2 = 0 \qquad \text{and} \qquad P_4 := q_1^4 - 5 q_1^3 q_2 + 3 q_1^2 q_2^2 - 5 q_1 q_2^3 + q_2^4 = 0.$$
  By the exact polynomial identity
  $$P_4 - P_2 \cdot (q_1^2 - 2 q_1 q_2 + q_2^2) \;=\; -5 q_1^2 q_2^2,$$
  we obtain $-5 q_1^2 q_2^2 = 0$. If $\operatorname{char}(\mathbb{F}) \neq 5$, this immediately contradicts $q_1, q_2 \neq 0$. If $\operatorname{char}(\mathbb{F}) = 5$, then $P_2 = (q_1 + q_2)^2 - 5 q_1 q_2 = (q_1 + q_2)^2 = 0 \implies q_1 + q_2 = 0$, contradicting Branch B!

Every case is exhausted. Hence no matrix $M \in \mathbb{F}^{6 \times 6}$ satisfies $(\star)$ over any field $\mathbb{F}$ of characteristic $\notin \{2, 3\}$. This completes the proof of Theorem 1. $\blacksquare$

---

## 6. Mechanical Verification

Run the pure-stdlib, exact-integer verification script (zero floating point, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, self-audited via Python `ast`):

```bash
.venv/bin/python -B -W error -u targets/burgisser-2004-bvp-vs-vp/verify.py
```

All 7 suites (`Suite 0` Self-AST Purity Audit through `Suite 6` Companion Char-2 Theorems) pass with exit code `0` and output `ALL SUITES PASSED (PASS).`.
