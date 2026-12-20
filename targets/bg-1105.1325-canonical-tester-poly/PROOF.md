# Disproof of Polynomial Canonicalization for Subspace-Hereditary Linear-Invariant Properties (BGRS11 Question 1)

## 1. Exact Primary Statement and Main Results

In *Testing Odd-Cycle-Freeness in Boolean Functions* (`arXiv:1105.1325v1`, `testingOCF04.tex`, submitted 6 May 2011; published in *SODA 2012*, pp. 1140–1149, `doi:10.1137/1.9781611973099.90`, and *Combin. Probab. Comput.* 21(6):835–855, 2012, `doi:10.1017/S0963548312000363`), Arnab Bhattacharyya, Elena Grigorescu, Prasad Raghavendra, and Asaf Shapira recall the result of Bhattacharyya, Grigorescu, and Shapira (FOCS 2010, `arXiv:1010.5016v1`) that any $q$-query tester for a subspace-hereditary linear-invariant property of Boolean functions $f : \mathbb{F}_2^n \to \{0,1\}$ can be converted into a canonical tester with an exponential blowup ($q \mapsto 2^{O(q)}$), and ask:

> **Question 1 (`\ref{ques:canpoly}`, `testingOCF04.tex` L497–505).**
> *Given a subspace-hereditary property $\mathcal{P}$ that can be tested with $q$ queries, is there always a canonical tester of complexity $\operatorname{poly}(q)$?*

Here, verbatim from `testingOCF04.tex`:
- A property $\mathcal{P} = \{\mathcal{P}_n\}_{n \ge 1}$ with $\mathcal{P}_n \subseteq \{f : \mathbb{F}_2^n \to \{0,1\}\}$ is **linear-invariant** (`L269–271`) if for every $f \in \mathcal{P}_n$ and every $\mathbb{F}_2$-linear transformation $L : \mathbb{F}_2^n \to \mathbb{F}_2^n$ (including singular maps), $f \circ L \in \mathcal{P}_n$.
- $\mathcal{P}$ is **subspace-hereditary** (`L474–476`) if for every $f \in \mathcal{P}_n$ and every linear subspace $H \le \mathbb{F}_2^n$ of dimension $m$, the restriction $f|_H$ (identified with a function on $\mathbb{F}_2^m$ via any linear isomorphism $\mathbb{F}_2^m \xrightarrow{\sim} H$) belongs to $\mathcal{P}_m$.
- A **tester** (`L220–230`) for $\mathcal{P}$ with query complexity $q = q(n, \varepsilon)$ is a randomized oracle algorithm which, given $\varepsilon \in (0,1)$ and oracle access to $f : \mathbb{F}_2^n \to \{0,1\}$, makes at most $q(n,\varepsilon)$ queries, accepts every $f \in \mathcal{P}_n$ with probability at least $2/3$ (probability $1$ if **one-sided**), and rejects every $f$ with Hamming distance $\delta(f, \mathcal{P}_n) := \min_{g \in \mathcal{P}_n} \Pr_{x \in \mathbb{F}_2^n}[f(x) \neq g(x)] \ge \varepsilon$ with probability at least $2/3$.
- A **canonical tester** (`L482–488`) for a subspace-hereditary property $\mathcal{P}$ chooses uniformly at random a linear subspace $H \le \mathbb{F}_2^n$ of dimension $d(\varepsilon, n)$ (for a fixed function $d : [0,1] \times \mathbb{Z}^+ \to \mathbb{Z}^+$), queries $f$ on all $2^{d(\varepsilon,n)}$ points of $H$, and accepts if and only if $f|_H \in \mathcal{P}$. Its query complexity is $2^{d(\varepsilon,n)}$.
- In the **stronger §6 form** (`L1500–1512`), for any (not necessarily subspace-hereditary) linear-invariant property $\mathcal{P}$, a canonical tester chooses a uniformly random subspace $H \le \mathbb{F}_2^n$ of dimension $d(\varepsilon, n)$ and accepts if and only if $f|_H \in \mathcal{P}'$ for some fixed linear-invariant property $\mathcal{P}'$ (allowing two-sided error); §6 asks whether there always exists a canonical tester of query complexity $\operatorname{poly}(q(n, \varepsilon))$ whenever $\mathcal{P}$ is testable with $q(n, \varepsilon)$ queries.

We settle **both** Question 1 (`\ref{ques:canpoly}`) and its stronger §6 form in the **negative**, with a **sub-exponential** ($2^{\Omega(\sqrt{q})}$) separation that holds even between **one-sided non-adaptive** non-canonical testers and **arbitrary two-sided randomized** canonical testers.

Identify $\{0,1\}$ with $\mathbb{F}_2$. For any $f : \mathbb{F}_2^n \to \mathbb{F}_2$, define $B_f : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2$ by
$$B_f(x, y) := f(x + y) + f(x) + f(y) + f(0) \pmod 2.$$
Let $\mathrm{RM}(n, 2) := \{f : \mathbb{F}_2^n \to \mathbb{F}_2 \mid \deg_{\mathbb{F}_2}(f) \le 2\}$. Whenever $f \in \mathrm{RM}(n, 2)$, $B_f$ is an alternating $\mathbb{F}_2$-bilinear form on $\mathbb{F}_2^n$ (Lemma 1). For each integer $k \ge 0$, define the property $\mathcal{P}_k = \{\mathcal{P}_{k,n}\}_{n \ge 1}$ of **quadratic polynomials of symplectic rank at most $2k$**:
$$\mathcal{P}_{k, n} := \big\{ f \in \mathrm{RM}(n, 2) \;\big|\; \operatorname{rank}_{\mathbb{F}_2}(B_f) \le 2k \big\}.$$

### Theorem 1 (Negative Answer to Question `\ref{ques:canpoly}` — Sub-Exponential Canonicalization Blowup)
For every integer $k \ge 0$:
1. *(Invariance and heredity)* $\mathcal{P}_k$ is closed under composition with **all** $\mathbb{F}_2$-affine (and in particular all singular and invertible $\mathbb{F}_2$-linear) maps $A : \mathbb{F}_2^m \to \mathbb{F}_2^n$ for all $m, n \ge 1$. Hence $\mathcal{P}_k$ is linear-invariant, affine-invariant, and subspace-hereditary.
2. *(Non-canonical upper bound)* For all $n \ge 1$ and $\varepsilon \in (0, 1)$, $\mathcal{P}_k$ admits a **one-sided, non-adaptive** tester `Test_k` with query complexity
   $$q_k(\varepsilon) = 8 \left\lceil \frac{7}{\min\big(\varepsilon/2,\; 1/(20 m_k)\big)} \right\rceil + m_k = O\!\left(k^2 + \frac{1}{\varepsilon}\right), \qquad m_k := 2k^2 + 17k + 37.$$
   In particular, at $\varepsilon = 1/4$, $q_k(1/4) = 1121 m_k = 2242 k^2 + 19057 k + 41477 = \Theta(k^2)$ uniformly for all $n \ge 1$.
3. *(One-sided canonical lower bound)* For all $k \ge 0$, $n \ge 2k + 2$, and $\varepsilon \in (0, 1/4]$, every canonical tester for $\mathcal{P}_k$ (accepting iff $f|_H \in \mathcal{P}_k$) must satisfy $d(\varepsilon, n) \ge 2k + 2$, and therefore has query complexity at least $2^{2k+2}$.
4. *(Two-sided canonical lower bound)* For all $k \ge 1$, $n \ge 2k + 6$, and $\varepsilon \in (0, 1/4]$, every two-sided canonical tester for $\mathcal{P}_k$ (accepting iff $f|_H \in \mathcal{P}'$ for any linear-invariant $\mathcal{P}'$, or indeed applying any randomized decision rule to $f \circ \iota$ for a uniformly random injective linear map $\iota : \mathbb{F}_2^d \hookrightarrow \mathbb{F}_2^n$) must satisfy $d(\varepsilon, n) \ge 2k$, and therefore has query complexity at least $2^{2k}$.

Consequently, there is **no** polynomial (indeed, no function $2^{o(\sqrt{q})}$) converting a $q$-query tester for an arbitrary subspace-hereditary linear-invariant property $\mathcal{P}$ into a canonical tester (even two-sided).

### Theorem 2 (Single Fixed Linear-Invariant Property for the Stronger §6 Form)
Define the single fixed property $\mathcal{P}^* = \{\mathcal{P}^*_n\}_{n \ge 1}$ by
$$\mathcal{P}^*_n := \mathcal{P}_{\lfloor n/4 \rfloor, n} = \big\{ f \in \mathrm{RM}(n, 2) \;\big|\; \operatorname{rank}_{\mathbb{F}_2}(B_f) \le 2 \lfloor n/4 \rfloor \big\}.$$
Then:
1. $\mathcal{P}^*$ is linear-invariant (closed under **all** singular and invertible $\mathbb{F}_2$-linear maps $L : \mathbb{F}_2^n \to \mathbb{F}_2^n$, and in fact all affine maps $A : \mathbb{F}_2^n \to \mathbb{F}_2^n$).
2. For all $n \ge 1$ and $\varepsilon \in (0, 1)$, $\mathcal{P}^*$ has a one-sided non-adaptive tester making $q(n, \varepsilon) = O(n^2 + 1/\varepsilon)$ queries; in particular $q(n, 1/4) = O(n^2)$.
3. For all $n \ge 12$ and $\varepsilon \in (0, 1/4]$, every two-sided §6 canonical tester for $\mathcal{P}^*$ requires dimension $d(n, \varepsilon) \ge 2 \lfloor n/4 \rfloor$, hence query complexity at least $2^{2 \lfloor n/4 \rfloor} = 2^{\Omega(n)} = 2^{\Omega(\sqrt{q(n, 1/4)})}$.

Thus the stronger §6 form of Question `\ref{ques:canpoly}` fails even for a **single fixed** linear-invariant property $\mathcal{P}^*$ as $n \to \infty$ at constant $\varepsilon = 1/4$, even if the polynomial in $\operatorname{poly}(q(n,\varepsilon))$ is allowed to depend on $\mathcal{P}^*$.

> **Scope and Non-Claims Note.** Theorem 1 refutes any universal polynomial (or $2^{o(\sqrt{q})}$) canonicalization blowup for subspace-hereditary linear-invariant properties, directly answering verbatim Question 1 (`\ref{ques:canpoly}`, comparing BGS10's universal $q \mapsto 2^{O(q)}$ to Goldreich–Trevisan's universal $q \mapsto O(q^2)$). Theorem 2 additionally refutes even per-property $\operatorname{poly}_{\mathcal{P}}(q(n,\varepsilon))$ for a single fixed linear-invariant property in the §6 model. We do **not** claim that a *single fixed* subspace-hereditary property $\mathcal{P}$ separates $2^{d_{\mathcal{P}}(\varepsilon)}$ from $\operatorname{poly}_{\mathcal{P}}(q_{\mathcal{P}}(\varepsilon))$ as $\varepsilon \to 0$ when the polynomial exponent is allowed to depend on $\mathcal{P}$; that asymptotic per-property refinement for fixed subspace-hereditary $\mathcal{P}$ remains open.

---

## 2. Algebraic Preliminaries and Invariance of $\mathcal{P}_k$

For $f : \mathbb{F}_2^n \to \mathbb{F}_2$ and $x, y, z, u \in \mathbb{F}_2^n$, denote the iterated discrete derivatives by
$$(\Delta_x f)(u) := f(u + x) + f(u), \qquad (\Delta_x \Delta_y f)(u) := f(u + x + y) + f(u + x) + f(u + y) + f(u),$$
$$(\Delta_x \Delta_y \Delta_z f)(u) := \sum_{a, b, c \in \{0,1\}} f(u + a x + b y + c z) \pmod 2.$$
Every function $f : \mathbb{F}_2^n \to \mathbb{F}_2$ has a unique multilinear polynomial representation over $\mathbb{F}_2$ (since $x_i^2 = x_i$ in $\mathbb{F}_2$), and $\deg_{\mathbb{F}_2}(f)$ denotes its total degree. For a bilinear form $B : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2$, let $M_B \in \mathbb{F}_2^{n \times n}$ be its matrix in the standard basis $(M_B)_{ij} = B(e_i, e_j)$, and define $\operatorname{rank}_{\mathbb{F}_2}(B) := \operatorname{rank}_{\mathbb{F}_2}(M_B) = n - \dim_{\mathbb{F}_2} \ker(B)$, where $\ker(B) := \{y \in \mathbb{F}_2^n : B(x, y) = 0 \ \forall x \in \mathbb{F}_2^n\}$ (this rank is independent of basis).

### Lemma 1 (Degree-2 Structure, Even Symplectic Rank, and Pullback Closure)
1. A function $f : \mathbb{F}_2^n \to \mathbb{F}_2$ lies in $\mathrm{RM}(n, 2)$ if and only if $(\Delta_x \Delta_y \Delta_z f)(u) = 0$ for all $u, x, y, z \in \mathbb{F}_2^n$, and equivalently if and only if $B_f(x, y) = (\Delta_x \Delta_y f)(0)$ is $\mathbb{F}_2$-bilinear in $(x, y)$. When $f \in \mathrm{RM}(n, 2)$:
   - $B_f$ is **alternating**: $B_f(x, x) = 0$ and $B_f(x, y) = B_f(y, x)$ for all $x, y \in \mathbb{F}_2^n$;
   - $(\Delta_x \Delta_y f)(u) = B_f(x, y)$ for all $u, x, y \in \mathbb{F}_2^n$.
2. Every alternating bilinear form $B$ on $\mathbb{F}_2^n$ has **even** rank $\operatorname{rank}_{\mathbb{F}_2}(B) \in 2\mathbb{Z}_{\ge 0}$.
3. For every $k \ge 0$, every $m, n \ge 1$, every $f \in \mathcal{P}_{k, n}$, and every $\mathbb{F}_2$-affine map $A : \mathbb{F}_2^m \to \mathbb{F}_2^n$ given by $A(u) = L(u) + c$ (with $L : \mathbb{F}_2^m \to \mathbb{F}_2^n$ linear, possibly singular, and $c \in \mathbb{F}_2^n$), we have $f \circ A \in \mathcal{P}_{k, m}$.

#### Proof
1. If $f(x) = c + \sum_{i=1}^n a_i x_i + \sum_{1 \le i < j \le n} b_{ij} x_i x_j$, direct expansion over $\mathbb{F}_2$ yields
   $$(\Delta_x \Delta_y f)(u) = \sum_{1 \le i < j \le n} b_{ij} (x_i y_j + x_j y_i),$$
   which is independent of $u$, symmetric, alternating (since $x_i x_j + x_j x_i = 0$ in $\mathbb{F}_2$), and bilinear in $(x, y)$. Hence $(\Delta_x \Delta_y \Delta_z f)(u) = (\Delta_x \Delta_y f)(u+z) + (\Delta_x \Delta_y f)(u) = 0$.
   Conversely, suppose $(\Delta_x \Delta_y \Delta_z f)(u) = 0$ for all $u, x, y, z$. Setting $u = 0$ shows $(\Delta_x \Delta_y f)(z) = (\Delta_x \Delta_y f)(0) = B_f(x, y)$ is independent of $z$. Then for all $x_1, x_2, y \in \mathbb{F}_2^n$:
   $$B_f(x_1 + x_2, y) = (\Delta_{x_1 + x_2} \Delta_y f)(0) = (\Delta_{x_1} \Delta_y f)(x_2) + (\Delta_{x_2} \Delta_y f)(0) = B_f(x_1, y) + B_f(x_2, y),$$
   and symmetrically in $y$, so $B_f$ is bilinear. Finally, if $B_f$ is bilinear (hence alternating, since $B_f(x, x) = f(0)+f(x)+f(x)+f(0)=0$ and $B_f(x, y) = B_f(y, x)$), define $Q_0(x) := \sum_{1 \le i < j \le n} B_f(e_i, e_j) x_i x_j \in \mathrm{RM}(n, 2)$. Then $B_{Q_0}(e_i, e_j) = B_f(e_i, e_j)$ for all $i, j$, so $B_{f + Q_0} \equiv 0$. Hence $(f + Q_0)(x + y) + (f + Q_0)(0) = ((f + Q_0)(x) + (f + Q_0)(0)) + ((f + Q_0)(y) + (f + Q_0)(0))$, meaning $f + Q_0$ is affine-linear, so $f \in \mathrm{RM}(n, 2)$.
2. We induct on $\operatorname{rank}_{\mathbb{F}_2}(B)$. If $B \equiv 0$, its rank is $0$. Otherwise, since $B(x, x) = 0$ for all $x$, there exist $u, v \in \mathbb{F}_2^n$ with $B(u, v) = 1$. Necessarily $u$ and $v$ are linearly independent; set $W := \operatorname{span}(u, v)$ ($\dim W = 2$) and $W^\perp := \{w \in \mathbb{F}_2^n : B(u, w) = B(v, w) = 0\}$. For any $x \in \mathbb{F}_2^n$, the vector $x' := x + B(v, x) u + B(u, x) v$ satisfies $B(u, x') = B(u, x) + 0 + B(u, x) = 0$ and $B(v, x') = B(v, x) + B(v, x) + 0 = 0$, so $x' \in W^\perp$. Also $W \cap W^\perp = \{0\}$ (if $\alpha u + \beta v \in W^\perp$, pairing with $v$ and $u$ yields $\alpha = \beta = 0$). Thus $\mathbb{F}_2^n = W \oplus W^\perp$ is an orthogonal decomposition for $B$, giving $\operatorname{rank}_{\mathbb{F}_2}(B) = \operatorname{rank}_{\mathbb{F}_2}(B|_W) + \operatorname{rank}_{\mathbb{F}_2}(B|_{W^\perp}) = 2 + \operatorname{rank}_{\mathbb{F}_2}(B|_{W^\perp})$, which is even by induction.
3. Let $f \in \mathcal{P}_{k, n}$ and $A(u) = L(u) + c$. By Part 1, for all $u, v \in \mathbb{F}_2^m$,
   $$B_{f \circ A}(u, v) = f(L(u) + L(v) + c) + f(L(u) + c) + f(L(v) + c) + f(c) = (\Delta_{L(u)} \Delta_{L(v)} f)(c) = B_f(L(u), L(v)).$$
   Thus $B_{f \circ A}$ is bilinear, so $f \circ A \in \mathrm{RM}(m, 2)$ by Part 1. In standard bases, $M_{B_{f \circ A}} = L^T M_{B_f} L$, so $\operatorname{rank}_{\mathbb{F}_2}(B_{f \circ A}) \le \operatorname{rank}_{\mathbb{F}_2}(B_f) \le 2k$. Hence $f \circ A \in \mathcal{P}_{k, m}$. $\square$

---

## 3. Distance Lower Bound and Canonical Tester Lower Bounds

### Lemma 2 (Bias and Hamming Distance of Quadratic Polynomials)
Let $h \in \mathrm{RM}(n, 2)$ have $\operatorname{rank}_{\mathbb{F}_2}(B_h) = 2t$ ($t \ge 0$). Then
$$\left|\mathbb{E}_{x \in \mathbb{F}_2^n}\!\left[(-1)^{h(x)}\right]\right| \le 2^{-t}, \qquad \text{and hence} \qquad \frac{1}{2} - 2^{-t-1} \le \Pr_{x \in \mathbb{F}_2^n}[h(x) = 1] \le \frac{1}{2} + 2^{-t-1}.$$
In particular, if $f \in \mathrm{RM}(n, 2)$ has $\operatorname{rank}_{\mathbb{F}_2}(B_f) \ge 2k + 2s$ ($s \ge 1$), then $\delta(f, \mathcal{P}_{k, n}) \ge \frac{1}{2} - 2^{-s-1}$; whenever $\operatorname{rank}_{\mathbb{F}_2}(B_f) \ge 2k + 2$, we have $\delta(f, \mathcal{P}_{k, n}) \ge \frac{1}{4}$.

#### Proof
Set $H(x) := (-1)^{h(x)}$. Since $x + y$ is uniform and independent of $x$ when $x, y \sim \mathrm{Unif}(\mathbb{F}_2^n)$, and $h(x+y) + h(x) = B_h(x, y) + h(y) + h(0) \pmod 2$,
$$\left(\mathbb{E}_x[H(x)]\right)^2 = \mathbb{E}_{x, y}\!\left[H(x + y) H(x)\right] = \mathbb{E}_y\!\left[(-1)^{h(y) + h(0)} \, \mathbb{E}_x\!\left[(-1)^{B_h(x, y)}\right]\right].$$
For fixed $y \in \mathbb{F}_2^n$, the map $x \mapsto B_h(x, y)$ is a linear functional on $\mathbb{F}_2^n$, so $\mathbb{E}_x[(-1)^{B_h(x, y)}] = \mathbf{1}_{y \in \ker(B_h)}$. Therefore
$$\left(\mathbb{E}_x[H(x)]\right)^2 = \mathbb{E}_y\!\left[(-1)^{h(y) + h(0)} \mathbf{1}_{y \in \ker(B_h)}\right] \le \Pr_y[y \in \ker(B_h)] = 2^{-\operatorname{rank}_{\mathbb{F}_2}(B_h)} = 2^{-2t}.$$
Taking square roots gives $|\mathbb{E}_x[(-1)^{h(x)}]| \le 2^{-t}$. Since $\mathbb{E}_x[(-1)^{h(x)}] = 1 - 2 \Pr_x[h(x) = 1]$, we obtain $|\Pr_x[h(x) = 1] - \frac{1}{2}| \le 2^{-t-1}$.

Now let $f \in \mathrm{RM}(n, 2)$ have $\operatorname{rank}_{\mathbb{F}_2}(B_f) \ge 2k + 2s$ ($s \ge 1$), and let $g \in \mathcal{P}_{k, n}$. Then $h := f + g \in \mathrm{RM}(n, 2)$ satisfies $B_h = B_f + B_g$, so by subadditivity of matrix rank and Lemma 1(2),
$$\operatorname{rank}_{\mathbb{F}_2}(B_h) \ge \operatorname{rank}_{\mathbb{F}_2}(B_f) - \operatorname{rank}_{\mathbb{F}_2}(B_g) \ge (2k + 2s) - 2k = 2s.$$
Applying the first part with $t \ge s$ gives $\delta(f, g) = \Pr_x[h(x) = 1] \ge \frac{1}{2} - 2^{-s-1}$. Taking $s = 1$ gives $\frac{1}{2} - \frac{1}{4} = \frac{1}{4}$. $\square$

### Lemma 3 (One-Sided Canonical Lower Bound)
Let $k \ge 0$, $n \ge 2k + 2$, and $\varepsilon \in (0, 1/4]$. Every one-sided canonical tester for $\mathcal{P}_k$ (which samples a uniformly random $d(\varepsilon, n)$-dimensional subspace $H \le \mathbb{F}_2^n$ and accepts iff $f|_H \in \mathcal{P}_{k, d(\varepsilon, n)}$) must satisfy $d(\varepsilon, n) \ge 2k + 2$, and thus has query complexity at least $2^{2k+2}$.

#### Proof
Consider the explicit function $f_{\mathrm{NO}} : \mathbb{F}_2^n \to \mathbb{F}_2$ defined by
$$f_{\mathrm{NO}}(x_1, \dots, x_n) := \sum_{i=1}^{k+1} x_{2i-1} x_{2i} \pmod 2.$$
Its bilinear form $B_{f_{\mathrm{NO}}}$ has block-diagonal matrix $\operatorname{diag}(J_2, \dots, J_2, 0_{n-2k-2})$ (with $k+1$ copies of $J_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$) of rank $2k + 2$. By Lemma 2, $\delta(f_{\mathrm{NO}}, \mathcal{P}_{k, n}) \ge 1/4 \ge \varepsilon$.

Now let $H \le \mathbb{F}_2^n$ be **any** linear subspace of dimension $d \le 2k + 1$. By Lemma 1(1,3), $f_{\mathrm{NO}}|_H \in \mathrm{RM}(d, 2)$, so $B_{f_{\mathrm{NO}}|_H}$ is an alternating bilinear form on $H \cong \mathbb{F}_2^d$. Its rank satisfies $\operatorname{rank}_{\mathbb{F}_2}(B_{f_{\mathrm{NO}}|_H}) \le d \le 2k + 1$, and by Lemma 1(2) this rank is even, hence $\operatorname{rank}_{\mathbb{F}_2}(B_{f_{\mathrm{NO}}|_H}) \le 2k$. Thus $f_{\mathrm{NO}}|_H \in \mathcal{P}_{k, d}$ for **every** $d$-dimensional subspace $H \le \mathbb{F}_2^n$. Any canonical tester with $d(\varepsilon, n) \le 2k + 1$ therefore accepts $f_{\mathrm{NO}}$ with probability $1$, violating soundness. Hence $d(\varepsilon, n) \ge 2k + 2$. $\square$

### Lemma 4 (Two-Sided Canonical Lower Bound)
Let $\mathrm{Alt}_d(\mathbb{F}_2)$ denote the set of $d \times d$ alternating matrices over $\mathbb{F}_2$ (symmetric with zero diagonal), and let $J_{2k} \in \mathrm{Alt}_{2k}(\mathbb{F}_2)$ be the block-diagonal standard symplectic matrix with $k$ diagonal blocks $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
1. *(Exact symplectic coupling)* For all integers $k \ge 1$ and $1 \le d \le 2k$, if $V \sim \mathrm{Unif}(\mathbb{F}_2^{2k \times d})$, then
   $$\operatorname{TV}\!\left(V^T J_{2k} V,\; \mathrm{Unif}(\mathrm{Alt}_d(\mathbb{F}_2))\right) \le 1 - \prod_{i=0}^{d-2} \left(1 - 2^{i - 2k}\right) \le \frac{2^{d-1} - 1}{2^{2k}} < 2^{d - 2k - 1}.$$
   (For $d = 1$, the empty product is $1$ and the bound is $0$.)
2. *(Random quadratic rank tail)* For all $n \ge 1$ and $k \ge 0$, if $M \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$, then
   $$\Pr\!\left[\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k\right] \le \frac{3 - 2^{-(n-1)}}{2^{n - 2k}} < \frac{3}{2^{n - 2k}}.$$
3. *(Lower bound for two-sided canonical testers)* Let $k \ge 1$, $n \ge 2k + 6$, and $\varepsilon \in (0, 1/4]$. Any algorithm $T$ (even two-sided and randomized) that samples a uniformly random $d$-dimensional subspace $H \le \mathbb{F}_2^n$, queries $f|_H$ (equivalently receives $f \circ \iota : \mathbb{F}_2^d \to \mathbb{F}_2$ for a uniformly random injective linear map $\iota : \mathbb{F}_2^d \hookrightarrow \mathbb{F}_2^n$), accepts every $f \in \mathcal{P}_{k, n}$ with probability at least $2/3$, and rejects every $f$ with $\delta(f, \mathcal{P}_{k, n}) \ge \varepsilon$ with probability at least $2/3$, must satisfy $d \ge 2k$ (hence query complexity $2^d \ge 2^{2k}$).

#### Proof
1. Let $\omega(u, v) := u^T J_{2k} v$ be the non-degenerate alternating bilinear form on $\mathbb{F}_2^{2k}$. Write $V = [v_1, \dots, v_d]$ with columns $v_i \in \mathbb{F}_2^{2k}$, so $(V^T J_{2k} V)_{ij} = \omega(v_i, v_j)$. For $d = 1$, $\mathrm{Alt}_1(\mathbb{F}_2) = \{0\}$ and $\operatorname{TV} = 0$. For $2 \le d \le 2k$, construct a coupling between $V = (v_1, \dots, v_d)$ and $U \in \mathrm{Alt}_d(\mathbb{F}_2)$ (represented by its strictly upper-triangular column vectors $u^{(i)} = (U_{1,i}, \dots, U_{i-1,i}) \in \mathbb{F}_2^{i-1}$ for $2 \le i \le d$) sequentially:
   - **Step $i = 1$:** Sample $v_1 \sim \mathrm{Unif}(\mathbb{F}_2^{2k})$.
   - **Step $i$ ($2 \le i \le d$):** Sample $u^{(i)} \sim \mathrm{Unif}(\mathbb{F}_2^{i-1})$ independently of all previous variables.
     - If $v_1, \dots, v_{i-1}$ are linearly independent in $\mathbb{F}_2^{2k}$, then because $\omega$ is non-degenerate, the linear map $\phi_{i-1} : \mathbb{F}_2^{2k} \to \mathbb{F}_2^{i-1}$ given by $\phi_{i-1}(v) = (\omega(v_1, v), \dots, \omega(v_{i-1}, v))$ is surjective, so its fibers $S(u^{(i)}) := \phi_{i-1}^{-1}(u^{(i)})$ partition $\mathbb{F}_2^{2k}$ into $2^{i-1}$ affine subspaces of exact equal size $2^{2k - (i-1)}$. Sample $v_i \sim \mathrm{Unif}(S(u^{(i)}))$.
     - Otherwise (if $v_1, \dots, v_{i-1}$ are linearly dependent), sample $v_i \sim \mathrm{Unif}(\mathbb{F}_2^{2k})$ independently of $u^{(i)}$ and all previous variables.

   Check the marginals: (i) $u^{(2)}, \dots, u^{(d)}$ are mutually independent and uniform, so $U \sim \mathrm{Unif}(\mathrm{Alt}_d(\mathbb{F}_2))$; (ii) conditioned on any $(v_1, \dots, v_{i-1})$, in the linearly independent branch $u^{(i)}$ selects one of $2^{i-1}$ equal-sized blocks uniformly and $v_i$ is uniform in that block, so $v_i \sim \mathrm{Unif}(\mathbb{F}_2^{2k})$ independently of $(v_1, \dots, v_{i-1})$, and likewise in the dependent branch. Thus $V \sim \mathrm{Unif}(\mathbb{F}_2^{2k \times d})$.

   Whenever $v_1, \dots, v_{d-1}$ are linearly independent, every prefix $v_1, \dots, v_{i-1}$ ($2 \le i \le d$) is linearly independent, so $\omega(v_j, v_i) = U_{ji}$ for all $1 \le j < i \le d$, meaning $V^T J_{2k} V = U$. Therefore,
   $$\operatorname{TV}\!\left(V^T J_{2k} V,\; \mathrm{Unif}(\mathrm{Alt}_d(\mathbb{F}_2))\right) \le \Pr[v_1, \dots, v_{d-1} \text{ are linearly dependent}] = 1 - \prod_{i=0}^{d-2} \left(1 - 2^{i - 2k}\right).$$
   By the union bound (or Bernoulli's inequality), $1 - \prod_{i=0}^{d-2}(1 - 2^{i - 2k}) \le \sum_{i=0}^{d-2} 2^{i - 2k} = \frac{2^{d-1} - 1}{2^{2k}} < 2^{d - 2k - 1}$.

2. Let $M \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$. Fix any nonzero $c \in \mathbb{F}_2^n \setminus \{0\}$ and choose an index $i_0$ with $c_{i_0} = 1$. For each $j \neq i_0$, $(M c)_j = M_{j, i_0} + \sum_{\ell \notin \{j, i_0\}} M_{j, \ell} c_\ell$. The $n - 1$ entries $\{M_{j, i_0} : j \neq i_0\}$ are mutually independent uniform bits independent of $\{M_{j,\ell} : j, \ell \neq i_0\}$, so conditioned on the latter, the $n - 1$ coordinates $((M c)_j)_{j \neq i_0}$ are independent uniform bits. Moreover, since $M$ is alternating, $0 = c^T M c = (Mc)_{i_0} + \sum_{j \neq i_0} c_j (Mc)_j$, so $(Mc)_j = 0$ for all $j \neq i_0$ forces $(Mc)_{i_0} = 0$. Hence $\Pr[Mc = 0] = 2^{-(n-1)}$ for every $c \neq 0$. By linearity of expectation,
   $$\mathbb{E}[|\ker(M)|] = 1 + (2^n - 1) 2^{-(n-1)} = 3 - 2^{-(n-1)} < 3.$$
   Since $\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k$ implies $\dim \ker(M) \ge n - 2k$ and hence $|\ker(M)| \ge 2^{n - 2k}$, Markov's inequality yields $\Pr[\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k] \le \frac{3 - 2^{-(n-1)}}{2^{n - 2k}} < \frac{3}{2^{n - 2k}}$.

3. Define two distributions over Boolean functions on $\mathbb{F}_2^n$:
   - $D_{\mathrm{YES}}$: Sample $A \sim \mathrm{Unif}(\mathbb{F}_2^{2k \times n})$, $\ell \sim \mathrm{Unif}(\mathbb{F}_2^n)$, and $c \sim \mathrm{Unif}(\mathbb{F}_2)$ independently, and set
     $$f_{\mathrm{YES}}(x) := Q_{2k}(A x) + \langle \ell, x \rangle + c \pmod 2, \qquad Q_{2k}(z) := \sum_{t=1}^{k} z_{2t-1} z_{2t}.$$
     By Lemma 1(3), $f_{\mathrm{YES}} \in \mathcal{P}_{k, n}$ with probability $1$.
   - $D_{\mathrm{NO}} := \mathrm{Unif}(\mathrm{RM}(n, 2))$. Under $D_{\mathrm{NO}}$, $B_{f_{\mathrm{NO}}} \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$. By Part 2 and Lemma 2, $f_{\mathrm{NO}}$ satisfies $\delta(f_{\mathrm{NO}}, \mathcal{P}_{k, n}) \ge 1/4 \ge \varepsilon$ with probability at least $1 - \frac{3}{2^{n - 2k}}$.

   Fix any injective linear map $\iota : \mathbb{F}_2^d \hookrightarrow \mathbb{F}_2^n$ (with $1 \le d \le 2k - 1$).
   - Under $D_{\mathrm{NO}}$, the linear restriction map $\mathrm{RM}(n, 2) \to \mathrm{RM}(d, 2)$, $f \mapsto f \circ \iota$, is surjective, so $f_{\mathrm{NO}} \circ \iota \sim \mathrm{Unif}(\mathrm{RM}(d, 2))$, i.e., $(f_{\mathrm{NO}} \circ \iota)(w) = \sum_{1 \le i < j \le d} U_{ij} w_i w_j + \sum_{i=1}^d a_i w_i + c$ with independent uniform $(U, a, c) \in \mathrm{Alt}_d(\mathbb{F}_2) \times \mathbb{F}_2^d \times \mathbb{F}_2$.
   - Under $D_{\mathrm{YES}}$, let $V := A \iota \in \mathbb{F}_2^{2k \times d}$ (columns $v_1, \dots, v_d$). Because $\iota$ has full column rank $d$, $V \sim \mathrm{Unif}(\mathbb{F}_2^{2k \times d})$ and $\iota^T \ell \sim \mathrm{Unif}(\mathbb{F}_2^d)$ are independent of each other and of $c$. Expanding $Q_{2k}(\sum_{i=1}^d w_i v_i)$ over $\mathbb{F}_2$ (using $w_i^2 = w_i$) gives
     $$(f_{\mathrm{YES}} \circ \iota)(w) = \sum_{1 \le i < j \le d} \omega(v_i, v_j) w_i w_j + \sum_{i=1}^d \big(Q_{2k}(v_i) + (\iota^T \ell)_i\big) w_i + c.$$
     Since $\iota^T \ell \sim \mathrm{Unif}(\mathbb{F}_2^d)$ is independent of $(V, c)$, the shifted linear vector $a_i := Q_{2k}(v_i) + (\iota^T \ell)_i$ is uniformly distributed in $\mathbb{F}_2^d$ and independent of $(V, c)$.

   Hence for every fixed injective $\iota$ (and therefore also for random $\iota$), Part 1 implies
   $$\operatorname{TV}\!\left(f_{\mathrm{YES}} \circ \iota,\; f_{\mathrm{NO}} \circ \iota\right) = \operatorname{TV}\!\left(V^T J_{2k} V,\; \mathrm{Unif}(\mathrm{Alt}_d(\mathbb{F}_2))\right) < 2^{d - 2k - 1}.$$
   Now suppose $T$ uses dimension $d \le 2k - 1$. Then $\operatorname{TV}(f_{\mathrm{YES}} \circ \iota, f_{\mathrm{NO}} \circ \iota) < 2^{-2} = \frac{1}{4}$. On the other hand, $T$ accepts $D_{\mathrm{YES}}$ with probability $\ge 2/3$, and accepts $D_{\mathrm{NO}}$ with probability at most $\frac{1}{3} + \Pr[\delta(f_{\mathrm{NO}}, \mathcal{P}_{k, n}) < 1/4] \le \frac{1}{3} + \frac{3}{2^{n - 2k}}$. Since $n \ge 2k + 6$,
   $$\operatorname{TV}\!\left(f_{\mathrm{YES}} \circ \iota,\; f_{\mathrm{NO}} \circ \iota\right) \ge \frac{2}{3} - \left(\frac{1}{3} + \frac{3}{64}\right) = \frac{55}{192} > \frac{48}{192} = \frac{1}{4},$$
   a contradiction. Therefore $d \ge 2k$. $\square$

---

## 4. Non-Canonical One-Sided Non-Adaptive Tester for $\mathcal{P}_k$

We first give a completely self-contained proof of the 8-query affine 3-cube degree-2 test with explicit constants (note also Bhattacharyya–Kopparty–Schoenebeck–Sudan–Zuckerman, FOCS 2010 / `arXiv:0910.0641v2`, for general degree $d$).

### Lemma 5 (Self-Contained Degree-2 Testing Bound)
For any $n \ge 1$ and any $f : \mathbb{F}_2^n \to \mathbb{F}_2$, define
$$\rho(f) := \Pr_{u, x, y, z \in \mathbb{F}_2^n}\!\left[(\Delta_x \Delta_y \Delta_z f)(u) = 1\right].$$
Then
$$\rho(f) \ge \min\!\left(\frac{\delta(f, \mathrm{RM}(n, 2))}{6},\; \frac{1}{25}\right).$$

#### Proof
Assume $\rho := \rho(f) < \frac{1}{25}$; we prove $\delta(f, \mathrm{RM}(n, 2)) \le 6 \rho$.

**Step A (Affine BLR Fourier bound).** For any $g : \mathbb{F}_2^n \to \mathbb{F}_2$, let $G(u) := (-1)^{g(u)}$ and $\eta(g) := \Pr_{u, y, z \in \mathbb{F}_2^n}[(\Delta_y \Delta_z g)(u) = 1]$. Expanding $G(v) = \sum_{\alpha \in \mathbb{F}_2^n} \widehat{G}(\alpha) (-1)^{\langle \alpha, v \rangle}$ and taking expectations over independent uniform $u, y, z \in \mathbb{F}_2^n$, orthogonality of characters yields
$$1 - 2\eta(g) = \mathbb{E}_{u,y,z}\!\left[G(u+y+z) G(u+y) G(u+z) G(u)\right] = \sum_{\alpha \in \mathbb{F}_2^n} \widehat{G}(\alpha)^4 \le \left(\max_\alpha \widehat{G}(\alpha)^2\right) \sum_\alpha \widehat{G}(\alpha)^2 = \max_\alpha \widehat{G}(\alpha)^2,$$
using Parseval's identity $\sum_\alpha \widehat{G}(\alpha)^2 = 1$. Let $\alpha^*$ maximize $|\widehat{G}(\alpha)|$, pick $c \in \mathbb{F}_2$ with $(-1)^c \widehat{G}(\alpha^*) = |\widehat{G}(\alpha^*)|$, and set $\ell(u) := \langle \alpha^*, u \rangle + c$. Then $\delta(g, \ell) = \frac{1 - |\widehat{G}(\alpha^*)|}{2} \in [0, 1/2]$, so $|\widehat{G}(\alpha^*)| = 1 - 2\delta(g, \ell)$ and
$$1 - 2\eta(g) \le (1 - 2\delta(g, \ell))^2 = 1 - 4\delta(g, \ell) + 4\delta(g, \ell)^2 \implies 2\delta(g, \ell)(1 - \delta(g, \ell)) \le \eta(g).$$
Since $\delta(g, \ell) \le 1/2$, we have $2(1 - \delta(g, \ell)) \ge 1$, hence $\delta(g, \ell) \le \eta(g)$.

**Step B (Good directions and cocycle identity).** For each $x \in \mathbb{F}_2^n$, let $g_x(u) := (\Delta_x f)(u) = f(u+x) + f(u)$ and $\eta_x := \eta(g_x)$. By Step A, there exists an affine-linear function $\ell_x(u) = \langle \alpha_x, u \rangle + c_x$ with $\delta_x := \delta(g_x, \ell_x) \le \eta_x$. Notice $\mathbb{E}_x[\delta_x] \le \mathbb{E}_x[\eta_x] = \rho$. Define
$$S := \left\{x \in \mathbb{F}_2^n : \delta_x < \frac{1}{6}\right\}.$$
By Markov's inequality, $\Pr_x[x \notin S] \le 6 \mathbb{E}_x[\delta_x] \le 6 \rho < \frac{6}{25} < \frac{1}{4}$, so $|S|/2^n > \frac{3}{4}$.

For all $x, y, u \in \mathbb{F}_2^n$, the cocycle identity $g_{x+y}(u) = g_x(u+y) + g_y(u)$ holds identically. Whenever $x, y, x+y \in S$, the triangle inequality (and translation invariance of uniform Hamming distance) gives
$$\delta\big(\ell_{x+y}(u),\; \ell_x(u+y) + \ell_y(u)\big) \le \delta_{x+y} + \delta_x + \delta_y < \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{1}{2}.$$
Because any two distinct affine-linear functions on $\mathbb{F}_2^n$ differ on either $1/2$ or $1$ of $\mathbb{F}_2^n$, we obtain the exact identity $\ell_{x+y}(u) = \ell_x(u+y) + \ell_y(u)$ for all $u \in \mathbb{F}_2^n$. Evaluating at $u = 0$ and comparing linear parts yields, for all $x, y \in S$ with $x+y \in S$:
$$\alpha_{x+y} = \alpha_x + \alpha_y \qquad \text{and} \qquad c_{x+y} = c_x + c_y + \langle \alpha_x, y \rangle.$$

**Step C (Global linear extension $\widetilde{\alpha}$).** Since $\Pr[w \notin S] < 1/4$, for any $x \in \mathbb{F}_2^n$ the union bound gives $\Pr_w[w \in S \wedge w+x \in S] > 1/2 > 0$, so there exist $a, b \in S$ with $a + b = x$. If $a', b' \in S$ also satisfy $a' + b' = x$, then by the union bound over four translates, $\Pr_w[w \in S \wedge w+a \in S \wedge w+a' \in S \wedge w+x \in S] > 1 - 4 \cdot \frac{1}{4} = 0$, so some such $w \in \mathbb{F}_2^n$ exists. Applying Step B twice yields
$$\alpha_{w+x} = \alpha_{w+a} + \alpha_b = \alpha_w + \alpha_a + \alpha_b \quad \text{and} \quad \alpha_{w+x} = \alpha_{w+a'} + \alpha_{b'} = \alpha_w + \alpha_{a'} + \alpha_{b'},$$
so $\alpha_a + \alpha_b = \alpha_{a'} + \alpha_{b'}$. Hence $\widetilde{\alpha}(x) := \alpha_a + \alpha_b$ is well-defined on all of $\mathbb{F}_2^n$. For $x \in S$, choosing $w \in S$ with $w+x \in S$ gives $\widetilde{\alpha}(x) = \alpha_w + \alpha_{w+x} = \alpha_x$. For any $x, y \in \mathbb{F}_2^n$, choosing $w$ with $w, w+x, w+x+y \in S$ (probability $> 1 - 3/4 > 0$) gives
$$\widetilde{\alpha}(x) + \widetilde{\alpha}(y) = (\alpha_w + \alpha_{w+x}) + (\alpha_{w+x} + \alpha_{w+x+y}) = \alpha_w + \alpha_{w+x+y} = \widetilde{\alpha}(x + y),$$
so $\widetilde{\alpha} : \mathbb{F}_2^n \to \mathbb{F}_2^n$ is globally linear.

**Step D (Alternating bilinear form $B$).** Define the bilinear form $B(x, y) := \langle \widetilde{\alpha}(x), y \rangle$.
- *Symmetry:* For $x, y \in S$ with $x+y \in S$, swapping $x$ and $y$ in $c_{x+y} = c_x + c_y + \langle \alpha_x, y \rangle$ gives $B(x, y) = B(y, x)$. For any $x \in S$ and any $y \in \mathbb{F}_2^n$, choose $w$ with $w, w+x, w+y, w+x+y \in S$ (probability $> 0$); then $B(x, y) = B(x, w) + B(x, w+y) = B(w, x) + B(w+y, x) = B(y, x)$. Finally, for any $x, y \in \mathbb{F}_2^n$, write $x = a + b$ with $a, b \in S$ to get $B(x, y) = B(a, y) + B(b, y) = B(y, a) + B(y, b) = B(y, x)$.
- *Alternating:* For $x \in S$, since $g_x(u + x) = f(u) + f(u + x) = g_x(u)$,
  $$\delta\big(\ell_x(u + x),\; \ell_x(u)\big) \le \delta(\ell_x(u+x), g_x(u+x)) + \delta(g_x(u), \ell_x(u)) = 2 \delta_x < \frac{1}{3} < \frac{1}{2}.$$
  Because $\ell_x(u + x) + \ell_x(u) = \langle \alpha_x, x \rangle = B(x, x)$ is constant, this forces $B(x, x) = 0$ for all $x \in S$. Writing any $x \in \mathbb{F}_2^n$ as $x = a + b$ with $a, b \in S$ yields $B(x, x) = B(a, a) + B(b, b) + B(a, b) + B(b, a) = 0$.

**Step E (Reduction to BLR).** Define $Q_0(x) := \sum_{1 \le i < j \le n} B(e_i, e_j) x_i x_j \in \mathrm{RM}(n, 2)$, so $\Delta_x Q_0(u) = B(x, u) + Q_0(x) = \langle \widetilde{\alpha}(x), u \rangle + Q_0(x)$, and set $h := f + Q_0$. For every $x \in S$,
$$(\Delta_x h)(u) = g_x(u) + \langle \alpha_x, u \rangle + Q_0(x),$$
which has Hamming distance $\delta_x$ from the constant $c_x + Q_0(x) \in \mathbb{F}_2$. Thus for $x \in S$, letting $v = u + y$ (uniform and independent of $u$),
$$\Pr_{u, y}[(\Delta_x \Delta_y h)(u) = 1] = \Pr_{u, v}[\Delta_x h(u) \neq \Delta_x h(v)] = 2 \delta_x (1 - \delta_x) \le 2 \delta_x \le 6 \delta_x.$$
For $x \notin S$, we have $\delta_x \ge 1/6$, so trivially $\Pr_{u, y}[(\Delta_x \Delta_y h)(u) = 1] \le 1 \le 6 \delta_x$. Averaging over all $x \in \mathbb{F}_2^n$ yields $\eta(h) \le 6 \mathbb{E}_x[\delta_x] \le 6 \rho$. By Step A applied to $h$, there exists an affine-linear function $L$ with $\delta(h, L) \le \eta(h) \le 6 \rho$. Setting $Q := Q_0 + L \in \mathrm{RM}(n, 2)$ gives $\delta(f, Q) = \delta(h, L) \le 6 \rho$. $\square$

### Lemma 6 (Random Alternating Submatrix Rank Bound)
Let $B$ be an alternating bilinear form on $\mathbb{F}_2^n$ of rank $2R \ge 2k + 2$ ($k \ge 0$). Set $r := 2k + 8$, sample $x_1, \dots, x_r \sim \mathrm{Unif}(\mathbb{F}_2^n)$ independently, and let $M \in \mathrm{Alt}_r(\mathbb{F}_2)$ have entries $M_{ij} := B(x_i, x_j)$. Then
$$\mathbb{E}\!\left[|\ker(M)|\right] = 1 + (2^r - 1)\left(2^{-2R} + (1 - 2^{-2R}) 2^{-(r-1)}\right) < 67,$$
and consequently $\Pr[\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k] < \frac{67}{256}$.

#### Proof
Write $B(x, y) = \omega(\pi(x), \pi(y))$ where $\pi : \mathbb{F}_2^n \to \mathbb{F}_2^{2R}$ is a surjective linear map with $\ker(\pi) = \ker(B)$ and $\omega$ is a non-degenerate alternating bilinear form on $\mathbb{F}_2^{2R}$. Then $y_i := \pi(x_i) \in \mathbb{F}_2^{2R}$ ($1 \le i \le r$) are i.i.d. uniform, and $M_{ij} = \omega(y_i, y_j)$.

Fix any nonzero $c \in \mathbb{F}_2^r \setminus \{0\}$ and choose $i_0 \in [r]$ with $c_{i_0} = 1$. Set $z := \sum_{i=1}^r c_i y_i$. The tuple $(z, (y_j)_{j \neq i_0})$ is an invertible linear image of $(y_1, \dots, y_r)$, so $z$ and $\{y_j : j \neq i_0\}$ are mutually independent and uniformly distributed in $\mathbb{F}_2^{2R}$. Now $c \in \ker(M)$ iff $\omega(z, y_j) = 0$ for all $j \in [r]$. Since $y_{i_0} = z + \sum_{j \neq i_0} c_j y_j$ and $\omega(z, z) = 0$, the condition $\omega(z, y_j) = 0$ for all $j \neq i_0$ automatically implies $\omega(z, y_{i_0}) = 0$. Conditioning on whether $z = 0$ (probability $2^{-2R}$) or $z \neq 0$ (in which case $y \mapsto \omega(z, y)$ is a nonzero linear functional on $\mathbb{F}_2^{2R}$, so each $\omega(z, y_j)$ is independently uniform in $\mathbb{F}_2$):
$$\Pr[c \in \ker(M)] = 2^{-2R} + (1 - 2^{-2R}) 2^{-(r-1)}.$$
Summing over all $c \in \mathbb{F}_2^r$ (including $c = 0$, always in $\ker(M)$) gives the exact identity
$$\mathbb{E}[|\ker(M)|] = 1 + (2^r - 1)\left(2^{-2R} + (1 - 2^{-2R}) 2^{-(r-1)}\right) < 1 + 2^{r - 2R} + 2 = 3 + 2^{r - 2R}.$$
Since $r = 2k + 8$ and $2R \ge 2k + 2$, we have $r - 2R \le 6$, so $\mathbb{E}[|\ker(M)|] < 3 + 64 = 67$. If $\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k$, then $\dim \ker(M) = r - \operatorname{rank}_{\mathbb{F}_2}(M) \ge 8$, so $|\ker(M)| \ge 2^8 = 256$. By Markov's inequality,
$$\Pr[\operatorname{rank}_{\mathbb{F}_2}(M) \le 2k] = \Pr[|\ker(M)| \ge 256] < \frac{67}{256}. \qquad \square$$

---

## 5. Proofs of Theorem 1 and Theorem 2

### Proof of Theorem 1
Part 1 is Lemma 1(3). Part 3 is Lemma 3. Part 4 is Lemma 4(3). It remains to prove Part 2.

Fix $k \ge 0$, $n \ge 1$, and $\varepsilon \in (0, 1)$. Set
$$r := 2k + 8, \qquad m_k := 1 + r + \binom{r}{2} = \frac{r(r+1)}{2} + 1 = 2k^2 + 17k + 37, \qquad \delta := \min\!\left(\frac{\varepsilon}{2},\; \frac{1}{20 m_k}\right), \qquad T_1 := \left\lceil \frac{7}{\delta} \right\rceil.$$
Define the **non-adaptive** algorithm `Test_k(f, eps)` as follows:
1. *(Degree-2 test)* Independently for $t = 1, \dots, T_1$, sample $u^{(t)}, x^{(t)}, y^{(t)}, z^{(t)} \sim \mathrm{Unif}(\mathbb{F}_2^n)$ and query $f$ on the $8$ points $\{u^{(t)} + a x^{(t)} + b y^{(t)} + c z^{(t)} : a, b, c \in \{0,1\}\}$.
2. *(Bilinear rank test)* Sample $u, x_1, \dots, x_r \sim \mathrm{Unif}(\mathbb{F}_2^n)$ independently, and query $f$ on the $m_k$ points
   $$W := \{u\} \cup \{u + x_i : 1 \le i \le r\} \cup \{u + x_i + x_j : 1 \le i < j \le r\}.$$
   Form the $r \times r$ alternating matrix $\widehat{M} \in \mathrm{Alt}_r(\mathbb{F}_2)$ with $\widehat{M}_{ii} = 0$ and $\widehat{M}_{ij} := f(u + x_i + x_j) + f(u + x_i) + f(u + x_j) + f(u) \pmod 2$ for $i \neq j$.
3. *(Decision)* Accept if and only if $(\Delta_{x^{(t)}} \Delta_{y^{(t)}} \Delta_{z^{(t)}} f)(u^{(t)}) = 0$ for all $1 \le t \le T_1$ **and** $\operatorname{rank}_{\mathbb{F}_2}(\widehat{M}) \le 2k$.

- **Query complexity:** Clearly `Test_k` is non-adaptive and makes at most $q_k(\varepsilon) = 8 T_1 + m_k = O(k^2 + 1/\varepsilon)$ queries. At $\varepsilon = 1/4$, since $m_k \ge 37$, $\frac{1}{20 m_k} \le \frac{1}{740} < \frac{1}{8} = \frac{\varepsilon}{2}$, so $\delta = \frac{1}{20 m_k}$, $7/\delta = 140 m_k \in \mathbb{Z}^+$, and $q_k(1/4) = 8 \cdot 140 m_k + m_k = 1121 m_k = 2242 k^2 + 19057 k + 41477$.
- **Completeness (one-sided):** Suppose $f \in \mathcal{P}_{k, n}$. By Lemma 1(1), every 3-cube test returns $0$, and $\widehat{M}_{ij} = (\Delta_{x_i} \Delta_{x_j} f)(u) = B_f(x_i, x_j)$ for all $i, j$. Thus $\widehat{M} = X^T M_{B_f} X$ (where $X \in \mathbb{F}_2^{n \times r}$ has columns $x_1, \dots, x_r$), so $\operatorname{rank}_{\mathbb{F}_2}(\widehat{M}) \le \operatorname{rank}_{\mathbb{F}_2}(B_f) \le 2k$. Hence `Test_k` accepts with probability $1$.
- **Soundness:** Suppose $\delta(f, \mathcal{P}_{k, n}) \ge \varepsilon$.
  - *Case 1: $\delta(f, \mathrm{RM}(n, 2)) \ge \delta$.* Since $m_k \ge 37$, $\delta \le \frac{1}{740}$, so $\frac{\delta}{6} \le \frac{1}{4440} < \frac{1}{25}$. By Lemma 5, each independent 3-cube test rejects with probability at least $\delta/6$. Using $1 - t \le e^{-t}$ and the exact rational Taylor lower bound
    $$e^{7/6} > 1 + \frac{7}{6} + \frac{(7/6)^2}{2} + \frac{(7/6)^3}{6} = \frac{4033}{1296} > 3,$$
    the probability that all $T_1 \ge 7/\delta$ rounds accept is at most
    $$\left(1 - \frac{\delta}{6}\right)^{T_1} \le \left(1 - \frac{\delta}{6}\right)^{7/\delta} \le e^{-7/6} < \frac{1296}{4033} < \frac{1}{3}.$$
    Thus `Test_k` rejects with probability $> 2/3$.
  - *Case 2: $\delta(f, \mathrm{RM}(n, 2)) < \delta$.* Choose $Q \in \mathrm{RM}(n, 2)$ with $\delta(f, Q) < \delta \le \varepsilon/2$. Since $\delta(f, \mathcal{P}_{k, n}) \ge \varepsilon$, we have $Q \notin \mathcal{P}_{k, n}$, so by Lemma 1(2) we must have $\operatorname{rank}_{\mathbb{F}_2}(B_Q) \ge 2k + 2$ (which also forces $n \ge 2k + 2$). In Step 2, because $u \sim \mathrm{Unif}(\mathbb{F}_2^n)$ is independent of $(x_1, \dots, x_r)$, each of the $m_k$ query points $u$, $u + x_i$, and $u + x_i + x_j$ is marginally uniformly distributed on $\mathbb{F}_2^n$. By the union bound,
    $$\Pr\big[\exists w \in W : f(w) \neq Q(w)\big] \le m_k \cdot \delta(f, Q) < m_k \cdot \frac{1}{20 m_k} = \frac{1}{20}.$$
    On the event that $f$ agrees with $Q$ on all of $W$, we have $\widehat{M}_{ij} = (\Delta_{x_i} \Delta_{x_j} Q)(u) = B_Q(x_i, x_j)$ for all $i, j$. By Lemma 6, this matrix has rank $\le 2k$ with probability $< \frac{67}{256}$. By the union bound, Step 2 accepts with probability strictly less than
    $$\frac{67}{256} + \frac{1}{20} = \frac{399}{1280} < \frac{1}{3} \qquad (3 \times 399 = 1197 < 1280).$$
    Hence `Test_k` rejects with probability $> 2/3$.

Finally, comparing Parts 2, 3, and 4 at $\varepsilon = 1/4$: for every $k \ge 1$ and $n \ge 2k + 6$, `Test_k` uses $q_k(1/4) = 1121(2k^2 + 17k + 37) = \Theta(k^2)$ queries, whereas every canonical tester requires at least $2^{2k} = 2^{\Omega(\sqrt{q_k(1/4)})}$ queries (two-sided) and $2^{2k+2}$ queries (one-sided). (Explicitly, already at $k = 10$, $q_{10}(1/4) = 456{,}247 < 1{,}048{,}576 = 2^{20}$.) No polynomial $C q^c$ (indeed no $2^{o(\sqrt{q})}$) bounds $2^{2k}$ in terms of $q_k(1/4)$ as $k \to \infty$. $\square$

### Proof of Theorem 2
1. For each fixed $n \ge 1$, $\mathcal{P}^*_n = \mathcal{P}_{\lfloor n/4 \rfloor, n}$. Any affine map $A : \mathbb{F}_2^n \to \mathbb{F}_2^n$ preserves the ambient dimension $n$, so Lemma 1(3) (with $m = n$ and $k = \lfloor n/4 \rfloor$) gives $f \in \mathcal{P}^*_n \implies f \circ A \in \mathcal{P}^*_n$. Thus $\mathcal{P}^*$ is linear-invariant (under all singular and invertible linear maps) and affine-invariant.
2. On input $n \ge 1$ and $\varepsilon \in (0, 1)$, running `Test_{\lfloor n/4 \rfloor}` from Theorem 1(2) gives a one-sided non-adaptive tester for $\mathcal{P}^*$ with query complexity $q(n, \varepsilon) = O(\lfloor n/4 \rfloor^2 + 1/\varepsilon) = O(n^2 + 1/\varepsilon)$, and $q(n, 1/4) = O(n^2)$.
3. Let $n \ge 12$ and $k := \lfloor n/4 \rfloor \ge 3$. Then $n - 2k = n - 2\lfloor n/4 \rfloor \ge \lceil n/2 \rceil \ge 6$, so $n \ge 2k + 6$. By Lemma 4(3), any two-sided §6 canonical tester for $\mathcal{P}^*$ at any $\varepsilon \in (0, 1/4]$ requires $d(n, \varepsilon) \ge 2k = 2 \lfloor n/4 \rfloor$, hence query complexity at least $2^{2\lfloor n/4 \rfloor} = 2^{\Omega(n)} = 2^{\Omega(\sqrt{q(n, 1/4)})}$. $\square$
