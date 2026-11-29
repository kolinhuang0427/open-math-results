# Proof: Non-Minimality of Lee's Even-Degree Waring Decomposition, Sharpened Bounds, and Exact Ranks of $\sigma_{4,5}$ and $\sigma_{4,6}$

## 1. Setup and Notation

Let $\mathbb{K} \in \{\mathbb{Q}, \mathbb{R}, \mathbb{C}\}$. For integers $0 \le d \le n$, let $\sigma_{d,n}(x_0, \dots, x_{n-1}) \in \mathbb{K}[x_0, \dots, x_{n-1}]_d$ denote the degree-$d$ elementary symmetric polynomial in $n$ variables. Its **Waring rank** over $\mathbb{K}$, denoted $\operatorname{rank}_{\mathbb{K}}(\sigma_{d,n})$, is the smallest integer $r$ such that
$$\sigma_{d,n}(x) = \sum_{j=1}^{r} c_j \, \ell_j(x)^d$$
for scalars $c_j \in \mathbb{K}$ and linear forms $\ell_j \in \mathbb{K}[x_0, \dots, x_{n-1}]_1$ (over $\mathbb{C}$, any nonzero $c_j \ell_j^d$ equals $(c_j^{1/d} \ell_j)^d$, so any $r$-term $\mathbb{Q}$-linear combination of $d$-th powers of rational linear forms gives an $r$-term Waring decomposition over $\mathbb{C}$, yielding $\operatorname{rank}_{\mathbb{C}}(F) \le \operatorname{rank}_{\mathbb{Q}}(F)$ when counting linear combinations over $\mathbb{Q}$). Throughout, we use the standard apolar action of $S = \mathbb{C}[\partial_0, \dots, \partial_{n-1}]$ on $R = \mathbb{C}[x_0, \dots, x_{n-1}]$, where $\partial_i := \frac{\partial}{\partial x_i}$ and $F^\perp := \{ g \in S : g \cdot F = 0 \}$.

In `arXiv:1508.05235v1` (`Linear Algebra Appl.` **492**, 2016, §4, Eq. `(psdec:odd)` and Corollary 4.2), Hwangrae Lee established for even $d = 2k$ and $n > d$ the upper bound $\operatorname{rank}(\sigma_{d,n}) \le \sum_{r=0}^k \binom{n}{r}$, asked whether `(psdec:odd)` is minimal (line 297), proved the lower bound $\sum_{r=0}^k \binom{n}{r} - \binom{n-1}{k}$, and conjectured via Proposition 4.3 that decomposing $\sigma_{4,5}$ with fewer than $15$ pure powers would be difficult. We resolve all three questions below.

---

## 2. Theorem 1: Asymmetric Power-Sum Identity for All Even $d = 2k \ge 4$, $n \ge 2k+1$

**Theorem 1.** *Let $k \ge 2$ and $n \ge 2k + 1$, and set $m := n - 1 \ge 2k$. Relabel the $n$ variables as $x_0, x_1, \dots, x_m$, and for each subset $I \subseteq [m] := \{1, \dots, m\}$ define $L_I(x_1, \dots, x_m) := \sum_{i=1}^{m} (-1)^{[i \in I]} x_i$. Define*
$$F_{k,n}(x_0, x_1, \dots, x_m) := \sum_{w=0}^{k} (-1)^{w+k} \binom{n-k-w}{k-w} \sum_{\substack{I \subseteq [m] \\ |I| = w}} (2x_0 + L_I)^{2k} + \sum_{j=0}^{k-2} (-1)^{k+j+1} \binom{n-k-2-j}{k-2-j} \sum_{\substack{J \subseteq [m] \\ |J| = j}} (2x_0 - L_J)^{2k}.$$
*Then:*
1. *$F_{k,n} = (-1)^k 2^{2k} (2k)! \cdot \sigma_{2k, n}$ identically in $\mathbb{Q}[x_0, x_1, \dots, x_m]$.*
2. *The number of distinct projective linear forms appearing in $F_{k,n}$ is*
   $$N_{k,n} := \sum_{r=0}^{k} \binom{n-1}{r} + \sum_{r=0}^{k-2} \binom{n-1}{r} = \sum_{r=0}^{k} \binom{n}{r} - \binom{n-1}{k-1}.$$
   *Consequently, over $\mathbb{C}$ (and as a $\mathbb{Q}$-linear combination of $2k$-th powers of rational linear forms),*
   $$\operatorname{rank}_{\mathbb{C}}(\sigma_{2k, n}) \le \sum_{r=0}^{k} \binom{n}{r} - \binom{n-1}{k-1},$$
   *which strictly improves Lee's `(psdec:odd)` upper bound $\sum_{r=0}^k \binom{n}{r}$ by $\binom{n-1}{k-1} = \Omega(n^{k-1})$ summands for every even $d = 2k \ge 4$ and $n > d$. In particular, Lee's decomposition `(psdec:odd)` is never minimal for any $d = 2k \ge 4$, $n > d$.*

### Proof of Theorem 1

**Counting distinct linear forms.** In the first sum there are $\sum_{w=0}^k \binom{m}{w} = \sum_{w=0}^k \binom{n-1}{w}$ forms $2x_0 + L_I$, each having $x_0$-coefficient $2$ and exactly $w \le k$ coordinates among $x_1, \dots, x_m$ with coefficient $-1$. In the second sum there are $\sum_{j=0}^{k-2} \binom{m}{j} = \sum_{j=0}^{k-2} \binom{n-1}{j}$ forms $2x_0 - L_J$, each having $x_0$-coefficient $2$ and exactly $m - j \ge 2k - (k - 2) = k + 2 > k$ coordinates among $x_1, \dots, x_m$ with coefficient $-1$. Since all forms share $x_0$-coefficient $2 \neq 0$, no two forms are scalar multiples of each other, so all
$$\sum_{r=0}^{k}\binom{n-1}{r} + \sum_{r=0}^{k-2}\binom{n-1}{r} = \binom{n-1}{0} + \sum_{r=1}^{k}\binom{n-1}{r} + \sum_{r=1}^{k-1}\binom{n-1}{r-1} = \sum_{r=0}^{k}\binom{n}{r} - \binom{n-1}{k-1}$$
linear forms are pairwise projectively distinct. (Also all binomial coefficients in $F_{k,n}$ are nonnegative since $n - k - w \ge (2k+1) - 2k = 1$ for $w \le k$ and $n - k - 2 - j \ge (2k+1) - 2k = 1$ for $j \le k-2$.)

**Monomial coefficient extraction.** Fix any degree-$2k$ monomial $M = x_0^{2k-s} x_1^{e_1} \cdots x_m^{e_m}$ with $0 \le s \le 2k$ and $\sum_{i=1}^m e_i = s$. Define $P := \{ i \in [m] : e_i \text{ is odd} \}$ and $p := |P|$. Notice that $0 \le p \le s \le 2k$ and $p \equiv s \pmod 2$.

In $(2x_0 + L_I)^{2k}$, the coefficient of $M$ equals
$$\frac{(2k)!}{(2k-s)! \, e_1! \cdots e_m!} \, 2^{2k-s} \prod_{i=1}^{m} (-1)^{[i \in I] e_i} = \frac{(2k)!}{(2k-s)! \, e_1! \cdots e_m!} \, 2^{2k-s} (-1)^{|I \cap P|}.$$
Summing over all $I \subseteq [m]$ with $|I| = w$ gives the coefficient $[z^w]\big((1-z)^p(1+z)^{m-p}\big)$ for $\sum_{|I|=w} (-1)^{|I \cap P|}$. Similarly, in $(2x_0 - L_J)^{2k}$, the coefficient of $M$ acquires an additional factor $(-1)^s = (-1)^p$, so summing over $|J| = j$ gives $(-1)^p [z^j]\big((1-z)^p(1+z)^{m-p}\big)$. Hence the coefficient of $M$ in $F_{k,n}$ equals
$$\frac{(2k)!}{(2k-s)! \, e_1! \cdots e_m!} \, 2^{2k-s} \cdot C_{k,m}(p),$$
where (substituting $n = m + 1$)
$$C_{k,m}(p) := \sum_{w=0}^{k} (-1)^{w+k} \binom{m+1-k-w}{k-w} [z^w](1-z)^p(1+z)^{m-p} + (-1)^p \sum_{j=0}^{k-2} (-1)^{k+j+1} \binom{m-1-k-j}{k-2-j} [z^j](1-z)^p(1+z)^{m-p}.$$

Set $a := m + 2 - 2k \ge 2$ (as $m \ge 2k$). Recall $\binom{-a}{r} = (-1)^r \binom{a+r-1}{r} = [z^r](1+z)^{-a}$.
- With $r = k - w$, we have $(-1)^{w+k} = (-1)^{k-w}$ and $a + (k-w) - 1 = m + 1 - k - w$, so $(-1)^{w+k}\binom{m+1-k-w}{k-w} = [z^{k-w}](1+z)^{-a}$.
- With $r = k - 2 - j$, we have $(-1)^{k+j+1} = -(-1)^{k-2-j}$ and $a + (k-2-j) - 1 = m - 1 - k - j$, so $(-1)^{k+j+1}\binom{m-1-k-j}{k-2-j} = -[z^{k-2-j}](1+z)^{-a}$.

By polynomial convolution, multiplying $(1-z)^p(1+z)^{m-p}$ by $(1+z)^{-a} = (1+z)^{-(m+2-2k)}$ yields the rational function $R_p(z) := (1-z)^p (1+z)^{2k-2-p} \in \mathbb{Q}[[z]]$, and therefore for every $p \in \{0, 1, \dots, 2k\}$,
$$C_{k,m}(p) = [z^k] R_p(z) - (-1)^p [z^{k-2}] R_p(z).$$

We evaluate $C_{k,m}(p)$ in three cases:

1. **Non-squarefree monomials ($0 \le p \le 2k - 2$).** Every non-squarefree monomial $M$ either has $e_0 = 2k - s \ge 2$ (so $p \le s \le 2k - 2$) or has $e_i \ge 2$ for some $i \ge 1$ (so $p \le s - 2 \le 2k - 2$). For $0 \le p \le 2k - 2$, $R_p(z) = (1-z)^p(1+z)^{2k-2-p}$ is a polynomial of degree $2k - 2$ satisfying the palindromic/anti-palindromic identity
   $$z^{2k-2} R_p(1/z) = (z-1)^p (z+1)^{2k-2-p} = (-1)^p R_p(z).$$
   Comparing coefficients of $z^k$ and $z^{2k-2-k} = z^{k-2}$ yields $[z^k]R_p(z) = (-1)^p [z^{k-2}] R_p(z)$, hence $C_{k,m}(p) = 0$. Every non-squarefree monomial vanishes identically in $F_{k,n}$.

2. **Squarefree monomials divisible by $x_0$ ($p = 2k - 1$).** Here $s = 2k - 1$, $2k - s = 1$, $e_1 = \dots = e_m \in \{0,1\}$, and $R_{2k-1}(z) = \frac{(1-z)^{2k-1}}{1+z}$. Expanding $\frac{1}{1+z} = \sum_{t \ge 0} (-1)^t z^t$ gives
   $$[z^r] R_{2k-1}(z) = \sum_{j=0}^{r} (-1)^j \binom{2k-1}{j} (-1)^{r-j} = (-1)^r \sum_{j=0}^{r} \binom{2k-1}{j}.$$
   Since $(-1)^k = (-1)^{k-2}$ and $(-1)^{2k-1} = -1$, we obtain
   $$C_{k,m}(2k-1) = (-1)^k \left( \sum_{j=0}^{k} \binom{2k-1}{j} + \sum_{j=0}^{k-2} \binom{2k-1}{j} \right) = (-1)^k \left( \sum_{j=0}^{k} \binom{2k-1}{j} + \sum_{j=k+1}^{2k-1} \binom{2k-1}{j} \right) = (-1)^k 2^{2k-1},$$
   using $\binom{2k-1}{j} = \binom{2k-1}{2k-1-j}$ in the second sum. Since $2^{2k-s} = 2^1 = 2$ and all multinomial factorials equal $1$, the coefficient of $M = x_0 \prod_{i \in P} x_i$ in $F_{k,n}$ is $2(2k)! \cdot (-1)^k 2^{2k-1} = (-1)^k 2^{2k} (2k)!$.

3. **Squarefree monomials not divisible by $x_0$ ($p = 2k$).** Here $s = 2k$, $2k - s = 0$, $M = \prod_{i \in P} x_i$, and $R_{2k}(z) = \frac{(1-z)^{2k}}{(1+z)^2}$. Expanding $\frac{1}{(1+z)^2} = \sum_{t \ge 0} (-1)^t (t+1) z^t$ gives
   $$[z^r] R_{2k}(z) = \sum_{j=0}^{r} (-1)^j \binom{2k}{j} (-1)^{r-j} (r - j + 1) = (-1)^r \sum_{j=0}^{r} (r - j + 1) \binom{2k}{j}.$$
   Since $(-1)^k = (-1)^{k-2}$ and $(-1)^{2k} = 1$, subtracting $r = k - 2$ from $r = k$ telescopes the weights:
   $$C_{k,m}(2k) = (-1)^k \left( \binom{2k}{k} + 2\binom{2k}{k-1} + 2 \sum_{j=0}^{k-2} \binom{2k}{j} \right) = (-1)^k \left( \binom{2k}{k} + 2 \sum_{j=0}^{k-1} \binom{2k}{j} \right) = (-1)^k \sum_{j=0}^{2k} \binom{2k}{j} = (-1)^k 2^{2k}.$$
   Since $2^{2k-s} = 1$, the coefficient of $M = \prod_{i \in P} x_i$ in $F_{k,n}$ is $(2k)! \cdot (-1)^k 2^{2k} = (-1)^k 2^{2k} (2k)!$.

Both classes of squarefree degree-$2k$ monomials receive the identical nonzero coefficient $(-1)^k 2^{2k} (2k)!$, while all non-squarefree monomials vanish. Thus $F_{k,n} = (-1)^k 2^{2k} (2k)! \cdot \sigma_{2k, n}$. $\blacksquare$

---

## 3. Theorem 2: Self-Contained Lower Bound and Tight Quartic Window ($d = 4$)

We first give a short, self-contained proof of the full-rank Kneser disjointness lemma (Lee Lemma 2.3 / Gottlieb 1966) and then prove the general $+1$ lower bound over $\mathbb{C}$.

**Lemma 2.1 (Kneser Disjointness Invertibility).** *For integers $k \ge 1$ and $n \ge 2k$, let $D_k^n$ be the $\binom{n}{k} \times \binom{n}{k}$ binary matrix indexed by $k$-subsets of $\{0, \dots, n-1\}$ with $(D_k^n)_{S, J} = \mathbf{1}[S \cap J = \emptyset]$. Then $D_k^n$ is invertible over $\mathbb{Q}$ (and $\mathbb{C}$).*

*Proof.* For each $0 \le r \le k$ and each $R \in \binom{\{0,\dots,n-1\}}{r}$, define the row vector $u_R \in \mathbb{Q}^{\binom{n}{k}}$ by $u_R(J) := \mathbf{1}[R \cap J = \emptyset]$. Summing rows $S$ of $D_k^n$ over all $k$-subsets $S \supseteq R$ yields
$$\sum_{\substack{|S|=k \\ R \subseteq S}} (D_k^n)_{S, J} = \mathbf{1}[R \cap J = \emptyset] \cdot \binom{n - k - r}{k - r},$$
because if $R \cap J = \emptyset$ then $S \setminus R$ ranges over all $(k-r)$-subsets of the $(n-k-r)$-element complement $\{0,\dots,n-1\} \setminus (R \cup J)$, and since $n \ge 2k$ we have $n - k - r \ge k - r \ge 0$, so $\binom{n-k-r}{k-r} \ge 1$. Hence every $u_R$ lies in $\operatorname{rowspan}(D_k^n)$. Finally, for every $T \in \binom{\{0,\dots,n-1\}}{k}$ and every $k$-subset $J$,
$$\mathbf{1}[T = J] = \mathbf{1}[T \subseteq J] = \prod_{t \in T} \big(1 - \mathbf{1}[\{t\} \cap J = \emptyset]\big) = \sum_{S \subseteq T} (-1)^{|S|} \mathbf{1}[S \cap J = \emptyset] = \sum_{S \subseteq T} (-1)^{|S|} u_S(J).$$
Thus every standard basis row vector $e_T$ lies in $\operatorname{rowspan}(D_k^n)$, proving $\operatorname{rank}(D_k^n) = \binom{n}{k}$. $\blacksquare$

**Lemma 2.2 (Middle-Degree Apolar Ideal of $\sigma_{2k, n}$).** *For all $k \ge 1$ and $n \ge 2k$,*
$$(\sigma_{2k,n})^\perp_k = \operatorname{span}_{\mathbb{C}}\!\big\{ \text{all non-squarefree monomials of degree } k \text{ in } \partial_0, \dots, \partial_{n-1} \big\} = \langle \partial_0^2, \dots, \partial_{n-1}^2 \rangle_k,$$
*and consequently $\operatorname{Hilb}(S/(\sigma_{2k,n})^\perp, k) = \binom{n}{k}$ and $\dim_{\mathbb{C}} (\sigma_{2k,n})^\perp_k = \binom{n+k-1}{k} - \binom{n}{k}$.*

*Proof.* Because $\sigma_{2k,n}$ is multilinear (squarefree in every variable), any differential monomial $\partial^\alpha$ having $\alpha_i \ge 2$ for some $i$ satisfies $\partial^\alpha \sigma_{2k,n} = 0$, so $\langle \partial_0^2, \dots, \partial_{n-1}^2 \rangle_k \subseteq (\sigma_{2k,n})^\perp_k$. Conversely, on the complementary subspace spanned by the $\binom{n}{k}$ squarefree differential monomials $\partial_S := \prod_{i \in S} \partial_i$ ($|S| = k$), the polynomial $\partial_S \sigma_{2k,n} = \sigma_{k, n-k}(\hat{x}_S)$ has coefficient $1$ on $\prod_{j \in J} x_j$ iff $S \cap J = \emptyset$ (and $0$ otherwise). Thus the matrix pairing $\{\partial_S : |S|=k\}$ with squarefree degree-$k$ monomials $\{\prod_{j \in J} x_j : |J|=k\}$ is literally $D_k^n$, which is invertible by Lemma 2.1. Hence no nontrivial linear combination of squarefree $\partial_S$ annihilates $\sigma_{2k,n}$. $\blacksquare$

**Theorem 2 (General Even-Degree $+1$ Lower Bound and Tight $d = 4$ Bracket).** *For all $k \ge 2$ and $n \ge 2k$,*
$$\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n}) \ge \binom{n}{k} + 1.$$
*Combined with Theorem 1 ($k = 2$), for every $n \ge 5$,*
$$\binom{n}{2} + 1 \le \operatorname{rank}_{\mathbb{C}}(\sigma_{4,n}) \le \binom{n}{2} + 2.$$

*Proof.* Suppose for contradiction that $\sigma_{2k,n} = \sum_{j=1}^{r} \ell_j^{2k}$ with $r \le \binom{n}{k}$. Let $Z = \{[\ell_1], \dots, [\ell_r]\} \subseteq \mathbb{P}(S_1) \cong \mathbb{P}^{n-1}(\mathbb{C})$ be the set of $|Z| \le r$ projective points, and let $I(Z)_k \subseteq S_k$ be the space of degree-$k$ forms vanishing on $Z$. By the Apolarity Lemma (`arXiv:1508.05235` §3), $I(Z)_k \subseteq (\sigma_{2k,n})^\perp_k$. On the other hand, vanishing at $|Z| \le \binom{n}{k}$ points imposes at most $\binom{n}{k}$ linear constraints on $S_k$, so
$$\dim_{\mathbb{C}} I(Z)_k \ge \dim_{\mathbb{C}} S_k - |Z| \ge \binom{n+k-1}{k} - \binom{n}{k} = \dim_{\mathbb{C}} (\sigma_{2k,n})^\perp_k.$$
Hence $I(Z)_k = (\sigma_{2k,n})^\perp_k$. By Lemma 2.2, $\partial_i^k \in (\sigma_{2k,n})^\perp_k = I(Z)_k$ (since $k \ge 2$) for every $i = 0, \dots, n-1$. Thus every point $p = [p_0 : \dots : p_{n-1}] \in Z$ satisfies $p_i^k = 0$ for all $i$, forcing $p_0 = \dots = p_{n-1} = 0$, so $Z = \emptyset$ and $\sigma_{2k,n} = 0$, a contradiction. Therefore $r \ge \binom{n}{k} + 1$. (Lee [`1508.05235v1`, L305] observed the special case $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) \ge 11$ via $x_1^2,\dots,x_5^2 \in (\sigma_{4,5})^\perp$; Theorem 2 establishes $\binom{n}{k} + 1$ uniformly for all $k \ge 2$ and $n \ge 2k$.) Setting $k = 2$ and combining with Theorem 1 ($\sum_{r=0}^2 \binom{n}{r} - \binom{n-1}{1} = (1 + n + \binom{n}{2}) - (n - 1) = \binom{n}{2} + 2$) yields $\binom{n}{2} + 1 \le \operatorname{rank}_{\mathbb{C}}(\sigma_{4,n}) \le \binom{n}{2} + 2$ for all $n \ge 5$. $\blacksquare$

---

## 4. Theorem 3: Exact Ranks $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = 12$ and $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = 17$

**Lemma 4.1 (Quadric Collapse onto a Scaled Sign Hypercube for $d = 4$, $n \ge 5$).** *Suppose $n \ge 5$ and $\sigma_{4,n} = \sum_{p \in Z} c_p \ell_p^4$ is a Waring decomposition over $\mathbb{C}$ with $|Z| \le \binom{n}{2} + 1$. Then there exist nonzero scalars $\alpha_0, \dots, \alpha_{n-1} \in \mathbb{C}^\times$ such that every point $p \in Z$ is of the form $[\alpha_0 : s_1 \alpha_1 : \dots : s_{n-1} \alpha_{n-1}]$ for some $s = (s_1, \dots, s_{n-1}) \in \{\pm 1\}^{n-1}$.*

*Proof.* By Lemma 2.2 ($k = 2$), $(\sigma_{4,n})^\perp_2 = \operatorname{span}_{\mathbb{C}}(\partial_0^2, \dots, \partial_{n-1}^2)$ has dimension $n$. By the Apolarity Lemma, $I(Z)_2 \subseteq (\sigma_{4,n})^\perp_2$, and since $|Z| \le \binom{n}{2} + 1$,
$$\dim_{\mathbb{C}} I(Z)_2 \ge \dim_{\mathbb{C}} S_2 - |Z| \ge \binom{n+1}{2} - \left(\binom{n}{2} + 1\right) = n - 1.$$
Identify $(\sigma_{4,n})^\perp_2$ with linear forms in the squared coordinates $u_i := x_i^2$ ($i = 0, \dots, n-1$). A subspace of dimension $\ge n - 1$ inside $\mathbb{C}^n$ has common zero locus $W \subseteq \mathbb{C}^n$ of dimension $\le 1$; since $Z \neq \emptyset$, $\dim W = 1$, so $W = \mathbb{C} \cdot (a_0, \dots, a_{n-1})$ for a nonzero tuple $(a_0, \dots, a_{n-1}) \in \mathbb{C}^n \setminus \{0\}$. Choosing $\alpha_i \in \mathbb{C}$ with $\alpha_i^2 = a_i$, every $p = [p_0 : \dots : p_{n-1}] \in Z$ satisfies $(p_0^2, \dots, p_{n-1}^2) \in \mathbb{C} \cdot (\alpha_0^2, \dots, \alpha_{n-1}^2)$, so up to scalar multiple $p_i \in \{+\alpha_i, -\alpha_i\}$ for all $i$. If $\alpha_i = 0$ for some $i$, then every $\ell_p$ has zero coefficient on $x_i$, implying $\partial_i \sigma_{4,n} = 0$, contradicting $\partial_i \sigma_{4,n} = \sigma_{3,n-1}(\hat{x}_i) \neq 0$. Thus every $\alpha_i \in \mathbb{C}^\times$, and normalizing the $0$-th coordinate of each $p \in Z$ to $\alpha_0$ places $Z \subseteq \{[\alpha_0 : s_1 \alpha_1 : \dots : s_{n-1}\alpha_{n-1}] : s \in \{\pm 1\}^{n-1}\}$. $\blacksquare$

### Part A: Exact Settlement of $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) = 12$

By Theorem 1 ($k = 2, n = 5$), $F_{2,5}$ uses $\binom{5}{2} + 2 = 12$ rational linear forms ($1 + 4 + 6$ forms $2x_0 + L_I$ with $|I| \le 2$ and $1$ form $2x_0 - L_\emptyset$) satisfying $F_{2,5} = 384 \cdot \sigma_{4,5}$, so $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) \le \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) \le 12$. Explicitly:
$$384 \cdot \sigma_{4,5}(x_0, \dots, x_4) = 3(2x_0 + L_\emptyset)^4 - 2\sum_{|I|=1}(2x_0 + L_I)^4 + \sum_{|I|=2}(2x_0 + L_I)^4 - (2x_0 - L_\emptyset)^4.$$

For the matching lower bound $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) \ge 12$, suppose $\sigma_{4,5}$ admits an $11$-term decomposition over $\mathbb{C}$ with support $Z$. By Lemma 4.1, there exist $\alpha_0, \dots, \alpha_4 \in \mathbb{C}^\times$ such that $Z$ maps, under the invertible diagonal change of variables $y_i := \alpha_i x_i$, to a subset $S_0 \subseteq \{ (1, s_1, s_2, s_3, s_4) : s \in \{\pm 1\}^4 \}$ of $11$ out of $16$ points, while $\sigma_{4,5}(x)$ becomes
$$\tilde{F}(y) := \sigma_{4,5}(\alpha_0^{-1} y_0, \dots, \alpha_4^{-1} y_4) = \sum_{k=0}^{4} w_k \prod_{j \neq k} y_j, \qquad w_k := \prod_{j \neq k} \alpha_j^{-1} \in \mathbb{C}^\times.$$
In particular, $\tilde{F}(y)$ lies in the $\mathbb{C}$-span of $\{ (y_0 + \sum_{j=1}^4 s_j y_j)^4 : (1, s) \in S_0 \}$ with **all five** squarefree quartic coefficients $w_0, \dots, w_4$ nonzero and all $65$ non-squarefree quartic monomial coefficients equal to zero. Since the polynomial-evaluation matrix $A \in \mathbb{Q}^{70 \times 16}$ (mapping weights on the $16$ hypercube forms to the $70$ degree-$4$ monomials of $\mathbb{Q}[y_0, \dots, y_4]_4$) has entries in $\mathbb{Z}$, a subset $S_0$ of size $11$ supports some $\mathbb{C}$-solution with $(w_0,\dots,w_4) \in (\mathbb{C}^\times)^5$ if and only if the $65 \times 11$ non-squarefree submatrix $A_{\mathrm{non}}[, S_0]$ has a nonzero $\mathbb{C}$-nullspace $K_{\mathbb{C}} = K_{\mathbb{Q}} \otimes_{\mathbb{Q}} \mathbb{C}$ not contained in the finite union of the five coordinate hyperplanes $\bigcup_{k=0}^4 \{ v \in K_{\mathbb{C}} : (A_{\mathrm{sf}}[, S_0] v)_k = 0 \}$. Over the infinite field $\mathbb{C}$ (by prime avoidance for linear subspaces), a vector subspace is covered by finitely many hyperplanes if and only if at least one of those linear functionals vanishes identically on $K_{\mathbb{C}}$, i.e., vanishes on every vector of a $\mathbb{Q}$-basis of $K_{\mathbb{Q}} = \ker_{\mathbb{Q}} A_{\mathrm{non}}[, S_0]$. Exhaustive exact $\mathbb{Q}$-linear algebra over all $\binom{16}{11} = 4{,}368$ subsets (verified in `verify.py` Suite 3) proves that for every $11$-subset $S_0$, every vector $v \in \ker A_{\mathrm{non}}[, S_0]$ satisfies $(A_{\mathrm{sf}}[, S_0] v)_k = 0$ for at least one $k \in \{0,\dots,4\}$ (in fact $\ker A_{\mathrm{non}}[, S_0] = \{0\}$ for nearly all subsets, and for the remainder at least one squarefree coordinate vanishes identically on $\ker$). Thus no $11$-term $\mathbb{C}$-decomposition exists, establishing $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) = 12$.

### Part B: Exact Settlement of $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) = 17$

By Theorem 1 ($k = 2, n = 6$), $F_{2,6}$ uses $\binom{6}{2} + 2 = 17$ rational linear forms satisfying $F_{2,6} = 384 \cdot \sigma_{4,6}$, so $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) \le \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) \le 17$. (Incidentally, even the symmetric $\pm 1$ hypercube $\{ (1, s) : s \in \{\pm 1\}^5 \}$ contains a $17$-term rational decomposition of $\sigma_{4,6}$!)

For the matching lower bound $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) \ge 17$, suppose $\sigma_{4,6}$ admits a $16$-term decomposition over $\mathbb{C}$ with support $Z$. By Lemma 4.1 ($n = 6$), there exist $\alpha_0, \dots, \alpha_5 \in \mathbb{C}^\times$ such that under $y_i := \alpha_i x_i$, the target becomes
$$\tilde{F}(y) = \sum_{0 \le i < j < k < \ell \le 5} \beta_i \beta_j \beta_k \beta_\ell \, y_i y_j y_k y_\ell, \qquad \beta_i := \alpha_i^{-1} \in \mathbb{C}^\times,$$
and $\tilde{F}(y) = \sum_{s \in \{\pm 1\}^5} w(s) \left(y_0 + \sum_{a=1}^5 s_a y_a\right)^4$ for a weight vector $w : \{\pm 1\}^5 \to \mathbb{C}$ with $|\operatorname{supp}(w)| \le 16$.

**Step 1: Walsh–Hadamard formula for $w(s)$.** Expand $w$ in the orthogonal Walsh basis $\chi_A(s) := \prod_{a \in A} s_a$ ($A \subseteq [5] := \{1,2,3,4,5\}$) via $w(s) = \sum_{A \subseteq [5]} \hat{w}(A) \chi_A(s)$, where $\sum_{s \in \{\pm 1\}^5} \chi_A(s) \chi_B(s) = 32 \cdot \mathbf{1}[A = B]$. In the expansion of $\sum_{s \in \{\pm 1\}^5} w(s) (y_0 + \sum_{a=1}^5 s_a y_a)^4$, the coefficient of any monomial $y_0^{e_0} y_1^{e_1} \cdots y_5^{e_5}$ ($\sum e_i = 4$) equals $32 \cdot \frac{4!}{e_0!\cdots e_5!} \hat{w}(O(e))$, where $O(e) := \{a \in [5] : e_a \text{ is odd}\}$. Comparing monomials against $\tilde{F}(y)$:
- Matching $y_0^4$ ($O = \emptyset$), $y_0^3 y_a$ ($O = \{a\}$), and $y_0^2 y_a y_b$ ($O = \{a,b\}$) forces $\hat{w}(A) = 0$ for all $|A| \le 2$.
- Matching $y_0 \prod_{j \in S} y_j$ for each $3$-subset $S \subset [5]$ (where $[5] \setminus S = \{a,b\}$) gives $32 \cdot 24 \, \hat{w}(S) = \beta_0 \prod_{j \in S} \beta_j = \Pi \cdot \alpha_a \alpha_b$, where $\Pi := \prod_{r=0}^5 \beta_r \in \mathbb{C}^\times$.
- Matching $\prod_{j \in S} y_j$ for each $4$-subset $S \subset [5]$ (where $[5] \setminus S = \{a\}$) gives $32 \cdot 24 \, \hat{w}(S) = \prod_{j \in S} \beta_j = \Pi \cdot \alpha_0 \alpha_a$.
- Only $\hat{w}([5]) =: \frac{\Pi}{768} \tau$ ($\tau \in \mathbb{C}$) is unconstrained.

Define $\tilde{w}(s) := \frac{768}{\Pi} \chi_{[5]}(s) w(s)$. Since $\frac{768}{\Pi} \chi_{[5]}(s) \neq 0$ for all $s$, we have $w(s) = 0 \iff \tilde{w}(s) = 0$. Using $\chi_{[5]}(s) \chi_S(s) = \chi_{[5] \setminus S}(s)$ and $s_a^2 = 1$,
$$\tilde{w}(s) = \tau + \alpha_0 \sum_{a=1}^{5} \alpha_a s_a + \sum_{1 \le a < b \le 5} \alpha_a \alpha_b s_a s_b = \frac{1}{2} \left[ \left(\alpha_0 + \sum_{a=1}^{5} \alpha_a s_a\right)^2 - C \right],$$
where $C := \alpha_0^2 + \sum_{a=1}^5 \alpha_a^2 - 2\tau \in \mathbb{C}$. Choosing $r \in \mathbb{C}$ with $r^2 = C$, it follows that $w(s) = 0$ if and only if $\sum_{a=1}^5 \alpha_a s_a \in \{c_1, c_2\}$, where $c_1 := -\alpha_0 + r$ and $c_2 := -\alpha_0 - r$. Crucially,
$$c_1 + c_2 = -2\alpha_0 \neq 0.$$

**Step 2: Projection from $\mathbb{C}$ to $\mathbb{R}$.** Since $|\operatorname{supp}(w)| \le 16$, the set $Z_0 := \{ s \in \{\pm 1\}^5 : w(s) = 0 \}$ has size $|Z_0| \ge 32 - 16 = 16$. For each $a \in \{0, 1, \dots, 5\}$, $\alpha_a \neq 0$, so the linear equation $\operatorname{Re}(\alpha_a) + t \operatorname{Im}(\alpha_a) = 0$ has at most one solution $t \in \mathbb{R}$. Pick $t \in \mathbb{R}$ avoiding these at most six roots and define the $\mathbb{R}$-linear functional $\pi(z) := \operatorname{Re}(z) + t \operatorname{Im}(z)$ together with real weights $d_a := \pi(\alpha_a) \in \mathbb{R}^\times$ ($a = 0, \dots, 5$) and $c'_1 := \pi(c_1), c'_2 := \pi(c_2) \in \mathbb{R}$. Then $c'_1 + c'_2 = -2 d_0 \neq 0$, and every $s \in Z_0$ satisfies $\sum_{a=1}^5 d_a s_a \in \{c'_1, c'_2\}$.

**Step 3: Two asymmetric hyperplanes on $\{\pm 1\}^5$ contain at most $15$ vertices.** Relabeling $s_a \mapsto -s_a$ and permuting indices $1, \dots, 5$ if necessary (which preserves $\{\pm 1\}^5$), and negating $(d, c'_1, c'_2)$ if necessary so that $c'_1 + c'_2 > 0$ with $c'_1 \ge c'_2$, we have $c'_1 > -c'_2$ and $c'_1 \ge c'_2$, hence
$$0 < d_1 \le d_2 \le d_3 \le d_4 \le d_5, \qquad c'_1 \ge |c'_2| \ge 0 \quad \text{(in particular } c'_1 > 0\text{)}.$$
Let $\mathcal{H}(c) := \{ s \in \{\pm 1\}^5 : \sum_{a=1}^5 d_a s_a = c \}$. If $c'_1 = c'_2$ then $|Z_0| = |\mathcal{H}(c'_1)| \le 10$ by Sperner's theorem on $2^{[5]}$, so assume $c'_1 > c'_2$, which together with $c'_1 > -c'_2$ implies $c'_1 > |c'_2| \ge 0$, and $|Z_0| \le |\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)|$. Partition any $\mathcal{H}(c)$ according to $s_5 = +1$ and $s_5 = -1$ into $A^+(c) := \{ s' \in \{\pm 1\}^4 : \sum_{a=1}^4 d_a s'_a = c - d_5 \}$ and $A^-(c) := \{ s' \in \{\pm 1\}^4 : \sum_{a=1}^4 d_a s'_a = c + d_5 \}$:

- *Case 1: $d_1 = d_2 = d_3 = d_4 = d_5$.* Scaling to $d_a = 1$, $\sum_{a=1}^5 s_a$ takes values $\{-5, -3, -1, 1, 3, 5\}$ with multiplicities $1, 5, 10, 10, 5, 1$. If at most one of $\mathcal{H}(c'_1), \mathcal{H}(c'_2)$ is nonempty, then $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 10 \le 15$. If **both** $c'_1$ and $c'_2$ are attained, then $|c'_2| \ge 1$ (since no sum has absolute value $< 1$), so $c'_1 > |c'_2| \ge 1$ forces $c'_1 \in \{3, 5\}$, giving $|\mathcal{H}(c'_1)| \le 5$ and $|\mathcal{H}(c'_2)| \le 10$, hence $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 15$.
- *Case 2: $d_1 = d_2 = d_3 = d_4 < d_5$.* Scaling to $d_1 = \dots = d_4 = 1$ and $\lambda := d_5 > 1$, $\sum_{a=1}^4 s'_a$ takes values $\{-4, -2, 0, 2, 4\}$ with counts $1, 4, 6, 4, 1$. For any $c \in \mathbb{R}$, at most one of $c \pm \lambda$ can be $0$; if one is $0$, the other has absolute value $2\lambda > 2$, giving count $\le 1$ (`4`) and $|\mathcal{H}(c)| \le 6 + 1 = 7$; otherwise both counts lie in $\{0, 1, 4\}$ so $|\mathcal{H}(c)| \le 8$. Moreover, for $c'_1 > 0$, we cannot have both $|A^+(c'_1)| = 4$ and $|A^-(c'_1)| = 4$: since $c'_1 + \lambda > c'_1 - \lambda$ and $c'_1 + \lambda > \lambda > 1$, having both counts equal to $4$ would require $c'_1 + \lambda = 2$ and $c'_1 - \lambda = -2$, forcing $c'_1 = 0$, contradiction. Hence $|\mathcal{H}(c'_1)| \le 7$ and $|\mathcal{H}(c'_2)| \le 8$, giving $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 15$.
- *Case 3: $d_1 < d_4$.* On $\{\pm 1\}^4$, the four sums $d_1 s'_1 + d_4 s'_4$ ($s'_1, s'_4 \in \{\pm 1\}$) take four strictly distinct values $-d_1 - d_4 < d_1 - d_4 < -d_1 + d_4 < d_1 + d_4$ (since $0 < d_1 < d_4$). Hence for any fixed $(s'_2, s'_3) \in \{\pm 1\}^2$ and any target $t \in \mathbb{R}$, at most one pair $(s'_1, s'_4) \in \{\pm 1\}^2$ solves $d_1 s'_1 + d_4 s'_4 = t - d_2 s'_2 - d_3 s'_3$. Summing over the $4$ choices of $(s'_2, s'_3)$ gives $|A^+(c)| \le 4$ and $|A^-(c)| \le 4$, so $|\mathcal{H}(c'_2)| \le 8$. Furthermore, for $A^-(c'_1)$, the choice $(s'_2, s'_3) = (-1, -1)$ requires $d_1 s'_1 + d_4 s'_4 = c'_1 + d_5 + d_2 + d_3$, which is impossible because
  $$c'_1 + d_5 + d_2 + d_3 > 0 + d_4 + d_1 + 0 = d_1 + d_4 \ge d_1 s'_1 + d_4 s'_4.$$
  Thus $|A^-(c'_1)| \le 3$, yielding $|\mathcal{H}(c'_1)| = |A^+(c'_1)| + |A^-(c'_1)| \le 4 + 3 = 7$ and $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 7 + 8 = 15$.

In all cases $|Z_0| \le 15$, contradicting $|Z_0| \ge 16$. Therefore no $16$-term decomposition of $\sigma_{4,6}$ exists over $\mathbb{C}$, establishing $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) = 17$. $\blacksquare$
