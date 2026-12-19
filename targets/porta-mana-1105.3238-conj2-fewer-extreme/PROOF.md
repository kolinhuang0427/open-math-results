# Disproof of Porta Mana's Conjecture 2 (`arXiv:1105.3238v1`, `\label{conj:ep}`)

## Theorem

There exists a 3-dimensional compact convex polytope $\mathcal{C}$ with **14** extreme points and a simplicial refinement $(\mathcal{T}, \mathcal{O}_{\mathcal{T}}, f, g)$ of $(\mathcal{C}, \mathcal{O}_{\mathcal{C}})$ in which $\mathcal{T} = \Delta_{11}$ is an 11-simplex with **12** extreme points ($12 < 14$). Consequently, Conjecture 2 (`\label{conj:ep}`) of Porta Mana (`arXiv:1105.3238v1`, 2011) is **false**, and Question 1 has answer **yes**.

Moreover, every extreme point of $\mathcal{C}$ maps back to the midpoint of two vertices of $\Delta_{11}$, and every extreme point of $\mathcal{O}_{\mathcal{C}}$ is the image of an extreme point (a $\{0,1\}$-vector) of $\mathcal{O}_{\Delta_{11}}$; the domains $D_f \subseteq \Delta_{11}$ and $D_g \subseteq \mathcal{O}_{\Delta_{11}}$ are nonempty compact convex polytopes, and $D_g$ is closed under complementation $\omega \mapsto \mathbf{1} - \omega$.

---

## 1. The Statistical Model $(\mathrm{RD}, \mathcal{O}_{\mathrm{RD}})$

Let $\mathrm{RD} \subset \mathbb{R}^3$ be the **rhombic dodecahedron**, defined equivalently as the H-polytope
$$\mathrm{RD} := \bigl\{(x, y, z) \in \mathbb{R}^3 : |x|+|y| \le 2,\;\; |x|+|z| \le 2,\;\; |y|+|z| \le 2\bigr\}$$
and as the convex hull $\operatorname{conv}(V)$ of the 14 points
$$V := \bigl\{(\pm 1, \pm 1, \pm 1)\bigr\} \;\cup\; \bigl\{(\pm 2, 0, 0),\; (0, \pm 2, 0),\; (0, 0, \pm 2)\bigr\}.$$

### Lemma 1 (Exact extreme points of $\mathrm{RD}$)
$\mathrm{RD} = \operatorname{conv}(V)$, and $\operatorname{ext}(\mathrm{RD}) = V$, so $|\operatorname{ext}(\mathrm{RD})| = 14$ and $\dim(\mathrm{RD}) = 3$.

*Proof.* Every $v \in V$ satisfies the 6 inequalities, so $\operatorname{conv}(V) \subseteq \mathrm{RD}$. Conversely, let $p = (x,y,z) \in \mathrm{RD}$; by sign and coordinate symmetry assume $x \ge y \ge z \ge 0$, so $x + y \le 2$.
- If $x \le 1$, then $p \in [0,1]^3 \subseteq \operatorname{conv}\{(\pm 1,\pm 1,\pm 1)\} \subseteq \operatorname{conv}(V)$.
- If $x > 1$, then $z \le y \le 2 - x < 1$. Note that $(1,1,0) = \frac{1}{2}(1,1,1) + \frac{1}{2}(1,1,-1)$, $(0,0,0) = \frac{1}{2}(2,0,0) + \frac{1}{2}(-2,0,0)$, and $(1,0,0) = \frac{1}{2}(2,0,0) + \frac{1}{2}(0,0,0)$ all lie in $\operatorname{conv}(V)$. Set
  $$\lambda_1 = x - 1 > 0, \quad \lambda_2 = y - z \ge 0, \quad \lambda_3 = z \ge 0, \quad \lambda_4 = 2 - x - y \ge 0.$$
  Then $\lambda_1 + \lambda_2 + \lambda_3 + \lambda_4 = 1$, and
  $$\lambda_1(2,0,0) + \lambda_2(1,1,0) + \lambda_3(1,1,1) + \lambda_4(1,0,0) = (2x - 2 + y + 2 - x - y,\; y,\; z) = (x, y, z) \in \operatorname{conv}(V).$$

Hence $\mathrm{RD} = \operatorname{conv}(V)$. Every $v \in V$ is strictly extreme because each uniquely maximizes a linear functional on $\mathrm{RD}$:
- For $s_1, s_2, s_3 \in \{\pm 1\}$, on $\mathrm{RD}$ we have
  $$s_1 x + s_2 y + s_3 z \le |x| + |y| + |z| = \tfrac{1}{2}\bigl((|x|+|y|) + (|x|+|z|) + (|y|+|z|)\bigr) \le 3,$$
  with equality iff $|x|=|y|=|z|=1$ and $(x,y,z) = (s_1, s_2, s_3)$.
- For $s \in \{\pm 1\}$, on $\mathrm{RD}$ we have $s x \le |x| \le 2$; if $s x = 2$, then $|x|+|y| \le 2$ and $|x|+|z| \le 2$ force $y = z = 0$, so $(x,y,z) = (2s, 0, 0)$. Symmetrically for $\pm y$ and $\pm z$.

Clearly $\mathrm{RD}$ contains $(0,0,0)$ and $(\pm 2, 0, 0), (0, \pm 2, 0), (0, 0, \pm 2)$, so $\dim(\mathrm{RD}) = 3$. $\square$

### Lemma 2 (Exact extreme points of $\mathcal{O}_{\mathrm{RD}}$)
Identify each affine form $w(x,y,z) = ax + by + cz + d$ on $\mathrm{RD}$ with $(a,b,c,d) \in \mathbb{R}^4$. Define the 6 affine forms
$$\begin{aligned}
\iota_1(x,y,z) &= \tfrac{2+x+y}{4}, & \iota_2(x,y,z) &= \tfrac{2+x-y}{4}, \\
\iota_3(x,y,z) &= \tfrac{2+x+z}{4}, & \iota_4(x,y,z) &= \tfrac{2+x-z}{4}, \\
\iota_5(x,y,z) &= \tfrac{2+y+z}{4}, & \iota_6(x,y,z) &= \tfrac{2+y-z}{4}.
\end{aligned}$$
Then $\mathcal{O}_{\mathrm{RD}} = \operatorname{conv}\bigl(\{\mathbf{0}, \mathbf{1}\} \cup \{\iota_j, \mathbf{1} - \iota_j : 1 \le j \le 6\}\bigr)$ (14 extreme points).

*Proof.* Each generator lies in $\mathcal{O}_{\mathrm{RD}}$ directly from $|x|+|y|, |x|+|z|, |y|+|z| \le 2$. Conversely, let $w(x,y,z) = ax + by + cz + d \in \mathcal{O}_{\mathrm{RD}}$, so $0 \le w(v) \le 1$ for all $v \in V$.
- Evaluating at $(\pm 1, \pm 1, \pm 1)$ yields $|a| + |b| + |c| \le \min(d, 1-d)$.
- Evaluating at $(\pm 2, 0, 0), (0, \pm 2, 0), (0, 0, \pm 2)$ yields $2\max(|a|, |b|, |c|) \le \min(d, 1-d)$.
- In particular $0 \le d \le 1$. Writing $u = (a,b,c)$ and $K := \{(a,b,c) \in \mathbb{R}^3 : |a|+|b|+|c| \le \frac{1}{2},\; \max(|a|,|b|,|c|) \le \frac{1}{4}\}$, we have $u \in 2\min(d, 1-d) K$:
  - If $d = 0$, $u = 0$, so $w = \mathbf{0}$. If $d = 1$, $u = 0$, so $w = \mathbf{1}$.
  - If $0 < d \le \frac{1}{2}$, then $w = (1 - 2d)\mathbf{0} + 2d\bigl(\frac{u}{2d}, \frac{1}{2}\bigr)$ with $\frac{u}{2d} \in K$.
  - If $\frac{1}{2} < d < 1$, then $w = (2d - 1)\mathbf{1} + (2 - 2d)\bigl(\frac{u}{2-2d}, \frac{1}{2}\bigr)$ with $\frac{u}{2-2d} \in K$.

It remains to show $K = \operatorname{conv}(S)$, where $S := \{(\pm\frac{1}{4},\pm\frac{1}{4},0), (\pm\frac{1}{4},0,\pm\frac{1}{4}), (0,\pm\frac{1}{4},\pm\frac{1}{4})\}$ (whose pairs $(s, \frac{1}{2})$ are precisely $\{\iota_j, \mathbf{1}-\iota_j : 1 \le j \le 6\}$). Note $(0,0,0) = \frac{1}{2}(\frac{1}{4},\frac{1}{4},0) + \frac{1}{2}(-\frac{1}{4},-\frac{1}{4},0) \in \operatorname{conv}(S)$. Given any $(a,b,c) \in K$, by sign and coordinate symmetry assume $a \ge b \ge c \ge 0$, so $a \le \frac{1}{4}$ and $a + b + c \le \frac{1}{2}$.
- **Case 1 ($b + c \le a$):**
  $$(a,b,c) = 4b\bigl(\tfrac{1}{4},\tfrac{1}{4},0\bigr) + 4c\bigl(\tfrac{1}{4},0,\tfrac{1}{4}\bigr) + 2(a-b-c)\bigl(\tfrac{1}{4},\tfrac{1}{4},0\bigr) + 2(a-b-c)\bigl(\tfrac{1}{4},-\tfrac{1}{4},0\bigr) + (1-4a)(0,0,0).$$
  All 5 weights are nonnegative (since $b, c \ge 0$, $a-b-c \ge 0$, $a \le \frac{1}{4}$) and sum to $4b + 4c + 4(a-b-c) + 1 - 4a = 1$.
- **Case 2 ($b + c > a$):**
  $$(a,b,c) = 2(a+b-c)\bigl(\tfrac{1}{4},\tfrac{1}{4},0\bigr) + 2(a-b+c)\bigl(\tfrac{1}{4},0,\tfrac{1}{4}\bigr) + 2(b+c-a)\bigl(0,\tfrac{1}{4},\tfrac{1}{4}\bigr) + \bigl(1 - 2(a+b+c)\bigr)(0,0,0).$$
  All 4 weights are nonnegative (since $a \ge b \ge c \ge 0$, $b+c > a$, $a+b+c \le \frac{1}{2}$) and sum to $2(a+b+c) + 1 - 2(a+b+c) = 1$.

Thus $K \subseteq \operatorname{conv}(S)$ (and clearly $S \subseteq K$), completing the proof. $\square$

---

## 2. Explicit 12-Vertex Simplicial Refinement $(\Delta_{11}, \mathcal{O}_{\Delta_{11}}, f, g)$

Let $\mathcal{T} := \Delta_{11} = \operatorname{conv}\{e_1,\dots,e_{12}\}$ be the 11-simplex (so $|\operatorname{ext}(\mathcal{T})| = 12 < 14 = |\operatorname{ext}(\mathrm{RD})|$), with dual basis $d_1,\dots,d_{12}$ ($d_t \cdot e_s = \delta_{ts}$), so
$$\mathcal{O}_{\Delta_{11}} = \left\{\sum_{t=1}^{12} \omega_t d_t : \omega = (\omega_1,\dots,\omega_{12}) \in [0,1]^{12}\right\} \cong [0,1]^{12}.$$
Define the binary matrix $A \in \{0,1\}^{12 \times 6}$ with rows $a_1,\dots,a_{12} \in \{0,1\}^6$ and columns $c_1,\dots,c_6 \in \{0,1\}^{12}$:
$$A := \begin{pmatrix}
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 1 & 1 \\
0 & 0 & 0 & 1 & 0 & 1 \\
0 & 0 & 1 & 0 & 1 & 0 \\
0 & 1 & 0 & 0 & 0 & 0 \\
0 & 1 & 1 & 1 & 0 & 0 \\
1 & 0 & 0 & 0 & 1 & 1 \\
1 & 0 & 1 & 1 & 1 & 1 \\
1 & 1 & 0 & 1 & 0 & 1 \\
1 & 1 & 1 & 0 & 1 & 0 \\
1 & 1 & 1 & 1 & 0 & 0 \\
1 & 1 & 1 & 1 & 1 & 1
\end{pmatrix}.$$
(Remark: $A$ is closed under bitwise complementation: $a_{13-t} = \mathbf{1}_6 - a_t$ for all $1 \le t \le 12$.)

### Step 1: The injective affine embedding $\iota \colon \mathrm{RD} \hookrightarrow [0,1]^6$ and the map $f$
Define $\iota \colon \mathbb{R}^3 \to \mathbb{R}^6$ by $\iota(x,y,z) := (\iota_1(x,y,z), \dots, \iota_6(x,y,z))$. It is affine and **injective**, with explicit left inverse
$$\pi(u_1,\dots,u_6) := \bigl(2(u_1 + u_2 - 1),\; 2(u_1 - u_2),\; 2(u_3 - u_4)\bigr),$$
since $u_1 + u_2 - 1 = \frac{x}{2}$, $u_1 - u_2 = \frac{y}{2}$, $u_3 - u_4 = \frac{z}{2}$.

Define the linear map $\Phi \colon \mathbb{R}^{12} \to \mathbb{R}^6$ by $\Phi(p) := p^\top A$ (i.e., $\Phi(p)_j = \sum_{t=1}^{12} p_t A_{t,j}$). Set
$$D_f := \bigl\{p \in \Delta_{11} : \Phi(p) \in \iota(\mathrm{RD})\bigr\}, \qquad f(p) := \pi(\Phi(p)) \quad (p \in D_f).$$
Notice that $D_f$ is a compact convex subset of $\Delta_{11}$ (preimage of the compact convex set $\iota(\mathrm{RD})$ under the affine map $\Phi$, intersected with $\Delta_{11}$), and for every $p \in D_f$ we have $\iota(f(p)) = \Phi(p)$ (because $\pi \circ \iota = \mathrm{id}_{\mathbb{R}^3}$ and $\Phi(p) \in \iota(\mathrm{RD})$).

- **Surjectivity of $f$:** For every vertex $v \in V = \operatorname{ext}(\mathrm{RD})$, the midpoint $p^{(v)} = \frac{1}{2}(e_r + e_s) \in \Delta_{11}$ given in the table below satisfies $\Phi(p^{(v)}) = \frac{1}{2}(a_r + a_s) = \iota(v)$:

| Vertex $v \in V$ | $(r, s)$ | $\frac{1}{2}(a_r + a_s) = \iota(v)$ |
|---|---|---|
| $(-1, -1, -1)$ | $(3, 5)$ | $(0, \frac{1}{2}, 0, \frac{1}{2}, 0, \frac{1}{2})$ |
| $(-1, -1, +1)$ | $(4, 5)$ | $(0, \frac{1}{2}, \frac{1}{2}, 0, \frac{1}{2}, 0)$ |
| $(-1, +1, -1)$ | $(3, 7)$ | $(\frac{1}{2}, 0, 0, \frac{1}{2}, \frac{1}{2}, 1)$ |
| $(-1, +1, +1)$ | $(4, 7)$ | $(\frac{1}{2}, 0, \frac{1}{2}, 0, 1, \frac{1}{2})$ |
| $(+1, -1, -1)$ | $(6, 9)$ | $(\frac{1}{2}, 1, \frac{1}{2}, 1, 0, \frac{1}{2})$ |
| $(+1, -1, +1)$ | $(6, 10)$ | $(\frac{1}{2}, 1, 1, \frac{1}{2}, \frac{1}{2}, 0)$ |
| $(+1, +1, -1)$ | $(8, 9)$ | $(1, \frac{1}{2}, \frac{1}{2}, 1, \frac{1}{2}, 1)$ |
| $(+1, +1, +1)$ | $(8, 10)$ | $(1, \frac{1}{2}, 1, \frac{1}{2}, 1, \frac{1}{2})$ |
| $(+2, 0, 0)$ | $(11, 12)$ | $(1, 1, 1, 1, \frac{1}{2}, \frac{1}{2})$ |
| $(-2, 0, 0)$ | $(1, 2)$ | $(0, 0, 0, 0, \frac{1}{2}, \frac{1}{2})$ |
| $(0, +2, 0)$ | $(7, 8)$ | $(1, 0, \frac{1}{2}, \frac{1}{2}, 1, 1)$ |
| $(0, -2, 0)$ | $(5, 6)$ | $(0, 1, \frac{1}{2}, \frac{1}{2}, 0, 0)$ |
| $(0, 0, +2)$ | $(4, 10)$ | $(\frac{1}{2}, \frac{1}{2}, 1, 0, 1, 0)$ |
| $(0, 0, -2)$ | $(3, 9)$ | $(\frac{1}{2}, \frac{1}{2}, 0, 1, 0, 1)$ |

*(All 14 identities are verified with exact integers $a_r + a_s = 2\iota(v)$ in `verify.py`.)*

Thus $p^{(v)} \in D_f$ and $f(p^{(v)}) = v$ for all $v \in V$. Since $D_f$ is convex and $f$ is affine, $f(D_f) \supseteq \operatorname{conv}(V) = \mathrm{RD}$, so $f(D_f) = \mathrm{RD}$. Hence $f \colon \Delta_{11} \hookrightarrow \mathrm{RD}$ is **partial, onto, and affine** (Condition II).

### Step 2: The map $g \colon \mathcal{O}_{\Delta_{11}} \hookrightarrow \mathcal{O}_{\mathrm{RD}}$
Let $L := \operatorname{span}_{\mathbb{R}}\{\mathbf{1}_{12}, c_1, c_2, c_3, c_4, c_5, c_6\} \subseteq \mathbb{R}^{12}$, and set
$$D_g := [0,1]^{12} \cap L \subseteq \mathcal{O}_{\Delta_{11}}.$$
Clearly $D_g$ is a nonempty compact convex polytope (closed under $\omega \mapsto \mathbf{1}_{12} - \omega$).

- **Basis and uniqueness of $g$:** Notice that column $c_6$ satisfies the exact relation $c_3 + c_6 = c_4 + c_5$ (matching the exact affine identity $\iota_3 + \iota_6 = \frac{4+x+y}{4} = \iota_4 + \iota_5$ on $\mathrm{RD}$), so $L = \operatorname{span}_{\mathbb{R}}\{\mathbf{1}_{12}, c_1, c_2, c_3, c_4, c_5\}$. The $12 \times 6$ matrix $M := [\mathbf{1}_{12}, c_1, c_2, c_3, c_4, c_5]$ has rank $6$ over $\mathbb{R}$ (an explicit $6 \times 6$ minor has nonzero exact integer determinant, verified in `verify.py`). Thus every $\omega \in D_g$ has a **unique** representation
  $$\omega = \beta_0 \mathbf{1}_{12} + \sum_{j=1}^5 \beta_j c_j \qquad (\beta_0, \dots, \beta_5 \in \mathbb{R}),$$
  and the map $\omega \mapsto (\beta_0, \dots, \beta_5)$ is linear on $L$.

Define $g(\omega)$ for $\omega \in D_g$ as the affine form on $\mathrm{RD}$ given by
$$g(\omega)(x,y,z) := \beta_0 + \sum_{j=1}^5 \beta_j \iota_j(x,y,z).$$
(By $c_6 = -c_3 + c_4 + c_5$ and $\iota_6 = -\iota_3 + \iota_4 + \iota_5$, we immediately have $g(c_6) = \iota_6$ and $g(\mathbf{1}_{12} - c_6) = \mathbf{1} - \iota_6$ as well.)

- **Compatibility (Condition IV):** For any $p \in D_f$ and any $\omega = \beta_0 \mathbf{1}_{12} + \sum_{j=1}^5 \beta_j c_j \in D_g$, since $\sum_{t=1}^{12} p_t = 1$ and $\iota_j(f(p)) = \Phi(p)_j = c_j \cdot p$, we have
  $$g(\omega)\cdot f(p) = \beta_0 + \sum_{j=1}^5 \beta_j \iota_j(f(p)) = \beta_0 (\mathbf{1}_{12} \cdot p) + \sum_{j=1}^5 \beta_j (c_j \cdot p) = \omega \cdot p.$$
- **Well-definedness into $\mathcal{O}_{\mathrm{RD}}$:** For any $\omega \in D_g$ and any $q \in \mathrm{RD}$, by surjectivity of $f$ there exists $p \in D_f \subseteq \Delta_{11}$ with $f(p) = q$. By Compatibility, $g(\omega)\cdot q = \omega \cdot p \in [0,1]$ because $\omega \in [0,1]^{12}$ and $p \in \Delta_{11}$. Thus $g(\omega) \in \mathcal{O}_{\mathrm{RD}}$.
- **Affinity:** Since $\omega \mapsto (\beta_0, \dots, \beta_5)$ is linear and $\beta \mapsto \beta_0 + \sum_{j=1}^5 \beta_j \iota_j$ is linear, $g \colon D_g \to \mathcal{O}_{\mathrm{RD}}$ is linear, hence affine.
- **Surjectivity:** Each of the 14 vectors
  $$\mathbf{0}_{12}, \qquad \mathbf{1}_{12}, \qquad c_1, \dots, c_6, \qquad \mathbf{1}_{12} - c_1, \dots, \mathbf{1}_{12} - c_6$$
  belongs to $\{0,1\}^{12} \cap L \subseteq D_g$, and their images under $g$ are precisely $\mathbf{0}, \mathbf{1}, \iota_1, \dots, \iota_6, \mathbf{1}-\iota_1, \dots, \mathbf{1}-\iota_6$. Since $D_g$ is convex and $g$ is affine, Lemma 2 yields
  $$g(D_g) \supseteq \operatorname{conv}\bigl(\{\mathbf{0}, \mathbf{1}\} \cup \{\iota_j, \mathbf{1}-\iota_j : 1 \le j \le 6\}\bigr) = \mathcal{O}_{\mathrm{RD}},$$
  so $g(D_g) = \mathcal{O}_{\mathrm{RD}}$. Hence $g \colon \mathcal{O}_{\Delta_{11}} \hookrightarrow \mathcal{O}_{\mathrm{RD}}$ is **partial, onto, and affine** (Condition III).

---

## 3. Conclusion

Conditions I–IV of Porta Mana's Definition (`1105.3238.src`, Chapter 3) hold for $(\Delta_{11}, \mathcal{O}_{\Delta_{11}}, f, g)$ as a simplicial refinement of $(\mathrm{RD}, \mathcal{O}_{\mathrm{RD}})$, while $|\operatorname{ext}(\Delta_{11})| = 12 < 14 = |\operatorname{ext}(\mathrm{RD})|$. This disproves Conjecture 2 (`\label{conj:ep}`) and answers Question 1 in the affirmative. $\square$

*(Remark: Every vertex $e_t$ of $\Delta_{11}$ lies outside $D_f$ because $a_t \notin \iota(\mathrm{RD})$ — indeed, for every $t$ we have $\pi(a_t) \notin \mathrm{RD}$, verified in `verify.py`. The matrix $A$ is also optimal among $\{0,1\}$-valued matrices for $\mathrm{RD}$: HiGHS MILP finds minimum $k = 12$ across all 40 compatible vertices of $\{0,1\}^6$, though optimality over continuous $[0,1]^6$ is not claimed or needed here.)*
