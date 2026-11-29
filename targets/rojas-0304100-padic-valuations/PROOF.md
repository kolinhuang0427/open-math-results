# Complete Resolution of $N_p(s)$, Refutation of Rojas (2003) `Theorem \ref{thm:abs}`, and $\mathbb{Z}_p$-Exponential Lower Bound

**Target:** `arXiv:math/0304100v2` (J. Maurice Rojas, *A Direct Ultrametric Approach to Additive Complexity and the Shub-Smale Tau Conjecture*, April 2003), `Theorem \ref{thm:abs}` (`L328–340`), quadratic conjecture (`L355–356`), `Lemma \ref{lemma:upper}` (`L642–682`), and `Theorem \ref{thm:padic}` proof (`L626–636`).

---

## 1. Preliminaries: Additive Complexity and the Valuation Transform

Recall `Definition \ref{dfn:add}` (`math/0304100v2` L292–310): a nonzero polynomial $f \in \mathbb{Z}[x]$ has additive complexity $\sigma(f) \le s$ if there exist integers $c_1, d_1, \dots, c_s, d_s, c_{s+1} \in \mathbb{Z}$ and nonnegative exponents $[m_{i,j}], [m'_{i,j}]$ with $X_0(x) = x$,
$$X_j(x) = c_j \prod_{i=0}^{j-1} X_i(x)^{m_{i,j}} + d_j \prod_{i=0}^{j-1} X_i(x)^{m'_{i,j}} \qquad (1 \le j \le s),$$
and $f(x) = c_{s+1} \prod_{i=0}^s X_i(x)^{m_{i,s+1}}$. For a prime $p$, $N_p(s)$ is the maximum of $\#\{ |x|_p : x \in \mathbb{C}_p \setminus \{0\},\; f(x) = 0 \}$ over all nonzero $f \in \mathbb{Z}[x]$ with $\sigma(f) \le s$. We also denote by $N_p^{\mathbb{Q}_p}(s)$ and $N_p^{\mathbb{Z}_p}(s)$ the corresponding maxima when restricting to roots $x \in \mathbb{Q}_p \setminus \{0\}$ and $x \in \mathbb{Z}_p \setminus \{0\}$, respectively.

For any nonzero polynomial $f(x) = \sum_{k=0}^d a_k x^k \in \mathbb{Z}[x]$, define its **valuation transform** (Legendre dual of the lower convex hull of $\operatorname{Newt}_p(f)$) for $v \in \mathbb{R}$ by
$$\Lambda_f(v) := \min_{\substack{0 \le k \le d \\ a_k \neq 0}} \big( \operatorname{ord}_p(a_k) + v k \big).$$

### Lemma 1.1 (Properties of $\Lambda_f$)
Let $f, g \in \mathbb{Z}[x] \setminus \{0\}$.
1. **Continuity & Piecewise Linearity:** $\Lambda_f : \mathbb{R} \to \mathbb{R}$ is continuous, concave, and piecewise linear. For each $v_0 \in \mathbb{R}$, let $[k_-(v_0), k_+(v_0)]$ be the $x$-projection of the face $\operatorname{Newt}_p(f)^{(v_0, 1)}$ minimizing $\operatorname{ord}_p(a_k) + v_0 k$. Then the right and left derivatives satisfy $\Lambda'_f(v_0^+) = k_-(v_0)$ and $\Lambda'_f(v_0^-) = k_+(v_0)$, so by `Proposition \ref{prop:newt}` (`math/0304100v2` L590–596), the number of roots $\zeta \in \mathbb{C}_p \setminus \{0\}$ of $f$ with $\operatorname{ord}_p(\zeta) = v_0$, **counted with multiplicity**, equals $\Lambda'_f(v_0^-) - \Lambda'_f(v_0^+)$.
2. **Product Rule:** For all $v \in \mathbb{R}$, $\Lambda_{fg}(v) = \Lambda_f(v) + \Lambda_g(v)$ and $\Lambda_{p^u x^w f}(v) = \Lambda_f(v) + u + w v$ for integers $u, w \ge 0$.
3. **Dense-Non-Equality Sum Rule:** Suppose $P, Q \in \mathbb{Z}[x] \setminus \{0\}$ satisfy $\Lambda_P(v) \neq \Lambda_Q(v)$ for all $v$ outside a finite set $E \subset \mathbb{R}$. Then for all $v \in \mathbb{R}$,
$$\Lambda_{P+Q}(v) = \min\big(\Lambda_P(v),\, \Lambda_Q(v)\big).$$

**Proof.**
(1) Each term $\operatorname{ord}_p(a_k) + vk$ is affine with slope $k$, so the finite minimum $\Lambda_f$ is continuous, concave, and piecewise linear; on $(v_0, v_0+\varepsilon)$ the minimum is attained at the minimal minimizing index $k_-(v_0)$, and on $(v_0-\varepsilon, v_0)$ at the maximal one $k_+(v_0)$.
(2) Fix $v \in \mathbb{R}$. Let $k_1$ and $k_2$ be the smallest indices minimizing $\operatorname{ord}_p(a_{k_1}) + v k_1 = \Lambda_f(v)$ and $\operatorname{ord}_p(b_{k_2}) + v k_2 = \Lambda_g(v)$. Every convolution term $(fg)_k = \sum_{i+j=k} a_i b_j$ satisfies $\operatorname{ord}_p(a_i b_j) + vk \ge \Lambda_f(v) + \Lambda_g(v)$. Moreover, for $k^* = k_1 + k_2$, every pair $(i, j) \neq (k_1, k_2)$ with $i + j = k^*$ has either $i < k_1$ (hence $\operatorname{ord}_p(a_i) + vi > \Lambda_f(v)$ by minimality of $k_1$) or $j < k_2$ (hence $\operatorname{ord}_p(b_j) + vj > \Lambda_g(v)$ by minimality of $k_2$). Thus $\operatorname{ord}_p(a_{k_1} b_{k_2})$ is strictly smaller than $\operatorname{ord}_p(a_i b_j)$ for all $(i, j) \neq (k_1, k_2)$ summing to $k^*$, so by the ultrametric inequality $\operatorname{ord}_p((fg)_{k^*}) = \operatorname{ord}_p(a_{k_1} b_{k_2})$ and $\Lambda_{fg}(v) = \Lambda_f(v) + \Lambda_g(v)$.
(3) For any $v \notin E$, assume WLOG $\Lambda_P(v) < \Lambda_Q(v)$. For every $k$ realizing $\Lambda_P(v)$ in $P$, we have $\operatorname{ord}_p(p_k) + vk = \Lambda_P(v) < \Lambda_Q(v) \le \operatorname{ord}_p(q_k) + vk$, so $\operatorname{ord}_p(p_k + q_k) = \operatorname{ord}_p(p_k)$, while for all other $j$, $\operatorname{ord}_p(p_j + q_j) + vj \ge \min(\operatorname{ord}_p(p_j)+vj, \operatorname{ord}_p(q_j)+vj) \ge \Lambda_P(v)$. Thus $\Lambda_{P+Q}(v) = \Lambda_P(v) = \min(\Lambda_P(v), \Lambda_Q(v))$ for all $v \in \mathbb{R} \setminus E$. Because both sides are continuous on $\mathbb{R}$ and agree on the dense set $\mathbb{R} \setminus E$, they agree identically on $\mathbb{R}$. $\square$

---

## 2. Refutation of `Theorem \ref{thm:abs}` and Exact Value $N_p(s) = +\infty$ for All $s \ge 2$

### Theorem 1 ($N_p(s) = +\infty$ for Every Prime $p \ge 2$ and Every $s \ge 2$)
For every prime $p \ge 2$ and every integer $s \ge 2$,
$$N_p(s) = +\infty.$$
In particular, Rojas's `Theorem \ref{thm:abs}` (`math/0304100v2` L328–340, claiming $N_p(s) \le s(s+1)/2$) is **false already at $s = 2$** (`N_p(2) = +\infty > 3`), and his conjecture (`L355–356`, proposing a quadratic lower bound in $s$) is superseded. Furthermore, Rojas's `Lemma \ref{lemma:upper}` (`L642–682`) contains **two independent fatal errors**:
1. **Vertex cancellation (`L666–667`):** `Proposition \ref{prop:easy}` yields only $\operatorname{Newt}_p(P+Q) \subseteq \operatorname{conv}(\operatorname{Newt}_p(P) \cup \operatorname{Newt}_p(Q))$, not equality; canceling a shared vertex exposes arbitrarily many interior edges of $\operatorname{Newt}_p(P)$.
2. **Faulty non-canceling induction (`L680–681`):** Even in the non-canceling setting where $\operatorname{Newt}_p(P+Q) = \operatorname{conv}(\operatorname{Newt}_p(P) \cup \operatorname{Newt}_p(Q))$ at every step, the inequality $\#(F_{i+1} \setminus (F_0 \cup \cdots \cup F_i)) \le 1 + \#(F_0 \cup \cdots \cup F_i)$ implies $U_{i+1} \le 2 U_i + 1$ (`U_s \le 2^s - 1`), **not** $L_{i+1} \le L_i + i + 1$ (which fails explicitly at $i = 4$ in Theorem 2 below, where $L_4 = 8$ and $L_5 = 16 > 8 + 4 + 1 = 13$).

**Proof.** Fix any prime $p \ge 2$ and any integer $k \ge 1$, and consider the polynomial (already cited in `math/0304100v2` Remark 1, `L345`)
$$f_{p, k}(x) := (x + 1)^{p^k} - 1 \in \mathbb{Z}[x].$$
Setting $X_0 = x$, $X_1 = x + 1$, and $X_2 = X_1^{p^k} - 1 = f_{p,k}(x)$ in `Definition \ref{dfn:add}` shows $\sigma(f_{p,k}) \le 2 \le s$ for all $s \ge 2$ and all $k \ge 1$. Over $\mathbb{C}_p$, the roots of $f_{p,k}$ are $\zeta - 1$ for $p^k$-th roots of unity $\zeta$. For each $m \in \{1, \dots, k\}$, let $\zeta_{p^m}$ be a primitive $p^m$-th root of unity; its minimal polynomial over $\mathbb{Q}$ is the $p^m$-th cyclotomic polynomial $\Phi_{p^m}(x + 1) = \sum_{j=0}^{p-1} (x+1)^{j p^{m-1}} \in \mathbb{Z}[x]$, which is $p$-Eisenstein of degree $\varphi(p^m) = (p-1)p^{m-1}$, leading coefficient $1$, and constant term $\Phi_{p^m}(1) = p$. By `Proposition \ref{prop:newt}`, $\operatorname{Newt}_p(\Phi_{p^m}(x+1))$ consists of a single segment from $(0, 1)$ to $((p-1)p^{m-1}, 0)$, so every primitive $p^m$-th root $\zeta_{p^m}$ satisfies
$$\operatorname{ord}_p(\zeta_{p^m} - 1) = \frac{1}{(p-1)p^{m-1}} \qquad (1 \le m \le k).$$
These give $k$ pairwise distinct $p$-adic valuations $| \zeta_{p^m} - 1 |_p$ in $\mathbb{C}_p \setminus \{0\}$. Letting $k \to \infty$ gives $N_p(s) = +\infty$ for all $s \ge 2$. (Notice that at $X_2 = X_1^{p^k} - 1$, $P = (x+1)^{p^k}$ and $Q = -1$ share the lower-hull vertex $(0, 0)$ which cancels completely, exposing all $k$ interior lower-hull edges of $\operatorname{Newt}_p((x+1)^{p^k})$ and violating `L666–667`.) Conversely, if no hull-vertex cancellation occurs across steps $1, \dots, s$, then $U_i := \#(F_0 \cup \cdots \cup F_i)$ satisfies $U_0 = 0$, $U_1 \le 1$, and $U_{i+1} \le 2 U_i + 1$ (`L680`), giving $U_s \le 2^s - 1$, whereas `L681`'s $L_{i+1} \le L_i + i + 1$ fails at $i = 4$ in Theorem 2 below. $\square$

---

## 3. Stronger $\mathbb{Z}_p$-Rational Refutation: $N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1}$ via Triangle-Wave Doubling

Whereas $(x+1)^{p^k} - 1$ achieves $k$ distinct valuations only over wildly ramified extensions of $\mathbb{Q}_p$ of degree $(p-1)p^{m-1}$ (having **zero** nonzero roots in $\mathbb{Q}_p$), we now construct an explicit family $X_{L+1} \in \mathbb{Z}[x]$ with $\sigma(X_{L+1}) \le s = L+1$ and $2^{s-1}$ distinct roots all lying inside **$p^2 \mathbb{Z}_p \subset \mathbb{Z}_p \subset \mathbb{Q}_p$**, showing that `Theorem \ref{thm:abs}` fails exponentially even when restricted to $\mathbb{Z}_p$-roots or $\mathbb{Q}_p$-roots.

Fix a prime $p \ge 2$ and an integer $L \ge 1$, and set $A := 2^L$. Define $X_0, X_1, \dots, X_{L+1} \in \mathbb{Z}[x]$ by:
- $X_0(x) = x$,
- $X_1(x) = x - p^{2A}$,
- $P_1(x) = X_1(x)^2$, $Q_1(x) = p^A X_0(x)$, and for $\ell = 1, \dots, L$:
  $$X_{\ell+1}(x) := P_\ell(x) + Q_\ell(x),$$
  and for $\ell < L$:
  $$P_{\ell+1}(x) := p^{A/2^\ell} X_{\ell+1}(x)^2, \qquad Q_{\ell+1}(x) := P_\ell(x) Q_\ell(x).$$

### Lemma 3.1 (Additive Complexity, Degree, and Leading Coefficient)
For every $\ell \in \{1, \dots, L\}$,
$$X_{\ell+1}(x) = p^{\delta_\ell} X_\ell(x)^2 + p^{c_\ell} X_0(x) \prod_{j=1}^{\ell-1} X_j(x)^2,$$
where $\delta_1 = 0$, $c_1 = A$, and $\delta_\ell = A/2^{\ell-1} \in \mathbb{Z}_{\ge 2}$, $c_\ell = 2A - A/2^{\ell-2} \in \mathbb{Z}_{\ge 1}$ for $\ell \ge 2$. Consequently, $\sigma(X_{L+1}) \le L + 1 =: s$, and $X_{L+1}$ has degree $2^L = 2^{s-1}$ with leading coefficient $\operatorname{lc}(X_{L+1}) = p^{e_{L+1}}$, where $e_2 = 0$ and $e_{\ell+1} = 2e_\ell + \delta_\ell$ for $\ell \ge 2$.

**Proof.** Immediate induction on $\ell$: at $\ell=1$, $P_1 = X_1^2$ and $Q_1 = p^A X_0$. From $\ell$ to $\ell+1$, $P_{\ell+1} = p^{A/2^\ell} X_{\ell+1}^2$ and $Q_{\ell+1} = P_\ell Q_\ell = p^{\delta_\ell + c_\ell} X_0 \prod_{j=1}^{\ell} X_j^2$, with $\delta_\ell + c_\ell = 2A - A/2^{\ell-1}$ for $\ell \ge 2$ (and $0 + A = 2A - A/2^0$ for $\ell=1$). Each $X_1, \dots, X_{L+1}$ uses one binomial addition in `Definition \ref{dfn:add}`, so $\sigma(X_{L+1}) \le L + 1$. By induction $\deg(P_\ell) = 2^\ell > \deg(Q_\ell) = 2^\ell - 1$ (`deg(P_1)=2 > deg(Q_1)=1`, and $\deg(P_{\ell+1}) = 2^{\ell+1} > 2^\ell + 2^\ell - 1 = \deg(Q_{\ell+1})$), so $X_{\ell+1}$ has degree $2^\ell$ and leading coefficient $\operatorname{lc}(X_{\ell+1}) = p^{\delta_\ell} \operatorname{lc}(X_\ell)^2 = p^{e_{\ell+1}}$ with $e_2 = 0$ and $e_{\ell+1} = 2e_\ell + \delta_\ell$. $\square$

### Lemma 3.2 (Triangle-Wave Induction)
Define the piecewise-linear functions $T_\ell : \mathbb{R} \to \mathbb{R}$ ($\ell \ge 1$) recursively by
$$T_1(v) := A - |v - 2A|, \qquad T_{\ell+1}(v) := |T_\ell(v)| - \frac{A}{2^\ell}.$$
Then for every $\ell \in \{1, \dots, L\}$:
1. Partitioning $[0, 4A]$ into the $2^\ell$ subintervals $I_{\ell, r} := [\frac{2r}{2^{\ell-1}} A,\, \frac{2(r+1)}{2^{\ell-1}} A]$ ($0 \le r < 2^\ell$):
   - for $\ell = 1$, $T_1$ is affine on $I_{1, r}$ with slope $(-1)^r$ (`+1` on $[0, 2A]$, `-1` on $[2A, 4A]$), alternating between $-A$ and $+A$;
   - for every $\ell \ge 2$, $T_\ell$ is affine on each $I_{\ell, r}$ with slope $(-1)^{r+1}$, alternating monotonically between $+A/2^{\ell-1}$ and $-A/2^{\ell-1}$.
   In all cases $\ell \ge 1$, $T_\ell$ has a unique zero on $I_{\ell,r}$ at the midpoint
   $$v_{\ell, r} := \frac{2r + 1}{2^{\ell-1}} A = (2r+1) 2^{L - \ell + 1} \in \mathbb{Z}_{\ge 2}.$$
   For $v \notin [0, 4A]$, $T_1(v) < -A$, and for every $\ell \ge 2$ and $v \notin [0, 4A]$, $T_\ell(v) > A/2^{\ell-1} > 0$. Thus the zero set of $T_\ell$ on $\mathbb{R}$ is strictly $\{v_{\ell, r} : 0 \le r < 2^\ell\}$.
2. For all $v \in \mathbb{R}$,
   $$\Lambda_{P_1}(v) - \Lambda_{Q_1}(v) = T_1(v), \qquad \Lambda_{P_\ell}(v) - \Lambda_{Q_\ell}(v) = -T_\ell(v) \quad (\ell \ge 2),$$
   and $\Lambda_{X_{\ell+1}}(v) = \min(\Lambda_{P_\ell}(v), \Lambda_{Q_\ell}(v))$ for every $\ell \in \{1, \dots, L\}$.

**Proof.**
(1) For $\ell = 1$: $T_1(v) = v - A$ on $(-\infty, 2A]$ (zero at $A$, slope $+1$) and $3A - v$ on $[2A, \infty)$ (zero at $3A$, slope $-1$); for $v \notin [0, 4A]$, $T_1(v) < -A$. Assuming the claim for $\ell \ge 1$, on $I_{\ell, r}$, $|T_\ell|$ decreases linearly with slope $-1$ from $A/2^{\ell-1}$ at the left endpoint (where $T_\ell = \pm A/2^{\ell-1}$) to $0$ at the midpoint $v_{\ell, r}$, and then increases linearly with slope $+1$ from $0$ to $A/2^{\ell-1}$ at the right endpoint. Thus $T_{\ell+1} = |T_\ell| - A/2^\ell$ is affine with slope $-1$ on the left half $I_{\ell+1, 2r}$ (from $+A/2^\ell$ down to $-A/2^\ell$) and slope $+1$ on the right half $I_{\ell+1, 2r+1}$ (from $-A/2^\ell$ up to $+A/2^\ell$), i.e., slope $(-1)^{r'+1}$ on every $I_{\ell+1, r'}$, vanishing solely at the midpoints $v_{\ell+1, r'}$. Outside $[0, 4A]$, $|T_\ell(v)| > A/2^{\ell-1}$ for $\ell \ge 1$, so $T_{\ell+1}(v) > A/2^{\ell-1} - A/2^\ell = A/2^\ell > 0$.

(2) Base case $\ell = 1$: $\Lambda_{X_1}(v) = \min(2A, v)$, so $\Lambda_{P_1}(v) = \min(4A, 2v)$ and $\Lambda_{Q_1}(v) = A + v$. Subtracting gives $\Lambda_{P_1}(v) - \Lambda_{Q_1}(v) = A - |v - 2A| = T_1(v)$, vanishing only at $\{A, 3A\}$. By Lemma 1.1(3), $\Lambda_{X_2}(v) = \min(\Lambda_{P_1}(v), \Lambda_{Q_1}(v))$ everywhere on $\mathbb{R}$.
Inductive step ($\ell \to \ell + 1$ for $\ell \ge 1$): Assuming $|\Lambda_{P_\ell}(v) - \Lambda_{Q_\ell}(v)| = |T_\ell(v)|$ and $\Lambda_{X_{\ell+1}} = \min(\Lambda_{P_\ell}, \Lambda_{Q_\ell})$, Lemma 1.1(2) gives
$$\Lambda_{P_{\ell+1}}(v) = 2\min(\Lambda_{P_\ell}(v), \Lambda_{Q_\ell}(v)) + \frac{A}{2^\ell}, \qquad \Lambda_{Q_{\ell+1}}(v) = \Lambda_{P_\ell}(v) + \Lambda_{Q_\ell}(v).$$
Using $a + b - 2\min(a, b) = |a - b|$, we obtain for every $\ell \ge 1$:
$$\Lambda_{P_{\ell+1}}(v) - \Lambda_{Q_{\ell+1}}(v) = -\left(|\Lambda_{P_\ell}(v) - \Lambda_{Q_\ell}(v)| - \frac{A}{2^\ell}\right) = -\left(|T_\ell(v)| - \frac{A}{2^\ell}\right) = -T_{\ell+1}(v).$$
Since $T_{\ell+1}$ vanishes only at the finite set $\{v_{\ell+1, r} : 0 \le r < 2^{\ell+1}\}$, Lemma 1.1(3) yields $\Lambda_{X_{\ell+2}} = \min(\Lambda_{P_{\ell+1}}, \Lambda_{Q_{\ell+1}})$ identically on $\mathbb{R}$. $\square$

### Theorem 2 (Exponential $\mathbb{Z}_p$-Root Lower Bound $N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1}$)
For every prime $p \ge 2$ and every integer $s = L + 1 \ge 2$, the polynomial $X_{L+1} \in \mathbb{Z}[x]$ has $\sigma(X_{L+1}) \le s$, degree $2^{s-1}$, and **exactly $2^{s-1}$ distinct roots in $p^2 \mathbb{Z}_p \subset \mathbb{Z}_p \subset \mathbb{Q}_p$** having pairwise distinct $p$-adic valuations $\{ 2(2r+1) : 0 \le r < 2^{s-1} \}$. Hence
$$N_p^{\mathbb{Q}_p}(s) \ge N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1} \qquad \text{for all primes } p \text{ and all } s \ge 1,$$
which exceeds $s(s+1)/2$ for every $s \ge 5$, refuting `Theorem \ref{thm:abs}` and superseding the quadratic conjecture (`L355–356`) even over $\mathbb{Z}_p$ and $\mathbb{Q}_p$.

**Proof.** For $s = 1$, $N_p^{\mathbb{Z}_p}(1) \ge 1 = 2^0$ via $x - p$. For $s = L + 1 \ge 2$, consider $X_{L+1}$ from Lemma 3.1. By Lemma 3.2(2), $\Lambda_{X_{L+1}}(v) = \min(\Lambda_{P_L}(v), \Lambda_{Q_L}(v))$. Notice that the breakpoints (corners) of $\Lambda_{P_L}$ and $\Lambda_{Q_L}$ are a subset of $\{2A\} \cup \{v_{\ell, r} : 1 \le \ell < L,\, 0 \le r < 2^\ell\}$. Every point in that set is divisible by $4$ (since $L - \ell + 1 \ge 2$ and $2A = 2^{L+1} \ge 4$), whereas each $v_{L, r} = 2(2r + 1) \equiv 2 \pmod 4$, so every $v_{L, r}$ ($0 \le r < 2^L$) lies strictly inside an open interval on which **both $\Lambda_{P_L}$ and $\Lambda_{Q_L}$ are affine**.
Near $v_{L, r}$, their difference $\Lambda_{P_L}(v) - \Lambda_{Q_L}(v) = \pm T_L(v)$ (`+T_1` if $L=1$, `-T_L` if $L \ge 2$) is affine of slope $\pm 1$ vanishing at $v_{L, r}$, so $\Lambda'_{X_{L+1}}(v_{L,r}^-) - \Lambda'_{X_{L+1}}(v_{L,r}^+) = 1$. By Lemma 1.1(1) (`Proposition \ref{prop:newt}`), $X_{L+1}$ has a unique root $\zeta_r \in \mathbb{C}_p$ (of multiplicity $1$) with $\operatorname{ord}_p(\zeta_r) = v_{L, r} = 2(2r + 1) \ge 2$. Since $\deg(X_{L+1}) = 2^L$ and there are $2^L$ distinct valuations, these account for all $2^L$ roots of $X_{L+1}$ in $\mathbb{C}_p$. Moreover, because each root $\zeta_r$ is uniquely determined among the roots of $X_{L+1} \in \mathbb{Z}[x]$ by $\operatorname{ord}_p(\zeta_r) = v_{L,r}$ and $\operatorname{Gal}(\overline{\mathbb{Q}_p}/\mathbb{Q}_p)$ preserves $\operatorname{ord}_p$, each $\zeta_r$ is fixed by $\operatorname{Gal}(\overline{\mathbb{Q}_p}/\mathbb{Q}_p)$ and thus lies in $p^2 \mathbb{Z}_p \subset \mathbb{Z}_p \subset \mathbb{Q}_p$. Finally, for $s = 5$, $2^4 = 16 > 15 = 5\cdot 6/2$; by induction on $s \ge 5$, if $2^{s-1} > s(s+1)/2$, then $2^{s-1} \ge \frac{5\cdot 6}{2} + 1 = 16 > s + 1$ for $5 \le s \le 14$ and $2^{s-1} > s(s+1)/2 > s + 1$ for all $s \ge 5$, so $2^s = 2^{s-1} + 2^{s-1} > s(s+1)/2 + (s+1) = (s+1)(s+2)/2$. $\square$

---

## 4. Straight-Line Program Complexity $\tau$ and Proof Gap in `Theorem \ref{thm:padic}`

### Theorem 3 ($\tau(X_{L+1}) = O(s \log p)$ and the `Theorem \ref{thm:padic}` Gap)
For every prime $p \ge 2$ and every $L \ge 1$, the witness $X_{L+1} \in \mathbb{Z}[x]$ of Theorem 2 satisfies
$$\tau(X_{L+1}) \le 5L + 2\lfloor \log_2 p \rfloor + 1 = O(s \log p),$$
while possessing $2^L$ distinct $p$-adic root valuations in $\mathbb{Z}_p \subset \mathbb{Q}_p$. Consequently, the bounding step `#(digit locations) <= N_p(\tau(f)) <= \tau(f)(\tau(f)+1)/2` in Rojas's proof of `Theorem \ref{thm:padic}` (`math/0304100v2` L629–633) is false exponentially in $\tau(f)$ even for $\mathbb{Z}_p$-roots; validating `Theorem \ref{thm:padic}` requires a polynomial bound specifically for **rational integer** ($\mathbb{Z}$) roots, which remains open.

**Proof.** Starting from $\{f_0 = 1, f_1 = x\}$ in `Definition 1` (`L250–258`), we construct the constant $p$ by binary double-and-add in at most $2\lfloor \log_2 p \rfloor$ operations, and compute $p^{2^0}, p^{2^1}, \dots, p^{2^{L+1}}$ via $L + 1$ squarings. Setting $X_1 = x - p^{2A}$, $P_1 = X_1^2$, $Q_1 = p^A x$ takes $3$ operations, and each iteration $\ell = 1, \dots, L-1$ computes $X_{\ell+1} = P_\ell + Q_\ell$, $X_{\ell+1}^2$, $P_{\ell+1} = p^{2^{L-\ell}} X_{\ell+1}^2$, and $Q_{\ell+1} = P_\ell Q_\ell$ in $4$ operations (`1` operation at $\ell = L$), for at most $2\lfloor \log_2 p \rfloor + (L+1) + 3 + 4(L-1) + 1 = 5L + 2\lfloor \log_2 p \rfloor + 1$ operations. $\square$

---

## 5. Verification Summary
Running `.venv/bin/python -u targets/rojas-0304100-padic-valuations/verify.py` (strictly integer and exact `Fraction` arithmetic, zero floats) prints `PASS`:
- **Suite 1:** Verifies exact polynomial equality between the $(P_\ell, Q_\ell)$ recurrence and `Definition \ref{dfn:add}` closed form (plus leading coefficient $p^{e_{\ell+1}}$) across $p \in \{2, 3, 5\}$, $L \in \{4, 5\}$.
- **Suite 2:** Computes exact Newton polygons of $X_{L+1}$ and Hensel-lifts all distinct roots into $\mathbb{Z}_p$ for $s = 5, 6$ ($p \in \{2, 3, 5, 7\}$) and $s = 7$ ($p \in \{2, 3\}$), confirming $N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1} > s(s+1)/2$.
- **Suite 3:** Verifies exact Newton polygons of $f_{p,k}(x) = (x+1)^{p^k} - 1$ ($\sigma \le 2$) having $k$ distinct valuations $1/((p-1)p^{m-1})$ for $p \in \{2, 3, 5\}$, $k \in \{1, 2, 3, 4\}$ (directly witnessing `L666–667` vertex-cancellation failure and $N_p(2) > 3$), confirms `L681`'s `L_{i+1} <= L_i + i + 1` fails at $i = 4$ ($16 > 8 + 4 + 1$), and verifies $2^{s-1} > s(s+1)/2$ for $s = 5, \dots, 200$.
- **Suite 4:** Runs an explicit binary $\{+, -, \times\}$-SLP interpreter from $\{1, x\}$ verifying $\tau(X_{L+1}) \le 5L + 2\lfloor\log_2 p\rfloor + 1$ and $2^L$ distinct $\mathbb{Z}_p$-valuations for $(p, L) \in \{(2,4), (2,5), (2,6), (3,4), (3,5)\}$.
