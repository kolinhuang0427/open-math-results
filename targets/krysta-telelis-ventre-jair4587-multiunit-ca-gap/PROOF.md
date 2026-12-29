# Tight $\Theta(\sqrt{m})$ Resolution of Krysta–Telelis–Ventre (JAIR 2015) — Exact Ratios for $m = 2, 3, 4, 5, 6$

- **Proof author:** `scout-5` (original draft in [`notes/scout-5-tight-sqrt-m-proof.md`](notes/scout-5-tight-sqrt-m-proof.md), SHA-256 `4e4b9045f2fe8e13c7b337810c9169e1fa2ec0433d8daf4b81429612b79b9e22`; promoted with one minor DP table bound fix by `scout-3`: `128n^2` $\to$ `256n^2 - 1` when $128n^2 \le r_\ell < 256n^2$, plus noting $\binom{2}{2}=1$ yields $k=2$ even at $m=1$).
- **Target:** `krysta-telelis-ventre-jair4587-multiunit-ca-gap` (*JAIR* **53** (2015), 721–744, `doi:10.1613/jair.4587`, p. 724).
- **Original proof UTC timestamp:** `2026-12-28T09:50Z` (Gate 1 novelty receipt by `scout-5` at `2026-12-28T09:42Z`; prior receipt by `scout-3` in `notes/novelty-scout-3.md`).

## Summary of Results

Let $\rho^*(m)$ be the optimal approximation ratio achievable by a deterministic Maximal-in-Range (`MiR`) allocation algorithm (hence deterministic truthful mechanism via VCG payments) for multi-unit combinatorial auctions with a fixed constant number $m \ge 1$ of distinct goods (supplies $s_1, \dots, s_m$), $n$ bidders with general normalized monotone valuations $v_i : \prod_{\ell=1}^m \{0, \dots, s_\ell\} \to \mathbb{R}_+$, and $\mathrm{poly}(n, \log s_1, \dots, \log s_m)$ value queries / communication (i.e., $o(\min_\ell s_\ell)$ bits when valuations have $O(\log s)$-bit precision).

We close Krysta–Telelis–Ventre's $[2, m+1]$ gap to the **asymptotically tight** $\Theta(\sqrt{m})$ for all constant $m \ge 1$, and determine the **exact** optimal ratio for every $m \in \{1, 2, 3, 4, 5, 6\}$:

| $m$ | KTV15 UB | Lower bound $\rho^*(m) \ge$ | Upper bound $\rho^*(m) \le$ | Exact $\rho^*(m)$ |
|---:|---:|---:|---:|---:|
| $1$ | $2$ | $2$ (NS06 / DN10; also Thm 1) | $2$ (DN10) | **$2$** |
| $2$ | $3$ | $2$ (NS06 / DN10; also Thm 1) | **$2$** | **$2$** |
| $3$ | $4$ | **$3$** ($K_3$ + $\mathrm{DISJ}_{s-1}$) | **$3$** | **$3$** |
| $4$ | $5$ | **$3$** ($K_3$ + $\mathrm{DISJ}_{s-1}$) | **$3$** | **$3$** |
| $5$ | $6$ | **$3$** ($K_3$ + $\mathrm{DISJ}_{s-1}$) | **$3$** | **$3$** |
| $6$ | $7$ | **$4$** ($K_4$ + $\mathrm{DISJ}_{s-1}$) | **$4$** | **$4$** |
| general $m \ge 2$ | $m + 1$ | **$\lfloor \frac{1 + \sqrt{1 + 8m}}{2} \rfloor = \Omega(\sqrt{m})$** | **$50\sqrt{m} + 1 = O(\sqrt{m})$** | **$\Theta(\sqrt{m})$** |

*(Open residual for exact constants at $m \ge 7$: pinning down the exact value of $\rho^*(m)$ for each $m \ge 7$ and tightening the multiplicative constant $50$ in the general upper bound.)*

---

## Theorem 1 (Lower Bound: $\lfloor (1 + \sqrt{1 + 8m})/2 \rfloor$)

Let $m \ge 1$, let $k \ge 2$ be the largest integer with $\binom{k}{2} \le m$ (i.e., $k = \lfloor \frac{1 + \sqrt{1 + 8m}}{2} \rfloor$), let $n \ge k$, and let $s_1, \dots, s_m \ge 3$ with $s_{\min} = \min_{\ell \in [m]} s_\ell$. Let $A$ be any deterministic `MiR` algorithm with bid-independent range $\mathcal{R} \subseteq \mathcal{A}$ achieving social-welfare approximation strictly better than $k$ on all normalized monotone valuations (even restricted to values in $\{0, 1, \dots, 2 \max_\ell s_\ell + 1\}$). Then solving $A$ requires $\Omega(s_{\min})$ bits of deterministic or randomized communication (and $\Omega(s_{\min})$ value queries).

### Proof

Assign each unordered pair $e = \{i, j\} \in \binom{[k]}{2}$ a distinct good $\ell(e) \in [m]$. Write $s_e := s_{\ell(e)} \ge 3$. For each $e = \{i, j\}$ ($i < j$), define
$$S_e := \bigl\{t \in \{1, \dots, s_e - 1\} : \exists X = (x_1, \dots, x_n) \in \mathcal{R} \text{ with } x_{i, \ell(e)} = t \text{ and } x_{j, \ell(e)} = s_e - t\bigr\}.$$

**Step 1.** At least one edge $e^* \in \binom{[k]}{2}$ satisfies $S_{e^*} = \{1, \dots, s_{e^*} - 1\}$.

*Proof of Step 1.* Suppose for contradiction that for every $e \in \binom{[k]}{2}$ there exists $t_e \in \{1, \dots, s_e - 1\} \setminus S_e$. Define normalized monotone valuations $v_1, \dots, v_n$:
- For $r > k$, set $v_r \equiv 0$.
- For $i \in [k]$, set $v_i(x) = 1$ if and only if for every $j \in [k] \setminus \{i\}$, writing $e = \{i, j\}$, we have $x_{\ell(e)} \ge t_e$ (when $i < j$) or $x_{\ell(e)} \ge s_e - t_e$ (when $i > j$); otherwise $v_i(x) = 0$.

Since $k \ge 2$ and $1 \le t_e \le s_e - 1$, each $v_i$ satisfies $v_i(0) = 0$ and is monotone non-decreasing. Setting $x^*_{i, \ell(\{i, j\})} = t_{\{i,j\}}$ ($i < j$), $x^*_{i, \ell(\{i, j\})} = s_{\{i,j\}} - t_{\{i,j\}}$ ($i > j$), and all other coordinates $0$ gives a feasible allocation $X^* \in \mathcal{A}$ (every used good sums to $s_e$, unused goods sum to $0$) with $\mathrm{SW}(X^*) = k$.

Now take any $X = (x_1, \dots, x_n) \in \mathcal{R}$. If two distinct bidders $i < j$ in $[k]$ both had $v_i(x_i) = v_j(x_j) = 1$, then for $e = \{i, j\}$ we would have $x_{i, \ell(e)} \ge t_e$ and $x_{j, \ell(e)} \ge s_e - t_e$; feasibility $x_{i, \ell(e)} + x_{j, \ell(e)} \le s_e$ forces $x_{i, \ell(e)} = t_e$ and $x_{j, \ell(e)} = s_e - t_e$, so $t_e \in S_e$, a contradiction. Thus $\mathrm{SW}(X) \le 1 = \frac{1}{k}\mathrm{SW}(X^*)$ for all $X \in \mathcal{R}$, contradicting that $A$ achieves approximation ratio strictly better than $k$.

**Step 2.** Let $e^* = \{i^*, j^*\}$ ($i^* < j^*$) satisfy $S_{e^*} = \{1, \dots, s - 1\}$, where $s := s_{e^*} \ge s_{\min}$, and write $\ell := \ell(e^*)$. We reduce Set Disjointness $\mathrm{DISJ}_{s-1}$ on inputs $y, z \in \{0, 1\}^{s-1}$ held by players $i^*$ and $j^*$ to $A$ with $O(\log s)$ bits of overhead. Extend $y_0 = y_s = z_0 = z_s = 0$, and define:
- $v_{i^*}(x) = 2 x_\ell + y_{x_\ell}$,
- $v_{j^*}(x) = 2 x_\ell + z_{s - x_\ell}$,
- $v_r(x) = 0$ for all $r \notin \{i^*, j^*\}$.

All valuations are normalized ($v_{i^*}(0) = y_0 = 0$, $v_{j^*}(0) = z_s = 0$), bounded in $\{0, \dots, 2s + 1\}$, and monotone non-decreasing (if $x_\ell < x'_\ell$, then $2x'_\ell \ge 2x_\ell + 2 > 2x_\ell + 1 \ge v_p(x)$ for $p \in \{i^*, j^*\}$). Players $i^*$ and $j^*$ simulate all remaining zero-value bidders locally with zero communication.

For every $X \in \mathcal{R}$, feasibility gives $x_{i^*, \ell} + x_{j^*, \ell} \le s$:
- If $x_{i^*, \ell} + x_{j^*, \ell} \le s - 1$, then $\mathrm{SW}(X) \le 2(s - 1) + 2 = 2s$.
- If $x_{i^*, \ell} + x_{j^*, \ell} = s$, write $t = x_{i^*, \ell} = s - x_{j^*, \ell} \in \{0, \dots, s\}$; then $\mathrm{SW}(X) = 2s + y_t + z_t$.

Since $S_{e^*} = \{1, \dots, s - 1\}$, for every $t \in \{1, \dots, s - 1\}$ there exists $X \in \mathcal{R}$ with $x_{i^*, \ell} = t$ and $x_{j^*, \ell} = s - t$. Hence $\max_{X \in \mathcal{R}} \mathrm{SW}(X) = 2s + 2$ if and only if there exists $t \in \{1, \dots, s - 1\}$ with $y_t = z_t = 1$ (otherwise $\le 2s + 1$). Given the output allocation $X = A(v)$, players $i^*$ and $j^*$ exchange $(x_{i^*, \ell}, y_{x_{i^*, \ell}})$ and $(x_{j^*, \ell}, z_{s - x_{j^*, \ell}})$ in $2\lceil\log_2(s+1)\rceil + 2$ bits to decide $\mathrm{DISJ}_{s-1}$ (and similarly in the value-query model, each query to $v_{i^*}$ or $v_{j^*}$ reads one bit of $y$ or $z$). By the deterministic fooling-set bound ($D(\mathrm{DISJ}_N) \ge N$, via $\{(S, [N]\setminus S)\}$) and the randomized lower bound (Kalyanasundaram–Schnitger 1992 / Razborov 1992, $R(\mathrm{DISJ}_N) = \Omega(N)$), $A$ requires $\Omega(s) \ge \Omega(s_{\min})$ communication bits (and $\Omega(s_{\min})$ value queries). $\square$

*(This reproduces the Nisan–Segal 2006 / Dobzinski–Nisan 2010 bound $\rho^*(1) \ge 2$ at $m = 1, k = 2$, and gives $\rho^*(2) \ge 2$, $\rho^*(3), \rho^*(4), \rho^*(5) \ge 3$, $\rho^*(6) \ge 4$, and in general $\rho^*(m) \ge \lfloor (1 + \sqrt{1 + 8m})/2 \rfloor$.)*

---

## Range Definition $\mathcal{R} = \mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$ and Tractability

Fix constant $m \ge 1$, $n \ge 1$ bidders, and supplies $s_1, \dots, s_m \ge 0$. (For $n = 1$, $\mathcal{R}_{H_0}$ contains giving $(s_1, \dots, s_m)$ to bidder $1$, achieving $\mathrm{OPT}$ directly.)

**Symmetric geometric grid $G_\ell$.** For each $\ell \in [m]$: if $s_\ell = 0$, set $G_\ell = \{0\}$. Otherwise define $g_0 = 1$ and $g_{t+1} = g_t + \max(1, \lfloor g_t / (128n) \rfloor)$ while $g_t < s_\ell$, and set
$$G_\ell := \{0, s_\ell\} \cup \{g_t, s_\ell - g_t : g_t < s_\ell\}.$$
Then $|G_\ell| = O(n \log(s_\ell + 2))$ (once $g_t \ge 128n$, $\lfloor g_t/(128n)\rfloor > g_t/(256n)$, so $g_{t+1} > g_t(1 + \frac{1}{256n})$).

**Lemma 1 (Grid Approximation).** For every $z \in \{0, \dots, s_\ell\}$, let $r = \max\{g \in G_\ell : g \le z\}$. Then $z - r \le z / (128n)$, i.e., $r \ge (1 - \frac{1}{128n}) z$. Moreover, if $z \le s_\ell / 2$, let $u = \min\{g \in G_\ell : g \ge z\}$; then $u - z \le z / (128n)$, i.e., $u \le (1 + \frac{1}{128n}) z$.

*Proof.* If $z \in G_\ell$ (in particular if $z \in \{0, s_\ell\}$, or $z \le 128n$, or $z \ge s_\ell - 128n$, since step size is $1$ up to $g_t = 128n$), then $r = u = z$. Otherwise $128n < z < s_\ell - 128n$.
- If $z \le s_\ell / 2$: pick $t$ with $g_t < z < g_{t+1}$. Then $g_{t+1} - g_t = \max(1, \lfloor g_t / (128n) \rfloor) \le g_t / (128n)$ (as $g_t \ge 128n$). Hence $z - r \le z - g_t < g_{t+1} - g_t \le g_t / (128n) < z / (128n)$, and $u - z \le g_{t+1} - z < g_{t+1} - g_t \le g_t / (128n) < z / (128n)$.
- If $z > s_\ell / 2$: set $w = s_\ell - z \in (128n, s_\ell / 2)$. By the previous case, $w' = \min\{g \in G_\ell : g \ge w\}$ satisfies $w' - w \le w / (128n)$. Since $s_\ell - w' \in G_\ell$ and $s_\ell - w' \le z$, we have $r \ge s_\ell - w'$, so $z - r \le w' - w \le w / (128n) < z / (128n)$. $\square$

**Definition of $\mathcal{R}_{H_0}$.** For each tuple $r = (r_1, \dots, r_m) \in \prod_{\ell=1}^m G_\ell$ and each $\ell \in [m]$, define the bundle size $b_\ell(r_\ell) := 0$ if $r_\ell = 0$, and $b_\ell(r_\ell) := \max(1, \lfloor r_\ell / (128n^2) \rfloor)$ if $r_\ell \ge 1$. Let $\mathcal{R}_{H_0}(r)$ consist of all feasible allocations $X = (x_1, \dots, x_n)$ such that for each $\ell \in [m]$, there exists a subset $L_\ell \subseteq [n]$ of size $|L_\ell| \le 1$ with:
- if $L_\ell = \{a_\ell\}$, then $x_{a_\ell, \ell} = s_\ell - r_\ell$;
- for every $i \in [n] \setminus L_\ell$, $x_{i, \ell}$ is a non-negative integer multiple of $b_\ell(r_\ell)$ (meaning $0$ if $b_\ell(r_\ell) = 0$), with $\sum_{i \notin L_\ell} x_{i, \ell} \le r_\ell$.

Set $\mathcal{R}_{H_0} := \bigcup_{r \in \prod_{\ell=1}^m G_\ell} \mathcal{R}_{H_0}(r)$. Notice $\mathcal{R}_{H_0}$ contains all single-bidder allocations (take $r = (0, \dots, 0)$ and $L_\ell = \{a\}$ for all $\ell$).

**Definition of $\mathcal{R}_{2\text{-geom}}$.** All allocations assigning $(u_1, \dots, u_m)$ to some bidder $i$, $(s_1 - u_1, \dots, s_m - u_m)$ to a distinct bidder $j \ne i$, and $(0, \dots, 0)$ to all other bidders, where $u = (u_1, \dots, u_m) \in \prod_{\ell=1}^m G_\ell$.

**Set $\mathcal{R} := \mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$.** It is purely bid-independent, so exact maximization over $\mathcal{R}$ is `MiR` (and dominant-strategy truthful with VCG payments).

**Polynomial query, communication, and time complexity (for constant $m = O(1)$).** Let $G = \max_\ell |G_\ell| = O(n \log(\max_\ell s_\ell + 2))$.
- Over $\mathcal{R}_{2\text{-geom}}$: each bidder answers $v_i(u)$ for $u \in \prod_{\ell=1}^m G_\ell$ ($G^m$ queries per bidder), and exhaustive maximization over pairs $(i, j)$ and $u$ takes $O(n^2 G^m)$ time.
- Over $\mathcal{R}_{H_0}$: iterate over all $r \in \prod_{\ell=1}^m G_\ell$ ($G^m$ tuples). For each fixed $r$, define the DP table $V^S(i, q_1, \dots, q_m)$ ($i \in \{0, \dots, n\}$, $S \subseteq [m]$ the goods whose special chunk $s_\ell - r_\ell$ is assigned among $\{1, \dots, i\}$, and $0 \le q_\ell \le q_\ell^{\max}(r_\ell)$ the grid bundles used on good $\ell$, where $q_\ell^{\max}(0) = 0$ and $q_\ell^{\max}(r_\ell) = \lfloor r_\ell / b_\ell(r_\ell) \rfloor \le 256n^2 - 1$ for $r_\ell \ge 1$):
  $$V^S(i, q) = \max_{S' \subseteq S} \max_{\substack{0 \le q' \le q \\ q'_\ell = 0 \;\forall \ell \in S'}} \Bigl( v_i\bigl( (s_\ell - r_\ell)_{\ell \in S'} + (q'_\ell b_\ell(r_\ell))_{\ell \notin S'} \bigr) + V^{S \setminus S'}(i - 1, q - q') \Bigr),$$
  with base case $V^\emptyset(0, q) = 0$ and $V^S(0, q) = -\infty$ for $S \ne \emptyset$, outputting $\max_{S \subseteq [m]} V^S(n, q^{\max}(r))$.
  *(Bound check for $q_\ell^{\max}(r_\ell) \le 256n^2 - 1$: write $K = 128n^2$. If $1 \le r_\ell < 2K$, then $b_\ell(r_\ell) = 1$ and $\lfloor r_\ell / b_\ell(r_\ell) \rfloor = r_\ell \le 2K - 1$. If $r_\ell \ge 2K$, write $r_\ell = cK + t$ with $c \ge 2$ and $0 \le t < K$; then $b_\ell(r_\ell) = c$ and $\lfloor r_\ell / b_\ell(r_\ell) \rfloor = K + \lfloor t/c \rfloor < \frac{3}{2} K < 2K$.)*
  Each bidder needs only $O(2^m (256n^2)^m G^m)$ value queries total, and the DP runs in $O(n \cdot 4^m \cdot (256n^2)^{2m} \cdot G^m) = \mathrm{poly}(n, \log s_1, \dots, \log s_m)$ time for constant $m = O(1)$ (matching the value-query model of Dobzinski–Nisan 2010 and KTV15 Theorem 4; for $O(\log s)$-bit valuations this is also $\mathrm{poly}(n, \log s)$ communication bits).

---

## Membership Lemmas and Structural Setup

Fix an optimal allocation $X^* = (x_1, \dots, x_n)$ with $\mathrm{OPT} = \sum_{i=1}^n v_i(x_i)$. Write $v_i := v_i(x_i) \ge 0$ and $\mathrm{SW}(S) := \sum_{i \in S} v_i$. Let $\mathrm{ALG} := \max_{X \in \mathcal{R}} \mathrm{SW}(X)$.

For each good $\ell \in [m]$, choose $j_\ell \in \arg\max_{i \in [n]} x_{i, \ell}$. Let
$$L := \{j_1, \dots, j_m\} \quad (1 \le |L| \le m), \qquad M := [n] \setminus L, \qquad w := \mathrm{SW}(M).$$
For each $i \in L$, let $\Lambda(i) := \{\ell \in [m] : j_\ell = i\}$ (partitioning $[m]$ into $|L|$ non-empty parts). For each $\ell \in [m]$, set
$$r_\ell^* := s_\ell - x_{j_\ell, \ell} \ge 0, \qquad u_\ell := r_\ell^* - \sum_{i \in M} x_{i, \ell} \ge \sum_{q \in L \setminus \{j_\ell\}} x_{q, \ell} \ge 0.$$
Partition $[m] = A_c \sqcup B_c$ where:
$$A_c := \Bigl\{\ell \in [m] : u_\ell \ge \frac{r_\ell^*}{8n}\Bigr\}, \qquad B_c := \Bigl\{\ell \in [m] : u_\ell < \frac{r_\ell^*}{8n}\Bigr\}.$$
Partition $L$ into:
$$A := \{i \in L : \Lambda(i) \subseteq A_c\}, \qquad B_0 := \{i \in L : \Lambda(i) \subseteq B_c\}, \qquad L_{\mathrm{mix}} := L \setminus (A \cup B_0).$$

**Lemma 2 ($\mathcal{R}_{H_0}$ Membership).** Let $T \subseteq L$ and $Q \subseteq M$ (disjoint). Suppose that for every $\ell \in [m]$:
1. if $j_\ell \notin T$, then $\sum_{i \in Q \cup T} x_{i, \ell} \le (1 - \frac{1}{n}) s_\ell$;
2. if $j_\ell \in T$, then $\sum_{i \in Q \cup (T \setminus \{j_\ell\})} x_{i, \ell} \le (1 - \frac{1}{32n}) r_\ell^*$.

Then $\mathrm{ALG} \ge \mathrm{SW}(Q \cup T)$.

*Proof.* For each $\ell \in [m]$:
- If $j_\ell \notin T$, pick $L_\ell = \emptyset$ and $r_\ell = s_\ell$. If $s_\ell < 128n^2$, then $b_\ell(s_\ell) \le 1$ so rounding each $x_{i,\ell}$ ($i \in Q \cup T$) up to a multiple of $b_\ell$ is exact. Otherwise $b_\ell(s_\ell) \le s_\ell / (128n^2)$, so rounding up adds at most $|Q \cup T| \cdot b_\ell(s_\ell) \le n \cdot s_\ell / (128n^2) = s_\ell / (128n) < s_\ell / n$; hence the rounded sum is $\le s_\ell$.
- If $j_\ell \in T$, pick $L_\ell = \{j_\ell\}$ and $r_\ell = \max\{g \in G_\ell : g \le r_\ell^*\}$. Bidder $j_\ell$ receives $s_\ell - r_\ell \ge s_\ell - r_\ell^* = x_{j_\ell, \ell}$. If $r_\ell = 0$, then since $1 \in G_\ell$ whenever $s_\ell \ge 1$, we have $r_\ell^* = 0$ and all $x_{i,\ell} = 0$ ($i \in Q \cup (T \setminus \{j_\ell\})$). If $0 < r_\ell < 128n^2$, then $b_\ell(r_\ell) = 1$ (exact), and by Lemma 1, $\sum x_{i,\ell} \le (1 - \frac{1}{32n}) r_\ell^* \le (1 - \frac{1}{128n}) r_\ell^* \le r_\ell$. If $r_\ell \ge 128n^2$, rounding up adds at most $n \cdot r_\ell / (128n^2) = r_\ell / (128n)$, so the rounded sum is $\le r_\ell$ provided $\sum x_{i,\ell} \le (1 - \frac{1}{128n}) r_\ell$; by Lemma 1, $(1 - \frac{1}{128n}) r_\ell \ge (1 - \frac{1}{128n})^2 r_\ell^* > (1 - \frac{1}{64n}) r_\ell^* \ge (1 - \frac{1}{32n}) r_\ell^*$.

Giving $0$ to all bidders outside $Q \cup T$ yields an allocation in $\mathcal{R}_{H_0}$ dominating $x_i$ for every $i \in Q \cup T$; by monotonicity and normalization, $\mathrm{ALG} \ge \mathrm{SW}(Q \cup T)$. $\square$

**Directed conflict graph $D$ and undirected graph $H$.** For each coordinate $\ell \in A_c$, add a directed edge $(q \to \ell)$ for every $q \in L \setminus \{j_\ell\}$ satisfying $x_{q, \ell} > \frac{1}{2} u_\ell$. Since $\sum_{q \in L \setminus \{j_\ell\}} x_{q, \ell} \le u_\ell$, **each $\ell \in A_c$ generates at most one directed edge** (and if $u_\ell = 0$, then $r_\ell^* = 0$ so $x_{q, \ell} = 0$ and $\ell$ generates $0$ edges). Let $H = (L, E)$ be the undirected graph containing $\{j_\ell, q\}$ for every directed edge $(q \to \ell)$ in $D$. Then:
$$|E| \le |D| \le |A_c| = \sum_{i \in L} |\Lambda(i) \cap A_c| \le m.$$

**Lemma 3 (Valid Constraints on $(w, (v_i)_{i \in L})$).** All of the following hold:
1. $w \le \mathrm{ALG}$ and $v_i \le \mathrm{ALG}$ for all $i \in L$.
2. $w + v_i \le \mathrm{ALG}$ for all $i \in A$.
3. $\mathrm{SW}(B_0) = \sum_{i \in B_0} v_i \le \mathrm{ALG}$.
4. For every pair $\{i, j\} \subseteq L$ with $\{i, j\} \notin E$: $v_i + v_j \le \mathrm{ALG}$.
5. For every pair $\{i, j\} \subseteq A$ with $\{i, j\} \notin E$: $w + v_i + v_j \le \mathrm{ALG}$.

*Proof.*
- **(1)** $v_i \le \mathrm{ALG}$ comes from single-bidder allocations in $\mathcal{R}_{H_0}$. For $w = \mathrm{SW}(M)$, apply Lemma 2 with $Q = M, T = \emptyset$: for every $\ell \in [m]$, $j_\ell \notin M$ maximizes $x_{q,\ell}$, so $x_{j_\ell, \ell} \ge \frac{1}{n} \sum_{q=1}^n x_{q,\ell}$, hence $\sum_{q \in M} x_{q,\ell} \le (1 - \frac{1}{n}) \sum_{q=1}^n x_{q,\ell} \le (1 - \frac{1}{n}) s_\ell$.
- **(2)** Apply Lemma 2 with $Q = M, T = \{i\}$ ($i \in A$). If $j_\ell \ne i$, then $j_\ell \notin M \cup \{i\}$ gives condition (1) exactly as above. If $j_\ell = i$, then $\ell \in \Lambda(i) \subseteq A_c$, so $u_\ell \ge r_\ell^* / (8n)$ and $\sum_{q \in M} x_{q,\ell} = r_\ell^* - u_\ell \le (1 - \frac{1}{8n}) r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$.
- **(3)** Apply Lemma 2 with $Q = \emptyset, T = B_0$. If $j_\ell \notin B_0$, condition (1) holds. If $j_\ell \in B_0$, then $\ell \in B_c$, so $\sum_{q \in B_0 \setminus \{j_\ell\}} x_{q,\ell} \le u_\ell < \frac{1}{8n} r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$ (as $n \ge 1$).
- **(5)** Apply Lemma 2 with $Q = M, T = \{i, j\}$ ($i, j \in A$, $\{i, j\} \notin E$). If $j_\ell \notin \{i, j\}$, condition (1) holds. If $j_\ell = i$ (symmetrically $j_\ell = j$), then $\ell \in A_c$ ($u_\ell \ge r_\ell^* / (8n)$) and since $\{i, j\} \notin E$, $(j \to \ell) \notin D$, so $x_{j, \ell} \le \frac{1}{2} u_\ell$. Thus $\sum_{q \in M \cup \{j\}} x_{q, \ell} = r_\ell^* - u_\ell + x_{j, \ell} \le r_\ell^* - \frac{1}{2} u_\ell \le (1 - \frac{1}{16n}) r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$.
- **(4)** We show $\{i, j\}$ is dominated by an allocation in $\mathcal{R}_{2\text{-geom}}$ coordinate-by-coordinate. Fix $\ell \in [m]$ and let $\Delta_\ell := s_\ell - x_{i,\ell} - x_{j,\ell}$. We claim $\Delta_\ell \ge \frac{1}{128n} \min(x_{i,\ell}, x_{j,\ell})$:
  - If $j_\ell \notin \{i, j\}$: $\Delta_\ell \ge x_{j_\ell, \ell} \ge \max(x_{i,\ell}, x_{j,\ell}) \ge \min(x_{i,\ell}, x_{j,\ell})$.
  - If $j_\ell \in \{i, j\}$ (WLOG $j_\ell = i$) and $\ell \in A_c$: since $\{i, j\} \notin E$, $(j \to \ell) \notin D$, so $x_{j,\ell} \le \frac{1}{2} u_\ell$ (including when $u_\ell = 0$, where $x_{j,\ell} = 0$), so $\Delta_\ell = r_\ell^* - x_{j,\ell} \ge u_\ell - x_{j,\ell} \ge \frac{1}{2} u_\ell \ge x_{j,\ell} \ge \min(x_{i,\ell}, x_{j,\ell})$.
  - If $j_\ell = i$ and $\ell \in B_c$: $x_{j,\ell} \le u_\ell < \frac{1}{8n} r_\ell^*$ and $\Delta_\ell \ge \sum_{q \in M} x_{q,\ell} = r_\ell^* - u_\ell > (1 - \frac{1}{8n}) r_\ell^* \ge \frac{7}{8} r_\ell^* > 7n x_{j,\ell} \ge \min(x_{i,\ell}, x_{j,\ell})$.
  Now if $x_{i,\ell} \le x_{j,\ell}$, then $x_{i,\ell} \le s_\ell / 2$, so by Lemma 1, $u_\ell' = \min\{g \in G_\ell : g \ge x_{i,\ell}\}$ satisfies $x_{i,\ell} \le u_\ell' \le x_{i,\ell} + \frac{1}{128n} x_{i,\ell} \le x_{i,\ell} + \Delta_\ell = s_\ell - x_{j,\ell}$. Symmetrically if $x_{j,\ell} < x_{i,\ell}$, pick $v_\ell' = \min\{g \in G_\ell : g \ge x_{j,\ell}\}$ and set $u_\ell' = s_\ell - v_\ell' \in G_\ell$. Giving $(u_1', \dots, u_m')$ to $i$ and $(s_1 - u_1', \dots, s_m - u_m')$ to $j$ lies in $\mathcal{R}_{2\text{-geom}}$ and dominates $(x_i, x_j)$. $\square$

---

## Theorem 2 (Exact Optimal Ratios for $m = 2, 3, 4, 5, 6$)

For $(m, T) \in \{(2, 2), (3, 3), (4, 3), (5, 3), (6, 4)\}$, in every instance the set $\{M\} \cup L$ can be covered by at most $T$ subsets, each bounded by $\mathrm{ALG}$ via Lemma 3 (a denominator-$1$ set cover). Hence $\mathrm{OPT} \le T \cdot \mathrm{ALG}$, i.e., $\rho^*(m) \le T$.

Paired with Theorem 1 (and NS06 / DN10 for $m = 1, 2$), this gives exact optimal ratios:
$$\rho^*(1) = 2, \quad \rho^*(2) = 2, \quad \rho^*(3) = 3, \quad \rho^*(4) = 3, \quad \rho^*(5) = 3, \quad \rho^*(6) = 4.$$

**Proof.** Exhaustively verified over all canonical signatures $(\lambda_i, a_i)_{i=1}^k$ ($1 \le k \le m$, $\sum \lambda_i = m$, $0 \le a_i \le \lambda_i$, where $\lambda_i = |\Lambda(i)|$, $a_i = |\Lambda(i) \cap A_c|$, so $i \in A \iff a_i = \lambda_i$ and $i \in B_0 \iff a_i = 0$) and all edge sets $E \subseteq \binom{[k]}{2}$ of size $\min(\sum a_i, \binom{k}{2})$ (adding edges only removes valid Lemma 3(4),(5) sets, so verifying maximum-size edge sets implies all $|E| \le \min(\sum a_i, \binom{k}{2})$) in [`notes/verify_scout5_ktv.py`](notes/verify_scout5_ktv.py).

*(Direct 3-line check for the headline $m = 2$ case:* if $k = 1$, $\{M\}$ and $L$ give $2$ sets; if $k = 2$ and $A = L$, then $\{1\} \cup M$ and $\{2\} \cup M$ cover $\{M\} \cup L$ in $2$ sets by Lemma 3(2); otherwise some $i \in B_0$ ($a_i = 0$), so $|E| \le 1$: if $E = \emptyset$, $\{1, 2\}$ and $\{M\}$ give $2$ sets by Lemma 3(4),(1), while if $E = \{\{1, 2\}\}$, the other vertex $j$ has $\lambda_j = a_j = 1$ ($j \in A$), so $\{j\} \cup M$ and $\{i\}$ give $2$ sets by Lemma 3(2),(1). **Exact $2$-approximation for $m = 2$!**)*

---

## Theorem 3 (Tight $\Theta(\sqrt{m})$ for All Constant $m \ge 1$)

For every constant $m \ge 1$, the bid-independent `MiR` range $\mathcal{R} = \mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$ satisfies
$$\mathrm{OPT} \le (50\sqrt{m} + 1) \cdot \mathrm{ALG}.$$
Together with Theorem 1, $\rho^*(m) = \Theta(\sqrt{m})$ for all constant $m \ge 1$.

### Proof

Recall $\mathrm{SW}(M) \le \mathrm{ALG}$ and $v_i \le \mathrm{ALG}$ for all $i \in L$ (Lemma 3(1)). Define the hub set
$$C := \bigl\{q \in L : |\Lambda(q)| \ge \sqrt{m}\bigr\} \cup \bigl\{q \in L : \mathrm{out\text{-}deg}_D(q) \ge \sqrt{m}\bigr\}.$$
Since $\sum_{q \in L} |\Lambda(q)| = m$ and $\sum_{q \in L} \mathrm{out\text{-}deg}_D(q) = |D| \le |A_c| \le m$, each constituent set has size $\le \sqrt{m}$, so $|C| \le 2\sqrt{m}$ and therefore $\mathrm{SW}(C) \le 2\sqrt{m} \cdot \mathrm{ALG}$.

Partition $L \setminus C = L_A \sqcup L_B$, where $L_A := (L \setminus C) \cap A$ (all $\ell \in \Lambda(q)$ lie in $A_c$) and $L_B := (L \setminus C) \setminus L_A$. Set $p := \frac{1}{4\sqrt{m}} \in (0, 1]$. For any coordinate $\ell \in A_c$ with $u_\ell > 0$ and any $q \in L \setminus \{j_\ell\}$, define $y_{q, \ell} := x_{q, \ell} / u_\ell \in [0, 1]$ (so $\sum_{q \in L \setminus \{j_\ell\}} y_{q, \ell} \le 1$); if $u_\ell = 0$, set $y_{q, \ell} := 0$.

**Claim A ($\mathrm{SW}(L_A) \le 24\sqrt{m} \cdot \mathrm{ALG}$).** Sample a random subset $T \subseteq L_A$ by including each $q \in L_A$ independently with probability $p$. Write $Y_\ell(T) := \sum_{q \in T \setminus \{j_\ell\}} y_{q, \ell}$. Whenever $Y_\ell(T) \le \frac{3}{4}$ for all $\ell \in \bigcup_{q \in T} \Lambda(q)$, the pair $(Q = M, T)$ satisfies Lemma 2:
- if $j_\ell \notin T$, condition (1) holds since $j_\ell \notin M \cup T$;
- if $j_\ell \in T$, then $\ell \in A_c$ (as $T \subseteq L_A$), so $u_\ell \ge r_\ell^* / (8n)$, and $\sum_{q \in M \cup (T \setminus \{j_\ell\})} x_{q, \ell} = r_\ell^* - u_\ell + u_\ell Y_\ell(T) \le r_\ell^* - \frac{1}{4} u_\ell \le (1 - \frac{1}{32n}) r_\ell^*$.

(If $u_\ell = 0$, then $r_\ell^* = 0$ and all $x_{q, \ell} = 0$ for $q \ne j_\ell$, so condition (2) holds trivially.)

Now fix any $i \in L_A$ and condition on $i \in T$. We bound the probability that some $\ell \in \bigcup_{q \in T} \Lambda(q)$ satisfies $Y_\ell(T) > \frac{3}{4}$ (restricting to $\ell \in A_c$ with $u_\ell > 0$ and $j_\ell \in T$):
1. **$\ell \in \Lambda(i)$** (strictly fewer than $\sqrt{m}$ coords since $i \notin C$): here $j_\ell = i$, so $i \notin T \setminus \{j_\ell\}$, giving $\mathbb{E}[Y_\ell(T) \mid i \in T] \le p \sum_{q \in L_A \setminus \{i\}} y_{q, \ell} \le p$. By Markov's inequality, $\Pr[Y_\ell(T) > \frac{3}{4} \mid i \in T] \le \frac{4}{3} p$. Union bound: $< \sqrt{m} \cdot \frac{4}{3} \cdot \frac{1}{4\sqrt{m}} = \frac{1}{3}$.
2. **$\ell \in A_c \setminus \Lambda(i)$ with $(i \to \ell) \in D$** (strictly fewer than $\sqrt{m}$ coords since $i \notin C$): here $j_\ell \ne i$, so $\Pr[j_\ell \in T \mid i \in T] \le p$ ($0$ if $j_\ell \notin L_A$, $p$ otherwise). Union bound: $< \sqrt{m} \cdot \frac{1}{4\sqrt{m}} = \frac{1}{4}$.
3. **$\ell \in A_c \setminus \Lambda(i)$ with $(i \to \ell) \notin D$** (at most $m$ coords): here $y_{i, \ell} \le \frac{1}{2}$ and $j_\ell \ne i$. If $j_\ell \in L_A$, $j_\ell \in T$, and $Y_\ell(T) > \frac{3}{4}$, then $\sum_{q \in T \setminus \{i, j_\ell\}} y_{q, \ell} > \frac{1}{4}$. Since $i, j_\ell$ are distinct from $T \setminus \{i, j_\ell\}$, Markov's inequality gives $\Pr[\sum_{q \in T \setminus \{i, j_\ell\}} y_{q, \ell} > \frac{1}{4} \mid i, j_\ell \in T] \le 4p$, hence $\Pr[j_\ell \in T \land Y_\ell(T) > \frac{3}{4} \mid i \in T] \le 4p^2$. Union bound: $\le 4 m p^2 = 4m / (16m) = \frac{1}{4}$.

By union bound, the total failure probability is at most $\frac{1}{3} + \frac{1}{4} + \frac{1}{4} = \frac{5}{6}$, so $\Pr[\text{$(M, T)$ satisfies Lemma 2} \mid i \in T] \ge \frac{1}{6}$. Therefore:
$$\mathrm{ALG} \ge \mathbb{E}\bigl[\mathrm{SW}(M \cup T) \cdot \mathbf{1}_{\text{$(M, T)$ satisfies Lemma 2}}\bigr] \ge \mathbb{E}\bigl[\mathrm{SW}(T) \cdot \mathbf{1}_{\text{$(M, T)$ satisfies Lemma 2}}\bigr] = \sum_{i \in L_A} v_i \cdot p \cdot \Pr[\text{Lemma 2} \mid i \in T] \ge \frac{p}{6} \mathrm{SW}(L_A) = \frac{\mathrm{SW}(L_A)}{24\sqrt{m}}.$$

**Claim B ($\mathrm{SW}(L_B) \le 24\sqrt{m} \cdot \mathrm{ALG}$).** Sample $T \subseteq L_B$ with each $q \in L_B$ included independently with probability $p = \frac{1}{4\sqrt{m}}$, and apply Lemma 2 with $Q = \emptyset$:
- if $j_\ell \notin T$, condition (1) holds;
- if $j_\ell \in T$ and $\ell \in B_c$, $\sum_{q \in T \setminus \{j_\ell\}} x_{q, \ell} \le u_\ell < \frac{1}{8n} r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$ holds deterministically;
- if $j_\ell \in T$ and $\ell \in A_c$, whenever $Y_\ell(T) \le \frac{3}{4}$, we have $\sum_{q \in T \setminus \{j_\ell\}} x_{q, \ell} \le \frac{3}{4} u_\ell \le \frac{3}{4} r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$ (as $n \ge 1$).

The exact same 3-part union bound over $\ell \in A_c$ (using $i \notin C$) gives failure probability $\le \frac{5}{6}$, so $\mathrm{ALG} \ge \frac{p}{6} \mathrm{SW}(L_B) = \frac{\mathrm{SW}(L_B)}{24\sqrt{m}}$.

Summing: $\mathrm{OPT} = \mathrm{SW}(M) + \mathrm{SW}(C) + \mathrm{SW}(L_A) + \mathrm{SW}(L_B) \le (1 + 2\sqrt{m} + 24\sqrt{m} + 24\sqrt{m})\mathrm{ALG} = (50\sqrt{m} + 1)\mathrm{ALG}$. $\square$

---

## Verification

Command: `.venv/bin/python -B -W error -u targets/krysta-telelis-ventre-jair4587-multiunit-ca-gap/notes/verify_scout5_ktv.py`

Exit code: `0` (zero warnings)

Stdout:
```text
AST_SELF_AUDIT=PASS nodes=2787 imports=['ast', 'sys'] | GRID_CHECKS=10388 | COVERS=(m2:6,m3:18,m4:95,m5:864,m6:12356) | LB_K=88 LB_DISJ=336 | SQRT_M_ALG=PASS | ALL_CHECKS_PASSED
```

SHA-256: `notes/verify_scout5_ktv.py` = `1aca8bfca1dbc615dfc0c03539792f8a265e18b25bec784a376540e028eedbcd`.
