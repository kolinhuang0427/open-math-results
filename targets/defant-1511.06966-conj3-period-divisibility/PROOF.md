# Proof of Defant's Conjecture `\ref{Conj3}` (`arXiv:1511.06966v4`, L382–384)

## Statement

From Colin Defant, *Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata* (`arXiv:1511.06966v4 [math.CO]`, v1 22 Nov 2015, v4 24 May 2018; *Discrete Mathematics* **341**(9):2367–2379, Sept 2018, `doi:10.1016/j.disc.2018.05.018`), Section 5, Conjecture `\ref{Conj3}` (L382–384), with standing assumption $n \ge 3$ (L73):

> Suppose $m$ is a power of $2$. If $F_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$. If $G_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$.

**Verdict: TRUE (proved unconditionally).** We prove the stronger statement that for every integer $n \ge 3$ and every integer $k \ge 0$, setting $m = 2^k$, both $F_{m,n}^{m(n-1)} = \mathrm{id}$ and $G_{m,n}^{m(n-1)} = \mathrm{id}$ on $(\mathbb{Z}/m\mathbb{Z})^n$.

---

## Proof

If $k = 0$ ($m = 1$), then $(\mathbb{Z}/1\mathbb{Z})^n$ is a singleton, so every orbit has period $r = 1 \mid (n - 1)$. Assume henceforth that $k \ge 1$ and $m = 2^k$.

### Step 1: Integer-matrix lift independent of $m$

Fix an integer $n \ge 3$. For any $\delta \in \{0, 1\}$, define the self-map $T_{\delta, \mathbb{Z}} \colon \mathbb{Z}^n \to \mathbb{Z}^n$ by applying the sequential local updates for $i = 1, 2, \dots, n$ in order: starting from $(y_1, \dots, y_n) := (x_1, \dots, x_n)$, replace
$$y_i \leftarrow \delta + y_{i-1} + y_i + y_{i+1} \qquad (\text{indices modulo } n).$$
Each local update is an affine bijection over $\mathbb{Z}$ (its inverse replaces $y_i \leftarrow y_i - y_{i-1} - y_{i+1} - \delta$), and reducing modulo any integer $m \ge 1$ gives precisely $F_{m,n}$ when $\delta = 0$ and $G_{m,n}$ when $\delta = 1$ (since each vertex $v_i$ of $C_n$ has neighbours $v_{i-1}, v_{i+1}$ mod $n$ and the update order is $\mathrm{id} = 1, 2, \dots, n$).

In particular, there exist a matrix $M \in \mathrm{GL}_n(\mathbb{Z})$ and a vector $c \in \mathbb{Z}^n$ (both independent of $m$) such that for all $x \in \mathbb{Z}^n$,
$$T_{0, \mathbb{Z}}(x) = M x, \qquad T_{1, \mathbb{Z}}(x) = M x + c.$$
Define the $(n+1) \times (n+1)$ integer matrix
$$\widetilde{M} = \begin{pmatrix} M & c \\ 0 & 1 \end{pmatrix} \in \mathrm{GL}_{n+1}(\mathbb{Z}).$$
For every integer $t \ge 0$, block multiplication gives
$$\widetilde{M}^t = \begin{pmatrix} M^t & c^{(t)} \\ 0 & 1 \end{pmatrix},$$
where $T_{0,\mathbb{Z}}^t(x) = M^t x$ and $T_{1,\mathbb{Z}}^t(x) = M^t x + c^{(t)}$ for all $x \in \mathbb{Z}^n$. Reducing modulo any $m \ge 1$, if $\widetilde{M}^t \equiv I_{n+1} \pmod m$, then $M^t \equiv I_n \pmod m$ and $c^{(t)} \equiv 0 \pmod m$, so both $F_{m,n}^t = \mathrm{id}$ and $G_{m,n}^t = \mathrm{id}$ on $(\mathbb{Z}/m\mathbb{Z})^n$.

### Step 2: Base case $m = 2$ ($\widetilde{M}^{2(n-1)} \equiv I_{n+1} \pmod 2$)

Fix $\delta \in \{0, 1\}$, and write $T_\delta \colon \mathbb{F}_2^n \to \mathbb{F}_2^n$ for $T_{\delta, \mathbb{Z}}$ reduced modulo $2$. All congruences and arithmetic in Step 2 are modulo $2$. Let $x = (x_0, x_1, \dots, x_{n-1}) \in \mathbb{F}_2^n$ (re-indexing coordinates as $0, 1, \dots, n-1$), and let $y = T_\delta(x)$. Set $s(x) := x_0 + x_{n-1} \pmod 2$.

**One-step formula.** Before step $j$ ($0 \le j \le n-1$), coordinates $0, \dots, j-1$ already hold $y_0, \dots, y_{j-1}$ while coordinates $j, \dots, n-1$ still hold $x_j, \dots, x_{n-1}$. Therefore:
- For $j = 0$: $y_0 = \delta + x_{n-1} + x_0 + x_1 = x_1 + s(x) + \delta$.
- By induction on $j \in \{1, \dots, n-3\}$: assuming $y_{j-1} = x_j + s(x) + j\delta$, we obtain
  $$y_j = \delta + y_{j-1} + x_j + x_{j+1} = \delta + (x_j + s(x) + j\delta) + x_j + x_{j+1} = x_{j+1} + s(x) + (j+1)\delta.$$
  (When $n = 3$, the induction step ($1 \le j \le n-3$) is vacuous, while $j = 0$ was already established above.)
- For $j = n - 2$: using $y_{n-3} = x_{n-2} + s(x) + (n-2)\delta$ and $s(x) = x_0 + x_{n-1}$,
  $$y_{n-2} = \delta + y_{n-3} + x_{n-2} + x_{n-1} = x_0 + (n-1)\delta.$$
- For $j = n - 1$: using $y_{n-2} = x_0 + (n-1)\delta$ and $y_0 = x_1 + x_0 + x_{n-1} + \delta$,
  $$y_{n-1} = \delta + y_{n-2} + x_{n-1} + y_0 = x_1 + (n-1)\delta.$$

Note that the new value of $s$ is
$$s(y) = y_0 + y_{n-1} = (x_1 + s(x) + \delta) + (x_1 + (n-1)\delta) = s(x) + n\delta \pmod 2.$$

**Exact $(n-1)$-step formula.** Write $x^{(t)} = T_\delta^t(x)$ and $s_t = s(x^{(t)}) = s_0 + t n \delta \pmod 2$, where $s_0 = s(x)$. On the first $n - 1$ coordinates $j \in \{0, 1, \dots, n-2\}$, the one-step formula reads
$$x^{(t+1)}_j = x^{(t)}_{(j+1) \bmod (n-1)} + c(j, t) \pmod 2,$$
where
$$c(j, t) = \begin{cases} s_t + (j+1)\delta & \text{if } 0 \le j \le n-3, \\ (n-1)\delta & \text{if } j = n-2. \end{cases}$$
Iterating $n - 1$ times for any fixed $k \in \{0, 1, \dots, n-2\}$ yields
$$x^{(n-1)}_k = x^{(0)}_{k + (n-1) \bmod (n-1)} + \sum_{t=0}^{n-2} c\big((k + n - 2 - t) \bmod (n-1),\; t\big) = x_k + \sum_{j=0}^{n-2} c(j, t_j) \pmod 2,$$
where as $j = (k + n - 2 - t) \bmod (n-1)$ ranges over $\{0, 1, \dots, n-2\}$ bijectively, $t_j \in \{0, 1, \dots, n-2\}$ is the unique residue satisfying $t_j \equiv k - 1 - j \pmod{n-1}$.

Evaluate the three parts of $\sum_{j=0}^{n-2} c(j, t_j) \pmod 2$ separately:
1. *Term $s_0$:* appears once for each $j \in \{0, \dots, n-3\}$, giving $(n-2) s_0 \equiv n s_0 \pmod 2$.
2. *Term $(j+1)\delta$:* for $j = n-2$, $(j+1)\delta = (n-1)\delta$, so these combine over all $0 \le j \le n-2$ to give
   $$\delta \sum_{j=0}^{n-2} (j+1) = \delta \frac{(n-1)n}{2} \pmod 2,$$
   which equals $0$ when $n \equiv 0, 1 \pmod 4$ and $\delta$ when $n \equiv 2, 3 \pmod 4$.
3. *Term $t_j n \delta$ (summed over $0 \le j \le n-3$):*
   - If $n$ is **even**, then $n \equiv 0 \pmod 2$, so this sum is $0$.
   - If $n$ is **odd**, then $n \equiv 1 \pmod 2$ and $n - 1$ is even, so $t_j \equiv k - 1 - j \pmod 2$. Hence the sum is
     $$\delta \sum_{j=0}^{n-3} (k - 1 - j) = \delta \left( (n-2)(k-1) - \frac{(n-3)(n-2)}{2} \right) \pmod 2.$$
     Since $n - 2$ is odd, $(n-2)(k-1) \equiv k - 1 \pmod 2$, and $\frac{(n-3)(n-2)}{2} \equiv \frac{n-3}{2} \pmod 2$, which is $1$ when $n \equiv 1 \pmod 4$ and $0$ when $n \equiv 3 \pmod 4$. Thus this sum equals $k\delta$ when $n \equiv 1 \pmod 4$ and $(k+1)\delta$ when $n \equiv 3 \pmod 4$.

Adding parts (1), (2), and (3) modulo $2$ gives, for every $k \in \{0, 1, \dots, n-2\}$:
$$x^{(n-1)}_k = \begin{cases} x_k & \text{if } n \equiv 0 \pmod 4, \\ x_k + \delta & \text{if } n \equiv 2 \pmod 4, \\ x_k + s_0 + (k \bmod 2)\delta & \text{if } n \equiv 1 \text{ or } 3 \pmod 4. \end{cases}$$
For the final coordinate $k = n - 1$, observe that $s_{n-1} = s_0 + (n-1)n\delta \equiv s_0 \pmod 2$ (as $(n-1)n$ is always even). Hence
$$x^{(n-1)}_{n-1} = x^{(n-1)}_0 + s_{n-1} = x^{(n-1)}_0 + x_0 + x_{n-1} = x_{n-1} + (x^{(n-1)}_0 + x_0) \pmod 2.$$
Since $n - 1$ is even whenever $n$ is odd, we have $((n-1) \bmod 2) = 0 = (0 \bmod 2)$ in the odd case, so the displayed formula for $x^{(n-1)}_k$ holds for **all** $k \in \{0, 1, \dots, n-1\}$.

**Consequence: $T_\delta^{2(n-1)} = \mathrm{id}$.** Set $v := x^{(n-1)} + x \in \mathbb{F}_2^n$. In every residue class of $n \bmod 4$, $v$ depends only on $(n, \delta, s_0)$ and satisfies $v_0 + v_{n-1} = 0$ (for $n \equiv 0$: $0+0=0$; for $n \equiv 2$: $\delta+\delta=0$; for $n \equiv 1,3$: $(s_0 + 0) + (s_0 + 0) = 0$). Therefore $s(x^{(n-1)}) = s(x) + (v_0 + v_{n-1}) = s_0$, so applying $T_\delta^{n-1}$ a second time adds the exact same vector $v$:
$$T_\delta^{2(n-1)}(x) = (x + v) + v = x \pmod 2 \qquad \forall\, x \in \mathbb{F}_2^n,\; \forall\, \delta \in \{0, 1\}.$$

Applying this with $\delta = 0$ to each standard basis vector $e_j$ ($j = 1, \dots, n$) gives $M^{2(n-1)} \equiv I_n \pmod 2$; applying this with $\delta = 1$ to $x = 0$ gives $c^{(2(n-1))} \equiv 0 \pmod 2$. Therefore
$$\widetilde{M}^{2(n-1)} \equiv I_{n+1} \pmod 2.$$

### Step 3: Inductive binomial lift from $m = 2^k$ to $m = 2^{k+1}$

**Claim.** For every integer $k \ge 1$,
$$\widetilde{M}^{2^k (n-1)} \equiv I_{n+1} \pmod{2^k}.$$

*Proof.* The base case $k = 1$ is Step 2. For the inductive step, assume $\widetilde{M}^{2^k(n-1)} \equiv I_{n+1} \pmod{2^k}$ for some $k \ge 1$. Then there exists an integer matrix $B \in \mathbb{Z}^{(n+1)\times(n+1)}$ such that $\widetilde{M}^{2^k(n-1)} = I_{n+1} + 2^k B$. Squaring both sides gives
$$\widetilde{M}^{2^{k+1}(n-1)} = (I_{n+1} + 2^k B)^2 = I_{n+1} + 2^{k+1} B + 2^{2k} B^2.$$
Because $k \ge 1$, we have $2k \ge k + 1$, so $2^{k+1} \mid 2^{2k}$. Thus every entry of $2^{k+1} B + 2^{2k} B^2$ is divisible by $2^{k+1}$, yielding
$$\widetilde{M}^{2^{k+1}(n-1)} \equiv I_{n+1} \pmod{2^{k+1}}.$$
This completes the induction. $\square$

### Step 4: Period divisibility

Let $m = 2^k$ with $k \ge 1$. By Steps 1 and 3, $\widetilde{M}^{m(n-1)} \equiv I_{n+1} \pmod m$, so both $F_{m,n}^{m(n-1)} = \mathrm{id}$ and $G_{m,n}^{m(n-1)} = \mathrm{id}$ on $(\mathbb{Z}/m\mathbb{Z})^n$. If $x \in (\mathbb{Z}/m\mathbb{Z})^n$ is a periodic point of $T \in \{F_{m,n}, G_{m,n}\}$ of period $r$ (so $T^r(x) = x$ and $T^s(x) \ne x$ for all $1 \le s < r$), divide $m(n-1) = q r + s$ with $0 \le s < r$. Then
$$x = T^{m(n-1)}(x) = T^s\big(T^{qr}(x)\big) = T^s(x),$$
which forces $s = 0$ by minimality of $r$. Hence $r \mid m(n-1)$. $\square$

---

## Scope Note

This proves Conjecture `\ref{Conj3}` of `arXiv:1511.06966v4` (L382–384) completely and unconditionally (for all integers $n \ge 3$ and all powers of two $m = 2^k$, $k \ge 0$). It does **not** claim Conjecture `\ref{Conj1}` (orbit-restrictedness) or Conjecture `\ref{Conj2}` (note: the literal wording of `\ref{Conj2}` fails vacuously when $|\mathrm{Per}_1(G_{m,n}^r)| = 0$, e.g. $G_{2,3}^1$, though for nonempty fixed-point sets it follows from CRT and $p$-group/coset order — left outside this target to avoid any vacuous-convention ambiguity).
