# Exact Reset Threshold $\frac{n^2 - 6}{2} = \left\lfloor\frac{n^2 - 5}{2}\right\rfloor$ for Binary Eulerian Synchronizing Automata (All $n = 4k \ge 8$)

**Primary-source problem:** M. Szykuła and V. Vorel, *"An Extremal Series of Eulerian Synchronizing Automata"*, `arXiv:1604.02879v2` (2016), §1 & §5 (Conjecture 19); M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026), §2 Item **A6** (lines `413–416`).

Szykuła and Vorel (2016) conjectured that for all $n \ge 3$, every $n$-state binary Eulerian synchronizing automaton has reset threshold at most $\lfloor(n^2 - 5)/2\rfloor$, and reported that by exhaustive search for $n \in \{5, 7, 8, 9, 11\}$ this bound is attained uniquely (while $n \in \{6, 10\}$ fall short). As a companion to our odd-$n$ proof (`volkov-2508.15655-binary-eulerian-lb`, proving $\frac{n^2 - 5}{2}$ for all odd $n \ge 5$), we construct an explicit binary Eulerian strongly connected family $\mathcal{M}_{4k}$ for **every** $n = 4k \ge 8$ and prove its **exact** reset threshold equals $\frac{n^2 - 6}{2} = \lfloor\frac{n^2 - 5}{2}\rfloor$.

---

## Theorem

*For every integer $k \ge 2$ and $n := 4k$, define the binary complete deterministic finite automaton $\mathcal{M}_{4k} := (Q, \{a, b\}, \delta)$ on $Q := \mathbb{Z}_n = \{0, 1, \dots, 4k - 1\}$ by*
$$\delta(i, a) := \begin{cases} 0 & i \in \{0, 1\},\\ 4k + 1 - i & 2 \le i \le 4k - 1, \end{cases}
\qquad
\delta(i, b) := \begin{cases} 2k - i & 0 \le i \le 2k - 2,\\ 1 & i \in \{2k - 1, 2k\},\\ 6k - i & 2k + 1 \le i \le 4k - 1. \end{cases}$$
*Then:*
1. *$\mathcal{M}_{4k}$ is **Eulerian** (every state has in-degree $2$ and out-degree $2$) and **strongly connected**.*
2. *$\mathcal{M}_{4k}$ is synchronizing with **exact** reset threshold*
   $$\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3 = \frac{n^2 - 6}{2} = \left\lfloor \frac{n^2 - 5}{2} \right\rfloor,$$
   *attained by the word*
   $$w_k := \big(bb(ab)^{2k - 1}\big)^k \, b(ab)^{2k - 1} \, \big(bb(ab)^{2k - 1}\big)^{k - 2} \, bb(ab)^{2k - 2},$$
   *which resets $Q$ to $\{1\}$.*

*(Together with `volkov-2508.15655-binary-eulerian-lb`, this establishes the exact conjectured lower bound $\lfloor(n^2 - 5)/2\rfloor$ for every integer $n \ge 5$ with $n \not\equiv 2 \pmod 4$. It beats Gusev (2011)'s $\frac{n^2 - 3n + 4}{2}$ by $\frac{3n - 10}{2} > 0$ for all $n = 4k \ge 8$.)*

---

## 1. Eulerianness and Strong Connectivity

All arithmetic below on state labels is modulo $n = 4k$ unless written as an integer inequality. Directly from the definition, the inverse images are:
$$a^{-1}(0) = \{0, 1\},\quad a^{-1}(1) = \emptyset,\quad a^{-1}(q) = \{1 - q \bmod n\} \;\; (2 \le q \le n - 1),$$
$$b^{-1}(0) = \emptyset,\quad b^{-1}(1) = \{2k - 1, 2k\},\quad b^{-1}(q) = \{2k - q \bmod n\} \;\; (2 \le q \le n - 1).$$
*(Check: for $2 \le q \le 2k$, $2k - q \in [0, 2k - 2]$ maps to $q$ under $b$; for $2k + 1 \le q \le 4k - 1$, $6k - q \in [2k + 1, 4k - 1]$ satisfies $6k - q \equiv 2k - q \pmod{4k}$ and maps to $q$ under $b$.)*

**Eulerianness.** Every state has out-degree $2$. Its in-degree $|a^{-1}(q)| + |b^{-1}(q)|$ equals $2 + 0 = 2$ for $q = 0$, $0 + 2 = 2$ for $q = 1$, and $1 + 1 = 2$ for all $2 \le q \le n - 1$.

**Strong connectivity.** Compute the action of $ba$ (first $b$, then $a$):
- For $0 \le i \le 2k - 2$: $\delta(i, b) = 2k - i \in [2, 2k]$, so $\delta(i, ba) = 4k + 1 - (2k - i) = i + 2k + 1$.
- For $i \in \{2k - 1, 2k\}$: $\delta(i, b) = 1$, so $\delta(i, ba) = 0$.
- For $2k + 1 \le i \le 4k - 1$: $\delta(i, b) = 6k - i \in [2k + 1, 4k - 1]$, so $\delta(i, ba) = 4k + 1 - (6k - i) = i - (2k - 1)$.

Hence applying $(ba)^2$ sends $i \mapsto i + 2$ for every $0 \le i \le 2k - 2$, while $2k - 1, 2k \xrightarrow{ba} 0$. Thus:
- From $0$, iterating $(ba)^2$ reaches every even state $0, 2, \dots, 2k$; one further step of $ba$ reaches every odd state $2k + 1, 2k + 3, \dots, 4k - 1$ (since $0, 2, \dots, 2k - 2 \xrightarrow{ba} 2k + 1, 2k + 3, \dots, 4k - 1$).
- From $0$, the word $bb$ gives $0 \xrightarrow{b} 2k \xrightarrow{b} 1$; iterating $(ba)^2$ from $1$ reaches every odd state $1, 3, \dots, 2k - 1$; one further step of $ba$ reaches every even state $2k + 2, 2k + 4, \dots, 4k - 2$ (since $1, 3, \dots, 2k - 3 \xrightarrow{ba} 2k + 2, 2k + 4, \dots, 4k - 2$).
- Conversely, every state reaches $0$: any $i \in [2k + 1, 4k - 1]$ maps via $ba$ to $i - (2k - 1) \in [2, 2k]$, and from any $i \in [0, 2k]$ iterating $(ba)^2$ hits $2k - 1$ or $2k$, after which $ba$ reaches $0$.

Thus every state reaches $0$ and $0$ reaches every state, so $\mathcal{M}_{4k}$ is strongly connected and Eulerian.

---

## 2. Universal Cyclic-Interval Dihedral Theorem

For $x \in \mathbb{Z}_n$ and $1 \le m \le n - 1$, let $C(x, m) := \{x + d \bmod n : 0 \le d \le m - 1\}$ denote the cyclic interval of length $m$ starting at $x$. Set $\alpha(S) := \delta^{-1}(S, a)$ and $\beta(S) := \delta^{-1}(S, b)$.

**Lemma 1 (Closure of cyclic intervals).** *For every $1 \le m \le n - 1$ and $x \in \mathbb{Z}_n$, write $x_m := (1 - m) \bmod n$ and $y_m := 1$. (Notice $x_m \ne y_m$ since $m \not\equiv 0 \pmod n$.) Then:*
1. **Interior ($|C(x, m) \cap \{0, 1\}| \in \{0, 2\}$, i.e., $x \notin \{x_m, y_m\}$):**
   $$\alpha(C(x, m)) = C\big(f_a^{(m)}(x),\, m\big), \qquad \beta(C(x, m)) = C\big(f_b^{(m)}(x),\, m\big),$$
   *where $f_a^{(m)}(x) := (2 - x - m) \bmod n$ and $f_b^{(m)}(x) := (2k + 1 - x - m) \bmod n$.*
2. **Door $x_m$ ($0 \in C(x, m)$ and $1 \notin C(x, m)$):**
   $$\alpha(C(x_m, m)) = C(0,\, m + 1), \qquad \beta(C(x_m, m)) = C(2k + 1,\, m - 1),$$
   *with the conventions $C(\cdot, 0) := \emptyset$ and $C(\cdot, n) := Q$.*
3. **Door $y_m$ ($1 \in C(x, m)$ and $0 \notin C(x, m)$):**
   $$\beta(C(y_m, m)) = C((2k - m) \bmod n,\, m + 1), \qquad \alpha(C(y_m, m)) = C((1 - m) \bmod n,\, m - 1).$$

*Proof.* Observe that $C(x, m)$ contains $0$ and not $1$ iff $0$ is its right endpoint ($x + m - 1 \equiv 0$, i.e., $x = x_m$), and contains $1$ and not $0$ iff $1$ is its left endpoint ($x = y_m$). For any subset $S \subseteq Q$, writing $S_0 := S \setminus \{0, 1\}$:
- $\alpha(S) = (\{0, 1\} \text{ if } 0 \in S \text{ else } \emptyset) \cup \{1 - q \bmod n : q \in S_0\}$.
- $\beta(S) = (\{2k - 1, 2k\} \text{ if } 1 \in S \text{ else } \emptyset) \cup \{2k - q \bmod n : q \in S_0\}$.

Because $q \mapsto r - q \pmod n$ reverses consecutive cyclic arcs, we check all three cases:
1. If $S = C(x, m)$ has $S \cap \{0, 1\} = \emptyset$, then $S = S_0$ maps under $1 - q$ to $\{1 - (x + m - 1), \dots, 1 - x\} = C(2 - x - m, m)$, and under $2k - q$ to $\{2k - (x + m - 1), \dots, 2k - x\} = C(2k + 1 - x - m, m)$. If $\{0, 1\} \subseteq S$, then $1 - q$ maps the pair $\{0, 1\}$ onto $\{0, 1\}$ as a set (since $1 - 0 \equiv 1, 1 - 1 \equiv 0$) and $2k - q$ maps $\{0, 1\}$ onto $\{2k - 1, 2k\}$ as a set (since $2k - 0 \equiv 2k, 2k - 1 \equiv 2k - 1$); hence $\alpha(S) = \{1 - q : q \in S\} = C(2 - x - m, m)$ and $\beta(S) = \{2k - q : q \in S\} = C(2k + 1 - x - m, m)$.
2. For $S = C(x_m, m)$: $S_0 = \{1 - m, \dots, -1\} = C(1 - m, m - 1)$ (empty if $m = 1$). Under $\alpha$: $\{0, 1\} \cup \{1 - q : q \in S_0\} = \{0, 1\} \cup \{2, \dots, m\} = C(0, m + 1)$. Under $\beta$: $\{2k - q : q \in S_0\} = \{2k + 1, \dots, 2k + m - 1\} = C(2k + 1, m - 1)$.
3. For $S = C(1, m)$: $S_0 = \{2, \dots, m\} = C(2, m - 1)$ (empty if $m = 1$). Under $\beta$: $\{2k - 1, 2k\} \cup \{2k - q : q \in S_0\} = \{2k - m, \dots, 2k - 2\} \cup \{2k - 1, 2k\} = C(2k - m, m + 1)$. Under $\alpha$: $\{1 - q : q \in S_0\} = \{1 - m, \dots, -1\} = C(1 - m, m - 1)$. $\square$

---

## 3. Exact Linear-Order Coordinate and $1$-Lipschitz Potential

Notice that $(2k - 1)^2 = 4k^2 - 4k + 1 \equiv 1 \pmod{4k}$, so $2k - 1$ is its own inverse modulo $n = 4k$. For each $m \in \{2, \dots, n - 1\}$, set $c_m := (2k - 1)(2 - m) \bmod n$, and for $x \in \mathbb{Z}_n$ set $u_m(x) := (2k - 1)x \bmod n$. Then:
$$u_m\big(f_a^{(m)}(x)\big) \equiv c_m - u_m(x) \pmod n, \qquad u_m\big(f_b^{(m)}(x)\big) \equiv c_m + 1 - u_m(x) \pmod n.$$
*(Proof: $(2k - 1)(2 - m - x) \equiv c_m - u_m(x)$ and $(2k - 1)(2k + 1 - m - x) = (2k - 1)(2 - m - x) + (2k - 1)^2 \equiv c_m + 1 - u_m(x) \pmod{4k}$.)*

Define the basepoint $u_{m,0} \in \{0, \dots, 2k - 1\}$ and the folded coordinate $t_m(x) \in \{0, \dots, n - 1\}$ by:
- If $m$ is **even**: $c_m = (2k - 1)(2 - m) = -2k(m - 2) + (m - 2) \equiv m - 2 \pmod{4k}$ (as $m - 2$ is even). Set $u_{m,0} := \frac{m - 2}{2} \in [0, 2k - 2]$ and $t_m(x) := (u_m(x) - u_{m,0}) \bmod n$.
- If $m$ is **odd**: $c_m + 1 = 2k(2 - m) + (m - 1) \equiv 2k + m - 1 \pmod{4k}$ (as $2 - m$ is odd), so $c_m + 1$ is even. Set $u_{m,0} := \frac{(c_m + 1) \bmod n}{2} \in [0, 2k - 1]$ (explicitly $k + \frac{m - 1}{2}$ for $3 \le m \le 2k - 1$, and $\frac{m - 1}{2} - k$ for $2k + 1 \le m \le 4k - 1$) and $t_m(x) := (u_{m,0} - u_m(x)) \bmod n$.

Now define the position bijection $p_m : \mathbb{Z}_n \to \{0, 1, \dots, n - 1\}$ by:
$$p_m(x) := \begin{cases} 0 & \text{if } t_m(x) = 0,\\ 2 t_m(x) - 1 & \text{if } 1 \le t_m(x) \le 2k,\\ 2(n - t_m(x)) & \text{if } 2k + 1 \le t_m(x) \le n - 1. \end{cases}$$

**Lemma 2 (Exact path geometry and portal coordinates).** *For every $m \in \{2, \dots, n - 1\}$:*
1. *$p_m$ is a bijection $\mathbb{Z}_n \to \{0, 1, \dots, n - 1\}$, and for every $x \in \mathbb{Z}_n$:*
   $$\big|p_m(f_a^{(m)}(x)) - p_m(x)\big| \le 1 \quad \text{and} \quad \big|p_m(f_b^{(m)}(x)) - p_m(x)\big| \le 1.$$
   *More precisely, writing $p_m^{-1}(r)$ for the unique $x$ with $p_m(x) = r$: for $0 \le r \le n - 2$, $p_m^{-1}(r)$ and $p_m^{-1}(r + 1)$ are swapped by $f_b^{(m)}$ if $m + r$ is even and by $f_a^{(m)}$ if $m + r$ is odd; while $r = 0$ and $r = n - 1$ are fixed by $f_a^{(m)}$ (if $m$ is even) or $f_b^{(m)}$ (if $m$ is odd).*
2. *Writing $A_m := 0$, $B_m := (2k + 1 - m) \bmod n$ (the two entry points from $x_{m - 1}, y_{m - 1}$ via Lemma 1(2)–(3)), $x_m := (1 - m) \bmod n$, and $y_m := 1$, their exact positions $(p_m(A_m), p_m(B_m), p_m(x_m), p_m(y_m))$ are:*
   $$\begin{cases}
   (m - 2,\; m - 1,\; 4k - m,\; 4k - 1 - m) & \text{if } m \text{ is even } (2 \le m \le 4k - 2),\\
   (2k - 2 + m,\; 2k - 1 + m,\; 2k - m,\; 2k - 1 - m) & \text{if } m \text{ is odd } (3 \le m \le 2k - 1),\\
   (0,\; 0,\; 4k - 1,\; 4k - 2) & \text{if } m = 2k + 1,\\
   (m - 2k - 2,\; m - 2k - 1,\; 6k - m,\; 6k - 1 - m) & \text{if } m \text{ is odd } (2k + 3 \le m \le 4k - 1).
   \end{cases}$$

*Proof.*
1. Clearly $t \mapsto p$ maps $0 \mapsto 0$, $\{1, \dots, 2k\} \mapsto \{1, 3, \dots, 4k - 1\}$, and $\{2k + 1, \dots, 4k - 1\} \mapsto \{2, 4, \dots, 4k - 2\}$, so $p_m$ is a bijection.
   - If $m$ is even: $u_m(f_a^{(m)}(x)) - u_{m,0} \equiv c_m - u_{m,0} - (u_m(x) - u_{m,0}) \equiv -t_m(x) \pmod n$ (since $2u_{m,0} = c_m$), so $f_a^{(m)}$ maps $t \mapsto (-t) \bmod n$; and $f_b^{(m)}$ maps $t \mapsto (1 - t) \bmod n$.
   - If $m$ is odd: $u_{m,0} - u_m(f_b^{(m)}(x)) \equiv u_{m,0} - (c_m + 1) + u_m(x) \equiv -t_m(x) \pmod n$ (since $2u_{m,0} \equiv c_m + 1$), so $f_b^{(m)}$ maps $t \mapsto (-t) \bmod n$; and $f_a^{(m)}$ maps $t \mapsto (1 - t) \bmod n$.
   In both cases, $t \mapsto (-t) \bmod n$ fixes $t = 0$ ($p = 0$) and $t = 2k$ ($p = 4k - 1$) and swaps $t \leftrightarrow n - t$ for $1 \le t \le 2k - 1$, i.e., swaps $p = 2t - 1 \leftrightarrow 2t$; while $t \mapsto (1 - t) \bmod n$ swaps $0 \leftrightarrow 1$ (i.e., $p = 0 \leftrightarrow 1$) and swaps $t \leftrightarrow n + 1 - t$ for $2 \le t \le 2k$ (i.e., $p = 2t - 1 \leftrightarrow 2t - 2$). Hence for $0 \le r \le n - 2$:
   - If $r$ is even, $r \leftrightarrow r + 1$ is performed by $t \mapsto (1 - t) \bmod n$ (i.e., $f_b^{(m)}$ for even $m$, $f_a^{(m)}$ for odd $m$).
   - If $r$ is odd, $r \leftrightarrow r + 1$ is performed by $t \mapsto (-t) \bmod n$ (i.e., $f_a^{(m)}$ for even $m$, $f_b^{(m)}$ for odd $m$).
   That is exactly $f_b^{(m)}$ when $m + r$ is even and $f_a^{(m)}$ when $m + r$ is odd!
2. Using $(2k - 1)^2 \equiv 1 \pmod{4k}$ and $(2k - 1)(2k) \equiv 2k \pmod{4k}$, we compute:
   $$u_m(A_m) = 0,\quad u_m(B_m) \equiv c_m + 1,\quad u_m(x_m) \equiv c_m + 2k + 1,\quad u_m(y_m) = 2k - 1 \pmod n.$$
   Substituting $c_m$ and $u_{m,0}$ directly yields:
   - **Even $m$ ($2 \le m \le 4k - 2$):** $u_{m,0} = \frac{m - 2}{2}$, $c_m \equiv m - 2$, so $(t_A, t_B, t_x, t_y) \equiv (n - \frac{m - 2}{2},\; \frac{m}{2},\; 2k + \frac{m}{2},\; 2k - \frac{m}{2}) \pmod n$ (with $t_A = 0$ if $m = 2$). Since $1 \le \frac{m}{2} \le 2k - 1$, applying the formula for $p_m$ gives $(m - 2,\; m - 1,\; 4k - m,\; 4k - 1 - m)$.
   - **Odd $m$ ($3 \le m \le 2k - 1$):** $u_{m,0} = k + \frac{m - 1}{2}$, $c_m + 1 \equiv 2k + m - 1$, $u_m(x_m) \equiv m - 1$, so $(t_A, t_B, t_x, t_y) \equiv (k + \frac{m - 1}{2},\; 3k - \frac{m - 1}{2},\; k - \frac{m - 1}{2},\; 3k + \frac{m + 1}{2}) \pmod n$. Here $t_A \in [k + 1, 2k - 1]$, $t_B \in [2k + 1, 3k - 1]$, $t_x \in [1, k - 1]$, and $t_y \in [3k + 2, 4k]$ (with $t_y \equiv 0 \pmod{4k}$ at the top endpoint $m = 2k - 1$ for every $k \ge 2$, giving $p_y = 0 = 2k - 1 - m$). Applying $p_m$ gives $(2k - 2 + m,\; 2k - 1 + m,\; 2k - m,\; 2k - 1 - m)$.
   - **$m = 2k + 1$:** $c_m + 1 \equiv 0$, $u_{m,0} = 0$, $u_m(x_m) \equiv 2k$, $u_m(y_m) = 2k - 1$, so $(t_A, t_B, t_x, t_y) = (0,\; 0,\; 2k,\; 2k + 1)$. Applying $p_m$ gives $(0,\; 0,\; 4k - 1,\; 4k - 2)$.
   - **Odd $m$ ($2k + 3 \le m \le 4k - 1$):** $u_{m,0} = \frac{m - 1}{2} - k \in [1, k - 1]$, $c_m + 1 \equiv m - 1 - 2k = 2u_{m,0}$, $u_m(x_m) \equiv m - 1$, so $(t_A, t_B, t_x, t_y) \equiv (u_{m,0},\; n - u_{m,0},\; 3k - \frac{m - 1}{2},\; k + \frac{m + 1}{2}) \pmod n$. Here $t_A \in [1, k - 1]$, $t_B \in [3k + 1, 4k - 1]$, $t_x \in [k + 1, 2k - 1]$, $t_y \in [2k + 1, 3k]$ (check $m = 4k - 1$: $t_y = 3k$, $t_x = k + 1$). Applying $p_m$ gives $(m - 2k - 2,\; m - 2k - 1,\; 6k - m,\; 6k - 1 - m)$. $\square$

---

## 4. Exact Lower Bound $\mathrm{rt}(\mathcal{M}_{4k}) \ge 8k^2 - 3$

Define the stage lengths $\Delta_m$ ($2 \le m \le n - 1$) and base potentials $D_m$ ($2 \le m \le n$):
$$\Delta_m := \begin{cases}
4k + 2 - 2m & (2 \le m \le 2k,\ m \text{ even}),\\
2m & (3 \le m \le 2k - 1,\ m \text{ odd}),\\
4k - 1 & (m = 2k + 1),\\
2m - 4k & (2k + 2 \le m \le 4k - 2,\ m \text{ even}),\\
8k + 2 - 2m & (2k + 3 \le m \le 4k - 1,\ m \text{ odd}),
\end{cases}$$
$$D_2 := 1, \qquad D_3 := 1 + (4k - 3) = 4k - 2, \qquad D_{m + 1} := D_m + \Delta_m \quad (3 \le m \le n - 1).$$
*(Note $\Delta_2 = 4k - 2$, so $D_3 = D_2 + \Delta_2 - 1$, while $D_{m+1} = D_m + \Delta_m$ for all $3 \le m \le n - 1$.)*

**Exact sum $D_n$:**
- $\sum_{j=2}^{k} (4k + 2 - 4j) = 2 + 6 + \dots + (4k - 6) = 2(k - 1)^2$;
- $\sum_{j=1}^{k-1} (4j + 2) = 6 + 10 + \dots + (4k - 2) = (k - 1)(2k + 2) = 2k^2 - 2$;
- $\Delta_{2k+1} = 4k - 1$;
- $\sum_{j=1}^{k-1} (4j) = 2k(k - 1) = 2k^2 - 2k$;
- $\sum_{j=1}^{k-1} (4k - 4j) = 2k(k - 1) = 2k^2 - 2k$.

Summing all terms with $D_3 = 4k - 2$:
$$D_n = (4k - 2) + 2(k - 1)^2 + (2k^2 - 2) + (4k - 1) + 2(2k^2 - 2k) = \mathbf{8k^2 - 3 = \frac{n^2 - 6}{2}}.$$

Now define $\phi : \mathcal{I} \setminus \{\emptyset\} \to \mathbb{Z}_{\ge 0}$ on **every** nonempty cyclic interval $C(x, m)$ by $\phi(C(x, 1)) := 0$, $\phi(Q) := D_n = 8k^2 - 3$, and for $2 \le m \le n - 1$ (writing $p := p_m(x)$ and $F_m := D_{m + 1}$ for $m \notin \{2k, n - 1\}$, $F_{2k} := D_{2k + 1} - 1$, $F_{n - 1} := D_n - 1$):
- **$m = 2$:** $\phi = 1$ if $p \le 1$; $\phi = p$ if $2 \le p \le n - 3$; $\phi = D_3$ if $p \ge n - 2$.
- **Even $m \in [4, 2k]$:** $\phi = D_m$ if $p \le m - 2$; $\phi = D_m + p - (m - 2)$ if $m - 2 \le p \le n - 1 - m$; $\phi = F_m$ if $p \ge n - m$.
- **Odd $m \in [3, 2k - 1]$:** $\phi = D_m$ if $p \ge 2k - 1 + m$; $\phi = D_m + (2k - 1 + m) - p$ if $2k - m \le p \le 2k - 1 + m$; $\phi = F_m$ if $p \le 2k - 1 - m$.
- **$m = 2k + 1$:** $\phi = D_m + p$ if $p \le n - 2$; $\phi = F_m$ if $p = n - 1$.
- **Even $m \in [2k + 2, 4k - 2]$:** $\phi = D_m$ if $p \ge m - 1$; $\phi = D_m + (m - 1) - p$ if $n - m \le p \le m - 1$; $\phi = F_m$ if $p \le n - 1 - m$.
- **Odd $m \in [2k + 3, 4k - 1]$:** $\phi = D_m$ if $p \le m - 2k - 2$; $\phi = D_m + p - (m - 2k - 2)$ if $m - 2k - 2 \le p \le 6k - 1 - m$; $\phi = F_m$ if $p \ge 6k - m$.

*(Note that in every one of the six cases, the active interval between the entry position and the exit door has length exactly $\Delta_m - 1$, so the value at the exit door equals $D_m + \Delta_m - 1 = D_{m+1} - 1$ [or $n - 3 = D_3 - 1$ at $m = 2$], while the entry side is clamped to $D_m$ [or $1$ at $m = 2$] and the far side behind the unreachable door is constant $F_m$.)*

**Lemma 3 ($1$-Lipschitz property).** *For every nonempty cyclic interval $C = C(x, m)$ ($1 \le m \le n - 1$) and every $\gamma \in \{\alpha, \beta\}$, either $\gamma(C) = \emptyset$ or $\phi(\gamma(C)) - \phi(C) \le 1$.*

*Proof.* By Lemmas 1 and 2, check all three types of transitions:
1. **Interior transitions ($x \notin \{x_m, y_m\}$):** Here $|p_m(x') - p_m(x)| \le 1$, and $x$ does not cross the exit door (which sits between the ramp and the $F_m$ region). On the clamped entry plateau, $\phi$ is constant (gain $0$); on the ramp, $\phi$ has slope $\pm 1$ (gain $\le 1$); on the $F_m$ plateau, $\phi$ is constant (gain $0$). Every interior edge between the exit door and the $F_m$ plateau lies at one of the two doors $\{x_m, y_m\}$ itself, so no interior transition jumps between the ramp and the $F_m$ plateau!
2. **Exit door transitions ($x = y_m$ when $\text{ramp}$ exits at $y_m$, or $x = x_m$ when $\text{ramp}$ exits at $x_m$):**
   - At the exit door, $\phi(C) = D_{m + 1} - 1$.
   - The **up-transition** lands at the entry point ($B_{m + 1}$ if exit was $y_m$, or $A_{m + 1}$ if exit was $x_m$) of level $m + 1$. Checking all five regime boundaries against Lemma 2(2):
     - $m = 2$ ($y_2 \to B_3$): $\phi(B_3) = D_3$ (since $p_3(B_3) = 2k + 2 \ge 2k - 1 + 3$); gain $D_3 - (D_3 - 1) = 1$.
     - Even $m \in [4, 2k - 2]$ ($y_m \to B_{m+1}$): $p_{m+1}(B_{m+1}) = 2k + m$ (the start of the $m+1$ ramp!), $\phi = D_{m+1}$; gain $1$.
     - $m = 2k$ ($y_{2k} \to B_{2k+1}$): $p_{2k+1}(B_{2k+1}) = 0$, $\phi = D_{2k+1}$; gain $1$.
     - Odd $m \in [3, 2k - 1]$ ($x_m \to A_{m+1}$): $p_{m+1}(A_{m+1}) = m - 1$ (the start of the $m+1$ ramp!), $\phi = D_{m+1}$; gain $1$.
     - $m = 2k + 1$ ($y_{2k+1} \to B_{2k+2}$): $p_{2k+2}(B_{2k+2}) = m = 2k + 1$ (the start of the $2k+2$ ramp!), $\phi = D_{2k+2}$; gain $1$.
     - Even $m \in [2k + 2, 4k - 2]$ ($x_m \to A_{m+1}$): $p_{m+1}(A_{m+1}) = (m + 1) - 2k - 2$ (the start of the $m+1$ ramp!), $\phi = D_{m+1}$; gain $1$.
     - Odd $m \in [2k + 3, 4k - 1]$ ($y_m \to B_{m+1}$): if $m < 4k - 1$, $p_{m+1}(B_{m+1}) = m$ (the start of the $m+1$ ramp!), $\phi = D_{m+1}$, gain $1$; if $m = 4k - 1$, lands at $Q$, $\phi = D_n$, gain $1$.
   - The **down-transition** lands at level $m - 1$ (for $m = 2$, level $1$ with $\phi = 0$, gain $\le 0$). For every $m \ge 3$, $\phi(C(x', m - 1)) \le \max(D_{m-1} + \Delta_{m-1} - 1, F_{m-1}) \le D_m \le D_{m+1} - 1 = \phi(C)$! (Since $D_m \le D_{m+1} - 1$ because $\Delta_m \ge 2$ for all $m \ge 2$, and $F_{m-1} \le D_m$ by definition!)
3. **Far door transitions (the other door, lying on the $F_m$ plateau):**
   - Here $\phi(C) = F_m$.
   - The **down-transition** lands on level $m - 1$, where every vertex has $\phi \le D_m \le F_m$ (gain $\le 0$).
   - The **up-transition** lands on level $m + 1$ at the *non-entry* port ($A_{m + 1}$ if far door was $x_m$, $B_{m + 1}$ if far door was $y_m$). By Lemma 2(2), in every case except $m = 2k$ and $m = n - 1$, that non-entry port is exactly $1$ step onto the ramp from the entry port, so $\phi(\text{target}) = D_{m+1} + 1 = F_m + 1$ (gain $1$)! At $m = 2k$, $A_{2k+1} = B_{2k+1}$ has $p = 0$, so $\phi(A_{2k+1}) = D_{2k+1} = F_{2k} + 1$ (gain $1$)! At $m = n - 1$, the target is $Q$, so $\phi(Q) = D_n = F_{n - 1} + 1$ (gain $1$)!
   - **Level $m = 1$:** $\phi(C(x, 1)) = 0$; $x_1 = 0$ maps via $\alpha$ to $C(0, 2)$ ($p_2 = 0$, $\phi = 1$, gain $1$) and via $\beta$ to $\emptyset$; $y_1 = 1$ maps via $\beta$ to $C(2k - 1, 2)$ ($p_2 = 1$, $\phi = 1$, gain $1$) and via $\alpha$ to $\emptyset$; all other $x \in [2, n - 1]$ stay at level $1$ (gain $0$). $\square$

*(Proof check for $m = 2$: $x_2 = n - 1$ has $p_2(x_2) = n - 2$ and $\phi = D_3$; its up-transition goes to $A_3$ with $p_3(A_3) = 2k + 1$, which is $1$ step onto the $m = 3$ ramp from $B_3$ ($p_3(B_3) = 2k + 2$), so $\phi(A_3) = D_3 + 1 = F_2 + 1$! And check $m = 2k + 1$: $x_{2k+1} = 2k$ has $p = n - 1$, $F_{2k+1} = D_{2k+2}$; its up-transition goes to $A_{2k+2}$ with $p = 2k = (m+1) - 2$, which is $1$ step onto the $m = 2k + 2$ ramp from $B_{2k+2}$ ($p = 2k + 1$), so $\phi(A_{2k+2}) = D_{2k+2} + 1 = F_{2k+1} + 1$! Every single case matches to the exact integer $1$!)*

**Proof of lower bound.** Let $w = \sigma_1 \cdots \sigma_L \in \{a, b\}^*$ be any reset word of $\mathcal{M}_{4k}$, mapping $Q$ to $\{q\}$. Set $S_0 := \{q\} = C(q, 1)$ and $S_t := \sigma_{L + 1 - t}^{-1}(S_{t - 1})$ for $1 \le t \le L$. Every $S_t$ is nonempty, and by Lemma 1 every $S_t$ is a cyclic interval with $S_L = Q$. By Lemma 3,
$$L \ge \sum_{t = 1}^{L} \big(\phi(S_t) - \phi(S_{t - 1})\big) = \phi(Q) - \phi(\{q\}) = 8k^2 - 3 = \frac{n^2 - 6}{2}. \qquad \square$$

---

## 5. Exact Upper Bound $\mathrm{rt}(\mathcal{M}_{4k}) \le 8k^2 - 3$ via $w_k$

Starting from $S_0 = \{1\} = C(1, 1)$, we trace the exact tight path of Lemma 2:
- **$m = 1 \to 2 \to 3$:** $\beta(\{1\}) = C(2k - 1, 2) = B_2$ ($p_2 = 1$); from $B_2$ ($r = 1$) to $y_2$ ($r = 4k - 3$), Lemma 2(1) applies $\alpha, \beta, \dots, \beta = (\alpha\beta)^{2k - 2}$, and exiting at $y_2$ applies $\beta$ to reach $B_3$:
  $$v_2 := \beta(\alpha\beta)^{2k - 2}\beta = (\beta\alpha)^{2k - 2}\beta\beta \qquad (\text{length } 4k - 2).$$
- **Odd $m = 2j + 1 \in [3, 2k - 1]$ ($1 \le j \le k - 1$):** from $B_{2j + 1}$ ($r = 2k + 2j$) down to $x_{2j + 1}$ ($r = 2k - 1 - 2j$), each step $r \to r - 1$ crosses $(r - 1, r)$, which uses $\beta$ when $m + (r - 1)$ is even and $\alpha$ when odd, giving $(\beta\alpha)^{2j}\beta$; exiting at $x_{2j + 1}$ applies $\alpha$ to reach $A_{2j + 2}$:
  $$v_{2j + 1} := (\beta\alpha)^{2j + 1} \qquad (\text{length } 4j + 2).$$
- **Even $m = 2j \in [4, 2k]$ ($2 \le j \le k$):** from $A_{2j}$ ($r = 2j - 2$) up to $y_{2j}$ ($r = 4k - 1 - 2j$), Lemma 2(1) gives $(\beta\alpha)^{2k - 2j}\beta$, and exiting at $y_{2j}$ applies $\beta$ to reach $B_{2j + 1}$:
  $$v_{2j} := (\beta\alpha)^{2k - 2j}\beta\beta \qquad (\text{length } 4k + 2 - 4j).$$
- **$m = 2k + 1$:** from $B_{2k + 1}$ ($r = 0$) up to $y_{2k + 1}$ ($r = 4k - 2$), Lemma 2(1) gives $(\alpha\beta)^{2k - 1}$, and exiting at $y_{2k + 1}$ applies $\beta$ to reach $B_{2k + 2}$:
  $$v_{2k + 1} := (\alpha\beta)^{2k - 1}\beta \qquad (\text{length } 4k - 1).$$
- **Even $m = 2k + 2j \in [2k + 2, 4k - 2]$ ($1 \le j \le k - 1$):** from $B_{2k + 2j}$ ($r = 2k + 2j - 1$) down to $x_{2k + 2j}$ ($r = 2k - 2j$), Lemma 2(1) gives $(\beta\alpha)^{2j - 1}\beta$, and exiting at $x_{2k + 2j}$ applies $\alpha$ to reach $A_{2k + 2j + 1}$:
  $$v_{2k + 2j} := (\beta\alpha)^{2j} \qquad (\text{length } 4j).$$
- **Odd $m = 2k + 2j + 1 \in [2k + 3, 4k - 1]$ ($1 \le j \le k - 1$):** from $A_{2k + 2j + 1}$ ($r = 2j - 1$) up to $y_{2k + 2j + 1}$ ($r = 4k - 2 - 2j$), Lemma 2(1) gives $(\beta\alpha)^{2k - 1 - 2j}\beta$, and exiting at $y_{2k + 2j + 1}$ applies $\beta$ to reach $B_{2k + 2j + 2}$ (or $Q$ for $j = k - 1$):
  $$v_{2k + 2j + 1} := (\beta\alpha)^{2k - 1 - 2j}\beta\beta \qquad (\text{length } 4k - 4j).$$

Concatenating all stages:
- For every $2 \le j \le k$: $v_{2j - 1} v_{2j} = (\beta\alpha)^{2j - 1} (\beta\alpha)^{2k - 2j}\beta\beta = (\beta\alpha)^{2k - 1}\beta\beta$ ($k - 1$ factors total).
- Combining the last of these $k - 1$ factors with $v_{2k + 1}$: $\big((\beta\alpha)^{2k - 1}\beta\beta\big)\big((\alpha\beta)^{2k - 1}\beta\big) = \big((\beta\alpha)^{2k - 1}\beta\big)\big((\beta\alpha)^{2k - 1}\beta\beta\big)$.
- For every $1 \le j \le k - 1$: $v_{2k + 2j} v_{2k + 2j + 1} = (\beta\alpha)^{2j} (\beta\alpha)^{2k - 1 - 2j}\beta\beta = (\beta\alpha)^{2k - 1}\beta\beta$ ($k - 1$ factors total).

Therefore the left-to-right backward operator word from $\{1\}$ to $Q$ is
$$V_k := v_2 \left(\prod_{j = 2}^{k} v_{2j - 1} v_{2j}\right) v_{2k + 1} \left(\prod_{j = 1}^{k - 1} v_{2k + 2j} v_{2k + 2j + 1}\right) = \big((\beta\alpha)^{2k - 2}\beta\beta\big)\big((\beta\alpha)^{2k - 1}\beta\beta\big)^{k - 2}\big((\beta\alpha)^{2k - 1}\beta\big)\big((\beta\alpha)^{2k - 1}\beta\beta\big)^k.$$
Reversing $V_k$ (sending $\beta\alpha \mapsto ab$, $\beta\beta \mapsto bb$, $\beta \mapsto b$) yields precisely
$$w_k := \big(bb(ab)^{2k - 1}\big)^k \, b(ab)^{2k - 1} \, \big(bb(ab)^{2k - 1}\big)^{k - 2} \, bb(ab)^{2k - 2},$$
of length $k(4k) + (4k - 1) + (k - 2)(4k) + (4k - 2) = 8k^2 - 3 = \frac{n^2 - 6}{2}$.

Since $V_k$ applied left-to-right carries $\{1\}$ through $B_2, B_3, A_4, \dots, A_{2k}, B_{2k+1}, B_{2k+2}, A_{2k+3}, \dots, A_{4k-1}$ to $Q$, we have $\delta^{-1}(\{1\}, w_k) = Q$, i.e., $\delta(Q, w_k) = \{1\}$. Combining Sections 4 and 5 gives $\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3 = \frac{n^2 - 6}{2} = \lfloor\frac{n^2 - 5}{2}\rfloor$ for every $k \ge 2$. $\square$

---

## 6. Verification

Run `.venv/bin/python -B -W error -u targets/volkov-2508.15655-binary-eulerian-even/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks:
1. Eulerianness ($\deg^- = \deg^+ = 2$), strong connectivity, and action of $ba$ and $(ba)^2$ for $k = 2..10$ ($n = 8..40$).
2. Lemma 1 (all $2n(n - 1)$ cyclic-interval preimages) for $k = 2..6$ ($n = 8..24$).
3. Lemma 2 (bijectivity, exact adjacency parity rule, and exact portal coordinates $(p_A, p_B, p_x, p_y)$) for $k = 2..12$ ($n = 8..48$).
4. Lemma 3 ($1$-Lipschitz inequality $\phi(\gamma(C)) - \phi(C) \le 1$ on all $2n(n - 1)$ cyclic-interval transitions) and $D_n = 8k^2 - 3 = \lfloor(n^2 - 5)/2\rfloor$ for $k = 2..12$ ($n = 8..48$).
5. Exact backward stage factorization $v_2, v_3, \dots, v_{4k - 1}$, exact identity $V_k^R = w_k$, and forward reset $\delta(Q, w_k) = \{1\}$ for $k = 2..15$ ($n = 8..60$).
6. Independent full power-automaton BFS confirming $\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3$ on $n = 8, 12, 16$ ($29, 69, 125$).
