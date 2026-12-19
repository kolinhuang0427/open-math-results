# Disproof of Benjamini–Cohen–Shinkar (2013), Problem 5.2

**Claim (Negative resolution of Problem 5.2):** There is no universal constant $C \ge 1$ such that every halfspace $H \subseteq \{-1, 1\}^n$ ($n \ge 1$) is $C$-bi-Lipschitz transitive. More precisely, for every integer $n \ge 3$, there exists a non-degenerate, tie-free, strictly positively weighted, geodesically convex halfspace $H_n \subseteq \{-1, 1\}^n$ and two vertices $p, q \in H_n$ such that every bijection $f : H_n \to H_n$ with $f(q) = p$ satisfies
$$
\max_{\substack{z, w \in H_n \\ z \neq w}} \frac{\operatorname{dist}(f(z), f(w))}{\operatorname{dist}(z, w)} \ge \lfloor \log_2 n \rfloor,
$$
where $\operatorname{dist}(\cdot, \cdot)$ is the Hamming distance on $\{-1, 1\}^n$ — and identically for the induced shortest-path graph distance $d_{H_n}(\cdot, \cdot)$ on $H_n$, since $d_{H_n}(x, x') = \operatorname{dist}(x, x')$ for all $x, x' \in H_n$. In particular, for any real $C > 0$, taking $k = \max(1, \lfloor C \rfloor)$ and $m = 2^k$ (so $n = k + 2^k$) gives a halfspace $H_{k,m} \subseteq \{-1, 1\}^n$ admitting no bijection $f : H_{k,m} \to H_{k,m}$ with $f(q) = p$ and upper Lipschitz constant $\le C$.

*(Remark: The counterexample family is sparse/unbalanced, $|H_{k,m}| = 2^k + m$. The verbatim statement of Problem 5.2 asks "Is it true that any halfspace is bi-Lipschitz transitive?", immediately following the section that defines "halfspace" for general $a_0 \in \mathbb{R}$ separately from "balanced halfspace" for $a_0 = 0$ and restricts Problem 5.1 to balanced halfspaces. The restricted question for balanced halfspaces ($a_0 = 0$) remains open.)*

---

## 1. Construction

For any integers $k \ge 1$ and $m \ge 1$, set $n = k + m$ and define the affine linear form $L_{k,m} : \{-1, 1\}^n \to \mathbb{Z}$ by
$$
L_{k,m}(u_1, \dots, u_k, y_1, \dots, y_m) \;=\; -2k(m - 1) + 1 + 2\sum_{i=1}^k u_i + 2k\sum_{j=1}^m y_j.
$$
Let
$$
H_{k,m} \;=\; \{ x \in \{-1, 1\}^n : L_{k,m}(x) \ge 0 \}.
$$
Notice that the coefficients are $a_0 = -2k(m-1) + 1 \in \mathbb{Z}$, $a_1 = \dots = a_k = 2 > 0$, and $a_{k+1} = \dots = a_n = 2k > 0$. Since every $a_i$ ($i \ge 1$) is even and $a_0$ is odd, $L_{k,m}(x)$ is an odd integer for every $x \in \{-1, 1\}^n$; in particular $L_{k,m}(x) \neq 0$, so the closed halfspace $\{L_{k,m}(x) \ge 0\}$ and the open halfspace $\{L_{k,m}(x) > 0\}$ coincide identically.

---

## 2. Exact Structure, Non-Degeneracy, and Geodesic Convexity

Let
$$
U = \{-1, 1\}^k \times \{(+1)^m\}, \qquad
V = \bigl\{ ((+1)^k, y) : y \in \{-1, 1\}^m,\; |\{j \in [m] : y_j = -1\}| = 1 \bigr\}.
$$

**Lemma 1 (Exact description of $H_{k,m}$).** For all integers $k \ge 1$ and $m \ge 1$, $H_{k,m} = U \sqcup V$, and hence $|H_{k,m}| = 2^k + m$.

*Proof.* Write $x = (u, y)$ with $u \in \{-1, 1\}^k$ and $y \in \{-1, 1\}^m$, and let $r = |\{j \in [m] : y_j = -1\}|$. Then $\sum_{j=1}^m y_j = m - 2r$, so
$$
L_{k,m}(u, y) = 2\Bigl(\sum_{i=1}^k u_i + k(1 - 2r)\Bigr) + 1.
$$
Because $\sum_{i=1}^k u_i + k(1 - 2r)$ is an integer, $L_{k,m}(u, y) \ge 0$ if and only if $\sum_{i=1}^k u_i + k(1 - 2r) \ge 0$.
- **Case $r = 0$:** Here $k(1 - 2r) = k$, and $\sum_{i=1}^k u_i \ge -k$ holds for every $u \in \{-1, 1\}^k$. These are precisely the points of $U$.
- **Case $r = 1$:** Here $k(1 - 2r) = -k$, and $\sum_{i=1}^k u_i \ge k$ holds if and only if $u_i = +1$ for all $i \in [k]$ (i.e., $u = (+1)^k$). These are precisely the points of $V$.
- **Case $r \ge 2$:** Here $k(1 - 2r) \le -3k$, so $\sum_{i=1}^k u_i + k(1 - 2r) \le k - 3k = -2k < 0$ for all $u \in \{-1, 1\}^k$ (as $k \ge 1$). No such point lies in $H_{k,m}$.

Finally, $U$ and $V$ are disjoint (every point of $U$ has $r = 0$ while every point of $V$ has $r = 1$), $|U| = 2^k$, and $|V| = m$. $\square$

**Lemma 2 (Non-degeneracy and isometry).** For all integers $k \ge 1$ and $m \ge 1$:
1. Every coordinate of $H_{k,m}$ is pivotal (so the indicator function $\mathbf{1}_{H_{k,m}}$ genuinely depends on all $n = k + m$ variables).
2. $H_{k,m}$ is connected and geodesically convex in $\{-1, 1\}^n$: its induced shortest-path graph distance $d_{H_{k,m}}(x, x')$ equals the Hamming distance $\operatorname{dist}(x, x')$ for all $x, x' \in H_{k,m}$.

*Proof.*
1. For any $i \in [k]$, let $y = (-1, (+1)^{m-1})$ (valid since $m \ge 1$). Then $((+1)^k, y) \in V \subseteq H_{k,m}$, while flipping coordinate $i$ produces a point with $r = 1$ and $u_i = -1$, which lies outside $H_{k,m}$ by Lemma 1. For any $j \in [m]$, the point $((-1)^k, (+1)^m)$ lies in $U \subseteq H_{k,m}$, while flipping coordinate $k + j$ produces a point with $r = 1$ and $u = (-1)^k \neq (+1)^k$ (as $k \ge 1$), which lies outside $H_{k,m}$ by Lemma 1.
2. Since each edge of the hypercube changes one coordinate, $d_{H_{k,m}}(x, x') \ge \operatorname{dist}(x, x')$ always holds. For the reverse inequality, let $x = (u, y)$ and $x' = (u', y')$ be distinct points in $H_{k,m}$:
   - If $x, x' \in U$: flip the differing coordinates of $u$ to $u'$ one at a time. Every intermediate vertex lies in $U \subseteq H_{k,m}$, giving a path of length $\operatorname{dist}(u, u') = \operatorname{dist}(x, x')$.
   - If $x = (u, (+1)^m) \in U$ and $x' = ((+1)^k, y') \in V$ (with unique $-1$ in $y'$ at index $j$): first flip all $-1$ coordinates of $u$ to $+1$ one at a time (staying in $U$) to reach $q = ((+1)^k, (+1)^m)$, then flip coordinate $k + j$ from $+1$ to $-1$ to reach $x'$. The length is $|\{i \in [k] : u_i = -1\}| + 1 = \operatorname{dist}(u, (+1)^k) + \operatorname{dist}((+1)^m, y') = \operatorname{dist}(x, x')$. (The case $x \in V, x' \in U$ follows by reversing the path.)
   - If $x, x' \in V$ are distinct: the 2-edge path $x \to q \to x'$ lies in $H_{k,m}$ and has length $2 = \operatorname{dist}(x, x')$.

Thus $H_{k,m}$ is connected and $d_{H_{k,m}}(x, x') = \operatorname{dist}(x, x')$ for all $x, x' \in H_{k,m}$. $\square$

---

## 3. Ball-Size Obstruction and Proof of Main Claim

Let $p = ((-1)^k, (+1)^m) \in U$ and $q = ((+1)^k, (+1)^m) \in U$. For any $x \in H_{k,m}$ and integer $R \ge 0$, let $B_{H_{k,m}}(x, R) = \{ z \in H_{k,m} : \operatorname{dist}(x, z) \le R \}$.

**Lemma 3 (Ball sizes at $p$ and $q$).** For all integers $k \ge 1$ and $m \ge 1$,
$$
|B_{H_{k,m}}(q, 1)| = k + m + 1 \qquad \text{and} \qquad |B_{H_{k,m}}(p, k)| = 2^k.
$$

*Proof.*
- Every Hamming neighbor of $q = ((+1)^k, (+1)^m)$ is obtained either by flipping one coordinate $i \in [k]$ (staying in $U$) or by flipping one coordinate $k + j$ with $j \in [m]$ (landing in $V$). By Lemma 1, all $k + m$ neighbors lie in $H_{k,m}$, so $|B_{H_{k,m}}(q, 1)| = k + m + 1$.
- For any $z = (u, y) \in U$, $y = (+1)^m$ agrees with $p$ on the last $m$ coordinates, so $\operatorname{dist}(p, z) = \operatorname{dist}((-1)^k, u) \le k$; hence $U \subseteq B_{H_{k,m}}(p, k)$. For any $z = ((+1)^k, y) \in V$, $z$ differs from $p = ((-1)^k, (+1)^m)$ in all $k$ coordinates of $u$ and in the unique coordinate of $y$ equal to $-1$, so $\operatorname{dist}(p, z) = k + 1 > k$; hence $V \cap B_{H_{k,m}}(p, k) = \emptyset$. By Lemma 1, $B_{H_{k,m}}(p, k) = U$, and therefore $|B_{H_{k,m}}(p, k)| = 2^k$. $\square$

**Proof of Main Claim.** Suppose $k \ge 1$ and $m \ge 1$ satisfy $k + m + 1 > 2^k$ (equivalently, $m \ge 2^k - k$). Let $f : H_{k,m} \to H_{k,m}$ be any bijection such that $f(q) = p$. Consider the image set $S = f(B_{H_{k,m}}(q, 1) \setminus \{q\})$. Since $f$ is a bijection with $f(q) = p$, $S$ consists of $k + m$ distinct vertices of $H_{k,m} \setminus \{p\}$. By Lemma 3, $|B_{H_{k,m}}(p, k) \setminus \{p\}| = 2^k - 1 < k + m$. By the pigeonhole principle, there exists $z^* \in B_{H_{k,m}}(q, 1) \setminus \{q\}$ such that $f(z^*) \notin B_{H_{k,m}}(p, k)$. Since Hamming distances are integers, this gives $\operatorname{dist}(f(z^*), p) \ge k + 1$, whereas $\operatorname{dist}(z^*, q) = 1$. Consequently,
$$
\max_{\substack{z, w \in H_{k,m} \\ z \neq w}} \frac{\operatorname{dist}(f(z), f(w))}{\operatorname{dist}(z, w)}
\;\ge\; \frac{\operatorname{dist}(f(z^*), f(q))}{\operatorname{dist}(z^*, q)}
\;\ge\; \frac{k + 1}{1} \;=\; k + 1.
$$
By Lemma 2(2), the identical lower bound holds with $d_{H_{k,m}}$ in place of $\operatorname{dist}$. Note that neither the symmetry condition $f(p) = q$ nor the lower Lipschitz bound is even needed for this contradiction.

- **Unboundedness (disproof of universal $C$):** Given any real constant $C > 0$, let $k = \max(1, \lfloor C \rfloor) \ge 1$ and $m = 2^k \ge 2$ (so $n = k + 2^k$). Then $k + m + 1 = k + 2^k + 1 > 2^k$, so every bijection $f : H_{k,m} \to H_{k,m}$ with $f(q) = p$ has maximum stretch at least $k + 1 > C$. (In particular, if $C \ge 1$ then $k = \lfloor C \rfloor$ so $k + 1 > C$; if $0 < C < 1$ then $k = 1$ so $k + 1 = 2 > C$.) Thus no universal constant $C$ makes every halfspace $C$-bi-Lipschitz transitive.
- **Explicit bound for every $n \ge 3$:**
  - If $n = 3$, take $k = 1, m = 2$: then $2^k = 2 < 4 = n + 1$, giving maximum stretch $\ge 2 \ge \lfloor \log_2 3 \rfloor = 1$ (in fact strictly greater, $2 > 1$).
  - If $n \ge 4$, let $k = \lfloor \log_2 n \rfloor - 1 \ge 1$ and $m = n - k$. Since $n \ge 2^{k+1}$ and $2^k > k$ for all integers $k \ge 1$, we have $m = n - k \ge 2^{k+1} - k > k \ge 1$. Moreover, $2^k = 2^{\lfloor \log_2 n \rfloor - 1} \le n / 2 < n + 1 = k + m + 1$. Thus $H_{k,m} \subseteq \{-1, 1\}^n$ forces maximum stretch at least $k + 1 = \lfloor \log_2 n \rfloor$. $\square$

*(As a sanity check on the smallest case $n = 3$: $k = 1, m = 2$, $L_{1,2}(x_1, x_2, x_3) = -1 + 2(x_1 + x_2 + x_3) \ge 0$, which is simply the 2-out-of-3 threshold function $\{ (1,1,1), (-1,1,1), (1,-1,1), (1,1,-1) \}$ — a 3-star $K_{1,3}$! Mapping its center $q = (1,1,1)$ to a leaf $p = (-1,1,1)$ sends at least one of the three leaves adjacent to $q$ to another leaf at distance $2$ from $p$, forcing stretch $2$. The family $H_{k,m}$ generalizes this star to a $k$-cube with $m$ leaves attached to $q = (+1)^k$, pushing the forced stretch to $k + 1 = \lfloor \log_2 n \rfloor$.)*
