# Proof: Wiener Min-QAP is Solvable in Strongly Polynomial Time $O(n^4)$

**Target:** `cela-1102.3030-wiener-min-qap`
**Primary Source:** E. Çela, N. S. Schmuck, S. Wimer, and G. J. Woeginger, *"The Wiener maximum quadratic assignment problem"*, `arXiv:1102.3030v3` (2011), *Discrete Optimization* 8(3):411–416 (2011), `DOI:10.1016/j.disopt.2011.02.002`, Section 5 (*Conclusions*, lines 675–685).

## Problem Statement

An instance of the **Wiener Min-QAP** consists of $n \ge 1$ non-negative integers $\alpha_1, \dots, \alpha_n \in \mathbb{Z}_{\ge 0}$ defining the symmetric product matrix $A = (a_{ij})$ with $a_{ij} = \alpha_i \alpha_j$, and $n$ integers $\beta_1, \dots, \beta_n \in \mathbb{Z}$ defining the 1D-distance matrix $B = (b_{ij})$ with $b_{ij} = |\beta_i - \beta_j|$. The objective is to find a permutation $\pi \in S_n$ minimizing
$$Z_\pi(A, B) := \sum_{i=1}^n \sum_{j=1}^n \alpha_{\pi(i)} \alpha_{\pi(j)} |\beta_i - \beta_j|.$$
In Section 5 of `arXiv:1102.3030v3`, the authors note that Wiener Min-QAP always admits a pyramidal optimal permutation and can be solved in pseudo-polynomial time $O(n^2 \sum \alpha_i)$, and pose the open problem of determining whether it is NP-hard.

## Main Theorem

> **Theorem.** *The Wiener Min-QAP can be solved in $O(n^4)$ exact integer arithmetic operations (and $O(n^4 \cdot \operatorname{poly}(B))$ bit operations, where $B = \log_2(n + 2) + \log_2(\max_i \alpha_i + 2) + \log_2(\max_i \beta_i - \min_i \beta_i + 2)$), returning both an optimal pyramidal permutation $\pi^* \in S_n$ and the exact minimum value $Z_{\pi^*}(A, B)$. Hence the optimization problem lies in $\mathsf{FP}$ and the decision problem lies in $\mathsf{P}$; in particular, Wiener Min-QAP is not $\mathsf{NP}$-hard unless $\mathsf{P} = \mathsf{NP}$.*

*(Note on input representation: If the input is instead presented explicitly as $n \times n$ integer matrices $(A, B)$ with $a_{ij} = \alpha_i \alpha_j$ and $b_{ij} = |\beta_i - \beta_j|$, we recover $\alpha_i = \sqrt{a_{ii}}$ in $O(n \cdot \operatorname{poly}(B))$ time via exact integer square root, and we recover valid 1D coordinates by choosing $(u, v) \in \arg\max_{i,j} b_{ij}$ (so $b_{uv} = \max_k \beta_k - \min_k \beta_k$) and setting $\hat{\beta}_i := b_{ui}$. Then $\hat{\beta}_i = \beta_i - \min_k \beta_k$ if $\beta_u = \min_k \beta_k$ and $\hat{\beta}_i = \max_k \beta_k - \beta_i$ if $\beta_u = \max_k \beta_k$, so $|\hat{\beta}_i - \hat{\beta}_j| = |\beta_i - \beta_j| = b_{ij}$ for all $i, j$ in $O(n^2)$ time. Sorting both sequences then takes $O(n \log n)$ time.)*

## Proof

If $n \le 2$, every permutation $\pi \in S_n$ achieves the same objective value ($0$ for $n = 1$; $2 \alpha_1 \alpha_2 |\beta_2 - \beta_1|$ for $n = 2$), so the identity permutation is optimal. Assume henceforth that $n \ge 2$, and sort the inputs (keeping track of original index maps) so that
$$0 \le \alpha_1 \le \alpha_2 \le \dots \le \alpha_n \qquad \text{and} \qquad \beta_1 \le \beta_2 \le \dots \le \beta_n.$$
Define the non-negative consecutive gaps $d_r := \beta_{r+1} - \beta_r \ge 0$ for $r \in \{1, \dots, n-1\}$, the total weight $T := \sum_{i=1}^n \alpha_i \ge 0$, and the prefix sums $S_r(\pi) := \sum_{i=1}^r \alpha_{\pi(i)}$ for $r \in \{1, \dots, n-1\}$.

---

### Step 1: Exact Quadratic Reformulation

For any $\pi \in S_n$, since $|\beta_j - \beta_i| = \sum_{r=i}^{j-1} d_r$ for $i < j$ and $|\beta_i - \beta_i| = 0$,
$$Z_\pi(A, B) = 2 \sum_{1 \le i < j \le n} \alpha_{\pi(i)} \alpha_{\pi(j)} \sum_{r=i}^{j-1} d_r = 2 \sum_{r=1}^{n-1} d_r \left(\sum_{i=1}^r \alpha_{\pi(i)}\right) \left(\sum_{j=r+1}^n \alpha_{\pi(j)}\right) = 2 \sum_{r=1}^{n-1} d_r S_r(\pi)\bigl(T - S_r(\pi)\bigr).$$
Using the exact identity $4S(T - S) = T^2 - (2S - T)^2$, we obtain
$$2 Z_\pi(A, B) = T^2 (\beta_n - \beta_1) - \Phi(\pi), \qquad \text{where } \Phi(\pi) := \sum_{r=1}^{n-1} d_r \bigl(2 S_r(\pi) - T\bigr)^2.$$
Note that $T^2 (\beta_n - \beta_1) - \Phi(\pi) = 4 \sum_{r=1}^{n-1} d_r S_r(\pi)(T - S_r(\pi))$ is always a non-negative multiple of $4$, so $Z_\pi(A, B) = \bigl(T^2(\beta_n - \beta_1) - \Phi(\pi)\bigr)/2$ is an exact non-negative even integer. Minimizing $Z_\pi(A, B)$ over $S_n$ is therefore equivalent to maximizing $\Phi(\pi)$ over $S_n$.

---

### Step 2: Pyramidal Optimality (Self-Contained, Handling All Ties and Zeros)

A permutation $\pi \in S_n$ is *pyramidal* if there exists $\ell \in \{1, \dots, n\}$ such that $\pi(1) < \pi(2) < \dots < \pi(\ell)$ and $\pi(\ell) > \pi(\ell+1) > \dots > \pi(n)$.

**Lemma 1 (Pyramidal Optimality).** *For every $n \ge 1$, all $0 \le \alpha_1 \le \dots \le \alpha_n$, all $\beta_1 \le \dots \le \beta_n$, and all boundary weights $L_0, R_0 \in \mathbb{Z}_{\ge 0}$, the generalized objective*
$$\Phi_{L_0, R_0}(\pi) := \sum_{r=1}^{n-1} d_r \bigl(2(L_0 + S_r(\pi)) - T_{\mathrm{tot}}\bigr)^2, \qquad T_{\mathrm{tot}} := L_0 + R_0 + \sum_{i=1}^n \alpha_i,$$
*attains its maximum over $S_n$ at some pyramidal permutation $\pi^* \in S_n$.*

*Proof.* We induct on $n$. For $n \le 2$, every permutation is pyramidal (for $n = 2$, $(1, 2)$ satisfies $\ell = 2$). For $n \ge 3$, partition $\{1, \dots, n\}$ into maximal contiguous intervals (blocks) $B_1, \dots, B_s$ on which $\beta_i$ is constant; thus $d_r = 0$ within each block and $d_r > 0$ at every boundary between consecutive blocks. If $s = 1$, all $d_r = 0$ and $\Phi_{L_0, R_0}$ is identically $0$, so the identity permutation is optimal and pyramidal.

Assume $s \ge 2$, let $b := \alpha_1$, and let $\pi \in S_n$ maximize $\Phi_{L_0, R_0}$. For each block $t \in \{1, \dots, s\}$, set $m_t := \min_{i \in B_t} \alpha_{\pi(i)}$. Notice that permuting $\pi$ arbitrarily within any block $B_t$ only alters $S_r(\pi)$ for indices $r$ inside $B_t$ where $d_r = 0$, and therefore leaves $\Phi_{L_0, R_0}(\pi)$ unchanged.

We claim that $m_1 = b$ or $m_s = b$. Suppose for contradiction that $m_1 > b$ and $m_s > b$. Since $\pi^{-1}(1)$ lies in some block $B_{t^*}$ with $m_{t^*} = b$, we have $2 \le t^* \le s - 1$. Let $[t_1, t_2]$ be the maximal contiguous interval of block indices containing $t^*$ such that $m_t = b$ for all $t \in [t_1, t_2]$. By assumption, $1 < t_1 \le t_2 < s$, $m_{t_1} = m_{t_2} = b$, $m_{t_1 - 1} > b$, and $m_{t_2 + 1} > b$. Write $B_{t_1} = [u_1, v_1]$ and $B_{t_2} = [u_2, v_2]$ (with $u_1 > 1$, $v_2 < n$, $d_{u_1 - 1} > 0$, $d_{v_2} > 0$). Put
$$a := \alpha_{\pi(u_1 - 1)} \ge m_{t_1 - 1} > b, \qquad c := \alpha_{\pi(v_2 + 1)} \ge m_{t_2 + 1} > b,$$
$$\tilde{L} := L_0 + \sum_{i=1}^{u_1 - 2} \alpha_{\pi(i)}, \qquad \tilde{R} := R_0 + \sum_{i=v_2 + 2}^n \alpha_{\pi(i)}, \qquad S_{\mathrm{mid}} := \left(\sum_{i=u_1}^{v_2} \alpha_{\pi(i)}\right) - b.$$
Note that $S_{\mathrm{mid}} \ge 0$ (since $B_{t_1} \subseteq [u_1, v_2]$ contains an entry equal to $b$ and all $\alpha_i \ge 0$) and $T_{\mathrm{tot}} = \tilde{L} + a + b + S_{\mathrm{mid}} + c + \tilde{R}$.

1. Reorder $\pi$ within $B_{t_1}$ (preserving $\Phi_{L_0, R_0}$) to obtain $\pi^{(1)}$ with $\alpha_{\pi^{(1)}(u_1)} = b$, and then swap positions $u_1 - 1$ and $u_1$ to obtain $\pi^{(1)'}$. Only the prefix sum at $r = u_1 - 1$ changes, from $\tilde{L} + a$ to $\tilde{L} + b$. Since $T_{\mathrm{tot}} - 2\tilde{L} - a - b = S_{\mathrm{mid}} + c + \tilde{R} - \tilde{L}$ and $\pi^{(1)}$ is optimal,
   $$0 \ge \Phi_{L_0, R_0}(\pi^{(1)'}) - \Phi_{L_0, R_0}(\pi^{(1)}) = d_{u_1 - 1}\bigl[(2(\tilde{L}+b) - T_{\mathrm{tot}})^2 - (2(\tilde{L}+a) - T_{\mathrm{tot}})^2\bigr] = 4 d_{u_1 - 1}(a - b)(S_{\mathrm{mid}} + c + \tilde{R} - \tilde{L}).$$
   Since $d_{u_1 - 1} > 0$ and $a - b > 0$, we obtain $S_{\mathrm{mid}} + c + \tilde{R} - \tilde{L} \le 0$.

2. Reorder $\pi$ within $B_{t_2}$ (preserving $\Phi_{L_0, R_0}$, and leaving $\tilde{L}, \tilde{R}, S_{\mathrm{mid}}, a, c$ unchanged) to obtain $\pi^{(2)}$ with $\alpha_{\pi^{(2)}(v_2)} = b$, and then swap positions $v_2$ and $v_2 + 1$ to obtain $\pi^{(2)'}$. Only the prefix sum at $r = v_2$ changes, from $\tilde{L} + a + S_{\mathrm{mid}} + b$ to $\tilde{L} + a + S_{\mathrm{mid}} + c$. Since $2\tilde{L} + 2a + 2S_{\mathrm{mid}} + b + c - T_{\mathrm{tot}} = S_{\mathrm{mid}} + a + \tilde{L} - \tilde{R}$ and $\pi^{(2)}$ is optimal,
   $$0 \ge \Phi_{L_0, R_0}(\pi^{(2)'}) - \Phi_{L_0, R_0}(\pi^{(2)}) = d_{v_2}\bigl[(2(\tilde{L}+a+S_{\mathrm{mid}}+c) - T_{\mathrm{tot}})^2 - (2(\tilde{L}+a+S_{\mathrm{mid}}+b) - T_{\mathrm{tot}})^2\bigr] = 4 d_{v_2}(c - b)(S_{\mathrm{mid}} + a + \tilde{L} - \tilde{R}).$$
   Since $d_{v_2} > 0$ and $c - b > 0$, we obtain $S_{\mathrm{mid}} + a + \tilde{L} - \tilde{R} \le 0$.

Adding the two inequalities yields $2 S_{\mathrm{mid}} + a + c \le 0$, contradicting $S_{\mathrm{mid}} \ge 0$, $a > b \ge 0$, and $c > b \ge 0$.

Thus $m_1 = b$ or $m_s = b$. If $m_1 = b$, reorder within $B_1$ so that $\alpha_{\pi(1)} = b$, and swap item $1$ with $\pi(1)$ (equal $\alpha$-value $b$, so $\Phi_{L_0, R_0}$ is unchanged) to obtain an optimal $\pi$ with $\pi(1) = 1$. The term for $r = 1$ is then constant ($d_1(2(L_0 + \alpha_1) - T_{\mathrm{tot}})^2$), and the remaining terms form $\Phi_{L_0 + \alpha_1, R_0}$ on items $\alpha_2 \le \dots \le \alpha_n$ and points $\beta_2 \le \dots \le \beta_n$. By the induction hypothesis, there is an optimal pyramidal ordering of $\{2, \dots, n\}$ on positions $\{2, \dots, n\}$; prepending $\pi(1) = 1$ preserves pyramidality (since $1 < 2$) and achieves the global maximum. The case $m_s = b$ is symmetric: place item $1$ at position $n$ and apply the induction hypothesis to $\Phi_{L_0, R_0 + \alpha_1}$ on $\{2, \dots, n\}$ and $\{\beta_1, \dots, \beta_{n-1}\}$; appending $\pi(n) = 1$ preserves pyramidality. $\square$

Applying Lemma 1 with $L_0 = R_0 = 0$, every instance of Wiener Min-QAP admits a pyramidal optimal permutation.

---

### Step 3: Prefix Encoding and Remaining-Gap Augmentation

There is a bijection between pyramidal permutations $\pi \in S_n$ and bitstrings $x = (x_1, \dots, x_{n-1}) \in \{0, 1\}^{n-1}$: place items $1, 2, \dots, n-1$ sequentially into the remaining contiguous block of unoccupied positions in $\{1, \dots, n\}$. At step $t \in \{1, \dots, n-1\}$, let $p_t(x) := \sum_{u=1}^t x_u$ and $q_t(x) := t - p_t(x)$ (with $p_0 = q_0 = 0$):
- If $x_t = 1$, place item $t$ at slot $p_t(x)$ (the leftmost empty slot). Slots $1, \dots, p_t(x)$ are now occupied, fixing gap $d_{p_t(x)}$ with prefix sum $L_t(x) := \sum_{u=1}^t \alpha_u x_u$ and contribution $d_{p_t(x)}\bigl(2 L_t(x) - T\bigr)^2$.
- If $x_t = 0$, place item $t$ at slot $n + 1 - q_t(x)$ (the rightmost empty slot). Slots $n + 1 - q_t(x), \dots, n$ are now occupied, fixing gap $d_{n - q_t(x)}$ with suffix sum $R_t(x) := \sum_{u=1}^t \alpha_u (1 - x_u) = A_t - L_t(x)$ (where $A_t := \sum_{u=1}^t \alpha_u$) and contribution $d_{n - q_t(x)}\bigl(2 R_t(x) - T\bigr)^2$ (since $(2(T - R_t) - T)^2 = (2 R_t - T)^2$).

Finally, item $n$ occupies the unique remaining slot $p_{n-1}(x) + 1 = n - q_{n-1}(x)$, adding no new gap. The left steps fix $d_1, \dots, d_{p_{n-1}}$ and the right steps fix $d_{n-1}, \dots, d_{p_{n-1}+1}$, partitioning $\{d_1, \dots, d_{n-1}\}$ exactly.

Now fix any stage $k \in \{0, \dots, n-1\}$ and left count $p \in \{0, \dots, k\}$, and set $q := k - p$. Let
$$\mathcal{L}_{k, p} := \left\{ x \in \{0, 1\}^k : \sum_{t=1}^k x_t = p \right\}.$$
For $x \in \mathcal{L}_{k, p}$, let $1 \le i_1(x) < \dots < i_p(x) \le k$ be the indices where $x_t = 1$, and let $1 \le j_1(x) < \dots < j_q(x) \le k$ be the indices where $x_t = 0$. Define the prefix objective
$$\Phi_k(x) := \sum_{r=1}^p d_r \left(2 \sum_{u=1}^r \alpha_{i_u(x)} - T\right)^2 + \sum_{s=1}^q d_{n-s} \left(2 \sum_{v=1}^s \alpha_{j_v(x)} - T\right)^2,$$
the left weight sum $L(x) := \sum_{t=1}^k \alpha_t x_t = \sum_{u=1}^p \alpha_{i_u(x)}$, the remaining gap sum
$$C_{k, p} := \sum_{r=p+1}^{n-q-1} d_r = \beta_{n-q} - \beta_{p+1} \ge 0$$
(note that for $k = n - 1$, $n - q = p + 1$, so $C_{n-1, p} = 0$), and the augmented objective
$$g_{k, p}(x) := \Phi_k(x) + 4 C_{k, p} L(x)^2.$$
Define the finite point set $S_{k, p} := \bigl\{ (L(x), g_{k, p}(x)) : x \in \mathcal{L}_{k, p} \bigr\} \subset \mathbb{Z}^2$. For $k = n - 1$, since $C_{n-1, p} = 0$, we have $\max_{\pi \in S_n} \Phi(\pi) = \max_{0 \le p \le n-1} \max_{(L, g) \in S_{n-1, p}} g$.

---

### Step 4: Lattice Supermodularity and the $pq + 1$ Upper-Hull Bound

For any finite non-empty set $S \subset \mathbb{Z}^2$, define its *strict upper convex hull* $\operatorname{UH}(S) \subseteq S$ as the set of points $(x, y) \in S$ for which there exists $\lambda \in \mathbb{R}$ such that
$$y + \lambda x > y' + \lambda x' \qquad \text{for all } (x', y') \in S \setminus \{(x, y)\}.$$
(When $|S| = 1$, $\operatorname{UH}(S) = S$.) Note that no two distinct points in $\operatorname{UH}(S)$ share the same $x$-coordinate.

**Lemma 2 (Supermodularity on the Prefix-Count Lattice).** *Fix $0 \le k \le n - 1$ and $0 \le p \le k$ ($q = k - p$). Order $\mathcal{L}_{k, p}$ by*
$$x \preceq y \iff p_t(x) \ge p_t(y) \quad \text{for all } t \in \{0, \dots, k\}.$$
*Then $(\mathcal{L}_{k, p}, \preceq)$ is a finite lattice with meet $x \sqcap y$ and join $x \sqcup y$ determined by $p_t(x \sqcap y) = \max(p_t(x), p_t(y))$ and $p_t(x \sqcup y) = \min(p_t(x), p_t(y))$. Moreover, for all $x, y \in \mathcal{L}_{k, p}$,*
1. $L(x \sqcap y) + L(x \sqcup y) = L(x) + L(y)$ *and* $L(x \sqcap y) \le \min(L(x), L(y)) \le \max(L(x), L(y)) \le L(x \sqcup y)$;
2. $g_{k, p}(x \sqcap y) + g_{k, p}(x \sqcup y) \ge g_{k, p}(x) + g_{k, p}(y)$.

*Proof.* The map $x \mapsto (p_0(x), \dots, p_k(x))$ is injective (since $x_t = p_t(x) - p_{t-1}(x)$), so $\preceq$ is a partial order. For any $x, y \in \mathcal{L}_{k, p}$ and $1 \le t \le k$, since $p_t(z) - p_{t-1}(z) \in \{0, 1\}$ for $z \in \{x, y\}$, we have
$$\max(p_{t-1}(x), p_{t-1}(y)) \le \max(p_t(x), p_t(y)) \le \max(p_{t-1}(x), p_{t-1}(y)) + 1,$$
with boundary values $\max(0, 0) = 0$ and $\max(p, p) = p$. Thus $x \sqcap y \in \mathcal{L}_{k, p}$ is well-defined and is the greatest lower bound of $x$ and $y$ under $\preceq$; identically, $x \sqcup y \in \mathcal{L}_{k, p}$ is well-defined and is their least upper bound.

For each $u \in \{1, \dots, p\}$, note that $i_u(z) = \min\{t : p_t(z) \ge u\}$. Therefore
$$p_t(x \sqcap y) \ge u \iff \max(p_t(x), p_t(y)) \ge u \iff t \ge \min(i_u(x), i_u(y)),$$
so $i_u(x \sqcap y) = \min(i_u(x), i_u(y))$ and similarly $i_u(x \sqcup y) = \max(i_u(x), i_u(y))$. For each $v \in \{1, \dots, q\}$, since $q_t(x \sqcap y) = t - \max(p_t(x), p_t(y)) = \min(q_t(x), q_t(y))$ and $q_t(x \sqcup y) = \max(q_t(x), q_t(y))$, the same equivalence yields $j_v(x \sqcap y) = \max(j_v(x), j_v(y))$ and $j_v(x \sqcup y) = \min(j_v(x), j_v(y))$.

Now recall the elementary identity: if $a, b, c, d \in \mathbb{Z}$ satisfy $c + d = a + b$ and $c \le \min(a, b) \le \max(a, b) \le d$, then setting $\Delta := a - c = d - b \ge 0$ gives
$$c^2 + d^2 - a^2 - b^2 = (d - b)(d + b) - (a - c)(a + c) = \Delta(d + b - a - c) = 2(a - c)(d - a) \ge 0,$$
and consequently $(2c - T)^2 + (2d - T)^2 - (2a - T)^2 - (2b - T)^2 = 8(a - c)(d - a) \ge 0$.

- **Left gaps ($1 \le r \le p$):** Put $a = \sum_{u=1}^r \alpha_{i_u(x)}$, $b = \sum_{u=1}^r \alpha_{i_u(y)}$, $c = \sum_{u=1}^r \alpha_{i_u(x \sqcap y)}$, $d = \sum_{u=1}^r \alpha_{i_u(x \sqcup y)}$. Since $\alpha_1 \le \dots \le \alpha_k$, for each $u$ we have $\alpha_{\min(i_u(x), i_u(y))} = \min(\alpha_{i_u(x)}, \alpha_{i_u(y)})$ and $\alpha_{\max(i_u(x), i_u(y))} = \max(\alpha_{i_u(x)}, \alpha_{i_u(y)})$. Summing over $u = 1, \dots, r$ yields $c + d = a + b$ and $c \le \min(a, b) \le \max(a, b) \le d$. For $r = p$, this proves claim (1). For every $1 \le r \le p$, since $d_r \ge 0$, it gives
  $$d_r\bigl[(2c - T)^2 + (2d - T)^2 - (2a - T)^2 - (2b - T)^2\bigr] \ge 0.$$
  For $r = p$, since $C_{k, p} \ge 0$, it also gives $4 C_{k, p}(c^2 + d^2 - a^2 - b^2) \ge 0$.

- **Right gaps ($1 \le s \le q$):** Put $a' = \sum_{v=1}^s \alpha_{j_v(x)}$, $b' = \sum_{v=1}^s \alpha_{j_v(y)}$, $c' = \sum_{v=1}^s \alpha_{j_v(x \sqcup y)}$, $d' = \sum_{v=1}^s \alpha_{j_v(x \sqcap y)}$. By monotonicity of $\alpha$, for each $v$ we have $\alpha_{j_v(x \sqcup y)} = \min(\alpha_{j_v(x)}, \alpha_{j_v(y)})$ and $\alpha_{j_v(x \sqcap y)} = \max(\alpha_{j_v(x)}, \alpha_{j_v(y)})$, so $c' + d' = a' + b'$ and $c' \le \min(a', b') \le \max(a', b') \le d'$. Since $d_{n-s} \ge 0$,
  $$d_{n-s}\bigl[(2c' - T)^2 + (2d' - T)^2 - (2a' - T)^2 - (2b' - T)^2\bigr] \ge 0.$$

Summing all left-gap inequalities, all right-gap inequalities, and the $4 C_{k, p} L^2$ inequality yields claim (2). $\square$

**Theorem 1 (Polynomial Hull Bound).** *For all $0 \le k \le n - 1$ and $0 \le p \le k$ ($q = k - p$),*
$$|\operatorname{UH}(S_{k, p})| \le p q + 1.$$

*Proof.* Let $m := |\operatorname{UH}(S_{k, p})|$. If $m = 1$ (in particular whenever $p = 0$ or $q = 0$), the bound holds trivially. Otherwise, order $\operatorname{UH}(S_{k, p}) = \{v_1, \dots, v_m\}$ with $v_j = (L_j, y_j)$ and $L_1 < L_2 < \dots < L_m$. For $j \in \{1, \dots, m-1\}$, let $s_j := (y_{j+1} - y_j)/(L_{j+1} - L_j)$ be the consecutive slope. Since each $v_j$ uniquely maximizes $y + \lambda x$ over $S_{k, p}$ for some $\lambda$, the slopes strictly decrease: $s_1 > s_2 > \dots > s_{m-1}$. (Indeed, if $s_{j-1} \le s_j$, then for every $\lambda \in \mathbb{R}$, $y_j + \lambda L_j$ is a convex combination of $y_{j-1} + \lambda L_{j-1}$ and $y_{j+1} + \lambda L_{j+1}$ with an inequality $\le$, so $v_j$ could never strictly beat both neighbors.) Setting $s_0 := +\infty$ and $s_m := -\infty$, pick any $\lambda_j \in (-s_{j-1}, -s_j)$ for each $j = 1, \dots, m$. Then $\lambda_1 < \lambda_2 < \dots < \lambda_m$, and for each $j$, the point $v_j$ is the unique maximizer of $y + \lambda_j x$ over $S_{k, p}$ (since for $i < j$, $y_j - y_i = \sum_{r=i}^{j-1} s_r (L_{r+1} - L_r) > s_{j-1}(L_j - L_i) > -\lambda_j(L_j - L_i)$, and for $i > j$, $y_i - y_j < s_j(L_i - L_j) < -\lambda_j(L_i - L_j)$).

For each $j \in \{1, \dots, m\}$, define $F_j(x) := g_{k, p}(x) + \lambda_j L(x)$ on $\mathcal{L}_{k, p}$. By Lemma 2, $F_j$ is supermodular on $(\mathcal{L}_{k, p}, \preceq)$: for any $x, y \in \arg\max F_j$ (attaining maximum $M_j$),
$$2 M_j \ge F_j(x \sqcap y) + F_j(x \sqcup y) \ge F_j(x) + F_j(y) = 2 M_j,$$
so $x \sqcap y \in \arg\max F_j$. Thus the finite non-empty set $\arg\max F_j$ is closed under $\sqcap$ and possesses a unique $\preceq$-minimum element $x_j \in \arg\max F_j$. Because $v_j$ uniquely maximizes $y + \lambda_j x$ over $S_{k, p}$, we have $L(x_j) = L_j$ and $g_{k, p}(x_j) = y_j$.

We show $x_j \prec x_{j+1}$ for every $j \in \{1, \dots, m-1\}$. By optimality of $x_j$ for $F_j$ and $x_{j+1}$ for $F_{j+1}$,
$$g_{k, p}(x_j) + \lambda_j L(x_j) \ge g_{k, p}(x_j \sqcap x_{j+1}) + \lambda_j L(x_j \sqcap x_{j+1}),$$
$$g_{k, p}(x_{j+1}) + \lambda_{j+1} L(x_{j+1}) \ge g_{k, p}(x_j \sqcup x_{j+1}) + \lambda_{j+1} L(x_j \sqcup x_{j+1}).$$
Adding these two inequalities and applying Lemma 2(2) yields
$$\lambda_j\bigl(L(x_j) - L(x_j \sqcap x_{j+1})\bigr) + \lambda_{j+1}\bigl(L(x_{j+1}) - L(x_j \sqcup x_{j+1})\bigr) \ge 0.$$
By Lemma 2(1), $L(x_j) - L(x_j \sqcap x_{j+1}) = L(x_j \sqcup x_{j+1}) - L(x_{j+1}) \ge 0$, so the left-hand side equals
$$(\lambda_j - \lambda_{j+1})\bigl(L(x_j \sqcup x_{j+1}) - L(x_{j+1})\bigr) \ge 0.$$
Since $\lambda_j - \lambda_{j+1} < 0$, equality must hold in every inequality used above. In particular, $g_{k, p}(x_j) + \lambda_j L(x_j) = g_{k, p}(x_j \sqcap x_{j+1}) + \lambda_j L(x_j \sqcap x_{j+1})$, so $x_j \sqcap x_{j+1} \in \arg\max F_j$. By $\preceq$-minimality of $x_j$ in $\arg\max F_j$, we get $x_j \preceq x_j \sqcap x_{j+1} \preceq x_{j+1}$. Since $L(x_j) = L_j < L_{j+1} = L(x_{j+1})$, we have $x_j \neq x_{j+1}$, hence $x_j \prec x_{j+1}$.

Finally, define the rank function $\rho(x) := \sum_{u=1}^p (i_u(x) - u)$ on $\mathcal{L}_{k, p}$. For every $x \in \mathcal{L}_{k, p}$ and $1 \le u \le p$, we have $u \le i_u(x) \le u + q$, so $0 \le \rho(x) \le pq$. Moreover, $x \prec y$ implies $p_t(x) \ge p_t(y)$ for all $t$ with strict inequality for at least one $t$, which is equivalent to $i_u(x) \le i_u(y)$ for all $u$ with strict inequality for at least one $u$, hence $\rho(x) < \rho(y)$. Therefore
$$0 \le \rho(x_1) < \rho(x_2) < \dots < \rho(x_m) \le pq,$$
which forces $m \le pq + 1$. $\square$

---

### Step 5: Exact $O(n^4)$ Upper-Hull Dynamic Program

**Lemma 3 (Upper-Hull Algebra).**
1. *For any finite non-empty sets $A, B \subset \mathbb{Z}^2$, $\operatorname{UH}(A \cup B) = \operatorname{UH}(\operatorname{UH}(A) \cup \operatorname{UH}(B))$. Moreover, for every $\lambda \in \mathbb{R}$, $\max_{(x,y) \in A} (y + \lambda x) = \max_{(x,y) \in \operatorname{UH}(A)} (y + \lambda x)$.*
2. *For any integers $c, \mu, \nu \in \mathbb{Z}$, the affine shear-translation $\tau(x, y) := (x + c, y + \mu x + \nu)$ satisfies $\operatorname{UH}(\tau(A)) = \tau(\operatorname{UH}(A))$.*
3. *Given a finite non-empty set $S \subset \mathbb{Z}^2$ sorted in strictly increasing order of $x$ (keeping only the maximum $y$ for each distinct $x$), Andrew's monotone chain algorithm computes $\operatorname{UH}(S)$ in $O(|S|)$ exact integer arithmetic operations.*

*Proof.*
1. For any $\lambda \in \mathbb{R}$, let $M = \max_{(x,y) \in A} (y + \lambda x)$, and let $(x^*, y^*) \in A$ maximize $x$ among points attaining $M$. For sufficiently small $\varepsilon > 0$, $(x^*, y^*)$ is the unique maximizer of $y + (\lambda + \varepsilon) x$ over $A$, so $(x^*, y^*) \in \operatorname{UH}(A)$ and attains $M$. This proves the $\max$ equality. Consequently, any point of $A$ not in $\operatorname{UH}(A)$ lies on or below the concave piecewise-linear chain connecting consecutive points of $\operatorname{UH}(A)$ in increasing order of $x$ (and strictly below if it shares an $x$-coordinate with a point of $\operatorname{UH}(A)$). Hence: if $(x_0, y_0) \in \operatorname{UH}(A \cup B)$ uniquely maximizes $y + \lambda x$ over $A \cup B$, then it lies in $\operatorname{UH}(A)$ (if in $A$) or $\operatorname{UH}(B)$ (if in $B$) and uniquely maximizes $y + \lambda x$ over $\operatorname{UH}(A) \cup \operatorname{UH}(B)$. Conversely, suppose $(x_0, y_0) \in \operatorname{UH}(\operatorname{UH}(A) \cup \operatorname{UH}(B))$ uniquely maximizes $y + \lambda x$ over $\operatorname{UH}(A) \cup \operatorname{UH}(B)$ with value $M$. For any $(x', y') \in A \setminus \{(x_0, y_0)\}$: if $x' = x_0$, then $y' + \lambda x_0 \le \max_{(x,y) \in A}(y + \lambda x) = \max_{(x,y) \in \operatorname{UH}(A)}(y + \lambda x) \le M = y_0 + \lambda x_0$, so $y' \le y_0$, and since $(x', y') \neq (x_0, y_0)$ we get $y' < y_0$ and hence $y' + \lambda x' < M$; if $x' \neq x_0$, then $x'$ lies in $[x_a, x_b]$ for two consecutive vertices $(x_a, y_a), (x_b, y_b) \in \operatorname{UH}(A)$ with $x_a < x_b$, so $y' + \lambda x' \le \theta(y_a + \lambda x_a) + (1 - \theta)(y_b + \lambda x_b) \le M$ for $\theta = (x_b - x')/(x_b - x_a) \in [0, 1]$, and equality would force $(x_a, y_a) = (x_0, y_0)$ when $\theta > 0$ and $(x_b, y_b) = (x_0, y_0)$ when $\theta < 1$, contradicting $x_a < x_b$ or $x' \neq x_0$. The same holds for $B$. Thus $(x_0, y_0) \in \operatorname{UH}(A \cup B)$.

2. For any $(x, y) \in A$ and $\lambda \in \mathbb{R}$, $(y + \mu x + \nu) + \lambda(x + c) = y + (\lambda + \mu) x + (\nu + \lambda c)$, and $\tau$ is a bijection on $\mathbb{Z}^2$. Thus $\tau(x, y)$ uniquely maximizes $Y + \lambda X$ over $\tau(A)$ iff $(x, y)$ uniquely maximizes $y + (\lambda + \mu) x$ over $A$.

3. Scanning the sorted list from left to right, maintain a stack $H$ of candidate vertices; before pushing $(x_3, y_3)$, while $|H| \ge 2$ with top two points $(x_1, y_1), (x_2, y_2)$ satisfying $(y_2 - y_1)(x_3 - x_2) \le (y_3 - y_2)(x_2 - x_1)$ (exact integer test for $\mathrm{slope}(1,2) \le \mathrm{slope}(2,3)$ since $x_1 < x_2 < x_3$), pop $(x_2, y_2)$. Each point is pushed once and popped at most once, taking $O(|S|)$ integer arithmetic operations. The resulting stack $H$ has strictly increasing $x$-coordinates, strictly decreasing consecutive slopes, starts at $\min_S x$, ends at $\max_S x$, and every dropped point lies on or below a segment joining two consecutive retained points (or strictly below a retained point with the same $x$-coordinate). As verified in the proof of Theorem 1, $H = \operatorname{UH}(S)$ exactly. $\square$

**Exact Recurrence.** For $k = 0, p = 0$, we have $\operatorname{UH}(S_{0, 0}) = \{(0, 0)\}$. For $k \in \{1, \dots, n-1\}$ and $p \in \{0, \dots, k\}$ ($q = k - p$), partition $\mathcal{L}_{k, p}$ by $x_k \in \{0, 1\}$:
- If $x_k = 1$ (present when $p \ge 1$, writing $x = (x', 1)$ with $x' \in \mathcal{L}_{k-1, p-1}$): we have $L(x) = L(x') + \alpha_k$, $\Phi_k(x) = \Phi_{k-1}(x') + d_p\bigl(2L(x') + 2\alpha_k - T\bigr)^2$, and $C_{k-1, p-1} = \beta_{n-q} - \beta_p = d_p + C_{k, p}$. Expanding gives
  $$g_{k, p}(x) = g_{k-1, p-1}(x') + \mu_L L(x') + \nu_L,$$
  where $\mu_L := 4 d_p(2\alpha_k - T) + 8 C_{k, p} \alpha_k$ and $\nu_L := d_p(2\alpha_k - T)^2 + 4 C_{k, p} \alpha_k^2$. Call this shear-translation $T_{\mathrm{left}}$.
- If $x_k = 0$ (present when $q \ge 1$, writing $x = (x', 0)$ with $x' \in \mathcal{L}_{k-1, p}$): we have $L(x) = L(x')$, $R_k(x) = A_k - L(x')$, $\Phi_k(x) = \Phi_{k-1}(x') + d_{n-q}\bigl(2A_k - T - 2L(x')\bigr)^2$, and $C_{k-1, p} = \beta_{n-q+1} - \beta_{p+1} = d_{n-q} + C_{k, p}$. Expanding gives
  $$g_{k, p}(x) = g_{k-1, p}(x') + \mu_R L(x') + \nu_R,$$
  where $\mu_R := -4 d_{n-q}(2A_k - T)$ and $\nu_R := d_{n-q}(2A_k - T)^2$. Call this shear-translation $T_{\mathrm{right}}$.

By Lemma 3(1)–(2) and induction on $k$, storing $H_{k, p} := \operatorname{UH}(S_{k, p})$ sorted by strictly increasing $L$-coordinate:
$$H_{k, p} = \begin{cases} T_{\mathrm{right}}(H_{k-1, 0}) & \text{if } p = 0, \\ T_{\mathrm{left}}(H_{k-1, k-1}) & \text{if } p = k, \\ \operatorname{UH}\bigl(T_{\mathrm{left}}(H_{k-1, p-1}) \cup T_{\mathrm{right}}(H_{k-1, p})\bigr) & \text{if } 1 \le p \le k - 1. \end{cases}$$
Because both $T_{\mathrm{left}}(H_{k-1, p-1})$ and $T_{\mathrm{right}}(H_{k-1, p})$ are already strictly sorted by $L$ (as $T_{\mathrm{left}}$ shifts $L$ by $+\alpha_k$ and $T_{\mathrm{right}}$ leaves $L$ unchanged), we merge them in linear time (keeping the maximum $g$ on equal $L$-values) and apply Lemma 3(3) to obtain $H_{k, p}$.

With each vertex in $H_{k, p}$, store a backpointer `(prev_dir, prev_idx)` identifying whether it came from $T_{\mathrm{left}}$ or $T_{\mathrm{right}}$ and which index of $H_{k-1, p - \text{prev\_dir}}$ produced it. (On a tie $g_L = g_R$ with equal $L$, either predecessor is valid.) At $k = n - 1$, since $C_{n-1, p} = 0$, Lemma 3(1) with $\lambda = 0$ and Lemma 1 give
$$\max_{\pi \in S_n} \Phi(\pi) = \max_{0 \le p \le n-1} \max_{(L, g) \in S_{n-1, p}} g = \max_{0 \le p \le n-1} \max_{(L, g) \in H_{n-1, p}} g.$$
Backtracking from the maximizing entry yields $x^* \in \{0, 1\}^{n-1}$, which constructs an optimal pyramidal permutation $\pi^* \in S_n$ achieving $Z_{\pi^*}(A, B) = \bigl(T^2(\beta_n - \beta_1) - \Phi^*\bigr)/2$ in $O(n)$ time.

---

### Step 6: Running Time and Bit-Complexity Analysis

By Theorem 1, $|H_{k-1, p-1}| \le (p - 1)(k - p) + 1$ and $|H_{k-1, p}| \le p(k - 1 - p) + 1$, so the merged candidate list for state $(k, p)$ has size at most
$$(p - 1)(k - p) + 1 + p(k - 1 - p) + 1 = 2 p(k - p) - k + 2 \le 2 p(k - p) + 2.$$
Summing the linear merge and monotone chain cost over all $1 \le k \le n - 1$ and $0 \le p \le k$ gives a total number of exact integer arithmetic operations bounded by
$$O\!\left(\sum_{k=1}^{n-1} \sum_{p=0}^k \bigl(p(k - p) + 1\bigr)\right) = O\!\left(\sum_{k=1}^{n-1} \left(\binom{k+1}{3} + k + 1\right)\right) = O\!\left(\binom{n+1}{4} + \binom{n+1}{2}\right) = O(n^4).$$
Every intermediate integer has strictly polynomial bit-length: writing $M_\alpha := \max_i \alpha_i$ and $M_\beta := \beta_n - \beta_1$, we have $0 \le L \le T \le n M_\alpha$, $0 \le C_{k, p} \le M_\beta$, $0 \le g_{k, p}(x) \le 5 M_\beta T^2$, $|\mu_L| \le 12 M_\beta T$, $|\nu_L| \le 5 M_\beta T^2$, $|\mu_R| \le 4 M_\beta T$, $|\nu_R| \le M_\beta T^2$, and every cross product $(y_2 - y_1)(x_3 - x_2) - (y_3 - y_2)(x_2 - x_1)$ has absolute value at most $10 M_\beta T^3 \le 10 n^3 M_\alpha^3 M_\beta$. Thus every integer computed has $O(B)$ bits, where $B = \log_2(n + 2) + \log_2(M_\alpha + 2) + \log_2(M_\beta + 2)$. Therefore the algorithm runs in strongly polynomial time $O(n^4)$ arithmetic operations (and $O(n^4 \cdot \operatorname{poly}(B))$ bit operations), with $O(n^4)$ words of space (or $O(n^3)$ words if only the optimal value $Z^*$ is needed). $\blacksquare$
