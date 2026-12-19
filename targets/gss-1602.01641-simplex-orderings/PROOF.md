# Complete Resolution of Conjectures 1 and 2 of Gioan–Sol–Subsol (`arXiv:1602.01641v1`)

We unconditionally settle both conjectures in Section 3 of E. Gioan, K. Sol, and G. Subsol, *Orientations of Simplices Determined by Orderings on the Coordinates of their Vertices* (`arXiv:1602.01641v1`, 4 Feb 2016; preliminary version *CCCG 2011*, pp. 187–192):

- **Theorem 1 (Conjecture 1, §3.2 L898–901 — TRUE for all $n \ge 2$):** A linear ordering configuration $\mathcal{C}$ on $(\mathcal{E}, \mathcal{B})$ is fixed if and only if $\mathcal{C}$ is formally fixed.
- **Theorem 2 (Conjecture 2, §3.3 L1020–1023 — FALSE at $n = 5$, dimension $4$):** There exists an explicit $5$-point linear ordering configuration $\mathcal{C}^*$ in $\mathbb{R}^4$ that is strictly fixed ($\sigma_{\mathcal{C}^*}(\det M) = -$) yet is **not** formally fixed by expansion with respect to any ordered pair $(e_i, e_j)$, $i \neq j$. (A second example $\mathcal{C}^+$ with $\sigma = +$ is also included.)

---

## 1. Setup and Notation (matching `1602.01641v1` §2.1, §3.2, §3.3)

Fix an integer $n \ge 2$, an ordered set of $n$ point labels $\mathcal{E} = \{e_1, \dots, e_n\}$, and an ordered basis $\mathcal{B} = \{b_1, \dots, b_{n-1}\}$ of $\mathbb{R}^{n-1}$. The formal $n \times n$ matrix is
$$M_{\mathcal{E}, \mathcal{B}} = \begin{pmatrix}
1 & 1 & \cdots & 1 \\
x_{e_1, b_1} & x_{e_2, b_1} & \cdots & x_{e_n, b_1} \\
\vdots & \vdots & & \vdots \\
x_{e_1, b_{n-1}} & x_{e_2, b_{n-1}} & \cdots & x_{e_n, b_{n-1}}
\end{pmatrix}.$$

A **linear ordering configuration** $\mathcal{C}$ on $(\mathcal{E}, \mathcal{B})$ specifies a strict total order $<_{b_k}$ on $\mathcal{E}$ for each $k \in \{1, \dots, n-1\}$. Write the $k$-th ordering in increasing order as
$$e_{k, 0} <_{b_k} e_{k, 1} <_{b_k} \dots <_{b_k} e_{k, n-1}.$$

A point configuration $\mathcal{P} \subset \mathbb{R}^{n-1}$ labeled by $\mathcal{E}$ **satisfies** $\mathcal{C}$ iff $x_{e_{k, r}, b_k}(\mathcal{P}) < x_{e_{k, r+1}, b_k}(\mathcal{P})$ for all $k \in \{1, \dots, n-1\}$ and $r \in \{0, \dots, n-2\}$. The configuration $\mathcal{C}$ is **fixed** with sign $\sigma \in \{+1, -1\}$ if $\sigma \cdot \det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P})) > 0$ for every $\mathcal{P}$ satisfying $\mathcal{C}$; otherwise it is **non-fixed** ($\sigma_{\mathcal{C}}(\det M) = \pm$).

By §3.2 (L753–817):
- For $e \neq f \in \mathcal{E}$ and $b \in \mathcal{B}$, $\sigma_{\mathcal{C}}(x_{e,b} - x_{f,b})$ is $+$ if $f <_b e$, and $-$ if $e <_b f$.
- A *formal expression* of $\det(M_{\mathcal{E}, \mathcal{B}})$ is a sum of multivariate monomials in the differences $x_{e,b} - x_{f,b}$ equal as a polynomial to $\det(M_{\mathcal{E}, \mathcal{B}})$. Its *formal sign* w.r.t. $\mathcal{C}$ is evaluated in $\{+, -, ?\}$ by replacing each difference with $\sigma_{\mathcal{C}}(x_{e,b} - x_{f,b})$ and applying $(+)(+) = (-)(-) = +$, $(+)(-) = (-)(+) = -$, $(+)+(+) = (+)-(-) = +$, $(-)+(-) = (-)-(+) = -$, $(+)+(-) = (-)+(+) = ?$, and anything involving $?$ is $?$.
- $\mathcal{C}$ is **formally fixed** if $\det(M_{\mathcal{E}, \mathcal{B}})$ admits such a formal expression with formal sign in $\{+, -\}$.

By §3.3 (L944–1018):
- For $e_i, e_j \in \mathcal{E}$ ($i \neq j$), expanding $\det(M_{\mathcal{E}, \mathcal{B}})$ along column $i$ after subtracting column $j$ from column $i$ produces
  $$\sum_{k=1}^{n-1} (-1)^{i+k+1} \cdot \sigma_{\mathcal{C}}(x_{e_i, b_k} - x_{e_j, b_k}) \cdot \sigma_{\mathcal{C}_{i,k}}\!\bigl(\det(M_{\mathcal{E}\setminus\{e_i\}, \mathcal{B}\setminus\{b_k\}})\bigr),$$
  where $\mathcal{C}_{i,k}$ is the induced configuration obtained by restricting every ordering $<_{b_m}$ ($m \neq k$) to $\mathcal{E} \setminus \{e_i\}$, and $(+)\cdot\pm = (-)\cdot\pm = ?$.
- $\mathcal{C}$ is **formally fixed by expansion** if some pair $(e_i, e_j)$ ($i \neq j$) yields formal sign in $\{+, -\}$. In particular, as noted at L1017–1018, this **requires** the existence of some $i \in \{1, \dots, n\}$ such that **all** $n-1$ induced configurations $\mathcal{C}_{i, 1}, \dots, \mathcal{C}_{i, n-1}$ are fixed.

---

## 2. Exact Consecutive-Gap Characterization and Proof of Conjecture 1

For each $k \in \{1, \dots, n-1\}$ and $r \in \{0, \dots, n-2\}$, define the consecutive-gap linear form
$$g_{k, r} := x_{e_{k, r+1}, b_k} - x_{e_{k, r}, b_k}.$$
For any $k$ and any $s \in \{0, \dots, n-1\}$, telescoping gives the exact polynomial identity
$$x_{e_{k, s}, b_k} - x_{e_{k, 0}, b_k} = \sum_{r=0}^{s-1} g_{k, r}$$
(empty sum equals $0$ when $s = 0$). Let $\mathrm{pos}_k(e) \in \{0, \dots, n-1\}$ denote the index of $e$ in $<_{b_k}$, so that $e = e_{k, \mathrm{pos}_k(e)}$.

### Lemma 1 (Exact Consecutive-Gap Expansion)
For every $n \ge 2$ and every linear ordering configuration $\mathcal{C}$ on $(\mathcal{E}, \mathcal{B})$, we have the exact polynomial identity
$$\det(M_{\mathcal{E}, \mathcal{B}}) = \sum_{\mathbf{r} \in \{0, \dots, n-2\}^{n-1}} c(\mathbf{r}) \prod_{k=1}^{n-1} g_{k, r_k}, \tag{1}$$
where $\mathbf{r} = (r_1, \dots, r_{n-1})$, $c(\mathbf{r}) := \det(B(\mathbf{r})) \in \mathbb{Z}$, and $B(\mathbf{r})$ is the $n \times n$ $\{0,1\}$-matrix whose first row is $(1, 1, \dots, 1)$ and whose $(k+1)$-st row ($1 \le k \le n-1$) has entry $1$ in column $e \in \mathcal{E}$ if $\mathrm{pos}_k(e) > r_k$ (equivalently, $e_{k, r_k} <_{b_k} e$), and $0$ otherwise.

**Proof.** For each $k \in \{1, \dots, n-1\}$, subtract $x_{e_{k, 0}, b_k}$ times row $1$ (the all-$1$s row) from row $k+1$ of $M_{\mathcal{E}, \mathcal{B}}$. This leaves $\det(M_{\mathcal{E}, \mathcal{B}})$ unchanged as a polynomial and replaces the $(k+1, e)$-entry with
$$x_{e, b_k} - x_{e_{k, 0}, b_k} = \sum_{r=0}^{n-2} \mathbf{1}_{\{\mathrm{pos}_k(e) > r\}} \, g_{k, r}.$$
In other words, row $k+1$ equals $\sum_{r=0}^{n-2} g_{k, r} \, \mathbf{u}_{k, r}$, where $\mathbf{u}_{k, r} \in \{0, 1\}^n$ has entry $1$ at column $e$ iff $\mathrm{pos}_k(e) > r$. Expanding the determinant by multilinearity in rows $2, \dots, n$ yields (1) immediately, with $c(\mathbf{r}) = \det\bigl(\mathbf{1}, \mathbf{u}_{1, r_1}, \dots, \mathbf{u}_{n-1, r_{n-1}}\bigr) = \det(B(\mathbf{r})) \in \mathbb{Z}$. $\square$

### Theorem 1 (Resolution of Conjecture 1 — TRUE for all $n \ge 2$)
Let $n \ge 2$ and let $\mathcal{C}$ be a linear ordering configuration on $(\mathcal{E}, \mathcal{B})$. For $\sigma \in \{+1, -1\}$, the following are equivalent:
1. $\mathcal{C}$ is fixed with sign $\sigma$.
2. Not all coefficients $c(\mathbf{r})$ ($\mathbf{r} \in \{0, \dots, n-2\}^{n-1}$) are zero, and $\sigma \cdot c(\mathbf{r}) \ge 0$ for every $\mathbf{r} \in \{0, \dots, n-2\}^{n-1}$.
3. $\mathcal{C}$ admits a formal expression (in the exact sense of §3.2, L774–817) with formal sign $\sigma$.

In particular, $\mathcal{C}$ is fixed if and only if $\mathcal{C}$ is formally fixed.

**Proof.**
**(1) $\Rightarrow$ (2).** Assume $\mathcal{C}$ is fixed with sign $\sigma \in \{+1, -1\}$. Note that the map sending any $(n-1)^2$-tuple of strictly positive real numbers $(g_{k, r}) \in (\mathbb{R}_{>0})^{(n-1)^2}$ to the point set $\mathcal{P}$ defined by
$$x_{e_{k, s}, b_k}(\mathcal{P}) := \sum_{r=0}^{s-1} g_{k, r} \qquad (1 \le k \le n-1,\ 0 \le s \le n-1)$$
always yields a realization $\mathcal{P}$ strictly satisfying $\mathcal{C}$ (since $x_{e_{k, r+1}, b_k}(\mathcal{P}) - x_{e_{k, r}, b_k}(\mathcal{P}) = g_{k, r} > 0$). By Lemma 1, $\det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P}))$ equals the RHS of (1) evaluated at $(g_{k, r})$.

First, not all $c(\mathbf{r})$ can be $0$; otherwise $\det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P})) = 0$, contradicting (1).

Second, suppose for contradiction that some $\mathbf{r}^* = (r_1^*, \dots, r_{n-1}^*)$ satisfies $\sigma \cdot c(\mathbf{r}^*) < 0$. Since $c(\mathbf{r}^*) \in \mathbb{Z}$, we have $|c(\mathbf{r}^*)| \ge 1$. Define
$$K := \sum_{\mathbf{r} \neq \mathbf{r}^*} |c(\mathbf{r})| \in \mathbb{Z}_{\ge 0}, \qquad \varepsilon := \frac{1}{K + 1} \in (0, 1],$$
and set
$$g_{k, r} := \begin{cases} 1 & \text{if } r = r_k^*, \\ \varepsilon & \text{if } r \neq r_k^* \end{cases} \qquad (1 \le k \le n-1,\ 0 \le r \le n-2).$$
Every $g_{k, r} > 0$, so the corresponding $\mathcal{P}$ strictly satisfies $\mathcal{C}$. For $\mathbf{r} = \mathbf{r}^*$ the product $\prod_{k=1}^{n-1} g_{k, r_k}$ equals $1$; for every $\mathbf{r} \neq \mathbf{r}^*$, at least one index $k$ satisfies $r_k \neq r_k^*$, so $0 < \prod_{k=1}^{n-1} g_{k, r_k} = \varepsilon^{|\{k : r_k \neq r_k^*\}|} \le \varepsilon$ (as $0 < \varepsilon \le 1$). Therefore, by (1) and the triangle inequality,
$$\bigl|\det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P})) - c(\mathbf{r}^*)\bigr| \le \sum_{\mathbf{r} \neq \mathbf{r}^*} |c(\mathbf{r})| \cdot \varepsilon = \frac{K}{K + 1} < 1 \le |c(\mathbf{r}^*)|.$$
Hence $\det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P}))$ has the same strict sign as $c(\mathbf{r}^*)$, i.e., $\sigma \cdot \det(M_{\mathcal{E}, \mathcal{B}}(\mathcal{P})) < 0$, contradicting (1). Thus $\sigma \cdot c(\mathbf{r}) \ge 0$ for all $\mathbf{r}$.

**(2) $\Rightarrow$ (3).** Assume (2). Let $\mathcal{R}^+ := \{\mathbf{r} \in \{0, \dots, n-2\}^{n-1} : c(\mathbf{r}) \neq 0\} \neq \emptyset$. For each $\mathbf{r} \in \mathcal{R}^+$, define the single multivariate monomial in coordinate differences:
- if $\sigma = +1$:
  $$T_{\mathbf{r}} := \prod_{k=1}^{n-1} (x_{e_{k, r_k+1}, b_k} - x_{e_{k, r_k}, b_k});$$
- if $\sigma = -1$:
  $$T_{\mathbf{r}} := (x_{e_{1, r_1}, b_1} - x_{e_{1, r_1+1}, b_1}) \prod_{k=2}^{n-1} (x_{e_{k, r_k+1}, b_k} - x_{e_{k, r_k}, b_k})$$
  (where the empty product equals $1$ when $n = 2$).

Since $e_{k, r_k} <_{b_k} e_{k, r_k+1}$ for every $k$, we have $\sigma_{\mathcal{C}}(x_{e_{k, r_k+1}, b_k} - x_{e_{k, r_k}, b_k}) = +$ and $\sigma_{\mathcal{C}}(x_{e_{1, r_1}, b_1} - x_{e_{1, r_1+1}, b_1}) = -$. By the multiplication rule, every monomial $T_{\mathbf{r}}$ has formal sign $\sigma$ and satisfies $T_{\mathbf{r}} = \sigma \prod_{k=1}^{n-1} g_{k, r_k}$ as a polynomial. Since $c(\mathbf{r}) = \sigma |c(\mathbf{r})|$ with $|c(\mathbf{r})| \in \mathbb{Z}_{\ge 1}$, repeating each $T_{\mathbf{r}}$ exactly $|c(\mathbf{r})|$ times gives the exact polynomial identity
$$\det(M_{\mathcal{E}, \mathcal{B}}) = \sum_{\mathbf{r} \in \mathcal{R}^+} \sum_{j=1}^{|c(\mathbf{r})|} T_{\mathbf{r}},$$
which is a nonempty sum of monomials in the differences $x_{e,b} - x_{f,b}$ all having the same formal sign $\sigma \in \{+, -\}$. By the addition rules $(+)+(+) = +$ and $(-)+(-) = -$, this formal expression has formal sign $\sigma \neq ?$. Hence $\mathcal{C}$ is formally fixed with sign $\sigma$.

**(3) $\Rightarrow$ (1).** Immediate from Observation `obs:alg-fixed` (L876–879): replacing each difference in the expression by its real value yields a nonempty sum of nonzero real numbers all of sign $\sigma$. $\square$

*Remark (consequence for `1602.01641v1` §3.2).* Note that Theorem 1 also provides an exact, non-inductive decision procedure in all dimensions $n \ge 2$ (compute the $(n-1)^{n-1}$ integer determinants $\det(B(\mathbf{r}))$ and check whether all nonzero ones share the same sign). Notice also that repeating monomials with $|c(\mathbf{r})| > 1$ as $|c(\mathbf{r})|$ summands avoids any integer coefficients other than $+1$ and is directly covered by L774 (*"a sum of multivariate monomials where each variable is replaced by some $x_{e,b} - x_{f,b}$"*).

*(Note: in the case $n = 2$, $M = \bigl(\begin{smallmatrix} 1 & 1 \\ x_{e_1, b_1} & x_{e_2, b_1} \end{smallmatrix}\bigr)$, $\mathbf{r} = (0)$, $c((0)) = \pm 1$, and $T_{(0)} = x_{e_{1,1}, b_1} - x_{e_{1,0}, b_1}$ if $\sigma = +1$ or $x_{e_{1,0}, b_1} - x_{e_{1,1}, b_1}$ if $\sigma = -1$, matching $\det(M)$ verbatim.)*

---

## 3. Explicit 5-Point Counterexample to Conjecture 2

### Theorem 2 (Resolution of Conjecture 2 — FALSE at $n = 5$, dimension $4$)
Let $\mathcal{E} = \{e_1, e_2, e_3, e_4, e_5\}$, $\mathcal{B} = \{b_1, b_2, b_3, b_4\}$, and define the linear ordering configuration $\mathcal{C}^*$ by:
$$\begin{aligned}
b_1 &: & e_1 &< e_2 < e_3 < e_4 < e_5, \\
b_2 &: & e_4 &< e_1 < e_2 < e_5 < e_3, \\
b_3 &: & e_3 &< e_4 < e_2 < e_1 < e_5, \\
b_4 &: & e_2 &< e_4 < e_3 < e_5 < e_1.
\end{aligned}$$
Then:
1. $\mathcal{C}^*$ is **strictly fixed** with sign $\sigma_{\mathcal{C}^*}(\det M) = -$;
2. $\mathcal{C}^*$ is **not** formally fixed by expansion with respect to **any** ordered pair $(e_i, e_j)$ ($i, j \in \{1, \dots, 5\}$, $i \neq j$).

*(Note: in zero-indexed form used in `verify.py`, `[[0, 1, 2, 3, 4], [3, 0, 1, 4, 2], [2, 3, 1, 0, 4], [1, 3, 2, 4, 0]]`.)*

**Proof.**
**(1) Exact fixity of $\mathcal{C}^*$.** By Lemma 1, $\det(M_{\mathcal{E}, \mathcal{B}}) = \sum_{\mathbf{r} \in \{0, 1, 2, 3\}^4} c(\mathbf{r}) \prod_{k=1}^4 g_{k, r_k}$, where each $c(\mathbf{r}) = \det(B(\mathbf{r})) \in \mathbb{Z}$ is the determinant of a $5 \times 5$ $\{0,1\}$-matrix. Evaluating all $4^4 = 256$ determinants exactly over $\mathbb{Z}$ (cross-checked in `verify.py` by both fraction-free Bareiss elimination and brute-force Leibniz expansion over all $5! = 120$ permutations) yields the exact value distribution:

| Coefficient $c(\mathbf{r})$ | $-3$ | $-2$ | $-1$ | $0$ | $\ge +1$ | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Count among $\{0,1,2,3\}^4$ | $1$ | $17$ | $143$ | $95$ | **$0$** | $256$ |

Since $0$ coefficients are positive and $161 > 0$ are strictly negative, Theorem 1 implies $\mathcal{C}^*$ is strictly fixed with sign $\sigma_{\mathcal{C}^*}(\det M) = -$ (and explicitly formally fixed by Theorem 1's gap expression).

**(2) Failure of formal fixity by expansion for every $(e_i, e_j)$.** As observed in `1602.01641v1` §3.3 (L1017–1018), if $\mathcal{C}^*$ is formally fixed by expansion with respect to $(e_i, e_j)$, then **all four** induced $4 \times 4$ configurations $\mathcal{C}^*_{i, k}$ on $(\mathcal{E} \setminus \{e_i\}, \mathcal{B} \setminus \{b_k\})$ ($k = 1, 2, 3, 4$) must be fixed.

Evaluating all $5 \times 4 = 20$ induced $4 \times 4$ configurations via Lemma 1 (`verify.py`) yields the sign table $\sigma_{\mathcal{C}^*_{i, k}}(\det M_{\mathcal{E}\setminus\{e_i\}, \mathcal{B}\setminus\{b_k\}})$:

| Deleted point $e_i$ | $b_1$ deleted | $b_2$ deleted | $b_3$ deleted | $b_4$ deleted |
| :--- | :---: | :---: | :---: | :---: |
| $e_1$ | $-$ | **$\pm$** | **$\pm$** | $-$ |
| $e_2$ | $+$ | **$\pm$** | $-$ | $-$ |
| $e_3$ | **$\pm$** | $-$ | $-$ | **$\pm$** |
| $e_4$ | $-$ | $-$ | **$\pm$** | **$\pm$** |
| $e_5$ | $+$ | **$\pm$** | $+$ | **$\pm$** |

*(Consistent with Lemma `non-fixe`, all $8$ pairs $(e_i, b_k)$ where $e_i$ is extreme in $<_{b_k}$ — namely $(e_1, b_1), (e_5, b_1), (e_4, b_2), (e_3, b_2), (e_3, b_3), (e_5, b_3), (e_2, b_4), (e_1, b_4)$ — are fixed.)*

Every single row contains at least one non-fixed ($\pm$) induced minor ($9$ of $20$ total). To make the non-fixity of every row completely self-contained and hand-checkable, the table below lists, for each $i \in \{1, \dots, 5\}$, one coordinate $b_{k(i)}$ and two explicit integer realizations $\mathcal{P}_i^+, \mathcal{P}_i^-$ (each a $3 \times 4$ matrix of coordinates on the remaining 4 columns and 3 rows, bordered by a top row of $(1,1,1,1)$) that strictly satisfy every ordering of $\mathcal{C}^*_{i, k(i)}$ and have strictly opposite determinant signs:

1. **$e_1$ deleted, $b_2$ deleted** (columns $(e_2, e_3, e_4, e_5)$, rows $(b_1, b_3, b_4)$):
   - $\mathcal{P}_1^+$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 100 & 101 & 102 \\ 101 & 0 & 100 & 102 \\ 0 & 101 & 1 & 102 \end{pmatrix}$, $\det = +1{,}040{,}403 > 0$.
   - $\mathcal{P}_1^-$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 102 \\ 101 & 0 & 100 & 102 \\ 0 & 101 & 100 & 102 \end{pmatrix}$, $\det = -999{,}294 < 0$.
   - Ordering check: $b_1$: $e_2 < e_3 < e_4 < e_5$; $b_3$: $e_3 < e_4 < e_2 < e_5$; $b_4$: $e_2 < e_4 < e_3 < e_5$. Both satisfy all three strictly.

2. **$e_2$ deleted, $b_2$ deleted** (columns $(e_1, e_3, e_4, e_5)$, rows $(b_1, b_3, b_4)$):
   - $\mathcal{P}_2^+$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 100 & 101 & 102 \\ 101 & 0 & 100 & 102 \\ 102 & 100 & 0 & 101 \end{pmatrix}$, $\det = +1{,}050{,}497 > 0$.
   - $\mathcal{P}_2^-$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 101 & 102 \\ 101 & 0 & 1 & 102 \\ 102 & 1 & 0 & 2 \end{pmatrix}$, $\det = -999{,}595 < 0$.
   - Ordering check: $b_1$: $e_1 < e_3 < e_4 < e_5$; $b_3$: $e_3 < e_4 < e_1 < e_5$; $b_4$: $e_4 < e_3 < e_5 < e_1$. Both satisfy all three strictly.

3. **$e_3$ deleted, $b_1$ deleted** (columns $(e_1, e_2, e_4, e_5)$, rows $(b_2, b_3, b_4)$):
   - $\mathcal{P}_3^+$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 100 & 101 & 0 & 102 \\ 101 & 1 & 0 & 102 \\ 102 & 0 & 1 & 2 \end{pmatrix}$, $\det = +1{,}019{,}997 > 0$.
   - $\mathcal{P}_3^-$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & 101 & 0 & 102 \\ 101 & 100 & 0 & 102 \\ 102 & 0 & 100 & 101 \end{pmatrix}$, $\det = -1{,}029{,}897 < 0$.
   - Ordering check: $b_2$: $e_4 < e_1 < e_2 < e_5$; $b_3$: $e_4 < e_2 < e_1 < e_5$; $b_4$: $e_2 < e_4 < e_5 < e_1$. Both satisfy all three strictly.

4. **$e_4$ deleted, $b_3$ deleted** (columns $(e_1, e_2, e_3, e_5)$, rows $(b_1, b_2, b_4)$):
   - $\mathcal{P}_4^+$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 100 & 101 & 102 \\ 0 & 1 & 102 & 101 \\ 102 & 0 & 1 & 101 \end{pmatrix}$, $\det = +1{,}020{,}405 > 0$.
   - $\mathcal{P}_4^-$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 101 & 102 \\ 0 & 100 & 102 & 101 \\ 102 & 0 & 1 & 101 \end{pmatrix}$, $\det = -989{,}295 < 0$.
   - Ordering check: $b_1$: $e_1 < e_2 < e_3 < e_5$; $b_2$: $e_1 < e_2 < e_5 < e_3$; $b_4$: $e_2 < e_3 < e_5 < e_1$. Both satisfy all three strictly.

5. **$e_5$ deleted, $b_2$ deleted** (columns $(e_1, e_2, e_3, e_4)$, rows $(b_1, b_3, b_4)$):
   - $\mathcal{P}_5^+$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 100 & 101 & 102 \\ 102 & 101 & 0 & 1 \\ 102 & 0 & 101 & 1 \end{pmatrix}$, $\det = +989{,}295 > 0$.
   - $\mathcal{P}_5^-$: $\begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 100 & 101 & 102 \\ 102 & 101 & 0 & 100 \\ 102 & 0 & 101 & 100 \end{pmatrix}$, $\det = -1{,}020{,}504 < 0$.
   - Ordering check: $b_1$: $e_1 < e_2 < e_3 < e_4$; $b_3$: $e_3 < e_4 < e_2 < e_1$; $b_4$: $e_2 < e_4 < e_3 < e_1$. Both satisfy all three strictly.

By Lemma `lem:non-fixed`, all five induced configurations $\mathcal{C}^*_{1,2}, \mathcal{C}^*_{2,2}, \mathcal{C}^*_{3,1}, \mathcal{C}^*_{4,3}, \mathcal{C}^*_{5,2}$ are non-fixed. Therefore, for every ordered pair $(e_i, e_j)$ ($i \neq j$), the cofactor expansion w.r.t. $(e_i, e_j)$ contains at least one factor $\sigma_{\mathcal{C}^*_{i, k}} = \pm$, so its formal sign evaluates to $?$. Hence $\mathcal{C}^*$ is **not** formally fixed by expansion. $\square$

### Remark (Positive Counterexample $\mathcal{C}^+$)
Reversing no orderings at all, the $5$-point configuration $\mathcal{C}^+$ given by `[[0, 1, 2, 3, 4], [1, 4, 3, 0, 2], [3, 0, 4, 1, 2], [4, 0, 2, 1, 3]]` (0-indexed) is strictly fixed with $\sigma_{\mathcal{C}^+}(\det M) = +$ (gap-coefficient counts: $+1: 152$, $+2: 26$, $+3: 2$, $0: 76$, negative: $0$) and also has $9/20$ non-fixed induced $4 \times 4$ minors with at least one in every column $e_1, \dots, e_5$. Both $\mathcal{C}^*$ and $\mathcal{C}^+$ are fully verified by `verify.py`.

---

## 4. Verification

`targets/gss-1602.01641-simplex-orderings/verify.py` (pure Python standard library, zero floats, zero true division `/`, self-checked via `ast`) runs cleanly via:
```bash
.venv/bin/python -B -W error -u targets/gss-1602.01641-simplex-orderings/verify.py
```
and checks:
- AST cleanliness (zero float literals, zero `float` references, zero `ast.Div`).
- Theorem 1's polynomial identity, explicit $\varepsilon = 1/(K+1)$ counterexample witness, and formal sign evaluation exhaustively for $n = 2, 3$ and on $60$ random $n = 4$ configurations.
- Both $\mathcal{C}^*$ and $\mathcal{C}^+$: all $256$ gap coefficients via both fraction-free Bareiss and brute-force Leibniz determinants, $200$ random strictly ordered integer realizations, all $20$ induced $4 \times 4$ minors, compatibility with Lemma `non-fixe` (all $8$ extreme minors fixed), failure across all $20$ ordered pairs $(e_i, e_j)$, and exact hardcoded verification of all $10$ matrices and determinants printed in Section 3.
