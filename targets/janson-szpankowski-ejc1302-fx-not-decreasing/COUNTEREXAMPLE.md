# Disproof of Janson–Szpankowski (1997), Remark (iii): $F(x)$ Is Not Always Decreasing

We refute the conjecture in Remark (iii) (p. 6) of Svante Janson and Wojciech Szpankowski, *Analysis of an Asymmetric Leader Election Algorithm*, *Electron. J. Combin.* **4** (1997), `#R17`, 16 pp. (`doi:10.37236/1302`).

## Definitions and Exact Statement

Let $p \in (0, 1)$, $q = 1 - p$, and $r := q/p > 0$. For each integer $k \ge 0$, let $s(k)$ be the number of $1$'s in the binary expansion of $k$ (with $s(0) = 0$). Partition $[0, \infty)$ into consecutive intervals $I_0, I_1, \dots$ of lengths $|I_k| = r^{s(k)}$, so that the right endpoint of $I_k$ is
$$t_k := \sum_{j=0}^{k} |I_j| = \sum_{j=0}^{k} r^{s(j)}.$$
Thus $I_0 = [0, 1]$ ($t_0 = 1$), $I_1 = [1, 1 + r]$ ($t_1 = 1 + r$), $I_2 = [1 + r, 1 + 2r]$ ($t_2 = 1 + 2r$), and $I_3 = [1 + 2r, 1 + 2r + r^2]$ ($t_3 = 1 + 2r + r^2$).

The measure $\mu$ places a point mass $|I_k|$ at $t_k$ for each $k \ge 0$, and Eq. (11) (p. 6) defines
$$F(x) := x \int_0^\infty e^{-xt} \, d\mu(t) = x \sum_{k=0}^\infty |I_k| e^{-x t_k} \qquad (x > 0).$$
(Remark (ii) notes that for $p = q = 1/2$, $r = 1$, $|I_k| = 1$, $t_k = k + 1$, so $F(x) = x/(e^x - 1)$; also, the first $2^m$ intervals satisfy $\sum_{k=0}^{2^m - 1} r^{s(k)} = (1 + r)^m = p^{-m}$, matching p. 6.)

Remark (iii) (p. 6) conjectures that $F(x)$ is decreasing on $(0, \infty)$ for every $p \in (0, 1)$ (and deduces that $F(p^x)$ is then a distribution function).

## Theorem (Counterexample)

Take
$$p = \frac{1}{1001}, \qquad q = \frac{1000}{1001} \qquad (\text{so } r = \frac{q}{p} = 1000),$$
and set
$$x_1 = \frac{1}{20000}, \qquad x_2 = \frac{1}{1000}.$$
Then $0 < x_1 < x_2$, the series defining $F(x)$ converges absolutely for every $x > 0$, and
$$F(x_1) < \frac{2003}{20000} < \frac{1}{9} < \frac{1}{3} < \frac{3996}{11000} < F(x_2).$$
In particular, $F(x)$ is neither strictly decreasing nor nonincreasing on $(0, \infty)$, and $F(p^x)$ fails to be nondecreasing in $x$ (hence is not a distribution function): for $u_1 = \log_p(x_2) < \log_p(x_1) = u_2$, we have $F(p^{u_1}) = F(x_2) > F(x_1) = F(p^{u_2})$.

## Proof

Every step uses only elementary calculus and integer inequalities.

### Step 1: Dyadic block identities and convergence

For every integer $\ell \ge 0$, the integers $k \in \{0, 1, \dots, 2^\ell - 1\}$ correspond bijectively to all binary strings of length $\ell$. Grouping by the number $j$ of $1$'s gives, by the binomial theorem,
$$\sum_{k=0}^{2^\ell - 1} |I_k| = \sum_{j=0}^{\ell} \binom{\ell}{j} r^j = (1 + r)^\ell.$$
(For $r = 1000$, this equals $1001^\ell$.)

For every integer $\ell \ge 0$, each integer $k \in \{2^\ell, \dots, 2^{\ell+1} - 1\}$ has the unique form $k = 2^\ell + m$ with $m \in \{0, \dots, 2^\ell - 1\}$, so $s(k) = 1 + s(m)$ and $|I_k| = r |I_m|$. Hence
$$\sum_{k=2^\ell}^{2^{\ell+1} - 1} |I_k| = r (1 + r)^\ell. \tag{1}$$
Moreover, since $|I_j| > 0$ for all $j$, every $k \ge 2^\ell$ satisfies
$$t_k = \sum_{j=0}^k |I_j| > \sum_{j=0}^{2^\ell - 1} |I_j| = (1 + r)^\ell. \tag{2}$$
In particular, for any $x > 0$ and any $\ell \ge 0$,
$$x \sum_{k=2^\ell}^{2^{\ell+1}-1} |I_k| e^{-x t_k} \le x r (1 + r)^\ell e^{-x (1 + r)^\ell},$$
which is summable over $\ell \ge 0$ because $(1 + r)^\ell \to \infty$ geometrically (with $1 + r > 1$). Thus the positive-term series defining $F(x)$ converges for every $x > 0$ and may be grouped arbitrarily.

### Step 2: Elementary exponential bounds

We use three standard bounds:

1. **$e < 11/4$:** From $e = \sum_{j=0}^\infty \frac{1}{j!}$, we have $j! \ge 24 \cdot 5^{j-4}$ for all $j \ge 4$ (equality at $j = 4$ and $j = 5$; for the inductive step, $j + 1 \ge 5$), with strict inequality for $j \ge 6$. Hence
   $$e < 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} \sum_{m=0}^\infty 5^{-m} = \frac{8}{3} + \frac{1}{24} \cdot \frac{5}{4} = \frac{261}{96} = \frac{87}{32} < \frac{88}{32} = \frac{11}{4},$$
   so $e^{-1} > 4/11$.
2. **$e > 2$:** From $e = 1 + 1 + \sum_{j=2}^\infty \frac{1}{j!} > 2$, we have $e^{-y} < 2^{-y}$ for every $y > 0$.
3. **$e^{-t} \ge 1 - t$ for all $t \in \mathbb{R}$:** The function $h(t) = e^{-t} - (1 - t)$ satisfies $h(0) = 0$ and $h'(t) = 1 - e^{-t}$, which is negative for $t < 0$ and positive for $t > 0$. Setting $t = 1/1000$ gives $e^{-1/1000} \ge 999/1000$.

### Step 3: Lower bound on $F(x_2) = F(1/1000)$

For $r = 1000$, we have $s(0) = 0$ and $s(1) = 1$, so $|I_0| = 1$, $|I_1| = 1000$, and $t_1 = 1 + 1000 = 1001$. Since every term of $F(x_2)$ is strictly positive, retaining only $k = 1$ gives
$$F\!\left(\frac{1}{1000}\right) > \frac{1}{1000} \cdot 1000 \cdot e^{-1001/1000} = e^{-1} e^{-1/1000}.$$
By bounds (1) and (3) of Step 2,
$$F\!\left(\frac{1}{1000}\right) > \frac{4}{11} \cdot \frac{999}{1000} = \frac{3996}{11000} > \frac{1}{3},$$
because $3 \cdot 3996 = 11988 > 11000$.

### Step 4: Upper bound on $F(x_1) = F(1/20000)$

Partition $\mathbb{Z}_{\ge 0}$ into $\{0, 1, 2\}$, $\{3\}$, and the dyadic blocks $B_\ell := \{2^\ell, \dots, 2^{\ell+1} - 1\}$ for $\ell \ge 2$. Write $F(x_1) = S_0 + S_1 + \sum_{\ell=2}^\infty T_\ell$ accordingly.

- **Contribution of $\{0, 1, 2\}$ ($S_0$):** We have $s(0) = 0$, $s(1) = 1$, $s(2) = 1$, so $|I_0| + |I_1| + |I_2| = 1 + 1000 + 1000 = 2001$. Since $x_1 t_k > 0$, we have $e^{-x_1 t_k} < 1$, and thus
  $$S_0 = \frac{1}{20000} \sum_{k=0}^2 |I_k| e^{-x_1 t_k} < \frac{2001}{20000}.$$

- **Contribution of $\{3\}$ ($S_1$):** Since $3 = (11)_2$, we have $s(3) = 2$, $|I_3| = 1000^2 = 10^6$, and $t_3 = 2001 + 10^6 = 1002001 > 10^6 = 50 \cdot 20000$. Therefore $x_1 t_3 > 50$. By bound (2) of Step 2, $e^{-x_1 t_3} < 2^{-50}$, so
  $$S_1 = \frac{10^6}{20000} e^{-x_1 t_3} < \frac{50}{2^{50}} < \frac{1}{20000},$$
  because $50 \cdot 20000 = 10^6 < 2^{50}$ (indeed $2^{20} = 1048576 > 10^6$).

- **Contribution of dyadic blocks $\ell \ge 2$ ($\sum_{\ell=2}^\infty T_\ell$):** We first prove by induction that
  $$1001^\ell \ge 500000 \ell \qquad \text{for all integers } \ell \ge 2. \tag{3}$$
  - *Base case ($\ell = 2$):* $1001^2 = 1002001 \ge 1000000 = 500000 \cdot 2$.
  - *Inductive step:* Assume $1001^\ell \ge 500000 \ell$ with $\ell \ge 2$. Then
    $$1001^{\ell+1} = 1001 \cdot 1001^\ell \ge 1001 \cdot 500000 \ell > 2 \cdot 500000 \ell \ge 500000(\ell + 1),$$
    since $2\ell \ge \ell + 1$ for $\ell \ge 1$.

  Now fix any $\ell \ge 2$. By (2) and (3), every $k \in B_\ell$ satisfies
  $$x_1 t_k > \frac{1001^\ell}{20000} \ge \frac{500000 \ell}{20000} = 25 \ell,$$
  so bound (2) of Step 2 gives $e^{-x_1 t_k} < 2^{-25\ell}$. Combining this with (1) and the inequality $1001 < 1024 = 2^{10}$ yields
  $$T_\ell = \frac{1}{20000} \sum_{k \in B_\ell} |I_k| e^{-x_1 t_k} < \frac{1000 \cdot 1001^\ell}{20000} \cdot 2^{-25\ell} < \frac{1}{20} \cdot 2^{10\ell} \cdot 2^{-25\ell} = \frac{1}{20} \cdot 2^{-15\ell}.$$
  Summing the geometric series over $\ell \ge 2$ and using $1 - 2^{-15} > 1/2$ (as $2^{15} > 2$) gives
  $$\sum_{\ell=2}^\infty T_\ell < \frac{1}{20} \cdot \frac{2^{-30}}{1 - 2^{-15}} < \frac{1}{20} \cdot 2^{-29} < \frac{1}{20000},$$
  because $20 \cdot 2^{29} > 20000$ (i.e., $2^{29} > 1000$).

Summing the three estimates gives
$$F\!\left(\frac{1}{20000}\right) = S_0 + S_1 + \sum_{\ell=2}^\infty T_\ell < \frac{2001}{20000} + \frac{1}{20000} + \frac{1}{20000} = \frac{2003}{20000} < \frac{1}{9},$$
because $9 \cdot 2003 = 18027 < 20000$.

### Step 5: Conclusion

Combining Steps 3 and 4, we have $0 < x_1 = 1/20000 < 1/1000 = x_2$ and
$$F(x_1) < \frac{1}{9} < \frac{1}{3} < F(x_2).$$
Hence $F(x)$ is not decreasing for $p = 1/1001, q = 1000/1001$. Since $p \in (0, 1)$, the map $x \mapsto p^x$ is strictly decreasing on $\mathbb{R}$, so setting $u_1 = \log_p(x_2)$ and $u_2 = \log_p(x_1)$ gives $u_1 < u_2$ with $F(p^{u_1}) = F(x_2) > F(x_1) = F(p^{u_2})$; therefore $F(p^x)$ is not a cumulative distribution function either. $\square$

## Remark

The ratio $x_2 / x_1 = 20$ is strictly smaller than $1/p = 1001$, so $F(x_1) < F(x_2)$ does not conflict with Theorem 2's implication $\mathbf{P}(H_n \le k) \le \mathbf{P}(H_n \le k+1) \implies F(x) \le F(px)$ (since $p < 1$ makes $px < x$ on the discrete grid $\{p^k n : k \in \mathbb{Z}\}$). Notice also that the remark on p. 2 calling $p$ the probability of throwing a head differs from pp. 1 and 3 where $p$ is the survival probability ($q = 1 - p$); in all cases $p \in (0, 1)$, $q = 1 - p$, and Eq. (11) defines $F(x)$ unambiguously via $|I_k| = (q/p)^{s(k)}$, which matches Remark (ii) and $\sum_{k=0}^{2^m-1} |I_k| = p^{-m}$.
