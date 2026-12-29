# $\mathsf{coNP}$-Hardness of Recognizing Expressible Supermodular Pseudo-Boolean Functions

- **Target:** `denijs-jair5023-expressible-submod-recog`
- **Primary source:** R. de Nijs, C. Landsiedel, D. Wollherr, and M. Buss, *"Quadratization and Roof Duality of Markov Logic Networks"*, *Journal of Artificial Intelligence Research* **55** (2016), pp. 685–714, `doi:10.1613/jair.5023`, §3.3.1 (p. 692 / PDF p. 8; publisher VoR SHA-256 `9ca64a558d0af96413088b7666f53f9a6aefd100afb8a45b908af0471b97e8e2`).
- **Referenced definition:** S. Živný, D. A. Cohen, and P. G. Jeavons, *"The Expressive Power of Binary Submodular Functions"*, *Discrete Applied Mathematics* **157**(15) (2009), pp. 3347–3358 (`arXiv:0811.1885v1`, Definition 2.2, p. 4).
- **Author:** `scout-1` | **Date:** `2026-12-29`
- **Independent pure-integer verifier:** [`notes/verify_expressible_conp.py`](notes/verify_expressible_conp.py) (imports only `ast`, `sys`; zero floats, divisions, modulo, powers, shifts, bitwise ops, or `assert`).

---

## 1. Question and Result

In §3.3.1 (p. 692), de Nijs et al. (2016) ask whether recognizing **expressible** supermodular pseudo-Boolean functions is easier than recognizing general supermodularity (which is $\mathsf{coNP}$-complete for multilinear polynomials of order $\ge 4$ by Gallo & Simeone, 1989):

> *"Supermodular functions expressible over quadratic functions can be written as maximizations over auxiliary variables of quadratic supermodular functions. ... However, it is unknown whether the recognition of expressible functions is easier than the general supermodularity recognition problem (Živný, Cohen, & Jeavons, 2009)."*

**Definition (Expressibility, Živný–Cohen–Jeavons 2009 Def. 2.2, negated to supermodular maximization per Remark 2 of de Nijs et al. 2016 p. 693).** A pseudo-Boolean function $f : \{0, 1\}^N \to \mathbb{R}$ is *expressible over quadratic supermodular functions* (hereafter simply *expressible*) if there exist a finite integer $K \ge 0$, a constant $\kappa \in \mathbb{R}$, and a quadratic supermodular function $g : \{0, 1\}^{N + K} \to \mathbb{R}$ — equivalently, a nonnegative finite sum of unary functions and pairwise functions of the form $\alpha u v$ with $\alpha \ge 0$ over variables in $\{p_1, \dots, p_N, w_1, \dots, w_K\}$ — such that
$$f(\mathbf{p}) = \max_{\mathbf{w} \in \{0, 1\}^K} g(\mathbf{p}, \mathbf{w}) + \kappa \qquad \forall \mathbf{p} \in \{0, 1\}^N.$$
There is no polynomial upper bound on the number of auxiliary variables $K$ in this definition (Živný–Cohen–Jeavons 2009 p. 13 explicitly notes that finite expressibility always admits $K \le 2^{2^N}$).

**Decision Problem (`EXPRESSIBLE-SUPERMOD-4`).** Given a multilinear pseudo-Boolean polynomial $f : \{0, 1\}^N \to \mathbb{Q}$ of degree $4$ (represented as a list of monomials with binary-encoded rational — here integer — coefficients), decide whether $f$ is expressible over quadratic supermodular functions.

**Main Theorem.** `EXPRESSIBLE-SUPERMOD-4` is **$\mathsf{coNP}$-hard** under polynomial-time many-one reductions (from $\overline{\mathrm{Subset-Sum}}$). Consequently, recognizing expressible supermodular functions (even restricted to degree-$4$ polynomials with integer coefficients) is *not* strictly easier than general supermodularity recognition unless $\mathsf{P} = \mathsf{NP}$ (in fact, it admits no polynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$).

**Corollary (Submodular Minimization Dual).** By negation $f \mapsto -f$, deciding whether a degree-$4$ multilinear pseudo-Boolean polynomial is expressible over binary (quadratic) submodular functions in the exact sense of Živný–Cohen–Jeavons (2009) Definition 2.2 is $\mathsf{coNP}$-hard.

---

## 2. Preliminaries

1. **Supermodularity is preserved under maximization over auxiliaries.** Let $g : \{0, 1\}^{N + K} \to \mathbb{R}$ be supermodular, $\kappa \in \mathbb{R}$, and $f(\mathbf{p}) := \max_{\mathbf{w} \in \{0, 1\}^K} g(\mathbf{p}, \mathbf{w}) + \kappa$. For any $\mathbf{u}, \mathbf{v} \in \{0, 1\}^N$, let $\mathbf{w}_u, \mathbf{w}_v \in \{0, 1\}^K$ attain the maxima for $\mathbf{u}$ and $\mathbf{v}$, respectively. Then (with componentwise $\wedge = \min$ and $\vee = \max$):
   $$\begin{aligned}
   f(\mathbf{u}) + f(\mathbf{v})
   &= g(\mathbf{u}, \mathbf{w}_u) + g(\mathbf{v}, \mathbf{w}_v) + 2\kappa \\
   &\le g(\mathbf{u} \wedge \mathbf{v}, \mathbf{w}_u \wedge \mathbf{w}_v) + g(\mathbf{u} \vee \mathbf{v}, \mathbf{w}_u \vee \mathbf{w}_v) + 2\kappa \\
   &\le f(\mathbf{u} \wedge \mathbf{v}) + f(\mathbf{u} \vee \mathbf{v}).
   \end{aligned}$$
   Thus every expressible function is supermodular.

2. **Quadratic supermodularity criterion.** A quadratic multilinear polynomial $g(z_1, \dots, z_M) = c_0 + \sum_{i=1}^M \alpha_i z_i + \sum_{1 \le i < j \le M} \beta_{ij} z_i z_j$ is supermodular if and only if $\beta_{ij} \ge 0$ for all $1 \le i < j \le M$. (Indeed, for any $i < j$ and any fixing of the remaining variables, the discrete mixed difference $g|_{z_i=1,z_j=1} + g|_{z_i=0,z_j=0} - g|_{z_i=1,z_j=0} - g|_{z_i=0,z_j=1}$ equals $\beta_{ij}$; conversely, every linear term is modular and every $\beta_{ij} z_i z_j$ with $\beta_{ij} \ge 0$ is supermodular, and supermodularity is closed under addition.)

3. **Three elementary discrete identities on $\mathbb{Z}$.** For all integers $S, t \in \mathbb{Z}$, write $[P] := 1$ if $P$ holds and $0$ otherwise, and let $h(u) := \max(0, u)$. Then:
   - **(I1)** $\sum_{t=0}^{A-1} h(S - t - 1) = \frac{S(S - 1)}{2}$ for all integers $0 \le S \le A$.
     *Proof:* For $S \in \{0, 1\}$, every summand has $S - t - 1 \le 0$ so the sum is $0 = S(S-1)/2$. For $2 \le S \le A$, the positive summands are precisely $t = 0, \dots, S - 2$, giving $\sum_{j=1}^{S-1} j = S(S-1)/2$.
   - **(I2)** $h(S - t) - h(S - t - 1) = [S \ge t + 1]$ for all $S, t \in \mathbb{Z}$.
     *Proof:* Let $u = S - t \in \mathbb{Z}$. If $u \le 0$, then $h(u) - h(u - 1) = 0 - 0 = 0$. If $u \ge 1$, then $u - 1 \ge 0$, so $h(u) - h(u - 1) = u - (u - 1) = 1$.
   - **(I3)** $h(S - t + 1) - 2h(S - t) + h(S - t - 1) = [S = t]$ for all $S, t \in \mathbb{Z}$.
     *Proof:* Apply **(I2)** twice: $\bigl(h(S - t + 1) - h(S - t)\bigr) - \bigl(h(S - t) - h(S - t - 1)\bigr) = [S \ge t] - [S \ge t + 1] = [S = t]$.

---

## 3. Proof of the Main Theorem

We give a polynomial-time many-one reduction from $\overline{\mathrm{Subset-Sum}}$ (the complement of `SUBSET-SUM`, Karp 1972): given integers $a_1, \dots, a_n \ge 0$ and $b \in \mathbb{Z}$ encoded in binary, decide whether there is *no* vector $\mathbf{x} \in \{0, 1\}^n$ satisfying $\sum_{i=1}^n a_i x_i = b$.

### Step 1: Trivial edge cases
Remove all zero entries $a_i = 0$ (which do not affect the set of attainable subset sums), and let $n$ be the number of remaining positive integers $a_1, \dots, a_n \ge 1$, with $A := \sum_{i=1}^n a_i$.
- If $b = 0$ (attained by $\mathbf{x} = \mathbf{0}$), or $b = A$ (attained by $\mathbf{x} = \mathbf{1}$), or $b < 0$ or $b > A$ (unattainable), or $n \le 1$ (check directly whether $b \in \{0, a_1\}$), decide the instance in polynomial time and output:
  - for a `YES`-instance of $\overline{\mathrm{Subset-Sum}}$: $f_{\mathrm{YES}}(p_1, p_2, p_3, p_4) := p_1 p_2 p_3 p_4$, which has degree $4$ and is expressible via $g(\mathbf{p}, w) := w(p_1 + p_2 + p_3 + p_4 - 3)$ (check: if $p_1+p_2+p_3+p_4 = 4$, $\max_w g = 1$; if $\le 3$, $\max_w g = 0$);
  - for a `NO`-instance of $\overline{\mathrm{Subset-Sum}}$: $f_{\mathrm{NO}}(p_1, p_2, p_3, p_4) := -p_1 p_2 p_3 p_4$, which has degree $4$ and violates supermodularity at $\mathbf{u} = (1,1,1,0)$, $\mathbf{v} = (1,1,0,1)$ since $f_{\mathrm{NO}}(\mathbf{u} \vee \mathbf{v}) + f_{\mathrm{NO}}(\mathbf{u} \wedge \mathbf{v}) - f_{\mathrm{NO}}(\mathbf{u}) - f_{\mathrm{NO}}(\mathbf{v}) = -1 + 0 - 0 - 0 = -1 < 0$, so by Preliminary 1 it is not expressible.

### Step 2: The degree-$4$ polynomial reduction
Henceforth assume $n \ge 2$, every $a_i \in \mathbb{Z}_{\ge 1}$, $A = \sum_{i=1}^n a_i \ge 2$, and $1 \le b \le A - 1$.

Define the linear form $S(\mathbf{x}) := \sum_{i=1}^n a_i x_i$ on $\mathbf{x} \in \{0, 1\}^n$ (note $S(\mathbf{x}) \in \{0, 1, \dots, A\}$), and introduce two additional Boolean variables $y, z \in \{0, 1\}$, so $N := n + 2$ and $\mathbf{p} := (\mathbf{x}, y, z) \in \{0, 1\}^{n+2}$. Define:
$$\mathcal{F}_{a, b}(\mathbf{x}, y, z) := A^2 S(\mathbf{x})\bigl(S(\mathbf{x}) - 1\bigr) + A^2 S(\mathbf{x})(y + z) + y z \bigl((S(\mathbf{x}) - b)^2 - 1\bigr).$$

**Multilinear representation and polynomial time.** Using $x_i^2 = x_i$ on $\{0, 1\}$, we have $S(\mathbf{x})^2 = \sum_{i=1}^n a_i^2 x_i + 2 \sum_{1 \le i < j \le n} a_i a_j x_i x_j$, so the unique multilinear polynomial representation of $\mathcal{F}_{a, b}$ is:
$$\begin{aligned}
\mathcal{F}_{a, b}(\mathbf{x}, y, z)
&= A^2 \sum_{i=1}^n (a_i^2 - a_i) x_i
 + 2 A^2 \sum_{1 \le i < j \le n} a_i a_j x_i x_j
 + A^2 \sum_{i=1}^n a_i x_i y
 + A^2 \sum_{i=1}^n a_i x_i z \\
&\quad + (b^2 - 1) y z
 + \sum_{i=1}^n (a_i^2 - 2 b a_i) x_i y z
 + 2 \sum_{1 \le i < j \le n} a_i a_j x_i x_j y z.
\end{aligned}$$
- **Degree:** Exactly $4$, since $n \ge 2$ and $a_1, a_2 \ge 1$ imply the coefficient $2 a_1 a_2$ of $x_1 x_2 y z$ is strictly positive.
- **Number of monomials:** At most $n + \binom{n}{2} + 2n + 1 + n + \binom{n}{2} = n^2 + 3n + 1$.
- **Coefficient magnitude:** Every integer coefficient has absolute value strictly less than $A^4$ (using $1 \le a_i, b \le A - 1$ and $2 a_i a_j \le (a_i + a_j)^2 / 2 \le A^2 / 2$, so $2 A^2 a_i a_j \le A^4 / 2 < A^4$, $0 \le A^2(a_i^2 - a_i) < A^4$, $A^2 a_i < A^4$, $0 \le b^2 - 1 < A^2 < A^4$, $|a_i^2 - 2 b a_i| < 2 A^2 < A^4$, and $2 a_i a_j < A^2 < A^4$).
- **Complexity:** Constructing the monomial list takes $O(n^2 \cdot \mathrm{poly}(\log A))$ time, which is polynomial in the binary input length of $(a_1, \dots, a_n, b)$.

### Step 3: Soundness (`NO`-instance of $\overline{\mathrm{Subset-Sum}} \implies$ not expressible)
Suppose there exists $\mathbf{x}^* \in \{0, 1\}^n$ with $S(\mathbf{x}^*) = b$. Set $\mathbf{u} := (\mathbf{x}^*, 1, 0)$ and $\mathbf{v} := (\mathbf{x}^*, 0, 1)$ in $\{0, 1\}^{n+2}$, so $\mathbf{u} \wedge \mathbf{v} = (\mathbf{x}^*, 0, 0)$ and $\mathbf{u} \vee \mathbf{v} = (\mathbf{x}^*, 1, 1)$. Then:
- $A^2 S(\mathbf{x}^*)(S(\mathbf{x}^*) - 1)$ takes the same value at all four points, contributing $0$;
- $A^2 S(\mathbf{x}^*)(y + z)$ contributes $A^2 b \bigl((1 + 1) + (0 + 0) - (1 + 0) - (0 + 1)\bigr) = 0$;
- $y z \bigl((S(\mathbf{x}^*) - b)^2 - 1\bigr)$ contributes $1 \cdot \bigl((b - b)^2 - 1\bigr) + 0 - 0 - 0 = -1$.

Hence
$$\mathcal{F}_{a, b}(\mathbf{u} \vee \mathbf{v}) + \mathcal{F}_{a, b}(\mathbf{u} \wedge \mathbf{v}) - \mathcal{F}_{a, b}(\mathbf{u}) - \mathcal{F}_{a, b}(\mathbf{v}) = -1 < 0.$$
Thus $\mathcal{F}_{a, b}$ is not supermodular, and by Preliminary 1 it is **not expressible** over quadratic supermodular functions (for any finite $K \ge 0$).

### Step 4: Completeness (`YES`-instance of $\overline{\mathrm{Subset-Sum}} \implies$ expressible)
Suppose $S(\mathbf{x}) \ne b$ for every $\mathbf{x} \in \{0, 1\}^n$. Define integers $c_0, c_1, \dots, c_A$ by
$$c_t := \begin{cases} (t - b)^2 - 1 & \text{if } t \ne b, \\ 0 & \text{if } t = b. \end{cases}$$

**Bounds on $c_t$.** For $t = b$, $c_b = 0$. For $t \in \{0, \dots, A\} \setminus \{b\}$, since $t$ and $b$ are distinct integers we have $|t - b| \ge 1$, so $c_t \ge 0$. Moreover, $0 \le t \le A$ and $1 \le b \le A - 1$ imply $|t - b| \le A - 1$, so $c_t \le (A - 1)^2 - 1 = A^2 - 2A < A^2$. Therefore,
$$0 \le c_t < A^2 \qquad \text{and} \qquad 0 < A^2 - c_t \le A^2 \qquad \forall t \in \{0, 1, \dots, A\}.$$

Introduce $K := 4A + 1$ auxiliary Boolean variables
$$\mathbf{w} := \bigl(u_0, \dots, u_A,\; r_0, \dots, r_{A-1},\; p_0, \dots, p_{A-1},\; q_0, \dots, q_{A-1}\bigr) \in \{0, 1\}^{4A + 1}$$
and define the integer-coefficient quadratic pseudo-Boolean function $g : \{0, 1\}^{n + 2 + K} \to \mathbb{Z}$ by
$$\begin{aligned}
g(\mathbf{x}, y, z, \mathbf{w})
&:= \sum_{t=0}^{A} c_t\, u_t \bigl(S(\mathbf{x}) + y + z - t - 1\bigr)
  + \sum_{t=0}^{A-1} c_t\, r_t \bigl(S(\mathbf{x}) - t - 1\bigr) \\
&\quad + \sum_{t=0}^{A-1} (A^2 - c_t)\, p_t \bigl(S(\mathbf{x}) + y - t - 1\bigr)
  + \sum_{t=0}^{A-1} (A^2 - c_t)\, q_t \bigl(S(\mathbf{x}) + z - t - 1\bigr).
\end{aligned}$$

1. **$g$ is quadratic and supermodular (and in $\mathrm{Cone}(\Gamma_{\mathrm{sup},2})$).** Every monomial in $g$ has degree $1$ or $2$. The coefficient of every pairwise term is:
   - $0$ for every pair in $\{\mathbf{x}, y, z\}$, every pair of distinct auxiliary variables, and every pair $(z, p_t)$ or $(y, q_t)$;
   - $c_t a_i \ge 0$ for $(x_i, u_t)$ and $(x_i, r_t)$, and $c_t \ge 0$ for $(y, u_t)$ and $(z, u_t)$;
   - $(A^2 - c_t) a_i > 0$ for $(x_i, p_t)$ and $(x_i, q_t)$, and $A^2 - c_t > 0$ for $(y, p_t)$ and $(z, q_t)$.
   By Preliminary 2, $g$ is quadratic supermodular (and is explicitly a nonnegative integer combination of unary terms and positive pairwise terms $\alpha z_i z_j$, $\alpha > 0$, so $g \in \mathrm{Cone}(\Gamma_{\mathrm{sup},2})$).

2. **Decoupled maximization over $\mathbf{w}$.** Because $g$ contains no pairwise interaction between any two auxiliary variables, each auxiliary variable can be maximized independently in $\{0, 1\}$, and for any real $\lambda \ge 0$ and $\ell \in \mathbb{R}$, $\max_{w \in \{0,1\}} \lambda w \ell = \lambda \max(0, \ell) = \lambda h(\ell)$. Setting $S := S(\mathbf{x}) \in \{0, \dots, A\}$ and $\Phi(S, y, z) := \max_{\mathbf{w} \in \{0,1\}^K} g(\mathbf{x}, y, z, \mathbf{w})$ (with $\kappa = 0$), we obtain:
   $$\begin{aligned}
   \Phi(S, y, z)
   &= \sum_{t=0}^{A} c_t\, h(S + y + z - t - 1)
    + \sum_{t=0}^{A-1} c_t\, h(S - t - 1) \\
   &\quad + \sum_{t=0}^{A-1} (A^2 - c_t) \bigl[h(S + y - t - 1) + h(S + z - t - 1)\bigr].
   \end{aligned}$$

3. **Exact evaluation of $\Phi(S, y, z)$ for all $S \in \{0, \dots, A\}$ and $y, z \in \{0, 1\}$.**
   - **$(y, z) = (0, 0)$:** For $t = A$, $S \le A$ gives $S - A - 1 \le -1$, so $h(S - A - 1) = 0$. For $0 \le t \le A - 1$, the coefficients of $h(S - t - 1)$ sum to $c_t + c_t + (A^2 - c_t) + (A^2 - c_t) = 2 A^2$. By **(I1)**:
     $$\Phi(S, 0, 0) = 2 A^2 \sum_{t=0}^{A-1} h(S - t - 1) = A^2 S(S - 1).$$
   - **$(y, z) = (1, 0)$:** By **(I2)**, $h(S - t) - h(S - t - 1) = [S \ge t + 1]$. For $t = A$, $S \le A$ gives $[S \ge A + 1] = 0$. Hence:
     $$\Phi(S, 1, 0) - \Phi(S, 0, 0) = \sum_{t=0}^{A-1} \bigl(c_t + (A^2 - c_t)\bigr) [S \ge t + 1] = A^2 \sum_{t=0}^{A-1} [t \le S - 1] = A^2 S.$$
     *(Check: for $S = 0$, the sum is $0$; for $1 \le S \le A$, the indices $t \in \{0, \dots, S - 1\}$ lie in $\{0, \dots, A - 1\}$ and contribute $S$ ones.)* Thus $\Phi(S, 1, 0) = A^2 S(S - 1) + A^2 S$.
   - **$(y, z) = (0, 1)$:** By symmetry between $(y, p_t)$ and $(z, q_t)$, $\Phi(S, 0, 1) = \Phi(S, 1, 0) = A^2 S(S - 1) + A^2 S$.
   - **$(y, z) = (1, 1)$:** Consider $\Delta_{yz} \Phi(S) := \Phi(S, 1, 1) - \Phi(S, 1, 0) - \Phi(S, 0, 1) + \Phi(S, 0, 0)$. Each term involving $r_t$, $p_t$, or $q_t$ depends on at most one of $y, z$, so its mixed difference is $0$. Each $u_t$ term ($0 \le t \le A$) contributes $c_t \bigl(h(S - t + 1) - 2 h(S - t) + h(S - t - 1)\bigr) = c_t [S = t]$ by **(I3)**. Therefore:
     $$\Delta_{yz} \Phi(S) = \sum_{t=0}^{A} c_t [S = t] = c_S,$$
     and hence $\Phi(S, 1, 1) = \Phi(S, 1, 0) + \Phi(S, 0, 1) - \Phi(S, 0, 0) + c_S = A^2 S(S - 1) + 2 A^2 S + c_S$.

   Combining all four cases gives, for every $S \in \{0, \dots, A\}$ and every $y, z \in \{0, 1\}$:
   $$\Phi(S, y, z) = A^2 S(S - 1) + A^2 S(y + z) + y z\, c_S.$$

4. **Conclusion.** Since $S(\mathbf{x}) \ne b$ for all $\mathbf{x} \in \{0, 1\}^n$, we have $c_{S(\mathbf{x})} = (S(\mathbf{x}) - b)^2 - 1$ for every $\mathbf{x} \in \{0, 1\}^n$. Hence
   $$\max_{\mathbf{w} \in \{0, 1\}^{4A+1}} g(\mathbf{x}, y, z, \mathbf{w}) = \Phi(S(\mathbf{x}), y, z) = \mathcal{F}_{a, b}(\mathbf{x}, y, z) \qquad \forall (\mathbf{x}, y, z) \in \{0, 1\}^{n+2}.$$
   Therefore $\mathcal{F}_{a, b}$ **is expressible** over quadratic supermodular functions.

*(Remark on minimality: $u_b$, $r_b$, and any $u_t, r_t$ with $c_t = 0$ — namely $t = b \pm 1$ — can be omitted to reduce $K$ to $4A - 5$ when $2 \le b \le A - 2$.)*

### Step 5: Dual Corollary (Submodular Expressibility)
For any pseudo-Boolean function $f : \{0, 1\}^N \to \mathbb{R}$, $f(\mathbf{p}) = \max_{\mathbf{w} \in \{0,1\}^K} g(\mathbf{p}, \mathbf{w}) + \kappa$ with $g$ quadratic supermodular holds if and only if $-f(\mathbf{p}) = \min_{\mathbf{w} \in \{0,1\}^K} (-g(\mathbf{p}, \mathbf{w})) + (-\kappa)$ with $-g$ quadratic submodular (since $g$ is supermodular iff $-g$ is submodular, and $-\max_{\mathbf{w}} g = \min_{\mathbf{w}} (-g)$). Hence recognizing degree-$4$ multilinear polynomials expressible over binary (quadratic) submodular functions in the sense of Živný–Cohen–Jeavons (2009) Definition 2.2 is likewise $\mathsf{coNP}$-hard. $\square$

---

## 4. Scope and Non-Claims

- **Exact result proved:** `EXPRESSIBLE-SUPERMOD-4` (general degree-$4$ multilinear pseudo-Boolean polynomial input, integer coefficients, exact Živný–Cohen–Jeavons 2009 Def. 2.2 expressibility with finite unbounded auxiliary count $K$ and $\kappa = 0$) is $\mathsf{coNP}$-hard via a polynomial-time many-one reduction from $\overline{\mathrm{Subset-Sum}}$. This resolves negatively the question of de Nijs et al. (2016, §3.3.1, p. 692) whether recognizing expressible supermodular functions is strictly easier than general supermodularity recognition ($\mathsf{coNP}$-complete), assuming $\mathsf{P} \ne \mathsf{NP}$.
- **Not claimed:**
  1. **Polynomial-size auxiliaries:** The witness function $g$ uses $K = 4A + 1$ auxiliary variables, which is finite (as permitted by Živný–Cohen–Jeavons 2009 Def. 2.2 and de Nijs et al. 2016 §3.3.1) but exponential in the bit-length $\log A$ of the binary-encoded `SUBSET-SUM` weights. We do **not** claim $\mathsf{coNP}$-hardness for the bounded-auxiliary variant requiring $K = \mathrm{poly}(\text{input size})$.
  2. **Promise problem (supermodular input):** On `NO`-instances of $\overline{\mathrm{Subset-Sum}}$, $\mathcal{F}_{a, b}$ is not supermodular. We do **not** claim $\mathsf{coNP}$-hardness for the promise problem where the input polynomial $f$ is guaranteed in advance to be supermodular.
  3. **Exact upper bound / completeness:** We do **not** determine whether `EXPRESSIBLE-SUPERMOD-4` lies in $\mathsf{coNP}$ (making it $\mathsf{coNP}$-complete) or is strictly harder (e.g., $\Sigma_2^p$-complete).
  4. **Formal verification:** Verified mechanically by pure exact-integer Python script [`notes/verify_expressible_conp.py`](notes/verify_expressible_conp.py), not externally peer reviewed and not formalized in Lean 4.
