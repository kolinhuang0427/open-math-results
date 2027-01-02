# Proof of Conjecture 32 (Duality) for Truncated-Support Cumulative Subtraction Games

**Target:** Conjecture 32 (*Duality*) of Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt, *"Cumulative subtraction games"*, *The Electronic Journal of Combinatorics* **26**(4) (`2019`), `#P4.52`, pp. `15–16` (`doi:10.37236/7904`, `arXiv:1805.09368v3`, `CC BY-ND 4.0`; VoR PDF SHA-256 `7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92`).

**Scope:** This proof resolves **Conjecture 32 only**. Conjecture 37 (p. 17) is excluded, and Conjectures 38–39 (p. 17) remain open.

---

## 1. Definitions (from the Published Paper, pp. 2, 13–15)

For a finite action set $S \subset \mathbb{Z}_{\ge 1}$ with $|S| \ge 2$ and heap size $x \in \mathbb{Z}_{\ge 0}$:
- The **outcome** (Definition 2, p. 2) is $o(x) = 0$ if $x < \min S$, and otherwise
  $$o(x) = \max_{s \in S,\; s \le x} \{s - o(x - s)\}.$$
- The **optimal action** (Definition 3, p. 2) for $x \ge \min S$ is
  $$\mathrm{opt}(x) = \max \operatorname*{arg\,max}_{s \in S,\; s \le x} \{s - o(x - s)\}.$$
- The **convergence position** (Definition 5, p. 2) $\xi(S)$ is the least integer $x > 0$ such that $\mathrm{opt}(y)$ is constant for all $y \ge x$ (and $\mathrm{opt}(x - 1) \ne \mathrm{opt}(x)$).
- A **truncated support game** (Definition 28, p. 13) has $S = \{a, a+1, \dots, m\}$ with integers $m \ge 2$ and $1 \le a \le m - 1$.
- The **convergence interval** (Definition 29, p. 13) is $\mathrm{tr}^m_a = j$ if $\xi(S) \in \{2(j-1)m, \dots, 2jm\}$, with sequence $\mathrm{tr}^m = (\mathrm{tr}^m_a)_{a=1}^{m-1}$.
- The set of distinct entries of $\mathrm{tr}^m$, sorted in strictly increasing order, is $x^m = (x^m_1, \dots, x^m_r)$ where $r = \#x^m$.
- The **first differences** (p. 15) are $\Delta^m_i = x^m_{i+1} - x^m_i$ for $1 \le i \le r - 1$.
- The **multiplicities** (p. 15) are $M^m_j = \#\{a \in \{1, \dots, m - 1\} : \mathrm{tr}^m_a = x^m_j\}$ for $1 \le j \le r$.

### Remark on Published Subscript Typo and Example 30

1. Conjecture 32 (p. 16) prints $M^m_{m+1-a} = \Delta^m_a$. Because $M^m_j$ is defined only for $1 \le j \le \#x^m$ (p. 15) and $\#x^m = \lfloor \sqrt{4m - 7} \rfloor < m$ for every $m \ge 5$ (for example, $m = 5$ gives $\#x^5 = 3 < 5 = m + 1 - 1$, and $m = 10$ gives $\#x^{10} = 5 < 10 = m + 1 - 1$), the literal subscript $m + 1 - a$ is out of bounds whenever $m \ge 5$ and $a = 1$. The authors' own $m = 10$ illustration immediately below the conjecture (p. 16: $\Delta = (1, 1, 2, 4)$ and $M = (4, 2, 1, 1)$, omitting $M^{10}_1 = 1$) confirms the intended statement is
   $$M^m_{\#x^m + 1 - i} = \Delta^m_i \qquad \text{for all } 1 \le i \le \#x^m - 1.$$
2. In Example 30 (p. 13), for $S = \{1, 2, 3, 4, 5\}$ ($m = 5, a = 1$), the text remarks that convergence occurs at position $x = 10$; as Theorem 1 proves, the exact convergence position is $\xi(\{1, 2, 3, 4, 5\}) = 5$ (since $\mathrm{opt}(4) = 4 < 5$ and $\mathrm{opt}(x) = 5$ for all $x \ge 5$), which still lies in $\{1, \dots, 10\}$ and gives $\mathrm{tr}^5_1 = 1$.
3. As shown in Theorem 1, for every $2 \le a \le m - 1$, $\xi(\{a, \dots, m\})$ lies strictly between consecutive multiples of $2m$, so the endpoint overlap in Definition 29 never arises.

---

## 2. Exact Outcome and Convergence of Truncated CS

**Theorem 1.** *Fix integers $m \ge 2$ and $1 \le a \le m - 1$, let $S = \{a, a+1, \dots, m\}$, and set $b := m - a \ge 1$. For each integer $q \ge 0$, define $t_q := \max(0, a - qb)$. Writing each integer $x \ge 0$ uniquely as $x = 2qm + r$ with $q \ge 0$ and $0 \le r < 2m$, define*
$$f(2qm + r) := \begin{cases}
0 & \text{if } 0 \le r < t_q, \\
r & \text{if } t_q \le r < m, \\
m & \text{if } m \le r < m + t_q, \\
2m - r & \text{if } m + t_q \le r < 2m.
\end{cases}$$
*Then for every $x \ge 0$, $o(x) = f(x)$, and for every $x \ge a$,*
$$\mathrm{opt}(x) < m \iff (q = 0 \text{ and } a \le r < m) \;\text{ or }\; \big(q \ge 1 \text{ and } \max(1, t_q) \le r < t_{q-1}\big).$$
*Consequently,*
$$\xi(S) = \begin{cases}
m & \text{if } a = 1, \\
2 q^* m + t_{q^* - 1} & \text{if } 2 \le a \le m - 1,
\end{cases}
\qquad \text{where } q^* := 1 + \left\lfloor \frac{a - 2}{b} \right\rfloor.$$
*In particular, for every $m \ge 2$ and every $1 \le a \le m - 1$,*
$$\mathrm{tr}^m_a = 1 + \left\lfloor \frac{m - 2}{m - a} \right\rfloor.$$

*Proof.* Observe first that $0 \le f(y) \le m$ for all $y \ge 0$, that $t_0 = a \le m - 1$, that $1 \le b \le m - 1$, and that for all $q \ge 1$,
$$t_q = \max(0, t_{q-1} - b),$$
so $t_{q-1} \le t_q + b$, with equality whenever $t_q > 0$. Also note that in the definition of $f(2qm + r)$, since $t_q \le a \le m - 1 < m$, the four intervals $[0, t_q)$, $[t_q, m)$, $[m, m + t_q)$, and $[m + t_q, 2m)$ are pairwise disjoint (with the first and third empty when $t_q = 0$) and partition $[0, 2m)$.

We prove $o(x) = f(x)$ and the characterization of $\mathrm{opt}(x) < m$ by strong induction on $x = 2qm + r$.

**Base case $q = 0$ ($0 \le r < 2m$).**
- **$0 \le r < a = t_0$:** Position $r$ is terminal, so $o(r) = 0 = f(r)$.
- **$a \le r < m$:** Every legal move $s \in [a, r]$ satisfies $0 \le r - s < r$. By the induction hypothesis, $o(r - s) = f(r - s) \ge 0$, so $s - o(r - s) \le s \le r$. Choosing $s = r$ yields $r - o(0) = r$, while every $s < r$ yields at most $s < r$. Thus $o(r) = r = f(r)$ and $\mathrm{opt}(r) = r < m$.
- **$m \le r < m + a$:** Write $r = m + u$ with $0 \le u < a$. Every legal move $s \in [a, m]$ satisfies $0 \le r - s < r$, so $o(r - s) \ge 0$ by the induction hypothesis and hence $s - o(r - s) \le s \le m$. Choosing $s = m$ gives $m - o(u) = m - 0 = m$. Thus $o(r) = m = f(r)$ and $\mathrm{opt}(r) = m$.
- **$m + a \le r < 2m$:** Write $r = m + u$ with $a \le u < m$. Choosing $s = m$ gives $m - o(u) = m - u > 0$ (since $a \le u < m$). Now consider any legal move $s \in [a, m - 1]$ and set $w := u - s$, so $r - s = m + w < r$:
  - If $s > u$, then $m + w = m + u - s$ satisfies $a < m + a - (m - 1) \le m + w < m$. By the induction hypothesis, $o(m + w) = m + w$, so $s - o(m + w) = 2s - m - u < m - u$ (since $s < m$).
  - If $s \le u$, then $0 \le w \le u - a < m$. If $w < a$, then $o(m + w) = m$ by the induction hypothesis and $s - o(m + w) = s - m < 0 < m - u$. If $w \ge a$, then $m + a \le m + w < r$, so $o(m + w) = 2m - (m + w) = m - u + s$ by the induction hypothesis and $s - o(m + w) = u - m < 0 < m - u$.

  Hence $s = m$ strictly maximizes $s - o(r - s)$, yielding $o(r) = m - u = 2m - r = f(r)$ and $\mathrm{opt}(r) = m$.

**Inductive step $q \ge 1$ ($x = 2qm + r$, $0 \le r < 2m$).** Because $x \ge 2m > m$, every $s \in S$ is legal; write $s = m - j$ with $j \in \{0, 1, \dots, b\}$.

*Case 1: $0 \le r < m$.* Set $u := r + j$. Since $0 \le r \le m - 1$ and $0 \le j \le b \le m - 1$, we have $u \in [r, r + b] \subseteq [0, 2m - 2]$, and $x - s = 2(q - 1)m + m + u < x$. By the induction hypothesis:
- **(1a) $0 \le u < t_{q-1}$:** Since $t_{q-1} \le a < m$, we have $m \le m + u < m + t_{q-1}$, so $o(x - s) = m$ and $s - o(x - s) = (m - j) - m = -j \le 0$.
- **(1b) $t_{q-1} \le u < m$:** We have $m + t_{q-1} \le m + u < 2m$, so $o(x - s) = 2m - (m + u) = m - r - j$ and $s - o(x - s) = (m - j) - (m - r - j) = r$.
- **(1c) $m \le u < 2m$:** Write $x - s = 2qm + (u - m)$, where $0 \le u - m = r + j - m < r$ (since $j \le b < m$). If $u - m < t_q$, then $o(x - s) = 0$ and $s - o(x - s) = m - j = r - (u - m) \le r$. If $u - m \ge t_q$, then $o(x - s) = u - m$ and $s - o(x - s) = (m - j) - (u - m) = r - 2(u - m) \le r$. In either branch, equality holds iff $u = m$.

Thus $s - o(x - s) \le r$ for every $j \in \{0, \dots, b\}$.
- If $0 \le r < t_q$: then $t_q > 0$, so $t_{q-1} = t_q + b$. Hence every $j \in \{0, \dots, b\}$ gives $u = r + j < t_q + b = t_{q-1}$, so only (1a) occurs. Therefore $o(x) = \max_{0 \le j \le b} (-j) = 0 = f(x)$, attained uniquely at $j = 0$, giving $\mathrm{opt}(x) = m$.
- If $t_q \le r < m$: we exhibit a $j \in \{0, \dots, b\}$ attaining $r$. If $r + b < m$, then $t_{q-1} \le t_q + b \le r + b < m$, so $j = b$ lies in (1b) and yields $r$. If $r + b \ge m$, then $j = m - r$ satisfies $1 \le j \le b$ and $u = m$, so it lies in (1c) with $u - m = 0$ and yields $r$. Hence $o(x) = r = f(x)$. Now check $j = 0$ ($s = m$, $u = r < m$):
  - If $r = 0$ (so $t_q = 0$), then $o(x) = 0$, and $j = 0$ yields $0$ in both (1a) and (1b), so $\mathrm{opt}(x) = m$.
  - If $r \ge t_{q-1}$, then $j = 0$ lies in (1b) and yields $r = o(x)$, so $\mathrm{opt}(x) = m$.
  - If $\max(1, t_q) \le r < t_{q-1}$, then $o(x) = r \ge 1$, whereas $j = 0$ lies in (1a) and yields $0 < r$, so $\mathrm{opt}(x) < m$.

*Case 2: $m \le r < 2m$.* Write $r = m + v$ with $0 \le v < m$. For $j \in \{0, \dots, b\}$, we have $x - s = 2qm + (v + j) < x$ (since $s \ge a \ge 1$) and $v + j \in [v, v + b] \subseteq [0, 2m - 2]$. By the induction hypothesis:
- **(2a) $0 \le v + j < t_q$:** (hence $v + j < m$) $o(x - s) = 0$, giving $s - o(x - s) = m - j$.
- **(2b) $t_q \le v + j < m$:** $o(x - s) = v + j$, giving $s - o(x - s) = (m - j) - (v + j) = m - v - 2j$.
- **(2c) $m \le v + j < m + t_q$:** $o(x - s) = m$, giving $s - o(x - s) = -j < 0$.
- **(2d) $m + t_q \le v + j < 2m$:** $o(x - s) = 2m - (v + j)$, giving $s - o(x - s) = (m - j) - (2m - v - j) = v - m < 0$.

Now compare $j = 0$ against all $j \in \{1, \dots, b\}$:
- If $0 \le v < t_q$ (i.e., $m \le r < m + t_q$): $j = 0$ lies in (2a) and yields $m$. Every $j \ge 1$ yields at most $m - j < m$ in (2a), $m - v - 2j < m$ in (2b), $-j < 0 < m$ in (2c), or $v - m < 0 < m$ in (2d). Hence $o(x) = m = f(x)$ and $\mathrm{opt}(x) = m$.
- If $t_q \le v < m$ (i.e., $m + t_q \le r < 2m$): $j = 0$ lies in (2b) and yields $m - v = 2m - r > 0$. Every $j \ge 1$ satisfies $v + j > v \ge t_q$, so (2a) cannot occur; (2b) yields $m - v - 2j < m - v$, (2c) yields $-j < 0 < m - v$, and (2d) yields $v - m < 0 < m - v$. Hence $o(x) = 2m - r = f(x)$ and $\mathrm{opt}(x) = m$.

This completes the induction.

**Exact convergence $\xi(S)$ and $\mathrm{tr}^m_a$.**
- If $a = 1$, then $t_{q-1} \le t_0 = 1$ for every $q \ge 1$, so the condition $\max(1, t_q) \le r < t_{q-1}$ is empty for all $q \ge 1$. For $q = 0$, we have $\mathrm{opt}(r) = m$ for all $m \le r < 2m$ and $\mathrm{opt}(m - 1) = m - 1 < m$. Thus $\xi(S) = m \in \{1, \dots, 2m\}$, giving $\mathrm{tr}^m_1 = 1 = 1 + \lfloor (m - 2) / (m - 1) \rfloor$.
- If $2 \le a \le m - 1$, then for $q \ge 1$,
  $$t_{q-1} \ge 2 \iff a - (q - 1)b \ge 2 \iff q - 1 \le \left\lfloor \frac{a - 2}{b} \right\rfloor \iff q \le q^* := 1 + \left\lfloor \frac{a - 2}{b} \right\rfloor.$$
  Note $q^* \ge 1$. For all $q > q^*$, $t_{q-1} \le 1$, so $\mathrm{opt}(2qm + r) = m$ for all $0 \le r < 2m$. For $q = q^*$, write $a - 2 = (q^* - 1)b + u_0$ with $0 \le u_0 \le b - 1$; then
  $$t_{q^* - 1} = a - (q^* - 1)b = u_0 + 2 \in \{2, \dots, b + 1\} \subseteq \{2, \dots, m - 1\}$$
  (using $a \ge 2 \implies b = m - a \le m - 2$), and $t_{q^*} = \max(0, t_{q^* - 1} - b) \le 1$, so $\max(1, t_{q^*}) = 1$. Hence inside block $q^*$, $\mathrm{opt}(2q^* m + r) < m$ iff $1 \le r \le t_{q^* - 1} - 1$. Therefore $\xi(S) = 2q^* m + t_{q^* - 1}$. Because $2q^* m < \xi(S) < 2(q^* + 1)m$ strictly, Definition 29 uniquely gives
  $$\mathrm{tr}^m_a = q^* + 1 = 2 + \left\lfloor \frac{a - 2}{b} \right\rfloor = 2 + \left\lfloor \frac{m - b - 2}{b} \right\rfloor = 1 + \left\lfloor \frac{m - 2}{b} \right\rfloor = 1 + \left\lfloor \frac{m - 2}{m - a} \right\rfloor. \qquad \square$$

---

## 3. Galois Duality and Proof of Conjecture 32

**Theorem 2.** *For every integer $m \ge 2$:*
1. $\#x^m = \lfloor \sqrt{4m - 7} \rfloor$.
2. $M^m_{\#x^m + 1 - i} = \Delta^m_i$ *for every integer $1 \le i \le \#x^m - 1$.*

*Proof.* Set $N := m - 2 \ge 0$. If $m = 2$, then $N = 0$, $\mathrm{tr}^2 = (1)$, $x^2 = (1)$, $\#x^2 = 1 = \lfloor \sqrt{4(2) - 7} \rfloor$, and claim (2) is vacuous.

Assume $m \ge 3$, so $N \ge 1$. Substituting $b := m - a \in \{1, \dots, N + 1\}$ into Theorem 1 yields $\mathrm{tr}^m_{m - b} = 1 + g(b)$, where $g(c) := \lfloor N / c \rfloor$ for integers $c \ge 1$. For $b = N + 1$ ($a = 1$) we have $g(N + 1) = 0$, whereas for $1 \le b \le N$ we have $1 \le g(b) \le N$. Let
$$C := \{g(b) : 1 \le b \le N\} = \{c_1 < c_2 < \dots < c_s\}.$$
Then $x^m = (1, c_1 + 1, \dots, c_s + 1)$, $\#x^m = s + 1$, $M^m_1 = 1$, $c_1 = g(N) = 1$, and $c_s = g(1) = N$.

**(a) Involution and duality.** For any $c \in C$, pick $b \in \{1, \dots, N\}$ with $c = g(b) = \lfloor N / b \rfloor$. Then $bc \le N$, so $b \le \lfloor N / c \rfloor = g(c)$; since $g$ is non-increasing, $g(g(c)) \le g(b) = c$. Conversely, $c \cdot g(c) \le N$, so $c \le \lfloor N / g(c) \rfloor = g(g(c))$. Thus $g(g(c)) = c$. In particular, $g$ maps $C$ to $C$ as a non-increasing involution, so it is a strictly decreasing bijection on $C$:
$$g(c_j) = c_{s + 1 - j} \qquad \text{for all } 1 \le j \le s.$$

For any integers $b \in \{1, \dots, N\}$ and $c \in C$, we have $g(b) \ge c \iff bc \le N \iff b \le g(c)$. Therefore, for each $1 \le j \le s - 1$,
$$M^m_{j + 1} = \#\{b \in [1, N] : g(b) = c_j\} = \#\{b \in [1, N] : c_j \le g(b) < c_{j+1}\} = g(c_j) - g(c_{j+1}) = c_{s + 1 - j} - c_{s - j} = x^m_{s + 2 - j} - x^m_{s + 1 - j} = \Delta^m_{s + 1 - j}.$$
For $j = s$, we have $M^m_{s + 1} = \#\{b \in [1, N] : g(b) = c_s\} = g(c_s) = g(N) = 1 = (c_1 + 1) - 1 = x^m_2 - x^m_1 = \Delta^m_1$. Setting $i := s + 1 - j \in \{1, \dots, s\}$ (so $j + 1 = s + 2 - i = \#x^m + 1 - i$) yields
$$M^m_{\#x^m + 1 - i} = \Delta^m_i \qquad \text{for all } 1 \le i \le \#x^m - 1.$$

**(b) Cardinality.** (The sequence $a(N) = |\{\lfloor N / c \rfloor : c \in \mathbb{Z}_{\ge 1}\}| = \lfloor \sqrt{4N + 1} \rfloor$ is OEIS A000267, attributed to David W. Wilson, May 26, 2005; we include a complete proof below.) Let $k := \lfloor \sqrt{N} \rfloor \ge 1$, so $k^2 \le N < (k + 1)^2$. Partition $C = C_{\le k} \sqcup C_{> k}$, where $C_{\le k} = \{c \in C : c \le k\}$ and $C_{> k} = \{c \in C : c > k\}$.
- For every integer $1 \le c \le k$, write $N = cq + v$ with $0 \le v \le c - 1$ and set $b := q = g(c) \in \{1, \dots, N\}$. Since $c^2 \le k^2 \le N = cq + v < c(q + 1)$, we have $c \le q$, hence $v < c \le q = b$. Therefore $cb \le N = cb + v < cb + b = b(c + 1)$, which gives $g(b) = \lfloor N / b \rfloor = c$. Thus $C_{\le k} = \{1, \dots, k\}$ and $|C_{\le k}| = k$.
- For every $c \in C_{> k}$, we have $c \ge k + 1 > \sqrt{N}$, so $g(c) = \lfloor N / c \rfloor \le N / (k + 1) < k + 1$, giving $g(c) \in \{1, \dots, k\}$. Because $g$ is an involution on $C$ and $C_{\le k} = \{1, \dots, k\}$, the map $g$ restricts to a bijection between $C_{> k}$ and $\{b \in \{1, \dots, k\} : g(b) > k\}$. For every $1 \le b \le k - 1$, we have $N \ge k^2 = (k - 1)(k + 1) + 1 > b(k + 1)$, so $g(b) \ge k + 1 > k$ holds automatically. For $b = k$, we have $g(k) > k \iff N \ge k(k + 1)$.

Combining both parts gives
$$s = |C_{\le k}| + |C_{> k}| = \begin{cases}
2k - 1 & \text{if } k^2 \le N < k(k + 1), \\
2k & \text{if } k(k + 1) \le N < (k + 1)^2.
\end{cases}$$
Now note that $4N + 1 = 4(m - 2) + 1 = 4m - 7$:
- If $k^2 \le N < k(k + 1)$, then $(2k)^2 = 4k^2 \le 4N + 1 < 4k^2 + 4k + 1 = (2k + 1)^2$, so $\lfloor \sqrt{4m - 7} \rfloor = 2k = s + 1 = \#x^m$.
- If $k(k + 1) \le N < (k + 1)^2$, then $(2k + 1)^2 = 4k^2 + 4k + 1 \le 4N + 1 < 4k^2 + 8k + 4 = (2k + 2)^2$, so $\lfloor \sqrt{4m - 7} \rfloor = 2k + 1 = s + 1 = \#x^m$.

This establishes both parts of Conjecture 32 for every integer $m \ge 2$. $\square$

---

## 4. Independent Computational Verification

The standalone pure-integer script `verify.py` (SHA-256 `75442394d8260762f0c8c87b9da68b7259f1f3f6cd4c80a8435d10c8876d110d`, `sha8=75442394`, `325` lines, `11,096` bytes, `2,762` AST nodes, imports strictly `{ast, signal, sys}`, `0` `//` (`FloorDiv`), `0` `/`, `0` `**`, `1` `open(__file__)` call, `signal.alarm(30)`) verifies:
- Hardened AST self-audit of `verify.py` itself.
- Exact match against Table 2 ($m = 2, \dots, 10$), Example 30 ($\xi(\{1,2,3,4,5\}) = 5$, $\mathrm{tr}^5_1 = 1$), the $m = 10$ example ($\Delta = (1, 1, 2, 4)$, $M = (1, 4, 2, 1, 1)$), and the minimal game $S = \{1, 2\}$.
- Direct cumulative-subtraction DP versus Theorem 1's closed forms for $o(x)$, the $\mathrm{opt}(x) < m$ locus, $\xi(\{a, \dots, m\})$, strict interior placement $2q^* m < \xi < 2(q^* + 1)m$ ($a \ge 2$), and $\mathrm{tr}^m_a = 1 + \lfloor (m - 2) / (m - a) \rfloor$ across all $m \in [2, 60]$, $1 \le a \le m - 1$, and $0 \le x \le \xi + 2m + 5$ (`1,770` pairs, `725,408` positions, `0` failures).
- Exact Galois involution $g(g(c)) = c$, order reversal $g(c_j) = c_{s+1-j}$, cardinality $\#x^m = \lfloor \sqrt{4m - 7} \rfloor$, and duality $M^m_{\#x^m + 1 - i} = \Delta^m_i$ across all $m \in [2, 500]$ (`499` values, `0` failures).
- Adversarial checks confirming the published subscript $m + 1 - a$ is out of bounds for $a = 1$ at $m = 5, 10$, and that perturbed values fail the assertions.

Execution with `.venv/bin/python -u -B -W error verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` returns exit code `0` with identical deterministic output:

```text
PASS ast_nodes=2762 floor_div_ops=0 open_calls=1 dp_m_range=2..60 dp_pairs=1770 dp_positions=725408 galois_m_range=2..500 galois_count=499 table2=OK example30=OK m10=OK adversarial=OK
```

## 5. Limitations & Unchecked Literature

- This proof has not been externally peer reviewed or formalized in a proof assistant.
- Scott Schubr (2026), *"Eventual periodicity of scoring octal games with real rewards"* (`Zenodo 25460374`), was not inspected directly (its title indicates scoring octal games rather than truncated-support CS duality).
