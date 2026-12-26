# Complete Proof: Non-Eventually-Increasing Solutions to Golomb's Recursion for All $k \ge 2$

We prove the assertion on p. 10 of Edward J. Barbeau, John Chew, and Stephen Tanny, *A Matrix Dynamics Approach to Golomb's Recursion*, *Electron. J. Combin.* **4** (1997), `#R16` (`doi:10.37236/1301`): for every integer $k \ge 2$, the matrix-dynamics generating-set construction produces a function $b : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ satisfying
$$b(b(n) + kn) = 2b(n) + kn \qquad \text{for all } n \ge 1, \tag{1}$$
with initial conditions $b(1) = 1$ and $b(2) = 2$, such that $b$ decreases infinitely often (hence is not eventually increasing, nor even eventually nondecreasing).

## 1. Properties of $\rho$, $f_k$, and $g_k$

Fix an integer $k \ge 2$, and let
$$\rho := \frac{2 - k + \sqrt{k^2 + 4}}{2}$$
be the positive root of $x^2 + (k - 2)x - k = 0$.

**Lemma 1.** For every integer $k \ge 2$:
1. $k < \sqrt{k^2 + 4} < k + 1$, so $\rho$ is irrational, $1 < \rho < \frac{3}{2}$, and $0 < 2 - \rho < 1$.
2. Defining $f_k(n) := \lfloor n\rho \rfloor$ for $n \ge 1$, we have $f_k(1) = 1$, $f_k(2) = 2$, $f_k(n) \ge n$ for all $n \ge 1$, and for every $n \ge 1$:
   $$f_k(n+1) - f_k(n) \in \{1, 2\}, \qquad f_k(n+2) - f_k(n) \le 3.$$
3. Defining $g_k(x) := kx + f_k(x)$ for $x \ge 1$, we have $g_k(x+1) - g_k(x) \ge k + 1 \ge 3$ for all $x \ge 1$. In particular, $g_k$ is strictly increasing and $g_k(x) > x$ for all $x \ge 1$.
4. For every $n \ge 1$, $f_k(g_k(n)) = 2f_k(n) + kn$.
5. For every integer $w \ge 2$, there exists $u \in \{w, w + 1\}$ such that $f_k(u) - f_k(u - 1) = 1$.

*Proof.*
(1) Since $k \ge 2$, we have $(k + 1)^2 - (k^2 + 4) = 2k - 3 \ge 1 > 0$, so $k^2 < k^2 + 4 < (k + 1)^2$. Thus $k^2 + 4$ is not a perfect square, so $\sqrt{k^2 + 4}$ and $\rho$ are irrational. Moreover, $k < \sqrt{k^2 + 4} < k + 1$ gives $2 < 2 - k + \sqrt{k^2 + 4} < 3$, i.e., $1 < \rho < \frac{3}{2}$ and hence $\frac{1}{2} < 2 - \rho < 1$.

(2) From $1 < \rho < \frac{3}{2}$ we obtain $1 < \rho < 2$ (so $f_k(1) = 1$) and $2 < 2\rho < 3$ (so $f_k(2) = 2$). Since $\rho > 1$, $n\rho > n$, so $f_k(n) \ge n$. For any $n \ge 1$, let $A = f_k(n)$, so $A < n\rho < A + 1$ (strict on both sides because $\rho$ is irrational). Adding $\rho \in (1, \frac{3}{2})$ yields $A + 1 < (n+1)\rho < A + \frac{5}{2} < A + 3$, so $f_k(n+1) \in \{A + 1, A + 2\}$. Adding $2\rho \in (2, 3)$ yields $A + 2 < (n+2)\rho < A + 4$, so $f_k(n+2) \le A + 3$.

(3) By (2) and $k \ge 2$, $g_k(x+1) - g_k(x) = k + (f_k(x+1) - f_k(x)) \ge k + 1 \ge 3$. Also $g_k(x) = kx + f_k(x) \ge (k+1)x > x$.

(4) Since $\rho^2 + (k - 2)\rho - k = 0$, we have $k - k\rho = \rho^2 - 2\rho = (\rho - 2)\rho$. Therefore, for any integers $u, v$, setting $u' = ku + v$ and $v' = ku + 2v$ gives
$$v' - \rho u' = (ku + 2v) - \rho(ku + v) = (k - k\rho)u + (2 - \rho)v = (2 - \rho)(v - \rho u). \tag{2}$$
Applying (2) to $u = n$, $v = f_k(n)$ (where $-1 < f_k(n) - \rho n < 0$ by irrationality of $\rho$) and using $0 < 2 - \rho < 1$, we get $-1 < (2f_k(n) + kn) - \rho g_k(n) < 0$. Since $2f_k(n) + kn \in \mathbb{Z}$, it follows that $f_k(g_k(n)) = \lfloor \rho g_k(n) \rfloor = 2f_k(n) + kn$.

(5) Set $d_1 := f_k(w) - f_k(w - 1)$ and $d_2 := f_k(w + 1) - f_k(w)$. By (2), $d_1, d_2 \in \{1, 2\}$ and $d_1 + d_2 = f_k(w + 1) - f_k(w - 1) \le 3$. Thus at least one of $d_1, d_2$ equals $1$: take $u = w$ if $d_1 = 1$, and $u = w + 1$ if $d_1 = 2$ (which forces $d_2 = 1$). $\square$

*(Remark: Part (4) is also the $\alpha = 0$ case of Proposition 2 on p. 4 of the paper; we note $f_k = B_{k,0}$ automatically satisfies both $f_k(1) = 1$ and $f_k(2) = 2$ for every $k \ge 2$.)*

## 2. Construction of the Infinite Seed Set

Let $I_k := \{g_k(x) : x \ge 1\}$. Since $0 < 2 - \rho < 1$, we have $(2 - \rho)^j \to 0$ as $j \to \infty$; fix an integer $J \ge 1$ such that
$$3(2 - \rho)^J < 1. \tag{3}$$

We define inductively a sequence of positive integers $x_m$ and seeds $(u_m, v_m)$ for $m = 1, 2, \dots$, together with their forward orbits $(u_{m, j}, v_{m, j})$ for $j = 0, 1, 2, \dots$:

- Start with $x_1 := 2$.
- Given $x_m \ge 2$, let $w_m := g_k(x_m) + 1$.
- Using Lemma 1(5), set
  $$u_m := \begin{cases} w_m & \text{if } f_k(w_m) - f_k(w_m - 1) = 1, \\ w_m + 1 & \text{otherwise (in which case } f_k(w_m + 1) - f_k(w_m) = 1\text{).} \end{cases}$$
- Set $v_m := f_k(u_m) - 2$.
- Define $(u_{m, 0}, v_{m, 0}) := (u_m, v_m)$ and, for every $j \ge 0$,
  $$u_{m, j+1} := k u_{m, j} + v_{m, j}, \qquad v_{m, j+1} := k u_{m, j} + 2 v_{m, j}.$$
- Finally, set $x_{m+1} := u_{m, J} + 1$.

Let $S_k := \{(u_m, v_m) : m \ge 1\}$ and $D_k(S_k) := \{(u_{m, j}, v_{m, j}) : m \ge 1,\ j \ge 0\}$.

**Lemma 2.** The sequences above satisfy:
1. For all $m \ge 1$, $x_m \ge 2$, $u_m \ge 7$, $v_m \ge 5$, and for all $j \ge 0$, $u_{m, j+1} > u_{m, j} \ge 7$ and $v_{m, j+1} > v_{m, j} \ge 5$.
2. The integers $u_{m, j}$ for $m \ge 1$ and $0 \le j \le J$ are strictly ordered as
   $$2 < u_1 - 1 < u_{1, 0} < u_{1, 1} < \dots < u_{1, J} < x_2 < u_2 - 1 < u_{2, 0} < \dots < u_{m, J} < x_{m+1} < u_{m+1} - 1 < u_{m+1, 0} < \dots$$
3. Setting $\delta_{m, j} := v_{m, j} - \rho u_{m, j}$, we have $\delta_{m, j} = (2 - \rho)^j \delta_{m, 0}$ and
   $$-3 \le -3(2 - \rho)^j < \delta_{m, j} < 0 \qquad \text{for all } m \ge 1,\ j \ge 0.$$
4. For all $m \ge 1$ and all $j \ge J$, we have $v_{m, j} = f_k(u_{m, j})$.
5. For all $m \ge 1$ and all $j \ge 0$, if $v_{m, j} \neq f_k(u_{m, j})$, then $0 \le j \le J - 1$ and $u_{m, j} \notin I_k$.

*Proof.*
(1) We verify by induction on $m$. For $m = 1$, $x_1 = 2 \ge 2$. Given $x_m \ge 2$, Lemma 1(2)–(3) gives $g_k(x_m) \ge g_k(2) = 2k + 2 \ge 6$, so $u_m \ge w_m = g_k(x_m) + 1 \ge 7$, and $v_m = f_k(u_m) - 2 \ge u_m - 2 \ge 5$. Since $k \ge 2$, $u_{m, j} > 0$, and $v_{m, j} > 0$, induction on $j$ yields $u_{m, j+1} = k u_{m, j} + v_{m, j} > u_{m, j} \ge 7$ and $v_{m, j+1} = k u_{m, j} + 2 v_{m, j} > v_{m, j} \ge 5$. Then $x_{m+1} = u_{m, J} + 1 > u_{m, 0} \ge 7 > 2$.

(2) By (1), $u_{m, 0} < u_{m, 1} < \dots < u_{m, J}$. By definition, $u_{m, J} < u_{m, J} + 1 = x_{m+1}$. By Lemma 1(3), $x_{m+1} < g_k(x_{m+1}) = w_{m+1} - 1 \le u_{m+1} - 1 < u_{m+1} = u_{m+1, 0}$. For $m = 1$, $u_1 - 1 \ge 6 > 2$.

(3) Since $f_k(u_m) = \lfloor \rho u_m \rfloor$ and $\rho u_m \notin \mathbb{Z}$ (by irrationality of $\rho$), we have $-1 < f_k(u_m) - \rho u_m < 0$, so $-3 < \delta_{m, 0} = f_k(u_m) - 2 - \rho u_m < -2$. Repeated application of (2) gives $\delta_{m, j} = (2 - \rho)^j \delta_{m, 0}$. Since $0 < 2 - \rho < 1$ and $j \ge 0$, multiplying $-3 < \delta_{m, 0} < 0$ by $(2 - \rho)^j \le 1$ yields $-3 \le -3(2 - \rho)^j < \delta_{m, j} < 0$, with strict left inequality $-3 < \delta_{m, j}$ in all cases (even at $j = 0$, since $-3 < \delta_{m, 0}$).

(4) For $j \ge J$, since $0 < 2 - \rho < 1$, (3) and the choice of $J$ yield
$$-1 < -3(2 - \rho)^J \le -3(2 - \rho)^j < \delta_{m, j} < 0,$$
i.e., $\rho u_{m, j} - 1 < v_{m, j} < \rho u_{m, j}$. As $v_{m, j} \in \mathbb{Z}$, this gives $v_{m, j} = \lfloor \rho u_{m, j} \rfloor = f_k(u_{m, j})$.

(5) Suppose $v_{m, j} \neq f_k(u_{m, j})$. By (4), we must have $0 \le j \le J - 1$.
- **Case $j = 0$:** Here $u_{m, 0} = u_m \in \{g_k(x_m) + 1, g_k(x_m) + 2\}$. By Lemma 1(3), $g_k(x_m + 1) \ge g_k(x_m) + 3$, so $g_k(x_m) < u_m < g_k(x_m + 1)$. Since $g_k$ is strictly increasing, $u_m \notin I_k$.
- **Case $1 \le j \le J - 1$:** Since $\delta_{m, j} < 0$, $v_{m, j} \in \mathbb{Z}$, $\rho u_{m, j} \notin \mathbb{Z}$, and $v_{m, j} \neq \lfloor \rho u_{m, j} \rfloor$, we must have $\delta_{m, j} < -1$. Since $\delta_{m, j} = (2 - \rho)\delta_{m, j-1}$ and $0 < 2 - \rho < 1$, it follows that $\delta_{m, j-1} < \delta_{m, j} < -1$, while (3) gives $\delta_{m, j-1} > -3$. Now $u_{m, j} = k u_{m, j-1} + v_{m, j-1} = (k + \rho) u_{m, j-1} + \delta_{m, j-1}$.
  - *Upper bound:* $v_{m, j-1} = \rho u_{m, j-1} + \delta_{m, j-1} < \rho u_{m, j-1} - 1 < \lfloor \rho u_{m, j-1} \rfloor = f_k(u_{m, j-1})$, so
    $$u_{m, j} = k u_{m, j-1} + v_{m, j-1} < k u_{m, j-1} + f_k(u_{m, j-1}) = g_k(u_{m, j-1}).$$
  - *Lower bound:* Since $k \ge 2$ and $\rho > 1$, we have $k + \rho > 3$, so $\delta_{m, j-1} > -3 > -(k + \rho)$. Therefore,
    $$u_{m, j} > (k + \rho) u_{m, j-1} - (k + \rho) = k(u_{m, j-1} - 1) + \rho(u_{m, j-1} - 1) > k(u_{m, j-1} - 1) + f_k(u_{m, j-1} - 1) = g_k(u_{m, j-1} - 1),$$
    where $u_{m, j-1} - 1 \ge 6 \ge 1$ by (1).

  Since $g_k$ is strictly increasing and $g_k(u_{m, j-1} - 1) < u_{m, j} < g_k(u_{m, j-1})$, we conclude $u_{m, j} \notin I_k$. $\square$

## 3. Main Theorem

**Theorem 1.** For every integer $k \ge 2$, define $b : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ by
$$b(n) := \begin{cases} r & \text{if } (n, r) \in D_k(S_k), \\ f_k(n) & \text{otherwise.} \end{cases}$$
Then $b$ is well-defined, takes values in $\mathbb{Z}_{\ge 1}$, satisfies $b(1) = 1$, $b(2) = 2$, satisfies (1) for all $n \ge 1$, and decreases infinitely often (with $b(u_m) = b(u_m - 1) - 1 < b(u_m - 1)$ for every $m \ge 1$).

*Proof.*
**Well-definedness and positivity.** Suppose $(u_{m, j}, v_{m, j})$ and $(u_{m', j'}, v_{m', j'})$ lie in $D_k(S_k)$ with $u_{m, j} = u_{m', j'}$ and $v_{m, j} \neq v_{m', j'}$. Then at least one of $v_{m, j}, v_{m', j'}$ differs from $f_k(u_{m, j})$; without loss of generality, $v_{m, j} \neq f_k(u_{m, j})$. By Lemma 2(5), $0 \le j \le J - 1$ and $u_{m, j} \notin I_k$.
- If $0 \le j' \le J$, then Lemma 2(2) implies $(m, j) = (m', j')$ (since $(m, j) \mapsto u_{m, j}$ is strictly increasing on $\mathbb{Z}_{\ge 1} \times \{0, \dots, J\}$), contradicting $v_{m, j} \neq v_{m', j'}$.
- If $j' \ge J + 1$, then $j' - 1 \ge J$, so Lemma 2(4) gives $v_{m', j' - 1} = f_k(u_{m', j' - 1})$, whence $u_{m', j'} = k u_{m', j' - 1} + f_k(u_{m', j' - 1}) = g_k(u_{m', j' - 1}) \in I_k$, contradicting $u_{m, j} \notin I_k$.

Thus $b$ is well-defined. By Lemma 1(2) and Lemma 2(1), every value of $b$ is a positive integer.

**Initial conditions.** By Lemma 2(1), every $u_{m, j} \ge 7 > 2$, so $b(1) = f_k(1) = 1$ and $b(2) = f_k(2) = 2$ by Lemma 1(2).

**Recurrence (1).** Let $n \ge 1$.
- If $(n, b(n)) \in D_k(S_k)$, write $(n, b(n)) = (u_{m, j}, v_{m, j})$. Then $(b(n) + kn, 2b(n) + kn) = (u_{m, j+1}, v_{m, j+1}) \in D_k(S_k)$. By well-definedness, $b(b(n) + kn) = v_{m, j+1} = 2b(n) + kn$.
- Otherwise, no pair in $D_k(S_k)$ has first coordinate $n$, so $b(n) = f_k(n)$ and $n' := b(n) + kn = g_k(n) \in I_k$. By Lemma 2(5), no pair $(n', r) \in D_k(S_k)$ can satisfy $r \neq f_k(n')$; therefore $b(n') = f_k(n')$ (whether or not $n'$ appears as a first coordinate in $D_k(S_k)$). By Lemma 1(4), $b(n') = f_k(g_k(n)) = 2f_k(n) + kn = 2b(n) + kn$.

**Infinitely many decreases.** Fix any $m \ge 1$. By Lemma 2(2), the integer $u_m - 1$ satisfies $u_m - 1 \neq u_{m', j}$ for every $m' \ge 1$ and every $0 \le j \le J$. For every $m' \ge 1$ and every $j \ge J + 1$, Lemma 2(4) gives $v_{m', j} = f_k(u_{m', j})$. Consequently, $b(u_m - 1) = f_k(u_m - 1)$. On the other hand, $(u_m, v_m) = (u_{m, 0}, v_{m, 0}) \in D_k(S_k)$, so $b(u_m) = v_m = f_k(u_m) - 2$. By choice of $u_m$, $f_k(u_m) - f_k(u_m - 1) = 1$, whence
$$b(u_m) = f_k(u_m) - 2 = f_k(u_m - 1) - 1 = b(u_m - 1) - 1 < b(u_m - 1).$$
Since $u_1 < u_2 < u_3 < \cdots$ by Lemma 2(2), $b$ decreases infinitely often and is therefore not eventually increasing. $\square$
