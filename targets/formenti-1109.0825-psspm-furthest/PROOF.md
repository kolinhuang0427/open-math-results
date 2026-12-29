# Disproof of the Formenti–Pham–Phan–Tran $\frac{11}{8}$ Conjecture for $\mathrm{PSSPM}(n)$

**Theorem.** Let $d(n)$ be the maximum index $j \ge 0$ such that $c_j > 0$ in a fixed point $c$ of the parallel symmetric sandpile model $\mathrm{PSSPM}(n)$ started from the single column $c_0(0) = n$ (with $c_i(0) = 0$ for $i \neq 0$). Then for all integers $n \ge N_0 := 10^{80}$,
$$\frac{d(n)}{\sqrt{n}} > 1.375009 > \frac{11}{8} = 1.375.$$
In particular, $\liminf_{n \to \infty} \frac{d(n)}{\sqrt{n}} \ge 1.3750095 > \frac{11}{8}$, disproving the conjecture $\frac{d(n)}{\sqrt{n}} \sim \frac{11}{8}$ of Formenti, Pham, Phan, and Tran (*Theor. Comput. Sci.* **533**:1–14, 2014; `arXiv:1109.0825v2`, Section 4), both for all $n$ and along the subsequence $n = (8k+4)^2$.

> **Heuristic origin of the exact constant.** Under the $\mathcal{R}$-always rule, $\mathrm{PSSPM}(n)$ splits into Phase 1 (pure one-sided $\mathrm{PSPM}(n)$ on $\mathbb{Z}_{\ge 0}$ until $c_0 - c_1 \le 1$, reaching the self-similar profile $c_1(y) = H_0 - 2y$ on $[0, \alpha]$, $\beta - y$ on $[\alpha, \beta]$ with $\alpha = \sqrt{1 - 1/\sqrt{2}}$, $\beta = \sqrt{1 + 1/\sqrt{2}}$, $H_0 = \alpha + \beta = \sqrt{2 + \sqrt{2}}$) and Phase 2 (a self-similar depletion wave $(u, v, w)$ expanding from $x = 0$ with $w(w-v) = 1$, $(v-u)(2v+w) = 1$, $u(u+2v+w) = 1$, pushing the right slope-$1$ tail outward until $w\sqrt{\tau}$ collides with the shrinking slope-$2$ edge $a(\tau) = H_0 - b(\tau)$). The resulting collision point is
> $$b_1 = \frac{H_0(y - 1) + \sqrt{y\bigl((2 - \sqrt{2})y + \sqrt{2}\bigr)}}{2y - 1} = 1.375009943883953475879\ldots > \frac{11}{8},$$
> where $y = w^2$ is the unique root $> 1$ of $36y^4 - 135y^3 + 162y^2 - 76y + 12 = 0$. The gap $b_1 - \frac{11}{8} \approx 9.94 \times 10^{-6}$ is invisible for $n \le 10^9$ (requiring $\sqrt{n} \gtrsim 10^5$ to exceed $1$ grain).
>
> Our rigorous proof below requires **no PDE theory**, **no homogenization**, **no upper-bound tracking of peak choices**, and **no external citations**: it constructs explicit perturbed piecewise-quadratic barriers $F_1, F_2$ strictly below the exact tail-sum evolution and verifies every step by elementary discrete monotonicity and four explicit exact traveling waves.

---

## 1. Tail-Sum Operator and Monotone Lower Bound

Consider the deterministic $\mathcal{R}$-always execution $(c(t))_{t \ge 0}$ of $\mathrm{PSSPM}(n)$: starting from $c_0(0) = n$ and $c_i(0) = 0$ for $i \neq 0$, at each step $t \to t+1$, every column $i \in \mathbb{Z}$ sends:
- one grain to $i+1$ if $c_i(t) - c_{i+1}(t) \ge 2$;
- otherwise, one grain to $i-1$ if $c_i(t) - c_{i-1}(t) \ge 2$;
- otherwise, no grain.

Because this is a valid $\mathrm{PSSPM}(n)$ execution terminating at some fixed point $c(t_{\mathrm{end}})$ (indeed, for the potential $\Phi(c) := \sum_{i \in \mathbb{Z}} c_i^2$, letting $r_i \in \{0, 1, 2\}$ and $s_i \in \{0, 1\}$ be the in- and out-flow at column $i$ across $E$ active moves, $\Phi(c') - \Phi(c) = \sum_i (r_i - s_i)^2 + 2\sum_{u \to v}(c_v - c_u) \le \sum_i (r_i^2 + s_i^2) - 4E \le \sum_i (2r_i + s_i) - 4E = -E$, and since $\Phi(c) \equiv n \pmod 2$, $\Phi$ drops by at least $2$ at every non-stationary step, terminating in at most $n^2/2$ steps; cf. `arXiv:1207.0654`, proof of Theorem 1), proving $c_j(t_{\mathrm{end}}) > 0$ for some $j$ immediately implies $d(n) \ge j$ (regardless of whether one cites Perrot–Phan–Pham's theorem that $c(t_{\mathrm{end}})$ is the rightmost fixed point $\pi^{\mathcal{R}}(n)$). We pad the sequence by setting $c(t) := c(t_{\mathrm{end}})$ for all $t > t_{\mathrm{end}}$, so $0 \le c_i(t)$ and $\sum_{i \in \mathbb{Z}} c_i(t) = n$ hold for all $t \ge 0$, and $S(i, t+1) = S(i, t) = \mathcal{T}(S(\cdot, t))_i$ holds for all $t \ge t_{\mathrm{end}}$.

Define the **tail sum** $S(i, t) := \sum_{j \ge i} c_j(t)$ for $i \in \mathbb{Z}$, $t \ge 0$. Notice $c_{i-1}(t) - c_i(t) = \Delta^2 S(i, t)$, where
$$\Delta^2 S_i := S_{i-1} - 2S_i + S_{i+1}.$$
Define $\psi : \mathbb{Z} \to \{-1, 0, 1\}$ by $\psi(d) := \mathbf{1}[d \ge 2] - \mathbf{1}[d \le -2]$, and define the symmetric operator $\mathcal{T} : \mathbb{Z}^{\mathbb{Z}} \to \mathbb{Z}^{\mathbb{Z}}$ by
$$\mathcal{T}(S)_i := S_i + \psi(\Delta^2 S_i).$$

**Lemma 1 (Monotonicity, Lower Bound, and Boundary Bounds).**
1. *(Monotonicity)* If $S, \tilde{S} \in \mathbb{Z}^{\mathbb{Z}}$ satisfy $S_i \le \tilde{S}_i$ for all $i \in \mathbb{Z}$ (in fact, at $\{i-1, i, i+1\}$), then $\mathcal{T}(S)_i \le \mathcal{T}(\tilde{S})_i$.
2. *(Global lower bound)* Under the $\mathcal{R}$-always rule, for all $i \in \mathbb{Z}$ and all $t \ge 0$,
   $$S(i, t+1) \ge \mathcal{T}(S(\cdot, t))_i, \qquad S(i, t+1) \ge S(i, t) - 1, \qquad 0 \le S(i, t) \le n.$$
3. *(Phase 1 exact boundary)* Let $t_1 := \lfloor n - \sqrt{6n} - 5 \rfloor$. For all $0 \le t \le t_1$, we have $c_j(t) = 0$ for all $j < 0$, $c_0(t) = n - t$, $c_0(t) \ge c_1(t) + 2$, and $S(0, t) = n$.
4. *(Phase 2 left boundary)* For all $\tau \ge 0$, $S(0, t_1 + \tau) \ge n - \tau$.
5. *(Fixed-point stability)* For any integers $h \ge 1$ and $r$, the pyramid $c_P(i) := \max(0, h - |i - (r - h)|)$ has tail sum $S_P(i) := \sum_{j \ge i} c_P(j)$ satisfying $\mathcal{T}(S_P) = S_P$, $S_P(i) = h^2$ for $i \le r - 2h$, $S_P(i) = 0$ for $i \ge r$, and $S_P(r - 1) = 1$.

*Proof.*
1. The function $\psi(d)$ is non-decreasing in $d$, so $\mathcal{T}(S)_i$ is non-decreasing in $S_{i-1}$ and $S_{i+1}$. Increasing $S_i$ by $1$ decreases $d = \Delta^2 S_i$ by $2$. For every $d \in \mathbb{Z}$, $\psi(d) - \psi(d - 2) \le 1$ (check: $\psi(d) = 1 \implies d \ge 2 \implies d - 2 \ge 0 \implies \psi(d - 2) \ge 0$; $\psi(d) = 0 \implies \psi(d - 2) \ge -1$; $\psi(d) = -1 \implies \psi(d - 2) = -1$). Hence $\mathcal{T}(S)_i$ is non-decreasing in $S_i$ as well.
2. In step $t \to t+1$, the only grains crossing between $\{j < i\}$ and $\{j \ge i\}$ are: at most one grain moving $i - 1 \to i$, which occurs iff $c_{i-1}(t) - c_i(t) \ge 2$ (i.e., $\Delta^2 S(i, t) \ge 2$); and at most one grain moving $i \to i - 1$, which occurs iff $c_i(t) - c_{i-1}(t) \ge 2$ (i.e., $\Delta^2 S(i, t) \le -2$) **and** $c_i(t) - c_{i+1}(t) \le 1$. Thus
   $$S(i, t+1) = S(i, t) + \mathbf{1}[\Delta^2 S(i, t) \ge 2] - \mathbf{1}[\Delta^2 S(i, t) \le -2 \;\wedge\; c_i(t) - c_{i+1}(t) \le 1] \ge S(i, t) + \psi(\Delta^2 S(i, t)).$$
   The second term is in $\{-1, 0\}$, giving $S(i, t+1) \ge S(i, t) - 1$; non-negativity and total mass $n$ give $0 \le S(i, t) \le n$.
3. We prove by induction on $t \in [0, t_1]$ that $c_j(t) = 0$ for $j < 0$, $c_0(t) = n - t$, and $0 \le d_i(t) := c_i(t) - c_{i+1}(t) \le 3$ for all $i \ge 1$. For $t = 0$ this is trivial ($d_i(0) = 0$ for $i \ge 1$). Assume it holds at $t < t_1$. First deduce $c_1(t) \le \sqrt{6n} + 3$: let $q := \lfloor (c_1(t) - 1)/3 \rfloor$ (if $c_1(t) \ge 1$; otherwise $c_1(t) = 0$ is trivial) and write $c_1(t) = 3q + \rho$ with $\rho \in \{1, 2, 3\}$. Since $d_i(t) \le 3$, we have $c_{1+j}(t) \ge c_1(t) - 3j$ for $0 \le j \le q$, so
   $$n \ge \sum_{j=0}^{q} (c_1(t) - 3j) = (q + 1)\Bigl(\rho + \frac{3q}{2}\Bigr) \ge \frac{(q + 1)(3q + 2)}{2} = \frac{9q^2 + 15q + 6}{6} \ge \frac{3q(3q + 3)}{6} = \frac{(3q + 3)(3q)}{6} \ge \frac{c_1(t)(c_1(t) - 3)}{6}.$$
   Since $(c_1(t) - 3)^2 \le c_1(t)(c_1(t) - 3)$ for $c_1(t) \ge 3$ (and $c_1(t) \le 3 \le \sqrt{6n} + 3$ otherwise), we get $c_1(t) \le \sqrt{6n} + 3$. Since $t < t_1 = \lfloor n - \sqrt{6n} - 5 \rfloor$, we have $c_0(t) = n - t > \sqrt{6n} + 5 \ge c_1(t) + 2$, so column $0$ fires **right** (and not left, under the $\mathcal{R}$-always rule). Since $d_i(t) \ge 0$ for all $i \ge 1$, no column $i \ge 1$ can fire left, and no column $j < 0$ is non-empty, so $c_j(t+1) = 0$ for $j < 0$, $c_0(t+1) = c_0(t) - 1 = n - (t+1)$, and $S(0, t+1) = n$. Moreover, for every $i \ge 1$, the difference evolves by
   $$d_i(t+1) = d_i(t) + \mathbf{1}[d_{i-1}(t) \ge 2] - 2\mathbf{1}[d_i(t) \ge 2] + \mathbf{1}[d_{i+1}(t) \ge 2]$$
   (using $d_0(t) \ge 2$). If $d_i(t) \in \{0, 1\}$, then $d_i(t+1) \in [0, 3]$; if $d_i(t) \in \{2, 3\}$, then $d_i(t+1) = (d_i(t) - 2) + \mathbf{1}[d_{i-1}(t) \ge 2] + \mathbf{1}[d_{i+1}(t) \ge 2] \in [0, 3]$. This completes the induction. (Note $t_1 \ge n/2$ for all $n \ge 10^{80}$.)
4. By (2) and (3), $S(0, t_1 + \tau) \ge S(0, t_1) - \tau = n - \tau$ for all $\tau \ge 0$.
5. For every $i \in \mathbb{Z}$, $|\Delta^2 S_P(i)| = |c_P(i-1) - c_P(i)| \le 1$, so $\psi(\Delta^2 S_P(i)) = 0$ and $\mathcal{T}(S_P) = S_P$. The support of $c_P$ is $\{r - 2h + 1, \dots, r - 1\}$, with $c_P(r - 1) = 1$, $c_P(r) = 0$, and total mass $\sum_{k=1}^{h-1} k + h + \sum_{k=1}^{h-1} k = h^2$. $\square$

---

## 2. Universal Quadratic Barrier Lemma

**Lemma 2 (Four Exact Waves).** For any integers $i_0, K, C \in \mathbb{Z}$, writing $j = i - i_0$, each of the following four functions $W : \mathbb{Z} \times \mathbb{Z}_{\ge 0} \to \mathbb{Z}$ satisfies $W(i, \tau + 1) = \mathcal{T}(W(\cdot, \tau))_i$ identically for all $i \in \mathbb{Z}$ and $\tau \ge 0$:
1. $W_2^-(i, \tau) := j(j - 1) + K j + \tau - C$ (rate $J = +1$).
2. $W_1^-(i, \tau) := \frac{j(j - 1)}{2} + K j + \left\lfloor \frac{\tau - j}{2} \right\rfloor - C$ (rate $J = +\frac{1}{2}$).
3. $W_0^+(i, \tau) := -\frac{j(j - 1)}{2} + K j - C$ (rate $J = 0$).
4. $W_2^+(i, \tau) := -j(j - 1) + K j - \tau + \left\lfloor \frac{\tau + j}{2} \right\rfloor - C$ (rate $J = -\frac{1}{2}$).

*Proof.* Linear terms $K j$ and constants $-C$ are annihilated by $\Delta^2$.
- (1) $\Delta^2(j(j-1)) = 2$, so $\psi(2) = +1 = W_2^-(i, \tau+1) - W_2^-(i, \tau)$.
- (2) Set $a := \lfloor \frac{\tau - j + 1}{2} \rfloor - \lfloor \frac{\tau - j}{2} \rfloor \in \{0, 1\}$ and $b := \lfloor \frac{\tau - j}{2} \rfloor - \lfloor \frac{\tau - j - 1}{2} \rfloor \in \{0, 1\}$. Since $a + b = \lfloor \frac{\tau - j + 1}{2} \rfloor - \lfloor \frac{\tau - j - 1}{2} \rfloor = 1$, we have $(a, b) \in \{(1, 0), (0, 1)\}$. For $f(j) := \lfloor \frac{\tau - j}{2} \rfloor$, we have $f(j-1) - f(j) = a$ and $f(j) - f(j+1) = b$, so $\Delta^2 W_1^-(i, \tau) = 1 + a - b \in \{0, 2\}$, which equals $2$ iff $a = 1$ (and is never $\le -2$). Meanwhile $W_1^-(i, \tau+1) - W_1^-(i, \tau) = a$. Exact match.
- (3) $\Delta^2(-\frac{j(j-1)}{2}) = -1$, so $\psi(-1) = 0 = W_0^+(i, \tau+1) - W_0^+(i, \tau)$.
- (4) Set $a := \lfloor \frac{\tau + j + 1}{2} \rfloor - \lfloor \frac{\tau + j}{2} \rfloor \in \{0, 1\}$ and $b := \lfloor \frac{\tau + j}{2} \rfloor - \lfloor \frac{\tau + j - 1}{2} \rfloor \in \{0, 1\}$. Again $a + b = 1$, so $(a, b) \in \{(1, 0), (0, 1)\}$. For $f(j) := \lfloor \frac{\tau + j}{2} \rfloor$, we have $\Delta^2 f(j) = (f(j+1) - f(j)) - (f(j) - f(j-1)) = a - b$, so $\Delta^2 W_2^+(i, \tau) = -2 + a - b \in \{-3, -1\}$, which equals $-3$ ($\psi = -1$) when $(a, b) = (0, 1)$ and $-1$ ($\psi = 0$) when $(a, b) = (1, 0)$. Both match $W_2^+(i, \tau + 1) - W_2^+(i, \tau) = -1 + a$. $\square$

**Lemma 3 (Universal Quadratic Barrier).** Fix $\gamma = \eta := 10^{-7}$, $C := \lceil 2/\gamma \rceil + 2 = 20{,}000{,}002$, and the even integer
$$L := \left\lceil \frac{2}{\eta}(C + 2) \right\rceil = 400{,}000{,}080{,}000{,}000.$$
Let $(\kappa, J) \in \{(2 + \gamma, 1),\; (1 + \gamma, \frac{1}{2}),\; (-1 + \gamma, 0),\; (-2 + \gamma, -\frac{1}{2})\}$, and for any $i_0 \in \mathbb{Z}$, $M \in \mathbb{R}$, and $\theta \in \mathbb{R}$, let $W_M(i, \tau) := \lfloor M \rfloor + W(i, \tau) \in \mathbb{Z}$ be the **integer-shifted** wave obtained from the corresponding wave $W$ of Lemma 2 with $K = \lfloor \theta \rfloor$ and the above constant $C$ (equivalently, replacing Lemma 2's integer constant $C$ by $C - \lfloor M \rfloor$; thus $W_M : \mathbb{Z} \times \mathbb{Z}_{\ge 0} \to \mathbb{Z}$ still satisfies $W_M(i, \tau + 1) = \mathcal{T}(W_M(\cdot, \tau))_i$ identically). Then:
1. *(Initial domination)* For every $i \in \mathbb{Z}$ (with $j = i - i_0$),
   $$W_M(i, 0) \le M + \theta j + \frac{\kappa}{2} j^2.$$
2. *(Gain at center after $L$ steps)* $W_M(i_0, L) = \lfloor M \rfloor + J L - C > M + J L - C - 1$, and hence
   $$W_M(i_0, L) - \Bigl(M + \Bigl(J - \frac{\eta}{2}\Bigr) L\Bigr) > \frac{\eta}{2} L - C - 1 = 1 > 0.$$
3. *(Left-edge control for $W_{2,M}^-$ and $W_{2,M}^+$)* For all $\tau \in [0, L]$ and $i \in \mathbb{Z}$:
   - For $W_{2,M}^-$: $W_{2,M}^-(i, \tau) = W_{2,M}^-(i, 0) + \tau \le W_{2,M}^-(i, 0) + L$.
   - For $W_{2,M}^+$: $W_{2,M}^+(i, \tau) \le W_{2,M}^+(i, 0)$ (since $-\tau + \lfloor \frac{\tau + j}{2} \rfloor - \lfloor \frac{j}{2} \rfloor \le -\tau + \lceil \frac{\tau}{2} \rceil \le 0$).

*Proof.* Set $r := \theta - \lfloor \theta \rfloor \in [0, 1)$. Since $\lfloor M \rfloor \le M$, we have $W_M(i, 0) \le M + W(i, 0)$, so for (1) it suffices to bound $\Delta(j) := \theta j + \frac{\kappa}{2} j^2 - (W(i_0 + j, 0) + C)$. Using $\lfloor x \rfloor \le x$ and the elementary inequality $\frac{\gamma}{2} j^2 + c j \ge -\frac{c^2}{2\gamma}$ for all $j, c \in \mathbb{R}$:
1. For $(2+\gamma, 1)$: $\Delta(j) = \frac{\gamma}{2} j^2 + (r + 1) j \ge -\frac{(r+1)^2}{2\gamma} \ge -\frac{2}{\gamma} > -C$.
2. For $(1+\gamma, \frac{1}{2})$: $\Delta(j) = \frac{\gamma}{2} j^2 + (r + \frac{1}{2}) j - \lfloor -\frac{j}{2} \rfloor \ge \frac{\gamma}{2} j^2 + (r + 1) j \ge -\frac{2}{\gamma} > -C$.
   (Check for $j < 0$: since $\lfloor -j/2 \rfloor \le -j/2$, we have $-\lfloor -j/2 \rfloor \ge +j/2$, valid for **all** $j \in \mathbb{Z}$!)
3. For $(-1+\gamma, 0)$: $\Delta(j) = \frac{\gamma}{2} j^2 + (r - \frac{1}{2}) j \ge -\frac{(r - 1/2)^2}{2\gamma} \ge -\frac{1}{8\gamma} > -C$.
4. For $(-2+\gamma, -\frac{1}{2})$: $\Delta(j) = \frac{\gamma}{2} j^2 + (r - 1) j - \lfloor \frac{j}{2} \rfloor \ge \frac{\gamma}{2} j^2 + (r - \frac{3}{2}) j \ge -\frac{(r - 3/2)^2}{2\gamma} \ge -\frac{9}{8\gamma} > -C$.
   (Again $-\lfloor j/2 \rfloor \ge -j/2$ holds for **all** $j \in \mathbb{Z}$!)

Thus $\Delta(j) + C \ge 0$ in all four cases, proving (1). Part (2) follows immediately from $j = 0$, $\lfloor M \rfloor > M - 1$, and the fact that $L$ is even ($\lfloor L/2 \rfloor = L/2$), giving $W_M(i_0, L) = \lfloor M \rfloor + J L - C > M + J L - C - 1$ in all four cases and $\frac{\eta}{2} L - C - 1 = 20{,}000{,}004 - 20{,}000{,}002 - 1 = 1 > 0$. Part (3) is immediate: for $W_{2,M}^+$, $\lfloor \frac{\tau + j}{2} \rfloor - \lfloor \frac{j}{2} \rfloor \le \lceil \frac{\tau}{2} \rceil \le \tau$ for all integers $\tau \ge 0, j \in \mathbb{Z}$ (check $\tau = 0$: $0 \le 0$; $\tau = 1$: $\le 1$; $\tau \ge 2$: $\frac{\tau + 1}{2} \le \tau$). $\square$

**Corollary 4 (Local Block Propagation).** Suppose $(S(i, t))_{i \ge 0, t \ge t_a}$ satisfies $S(i, t+1) \ge \mathcal{T}(S(\cdot, t))_i$ for all $i \ge 1$ and $S(i, t) \ge 0$ for all $i \ge 0$. Suppose $F : [0, \infty) \times [t_a, t_a + L] \to [0, \infty)$ is continuous in $(x, t)$, with $F(\cdot, t_a)$ being $C^1$ and piecewise quadratic on an interval $I = [\max(0, i_0 - L),\, i_0 + L]$ satisfying $F_{xx}(x, t_a) \ge \kappa$ on every open piece of $I$ for one of the four pairs $(\kappa, J)$ in Lemma 3. Let $m := \min_{i \ge 0}(S(i, t_a) - F(i, t_a))$. If
1. $F(i_0, t_a + L) - F(i_0, t_a) \le \bigl(J - \frac{\eta}{2}\bigr) L$, and
2. (when $i_0 < L$) $m \le -2L$ and either (a) the wave is $W_2^-$ and $S(0, t) \ge F(0, t) \ge F(0, t_a) - L$ for all $t \in [t_a, t_a + L]$, or (b) the wave is $W_2^+$ and $S(0, t) \ge F(0, t) \ge F(0, t_a) - 2L$ for all $t \in [t_a, t_a + L]$,

then $S(i_0, t_a + L) - F(i_0, t_a + L) > m + 1 > m$.

*Proof.* Set $M := F(i_0, t_a) + m \in \mathbb{R}$ and $\theta := F_x(i_0, t_a) \in \mathbb{R}$ (since $F(\cdot, t_a)$ is $C^1$ on $I$, this is well-defined at every $i_0 \in I$), and let $W_M(i, \tau) = \lfloor M \rfloor + W(i, \tau) \in \mathbb{Z}$ be the integer-shifted wave from Lemma 3. For every $x \in I$, since $F(\cdot, t_a)$ is $C^1$ and piecewise $C^2$ with $F_{xx} \ge \kappa$,
$$F(x, t_a) - \Bigl(F(i_0, t_a) + \theta(x - i_0) + \frac{\kappa}{2}(x - i_0)^2\Bigr) = \int_{i_0}^x (x - s)\bigl(F_{xx}(s, t_a) - \kappa\bigr)\,ds \ge 0.$$
Hence by Lemma 3(1) and the definition of $m$, for every integer $i \in I$,
$$W_M(i, 0) \le M + \theta(i - i_0) + \frac{\kappa}{2}(i - i_0)^2 \le F(i, t_a) + m \le S(i, t_a).$$
We prove by induction on $\tau \in \{0, 1, \dots, L\}$ that $W_M(i, \tau) \le S(i, t_a + \tau)$ for all $i \in I_\tau := [\max(0, i_0 - (L - \tau)),\; i_0 + (L - \tau)]$. The base case $\tau = 0$ holds above. For $\tau \to \tau + 1$ and $i \in I_{\tau+1}$:
- If $i = 0$ (possible only when $i_0 < L$), Lemma 3(3) and hypothesis (2) give: in case (a), $W_{2,M}^-(0, \tau+1) \le W_{2,M}^-(0, 0) + L \le F(0, t_a) + m + L \le F(0, t_a) - L \le F(0, t_a + \tau + 1) \le S(0, t_a + \tau + 1)$; in case (b), $W_{2,M}^+(0, \tau+1) \le W_{2,M}^+(0, 0) \le F(0, t_a) + m \le F(0, t_a) - 2L \le F(0, t_a + \tau + 1) \le S(0, t_a + \tau + 1)$.
- If $i \ge 1$, then $\{i-1, i, i+1\} \subseteq I_\tau$; since both $W_M(\cdot, \tau)$ and $S(\cdot, t_a + \tau)$ lie in $\mathbb{Z}^{\mathbb{Z}}$, Lemma 1(1), Lemma 2, and Lemma 1(2) yield $W_M(i, \tau+1) = \mathcal{T}(W_M(\cdot, \tau))_i \le \mathcal{T}(S(\cdot, t_a + \tau))_i \le S(i, t_a + \tau + 1)$.

Setting $\tau = L$ and $i = i_0$ gives $S(i_0, t_a + L) \ge W_M(i_0, L) > F(i_0, t_a) + m + J L - C - 1$, and hypothesis (1) yields $S(i_0, t_a + L) - F(i_0, t_a + L) > m + \frac{\eta}{2} L - C - 1 = m + 1 > m$. $\square$

---

## 3. Explicit Perturbed Profiles $F_1$ (Phase 1) and $F_2$ (Phase 2)

Recall $\gamma = \eta = 10^{-7}$, $g_1 := 1 + \gamma$, and $\delta := 10^{-26}$. Define the explicit rational constants (all exact inequalities below are certified in pure `Fraction` arithmetic by `verify.py`):
$$\beta_- := \frac{1{,}306{,}562{,}821{,}850}{10^{12}}, \qquad \alpha_- := \beta_- - \frac{1 - 2\eta}{g_1 \beta_-} \approx 0.541196102947, \qquad H_{0,-} := g_1 \beta_- + \alpha_- \approx 1.847759055453,$$
$$w_- := \frac{1{,}399{,}278{,}082{,}706}{10^{12}}, \qquad v_- := w_- - \frac{1}{w_-} \approx 0.684623853242, \qquad u_- := v_- - \frac{1}{2v_- + w_-} \approx 0.323420788454,$$
$$s_* := \frac{337{,}852}{10^6}, \qquad B_* := \frac{13{,}750{,}096}{10^7} = 1.3750096, \qquad B_{\max} := B_* + 2 \times 10^{-7} = 1.3750098,$$
$$A_* := H_{0,-} - g_1 B_* \approx 0.47274932, \qquad A_{\min} := H_{0,-} - g_1 B_{\max} \approx 0.47274912.$$

They satisfy the following exact rational inequalities (checked in `verify.py`):
1. $0 < \alpha_- < \beta_-$, $\beta_- - \alpha_- > 0.76$, and $\frac{g_1}{2}\beta_-(\beta_- - \alpha_-) = \frac{1}{2} - \eta$.
2. $\frac{g_1}{2}\beta_-^2 + \frac{1}{2}\alpha_-^2 \le 1 - \eta$ (margin $\approx 1.87 \times 10^{-12}$).
3. $0 < u_- < v_- < w_- < 1.4$, $w_-(w_- - v_-) = 1$, $(v_- - u_-)(2v_- + w_-) = 1$, and $1 - 2\eta \le u_-(u_- + 2v_- + w_-) \le 1$.
4. $H_{0,-} - (w_- + 2v_- + u_-) s_* > 0.80 > 0$, and $1 - 2\eta - 1.01 s_*^2 > 0.88 > 0$.
5. $(g_1 + 1) B_* - H_{0,-} > 0$, and
   $$\bigl((1 + g_1)(B_* + 10^{-7}) - H_{0,-}\bigr)^2 \le (\beta_- - \alpha_-)^2 + \frac{1 + g_1}{g_1}(1 - 2\eta) s_*^2 \le \bigl((1 + g_1) B_{\max} - H_{0,-}\bigr)^2.$$
6. $w_- s_* < A_{\min} < A_*$ (with $A_{\min} - w_- s_* \approx 2.19 \times 10^{-7}$).
7. $B_* - 10^{-7} - \frac{4}{5} > 0.575 > A_*$, and $B_* - 10^{-7} = 1.3750095 > 1.375009 > \frac{11}{8}$.

### 3.1. Phase 1 profile $F_1(x, t)$

Define $f_1 : [0, \infty) \to [0, \infty)$ by
$$f_1(y) := \begin{cases}
\frac{g_1}{2}(\beta_- - \alpha_-)^2 + g_1(\beta_- - \alpha_-)(\alpha_- - y) + \frac{2 + \gamma}{2}(\alpha_- - y)^2, & 0 \le y \le \alpha_-, \\
\frac{g_1}{2}(\beta_- - y)^2, & \alpha_- \le y \le \beta_-, \\
0, & y \ge \beta_-,
\end{cases}$$
and set $F_1(x, t) := t\, f_1(x / \sqrt{t})$ for $x \ge 0$, $t > 0$.

- **$C^1$ & piecewise quadratic:** At $y = \alpha_-$, $f_1$ and $f_1'$ agree from both sides ($f_1'(\alpha_-) = -g_1(\beta_- - \alpha_-)$). At $y = \beta_-$, $f_1(\beta_-) = f_1'(\beta_-) = 0$. Note $f_1'(0) = -H_{0,-}$, and $f_1(0) = \frac{g_1}{2}\beta_-^2 + \frac{1}{2}\alpha_-^2 \le 1 - \eta$ (simplification: $\frac{g_1}{2}(\beta_- - \alpha_-)^2 + g_1(\beta_- - \alpha_-)\alpha_- + \frac{g_1 + 1}{2}\alpha_-^2 = \frac{g_1}{2}\beta_-^2 + \frac{1}{2}\alpha_-^2$).
- **Second derivative:** $F_{1,xx}(x, t) = f_1''(x/\sqrt{t})$ equals $2 + \gamma$ on $(0, \alpha_-\sqrt{t})$, $1 + \gamma$ on $(\alpha_-\sqrt{t}, \beta_-\sqrt{t})$, and $0$ on $(\beta_-\sqrt{t}, \infty)$.
- **Time derivative $J_1(y) := f_1(y) - \frac{y}{2} f_1'(y) = F_{1,t}(x, t)$:**
  - On $[0, \alpha_-]$: $J_1'(y) = \frac{1}{2} f_1'(y) - \frac{y}{2} f_1''(y) = -\frac{1}{2} H_{0,-} \in (-1, 0)$, so $J_1$ decreases linearly from $J_1(0) = f_1(0) \le 1 - \eta$ to $J_1(\alpha_-) = \frac{g_1}{2}\beta_-(\beta_- - \alpha_-) = \frac{1}{2} - \eta$.
  - On $[\alpha_-, \beta_-]$: $J_1(y) = \frac{g_1}{2}\beta_-(\beta_- - y)$, decreasing linearly from $\frac{1}{2} - \eta$ to $0$, with $J_1'(y) = -\frac{g_1}{2}\beta_- \in (-1, 0)$.
  - On $[\beta_-, \infty)$: $J_1(y) = 0$.
  In particular, $J_1$ is continuous, non-increasing, $1$-Lipschitz on $[0, \infty)$, and $0 \le J_1(y) \le 1 - \eta < 1$.

### 3.2. Phase 2 profile $F_2(x, \tau)$

Fix $t_1 = \lfloor n - \sqrt{6n} - 5 \rfloor$ and $\tau_* := \lfloor s_*^2 t_1 \rfloor$. Define the hole function $g : [0, \infty) \to [0, \infty)$ by
$$g(y) := \begin{cases}
g(u_-) + (w_- + 2v_- - 3u_-)(u_- - y) + 2(u_- - y)^2, & 0 \le y \le u_-, \\
g(v_-) + (w_- - v_-)(v_- - y) + \frac{3}{2}(v_- - y)^2, & u_- \le y \le v_-, \\
\frac{1}{2}(w_- - y)^2, & v_- \le y \le w_-, \\
0, & y \ge w_-.
\end{cases}$$
Check $g$ is $C^1$ on $[0, \infty)$: $g'(w_-) = 0$, $g'(v_-) = -(w_- - v_-)$, $g'(u_-) = -(w_- - v_-) - 3(v_- - u_-) = -(w_- + 2v_- - 3u_-)$, and $g'(0) = -(w_- + 2v_- + u_-)$. Define $h(y) := g(y) - \frac{y}{2} g'(y)$:
- On $[w_-, \infty)$: $h(y) = 0$.
- On $[v_-, w_-]$: $h(y) = \frac{1}{2} w_-(w_- - y)$, decreasing from $h(v_-) = \frac{1}{2} w_-(w_- - v_-) = \frac{1}{2}$ to $h(w_-) = 0$, with $h'(y) = -\frac{1}{2} w_- \in (-1, 0)$.
- On $[u_-, v_-]$: $h'(y) = \frac{1}{2}(g'(y) - y g''(y)) = -\frac{1}{2}(w_- + 2v_-) \in (-2, 0)$, and $h(u_-) - h(v_-) = \frac{1}{2}(v_- - u_-)(2v_- + w_-) = \frac{1}{2}$, so $h(u_-) = 1$.
- On $[0, u_-]$: $h'(y) = -\frac{1}{2}(w_- + 2v_- + u_-) \in (-2, 0)$ (since $g'(y) = -(w_- + 2v_- + u_-) + 4y$ and $g''(y) = 4$), and $h(0) - h(u_-) = \frac{1}{2} u_-(u_- + 2v_- + w_-) \in [\frac{1}{2} - \eta,\, \frac{1}{2}]$, so $h(0) = g(0) \in [\frac{3}{2} - \eta,\, \frac{3}{2}]$.

Thus $h$ is continuous, non-increasing, $2$-Lipschitz on $[0, \infty)$, with $h(w_-) = 0$, $h(v_-) = \frac{1}{2}$, $h(u_-) = 1$, $h(0) \in [\frac{3}{2} - \eta,\, \frac{3}{2}]$.

For $\tau \in [0, \tau_*]$, define the moving right edges $B(\tau), A(\tau)$ by
$$B(\tau) := \frac{H_{0,-} \sqrt{t_1} + \sqrt{(\beta_- - \alpha_-)^2 t_1 + \frac{1 + g_1}{g_1}(1 - 2\eta)\tau}}{1 + g_1}, \qquad A(\tau) := H_{0,-} \sqrt{t_1} - g_1 B(\tau).$$
Check:
- At $\tau = 0$: since $(1 + g_1)\beta_- - H_{0,-} = \beta_- - \alpha_- > 0$, we have $B(0) = \beta_- \sqrt{t_1}$ and $A(0) = \alpha_- \sqrt{t_1}$.
- Differentiation: $B'(\tau) = \frac{1 - 2\eta}{2 g_1 ((1 + g_1) B(\tau) - H_{0,-}\sqrt{t_1})} = \frac{\frac{1}{2} - \eta}{g_1(B(\tau) - A(\tau))} > 0$, and $A'(\tau) = -g_1 B'(\tau) < 0$.
- At $\tau = \tau_* = \lfloor s_*^2 t_1 \rfloor \le s_*^2 t_1$: property (5) gives $(B_* + 10^{-7})\sqrt{t_1} \le B(s_*^2 t_1) \le B_{\max}\sqrt{t_1}$ and hence $A_{\min}\sqrt{t_1} \le A(s_*^2 t_1) \le A_*\sqrt{t_1}$. Since $B'(\tau) \le \frac{1}{2 g_1 (\beta_- - \alpha_-)\sqrt{t_1}} \le \frac{1}{\sqrt{t_1}}$ and $s_*^2 t_1 - \tau_* < 1$, we have $B(s_*^2 t_1) - B(\tau_*) \le \frac{1}{\sqrt{t_1}} \le 10^{-7}\sqrt{t_1}$ (for $n \ge N_0$), hence $B(\tau_*) \ge B_* \sqrt{t_1}$ and $A(\tau_*) = H_{0,-}\sqrt{t_1} - g_1 B(\tau_*) \le A_* \sqrt{t_1}$.
- Corner ordering: for all $\tau \in [0, \tau_*]$, writing $U(\tau) := u_-\sqrt{\tau}$, $V(\tau) := v_-\sqrt{\tau}$, $W(\tau) := w_-\sqrt{\tau}$, we have $W(\tau) \le w_- s_* \sqrt{t_1} < A_{\min} \sqrt{t_1} \le A(s_*^2 t_1) \le A(\tau) \le \alpha_-\sqrt{t_1} \le B(\tau)$ by property (6) (since $A$ is decreasing and $B$ is increasing on $[0, s_*^2 t_1]$).

Now define $F_2 : [0, \infty) \times [0, \tau_*] \to \mathbb{R}$ by
$$F_2(x, \tau) := \begin{cases}
t_1 f_1(x / \sqrt{t_1}) + \bigl(\frac{1}{2} - \eta\bigr)\tau - \tau\, g(x / \sqrt{\tau}), & 0 \le x \le A(\tau) \quad (\text{with } 0\cdot g(\cdot) := 0 \text{ at } \tau = 0), \\
\frac{g_1}{2}\bigl(B(\tau) - x\bigr)^2, & A(\tau) \le x \le B(\tau), \\
0, & x \ge B(\tau).
\end{cases}$$

Verify every structural property of $F_2$:
1. **Continuity and $C^1$ in $x$:** On $[0, A(\tau)]$, both $f_1(x/\sqrt{t_1})$ and $g(x/\sqrt{\tau})$ are $C^1$ (with $g = g' = 0$ on $[W(\tau), A(\tau)]$). At $x = A(\tau)$, the left slope is $\sqrt{t_1} f_1'(A(\tau)/\sqrt{t_1}) = -H_{0,-}\sqrt{t_1} + (2+\gamma) A(\tau) = -g_1(B(\tau) - A(\tau))$ (since $A = H_{0,-}\sqrt{t_1} - g_1 B$), matching the right slope identically. For the value mismatch $\Phi(\tau) := t_1 f_1(A(\tau)/\sqrt{t_1}) + (\frac{1}{2}-\eta)\tau - \frac{g_1}{2}(B(\tau) - A(\tau))^2$: $\Phi(0) = 0$ and $\Phi'(\tau) = (\frac{1}{2}-\eta) - g_1(B(\tau) - A(\tau)) B'(\tau) = 0$ identically! So $F_2$ is $C^1$ on $[0, \infty)$ in $x$ for every $\tau \in [0, \tau_*]$, and $C^1$ in $(x, \tau)$ on $(0, \infty) \times (0, \tau_*]$!
2. **Initial value:** $F_2(x, 0) = t_1 f_1(x / \sqrt{t_1})$ for all $x \ge 0$.
3. **Second derivative $F_{2,xx}$ on the six open intervals:**
   - $(0, U(\tau))$: $(2 + \gamma) - 4 = -2 + \gamma$.
   - $(U(\tau), V(\tau))$: $(2 + \gamma) - 3 = -1 + \gamma$.
   - $(V(\tau), W(\tau))$: $(2 + \gamma) - 1 = 1 + \gamma$.
   - $(W(\tau), A(\tau))$: $2 + \gamma$.
   - $(A(\tau), B(\tau))$: $1 + \gamma$.
   - $(B(\tau), \infty)$: $0$.
4. **Time derivative $J_2(x, \tau) := F_{2,\tau}(x, \tau)$:**
   - On $[0, W(\tau)]$: $J_2(x, \tau) = \bigl(\frac{1}{2} - \eta\bigr) - h(x / \sqrt{\tau})$, continuous and non-decreasing in $x$ (and $2$-Lipschitz in $x/\sqrt{\tau}$), taking values:
     - $J_2(0, \tau) = (\frac{1}{2} - \eta) - g(0) \in [-1.01,\; -1]$ (property 3);
     - $J_2(U(\tau), \tau) = -\frac{1}{2} - \eta$;
     - $J_2(V(\tau), \tau) = -\eta$;
     - $J_2(W(\tau), \tau) = \frac{1}{2} - \eta$.
   - On $[W(\tau), A(\tau)]$: $J_2(x, \tau) = \frac{1}{2} - \eta$.
   - On $[A(\tau), B(\tau)]$: $J_2(x, \tau) = g_1(B(\tau) - x) B'(\tau) = \bigl(\frac{1}{2} - \eta\bigr)\frac{B(\tau) - x}{B(\tau) - A(\tau)} \in [0,\; \frac{1}{2} - \eta]$.
   - On $[B(\tau), \infty)$: $J_2(x, \tau) = 0$.
   Hence $-1.01 \le J_2(x, \tau) \le \frac{1}{2} - \eta$ everywhere, and $J_2(0, \tau) \le -1$!
5. **Non-negativity:** For all $\tau \in [0, \tau_*]$, $F_{2,x}(0^+, \tau) = -H_{0,-}\sqrt{t_1} - g'(0)\sqrt{\tau} \le -(H_{0,-} - (w_- + 2v_- + u_-)s_*)\sqrt{t_1} < 0$ (property 4). Since $F_{2,xx} < 0$ on $(0, V(\tau))$, $F_{2,x}$ decreases on $[0, V(\tau)]$ and stays $< 0$; since $F_{2,xx} > 0$ on $(V(\tau), B(\tau))$ and $F_{2,x}(B(\tau), \tau) = 0$, $F_{2,x}$ increases to $0$ on $[V(\tau), B(\tau)]$ and stays $< 0$. Thus $F_2(\cdot, \tau)$ is strictly decreasing from $F_2(0, \tau) = t_1 f_1(0) + (\frac{1}{2} - \eta - g(0))\tau \ge (1 - 2\eta - 1.01 s_*^2) t_1 > 0.88 t_1 > 0$ to $F_2(B(\tau), \tau) = 0$, so $F_2(x, \tau) \ge 0$ everywhere. (And since $f_1(0) \le 1 - \eta$ and $J_2(0, \tau) \le -1$, we have $F_2(0, \tau) \le (1 - \eta) t_1 - \tau \le n - \tau \le S(0, t_1 + \tau)$ for all $\tau \in [0, \tau_*]$!)
6. **Growth and step bounds on $[0, \tau_*]$:** For every fixed $x \ge 0$, $\tau \mapsto F_2(x, \tau)$ is continuous on $[0, \tau_*]$ and piecewise $C^1$ with $-2 \le -1.01 \le F_{2,\tau}(x, \tau) \le \frac{1}{2} - \eta$ everywhere, so $F_2(x, \tau) \le F_2(x, 0) + (\frac{1}{2} - \eta)\tau$ and $|F_2(x, \tau + 1) - F_2(x, \tau)| \le 2$, giving $m_2(\tau + 1) \ge m_2(\tau) - 3$.

---

## 4. Main Proof: Induction on Blocks of Length $L$

Fix any $n \ge N_0 := 10^{80}$. Recall $t_1 = \lfloor n - \sqrt{6n} - 5 \rfloor \ge n/2$, $\tau_* = \lfloor s_*^2 t_1 \rfloor$, $\gamma = \eta = 10^{-7}$, $\delta = 10^{-26}$, $C = 20{,}000{,}002$, and $L = 400{,}000{,}080{,}000{,}000$ (even). All quantitative size inequalities below are verified in exact integer arithmetic by `verify.py` for $n = N_0$ (and hence by monotonicity for all $n \ge N_0$).

### Step 1: Phase 1 ($t \in [t_0, t_1]$)

Set $t_0 := \lfloor \frac{\delta}{2} n \rfloor$ and $m_1(t) := \min_{i \ge 0}(S(i, t) - F_1(i, t))$.
- Note that for $i > \beta_-\sqrt{t}$, $F_1(i, t) = 0$ and $S(i, t) \ge 0$, so whenever $m_1(t) < 0$ the minimum is attained in $[0, \lfloor \beta_-\sqrt{t} \rfloor]$.
- **Base case:** Since $S(i, t_0) \ge 0$ and $F_1(i, t_0) \le F_1(0, t_0) = t_0 f_1(0) \le t_0 \le \frac{\delta}{2} n$, we have $m_1(t_0) \ge -\frac{\delta}{2} n \ge -\delta n$.
- **One-step Lipschitz bound:** Since $0 \le F_{1,t} \le 1$ and $S(i, t+1) \ge S(i, t) - 1$, we have $m_1(t+1) \ge m_1(t) - 2$ for all $t \in [t_0, t_1 - 1]$.
- **Block induction:** For any $t_a \in [t_0, t_1 - L]$ with $m_1(t_a) \ge -\delta n$, we claim $m_1(t_a + L) \ge -\delta n$.
  - If $m_1(t_a) > -\frac{\delta}{2} n$, then $m_1(t_a + L) \ge m_1(t_a) - 2L > -\frac{\delta}{2} n - 2L \ge -\delta n$ (since $2L \le \frac{\delta}{2} n$).
  - Otherwise $m_1(t_a) \le -\frac{\delta}{2} n$ (in particular $m_1(t_a) \le -2L$). Pick any $i_0 \ge 0$; we show $S(i_0, t_a + L) - F_1(i_0, t_a + L) \ge m_1(t_a)$:
    - If $i_0 \ge \beta_-\sqrt{t_a + L} - L - 2$: since $(\beta_- - \alpha_-)\sqrt{t_0} > L + 2$, we have $i_0 \ge \alpha_-\sqrt{t_a + L}$; thus $S(i_0, t_a + L) \ge 0$ and $F_1(i_0, t_a + L) \le \frac{g_1}{2}(L + 2)^2 \le (L+2)^2 \le \frac{\delta}{2} n$ (for $n \ge N_0$), giving $S(i_0, t_a + L) - F_1(i_0, t_a + L) \ge -\frac{\delta}{2} n \ge m_1(t_a)$.
    - Otherwise $0 \le i_0 < \beta_-\sqrt{t_a + L} - L - 2$. Since $\beta_-(\sqrt{t_a + L} - \sqrt{t_a}) \le \frac{\beta_- L}{2\sqrt{t_0}} \le 1$, we have $i_0 + L < \beta_-\sqrt{t_a}$, so $I = [\max(0, i_0 - L),\, i_0 + L] \subset [0, \beta_-\sqrt{t_a}]$.
      - *Case 1a:* $i_0 < \alpha_-\sqrt{t_a} - L$. Then $I \subset [0, \alpha_-\sqrt{t_a}]$, where $F_{1,xx} = 2 + \gamma$. Apply Corollary 4 with $(\kappa, J) = (2 + \gamma, 1)$: $F_{1,t}(i_0, t) \le 1 - \eta < 1 - \frac{\eta}{2}$ for all $t \in [t_a, t_a + L]$. If $i_0 < L$, Lemma 1(3) gives $S(0, t) = n \ge (1-\eta)t \ge F_1(0, t) \ge F_1(0, t_a)$ (as $F_{1,t} \ge 0$). Done!
      - *Case 1b:* $i_0 \ge \alpha_-\sqrt{t_a} - L$. Then on all of $I$, $F_{1,xx} \ge 1 + \gamma$ (since $F_{1,xx} = 2 + \gamma > 1 + \gamma$ on $(0, \alpha_-\sqrt{t_a})$ and $1 + \gamma$ on $(\alpha_-\sqrt{t_a}, \beta_-\sqrt{t_a})$). Apply Corollary 4 with $(\kappa, J) = (1 + \gamma, \frac{1}{2})$. Note $i_0 \ge L$ since $\alpha_-\sqrt{t_0} > 2L$. For all $t \in [t_a, t_a + L]$, since $J_1$ is non-increasing and $1$-Lipschitz,
        $$F_{1,t}(i_0, t) = J_1\!\left(\frac{i_0}{\sqrt{t}}\right) \le J_1\!\left(\frac{i_0}{\sqrt{t_a}} - \frac{\beta_- L}{2 t_a}\right) \le J_1(\alpha_-) + \frac{L}{\sqrt{t_a}} + \frac{\beta_- L}{2 t_a} \le \frac{1}{2} - \eta + \frac{2L}{\sqrt{t_0}} \le \frac{1}{2} - \frac{\eta}{2}.$$
        Done!
- Iterating across blocks $t_a = t_0 + k L$ up to the last $t_K \le t_1$ (with $t_1 - t_K < L$) yields
  $$m_1(t_1) \ge m_1(t_K) - 2L \ge -\delta n - 2L \ge -\frac{3}{2}\delta n.$$

### Step 2: Phase 2 ($\tau \in [\tau_0, \tau_*]$)

Set $\tau_0 := \lfloor \frac{\delta}{4} n \rfloor$ and $m_2(\tau) := \min_{i \ge 0}(S(i, t_1 + \tau) - F_2(i, \tau))$.
- **Base case:** By Lemma 1(2) and Section 3.2(6), for all $i \ge 0$,
  $$S(i, t_1 + \tau_0) - F_2(i, \tau_0) \ge \bigl(S(i, t_1) - \tau_0\bigr) - \Bigl(t_1 f_1(i/\sqrt{t_1}) + \Bigl(\frac{1}{2} - \eta\Bigr)\tau_0\Bigr) \ge -\frac{3}{2}\delta n - \frac{3}{2}\tau_0 \ge -\frac{15}{8}\delta n \ge -2\delta n.$$
  So $m_2(\tau_0) \ge -2\delta n$.
- **One-step Lipschitz bound:** $|F_{2,\tau}| \le 2$ and $S(i, t+1) \ge S(i, t) - 1$ give $m_2(\tau + 1) \ge m_2(\tau) - 3$.
- **Block induction:** For any $\tau_a \in [\tau_0, \tau_* - L]$ with $m_2(\tau_a) \ge -2\delta n$, we claim $m_2(\tau_a + L) \ge -2\delta n$.
  - If $m_2(\tau_a) > -\delta n$, then $m_2(\tau_a + L) \ge m_2(\tau_a) - 3L > -\delta n - 3L \ge -2\delta n$.
  - Otherwise $m_2(\tau_a) \le -\delta n$ (in particular $m_2(\tau_a) \le -2L$). Pick any $i_0 \ge 0$:
    - If $i_0 \ge B(\tau_a + L) - L - 2$: since $S(i_0, t_1 + \tau_a + L) \ge 0$ and $F_2(i_0, \tau_a + L) \le \frac{g_1}{2}(L+2)^2 \le (L+2)^2 \le \delta n$, we get $S(i_0, t_1 + \tau_a + L) - F_2(i_0, \tau_a + L) \ge -\delta n \ge m_2(\tau_a)$.
    - Otherwise $0 \le i_0 < B(\tau_a + L) - L - 2$. Since $B(\tau_a + L) - B(\tau_a) \le \frac{L}{2 g_1(\beta_- - \alpha_-)\sqrt{t_1}} \le 1$, we have $I := [\max(0, i_0 - L),\, i_0 + L] \subset [0, B(\tau_a)]$. Also for $n \ge N_0$, all five gap lengths $U(\tau_a), V(\tau_a) - U(\tau_a), W(\tau_a) - V(\tau_a), A(\tau_a) - W(\tau_a), B(\tau_a) - A(\tau_a)$ exceed $2L$ (in particular $A(\tau_a) - W(\tau_a) \ge (A_{\min} - w_- s_*)\sqrt{t_1} > 2L$). Check the three exhaustive cases using Corollary 4 (and note for all $\tau \in [\tau_a, \tau_a + L]$, $i_0/\sqrt{\tau} \le i_0/\sqrt{\tau_a}$ and $h$ is non-increasing and $2$-Lipschitz, so $J_2(i_0, \tau) = (\frac{1}{2}-\eta) - h(i_0/\sqrt{\tau}) \le J_2(i_0, \tau_a)$ whenever $i_0 \le W(\tau)$!):
      - *Case 2a:* $i_0 < U(\tau_a) + L$. Then $I \subset [0, V(\tau_a)]$, where $F_{2,xx} \ge -2 + \gamma$. Apply Corollary 4 with $(\kappa, J) = (-2 + \gamma, -\frac{1}{2})$. For all $\tau \in [\tau_a, \tau_a + L]$, since $i_0 < W(\tau_a) \le W(\tau)$,
        $$J_2(i_0, \tau) \le J_2(i_0, \tau_a) \le J_2(U(\tau_a), \tau_a) + \frac{2L}{\sqrt{\tau_a}} \le -\frac{1}{2} - \eta + \frac{2L}{\sqrt{\tau_0}} \le -\frac{1}{2} - \frac{\eta}{2}.$$
        If $i_0 < L$, Lemma 1(4) gives $S(0, t_1 + \tau) \ge n - \tau \ge F_2(0, \tau)$ (since $J_2(0, \cdot) \le -1$ and $F_2(0, 0) \le t_1 \le n$) and $F_2(0, \tau) \ge F_2(0, \tau_a) - 2L$ (since $J_2(0, \cdot) \ge -2$), matching Corollary 4(2)(b)!
      - *Case 2b:* $U(\tau_a) + L \le i_0 < V(\tau_a) + L$. Then $I \subset [U(\tau_a), W(\tau_a)]$, where $F_{2,xx} \ge -1 + \gamma$, and $i_0 \ge L$. Apply Corollary 4 with $(\kappa, J) = (-1 + \gamma, 0)$: for all $\tau \in [\tau_a, \tau_a + L]$, since $i_0 < W(\tau_a) \le W(\tau)$,
        $$J_2(i_0, \tau) \le J_2(i_0, \tau_a) \le J_2(V(\tau_a), \tau_a) + \frac{2L}{\sqrt{\tau_a}} \le -\eta + \frac{2L}{\sqrt{\tau_0}} \le -\frac{\eta}{2}.$$
      - *Case 2c:* $V(\tau_a) + L \le i_0 < B(\tau_a + L) - L - 2$. Then $I \subset [V(\tau_a), B(\tau_a)]$, where $F_{2,xx} \ge 1 + \gamma$ on every open piece (the pieces have curvatures $1+\gamma$, $2+\gamma$, $1+\gamma$), and $i_0 \ge L$. Apply Corollary 4 with $(\kappa, J) = (1 + \gamma, \frac{1}{2})$: since $J_2(x, \tau) \le \frac{1}{2} - \eta < \frac{1}{2} - \frac{\eta}{2}$ **everywhere** on $[0, \infty) \times [0, \tau_*]$, hypothesis (1) holds immediately!
- Iterating across blocks $\tau_a = \tau_0 + k L$ up to the last $\tau_K \le \tau_*$ (with $\tau_* - \tau_K < L$) yields
  $$m_2(\tau_*) \ge m_2(\tau_K) - 3L \ge -2\delta n - 3L \ge -3\delta n.$$

### Step 3: Pyramid Comparison at $t_* := t_1 + \tau_*$ and Conclusion

Set
$$r := \bigl\lfloor (B_* - 10^{-7})\sqrt{t_1} \bigr\rfloor, \qquad h := \bigl\lfloor \tfrac{2}{5}\sqrt{t_1} \bigr\rfloor,$$
and let $P$ be the pyramid $c_P(i) = \max(0, h - |i - (r - h)|)$ with tail sum $S_P(i) = \sum_{j \ge i} c_P(j)$.
Set $\Delta := B(\tau_*) - r$. Since $B(\tau_*) \ge B_* \sqrt{t_1}$ (for $n \ge N_0$), we have $\Delta \ge 10^{-7}\sqrt{t_1} \ge \frac{1}{2}\cdot 10^{-7}\sqrt{t_1} \ge 1$. Moreover,
$$r - 2h \ge (B_* - 10^{-7} - \tfrac{4}{5})\sqrt{t_1} - 1 > 0.575\sqrt{t_1} - 1 > A_*\sqrt{t_1} \ge A(\tau_*),$$
and $r < B(\tau_*)$, so $[r - 2h, r] \subset [A(\tau_*), B(\tau_*)]$, where $F_2(i, \tau_*) = \frac{g_1}{2}(B(\tau_*) - i)^2$.

We verify $S(i, t_*) \ge S_P(i)$ for all $i \in \mathbb{Z}$:
1. For $i \in [r - h, r]$: write $d := r - i \in [0, h]$, so $S_P(i) = \frac{d(d+1)}{2}$ and $B(\tau_*) - i = d + \Delta$. Since $\Delta \ge 1$ and $g_1 > 1$,
   $$F_2(i, \tau_*) - S_P(i) \ge \frac{1}{2}(d + \Delta)^2 - \frac{d(d+1)}{2} = d\Bigl(\Delta - \frac{1}{2}\Bigr) + \frac{1}{2}\Delta^2 \ge \frac{1}{2}\Delta^2 \ge \frac{1}{8}\cdot 10^{-14} t_1 \ge 3\delta n,$$
   so $S(i, t_*) \ge F_2(i, \tau_*) - 3\delta n \ge S_P(i)$.
2. For $i \in [r - 2h, r - h]$: write $k := i - (r - 2h) \in [0, h]$, so $S_P(i) = h^2 - \frac{k(k-1)}{2}$ and $B(\tau_*) - i = 2h - k + \Delta$. Define $\phi(k) := \frac{1}{2}(2h - k + \Delta)^2 - h^2 + \frac{k(k-1)}{2}$. Since $\phi'(k) = 2k - 2h - \Delta - \frac{1}{2} < 0$ for all $k \in [0, h]$, the minimum on $[0, h]$ is attained at $k = h$:
   $$F_2(i, \tau_*) - S_P(i) \ge \phi(h) = h\Bigl(\Delta - \frac{1}{2}\Bigr) + \frac{1}{2}\Delta^2 \ge \frac{1}{2}\Delta^2 \ge \frac{1}{8}\cdot 10^{-14} t_1 \ge 3\delta n,$$
   so $S(i, t_*) \ge F_2(i, \tau_*) - 3\delta n \ge S_P(i)$.
3. For $i < r - 2h$: $S(i, t_*) \ge S(r - 2h, t_*) \ge S_P(r - 2h) = h^2 = S_P(i)$.
4. For $i > r$: $S(i, t_*) \ge 0 = S_P(i)$.

Now pad the stabilized $\mathcal{R}$-always trajectory by setting $c(t) := c(t_{\mathrm{end}})$ for all $t \ge t_{\mathrm{end}}$ (so $S(i, t+1) \ge \mathcal{T}(S(\cdot, t))_i$ holds for **all** $t \ge 0$). Since $\mathcal{T}(S_P) = S_P$ (Lemma 1(5)), monotonicity (Lemma 1(1)) gives by induction $S(i, t) \ge S_P(i)$ for all $t \ge t_*$ and all $i \in \mathbb{Z}$. Taking $t = \max(t_*, t_{\mathrm{end}})$, we obtain
$$S(r - 1, t_{\mathrm{end}}) = S(r - 1, t) \ge S_P(r - 1) = 1.$$
Hence some column $j \ge r - 1$ is non-empty in the fixed point $c(t_{\mathrm{end}})$, so for all $n \ge N_0 = 10^{80}$,
$$\frac{d(n)}{\sqrt{n}} \ge \frac{r - 1}{\sqrt{n}} \ge \frac{1.3750095 \sqrt{t_1} - 2}{\sqrt{n}} > 1.375009 > \frac{11}{8} = 1.375.$$
Therefore $\frac{d(n)}{\sqrt{n}} \not\sim \frac{11}{8}$ (both in general and along $n = (8k+4)^2$). $\blacksquare$
