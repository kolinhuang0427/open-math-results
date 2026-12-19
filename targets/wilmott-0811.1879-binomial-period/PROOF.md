# Exact Period of Wilmott's Binomial Summation Sequence Modulo $p^m$

## Theorem

**Theorem (Wilmott 2008 Conjecture).** *Let $p$ be any prime, $m \ge 1$ any integer, and $q := p^m$. Define*
$$a_j := \sum_{i=0}^{\lfloor j/q \rfloor} \binom{j - (q - 1)i}{i} \pmod{q} \qquad (j \ge 0).$$
*Then $(a_j)_{j \ge 0}$ is purely periodic with exact minimal period $T := p^{m-1}(p^{2m} - 1) = p^{m-1}(q^2 - 1)$.*

*(Note: Wilmott `arXiv:0811.1879v1` §3 proved $m = 1$; the proof below handles all $p$ and all $m \ge 1$ uniformly.)*

---

## Proof

Let $f(X) := X^q - X^{q-1} - 1 \in \mathbb{Z}[X]$, and for each integer $n \ge 1$ denote the quotient ring
$$R_n := (\mathbb{Z}/n\mathbb{Z})[X] / (f(X)).$$
Since $f$ is monic of degree $q$, every element of $R_n$ has a unique representation $\sum_{r=0}^{q-1} h_r X^r$ with $h_r \in \mathbb{Z}/n\mathbb{Z}$. Moreover, $f(0) = -1$ gives $X(X^{q-1} - X^{q-2}) = 1$ in $R_n$, so $X \in R_n^\times$ is a unit (of finite order, as $R_n$ is finite).

### Lemma 1 (Period Equals Multiplicative Order)

*A positive integer $d$ is a period of $(a_j)_{j \ge 0}$ (i.e., $a_{j+d} \equiv a_j \pmod q$ for all $j \ge 0$) if and only if $X^d = 1$ in $R_q$. In particular, $(a_j)$ is purely periodic with minimal period $\mathrm{ord}_{R_q^\times}(X)$.*

*Proof.* For $0 \le j \le q - 1$, $\lfloor j/q \rfloor = 0$ so $a_j = \binom{j}{0} = 1$. For every $j \ge 0$, substituting $i = r + 1$ in the sum for $a_j$ and applying Pascal's identity $\binom{n}{i} + \binom{n}{i-1} = \binom{n+1}{i}$ gives
$$a_{j+q-1} + a_j = \binom{j+q-1}{0} + \sum_{i=1}^{\lfloor(j+q-1)/q\rfloor} \left[\binom{j+q-1-(q-1)i}{i} + \binom{j+q-1-(q-1)i}{i-1}\right] + \mathbf{1}_{q \mid j}\binom{j/q}{j/q} = \sum_{i=0}^{\lfloor(j+q)/q\rfloor} \binom{j+q-(q-1)i}{i} = a_{j+q}.$$
(When $q \mid j$, write $j = q\ell$; then $\lfloor(j+q-1)/q\rfloor = \ell$, $\lfloor(j+q)/q\rfloor = \ell + 1$, and the $r = \ell$ term of $a_j$ is $\binom{\ell}{\ell} = 1 = \binom{\ell+1}{\ell+1}$.)

**($\Leftarrow$)** Let $\ell : R_q \to \mathbb{Z}/q\mathbb{Z}$ be the $\mathbb{Z}/q\mathbb{Z}$-linear functional defined on the basis $\{1, X, \dots, X^{q-1}\}$ by $\ell(X^j) := a_j \bmod q$. Since $X^q = X^{q-1} + 1$ in $R_q$ and $a_{j+q} \equiv a_{j+q-1} + a_j \pmod q$, induction on $j$ gives $\ell(X^j) = a_j \bmod q$ for all $j \ge 0$. Hence $X^d = 1$ in $R_q$ implies $a_{j+d} \equiv \ell(X^{j+d}) = \ell(X^j) \equiv a_j \pmod q$ for all $j \ge 0$.

**($\Rightarrow$)** Suppose $a_{j+d} \equiv a_j \pmod q$ for all $j \ge 0$, and put $c_j := a_{j+1} - a_j \bmod q$. Then $c_0 = \dots = c_{q-2} = 0$, $c_{q-1} = a_q - a_{q-1} = 2 - 1 = 1$, $c_{j+q} \equiv c_{j+q-1} + c_j \pmod q$, and $c_{j+d} \equiv c_j \pmod q$ for all $j \ge 0$. Let $\ell_0 : R_q \to \mathbb{Z}/q\mathbb{Z}$ extract the coefficient of $X^{q-1}$ in the basis $\{1, X, \dots, X^{q-1}\}$. By the same induction, $\ell_0(X^j) = c_j$ for all $j \ge 0$. Write $X^d - 1 = \sum_{r=0}^{q-1} h_r X^r \in R_q$. Then for every $k \in \{0, \dots, q - 1\}$,
$$0 \equiv c_{k+d} - c_k = \ell_0\bigl(X^k(X^d - 1)\bigr).$$
Induction on $k = 0, 1, \dots, q - 1$ shows $h_{q-1-k} = 0$: assuming $h_{q-1} = \dots = h_{q-k} = 0$, the product $X^k \sum_{r=0}^{q-1-k} h_r X^r = \sum_{r=0}^{q-1-k} h_r X^{r+k}$ has degree $\le q - 1$ with coefficient of $X^{q-1}$ equal to $h_{q-1-k}$, so $h_{q-1-k} = 0$. Therefore $X^d = 1$ in $R_q$. $\square$

---

### Lemma 2 (Root Parameterization in $\mathbb{F}_{q^2}$ and Order Dividing $q^2 - 1$ Mod $p$)

*Over $\mathbb{F}_p$, the polynomial $f(X) = X^q - X^{q-1} - 1$ is separable and splits completely in $\mathbb{F}_{q^2}[X]$. Letting $\mu_{q+1} := \{t \in \mathbb{F}_{q^2}^\times : t^{q+1} = 1\}$, the map $t \mapsto \alpha_t := 1 + t^{-1}$ is a bijection from $\mu_{q+1} \setminus \{-1\}$ onto the root set of $f$ in $\overline{\mathbb{F}}_p$, with inverse $\alpha \mapsto \alpha^{q-1}$. In particular, $X^{q^2 - 1} = 1$ in $R_p$.*

*Proof.* In $\mathbb{F}_p[X]$, since $p \mid q$, we have $f'(X) = q X^{q-1} - (q-1) X^{q-2} = X^{q-2}$. As $f(0) = -1 \ne 0$, $\gcd(f, f') = 1$, so $f$ is separable and has $q$ distinct roots in $\overline{\mathbb{F}}_p$.

If $\alpha \in \overline{\mathbb{F}}_p$ is a root of $f$, then $\alpha \ne 0, 1$ (since $f(0) = f(1) = -1$). Setting $t := \alpha^{q-1} \in \overline{\mathbb{F}}_p^\times$, we have $t(\alpha - 1) = \alpha^q - \alpha^{q-1} = 1$, so $\alpha = 1 + t^{-1} = t^{-1}(t+1)$ (in particular $t \ne -1$) and $\alpha^q = t \alpha = t + 1$. Because $q = p^m$, the Frobenius identity $(u + v)^q = u^q + v^q$ gives
$$t + 1 = \alpha^q = t^{-q}(t^q + 1) \implies t^{q+1} + t^q = t^q + 1 \implies t^{q+1} = 1.$$
Thus $t \in \mu_{q+1} \setminus \{-1\}$ (note $\mu_{q+1} \subset \mathbb{F}_{q^2}^\times$ since $(q + 1) \mid (q^2 - 1)$ and $\mathbb{F}_{q^2}^\times$ is cyclic of order $q^2 - 1$).

Conversely, the map $t \mapsto 1 + t^{-1}$ is injective, and $|\mu_{q+1} \setminus \{-1\}| = q$ (since $-1 \in \mu_{q+1}$ for every prime $p$: if $p = 2$, $-1 = 1$; if $p$ is odd, $q + 1$ is even so $(-1)^{q+1} = 1$). Therefore this set of size $q$ equals the entire root set of $f$ (as $\deg f = q$), and for each root $\alpha_t$,
$$\alpha_t^{q^2 - 1} = (\alpha_t^{q-1})^{q+1} = t^{q+1} = 1.$$
Because $f$ is separable over $\mathbb{F}_p$, we conclude $f(X) \mid (X^{q^2 - 1} - 1)$ in $\mathbb{F}_p[X]$, i.e., $X^{q^2 - 1} = 1$ in $R_p$. $\square$

---

### Lemma 3 (Exact Order in $R_p^\times$ Is $q^2 - 1$)

*For every prime $p$ and every $m \ge 1$ ($q = p^m$), $\mathrm{ord}_{R_p^\times}(X) = q^2 - 1$.*

*Proof.* By Lemma 2, $\mathrm{ord}_{R_p^\times}(X) \mid (q^2 - 1)$. Suppose for contradiction that $X^d = 1$ in $R_p$ where $d := (q^2 - 1)/r$ for some prime $r \mid (q^2 - 1)$. Then $\alpha_t^d = 1$ for every $t \in \mu_{q+1} \setminus \{-1\}$.

- **Case 1: $r \mid (q + 1)$.** Let $\zeta \in \mu_{q+1}$ be a primitive $(q+1)$-th root of unity. Since $q + 1 \ge 3$, we have $\zeta \ne -1$, so $\alpha_\zeta$ is a root of $f$ with $\alpha_\zeta^{q-1} = \zeta$. Then
  $$1 = \alpha_\zeta^{(q^2 - 1)/r} = (\alpha_\zeta^{q-1})^{(q+1)/r} = \zeta^{(q+1)/r} \ne 1,$$
  a contradiction.
- **Case 2: $r \nmid (q + 1)$.** Then $r \mid (q - 1)$, and $r$ is odd (if $r = 2 \mid (q - 1)$, then $q$ is odd so $2 \mid (q + 1)$, already covered by Case 1). Thus $r \ge 3$. For each $t \in \mu_{q+1} \setminus \{-1\}$, set
  $$s_t := \alpha_t^{q+1} = \alpha_t \cdot \alpha_t^q = t^{-1}(t + 1)^2 = t + t^{-1} + 2.$$
  Since $t^q = t^{-1}$, we have $s_t^q = t^{-1} + t + 2 = s_t$, so $s_t \in \mathbb{F}_q^\times$. Moreover, $s_t^{(q-1)/r} = \alpha_t^{(q^2 - 1)/r} = 1$, so the set $S := \{s_t : t \in \mu_{q+1} \setminus \{-1\}\}$ lies inside the subgroup $H := \{x \in \mathbb{F}_q^\times : x^{(q-1)/r} = 1\}$, which has size $|H| = (q - 1)/r \le (q - 1)/3$ (since $\mathbb{F}_q^\times$ is cyclic of order $q - 1$). On the other hand, $s_{t_1} = s_{t_2} \iff t_1 + t_1^{-1} = t_2 + t_2^{-1} \iff (t_1 - t_2)(1 - (t_1 t_2)^{-1}) = 0 \iff t_2 \in \{t_1, t_1^{-1}\}$, so the map $t \mapsto s_t$ is at most $2$-to-$1$. Thus
  $$|S| \ge \frac{|\mu_{q+1} \setminus \{-1\}|}{2} = \frac{q}{2} > \frac{q - 1}{3} \ge |H|,$$
  a contradiction. $\square$

---

### Lemma 4 (Closed-Form Lift to $R_{p^2}$ and Exact $p$-Part for $m \ge 2$)

*Assume $m \ge 2$, and set $s := p^{m-1}$ (so $q = ps \ge p^2$) and $t := X^{q-1} \in R_q$. Then:*
1. *$X^{p^{m-1}(q^2 - 1)} = 1$ in $R_q$.*
2. *In $R_{p^2}$, $X^{q^2 - 1} = 1 + p\, g(t)$, where $g(T) := \sum_{k=1}^{p-1} \frac{1}{p}\binom{p}{k} T^{ks} \in \mathbb{Z}[T]$, and $g(t) \ne 0$ in $R_p$.*
3. *$X^{p^{m-2}(q^2 - 1)} \ne 1$ in $R_q$.*

*Proof.* **(1)** By Lemma 2, $X^{q^2 - 1} = 1 + p h_1$ in $R_q$ for some $h_1 \in R_q$. For any integer $k \ge 1$ and any $h \in R_q$,
$$(1 + p^k h)^p = 1 + \sum_{j=1}^p \binom{p}{j} p^{kj} h^j \equiv 1 \pmod{p^{k+1}},$$
since for $1 \le j \le p - 1$, $p \mid \binom{p}{j}$ gives $v_p(\binom{p}{j} p^{kj}) \ge 1 + kj \ge k + 1$, and for $j = p$, $kp \ge 2k \ge k + 1$. Inducting $m - 1$ times yields $X^{p^{m-1}(q^2 - 1)} = (X^{q^2 - 1})^{p^{m-1}} \equiv 1 \pmod{p^m}$, i.e., $X^{p^{m-1}(q^2 - 1)} = 1$ in $R_q$.

**(2)** Work in $R_{p^2}$. Since $X^q - X^{q-1} = 1$, we have $t(X - 1) = 1$, so $t \in R_{p^2}^\times$, $X = 1 + t^{-1} = t^{-1}(t + 1)$, and $X^q = t + 1$. Raising $X = t^{-1}(t + 1)$ to the $q$-th power yields
$$t^{q+1} + t^q = t^q(t + 1) = (t + 1)^q \qquad\text{in } R_{p^2}.$$
Because $s = p^{m-1}$ is a power of $p$, the binomial theorem gives $(t + 1)^s = t^s + 1 + p u$ in $R_{p^2}$ for some $u \in R_{p^2}$. Raising to the $p$-th power in $R_{p^2}$ (using $q = ps$) kills all terms involving $p u$, because $\binom{p}{j} p^j$ is divisible by $p^2$ for every $j \in \{1, \dots, p\}$ ($\binom{p}{1} p = p^2$, and $p^j \ge p^2$ for $j \ge 2$):
$$(t + 1)^q = \bigl((t^s + 1) + p u\bigr)^p = (t^s + 1)^p = t^q + 1 + \sum_{k=1}^{p-1} \binom{p}{k} t^{ks} = t^q + 1 + p\, g(t).$$
Canceling $t^q$ gives $X^{q^2 - 1} = (X^{q-1})^{q+1} = t^{q+1} = 1 + p\, g(t)$ in $R_{p^2}$.

To see $g(t) \ne 0$ in $R_p$, consider the polynomial $G(T) := g(T) \bmod p \in \mathbb{F}_p[T]$. The coefficient of $T^s$ is $\frac{1}{p}\binom{p}{1} = 1 \ne 0$, so $G$ is nonzero, and $\deg G \le (p - 1)s = q - s < q$. If $g(t) = 0$ in $R_p$, then $G(\alpha_u^{q-1}) = G(u) = 0$ for all $u \in \mu_{q+1}(\mathbb{F}_{q^2}) \setminus \{-1\}$, contradicting that a nonzero polynomial of degree $< q$ has at most $q - 1$ roots in the field $\mathbb{F}_{q^2}$. Thus $g(t) \ne 0$ in $R_p$.

**(3)** Notice that for any $k \ge 1$ and $h \in R_q$,
$$(1 + p^k h)^p = 1 + p^{k+1} h + \sum_{j=2}^{p-1} \binom{p}{j} p^{kj} h^j + p^{kp} h^p.$$
Whenever $p$ is odd (for all $k \ge 1$) or $p = 2$ with $k \ge 2$, every term in the sum has $p$-adic valuation $\ge k + 2$: for $2 \le j \le p - 1$, $1 + kj \ge 1 + 2k \ge k + 2$; for $j = p$, if $p \ge 3$ then $kp \ge 3k \ge k + 2$, and if $p = 2, k \ge 2$ then $2k \ge k + 2$. Hence $(1 + p^k h)^p \equiv 1 + p^{k+1} h \pmod{p^{k+2}}$.
- If $p$ is odd (or $p = 2, m = 2$): starting from $X^{q^2 - 1} \equiv 1 + p\, g(t) \pmod{p^2}$ (part 2), induction yields $X^{p^{m-2}(q^2 - 1)} \equiv 1 + p^{m-1} g(t) \pmod{p^m}$. Since $g(t) \not\equiv 0 \pmod{p, f(X)}$, we have $p^{m-1} g(t) \not\equiv 0 \pmod{p^m, f(X)}$, so $X^{p^{m-2}(q^2 - 1)} \ne 1$ in $R_q$.
- If $p = 2$ and $m \ge 3$: then $s = 2^{m-1}$ and $g(t) = t^s$. Squaring part 2 gives $X^{2(q^2 - 1)} \equiv (1 + 2 g(t))^2 = 1 + 4\bigl(g(t) + g(t)^2\bigr) = 1 + 4\, t^s(1 + t^s) \pmod 8$. Let $\zeta \in \mu_{q+1}(\mathbb{F}_{q^2})$ be a primitive $(q+1)$-th root of unity; since $q + 1 \ge 9$ is odd and $s = 2^{m-1}$, we have $(q + 1) \nmid s$, so $\zeta^s \ne 0, 1$ and hence $\zeta^s(1 + \zeta^s) \ne 0$. Thus $g(t) + g(t)^2 \ne 0$ in $R_2$. Inducting from $k = 2$ to $m - 1$ gives $X^{2^{m-2}(q^2 - 1)} \equiv 1 + 2^{m-1}(g(t) + g(t)^2) \pmod{2^m}$, which is $\ne 1$ in $R_q$. $\square$

---

### Conclusion of the Proof

Let $d_0 := \mathrm{ord}_{R_q^\times}(X)$ be the minimal period of $(a_j \bmod q)$ (Lemma 1). If $m = 1$ ($q = p$), Lemma 3 immediately gives $d_0 = p^2 - 1 = p^0(p^2 - 1)$.

If $m \ge 2$, Lemma 4(1) gives $d_0 \mid p^{m-1}(q^2 - 1)$. Reducing $X^{d_0} = 1$ in $R_q$ modulo $p$ gives $X^{d_0} = 1$ in $R_p$, so Lemma 3 implies $(q^2 - 1) \mid d_0$. Since $\gcd(p, q^2 - 1) = 1$, we have $d_0 = p^e(q^2 - 1)$ for some $e \in \{0, 1, \dots, m - 1\}$. If $e \le m - 2$, then $d_0 \mid p^{m-2}(q^2 - 1)$, forcing $X^{p^{m-2}(q^2 - 1)} = 1$ in $R_q$, contradicting Lemma 4(3). Therefore $e = m - 1$, and $d_0 = p^{m-1}(p^{2m} - 1)$. $\blacksquare$

---

## Verification

`verify.py` (exact `int` arithmetic only; AST-checked zero floats/complex constants; run under `.venv/bin/python -B -W error -u`) verifies all 26 prime and prime-power cases ($p = 2, m \in \{1..5\}$; $p = 3, m \in \{1..3\}$; $p = 5, m \in \{1, 2\}$; $p = 7, m \in \{1, 2\}$; and all primes $11 \le p \le 61$ with $m = 1$): exact binomial recurrence and impulse response $c_j$, Lemmas 2 & 3, the closed-form $\bmod p^2$ congruence and nonvanishing of $g$ (and $g + g^2$ for $p = 2, m \ge 3$) in Lemma 4, exact order $p^{m-1}(p^{2m}-1)$ in $R_q^\times$, and direct sequence periods for all cases with $T \le 3120$.
