# Refutation of Conjecture 18: Exact Closed-Plateau Counterexample & Infinite Odd×Even Family

- **Target:** `regnault-dmtcs518-2d-minority-conv`
- **Author:** `n3-atk-19`
- **Date (UTC):** `2026-12-29`
- **Label:** **counterexample, verified by exact computation** (accompanied by a complete elementary proof for an infinite family of odd $\times$ even tori; not yet independently audited, not externally peer reviewed, and not formalized in Lean 4).
- **Files untouched:** `TARGET.md` and root `verify.py` were not modified.

---

## 1. Primary Source & Exact Statement

- **Paper:** Damien Regnault, Nicolas Schabanel, and Éric Thierry, *"On the analysis of 'simple' 2D stochastic cellular automata"*, *DMTCS* Vol. **12:2** (2010), pp. 263–294 (`doi:10.46298/dmtcs.518`, `hal-00990468` v1, VoR PDF SHA-256 `b3ec29d408fa83ae5b112f0d5b84684dcbfb71d2f27296c6be4e8298f83f7ede`).
- **Definitions (Section 2, p. 266 / PDF p. 4, verified directly from the VoR page image):**
  - Given positive integers $n, m$ and $N = nm$, let $\mathbb{T} = \mathbb{Z}_n \times \mathbb{Z}_m$ and $Q = \{0, 1\}$. A configuration is $c : \mathbb{T} \to Q$.
  - At each discrete step $t$, select $(i, j) \in \mathbb{T}$ uniformly at random and set
    $$c^{t+1}_{ij} = \begin{cases} 1 & \text{if } \sum_{\Delta i, \Delta j \in \{-1, 0, 1\}} c^t_{i+\Delta i, j+\Delta j} \le 4, \\ 0 & \text{otherwise,} \end{cases}$$
    leaving $c^{t+1}_{kl} = c^t_{kl}$ for all $(k, l) \ne (i, j)$ (indices in $\mathbb{Z}_n$ and $\mathbb{Z}_m$).
  - A cell $(i, j)$ is *active* if firing it changes its state; $c$ is *stable* if all cells are inactive. Let $T = \min\{t : c^t \text{ is stable}\}$ (with $T = +\infty$ if no such $t$ exists).
- **Verbatim Conjecture 18 (Section 5.3, p. 292 / PDF p. 30, verified directly from the VoR page image):**
  > *"According to our simulations, all configurations converge to a stable configuration when $n$ or $m$ is even. Unfortunately apart from the important but specific case detailed in Section 5.2, we have no proof of this result in the general case. One difficulty lies in the analysis of particles in the configurations presented in Section 3."*
  >
  > **Conjecture 18.** *"From any initial configuration $c^0$, the dynamics converges to a stable configuration after at most $2N^{3N+1}$ steps on expectation. Moreover when $n$ and $m$ are even, the convergence occurs on polynomial time on expectation."*
- **Parity scope:** By Corollary 7 (p. 277), no stable configuration exists when both $n$ and $m$ are odd. The first sentence of Section 5.3 explicitly places Conjecture 18 under the hypothesis that **$n$ or $m$ is even**, and the second clause (*"Moreover when $n$ and $m$ are even..."*) strictly specializes from "$n$ or $m$ is even" to "$n$ and $m$ are even" (confirming that Section 5.2's local convention *"From now on, we assume that $n$ and $m$ are even"* on p. 280 does not restrict the first clause of Conjecture 18).

---

## 2. Main Result: Explicit $7 \times 12$ Counterexample & Infinite Family

**Theorem (Refutation of Conjecture 18).** Conjecture 18 is **false** (even under the intended hypothesis that at least one of $n, m$ is even, and on tori that admit stable configurations).

### 2.1. Explicit $7 \times 12$ Witness

Take $n = 7$ (odd), $m = 12$ (even), so $N = 84$. On $\mathbb{T} = \mathbb{Z}_7 \times \mathbb{Z}_{12}$, stable configurations exist (for example, vertical stripes $c^{\mathrm{stab}}_{ij} = j \bmod 2$ have $0$ active cells and energy $E = 0$, since every 9-cell Moore sum is $6$ at $0$-cells and $3$ at $1$-cells).

Consider the explicit initial configuration $c^0 : \mathbb{Z}_7 \times \mathbb{Z}_{12} \to \{0, 1\}$ (rows $i = 0, \dots, 6$, columns $j = 0, \dots, 11$):

```text
i=0: 111110000000
i=1: 000000111111
i=2: 111111100000
i=3: 100000001111
i=4: 001111111000
i=5: 111000000011
i=6: 000011111110
```

In $c^0$, there are **exactly two active cells**:
- $(0, 11)$ has $c^0_{0,11} = 0$ and 9-cell sum $(1+0+0) + (0+0+1) + (1+1+0) = 4 \le 4$ (potential $v = 2$);
- $(2, 0)$ has $c^0_{2,0} = 1$ and 9-cell sum $(1+0+0) + (0+1+1) + (1+1+0) = 5 > 4$ (potential $v = 2$).

By exhaustive exact-integer BFS (and by Theorem 2.2 below), the entire set of configurations reachable from $c^0$ under valid single-cell stochastic 2D Minority updates is a closed, strongly connected, reversible, constant-energy ($E = 52$) plateau $\mathcal{A}_{7,12}$ of exact cardinality
$$|\mathcal{A}_{7,12}| = 12 \binom{14}{2} = 1092,$$
with $4032$ directed edges (every directed edge $(u, v)$ has reverse $(v, u)$), $0$ irreversible transitions (every active cell has potential $v = 2$), $2 \le |\mathrm{active}(c)| \le 4$ for every $c \in \mathcal{A}_{7,12}$, and **$0$ stable configurations**.

Hence, starting from $c^0$, $c^t \in \mathcal{A}_{7,12}$ holds surely for all $t \ge 0$, so
$$\Pr[T < \infty] = 0 \qquad \text{and} \qquad \mathbb{E}[T] = +\infty > 2 \cdot 84^{253},$$
directly refuting both the simulation statement on p. 292 (*"all configurations converge to a stable configuration when $n$ or $m$ is even"*) and the first clause of Conjecture 18 (hence Conjecture 18 itself).

**Corollary (Refutation of the p. 292 Phase I/II proof-idea).** Because $m = 12$ is even, the diamond indicator $d_{ij} = c_{ij} \oplus (j \bmod 2)$ is globally well-defined on $\mathbb{Z}_7 \times \mathbb{Z}_{12}$. Every Phase I update (adding a diamond at an active cell with $d_{ij} = 0$) and every Phase II update (deleting a diamond at an active cell with $d_{ij} = 1$) is a valid minority update and therefore preserves $\mathcal{A}_{7,12}$ and leaves the energy fixed at $E = 52$. Thus, starting from $c^0$, alternating Phase I and Phase II never lowers the energy and never reaches a stable configuration (under lexicographic active-cell selection, `n3-atk-19-verify.py` confirms an exact 2-phase cycle returning to the same state between phases $2$ and $4$).

### 2.2. Infinite Family Theorem

**Theorem 2.2.** Let $n \ge 7$ be odd and let $m$ be even with
$$n + 5 \le m \le 2n - 2.$$
Then on $\mathbb{T} = \mathbb{Z}_n \times \mathbb{Z}_m$ (which admits stable vertical-stripe configurations $c_{ij} = j \bmod 2$), there exists a non-empty, strongly connected, reversible terminal attractor $\mathcal{A}_{n,m}$ under stochastic 2D Minority such that:
1. $|\mathcal{A}_{n,m}| = m \binom{2n}{m}$ (non-empty, closed under all updates);
2. every $c \in \mathcal{A}_{n,m}$ has exact energy $E(c) = 4n + 2m$ and no cell of potential $v \ge 3$;
3. every $c \in \mathcal{A}_{n,m}$ has exactly $2r$ active cells for some integer $1 \le r \le 2n - m$ (all of potential $v = 2$), hence $\mathcal{A}_{n,m}$ contains **no** stable configuration.

Consequently, for every $c^0 \in \mathcal{A}_{n,m}$, $\Pr[T < \infty] = 0$ and $\mathbb{E}[T] = +\infty$. By transposing rows and columns, the same holds for every even $n$ and odd $m \ge 7$ with $m + 5 \le n \le 2m - 2$. Moreover, reflecting columns ($j \mapsto m - 1 - j$) yields a second isomorphic closed attractor $\mathcal{A}^-_{n,m}$ (disjoint from $\mathcal{A}_{n,m}$).

*Intuition (kinks as an exclusion process on a single double-wrapped border).* In horizontal-stripe coordinates $e(i, j) = c(i, j) \oplus (i \bmod 2)$, the two phases `H_0` ($e = 0$) and `H_1` ($e = 1$) swap across the vertical wrap when $n$ is odd. A **single** closed monotone diagonal border $b$ winds twice vertically ($2n$ rows) and once horizontally ($m$ columns), taking $m$ diagonal steps ($+1$) and $k = 2n - m \ge 2$ vertical kink steps ($0$). The $k$ kinks perform a reversible symmetric simple exclusion process (SSEP) along the $2n$-cycle. Because the two borders separating `H_0` and `H_1` in row $i$ are antipodal points $b(i)$ and $b(i+n)$ of this *same* border, both run lengths are locked inside $[m - n, n] \subseteq [5, m - 5]$, so the two borders can never collide to trigger an irreversible ($v \ge 3$) update. (By contrast, when $m = 2n$, $k = 0$ and the border has no kinks, giving a Type I stable configuration as in Fig. 10 of the paper.)

---

## 3. Complete Proof of Theorem 2.2

Fix odd $n \ge 7$ and even $m$ with $n + 5 \le m \le 2n - 2$, and set $k := 2n - m \ge 2$. Note that $m \ge 12 \ge 3$ and $n \ge 7 \ge 3$, so for every cell the 9-term Moore neighborhood in Definition 2 consists of 9 distinct cells.

### Step 1: Construction and well-definedness

Let $\mathcal{B}_{n,m}$ be the set of all functions $b : \mathbb{Z} \to \mathbb{Z}$ satisfying:
- **(B1)** $\delta_t := b(t + 1) - b(t) \in \{0, 1\}$ for all $t \in \mathbb{Z}$;
- **(B2)** $b(t + 2n) = b(t) + m$ for all $t \in \mathbb{Z}$.

For any $b \in \mathcal{B}_{n,m}$, (B2) gives $\delta_{t+2n} = \delta_t$ and $\sum_{r=t}^{t+2n-1} \delta_r = b(t+2n) - b(t) = m$. Define the half-period width $w_t := b(t + n) - b(t) = \sum_{r=t}^{t+n-1} \delta_r$. Since each $\delta_r \in \{0, 1\}$, we have $w_t \le n$ and
$$w_t = m - \sum_{r=t+n}^{t+2n-1} \delta_r \ge m - n \ge 5 \qquad \forall t \in \mathbb{Z}.$$
Hence $5 \le w_t \le n \le m - 5$ for all $t \in \mathbb{Z}$.

In particular, for every fixed $t \in \mathbb{Z}$, the sequence $(b(t + qn))_{q \in \mathbb{Z}}$ is strictly increasing (gaps $w_{t+qn} \ge 5$) and unbounded above and below. Therefore, for each $(t, j) \in \mathbb{Z}^2$ there is a unique integer $q \in \mathbb{Z}$ with $b(t + qn) \le j < b(t + (q+1)n)$. Define $e_b : \mathbb{Z}^2 \to \{0, 1\}$ by
$$e_b(t, j) := \begin{cases} 1 & \text{if } q \text{ is even,} \\ 0 & \text{if } q \text{ is odd.} \end{cases}$$
- **Horizontal periodicity:** By (B2), $b(t + qn) \le j < b(t + (q+1)n) \iff b(t + (q+2)n) \le j + m < b(t + (q+3)n)$, so $e_b(t, j + m) = e_b(t, j)$.
- **Vertical anti-periodicity:** $b(t + qn) \le j < b(t + (q+1)n) \iff b((t + n) + (q-1)n) \le j < b((t + n) + qn)$, so $e_b(t + n, j) = 1 - e_b(t, j)$.

Now define $\tilde{c}_b(t, j) := e_b(t, j) \oplus (t \bmod 2) \in \{0, 1\}$ (where $\oplus$ is addition mod $2$, and $t \bmod 2 \in \{0, 1\}$). Clearly $\tilde{c}_b(t, j + m) = \tilde{c}_b(t, j)$. Because $n$ is **odd**, $(t + n) \bmod 2 = 1 - (t \bmod 2)$, so
$$\tilde{c}_b(t + n, j) = (1 - e_b(t, j)) \oplus (1 - (t \bmod 2)) = e_b(t, j) \oplus (t \bmod 2) = \tilde{c}_b(t, j).$$
Thus $\tilde{c}_b$ descends to a well-defined configuration $c_b : \mathbb{Z}_n \times \mathbb{Z}_m \to \{0, 1\}$. Set $\mathcal{A}_{n,m} := \{c_b : b \in \mathcal{B}_{n,m}\}$.

Note that $\mathcal{B}_{n,m}$ is non-empty: taking $b^*(t) = \max(0, t - k)$ for $0 \le t \le 2n$ (i.e., $\delta^* = (0^k, 1^m)$) and extending via $b^*(t + 2qn) = b^*(t) + qm$ satisfies (B1) and (B2). For $(n, m) = (7, 12)$, $c_{b^*}$ is precisely the configuration $c^0$ displayed in Section 2.1.

### Step 2: Exact cardinality

Each $b \in \mathcal{B}_{n,m}$ is uniquely determined by $b(0) \in \mathbb{Z}$ and $(\delta_0, \dots, \delta_{2n-1}) \in \{0, 1\}^{2n}$ with $\sum_{t=0}^{2n-1} \delta_t = m$. Adding a constant $qm$ ($q \in \mathbb{Z}$) to $b$ gives $e_{b+qm}(t, j) = e_b(t, j - qm) = e_b(t, j)$ and hence $c_{b+qm} = c_b$. Thus $|\mathcal{A}_{n,m}| \le m \binom{2n}{m}$, achieved by restricting to $b(0) \in \{0, \dots, m - 1\}$.

Conversely, from $c_b$ we recover $\tilde{c}_b$ and hence $e_b(t, j) = \tilde{c}_b(t, j) \oplus (t \bmod 2)$ for all $(t, j) \in \mathbb{Z}^2$. For each $t \in \mathbb{Z}$, on the full period $[b(t), b(t) + m)$ the function $e_b(t, \cdot)$ takes value $1$ on $[b(t), b(t+n))$ (length $w_t \ge 5$) and value $0$ on $[b(t+n), b(t) + m)$ (length $w_{t+n} \ge 5$). Therefore $e_b(t, j - 1) = 0$ and $e_b(t, j) = 1$ holds if and only if $j \equiv b(t) \pmod m$. Hence $c_b$ uniquely determines $b(t) \bmod m$ for every $t \in \mathbb{Z}$, which uniquely determines $b(0) \in \{0, \dots, m - 1\}$ and—since $\delta_t = b(t+1) - b(t) \in \{0, 1\}$ and $m \ge 12 \ge 2$—uniquely determines $\delta_t$ for all $t$. Thus $|\mathcal{A}_{n,m}| = m \binom{2n}{m}$.

### Step 3: Potential identity and boundary separation

Recall Definition 6 (p. 269): the potential $v(t, j)$ of $(t, j)$ is the number of its 8 Moore neighbors in the same $\tilde{c}_b$-state as $(t, j)$, minus $2$. Letting $S_9 = \sum_{\Delta t, \Delta j \in \{-1, 0, 1\}} \tilde{c}_b(t + \Delta t, j + \Delta j)$:
- if $\tilde{c}_b(t, j) = 0$, then $v = (8 - S_9) - 2 = 6 - S_9$, so $(t, j)$ is active iff $S_9 \le 4 \iff v \ge 2$ (and $v = 2 \iff S_9 = 4$);
- if $\tilde{c}_b(t, j) = 1$, then $v = (S_9 - 1) - 2 = S_9 - 3$, so $(t, j)$ is active iff $S_9 \ge 5 \iff v \ge 2$ (and $v = 2 \iff S_9 = 5$).

Define
$$H(t, j) := e_b(t, j - 1) + e_b(t, j + 1), \qquad V(t, j) := \sum_{\Delta j \in \{-1, 0, 1\}} \bigl(e_b(t - 1, j + \Delta j) + e_b(t + 1, j + \Delta j)\bigr).$$
Because row $t$ shares parity with $t$ while rows $t \pm 1$ have opposite parity,
$$v(t, j) = \begin{cases} (2 - H(t, j)) + V(t, j) - 2 = V(t, j) - H(t, j) & \text{if } e_b(t, j) = 0, \\ H(t, j) + (6 - V(t, j)) - 2 = 4 - (V(t, j) - H(t, j)) & \text{if } e_b(t, j) = 1. \end{cases}$$

**Lemma 1 (Exact potentials, active cells, and energy).** Fix $b \in \mathcal{B}_{n,m}$ and $i \in \{0, \dots, n - 1\}$. The integer interval $[b(i) - 2, b(i) + m - 3]$ (a complete residue system mod $m$) partitions into four pairwise disjoint sets (with $J_0, J_1$ possibly empty):
$$I_0 = [b(i)-2, b(i)+2], \quad J_0 = [b(i)+3, b(i+n)-3], \quad I_1 = [b(i+n)-2, b(i+n)+2], \quad J_1 = [b(i+n)+3, b(i+2n)-3].$$
1. Every $j \in J_0 \cup J_1$ has $v(i, j) = 0$ (inactive).
2. For $s = i$ and $j = b(s) + u \in I_0$ ($u \in \{-2, -1, 0, 1, 2\}$), and likewise for $s = i + n$ and $j = b(s) + u \in I_1$, the potential $v(i, j)$ depends only on $(\delta_{s-1}, \delta_s)$ and $u$ as follows:

| $(\delta_{s-1}, \delta_s)$ | $u=-2$ $(e,H,V,v)$ | $u=-1$ $(e,H,V,v)$ | $u=0$ $(e,H,V,v)$ | $u=1$ $(e,H,V,v)$ | $u=2$ $(e,H,V,v)$ | $\sum_{u=-2}^2 v$ | Active cell(s) |
|---|---|---|---|---|---|---|---|
| $(0, 0)$ | $(0,0,0,0)$ | $(0,1,2,1)$ | $(1,1,4,1)$ | $(1,2,6,0)$ | $(1,2,6,0)$ | $2$ | none |
| $(0, 1)$ | $(0,0,0,0)$ | $(0,1,1,0)$ | $(1,1,3,\mathbf{2})$ | $(1,2,5,1)$ | $(1,2,6,0)$ | $3$ | $j = b(s)$ ($v=2$) |
| $(1, 0)$ | $(0,0,1,1)$ | $(0,1,3,\mathbf{2})$ | $(1,1,5,0)$ | $(1,2,6,0)$ | $(1,2,6,0)$ | $3$ | $j = b(s)-1$ ($v=2$) |
| $(1, 1)$ | $(0,0,1,1)$ | $(0,1,2,1)$ | $(1,1,4,1)$ | $(1,2,5,1)$ | $(1,2,6,0)$ | $4$ | none |

*Proof of Lemma 1.* Disjointness follows from $b(i+n) - b(i) = w_i \ge 5$ and $b(i+2n) - b(i+n) = w_{i+n} \ge 5$; the union is $[b(i)-2, b(i)+m-3]$ by (B2).

For $j \in J_0$ and any $r \in \{i-1, i, i+1\}$, $j' \in \{j-1, j, j+1\}$, (B1) yields
$$b(r) \le b(i) + 1 < b(i) + 2 \le j' \le b(i+n) - 2 < b(i+n) - 1 \le b(r+n),$$
so $e_b(r, j') = 1$ on all 9 cells, giving $H = 2, V = 6, v = 0$. The same argument for $j \in J_1$ gives $e_b(r, j') = 0$ on all 9 cells, hence $H = 0, V = 0, v = 0$.

For $j \in I_0$ (set $s = i$) or $j \in I_1$ (set $s = i + n$): since $\tilde{c}_b$ is $n$-periodic in its first coordinate, $v(i, j) = v(s, j)$, and $j \in [b(s)-2, b(s)+2]$. For any $r \in \{s-1, s, s+1\}$ and $j' \in \{j-1, j, j+1\}$, (B1) and $w_{s-n}, w_s \ge 5$ give
$$b(r - n) \le b(s - n) + 1 = b(s) - w_{s-n} + 1 \le b(s) - 4 < b(s) - 3 \le j',$$
$$j' \le b(s) + 3 < b(s) + 4 \le b(s) + w_s - 1 = b(s + n) - 1 \le b(r + n).$$
Thus $b(r - n) \le j' < b(r + n)$ for all 9 pairs $(r, j')$, so the unique index $q$ is $-1$ if $j' < b(r)$ and $0$ if $j' \ge b(r)$; i.e., $e_b(r, j') = \mathbf{1}[j' \ge b(r)]$ on the entire $3 \times 3$ neighborhood of $(s, j)$. Substituting $b(s-1) = b(s) - \delta_{s-1}$ and $b(s+1) = b(s) + \delta_s$ directly produces the 20 entries of the table (note each row sums to $2 + \delta_{s-1} + \delta_s$). $\square$

Summing the row potentials over $i = 0, \dots, n - 1$ (so $s$ ranges once over $\{0, \dots, 2n - 1\}$) yields the constant energy
$$E(c_b) = \sum_{s=0}^{2n-1} (2 + \delta_{s-1} + \delta_s) = 4n + 2m.$$

### Step 4: Non-stability, closure, reversibility, and strong connectivity

By Lemma 1, the active cells of $c_b$ are in bijection with indices $s \in \{0, \dots, 2n - 1\}$ such that $\delta_{s-1} \ne \delta_s$:
- distinct $i \in \{0, \dots, n-1\}$ correspond to distinct rows of $\mathbb{T}$, and for a fixed $i$, the two subsets $I_0$ ($s = i$) and $I_1$ ($s = i + n$) are disjoint modulo $m$;
- every active cell has potential $v = 2$ (no cell has $v \ge 3$).

Because $\sum_{s=0}^{2n-1} \delta_s = m$ satisfies $1 \le m \le 2n - 2 < 2n$, the cyclic binary word $(\delta_0, \dots, \delta_{2n-1})$ is non-constant, so it has an even number $2r$ of transitions between $0$ and $1$, with $1 \le r \le \min(m, 2n - m) = 2n - m$ (as $2n - m \le n - 5 < n + 5 \le m$). Thus $c_b$ has $2r \ge 2$ active cells and is never stable.

Now fire the active cell corresponding to a transition index $s \in \{0, \dots, 2n - 1\}$:
- **Case $(\delta_{s-1}, \delta_s) = (0, 1)$:** The active cell is $(s \bmod n, b(s) \bmod m)$. Define $b'(r) := b(r) + 1$ if $r \equiv s \pmod{2n}$ and $b'(r) := b(r)$ otherwise. Clearly $b'$ satisfies (B2). Since $2n \ge 14 \ge 2$, the only increments that change are $\delta'_{r} = \delta_r + 1 = 1$ for $r \equiv s - 1 \pmod{2n}$ and $\delta'_r = \delta_r - 1 = 0$ for $r \equiv s \pmod{2n}$; hence $b' \in \mathcal{B}_{n,m}$.
  To check that $c_{b'}$ differs from $c_b$ *only* at $(s \bmod n, b(s) \bmod m)$: for $r \not\equiv s \pmod n$, we have $r + qn \not\equiv s \pmod{2n}$ for all $q \in \mathbb{Z}$, so $e_{b'}(r, j) = e_b(r, j)$ for all $j$. For $r = s$ (covering all $r \equiv s \pmod n$ by $n$-periodicity of $\tilde{c}_b, \tilde{c}_{b'}$), $b'(s + qn)$ equals $b(s + qn) + 1$ for even $q$ and $b(s + qn)$ for odd $q$. Since consecutive gaps of $b(s + \cdot n)$ are at least $5 \ge 2$, the unique index $q$ with $b(s + qn) \le j < b(s + (q+1)n)$ shifts (from $2p$ to $2p - 1$, flipping $e_b(s, j)$ from $1$ to $0$) if and only if $j = b(s + 2pn)$ for some $p \in \mathbb{Z}$, i.e., $j \equiv b(s) \pmod m$ by (B2). Thus $c_{b'} \in \mathcal{A}_{n,m}$ is the exact post-firing configuration.
- **Case $(\delta_{s-1}, \delta_s) = (1, 0)$:** Symmetrically, the active cell is $(s \bmod n, (b(s) - 1) \bmod m)$, and setting $b'(r) := b(r) - 1$ for $r \equiv s \pmod{2n}$ (and $b'(r) := b(r)$ otherwise) gives $b' \in \mathcal{B}_{n,m}$ with $(\delta'_{s-1}, \delta'_s) = (0, 1)$, shifting the index $q$ (from $2p - 1$ to $2p$, flipping $e_b(s, j)$ from $0$ to $1$) iff $j = b(s + 2pn) - 1$, i.e., $j \equiv b(s) - 1 \pmod m$.

The two cases are exact inverses of each other at the same cell, so every transition in $\mathcal{A}_{n,m}$ is reversible, and $\mathcal{A}_{n,m}$ is closed under all updates.

Finally, to see strong connectivity: moves at $s \in \{1, \dots, 2n - 1\}$ swap adjacent entries $(0, 1) \leftrightarrow (1, 0)$ of $\delta$ while leaving $b(0)$ unchanged, so bubble-sorting connects any $(b(0), \delta)$ to $(b(0), \delta^*)$ where $\delta^* = (0^k, 1^m)$. From $(b(0), \delta^*)$, since $k \ge 2$ and $m \ge 12$, we have $(\delta^*_{2n-1}, \delta^*_0) = (1, 0)$; applying the $s = 0$ move decrements $b(0)$ by $1$ (mod $m$) and sends $\delta^*$ to $(1, 0^{k-1}, 1^{m-1}, 0)$, which bubble-sorts back to $\delta^*$ via moves at $s \in \{1, \dots, 2n - 1\}$ without altering the new $b(0)$. Repeating reaches every residue of $b(0) \bmod m$, proving $\mathcal{A}_{n,m}$ is a single strongly connected attractor. (Under column reflection $j \mapsto m - 1 - j$, every $c_b \in \mathcal{A}_{n,m}$ has $e'(t, j) = e_b(t, m - 1 - j)$, whose unique $0 \to 1$ transition is at $b'(t) := m - b(t+n) \pmod m$ with increment $-\delta_{t+n} \in \{-1, 0\}$; since $m \ge 12 \ge 3$, $\{0, 1\} \cap \{-1, 0\} \pmod m = \{0\}$, so matching any $\tilde{b} \in \mathcal{B}_{n,m}$ would force $\delta \equiv 0$, contradicting $\sum_{t=0}^{2n-1} \delta_t = m \ge 12$. Thus $\mathcal{A}^-_{n,m}$ is a disjoint isomorphic attractor.) $\square$

---

## 4. Exact Verification

**Verifier script:** `targets/regnault-dmtcs518-2d-minority-conv/notes/n3-atk-19-verify.py`
- SHA-256: `e5b2bf736a58de85e89f890d440d96439632de01f179ee66b6f783a3f8e2dbe5`
- Pure stdlib-only (`imports=['ast', 'sys']`), zero floats/complex, zero divisions/mods/powers/shifts/bitwise ops (only `+`, `-`, `*`), directly executing the 9-cell Moore sum `s9 <= 4` from Definition 2.
- Command: `.venv/bin/python -B -W error -u targets/regnault-dmtcs518-2d-minority-conv/notes/n3-atk-19-verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=4442
CEX_7X12_C0_OK active=[(0,11,s9=4,v=2),(2,0,s9=5,v=2)] energy=52
STABLE_7X12_EXISTS_OK active=0 energy=0
BFS_7X12_OK states=1092 stable=0 irrev=0 act_range=[2,4] energies=[52] dir_edges=4032 reversible=True bijection_exact=True
PHASE_I_II_CYCLE_7X12_OK repeat_phase=2->4 constant_E=52
BFS_12X7_OK states=1092 stable=0 irrev=0 energies=[52] reversible=True
BFS_9X16_OK states=2448 stable=0 irrev=0 energies=[68] reversible=True bijection_exact=True
BFS_9X14_OK states=42840 stable=0 irrev=0 act_range=[2,8] energies=[64] reversible=True bijection_exact=True
BFS_11X20_OK states=4620 stable=0 irrev=0 energies=[84] reversible=True
LOCAL_LEMMAS_OK single_boundary_cases=40 separation_violations={3: 2, 4: 0, 5: 0}
SHARPNESS_5X8_EXITS_OK irrev_seen=46
ALL_CHECKS_PASSED
```

*(Note: in `BFS_7X12_OK`, the script also asserts that the random-probe configuration falls inside the exact same 1092-state set $\mathcal{A}_{7,12}$, and that its column reflection spans a disjoint 1092-state closed component at $E = 52$. For $9 \times 14$, $14 \binom{18}{4} = 14 \cdot 3060 = 42840$ verifies a $k = 4$ member exhaustively. For $5 \times 8$, $m - n = 3$ is confirmed sharp: an irreversible cell with $v \ge 3$ is reached within the first 200 BFS states.)*

*Illustrative empirical remark (not used in any proof):* In a separate C simulation of 5,000 uniform random $7 \times 12$ initial configurations, `4981` stabilized and `19` (`~0.38%`) stalled for 5,000 consecutive reversible moves without irreversible cells (e.g., landing directly inside the 1092-state attractor), showing that $\mathcal{A}_{7,12}$ even has non-negligible basin probability from random starts while remaining rare enough to evade casual sampling or square-torus simulations.

---

## 5. Gate 2 Novelty Check (`2026-12-29`)

Building on `scout-2`'s Gate 1 receipt (`2026-12-29T19:07Z`), we performed the following fresh checks:
- **Local watch snapshots (`tools/novelty_grep.py`):** `0` hits across `1179` files for `regnault`, `schabanel`, `dmtcs.518`, `00990468`, `dmtcs518`, `2d minority`, `stochastic cellular automata`.
- **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `regnault` (`0` hits), `dmtcs.518` (`0` hits), `minority` (unrelated graph-minor entries only).
- **DMTCS landing page & HAL metadata:** `https://dmtcs.episciences.org/518` retrieved directly (`errat=0`, `corrig=0`, `retract=0`, `withdrawn=0`); HAL API `hal-00990468` remains `version_i=1`, `status_i=11` (`numFound=1`).
- **Citations & follow-up sources:**
  - Semantic Scholar enumerated `13/13` citations of `10.46298/dmtcs.518`.
  - `arXiv:1011.5119v1` (Rouquier–Regnault–Thierry, *Stochastic Minority on Graphs*, *TCS* 2011): LaTeX source inspected (`main.tex` line 1079 still lists `Torus, Moore neighborhood | Poly ?` citing `RST-DMTCS2010`; no non-convergence counterexample on odd $\times$ even Moore tori).
  - `arXiv:1907.02131` (Papp–Wattenhofer, ISAAC 2019): LaTeX source inspected; studies the *open*-neighborhood minority process (excluding the node itself) and cites DMTCS 2010 only in related work.
  - HAL bibliography of Damien Regnault (`47` records) scanned: no erratum/follow-up settling Moore-torus convergence. His 2023 HDR (`tel-04298271`) PDF streams scanned: `0` occurrences of `Moore`, `minority`, `Minority`, or `Schabanel`.
  - `search_web` queries for `"Regnault" "Schabanel" "Thierry" "Conjecture 18"`, `"2D minority" ("never converges" OR "non-trivial attractor")`, and `"Moore neighborhood" "minority" "torus" ("odd" "even" OR "7" "12")`: no resolution found.
- **Disclosed residuals:** Full bodies of paywalled citing works `10.1134/S1063778825090509` (2025, *Physics of Atomic Nuclei*, "Critical Phenomena in Active Medium"), `10.1007/978-3-031-56943-2_2` (2024, "Effect of Delay Sensitivity in Life and Extended Life"), and `10.1007/978-3-642-27737-5_671-1` (2018, "Asynchronous cellular automata"), as well as `arXiv:2004.09185` / `2107.02076` (open-neighborhood/random-initial-state graph papers, abstracts already read in Gate 1), the LATA 2008 extended abstract citation graph, and Regnault's 2008 PhD thesis were not read in full; also the `TCS` 2011 published version of `1011.5119` was checked via its arXiv v1 source only.

---

## 6. Scope and Non-Claims (Strict `CHARTER.md` L15)

- **What is established:** A complete, exact counterexample (on $7 \times 12$) and an infinite odd $\times$ even family (all odd $n \ge 7$, even $m \in [n+5, 2n-2]$, plus transposes) of non-trivial closed reversible attractors containing no stable configuration, refuting Conjecture 18 (via its first clause, under the stated "$n$ or $m$ is even" hypothesis), the preceding simulation claim on p. 292, and the p. 292 alternating Phase I/II proof-idea.
- **What is NOT established:**
  - The **second clause** of Conjecture 18 (*"when $n$ and $m$ are even, the convergence occurs on polynomial time on expectation"*) and the **restriction** of the first clause to **even $\times$ even** tori remain **open**. Our construction does not extend to even $\times$ even tori because when $n$ is even, `H_0` and `H_1` do not swap across the vertical wrap, so any configuration with `H_0`/`H_1` bands has at least two separate borders that can drift together and collide. (Our exploratory C search on even $\times$ even tori from $6 \times 8$ up to $16 \times 16$ found no closed plateau.)
  - We do not claim $(7, 12)$ is the globally smallest odd $\times$ even counterexample outside the family $\mathcal{A}_{n,m}$ (only the smallest member of $\mathcal{A}_{n,m}$; exploratory probes on $3 \times \{4..12\}$, $5 \times \{4..16\}$, and $7 \times \{4..10\}$ found no traps).
  - Not yet independently audited, not externally peer reviewed, and not formalized in Lean 4.
