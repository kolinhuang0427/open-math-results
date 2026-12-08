# Simultaneous Degree and Weight Upper Bounds for General-Domain Polynomial Threshold Functions of Arbitrary Length

- **Target:** `targets/hansen-tr13-021-ptf-degree`
- **Primary Source:** Kristoffer Arnsfelt Hansen and Vladimir V. Podolskii, *"Polynomial threshold functions and Boolean threshold circuits"*, Electronic Colloquium on Computational Complexity (ECCC), Report No. 21 (Feb. 5, 2013); also MFCS 2013 and *Information and Computation* 240 (2015), pp. 56–73, **Section 4 ("Weights and Degree"), p. 11 (PDF p. 12)**.
- **Author:** `attack-154`
- **Status Label:** Written proof, mechanically checked on exact small- and multi-scale instances (not peer-reviewed).

---

## 1. Primary-Source Open Problem and What Is Settled

In Section 4 (*"Weights and Degree"*, ECCC TR13-021, p. 11 / PDF p. 12), Hansen and Podolskii study polynomial threshold functions (PTFs) over the domain $\{1, 2\}^n$: a Boolean function $f : \{1, 2\}^n \to \{0, 1\}$ belongs to $\mathsf{PTF}_{1,2}(s, d)$ if there exists a polynomial $P(y) = \sum_{j=1}^s w_j \prod_{i=1}^n y_i^{a_{ij}} \in \mathbb{Z}[y_1, \dots, y_n]$ of length (number of monomials) at most $s$ and total degree $\deg(P) = \max_j \sum_{i=1}^n a_{ij} \le d$ such that $f(y) = 1 \iff P(y) \ge 0$ for all $y \in \{1, 2\}^n$. The *weight* of $P$ is $\max_j |w_j|$. They write $\mathsf{PTF}_{1,2}(d(n)) := \mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n))$ and $\mathsf{PTF}_{1,2}(\infty) := \mathsf{PTF}_{1,2}(\mathrm{poly}(n), \infty)$, and state verbatim:

> "Currently we are unable to give an upper bound on the degree required to compute a Boolean function given a bound on the length. That is, we don't know if $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n)) = \mathsf{PTF}_{1,2}(\infty)$ for any function $d(n)$, and in particular we don't know if $\mathsf{PTF}_{1,2}(\mathrm{poly}(n)) = \mathsf{PTF}_{1,2}(\infty)$, though as we have indicated we believe the latter to be false. We first show that the degree can be bounded in terms of the weight, and conversely the weight can be bounded in terms of the degree. We currently know of no method to bound the degree and weight simultaneously in terms of the length. Note that the proof of Proposition 4 together with the upper bound $n^{O(n)}$ on the weight of linear threshold functions [21] imply that for any PTF $P$ of constant length there is another PTF $P'$ of constant length and degree $n^{O(n)}$ computing the same function. However the precise length of $P'$ is exponential in the length of $P$. We are able to avoid the exponential increase only for length 3, and we feel the proof of this gives some indications about the difficulty of the general problem."

### Summary of Results

We resolve both the simultaneous length-to-(degree, weight) bounding problem (for every length $s \ge 1$ without increasing the length) and the explicit degree-bound question for polynomial length:

1. **Simultaneous degree and weight bounds for arbitrary length $s$ with zero length blowup (Theorem 1):** Every $f \in \mathsf{PTF}_{1,2}(s, \infty)$ (even allowing real coefficients $w_j \in \mathbb{R}$) is computed by a strict integer PTF $P' \in \mathbb{Z}[y_1, \dots, y_n]$ of length at most $s$, total degree at most
   $$d(n, s) := n \left(\lceil \log_2(s!) \rceil + \sqrt{(s-1)n}\right) \bigl((s-1)n\bigr)^{(s-1)n/2} = 2^{\frac{s-1}{2} n \log_2((s-1)n) + O(\log(sn))}$$
   (for $s \ge 2$; degree $0$ for $s = 1$), and simultaneous integer weight at most $s^{s/2} 2^{(s-1)\deg(P')}$.
2. **Constant length $s \ge 4$ without exponential length blowup (Corollary 1):** For every fixed constant $s \ge 1$, $\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}(s, n^{O(n)})$ with simultaneous weight $2^{n^{O(n)}}$. This generalizes TR13-021 Proposition 16 from $s = 3$ to all $s \ge 1$ with no length increase, and strictly sharpens Proposition 16 at $s = 3$ ($N = 2n$ vs. $3n + 5$ variables).
3. **Polynomial length and universal explicit degree bounds (Corollary 2):** For every $k \ge 1$, $\mathsf{PTF}_{1,2}(n^k, \infty) = \mathsf{PTF}_{1,2}(n^k, 2^{O(n^{k+1}\log n)})$, hence $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), 2^{\mathrm{poly}(n)}) = \mathsf{PTF}_{1,2}(\infty)$. Asymptotically, $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n)) = \mathsf{PTF}_{1,2}(\infty)$ holds for any explicit super-polynomial-exponent function such as $d(n) = 2^{n^{\log_2 n}}$; and unconditionally for all $n \ge 1$ and all $s \ge 1$, $\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}(s, D_{\mathrm{univ}}(n))$ where $D_{\mathrm{univ}}(1) = 1$ and $D_{\mathrm{univ}}(n) = 2^{n^2 2^n}$ for $n \ge 2$.
4. **Extension to integer-ratio same-sign domains (Corollary 3):** The same method applies to $\{a, m a\}^n$ for any $a \in \mathbb{R} \setminus \{0\}$ and integer $m \ge 2$, with $c = \lceil \log_m(r!) \rceil$.

### What Is Not Claimed

- The polynomial-degree collapse question $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), \mathrm{poly}(n)) \stackrel{?}{=} \mathsf{PTF}_{1,2}(\infty)$ (which by TR13-021 Proposition 10 is tied to $\mathsf{THR} \circ \mathsf{THR} \subseteq \mathsf{THR} \circ \mathsf{MAJ} \circ \mathsf{AND}_2$) is **not** resolved here and remains open.
- Tightening the gap for constant $s \ge 3$ between the TR13-021 Theorem 17 lower bound $2^{\Omega(n^\varepsilon)}$ and our upper bound $n^{\frac{s-1}{2} n + O(n)}$ remains open.

---

## 2. Key Idea

Hansen and Podolskii's Propositions 15 and 16 keep the real coefficients $w_1, \dots, w_s$ directly inside the evaluation inequalities $\sum_{j=1}^s w_j 2^{\ell_j(x)} \gtrless 0$; at $s = 4$, near-canceling fractional weights satisfy coupled algebraic identities (such as $d_1 + 2 d_3 = d_4 + 2 d_2$) that prevent decoupling cancellation scales into independent integer variables.

Our proof **eliminates the real weights $w_1, \dots, w_s$ first**. Writing $M_{x, j} = 2^{\sum_{i=1}^n a_{ij} x_i}$ for $x \in \{0, 1\}^n$ and restricting to $r = \mathrm{rank}(M) \le s$ linearly independent columns $A$, Gordan's alternative and Carathéodory's theorem imply that the existence of a separating weight vector $u \in \mathbb{R}^r$ depends **exclusively** on the sign vector (chirotope) in $\{-1, 0, +1\}^{\binom{2^n}{r}}$ of all $r \times r$ minors $\det A_S$. Every $r \times r$ minor expands as
$$\det A_S = \sum_{\pi \in S_r} \mathrm{sgn}(\pi) \, 2^{L_{S, \pi}(a)},$$
which has **no real weights at all**—only $\{-1, +1\}$ coefficients and $\{0, 1\}$-linear integer exponents in $a$. Applying a block-partition linear system with cutoff $c = \lceil \log_2(r!) \rceil$ simultaneously to all $\binom{2^n}{r}$ minors preserves every minor sign exactly, using only $N = (r - 1)n$ variables (after factoring out per-variable minimum exponents) and constraint entries in $\{-1, 0, 1\}$. Crucially, the small-integer-solution bound for pointed polyhedra (via Minkowski–Weyl, Carathéodory, Cramer, and column-wise Hadamard) depends **only** on the dimension $N$ and right-hand-side bound $c$, and is completely **independent** of the number of constraints. Once small exponents $a'$ are obtained, a full-rank vertex of the weight LP immediately yields simultaneous bounded integer weights via Cramer's rule and Hadamard's inequality.

---

## 3. Notation and Preliminaries

Identify $y \in \{1, 2\}^n$ with $x \in \{0, 1\}^n$ via $y_i = 2^{x_i}$ ($1 \le i \le n$), and define $\varepsilon_x := 2 f(y) - 1 \in \{-1, +1\}$. Thus $f(y) = 1 \iff \varepsilon_x = +1$ and $f(y) = 0 \iff \varepsilon_x = -1$. A PTF $P(y) = \sum_{j=1}^s w_j \prod_{i=1}^n y_i^{a_{ij}}$ ($w_j \in \mathbb{R}$, $a_{ij} \in \mathbb{Z}_{\ge 0}$) evaluates at $y = (2^{x_1}, \dots, 2^{x_n})$ to
$$P(y) = \sum_{j=1}^s w_j 2^{\sum_{i=1}^n a_{ij} x_i} = (M w)_x,$$
where $M \in \mathbb{R}^{2^n \times s}$ has entries $M_{x, j} = 2^{\sum_{i=1}^n a_{ij} x_i} \ge 1$.

Fix an arbitrary total ordering $\prec$ on $\{0, 1\}^n$. For any matrix $A \in \mathbb{R}^{2^n \times r}$ (rows indexed by $\{0, 1\}^n$) and any $r$-element subset $S = \{x^{(1)} \prec \dots \prec x^{(r)}\} \subseteq \{0, 1\}^n$, let $A_S \in \mathbb{R}^{r \times r}$ denote the submatrix with rows $A_{x^{(1)}}, \dots, A_{x^{(r)}}$ in increasing $\prec$-order. For $t \in \mathbb{R}$, define $\mathrm{sgn}(t) \in \{-1, 0, +1\}$ by $\mathrm{sgn}(t) = +1$ if $t > 0$, $-1$ if $t < 0$, and $0$ if $t = 0$.

---

## 4. Lemmas and Complete Proofs

### Lemma 1 (Strictness and Exponent Normalization)

*Let $n \ge 1$, $s \ge 1$, and let $f : \{1, 2\}^n \to \{0, 1\}$ be a non-constant Boolean function computed by $P(y) = \sum_{j=1}^s w_j \prod_{i=1}^n y_i^{a_{ij}}$ with $w_j \in \mathbb{R}$ and $a_{ij} \in \mathbb{Z}_{\ge 0}$. Then there exist an integer $r$ with $2 \le r \le \min(s, 2^n)$, an exponent matrix $\tilde{a} = (\tilde{a}_{ij}) \in \mathbb{Z}_{\ge 0}^{n \times r}$, indices $j_1, \dots, j_n \in \{1, \dots, r\}$, and a vector $u \in \mathbb{R}^r$ such that:*
1. *$\tilde{a}_{i, j_i} = 0$ for every $i \in \{1, \dots, n\}$;*
2. *the matrix $A \in \mathbb{R}^{2^n \times r}$ defined by $A_{x, j} := 2^{\sum_{i=1}^n \tilde{a}_{ij} x_i}$ has full column rank $r$; and*
3. *$\varepsilon_x (A u)_x > 0$ for every $x \in \{0, 1\}^n$.*

**Proof.**
First enforce strict inequality on $f^{-1}(1)$. Since $f$ is non-constant, the set $F_0 := \{y \in \{1, 2\}^n : f(y) = 0\}$ is nonempty and finite, and $P(y) < 0$ for all $y \in F_0$. Let
$$\mu := \min_{y \in F_0} (-P(y)) > 0, \qquad U := \max_{y \in \{1, 2\}^n} \prod_{i=1}^n y_i^{a_{i1}} \ge 1, \qquad \delta := \frac{\mu}{2 U} > 0.$$
Define $\tilde{w} \in \mathbb{R}^s$ by $\tilde{w}_1 := w_1 + \delta$ and $\tilde{w}_j := w_j$ for $j \ge 2$, and let $\widetilde{P}(y) := P(y) + \delta \prod_{i=1}^n y_i^{a_{i1}}$. Since $\prod_{i=1}^n y_i^{a_{i1}} \ge 1 > 0$ for all $y \in \{1, 2\}^n$:
- if $f(y) = 1$, then $P(y) \ge 0$, so $\widetilde{P}(y) \ge \delta > 0$;
- if $f(y) = 0$, then $P(y) \le -\mu$, so $\widetilde{P}(y) \le -\mu + \delta U = -\mu/2 < 0$.

Thus $\varepsilon_x (M \tilde{w})_x > 0$ for all $x \in \{0, 1\}^n$.

Next, let $r := \mathrm{rank}(M) \le \min(s, 2^n)$. Since every entry of $M$ is at least $1$, $M \neq 0$, so $r \ge 1$. If $r = 1$, then all columns of $M$ are scalar multiples of column $1$, so $M \tilde{w} = \alpha M_{:, 1}$ for some $\alpha \in \mathbb{R}$; since $M_{x, 1} > 0$ for all $x$, $(M \tilde{w})_x$ has constant sign on $\{0, 1\}^n$, contradicting that $f$ is non-constant. Hence $2 \le r \le \min(s, 2^n)$.

Choose a subset $J \subseteq \{1, \dots, s\}$ of size $|J| = r$ such that the $2^n \times r$ submatrix $M_{:, J}$ has full column rank $r$. Because $\mathrm{col}(M_{:, J}) = \mathrm{col}(M)$, there exists $u \in \mathbb{R}^r$ such that $M_{:, J} u = M \tilde{w}$, so $\varepsilon_x (M_{:, J} u)_x > 0$ for all $x \in \{0, 1\}^n$. Relabeling the columns in $J$ as $1, \dots, r$, let $\mu_i := \min_{1 \le j \le r} a_{ij} \in \mathbb{Z}_{\ge 0}$ for each $i \in \{1, \dots, n\}$, choose $j_i \in \{1, \dots, r\}$ with $a_{i, j_i} = \mu_i$, and set $\tilde{a}_{ij} := a_{ij} - \mu_i \in \mathbb{Z}_{\ge 0}$. Then $\tilde{a}_{i, j_i} = 0$ for every $i$, and the resulting matrix $A_{x, j} = 2^{\sum_{i=1}^n \tilde{a}_{ij} x_i}$ satisfies $A = D_\mu M_{:, J}$, where $D_\mu = \mathrm{diag}\!\left(2^{-\sum_{i=1}^n \mu_i x_i}\right)_{x \in \{0,1\}^n}$ has strictly positive diagonal entries. Consequently $\mathrm{rank}(A) = \mathrm{rank}(M_{:, J}) = r$ and $\varepsilon_x (A u)_x = (D_\mu)_{x, x} \varepsilon_x (M_{:, J} u)_x > 0$ for all $x \in \{0, 1\}^n$. $\blacksquare$

---

### Lemma 2 (Chirotope Sign-Separation Equivalence)

*Let $m \ge r \ge 1$, let $A, A' \in \mathbb{R}^{m \times r}$ both have full column rank $r$, and let $\varepsilon \in \{-1, +1\}^m$. Suppose that for every $r$-element subset $S \subseteq \{1, \dots, m\}$ (ordered increasingly),*
$$\mathrm{sgn}(\det A_S) = \mathrm{sgn}(\det A'_S).$$
*If there exists $u \in \mathbb{R}^r$ such that $\varepsilon_x (A u)_x > 0$ for all $x \in \{1, \dots, m\}$, then there exists $u' \in \mathbb{R}^r$ such that $\varepsilon_x (A' u')_x > 0$ for all $x \in \{1, \dots, m\}$.*

**Proof.**
Define the signed row vectors $v_x := \varepsilon_x A_x \in \mathbb{R}^r$ and $v'_x := \varepsilon_x A'_x \in \mathbb{R}^r$ for $x \in \{1, \dots, m\}$. Note first that for any ordered $r$-tuple $(z_1, \dots, z_r)$ of distinct indices in $\{1, \dots, m\}$, forming the $r \times r$ matrices $W, W'$ with rows $v_{z_1}, \dots, v_{z_r}$ and $v'_{z_1}, \dots, v'_{z_r}$ respectively satisfies
$$\det(W) = \gamma \det(A_S), \qquad \det(W') = \gamma \det(A'_S),$$
where $S = \{z_1, \dots, z_r\}$ and $\gamma := \mathrm{sgn}(\tau) \prod_{t=1}^r \varepsilon_{z_t} \in \{-1, +1\}$ depends only on the ordering permutation $\tau$ sorting $(z_1, \dots, z_r)$ and on $\varepsilon$. Thus $\mathrm{sgn}(\det W) = \mathrm{sgn}(\det W')$.

We first observe that $v'_x \neq 0$ for every $x$: indeed, if $v'_{x_0} = 0$, then every $r \times r$ minor of $A'$ containing row $x_0$ vanishes, so by hypothesis every $r \times r$ minor of $A$ containing row $x_0$ also vanishes. Choosing $r$ rows $y_1, \dots, y_r$ of $A$ forming a basis of $\mathbb{R}^r$ (possible since $\mathrm{rank}(A) = r$) and writing $A_{x_0} = \sum_{t=1}^r \alpha_t A_{y_t}$, replacing row $y_t$ by $A_{x_0}$ yields $0 = \alpha_t \det(A_{\{y_1, \dots, y_r\}})$, forcing $\alpha_t = 0$ for all $t$ and thus $v_{x_0} = 0$, contradicting $v_{x_0} \cdot u > 0$.

Now suppose for contradiction that no $u' \in \mathbb{R}^r$ satisfies $v'_x \cdot u' > 0$ for all $x \in \{1, \dots, m\}$. Since $\{v'_1, \dots, v'_m\}$ is finite, its convex hull $K := \mathrm{conv}\{v'_1, \dots, v'_m\} \subseteq \mathbb{R}^r$ is compact and convex. If $0 \notin K$, the strict hyperplane separation theorem yields $u' \in \mathbb{R}^r$ with $v'_x \cdot u' > 0$ for all $x$, a contradiction. Therefore $0 \in K$, so there exist a nonempty subset $T \subseteq \{1, \dots, m\}$ and strictly positive scalars $\{\lambda_x > 0 : x \in T\}$ such that $\sum_{x \in T} \lambda_x v'_x = 0$.

Choose such a nonempty subset $T = \{x_0, x_1, \dots, x_k\}$ of **minimum** cardinality $|T| = k + 1$. Since $v'_{x_0} \neq 0$, we have $k \ge 1$. We claim that $\{v'_{x_1}, \dots, v'_{x_k}\}$ is linearly independent. Suppose otherwise: then there exist $\mu_1, \dots, \mu_k \in \mathbb{R}$, not all zero, with $\sum_{t=1}^k \mu_t v'_{x_t} = 0$. Replacing $\mu$ by $-\mu$ if needed, we may assume $\mu_t > 0$ for at least one $t \in \{1, \dots, k\}$. Setting $\theta := \min\{\lambda_{x_t} / \mu_t : 1 \le t \le k,\, \mu_t > 0\} > 0$ and $\tilde{\lambda}_{x_0} := \lambda_{x_0} > 0$, $\tilde{\lambda}_{x_t} := \lambda_{x_t} - \theta \mu_t \ge 0$ ($1 \le t \le k$), we obtain $\sum_{t=0}^k \tilde{\lambda}_{x_t} v'_{x_t} = 0$ with $\tilde{\lambda}_{x_0} > 0$ and at least one $\tilde{\lambda}_{x_t} = 0$, contradicting the minimality of $|T|$.

In particular, $1 \le k \le r$. Since $\mathrm{rank}(A') = r$, the rows $\{v'_1, \dots, v'_m\}$ span $\mathbb{R}^r$, so we can extend the linearly independent set $\{v'_{x_1}, \dots, v'_{x_k}\}$ to a basis
$$\{v'_{x_1}, \dots, v'_{x_k}, v'_{y_1}, \dots, v'_{y_{r-k}}\}$$
of $\mathbb{R}^r$ using $r - k$ rows of $A'$. Note that $x_0 \notin \{x_1, \dots, x_k, y_1, \dots, y_{r-k}\}$ because $v'_{x_0} = -\sum_{t=1}^k (\lambda_{x_t}/\lambda_{x_0}) v'_{x_t} \in \mathrm{span}\{v'_{x_1}, \dots, v'_{x_k}\}$; hence the $r + 1$ indices $(u_0, u_1, \dots, u_r) := (x_0, x_1, \dots, x_k, y_1, \dots, y_{r-k})$ are pairwise distinct.

Form the $(r + 1) \times r$ matrices $B$ and $B'$ whose rows are $v_{u_0}, \dots, v_{u_r}$ and $v'_{u_0}, \dots, v'_{u_r}$, respectively. For each $i \in \{0, \dots, r\}$, let $B_{\setminus i}$ and $B'_{\setminus i}$ be the $r \times r$ matrices obtained by deleting row $i$, and define
$$d_i := (-1)^i \det(B_{\setminus i}), \qquad d'_i := (-1)^i \det(B'_{\setminus i}).$$
By the observation at the start of the proof, $\mathrm{sgn}(d_i) = \mathrm{sgn}(d'_i)$ for every $i \in \{0, \dots, r\}$.

For any $(r + 1) \times r$ matrix $H$ and any column index $c \in \{1, \dots, r\}$, adjoining column $c$ of $H$ as column $0$ produces an $(r + 1) \times (r + 1)$ matrix with two identical columns, whose determinant is $0$; expanding along column $0$ yields the algebraic identity
$$\sum_{i=0}^r (-1)^i \det(H_{\setminus i}) H_{i, c} = 0.$$
Applying this to $B'$ shows that $d' = (d'_0, \dots, d'_r)^T \in \ker((B')^T)$. Since the rows of $B'_{\setminus 0}$ form a basis of $\mathbb{R}^r$, we have $d'_0 = \det(B'_{\setminus 0}) \neq 0$ and $\mathrm{rank}(B') = r$, so $\dim \ker((B')^T) = (r + 1) - r = 1$. On the other hand, the nonzero vector $\Lambda := (\lambda_{x_0}, \lambda_{x_1}, \dots, \lambda_{x_k}, 0, \dots, 0)^T \in \mathbb{R}^{r+1}$ also lies in $\ker((B')^T)$. Therefore $d' = \alpha \Lambda$ for some $\alpha \in \mathbb{R} \setminus \{0\}$. Let $\sigma := \mathrm{sgn}(\alpha) \in \{-1, +1\}$. Since $\lambda_{x_t} > 0$ for $0 \le t \le k$, we have $\sigma d'_t > 0$ for $0 \le t \le k$ and $d'_i = 0$ for $k + 1 \le i \le r$.

Because $\mathrm{sgn}(d_i) = \mathrm{sgn}(d'_i)$ for all $i \in \{0, \dots, r\}$, it follows that $\sigma d_t > 0$ for $0 \le t \le k$ and $d_i = 0$ for $k + 1 \le i \le r$. Applying the column-cofactor identity to $B$ and multiplying by $\sigma$ gives
$$\sum_{t=0}^k (\sigma d_t) v_{x_t} = \sigma \sum_{i=0}^r d_i B_i = 0.$$
Taking the inner product with $u$ yields $0 = \sum_{t=0}^k (\sigma d_t)(v_{x_t} \cdot u) > 0$, since $\sigma d_t > 0$ and $v_{x_t} \cdot u > 0$ for every $0 \le t \le k$. This contradiction completes the proof. $\blacksquare$

---

### Lemma 3 (Minor-Block Sign-Preservation System)

*Let $n \ge 1$ and $2 \le r \le 2^n$, and let $\tilde{a} \in \mathbb{Z}_{\ge 0}^{n \times r}$ satisfy $\tilde{a}_{i, j_i} = 0$ for each $i \in \{1, \dots, n\}$ and some $j_i \in \{1, \dots, r\}$. Define $A \in \mathbb{R}^{2^n \times r}$ by $A_{x, j} := 2^{\sum_{i=1}^n \tilde{a}_{ij} x_i}$, and set*
$$N := (r - 1) n, \qquad c := \lceil \log_2(r!) \rceil \ge 1.$$
*Identify $\mathbb{R}^N$ with the subspace of matrices $a' \in \mathbb{R}^{n \times r}$ satisfying $a'_{i, j_i} = 0$ for all $i \in \{1, \dots, n\}$ via the vector $z(a') := (a'_{ij})_{1 \le i \le n,\, j \neq j_i} \in \mathbb{R}^N$. Then there exist $M \ge 1$, a matrix $H \in \{-1, 0, 1\}^{M \times N}$, and a vector $h \in \mathbb{Z}^M$ with $\|h\|_\infty \le c$ such that the polyhedron*
$$\mathcal{P} := \{z \in \mathbb{R}^N : H z \le h, \; z \ge 0\}$$
*satisfies:*
1. *$z(\tilde{a}) \in \mathcal{P} \cap \mathbb{Z}^N$; and*
2. *for every $z' = z(a') \in \mathcal{P} \cap \mathbb{Z}^N$ (with $a'_{i, j_i} := 0$), the matrix $A'_{x, j} := 2^{\sum_{i=1}^n a'_{ij} x_i}$ satisfies $\mathrm{sgn}(\det A'_S) = \mathrm{sgn}(\det A_S)$ for every $S \in \binom{\{0, 1\}^n}{r}$. In particular, if $\mathrm{rank}(A) = r$, then $\mathrm{rank}(A') = r$.*

**Proof.**
For each $r$-element subset $S = \{x^{(1)} \prec \dots \prec x^{(r)}\} \subseteq \{0, 1\}^n$, expanding the determinant by permutations $\pi \in S_r$ gives
$$\det A_S = \sum_{\pi \in S_r} \mathrm{sgn}(\pi) \prod_{k=1}^r 2^{\sum_{i=1}^n \tilde{a}_{i, \pi(k)} x^{(k)}_i} = \sum_{\pi \in S_r} \mathrm{sgn}(\pi) \, 2^{L_{S, \pi}(\tilde{a})},$$
where for any $a' \in \mathbb{R}^{n \times r}$ with $a'_{i, j_i} = 0$,
$$L_{S, \pi}(a') := \sum_{k=1}^r \sum_{i=1}^n x^{(k)}_i a'_{i, \pi(k)} = \sum_{i=1}^n \sum_{\substack{j=1 \\ j \neq j_i}}^r x^{(\pi^{-1}(j))}_i a'_{ij}.$$
Notice that $L_{S, \pi}$ is a homogeneous linear form in $z(a') \in \mathbb{R}^N$ whose coefficients all belong to $\{0, 1\}$, because each $j \in \{1, \dots, r\}$ appears as $\pi(k)$ for the unique index $k = \pi^{-1}(j)$. Consequently, for any $\pi, \sigma \in S_r$, the difference $L_{S, \pi}(a') - L_{S, \sigma}(a')$ is a linear form in $z(a')$ with all coefficients in $\{-1, 0, 1\}$.

For each $S \in \binom{\{0, 1\}^n}{r}$, order the $r!$ permutations of $S_r$ as $\pi_1, \pi_2, \dots, \pi_{r!}$ so that
$$L_{S, \pi_1}(\tilde{a}) \ge L_{S, \pi_2}(\tilde{a}) \ge \dots \ge L_{S, \pi_{r!}}(\tilde{a}).$$
Partition $\{1, \dots, r!\}$ into maximal contiguous blocks $B_1, \dots, B_m$ separated at every index $t \in \{1, \dots, r! - 1\}$ where $L_{S, \pi_t}(\tilde{a}) - L_{S, \pi_{t+1}}(\tilde{a}) \ge c$. Thus:
- for every consecutive pair $(t, t+1)$ in the **same** block, $d_t := L_{S, \pi_t}(\tilde{a}) - L_{S, \pi_{t+1}}(\tilde{a}) \in \{0, 1, \dots, c - 1\}$; we include in $H z \le h$ the two inequalities
  $$L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a') \le d_t \quad \text{and} \quad -\bigl(L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a')\bigr) \le -d_t,$$
  forcing $L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a') = d_t$;
- for every cut $(t, t+1)$ **between** adjacent blocks $B_q$ and $B_{q+1}$, $L_{S, \pi_t}(\tilde{a}) - L_{S, \pi_{t+1}}(\tilde{a}) \ge c$; we include in $H z \le h$ the inequality
  $$-\bigl(L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a')\bigr) \le -c,$$
  forcing $L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a') \ge c$.

Doing this across all $S \in \binom{\{0, 1\}^n}{r}$ produces a finite system $H z \le h$ with $H \in \{-1, 0, 1\}^{M \times N}$ and $h \in \mathbb{Z}^M$ satisfying $\|h\|_\infty \le c$. By construction, $z(\tilde{a}) \in \mathcal{P} \cap \mathbb{Z}^N$, proving (1).

Now let $z' = z(a') \in \mathcal{P} \cap \mathbb{Z}^N$ be arbitrary, and fix any $S \in \binom{\{0, 1\}^n}{r}$ with its blocks $B_1, \dots, B_m$ defined above. For each block $B_q$ ($1 \le q \le m$), let $t_q$ be the last (largest) index in $B_q$, and set $\beta_q := L_{S, \pi_{t_q}}(\tilde{a})$ and $\beta'_q := L_{S, \pi_{t_q}}(a')$. By telescoping the intra-block equalities $L_{S, \pi_t}(a') - L_{S, \pi_{t+1}}(a') = L_{S, \pi_t}(\tilde{a}) - L_{S, \pi_{t+1}}(\tilde{a}) \ge 0$, every $t \in B_q$ satisfies
$$L_{S, \pi_t}(a') - \beta'_q = L_{S, \pi_t}(\tilde{a}) - \beta_q \in \mathbb{Z}_{\ge 0}.$$
Define the integer
$$C_q := \sum_{t \in B_q} \mathrm{sgn}(\pi_t) \, 2^{L_{S, \pi_t}(\tilde{a}) - \beta_q} \in \mathbb{Z}.$$
Then the contribution of block $B_q$ is $C_q 2^{\beta_q}$ in $\det A_S$ and $C_q 2^{\beta'_q}$ in $\det A'_S$, so
$$\det A_S = \sum_{q=1}^m C_q 2^{\beta_q}, \qquad \det A'_S = \sum_{q=1}^m C_q 2^{\beta'_q}.$$

If $C_q = 0$ for all $q \in \{1, \dots, m\}$, then $\det A_S = 0 = \det A'_S$, so $\mathrm{sgn}(\det A'_S) = \mathrm{sgn}(\det A_S) = 0$.

Otherwise, let $q^* \in \{1, \dots, m\}$ be the smallest index with $C_{q^*} \neq 0$. Since $C_{q^*} \in \mathbb{Z} \setminus \{0\}$, we have $|C_{q^*}| \ge 1$. Every earlier block $q < q^*$ has $C_q = 0$ and contributes $0$ to both $\det A_S$ and $\det A'_S$. For every $t \in \bigcup_{q > q^*} B_q$, the sequence $L_{S, \pi_t}(a')$ drops by at least $c$ across the cut from $t_{q^*}$ to $t_{q^*} + 1$ and is non-increasing thereafter (since every step difference is either $d_t \ge 0$ or $\ge c > 0$); hence $L_{S, \pi_t}(a') \le \beta'_{q^*} - c$. Because $B_{q^*}$ is nonempty, $\left|\bigcup_{q > q^*} B_q\right| \le r! - 1$. Using $2^c \ge r! > r! - 1$, the sum of all later blocks satisfies
$$\left|\sum_{q > q^*} \sum_{t \in B_q} \mathrm{sgn}(\pi_t) \, 2^{L_{S, \pi_t}(a')}\right| \le (r! - 1) 2^{\beta'_{q^*} - c} = \frac{r! - 1}{2^c} \, 2^{\beta'_{q^*}} < 2^{\beta'_{q^*}} \le |C_{q^*}| \, 2^{\beta'_{q^*}}.$$
Therefore $\det A'_S = C_{q^*} 2^{\beta'_{q^*}} + \sum_{q > q^*} \sum_{t \in B_q} \mathrm{sgn}(\pi_t) 2^{L_{S, \pi_t}(a')}$ has the exact same sign as $C_{q^*}$. Since $z(\tilde{a}) \in \mathcal{P} \cap \mathbb{Z}^N$, the identical inequality at $\tilde{a}$ gives $\mathrm{sgn}(\det A_S) = \mathrm{sgn}(C_{q^*})$. Hence $\mathrm{sgn}(\det A'_S) = \mathrm{sgn}(\det A_S)$ for all $S$. Finally, if $\mathrm{rank}(A) = r$, then $\det A_{S^*} \neq 0$ for some $S^*$, whence $\det A'_{S^*} \neq 0$ and $\mathrm{rank}(A') = r$. $\blacksquare$

---

### Lemma 4 (Small Integer Solutions in Pointed Polyhedra)

*Let $M, N \ge 1$, $c \ge 1$, $H \in \{-1, 0, 1\}^{M \times N}$, and $h \in \mathbb{Z}^M$ with $\|h\|_\infty \le c$. Define $\mathcal{P} := \{z \in \mathbb{R}^N : H z \le h, \; z \ge 0\}$. If $\mathcal{P} \cap \mathbb{Z}^N \neq \emptyset$, then there exists $z' \in \mathcal{P} \cap \mathbb{Z}^N$ such that*
$$0 \le z'_t \le (c + \sqrt{N}) N^{N/2} \qquad \text{for all } t \in \{1, \dots, N\}.$$

*(This refines the von zur Gathen–Sieveking bound [31] used in TR13-021 by applying Hadamard's inequality column-wise rather than row-wise, replacing $c^N$ by $c$.)*

**Proof.**
Write $\mathcal{P} = \{z \in \mathbb{R}^N : \widetilde{H} z \le \widetilde{h}\}$ where $\widetilde{H} := \binom{H}{-I_N} \in \{-1, 0, 1\}^{(M+N) \times N}$ and $\widetilde{h} := \binom{h}{0} \in \mathbb{Z}^{M+N}$ satisfies $\|\widetilde{h}\|_\infty \le c$. Because $\mathcal{P} \subseteq \mathbb{R}_{\ge 0}^N$, $\mathcal{P}$ contains no line (is pointed): if $z + \lambda d \in \mathcal{P}$ for all $\lambda \in \mathbb{R}$, then $z_t + \lambda d_t \ge 0$ for all $\lambda \in \mathbb{R}$ forces $d = 0$.

By the Minkowski–Weyl decomposition for pointed polyhedra, $\mathcal{P} = \mathrm{conv}(V) + \mathrm{cone}(R)$, where $V$ is the finite nonempty set of vertices (extreme points) of $\mathcal{P}$ and $R$ is a finite set of nonzero generators of the extreme rays of the recession cone $\mathrm{rec}(\mathcal{P}) = \{d \in \mathbb{R}^N : \widetilde{H} d \le 0\} \subseteq \mathbb{R}_{\ge 0}^N$.

**Vertex bound.** Each vertex $v \in V$ is the unique solution of $N$ linearly independent active constraints $D v = \widetilde{h}_D$, where $D \in \{-1, 0, 1\}^{N \times N}$ is an invertible submatrix of $\widetilde{H}$ and $\widetilde{h}_D$ is the corresponding subvector of $\widetilde{h}$. By Cramer's rule, $v_t = \det(D^{(t)}) / \det(D)$, where $D^{(t)}$ is obtained from $D$ by replacing column $t$ with $\widetilde{h}_D$. Since $D$ is an invertible integer matrix, $|\det(D)| \ge 1$. In $D^{(t)}$, column $t$ has entries in $[-c, c]$ and hence Euclidean norm at most $c\sqrt{N}$, while each of the remaining $N - 1$ columns has entries in $\{-1, 0, 1\}$ and hence Euclidean norm at most $\sqrt{N}$. By Hadamard's inequality,
$$0 \le v_t = \frac{|\det(D^{(t)})|}{|\det(D)|} \le |\det(D^{(t)})| \le (c\sqrt{N})(\sqrt{N})^{N-1} = c N^{N/2}.$$

**Extreme-ray bound.** Every extreme ray of $\mathrm{rec}(\mathcal{P})$ is a $1$-dimensional face of $\mathrm{rec}(\mathcal{P})$, hence equals $\mathrm{rec}(\mathcal{P}) \cap \ker(E)$ for some $(N - 1) \times N$ submatrix $E$ of $\widetilde{H}$ of rank $N - 1$.
- If $N = 1$, then $\mathrm{rec}(\mathcal{P}) \subseteq \mathbb{R}_{\ge 0}$, so any extreme ray is generated by $g = (1) \in \mathbb{Z}_{\ge 0}^1$, which satisfies $\|g\|_\infty = 1 = 1^{(1-1)/2}$.
- If $N \ge 2$, define $g \in \mathbb{Z}^N$ by $g_t := (-1)^t \det(E_{\setminus t})$ for $t \in \{1, \dots, N\}$, where $E_{\setminus t}$ is obtained from $E$ by deleting column $t$. Because $\mathrm{rank}(E) = N - 1$, $g \neq 0$; and for every row $e^T$ of $E$, $e^T g = \sum_{t=1}^N (-1)^t e_t \det(E_{\setminus t}) = 0$ by Laplace expansion of the $N \times N$ matrix obtained by adjoining row $e^T$ to $E$. Thus $g \in \ker(E) \setminus \{0\}$. Since $\dim \ker(E) = 1$, replacing $g$ by $-g$ if necessary produces an integer generator $g \in \mathrm{rec}(\mathcal{P}) \cap \mathbb{Z}_{\ge 0}^N$ of the extreme ray. By Hadamard's inequality applied to the $(N - 1) \times (N - 1)$ matrix $E_{\setminus t}$ with entries in $\{-1, 0, 1\}$,
  $$0 \le g_t = |\det(E_{\setminus t})| \le (N - 1)^{(N-1)/2} < N^{(N-1)/2}.$$

Thus, for every $N \ge 1$, we may take $R \subseteq \mathrm{rec}(\mathcal{P}) \cap \mathbb{Z}_{\ge 0}^N$ with $\|g\|_\infty \le N^{(N-1)/2}$ for every $g \in R$.

**Reduction of an integer point.** Pick $z \in \mathcal{P} \cap \mathbb{Z}^N$ and write $z = v + y$ with $v \in \mathrm{conv}(V)$ and $y \in \mathrm{cone}(R)$. By Carathéodory's theorem for cones in $\mathbb{R}^N$, $y = \sum_{q=1}^k \lambda_q g^{(q)}$ for some $0 \le k \le N$, $g^{(1)}, \dots, g^{(k)} \in R$, and $\lambda_1, \dots, \lambda_k \ge 0$. (Indeed, in any minimal-length nonnegative representation of $y$, the vectors $g^{(1)}, \dots, g^{(k)}$ are linearly independent, so $k \le N$.) Define
$$z' := z - \sum_{q=1}^k \lfloor \lambda_q \rfloor g^{(q)} = v + \sum_{q=1}^k (\lambda_q - \lfloor \lambda_q \rfloor) g^{(q)}.$$
From the first expression, $z' \in \mathbb{Z}^N$ because $z, g^{(q)} \in \mathbb{Z}^N$ and $\lfloor \lambda_q \rfloor \in \mathbb{Z}$. From the second expression, since $v \in \mathrm{conv}(V) \subseteq \mathcal{P}$, $g^{(q)} \in \mathrm{rec}(\mathcal{P})$, and $\lambda_q - \lfloor \lambda_q \rfloor \in [0, 1)$, we have $\widetilde{H} z' = \widetilde{H} v + \sum_{q=1}^k (\lambda_q - \lfloor \lambda_q \rfloor) \widetilde{H} g^{(q)} \le \widetilde{h}$, so $z' \in \mathcal{P}$ (in particular $z' \ge 0$). Finally, for every $t \in \{1, \dots, N\}$,
$$0 \le z'_t = v_t + \sum_{q=1}^k (\lambda_q - \lfloor \lambda_q \rfloor) g^{(q)}_t \le c N^{N/2} + N \cdot N^{(N-1)/2} = (c + \sqrt{N}) N^{N/2}. \qquad \blacksquare$$

---

### Lemma 5 (Simultaneous Integer Weight Bound via Full-Rank Vertex)

*Let $n \ge 1$, $r \ge 1$, $\varepsilon \in \{-1, +1\}^{2^n}$, and let $A' \in \mathbb{Z}^{2^n \times r}$ have full column rank $r$ and entries satisfying $|A'_{x, j}| \le B$ for all $x, j$ (where $B \ge 1$). If there exists $u' \in \mathbb{R}^r$ such that $\varepsilon_x (A' u')_x > 0$ for all $x \in \{0, 1\}^n$, then there exists an integer vector $w' \in \mathbb{Z}^r$ such that $\varepsilon_x (A' w')_x \ge 1$ for all $x \in \{0, 1\}^n$ and*
$$\max_{1 \le j \le r} |w'_j| \le r^{r/2} B^{r - 1}.$$

*(This slightly sharpens TR13-021 Proposition 14 by a factor of $B$, replacing $r^{r/2} B^r$ with $r^{r/2} B^{r-1}$, and explicitly establishes vertex existence via full column rank.)*

**Proof.**
Consider the polyhedron $Q := \{w \in \mathbb{R}^r : \varepsilon_x (A' w)_x \ge 1 \text{ for all } x \in \{0, 1\}^n\}$. Scaling $u'$ by $1 / \min_x \varepsilon_x (A' u')_x > 0$ shows $Q \neq \emptyset$. Moreover, $Q$ is pointed: if $w + \lambda z \in Q$ for all $\lambda \in \mathbb{R}$, then $\varepsilon_x (A' z)_x = 0$ for all $x$, i.e., $A' z = 0$, which forces $z = 0$ because $\mathrm{rank}(A') = r$. Hence $Q$ has a vertex $w^* \in Q$, determined as the unique solution of $r$ linearly independent active constraints:
$$A'_S w^* = \varepsilon_S$$
for some $r$-element subset $S \subseteq \{0, 1\}^n$ with $\det(A'_S) \neq 0$. By Cramer's rule, $w^*_j = \det(A'^{(j)}_S) / \det(A'_S)$, where $A'^{(j)}_S$ is obtained from $A'_S$ by replacing column $j$ with $\varepsilon_S \in \{-1, +1\}^r$. Define the integer vector
$$w'_j := \mathrm{sgn}(\det A'_S) \cdot \det(A'^{(j)}_S) = |\det(A'_S)| \cdot w^*_j \in \mathbb{Z} \qquad (1 \le j \le r).$$
Since $A'_S$ is an invertible integer matrix, $|\det(A'_S)| \ge 1$, so for every $x \in \{0, 1\}^n$,
$$\varepsilon_x (A' w')_x = |\det(A'_S)| \cdot \varepsilon_x (A' w^*)_x \ge |\det(A'_S)| \ge 1.$$
In $A'^{(j)}_S$, column $j$ has entries in $\{-1, +1\}$ (Euclidean norm $\sqrt{r}$), while each of the remaining $r - 1$ columns has entries bounded in magnitude by $B$ (Euclidean norm at most $\sqrt{r} B$). By Hadamard's inequality,
$$|w'_j| = |\det(A'^{(j)}_S)| \le \sqrt{r} \cdot (\sqrt{r} B)^{r - 1} = r^{r/2} B^{r - 1}. \qquad \blacksquare$$

---

## 5. Main Theorem and Corollaries

### Theorem 1 (Simultaneous Degree and Weight Upper Bounds for Arbitrary Length on $\{1, 2\}^n$)

*Let $n \ge 1$ and $s \ge 1$, and let $f : \{1, 2\}^n \to \{0, 1\}$ be computed by a real-coefficient PTF $P(y) = \sum_{j=1}^s w_j \prod_{i=1}^n y_i^{a_{ij}}$ ($w_j \in \mathbb{R}$, $a_{ij} \in \mathbb{Z}_{\ge 0}$) of length at most $s$.*
1. *If $f$ is constant, then $f$ is strictly computed by $P'(y) \equiv 2 f(1, \dots, 1) - 1 \in \{-1, +1\}$ of length $1 \le s$, degree $0$, and weight $1$.*
2. *If $f$ is non-constant, let $r := \mathrm{rank}(M) \in \{2, \dots, \min(s, 2^n)\}$ be the rank of $M_{x, j} = 2^{\sum_{i=1}^n a_{ij} x_i}$, and set $N := (r - 1)n$ and $c := \lceil \log_2(r!) \rceil$. Then there exists an integer-coefficient PTF $P'(y) = \sum_{j \in J^*} w'_j \prod_{i=1}^n y_i^{a'_{ij}} \in \mathbb{Z}[y_1, \dots, y_n]$ ($|J^*| \le r \le s$, $w'_j \neq 0$) strictly computing $f$ on $\{1, 2\}^n$ (i.e., $P'(y) \ge 1$ when $f(y) = 1$ and $P'(y) \le -1$ when $f(y) = 0$) such that:*
   - *(Length)* $P'$ has $r^* := |J^*| \in \{2, \dots, r\}$ distinct nonzero monomials ($r^* \le s$);
   - *(Degree)* every exponent satisfies $0 \le a'_{ij} \le (c + \sqrt{N}) N^{N/2}$, and hence
     $$\deg(P') \le d(n, r) := n (c + \sqrt{N}) N^{N/2} \le d(n, s),$$
     where $d(n, s) := n \bigl(\lceil \log_2(s!) \rceil + \sqrt{(s-1)n}\bigr)\bigl((s-1)n\bigr)^{(s-1)n/2}$;
   - *(Weight)* every integer coefficient satisfies
     $$|w'_j| \le (r^*)^{r^*/2} 2^{(r^* - 1)\deg(P')} \le r^{r/2} 2^{(r - 1) \deg(P')} \le s^{s/2} 2^{(s - 1) d(n, s)}.$$

**Proof.**
Part (1) is immediate (note that $s = 1$ always gives a constant $f$ since every monomial is strictly positive on $\{1, 2\}^n$).

For Part (2), apply **Lemma 1** to obtain $r \in \{2, \dots, \min(s, 2^n)\}$, normalized exponents $\tilde{a} \in \mathbb{Z}_{\ge 0}^{n \times r}$ with $\tilde{a}_{i, j_i} = 0$ for all $i \in \{1, \dots, n\}$, a full-column-rank matrix $A_{x, j} = 2^{\sum_{i=1}^n \tilde{a}_{ij} x_i}$, and $u \in \mathbb{R}^r$ with $\varepsilon_x (A u)_x > 0$ for all $x \in \{0, 1\}^n$.

Apply **Lemma 3** to $\tilde{a}$ to construct the pointed polyhedron $\mathcal{P} = \{z \in \mathbb{R}^N : H z \le h, \; z \ge 0\}$ with $N = (r - 1)n$, $c = \lceil \log_2(r!) \rceil \ge 1$, $H \in \{-1, 0, 1\}^{M \times N}$ ($M \ge 1$ since $r \le 2^n$), $\|h\|_\infty \le c$, and $z(\tilde{a}) \in \mathcal{P} \cap \mathbb{Z}^N$.

Apply **Lemma 4** to $\mathcal{P}$ to obtain an integer point $z' = z(a') \in \mathcal{P} \cap \mathbb{Z}^N$ with $0 \le a'_{ij} \le (c + \sqrt{N}) N^{N/2}$ for all $i \in \{1, \dots, n\}$ and $j \in \{1, \dots, r\}$ (recalling $a'_{i, j_i} = 0$). By Lemma 3(2), the matrix $A'_{x, j} := 2^{\sum_{i=1}^n a'_{ij} x_i}$ has full column rank $r$ and satisfies $\mathrm{sgn}(\det A'_S) = \mathrm{sgn}(\det A_S)$ for all $S \in \binom{\{0, 1\}^n}{r}$. In particular, all $r$ columns of $A'$ are distinct, so the $r$ monomials $\prod_{i=1}^n y_i^{a'_{ij}}$ ($1 \le j \le r$) are pairwise distinct, and every column degree satisfies $\sum_{i=1}^n a'_{ij} \le n (c + \sqrt{N}) N^{N/2} = d(n, r)$. Since $r \mapsto \lceil \log_2(r!) \rceil$ and $r \mapsto (r - 1)n$ are strictly increasing for $r \ge 2$ and $r \le s$, we have $d(n, r) \le d(n, s)$.

Apply **Lemma 2** to the full-rank matrices $A, A' \in \mathbb{R}^{2^n \times r}$ to obtain $u' \in \mathbb{R}^r$ with $\varepsilon_x (A' u')_x > 0$ for all $x \in \{0, 1\}^n$.

Finally, we recover simultaneous integer weights tightly coupled to $\deg(P')$ via **iterative zero-weight column pruning**: initialize $J := \{1, \dots, r\}$ and $v := u' \in \mathbb{R}^{|J|}$, maintaining the invariant that $A'_{:, J}$ has full column rank $|J|$ and $\varepsilon_x (A'_{:, J} v)_x > 0$ for all $x \in \{0, 1\}^n$. At each iteration, set $d_J := \max_{j \in J} \sum_{i=1}^n a'_{ij} \le d(n, r)$; every entry of $A'_{:, J}$ is a positive integer at most $B_J := 2^{d_J}$, so **Lemma 5** yields $w' \in \mathbb{Z}^{|J|}$ satisfying $\varepsilon_x (A'_{:, J} w')_x \ge 1$ for all $x \in \{0, 1\}^n$ and $\max_{j \in J} |w'_j| \le |J|^{|J|/2} 2^{(|J|-1) d_J}$. Let $J_{\mathrm{nz}} := \{j \in J : w'_j \neq 0\}$. Since $\varepsilon_x (A'_{:, J} w')_x \ge 1$ and $f$ is non-constant (every single monomial has constant sign on $\{1, 2\}^n$), we necessarily have $2 \le |J_{\mathrm{nz}}| \le |J|$. If $J_{\mathrm{nz}} \subsetneq J$, then $A'_{:, J_{\mathrm{nz}}}$ retains full column rank $|J_{\mathrm{nz}}| < |J|$ (as a subset of linearly independent columns) and $w'|_{J_{\mathrm{nz}}}$ strictly separates $\varepsilon$ on $A'_{:, J_{\mathrm{nz}}}$; replace $J \leftarrow J_{\mathrm{nz}}$ and $v \leftarrow w'|_{J_{\mathrm{nz}}}$ and repeat. Because $|J|$ strictly decreases whenever a zero weight occurs, the loop terminates in at most $r - 1$ steps at a subset $J^* \subseteq \{1, \dots, r\}$ of size $r^* := |J^*| \in \{2, \dots, r\}$ with all weights $w'_j \neq 0$ ($j \in J^*$). For $P'(y) := \sum_{j \in J^*} w'_j \prod_{i=1}^n y_i^{a'_{ij}}$, every term in $J^*$ is nonzero, so $\deg(P') = d_{J^*} \le d(n, r) \le d(n, s)$, and Lemma 5 on $A'_{:, J^*}$ yields
$$|w'_j| \le (r^*)^{r^*/2} 2^{(r^* - 1) \deg(P')} \le r^{r/2} 2^{(r - 1) \deg(P')} \le s^{s/2} 2^{(s - 1) d(n, s)}$$
for every $j \in J^*$, while $P'$ strictly computes $f$ on $\{1, 2\}^n$ with $r^* \le r \le s$ distinct nonzero monomials. $\blacksquare$

---

### Remark (Exact Length $s$ via Padding)

If one requires *exact* length $s$ (exactly $s$ distinct monomials with nonzero integer coefficients) rather than length at most $s$, let $r_{\mathrm{nz}} \in \{1, \dots, s\}$ be the number of nonzero terms of $P'$ from Theorem 1 (covering both constant and non-constant $f$). If $r_{\mathrm{nz}} = s$, set $P'' := P'$. If $r_{\mathrm{nz}} < s$, among the $s$ univariate monomials $\{1, y_1, y_1^2, \dots, y_1^{s-1}\}$, at least $s - r_{\mathrm{nz}}$ do not occur in $P'$; choose a subset $T \subseteq \{0, 1, \dots, s - 1\}$ of size $|T| = s - r_{\mathrm{nz}}$ indexing missing monomials, and set
$$P''(y) := 2^s P'(y) + \sum_{t \in T} y_1^t.$$
Since $P'(y) \in \mathbb{Z} \setminus \{0\}$ and $0 \le \sum_{t \in T} y_1^t \le \sum_{t=0}^{s-1} 2^t = 2^s - 1 < 2^s$ for all $y \in \{1, 2\}^n$, we have $\mathrm{sgn}(P''(y)) = \mathrm{sgn}(P'(y))$ everywhere on $\{1, 2\}^n$. Thus $P''$ has **exact** length $s$, degree at most $\max(\deg(P'), s - 1)$, and weight at most $2^s \max_j |w'_j|$.

---

### Corollary 1 (Constant Length $s \ge 1$, Generalizing and Sharpening TR13-021 Proposition 16)

*For $s = 1$, every function $f \in \mathsf{PTF}_{1,2}(1, \infty)$ is constant and computed with length $1$, degree $0$, and weight $1$. For every fixed constant $s \ge 2$, every function $f \in \mathsf{PTF}_{1,2}(s, \infty)$ is computed by a strict integer PTF of length at most $s$, degree at most $d(n, s) = ((s-1)n)^{\frac{s-1}{2} n + O(1)} = n^{O(n)}$, and integer weight at most $2^{n^{O(n)}}$. In particular:*
- *At $s = 2$, $d(n, 2) = n (1 + \sqrt{n}) n^{n/2} = n^{\frac{1}{2}n + O(1)}$, matching Muroga's $n^{O(n)}$ bound.*
- *At $s = 3$, $d(n, 3) = n (3 + \sqrt{2n}) (2n)^n$, strictly smaller for all $n \ge 1$ than the TR13-021 Proposition 16 bound $(3n + 6)(3n + 5)^{(3n+5)/2} 2^{3n+5}$.*
- *For all $s \ge 4$, this settles TR13-021 §4 without the $2^{O(s^2)}$ length blowup of Proposition 4.*

**Proof.**
Immediate from Theorem 1 since for $s = 1$ every function is constant (Part (1)), and for constant $s \ge 2$, $\lceil \log_2(s!) \rceil$ is constant, so $d(n, s) = n (\lceil \log_2(s!) \rceil + \sqrt{(s-1)n})((s-1)n)^{(s-1)n/2} = ((s-1)n)^{\frac{s-1}{2}n + O(1)} = n^{O(n)}$ and $s^{s/2} 2^{(s-1)d(n,s)} = 2^{n^{O(n)}}$. For $s = 3$ and any $n \ge 1$, $2n < 3n + 5$, $n < (3n+5)/2$, and $n(3+\sqrt{2n}) < 5n^{3/2} < (3n+6) 2^{3n+5}$ (at $n=1$: $3+\sqrt{2} < 5 < 9 \cdot 2^8$; for $n \ge 2$, $5n^{3/2} < 3n \cdot 2^{3n}$), so $d(n, 3) < (3n+6)(3n+5)^{(3n+5)/2} 2^{3n+5}$. $\blacksquare$

---

### Corollary 2 (Polynomial Length and Universal Explicit Degree Bounds)

1. *For every length function $s = s(n) \ge 2$,*
   $$\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}\!\left(s, \, d(n, s)\right) \subseteq \mathsf{PTF}_{1,2}\!\left(s, \, 2^{\frac{s-1}{2} n \log_2((s-1)n) + O(\log(sn))}\right).$$
2. *For every $k \ge 1$, $\mathsf{PTF}_{1,2}(n^k, \infty) = \mathsf{PTF}_{1,2}\!\left(n^k, \, 2^{O(n^{k+1} \log n)}\right)$. Consequently,*
   $$\mathsf{PTF}_{1,2}\!\left(\mathrm{poly}(n), \, 2^{\mathrm{poly}(n)}\right) = \mathsf{PTF}_{1,2}(\infty),$$
   *and for any explicit super-polynomial-exponent function $d(n) = 2^{n^{\omega(1)}}$ (for instance, $d(n) = 2^{n^{\log_2 n}}$), every family $f = (f_n) \in \mathsf{PTF}_{1,2}(\infty)$ satisfies $f_n \in \mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n))$ for all sufficiently large $n$.*
3. *(Universal bound for all $n \ge 1$ and all $s \ge 1$) Define $D_{\mathrm{univ}}(1) := 1$ and $D_{\mathrm{univ}}(n) := 2^{n^2 2^n}$ for $n \ge 2$. Then for **every** $n \ge 1$ and **every** $s \ge 1$,*
   $$\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}\!\left(s, \, D_{\mathrm{univ}}(n)\right).$$

**Proof.**
Part (1): For $s \ge 2$ and $n \ge 1$, $s! \le s^s$ implies $\lceil \log_2(s!) \rceil \le s \log_2 s + 1$, so $\log_2\!\left(n (\lceil \log_2(s!) \rceil + \sqrt{(s-1)n})\right) = O(\log(sn))$ uniformly in $s$ and $n$, giving $\log_2 d(n, s) = \frac{s-1}{2} n \log_2((s-1)n) + O(\log(sn))$.

Part (2) follows directly from Part (1) by substituting $s = n^k$: $\frac{n^k - 1}{2} n \log_2((n^k - 1)n) + O(\log n^{k+1}) = O(n^{k+1} \log n)$, which is dominated by $n^{\log_2 n}$ (or any $n^{\omega(1)}$) for all sufficiently large $n$.

Part (3): For $n = 1$, every Boolean function on $\{1, 2\}$ is strictly computed by one of $\pm 1$, $2 y_1 - 3$, or $3 - 2 y_1$, each of length $\le 2$ (length $1$ if constant) and degree $\le 1 = D_{\mathrm{univ}}(1)$. Now fix $n \ge 2$ and $s \ge 1$.
- If $s \ge 2^n$, then every Boolean function $f : \{1, 2\}^n \to \{0, 1\}$ is strictly computed by the multilinear polynomial
  $$P_{\mathrm{mult}}(y) := 2 \sum_{a \in \{0, 1\}^n} f(2^{a_1}, \dots, 2^{a_n}) \prod_{i : a_i = 1} (y_i - 1) \prod_{i : a_i = 0} (2 - y_i) - 1,$$
  which evaluates to $2 f(y) - 1 \in \{-1, +1\}$ on $\{1, 2\}^n$, has length at most $2^n \le s$, and has degree at most $n < 2^{n^2 2^n} = D_{\mathrm{univ}}(n)$.
- If $s = 1$, $f$ is constant and degree $0 < D_{\mathrm{univ}}(n)$ suffices.
- If $2 \le s \le 2^n - 1$, then Theorem 1 gives degree at most $d(n, r) \le d(n, 2^n - 1)$. Set $r_0 := 2^n - 1$ and $N_0 := (r_0 - 1)n = (2^n - 2)n < n 2^n$. Since $r_0 < 2^n$, we have $\log_2 r_0 < n$, so $c_0 := \lceil \log_2(r_0!) \rceil \le \lceil r_0 \log_2 r_0 \rceil \le n(2^n - 1) < n 2^n$, and $\sqrt{N_0} < n 2^n$ (as $n 2^n \ge 8$). Hence $n(c_0 + \sqrt{N_0}) < 2 n^2 2^n$, and
  $$\log_2 d(n, r_0) < \log_2(2 n^2 2^n) + \frac{(2^n - 2)n}{2} \log_2(n 2^n) = \bigl(n + 1 + 2\log_2 n - n(n + \log_2 n)\bigr) + \frac{1}{2} n (n + \log_2 n) 2^n.$$
  For all $n \ge 2$, we have $n^2 \ge n + 2 > n + 1$ and $n \log_2 n \ge 2 \log_2 n$, so the parenthesized term is strictly negative; furthermore $\log_2 n < n$ gives $\frac{1}{2}(n + \log_2 n) < n$. Therefore $\log_2 d(n, r_0) < n^2 2^n$, i.e., $d(n, r_0) < 2^{n^2 2^n} = D_{\mathrm{univ}}(n)$. $\blacksquare$

---

### Corollary 3 (Extension to Integer-Ratio Same-Sign Domains $\{a, m a\}^n$)

*Let $n \ge 1$, $a \in \mathbb{R} \setminus \{0\}$, and let $m \ge 2$ be an integer. Every Boolean function $f : \{a, m a\}^n \to \{0, 1\}$ computed by a real-coefficient PTF of length at most $s \ge 2$ is strictly computed over $\{a, m a\}^n$ by a real-coefficient (and hence, by density of $\mathbb{Q}$ in $\mathbb{R}$, integer-coefficient) PTF $P'$ of length at most $s$ and degree at most*
$$d_m(n, s) := n \left(\lceil \log_m(s!) \rceil + \sqrt{(s - 1)n}\right) \bigl((s - 1)n\bigr)^{(s - 1)n/2} \le d(n, s).$$
*Moreover, if $a \in \mathbb{Z} \setminus \{0\}$, then $P' \in \mathbb{Z}[y_1, \dots, y_n]$ simultaneously has integer weight at most $s^{s/2} |m a|^{(s - 1) \deg(P')}$.*

**Proof.**
If $f$ is constant, then $P'(y) \equiv 2 f(a, \dots, a) - 1 \in \{-1, +1\}$ strictly computes $f$ with length $1 \le s$, degree $0 \le d_m(n, s)$, and integer weight $1 \le s^{s/2} |m a|^0$.

Assume now that $f$ is non-constant (so $F_0 := \{y \in \{a, m a\}^n : f(y) = 0\} \neq \emptyset$). Write $y_i = a \cdot m^{x_i}$ for $x_i \in \{0, 1\}$. Each monomial satisfies $\prod_{i=1}^n y_i^{a_{ij}} = a^{\sum_{i=1}^n a_{ij}} m^{\sum_{i=1}^n a_{ij} x_i}$, which has constant nonzero sign $\sigma_j := \mathrm{sgn}(a^{\sum_i a_{ij}}) \in \{-1, +1\}$ on $\{a, m a\}^n$. Replacing $w_1$ by $w_1 + \sigma_1 \delta$ for sufficiently small $\delta > 0$ enforces strict separation, and absorbing the nonzero scalars $a^{\sum_i a_{ij}}$ into the weights reduces $P(y)$ to $\sum_{j=1}^s \tilde{w}_j m^{\sum_{i=1}^n a_{ij} x_i}$. Replacing base $2$ by base $m \ge 2$ in Lemmas 1 and 3 with $c_m := \lceil \log_m(r!) \rceil \ge 1$ ($2 \le r \le \min(s, 2^n)$) works verbatim: every block sum $C_q = \sum_{t \in B_q} \mathrm{sgn}(\pi_t) m^{L_{S,\pi_t}(\tilde{a}) - \beta_q}$ is an integer, so $|C_{q^*}| \ge 1$ when $C_{q^*} \neq 0$, while $(r! - 1) m^{\beta'_{q^*} - c_m} < m^{\beta'_{q^*}}$ because $m^{c_m} \ge r! > r! - 1$. Lemmas 2 and 4 then give exponents $a'_{ij}$ with every column degree $\le d_m(n, r) \le d_m(n, s)$ and real weights $u' \in \mathbb{R}^r$ strictly computing $f$ in the $m$-exponential basis, hence real weights $u'_j a^{-\sum_i a'_{ij}}$ in the monomial basis $\{y^{a'_j}\}$. By strictness on the finite domain $\{a, m a\}^n$, sufficiently close rational approximations cleared of denominators yield an integer PTF of the same monomials. When $a \in \mathbb{Z} \setminus \{0\}$, apply the identical **iterative zero-weight column pruning** of Theorem 1 to the integer monomial evaluation matrix $\widetilde{A}'_{y, j} := \prod_{i=1}^n y_i^{a'_{ij}}$ (which has full column rank $r$, being a nonzero column-scaling of $A'$): starting from $J = \{1, \dots, r\}$ and $v_j = u'_j a^{-\sum_i a'_{ij}}$, repeatedly apply Lemma 5 to $\widetilde{A}'_{:, J}$ with entry bound $B_J := |m a|^{d_J}$ ($d_J := \max_{j \in J} \sum_i a'_{ij}$) and restrict $J \leftarrow \{j \in J : w'_j \neq 0\}$ until all weights are nonzero (terminating in $\le r - 1$ steps at $J^*$ of size $r^* \in \{2, \dots, r\}$). At termination, every remaining monomial has nonzero coefficient, so $\deg(P') = d_{J^*} \le d_m(n, r) \le d_m(n, s)$, every entry of $\widetilde{A}'_{:, J^*}$ satisfies $|\widetilde{A}'_{y, j}| \le |m a|^{\deg(P')}$, and Lemma 5 gives integer weights bounded by $(r^*)^{r^*/2} |m a|^{(r^* - 1)\deg(P')} \le r^{r/2} |m a|^{(r - 1)\deg(P')} \le s^{s/2} |m a|^{(s - 1)\deg(P')}$. $\blacksquare$

---

## 6. Mechanical Verification Summary

The accompanying pure-stdlib exact-arithmetic script `verify.py` (using zero floating-point operations, zero `ast.Div`, and zero negative `ast.Pow`, running under `.venv/bin/python -W error -u`) independently verifies every component of the proof:

1. **Lemma 1 (Strictness & normalization):** Verifies exact perturbation $\delta = \mu / (2U)$ on a non-constant, non-strict length-4 PTF for $\mathsf{PARITY}_3$ with exact zeros on $f^{-1}(1)$ and no constant term, plus row-normalization.
2. **Lemma 2 (Chirotope sign-separation & Laplace identity):** Verifies the cofactor identity $\sum_{i=0}^r (-1)^i \det(B_{\setminus i}) B_i = 0$ and circuit transfer across degenerate and generic matrices.
3. **Lemma 3 & Theorem 1 (End-to-end minor-block reduction, iterative support pruning & weight recovery):** On **8 adversarial multi-scale instances** (including $n=3, s=4$ with relative exponent gaps up to $10^9$ compressed to degree $1263$; $n=3, s=4$ with $2^{-400}$ coupled fractional cancellation compressed to degree $146$ and exact 194-bit Cramer vertex weight $\approx 1.88 \times 10^{58}$ within Theorem 1's $4^2 \cdot 2^{3 \cdot 146}$ bound; inflated non-strict $\mathsf{PARITY}_3$ with $61/70$ zero minors; rank-deficient $s=4 \to r=3$ plus exact-length-$4$ padding; $n=3, s=5$ compressed from degree $1.1 \times 10^8$ to $3641$; $n=4, s=4$ compressed from degree $10^9$ to $4190$ checking all $1{,}820$ minors; integer-ratio domain $\{1, 3\}^3$ with $c_3 = 3$; and negative same-sign domain $\{-1, -2\}^3$), builds the exact minor-block system directly from the original huge-degree exponents, verifies all matrix entries lie in $\{-1, 0, 1\}$ and all RHS entries lie in $[-c, c]$, verifies every constraint for both original and reduced exponents, confirms exact equality of all $\binom{2^n}{r}$ minor signs (cross-checked directly by Bareiss determinants on actual integer entries $m^{E'_{x, j}}$ for $n = 3$), computes exact integer Cramer vertex weights from Lemma 5 via iterative support pruning, confirms exact Boolean agreement on all $2^n$ inputs, and checks both degree and weight bounds in exact squared integer form over the nonzero support. Additionally includes a dedicated regression test (`verify_zero_weight_support_pruning`) on the $n = 2, s = r = 3$ instance $P(y) = -3 + 2 y_1 + 2^{-1000} y_2^{100}$ verifying that single-pass Lemma 5 produces $w' = (-45, 30, 0)$ (violating the $\deg(P') = 1$ bound $45 > 4\sqrt{27}$), while one support-pruning pass onto $J^* = \{0, 1\}$ produces $w^* = (-3, 2)$ satisfying the tight bound $|w^*_j| = 3 \le 2 \cdot 2^1 = 4$.
4. **Lemma 4 (Pointed-polyhedron integer reduction):** Directly tests vertex Cramer/Hadamard bounds, extreme-ray cofactor annihilators $E g = 0$, and fractional-part reduction $z' = z - \sum \lfloor \lambda_q \rfloor g^{(q)}$ on polyhedra in dimensions $N = 1, \dots, 5$ (including a genuine fractional-vertex / fractional-$\lambda$ case).
5. **Corollary 1, 2, 3 algebraic inequalities:** Verifies $N^2 (N-1)^{N-1} \le N^{N+1}$, the sharpening over TR13-021 Proposition 16 at $s = 3$ for $n = 1, \dots, 30$, the universal bound $d(n, 2^n - 1) < 2^{n^2 2^n}$ for $n = 2, \dots, 8$, and the multilinear interpolation construction for $n = 1, 2, 3, 4$.

---

## References

- K. A. Hansen and V. V. Podolskii, *Polynomial threshold functions and Boolean threshold circuits*, ECCC TR13-021 (2013); MFCS 2013; *Information and Computation* 240 (2015), pp. 56–73.
- J. von zur Gathen and M. Sieveking, *A bound on solutions of linear integer equalities and inequalities*, Proc. Amer. Math. Soc. 72 (1978), pp. 155–158.
- S. Muroga, *Threshold Logic and Its Applications*, Wiley-Interscience, 1971.
- A. Schrijver, *Theory of Linear and Integer Programming*, Wiley, 1986.
