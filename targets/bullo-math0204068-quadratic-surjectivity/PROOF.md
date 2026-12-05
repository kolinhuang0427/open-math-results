# Computational Complexity of Surjectivity, Inversion, and Indefiniteness for Vector-Valued Quadratic Forms

**Target:** `targets/bullo-math0204068-quadratic-surjectivity`
**Primary Source:** Francesco Bullo, Jorge Cortés, Andrew D. Lewis, and Sonia Martínez, *"Computational problems for vector-valued quadratic forms"*, `arXiv:math/0204068v1` (MTNS 2002; published in V. D. Blondel and A. Megretski, eds., *Unsolved Problems in Mathematical Systems and Control Theory*, Princeton University Press, 2004, §1 lines 60–79).
**Status Label:** Written proof with exact rational / symbolic verification (`verify.py`, zero floating-point arithmetic); not peer-reviewed.

---

## 1. Verbatim Primary-Source Statement, Conventions, and Summary of Results

### 1.1 Verbatim Problem Statement

From `arXiv:math/0204068v1`, Section 1 (lines 60–79):

> For $\mathbb{R}$-vector spaces $U$ and $V$ we consider a symmetric bilinear map $B\colon U\times U\rightarrow V$. This then defines a quadratic map $Q_B\colon U\rightarrow V$ by $Q_B(u)=B(u,u)$. Corresponding to each $\lambda\in V^*$ is a $\mathbb{R}$-valued quadratic form $\lambda Q_B$ on $U$ defined by $\lambda Q_B(u)=\lambda\cdot Q_B(u)$. $B$ is *definite* if there exists $\lambda\in V^*$ so that $\lambda Q_B$ is positive-definite. $B$ is *indefinite* if for each $\lambda\in V^*$, $\lambda Q_B$ is neither positive nor negative-semidefinite. The problem we consider is as follows.
>
> Given a symmetric bilinear map $B\colon U\times U\rightarrow V$:
> 1. are there necessary and sufficient conditions, checkable in polynomial-time, for determining when $Q_B$ is surjective?
> 2. if $Q_B$ is surjective, given $v\in V$ is there a polynomial-time algorithm for finding a point $u\in Q_B^{-1}(v)$?
> 3. are there necessary and sufficient conditions, checkable in polynomial-time, for determining when $B$ is indefinite?

From Section 3, Proposition 1 (lines 171–183):

> Let $B\colon U\times U\rightarrow V$ be a symmetric bilinear map with $U$ and $V$ finite-dimensional. The following statements hold:
> (i) $B$ is indefinite if and only if $0\in\textup{int}_{\textup{aff}(\textup{image}(Q_B))}(\textup{conv}(\textup{image}(Q_B)))$;
> (ii) $B$ is definite if and only if there exists a hyperplane $P\subset V$ so that $\textup{image}(Q_B)\cap P=\{0\}$ and so that $\textup{image}(Q_B)$ lies on one side of $P$;
> (iii) if $Q_B$ is surjective then $B$ is indefinite.

From Section 4 (lines 244–246), the authors also note the standard full-span standing hypothesis "(here we assume that the image of $B$ spans $V$)."

### 1.2 Input Encoding and Indefiniteness Conventions

Fixing bases $U \cong \mathbb{R}^n$ ($n \ge 1$) and $V \cong \mathbb{R}^m$ ($m \ge 1$), a symmetric bilinear map $B : \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^m$ is uniquely represented by an $m$-tuple of symmetric matrices $(A_1, \dots, A_m) \in (\mathrm{Sym}_n(\mathbb{Q}))^m$ via
$$B(u, w) = (u^T A_1 w, \dots, u^T A_m w), \qquad Q_B(u) = (u^T A_1 u, \dots, u^T A_m u),$$
with rational matrix entries encoded in binary (in fact, all hardness constructions in this proof produce pure integer matrices with small constant entries in $\{-6, -3, -2, -1, 0, 1, 2, 3, 6, 9\}$). We equip $\mathrm{Sym}_n(\mathbb{R})$ with the Frobenius inner product $\langle X, Y \rangle = \mathrm{tr}(XY)$, let $\mathbb{S}_+^n$ and $\mathbb{S}_{++}^n$ denote the cones of symmetric positive semidefinite and symmetric positive definite $n \times n$ matrices, and write $\mathcal{L}_B := \mathrm{span}_{\mathbb{R}}\{A_1, \dots, A_m\} \subseteq \mathrm{Sym}_n(\mathbb{R})$ and $\mathcal{L}_B^\perp := \{X \in \mathrm{Sym}_n(\mathbb{R}) : \mathrm{tr}(A_j X) = 0 \text{ for all } j = 1, \dots, m\}$.

Because the literal phrasing "for each $\lambda \in V^*$" in §1 line 66 omits $\lambda \neq 0$ (as $0 \cdot Q_B \equiv 0$ is trivially both positive and negative semidefinite) and because §3 Proposition 1(i) takes the relative interior in $\mathrm{aff}(\mathrm{image}(Q_B))$, we treat **both** natural readings explicitly:
- **Convention A (Full-span indefiniteness):** For every $\lambda \in V^* \setminus \{0\}$, $\lambda Q_B$ is neither positive nor negative semidefinite. (Equivalently, $\mathrm{span}(\mathrm{image}(Q_B)) = V$ and $0 \in \mathrm{int}_V(\mathrm{conv}(\mathrm{image}(Q_B)))$.)
- **Convention B (Essential / relative-interior indefiniteness, matching Prop. 1(i) and Bullo–Lewis 2005):** $0 \in \mathrm{int}_{\mathrm{aff}(\mathrm{image}(Q_B))}(\mathrm{conv}(\mathrm{image}(Q_B)))$, equivalently for every $\lambda \in V^*$ with $\lambda Q_B \not\equiv 0$, $\lambda Q_B$ is neither positive nor negative semidefinite.

In Theorem 3 we prove that Conventions A and B coincide whenever $A_1, \dots, A_m$ are linearly independent (which holds for **every** map produced by our reductions for Questions 1, 2, and 3) and are polynomial-time many-one ($\le_m^{\mathsf{P}}$) equivalent in full generality.

### 1.3 Summary of Main Results

| Question in `math/0204068` | Main Result Established Here | Answer to Polynomial-Time Question |
|---|---|---|
| **Question 1:** Decide surjectivity of $Q_B : \mathbb{R}^n \to \mathbb{R}^m$ | **Theorem 1:** $\mathsf{NP}$-hard under $\le_m^{\mathsf{P}}$, **even when promised $B$ is full-span and indefinite** (integer matrices in $\{-6,\dots,9\}$). **Theorem 5:** Also $\mathsf{PosSLP}$-hard via $B \mapsto B^{\oplus m}$. Decidable in $\mathsf{EXPTIME}$ ($\forall\exists\mathbb{R}$). | **No**, unless $\mathsf{P} = \mathsf{NP}$ (and unless $\mathsf{PosSLP} \in \mathsf{P}$). |
| **Question 2:** Given promised-surjective $Q_B$ and $v \in V$, find $u \in Q_B^{-1}(v)$ | **Theorem 2:** Any polynomial-time algorithm on promised-surjective $Q_B$ — whether outputting an **exact** preimage, an approximate preimage with **$\ell_2$-value error $\le \frac{1}{2}$**, or an approximate preimage with **$\ell_\infty$-distance-to-fiber error $\le \frac{1}{10}$** — implies $\mathsf{P} = \mathsf{NP}$ (even for fixed $v^* = (\mathbf{0}, 1)$, where an exact binary preimage $u^* \in \{0,1\}^N$ exists). | **No**, unless $\mathsf{P} = \mathsf{NP}$ (for exact or constant-precision approximate inversion). |
| **Question 3:** Decide indefiniteness of $B : \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^m$ | **Theorem 3:** Exact orthogonal duality ($B$ indefinite $\iff B^\perp$ definite $\iff \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n \neq \emptyset$); `INDEFINITE` $\equiv_m^{\mathsf{P}}$ `DEFINITE` $\equiv_m^{\mathsf{P}}$ `STRICT-HOM-SDP-FEAS` $\equiv_m^{\mathsf{P}}$ `co-(HOM-SDP-FEAS)`; both `INDEFINITE` and its complement reduce to exact rational `SDP-FEAS`, lie in $\exists\mathbb{R} \cap \forall\mathbb{R} \subseteq \mathsf{PSPACE}$ and $\mathsf{NP}_{\mathbb{R}} \cap \mathsf{coNP}_{\mathbb{R}}$, and lie in $\mathsf{P}$ for fixed $\dim(U)$ or fixed $\dim(V)$. **Theorem 4:** Unconditionally **$\mathsf{PosSLP}$-hard** under $\le_m^{\mathsf{P}}$ (with integer matrices in $\{-2,-1,0,1,2\}$, self-contained without Ramana's dual). | **No polynomial-time Turing algorithm** unless $\mathsf{PosSLP} \in \mathsf{P}$ (equivalently $\mathsf{P}_{\mathbb{R}}^0 = \mathsf{P}$, settling `Sum-of-Square-Roots`); tractable in $\mathsf{P}$ when $\dim(U)$ or $\dim(V)$ is fixed. |

---

## 2. Question 1: $\mathsf{NP}$-Hardness of Surjectivity (Even on Indefinite Full-Span Maps)

We reduce from **Positive 1-in-3 SAT** (Schaefer 1978, Theorem 2.1; Garey–Johnson 1979, Problem `[LO4]`, p. 259), which is $\mathsf{NP}$-complete:

> **Instance $\Phi$:** $n \ge 1$ Boolean variables $z_1, \dots, z_n$ and $c \ge 1$ clauses $C_k = (z_{i_k}, z_{j_k}, z_{\ell_k})$ with $i_k, j_k, \ell_k \in \{1, \dots, n\}$ (positive literals only; repeated indices within a clause are permitted).
> **Question:** Does there exist $b = (b_1, \dots, b_n) \in \{0, 1\}^n$ such that $b_{i_k} + b_{j_k} + b_{\ell_k} = 1$ for every $k = 1, \dots, c$?

### 2.1 The AM-GM Slack-Bridge Construction

Given an instance $\Phi$ with $n$ variables and $c$ clauses, set $r := n + c$, fix the integer scaling constant $M := 3$, and introduce homogeneous quadratic forms $g = (g_1, \dots, g_r)$ in $x = (x_0, z_1, \dots, z_n) \in \mathbb{R}^{n+1}$:
$$g_i(x) := z_i(z_i - x_0) \quad (1 \le i \le n), \qquad g_{n+k}(x) := x_0(z_{i_k} + z_{j_k} + z_{\ell_k} - x_0) \quad (1 \le k \le c).$$
Introduce auxiliary slack variables $y = (y_1, \dots, y_r) \in \mathbb{R}^r$ and $t \in \mathbb{R}$, so $u = (x, y, t) \in U := \mathbb{R}^{n + r + 2}$ and $V := \mathbb{R}^{r + 1}$, and define the homogeneous quadratic map $\widehat{Q}_\Phi : \mathbb{R}^{n+r+2} \to \mathbb{R}^{r+1}$ by
$$\widehat{Q}_\Phi(x, y, t) := \Bigl(2 M g_1(x) + 2 t y_1,\; \dots,\; 2 M g_r(x) + 2 t y_r,\;\; x_0^2 - t^2 - \sum_{j=1}^r y_j^2\Bigr).$$

**Exact integer symmetric matrix representation.** Ordering the domain coordinates as $(x_0, z_1, \dots, z_n, y_1, \dots, y_r, t)$:
- For $1 \le i \le n$, $2 M g_i(x) + 2 t y_i = 6 z_i^2 - 6 z_i x_0 + 2 t y_i = u^T A_i u$, where $A_i$ has $(z_i, z_i)$-entry $6$, $(z_i, x_0)$- and $(x_0, z_i)$-entries $-3$, $(t, y_i)$- and $(y_i, t)$-entries $1$, and $0$ elsewhere.
- For $1 \le k \le c$, $2 M g_{n+k}(x) + 2 t y_{n+k} = -6 x_0^2 + 6 x_0 (z_{i_k} + z_{j_k} + z_{\ell_k}) + 2 t y_{n+k} = u^T A_{n+k} u$, where $A_{n+k}$ has $(x_0, x_0)$-entry $-6$, $(x_0, z_a)$- and $(z_a, x_0)$-entries $3 d_a$ (where $d_a \in \{0, 1, 2, 3\}$ is the multiplicity of $z_a$ in $C_k$, so $3 d_a \in \{0, 3, 6, 9\}$), $(t, y_{n+k})$- and $(y_{n+k}, t)$-entries $1$, and $0$ elsewhere.
- For the final coordinate, $x_0^2 - t^2 - \sum_{j=1}^r y_j^2 = u^T A_{r+1} u$, where $A_{r+1} = \mathrm{diag}(1, \underbrace{0, \dots, 0}_{n}, \underbrace{-1, \dots, -1}_{r}, -1)$.

Thus $\widehat{Q}_\Phi = Q_{B_\Phi}$ for the symmetric bilinear map $B_\Phi(u, w) = (u^T A_1 w, \dots, u^T A_{r+1} w)$ with pure integer symmetric matrices $A_1, \dots, A_{r+1} \in \mathrm{Sym}_{n+r+2}(\mathbb{Z})$ having entries in $\{-6, -3, -1, 0, 1, 3, 6, 9\}$. Clearly $B_\Phi$ is constructed from $\Phi$ in polynomial time $O((n+c)^3)$.

### 2.2 Always Full-Span and Indefinite

**Lemma 2.1 (Unconditional Indefiniteness and Full Span).** *For every Positive 1-in-3 SAT instance $\Phi$ (whether satisfiable or unsatisfiable), the symmetric bilinear map $B_\Phi$ is full-span (its matrices $A_1, \dots, A_{r+1}$ are linearly independent) and indefinite under both Convention A and Convention B.*

*Proof.* Take any $(\lambda, \mu) \in \mathbb{R}^r \times \mathbb{R}$ with $(\lambda, \mu) \neq (\mathbf{0}, 0)$, and define the scalar quadratic form
$$q_{\lambda, \mu}(x, y, t) := \sum_{j=1}^r \lambda_j \bigl(2 M g_j(x) + 2 t y_j\bigr) + \mu \Bigl(x_0^2 - t^2 - \sum_{j=1}^r y_j^2\Bigr).$$
Since $q_{-\lambda, -\mu} = -q_{\lambda, \mu}$, it suffices to prove that $q_{\lambda, \mu}$ is not positive semidefinite for any $(\lambda, \mu) \neq (\mathbf{0}, 0)$. (This simultaneously rules out $q_{\lambda, \mu} \preceq 0$ via $(-\lambda, -\mu)$ and rules out $q_{\lambda, \mu} \equiv 0$, proving linear independence of $A_1, \dots, A_{r+1}$.)

Suppose for contradiction that $q_{\lambda, \mu}(x, y, t) \ge 0$ for all $(x, y, t) \in \mathbb{R}^{n+r+2}$.
1. Evaluating at $(x, y, t) = (\mathbf{0}, \mathbf{0}, 1)$ gives $0 \le q_{\lambda, \mu}(\mathbf{0}, \mathbf{0}, 1) = -\mu$, so $\mu \le 0$.
2. If $\mu = 0$, then $\lambda \neq \mathbf{0}$, and evaluating at $(x, y, t) = (\mathbf{0}, -\lambda, 1)$ gives $q_{\lambda, 0}(\mathbf{0}, -\lambda, 1) = -2 \|\lambda\|_2^2 < 0$, a contradiction. Hence $\mu < 0$.
3. For each $i \in \{1, \dots, n\}$, let $e_i \in \mathbb{R}^n$ be the $i$-th standard basis vector and evaluate at $x = (0, e_i)$, $y = \mathbf{0}$, $t = 0$. Since $x_0 = 0$, we have $g_i(0, e_i) = 1$, $g_{i'}(0, e_i) = 0$ for $i' \neq i$, and $g_{n+k}(0, e_i) = 0$ for all $1 \le k \le c$. Therefore
   $$0 \le q_{\lambda, \mu}\bigl((0, e_i), \mathbf{0}, 0\bigr) = 2 M \lambda_i = 6 \lambda_i \implies \lambda_i \ge 0 \quad (1 \le i \le n).$$
4. Finally, evaluate at the fractional vector $x_{\mathrm{frac}} := \bigl(1, \frac{1}{3}, \dots, \frac{1}{3}\bigr) \in \mathbb{R}^{n+1}$, $y = \mathbf{0}$, $t = 0$. For every variable $i \in \{1, \dots, n\}$, $g_i(x_{\mathrm{frac}}) = \frac{1}{3}(\frac{1}{3} - 1) = -\frac{2}{9}$. For every positive 1-in-3 clause $C_k = (z_{i_k}, z_{j_k}, z_{\ell_k})$ (even with repeated indices),
   $$g_{n+k}(x_{\mathrm{frac}}) = 1 \cdot \Bigl(\frac{1}{3} + \frac{1}{3} + \frac{1}{3} - 1\Bigr) = 0.$$
   Therefore, since $M = 3 > 0$, $\lambda_i \ge 0$ for all $i = 1, \dots, n$, and $\mu < 0$,
   $$q_{\lambda, \mu}(x_{\mathrm{frac}}, \mathbf{0}, 0) = 2 M \sum_{i=1}^n \lambda_i \Bigl(-\frac{2}{9}\Bigr) + \mu = -\frac{4}{3} \sum_{i=1}^n \lambda_i + \mu \le \mu < 0,$$
   contradicting $q_{\lambda, \mu} \ge 0$. $\square$

### 2.3 Quantitative Decoding, Stability, and Surjectivity Equivalence

**Lemma 2.2 (Quantitative Decoding / UNSAT Margin Lemma).** *Let $x = (1, z_1, \dots, z_n) \in \mathbb{R}^{n+1}$. If $\|g(x)\|_\infty < \frac{3}{16}$, then the rounded Boolean vector $b \in \{0, 1\}^n$ defined by $b_i := 0$ if $z_i < \frac{1}{2}$ and $b_i := 1$ if $z_i \ge \frac{1}{2}$ satisfies $\Phi$. Contrapositively, if $\Phi$ is unsatisfiable, then $\|g(1, z)\|_2 \ge \|g(1, z)\|_\infty \ge \frac{3}{16}$ for all $z \in \mathbb{R}^n$.*

*Proof.* Assume $\|g(x)\|_\infty < \frac{3}{16}$. For each $i \in \{1, \dots, n\}$, we have $|z_i(z_i - 1)| = |g_i(x)| < \frac{3}{16}$. Checking the three regions outside $(-\frac{1}{4}, \frac{1}{4}) \cup (\frac{3}{4}, \frac{5}{4})$:
- If $z_i \le -\frac{1}{4}$, then $|z_i(z_i - 1)| = (-z_i)(1 - z_i) \ge \frac{1}{4} \cdot \frac{5}{4} = \frac{5}{16} > \frac{3}{16}$.
- If $z_i \in [\frac{1}{4}, \frac{3}{4}]$, then $z_i(1 - z_i) = \frac{1}{4} - (z_i - \frac{1}{2})^2 \ge \frac{1}{4} - \frac{1}{16} = \frac{3}{16}$.
- If $z_i \ge \frac{5}{4}$, then $|z_i(z_i - 1)| = z_i(z_i - 1) \ge \frac{5}{4} \cdot \frac{1}{4} = \frac{5}{16} > \frac{3}{16}$.

Hence $z_i \in (-\frac{1}{4}, \frac{1}{4}) \cup (\frac{3}{4}, \frac{5}{4})$, so the rounded bit $b_i \in \{0, 1\}$ satisfies $|z_i - b_i| < \frac{1}{4}$ for every $i = 1, \dots, n$. Now for any clause $C_k = (z_{i_k}, z_{j_k}, z_{\ell_k})$, we have $|z_{i_k} + z_{j_k} + z_{\ell_k} - 1| = |g_{n+k}(x)| < \frac{3}{16}$, and by the triangle inequality (valid even if indices coincide),
$$|b_{i_k} + b_{j_k} + b_{\ell_k} - 1| \le |z_{i_k} + z_{j_k} + z_{\ell_k} - 1| + |z_{i_k} - b_{i_k}| + |z_{j_k} - b_{j_k}| + |z_{\ell_k} - b_{\ell_k}| < \frac{3}{16} + \frac{3}{4} = \frac{15}{16} < 1.$$
Since $b_{i_k} + b_{j_k} + b_{\ell_k} - 1 \in \mathbb{Z}$, it must equal $0$. Thus $b$ satisfies every clause of $\Phi$. $\square$

**Lemma 2.3 (Value-Error Stability and UNSAT Non-Surjectivity).** *Suppose $\tilde{u} = (\tilde{x}, \tilde{y}, \tilde{t}) \in \mathbb{R}^{n+r+2}$ satisfies $\widehat{Q}_\Phi(\tilde{x}, \tilde{y}, \tilde{t}) = (e, 1 + e_0)$ with $\|e\|_2 \le \frac{1}{2}$ and $|e_0| \le \frac{1}{2}$ (in particular, this holds whenever $\|\widehat{Q}_\Phi(\tilde{u}) - (\mathbf{0}, 1)\|_2 \le \frac{1}{2}$, including exact preimages where $e = \mathbf{0}, e_0 = 0$). Then $\tilde{x}_0 \neq 0$, the normalized vector $z' := (\tilde{z}_1 / \tilde{x}_0, \dots, \tilde{z}_n / \tilde{x}_0)$ satisfies $\|g(1, z')\|_\infty \le \|g(1, z')\|_2 \le \frac{1}{6} < \frac{3}{16}$, and rounding $b_i := \mathbf{1}[\tilde{z}_i / \tilde{x}_0 \ge \frac{1}{2}]$ yields a satisfying assignment of $\Phi$. In particular, if $\Phi$ is unsatisfiable, then $\mathrm{image}(\widehat{Q}_\Phi)$ is disjoint from the closed Euclidean ball $\overline{B}_2((\mathbf{0}, 1), \frac{1}{2})$, so $(\mathbf{0}, 1) \notin \mathrm{image}(\widehat{Q}_\Phi)$ and $\widehat{Q}_\Phi$ is not surjective.*

*Proof.* From the last coordinate of $\widehat{Q}_\Phi(\tilde{x}, \tilde{y}, \tilde{t}) = (e, 1 + e_0)$,
$$\tilde{x}_0^2 = 1 + e_0 + \tilde{t}^2 + \|\tilde{y}\|_2^2 \ge 1 - \frac{1}{2} = \frac{1}{2} > 0,$$
so $\tilde{x}_0 \neq 0$ (whether $\tilde{x}_0 > 0$ or $\tilde{x}_0 < 0$, $\tilde{x}_0^2 > 0$) and $\tilde{t}^2 + \|\tilde{y}\|_2^2 = \tilde{x}_0^2 - 1 - e_0 \le \tilde{x}_0^2 - \frac{1}{2}$. From the first $r$ coordinates, $2 \tilde{t} \tilde{y} = e - 2 M g(\tilde{x})$. Since $\tilde{t}^2 + \|\tilde{y}\|_2^2 - 2|\tilde{t}|\|\tilde{y}\|_2 = (|\tilde{t}| - \|\tilde{y}\|_2)^2 \ge 0$, using $\|2 \tilde{t} \tilde{y}\|_2 = 2|\tilde{t}|\|\tilde{y}\|_2$, the reverse triangle inequality, and degree-2 homogeneity $g(\tilde{x}) = \tilde{x}_0^2 g(\tilde{x} / \tilde{x}_0)$ gives
$$\tilde{t}^2 + \|\tilde{y}\|_2^2 \ge \|2 \tilde{t} \tilde{y}\|_2 = \|e - 2 M g(\tilde{x})\|_2 \ge 2 M \|g(\tilde{x})\|_2 - \|e\|_2 \ge 2 M \tilde{x}_0^2 \|g(1, z')\|_2 - \frac{1}{2}.$$
Combining the upper and lower bounds on $\tilde{t}^2 + \|\tilde{y}\|_2^2$:
$$2 M \tilde{x}_0^2 \|g(1, z')\|_2 - \frac{1}{2} \le \tilde{x}_0^2 - \frac{1}{2} \implies 6 \tilde{x}_0^2 \|g(1, z')\|_2 \le \tilde{x}_0^2.$$
Dividing by $6 \tilde{x}_0^2 > 0$ gives $\|g(1, z')\|_\infty \le \|g(1, z')\|_2 \le \frac{1}{6} < \frac{3}{16}$. By Lemma 2.2, $b_i = \mathbf{1}[\tilde{z}_i / \tilde{x}_0 \ge \frac{1}{2}]$ satisfies $\Phi$. If $\Phi$ is unsatisfiable, no such $\tilde{u}$ can exist. $\square$

**Lemma 2.4 (SAT Implies Surjectivity with Global $C^\infty$ Right Inverse).** *If $\Phi$ is satisfiable, then $\widehat{Q}_\Phi : \mathbb{R}^{n+r+2} \to \mathbb{R}^{r+1}$ is surjective and admits an explicit global $C^\infty$ right inverse. Moreover, for $v^* = (\mathbf{0}, 1)$, there exists an exact binary integer preimage $u^* \in \{0, 1\}^{n+r+2}$ with $\widehat{Q}_\Phi(u^*) = (\mathbf{0}, 1)$.*

*Proof.* Let $b \in \{0, 1\}^n$ satisfy $\Phi$ and set $x^* := (1, b_1, \dots, b_n) \in \{0, 1\}^{n+1}$. Then $g_i(x^*) = b_i(b_i - 1) = 0$ ($1 \le i \le n$), $g_{n+k}(x^*) = b_{i_k} + b_{j_k} + b_{\ell_k} - 1 = 0$ ($1 \le k \le c$), and $(x_0^*)^2 = 1$. In particular, $u^* := (x^*, \mathbf{0}, 0) \in \{0, 1\}^{n+r+2}$ satisfies $\widehat{Q}_\Phi(u^*) = (\mathbf{0}, 1)$.

For any target $(v, w) \in \mathbb{R}^r \times \mathbb{R}$, set
$$t := \sqrt{w^2 + 1} \ge 1, \qquad y := \frac{1}{2t} v, \qquad \alpha := \sqrt{w + t^2 + \frac{\|v\|_2^2}{4 t^2}}, \qquad x := \alpha x^*.$$
Since $w + t^2 = w^2 + w + 1 = (w + \frac{1}{2})^2 + \frac{3}{4} \ge \frac{3}{4} > 0$, the radicand of $\alpha$ is strictly positive everywhere on $\mathbb{R}^{r+1}$, so $(v, w) \mapsto (\alpha x^*, y, t)$ is a well-defined $C^\infty$ map $\mathbb{R}^{r+1} \to \mathbb{R}^{n+r+2}$. Evaluating $\widehat{Q}_\Phi$:
- First $r$ coordinates: $2 M g(\alpha x^*) + 2 t y = 2 M \alpha^2 g(x^*) + 2 t \bigl(\frac{1}{2t} v\bigr) = \mathbf{0} + v = v$.
- Final coordinate: $(\alpha x_0^*)^2 - t^2 - \|y\|_2^2 = \alpha^2 - t^2 - \frac{\|v\|_2^2}{4t^2} = w$.

Thus $\widehat{Q}_\Phi(x, y, t) = (v, w)$ for every $(v, w) \in \mathbb{R}^{r+1}$. $\square$

### 2.4 Proof of Theorem 1 (Resolution of Question 1)

**Theorem 1 (Question 1 — Surjectivity Is $\mathsf{NP}$-Hard Even on Indefinite Maps).** *Deciding whether $Q_B : \mathbb{R}^n \to \mathbb{R}^m$ is surjective is $\mathsf{NP}$-hard under polynomial-time many-one reductions, even when restricted to full-span, indefinite symmetric bilinear maps $B$ given by integer symmetric matrices with entries in $\{-6, -3, -1, 0, 1, 3, 6, 9\}$. Consequently, the answer to Question 1 of `arXiv:math/0204068v1` is **no** unless $\mathsf{P} = \mathsf{NP}$.*

*Proof.* Given any Positive 1-in-3 SAT instance $\Phi$, construct $B_\Phi$ in polynomial time. By Lemma 2.1, $B_\Phi$ is always full-span and indefinite. By Lemmas 2.3 and 2.4, $\Phi$ is satisfiable if and only if $Q_{B_\Phi} = \widehat{Q}_\Phi$ is surjective. $\square$

*Remark (Upper bound and why constant-$M$ AM-GM does not give $\exists\mathbb{R}$-hardness).* Surjectivity of $Q_B$ is the $\forall\exists$ first-order real sentence $\forall v \in \mathbb{R}^m\; \exists u \in \mathbb{R}^n : \bigwedge_{j=1}^m (u^T A_j u = v_j)$, which is decidable in $\mathsf{EXPTIME}$ (Grigoriev 1988; Renegar 1992). Notice why the AM-GM slack-bridge construction gives $\mathsf{NP}$-hardness rather than $\exists\mathbb{R}$-hardness: an unsatisfiable general real quadratic system (`ETR`) can have infimal residual $\delta = 2^{-2^{\Omega(n)}}$ doubly exponentially small, which would force $M > \frac{1}{2\delta}$ to have exponential bit-length, whereas Booleanity + integer clause sums in Positive 1-in-3 SAT enforce the uniform constant margin $\delta = \frac{3}{16}$, allowing $M = 3$.

---

## 3. Question 2: $\mathsf{NP}$-Hardness of Inversion on Promised-Surjective Maps

Because real preimages $u \in Q_B^{-1}(v)$ of rational points can be irrational in general, we formulate Question 2 so that our negative answer covers **every** standard computational model (exact real / BSS / algebraic representation, exact rational output when a rational preimage exists, and constant-precision rational approximation in either value space or domain space).

**Lemma 3.1 (Distance-to-Fiber Stability).** *Let $\Phi$ be satisfiable and let $u = (x, y, t) \in \widehat{Q}_\Phi^{-1}(\mathbf{0}, 1)$ be **any** exact real preimage of $v^* = (\mathbf{0}, 1)$. If $\tilde{u} = (\tilde{x}, \tilde{y}, \tilde{t}) \in \mathbb{R}^{n+r+2}$ satisfies $\|\tilde{u} - u\|_\infty \le \frac{1}{10}$, then $\tilde{x}_0 \neq 0$ and the rounded vector $b_i := \mathbf{1}[\tilde{z}_i / \tilde{x}_0 \ge \frac{1}{2}]$ ($1 \le i \le n$) is a satisfying assignment of $\Phi$.*

*Proof.* By Lemma 2.3 applied to the exact preimage $u$ ($e = \mathbf{0}, e_0 = 0$), we have $x_0^2 = 1 + t^2 + \|y\|_2^2 \ge 1$ (so $|x_0| \ge 1$), the normalized vector $u_i := z_i / x_0$ satisfies $|u_i(u_i - 1)| \le \frac{1}{6}$ for all $i = 1, \dots, n$, and $b_i^* := \mathbf{1}[u_i \ge \frac{1}{2}]$ satisfies $\Phi$. We sharpen the proximity of $u_i$ to $b_i^*$:
- If $u_i \le -\frac{11}{50}$ or $u_i \ge \frac{61}{50}$, then $|u_i(u_i - 1)| \ge \frac{11}{50} \cdot \frac{61}{50} = \frac{671}{2500} > \frac{1}{6}$ (as $671 \cdot 6 = 4026 > 2500$).
- If $u_i \in [\frac{11}{50}, \frac{39}{50}]$, then $u_i(1 - u_i) \ge \frac{11}{50} \cdot \frac{39}{50} = \frac{429}{2500} > \frac{1}{6}$ (as $429 \cdot 6 = 2574 > 2500$).

Thus $|u_i - b_i^*| < \frac{11}{50}$ and $|u_i| \le b_i^* + \frac{11}{50} < \frac{61}{50}$ for every $i = 1, \dots, n$. Now suppose $\|\tilde{u} - u\|_\infty \le \frac{1}{10}$, so $|\tilde{x}_0 - x_0| \le \frac{1}{10}$ and $|\tilde{z}_i - z_i| \le \frac{1}{10}$. Since $|x_0| \ge 1$, the reverse triangle inequality gives $|\tilde{x}_0| \ge |x_0| - |\tilde{x}_0 - x_0| \ge 1 - \frac{1}{10} = \frac{9}{10} > 0$. Using $z_i = u_i x_0$:
$$\left|\frac{\tilde{z}_i}{\tilde{x}_0} - u_i\right| = \frac{|\tilde{z}_i - u_i \tilde{x}_0|}{|\tilde{x}_0|} = \frac{|(\tilde{z}_i - z_i) - u_i (\tilde{x}_0 - x_0)|}{|\tilde{x}_0|} \le \frac{\frac{1}{10} + \frac{61}{50} \cdot \frac{1}{10}}{\frac{9}{10}} = \frac{111}{450} = \frac{37}{150}.$$
(Notice the exact cancellation of $|x_0|$, so the bound holds uniformly regardless of the magnitude or sign of $x_0$.) Therefore
$$\left|\frac{\tilde{z}_i}{\tilde{x}_0} - b_i^*\right| \le \left|\frac{\tilde{z}_i}{\tilde{x}_0} - u_i\right| + |u_i - b_i^*| < \frac{37}{150} + \frac{11}{50} = \frac{70}{150} = \frac{7}{15} < \frac{1}{2}.$$
Hence $\mathbf{1}[\tilde{z}_i / \tilde{x}_0 \ge \frac{1}{2}] = b_i^*$ for every $i = 1, \dots, n$, recovering the exact satisfying assignment $b^*$ of $\Phi$. $\square$

**Theorem 2 (Question 2 — Inversion on Promised-Surjective Maps Is $\mathsf{NP}$-Hard).** *Suppose there exists a polynomial-time algorithm $\mathcal{A}$ (with worst-case running time bounded by a polynomial $p(N)$ on valid inputs of bit-length $N$) that, given any **promised-surjective** rational symmetric bilinear map $B : \mathbb{R}^d \times \mathbb{R}^d \to \mathbb{R}^m$ and any rational target $v \in \mathbb{Q}^m$, outputs a vector $\tilde{u} \in \mathbb{Q}^d$ (or a real/algebraic vector whose coordinate ratios $\tilde{z}_i / \tilde{x}_0$ can be compared with $\frac{1}{2}$ in polynomial time) satisfying **any one** of:*
1. *(Exact inversion)* $Q_B(\tilde{u}) = v$;
2. *(Constant $\ell_2$-value accuracy)* $\|Q_B(\tilde{u}) - v\|_2 \le \frac{1}{2}$;
3. *(Constant $\ell_\infty$-fiber accuracy)* $\exists u \in Q_B^{-1}(v)$ with $\|\tilde{u} - u\|_\infty \le \frac{1}{10}$.

*Then $\mathsf{P} = \mathsf{NP}$. The hardness persists even when restricted to maps $B$ with integer symmetric matrices in $\{-6, \dots, 9\}$ and the single fixed target $v^* = (\mathbf{0}, 1)$ for which an exact binary preimage $u^* \in \{0, 1\}^d$ is guaranteed to exist.*

*Proof.* We construct a deterministic polynomial-time decision algorithm for Positive 1-in-3 SAT using the clocked self-verifying promise reduction:
1. Given any Positive 1-in-3 SAT instance $\Phi$, construct $B_\Phi$ and $v^* = (\mathbf{0}, 1) \in \mathbb{Q}^{r+1}$ in polynomial time; let $N$ be their bit-length.
2. Simulate $\mathcal{A}(B_\Phi, v^*)$ for at most $p(N)$ steps.
3. If $\mathcal{A}$ halts within $p(N)$ steps and outputs a vector $\tilde{u} = (\tilde{x}, \tilde{y}, \tilde{t})$ with $\tilde{x}_0 \neq 0$, compute the Boolean vector $b \in \{0, 1\}^n$ with $b_i := \mathbf{1}[\tilde{z}_i / \tilde{x}_0 \ge \frac{1}{2}]$ and check directly in $O(n + c)$ time whether $b_{i_k} + b_{j_k} + b_{\ell_k} = 1$ for all $k = 1, \dots, c$. Accept if and only if $b$ satisfies $\Phi$; otherwise (including if $\mathcal{A}$ exceeds $p(N)$ steps, aborts, or outputs $\tilde{x}_0 = 0$) reject.

*Correctness:*
- If $\Phi$ is satisfiable, then by Lemma 2.4, $Q_{B_\Phi} = \widehat{Q}_\Phi$ is surjective (and has an exact binary preimage $u^* \in \{0,1\}^{n+r+2}$ at $v^*$), so $(B_\Phi, v^*)$ satisfies the promise of $\mathcal{A}$. Hence $\mathcal{A}$ halts within $p(N)$ steps and returns a vector $\tilde{u}$ satisfying (1), (2), or (3). By Lemma 2.3 (for (1) and (2)) or Lemma 3.1 (for (3)), $\tilde{x}_0 \neq 0$ and the rounded assignment $b$ satisfies $\Phi$, so the algorithm accepts.
- If $\Phi$ is unsatisfiable, no Boolean vector $b \in \{0, 1\}^n$ satisfies $\Phi$, so regardless of $\mathcal{A}$'s behavior off-promise, the verification step always rejects.

The total running time is polynomial in $|\Phi|$, yielding $\mathsf{P} = \mathsf{NP}$. $\square$

---

## 4. Question 3: Exact Duality, Complexity Landscape, and $\mathsf{PosSLP}$-Hardness of Indefiniteness

### 4.1 Exact Orthogonal Duality and Complexity Equivalences

**Theorem 3 (Exact Duality and Complexity Placement of Question 3).** *Let $B : \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^m$ ($n, m \ge 1$) be given by rational symmetric matrices $A_1, \dots, A_m \in \mathrm{Sym}_n(\mathbb{Q})$, with $\mathcal{L}_B := \mathrm{span}_{\mathbb{R}}\{A_1, \dots, A_m\}$ and $\mathcal{L}_B^\perp := \{X \in \mathrm{Sym}_n(\mathbb{R}) : \mathrm{tr}(A_j X) = 0 \; \forall j\}$. Then:*
1. *(Span identity and convention equivalence)* $\mathrm{aff}(\mathrm{image}(Q_B)) = \mathrm{span}(\mathrm{image}(Q_B)) = \mathrm{span}(\mathrm{image}(B))$, with annihilator $\{\lambda \in \mathbb{R}^m : \sum_{j=1}^m \lambda_j A_j = 0\}$. Hence:
   - $B$ is indefinite under **Convention A** (full-span) $\iff$ $A_1, \dots, A_m$ are linearly independent and $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$.
   - $B$ is indefinite under **Convention B** (Prop. 1(i) / essential) $\iff$ $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$.
   Conventions A and B coincide on all full-span maps and are polynomial-time many-one ($\le_m^{\mathsf{P}}$) equivalent.
2. *(Exact strict orthogonal duality)* The following are equivalent:
   $$\text{(a) } \mathcal{L}_B \cap \mathbb{S}_+^n = \{0\} \quad \Longleftrightarrow \quad \text{(b) } \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n \neq \emptyset \quad \Longleftrightarrow \quad \text{(c) } \exists X \in \mathcal{L}_B^\perp : X \succeq I_n.$$
   Consequently, if $B^\perp$ has matrices forming a basis of $\mathcal{L}_B^\perp$ (computable in polynomial time via exact Gaussian elimination over $\mathbb{Q}$), then $B$ is essentially indefinite if and only if $B^\perp$ is definite. (Equivalently, writing $X = P P^T$ with $P \in \mathrm{GL}_n(\mathbb{R})$, $\mathrm{tr}(P^T A_j P) = 0$ for all $j$, recovering the zero-trace basis characterization of Bullo–Lewis 2005.)
3. *(Exact many-one equivalences)* Under polynomial-time many-one reductions,
   $$\mathsf{INDEFINITE} \;\equiv_m^{\mathsf{P}}\; \mathsf{DEFINITE} \;\equiv_m^{\mathsf{P}}\; \mathsf{STRICT\text{-}HOM\text{-}SDP\text{-}FEAS} \;\equiv_m^{\mathsf{P}}\; \mathsf{co\text{-}(HOM\text{-}SDP\text{-}FEAS)},$$
   where $\mathsf{STRICT\text{-}HOM\text{-}SDP\text{-}FEAS}$ asks whether $\exists y \in \mathbb{R}^d : \sum_{i=1}^d y_i B_i \succ 0$, and $\mathsf{HOM\text{-}SDP\text{-}FEAS}$ asks, given linearly independent $E_1, \dots, E_{m'} \in \mathrm{Sym}_n(\mathbb{Q})$, whether $\exists \mu \in \mathbb{R}^{m'} \setminus \{0\} : \sum_{k=1}^{m'} \mu_k E_k \succeq 0$ (equivalently $\sum_{k=1}^{m'} \mu_k E_k \succeq 0$ and $\mathrm{tr}(\sum_{k=1}^{m'} \mu_k E_k) = 1$).
4. *(Complexity upper bounds and tractable regimes)*
   - Both $\mathsf{INDEFINITE}$ and its complement $\mathsf{NOT\text{-}INDEFINITE}$ polynomial-time many-one reduce to general exact rational semidefinite feasibility ($\mathsf{SDP\text{-}FEAS}$).
   - $\mathsf{INDEFINITE} \in \exists\mathbb{R} \cap \forall\mathbb{R} \subseteq \mathsf{PSPACE}$ in the Turing model, and $\mathsf{INDEFINITE} \in \mathsf{NP}_{\mathbb{R}} \cap \mathsf{coNP}_{\mathbb{R}}$ in the Blum–Shub–Smale real-number model.
   - $\mathsf{INDEFINITE}$ is decidable in deterministic polynomial time when either $\dim(U) = n$ or $\dim(V) = m$ is fixed (Porkolab–Khachiyan 1997).

*Proof.*
**(1)** Since $0 = Q_B(0) \in \mathrm{image}(Q_B)$ and $\alpha Q_B(u) = Q_B(\sqrt{\alpha} u)$ for $\alpha \ge 0$, the affine hull of $\mathrm{image}(Q_B)$ equals its linear span. By polarization $B(u, w) = \frac{1}{4}(Q_B(u+w) - Q_B(u-w))$, $\mathrm{span}(\mathrm{image}(Q_B)) = \mathrm{span}(\mathrm{image}(B))$. A functional $\lambda \in \mathbb{R}^m$ vanishes on $\mathrm{image}(Q_B)$ iff $u^T (\sum_{j=1}^m \lambda_j A_j) u = 0$ for all $u \in \mathbb{R}^n$, which (since $\sum \lambda_j A_j$ is symmetric) holds iff $\sum_{j=1}^m \lambda_j A_j = 0$.

For any $\lambda \in \mathbb{R}^m$, $\lambda Q_B$ is NSD iff $(-\lambda) Q_B$ is PSD. Thus under Convention A, $B$ is indefinite iff no $\lambda \in \mathbb{R}^m \setminus \{0\}$ satisfies $\sum_{j=1}^m \lambda_j A_j \succeq 0$, which holds iff $A_1, \dots, A_m$ are linearly independent and $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$. Under Convention B, by Proposition 1(i) (or directly by separating $0$ in $\mathrm{span}(\mathrm{image}(Q_B))$), $B$ is indefinite iff no $\lambda$ with $\sum \lambda_j A_j \neq 0$ satisfies $\sum \lambda_j A_j \succeq 0$, i.e., iff $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$ (including the degenerate case $\mathcal{L}_B = \{0\}$, where $\mathrm{aff}(\{0\}) = \{0\}$ and $0 \in \mathrm{int}_{\{0\}}(\{0\})$).

To see $\le_m^{\mathsf{P}}$-equivalence of Conventions A and B: compute a rational basis $\{E_1, \dots, E_{m'}\}$ of $\mathcal{L}_B$ via Gaussian elimination over $\mathbb{Q}$.
- *A $\le_m^{\mathsf{P}}$ B:* If $m' = m$, output $B$ unchanged; if $m' < m$, output the fixed NO-instance $B_{\mathrm{no}} : \mathbb{R}^1 \times \mathbb{R}^1 \to \mathbb{R}^1$ with matrix $[1]$ ($Q(u) = u^2$).
- *B $\le_m^{\mathsf{P}}$ A:* If $m' = 0$, output the fixed YES-instance $B_{\mathrm{yes}} : \mathbb{R}^2 \times \mathbb{R}^2 \to \mathbb{R}^1$ with matrix $\mathrm{diag}(1, -1)$; if $m' \ge 1$, output $B' = (E_1, \dots, E_{m'})$.

**(2)** Clearly (c) $\implies$ (b), and (b) $\implies$ (c) by rescaling $X \in \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n$ by $1 / \lambda_{\min}(X) > 0$.
- *(b) $\implies$ (a):* Let $X \in \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n$ and write $X = L L^T$ with $L \in \mathrm{GL}_n(\mathbb{R})$. For any $S \in \mathcal{L}_B \cap \mathbb{S}_+^n$, $\mathrm{tr}(L^T S L) = \mathrm{tr}(S X) = 0$. Since $L^T S L \succeq 0$, all its eigenvalues are $0$, so $L^T S L = 0$ and thus $S = 0$.
- *(a) $\implies$ (b):* Assume $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$. Define the spectraplex slice $K := \{S \in \mathbb{S}_+^n : \mathrm{tr}(S) = 1\}$. Since $n \ge 1$, $\frac{1}{n} I_n \in K$, so $K$ is nonempty, convex, closed, and bounded ($\|S\|_F^2 = \sum_i \lambda_i(S)^2 \le (\sum_i \lambda_i(S))^2 = 1$), hence compact. Because every nonzero $S \in \mathbb{S}_+^n$ has $\mathrm{tr}(S) > 0$ and $S / \mathrm{tr}(S) \in K$, the hypothesis $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\}$ implies $\mathcal{L}_B \cap K = \emptyset$.

  Let $\Pi_{\mathcal{L}_B^\perp}$ be the orthogonal projection onto $\mathcal{L}_B^\perp$ in $(\mathrm{Sym}_n(\mathbb{R}), \langle \cdot, \cdot \rangle)$. The continuous function $S \mapsto \|\Pi_{\mathcal{L}_B^\perp}(S)\|_F^2$ attains its minimum on the compact set $K$ at some $S^* \in K$. Set $X := \Pi_{\mathcal{L}_B^\perp}(S^*) \in \mathcal{L}_B^\perp$. Since $S^* \notin \mathcal{L}_B$, we have $X \neq 0$, so $\|X\|_F^2 > 0$. For any $S \in K$ and any $\theta \in (0, 1)$, convexity gives $(1 - \theta) S^* + \theta S \in K$, so
  $$\|X + \theta \Pi_{\mathcal{L}_B^\perp}(S - S^*)\|_F^2 = \|\Pi_{\mathcal{L}_B^\perp}(S^* + \theta(S - S^*))\|_F^2 \ge \|X\|_F^2.$$
  Expanding, subtracting $\|X\|_F^2$, dividing by $2\theta > 0$, and letting $\theta \to 0^+$ yields $\langle X, \Pi_{\mathcal{L}_B^\perp}(S - S^*) \rangle \ge 0$. Because $X \in \mathcal{L}_B^\perp$, $\langle X, \Pi_{\mathcal{L}_B^\perp}(Y) \rangle = \langle X, Y \rangle$, whence
  $$\langle X, S \rangle \ge \langle X, S^* \rangle = \langle X, \Pi_{\mathcal{L}_B^\perp}(S^*) \rangle = \|X\|_F^2 > 0 \qquad \forall S \in K.$$
  For every unit vector $u \in \mathbb{R}^n$, the rank-1 matrix $S = u u^T$ lies in $K$, so $u^T X u = \langle X, u u^T \rangle \ge \|X\|_F^2 > 0$. Therefore $X \in \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n$.

**(3)** By (1) and (2), computing a rational basis $\{B_1, \dots, B_d\}$ of $\mathcal{L}_B^\perp$ in polynomial time gives $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\} \iff \exists y \in \mathbb{R}^d : \sum_{i=1}^d y_i B_i \succ 0$ (with $d = 0$ mapping to a fixed NO-instance), giving $\mathsf{INDEFINITE} \le_m^{\mathsf{P}} \mathsf{DEFINITE} = \mathsf{STRICT\text{-}HOM\text{-}SDP\text{-}FEAS}$. Conversely, given $B = (A_1, \dots, A_m)$ for $\mathsf{DEFINITE}$, computing a basis $\{B_1, \dots, B_d\}$ of $\mathcal{L}_B^\perp$ gives $B$ definite $\iff \mathcal{L}_B \cap \mathbb{S}_{++}^n \neq \emptyset \iff \mathcal{L}_B^\perp \cap \mathbb{S}_+^n = \{0\}$ (mapping $d = 0$ to a fixed YES-instance), proving $\mathsf{DEFINITE} \le_m^{\mathsf{P}} \mathsf{INDEFINITE}$. The equivalence with $\mathsf{co\text{-}(HOM\text{-}SDP\text{-}FEAS)}$ is immediate from (1) and the fact that $S \in \mathbb{S}_+^n \setminus \{0\} \iff S \succeq 0 \land \mathrm{tr}(S) > 0 \iff \exists c > 0 : c S \succeq 0 \land \mathrm{tr}(c S) = 1$.

**(4)**
- *Reduction of $\mathsf{INDEFINITE}$ to $\mathsf{SDP\text{-}FEAS}$:* Using (2)(c) and a rational basis $\{B_1, \dots, B_d\}$ of $\mathcal{L}_B^\perp$, $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\} \iff \exists y \in \mathbb{R}^d : -I_n + \sum_{i=1}^d y_i B_i \succeq 0$.
- *Reduction of $\mathsf{NOT\text{-}INDEFINITE}$ to $\mathsf{SDP\text{-}FEAS}$:* Under Convention A, if $m' < m$ (linearly dependent matrices) then $B$ is trivially not indefinite (output a fixed feasible SDP). Otherwise, on a basis $\{E_1, \dots, E_{m'}\}$ of $\mathcal{L}_B$, if $m' = 0$ or $\mathrm{tr}(E_k) = 0$ for all $k$, then $I_n \in \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n$, so $B$ is trivially indefinite (output a fixed infeasible SDP). Otherwise pick $k_0$ with $\mathrm{tr}(E_{k_0}) \neq 0$, normalize $\tilde{E}_{k_0} := \frac{1}{\mathrm{tr}(E_{k_0})} E_{k_0}$, and substitute $\mu_{k_0} = 1 - \sum_{k \neq k_0} \mu_k \mathrm{tr}(E_k)$ to obtain the single affine LMI $\tilde{E}_{k_0} + \sum_{k \neq k_0} \mu_k (E_k - \mathrm{tr}(E_k) \tilde{E}_{k_0}) \succeq 0$ in $m' - 1$ variables.
- *$\exists\mathbb{R} \cap \forall\mathbb{R} \subseteq \mathsf{PSPACE}$ and $\mathsf{NP}_{\mathbb{R}} \cap \mathsf{coNP}_{\mathbb{R}}$:* By (2)(c), $X \succeq I_n \iff \exists U \in \mathbb{R}^{n \times n} : X = I_n + U U^T$, so
  $$\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\} \iff \exists U \in \mathbb{R}^{n \times n} : \mathrm{tr}\!\bigl(A_j (I_n + U U^T)\bigr) = 0 \;\; (\forall j = 1, \dots, m),$$
  a pure quadratic system witnessing $\mathsf{INDEFINITE} \in \exists\mathbb{R}$. Conversely, on a basis $\{E_1, \dots, E_{m'}\}$ of $\mathcal{L}_B$,
  $$\mathcal{L}_B \cap \mathbb{S}_+^n \neq \{0\} \iff \exists \mu \in \mathbb{R}^{m'},\; \exists U \in \mathbb{R}^{n \times n} : \sum_{k=1}^{m'} \mu_k E_k = U U^T \;\land\; \mathrm{tr}(U U^T) = 1,$$
  witnessing $\mathsf{NOT\text{-}INDEFINITE} \in \exists\mathbb{R}$, i.e., $\mathsf{INDEFINITE} \in \forall\mathbb{R}$. Since $\exists\mathbb{R} \subseteq \mathsf{PSPACE}$ (Canny 1988), $\mathsf{INDEFINITE} \in \mathsf{PSPACE}$. In the BSS real-number model, guessing $X \in \mathcal{L}_B^\perp$ (and checking $X \succ 0$ via Sylvester/Cholesky in $O(n^3)$ real ops) puts $\mathsf{INDEFINITE} \in \mathsf{NP}_{\mathbb{R}}$, while guessing $\mu \in \mathbb{R}^{m'} \setminus \{0\}$ (and checking $\sum \mu_k E_k \succeq 0$ via $LDL^T$ / inertia in $O(n^3)$ real ops) puts $\mathsf{NOT\text{-}INDEFINITE} \in \mathsf{NP}_{\mathbb{R}}$.
- *Fixed $\dim(U) = n$ or fixed $\dim(V) = m$:* The $\mathsf{NOT\text{-}INDEFINITE}$ affine LMI above has matrix size $n$ and $m' - 1 < m$ scalar variables. By Porkolab–Khachiyan (1997), rational SDP feasibility with either fixed matrix dimension $n$ or fixed number of variables $m' - 1$ is decidable in deterministic polynomial time. $\square$

---

### 4.2 Unconditional $\mathsf{PosSLP}$-Hardness of Question 3 (`INDEFINITE` and `DEFINITE`)

Recall the problem **$\mathsf{PosSLP}$** (Allender–Bürgisser–Kjeldgaard-Pedersen–Miltersen, *SIAM J. Comput.* 2009):

> **Instance $\mathcal{C}$:** A division-free straight-line program (arithmetic circuit) $(g_0, g_1, \dots, g_s)$ ($s \ge 0$) with $g_0 = 1$ and, for each $k = 1, \dots, s$, $g_k = g_{a_k} \circ_k g_{b_k}$ where $0 \le a_k, b_k < k$ and $\circ_k \in \{+, -, \times\}$.
> **Question:** Does the integer value $v(g_s)$ satisfy $v(g_s) > 0$?

Allender et al. (2009) proved that $\mathsf{PosSLP}$ is polynomial-time Turing-equivalent to $\mathsf{P}_{\mathbb{R}}^0$ (discrete problems decidable in polynomial time in the BSS model with rational/algebraic constants) and that `Sum-of-Square-Roots` reduces to $\mathsf{PosSLP}$. Unlike Tarasov–Vyalyi (2008), which reduced $\mathsf{PosSLP}$ to general *non-strict* $\mathsf{SDP\text{-}FEAS}$ using Ramana's extended Lagrange–Slater dual, we give a **completely self-contained** reduction directly to **strict** homogeneous LMI feasibility — i.e., directly to $\mathsf{INDEFINITE}$ (and $\mathsf{DEFINITE}$) — with explicit closed-form primal and dual witnesses on both sides.

#### Step 1: Reduction to Strict Comparison of Monotone $\{+, \; z \mapsto z^2/2\}$-Circuits

**Lemma 4.1 (Monotone Half-Squaring Decomposition).** *Given any $\mathsf{PosSLP}$ instance $\mathcal{C} = (g_0, \dots, g_s)$ of length $s \ge 0$, one can construct in $O(s)$ time two pruned monotone circuits $\mathcal{S}^{(1)}$ (gates $s_0^{(1)}, \dots, s_{\ell_1}^{(1)}$) and $\mathcal{S}^{(2)}$ (gates $s_0^{(2)}, \dots, s_{\ell_2}^{(2)}$) over the basis $\{+, \; \mathrm{sqh}\}$ where $\mathrm{sqh}(z) := \frac{1}{2} z^2$ and $s_0^{(1)} = s_0^{(2)} = 1$, such that:*
1. $\ell_1, \ell_2 \in [1, 10 s + 3]$;
2. *Every gate $m \in \{1, \dots, \ell_r - 1\}$ ($r \in \{1, 2\}$) is an input to at least one higher gate $i > m$ in $\mathcal{S}^{(r)}$;*
3. *Every gate value satisfies $v(s_m^{(r)}) \ge 1$ ($r \in \{1, 2\}$, $0 \le m \le \ell_r$);*
4. $v(s_{\ell_1}^{(1)}) - v(s_{\ell_2}^{(2)}) = v(g_s)$, *so $v(g_s) > 0 \iff v(s_{\ell_1}^{(1)}) > v(s_{\ell_2}^{(2)})$.*

*Proof.* Build a shared monotone DAG starting from constant node $s_0 = 1$, maintaining pairs $(P_k, Q_k)$ with invariant $v(P_k) - v(Q_k) = v(g_k)$ and $v(P_k), v(Q_k) \ge 1$:
- *Base $k = 0$:* $P_0 := s_0 + s_0$ (value $2$), $Q_0 := s_0$ (value $1$). Then $v(P_0) - v(Q_0) = 1 = v(g_0)$.
- *Addition $g_k = g_i + g_j$:* $P_k := P_i + P_j$, $Q_k := Q_i + Q_j$.
- *Subtraction $g_k = g_i - g_j$:* $P_k := P_i + Q_j$, $Q_k := Q_i + P_j$.
- *Multiplication $g_k = g_i \cdot g_j$:* Create $A_1 := P_i + P_j$, $A_2 := Q_i + Q_j$, $A_3 := P_i + Q_j$, $A_4 := Q_i + P_j$ (each $\ge 2$), then $S_\tau := \mathrm{sqh}(A_\tau) = \frac{1}{2} A_\tau^2$ ($\tau = 1, 2, 3, 4$; each $\ge \frac{4}{2} = 2 \ge 1$), and set $P_k := S_1 + S_2$, $Q_k := S_3 + S_4$. By direct algebraic expansion (valid even when $i = j$),
  $$\begin{aligned}
  v(P_k) - v(Q_k) &= \frac{(v(P_i) + v(P_j))^2 + (v(Q_i) + v(Q_j))^2 - (v(P_i) + v(Q_j))^2 - (v(Q_i) + v(P_j))^2}{2} \\
  &= v(P_i)v(P_j) + v(Q_i)v(Q_j) - v(P_i)v(Q_j) - v(Q_i)v(P_j) = (v(P_i) - v(Q_i))(v(P_j) - v(Q_j)) = v(g_k).
  \end{aligned}$$
- *Non-emptiness padding:* Define $P_{\mathrm{out}} := P_s + s_0$ and $Q_{\mathrm{out}} := Q_s + s_0$, preserving $v(P_{\mathrm{out}}) - v(Q_{\mathrm{out}}) = v(g_s)$ while ensuring both outputs are genuine gates ($\ell_1, \ell_2 \ge 1$).

Finally, let $\mathcal{S}^{(1)}$ (resp. $\mathcal{S}^{(2)}$) be the sub-DAG of nodes reachable backwards from $P_{\mathrm{out}}$ (resp. $Q_{\mathrm{out}}$), topologically ordered as $s_0^{(r)}, s_1^{(r)}, \dots, s_{\ell_r}^{(r)}$. Each original gate adds at most $10$ DAG gates (plus $1$ for $P_0$ and $2$ for padding), so $\ell_1, \ell_2 \le 10 s + 3$. Pruning guarantees property (2), and induction guarantees properties (3) and (4). $\square$

#### Step 2: Explicit Strictly-Feasible Primal and Dual Systems

For any pruned monotone $\{+, \mathrm{sqh}\}$-circuit $\mathcal{S}$ with gates $s_1, \dots, s_\ell$ ($\ell \ge 1$, $s_0 = 1$, every $v(s_m) \ge 1$), partition $\{1, \dots, \ell\} = \mathrm{Add}(\mathcal{S}) \sqcup \mathrm{Sqh}(\mathcal{S})$, writing $s_i = s_{j_i} + s_{k_i}$ ($0 \le j_i, k_i < i$, allowing $j_i = k_i$) for $i \in \mathrm{Add}(\mathcal{S})$ and $s_i = \frac{1}{2} s_{j_i}^2$ ($0 \le j_i < i$) for $i \in \mathrm{Sqh}(\mathcal{S})$.

**Exact Dual System $\mathcal{D}(\mathcal{S})$.** For variables $\alpha_i \in \mathbb{R}$ ($i \in \mathrm{Add}(\mathcal{S})$) and $2 \times 2$ symmetric matrices $Z_i = \begin{pmatrix} a_i & b_i \\ b_i & c_i \end{pmatrix}$ ($i \in \mathrm{Sqh}(\mathcal{S})$), set $u_m := \alpha_m$ if $m \in \mathrm{Add}(\mathcal{S})$ and $u_m := 2 a_m$ if $m \in \mathrm{Sqh}(\mathcal{S})$. Consider the linear **balance equations**
$$u_m = \mathbf{1}[m = \ell] + \sum_{i \in \mathrm{Add}(\mathcal{S})} \bigl(\mathbf{1}[j_i = m] + \mathbf{1}[k_i = m]\bigr)\alpha_i - \sum_{i \in \mathrm{Sqh}(\mathcal{S})} \mathbf{1}[j_i = m] \cdot 2 b_i \qquad (1 \le m \le \ell), \tag{B}$$
and the linear **dual objective**
$$\Phi_{\mathrm{dual}}(\alpha, Z) := \sum_{i \in \mathrm{Add}(\mathcal{S})} \bigl(\mathbf{1}[j_i = 0] + \mathbf{1}[k_i = 0]\bigr)\alpha_i - \sum_{i \in \mathrm{Sqh}(\mathcal{S})} \mathbf{1}[j_i = 0] \cdot 2 b_i - \sum_{i \in \mathrm{Sqh}(\mathcal{S})} c_i.$$

**Lemma 4.2 (Exact Duality Identity and Explicit Witness Families).**
1. *(Algebraic identity)* For **all** real numbers $x_1, \dots, x_\ell$ (with $x_0 := 1$) and **all** $(\alpha, Z)$ satisfying (B),
   $$x_\ell - \Phi_{\mathrm{dual}}(\alpha, Z) = \sum_{i \in \mathrm{Add}(\mathcal{S})} \alpha_i (x_i - x_{j_i} - x_{k_i}) + \sum_{i \in \mathrm{Sqh}(\mathcal{S})} (2 a_i x_i + 2 b_i x_{j_i} + c_i). \tag{ID}$$
2. *(Exact dual gap)* For any $\varepsilon \ge 0$, define $(\alpha(\varepsilon), Z(\varepsilon))$ by backward induction from $m = \ell$ down to $1$: compute $u_m$ from (B); if $m \in \mathrm{Add}(\mathcal{S})$, set $\alpha_m := u_m$; if $m \in \mathrm{Sqh}(\mathcal{S})$, set $a_m := \frac{1}{2} u_m$, $b_m := -a_m v(s_{j_m})$, and $c_m := a_m v(s_{j_m})^2 + \varepsilon$. Then:
   - $u_m > 0$ for every $m = 1, \dots, \ell$ (hence $\alpha_m > 0$, $a_m > 0$, $b_m < 0$);
   - $Z_m(\varepsilon) \succ 0$ when $\varepsilon > 0$ (since $a_m > 0$ and $\det Z_m(\varepsilon) = a_m \varepsilon > 0$), and $Z_m(0) = a_m \binom{1}{-v(s_{j_m})} (1, -v(s_{j_m})) \succeq 0$ when $\varepsilon = 0$;
   - $\Phi_{\mathrm{dual}}(\alpha(\varepsilon), Z(\varepsilon)) = v(s_\ell) - |\mathrm{Sqh}(\mathcal{S})| \cdot \varepsilon$.
3. *(Strict primal family)* For any $\delta > 0$, define $x(\delta)$ by forward induction: $x_0(\delta) := 1$, $x_i(\delta) := x_{j_i}(\delta) + x_{k_i}(\delta) + \delta$ ($i \in \mathrm{Add}(\mathcal{S})$), and $x_i(\delta) := \frac{1}{2} x_{j_i}(\delta)^2 + \delta$ ($i \in \mathrm{Sqh}(\mathcal{S})$). Then $x_m(\delta) > v(s_m) \ge 1$, $x_i(\delta) - x_{j_i}(\delta) - x_{k_i}(\delta) = \delta > 0$, $\begin{pmatrix} 2 x_i(\delta) & x_{j_i}(\delta) \\ x_{j_i}(\delta) & 1 \end{pmatrix} \succ 0$ (determinant $2 \delta > 0$), and $\lim_{\delta \to 0^+} x_\ell(\delta) = v(s_\ell)$.

*Proof.*
**(1)** On the right-hand side of (ID), the coefficient of $x_m$ ($1 \le m \le \ell$) is $u_m - \sum_{i \in \mathrm{Add}}(\mathbf{1}[j_i=m] + \mathbf{1}[k_i=m])\alpha_i + \sum_{i \in \mathrm{Sqh}} \mathbf{1}[j_i=m] \cdot 2 b_i$, which equals $\mathbf{1}[m = \ell]$ by (B). The constant term (from $x_0 = 1$ and $c_i$) is $-\Phi_{\mathrm{dual}}(\alpha, Z)$. Thus (ID) holds identically.
**(2)** By backward induction from $m = \ell$ down to $1$: $u_\ell = 1 > 0$. For $m < \ell$, every consumer $i > m$ contributes either $+\alpha_i > 0$ (if $i \in \mathrm{Add}$) or $-2 b_i = 2 a_i v(s_{j_i}) > 0$ (if $i \in \mathrm{Sqh}$, using $v(s_{j_i}) \ge 1$). Since $\mathcal{S}$ is pruned, $m$ has at least one consumer $i > m$, so $u_m > 0$. Evaluating (ID) at $x_m = v(s_m)$ makes every Add term vanish and every Sqh term equal
$$2 a_m \cdot \frac{1}{2} v(s_{j_m})^2 + 2(-a_m v(s_{j_m})) v(s_{j_m}) + a_m v(s_{j_m})^2 + \varepsilon = \varepsilon,$$
giving $v(s_\ell) - \Phi_{\mathrm{dual}}(\alpha(\varepsilon), Z(\varepsilon)) = |\mathrm{Sqh}(\mathcal{S})|\varepsilon$.
**(3)** Immediate by forward induction since $z \mapsto \frac{1}{2} z^2$ is strictly increasing on $[1, \infty)$ and $x_\ell(\delta)$ is a polynomial in $\delta$ with constant term $v(s_\ell)$. $\square$

#### Step 3: Explicit Integer Symmetric Matrices $A_1, \dots, A_m$ and Proof of Theorem 4

Given $\mathcal{S}^{(1)}$ and $\mathcal{S}^{(2)}$ from Lemma 4.1, set $\mathrm{Add}_r := \mathrm{Add}(\mathcal{S}^{(r)})$, $\mathrm{Sqh}_r := \mathrm{Sqh}(\mathcal{S}^{(r)})$, and define the ambient matrix dimension
$$N := 2 + |\mathrm{Add}_1| + 2|\mathrm{Sqh}_1| + \ell_2 + |\mathrm{Add}_2| + 2|\mathrm{Sqh}_2| = O(s).$$
Partition the $N$ indices into diagonal blocks of a symmetric matrix $X \in \mathrm{Sym}_N(\mathbb{R})$:
- $1 \times 1$ blocks: $[t]$, $[\gamma]$, $[\alpha_i]$ ($i \in \mathrm{Add}_1$), $[x_m]$ ($1 \le m \le \ell_2$), $[w_i]$ ($i \in \mathrm{Add}_2$);
- $2 \times 2$ blocks: $Z_i = \begin{pmatrix} a_i & b_i \\ b_i & c_i \end{pmatrix}$ ($i \in \mathrm{Sqh}_1$) and $M_i = \begin{pmatrix} p_i & q_i \\ q_i & r_i \end{pmatrix}$ ($i \in \mathrm{Sqh}_2$).

Write $x_0 := t$, and define the list of symmetric integer matrices $A_1, \dots, A_m \in \mathrm{Sym}_N(\mathbb{Z})$ by specifying the linear forms $\mathrm{tr}(A_\nu X)$ (where each off-diagonal term $2 \xi$ is realized by placing $+1$ at both symmetric positions of $\xi$ in $A_\nu$, so every entry of every $A_\nu$ lies in $\{-2, -1, 0, 1, 2\}$):
- **(E0) Off-block zeros:** For every index pair $(u < v)$ belonging to distinct blocks, $A_{u,v}^{\mathrm{off}} := e_u e_v^T + e_v e_u^T$ (giving $\mathrm{tr}(A X) = 2 X_{u, v}$).
- **(E1) $\mathrm{Sqh}_2$ couplings:** For each $i \in \mathrm{Sqh}_2$ (gate $s_i^{(2)} = \frac{1}{2}(s_{j_i}^{(2)})^2$), three matrices enforcing:
  $$\text{(E1}_{i,p}\text{): } p_i - 2 x_i, \qquad \text{(E1}_{i,q}\text{): } 2 q_i - 2 x_{j_i}, \qquad \text{(E1}_{i,r}\text{): } r_i - t.$$
- **(E2) $\mathrm{Add}_2$ slacks:** For each $i \in \mathrm{Add}_2$ (gate $s_i^{(2)} = s_{j_i}^{(2)} + s_{k_i}^{(2)}$), one matrix enforcing:
  $$\text{(E2}_i\text{): } w_i - x_i + x_{j_i} + x_{k_i}.$$
- **(E3) Homogenized dual balance for $\mathcal{S}^{(1)}$:** For each $m = 1, \dots, \ell_1$, one matrix enforcing (with $u_m = \alpha_m$ if $m \in \mathrm{Add}_1$ and $u_m = 2 a_m$ if $m \in \mathrm{Sqh}_1$):
  $$\text{(E3}_m\text{): } u_m - \mathbf{1}[m = \ell_1]\, t - \sum_{i \in \mathrm{Add}_1} \bigl(\mathbf{1}[j_i = m] + \mathbf{1}[k_i = m]\bigr)\alpha_i + \sum_{i \in \mathrm{Sqh}_1} \mathbf{1}[j_i = m] \cdot 2 b_i.$$
- **(E4) Comparison equation:** One matrix enforcing:
  $$\text{(E4): } \gamma + x_{\ell_2} - \sum_{i \in \mathrm{Add}_1} \bigl(\mathbf{1}[j_i = 0] + \mathbf{1}[k_i = 0]\bigr)\alpha_i + \sum_{i \in \mathrm{Sqh}_1} \mathbf{1}[j_i = 0] \cdot 2 b_i + \sum_{i \in \mathrm{Sqh}_1} c_i.$$

**Theorem 4 (Question 3 — Unconditional $\mathsf{PosSLP}$-Hardness of Indefiniteness and Definiteness).** *Given a $\mathsf{PosSLP}$ instance $\mathcal{C} = (g_0, \dots, g_s)$, the symmetric bilinear map $B_{\mathcal{C}} : \mathbb{R}^N \times \mathbb{R}^N \to \mathbb{R}^m$ defined by matrices (E0)–(E4) is constructed in polynomial time ($O(s^2)$ in sparse representation and $O(s^4)$ as dense $N \times N$ matrices), has linearly independent integer symmetric matrices $A_1, \dots, A_m \in \mathrm{Sym}_N(\mathbb{Z})$ with entries in $\{-2, -1, 0, 1, 2\}$, and satisfies*
$$v(g_s) > 0 \;\Longleftrightarrow\; B_{\mathcal{C}} \text{ is indefinite (under both Convention A and Convention B)}.$$
*Consequently, both $\mathsf{INDEFINITE}$ (Question 3) and $\mathsf{DEFINITE}$ are $\mathsf{PosSLP}$-hard under polynomial-time many-one reductions, so neither admits a polynomial-time Turing decision algorithm unless $\mathsf{PosSLP} \in \mathsf{P}$ (equivalently $\mathsf{P}_{\mathbb{R}}^0 = \mathsf{P}$, placing `Sum-of-Square-Roots` in $\mathsf{P}$).*

*Proof.*
**Linear independence and full span.** The (E0) matrices have disjoint singleton supports on off-block entries, orthogonal to (E1)–(E4). Within (E1)–(E4): each (E1$_{i,p}$), (E1$_{i,q}$), (E1$_{i,r}$) has a unique pivot entry $p_i, q_i, r_i$ appearing in no other matrix; each (E2$_i$) has a unique pivot $w_i$; (E4) has a unique pivot $\gamma$; and the remaining (E3$_m$) matrices ($m = 1, \dots, \ell_1$) form an upper-triangular system with nonzero diagonal pivots ($1$ on $\alpha_m$ or $2$ on $a_m$) since every consumer $i$ of gate $m$ satisfies $i > m$. Thus $A_1, \dots, A_m$ are linearly independent, so Conventions A and B coincide on $B_{\mathcal{C}}$.

**($\Rightarrow$) Suppose $v(g_s) > 0$.** By Lemma 4.1, $\Delta := v(s_{\ell_1}^{(1)}) - v(s_{\ell_2}^{(2)}) = v(g_s) > 0$.
- Choose $\varepsilon := \frac{\Delta}{3 \max(1, |\mathrm{Sqh}_1|)} > 0$ and take $(\alpha(\varepsilon), Z(\varepsilon))$ for $\mathcal{S}^{(1)}$ from Lemma 4.2(2), so $\alpha_i > 0$, $Z_i \succ 0$, and $\Phi_{\mathrm{dual}}^{(1)}(\alpha(\varepsilon), Z(\varepsilon)) = v(s_{\ell_1}^{(1)}) - |\mathrm{Sqh}_1|\varepsilon \ge v(s_{\ell_1}^{(1)}) - \frac{\Delta}{3}$.
- By Lemma 4.2(3), choose $\delta > 0$ small enough that $x(\delta)$ for $\mathcal{S}^{(2)}$ satisfies $x_{\ell_2}(\delta) < v(s_{\ell_2}^{(2)}) + \frac{\Delta}{3}$.
- Assemble the block-diagonal matrix $X \in \mathrm{Sym}_N(\mathbb{Q})$ with $t := 1$, $\gamma := \Phi_{\mathrm{dual}}^{(1)}(\alpha(\varepsilon), Z(\varepsilon)) - x_{\ell_2}(\delta) > \frac{\Delta}{3} > 0$, blocks $[\alpha_i(\varepsilon)]$, $Z_i(\varepsilon)$, $[x_m(\delta)]$, $[w_i] := [x_i(\delta) - x_{j_i}(\delta) - x_{k_i}(\delta)] = [\delta]$, and $M_i := \begin{pmatrix} 2 x_i(\delta) & x_{j_i}(\delta) \\ x_{j_i}(\delta) & 1 \end{pmatrix}$.

By Lemma 4.2(2)–(3), every $1 \times 1$ and $2 \times 2$ diagonal block of $X$ is strictly positive definite, so $X \succ 0$. By construction, $\mathrm{tr}(A_\nu X) = 0$ for every equation in (E0)–(E4), so $X \in \mathcal{L}_{B_{\mathcal{C}}}^\perp \cap \mathbb{S}_{++}^N$. By Theorem 3(2) (explicitly: if $S \in \mathcal{L}_{B_{\mathcal{C}}} \cap \mathbb{S}_+^N$, then $\mathrm{tr}(SX) = 0$ with $X \succ 0$ forces $S = 0$), $B_{\mathcal{C}}$ is indefinite.

**($\Leftarrow$) Suppose $v(g_s) \le 0$.** We construct an explicit nonzero matrix $S = \sum_{\nu=1}^m \lambda_\nu A_\nu \in \mathcal{L}_{B_{\mathcal{C}}} \cap \mathbb{S}_+^N$, directly certifying that $B_{\mathcal{C}}$ is **not** indefinite!
Let $v_1(m) := v(s_m^{(1)})$ ($0 \le m \le \ell_1$) and let $(\alpha^{*(2)}, Z^{*(2)})$ be the $\varepsilon = 0$ exact dual of $\mathcal{S}^{(2)}$ from Lemma 4.2(2), so $\alpha_i^{*(2)} > 0$, $Z_i^{*(2)} = \begin{pmatrix} a_i^{*(2)} & b_i^{*(2)} \\ b_i^{*(2)} & c_i^{*(2)} \end{pmatrix} \succeq 0$, and $\Phi_{\mathrm{dual}}^{(2)}(\alpha^{*(2)}, Z^{*(2)}) = v(s_{\ell_2}^{(2)})$.
Form $S \in \mathcal{L}_{B_{\mathcal{C}}}$ by assigning the following weights to the matrices in (E0)–(E4):
- Weight $0$ on all (E0) matrices;
- Weight $+1$ on (E4);
- Weight $+v_1(m)$ on (E3$_m$) for each $m = 1, \dots, \ell_1$;
- Weight $+\alpha_i^{*(2)}$ on (E2$_i$) for each $i \in \mathrm{Add}_2$;
- Weights $+a_i^{*(2)}$, $+b_i^{*(2)}$, $+c_i^{*(2)}$ on (E1$_{i,p}$), (E1$_{i,q}$), (E1$_{i,r}$) respectively for each $i \in \mathrm{Sqh}_2$.

Because every matrix in (E1)–(E4) is supported strictly inside the diagonal blocks (and all (E0) weights are $0$), $S$ is strictly block-diagonal; hence evaluating $\mathrm{tr}(S X)$ on an arbitrary block-diagonal symmetric matrix $X$ uniquely determines every entry of $S$. Summing the two groups of terms:
1. *(E4) $+ \sum_{m=1}^{\ell_1} v_1(m) \cdot (\text{E3}_m)$:*
   - Coefficient of $\gamma$: $+1$. Coefficient of $x_{\ell_2}$: $+1$. Coefficient of $t$: $-v_1(\ell_1)$.
   - For each $i \in \mathrm{Add}_1$, the coefficient of $\alpha_i$ is $v_1(i) - v_1(j_i) - v_1(k_i) = 0$.
   - For each $i \in \mathrm{Sqh}_1$, the $Z_i$-terms are $2 v_1(i) a_i + v_1(j_i)(2 b_i) + c_i = v_1(j_i)^2 a_i + 2 v_1(j_i) b_i + c_i = \mathrm{tr}(R_i^{(1)} Z_i)$, where $R_i^{(1)} := \binom{v_1(j_i)}{1} (v_1(j_i), 1) \succeq 0$.
2. *$\sum_{i \in \mathrm{Add}_2} \alpha_i^{*(2)} (\text{E2}_i) + \sum_{i \in \mathrm{Sqh}_2} \bigl(a_i^{*(2)}(\text{E1}_{i,p}) + b_i^{*(2)}(\text{E1}_{i,q}) + c_i^{*(2)}(\text{E1}_{i,r})\bigr)$:*
   - Coefficient of $w_i$ ($i \in \mathrm{Add}_2$): $+\alpha_i^{*(2)} > 0$.
   - $M_i$-terms ($i \in \mathrm{Sqh}_2$): $a_i^{*(2)} p_i + 2 b_i^{*(2)} q_i + c_i^{*(2)} r_i = \mathrm{tr}(Z_i^{*(2)} M_i)$ with $Z_i^{*(2)} \succeq 0$.
   - For each $m = 1, \dots, \ell_2$, the coefficient of $x_m$ is $-u_m^{(2)} + \sum_{i \in \mathrm{Add}_2}(\mathbf{1}[j_i=m] + \mathbf{1}[k_i=m])\alpha_i^{*(2)} - \sum_{i \in \mathrm{Sqh}_2} \mathbf{1}[j_i=m]\cdot 2 b_i^{*(2)} = -\mathbf{1}[m = \ell_2]$ by balance equation (B) for $\mathcal{S}^{(2)}$. Thus every $x_m$ ($m < \ell_2$) cancels to $0$, and $-x_{\ell_2}$ cancels $+x_{\ell_2}$ from (E4).
   - Coefficient of $t$ (from $x_0 = t$ in (E2), (E1$_{i,q}$) and from $-t$ in (E1$_{i,r}$)):
     $$\sum_{i \in \mathrm{Add}_2}\bigl(\mathbf{1}[j_i=0] + \mathbf{1}[k_i=0]\bigr)\alpha_i^{*(2)} - \sum_{i \in \mathrm{Sqh}_2}\mathbf{1}[j_i=0]\cdot 2 b_i^{*(2)} - \sum_{i \in \mathrm{Sqh}_2} c_i^{*(2)} = \Phi_{\mathrm{dual}}^{(2)}(\alpha^{*(2)}, Z^{*(2)}) = v(s_{\ell_2}^{(2)}).$$

Adding (1) and (2) shows that $S$ is strictly block-diagonal with blocks:
- $[\gamma]$-block: $[1] \succ 0$ (hence $S \neq 0$!);
- $[t]$-block: $[v(s_{\ell_2}^{(2)}) - v(s_{\ell_1}^{(1)})] = [-v(g_s)] \succeq 0$ (since $v(g_s) \le 0$);
- $[\alpha_i]$- and $[x_m]$-blocks: $[0] \succeq 0$;
- $[w_i]$-blocks: $[\alpha_i^{*(2)}] \succ 0$;
- $Z_i$-blocks: $R_i^{(1)} \succeq 0$; $M_i$-blocks: $Z_i^{*(2)} \succeq 0$.

Hence $S \in \mathcal{L}_{B_{\mathcal{C}}} \cap (\mathbb{S}_+^N \setminus \{0\})$, proving that $B_{\mathcal{C}}$ is **not** indefinite! Finally, $\mathsf{PosSLP}$-hardness of $\mathsf{DEFINITE}$ follows immediately from Theorem 3(3). $\square$

---

### 4.3 Direct Reduction from Question 3 to Question 1

**Theorem 5 (Question 3 Reduces to Question 1; Surjectivity Is Also $\mathsf{PosSLP}$-Hard).** *For any symmetric bilinear map $B : \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^m$ with matrices $A_1, \dots, A_m \in \mathrm{Sym}_n(\mathbb{Q})$, let $B^{\oplus m} : (\mathbb{R}^n)^m \times (\mathbb{R}^n)^m \to \mathbb{R}^m$ be its $m$-fold block-diagonal direct sum (with matrices $I_m \otimes A_j \in \mathrm{Sym}_{mn}(\mathbb{Q})$), so $Q_{B^{\oplus m}}(u^{(1)}, \dots, u^{(m)}) = \sum_{\ell=1}^m Q_B(u^{(\ell)})$. Then*
$$B \text{ is full-span indefinite (Convention A)} \;\Longleftrightarrow\; Q_{B^{\oplus m}} \text{ is surjective}.$$
*In particular, Question 3 polynomial-time many-one reduces to Question 1, and surjectivity of $Q_B$ is both $\mathsf{NP}$-hard (Theorem 1) and $\mathsf{PosSLP}$-hard (Theorems 4–5).*

*Proof.*
- *($\Leftarrow$)* If $Q_{B^{\oplus m}}$ is surjective, then for every $\lambda \in \mathbb{R}^m \setminus \{0\}$, choosing $v = -\lambda$ gives $\sum_{\ell=1}^m \lambda Q_B(u^{(\ell)}) = -\|\lambda\|_2^2 < 0$, so some $\ell$ has $\lambda Q_B(u^{(\ell)}) < 0$ (not PSD); choosing $v = +\lambda$ gives some $\ell'$ with $\lambda Q_B(u^{(\ell')}) > 0$ (not NSD). Hence $B$ is full-span indefinite.
- *($\Rightarrow$)* Suppose $B$ is full-span indefinite, and set $C := \mathrm{conv}(\mathrm{image}(Q_B)) \subseteq \mathbb{R}^m$. Since $\alpha Q_B(u) = Q_B(\sqrt{\alpha} u)$ for $\alpha \ge 0$, $C$ is a convex cone containing $0$ and equals the conic hull of $\mathrm{image}(Q_B)$. We first show $C = \mathbb{R}^m$. Assume for contradiction $v_0 \in \mathbb{R}^m \setminus C$.
  - If $\mathrm{span}(C) \subsetneq \mathbb{R}^m$, any $\lambda \in (\mathrm{span}(C))^\perp \setminus \{0\}$ gives $\lambda Q_B \equiv 0$, contradicting indefiniteness.
  - Otherwise $\mathrm{span}(C) = \mathbb{R}^m$, so $C$ contains $m$ linearly independent vectors $v_1, \dots, v_m$, hence contains the nonempty open cone $\{\sum_{i=1}^m t_i v_i : t_i > 0\}$, so $\mathrm{int}(C) \neq \emptyset$. Fix $p \in \mathrm{int}(C)$ and $r > 0$ with $B_2(p, r) \subseteq C$. We claim $\overline{C} \neq \mathbb{R}^m$: if $\overline{C} = \mathbb{R}^m$, then $q := 2 v_0 - p \in \overline{C}$, so there exists $q' \in C$ with $\|q' - q\|_2 < r$; then $p' := 2 v_0 - q' = p + (q - q') \in B_2(p, r) \subseteq C$, whence $v_0 = \frac{1}{2}(p' + q') \in C$, contradiction. Pick $w_0 \in \mathbb{R}^m \setminus \overline{C}$, let $c^* \in \overline{C}$ be the unique closest point to $w_0$ in the closed convex cone $\overline{C}$, and set $\lambda := c^* - w_0 \neq 0$. By first-order optimality, $\langle \lambda, c - c^* \rangle \ge 0$ for all $c \in \overline{C}$; plugging in $c = 0$ and $c = 2 c^*$ forces $\langle \lambda, c^* \rangle = 0$, hence $\lambda \cdot c \ge 0$ for all $c \in C$, so $\lambda Q_B \succeq 0$, contradicting indefiniteness.

  Therefore $C = \mathbb{R}^m$. The target $v = \mathbf{0}$ is attained at $(\mathbf{0}, \dots, \mathbf{0})$. For any $v \in \mathbb{R}^m \setminus \{\mathbf{0}\}$, write $v = \sum_{i=1}^k c_i w_i$ with $c_i > 0$, $w_i \in \mathrm{image}(Q_B)$, and $k \ge 1$ minimal. If $k > m$, then $w_1, \dots, w_k \in \mathbb{R}^m$ are linearly dependent, so $\exists \alpha \in \mathbb{R}^k \setminus \{0\}$ with $\sum_{i=1}^k \alpha_i w_i = 0$ and (negating $\alpha$ if needed) $\max_i \alpha_i > 0$. Setting $\tau := \min_{i : \alpha_i > 0} (c_i / \alpha_i) > 0$ yields $c_i' := c_i - \tau \alpha_i \ge 0$ with at least one $c_i' = 0$ and $\sum_{i=1}^k c_i' w_i = v$, contradicting minimality of $k$. Thus $k \le m$, so $v = \sum_{\ell=1}^k c_\ell Q_B(z^{(\ell)}) = \sum_{\ell=1}^k Q_B(\sqrt{c_\ell} z^{(\ell)}) = Q_{B^{\oplus m}}(\sqrt{c_1} z^{(1)}, \dots, \sqrt{c_k} z^{(k)}, \mathbf{0}, \dots, \mathbf{0})$. $\square$

---

## 5. Exact Scope, Verification, and What Is Not Established

- **Mechanical verification:** The accompanying script [`verify.py`](verify.py) (strictly zero floating-point literals, zero `float()` calls, zero `/` `ast.Div` operators, verified by its built-in AST audit) independently verifies in exact `int`/`Fraction`/`sympy.Rational` arithmetic: (i) all canonical `math/0204068` examples; (ii) Theorems 1–2 on SAT and UNSAT Positive 1-in-3 SAT instances (including repeated variables and duplicate clauses), symbolically checking the global $C^\infty$ right inverse, the $x_{\mathrm{frac}}$ indefiniteness witness, linear independence, and constant-precision decoding for both value error $\le \frac{1}{2}$ and fiber error $\le \frac{1}{10}$ (including $x_0 < 0$); (iii) Theorem 3 orthogonal duality; (iv) Theorem 4 across 10 diverse `PosSLP` circuits (positive, exact zero, negative, deep squaring, self-multiplication, $s=0$), verifying exact matrix entries in $\{-2,\dots,2\}$, exact $\mathbb{Q}$-linear independence via sparse `DomainMatrix.rref()`, exact block-Sylvester positive definiteness of $X \in \mathcal{L}^\perp$ when $v(g_s) > 0$, and exact block-PSD non-indefiniteness certificate $S \in \mathcal{L} \setminus \{0\}$ when $v(g_s) \le 0$; and (v) Theorem 5 on $Q_1^{\oplus 3}$ for Bullo et al.'s canonical indefinite non-surjective map $Q_1(x,y,z) = (xy, xz, yz)$.
- **What is not established:**
  1. Unconditional separations $\mathsf{P} \neq \mathsf{NP}$ or $\mathsf{PosSLP} \notin \mathsf{P}$ (standard open complexity-theoretic hypotheses).
  2. Tight completeness of Question 1 (`SURJECTIVE`) within the range between $\mathsf{NP} \cup \mathsf{PosSLP}$ and $\forall\exists\mathbb{R} \subseteq \mathsf{EXPTIME}$ (in particular, whether `SURJECTIVE` is $\mathsf{coNP}$-hard, $\exists\mathbb{R}$-hard, or $\forall\exists\mathbb{R}$-complete remains open).
  3. Whether general *non-strict* $\mathsf{SDP\text{-}FEAS}$ reduces to $\mathsf{INDEFINITE}$ ($\mathsf{STRICT\text{-}HOM\text{-}SDP\text{-}FEAS}$), and whether $\mathsf{INDEFINITE}$ lies in $\mathsf{P}$ in the BSS real-number model (where we establish $\mathsf{NP}_{\mathbb{R}} \cap \mathsf{coNP}_{\mathbb{R}}$).
  4. This document is an internally audited written proof with exact computer verification, not formal peer review.

---

## References

1. E. Allender, P. Bürgisser, J. Kjeldgaard-Pedersen, and P. B. Miltersen, *On the complexity of numerical analysis*, SIAM J. Comput. 38(5) (2009), 1987–2006.
2. F. Bullo, J. Cortés, A. D. Lewis, and S. Martínez, *Computational problems for vector-valued quadratic forms*, `arXiv:math/0204068v1` (2002); in V. D. Blondel and A. Megretski, eds., *Unsolved Problems in Mathematical Systems and Control Theory*, Princeton Univ. Press, 2004.
3. F. Bullo and A. D. Lewis, *Low-order controllability and kinematic reductions for affine connection control systems*, SIAM J. Control Optim. 44(3) (2005), 885–908.
4. J. Canny, *Some algebraic and geometric computations in PSPACE*, Proc. 20th ACM STOC (1988), 460–467.
5. M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, 1979.
6. D. Yu. Grigoriev, *Complexity of deciding Tarski algebra*, J. Symbolic Comput. 5(1–2) (1988), 65–108.
7. L. Porkolab and L. Khachiyan, *On the complexity of semidefinite programs*, J. Global Optim. 10 (1997), 351–365.
8. M. V. Ramana, *An exact duality theory for semidefinite programming and its complexity implications*, Math. Programming 77 (1997), 129–162.
9. J. Renegar, *On the computational complexity and geometry of the first-order theory of the reals*, J. Symbolic Comput. 13(3) (1992), 255–352.
10. T. J. Schaefer, *The complexity of satisfiability problems*, Proc. 10th ACM STOC (1978), 216–226.
11. S. P. Tarasov and M. N. Vyalyi, *Semidefinite programming and arithmetic circuit evaluation*, Discrete Appl. Math. 156(11) (2008), 2070–2078 (`arXiv:cs/0512035`).
