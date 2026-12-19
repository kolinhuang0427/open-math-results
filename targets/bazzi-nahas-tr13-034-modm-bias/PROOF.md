# Proof: $\pi$-Symmetric $(d, \pi)$-Wise Independent Distributions Are $(2^{-\Omega(\log m \log(1/p))}, M)$-Biased

**Target:** Louay Bazzi and Nagi Nahas, *"Small-bias is not enough to hit read-once CNF"*, `ECCC TR13-034` (2013), §8, p. 18 (*Theory of Computing Systems* **60**(2):324–345, 2017, `doi:10.1007/s00224-016-9680-6`).

---

## Setup and Notation

Let $m, c \ge 1$ be integers, $n = m c$, and let $\pi = (B_1, \dots, B_m)$ be a partition of $[n]$ into $m$ disjoint blocks (clauses) of size $c$. For $x \in \{0, 1\}^n$, let $x|_{B_i} \in \{0, 1\}^c$ denote its restriction to block $B_i$, let $I_i(x) := \mathbf{1}[x|_{B_i} = 0^c]$ be the indicator that clause $i$ is unsatisfied, let $W_\pi(x) := \sum_{i=1}^m (1 - I_i(x))$ be the number of satisfied clauses, and let $v(x) := m - W_\pi(x) = \sum_{i=1}^m I_i(x)$ be the number of unsatisfied clauses. Let $F_\pi(x) := \mathbf{1}[W_\pi(x) = m]$.

Following `TR13-034`:
- A probability distribution $\mu$ on $\{0, 1\}^n$ is **$\pi$-symmetric** if $\mu(x)$ depends only on $W_\pi(x)$. Equivalently, conditioned on $W_\pi(x) = w$ (i.e. $v(x) = m - w$), the subset $U_0(x) := \{i \in [m] : I_i(x) = 1\}$ is uniformly distributed over $\binom{[m]}{m - w}$, and conditioned on $U_0(x)$, the blocks $\{x|_{B_i} : i \notin U_0(x)\}$ are mutually independent and uniformly distributed over $\{0, 1\}^c \setminus \{0^c\}$.
- $\mu$ is **$(d, \pi)$-wise independent** if for every subset $S \subseteq [m]$ with $|S| \le d$, the joint marginal of $(x|_{B_i})_{i \in S}$ under $\mu$ coincides with that under the uniform distribution $U_n$ on $\{0, 1\}^n$.
- For an integer $M \ge 2$, let $\xi_M := e^{2\pi i / M}$ and define
  $$\mathrm{bias}_M(\mu) := \max_{a \in \mathbb{Z}_M^n \setminus \{0\}} \Bigl|\mathbb{E}_{x \sim \mu}\bigl[\xi_M^{\langle x, a \rangle}\bigr] - \mathbb{E}_{x \sim U_n}\bigl[\xi_M^{\langle x, a \rangle}\bigr]\Bigr|,$$
  where $\langle x, a \rangle = \sum_{r=1}^n x_r a_r \pmod M$ (with $x_r \in \{0, 1\}$ and $a_r \in \{0, 1, \dots, M - 1\}$).

---

## Theorem 1 (General $(\delta, M)$-Bias Bound)

Let $m, c, d \ge 1$ be integers, let $\mu$ be any $\pi$-symmetric, $(d, \pi)$-wise independent probability distribution on $\{0, 1\}^{mc}$, and let $t_0, m_0$ be integers satisfying $d + 1 \le t_0 \le m$ and $d + 1 \le m_0 \le \lfloor (t_0 - 1)/2 \rfloor$. Then for every integer $M \ge 2$ satisfying $M^2 \le (2^c - 1)/2$,
$$\mathrm{bias}_M(\mu) \le \max\!\left\{\, 12 e t_0 \left(\frac{9 e t_0}{2^c}\right)^d,\;\; \left(\frac{m}{(m_0 - d)\, 2^c}\right)^d + 2 e^{-t_0 / M^2} \,\right\}.$$

*(Moreover, the first bound holds for all $a$ with $1 \le |\{i : a^{(i)} \ne 0^c\}| \le t_0$ with **no** upper bound on $M$ at all.)*

### Proof

Fix any nonzero $a \in \mathbb{Z}_M^n \setminus \{0\}$, and write $a = (a^{(1)}, \dots, a^{(m)})$ with $a^{(i)} \in \mathbb{Z}_M^c$ corresponding to block $B_i$. Let $T := \{i \in [m] : a^{(i)} \ne 0^c\}$ be the set of active clauses and set $t := |T| \in \{1, \dots, m\}$. For each $i \in T$, define
$$u_i := \mathbb{E}_{y \sim \{0, 1\}^c}\bigl[\xi_M^{\langle y, a^{(i)} \rangle}\bigr], \qquad e_i := \mathbb{E}_{y \sim \{0, 1\}^c \setminus \{0^c\}}\bigl[\xi_M^{\langle y, a^{(i)} \rangle}\bigr] = \frac{2^c u_i - 1}{2^c - 1}.$$
Because $|\xi_M^z| = 1$ for every $z$, the triangle inequality gives $|u_i| \le 1$, $|e_i| \le 1$, and $|1 - e_i| \le 2$.

Also, for both $\nu = \mu$ (by $\pi$-symmetry) and $\nu = U_n$ (by product structure), conditioned on $U_0(x)$ the blocks $\{x|_{B_i} : i \in T \setminus U_0(x)\}$ are mutually independent and uniform on $\{0, 1\}^c \setminus \{0^c\}$, while $x|_{B_i} = 0^c$ (giving $\xi_M^{\langle x|_{B_i}, a^{(i)} \rangle} = 1$) for $i \in T \cap U_0(x)$. Hence, by the tower property,
$$\mathbb{E}_{x \sim \nu}\bigl[\xi_M^{\langle x, a \rangle}\bigr] = \mathbb{E}_{x \sim \nu}\!\left[\prod_{i \in T} \bigl(e_i + (1 - e_i) I_i(x)\bigr)\right] \qquad (\nu \in \{\mu, U_n\}). \tag{1}$$

We consider three cases according to $t$.

#### Case 1: $1 \le t \le d$

Since $\mu$ is $(d, \pi)$-wise independent and $\xi_M^{\langle x, a \rangle}$ depends only on the $t \le d$ blocks $(x|_{B_i})_{i \in T}$, we have $\mathbb{E}_{x \sim \mu}[\xi_M^{\langle x, a \rangle}] = \mathbb{E}_{x \sim U_n}[\xi_M^{\langle x, a \rangle}]$, so the difference is $0$.

#### Case 2: $d + 1 \le t \le t_0$ (valid for all $M \ge 2$)

Expand the product in (1) and define its degree-$d$ truncation in the indicators $I_i$:
$$P_d(x) := \sum_{\substack{S \subseteq T \\ |S| \le d}} \left(\prod_{i \in T \setminus S} e_i\right)\!\left(\prod_{i \in S} (1 - e_i)\right) \prod_{i \in S} I_i(x).$$
By $(d, \pi)$-wise independence, $\mathbb{E}_{x \sim \mu}[\prod_{i \in S} I_i(x)] = \mathbb{E}_{x \sim U_n}[\prod_{i \in S} I_i(x)]$ for every $|S| \le d$, so by linearity $\mathbb{E}_\mu[P_d] = \mathbb{E}_{U_n}[P_d]$.

Set $R(x) := \prod_{i \in T}(e_i + (1 - e_i) I_i(x)) - P_d(x)$ and let $q(x) := \sum_{i \in T} I_i(x) = |T \cap U_0(x)|$.
- If $q(x) \le d$, then every $S \subseteq T$ with $\prod_{i \in S} I_i(x) = 1$ satisfies $S \subseteq T \cap U_0(x)$ and thus $|S| \le q(x) \le d$, so $P_d(x) = \prod_{i \in T}(e_i + (1 - e_i) I_i(x))$ and $R(x) = 0$.
- If $q(x) \ge d + 1$, then using $|e_i| \le 1$, $|1 - e_i| \le 2$, and the fact that $\prod_{i \in S} I_i(x) = 1$ only for subsets $S \subseteq T \cap U_0(x)$,
  $$|R(x)| \le 1 + |P_d(x)| \le 1 + \sum_{j=0}^{d} \binom{q(x)}{j} 2^j.$$
  We claim that for every integer $q \ge d + 1$ (with $d \ge 1$),
  $$1 + \sum_{j=0}^{d} \binom{q}{j} 2^j \le 6 \cdot 9^d \binom{q}{d+1}. \tag{2}$$
  Indeed:
  - If $d + 1 \le q \le 2d + 1$, then $\binom{q}{d+1} \ge 1$ and $1 + \sum_{j=0}^d \binom{q}{j} 2^j \le 1 + \sum_{j=0}^q \binom{q}{j} 2^j = 1 + 3^q \le 2 \cdot 3^{2d+1} = 6 \cdot 9^d \le 6 \cdot 9^d \binom{q}{d+1}$.
  - If $q \ge 2d + 2$, then for every $0 \le j \le d$, $\binom{q}{j+1} / \binom{q}{j} = (q - j)/(j + 1) \ge (d + 2)/(d + 1) > 1$, so $\binom{q}{j} \le \binom{q}{d+1}$ and hence $1 + \sum_{j=0}^d \binom{q}{j} 2^j \le \binom{q}{d+1}(1 + \sum_{j=0}^d 2^j) = 2^{d+1} \binom{q}{d+1} \le 6 \cdot 9^d \binom{q}{d+1}$.

Thus, for every $x \in \{0, 1\}^n$ (whether $q(x) \le d$ or $q(x) \ge d + 1$),
$$|R(x)| \le 6 \cdot 9^d \binom{q(x)}{d+1} = 6 \cdot 9^d \sum_{\substack{S \subseteq T \\ |S| = d + 1}} \prod_{i \in S} I_i(x).$$
For any $S \subseteq T$ of size $d + 1$, choose any subset $S' \subsetneq S$ of size $d$. Since $I_i(x) \in \{0, 1\}$, we have $\prod_{i \in S} I_i(x) \le \prod_{i \in S'} I_i(x)$, so by $(d, \pi)$-wise independence $\mathbb{E}_\nu[\prod_{i \in S} I_i(x)] \le \mathbb{E}_\nu[\prod_{i \in S'} I_i(x)] = 2^{-cd}$ for both $\nu = \mu$ and $\nu = U_n$. Summing over $\binom{t}{d+1}$ subsets yields
$$\bigl|\mathbb{E}_\mu[\xi_M^{\langle x, a \rangle}] - \mathbb{E}_{U_n}[\xi_M^{\langle x, a \rangle}]\bigr| \le \mathbb{E}_\mu[|R|] + \mathbb{E}_{U_n}[|R|] \le 12 \cdot 9^d \binom{t}{d+1} 2^{-cd}.$$
Using $\binom{t}{d+1} \le \frac{t^{d+1}}{(d+1)!} \le (e t)^{d+1}$ (since $e^k \ge k^k / k!$ gives $1/k! \le (e/k)^k \le e^k$ for all $k \ge 1$) and $t \le t_0$:
$$12 \cdot 9^d \binom{t}{d+1} 2^{-cd} \le 12 e t_0 \left(\frac{9 e t_0}{2^c}\right)^d.$$

#### Case 3: $t > t_0$ (with $M^2 \le (2^c - 1)/2$)

For each $i \in T$, since $a^{(i)} \ne 0^c$, pick a coordinate $j_0 \in [c]$ with $a_{i, j_0} \in \{1, \dots, M - 1\}$. By independence across coordinates under $U_n$,
$$|u_i| = \prod_{j=1}^{c} \left|\frac{1 + \xi_M^{a_{i,j}}}{2}\right| \le \left|\frac{1 + \xi_M^{a_{i, j_0}}}{2}\right| = \left|\cos\!\left(\frac{\pi a_{i, j_0}}{M}\right)\right| \le \cos\!\left(\frac{\pi}{M}\right),$$
where the last inequality uses $|\cos(\pi b / M)| = \cos(\pi \min(b, M - b) / M) \le \cos(\pi / M)$ for $b \in \{1, \dots, M - 1\}$.

For every $\theta \in [0, \pi/2]$, Taylor's theorem with alternating remainder gives $\cos \theta \le 1 - \frac{\theta^2}{2} + \frac{\theta^4}{24} = 1 - \theta^2\bigl(\frac{1}{2} - \frac{\theta^2}{24}\bigr)$. Since $\pi^2 < 10$, we have $\frac{\theta^2}{24} \le \frac{\pi^2}{96} < \frac{10}{96} < \frac{1}{8}$, so $\cos \theta \le 1 - \frac{3}{8}\theta^2$. Setting $\theta = \pi/M \in (0, \pi/2]$ (as $M \ge 2$) and using $\pi^2 > 9$ gives
$$\cos\!\left(\frac{\pi}{M}\right) \le 1 - \frac{3\pi^2}{8 M^2} < 1 - \frac{3}{M^2}. \tag{3}$$

Using $M^2 \le (2^c - 1)/2$ (so $\frac{2}{2^c - 1} \le \frac{1}{M^2}$) and $|u_i| \le 1$, we obtain for every $i \in T$:
$$|e_i| = \left|\frac{2^c u_i - 1}{2^c - 1}\right| \le \frac{2^c |u_i| + 1}{2^c - 1} = |u_i| + \frac{|u_i| + 1}{2^c - 1} \le |u_i| + \frac{2}{2^c - 1} \le 1 - \frac{3}{M^2} + \frac{1}{M^2} = 1 - \frac{2}{M^2}. \tag{4}$$
(Note $1 - 2/M^2 \ge 1/2 > 0$ for all $M \ge 2$.)

- **Uniform term:** From (3) and $1 - z \le e^{-z}$,
  $$\bigl|\mathbb{E}_{U_n}[\xi_M^{\langle x, a \rangle}]\bigr| = \prod_{i \in T} |u_i| \le \left(1 - \frac{3}{M^2}\right)^t \le e^{-3t/M^2} \le e^{-t_0/M^2}.$$
- **Tail under $\mu$ ($v(x) > m_0$):** Whenever $v(x) > m_0$, we have $\binom{v(x)}{d} \ge \binom{m_0}{d} > 0$ (since $m_0 \ge d + 1$). By Markov's inequality and $(d, \pi)$-wise independence,
  $$\Pr_{x \sim \mu}[v(x) > m_0] \le \frac{\mathbb{E}_{x \sim \mu}[\binom{v(x)}{d}]}{\binom{m_0}{d}} = \frac{\sum_{|S|=d} \mathbb{E}_\mu[\prod_{i \in S} I_i(x)]}{\binom{m_0}{d}} = \frac{\binom{m}{d} 2^{-cd}}{\binom{m_0}{d}} = 2^{-cd} \prod_{\ell=0}^{d-1} \frac{m - \ell}{m_0 - \ell} \le \left(\frac{m}{(m_0 - d)\, 2^c}\right)^d.$$
  On the event $v(x) > m_0$, $|\xi_M^{\langle x, a \rangle}| = 1$.
- **Bulk under $\mu$ ($v(x) \le m_0$):** For any fixed $x$ with $v(x) \le m_0$, we have $q(x) = |T \cap U_0(x)| \le v(x) \le m_0 \le (t_0 - 1)/2 < t/2$, so $t - q(x) > t/2 > t_0/2$. By (1) and (4),
  $$\left|\prod_{i \in T}\bigl(e_i + (1 - e_i) I_i(x)\bigr)\right| = \prod_{i \in T \setminus U_0(x)} |e_i| \le \left(1 - \frac{2}{M^2}\right)^{t - q(x)} \le \left(1 - \frac{2}{M^2}\right)^{t_0 / 2} \le e^{-t_0 / M^2}.$$

Combining the three pieces via the triangle inequality gives
$$\bigl|\mathbb{E}_\mu[\xi_M^{\langle x, a \rangle}] - \mathbb{E}_{U_n}[\xi_M^{\langle x, a \rangle}]\bigr| \le \Pr_\mu[v(x) > m_0] + e^{-t_0/M^2} + e^{-t_0/M^2} \le \left(\frac{m}{(m_0 - d)\, 2^c}\right)^d + 2 e^{-t_0/M^2}.$$
Taking the maximum over Cases 1–3 completes the proof. $\square$

---

## Corollary 2 (Resolution of `TR13-034` §8)

Let $0 < \beta < 1/2$ be an absolute constant (e.g., $\beta = 0.43$ as in `TR13-034` Corollary 7.1, corresponding to $2^{-m^{0.3006}} \le p \le p_0$), and assume $200 \le m / 2^c \le 2^{\beta c}$ and $2^{c+1} \mid m$. Set $d := \lfloor \frac{m}{4 \cdot 2^c} \rfloor \ge 50$. By `TR13-034` Lemma 6.3, there exists a $\pi$-symmetric, $(d, \pi)$-wise independent distribution $\mu$ on $\{0, 1\}^{mc}$ such that $\mu(F_\pi = 1) = 0$.

1. **Full `TR13-034` Theorem 1.4 / Corollary 7.1 range ($0 < \beta \le 0.43$):** Set $t_0 := \lfloor 2^{9c/10} \rfloor$ and $m_0 := \lfloor (t_0 - 1)/2 \rfloor$, and assume $c \ge 120$.
   - Check hypotheses: $t_0 \le 2^c < 200 \cdot 2^c \le m$; $d = \lfloor m/(4 \cdot 2^c) \rfloor \le \frac{1}{4} 2^{0.43 c}$ while $m_0 \ge \frac{1}{2} 2^{0.9 c} - 2 \ge \frac{1}{4} 2^{0.9 c} + d + 1$, so $d + 1 \le m_0 \le \lfloor (t_0 - 1)/2 \rfloor$ and $m_0 - d \ge \frac{1}{8} 2^{0.9 c}$.
   - **Case 2:** $9 e t_0 / 2^c \le 9 e \cdot 2^{-c/10} \le 2^{-c/20}$ (since $2^{c/20} \ge 2^6 = 64 > 25 > 9e$), and since $d \ge 50$ gives $cd/40 \ge 1.25 c > 0.9 c + \log_2(12 e)$, we have $12 e t_0 \cdot 2^{-cd/20} \le 2^{-cd/40}$.
   - **Case 3 tail:** Using $m/2^c \le 2^{0.43 c}$ and $m_0 - d \ge \frac{1}{8} 2^{0.9 c}$,
     $$\frac{m}{(m_0 - d)\, 2^c} \le 8 \cdot 2^{-0.47 c} \le 2^{-0.4 c} \quad (\text{since } 2^{0.07 c} \ge 2^{8.4} > 8),$$
     so the tail is at most $2^{-0.4 c d} \le \frac{1}{2}\, 2^{-cd/40}$ (since $0.375\, cd \ge 1$).
   - **Case 3 exponential:** For every integer $2 \le M \le 2^{0.20 c}$, we have $M^2 \le 2^{0.40 c} \le (2^c - 1)/2$ (for all $c \ge 3$), $t_0 \ge \frac{1}{2} 2^{0.9 c}$, and
     $$\frac{t_0}{M^2} \ge \frac{1}{2} 2^{0.50 c} = \frac{1}{2} 2^{0.07 c} \cdot 2^{0.43 c} \ge c \cdot 2^{0.43 c} \ge 4 c d \quad (\text{since } 2^{0.07 c} \ge 2c \text{ for all } c \ge 120).$$
     (Indeed, at $c = 120$, $2^{8.4} > 337 > 240 = 2c$, and for $c \ge 120$, $\frac{d}{dc}(2^{0.07 c} - 2c) = 0.07 (\ln 2) 2^{0.07 c} - 2 > 0.048 \cdot 337 - 2 > 14 > 0$.)
     Hence $2 e^{-t_0/M^2} \le 2 e^{-4cd} < 2 \cdot 2^{-4cd} \le \frac{1}{2}\, 2^{-cd/40}$ (since $e > 2$ and $4cd - 2 \ge cd/40$).
   - Therefore the Case 3 sum is at most $\frac{1}{2}\, 2^{-cd/40} + \frac{1}{2}\, 2^{-cd/40} = 2^{-cd/40}$.

   Combining Cases 1–3 gives $\mathrm{bias}_M(\mu) \le 2^{-cd/40} = 2^{-\Omega(c \cdot m / 2^c)} = 2^{-\Omega(\log m \log(1/p))}$ for every integer $2 \le M \le 2^{0.20 c}$ (note $c \ge \frac{1}{1+\beta} \log_2 m = \Omega(\log m)$, $m/2^c = \Theta(\log(1/p))$, and $2^{0.20 c} \ge m^{0.20/1.43} > m^{0.13}$).

2. **Specialized $p = n^{-\Theta(1)}$ regime (exact `TR13-034` §8 setting):** Suppose $m / 2^c = K c$ for a constant $K > 0$ (so $m = K c 2^c$, $n = m c = K c^2 2^c$, $p = (1 - 2^{-c})^m = e^{-\Theta(c)} = n^{-\Theta(1)}$, and $d = \lfloor K c / 4 \rfloor = \Theta(\log n)$). Set $t_0 := \lfloor 2^{9c/10} \rfloor$ and $m_0 := \lfloor (t_0 - 1)/2 \rfloor$. Then for all sufficiently large $c$ (depending on $K$) and **every** integer $2 \le M \le 2^{0.44 c}$ (note $2^{0.44 c} = n^{0.44 - o(1)}$, and $M^2 \le 2^{0.88 c} \le (2^c - 1)/2$ for all $c \ge 17$):
   - Case 2: $12 e t_0 (9 e t_0 / 2^c)^d \le 2^{-cd/40} = 2^{-\Omega(\log^2 n)}$ (for all $c$ with $d \ge 50$ and $c \ge 94$).
   - Case 3 tail: $\bigl(\frac{K c}{m_0 - d}\bigr)^d \le 2^{-0.8 c d} \le \frac{1}{2}\, 2^{-cd/40}$ (since $m_0 - d \ge \frac{1}{4} 2^{0.9 c} \ge 4 K c \cdot 2^{0.8 c}$ for large $c$).
   - Case 3 exponential: $t_0 / M^2 \ge \frac{1}{2} 2^{(0.9 - 0.88) c} = \frac{1}{2} 2^{0.02 c} \ge c d = \Theta(c^2)$ (for all sufficiently large $c$), so $2 e^{-t_0/M^2} \le 2 e^{-cd} < 2 \cdot 2^{-cd} \le \frac{1}{2}\, 2^{-cd/40}$.
   - Therefore the Case 3 sum is at most $2^{-cd/40} = 2^{-\Omega(\log^2 n)}$.

   Hence $\mu$ is $\bigl(2^{-\Omega(\log^2 n)}, M\bigr)$-biased — and in particular $\bigl(n^{-\omega(1)}, M\bigr)$-biased — for every integer $2 \le M \le 2^{0.44 c} = n^{0.44 - o(1)}$ (including all $M = O(1)$ and all polynomial $M \le n^{0.44 - o(1)}$). Because $\mu(F_\pi = 1) = 0$, $(\delta, M)$-bias with $\delta = 2^{-\Omega(\log^2 n)}$ (hence also $\delta = 1/\mathrm{poly}(n)$) does **not** suffice to construct hitting sets for read-once CNFs. $\square$
