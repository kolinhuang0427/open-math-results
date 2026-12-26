# Non-Existence of an Edge-Magic $\mathbb{Z}$-Labelling of $K_3 + \mathcal{I}$

**Target:** `targets/cavenagh-ejc1118-k3-join-i-edgemagic/`  
**Primary Source (Published VoR):** Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, *"Edge-magic group labellings of countable graphs"*, *The Electronic Journal of Combinatorics* **13** (2006), `#R92`, 19 pp. (`doi:10.37236/1118`, `zbl:1111.05085`, `eudml:127272`, `emis:5328`; Submitted: May 18, 2006; Accepted: Sep 22, 2006; Published: Oct 27, 2006).  
**Open Problem (Section 5, p. 18, verbatim):**
> *We conclude with the following open problem:*  
> **Does there exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$?**  
> *Note that by Corollary 45 there is no such labelling in which the vertices of $K_3$ are labelled with consecutive integers.*

---

## Main Result

**Theorem.** *There does not exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$.*

The proof is completely elementary and self-contained. It uses only the rationality/eventual periodicity of the vertex-label indicator series (Theorem 14 of Cavenagh–Combe–Nelson, re-proved in full below), exact integer Laurent-polynomial evaluations at $z = \pm 1$ and $2^t$-th roots of unity, and a single parity descent on $\gcd(d_2 - d_1, d_3 - d_1)$.

---

## 1. Setup and Eventual Periodicity

Let $K_3 + \mathcal{I}$ denote the join of a triangle $K_3$ (three pairwise adjacent vertices) and a countably infinite independent set $\mathcal{I}$, with all edges between $K_3$ and $\mathcal{I}$ present and no loops or multiple edges. An *edge-magic $\mathbb{Z}$-labelling* is a bijection $\lambda : V \cup E \to \mathbb{Z}$ for which there exists an integer *edge constant* $k \in \mathbb{Z}$ such that $\lambda(x) + \lambda(xy) + \lambda(y) = k$ for every edge $xy \in E$.

Suppose for contradiction that such a labelling $\lambda$ exists with edge constant $k \in \mathbb{Z}$. Let $v_1, v_2, v_3 \in \mathbb{Z}$ be the distinct labels assigned to the vertices of $K_3$, and set
$$d_i := k - v_i \quad (i = 1, 2, 3), \qquad d(z) := z^{d_1} + z^{d_2} + z^{d_3} \in \mathbb{Z}[z, z^{-1}].$$
Note that $d_1, d_2, d_3$ are pairwise distinct integers, so
$$D(\lambda) := \gcd(d_2 - d_1,\, d_3 - d_1) \ge 1$$
is a well-defined positive integer. Let $I_V := \lambda(\mathcal{I}) \subset \mathbb{Z}$, and let $F := \lambda(V(K_3) \cup E(K_3)) \subset \mathbb{Z}$ be the set of $6$ labels assigned to the vertices and edges of $K_3$. Since the three edges of $K_3$ carry labels $k - v_i - v_j = d_i + d_j - k$ ($1 \le i < j \le 3$), we have
$$F = \{k - d_1,\, k - d_2,\, k - d_3,\, d_2 + d_3 - k,\, d_1 + d_3 - k,\, d_1 + d_2 - k\}, \qquad |F| = 6.$$
The edges between $K_3$ and $\mathcal{I}$ carry the labels $\{k - v_i - x : i \in \{1, 2, 3\},\, x \in I_V\} = \bigcup_{i=1}^3 (d_i - I_V)$. Because $\lambda : V \cup E \to \mathbb{Z}$ is a bijection, $\mathbb{Z}$ decomposes as the disjoint union
$$\mathbb{Z} = F \sqcup I_V \sqcup (d_1 - I_V) \sqcup (d_2 - I_V) \sqcup (d_3 - I_V). \tag{1}$$

Also note the translation symmetry: for any $t \in \mathbb{Z}$, replacing $\lambda(u)$ by $\lambda(u) + t$ for all $u \in V \cup E$ yields another edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$ with edge constant $k + 3t$, vertex labels $v_i + t$, shifts $d_i + 2t$, and the same $D(\lambda)$.

**Lemma 1 (Eventual Periodicity, cf. Theorem 14 of Cavenagh–Combe–Nelson).** *Given a partition $(1)$ with distinct integers $d_1, d_2, d_3$ and finite $F \subset \mathbb{Z}$, there exist positive integers $\mu, K$ with $M := 4\mu \mid K$ and subsets $B, C \subseteq \{0, 1, \dots, M - 1\}$ of size $|B| = |C| = \mu$ such that:*
1. *For every $x \ge K$, $x \in I_V \iff (x \bmod M) \in B$.*
2. *For every $x \le -K$, $x \in I_V \iff ((-x) \bmod M) \in C$.*
3. *Setting $b(z) := \sum_{r \in B} z^r$, $c(z) := \sum_{j \in C} z^j \in \mathbb{Z}[z]$, and $g_M(z) := \frac{1 - z^M}{1 - z} = \sum_{j=0}^{M-1} z^j$, there exist Laurent polynomials $u, v \in \mathbb{Z}[z, z^{-1}]$ such that*
   $$d(z) c(z) + b(z) - g_M(z) = (1 - z^M) u(z), \qquad d(z^{-1}) b(z) + c(z) - g_M(z) = (1 - z^M) v(z). \tag{2}$$

*Proof.* Define formal power series with $\{0, 1\}$-coefficients in $\mathbb{Q}[[z]]$:
$$p(z) := \sum_{x \ge 0,\, x \in I_V} z^x, \qquad q(z) := \sum_{x \le -1,\, x \in I_V} z^{-x}.$$
For any $x \le -1$, we have $d_i - x \ge \min_j d_j + 1$, and for any $x \ge 0$, we have $d_i - x \le \max_j d_j$. Therefore, by $(1)$, every sufficiently large positive integer $y$ belongs to $I_V$ (counted by $p(z)$) or to $\bigsqcup_{i=1}^3 \{d_i - x : x \in I_V,\, x \le -1\}$ (counted by $d(z) q(z)$), and never to both; and every sufficiently large negative integer $-y$ ($y \ge 1$) belongs to $I_V$ (counted by $q(z)$) or to $\bigsqcup_{i=1}^3 \{d_i - x : x \in I_V,\, x \ge 0\}$ (counted by $d(z^{-1}) p(z)$), and never to both. Hence there exist Laurent polynomials $r(z), s(z) \in \mathbb{Z}[z, z^{-1}]$ such that
$$d(z) q(z) + p(z) = \frac{1}{1 - z} + r(z), \qquad d(z^{-1}) p(z) + q(z) = \frac{1}{1 - z} + s(z). \tag{3}$$
The determinant of this $2 \times 2$ linear system in $(q, p)$ over $\mathbb{Q}(z)$ is $d(z) d(z^{-1}) - 1$. Writing $d_{\min} = \min_i d_i < d_{\max} = \max_i d_i$, the highest-degree term of $d(z) d(z^{-1})$ is $z^{d_{\max} - d_{\min}}$ with coefficient $1$ (and $d_{\max} - d_{\min} \ge 2$), so $d(z) d(z^{-1}) - 1 \neq 0$. Solving $(3)$ shows that $p(z)$ and $q(z)$ are rational functions in $\mathbb{Q}(z)$.

Now, any rational function $h(z) = \sum_{n \ge 0} h_n z^n \in \mathbb{Q}(z)$ with coefficients in $\{0, 1\}$ is eventually periodic: write $h(z) = N(z)/D(z)$ in lowest terms with $N, D \in \mathbb{Z}[z]$ and $D(z) = \sum_{j=0}^\ell \alpha_j z^j$ ($\ell \ge 0$). Since $h(z)$ is a formal power series, $D(0) = \alpha_0 \neq 0$. If $\ell = 0$, then $h$ is a polynomial and hence eventually zero (periodic of period $1$). If $\ell \ge 1$, then for all $n > \max(\deg N, \ell)$ the coefficient of $z^n$ in $D(z) h(z) = N(z)$ gives $\alpha_0 h_n + \sum_{j=1}^\ell \alpha_j h_{n-j} = 0$, so the tuple $(h_{n-\ell}, \dots, h_{n-1}) \in \{0, 1\}^\ell$ uniquely determines $h_n = -\alpha_0^{-1} \sum_{j=1}^\ell \alpha_j h_{n-j}$. Because $\{0, 1\}^\ell$ is finite, two tuples coincide by the pigeonhole principle, giving eventual periodicity of $(h_n)_{n \ge 0}$.

Thus there exist positive integers $K_0, M$ such that for all $n \ge K_0$, both $p_{n + M} = p_n$ and $q_{n + M} = q_n$. Choose a multiple $K$ of $M$ with $K > \max\bigl(K_0,\, |d_1|,\, |d_2|,\, |d_3|,\, \max_{y \in F} |y|\bigr)$. Defining $B := \{x \bmod M : K \le x < K + M,\, x \in I_V\}$ and $C := \{(-x) \bmod M : -K - M < x \le -K,\, x \in I_V\}$ establishes (1) and (2), and lets us write
$$p(z) = P(z) + \frac{z^K b(z)}{1 - z^M}, \qquad q(z) = Q(z) + \frac{z^K c(z)}{1 - z^M}$$
with $P(z) = \sum_{0 \le x < K,\, x \in I_V} z^x$ and $Q(z) = \sum_{-K < x \le -1,\, x \in I_V} z^{-x} \in \mathbb{Z}[z]$. Substituting into $(3)$, multiplying by $1 - z^M$, and using $z^K \equiv 1 \pmod{1 - z^M}$ (since $M \mid K$) together with $\frac{1 - z^M}{1 - z} = g_M(z)$ shows that $1 - z^M$ divides both $d(z) c(z) + b(z) - g_M(z)$ and $d(z^{-1}) b(z) + c(z) - g_M(z)$ in $\mathbb{Z}[z, z^{-1}]$, yielding $(2)$. (Note: since $1 - z^M$ is monic up to sign, exact division of an element of $\mathbb{Z}[z, z^{-1}]$ by $1 - z^M$ in $\mathbb{Q}[z, z^{-1}]$ preserves integer coefficients; equivalently, the congruence holds modulo $1 - z^M$ in $\mathbb{Z}[z, z^{-1}]$ because $P, Q, r, s, d$ all have integer coefficients.) Finally, evaluating $(2)$ at $z = 1$ gives $3|C| + |B| = M$ and $3|B| + |C| = M$; subtracting yields $|B| = |C| =: \mu$, and hence $M = 4\mu$ with $\mu \ge 1$. $\square$

---

## 2. The Coupled Parity Lemma

We prove a single algebraic lemma that eliminates all parity cases.

**Lemma 2 (Coupled Parity Identity).** *Let $M'$ be a positive even integer, let $K'$ be a positive multiple of $M'$, and let $e'_1, e'_2, e'_3 \in \mathbb{Z}$ be such that either one or two of them are odd. Set $d'(w) := w^{e'_1} + w^{e'_2} + w^{e'_3}$ and $\varepsilon := d'(-1) \in \{+1, -1\}$. Suppose $b_1, b_2, \tilde{c}_1, \tilde{c}_2 \in \mathbb{Z}[w, w^{-1}]$ and $u_1, v_1, u_2, v_2 \in \mathbb{Z}[w, w^{-1}]$ satisfy*
$$\begin{aligned}
d'(w)\tilde{c}_1(w) + b_2(w) - g_{M'}(w) &= (1 - w^{M'}) u_1(w), \\
d'(w^{-1}) b_1(w) + \tilde{c}_2(w) - g_{M'}(w) &= (1 - w^{M'}) v_1(w), \\
d'(w)\tilde{c}_2(w) + b_1(w) - g_{M'}(w) &= (1 - w^{M'}) u_2(w), \\
d'(w^{-1}) b_2(w) + \tilde{c}_1(w) - g_{M'}(w) &= (1 - w^{M'}) v_2(w),
\end{aligned} \tag{4}$$
*where $g_{M'}(w) = \sum_{j=0}^{M'-1} w^j$. Define*
$$T_2(w) := w^{K'} u_1(w) + w^{-K'} v_1(w^{-1}) - \sum_{y=-K'+1}^{K'-1} w^y, \qquad T_1(w) := w^{K'} u_2(w) + w^{-K'} v_2(w^{-1}) - \sum_{y=-K'+1}^{K'-1} w^y.$$
*Then $T_2(-1) - \varepsilon T_1(-1) = 0$.*

*Proof.* Since $M'$ is even, at $w = -1$ we have $1 - (-1)^{M'} = 0$, $g_{M'}(-1) = 0$,
$$\left.\frac{d}{dw}(1 - w^{M'})\right|_{w=-1} = -M'(-1)^{M'-1} = M',$$
and
$$g'_{M'}(-1) = \sum_{j=1}^{M'-1} j(-1)^{j-1} = \sum_{r=0}^{M'/2 - 2} \bigl((2r+1) - (2r+2)\bigr) + (M'-1) = -\left(\frac{M'}{2} - 1\right) + (M'-1) = \frac{M'}{2}.$$
(For $M' = 2$, the empty sum is $0$ and $g'_2(-1) = 1 = 2/2$.)

Evaluating the fourth and third equations of $(4)$ at $w = -1$ gives
$$\varepsilon b_2(-1) + \tilde{c}_1(-1) = 0, \qquad \varepsilon \tilde{c}_2(-1) + b_1(-1) = 0. \tag{5}$$
Let $\gamma := (d')'(-1)$, and note that $\left.\frac{d}{dw} d'(w^{-1})\right|_{w=-1} = -(-1)^{-2}(d')'(-1) = -\gamma$. Differentiating all four equations of $(4)$ at $w = -1$ yields:
$$\begin{aligned}
M' u_1(-1) &= \gamma \tilde{c}_1(-1) + \varepsilon \tilde{c}'_1(-1) + b'_2(-1) - M'/2, \\
M' v_1(-1) &= -\gamma b_1(-1) + \varepsilon b'_1(-1) + \tilde{c}'_2(-1) - M'/2, \\
M' u_2(-1) &= \gamma \tilde{c}_2(-1) + \varepsilon \tilde{c}'_2(-1) + b'_1(-1) - M'/2, \\
M' v_2(-1) &= -\gamma b_2(-1) + \varepsilon b'_2(-1) + \tilde{c}'_1(-1) - M'/2.
\end{aligned}$$
Using $\varepsilon^2 = 1$ and $(5)$, we obtain
$$M'\bigl(u_1(-1) - \varepsilon v_2(-1)\bigr) = \gamma\bigl(\tilde{c}_1(-1) + \varepsilon b_2(-1)\bigr) + (\varepsilon - \varepsilon)\tilde{c}'_1(-1) + (1 - \varepsilon^2) b'_2(-1) - \frac{M'}{2}(1 - \varepsilon) = -\frac{M'}{2}(1 - \varepsilon),$$
$$M'\bigl(v_1(-1) - \varepsilon u_2(-1)\bigr) = -\gamma\bigl(b_1(-1) + \varepsilon \tilde{c}_2(-1)\bigr) + (\varepsilon - \varepsilon) b'_1(-1) + (1 - \varepsilon^2)\tilde{c}'_2(-1) - \frac{M'}{2}(1 - \varepsilon) = -\frac{M'}{2}(1 - \varepsilon).$$
Dividing by $M'$ gives $u_1(-1) - \varepsilon v_2(-1) = v_1(-1) - \varepsilon u_2(-1) = -(1 - \varepsilon)/2$.

Finally, since $M' \mid K'$ and $M'$ is even, $K'$ is even, so $(-1)^{K'} = (-1)^{-K'} = 1$ and $\sum_{y=-K'+1}^{K'-1} (-1)^y = (-1)^{K'-1} = -1$ (the $2K' - 2$ terms for $y \in [-K'+1, K'-2]$ cancel in adjacent pairs, leaving $y = K' - 1$). Thus $T_2(-1) = u_1(-1) + v_1(-1) + 1$ and $T_1(-1) = u_2(-1) + v_2(-1) + 1$, whence
$$T_2(-1) - \varepsilon T_1(-1) = \bigl(u_1(-1) - \varepsilon v_2(-1)\bigr) + \bigl(v_1(-1) - \varepsilon u_2(-1)\bigr) + (1 - \varepsilon) = -(1 - \varepsilon) + (1 - \varepsilon) = 0. \qquad \square$$

We also record the elementary rational-function reformulation used with Lemma 2.

**Lemma 3 (Middle-Window Identity).** *Let $M'$ be a positive integer, let $K'$ be a positive multiple of $M'$, and let $e'_1, e'_2, e'_3 \in \mathbb{Z}$ with $d'(w) = w^{e'_1} + w^{e'_2} + w^{e'_3}$. Suppose subsets $I_1, I_2 \subseteq \mathbb{Z}$ and finite subsets $F_1, F_2 \subset \mathbb{Z}$ satisfy*
$$\mathbb{Z} = F_2 \sqcup I_2 \sqcup \bigsqcup_{i=1}^3 (e'_i - I_1), \qquad \mathbb{Z} = F_1 \sqcup I_1 \sqcup \bigsqcup_{i=1}^3 (e'_i - I_2), \tag{6}$$
*and suppose there exist $b_1, b_2, \tilde{c}_1, \tilde{c}_2 \in \mathbb{Z}[w]$ and $u_1, v_1, u_2, v_2 \in \mathbb{Z}[w, w^{-1}]$ satisfying $(4)$ such that for $r \in \{1, 2\}$,*
$$p_r(w) := \sum_{t \ge 0,\, t \in I_r} w^t = P_r(w) + \frac{w^{K'} b_r(w)}{1 - w^{M'}}, \qquad q_r(w) := \sum_{t \le -1,\, t \in I_r} w^{-t} = Q_r(w) + \frac{w^{K'} \tilde{c}_r(w)}{1 - w^{M'}}$$
*for some polynomials $P_r, Q_r \in \mathbb{Z}[w]$. Setting $I_{\mathrm{mid}, r}(w) := P_r(w) + Q_r(w^{-1}) \in \mathbb{Z}[w, w^{-1}]$ and $f_r(w) := \sum_{t \in F_r} w^t \in \mathbb{Z}[w, w^{-1}]$, we have in $\mathbb{Z}[w, w^{-1}]$:*
$$d'(w) I_{\mathrm{mid}, 1}(w^{-1}) + I_{\mathrm{mid}, 2}(w) + T_2(w) = -f_2(w), \qquad d'(w) I_{\mathrm{mid}, 2}(w^{-1}) + I_{\mathrm{mid}, 1}(w) + T_1(w) = -f_1(w), \tag{7}$$
*where $T_2, T_1$ are defined exactly as in Lemma 2.*

*Proof.* By symmetry it suffices to prove the first identity of $(7)$. From the first partition in $(6)$, there exist Laurent polynomials $r_1, s_2 \in \mathbb{Z}[w, w^{-1}]$ such that
$$d'(w) q_1(w) + p_2(w) = \frac{1}{1 - w} + r_1(w), \qquad d'(w^{-1}) p_1(w) + q_2(w) = \frac{1}{1 - w} + s_2(w).$$
(Indeed, in $d'(w) q_1(w) + p_2(w)$, all exponents are bounded below by $\min(0, \min_i e'_i + 1)$, and for every $y > \max(0, \max_i e'_i, \max_{t \in F_2} t)$ the coefficient of $w^y$ equals $1$ because every $t = e'_i - y$ is negative; similarly for the second equation, using $-y$ in the first partition of $(6)$ gives the same bound with $\max_{t \in F_2} (-t)$ and $y > \max(0, -\min_i e'_i, \max_{t \in F_2} (-t))$.) Replace $w$ by $w^{-1}$ in the second equation and add to the first. As formal doubly infinite series in $w$,
$$\bigl(d'(w) q_1(w) + p_2(w)\bigr) + \bigl(d'(w) p_1(w^{-1}) + q_2(w^{-1})\bigr) = d'(w)\sum_{t \in I_1} w^{-t} + \sum_{t \in I_2} w^t = \sum_{y \in \mathbb{Z}} w^y - f_2(w),$$
while $\sum_{y \ge 0} w^y + \sum_{y \le 0} w^y = \sum_{y \in \mathbb{Z}} w^y + 1$. Comparing coefficients yields $r_1(w) + s_2(w^{-1}) = -1 - f_2(w)$. On the other hand, in the rational function field $\mathbb{Q}(w)$, we have $\frac{1}{1 - w} + \frac{1}{1 - w^{-1}} = \frac{1}{1 - w} + \frac{w}{w - 1} = 1$, so adding the two rational identities gives
$$d'(w)\bigl(q_1(w) + p_1(w^{-1})\bigr) + \bigl(p_2(w) + q_2(w^{-1})\bigr) = 1 + r_1(w) + s_2(w^{-1}) = -f_2(w).$$
Now substitute $p_r = P_r + w^{K'} b_r/(1 - w^{M'})$ and $q_r = Q_r + w^{K'} \tilde{c}_r/(1 - w^{M'})$, apply $(4)$ (using $g_{M'}(w)/(1 - w^{M'}) = 1/(1 - w)$ and the same relation with $w^{-1}$), and note that
$$\frac{w^{K'}}{1 - w} + \frac{w^{-K'}}{1 - w^{-1}} = \frac{w^{K'} - w^{-K'+1}}{1 - w} = -\frac{w^{-K'+1}(1 - w^{2K'-1})}{1 - w} = -\sum_{y=-K'+1}^{K'-1} w^y.$$
This yields the first equation of $(7)$ directly. $\square$

---

## 3. Proof of the Main Theorem

Among all edge-magic $\mathbb{Z}$-labellings $\lambda$ of $K_3 + \mathcal{I}$, choose one minimizing the positive integer $D(\lambda) = \gcd(d_2 - d_1, d_3 - d_1) \ge 1$. Let $e_d := |\{i \in \{1, 2, 3\} : d_i \text{ is even}\}| \in \{0, 1, 2, 3\}$. We eliminate all four values of $e_d$.

### Case 1: $e_d = 3$ ($d_1, d_2, d_3$ all even)

If $k$ is odd, apply the translation $\lambda \mapsto \lambda + 1$; this replaces $k$ by $k + 3$ (which is even), replaces $d_i$ by $d_i + 2$ (still all even), and leaves $D(\lambda)$ unchanged. Thus we may assume both $k$ and $d_1, d_2, d_3$ are even. Then every element of $F = \{k - d_i,\, d_j + d_\ell - k\}$ is even. Restricting $(1)$ to $2\mathbb{Z}$ and dividing every element by $2$ gives
$$\mathbb{Z} = F' \sqcup I'_V \sqcup \bigsqcup_{i=1}^3 (d'_i - I'_V),$$
where $I'_V := \{t \in \mathbb{Z} : 2t \in I_V\}$, $d'_i := d_i / 2 \in \mathbb{Z}$, $k' := k / 2 \in \mathbb{Z}$, and $F' := \{t \in \mathbb{Z} : 2t \in F\} = \{k' - d'_i,\, d'_j + d'_\ell - k'\}$ has size $6$. Labelling the vertices of $K_3$ with $v'_i := k' - d'_i$, the edges of $K_3$ with $k' - v'_i - v'_j$, the vertices of $\mathcal{I}$ with $I'_V$, and each cross-edge between $v'_i$ and $x \in I'_V$ with $d'_i - x$ defines a valid edge-magic $\mathbb{Z}$-labelling $\lambda'$ of $K_3 + \mathcal{I}$ with edge constant $k'$ and $D(\lambda') = \gcd(d'_2 - d'_1, d'_3 - d'_1) = D(\lambda)/2 < D(\lambda)$, contradicting minimality of $D(\lambda)$.

### Case 2: $e_d = 1$ (one of $d_1, d_2, d_3$ even, two odd)

Apply Lemma 1 to obtain $M = 4\mu$, $K$, $b, c, u, v$, and set $I_1 = I_2 = I_V$, $F_1 = F_2 = F$, $b_1 = b_2 = b$, $\tilde{c}_1 = \tilde{c}_2 = c$, $u_1 = u_2 = u$, $v_1 = v_2 = v$, $e'_i = d_i$, $M' = M$, $K' = K$. Then $(2)$ gives $(4)$ with $\varepsilon = d(-1) = 1 - 1 - 1 = -1$, and $T_1 = T_2 =: T$. By Lemma 2, $2 T(-1) = T(-1) - (-1) T(-1) = 0$, so $T(-1) = 0$.

Now evaluate $(7)$ at $w = -1$: since $d(-1) = -1$, we obtain
$$0 = (-1 + 1) I_{\mathrm{mid}}(-1) + T(-1) = -f(-1).$$
However, writing $(d_1, d_2, d_3) \equiv (0, 1, 1) \pmod 2$ (after relabelling), the pairwise sums satisfy $(d_2 + d_3, d_1 + d_3, d_1 + d_2) \equiv (0, 1, 1) \pmod 2$ as well, so
$$f(-1) = \sum_{i=1}^3 (-1)^{k - d_i} + \sum_{1 \le j < \ell \le 3} (-1)^{d_j + d_\ell - k} = (-1)^k(1 - 1 - 1) + (-1)^{-k}(1 - 1 - 1) = -2(-1)^k = \pm 2 \neq 0,$$
a contradiction.

### Case 3: $e_d = 2$ (two of $d_1, d_2, d_3$ even, one odd)

Apply Lemma 1 to obtain $M = 4\mu$, $K$, $b, c, u, v$, and apply Lemma 3 with $I_1 = I_2 = I_V$, $F_1 = F_2 = F$, $M' = M$, $K' = K$. Evaluating $(7)$ at $w = 1$ gives
$$4 |I_{\mathrm{mid}}| + T(1) = -|F| = -6.$$
Since $T(1) = u(1) + v(1) - (2K - 1)$, this implies
$$u(1) + v(1) = 2K - 7 - 4|I_{\mathrm{mid}}| \equiv 1 \pmod 2. \tag{8}$$

On the other hand, define $\tilde{d}(w) := w d(w) = w^{d_1 + 1} + w^{d_2 + 1} + w^{d_3 + 1}$, $\tilde{b}(w) := b(w)$, and $\tilde{c}(w) := w^{-1} c(w) \in \mathbb{Z}[w, w^{-1}]$. Then:
- $\tilde{d}(w) \tilde{c}(w) + \tilde{b}(w) - g_M(w) = d(w) c(w) + b(w) - g_M(w) = (1 - w^M) u(w)$;
- $\tilde{d}(w^{-1}) \tilde{b}(w) + \tilde{c}(w) - g_M(w) = w^{-1}\bigl(d(w^{-1}) b(w) + c(w) - g_M(w)\bigr) + w^{-1} g_M(w) - g_M(w) = (1 - w^M) w^{-1}(v(w) + 1)$, since $w^{-1} g_M(w) - g_M(w) = w^{-1} - w^{M-1} = (1 - w^M) w^{-1}$.

Thus $\tilde{u}(w) := u(w)$ and $\tilde{v}(w) := w^{-1}(v(w) + 1)$ satisfy $(4)$ with $b_1 = b_2 = \tilde{b}$, $\tilde{c}_1 = \tilde{c}_2 = \tilde{c}$, $u_1 = u_2 = \tilde{u}$, $v_1 = v_2 = \tilde{v}$, and shifts $d_i + 1$ (which have one even and two odd entries, so $\tilde{d}(-1) = -1$). By Lemma 2, $2\tilde{T}(-1) = 0$, where $\tilde{T}(-1) = \tilde{u}(-1) + \tilde{v}(-1) + 1$, hence
$$0 = \tilde{u}(-1) + \tilde{v}(-1) + 1 = u(-1) - (v(-1) + 1) + 1 = u(-1) - v(-1).$$
Therefore $u(-1) = v(-1)$. Because $g(1) \equiv g(-1) \pmod 2$ for every Laurent polynomial $g \in \mathbb{Z}[w, w^{-1}]$, we conclude
$$u(1) + v(1) \equiv u(-1) + v(-1) = 2 u(-1) \equiv 0 \pmod 2,$$
contradicting $(8)$.

### Case 4: $e_d = 0$ ($d_1, d_2, d_3$ all odd)

Apply Lemma 1 to obtain $M = 4\mu$, $K$, $B, C$, $b, c, u, v$. Let $s \ge 1$ be the $2$-adic valuation of $D(\lambda) = \gcd(d_2 - d_1, d_3 - d_1)$, and set $m := 2^s \ge 2$. Write
$$e_1 := 0, \qquad e_2 := \frac{d_2 - d_1}{m}, \qquad e_3 := \frac{d_3 - d_1}{m},$$
so $d_i = d_1 + m e_i$ ($i = 1, 2, 3$), with $e_2, e_3 \in \mathbb{Z}$ not both even. Hence either one or two of $e_1, e_2, e_3$ are odd.

**Claim 4a ($m \mid \mu$, and $B, C$ are equidistributed modulo $m$).** Let $r_M := v_2(M) \ge 2$ and $t := \min(s, r_M) \ge 1$. For every $2^t$-th root of unity $\omega \neq 1$, its multiplicative order is $2^{t'}$ with $1 \le t' \le t \le \min(s, r_M)$. Thus $2^{t'} \mid M$, so $\omega^M = 1$ and $g_M(\omega) = 0$; and $2^{t'} \mid m$, so $d_1 \equiv d_2 \equiv d_3 \pmod{2^{t'}}$ and $d(\omega) = 3\omega^{d_1}$, $d(\omega^{-1}) = 3\omega^{-d_1}$. Evaluating $(2)$ at $z = \omega$ gives
$$3\omega^{d_1} c(\omega) + b(\omega) = 0, \qquad 3\omega^{-d_1} b(\omega) + c(\omega) = 0.$$
Substituting the second into the first gives $(1 - 9) b(\omega) = -8 b(\omega) = 0$, so $b(\omega) = c(\omega) = 0$. Therefore, for every residue class $r \in \{0, 1, \dots, 2^t - 1\}$, orthogonality of $2^t$-th roots of unity yields
$$|\{x \in B : x \equiv r \pmod{2^t}\}| = \frac{1}{2^t} \sum_{\omega^{2^t} = 1} \omega^{-r} b(\omega) = \frac{b(1)}{2^t} = \frac{\mu}{2^t},$$
and identically $|\{j \in C : j \equiv r \pmod{2^t}\}| = \mu / 2^t$. In particular, $2^t \mid \mu$. Since $M = 4\mu$, we have $v_2(\mu) = r_M - 2 < r_M$; hence $t \neq r_M$, forcing $t = s$ and $m = 2^s \mid \mu$. Thus $M' := M / m = 4(\mu / m)$ is a positive multiple of $4$ (in particular, even), and $K' := K / m$ is a positive multiple of $M'$.

**Claim 4b (Reduction to partner residue classes $(a, a')$ modulo $m$).** Let $a \in \{0, \dots, m - 1\}$ be the unique residue with $k - d_1 \equiv a \pmod m$, write $k - d_1 = mq + a$ ($q \in \mathbb{Z}$), and let $a' \in \{0, \dots, m - 1\}$ be the unique residue with $a' \equiv d_1 - a \pmod m$. Since $d_1$ is odd and $m = 2^s \ge 2$ is even, $2a \not\equiv d_1 \pmod m$, so $a \neq a'$. Define $\delta := (d_1 - a - a')/m \in \mathbb{Z}$ and $e'_i := e_i + \delta$ ($i = 1, 2, 3$). Note that adding $\delta$ to all three entries of $(e_1, e_2, e_3)$ either preserves or complements the number of odd entries, so either one or two of $e'_1, e'_2, e'_3$ are odd; hence $\varepsilon := d'(-1) = \sum_{i=1}^3 (-1)^{e'_i} \in \{+1, -1\}$, where $d'(w) := w^{e'_1} + w^{e'_2} + w^{e'_3}$.

For each $r \in \{a, a'\}$, define $I_r := \{t \in \mathbb{Z} : mt + r \in I_V\}$ and $F_r := \{t \in \mathbb{Z} : mt + r \in F\}$. Checking the shift identities:
- For any $x = mt + a$, we have $d_i - x = d_1 + m e_i - mt - a = m(e_i + \delta - t) + a' = m(e'_i - t) + a'$.
- For any $x = mt + a'$, we have $d_i - x = d_1 + m e_i - mt - a' = m(e_i + \delta - t) + a = m(e'_i - t) + a$.
- The elements of $F$ satisfy $k - d_i = m(q - e_i) + a$ and $d_j + d_\ell - k = d_1 - a + m(e_j + e_\ell - q) = m(\delta - q + e_j + e_\ell) + a'$.

Therefore $F_a = \{q - e_1, q - e_2, q - e_3\}$ and $F_{a'} = \{\delta - q + e_2 + e_3, \delta - q + e_1 + e_3, \delta - q + e_1 + e_2\}$ (each of size $3$, since $|F| = 6$ and $a \neq a'$), and restricting $(1)$ to the residue classes $a$ and $a'$ modulo $m$ yields $(6)$ with $(I_1, I_2) = (I_a, I_{a'})$ and $(F_1, F_2) = (F_a, F_{a'})$.

Next, for each $r \in \{a, a'\}$, let $r^* \in \{0, \dots, m - 1\}$ satisfy $r^* \equiv -r \pmod m$, and set $\eta_r := (r + r^*)/m \in \{0, 1\}$ (so $\eta_0 = 0$ and $\eta_r = 1$ for $1 \le r \le m - 1$). Define
$$B_r := \{(x - r)/m : x \in B,\, x \equiv r \pmod m\}, \qquad C_r := \{(j - r^*)/m : j \in C,\, j \equiv r^* \pmod m\},$$
both subsets of $\{0, \dots, M' - 1\}$ of size $\mu/m$, and set $b_r(w) := \sum_{x \in B_r} w^x$ and $\tilde{c}_r(w) := w^{\eta_r} \sum_{j \in C_r} w^j \in \mathbb{Z}[w]$. We check the tail expansions of $p_r(w) = \sum_{t \ge 0,\, t \in I_r} w^t$ and $q_r(w) = \sum_{t \le -1,\, t \in I_r} w^{-t}$:
- Since $0 \le r < m$ and $K = m K'$, we have $mt + r \ge 0 \iff t \ge 0$, $mt + r \le -1 \iff t \le -1$, and $mt + r \ge K \iff t \ge K'$. For $t \ge K'$, $mt + r \in I_V \iff (mt + r) \bmod M \in B \iff (t \bmod M') \in B_r$, so $p_r(w) = P_r(w) + w^{K'} b_r(w)/(1 - w^{M'})$ for a polynomial $P_r \in \mathbb{Z}[w]$.
- For the negative tail: if $r = 0$ ($\eta_0 = 0, r^* = 0$), then $mt \le -K \iff -t \ge K'$, and $-mt \in I_V$ has $(-mt) \bmod M \in C \iff ((-t) \bmod M') \in C_0$, giving tail $w^{K'} \tilde{c}_0(w)/(1 - w^{M'})$. If $1 \le r \le m - 1$ ($\eta_r = 1, r^* = m - r$), then $mt + r \le -K \iff t \le -K' - 1$; writing $n := -t - 1 \ge K'$, we have $-(mt + r) = mn + r^* \ge K$, so $t \in I_r \iff (mn + r^*) \bmod M \in C \iff (n \bmod M') \in C_r$, and $w^{-t} = w^{n + 1}$ gives tail $w^{K' + 1} \sum_{j \in C_r} w^j / (1 - w^{M'}) = w^{K'} \tilde{c}_r(w) / (1 - w^{M'})$. Thus $q_r(w) = Q_r(w) + w^{K'} \tilde{c}_r(w)/(1 - w^{M'})$ for a polynomial $Q_r \in \mathbb{Z}[w]$.

From $(6)$, just as in Lemma 1, there exist Laurent polynomials $r_1, s_1, r_2, s_2 \in \mathbb{Z}[w, w^{-1}]$ such that
$$d'(w) q_a(w) + p_{a'}(w) = \frac{1}{1 - w} + r_1(w), \qquad d'(w^{-1}) p_a(w) + q_{a'}(w) = \frac{1}{1 - w} + s_1(w),$$
$$d'(w) q_{a'}(w) + p_a(w) = \frac{1}{1 - w} + r_2(w), \qquad d'(w^{-1}) p_{a'}(w) + q_a(w) = \frac{1}{1 - w} + s_2(w).$$
Substituting the tail expansions, multiplying by $1 - w^{M'}$, and using $w^{K'} \equiv 1 \pmod{1 - w^{M'}}$ (since $M' \mid K'$) yields $u_1, v_1, u_2, v_2 \in \mathbb{Z}[w, w^{-1}]$ satisfying $(4)$ with $(b_1, b_2, \tilde{c}_1, \tilde{c}_2) = (b_a, b_{a'}, \tilde{c}_a, \tilde{c}_{a'})$ (again, exact division by $1 - w^{M'}$ in $\mathbb{Q}[w, w^{-1}]$ preserves integer coefficients).

Therefore both Lemma 2 and Lemma 3 apply. Evaluating $(7)$ at $w = -1$ gives
$$\varepsilon I_{\mathrm{mid}, a}(-1) + I_{\mathrm{mid}, a'}(-1) + T_{a'}(-1) = -f_{a'}(-1),$$
$$\varepsilon I_{\mathrm{mid}, a'}(-1) + I_{\mathrm{mid}, a}(-1) + T_a(-1) = -f_a(-1).$$
Multiplying the second equation by $\varepsilon$, subtracting from the first, and using $\varepsilon^2 = 1$ together with Lemma 2 ($T_{a'}(-1) - \varepsilon T_a(-1) = 0$) yields
$$f_{a'}(-1) - \varepsilon f_a(-1) = 0. \tag{9}$$

**Claim 4c ($|f_{a'}(-1) - \varepsilon f_a(-1)| = 2$).** Using $e'_i = e_i + \delta$ and $e_1 + e_2 + e_3 = e_2 + e_3$, we compute:
$$f_a(-1) = \sum_{i=1}^3 (-1)^{q - e_i} = (-1)^{q + \delta} \sum_{i=1}^3 (-1)^{e'_i} = (-1)^{q + \delta} \varepsilon,$$
$$f_{a'}(-1) = \sum_{i=1}^3 (-1)^{\delta - q + e_1 + e_2 + e_3 - e_i} = (-1)^{q + e_2 + e_3} \sum_{i=1}^3 (-1)^{e_i + \delta} = (-1)^{q + e_2 + e_3} \varepsilon.$$
(Here we used $(-1)^{\delta - e_i} = (-1)^{e_i + \delta}$ and $(-1)^{-q} = (-1)^q$.) Since $e'_1 + e'_2 + e'_3 = e_2 + e_3 + 3\delta \equiv e_2 + e_3 + \delta \pmod 2$, we obtain
$$f_{a'}(-1) - \varepsilon f_a(-1) = \varepsilon (-1)^{q + \delta}\bigl((-1)^{e'_1 + e'_2 + e'_3} - \varepsilon\bigr).$$
- If one of $e'_1, e'_2, e'_3$ is odd and two are even, then $(-1)^{e'_1 + e'_2 + e'_3} = -1$ and $\varepsilon = +1$, so $(-1)^{e'_1 + e'_2 + e'_3} - \varepsilon = -2$.
- If two of $e'_1, e'_2, e'_3$ are odd and one is even, then $(-1)^{e'_1 + e'_2 + e'_3} = +1$ and $\varepsilon = -1$, so $(-1)^{e'_1 + e'_2 + e'_3} - \varepsilon = +2$.

In both cases $|f_{a'}(-1) - \varepsilon f_a(-1)| = 2$, contradicting $(9)$.

All four cases $e_d \in \{0, 1, 2, 3\}$ lead to a contradiction. Hence no edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$ exists. $\blacksquare$

---

## Scope and Non-Claims

- **Scope:** This proof answers in the negative the exact open problem stated in Cavenagh, Combe, and Nelson (*Electron. J. Combin.* **13**, 2006, `#R92`, Section 5, p. 18): there does not exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$ (for any choice of vertex labels of $K_3$, consecutive or non-consecutive, and any edge constant $k \in \mathbb{Z}$).
- **Non-Claims:**
  - This proof has **not** undergone external peer review and has **not** been formalized in Lean 4 or any other interactive proof assistant.
  - It does **not** classify edge-magic $A$-labellings of $K_3 + \mathcal{I}$ over other countable abelian groups $A \not\cong \mathbb{Z}$ (e.g., $\mathbb{Q}$ or groups with torsion), nor does it classify edge-magic $\mathbb{Z}$-labellings of $H + \mathcal{I}$ for other finite graphs $H$ with non-consecutive vertex labels (such as $K_n + \mathcal{I}$ for $n \ge 4$).
  - The companion script `verify.py` performs pure exact-integer computational verification of the lemmas, algebraic identities, exhaustive small-modulus checks, descent/2-adic splitting identities, and consistency with the paper's known positive examples ($K_{1,2} + \mathcal{I}$ and $K_2 + \mathcal{I}$); it serves as an independent sanity check and does not replace the general mathematical proof above.
