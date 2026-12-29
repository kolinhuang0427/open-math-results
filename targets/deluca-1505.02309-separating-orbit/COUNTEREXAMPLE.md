# Counterexample to de Luca–Zamboni Question (`arXiv:1505.02309v1`, §5, L539–540)

We prove that the answer to the following question of A. de Luca and L. Q. Zamboni (*"On prefixal factorizations of words"*, `arXiv:1505.02309v1`, §5, L539–540 / *European Journal of Combinatorics* **52**:59–73, 2016, `doi:10.1016/j.ejc.2015.08.007`) is **NO**:

> *"Let $x \in \mathbb{A}^\omega$ be uniformly recurrent. Given a finite coloring $\varphi : \mathbb{A}^+ \to C$ does there exist a finite (possibly empty) set $\mathcal{A} \subset \Omega(x)$ such that for each $y \in \Omega(x)$ we have that $y$ admits a $\varphi$-monochromatic factorization if and only if $y \notin \mathcal{A}$?"*

Specifically:
- **Theorem 1** constructs a uniformly recurrent word $x \in \mathbb{A}^\omega$ over $\mathbb{A} = \{0, 1\}^2$ and a surjective **$2$-coloring** $\varphi : \mathbb{A}^+ \to \{0, 1\}$ such that the set of words in $\Omega(x)$ admitting no $\varphi$-monochromatic factorization is **uncountably infinite** (and is a proper subset of $\Omega(x)$ whose complement is also uncountable and contains an explicit shift of $x$).
- **Theorem 2** encodes $x$ into a binary uniformly recurrent word $x' \in \{0, 1\}^\omega$ via a self-synchronizing $5$-bit code and gives a surjective **$10$-coloring** $\psi : \{0, 1\}^+ \to C$ ($|C| = 10$) with the same property, showing the answer remains **NO** even when restricted to the binary alphabet $\mathbb{A} = \{0, 1\}$.

The proof is completely self-contained (the separating $2$-coloring Lemma 3 is due to Wojcik and Zamboni [`1608.03519v3`, Theorem 1] and is reproduced in full below).

---

## 1. Preliminaries and Three Short Lemmas

For any $t \in \mathbb{R}$, write $\lfloor t \rfloor \in \mathbb{Z}$ for its floor and $\{t\} = t - \lfloor t \rfloor \in [0, 1)$ for its fractional part, and identify the torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $[0, 1)$ via $t \bmod 1 \mapsto \{t\}$. For any irrational $\gamma \in (0, 1)$ and any $\theta \in [0, 1)$, define the lower Sturmian word $s^-_{\gamma, \theta} \in \{0, 1\}^\omega$ by
$$(s^-_{\gamma, \theta})_n := \lfloor (n + 1)\gamma + \theta \rfloor - \lfloor n\gamma + \theta \rfloor \qquad (n \ge 0).$$
Since $0 < \gamma < 1$, we have $\lfloor t + \gamma \rfloor - \lfloor t \rfloor = \lfloor \{t\} + \gamma \rfloor \in \{0, 1\}$, so setting $A_0(\gamma) := [0, 1 - \gamma)$ and $A_1(\gamma) := [1 - \gamma, 1)$ gives
$$(s^-_{\gamma, \theta})_n = a \iff \{n\gamma + \theta\} \in A_a(\gamma) \qquad (a \in \{0, 1\},\ n \ge 0). \tag{1}$$

Set $\alpha := \sqrt{2} - 1$ and $\beta := \sqrt{3} - 1$. Then $\alpha, \beta \in (0, 1)$ (since $1 < \sqrt{2} < \sqrt{3} < 2$), and both are irrational.

### Lemma 1 ($\mathbb{Q}$-independence and right-continuity of Sturmian cylinders)
1. *The real numbers $1, \alpha, \beta$ are linearly independent over $\mathbb{Q}$.*
2. *For any irrational $\gamma \in (0, 1)$, any $\theta \in [0, 1)$, and any integer $L \ge 1$, there exists $\varepsilon > 0$ such that for every $s \in \mathbb{T}$ represented in $[\theta, \theta + \varepsilon)$ (modulo $1$), the words $s^-_{\gamma, \{s\}}$ and $s^-_{\gamma, \theta}$ agree on their first $L$ letters.*
3. *For any irrational $\gamma \in (0, 1)$, the map $\theta \mapsto s^-_{\gamma, \theta}$ from $[0, 1)$ to $\{0, 1\}^\omega$ is injective.*

**Proof.**
(1) It suffices to show $1, \sqrt{2}, \sqrt{3}$ are $\mathbb{Q}$-linearly independent. Suppose $p + q\sqrt{2} + r\sqrt{3} = 0$ with $p, q, r \in \mathbb{Q}$. If $r = 0$, irrationality of $\sqrt{2}$ gives $p = q = 0$. If $r \neq 0$, squaring $p + q\sqrt{2} = -r\sqrt{3}$ yields $(p^2 + 2q^2 - 3r^2) + 2pq\sqrt{2} = 0$. By irrationality of $\sqrt{2}$, we get $pq = 0$ and $p^2 + 2q^2 = 3r^2$. If $p = 0$, then $2(q/r)^2 = 3$, impossible by comparing the $2$-adic valuation (odd on LHS, even on RHS); if $q = 0$, then $(p/r)^2 = 3$, impossible by comparing the $3$-adic valuation (even on LHS, odd on RHS).

(2) For each $j \in \{0, \dots, L - 1\}$, let $a_j := (s^-_{\gamma, \theta})_j \in \{0, 1\}$ and $t_j := \{j\gamma + \theta\} \in A_{a_j}(\gamma)$. Since each $A_a(\gamma)$ is of the form $[u, v)$ with $0 \le u < v \le 1$, we have $\varepsilon_j := v - t_j > 0$ and $t_j + \varepsilon_j = v \le 1$. Set $\varepsilon := \min_{0 \le j < L} \varepsilon_j > 0$. For any $\delta \in [0, \varepsilon)$ and any $j \in \{0, \dots, L - 1\}$, we have $0 \le t_j \le t_j + \delta < t_j + \varepsilon_j = v \le 1$, so $\{j\gamma + (\theta + \delta)\} = t_j + \delta \in [t_j, v) \subseteq A_{a_j}(\gamma)$, hence $(s^-_{\gamma, \{\theta + \delta\}})_j = a_j$ by (1).

(3) Let $0 \le \theta_1 < \theta_2 < 1$ and put $\delta := \theta_2 - \theta_1 \in (0, 1)$. Consider the open arcs $U := (1 - \gamma, 1)$ and $V := (0, 1 - \gamma)$ in $\mathbb{T}$. We claim that $U \cap (V - \delta) \neq \emptyset$ (modulo $1$). Indeed, if $U + \delta$ did not intersect $V$, then $U + \delta \subseteq \mathbb{T} \setminus V = \overline{U} = [1 - \gamma, 1]$ (in $\mathbb{T}$); since $U + \delta$ is an open arc of length $\gamma$ contained in the closed arc $[1 - \gamma, 1]$ of the same length $\gamma < 1$, this forces $U + \delta = U$ and hence their left endpoints coincide modulo $1$, giving $1 - \gamma + \delta \equiv 1 - \gamma \pmod 1$, i.e., $\delta \equiv 0 \pmod 1$, contradicting $0 < \delta < 1$. Thus $U \cap (V - \delta)$ is a nonempty open subset of $\mathbb{T}$. Since $\gamma$ is irrational, $\{n\gamma + \theta_1\}_{n \ge 0}$ is dense in $\mathbb{T}$ (by Kronecker's theorem), so there exists $n \ge 0$ with $\{n\gamma + \theta_1\} \in U \cap (V - \delta)$. Then $\{n\gamma + \theta_1\} \in U \subseteq A_1(\gamma)$ while $\{n\gamma + \theta_2\} = \{n\gamma + \theta_1 + \delta\} \in V \subseteq A_0(\gamma)$, giving $(s^-_{\gamma, \theta_1})_n = 1 \neq 0 = (s^-_{\gamma, \theta_2})_n$. $\square$

### Lemma 2 (Uniform recurrence and product slice in $\Omega(x)$)
*Let $x_1 := s^-_{\alpha, 0}$, $x_2 := s^-_{\beta, 0}$, and define $x \in (\{0, 1\}^2)^\omega$ by $x_n := ((x_1)_n, (x_2)_n)$ for $n \ge 0$. Then:*
1. *$x_1$ is not (purely) periodic.*
2. *$x$ is uniformly recurrent.*
3. *For every $\theta \in [0, 1)$, the word $(x_1, s^-_{\beta, \theta})$ (defined at position $n$ as $((x_1)_n, (s^-_{\beta, \theta})_n)$) belongs to $\Omega(x)$.*

**Proof.**
(1) For every $N \ge 1$, telescoping gives $\sum_{n=0}^{N-1} (x_1)_n = \lfloor N\alpha \rfloor - \lfloor 0 \rfloor = \lfloor N\alpha \rfloor$, so $\lim_{N \to \infty} \frac{1}{N}\sum_{n=0}^{N-1} (x_1)_n = \alpha = \sqrt{2} - 1 \notin \mathbb{Q}$. Every purely periodic word of period $p \ge 1$ has rational limiting frequency of $1$s (equal to $\frac{1}{p}\sum_{n=0}^{p-1} (x_1)_n$), so $x_1$ is not periodic.

(2) Consider the translation $R : \mathbb{T}^2 \to \mathbb{T}^2$, $R(t_1, t_2) := (t_1 + \alpha, t_2 + \beta) \pmod 1$. Because $1, \alpha, \beta$ are $\mathbb{Q}$-linearly independent (Lemma 1(1)), Kronecker's theorem implies that for every $z \in \mathbb{T}^2$, the forward orbit $\{R^k(z) : k \ge 0\}$ is dense in $\mathbb{T}^2$. *(Equivalently, by Weyl's criterion: for every $(h_1, h_2) \in \mathbb{Z}^2 \setminus \{(0,0)\}$, $h_1\alpha + h_2\beta \notin \mathbb{Z}$, so $\frac{1}{N}\sum_{k=0}^{N-1} e^{2\pi i k(h_1\alpha + h_2\beta)} \to 0$, hence $\{R^k(z)\}_{k \ge 0}$ is equidistributed and in particular dense in $\mathbb{T}^2$.)*

Let $U$ be any nonempty factor of $x$, say $U = x[m..m + L)$ with $m \ge 0$ and $L \ge 1$ (using half-open indexing $w[a..b) = w_a w_{a+1} \cdots w_{b-1}$). Since $x[m..m+L) = (s^-_{\alpha, \{m\alpha\}}[0..L), s^-_{\beta, \{m\beta\}}[0..L))$, Lemma 1(2) yields $\varepsilon_1, \varepsilon_2 > 0$ such that for every $(s_1, s_2)$ in the nonempty open box
$$B := (\{m\alpha\}, \{m\alpha\} + \varepsilon_1) \times (\{m\beta\}, \{m\beta\} + \varepsilon_2) \subset \mathbb{T}^2,$$
we have $(s^-_{\alpha, \{s_1\}}[0..L), s^-_{\beta, \{s_2\}}[0..L)) = U$. For every $z \in \mathbb{T}^2$, density of $\{R^k(z)\}_{k \ge 0}$ gives some $k \ge 0$ with $R^k(z) \in B$, i.e., $z \in R^{-k}(B)$. Thus $\{R^{-k}(B)\}_{k \ge 0}$ is an open cover of the compact space $\mathbb{T}^2$, so there exists $G \ge 0$ with $\mathbb{T}^2 = \bigcup_{k=0}^{G} R^{-k}(B)$. Setting $K := G + L$, consider any factor $x[n..n + K)$ of $x$ of length $K$. Applying the cover to $z = R^n(0, 0)$ yields $k \in \{0, \dots, G\}$ such that $R^{n+k}(0, 0) \in B$, which means $x[n + k..n + k + L) = U$. Since $n \le n + k$ and $n + k + L \le n + G + L = n + K$, $U$ occurs in $x[n..n + K)$. Hence $x$ is uniformly recurrent.

(3) Fix $\theta \in [0, 1)$, and let $y := (x_1, s^-_{\beta, \theta})$. To prove $y \in \Omega(x)$, it suffices to show that every nonempty prefix $y[0..L)$ ($L \ge 1$) is a factor of $x$ (since every factor of $y$ is a factor of some prefix of $y$). By Lemma 1(2) applied to $(\alpha, 0)$ and $(\beta, \theta)$, there exist $\varepsilon_1, \varepsilon_2 > 0$ such that every $(s_1, s_2)$ in the nonempty open box $B' := (0, \varepsilon_1) \times (\theta, \theta + \varepsilon_2) \subset \mathbb{T}^2$ satisfies $(s^-_{\alpha, \{s_1\}}[0..L), s^-_{\beta, \{s_2\}}[0..L)) = y[0..L)$. By density of $\{R^n(0, 0)\}_{n \ge 0}$ in $\mathbb{T}^2$, there exists $n \ge 0$ with $R^n(0, 0) \in B'$, giving $x[n..n + L) = y[0..L) \in \mathrm{Fact}(x)$. Therefore $y \in \Omega(x)$. $\square$

### Lemma 3 (Self-contained separating $2$-coloring for $x_1$, after Wojcik–Zamboni [`1608.03519v3`, Thm. 1])
*Let $w \in \{0, 1\}^\omega$ be any non-periodic infinite word. Endow $\{0, 1\}$ with $0 \prec 1$ and extend $\prec$ lexicographically to $\{0, 1\}^+$ (on equal-length words) and to $\{0, 1\}^\omega$. For $n \ge 1$, let $P_w(n) := w[0..n)$. Define $\varphi_w : \{0, 1\}^+ \to \{0, 1\}$ by*
$$\varphi_w(u) := \begin{cases} 0 & \text{if } u \prec P_w(|u|),\ \text{or if } u = P_w(|u|) \text{ and } w \prec s \text{ where } w = us, \\ 1 & \text{if } P_w(|u|) \prec u,\ \text{or if } u = P_w(|u|) \text{ and } s \prec w \text{ where } w = us. \end{cases}$$
*Then $\varphi_w$ is well-defined and $w$ admits no $\varphi_w$-monochromatic factorization.*

**Proof.** Because $w$ is not purely periodic, no nonempty prefix $u$ satisfies $w = uw$ (otherwise $w = u^\omega$), so every proper suffix $s$ satisfies either $w \prec s$ or $s \prec w$. Thus $\varphi_w$ is well-defined.

Suppose for contradiction that $w = u_1 u_2 u_3 \cdots$ is a $\varphi_w$-monochromatic factorization with each $u_i \in \{0, 1\}^+$. Replacing the order $0 \prec 1$ by the reversed order $1 \prec' 0$ flips every strict comparison on equal-length words and on distinct infinite words, and therefore replaces $\varphi_w$ by $1 - \varphi_w$. Hence we may assume without loss of generality that $\varphi_w(u_i) = 0$ for all $i \ge 1$.

For each $k \ge 1$, let $y_k := u_{k+1} u_{k+2} \cdots \in \{0, 1\}^\omega$ (so $w = u_1 \cdots u_k y_k$), let $p_k := w \wedge y_k$ be the longest common prefix of $w$ and $y_k$ (which is finite since $y_k \neq w$), and set $S_k := |u_1 \cdots u_k| + |p_k| \in \mathbb{N}$. We prove by induction on $k \ge 1$ that $\varphi_w(u_1 \cdots u_k) = 0$ (i.e., $w \prec y_k$) and, for all $k \ge 1$, that $S_{k+1} \le S_k$:
- **Base case ($k = 1$):** $\varphi_w(u_1) = 0$ and $u_1 = P_w(|u_1|)$ directly give $w \prec y_1$.
- **Inductive step:** Assume $w \prec y_k$. Since $p_k = w \wedge y_k$, we can write $w = p_k 0 z'$ and $y_k = p_k 1 z''$ for some $z', z'' \in \{0, 1\}^\omega$.
  First, $|u_{k+1}| \le |p_k|$: otherwise $p_k 1$ would be a prefix of $u_{k+1}$ while $p_k 0$ is a prefix of $w$, giving $P_w(|u_{k+1}|) \prec u_{k+1}$ and hence $\varphi_w(u_{k+1}) = 1$, a contradiction.
  Thus we can write $p_k = u_{k+1} v$ for some $v \in \{0, 1\}^*$, so $w = u_{k+1} v 0 z'$ and $y_{k+1} = v 1 z''$ (since $y_k = u_{k+1} y_{k+1} = u_{k+1} v 1 z''$). Because $u_{k+1} = P_w(|u_{k+1}|)$ and $\varphi_w(u_{k+1}) = 0$, we have $w \prec v 0 z'$. Comparing the prefixes of length $|v| + 1$ of $w$ and $v 0 z'$ yields $P_w(|v| + 1) \preccurlyeq v 0$. Since $v 0 \prec v 1 = P_{y_{k+1}}(|v| + 1)$, it follows that $P_w(|v| + 1) \prec P_{y_{k+1}}(|v| + 1)$. Hence:
  1. $w \prec y_{k+1}$, i.e., $\varphi_w(u_1 \cdots u_{k+1}) = 0$; and
  2. $|p_{k+1}| = |w \wedge y_{k+1}| \le |v| = |p_k| - |u_{k+1}|$, so $S_{k+1} = |u_1 \cdots u_k| + |u_{k+1}| + |p_{k+1}| \le |u_1 \cdots u_k| + |p_k| = S_k$.

By induction, $S_k \le S_1 < \infty$ for all $k \ge 1$. This contradicts $S_k \ge |u_1 \cdots u_k| \ge k \to \infty$. $\square$

---

## 2. Main Disproof (4-Letter Alphabet, 2 Colors)

### Theorem 1
*Let $\mathbb{A} := \{0, 1\}^2$, let $x = (x_1, x_2) \in \mathbb{A}^\omega$ be as in Lemma 2 (where $x_1 = s^-_{\alpha, 0}$, $x_2 = s^-_{\beta, 0}$, $\alpha = \sqrt{2} - 1$, $\beta = \sqrt{3} - 1$), and let $\pi_1 : \mathbb{A}^+ \to \{0, 1\}^+$ be the morphism projecting each letter $(a, b) \mapsto a$. Define the $2$-coloring $\varphi : \mathbb{A}^+ \to \{0, 1\}$ by*
$$\varphi(U) := \varphi_{x_1}(\pi_1(U)) \qquad (U \in \mathbb{A}^+),$$
*where $\varphi_{x_1}$ is given by Lemma 3 (well-defined by Lemma 2(1)). Then:*
1. *$x$ is uniformly recurrent, and both colors $0, 1$ occur on $\mathrm{Fact}^+(x)$.*
2. *The set $\mathcal{E}(\varphi) := \{y \in \Omega(x) : y \text{ admits no } \varphi\text{-monochromatic factorization}\}$ contains $\{(x_1, s^-_{\beta, \theta}) : \theta \in [0, 1)\}$, and is therefore **uncountably infinite** (in particular, **not finite**).*
3. *The complement $\Omega(x) \setminus \mathcal{E}(\varphi)$ is nonempty (indeed, uncountable), containing every $(y_1, y_2) \in \Omega(x)$ with $(y_1)_0 = 1$ (e.g., $\mathcal{S}^2(x)$).*

**Proof.**
(1) Uniform recurrence holds by Lemma 2(2). Using $2/5 < \alpha = \sqrt{2} - 1 < 1/2$ (certified by $7^2 = 49 < 50 = (5\sqrt{2})^2$ and $2 < 9/4 = (3/2)^2$):
- $0 < \alpha < 1/2 \implies (x_1)_0 = \lfloor \alpha \rfloor = 0$;
- $4/5 < 2\alpha < 1 \implies (x_1)_1 = \lfloor 2\alpha \rfloor - \lfloor \alpha \rfloor = 0$;
- $6/5 < 3\alpha < 3/2 \implies (x_1)_2 = \lfloor 3\alpha \rfloor - \lfloor 2\alpha \rfloor = 1 - 0 = 1$.

Hence $x_1[0..2) = 00$ and $\mathcal{S}^2(x_1)$ begins with $1 \succ 0 = (x_1)_0$, so $x_1 \prec \mathcal{S}^2(x_1)$ and $\varphi(x[0..2)) = \varphi_{x_1}(00) = 0$. Meanwhile $\pi_1(x[2..3)) = 1 \succ 0 = P_{x_1}(1)$, so $\varphi(x[2..3)) = \varphi_{x_1}(1) = 1$.

(2) By Lemma 2(3), every word $y_\theta := (x_1, s^-_{\beta, \theta})$ ($\theta \in [0, 1)$) lies in $\Omega(x)$. By Lemma 1(3), the words $\{y_\theta : \theta \in [0, 1)\}$ are pairwise distinct, so this subset of $\Omega(x)$ is uncountable. Fix any $\theta \in [0, 1)$ and suppose for contradiction that $y_\theta = U_0 U_1 U_2 \cdots$ is a $\varphi$-monochromatic factorization with $U_i \in \mathbb{A}^+$ and $\varphi(U_i) = c \in \{0, 1\}$ for all $i \ge 0$. Applying the letter-to-letter morphism $\pi_1$ yields a factorization $x_1 = \pi_1(U_0)\pi_1(U_1)\pi_1(U_2)\cdots$ into nonempty words with $\varphi_{x_1}(\pi_1(U_i)) = \varphi(U_i) = c$ for all $i \ge 0$, contradicting Lemma 3. Hence $y_\theta \in \mathcal{E}(\varphi)$ for all $\theta \in [0, 1)$.

(3) Take any $y = (y_1, y_2) \in \Omega(x)$ with $(y_1)_0 = 1$. (Such $y$ exist: $\mathcal{S}^2(x) \in \Omega(x)$ satisfies $(\mathcal{S}^2(x_1))_0 = (x_1)_2 = 1$; moreover, $(s^-_{\alpha, \theta_1}, s^-_{\beta, \theta_2}) \in \Omega(x)$ for all $(\theta_1, \theta_2) \in [1 - \alpha, 1) \times [0, 1)$ by the same Lemma 1(2) + Kronecker argument.) Since $y_1 \in \Omega(x_1)$ and $x_1$ is uniformly recurrent (and contains $1$), the letter $1$ occurs infinitely often in $y_1$, say at indices $0 = k_0 < k_1 < k_2 < \cdots$. Setting $U_i := y[k_i..k_{i+1}) \in \mathbb{A}^+$, every word $\pi_1(U_i)$ starts with $(y_1)_{k_i} = 1 \succ 0 = P_{x_1}(1)$, so $P_{x_1}(|\pi_1(U_i)|) \prec \pi_1(U_i)$ and hence $\varphi(U_i) = 1$ for all $i \ge 0$. Thus $y \notin \mathcal{E}(\varphi)$. $\square$

*(Remark: Even for Question L539–540 interpreted with the requirement that every color be used, and that $\mathcal{A}$ be a proper subset of $\Omega(x)$, Theorem 1 satisfies all conditions and proves no finite such $\mathcal{A}$ exists.)*

---

## 3. Upgrade to Binary Alphabet ($\mathbb{A} = \{0, 1\}$, 10 Colors)

### Theorem 2
*Define the fixed-length morphism $c : (\{0, 1\}^2)^* \to \{0, 1\}^*$ by*
$$c(0, 0) = 11000, \qquad c(0, 1) = 11001, \qquad c(1, 0) = 11010, \qquad c(1, 1) = 11011,$$
*and put $C_0 := \{11000, 11001, 11010, 11011\}$. Let $x' := c(x) \in \{0, 1\}^\omega$, where $x = (x_1, x_2)$ is as in Lemma 2. Define the $10$-coloring $\psi : \{0, 1\}^+ \to \{0, 1, 2, 3, \text{\texttt{0}}, \text{\texttt{1}}, \text{\texttt{00}}, \text{\texttt{01}}, \text{\texttt{10}}, \text{\texttt{11}}\}$ by*
$$\psi(w) := \begin{cases}
w & \text{if } |w| \le 2,\\
\varphi_{x_1}(\pi_1(c^{-1}(w))) & \text{if } |w| \ge 3 \text{ and } w \in C_0^+,\\
2 & \text{if } |w| \ge 3,\ w \notin C_0^+,\ \text{and } w \text{ starts with } 110,\\
3 & \text{if } |w| \ge 3 \text{ and } w \text{ does not start with } 110.
\end{cases}$$
*(Since every word in $C_0^+$ has length $\ge 5$ and starts with $110$, and $c$ is injective on $(\{0, 1\}^2)^*$, $\psi$ is well-defined.) Then $x'$ is uniformly recurrent, all $10$ colors occur on $\mathrm{Fact}^+(x')$, the set $\mathcal{E}(\psi) := \{z \in \Omega(x') : z \text{ admits no } \psi\text{-monochromatic factorization}\}$ is **uncountably infinite**, and $\Omega(x') \setminus \mathcal{E}(\psi)$ is nonempty (containing $\mathcal{S}^{10}(x')$).*

**Proof.**
1. **Synchronization:** For any $y \in (\{0, 1\}^2)^\omega$, the factor $110$ occurs in $c(y)$ **if and only if** the starting position is $\equiv 0 \pmod 5$. Indeed, any two consecutive codewords have the form $110ab\,110cd$ ($a, b, c, d \in \{0, 1\}$), whose length-$3$ factors at offsets $0, 1, 2, 3, 4$ are $110, 10a, 0ab, ab1, b11$; only offset $0$ equals $110$.
2. **Uniform recurrence of $x'$:** Any nonempty factor $w$ of $x'$ is contained in $c(U)$ for some finite factor $U$ of $x$. By Lemma 2(2), there exists $K \ge 1$ such that every length-$K$ factor of $x$ contains $U$. Any factor of $x'$ of length $5(K + 1)$ contains at least $K$ complete consecutive $5$-bit codeword blocks (since the first index $\equiv 0 \pmod 5$ inside an interval $[p, p + 5(K+1))$ is at most $p + 4$, leaving at least $5K$ further positions), hence contains $c(V)$ for some length-$K$ factor $V$ of $x$, hence contains $c(U)$ and therefore $w$.
3. **All $10$ colors occur on $\mathrm{Fact}^+(x')$:** Since every $(a, b) \in \{0, 1\}^2$ occurs in $x$ (by Kronecker's theorem on the four nonempty open boxes $A_a(\alpha) \times A_b(\beta)$), every codeword in $C_0$ occurs in $x'$. Thus `0`, `1`, `00`, `10`, `11` occur in $11000$, and `01` occurs in $11001$. Color `0` occurs on $c(x[0..2))$ and color `1` occurs on $c(x[2..3))$ (from Theorem 1(1)). Color `2` occurs on $1100$ (prefix of $11000$, length $4 \ge 3$, $\notin C_0^+$), and color `3` occurs on $100$ (factor of $11000$, length $3 \ge 3$, does not start with $110$).
4. **Uncountably many exceptions:** For every $\theta \in [0, 1)$, let $y_\theta := (x_1, s^-_{\beta, \theta}) \in \Omega(x)$ (Lemma 2(3)) and $z_\theta := c(y_\theta)$. Every prefix of $z_\theta$ of length $5L$ equals $c(y_\theta[0..L))$, which is a factor of $c(x) = x'$, so $z_\theta \in \Omega(x')$. Because $c$ and $\theta \mapsto s^-_{\beta, \theta}$ (Lemma 1(3)) are injective, $\{z_\theta : \theta \in [0, 1)\}$ is an uncountable subset of $\Omega(x')$.
   Suppose for contradiction that $z_\theta = W_0 W_1 W_2 \cdots$ is a $\psi$-monochromatic factorization with $\psi(W_i) = \gamma$ for all $i \ge 0$:
   - If $\gamma \in \{\text{\texttt{0}}, \text{\texttt{1}}, \text{\texttt{00}}, \text{\texttt{01}}, \text{\texttt{10}}, \text{\texttt{11}}\}$, then $W_i = \gamma$ for all $i$, so $z_\theta = \gamma^\omega$ has period $p := |\gamma| \in \{1, 2\}$. Then $(z_\theta)_{n + 5p} = (z_\theta)_n$ for all $n \ge 0$, so by injectivity of $c$, $(x_1)_{k + p} = (x_1)_k$ for all $k \ge 0$, contradicting Lemma 2(1).
   - If $\gamma = 3$, then $|W_0| \ge 3$ and $W_0$ is a prefix of $z_\theta \in C_0^\omega$, so $W_0$ starts with $110$, contradicting $\psi(W_0) = 3$.
   - If $\gamma = 2$, then $|W_0| \ge 3$ and $W_0 \notin C_0^+$. Because $W_0$ is a prefix of $z_\theta \in C_0^\omega$, we must have $|W_0| \not\equiv 0 \pmod 5$ (otherwise $W_0$ is the concatenation of the first $|W_0|/5$ codewords of $z_\theta$ and lies in $C_0^+$). Hence $W_1$ starts in $z_\theta$ at position $|W_0| \not\equiv 0 \pmod 5$ and has length $|W_1| \ge 3$. By (1), $W_1$ does not start with $110$, giving $\psi(W_1) = 3 \neq 2$, a contradiction.
   - If $\gamma \in \{0, 1\}$, then every $W_i \in C_0^+$, so writing $W_i = c(U_i)$ with $U_i \in (\{0, 1\}^2)^+$ gives $c(y_\theta) = z_\theta = c(U_0 U_1 U_2 \cdots)$. By injectivity of $c$, $y_\theta = U_0 U_1 U_2 \cdots$, hence $x_1 = \pi_1(U_0)\pi_1(U_1)\pi_1(U_2)\cdots$ with $\varphi_{x_1}(\pi_1(U_i)) = \psi(W_i) = \gamma$ for all $i \ge 0$, contradicting Lemma 3.
   Thus $z_\theta \in \mathcal{E}(\psi)$ for all $\theta \in [0, 1)$.
5. **Non-exception:** For $z := \mathcal{S}^{10}(x') = c(\mathcal{S}^2(x)) \in \Omega(x')$, we have $(\mathcal{S}^2(x_1))_0 = (x_1)_2 = 1$. Letting $0 = k_0 < k_1 < k_2 < \cdots$ be the indices with $(\mathcal{S}^2(x_1))_{k_i} = 1$ and setting $W_i := c(\mathcal{S}^2(x)[k_i..k_{i+1})) \in C_0^+$, every $\pi_1(c^{-1}(W_i))$ begins with $1 \succ 0 = (x_1)_0$, so $\psi(W_i) = 1$ for all $i \ge 0$. Hence $z \notin \mathcal{E}(\psi)$. $\square$

---

## 4. Explicit Non-Claims and Verification

- We do **not** claim to settle Conjecture `concol` (`1505.02309v1` L136–138), which was already settled by Wojcik and Zamboni (`arXiv:1608.03519v3` / *Mathematika* **64**, 2018, `doi:10.1112/s0025579317000377`).
- We do **not** claim that the exception set $\mathcal{E}(\varphi)$ is infinite for *every* finite coloring $\varphi$ (indeed, a constant coloring yields $\mathcal{E}(\varphi) = \emptyset$). Our disproof answers the exact universal question *"Given a finite coloring $\varphi : \mathbb{A}^+ \to C$ does there exist a finite set $\mathcal{A} \subset \Omega(x)$ ...?"* in the negative.
- We do **not** claim that the binary alphabet bound of $10$ colors in Theorem 2 is minimal.

`verify.py` (stdlib-only, zero-float, exact integer arithmetic, AST-checked) independently verifies:
1. Exact rational-squared brackets certifying $2/5 < \sqrt{2}-1 < 1/2$, $7/10 < \sqrt{3}-1 < 3/4$, $(x_1)_0 = 0, (x_1)_1 = 0, (x_1)_2 = 1$, and exact telescoping sums $\sum_{n=0}^{99} (x_1)_n = 41$ and $\sum_{n=0}^{99} (x_2)_n = 73$.
2. Exact computation (via integer inequalities `lo*lo <= d*n*n*q*q`) of prefixes of $x_1 = s^-_{\alpha, 0}$, $x_2 = s^-_{\beta, 0}$, $x = (x_1, x_2)$ (length $250$), and $x' = c(x)$ ($1250$ bits), confirming $\varphi(x[0..2)) = 0$, $\varphi(x[2..3)) = 1$, all $4$ pairs in $x[0..100)$, all $10$ colors of $\psi$ realized on $\mathrm{Fact}^+(x')$, and zero non-zero-mod-$5$ occurrences of `110` across all $1248$ windows of $x'$ and all $4^2 \cdot 5 = 80$ offsets of two-codeword pairs.
3. Exact verification of the Lemma 3 separating $2$-coloring invariant ($S_{k+1} \le S_k$) for color $0$ on $x_1$ and for color $1$ on the non-minimal shift $\mathcal{S}^2(x_1)$ (length $400$), plus exact verification of Theorem 1(3) / Theorem 2(5) color-$1$ factorization prefixes on $\mathcal{S}^2(x)$ and $\mathcal{S}^{10}(x')$.
4. Exact verification of distinctness of $s^-_{\beta, \theta}$ on $\theta \in \{0, 1/5, 2/5, 3/5, 4/5\}$, prefix-matching of $(x_1[0..10), s^-_{\beta, \theta}[0..10))$ inside $x[0..1000)$, and recurrence ($\ge 2$ occurrences in $x[0..1000)$) of all length-$\le 4$ factors of $x[0..50)$.

## References

1. A. de Luca and L. Q. Zamboni, *On prefixal factorizations of words*, `arXiv:1505.02309v1` (§5, L539–540) / *European Journal of Combinatorics* **52**:59–73 (Feb 2016), `doi:10.1016/j.ejc.2015.08.007` (`OA:W2159630352`).
2. C. Wojcik and L. Q. Zamboni, *Monochromatic factorisations of words and periodicity*, `arXiv:1608.03519v3` / *Mathematika* **64**(1):115–123 (2018), `doi:10.1112/s0025579317000377` (`OA:W2963816020`). *(Lemma 3 above is Theorem 1 of this paper, reproduced self-containedly.)*
