# Proof of Conjecture 17 (`arXiv:1211.2039v2` / *EJC* **20**(3), #P22, 2013)

## Theorem

Let $n, i$ be integers with $0 \le i \le n/2$ and $n \ge 2$. Let $\mathcal{I}_{1,n-i} \subset \mathbb{R}^n$ be the set of all interval vectors of length $1$ or $n - i$, namely the standard basis vectors $e_1, \ldots, e_n$ together with the $i + 1$ vectors
$$a_r := \alpha_{r+1,\, r+n-i} = \sum_{q=r+1}^{r+n-i} e_q \qquad (0 \le r \le i),$$
and let $\mathcal{P} := \mathcal{P}_n(\mathcal{I}_{1,n-i}) = \operatorname{conv}(\mathcal{I}_{1,n-i})$. Let
$$\mathcal{B} := \operatorname{conv}\big(\{e_1,\ldots,e_i,\, e_{n-i+1},\ldots,e_n,\, a_0,\ldots,a_i\}\big)$$
be the base from Proposition 16.

Assume $n - i - 1 \ge 1$ (which holds for all $0 \le i \le n/2$ with $n \ge 3$, and for $i = 0, n = 2$). For each subset $S \subseteq [i] := \{1, \ldots, i\}$, define the $(n+1)$-element vertex subset
$$T_S := \{e_1, \ldots, e_{n-i}\} \cup \{e_{k+n-i} : k \in [i] \setminus S\} \cup \{a_{k-1} : k \in S\} \cup \{a_i\} \subseteq \mathcal{I}_{1,n-i},$$
and let $\widetilde{\Delta}_S := \operatorname{conv}(T_S)$ and $B_S := \operatorname{conv}(T_S \setminus \{e_{i+1},\ldots,e_{n-i}\}) \subseteq \mathcal{B}$.

Then:
1. For every $S \subseteq [i]$, $\widetilde{\Delta}_S$ is a full-dimensional $n$-simplex of normalized volume $\operatorname{vol}(\widetilde{\Delta}_S) = n - (i + 1)$.
2. The family $\{\widetilde{\Delta}_S : S \subseteq [i]\}$ is a geometric triangulation of $\mathcal{P}$ into $2^i$ $n$-simplices (their union equals $\mathcal{P}$, and for any $S, S' \subseteq [i]$, $\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'} = \operatorname{conv}(T_S \cap T_{S'})$ is a common face of both).
3. The family $\{B_S : S \subseteq [i]\}$ is a geometric triangulation of the $2i$-dimensional base $\mathcal{B}$ into $2^i$ $2i$-simplices, and for each $S \subseteq [i]$, $\widetilde{\Delta}_S$ is obtained by iteratively pyramiding the vertices $e_{i+1}, \ldots, e_{n-i}$ over $B_S$.
4. Consequently, the normalized volume of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ is
   $$\operatorname{vol}(\mathcal{P}_n(\mathcal{I}_{1,n-i})) = \sum_{S \subseteq [i]} \operatorname{vol}(\widetilde{\Delta}_S) = 2^i\big(n - (i+1)\big).$$

*(Degenerate boundary case $n = 2, i = 1$: $\mathcal{I}_{1,1} = \{e_1, e_2\}$ has dimension $1 < 2$, so its $2$-dimensional normalized volume is $0 = 2^1(2 - (1 + 1))$. Note also that if $i = 0$ and $n \ge 2$, then $[0] = \emptyset$, $T_\emptyset = \{e_1,\ldots,e_n, a_0\}$ with $a_0 = \alpha_{1,n}$, and the proof below gives a single $n$-simplex of normalized volume $n - 1 = 2^0(n-1)$. Outside the pyramidal regime $i > n/2$, Conjecture 17 does not hold: e.g. $(n,i) = (5,3)$ has $\operatorname{vol} = 7 \ne 8$, $(6,4)$ has $\operatorname{vol} = 12 \ne 16$, and $(7,4)$ has $\operatorname{vol} = 30 \ne 32$.)*

---

## Proof

Note first that $0 \le i \le n/2$ implies $i \le n - i$, so the index sets $\{1,\ldots,i\}$, $\{i+1,\ldots,n-i\}$ (possibly empty when $n = 2i$), and $\{n-i+1,\ldots,n\}$ partition $[n]$. Moreover, the sets $\{e_1,\ldots,e_n\}$ and $\{a_0,\ldots,a_i\}$ are disjoint since $n - i \ge 2$ (as $n - i - 1 \ge 1$). In particular, $|T_S| = (n - i) + (i - |S|) + |S| + 1 = n + 1$ for every $S \subseteq [i]$.

### Step 1: Normalized volume of each $\widetilde{\Delta}_S$

For any $n+1$ lattice points $v_0, \ldots, v_n \in \mathbb{Z}^n$, the normalized volume $n!\,\operatorname{Vol}_n(\operatorname{conv}(v_0,\ldots,v_n))$ equals $|\det(v_1 - v_0, \ldots, v_n - v_0)| = |\det(M)|$, where $M \in \mathbb{Z}^{(n+1)\times(n+1)}$ has rows $(v_0, 1), \ldots, (v_n, 1)$ (subtract row $0$ from rows $1,\ldots,n$ and expand along the last column).

Let $M_S$ be this $(n+1)\times(n+1)$ matrix for the set $T_S$. We reduce $M_S$ by unimodular row operations (adding integer multiples of one row to another, preserving $|\det|$):

1. For each $r \in R_S := \{k - 1 : k \in S\} \cup \{i\}$, the vector $a_r$ has $1$'s exactly in coordinates
   $$\{r+1, \ldots, r+n-i\} = \{r+1, \ldots, n-i\} \sqcup \{k + n - i : 1 \le k \le r\},$$
   because $0 \le r \le i \le n - i$ implies $r \le n - i \le r + n - i$. (The first set is empty if $r = i = n/2$; the second is empty if $r = 0$.)
   Since $e_1, \ldots, e_{n-i} \in T_S$, we subtract the row $(e_j, 1)$ for every $j \in \{r+1, \ldots, n-i\}$ from the row $(a_r, 1)$. The number of subtracted rows is $n - i - r$, so the resulting row has:
   - $0$ in columns $1, \ldots, n - i$,
   - $1$ in columns $n - i + 1, \ldots, n - i + r$ and $0$ in columns $n - i + r + 1, \ldots, n$,
   - $1 - (n - i - r) = r - (n - i - 1)$ in column $n + 1$.

2. After this step, the $n - i$ rows $(e_1, 1), \ldots, (e_{n-i}, 1)$ form the block $\begin{bmatrix} I_{n-i} & 0 & \mathbf{1} \end{bmatrix}$, while all remaining $i + 1$ rows vanish in columns $1, \ldots, n - i$. By block-triangular determinant expansion, $|\det(M_S)| = |\det(N_S)|$, where $N_S \in \mathbb{Z}^{(i+1)\times(i+1)}$ has columns indexed by $1, \ldots, i, i+1$ (corresponding to original columns $n-i+1, \ldots, n, n+1$) and rows:
   - $u_k := (e'_k;\, 1)$ for each $k \in [i] \setminus S$ (coming from $(e_{k+n-i}, 1)$), where $e'_k$ is the $k$-th standard unit vector of $\mathbb{Z}^i$, and
   - $b_r := (\mathbf{1}_{[r]};\, r - (n - i - 1))$ for each $r \in R_S$, where $\mathbf{1}_{[r]} := \sum_{m=1}^r e'_m$ (with $\mathbf{1}_{[0]} := \mathbf{0}$).

3. If $i = 0$, then $S = \emptyset$, $R_S = \{0\}$, and $N_\emptyset$ is the $1 \times 1$ matrix $[-(n - 1)]$, so $|\det(M_\emptyset)| = n - 1$.

   Assume now $i \ge 1$. Write $S = \{k_1 < k_2 < \cdots < k_p\}$ with $p = |S| \ge 0$, and list $R_S$ in strictly increasing order as
   $$0 \le r_0 < r_1 < \cdots < r_p = i,$$
   where $r_{t-1} = k_t - 1$ for $1 \le t \le p$ (note $k_p - 1 \le i - 1 < i = r_p$).
   - In reverse order $t = p, p - 1, \ldots, 1$, replace row $b_{r_t}$ by
     $$d_t := b_{r_t} - b_{r_{t-1}} = \left(\sum_{m=r_{t-1}+1}^{r_t} e'_m;\; r_t - r_{t-1}\right).$$
     In the interval $\{r_{t-1} + 1, \ldots, r_t\}$, the smallest element is $r_{t-1} + 1 = k_t \in S$, and every element $m \in \{r_{t-1} + 2, \ldots, r_t\}$ lies strictly between $k_t$ and the next element of $S$ (namely $k_{t+1} = r_t + 1$ if $t < p$, or past all of $S$ since $r_p = i$ if $t = p$). Hence $\{r_{t-1} + 2, \ldots, r_t\} \subseteq [i] \setminus S$, so $u_m$ is present as a row of $N_S$ for each such $m$. Subtracting $\sum_{m=r_{t-1}+2}^{r_t} u_m$ from $d_t$ leaves
     $$d'_t = \big(e'_{k_t};\; (r_t - r_{t-1}) - (r_t - r_{t-1} - 1)\big) = (e'_{k_t};\, 1).$$
   - For $b_{r_0}$: every $m \in \{1, \ldots, r_0\}$ satisfies $m \le r_0 < k_1$ (if $p \ge 1$) or $m \le i$ with $S = \emptyset$ (if $p = 0$). Hence $\{1, \ldots, r_0\} \subseteq [i] \setminus S$. Subtracting $\sum_{m=1}^{r_0} u_m$ from $b_{r_0}$ leaves
     $$b'_0 = \big(\mathbf{0};\; (r_0 - (n - i - 1)) - r_0\big) = \big(\mathbf{0};\; -(n - i - 1)\big).$$

   (Note that when $r_{t-1} + 2 > r_t$ or $r_0 = 0$, the corresponding sum is empty and the row is unchanged.)

4. The transformed $(i+1)\times(i+1)$ matrix has rows $\{(e'_m;\, 1) : m \in [i]\}$ (combining $\{u_m : m \in [i]\setminus S\}$ and $\{d'_t : t \in [p]\}$) together with $(\mathbf{0};\, -(n - i - 1))$. Reordering the first $i$ rows in order $m = 1, \ldots, i$ produces an upper-triangular matrix with diagonal entries $(1, \ldots, 1, -(n - i - 1))$. Thus
   $$|\det(M_S)| = |\det(N_S)| = n - i - 1 > 0.$$

Therefore every $\widetilde{\Delta}_S$ is a full-dimensional $n$-simplex in $\mathbb{R}^n$ with normalized volume $\operatorname{vol}(\widetilde{\Delta}_S) = n - (i+1)$.

---

### Step 2: Canonical representation and triangulation property

Since $T_S \subseteq \mathcal{I}_{1,n-i}$, we have $\widetilde{\Delta}_S \subseteq \mathcal{P}$ for all $S \subseteq [i]$. We prove that $\mathcal{P} = \bigcup_{S \subseteq [i]} \widetilde{\Delta}_S$ and that $\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'} = \operatorname{conv}(T_S \cap T_{S'})$ for all $S, S' \subseteq [i]$.

Write any convex combination of $\mathcal{I}_{1,n-i}$ representing a point $x = (x_1, \ldots, x_n) \in \mathcal{P}$ as
$$x = \sum_{j=1}^{n-i} \alpha_j e_j + \sum_{k=1}^{i} \beta_k e_{k+n-i} + \sum_{r=0}^{i} \gamma_r a_r,$$
where $\alpha_j, \beta_k, \gamma_r \ge 0$ and $\sum_{j=1}^{n-i} \alpha_j + \sum_{k=1}^i \beta_k + \sum_{r=0}^i \gamma_r = 1$.

Let $\mu := \sum_{r=0}^i \gamma_r$. Because each $e_q$ has coordinate sum $1$ and each $a_r$ has coordinate sum $n - i$, summing the $n$ coordinates of $x$ yields
$$\sum_{q=1}^n x_q = (1 - \mu) + (n - i)\mu = 1 + (n - i - 1)\mu.$$
Since $n - i - 1 \ge 1$, the quantity
$$\mu = \mu(x) := \frac{\sum_{q=1}^n x_q - 1}{n - i - 1}$$
is uniquely determined by $x$ (and satisfies $\mu(x) \ge 0$).

Define the partial sums $z_k := \sum_{r=0}^{k-1} \gamma_r$ for $0 \le k \le i + 1$ (with $z_0 = 0$, $z_{i+1} = \mu$, and $z_k - z_{k-1} = \gamma_{k-1} \ge 0$). Using $0 \le r \le i \le n - i$, the set of $r \in \{0,\ldots,i\}$ with $(a_r)_q = 1$ is:
- $\{0, \ldots, q-1\}$ when $1 \le q \le i$,
- $\{0, \ldots, i\}$ when $i + 1 \le q \le n - i$,
- $\{q - (n - i), \ldots, i\}$ when $n - i + 1 \le q \le n$.

Hence matching coordinates gives:
$$x_k = \alpha_k + z_k \quad (1 \le k \le i), \qquad x_j = \alpha_j + \mu \quad (i + 1 \le j \le n - i), \qquad x_{k+n-i} = \beta_k + (\mu - z_k) \quad (1 \le k \le i). \tag{$\ast$}$$

Now define for any $x \in \mathcal{P}$ the canonical sequence $z^*(x) = (z^*_0, z^*_1, \ldots, z^*_{i+1})$ recursively by
$$z^*_0 := 0, \qquad z^*_k := \max\!\big(z^*_{k-1},\, \mu(x) - x_{k+n-i}\big) \quad (1 \le k \le i), \qquad z^*_{i+1} := \mu(x).$$

**Claim (Existence / Covering).** For every $x \in \mathcal{P}$, the weights
$$\gamma^*_r := z^*_{r+1} - z^*_r \ (0 \le r \le i), \quad \alpha^*_k := x_k - z^*_k \ (1 \le k \le i), \quad \alpha^*_j := x_j - \mu \ (i+1 \le j \le n-i), \quad \beta^*_k := z^*_k - (\mu - x_{k+n-i}) \ (1 \le k \le i)$$
define a valid convex combination of $\mathcal{I}_{1,n-i}$ representing $x$, and satisfy the complementarity condition $\min(\gamma^*_{k-1}, \beta^*_k) = 0$ for every $k \in [i]$.

*Proof of Claim.* Pick any nonnegative representation $(\alpha, \beta, \gamma)$ of $x$ with partial sums $(z_k)$. We prove $z^*_k \le z_k$ for $0 \le k \le i$ by induction: $z^*_0 = 0 = z_0$; for $1 \le k \le i$, the induction hypothesis and ($\ast$) give $z^*_{k-1} \le z_{k-1} \le z_k$ and $\mu - x_{k+n-i} = z_k - \beta_k \le z_k$, so $z^*_k = \max(z^*_{k-1}, \mu - x_{k+n-i}) \le z_k$.

Consequently:
- $\gamma^*_{k-1} = z^*_k - z^*_{k-1} \ge 0$ for $1 \le k \le i$, and $\gamma^*_i = \mu - z^*_i \ge \mu - z_i = \gamma_i \ge 0$;
- $\alpha^*_k = x_k - z^*_k \ge x_k - z_k = \alpha_k \ge 0$ for $1 \le k \le i$;
- $\alpha^*_j = x_j - \mu = \alpha_j \ge 0$ for $i + 1 \le j \le n - i$;
- $\beta^*_k = z^*_k - (\mu - x_{k+n-i}) \ge 0$ for $1 \le k \le i$.

By telescoping, $\sum_{r=0}^i \gamma^*_r = z^*_{i+1} - z^*_0 = \mu$ and $\sum_{r=0}^{k-1} \gamma^*_r = z^*_k$, so the linear combination with weights $(\alpha^*, \beta^*, \gamma^*)$ reproduces all $n$ coordinates of $x$ via ($\ast$). Summing all $n$ coordinates shows
$$\sum_{j=1}^{n-i} \alpha^*_j + \sum_{k=1}^i \beta^*_k + \sum_{r=0}^i \gamma^*_r = \sum_{q=1}^n x_q - (n - i - 1)\mu = 1.$$
Finally, for each $k \in [i]$, the definition $z^*_k = \max(z^*_{k-1}, \mu - x_{k+n-i})$ forces either $z^*_k = z^*_{k-1}$ (so $\gamma^*_{k-1} = 0$) or $z^*_k = \mu - x_{k+n-i}$ (so $\beta^*_k = 0$), hence $\min(\gamma^*_{k-1}, \beta^*_k) = 0$. $\square$

Setting $S(x) := \{k \in [i] : \gamma^*_{k-1} > 0\} \subseteq [i]$, we have $\beta^*_k = 0$ for all $k \in S(x)$ and $\gamma^*_{k-1} = 0$ for all $k \in [i] \setminus S(x)$. Thus $(\alpha^*, \beta^*, \gamma^*)$ is supported on $T_{S(x)}$, so $x \in \widetilde{\Delta}_{S(x)}$. This proves $\mathcal{P} = \bigcup_{S \subseteq [i]} \widetilde{\Delta}_S$.

**Claim (Uniqueness / Common-face intersection).** Let $S \subseteq [i]$ and let $x \in \widetilde{\Delta}_S$. Then the unique barycentric representation $(\alpha, \beta, \gamma)$ of $x$ in the simplex $\widetilde{\Delta}_S$ equals the canonical representation $(\alpha^*, \beta^*, \gamma^*)$ of $x$.

*Proof of Claim.* Because $(\alpha, \beta, \gamma)$ is supported on $T_S$, we have $\beta_k = 0$ for all $k \in S$ and $\gamma_{k-1} = 0$ for all $k \in [i] \setminus S$, so $\min(\gamma_{k-1}, \beta_k) = 0$ for every $k \in [i]$. Let $(z_k)$ be the partial sums of $\gamma$. Then $z_0 = 0 = z^*_0$ and $z_{i+1} = \mu(x) = z^*_{i+1}$. By induction on $k \in [i]$, since
$$z_k = z_{k-1} + \gamma_{k-1} = (\mu(x) - x_{k+n-i}) + \beta_k$$
with $\gamma_{k-1}, \beta_k \ge 0$ and $\min(\gamma_{k-1}, \beta_k) = 0$, we must have $z_k = \max(z_{k-1}, \mu(x) - x_{k+n-i}) = \max(z^*_{k-1}, \mu(x) - x_{k+n-i}) = z^*_k$. Hence $\gamma = \gamma^*$, and ($\ast$) forces $\alpha = \alpha^*$ and $\beta = \beta^*$. $\square$

Now let $S, S' \subseteq [i]$ and let $x \in \widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'}$. By the Uniqueness Claim, the canonical representation $(\alpha^*, \beta^*, \gamma^*)$ of $x$ is supported on both $T_S$ and $T_{S'}$, hence on $T_S \cap T_{S'}$, giving $x \in \operatorname{conv}(T_S \cap T_{S'})$. The reverse inclusion $\operatorname{conv}(T_S \cap T_{S'}) \subseteq \widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'}$ is trivial. Therefore
$$\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'} = \operatorname{conv}(T_S \cap T_{S'}),$$
which is a common face of the simplices $\widetilde{\Delta}_S$ and $\widetilde{\Delta}_{S'}$. (When $S \ne S'$, $T_S \cap T_{S'}$ is a proper subset of $T_S$, so $\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'}$ has dimension at most $n - 1$ and $n$-dimensional volume $0$.)

Thus $\{\widetilde{\Delta}_S : S \subseteq [i]\}$ is a genuine geometric triangulation of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ into $2^i$ full-dimensional $n$-simplices.

---

### Step 3: Base triangulation, iterative pyramids, and total volume

For every $S \subseteq [i]$, the vertices $e_{i+1}, \ldots, e_{n-i}$ lie in $T_S$, and $B_S = \operatorname{conv}(T_S \setminus \{e_{i+1}, \ldots, e_{n-i}\})$ is a $2i$-dimensional simplex contained in $\mathcal{B}$ (since $\widetilde{\Delta}_S$ is an $n$-simplex with $n + 1$ affinely independent vertices, removing $n - 2i$ of them leaves a $2i$-simplex, and adding them back sequentially produces iterative pyramids over $B_S$).

For any $x \in \mathcal{B}$, there exists a convex combination of $\mathcal{I}_{1,n-i}$ representing $x$ with $\alpha_j = 0$ for all $i + 1 \le j \le n - i$, so $x_j = \mu(x)$ for all such $j$. Hence the canonical representation has $\alpha^*_j = x_j - \mu(x) = 0$ for all $i + 1 \le j \le n - i$, giving $x \in B_{S(x)}$. Likewise, for any $S, S' \subseteq [i]$, any $x \in B_S \cap B_{S'} \subseteq \widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'}$ has $\alpha^*_j = 0$ ($i + 1 \le j \le n - i$) and support in $T_S \cap T_{S'}$, so $B_S \cap B_{S'} = \operatorname{conv}((T_S \cap T_{S'}) \setminus \{e_{i+1}, \ldots, e_{n-i}\})$ is a common face of $B_S$ and $B_{S'}$. Therefore $\{B_S : S \subseteq [i]\}$ triangulates the $2i$-dimensional base $\mathcal{B}$ into $2^i$ $2i$-simplices, and iteratively pyramiding $e_{i+1}, \ldots, e_{n-i}$ over each $B_S$ yields $\widetilde{\Delta}_S$ of normalized volume $n - (i+1)$.

Finally, by additivity of volume over a triangulation (since pairwise intersections have dimension at most $n - 1$ and hence $n$-dimensional volume $0$),
$$\operatorname{vol}(\mathcal{P}_n(\mathcal{I}_{1,n-i})) = \sum_{S \subseteq [i]} \operatorname{vol}(\widetilde{\Delta}_S) = 2^i\big(n - (i+1)\big). \qquad \blacksquare$$

---

## Remark on Non-Pyramidal Parameters ($i > n/2$)

Proposition 16 assumes $1 \le i \le n/2$ (so $e_{i+1}, \ldots, e_{n-i}$ separates $e_1,\ldots,e_i$ and $e_{n-i+1},\ldots,e_n$). When $i > n/2$, the interval vectors $a_r$ have length $n - i < i$, so the middle coordinates no longer contain $1$ in every $a_r$, and Conjecture 17 fails: e.g., $(n,i) = (5,3)$ gives $\operatorname{vol}(\mathcal{P}_5(\mathcal{I}_{1,2})) = 7$ rather than $2^3(5-4) = 8$, $(6,4)$ gives $12 \ne 16$, and $(7,4)$ gives $30 \ne 32$. (Verified in `verify.py` / Section 6 note.)
