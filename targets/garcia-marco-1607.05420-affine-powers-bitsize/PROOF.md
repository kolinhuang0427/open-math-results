# Proof of Polynomial Bit-Size Bound for Sums of Affine Powers (`Question \ref{questinputoutput}`)

**Target:** [`TARGET.md`](TARGET.md) — `Question \ref{questinputoutput}` (Question 1.7) of Ignacio García-Marco, Pascal Koiran, and Timothée Pecatte, *"Reconstruction Algorithms for Sums of Affine Powers"* (`arXiv:1607.05420v3`, `main.tex` lines 386–404; *ISSAC 2017*; *J. Symbolic Comput.* 98, 2020).

**Answer:** **YES.** For every $f = \sum_{m=0}^d f_m x^m \in \ZZ[x]$ admitting an integer affine-power decomposition $f(x) = \sum_{i=1}^s \alpha_i (x - a_i)^{e_i}$ satisfying the conditions of `Question \ref{questinputoutput}` ($a_i \in \ZZ$ distinct, $\alpha_i \in \ZZ \setminus \{0\}$, $n_i := \#\{j : e_j \le i\} \le (3i/4)^{1/3} - 1$ for all $i \ge 2$), all constants satisfy
$$\max_{1 \le i \le s} \bigl(1 + \log_2(1 + |a_i|)\bigr) \le 2^{40} S^{18}, \qquad \max_{1 \le i \le s} \bigl(1 + \log_2(1 + |\alpha_i|)\bigr) \le 2^{40} S^{18},$$
where $S := \operatorname{size}(f) = \sum_{m=0}^d [1 + \log_2(1 + |f_m|)]$. In particular, the total output bit size is bounded by a polynomial in $S$, and by `Proposition \ref{polyoutput}` of `arXiv:1607.05420`, the reconstruction algorithm of `Theorem \ref{diffnodesimproved}` runs in polynomial time in the dense input size $S$.

---

## 1. Preliminaries & Self-Contained Structural Lemmas

Throughout, we work in $\QQ[x] \subset \CC[x]$. Recall that a **Shifted Differential Equation of order $k$ and shift $0$**, written $\SDE(k, 0)$, is an equation
$$\sum_{i=0}^k P_i(x) g^{(i)}(x) = 0, \qquad P_i \in \QQ[x], \; \deg(P_i) \le i,$$
which is *nontrivial* if at least one $P_i \not\equiv 0$. For $g \in \CC[x]$ and $a \in \CC$, $\mult{a}{g}$ denotes the multiplicity of $(x - a)$ in $g$.

### Lemma 1 (Wronskian Nonvanishing & Multiplicity Bound)
Let $f_1, \dots, f_n \in \CC[x]$ be $\CC$-linearly independent polynomials, and let $f := \sum_{j=1}^n f_j$. Then $\Wr(f_1, \dots, f_n) := \det\bigl(f_j^{(i)}\bigr)_{0 \le i \le n-1,\, 1 \le j \le n} \not\equiv 0$, and for every $a \in \CC$,
$$\mult{a}{f} \le n - 1 + \mult{a}{\Wr(f_1, \dots, f_n)}.$$

**Proof.**
We first show $\Wr(f_1, \dots, f_n) \not\equiv 0$ by induction on $n \ge 1$. For $n = 1$, $\Wr(f_1) = f_1 \not\equiv 0$. For $n \ge 2$, assume for contradiction $\Wr(f_1, \dots, f_n) \equiv 0$, while by the induction hypothesis $\Wr(f_1, \dots, f_{n-1}) \not\equiv 0$. Over the rational function field $\CC(x)$, the first $n-1$ columns of the $n \times n$ Wronskian matrix are linearly independent (their top $(n-1) \times (n-1)$ block has nonzero determinant $\Wr(f_1, \dots, f_{n-1})$), so there exist unique $c_1, \dots, c_{n-1} \in \CC(x)$ with $f_n^{(i)} = \sum_{j=1}^{n-1} c_j f_j^{(i)}$ for $0 \le i \le n-1$. Differentiating the $i$-th identity ($0 \le i \le n-2$) and subtracting the $(i+1)$-st yields $\sum_{j=1}^{n-1} c_j' f_j^{(i)} = 0$ for $0 \le i \le n-2$. Invertibility of the $(n-1) \times (n-1)$ Wronskian forces $c_j' = 0$, hence $c_j \in \CC$ (since $\operatorname{char}(\CC) = 0$), contradicting linear independence of $f_1, \dots, f_n$.

For the multiplicity bound, let $m := \mult{a}{f}$. If $m < n$, the bound holds trivially. If $m \ge n$, adding columns $2, \dots, n$ to column $1$ of the Wronskian matrix leaves $\Wr(f_1, \dots, f_n)$ unchanged and replaces column $1$ by $(f, f', \dots, f^{(n-1)})^\top$. Since $(x - a)^{m - i} \mid f^{(i)}$ for each $0 \le i \le n-1$, $(x - a)^{m - (n - 1)}$ divides every entry of column $1$, so $(x - a)^{m - n + 1} \mid \Wr(f_1, \dots, f_n)$. $\square$

### Lemma 2 (Factorized Wronskian & Linear-Dependence Degree Gap)
1. Let $g_1, \dots, g_p \in \CC[x]$ be linearly independent polynomials with $g_j(x) = (x - b_j)^{d_j} R_j(x)$ and $d_j \ge p$ for all $1 \le j \le p$. Then for any $a \notin \{b_1, \dots, b_p\}$,
   $$\mult{a}{\sum_{j=1}^p g_j} \le p - 1 + \sum_{j=1}^p \bigl(\deg(R_j) + p - 1\bigr) - \binom{p}{2}.$$
2. Consider a polynomial identity $\sum_{i=1}^k \alpha_i (x - a_i)^d = \sum_{i=1}^l \beta_i (x - b_i)^{e_i}$ over $\CC$, where $a_1, \dots, a_k \in \CC$ are distinct, $\alpha_1, \dots, \alpha_k$ are not all zero, and $e_i < d$ for all $i$. Then $k + l > \sqrt{2(d + 1)}$.

**Proof.**
(1) In the $p \times p$ Wronskian matrix of $g_1, \dots, g_p$, the $(i+1, j)$-th entry ($0 \le i \le p-1$) is $g_j^{(i)} = (x - b_j)^{d_j - i} R_{i, j} = (x - b_j)^{d_j - p + 1} (x - b_j)^{p - 1 - i} R_{i, j}$ with $\deg(R_{i, j}) \le \deg(R_j)$. Factoring $(x - b_j)^{d_j - p + 1}$ out of column $j$ writes $\Wr(g_1, \dots, g_p) = Q(x) H(x)$, where $Q(x) = \prod_{j=1}^p (x - b_j)^{d_j - p + 1}$ satisfies $Q(a) \neq 0$, and column $j$ of the remaining matrix has entry degrees at most $\deg(R_j) + (p - 1) - i$ in row $i$. Hence $\deg(H) \le \sum_{j=1}^p (\deg(R_j) + p - 1) - \binom{p}{2}$ (after subtracting $\sum_{i=0}^{p-1} i = \binom{p}{2}$ from each permutation product), and Lemma 1 yields the bound.

(2) Without loss of generality $\alpha_1 \neq 0$. If $d = 0$, then $a_1 \neq a_2$ (or $k = 1$ with $l \ge 1$, since $\alpha_1 \neq 0$ cannot equal $0$) already implies $k + l \ge 2 > \sqrt{2} = \sqrt{2(d+1)}$. Assume now $d \ge 1$. Move $\sum_{i=2}^k \alpha_i (x - a_i)^d$ to the right-hand side and replace the right-hand side by a maximal $\CC$-linearly independent subfamily $\{(x - c_j)^{r_j}\}_{j=1}^p$ with coefficients $\lambda_j \in \CC \setminus \{0\}$ and $p \le k + l - 1$. Since $\deg\bigl(\alpha_1 (x - a_1)^d\bigr) = d$ and $e_i < d$, some $r_j$ must equal $d$, say $c_1 = a_2 \neq a_1$ and $r_1 = d$ (and note $p \ge 2$, since $d \ge 1$ and $p = 1$ would force $\alpha_1 (x - a_1)^d = \lambda_1 (x - a_2)^d$, hence $a_2 = a_1$). If $d < p - 1$, then $d \le p - 2 < \frac{(p+2)(p-1)}{2}$ holds trivially, giving $2(d+1) < (p+1)^2 \le (k+l)^2$. Otherwise $d \ge p - 1$; writing $\alpha_1 (x - a_1)^d = \sum_{j=1}^p \lambda_j (x - c_j)^{r_j}$ and differentiating $0, \dots, p-1$ times gives a $p \times p$ system solved by Cramer's rule:
$$\lambda_1 \cdot \Wr\bigl((x - a_2)^d, (x - c_2)^{r_2}, \dots, (x - c_p)^{r_p}\bigr) = \Wr\bigl(\alpha_1 (x - a_1)^d, (x - c_2)^{r_2}, \dots, (x - c_p)^{r_p}\bigr).$$
The polynomial factors $(x - c_j)^{\max(0, r_j - p + 1)}$ for $j \ge 2$ factor out from columns $2, \dots, p$ on both sides, while $(x - a_2)^{d - p + 1}$ factors from the LHS and $(x - a_1)^{d - p + 1}$ factors from the RHS. More precisely, letting $\Delta := \{j \in \{2,\dots,p\} : r_j \ge p\}$ and cancelling the common factor $\prod_{j \in \Delta} (x - c_j)^{r_j - p + 1}$ leaves
$$\lambda_1 (x - a_2)^{d - (p - 1)} W_2(x) = \alpha_1 (x - a_1)^{d - (p - 1)} W_1(x),$$
where row $i$ ($0 \le i \le p-1$) of $W_1, W_2$ has polynomial entries of degree at most $(p - 1) - i$ (and for $j \notin \Delta$, $r_j - i \le (p-1) - i$), so $\deg(W_2) \le \binom{p}{2}$. Note $W_1, W_2 \not\equiv 0$ by Lemma 1, and since $a_1 \neq a_2$, comparing multiplicities at $a_1$ yields $d - (p - 1) \le \mult{a_1}{W_2} \le \deg(W_2) \le \binom{p}{2}$. Hence $d \le \frac{(p+2)(p-1)}{2} \le \frac{(k+l+1)(k+l-2)}{2}$, so $2(d+1) \le (k+l)^2 - (k+l) < (k+l)^2$. $\square$

### Lemma 3 (SDE Existence, Solution Dimension, and Large-Exponent Capture)
Let $f(x) = \sum_{i=1}^t \alpha_i (x - a_i)^{e_i} \in \QQ[x]$ with $t \ge 1$, $a_1, \dots, a_t \in \QQ$ distinct, $\alpha_i \in \QQ \setminus \{0\}$, and $f \not\equiv 0$.
1. **(SDE Dimension)** Every nontrivial $\SDE(k, 0)$ over $\QQ[x]$ has a $\CC$-vector space of polynomial solutions of dimension at most $k$.
2. **(SDE Existence)** There exists a nontrivial $\SDE(k, 0)$ satisfied by $f$ with $1 \le k \le 2t - 1$.
3. **(Large-Exponent Capture)** If $f$ satisfies a nontrivial $\SDE(k, 0)$ with $k \le 2t - 1$, then every term $(x - a_i)^{e_i}$ with $e_i \ge \lceil 5t^2 / 2 \rceil$ also satisfies that $\SDE(k, 0)$.

**Proof.**
(1) Let $\sum_{i=0}^k P_i(x) g^{(i)}(x) = 0$ be a nontrivial $\SDE(k, 0)$ and let $k' \le k$ be the largest index with $P_{k'} \not\equiv 0$. Pick $x_0 \in \RR$ with $P_{k'}(x_0) \neq 0$. The linear evaluation map $g \mapsto (g(x_0), g'(x_0), \dots, g^{(k'-1)}(x_0)) \in \CC^{k'}$ is injective on polynomial solutions: if $g^{(r)}(x_0) = 0$ for $0 \le r < k'$, differentiating the $\SDE$ $m \ge 0$ times and evaluating at $x_0$ gives $P_{k'}(x_0) g^{(k'+m)}(x_0) = 0$ inductively for all $m \ge 0$, whence $g \equiv 0$. Thus the solution space has dimension at most $k' \le k$.

(2) Consider the linear system in the $N := \sum_{m=0}^{2t-1} (m + 1) = t(2t + 1)$ coefficients of $P_0, \dots, P_{2t-1}$ ($\deg P_m \le m$) requiring $\sum_{m=0}^{2t-1} P_m(x) f_i^{(m)}(x) = 0$ simultaneously for all $i = 1, \dots, t$, where $f_i(x) := (x - a_i)^{e_i}$. For each fixed $i$, every polynomial $x^j f_i^{(m)}(x)$ ($0 \le j \le m \le 2t - 1$) lies in $\operatorname{span}\{(x - a_i)^{e_i + \ell} : -(2t - 1) \le \ell \le 0,\, e_i + \ell \ge 0\}$ (writing $x^j$ in the $(x - a_i)$-basis), which has dimension at most $2t$. Across all $t$ terms, the linear system has rank at most $2t^2 < t(2t + 1) = N$, so it admits a nontrivial solution in $\QQ$, which by linearity is satisfied by $f$. Since $f \not\equiv 0$, we cannot have $P_1 = \dots = P_{2t-1} \equiv 0$ (which would force $P_0 f \equiv 0$), so $1 \le k \le 2t - 1$ for the highest nonzero $P_k$.

(3) Suppose $(x - a_1)^{e_1}$ does not satisfy $\sum_{m=0}^k P_m(x) g^{(m)}(x) = 0$, with $e_1 \ge \lceil 5t^2/2 \rceil$ and $k \le 2t - 1$. Define $h_j(x) := \alpha_j \sum_{m=0}^k P_m(x) ((x - a_j)^{e_j})^{(m)} = (x - a_j)^{\max(0, e_j - k)} R_j(x)$ with $\deg(R_j) \le k$ (since $\deg(P_m) \le m$ and $\alpha_j \neq 0$). Then $-h_1 = \sum_{j=2}^t h_j \not\equiv 0$. Choose a minimal subset $J \subseteq \{2, \dots, t\}$ such that $-h_1 \in \operatorname{span}_{\CC}\{h_j : j \in J\}$, writing $-h_1 = \sum_{j \in J} c_j h_j$ with $c_j \in \CC \setminus \{0\}$ and $1 \le p := |J| \le t - 1$; by minimality of $J$, the polynomials $\{c_j h_j : j \in J\}$ are $\CC$-linearly independent. Observe that $\mult{a_1}{h_1} \ge e_1 - k$ while $a_1 \notin \{a_j : j \in J\}$. If some $j \in J$ has $e_j - k < p$, it suffices to note Lemma 2(1) holds with $d_j = 0, R_j = c_j h_j$ of degree $\le e_j \le p + k - 1$ (since $e_j - k < p$): applying Lemma 1 to $\{c_j h_j : j \in J\}$ and factoring $(x - a_j)^{\max(0, e_j - k - p + 1)}$ out of column $j$ of $\Wr$ leaves entry degree at most $k + p - 1 - i$ in row $i$ for $e_j - k \ge p$, and at most $e_j - i \le k + p - 1 - i$ for $e_j - k < p$. Thus
$$e_1 - k \le \mult{a_1}{h_1} \le p - 1 + kp + \binom{p}{2}.$$
Using $p \le t - 1$ and $k \le 2t - 1$,
$$e_1 \le k + (t - 2) + (2t - 1)(t - 1) + \frac{(t - 1)(t - 2)}{2} = \frac{5t^2 - 3t - 2}{2} < \frac{5t^2}{2},$$
contradicting $e_1 \ge \lceil 5t^2/2 \rceil$. $\square$

### Lemma 4 (Degree, Term-Count, and Exponent Bounds)
Let $f(x) = \sum_{i=1}^s \alpha_i (x - a_i)^{e_i} \in \ZZ[x]$ satisfy the hypotheses of `Question \ref{questinputoutput}` with $s \ge 1$, ordered so that $e_1 \ge e_2 \ge \dots \ge e_s$, and let $d := \deg(f)$, $S := \operatorname{size}(f)$. Then:
1. $n_i = 0$ for all $i \le 10$, so $e_s \ge 11$; moreover, $e_m \ge \frac{4}{3}(s - m + 2)^3$ for every $1 \le m \le s$, and in particular $e_1 \ge \frac{4}{3}(s + 1)^3$.
2. Every $1 \le m \le s$ satisfies $n_{e_m} \le (3 e_m / 4)^{1/3} - 1 < \sqrt{(e_m + 1)/2}$, so $f \not\equiv 0$ and the terms $\{(x - a_i)^{e_i}\}_{i=1}^s$ are $\CC$-linearly independent (in fact, any non-empty sub-sum $\sum_{i \in I} \alpha_i (x - a_i)^{e_i}$ is nonzero).
3. $e_1 < d + s^2 / 2$, $d > \frac{4}{3}(s + 1)^3 - \frac{s^2}{2} > s^3$, $d \ge 11$, $s < d^{1/3}$, $e_1 < 2d$, and $S \ge d + 1 \ge 12$.

**Proof.**
(1) For $2 \le i \le 10$, $(3i/4)^{1/3} - 1 \le (7.5)^{1/3} - 1 < 1$, so $n_i = 0$ since $n_i \in \NN$. For any $1 \le m \le s$, at least $s - m + 1$ indices $j$ satisfy $e_j \le e_m$, hence $s - m + 1 \le n_{e_m} \le (3 e_m / 4)^{1/3} - 1$, giving $e_m \ge \frac{4}{3}(s - m + 2)^3$.

(2) For all $e \ge 11$, $(3e/4)^{1/3} - 1 < \sqrt{(e+1)/2}$: indeed, writing $u := e + 1 \ge 12$, $(3u/4)^{1/3} \le (u/2)^{1/2} \iff 9u^2/16 \le u^3/8 \iff u \ge 9/2$, which holds for $u \ge 12$, and $(3e/4)^{1/3} - 1 < (3(e+1)/4)^{1/3}$. If some sub-sum $\sum_{i \in I} \alpha_i (x - a_i)^{e_i} = 0$ ($I \neq \emptyset$), let $d^* := \max_{i \in I} e_i \ge 11$; grouping the $k \ge 1$ terms of degree $d^*$ against the $l$ terms of degree $< d^*$, Lemma 2(2) gives $|I| = k + l > \sqrt{2(d^* + 1)}$, whereas $|I| \le n_{d^*} \le (3 d^* / 4)^{1/3} - 1 < \sqrt{(d^* + 1)/2}$, a contradiction.

(3) If $e_1 > d = \deg(f)$, differentiating $f$ $(d + 1)$ times yields $0 = f^{(d+1)} = \sum_{e_i > d} \alpha_i \frac{e_i!}{(e_i - d - 1)!} (x - a_i)^{e_i - d - 1}$. Let $k \ge 1$ be the number of terms with $e_i = e_1$ and $l$ the number with $d < e_i < e_1$; Lemma 2(2) yields $s \ge k + l > \sqrt{2(e_1 - d)}$, so $e_1 < d + s^2 / 2$ (which also holds trivially if $e_1 \le d$). Combining with (1) gives
$$d > e_1 - \frac{s^2}{2} \ge \frac{4}{3}(s + 1)^3 - \frac{s^2}{2} = \frac{4}{3}s^3 + \frac{7}{2}s^2 + 4s + \frac{4}{3} > s^3.$$
For $s = 1$, $d > \frac{32}{3} - \frac{1}{2} = \frac{61}{6}$, so $d \ge 11$ for all $s \ge 1$. Moreover $s < d^{1/3}$ implies $s^2 / 2 < d^{2/3}/2 < d$, so $e_1 < d + s^2 / 2 < 2d$. Finally, each of the $d + 1$ summands in $S = \sum_{m=0}^d [1 + \log_2(1 + |f_m|)]$ is at least $1$, so $S \ge d + 1 \ge 12$. $\square$

---

## 2. Single-Stage Node Extraction and Additive Peeling

We analyze a **single stage** applied to any non-empty sub-sum $h(x) = \sum_{i \in \mathcal{I}} \alpha_i (x - a_i)^{e_i} \in \ZZ[x]$ ($\mathcal{I} \subseteq \{1, \dots, s\}$, $t := |\mathcal{I}| \ge 1$), ordered by exponents $e_{i_1} \ge e_{i_2} \ge \dots \ge e_{i_t}$, where $D := \deg(h)$, $E := e_{i_1} = \max_{i \in \mathcal{I}} e_i$, and $C := \max_{0 \le m \le D} |h_m| \ge 1$. Note that $h$ still satisfies $n_i(h) \le n_i(f) \le (3i/4)^{1/3} - 1$ for all $i \ge 2$, so Lemma 4 applies verbatim to $h$: in particular $D \ge 11$, $E < 2D$, and $t < D^{1/3}$.

### Lemma 5 (Stage Node Bound via SDE & Hadamard)
Let $B \in \ZZ_{\ge 12}$ satisfy $1 + C \le 2^B$, let $\lambda := \lfloor \log_2 E \rfloor + 1$ (so $E < 2^\lambda$), and set $N := t(2t + 1)$ and $L := \lceil 5 t^2 / 2 \rceil$. Then for every $i \in \mathcal{I}$ with $e_i \ge L$,
$$1 + |a_i| \le 2^{A_{\exp}}, \qquad A_{\exp} := N B + 3 N t \lambda + 6 N \lambda.$$

**Proof.**
By Lemma 3(2), $h$ satisfies a nontrivial $\SDE(k, 0)$ with $1 \le k \le 2t - 1$. Consider the $(D + 1) \times N$ integer matrix $M$ whose rows index monomials $x^0, \dots, x^D$ and whose $N$ columns are the coefficient vectors of $x^j h^{(m)}(x)$ ($0 \le j \le m \le 2t - 1$). Since $\deg(x^j h^{(m)}) \le D - m + j \le D$, every column lies in $\ZZ^{D+1}$, and each entry has magnitude at most
$$C \cdot \frac{D!}{(D - m)!} \le C \cdot D^{2t - 1} < 2^B \cdot D^{2t}.$$
By Lemma 3(2), $\ker(M) \neq \{0\}$, so $r := \operatorname{rank}(M) \le N - 1$. Pick $r$ linearly independent rows of $M$ and $r + 1$ columns containing an invertible $r \times r$ minor; restricting to those rows and columns and setting the remaining $N - r - 1$ coordinates to $0$, Cramer's rule gives a vector $v \in \ker(M) \setminus \{0\}$ whose nonzero entries are signed $r \times r$ minors of $M$. Since the $r$ chosen rows span the row space of $M$, $M v = 0$ holds across all $D + 1$ rows, giving a nontrivial $\SDE(k', 0)$, $\sum_{m=0}^{k'} P_m(x) g^{(m)}(x) = 0$, with $1 \le k' \le 2t - 1$ ($P_{k'} \not\equiv 0$, and $k' \ge 1$ since $h \not\equiv 0$ by Lemma 4(2)). By Hadamard's inequality, every integer coefficient of every $P_m$ has magnitude at most
$$\|v\|_\infty \le r^{r/2} \bigl(2^B D^{2t}\bigr)^r \le N^{N/2} \bigl(2^B D^{2t}\bigr)^N.$$
Since $D \le E < 2^\lambda$ and $N = t(2t+1) \le 3t^2 \le 3 E < 2^{\lambda+2}$ (using $t < D^{1/3} \le E^{1/2}$ since $D \ge 11$), we have $N^{1/2} < 2^{(\lambda+2)/2} \le 2^{\lfloor(\lambda+3)/2\rfloor}$, so
$$\|v\|_\infty \le 2^{N B + N(\lfloor(\lambda+3)/2\rfloor + 2 t \lambda)}.$$

Now take any $i \in \mathcal{I}$ with $e_i \ge L = \lceil 5t^2/2 \rceil$. By Lemma 3(3), $(x - a_i)^{e_i}$ satisfies $\sum_{m=0}^{k'} P_m(x) g^{(m)}(x) = 0$. Substituting $g(x) = (x - Y)^{e_i}$ factors as
$$\sum_{m=0}^{k'} P_m(x) \frac{e_i!}{(e_i - m)!} (x - Y)^{e_i - m} = (x - Y)^{e_i - k'} \sum_{u=0}^{k'} h_u(Y) x^u,$$
where each $h_u(Y) \in \ZZ[Y]$ has degree at most $k'$. If $h_u(Y) \equiv 0$ for all $0 \le u \le k'$, then $(x - c)^{e_i}$ would satisfy the $\SDE(k', 0)$ for all $c \in \CC$, giving $e_i + 1 > 2t - 1 \ge k'$ linearly independent polynomial solutions and contradicting Lemma 3(1). Pick $u$ with $h_u(Y) \not\equiv 0$. Since $(x - a_i)^{e_i}$ solves the SDE identically in $x$, we have $h_u(a_i) = 0$. Expanding $\sum_{m=0}^{k'} P_m(x) \frac{e_i!}{(e_i - m)!} (x - Y)^{k' - m}$ (at most $k' + 1$ terms in $m$, each $P_m$ having at most $k'+1$ coefficients of magnitude $\le \|v\|_\infty$, multiplied by $\le e_i^{k'} \le E^{2t-1}$ and binomial coefficients $\le 2^{k'} \le 2^{2t-1}$), every coefficient of $h_u(Y)$ has magnitude at most
$$(k' + 1)^2 \cdot \|v\|_\infty \cdot (2 E)^{2t - 1} \le (2t)^2 \cdot \|v\|_\infty \cdot 2^{(\lambda+1)(2t-1)}.$$
If $a_i = 0$, $1 + |a_i| = 1 < 2^{A_{\exp}}$; if $a_i \neq 0$, then $a_i$ divides the trailing nonzero coefficient of $h_u(Y)$, so $1 + |a_i| \le 2 \cdot (2t)^2 \cdot \|v\|_\infty \cdot 2^{(\lambda+1)(2t-1)}$. Since $(2t)^2 \le 4 E < 2^{\lambda+2}$, the exponent of $2$ is at most
$$N B + N\Bigl(\frac{\lambda+3}{2} + 2 t \lambda\Bigr) + (\lambda + 2) + (\lambda + 1)(2t - 1) + 1 \le N B + 3 N t \lambda + 6 N \lambda = A_{\exp},$$
using $N \ge 3$ and $\lambda \ge 4$ (as $E \ge 11$). $\square$

### Lemma 6 (Additive Block Peeling Above $L$ & Contraction Inequality)
In the setup of Lemma 5, assume further that $B \ge \lambda$. Then there exists a subset $\mathcal{I}' \subseteq \{i \in \mathcal{I} : e_i \ge L\}$ whose removal leaves $h_{\mathrm{rem}}(x) := \sum_{i \in \mathcal{I} \setminus \mathcal{I}'} \alpha_i (x - a_i)^{e_i}$ with $t' := |\mathcal{I} \setminus \mathcal{I}'|$ terms such that:
1. $t' \le \bigl(\frac{6(L-1)}{7}\bigr)^{1/3} - 1 < 1.3 \, t^{2/3}$ (and $t' = 0$ whenever $t \in \{1, 2\}$);
2. If $t' \ge 1$, then $E' := \max_{i \in \mathcal{I} \setminus \mathcal{I}'} e_i \le \frac{8}{7}(L - 1) < 3 t^2$;
3. Every $i \in \mathcal{I}'$ satisfies $1 + |a_i| \le 2^{A_{\exp}}$ and
   $$\max_{m} |h_{\mathrm{rem}, m}| + 1 \le 2^{B'}, \qquad \max_{i \in \mathcal{I}'} (1 + |\alpha_i|) \le 2^{B'},$$
   where $B' := B + 3 t E (A_{\exp} + 2\lambda + 4) \le 100 \, t^4 \, E \, B$.

**Proof.**
Write the ordered exponents of $\mathcal{I}$ as $e_1^* \ge e_2^* \ge \dots \ge e_t^*$, with $q \in \{0, \dots, t\}$ indices satisfying $e_1^* \ge \dots \ge e_q^* \ge L > e_{q+1}^* \ge \dots \ge e_t^*$. We peel off blocks $I_1, I_2, \dots, I_U$ greedily from the top as follows. At step $u \ge 1$, suppose after $u - 1$ blocks we have removed $r_{\mathrm{prev}}$ top terms, leaving $t_{\mathrm{cur}} := t - r_{\mathrm{prev}}$ remaining terms and $q_{\mathrm{cur}} := \max(0, q - r_{\mathrm{prev}})$ remaining terms with exponent $\ge L$. **Repeat as long as $q_{\mathrm{cur}} \ge 1$ and there exists some $r \in \{1, \dots, q_{\mathrm{cur}}\}$ satisfying the gap inequality**
$$e_{r_{\mathrm{prev}} + r}^* - \max\bigl(e_{r_{\mathrm{prev}} + r + 1}^*, \, L - 1\bigr) > \frac{r^2}{2}$$
(interpreting $e_{t+1}^* := 0$), stopping only when $q_{\mathrm{cur}} = 0$ or no such $r$ exists.

**Gap criterion:** *As long as $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 > L - 1$, we have $q_{\mathrm{cur}} \ge 1$ and such an $r \in \{1, \dots, q_{\mathrm{cur}}\}$ must exist.* Indeed, if $q_{\mathrm{cur}} = 0$, then all $t_{\mathrm{cur}}$ remaining terms have exponent $\le L - 1$, so Lemma 4(1) applied to the remaining $t_{\mathrm{cur}}$ terms (note $t_{\mathrm{cur}} \ge 1$ since $\frac{7}{6} > L - 1$ is false for $L \ge 3$) gives $L - 1 \ge \frac{4}{3}(t_{\mathrm{cur}} + 1)^3 > \frac{7}{6}(t_{\mathrm{cur}} + 1)^3$, contradiction. If $q_{\mathrm{cur}} \ge 1$ and no such $r$ exists, summing the reversed inequalities for $r = 1, \dots, q_{\mathrm{cur}}$ gives
$$\frac{4}{3}(t_{\mathrm{cur}} + 1)^3 \le e_{r_{\mathrm{prev}} + 1}^* \le (L - 1) + \sum_{r=1}^{q_{\mathrm{cur}}} \frac{r^2}{2} = (L - 1) + \frac{q_{\mathrm{cur}}(q_{\mathrm{cur}}+1)(2q_{\mathrm{cur}}+1)}{12}.$$
Since $q_{\mathrm{cur}} \le t_{\mathrm{cur}}$, and $\frac{4}{3}(m+1)^3 - \frac{m(m+1)(2m+1)}{12} = \frac{7}{6}(m+1)^3 + \frac{(m+1)(3m + 2)}{12} > \frac{7}{6}(m+1)^3$ for all $m \ge 1$, this contradicts $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 > L - 1$.

Pick such an $r$ and peel off the block $I_u$ consisting of indices $\{r_{\mathrm{prev}} + 1, \dots, r_{\mathrm{prev}} + r\}$ (all of which satisfy $e_i \ge L$, so $1 + |a_i| \le 2^{A_{\exp}}$ by Lemma 5). Set $j_u := e_{r_{\mathrm{prev}} + r}^* - \lfloor r^2 / 2 \rfloor$. Since $e_{r_{\mathrm{prev}} + r}^* \ge L \ge \lceil 5t^2 / 2 \rceil$ and $r \le t$, we have $j_u \ge 2 t^2 > 0$, while by the gap inequality every term after $I_u$ has exponent strictly less than $j_u$. Hence the polynomial $h_{u-1}$ remaining before block $u$ satisfies
$$h_{u-1}^{(j_u)}(x) = \sum_{i \in I_u} \alpha_i \frac{e_i!}{(e_i - j_u)!} (x - a_i)^{e_i - j_u}.$$
Every polynomial $(x - a_i)^{e_i - j_u}$ ($i \in I_u$) has degree $e_i - j_u \ge \lfloor r^2/2 \rfloor \ge \frac{r^2 - 1}{2} > \frac{r^2}{2} - 1$. By Lemma 2(2), these $r$ polynomials are $\CC$-linearly independent (otherwise a nontrivial relation among $p \le r$ of them of max degree $d_{\mathrm{top}} \ge \lfloor r^2/2 \rfloor$ would force $r \ge p > \sqrt{2(d_{\mathrm{top}} + 1)} > r$).

Let $W_u$ be the $(E - j_u + 1) \times r$ integer matrix whose columns are the coefficient vectors of $\frac{e_i!}{(e_i - j_u)!} (x - a_i)^{e_i - j_u}$ ($i \in I_u$), and let $y_u$ be the coefficient vector of $h_{u-1}^{(j_u)}$. Each entry of $W_u$ has magnitude at most
$$\frac{e_i!}{(e_i - j_u)!} \binom{e_i - j_u}{m} |a_i|^{e_i - j_u - m} \le E^{j_u} \cdot 2^{E - j_u} \cdot 2^{A_{\exp}(E - j_u)} \le \bigl(2 E \cdot 2^{A_{\exp}}\bigr)^E,$$
while each entry of $y_u$ has magnitude at most $E^E \cdot C_{u-1}$, where $C_{u-1} := \max_m |[x^m] h_{u-1}|$ (since $\deg(h_{u-1}) \le \max(D, E) = E$). Choosing an invertible $r \times r$ submatrix of $W_u$, Cramer's rule and Hadamard's inequality (using $\alpha_i \in \ZZ$ and $|\det| \ge 1$) give for every $i \in I_u$:
$$|\alpha_i| \le r^{r/2} \cdot \bigl(E^E C_{u-1}\bigr) \cdot \bigl(2 E \cdot 2^{A_{\exp}}\bigr)^{(r - 1) E}.$$
Subtracting $\sum_{i \in I_u} \alpha_i (x - a_i)^{e_i}$ from $h_{u-1}$ gives $h_u$ with
$$1 + C_u \le (1 + C_{u-1}) \Bigl[1 + r \cdot r^{r/2} E^E \bigl(2 E \cdot 2^{A_{\exp}}\bigr)^{(r - 1) E} \bigl(2 \cdot 2^{A_{\exp}}\bigr)^E\Bigr] \le (1 + C_{u-1}) \cdot 2^{((r + 1) E + r + 2)(A_{\exp} + \lambda + 2)},$$
since $E < 2^\lambda$ and $r \le t \le 2^\lambda$ and $r \cdot r^{r/2} + 1 \le 2^{r\lambda + 2}$. Notice that the multiplicative factor is independent of $C_{u-1}$! Summing exponents over $u = 1, \dots, U$ (with $\sum_{u=1}^U r_u \le t$ and $U \le t$, so $\sum (r_u + 1) \le 2t$ and $\sum (r_u + 2) \le 3t$) yields
$$1 + C_U \le 2^{B + (2 t E + 3t)(A_{\exp} + \lambda + 2)} \le 2^{B + 3 t E (A_{\exp} + 2\lambda + 4)} = 2^{B'},$$
and each $1 + |\alpha_i| \le 2^{B'}$ as well.

When the greedy peeling terminates, either $q_{\mathrm{cur}} = 0$ or no gap $r \in \{1, \dots, q_{\mathrm{cur}}\}$ exists; by the Gap criterion, we must also have $\frac{7}{6}(t' + 1)^3 \le L - 1$ for $t' = t_{\mathrm{cur}}$. Since $L = \lceil 5t^2/2 \rceil \le \frac{5t^2 + 1}{2}$, we have $L - 1 \le \frac{5t^2 - 1}{2}$, hence
$$(t' + 1)^3 \le \frac{6(L - 1)}{7} \le \frac{15 t^2 - 3}{7} < 2.197 \, t^2 = (1.3 \, t^{2/3})^3 \implies t' < 1.3 \, t^{2/3}.$$
For $t \in \{1, 2\}$, $L \le 10$, so $\frac{6(L-1)}{7} \le \frac{54}{7} < 8 = (1 + 1)^3$, forcing $t' = 0$. If $t' \ge 1$, either $q_{\mathrm{cur}} = 0$ so $E' \le L - 1 < 3t^2$, or $q_{\mathrm{cur}} \ge 1$ and no gap exists, so
$$E' \le (L - 1) + \frac{t'(t'+1)(2t'+1)}{12} \le (L - 1) + \frac{(t'+1)^3}{6} \le (L - 1) + \frac{L - 1}{7} = \frac{8}{7}(L - 1) \le \frac{20}{7} t^2 - \frac{4}{7} < 3 t^2.$$
Finally, to simplify $B'$: using the hypothesis $\lambda \le B$ together with $B \ge 12$ ($4 \le B/3$) and $t \ge 1$, we have $2\lambda + 4 \le \frac{7}{3} B < 3 B$ and $A_{\exp} = N B + 3 N t \lambda + 6 N \lambda \le 3 t^2 B + 9 t^3 B + 18 t^2 B \le 30 t^3 B$. Therefore
$$B' \le B + 3 t E (30 t^3 B + 3 B) = (1 + 90 t^4 E + 9 t E) B \le 100 \, t^4 \, E \, B,$$
using $t^4 E \ge 11 > 1$. $\square$

---

## 3. Main Theorem ($O(\log \log s)$ Contraction & Polynomial Bit-Size Bound)

### Theorem (Affirmative Resolution of `Question \ref{questinputoutput}`)
Let $f = \sum_{m=0}^d f_m x^m \in \ZZ[x]$ satisfy the hypotheses of `Question \ref{questinputoutput}` with $s \ge 1$ and dense size $S := \sum_{m=0}^d [1 + \log_2(1 + |f_m|)]$. Then
$$\max_{1 \le i \le s} \bigl(1 + \log_2(1 + |a_i|)\bigr) \le 2^{40} S^{18}, \qquad \max_{1 \le i \le s} \bigl(1 + \log_2(1 + |\alpha_i|)\bigr) \le 2^{40} S^{18}.$$
Consequently, the output bit size $\sum_{i=1}^s [1 + \log_2(1 + |a_i|) + \log_2(1 + |\alpha_i|) + e_i]$ is bounded by $O(S^{19})$, and by `Proposition \ref{polyoutput}` of `arXiv:1607.05420`, the algorithm of `Theorem \ref{diffnodesimproved}` runs in polynomial time in the dense size $S$ of $f$.

**Proof.**
By Lemma 4, $d \ge 11$, $S \ge d + 1 \ge 12$, $s < d^{1/3}$, and $E_0 := \max_i e_i < 2d$. Let $B_0 := \lceil S \rceil \in \ZZ_{\ge 12}$; since $1 + \log_2(1 + |f_m|) \le S$, we have $1 + \max_m |f_m| \le 2^{B_0}$ and $B_0 < S + 1 \le \frac{13}{12} S$.

Apply Lemmas 5 and 6 iteratively, starting with $h_0 := f$, $s_0 := s$, $E_0 < 2d$, and $B_0$, producing sub-sums $h_0, h_1, \dots, h_T$ with $s_k$ terms, max exponent $E_k$, and coefficient bound $1 + C_k \le 2^{B_k}$, stopping at the first stage $T$ where $s_{T+1} = 0$. Note that at every stage $k \ge 0$, since $E_k \le E_0 < 2d$ and $d \ge 11$, we have $\lambda_k = \lfloor \log_2 E_k \rfloor + 1 \le \log_2(4d) < d + 1 \le B_0 \le B_k$, so Lemma 6's hypothesis $B_k \ge \lambda_k$ holds throughout.

- At Stage $0$: $B_1 \le 100 \, s_0^4 \, E_0 \, B_0 < 200 \, d^{7/3} B_0$, and every $a_i, \alpha_i$ peeled at Stage $0$ has $1 + |a_i| \le 2^{A_{\exp, 0}} \le 2^{B_1}$ and $1 + |\alpha_i| \le 2^{B_1}$.
- If $T = 0$ (which always holds for $s_0 \in \{1, 2\}$), we already have $B_1 < 200 \, d^{7/3} B_0 < 2^{40} S^{18}$.
- Otherwise $T \ge 1$. For every $1 \le k \le T$, Stage $k$ has $s_k < 1.3 \, s_{k-1}^{2/3}$, $E_k < 3 s_{k-1}^2$ (Lemma 6(1)–(2)), and $s_{k-1} \ge 3$, so Lemma 6(3) yields
  $$B_{k+1} \le 100 \, s_k^4 \, E_k \, B_k < 100 \cdot (1.3)^4 s_{k-1}^{8/3} \cdot 3 s_{k-1}^2 \, B_k < 900 \, s_{k-1}^{14/3} \, B_k.$$
  Setting $u_k := s_k / 2.2$, since $1.3^3 = 2.197 < 2.2$, $s_k < 1.3 \, s_{k-1}^{2/3}$ gives $u_k < u_{k-1}^{2/3}$, whence $u_k \le u_0^{(2/3)^k}$ and $s_k \le 2.2 \, s_0^{(2/3)^k}$ for all $k \ge 0$. (Notice also that $s_{T-1} \ge 3$ implies $s_{T-2} \ge 6$ when $T \ge 2$, because for $s_{T-2} \le 5$ Lemma 6 gives $s_{T-1} \le \bigl(\frac{6(63-1)}{7}\bigr)^{1/3} - 1 < 3$.)

  Because $s_{T-2} \ge 6$ whenever $T \ge 2$, we have $u_{T-2} \ge \frac{6}{2.2} > e$, so
  $$1 < \ln u_{T-2} \le \left(\frac{2}{3}\right)^{T - 2} \ln u_0 < \left(\frac{2}{3}\right)^{T - 2} \ln s_0 \implies T \le 2 + \frac{\ln \ln s_0}{\ln(3/2)}$$
  (which also holds trivially for $T = 1$). Multiplying the stage factors for $k = 1, \dots, T$ and using $\sum_{k=1}^T (2/3)^{k-1} < 3$ and $900 \cdot 2.2^{14/3} < 36000$:
  $$\prod_{k=1}^T \bigl(900 \, s_{k-1}^{14/3}\bigr) \le \bigl(900 \cdot 2.2^{14/3}\bigr)^T \cdot s_0^{\frac{14}{3} \cdot 3} \le 36000^T \cdot s_0^{14}.$$
  Since $\frac{\ln(36000)}{\ln(3/2)} < 26 < 27$ and $\ln s_0 < s_0$,
  $$36000^T \le 36000^2 \cdot (\ln s_0)^{26} \le 1.3 \times 10^9 \cdot s_0^{26}.$$
  Combining Stage $0$ with Stages $1, \dots, T$ and using $s_0 < d^{1/3}$ ($s_0^{40} < d^{40/3} < d^{14}$), $d < S$, $2.6 \times 10^{11} < 2^{38}$, and $B_0 \le \frac{13}{12} S$:
  $$B_{T+1} \le 200 \, d^{7/3} \cdot 1.3 \times 10^9 \cdot d^{14} \cdot B_0 \le 2.6 \times 10^{11} \cdot d^{17} \cdot B_0 < 2^{38} \cdot S^{17} \cdot \frac{13}{12} S < 2^{39} S^{18}.$$
Every $1 + |a_i|$ and $1 + |\alpha_i|$ is bounded by $2^{B_{T+1}}$, so both $1 + \log_2(1 + |a_i|)$ and $1 + \log_2(1 + |\alpha_i|)$ are at most $1 + B_{T+1} < 2^{40} S^{18}$ directly (and in fact $1 + B_{T+1} \le 2^{39} S^{18}$). Finally, since $s < S^{1/3}$ and $\max_i e_i < 2 S$, the total output bit size is at most $s \cdot (2^{41} S^{18} + 2 S) = O(S^{18 + 1/3}) = O(S^{19})$. $\square$
