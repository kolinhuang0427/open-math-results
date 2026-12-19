# Proof: `NP`-Completeness of `natural-reducibility` (`N-POLY-RED`) and `factor-with-specific-coefficients` ($m \ge 1$)

**Target:** `targets/dfm-2210.07030-natural-reducibility`  
**Primary Sources:**
- A. Dennunzio, E. Formenti, and L. Margara, *"Hard to Detect Factors of Univariate Integer Polynomials"*, `arXiv:2210.07030v1` (Oct 2022) / *Mathematics* **11**(16):3602 (Aug 2023, `doi:10.3390/math11163602`), §4.1 Definition 4.1 & Question 1 (Q7, `natural-reducibility`) and §4.2 Definition 4.5 & Question 2 (Q8, `factor-with-specific-coefficients`).
- L. Margara, *"A heuristic technique for decomposing multisets of non-negative integers according to the Minkowski sum"*, *Discrete Math. Theor. Comput. Sci.* **24**(2) (2022), Problem `N-POLY-RED`.

Throughout, univariate polynomials $p(x) = \sum_{d=0}^n c_d x^d \in \mathbb{Z}[x]$ are represented densely with coefficients encoded in binary (bit-length $\Theta\!\bigl(n + \sum_{d=0}^n \log(|c_d| + 2)\bigr)$), and $\mathrm{coef}(p, d) := c_d$ (with $c_d = 0$ outside $[0, n]$). The $\ell_1$-norm is $\|p\|_1 := \sum_{d=0}^n |c_d|$ and the $\ell_2$-norm is $\|p\|_2 := (\sum_{d=0}^n c_d^2)^{1/2}$.

---

## Theorem 1 (`natural-reducibility` / `N-POLY-RED` is $\mathsf{NP}$-Complete)

Let `natural-reducibility` be the decision problem: given a monic polynomial $p(x) \in \mathbb{Z}[x]$, decide whether there exist non-constant polynomials $q(x), r(x) \in \mathbb{N}[x]$ ($\deg q, \deg r \ge 1$) such that $p(x) = q(x) r(x)$.

Then `natural-reducibility` is $\mathsf{NP}$-complete. Moreover, this holds **simultaneously**:
- under the convention $\mathbb{N} = \mathbb{Z}_{\ge 0}$ and under the convention $\mathbb{N} = \mathbb{Z}_{>0}$ (strictly positive coefficients), and
- even when the input $p(x)$ is restricted to **monic** polynomials with all coefficients in $\mathbb{Z}_{>0}$ (in particular, settling `N-POLY-RED` of Margara 2022 as well).

### Proof

#### 1. Membership in $\mathsf{NP}$
Suppose $p(x) = q(x) r(x)$ with non-constant $q, r \in \mathbb{N}[x]$. First, $1 \le \deg q, \deg r \le \deg p - 1$. Second, because all coefficients of $q$ and $r$ are nonnegative (and positive leading coefficients ensure $q(1), r(1) \ge 1$), evaluating at $x = 1$ gives $q(1) r(1) = p(1)$, so every coefficient of $q$ and of $r$ lies in $[0, p(1)]$ (resp. $[1, p(1)]$). Thus the certificate $(q, r)$ has bit-length $O(\deg p \cdot \log(p(1) + 2))$, polynomial in the input size. A verifier checks $\deg q, \deg r \ge 1$, the required positivity/nonnegativity of every coefficient of $q$ and $r$, and the polynomial identity $q(x) r(x) = p(x)$ in polynomial time.

#### 2. Construction of the Reduction from `PARTITION`
Recall the $\mathsf{NP}$-complete problem `PARTITION`: given positive integers $w_1, \dots, w_k \in \mathbb{Z}_{>0}$ (encoded in binary), decide whether there exists a subset $S \subseteq [k] := \{1, \dots, k\}$ such that $\sum_{j \in S} w_j = \sum_{j \in [k] \setminus S} w_j$.

Set $W := \sum_{j=1}^k w_j$. If $k < 2$, $W$ is odd, or $\max_j w_j > W/2$, output the fixed polynomial $p_0(x) := x^2 + x + 1$, which is monic with strictly positive integer coefficients and irreducible in $\mathbb{Z}[x]$ (discriminant $-3 < 0$), hence a `no`-instance of `natural-reducibility` under both $\mathbb{N} = \mathbb{Z}_{\ge 0}$ and $\mathbb{N} = \mathbb{Z}_{>0}$.

Otherwise, $k \ge 2$, $T := W/2$ is a positive integer ($T \ge 1$), and $1 \le w_j \le T$ for all $j \in [k]$. Define:
$$T' := 4T + 1 \;\ge\; 5,$$
$$M := (2T' + 3)^2 (8 + 12T)^k, \qquad c := k M,$$
$$g(x) := x^4 + T' x^3 - x^2 + T' x + 1,$$
$$f_j(x) := x^6 - 4 w_j x^5 + 2c(x^4 + 3x^3 + x^2) - 8 w_j x + 2 \qquad (j = 1, \dots, k),$$
and output the monic polynomial
$$p(x) := g(x)^2 \prod_{j=1}^k f_j(x)$$
expanded in the standard monomial basis.

**Polynomial-time computability.** We have $\deg p = 6k + 8 = O(k)$. Note that $\log_2 c = \log_2 k + 2\log_2(2T'+3) + k\log_2(8+12T) = O(k \log(kT))$, while $\|g\|_1 = 2T' + 3$ and $\|f_j\|_1 = 10c + 12 w_j + 3 \le 10c + 12T + 3$. Hence $\|p\|_1 \le \|g\|_1^2 \prod_{j=1}^k \|f_j\|_1$ has bit-length $O(k^2 \log(kT))$, which is polynomial in the bit-length $\Omega(k + \log T)$ of the `PARTITION` instance. Expanding the product of $k + 2$ factors takes $O(k^2)$ multiplications of integers of bit-length $O(k^2 \log(kT))$, i.e., polynomial time.

#### 3. Irreducibility of $g$ and $f_1, \dots, f_k$ in $\mathbb{Z}[x]$

**Claim 1.** *$g(x)$ is irreducible in $\mathbb{Z}[x]$.*

*Proof.* Since $g$ is monic with constant term $1$, its only possible integer roots are $\pm 1$. We have $g(1) = 2T' + 1 \ge 11 \ne 0$ and $g(-1) = 1 - 2T' \le -9 \ne 0$, so $g$ has no linear factor in $\mathbb{Z}[x]$. Any factorization into two quadratics in $\mathbb{Z}[x]$ has the form $g(x) = (x^2 + ax + \varepsilon_1)(x^2 + bx + \varepsilon_2)$ with $a, b \in \mathbb{Z}$ and $\varepsilon_1, \varepsilon_2 \in \{+1, -1\}$. Expanding gives:
$$\mathrm{coef}(g, 3) = a + b = T', \qquad \mathrm{coef}(g, 2) = ab + \varepsilon_1 + \varepsilon_2 = -1, \qquad \mathrm{coef}(g, 1) = \varepsilon_2 a + \varepsilon_1 b = T'.$$
- If $\varepsilon_1 = \varepsilon_2 = 1$, then $ab = -3$, so $(a, b) \in \{(1, -3), (-3, 1), (-1, 3), (3, -1)\}$, giving $a + b = \pm 2 \ne T'$ (as $T' \ge 5$).
- If $\varepsilon_1 = \varepsilon_2 = -1$, then $ab = 1$, so $(a, b) \in \{(1, 1), (-1, -1)\}$, giving $a + b = \pm 2 \ne T'$.
- If $\varepsilon_1 = -\varepsilon_2$, subtracting the $x^3$- and $x^1$-equations yields $2a = 0$ (when $\varepsilon_1 = 1, \varepsilon_2 = -1$) or $2b = 0$ (when $\varepsilon_1 = -1, \varepsilon_2 = 1$), so $ab = 0$ and $\mathrm{coef}(g, 2) = 0 \ne -1$, contradiction.

Thus $g$ is irreducible in $\mathbb{Z}[x]$. $\square$

**Claim 2.** *For every $j \in [k]$, $f_j(x)$ is irreducible in $\mathbb{Z}[x]$.*

*Proof.* $f_j$ is monic (leading coefficient $1$, not divisible by $2$), every other coefficient ($-4w_j, 2c, 6c, 2c, -8w_j, 2$) is divisible by $2$, and the constant term $2$ is not divisible by $4$. By Eisenstein's criterion at the prime $2$ (and primitivity), $f_j$ is irreducible in $\mathbb{Z}[x]$. $\square$

#### 4. Positivity Helper Lemma

Let $h(x) := x^2 + 3x + 1$ and $r_j(x) := x^6 - 4w_j x^5 - 8w_j x + 2$, so that $f_j(x) = 2c x^2 h(x) + r_j(x)$.

**Claim 3.** *For every integer $T' \ge 2$:*
1. *$g(x) h(x) = x^6 + (T'+3)x^5 + 3T' x^4 + (2T'-3)x^3 + 3T' x^2 + (T'+3)x + 1$ has strictly positive integer coefficients ($\ge 1$) on all degrees $d \in [0, 6]$.*
2. *$g(x)^2 h(x) = x^{10} + (2T'+3)x^9 + ((T')^2+6T'-1)x^8 + (3(T')^2+2T'-6)x^7 + (3(T')^2+1)x^6 + (6(T')^2+9)x^5 + (3(T')^2+1)x^4 + (3(T')^2+2T'-6)x^3 + ((T')^2+6T'-1)x^2 + (2T'+3)x + 1$ has strictly positive integer coefficients ($\ge 1$) on all degrees $d \in [0, 10]$.*
3. *Consequently, for every $a \in \{1, 2\}$ and every $t \ge 1$, the polynomial $g(x)^a h(x)^t$ has strictly positive integer coefficients ($\ge 1$) on every degree $d \in [0, 4a + 2t]$.*
4. *For every $u \ge 0$, $\mathrm{coef}(g^a h^u, 0) = 1$, $\mathrm{coef}(g^a h^u, 1) = aT' + 3u$, $\mathrm{coef}(g^a h^u, 4a + 2u) = 1$, and $\mathrm{coef}(g^a h^u, 4a + 2u - 1) = aT' + 3u$.*

*Proof.* (1) and (2) are direct polynomial expansions; for $T' \ge 2$, $2T' - 3 \ge 1$, $(T')^2 + 6T' - 1 \ge 15$, and $3(T')^2 + 2T' - 6 \ge 10$, and all other coefficients are manifestly $\ge 1$. (3) follows by induction on $t \ge 1$ because multiplying a polynomial whose support is an interval $[0, D]$ (all coefficients $\ge 1$) by $h(x) = x^2 + 3x + 1$ yields a polynomial whose support is $[0, D + 2]$ with all coefficients $\ge 1$. (4) follows from palindromicity of $g$ and $h$ together with $g^a(x) = 1 + aT' x + O(x^2)$ and $h^u(x) = 1 + 3u x + O(x^2)$. $\square$

**Claim 4 (Uniform Coefficient Positivity).** *Let $a \in \{1, 2\}$ and let $S \subseteq [k]$ be a nonempty subset of size $t := |S| \ge 1$ satisfying $\sum_{j \in S} w_j = aT$. Then every coefficient of*
$$q(x) := g(x)^a \prod_{j \in S} f_j(x)$$
*is a strictly positive integer ($\ge 1$) for all degrees $d \in [0, 6t + 4a]$.*

*Proof.* Expand $f_j(x) = 2c x^2 h(x) + r_j(x)$ by powers of $2c$:
$$q(x) = \sum_{u=0}^t (2c)^u Q_u(x), \qquad Q_u(x) := g(x)^a x^{2u} h(x)^u \sum_{\substack{I \subseteq S \\ |I| = u}} \prod_{j \in S \setminus I} r_j(x).$$
First bound the $\ell_1$-norm of each $Q_u$. Since $\|g\|_1 = 2T' + 3$, $\|h\|_1 = 5$, and $\|r_j\|_1 = 1 + 4w_j + 8w_j + 2 = 3 + 12w_j \le 3 + 12T$, submultiplicativity and the binomial theorem give (for every $0 \le v \le t$):
$$\|Q_v\|_1 \le \|g\|_1^a \sum_{\substack{I \subseteq S \\ |I| = v}} \|h\|_1^v \prod_{j \in S \setminus I} \|r_j\|_1 \le (2T' + 3)^2 \binom{t}{v} 5^v (3 + 12T)^{t - v} \le (2T' + 3)^2 (8 + 12T)^t \le M.$$
Therefore, for every $u \in \{1, \dots, t\}$ and every degree $d$,
$$\left|\sum_{v=0}^{u-1} (2c)^v \mathrm{coef}(Q_v, d)\right| \le M \sum_{v=0}^{u-1} (2c)^v = M \frac{(2c)^u - 1}{2c - 1} < \frac{M}{2c - 1} (2c)^u < (2c)^u,$$
where the final inequality holds because $k \ge 2$ and $M \ge 1$ imply $2c - 1 = 2kM - 1 \ge 4M - 1 > M$. Thus, whenever an index $u \in \{1, \dots, t\}$ satisfies $\mathrm{coef}(Q_v, d) = 0$ for all $v > u$ and $\mathrm{coef}(Q_u, d) \ge 1$, it follows immediately that $\mathrm{coef}(q, d) > 0$, hence $\mathrm{coef}(q, d) \ge 1$.

Check every $d \in [0, 6t + 4a]$:
- **Endpoints $d \in \{0, 1, 6t + 4a - 1, 6t + 4a\}$:**
  - $\mathrm{coef}(q, 0) = 2^t \ge 2$ and $\mathrm{coef}(q, 6t + 4a) = 1$.
  - Since $\sum_{j \in S} w_j = aT$ and $T' = 4T + 1$:
    $$\mathrm{coef}(q, 6t + 4a - 1) = aT' - \sum_{j \in S} 4w_j = a(4T + 1) - 4aT = a \ge 1,$$
    $$\mathrm{coef}(q, 1) = 2^t (aT') - 2^{t-1} \sum_{j \in S} 8w_j = 2^t\bigl(a(4T + 1) - 4aT\bigr) = a \cdot 2^t \ge 2.$$
- **Middle regime $2t \le d \le 2t + 4a + 2t = 4t + 4a$:** Take $u = t$ (there are no $v > t$). Then $Q_t(x) = x^{2t} g(x)^a h(x)^t$, so Claim 3(3) gives $\mathrm{coef}(Q_t, d) = \mathrm{coef}(g^a h^t, d - 2t) \ge 1$.
- **Left regime $2 \le d \le 2t - 1$:** Let $u := \lfloor d/2 \rfloor \in \{1, \dots, t - 1\}$. For every $v > u$, we have $2v \ge 2u + 2 > d$, and $x^{2v} \mid Q_v(x)$, so $\mathrm{coef}(Q_v, d) = 0$.
  - If $d = 2u$: the lowest term of $g^a x^{2u} h^u$ is $x^{2u}$ and the lowest term of $\prod_{j \in S \setminus I} r_j$ is $2^{t-u}$, so $\mathrm{coef}(Q_u, 2u) = \binom{t}{u} 2^{t-u} \ge 2$.
  - If $d = 2u + 1$: using Claim 3(4) and $\prod_{j \in S \setminus I} r_j(x) = 2^{t-u} - 2^{t-u-1}\bigl(\sum_{j \in S \setminus I} 8w_j\bigr) x + O(x^2)$, we obtain
    $$\mathrm{coef}(Q_u, 2u + 1) = \sum_{\substack{I \subseteq S \\ |I| = u}} 2^{t-u}\left(aT' + 3u - 4 \sum_{j \in S \setminus I} w_j\right) = 2^{t-u}\left(\binom{t}{u}(4aT + a + 3u) - 4\binom{t-1}{u} aT\right).$$
    Since $u \le t - 1$, $\binom{t-1}{u} \le \binom{t}{u}$, so $\mathrm{coef}(Q_u, 2u + 1) \ge 2^{t-u}\binom{t}{u}(a + 3u) \ge 8 \ge 1$.
- **Right regime $4t + 4a + 1 \le d \le 6t + 4a - 2$:** Set $e := 6t + 4a - d \in [2, 2t - 1]$ and $u := \lfloor e/2 \rfloor \in \{1, \dots, t - 1\}$. For every $v > u$, $\deg Q_v = (4a + 4v) + 6(t - v) = 6t + 4a - 2v \le 6t + 4a - 2u - 2 < 6t + 4a - e = d$, so $\mathrm{coef}(Q_v, d) = 0$.
  - If $e = 2u$: the leading terms give $\mathrm{coef}(Q_u, 6t + 4a - 2u) = \binom{t}{u} \ge 1$.
  - If $e = 2u + 1$: by Claim 3(4) and $\prod_{j \in S \setminus I} r_j(x) = x^{6(t-u)} - 4\bigl(\sum_{j \in S \setminus I} w_j\bigr) x^{6(t-u)-1} + \dots$,
    $$\mathrm{coef}(Q_u, 6t + 4a - 2u - 1) = \binom{t}{u}(4aT + a + 3u) - 4\binom{t-1}{u} aT \ge \binom{t}{u}(a + 3u) \ge 4 \ge 1.$$

This covers every integer $d \in [0, 6t + 4a]$ and proves Claim 4. $\square$

Applying Claim 4 with $a = 2$ and $S = [k]$ (since $k \ge 2$ and $\sum_{j=1}^k w_j = 2T$) shows that the output polynomial $p(x)$ is **always** monic with all coefficients strictly positive integers ($\ge 1$), for both `yes`- and `no`-instances of `PARTITION`.

#### 5. Correctness of the Reduction

**($\Leftarrow$)** Suppose $S \subseteq [k]$ satisfies $\sum_{j \in S} w_j = T$, and put $\bar{S} := [k] \setminus S$. Then $\sum_{j \in \bar{S}} w_j = 2T - T = T$. Since $T \ge 1$ and every $w_j \ge 1$, both $S$ and $\bar{S}$ are nonempty. Define
$$q(x) := g(x) \prod_{j \in S} f_j(x), \qquad r(x) := g(x) \prod_{j \in \bar{S}} f_j(x).$$
Then $p(x) = q(x) r(x)$ with $\deg q = 6|S| + 4 \ge 10$ and $\deg r = 6|\bar{S}| + 4 \ge 10$. By Claim 4 (with $a = 1$), every coefficient of both $q$ and $r$ is a strictly positive integer ($\ge 1$). Hence $p(x)$ is a `yes`-instance of `natural-reducibility` under both $\mathbb{N} = \mathbb{Z}_{\ge 0}$ and $\mathbb{N} = \mathbb{Z}_{>0}$.

**($\Rightarrow$)** Suppose $p(x) = q(x) r(x)$ for non-constant $q, r \in \mathbb{N}[x]$ (even allowing zero coefficients, i.e., $q, r \in \mathbb{Z}_{\ge 0}[x]$). Because $\mathbb{Z}[x]$ is a unique factorization domain and $g, f_1, \dots, f_k$ are monic irreducible polynomials in $\mathbb{Z}[x]$ (Claims 1–2), there exist $\sigma \in \{+1, -1\}$, $a \in \{0, 1, 2\}$, and $S \subseteq [k]$ with $(a, S) \notin \{(0, \emptyset), (2, [k])\}$ such that
$$q(x) = \sigma \, g(x)^a \prod_{j \in S} f_j(x), \qquad r(x) = \sigma \, g(x)^{2-a} \prod_{j \in [k] \setminus S} f_j(x).$$
Since $q$ and $r$ have nonnegative coefficients and are nonzero, their leading coefficients equal $\sigma > 0$, forcing $\sigma = +1$.
- If $a = 0$, then $S \ne \emptyset$; putting $t = |S| \ge 1$, we have $\mathrm{coef}(q, 6t - 1) = -\sum_{j \in S} 4w_j < 0$, contradicting $q \in \mathbb{Z}_{\ge 0}[x]$.
- If $a = 2$, then $\bar{S} := [k] \setminus S \ne \emptyset$; putting $t' = |\bar{S}| \ge 1$, we have $\mathrm{coef}(r, 6t' - 1) = -\sum_{j \in \bar{S}} 4w_j < 0$, contradicting $r \in \mathbb{Z}_{\ge 0}[x]$.
- Therefore $a = 1$. If $S = \emptyset$, then $q(x) = g(x)$ has $\mathrm{coef}(q, 2) = -1 < 0$, contradiction. If $S = [k]$, then $r(x) = g(x)$ has $\mathrm{coef}(r, 2) = -1 < 0$, contradiction. Hence $\emptyset \subsetneq S \subsetneq [k]$. Writing $d_q = 6|S| + 4$ and $d_r = 6(k - |S|) + 4$, nonnegativity of the second-highest coefficients gives
  $$\mathrm{coef}(q, d_q - 1) = T' - 4 \sum_{j \in S} w_j = (4T + 1) - 4 \sum_{j \in S} w_j \ge 0 \implies \sum_{j \in S} w_j \le T,$$
  $$\mathrm{coef}(r, d_r - 1) = T' - 4 \sum_{j \notin S} w_j = (4T + 1) - 4 \sum_{j \notin S} w_j \ge 0 \implies \sum_{j \notin S} w_j \le T,$$
  where the implications use integrality of $\sum w_j$. Because $\sum_{j \in S} w_j + \sum_{j \notin S} w_j = 2T$, we conclude $\sum_{j \in S} w_j = \sum_{j \notin S} w_j = T$, so $\langle w_1, \dots, w_k \rangle$ is a `yes`-instance of `PARTITION`. $\square$

---

## Theorem 2 (`factor-with-specific-coefficients` is $\mathsf{NP}$-Complete for Every Fixed $m \ge 1$)

Fix any integer $m \ge 1$. Consider `factor-with-specific-coefficients` (parameter $m$): given a monic polynomial $p(x) \in \mathbb{Z}[x]$ and an integer $h \in \mathbb{Z}$, decide whether there exists a factor $q(x) \in \mathbb{Z}[x]$ of $p(x)$ such that $\mathrm{coef}(q, m) = h$.

Then `factor-with-specific-coefficients` is $\mathsf{NP}$-complete for **every** fixed integer $m \ge 1$ (and hence, combining with `arXiv:2210.07030` Corollary 3.9 for $m = 0$, for **every** fixed integer $m \ge 0$).

### Proof

#### 1. Membership in $\mathsf{NP}$
By Mignotte's factor coefficient bound, every factor $q(x) \in \mathbb{Z}[x]$ of $p(x)$ satisfies $\|q\|_\infty \le 2^{\deg q} \|p\|_2 \le 2^{\deg p} \sqrt{\deg p + 1}\,\|p\|_\infty$, so $q$ and its cofactor $r = p / q$ have bit-length polynomial in the input size of $(p, h)$. A verifier checks $q r = p$ and $\mathrm{coef}(q, m) = h$ in polynomial time.

#### 2. Reduction from `SUBSET-SUM`
Let $\langle s_1, \dots, s_n, t \rangle$ be an instance of `SUBSET-SUM` with positive integers $s_1, \dots, s_n \in \mathbb{Z}_{>0}$ and integer $t$ (encoded in binary). Put $S_{\mathrm{tot}} := \sum_{i=1}^n s_i$.
- If $t = 0$ or $t = S_{\mathrm{tot}}$, output the fixed `yes`-instance $\bigl((x^{m+1} + 3x^m + 1)^2,\, 0\bigr)$ (if $t = 0$, witnessed by proper factor $q = 1$) or $\bigl((x^{m+1} + 3x^m + 1)^2,\, 3\bigr)$ (if $t = S_{\mathrm{tot}}$, witnessed by proper factor $q = x^{m+1} + 3x^m + 1$).
- If $t < 0$ or $t > S_{\mathrm{tot}}$, output the fixed `no`-instance $(x^{m+1} + 3x^m + 1,\, 1)$ (whose divisors are $\pm 1$ and $\pm(x^{m+1} + 3x^m + 1)$, with $x^m$-coefficients $0, \pm 3 \ne 1$).

Otherwise, $1 \le t \le S_{\mathrm{tot}} - 1$. Set $a_i := 3 s_i \ge 3$ for $i = 1, \dots, n$, set $h := 3t \ge 3$, define
$$f_i(x) := x^{m+1} + a_i x^m + 1 \qquad (i = 1, \dots, n),$$
and output $\bigl(p(x), h\bigr)$ where $p(x) := \prod_{i=1}^n f_i(x)$.

**Polynomial-time computability.** Since $m$ is fixed, $\deg p = n(m+1) = O(n)$, and $\|p\|_1 \le \prod_{i=1}^n (a_i + 2)$, so every coefficient of $p$ has bit-length $O(n \log(\max_i s_i + 2))$, computable in polynomial time.

#### 3. Irreducibility of $f_i$ (Perron's Criterion via Rouché's Theorem)
Fix $i \in [n]$, so $a_i \ge 3$ and $m \ge 1$. On the unit circle $\{z \in \mathbb{C} : |z| = 1\}$,
$$|a_i z^m| = a_i \ge 3 > 2 = 1 + 1 \ge |z^{m+1} + 1|.$$
Therefore $f_i(z) = a_i z^m + (z^{m+1} + 1)$ has no zeros on $\{|z| = 1\}$, and by Rouché's theorem $f_i$ has exactly $m$ zeros (counted with multiplicity) inside the open unit disk $\{|z| < 1\}$, leaving exactly $(m+1) - m = 1$ zero in $\{|z| > 1\}$.

Suppose for contradiction that $f_i = u v$ in $\mathbb{Z}[x]$ with $\deg u, \deg v \ge 1$. Since $f_i$ is monic with $f_i(0) = 1$, both $u$ and $v$ have leading coefficient $\pm 1$ and constant term $\pm 1$. By Vieta's formulas, the product of the moduli of the complex roots of $u$ equals $|u(0)| = 1$, and likewise for $v$. Because $f_i$ has only one root outside $\{|z| < 1\}$, one of $u$ or $v$ has all of its ($\ge 1$) roots strictly inside $\{|z| < 1\}$, so the product of moduli of its roots is strictly less than $1$, a contradiction. Thus every $f_i$ is irreducible in $\mathbb{Z}[x]$.

#### 4. Correctness
Since $\mathbb{Z}[x]$ is a UFD and $f_1, \dots, f_n$ are monic irreducible polynomials, the factors of $p(x)$ in $\mathbb{Z}[x]$ are precisely the polynomials
$$q(x) = \sigma \prod_{i \in I} f_i(x) \qquad (\sigma \in \{+1, -1\},\; I \subseteq [n]).$$
For any $I \subseteq [n]$, expanding $\prod_{i \in I}(1 + a_i x^m + x^{m+1})$ produces terms of degree $0$ (choosing $1$ from all factors), degree $m$ (choosing $a_i x^m$ from a single $i \in I$ and $1$ from all others), degree $\ge m + 1$ (choosing $x^{m+1}$ from at least one factor), and degree $\ge 2m \ge m + 1$ (choosing degree-$\ge m$ terms from at least two factors, using $m \ge 1$). Therefore
$$\mathrm{coef}(q, m) = \sigma \sum_{i \in I} a_i = 3 \sigma \sum_{i \in I} s_i.$$
Since $h = 3t > 0$ and all $s_i > 0$, we have $\mathrm{coef}(q, m) = h$ if and only if $\sigma = +1$ and $\sum_{i \in I} s_i = t$. Moreover, $1 \le t \le S_{\mathrm{tot}} - 1$ ensures any such $I$ satisfies $\emptyset \subsetneq I \subsetneq [n]$, so $q$ is automatically a proper monic factor of $p$ (and in fact $q \in \mathbb{Z}_{\ge 0}[x]$). $\square$

---

## Remark: Scope Limitations (Honest Exclusions)

1. Both Theorem 1 and Theorem 2 establish $\mathsf{NP}$-completeness under the **standard dense binary-coefficient encoding** of univariate polynomials $p(x) \in \mathbb{Z}[x]$ (reducing from `PARTITION` and `SUBSET-SUM`, which are weakly $\mathsf{NP}$-complete). Our proof for Theorem 1 uses $c = k (2T'+3)^2 (8+12T)^k$, whose magnitude is exponential in $k$ (bit-length polynomial in $k$ and $\log T$).
2. Consequently, this proof does **not** establish *strong* $\mathsf{NP}$-completeness (coefficients bounded by $\mathrm{poly}(\deg p)$), and does **not** settle Margara's `MULTISET-RED` (where input size is $p(1)$, the cardinality of the multiset).
3. In Theorem 2, $m \ge 1$ is any fixed integer (and the reduction also remains polynomial-time if $m$ is given in unary as part of the input). Strong $\mathsf{NP}$-completeness of `factor-with-specific-coefficients` for $m \ge 1$ is not claimed.
