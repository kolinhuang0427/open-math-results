# Exact Last Gap of Multivariate Polynomials over $\mathbb{Z}_m$

## Theorem

For integers $m \ge 2$, $n \ge 1$, and $d \ge 1$, let $\mathbb{Z}_m := \mathbb{Z}/m\mathbb{Z}$, and for a polynomial $P \in \mathbb{Z}_m[x_1, \dots, x_n]$ let $Z_m(P) := \{x \in \mathbb{Z}_m^n : P(x) \equiv 0 \pmod m\}$. Define the *last gap*
$$G(m, n, d) := m^n - \max\bigl\{|Z_m(P)| : P \in \mathbb{Z}_m[x_1, \dots, x_n],\; \deg P \le d,\; |Z_m(P)| < m^n\bigr\},$$
that is, the minimum number of non-roots in $\mathbb{Z}_m^n$ of any polynomial of total degree at most $d$ that does not vanish identically as a function on $\mathbb{Z}_m^n$. (Here $\deg P$ denotes total degree.)

For a prime $p$ and integer $k \ge 0$, let $s_p(k)$ be the sum of the base-$p$ digits of $k$, and let $v_p(k)$ be the $p$-adic valuation of $k$ (the largest $e \ge 0$ with $p^e \mid k$, with $v_p(0) = \infty$).

1. **(Prime powers)** For any prime $p$, integer $q \ge 1$, $n \ge 1$, and $d \ge 1$, define
   $$D^*(p, q, n, d) := \max\left\{\sum_{i=1}^n s_p(k_i) : k_1, \dots, k_n \in \mathbb{Z}_{\ge 0},\; \sum_{i=1}^n k_i \le d,\; \sum_{i=1}^n v_p(k_i!) \le q - 1\right\}.$$
   Then $1 \le D^*(p, q, n, d) \le nq(p - 1)$, and
   $$G(p^q, n, d) = \alpha_p\bigl(nq,\, D^*(p, q, n, d)\bigr),$$
   where for integers $M \ge 1$ and $0 \le D \le M(p - 1)$,
   $$\alpha_p(M, D) := \begin{cases} 1 & \text{if } D = M(p - 1), \\ (p - r)\, p^{M - s - 1} & \text{if } D < M(p - 1), \end{cases}$$
   with $D = s(p - 1) + r$, $s \in \mathbb{Z}_{\ge 0}$, and $0 \le r \le p - 2$.

2. **(Arbitrary moduli)** For any integer $m \ge 2$ with prime-power factorization $m = \prod_{j=1}^\ell p_j^{q_j}$ (distinct primes $p_j$, integers $q_j \ge 1$),
   $$G(m, n, d) = m^n \cdot \min_{1 \le j \le \ell} \frac{G(p_j^{q_j}, n, d)}{p_j^{q_j n}}.$$

**Corollary (Degree $d = 2$; resolving Surówka–Regan `arXiv:1404.4852v2`, §Future work).**
For all $n \ge 1$ and $q \ge 1$:
- $G(2^q, 1, 2) = 2^{q-1}$ and $G(2^q, n, 2) = 2^{qn - 2} = 2^{q(n-2) + 2(q-1)}$ for all $n \ge 2$ (confirming the exact conjecture in `arXiv:1404.4852v2`, L4099–4100: $2^{(q-1)n}$ for $n \le 2$ and $2^{q(n-2)+2(q-1)}$ for $n \ge 3$);
- $G(p^q, n, 2) = (p - 2) p^{qn - 1}$ for every odd prime $p \ge 3$;
- for arbitrary $m \ge 2$, $G(m, n, 2) = m^n \min_{p \mid m} \gamma_p$, where $\gamma_2 = \frac{1}{2}$ if $n = 1$ and $\gamma_2 = \frac{1}{4}$ if $n \ge 2$, and $\gamma_p = \frac{p - 2}{p}$ for every odd prime $p$.

---

## Lemma 1 (Alon–Füredi bound over $\mathbb{F}_p^M$)

Let $p$ be a prime, $M \ge 1$, and let $Q \in \mathbb{F}_p[y_1, \dots, y_M]$ be a nonzero polynomial with individual degree at most $p - 1$ in every variable and total degree $D$ (so $0 \le D \le M(p - 1)$). Then
$$|\{y \in \mathbb{F}_p^M : Q(y) \neq 0\}| \ge \alpha_p(M, D).$$

*(Note: Because every individual degree is at most $p - 1$, $Q$ is nonzero as a polynomial if and only if it is nonzero as a function on $\mathbb{F}_p^M$, by the standard inductive check on $M$.)*

**Proof.**
First note that for fixed $M$, $\alpha_p(M, D)$ is non-increasing in $D$: increasing $D$ by $1$ either increments $r$ (decreasing $p - r$ by $1$) or sends $(s, p - 2)$ to $(s + 1, 0)$ (replacing $2 p^{M - s - 1}$ by $p \cdot p^{M - s - 2} = p^{M - s - 1}$ when $s + 1 < M$, or replacing $2$ by $1$ when $s + 1 = M$).

We induct on $M$. For $M = 1$, a nonzero polynomial of degree $D \le p - 1$ over $\mathbb{F}_p$ has at most $D$ roots, hence at least $p - D = \alpha_p(1, D)$ non-roots.

Now let $M \ge 2$, and write $Q(y_1, \dots, y_M) = \sum_{j=0}^t Q_j(y_1, \dots, y_{M-1}) y_M^j$ with $0 \le t \le p - 1$, $Q_t \neq 0$, and $D' := \deg Q_t \le \min\bigl(D - t,\, (M - 1)(p - 1)\bigr)$. Each $y' \in \mathbb{F}_p^{M-1}$ with $Q_t(y') \neq 0$ yields a degree-$t$ univariate polynomial $y_M \mapsto Q(y', y_M)$ with at least $p - t$ non-roots in $\mathbb{F}_p$. By the induction hypothesis and monotonicity of $\alpha_p(M - 1, \cdot)$,
$$|\{y \in \mathbb{F}_p^M : Q(y) \neq 0\}| \ge (p - t)\, \alpha_p(M - 1, D') \ge (p - t)\, \alpha_p\bigl(M - 1,\, \min(D - t, (M - 1)(p - 1))\bigr).$$
It remains to verify $(p - t)\, \alpha_p(M - 1, \widetilde{D}) \ge \alpha_p(M, D)$, where $\widetilde{D} := \min(D - t, (M - 1)(p - 1))$:
- If $D = M(p - 1)$, then $\alpha_p(M, D) = 1 \le (p - t) \cdot 1$ (as $t \le p - 1$).
- Suppose $D < M(p - 1)$, and write $D = s(p - 1) + r$ ($0 \le s \le M - 1$, $0 \le r \le p - 2$).
  - If $D - t \ge (M - 1)(p - 1)$, then since $t \le p - 1$ and $D < M(p - 1)$, we must have $s = M - 1$ and $r = D - (M - 1)(p - 1) \ge t$, so $(p - t)\, \alpha_p(M - 1, (M - 1)(p - 1)) = p - t \ge p - r = \alpha_p(M, D)$.
  - Otherwise $D - t < (M - 1)(p - 1)$; write $D - t = s'(p - 1) + r'$ with $0 \le s' \le M - 2$ and $0 \le r' \le p - 2$. We compare $(p - t)(p - r') p^{M - 2 - s'}$ with $(p - r) p^{M - 1 - s}$:
    - If $r' + t \le p - 2$, then $s' = s$ and $r = r' + t$, so $(p - t)(p - r') = p(p - r' - t) + t r' \ge p(p - r)$, giving $(p - t)(p - r') p^{M - 2 - s} \ge (p - r) p^{M - 1 - s}$.
    - If $r' + t \ge p - 1$, note that $r' + t \le (p - 2) + (p - 1) = 2p - 3$, so $s' = s - 1$ and $r = r' + t - (p - 1) \in \{0, \dots, p - 2\}$. Then $p^{M - 2 - s'} = p^{M - 1 - s}$, and $(p - t)(p - r') - (p - r) = (p - t)(p - r') - (2p - 1 - r' - t) = (p - 1 - t)(p - 1 - r') \ge 0$ (since $t \le p - 1$ and $r' \le p - 2$).

This completes the induction. $\square$

---

## Lemma 2 (Falling-binomial basis properties)

For each integer $k \ge 0$, let $\binom{x}{k} := \frac{1}{k!}\prod_{j=0}^{k-1}(x - j) \in \mathbb{Q}[x]$ (with $\binom{x}{0} := 1$). For any polynomial $\widetilde{P} \in \mathbb{Z}[x_1, \dots, x_n]$ of total degree at most $d$, there exist unique coefficients $b_k \in \mathbb{Q}$ (indexed by $k = (k_1, \dots, k_n) \in \mathbb{Z}_{\ge 0}^n$ with $|k| := k_1 + \cdots + k_n \le d$) such that
$$\widetilde{P}(x_1, \dots, x_n) = \sum_{|k| \le d} b_k \prod_{i=1}^n \binom{x_i}{k_i}.$$
Moreover:
1. For every $k$, the integer $\prod_{i=1}^n k_i!$ divides $b_k$ in $\mathbb{Z}$ (in particular, $b_k \in \mathbb{Z}$ and $v_p(b_k) \ge \sum_{i=1}^n v_p(k_i!)$ for every prime $p$).
2. If an integer $M \ge 1$ divides $\widetilde{P}(x)$ for all $x \in \mathbb{Z}^n$, then $M \mid b_k$ for every $k$.

**Proof.**
Uniqueness and existence follow because $\{\prod_{i=1}^n \binom{x_i}{k_i} : |k| \le d\}$ has the same cardinality as the monomial basis and is triangular with respect to total degree.

**(1)** By $\mathbb{Z}$-linearity, it suffices to verify the claim when $\widetilde{P}$ is a single monomial $\prod_{i=1}^n x_i^{m_i}$. Multiplying the univariate expansions reduces this to showing that for every $m \ge 0$, $x^m$ is a $\mathbb{Z}$-linear combination of $\{j!\binom{x}{j} : 0 \le j \le m\}$. We induct on $m$: $x^0 = 0!\binom{x}{0}$, and since $x \cdot j!\binom{x}{j} = j!\bigl((j + 1)\binom{x}{j+1} + j\binom{x}{j}\bigr) = (j + 1)!\binom{x}{j+1} + j \cdot j!\binom{x}{j}$, the inductive step preserves integrality of the coefficients.

**(2)** Define the forward difference operator $(\Delta_i f)(x) := f(x + e_i) - f(x)$ (where $e_i$ is the $i$-th standard basis vector). Since $\Delta_i \binom{x_i}{j} = \binom{x_i}{j - 1}$ for $j \ge 1$ and $\Delta_i \binom{x_i}{0} = 0$, applying $\Delta_1^{k_1} \cdots \Delta_n^{k_n}$ to $\widetilde{P}$ and evaluating at $(0, \dots, 0)$ isolates $b_k$:
$$b_k = \bigl(\Delta_1^{k_1} \cdots \Delta_n^{k_n} \widetilde{P}\bigr)(0, \dots, 0) = \sum_{j_1=0}^{k_1} \cdots \sum_{j_n=0}^{k_n} (-1)^{|k - j|} \left(\prod_{i=1}^n \binom{k_i}{j_i}\right) \widetilde{P}(j_1, \dots, j_n).$$
Every term on the right-hand side is divisible by $M$, so $M \mid b_k$. $\square$

---

## Lemma 3 (Digit-packing exchange)

Let $p$ be a prime and let $q, n \ge 1$. For any $k = (k_1, \dots, k_n) \in \{0, \dots, p^q - 1\}^n$, put $D := \sum_{i=1}^n s_p(k_i)$ and write $D = s(p - 1) + r$ with $s \in \mathbb{Z}_{\ge 0}$ and $0 \le r \le p - 2$ (or $s = nq, r = 0$ if $D = nq(p - 1)$). Then there exists $k^* = (k_1^*, \dots, k_n^*) \in \{0, \dots, p^q - 1\}^n$ such that:
1. $\sum_{i=1}^n s_p(k_i^*) = D$;
2. in the multiset of $nq$ base-$p$ digits $\{k_{i,t}^* : 1 \le i \le n,\, 0 \le t < q\}$, exactly $s$ digits equal $p - 1$, one digit equals $r$ (if $r > 0$), and all remaining digits equal $0$;
3. $\sum_{i=1}^n k_i^* \le \sum_{i=1}^n k_i$, and $\sum_{i=1}^n v_p(k_i^*!) \le \sum_{i=1}^n v_p(k_i!)$.

**Proof.**
Among all digit arrays $d = (d_{i,t}) \in \{0, \dots, p - 1\}^{n \times q}$ with $\sum_{i,t} d_{i,t} = D$, pick one minimizing the weighted sum $\Phi(d) := \sum_{i=1}^n \sum_{t=0}^{q-1} d_{i,t} p^t$, and subject to that, maximizing $\Psi(d) := \sum_{i,t} d_{i,t}^2$. (Such a $d$ exists because the feasible set is finite and contains the base-$p$ expansion of $k$.)
- If there existed $(i, t)$ and $(j, t')$ with $t < t'$, $d_{i,t} < p - 1$, and $d_{j,t'} > 0$, then increasing $d_{i,t}$ by $1$ and decreasing $d_{j,t'}$ by $1$ would preserve $\sum d = D$ while decreasing $\Phi(d)$ by $p^{t'} - p^t > 0$, contradicting minimality. Hence there is a level $t_0$ such that $d_{i,t} = p - 1$ for all $t < t_0$ and $d_{i,t} = 0$ for all $t > t_0$.
- If two distinct entries $d_{i, t_0}, d_{j, t_0}$ at level $t_0$ both lay in $\{1, \dots, p - 2\}$, assuming without loss of generality $d_{i, t_0} \le d_{j, t_0}$, replacing $(d_{i, t_0}, d_{j, t_0})$ by $(d_{i, t_0} - 1, d_{j, t_0} + 1)$ would preserve both $\sum d = D$ and $\Phi(d)$ while increasing $\Psi(d)$ by $2(d_{j, t_0} - d_{i, t_0} + 1) > 0$, contradicting maximality.

Thus at most one entry of $d$ lies in $\{1, \dots, p - 2\}$, so setting $k_i^* := \sum_{t=0}^{q-1} d_{i,t} p^t$ establishes (1) and (2). By minimality of $\Phi$, $\sum_{i=1}^n k_i^* = \Phi(d) \le \sum_{i=1}^n k_i$. Finally, by Legendre's formula $v_p(m!) = (m - s_p(m))/(p - 1)$ (valid for all $m \ge 0$),
$$\sum_{i=1}^n v_p(k_i^*!) = \frac{\sum_{i=1}^n k_i^* - D}{p - 1} \le \frac{\sum_{i=1}^n k_i - D}{p - 1} = \sum_{i=1}^n v_p(k_i!). \qquad \square$$

---

## Proof of the Theorem

### Part 1: Prime powers $m = p^q$

First verify the range $1 \le D^* \le nq(p - 1)$ where $D^* := D^*(p, q, n, d)$:
- The tuple $(1, 0, \dots, 0)$ satisfies $1 \le d$ and $v_p(1!) = 0 \le q - 1$, giving $D^* \ge s_p(1) = 1$.
- For any feasible tuple $(k_1, \dots, k_n)$, each $k_i$ satisfies $v_p(k_i!) \le q - 1$. Since $v_p((p^q)!) = \frac{p^q - 1}{p - 1} = 1 + p + \cdots + p^{q-1} \ge q$ (for all $p \ge 2, q \ge 1$), every feasible $k_i$ satisfies $0 \le k_i \le p^q - 1$. Hence $s_p(k_i) \le q(p - 1)$, giving $D^* \le nq(p - 1)$.

**Lower bound: $G(p^q, n, d) \ge \alpha_p(nq, D^*)$.**
Let $P \in \mathbb{Z}_{p^q}[x_1, \dots, x_n]$ have total degree $\le d$ and satisfy $|Z_{p^q}(P)| < p^{qn}$. Lift $P$ to a polynomial $\widetilde{P} \in \mathbb{Z}[x_1, \dots, x_n]$ of total degree $\le d$, and let
$$v := \min_{x \in \mathbb{Z}^n} v_p(\widetilde{P}(x)).$$
Because $P$ does not vanish identically modulo $p^q$, we have $0 \le v \le q - 1$, and moreover there exists $\bar{x} \in \{0, \dots, p^q - 1\}^n$ with $v_p(\widetilde{P}(\bar{x})) = v$ (reducing any minimizer modulo $p^q$ preserves $\widetilde{P} \bmod p^q$, hence preserves $v_p(\widetilde{P})$ since $v < q$).

Expand $\widetilde{P}(x) = \sum_{|k| \le d} b_k \prod_{i=1}^n \binom{x_i}{k_i}$ as in Lemma 2. By Lemma 2(2), $p^v \mid b_k$ for every $k$, so $c_k := (b_k / p^v) \bmod p \in \mathbb{F}_p$ is well-defined. Whenever $c_k \neq 0$, we have $v_p(b_k) = v \le q - 1$, so Lemma 2(1) yields
$$\sum_{i=1}^n v_p(k_i!) \le v_p(b_k) = v \le q - 1.$$
As noted above, this implies $0 \le k_i \le p^q - 1$ for every $i \in [n]$, and by definition of $D^*$, $\sum_{i=1}^n s_p(k_i) \le D^*$.

Biject $\{0, \dots, p^q - 1\}^n$ with $\mathbb{F}_p^{nq}$ via base-$p$ expansions $x_i = \sum_{t=0}^{q-1} x_{i,t} p^t$ ($x_{i,t} \in \{0, \dots, p - 1\}$). For each $k_i = \sum_{t=0}^{q-1} k_{i,t} p^t$ ($0 \le k_{i,t} \le p - 1$), Lucas's theorem gives
$$\binom{x_i}{k_i} \equiv \prod_{t=0}^{q-1} \binom{x_{i,t}}{k_{i,t}} \pmod p,$$
where each factor $\binom{y}{a} := (a!)^{-1}\prod_{j=0}^{a-1}(y - j) \in \mathbb{F}_p[y]$ (well-defined since $0 \le a \le p - 1$) is a univariate polynomial of degree $a \le p - 1$. Therefore, on $\{0, \dots, p^q - 1\}^n$, the function $x \mapsto (\widetilde{P}(x) / p^v) \bmod p$ is computed by the polynomial
$$Q\bigl((x_{i,t})\bigr) := \sum_{\substack{|k| \le d \\ \sum v_p(k_i!) \le q - 1}} c_k \prod_{i=1}^n \prod_{t=0}^{q-1} \binom{x_{i,t}}{k_{i,t}} \in \mathbb{F}_p\bigl[\{x_{i,t}\}_{1 \le i \le n,\, 0 \le t < q}\bigr].$$
Since $Q(\bar{x}_{\cdot,\cdot}) = (\widetilde{P}(\bar{x})/p^v) \bmod p \neq 0$, $Q$ is a nonzero polynomial in $nq$ variables with every individual degree at most $p - 1$ and total degree $D \le D^*$. By Lemma 1 and monotonicity of $\alpha_p(nq, \cdot)$,
$$p^{qn} - |Z_{p^q}(P)| \ge |\{x \in \{0, \dots, p^q - 1\}^n : v_p(\widetilde{P}(x)) = v\}| = |\{y \in \mathbb{F}_p^{nq} : Q(y) \neq 0\}| \ge \alpha_p(nq, D) \ge \alpha_p(nq, D^*).$$

**Upper bound (sharpness): $G(p^q, n, d) \le \alpha_p(nq, D^*)$.**
Choose a feasible tuple $k$ attaining $D^*$, and apply Lemma 3 to obtain $k^* = (k_1^*, \dots, k_n^*) \in \{0, \dots, p^q - 1\}^n$ with base-$p$ digits $k_{i,t}^*$, $\sum_{i=1}^n s_p(k_i^*) = D^*$, $\sum_{i=1}^n k_i^* \le \sum_{i=1}^n k_i \le d$, and $v_0^* := \sum_{i=1}^n v_p(k_i^*!) \le \sum_{i=1}^n v_p(k_i!) \le q - 1$. Consider the polynomial
$$P^*(x_1, \dots, x_n) := p^{q - 1 - v_0^*} \prod_{i=1}^n \prod_{j=0}^{k_i^* - 1} (x_i - j) \in \mathbb{Z}_{p^q}[x_1, \dots, x_n].$$
Then $\deg P^* = \sum_{i=1}^n k_i^* \le d$, and $q - 1 - v_0^* \ge 0$. Writing $\prod_{i=1}^n k_i^*! = p^{v_0^*} u$ with $p \nmid u$, we have $P^*(x) = p^{q-1} u \prod_{i=1}^n \binom{x_i}{k_i^*}$ for all $x \in \mathbb{Z}^n$. By Lucas's theorem, for $x \in \{0, \dots, p^q - 1\}^n$ with base-$p$ digits $x_{i,t} \in \{0, \dots, p - 1\}$,
$$P^*(x) \not\equiv 0 \pmod{p^q} \iff p \nmid \prod_{i=1}^n \binom{x_i}{k_i^*} \iff \forall i \in [n],\; \forall t \in \{0, \dots, q - 1\},\; \binom{x_{i,t}}{k_{i,t}^*} \not\equiv 0 \pmod p,$$
which holds if and only if $x_{i,t} \ge k_{i,t}^*$ for all $(i, t)$ (since $0 \le x_{i,t}, k_{i,t}^* \le p - 1$). By Lemma 3(2), writing $D^* = s(p - 1) + r$, the exact number of such $x$ is
$$\prod_{i=1}^n \prod_{t=0}^{q-1} (p - k_{i,t}^*) = \begin{cases} 1^{nq} = 1 & \text{if } D^* = nq(p - 1), \\ 1^s \cdot (p - r) \cdot p^{nq - s - 1} = (p - r)\, p^{nq - s - 1} & \text{if } D^* < nq(p - 1), \end{cases}$$
which equals $\alpha_p(nq, D^*) \ge 1$. Hence $|Z_{p^q}(P^*)| < p^{qn}$ and $G(p^q, n, d) \le \alpha_p(nq, D^*)$. This proves Part 1.

---

### Part 2: Arbitrary moduli $m = \prod_{j=1}^\ell p_j^{q_j}$

For any $P \in \mathbb{Z}_m[x_1, \dots, x_n]$ of total degree $\le d$, let $P_j \in \mathbb{Z}_{p_j^{q_j}}[x_1, \dots, x_n]$ be its reduction modulo $p_j^{q_j}$ (also of degree $\le d$). By the Chinese Remainder Theorem,
$$|Z_m(P)| = \prod_{j=1}^\ell |Z_{p_j^{q_j}}(P_j)|.$$
If $|Z_m(P)| < m^n$, then $|Z_{p_{j_0}^{q_{j_0}}}(P_{j_0})| < p_{j_0}^{q_{j_0} n}$ for at least one index $j_0 \in [\ell]$. Applying Part 1 to $P_{j_0}$ and the trivial bound $|Z_{p_j^{q_j}}(P_j)| \le p_j^{q_j n}$ for all $j \neq j_0$ yields
$$|Z_m(P)| \le \bigl(p_{j_0}^{q_{j_0} n} - G(p_{j_0}^{q_{j_0}}, n, d)\bigr) \prod_{j \neq j_0} p_j^{q_j n} = m^n\left(1 - \frac{G(p_{j_0}^{q_{j_0}}, n, d)}{p_{j_0}^{q_{j_0} n}}\right),$$
so $m^n - |Z_m(P)| \ge m^n \min_{1 \le j \le \ell} \frac{G(p_j^{q_j}, n, d)}{p_j^{q_j n}}$.

Conversely, let $j_0$ attain this minimum, and let $P_{j_0}^* \in \mathbb{Z}_{p_{j_0}^{q_{j_0}}}[x_1, \dots, x_n]$ be a polynomial of degree $\le d$ attaining $G(p_{j_0}^{q_{j_0}}, n, d)$ non-roots. Write $M_0 := m / p_{j_0}^{q_{j_0}}$ (coprime to $p_{j_0}^{q_{j_0}}$), choose an integer $u$ with $u M_0 \equiv 1 \pmod{p_{j_0}^{q_{j_0}}}$, and set $P := u M_0 P_{j_0}^* \in \mathbb{Z}_m[x_1, \dots, x_n]$ (lifting coefficients of $P_{j_0}^*$ arbitrarily to $\mathbb{Z}$). Then $\deg P \le d$, $P \equiv P_{j_0}^* \pmod{p_{j_0}^{q_{j_0}}}$, and $P \equiv 0 \pmod{p_j^{q_j}}$ for all $j \neq j_0$. By CRT,
$$|Z_m(P)| = \bigl(p_{j_0}^{q_{j_0} n} - G(p_{j_0}^{q_{j_0}}, n, d)\bigr) M_0^n = m^n\left(1 - \frac{G(p_{j_0}^{q_{j_0}}, n, d)}{p_{j_0}^{q_{j_0} n}}\right) < m^n,$$
achieving equality. This proves Part 2.

---

### Proof of the Corollary (Degree $d = 2$)

- **$p = 2$, $q \ge 1$:** For $k \in \{0, 1, 2\}$, we have $s_2(0) = 0, s_2(1) = 1, s_2(2) = 1$, so $s_2(k) \le \min(k, 1)$.
  - When $n = 1$: $D^*(2, q, 1, 2) = 1$ (attained by $k_1 = 1$, $v_2(1!) = 0 \le q - 1$). Thus $s = 1, r = 0$, and $G(2^q, 1, 2) = 1$ if $q = 1$ (since $D^* = 1 = 1\cdot 1\cdot 1$) and $(2 - 0) 2^{q - 2} = 2^{q - 1}$ if $q \ge 2$; in both cases $G(2^q, 1, 2) = 2^{q - 1}$.
  - When $n \ge 2$: $\sum_{i=1}^n s_2(k_i) \le \sum_{i=1}^n k_i \le 2$, attained by $k = (1, 1, 0, \dots, 0)$ (with $\sum v_2(k_i!) = 0 \le q - 1$). Thus $D^*(2, q, n, 2) = 2$, giving $s = 2, r = 0$, and $G(2^q, n, 2) = 1$ if $nq = 2$ (i.e., $n = 2, q = 1$, where $2^{qn - 2} = 2^0 = 1$) and $2 \cdot 2^{qn - 3} = 2^{qn - 2}$ if $nq \ge 3$; in both cases $G(2^q, n, 2) = 2^{qn - 2}$. (Note $2^{qn - 2} = 2^{(q-1)n}$ when $n = 2$, and $2^{qn - 2} = 2^{q(n-2) + 2(q-1)}$ for all $n \ge 3$.)
- **Odd prime $p \ge 3$, $q \ge 1$, $n \ge 1$:** For $k \in \{0, 1, 2\}$, since $2 \le p - 1$, we have $s_p(k) = k$ and $v_p(k!) = 0 \le q - 1$. Thus $D^*(p, q, n, 2) = 2$ (attained by $k_1 = 2$, others $0$).
  - If $p = 3$: $2 = 1\cdot 2 + 0$ ($s = 1, r = 0$). When $nq = 1$, $D^* = 2 = nq(p-1)$, giving $1 = (3 - 2) 3^0$; when $nq \ge 2$, $(3 - 0) 3^{qn - 2} = 3^{qn - 1} = (3 - 2) 3^{qn - 1}$.
  - If $p \ge 5$: $2 = 0\cdot(p - 1) + 2 < nq(p - 1)$ ($s = 0, r = 2$), giving $(p - 2) p^{qn - 1}$.
- **Arbitrary $m \ge 2$:** Substitute the prime-power fractions $G(p^q, n, 2)/p^{qn}$ into Part 2.

*(Remarks on `arXiv:1404.4852v2`:
1. Table `tab:d2 back gap` prints `1` for $r = 15, n = 1$; the true value is $G(15, 1, 2) = 15 \cdot \min(\frac{1}{3}, \frac{3}{5}) = 5$, attained by $P(x) = 5x(x - 1) \pmod{15}$ (which has $10$ roots and $5$ non-roots $\{2, 5, 8, 11, 14\}$). Every other entry of Table `tab:d2 back gap` and every printed entry of Table `tab:d3 back gap` matches our formula exactly.
2. In passing, Hypothesis 3 of `§Future work` (L4119–4121) — that the number of attainable solution counts $|S(m, n, d)|$ over $\mathbb{Z}_m$ is a function solely of $(|S(p_i^{r_i}, n, d)|)_i$ — is false: for $n = 2, d = 2$, direct enumeration gives $S(2,2,2) = \{0,1,2,3,4\}$ ($|S|=5$), $S(3,2,2) = \{0,1,2,3,4,5,6,9\}$ ($|S|=8$), and $S(5,2,2) = \{0,1,4,5,6,9,10,25\}$ ($|S|=8$), yet by CRT $|S(6,2,2)| = |S(2)\cdot S(3)| = 18 \neq 24 = |S(2)\cdot S(5)| = |S(10,2,2)|$.)* $\blacksquare$
