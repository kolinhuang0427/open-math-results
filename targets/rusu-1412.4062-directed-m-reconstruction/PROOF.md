# Exact Solution of `Directed M-Reconstruction` (`arXiv:1412.4062v1`, §4 Theorem (b))

**Theorem.** For every integer $n \ge 1$, the minimum integer $k \in [1, n+1]$ such that every directed $M_k$-profile on $\{0, 1, \dots, n+1\}$ (among permutations $P$ with $P[0] = 0$ and $P[n+1] = n+1$) is realized by at most one permutation is
$$k(n) = \max\!\left\{1,\; \left\lceil \frac{n - 3}{2} \right\rceil\right\}.$$

*(Explicitly: $k(n) = 1$ for $1 \le n \le 5$, $k(2m) = m - 1$ for $m \ge 3$, and $k(2m+1) = m - 1$ for $m \ge 3$.)*

For two elements $x, y \in \{0, \dots, n+1\}$ and a permutation $P$ of $\{0, \dots, n+1\}$ with $P[0] = 0, P[n+1] = n+1$, we write $x <_P y$ if $x$ appears to the left of $y$ in $P$. For $x \neq y$, write $[x, y]_P$ for the set of elements lying in the closed interval of $P$ delimited by $x$ and $y$ (inclusive of both endpoints), and set $m_P(x, y) := \min [x, y]_P$ and $M_P(x, y) := \max [x, y]_P$. Thus two permutations $P, Q$ have the same directed $M_k$-profile if and only if for every pair $x < y$ in $\{0, \dots, n+1\}$ with $y - x \le k$:
1. $(x <_P y) \iff (x <_Q y)$, and
2. $m_P(x, y) = m_Q(x, y)$ and $M_P(x, y) = M_Q(x, y)$.

---

## Part 1: Lower Bound $k(n) \ge \max\{1, \lceil (n - 3)/2 \rceil\}$

Since $k \ge 1$ by definition, $k(n) \ge 1$ holds for all $n \ge 1$, giving the lower bound for $1 \le n \le 5$.

Now let $n \ge 6$ and set $k := \lceil (n - 3)/2 \rceil - 1 = \lfloor (n - 4)/2 \rfloor \ge 1$. (Check parity: if $n = 2m$, both equal $m - 2$; if $n = 2m+1$, both equal $m - 2$.) Define $u := k + 2$ and $v := 2k + 3$. Since $2k \le n - 4$, we have
$$1 < u < v \le n - 1 < n.$$
Let $R$ be any fixed ordering of $\{2, \dots, n - 1\} \setminus \{u, v\}$, and define two distinct permutations of $\{0, \dots, n+1\}$:
$$P := (0,\; u,\; v,\; 1,\; n,\; R,\; n + 1), \qquad Q := (0,\; v,\; u,\; 1,\; n,\; R,\; n + 1).$$
Both satisfy $P[0] = Q[0] = 0$ and $P[n+1] = Q[n+1] = n+1$. Consider any pair $x < y$ in $\{0, \dots, n+1\}$ with $y - x \le k$:
- Since $v - u = k + 1 > k$, $u - 0 = k + 2 > k$, $v - 0 = 2k + 3 > k$, $u - 1 = k + 1 > k$, and $v - 1 = 2k + 2 > k$, the pair $\{x, y\}$ is none of $\{u, v\}$, $\{0, u\}$, $\{0, v\}$, $\{1, u\}$, $\{1, v\}$.
- If $\{x, y\} \cap \{u, v\} = \emptyset$: since $u$ and $v$ occupy the adjacent positions $1$ and $2$ in both $P$ and $Q$, every interval $[x, y]_P$ and $[x, y]_Q$ either contains both $u$ and $v$ or contains neither, and $x, y$ appear in the same relative order. Hence $m_P(x, y) = m_Q(x, y)$ and $M_P(x, y) = M_Q(x, y)$.
- If $\{x, y\} \cap \{u, v\}$ has size $1$: by the first bullet, the other element $w$ of $\{x, y\}$ satisfies $w \in \{n, n+1\} \cup R$, so $w$ lies strictly to the right of $1$, and either equals $n$ or lies strictly to the right of $n$, in both $P$ and $Q$. Thus the relative order of $x$ and $y$ agrees in $P$ and $Q$, and the interval $[x, y]$ contains $1$ and omits $0$ in both $P$ and $Q$, so $m_P(x, y) = 1 = m_Q(x, y)$. For the maximum: if $w = n+1$, then $M_P(x, y) = n+1 = M_Q(x, y)$; otherwise $w \le n$, and since $1 < u < v < n$ and $n$ belongs to $[x, y]$ in both $P$ and $Q$ (either as the endpoint $w = n$ or strictly between $\{u, v\}$ and $w$), we have $M_P(x, y) = n = M_Q(x, y)$.

Therefore $P$ and $Q$ have identical directed $M_k$-profiles, proving $k(n) \ge k + 1 = \lceil (n - 3)/2 \rceil$. (This gives a self-contained witness matching Rusu's lower bound in Theorem (b) of `arXiv:1412.4062v1`.)

---

## Part 2: Upper Bound $k(n) \le \max\{1, \lceil (n - 3)/2 \rceil\}$

Fix $n \ge 1$ and set $k := \max\{1, \lceil (n - 3)/2 \rceil\}$. Notice that $2k \ge n - 3$, i.e., $n \le 2k + 3$.

Suppose for contradiction that there exist two distinct permutations $P \neq Q$ of $\{0, \dots, n+1\}$ with $P[0] = Q[0] = 0$, $P[n+1] = Q[n+1] = n+1$, and identical directed $M_k$-profiles.

Call a pair $(x, y)$ of elements in $\{0, \dots, n+1\}$ with $x < y$ a *reversal* if $(x <_P y) \neq (x <_Q y)$. Since $P \neq Q$, at least one reversal exists. Every reversal $(x, y)$ satisfies $y - x \ge k + 1$ (by property (1) of identical directed $M_k$-profiles).

### Step 1: No reversal involves $0, 1, n$, or $n + 1$

Since $0$ is at position $0$ and $n + 1$ is at position $n + 1$ in both $P$ and $Q$, neither $0$ nor $n + 1$ participates in any reversal.

For $n \ge 2$, we check that $1$ participates in no reversal (following Rusu's `Claim 1`, using only $1$-constraints, which belong to $M_k$ since $k \ge 1$):
- For $t = n$: since $0$ is first, $n + 1$ is last, and $1$ is the minimum of $\{1, \dots, n+1\}$, we have $m_P(n, n+1) = 1 \iff 1 \in [n, n+1]_P \iff n <_P 1$. Thus $n <_P 1 \iff m_P(n, n+1) = 1 \iff m_Q(n, n+1) = 1 \iff n <_Q 1$.
- For $t = n - 1, n - 2, \dots, 2$ inductively: knowing that $1$ lies on the same side of $t + 1$ in $P$ and $Q$, since $0$ is first (hence $0 \notin [t, t+1]$ in either permutation, as $t \ge 2$), we have $m_P(t, t+1) = 1 \iff 1$ lies strictly between $t$ and $t+1$ in $P \iff t$ and $t+1$ lie on opposite sides of $1$ in $P$. Since $m_P(t, t+1) = m_Q(t, t+1)$, $1$ lies on the same side of $t$ in $P$ and $Q$.

Symmetrically, for $n$ (using $M_P(t, t+1) = M_Q(t, t+1)$ for $t = 0, 1, \dots, n - 2$):
- For $t = 0$: since $n + 1$ is last and $n$ is the maximum of $\{0, \dots, n\}$, $M_P(0, 1) = n \iff n <_P 1$, so $n <_P 1 \iff n <_Q 1$.
- For $t = 1, 2, \dots, n - 2$ inductively: since $n + 1$ is last ($n + 1 \notin [t, t+1]$ as $t + 1 \le n - 1$), $M_P(t, t+1) = n \iff t$ and $t+1$ lie on opposite sides of $n$ in $P$. Thus $n$ lies on the same side of $t$ in $P$ and $Q$.

Consequently, every reversal $(x, y)$ satisfies
$$2 \le x < y \le n - 1 \qquad \text{and} \qquad y - x \ge k + 1.$$

For $1 \le n \le 4$, we have $y - x \le (n - 1) - 2 = n - 3 \le 1 < 2 \le k + 1$, an immediate contradiction. Thus assume $n \ge 5$ (so $n \le 2k + 3$ and $k \ge 1$).

### Step 2: Choose an extremal reversal $(a, b)$

Among all reversals, choose $(a, b)$ to **minimize $a$**, and subject to that, to **maximize $b$**. By swapping the labels of $P$ and $Q$ if necessary, assume $a <_P b$ and $b <_Q a$. Note that:
- $2 \le a \le b - (k + 1) \le (n - 1) - (k + 1) = n - k - 2 \le k + 1$;
- $k + 3 \le a + (k + 1) \le b \le n - 1 \le 2k + 2$.

In particular:
- Every $u \in [1, a - 1]$ satisfies $a - u \le (k + 1) - 1 = k$.
- Every $z \in [b + 1, n]$ satisfies $z - b \le n - (k + 3) \le (2k + 3) - (k + 3) = k$.

### Step 3: Ordering of $[0, a - 1]$ and $[b + 1, n + 1]$ relative to $\{a, b\}$

1. **No $u \in [0, a - 1]$ lies strictly between $a$ and $b$ in $P$ or $Q$:**
   Suppose $a <_P u <_P b$. If $u <_Q b$, then $u <_Q b <_Q a$ implies $(u, a)$ is a reversal with $u < a$, contradicting minimality of $a$. If $b <_Q u$, then $(u, b)$ is a reversal with $u < a$, again contradicting minimality of $a$. Symmetrically, if $b <_Q u <_Q a$, then either $u <_P a <_P b$ (reversing $(u, b)$) or $a <_P u$ (reversing $(u, a)$), contradicting minimality of $a$. Hence each $u \in [0, a - 1]$ either satisfies ($u <_P a, u <_P b, u <_Q b, u <_Q a$), called *left of $\{a, b\}$*, or satisfies ($a <_P b <_P u, b <_Q a <_Q u$), called *right of $\{a, b\}$*.

2. **No $z \in [b + 1, n + 1]$ lies strictly between $a$ and $b$ in $P$ or $Q$:**
   Suppose $a <_P z <_P b$. (Note $z \le n$ since $n+1$ is last.) If $z <_Q a$, then $(a, z)$ is a reversal with the same $a$ and $z > b$, contradicting maximality of $b$. If $a <_Q z$, then $b <_Q a <_Q z$ implies $(b, z)$ is a reversal with $z \in [b + 1, n]$, impossible since $z - b \le k$. Symmetrically, if $b <_Q z <_Q a$, then either $z <_P b$ (reversing $(b, z)$ with $z - b \le k$, impossible) or $a <_P b <_P z$ (reversing $(a, z)$ with $z > b$, contradicting maximality of $b$). Hence each $z \in [b + 1, n + 1]$ is either *left of $\{a, b\}$* (in both $P$ and $Q$) or *right of $\{a, b\}$* (in both $P$ and $Q$).

3. **No reversal between $[0, a - 1]$ and $[b + 1, n + 1]$:**
   For every $u \in [0, a - 1]$ and every $z \in [b + 1, n + 1]$, since $u < a < z$, the minimality of $a$ guarantees $(u <_P z) \iff (u <_Q z)$.

### Step 4: Left-side elimination

Let $u_L$ be the rightmost element of $[0, a - 1]$ that lies left of $\{a, b\}$ (this is well-defined because $0$ lies left of $\{a, b\}$, and the relative order among elements of $[0, a - 1]$ that lie left of $\{a, b\}$ is identical in $P$ and $Q$ by minimality of $a$). If any element of $[b + 1, n + 1]$ lies left of $\{a, b\}$, let $z_L$ be the rightmost such element (again identical in $P$ and $Q$, since any two such elements $z_1 < z_2 \le n$ satisfy $z_2 - z_1 \le n - (b + 1) \le n - (k + 4) < k$).

- **Case 4a: $z_L$ exists and $u_L <_P z_L$ (hence $u_L <_Q z_L$ by Step 3(3)).**
  Since $z_L \le n$, we have $z_L - b \le k$, so $m_P(z_L, b) = m_Q(z_L, b)$. By choice of $u_L$ and Step 3(3), no element $u \in [0, a - 1]$ lies strictly between $z_L$ and $\{a, b\}$ in either $P$ or $Q$ (for if $z_L <_P u <_P a$ then $u$ would lie left of $\{a, b\}$ and strictly right of $u_L$, contradicting the definition of $u_L$; and if $z_L <_Q u <_Q b$ then $u$ lies left of $\{a, b\}$, so $u <_P u_L <_P z_L$ would reverse $(u, z_L)$, contradicting Step 3(3)). Therefore:
  - in $P$, $z_L <_P a <_P b$, so $m_P(z_L, b) \le a$ (in fact $= a$);
  - in $Q$, $z_L <_Q b <_Q a$, and every element in $[z_L, b]_Q$ is $\ge a + 1$, so $m_Q(z_L, b) \ge a + 1$.
  Contradiction!

- **Case 4b: $z_L$ does not exist, or $z_L <_P u_L$ (hence $z_L <_Q u_L$ by Step 3(3)).**
  By choice of $z_L$ and Step 3(3), no element $z \in [b + 1, n + 1]$ lies strictly between $u_L$ and $\{a, b\}$ in either $P$ or $Q$ (for if $u_L <_P z <_P a$ or $u_L <_Q z <_Q b$, then $z$ lies left of $\{a, b\}$ and strictly right of $z_L$, contradicting the definition of $z_L$ via Step 3(3)). Therefore:
  - in $Q$, $u_L <_Q b <_Q a$, so $M_Q(u_L, a) = b$;
  - in $P$, $u_L <_P a <_P b$, and every element in $[u_L, a]_P$ is $\le b - 1$, so $M_P(u_L, a) \le b - 1$.
  If $a - u_L \le k$, this contradicts $M_P(u_L, a) = M_Q(u_L, a)$. Hence we must have $a - u_L \ge k + 1$. Since $a \le k + 1$ and $u_L \ge 0$, this forces
  $$u_L = 0, \qquad a = k + 1, \qquad b = 2k + 2 = n - 1, \qquad n = 2k + 3.$$

### Step 5: Right-side elimination of the unique remaining case

We now have $u_L = 0$, $a = k + 1$, $b = n - 1 = 2k + 2$, and $n = 2k + 3$. In particular, $1 \in [0, a - 1]$ (since $a = k + 1 \ge 2$) cannot lie left of $\{a, b\}$ (because $u_L = 0$ is the rightmost element of $[0, a - 1]$ left of $\{a, b\}$). Therefore $1$ lies right of $\{a, b\}$, so the set of elements in $[0, a - 1]$ lying right of $\{a, b\}$ is nonempty.

Let $u_R$ be the leftmost element of $[0, a - 1]$ that lies right of $\{a, b\}$ (well-defined since $1$ is right, and identical in $P$ and $Q$ by minimality of $a$), and let $z_R$ be the leftmost element of $[b + 1, n + 1] = \{n, n + 1\}$ that lies right of $\{a, b\}$ (well-defined since $n + 1$ is right, and identical in $P$ and $Q$ since $n <_P n + 1$ and $n <_Q n + 1$). Note that $u_R \in [1, a - 1]$ implies $a - u_R \le k$.

- **Case 5a: $u_R <_P z_R$ (hence $u_R <_Q z_R$ by Step 3(3)).**
  By choice of $z_R$ and Step 3(3), no element $z \in [b + 1, n + 1]$ lies strictly between $\{a, b\}$ and $u_R$ in either $P$ or $Q$. Since $a - u_R \le k$, we have $M_P(a, u_R) = M_Q(a, u_R)$. Yet:
  - in $P$, $a <_P b <_P u_R$, so $M_P(a, u_R) = b$;
  - in $Q$, $b <_Q a <_Q u_R$, and every element in $[a, u_R]_Q$ is $\le b - 1$, so $M_Q(a, u_R) \le b - 1$.
  Contradiction!

- **Case 5b: $z_R <_P u_R$ (hence $z_R <_Q u_R$ by Step 3(3)).**
  Since $n + 1$ is at the rightmost position of $P$ and $u_R < n + 1$, we cannot have $z_R = n + 1$; thus $z_R = n$! Therefore $z_R - b = n - (n - 1) = 1 \le k$, so $m_P(b, z_R) = m_Q(b, z_R)$. By choice of $u_R$ and Step 3(3), no element $u \in [0, a - 1]$ lies strictly between $\{a, b\}$ and $z_R$ in either $P$ or $Q$. Yet:
  - in $Q$, $b <_Q a <_Q z_R$, so $m_Q(b, z_R) = a$;
  - in $P$, $a <_P b <_P z_R$, and every element in $[b, z_R]_P$ is $\ge a + 1$, so $m_P(b, z_R) \ge a + 1$.
  Contradiction!

In all cases we reach a contradiction. Therefore $P = Q$, so $k(n) \le \max\{1, \lceil (n - 3)/2 \rceil\}$. Combined with Part 1, $k(n) = \max\{1, \lceil (n - 3)/2 \rceil\}$ for every integer $n \ge 1$. $\square$
