# Exponential Lower Bound for PageRank Iteration on Simple Unweighted `PRO`

**Target:** Romain Hollanders, Jean-Charles Delvenne, and Raphaël M. Jungers, *"Policy Iteration is well suited to optimize PageRank"* (`arXiv:1108.3779v1 [cs.GT]`, Aug 2011; submitted to *SODA 2012*), Section 3 **Conjecture 1** (`SODA12_Hollanders_PRO_final_submission.tex`, ll. 385–392):
> *"The number of iterations of PRI is polynomial in the number of free edges."*

**Attribution:** Theorem 1 (the exact reduction from binary-action deterministic discounted MDPs to simple, unweighted, unit-cost, strongly connected `PRO` instances with zero exclusivity constraints) is entirely new. *(Unlike Hollanders–Delvenne–Jungers `CDC 2012`, which addresses general discounted MDPs, and `MTNS12`/`AlgoTel`, which explicitly require $0$ and $-1$ costs in `GPRO`, this refutes `PRI` polynomiality for pure unweighted, unit-cost, non-zapping `PRO`.)* For Theorem 2, we specialize the deterministic binary-counter discounted MDP template of Han Zhong and Yinyu Ye (*"Policy Iteration Is Not Polynomial for Deterministic Markov Decision Processes: The Price of Algorithmic Anarchy"*, `arXiv:2609.40147v3 [cs.LG]`, 25 Nov 2026, §2.1 & §3.2) to $L = 2, F_i(x) = 2^i, G_i(x) = 2^{d+1+i}$, introduce an explicit strict tie-breaking integer perturbation $\varepsilon_{\mathrm{tie}}$ so that every decision is strictly unambiguous with a polynomial-bit gap $\Delta > 0$, and give a complete, self-contained proof of the 5-iteration binary increment and explicit discount bound. *(Note: `arXiv:2609.40147v3` contains no discussion of PageRank, `PRO`, `PRI`, or `arXiv:1108.3779`.)*

---

## Main Theorem (Disproof of Conjecture 1)

For every integer $d \ge 3$, there exists an explicit **simple** (no self-loops, no parallel edges), **unweighted, unit-cost** ($W_{i,j} = 1$, $K_{i,j} = 1$), **strongly connected** `PRO` support graph $\mathcal{G}_d = (\mathcal{V}_d, \mathcal{E}_d, \mathcal{F}_d, v)$ (split into start node $v_s$ carrying outgoing edges of $v$ and absorbing cost-free target node $v_t$ carrying incoming edges of $v$) such that:
1. $|\mathcal{F}_d| = f_d = 16d + 1$, with **at most one free edge leaving any vertex** (hence no exclusivity constraints, and every subset $\mu \subseteq \mathcal{F}_d$ is an admissible policy);
2. $|\mathcal{V}_d| = O(d^5)$ and $|\mathcal{E}_d| = O(d^5)$ (polynomial in $f_d$);
3. every one of the $2^{f_d}$ policies is proper (every vertex reaches $v_t$ with positive probability);
4. starting from an explicit initial policy $\mu_0 \subseteq \mathcal{F}_d$, `PageRank Iteration` (`PRI`, Algorithm 1 of `arXiv:1108.3779`:
   $$\mu_{t+1} := \bigl\{(i, j) \in \mathcal{F}_d : p_i^{\mu_t} \ge p_j^{\mu_t} + 1\bigr\},$$
   where $p^{\mu_t}$ is the expected hitting time to $v_t$ under the uniform random walk on $(\mathcal{E}_d \setminus \mathcal{F}_d) \cup \mu_t$) executes at least
   $$5(2^d - 2) \;=\; \Omega\!\left(2^{f_d / 16}\right) \;=\; 2^{\Omega(|\mathcal{V}_d|^{1/5})} \;=\; 2^{\Omega(|\mathcal{E}_d|^{1/5})}$$
   iterations before terminating.

This refutes Conjecture 1 of `arXiv:1108.3779` (both as stated in terms of $f$ alone, and under the stronger reading asking for time polynomial in $|\mathcal{V}|, |\mathcal{E}|, f$).

---

## Part 1: Exact Reduction from Binary-Action Deterministic Discounted MDPs to Simple Unweighted `PRO`

**Theorem 1.** Let $\mathcal{M} = (\mathcal{S}, \{\mathcal{A}_s\}_{s \in \mathcal{S}}, \mathrm{succ}, r, \gamma)$ be a deterministic discounted MDP with $N = |\mathcal{S}|$ states, action sets $\mathcal{A}_s = \{a_0\}$ or $\{a_0, a_1\}$ ($|\mathcal{A}_s| \le 2$), integer rewards $r(s, a) \in \{0, 1, \dots, R\}$ ($R \ge 1$), and dyadic discount $\gamma = 1 - 2^{-q}$ ($q \ge 1$). Write $\mathcal{S}_{\mathrm{bin}} := \{s \in \mathcal{S} : |\mathcal{A}_s| = 2\}$ and $f := |\mathcal{S}_{\mathrm{bin}}|$. Suppose Howard's greedy Policy Iteration started from $\pi_0$ produces a sequence $\pi_0, \pi_1, \dots, \pi_K$ ($K \ge 1$) with strictly positive gap
$$\min_{0 \le t < K} \min_{s \in \mathcal{S}_{\mathrm{bin}}} \bigl|Q^{\pi_t}(s, a_1) - Q^{\pi_t}(s, a_0)\bigr| \;\ge\; \Delta > 0,$$
where $Q^\pi(s, a) := r(s, a) + \gamma V^\pi(\mathrm{succ}(s, a))$ and $V^\pi = (I - \gamma P^\pi)^{-1} r^\pi$.

Set
$$C := R + 1, \qquad c(s, a) := C - r(s, a) \in \{1, \dots, R + 1\},$$
$$M := 2q + \lceil \log_2(R + 1) \rceil + \max\!\bigl(0, \lceil \log_2(1/\Delta) \rceil\bigr) + 6, \qquad S := 2^{2M}.$$
Then there exists an explicit simple, unweighted, unit-cost, strongly connected `PRO` instance $\mathcal{G}(\mathcal{M}) = (\mathcal{V}, \mathcal{E}, \mathcal{F}, v)$ with $|\mathcal{F}| = f$ free edges (at most one per vertex), $|\mathcal{V}| = O\bigl(N(q + M + \log(R+1))^2\bigr)$, $|\mathcal{E}| \le 2|\mathcal{V}|$, and all $2^f$ policies proper, such that `PRI` started at $\mu_0 := \{e_s : s \in \mathcal{S}_{\mathrm{bin}},\, \pi_0(s) = a_0\}$ produces $\mu_t = \{e_s : s \in \mathcal{S}_{\mathrm{bin}},\, \pi_t(s) = a_0\}$ for every $t = 0, 1, \dots, K$, hence executes at least $K$ iterations.

### Proof of Theorem 1

We build $\mathcal{G}(\mathcal{M})$ from three simple, unweighted, zero-self-loop, zero-parallel-edge gadgets (all internal edges are **fixed**, i.e., in $\mathcal{E} \setminus \mathcal{F}$).

**Gadget 1: Exact integer delay $D(c; u, w)$ ($c \ge 1$).**
For each $\ell \ge 1$, define block $B_\ell(x, y)$ with $2\ell$ vertices $u_1 (= x), u_2, \dots, u_\ell$ and $w_1, \dots, w_\ell$, and fixed edges
$$(u_j, u_{j+1}),\quad (u_j, w_j),\quad (w_j, u_1) \qquad (1 \le j \le \ell,\ \text{with } u_{\ell+1} := y).$$
Clearly $B_\ell$ has no self-loops (since $w_j \neq u_1$ and $u_j \neq u_{j+1}$), no parallel edges, and $y$ is reachable from every vertex of $B_\ell$. Writing $\Delta_j := p(u_j) - p(y)$ for any policy (with $\Delta_{\ell+1} = 0$), we have $p(w_j) - p(y) = 1 + \Delta_1$, hence
$$\Delta_j = 1 + \frac{1}{2}\Delta_{j+1} + \frac{1}{2}(1 + \Delta_1) = \left(\frac{3}{2} + \frac{1}{2}\Delta_1\right) + \frac{1}{2}\Delta_{j+1} \qquad (1 \le j \le \ell).$$
Unrolling from $j = 1$ to $\ell$ yields
$$\Delta_1 = \left(\frac{3}{2} + \frac{1}{2}\Delta_1\right) \sum_{r=0}^{\ell-1} 2^{-r} = \left(\frac{3}{2} + \frac{1}{2}\Delta_1\right)(2 - 2^{1-\ell}) = 3(1 - 2^{-\ell}) + (1 - 2^{-\ell})\Delta_1,$$
so $2^{-\ell}\Delta_1 = 3(1 - 2^{-\ell})$, i.e., $\Delta_1 = 3(2^\ell - 1)$ **exactly** (independent of $p(y)$ and of all choices outside $B_\ell$).

For any integer $c \ge 1$, decompose $c$ greedily: while the remainder $r \ge 3$, subtract the largest $3(2^\ell - 1) \le r$ (using at most $2$ copies of each $\ell \le \lfloor \log_2(c/3 + 1) \rfloor$, since $3(2^{\ell+1} - 1) = 2 \cdot 3(2^\ell - 1) + 3$), and finish with $r \in \{0, 1, 2\}$ single-step edges. Concatenating these blocks in series from $u$ to $w$ gives a simple, unweighted, fixed-edge gadget $D(c; u, w)$ with $O((\log c)^2)$ vertices and **exact** expected hitting time $p(u) = c + p(w)$.

**Gadget 2: Dyadic target-exit chain $Z_q(x; y, v_t)$ ($q \ge 1$).**
Introduce $q$ vertices $z_1 (= x), z_2, \dots, z_q$ with fixed edges $(z_j, z_{j+1})$ and $(z_j, y)$ for $1 \le j < q$, and $(z_q, v_t)$ and $(z_q, y)$. Clearly simple (no self-loops, no parallel edges; $y \notin \{z_1, \dots, z_q\}$). Starting at $z_1$, the walk hits $v_t$ (before $y$) iff it moves forward at every $z_1, \dots, z_q$, which occurs with probability $2^{-q} = 1 - \gamma$; otherwise it hits $y$ with probability $1 - 2^{-q} = \gamma$. The expected number of steps to hit $\{y, v_t\}$ is $\tau_q := \sum_{j=0}^{q-1} 2^{-j} = 2 - 2^{1-q} \in [1, 2)$. Since $p(v_t) = 0$,
$$p(x) = \gamma\, p(y) + \tau_q.$$

**Gadget 3: Leak/choice gadget $G_M(s; s_0, s_1)$ ($M \ge 1$).**
Given distinct vertices $s, s_0, s_1$, introduce $M$ fresh vertices $c_1, \dots, c_M$, one **free** edge $e_s := (s, s_0) \in \mathcal{F}$, and fixed edges $(s, c_1)$, $(c_j, c_{j+1})$ and $(c_j, s)$ for $1 \le j < M$, and $(c_M, s_1)$ and $(c_M, s)$. Clearly simple (no self-loops, no parallel edges), with exactly one free edge $e_s$ leaving $s$ and zero leaving $c_1, \dots, c_M$. Starting at $c_1$, the walk hits $s_1$ before $s$ with probability $2^{-M}$ (and returns to $s$ with probability $1 - 2^{-M}$), in expected time $\tau_M := 2 - 2^{1-M} \in [1, 2)$. Thus $p(c_1) = (1 - 2^{-M}) p(s) + 2^{-M} p(s_1) + \tau_M$. Solving for $p(s)$ yields:
- **If $e_s \in \mu$:** $p(s) = 1 + \frac{1}{2} p(s_0) + \frac{1}{2} p(c_1) \implies$
  $$p(s) = (1 - \eta_M)\, p(s_0) + \eta_M\, p(s_1) + \alpha_M, \qquad \eta_M := \frac{1}{2^M + 1}, \quad \alpha_M := \frac{2^{M+1} + 2^M \tau_M}{2^M + 1} \in [2, 4) \quad (\text{and } (2, 4) \text{ for } M \ge 2). \tag{1}$$
- **If $e_s \notin \mu$:** $p(s) = 1 + p(c_1) \implies$
  $$p(s) = p(s_1) + \beta_M, \qquad \beta_M := 2^M(1 + \tau_M) = 3 \cdot 2^M - 2. \tag{2}$$

**Assembly of $\mathcal{G}(\mathcal{M})$.**
Start with the vertex set $\mathcal{S}$ and a target node $v$ (split into $v_s, v_t$).
- For each transition $(s, a)$ ($s \in \mathcal{S}, a \in \mathcal{A}_s$), allocate distinct entry vertices $u_{s, a}, x_{s, a}$ and attach $D(S \cdot c(s, a);\, u_{s, a}, x_{s, a})$ followed by $Z_q(x_{s, a};\, \mathrm{succ}(s, a), v_t)$ (note $x_{s, a}$ and $z_j$ are fresh, so even if $\mathrm{succ}(s, a) = s$ there are no self-loops or parallel edges).
- For each $s \in \mathcal{S} \setminus \mathcal{S}_{\mathrm{bin}}$ (single action $a_0$), add the fixed edge $(s, u_{s, a_0})$.
- For each $s \in \mathcal{S}_{\mathrm{bin}}$, attach $G_M(s;\, u_{s, a_0}, u_{s, a_1})$ with free edge $e_s = (s, u_{s, a_0})$.
- Finally, add fixed edges $(v_s, s)$ for every $s \in \mathcal{S}$ (note $v_s$ has in-degree $0$ after splitting $v$, so these do not alter $p^\mu(w)$ for any $w \neq v_s$).

**Structural properties.** Every vertex and edge is simple (no self-loops, no parallel edges); all weights and costs are $1$; $|\mathcal{F}| = f$ with out-degree in $\mathcal{F}$ at most $1$ at every vertex. Every vertex reaches some $z_q$ with positive probability under **every** $\mu \subseteq \mathcal{F}$ (since $G_M$ exits to $u_{s, a_1}$ with prob $\ge 2^{-M} > 0$, $B_\ell$ exits with prob $\ge 2^{-\ell} > 0$, and $Z_q$ hits $v$ with prob $2^{-q} > 0$), and $v$ reaches every $s \in \mathcal{S}$ directly (which reaches every gadget vertex); thus $\mathcal{G}$ is strongly connected and every one of the $2^f$ policies is proper. Each delay $S c(s, a) \le 2^{2M}(R+1)$ uses $O((M + \log(R+1))^2)$ vertices, and each $Z_q, G_M$ uses $q, M$ vertices, so $|\mathcal{V}| = O(N(q + M + \log(R+1))^2)$ and $|\mathcal{E}| \le 2|\mathcal{V}|$ (every vertex has out-degree $\le 2$ except $v_s$, which has out-degree $N$).

**Value approximation.** Fix any policy $\pi$ of $\mathcal{M}$ and let $\mu := \{e_s : s \in \mathcal{S}_{\mathrm{bin}},\, \pi(s) = a_0\}$. Since $\mu$ is proper, $p^\mu$ is uniquely determined. Define the constant shift $H_0 := \frac{C + \tau_q / S}{1 - \gamma}$ and the rescaled value vector
$$v^\mu(s) := H_0 - \frac{p^\mu(s)}{S} \qquad (s \in \mathcal{S}).$$
For every $(s, a)$, Gadgets 1 and 2 give exact identity
$$p^\mu(u_{s, a}) = S c(s, a) + \tau_q + \gamma\, p^\mu(\mathrm{succ}(s, a)) = S\bigl(H_0 - \widetilde{Q}^\mu(s, a)\bigr), \qquad \widetilde{Q}^\mu(s, a) := r(s, a) + \gamma\, v^\mu(\mathrm{succ}(s, a)), \tag{3}$$
because $S(C + \tau_q/S) + \gamma S H_0 = S H_0$ and $C - c(s, a) = r(s, a)$. Substituting (3) into the state equations gives:
- For $s \in \mathcal{S} \setminus \mathcal{S}_{\mathrm{bin}}$: $p^\mu(s) = 1 + p^\mu(u_{s, a_0})$, so $v^\mu(s) = \widetilde{Q}^\mu(s, a_0) - S^{-1}$.
- For $s \in \mathcal{S}_{\mathrm{bin}}$ with $e_s \in \mu$ ($\pi(s) = a_0$): by (1),
  $$v^\mu(s) = (1 - \eta_M)\widetilde{Q}^\mu(s, a_0) + \eta_M \widetilde{Q}^\mu(s, a_1) - \frac{\alpha_M}{S}.$$
- For $s \in \mathcal{S}_{\mathrm{bin}}$ with $e_s \notin \mu$ ($\pi(s) = a_1$): by (2),
  $$v^\mu(s) = \widetilde{Q}^\mu(s, a_1) - \frac{\beta_M}{S}.$$

Hence $v^\mu$ solves $(I - \gamma \widetilde{P}^\pi) v^\mu = \tilde{r}^\pi$ for a row-stochastic matrix $\widetilde{P}^\pi$ with $\|\widetilde{P}^\pi - P^\pi\|_\infty \le 2\eta_M < 2^{1-M}$ and a vector $\tilde{r}^\pi$ with $\|\tilde{r}^\pi - r^\pi\|_\infty \le \max(\eta_M R + \alpha_M / S,\, \beta_M / S) < 3 \cdot 2^{-M}(R + 1)$ (since $\eta_M R + \alpha_M/S < 2^{-M}R + 4 \cdot 2^{-2M} \le 2^{-M}(R+1)$ and $\beta_M/S < 3 \cdot 2^{-M} < 3 \cdot 2^{-M}(R+1)$ for $M \ge 2$). Moreover, our choice of $M$ ensures $3 \cdot 2^{-M}(R+1) \le 3 \cdot 2^{-2q-6} < 1$, so $\|\tilde{r}^\pi\|_\infty \le R + 1$. Since $\widetilde{P}^\pi$ is row-stochastic, the geometric series yields $\|v^\mu\|_\infty \le \frac{R+1}{1-\gamma} = 2^q(R+1)$. Subtracting $(I - \gamma P^\pi) V^\pi = r^\pi$ gives
$$(I - \gamma P^\pi)(v^\mu - V^\pi) = (\tilde{r}^\pi - r^\pi) + \gamma(\widetilde{P}^\pi - P^\pi) v^\mu.$$
Since $\|(I - \gamma P^\pi)^{-1}\|_\infty \le \frac{1}{1-\gamma} = 2^q$, we obtain
$$\|v^\mu - V^\pi\|_\infty \le 2^q \bigl(3 \cdot 2^{-M}(R + 1) + 2^{1-M} \cdot 2^q(R + 1)\bigr) = 2^{q-M}(R + 1)(3 + 2^{q+1}) < 2^{2q + 3 - M}(R + 1)$$
(using $3 + 2^{q+1} < 2^{q+3}$ for all $q \ge 1$).
By our choice $M = 2q + \lceil \log_2(R+1) \rceil + \lceil \log_2(1/\Delta) \rceil + 6$, we have $2\|v^\mu - V^\pi\|_\infty \le \frac{\Delta}{4}$ and $2^M \Delta \ge 64$. Thus, for every $s \in \mathcal{S}_{\mathrm{bin}}$:
$$\bigl|\bigl(\widetilde{Q}^\mu(s, a_0) - \widetilde{Q}^\mu(s, a_1)\bigr) - \bigl(Q^\pi(s, a_0) - Q^\pi(s, a_1)\bigr)\bigr| \le 2\gamma\|v^\mu - V^\pi\|_\infty < \frac{\Delta}{4}. \tag{4}$$

**Exact step-by-step trajectory matching.** Assume inductively that $\mu_t = \{e_s : s \in \mathcal{S}_{\mathrm{bin}},\, \pi_t(s) = a_0\}$ for some $0 \le t < K$, and fix $s \in \mathcal{S}_{\mathrm{bin}}$. Write $\delta_s := \widetilde{Q}^{\mu_t}(s, a_0) - \widetilde{Q}^{\mu_t}(s, a_1)$. By (3), $p^{\mu_t}(u_{s, a_1}) - p^{\mu_t}(u_{s, a_0}) = S \delta_s$. Substituting into (1) and (2):
- If $e_s \in \mu_t$: $p^{\mu_t}(s) - p^{\mu_t}(u_{s, a_0}) = \eta_M S \delta_s + \alpha_M$. Note $\eta_M S = \frac{2^{2M}}{2^M + 1} \in [\frac{1}{2} 2^M, 2^M)$ and $\alpha_M \in (2, 4)$.
- If $e_s \notin \mu_t$: $p^{\mu_t}(s) - p^{\mu_t}(u_{s, a_0}) = S \delta_s + \beta_M$, where $S = 2^{2M}$ and $\beta_M = 3 \cdot 2^M - 2$.

Now compare against the `PRI` update rule $e_s \in \mu_{t+1} \iff p^{\mu_t}(s) - p^{\mu_t}(u_{s, a_0}) \ge 1$:
- If $\pi_{t+1}(s) = a_0$, then $Q^{\pi_t}(s, a_0) - Q^{\pi_t}(s, a_1) \ge \Delta$, so by (4), $\delta_s > \frac{3}{4}\Delta > 0$. Both $\eta_M S \delta_s + \alpha_M > 2 \ge 1$ and $S \delta_s + \beta_M > 1$, hence $e_s \in \mu_{t+1}$.
- If $\pi_{t+1}(s) = a_1$, then $Q^{\pi_t}(s, a_0) - Q^{\pi_t}(s, a_1) \le -\Delta$, so by (4), $\delta_s < -\frac{3}{4}\Delta$.
  - If $e_s \in \mu_t$: $\eta_M S \delta_s + \alpha_M < -\frac{3}{8} 2^M \Delta + 4 \le -24 + 4 = -20 < 1$ (since $2^M \Delta \ge 64$), hence $e_s \notin \mu_{t+1}$.
  - If $e_s \notin \mu_t$: $S \delta_s + \beta_M < -\frac{3}{4} 2^{2M} \Delta + 3 \cdot 2^M \le -48 \cdot 2^M + 3 \cdot 2^M < 1$, hence $e_s \notin \mu_{t+1}$.

Thus $\mu_{t+1} = \{e_s : \pi_{t+1}(s) = a_0\}$. Note also that since Howard's PI produces a strictly improving (hence distinct) sequence $\pi_0, \dots, \pi_K$, the sets $\mu_0, \dots, \mu_K$ are pairwise distinct, so `PRI` does not terminate before iteration $K$. $\square$

*(Remark on tie-breaking: In `arXiv:1108.3779` Algorithm 1, `PRI` activates $e_s$ iff $p_s \ge p_{u_{s, a_0}} + 1$. Because our gap $\Delta > 0$ keeps $p^{\mu_t}(s) - p^{\mu_t}(u_{s, a_0}) - 1$ bounded away from $0$ by at least $21$, the update is identical under either $\ge$ or $>$.)*

---

## Part 2: Strict Tie-Free Binary-Counter MDP $\mathcal{M}_d^{(\varepsilon)}$ ($d \ge 3$)

Fix any integer $d \ge 3$. Following Zhong and Ye (`arXiv:2609.40147v3`, §2.1 & §3.2) with $L = 2$, $f_i := 2^i$, and $g_i := 2^{d+1+i}$ ($0 \le i < d$), define the deterministic MDP $\mathcal{M}_d$ as follows.

**States and actions.** Partition $\mathcal{S} = \mathcal{S}_1 \sqcup \mathcal{S}_2 \sqcup \mathcal{S}_3 \sqcup \mathcal{S}_4$:
- $\mathcal{S}_1 = \{s_i, s_{i,1}, \dots, s_{i,5}, \bar{s}_i, \bar{s}_{i,1}, \dots, \bar{s}_{i,4}\}_{i=0}^{d-1} \cup \{s_d, \bar{s}_d\}$ ($|\mathcal{S}_1| = 11d + 2$);
- $\mathcal{S}_2 = \{s_i^{\mathrm{c}}, s_i^{\mathrm{z}}\}_{i=0}^{d-1} \cup \{s_{-1}^{\mathrm{c}}, s_{-1}^{\mathrm{z}}\}$ ($|\mathcal{S}_2| = 2d + 2$);
- $\mathcal{S}_3 = \{s_{i,0}^{\mathrm{r}}, s_{i,1}^{\mathrm{r}}, s_{i,2}^{\mathrm{r}}\}_{i=0}^{d-1}$ ($|\mathcal{S}_3| = 3d$).

The 1-action states are $\mathcal{S}_4 \cup \{\bar{s}_d, s_{-1}^{\mathrm{c}}, s_{-1}^{\mathrm{z}}\}$ ($\mathcal{A}_s = \{a_0\}$); all remaining
$$f_d = (11d + 1) + 2d + 3d = 16d + 1$$
states have $\mathcal{A}_s = \{a_0, a_1\}$.

**Transitions and unshifted integer rewards.** Each pair $(s, a)$ ($s \in \mathcal{S}_1 \cup \mathcal{S}_2 \cup \mathcal{S}_3, a \in \mathcal{A}_s$) transitions deterministically along a dedicated path of $m$ edges (creating $m - 1$ fresh intermediate states $s^\circ_{a, 1}, \dots, s^\circ_{a, m-1} \in \mathcal{S}_4$) to an endpoint $s'$ (with $s_d$ serving as endpoint for $i = d - 1$ in $\mathcal{S}_1, \mathcal{S}_3$, and $\bar{s}_d$ for barred states). Below, all path lengths are multiples of $L = 2$; rewards are listed by index $j \in \{1, \dots, m - 1\}$ on $r(s^\circ_{a, j}, a_0)$ (all unlisted rewards and all $r(s, a)$ for $s \in \mathcal{S}_1 \cup \mathcal{S}_2 \cup \mathcal{S}_3$ are $0$; write $C_G := 96d + 16$):

| Start state $s$ | Action $a_0$: (endpoint, length, nonzero $r$ at $j$) | Action $a_1$: (endpoint, length, nonzero $r$ at $j$) |
| :--- | :--- | :--- |
| $s_i / \bar{s}_i$ ($0 \le i < d$) | $(s_{i+1}/\bar{s}_{i+1},\, 6L,\, 0)$ | $(s_{i,1}/\bar{s}_{i,1},\, L,\, 0)$ |
| $s_{i,j} / \bar{s}_{i,j}$ ($1 \le j \le 3$) | $(s_{i+1}/\bar{s}_{i+1},\, (6-j)L,\, 0)$ | $(s_{i,j+1}/\bar{s}_{i,j+1},\, L,\, 0)$ |
| $s_{i,4}$ | $(s_{i,5},\, L,\, j{=}1:\, C_G g_i)$ | $(s_i^{\mathrm{c}},\, 2L,\, j{=}1:\, 4f_i - 16f_{d-1} - 2)$ |
| $s_{i,5}$ | $(s_{i+1},\, L,\, j{=}1:\, -C_G g_i)$ | $(s_i^{\mathrm{z}},\, L,\, j{=}1:\, -C_G g_i - 4f_i - 1)$ |
| $\bar{s}_{i,4}$ | $(\bar{s}_{i+1},\, 2L,\, j{=}1:\, C_G g_i,\; j{=}3:\, -C_G g_i)$ | $(s_i,\, L,\, j{=}1:\, -32f_{d-1})$ |
| $s_d$ | $(\bar{s}_0,\, L,\, j{=}1:\, 16f_{d-1})$ | $(s_0,\, L,\, 0)$ |
| $\bar{s}_d$ | $(\bar{s}_0,\, L,\, 0)$ | — |
| $s_i^{\mathrm{c}}$ ($0 \le i < d$) | $(s_{i,0}^{\mathrm{r}},\, L,\, 0)$ | $(s_{i,1}^{\mathrm{r}},\, L,\, 0)$ |
| $s_i^{\mathrm{z}}$ ($0 \le i < d$) | $(s_{i,0}^{\mathrm{r}},\, L,\, 0)$ | $(s_{i,2}^{\mathrm{r}},\, L,\, 0)$ |
| $s_{-1}^{\mathrm{c}}$ | $(\bar{s}_0,\, L,\, j{=}1:\, 16f_{d-1})$ | — |
| $s_{-1}^{\mathrm{z}}$ | $(\bar{s}_0,\, L,\, 0)$ | — |
| $s_{i,0}^{\mathrm{r}}$ ($0 \le i < d$) | $(s_{i-1}^{\mathrm{z}},\, L,\, j{=}1:\, 4f_i)$ | $(s_{i+1},\, 6L,\, j{=}1:\, -32f_{d-1}-4f_i+4,\; j{=}3:\, -4)$ |
| $s_{i,1}^{\mathrm{r}}$ ($0 \le i < d$) | $(s_{i-1}^{\mathrm{c}},\, L,\, 0)$ | $(s_{i,1},\, L,\, j{=}1:\, -32f_{d-1}-4f_i)$ |
| $s_{i,2}^{\mathrm{r}}$ ($0 \le i < d$) | $(s_{i-1}^{\mathrm{z}},\, L,\, 0)$ | $(s_{i,1},\, L,\, j{=}1:\, -32f_{d-1}-4f_i)$ |

The $32d + 5$ paths have total length $(67d + 5)L = 134d + 10$, so $|\mathcal{S}_4| = 102d + 5$ and
$$N = |\mathcal{S}| = (11d + 2) + (2d + 2) + 3d + (102d + 5) = 118d + 9.$$
The maximum magnitude of an unshifted reward is $r_{\max} = C_G g_{d-1} + 4f_{d-1} + 1 = (96d + 16) \cdot 2^{2d} + 2^{d+1} + 1$.

**Initial policy and discount.** Set
$$q := 2N + \lceil \log_2 r_{\max} \rceil = O(d), \qquad \gamma := 1 - 2^{-q},$$
and define the initial policy $\pi_0 := \pi[\mathbf{0}]$, where for any $\mathbf{b} = ([\mathbf{b}]_0, \dots, [\mathbf{b}]_{d-1}) \in \{0, 1\}^d$:
$$\pi[\mathbf{b}](s) := \begin{cases} a_{[\mathbf{b}]_i} & \text{if } s \in \{s_i, \bar{s}_i, s_i^{\mathrm{c}}, s_i^{\mathrm{z}}, \bar{s}_{i,1}, \bar{s}_{i,2}, \bar{s}_{i,3}\},\ 0 \le i < d, \\ a_1 & \text{if } s \in \{s_d\} \cup \{s_{i,1}, s_{i,2}, s_{i,3} : 0 \le i < d\}, \\ a_0 & \text{otherwise.} \end{cases}$$

**Theorem 2 (Explicit 5-iteration binary increment and strict tie-breaking).**
1. In $\mathcal{M}_d$ (breaking exact ties in favor of $a_0$), for every $\mathbf{b} \in \{0, \dots, 2^d - 3\}$ (writing $\mathbf{b}^+ := \mathbf{b} + 1$ in binary and $\kappa := \min\{i : [\mathbf{b}]_i = 0\}$), starting at $\pi_t = \pi[\mathbf{b}]$ produces $\pi_{t+5} = \pi[\mathbf{b}^+]$ via the exact intermediate policies in the table below, with every nonzero action-value difference satisfying $|Q^{\pi}(s, a_1) - Q^{\pi}(s, a_0)| \ge 2^{-qN}$.
2. Define $\mathcal{M}_d^{(\varepsilon)}$ from $\mathcal{M}_d$ by multiplying all unshifted rewards by $2^{q_{\mathrm{tie}}}$ where $q_{\mathrm{tie}} := q(N + 1) + 4 = O(d^2)$, adding $+1$ to $r(s, a_0)$ at every $s \in \mathcal{S}_{\mathrm{bin}}$ (with no shift on $s^\circ$), and finally adding $2^{q_{\mathrm{tie}}} r_{\max}$ to every reward so all rewards are integers in $\{0, 1, \dots, R\}$ with $R := 2^{q_{\mathrm{tie}} + 1} r_{\max} + 1$. Then starting at $\pi_0 = \pi[\mathbf{0}]$, Howard's greedy PI on $\mathcal{M}_d^{(\varepsilon)}$ produces the **exact** same sequence $\pi_0, \pi_1, \dots, \pi_{K}$ ($K := 5(2^d - 2)$), with **zero ties** and strict gap
   $$\bigl|Q^{\pi_t}(s, a_1) - Q^{\pi_t}(s, a_0)\bigr| \;\ge\; 2^{-q-1} \qquad (\forall\, 0 \le t < K,\ \forall\, s \in \mathcal{S}_{\mathrm{bin}}).$$

### Proof of Theorem 2

**Step A: Scaled values and helper formulas.**
Divide all unshifted rewards of $\mathcal{M}_d$ by $4\gamma$, writing $\widetilde{V}^\pi(s) := V^\pi(s)/(4\gamma)$ and $\widetilde{Q}^\pi(s, a) := Q^\pi(s, a)/(4\gamma)$. Note $C_G / 4 = 24d + 4 = 4(6d + 1)$. Define
$$\mathsf{R}_i(\gamma) := (24d + 4) g_i (1 - \gamma^L) = 4(6d + 1) g_i (1 - \gamma^2) > 0 \qquad (0 \le i < d).$$
Note $\mathsf{R}_i(\gamma) \to 0^+$ as $\gamma \to 1^-$, while $\frac{\mathsf{R}_i(\gamma)}{1 - \gamma^{(6d+1)L}} = \frac{4(6d+1)(1-\gamma^2)}{1 - \gamma^{2(6d+1)}} g_i \to 4 g_i$.

For any $\mathbf{b} \in \{0, 1\}^d$, each selected $6L$-step path $s_i \leadsto s_{i+1}$ and $\bar{s}_i \leadsto \bar{s}_{i+1}$ under $\pi[\mathbf{b}]$ has scaled reward $[\mathbf{b}]_i \gamma^{4L} \mathsf{R}_i(\gamma)$, and $s_d \xrightarrow{a_1, L} s_0$, $\bar{s}_d \xrightarrow{a_0, L} \bar{s}_0$ have reward $0$. Hence the cycles of length $(6d + 1)L$ give
$$\widetilde{V}^{\pi[\mathbf{b}]}(s_0) = \widetilde{V}^{\pi[\mathbf{b}]}(\bar{s}_0) = \frac{\sum_{i=0}^{d-1} [\mathbf{b}]_i \gamma^{(6i+4)L} \mathsf{R}_i(\gamma)}{1 - \gamma^{(6d+1)L}} \xrightarrow{\gamma \to 1^-} v(\mathbf{b}) := 4 \sum_{i=0}^{d-1} [\mathbf{b}]_i g_i,$$
and $\widetilde{V}^{\pi[\mathbf{b}]}(s_i), \widetilde{V}^{\pi[\mathbf{b}]}(\bar{s}_i) \to v(\mathbf{b})$ for all $0 \le i \le d$. Moreover, for $\mathbf{b} \in \{0, \dots, 2^d - 3\}$ and $\kappa = \min\{i : [\mathbf{b}]_i = 0\}$, since $g_i = 2^{d+1+i}$ and $f_{d-1} = 2^{d-1}$:
$$\delta v(\mathbf{b}) := v(\mathbf{b}^+) - v(\mathbf{b}) = 4\left(g_\kappa - \sum_{j=0}^{\kappa-1} g_j\right) = 4 g_0 = 4 \cdot 2^{d+1} = 16 f_{d-1}. \tag{5}$$
For any policy on $\mathcal{S}_2 \cup \mathcal{S}_3$ in which every $s_{i, r}^{\mathrm{r}}$ chooses $a_0$, write $h_i^{\mathrm{c}} := \lim_{\gamma \to 1^-}(\widetilde{V}(s_i^{\mathrm{c}}) - v(\mathbf{b}))$ and $h_i^{\mathrm{z}} := \lim_{\gamma \to 1^-}(\widetilde{V}(s_i^{\mathrm{z}}) - v(\mathbf{b}))$ (with $h_{-1}^{\mathrm{c}} = 4 f_{d-1}$ and $h_{-1}^{\mathrm{z}} = 0$). If $s_i^{\mathrm{z}}$ chooses $a_0$, then $h_i^{\mathrm{z}} = f_i + h_{i-1}^{\mathrm{z}}$; if $a_1$, then $h_i^{\mathrm{z}} = h_{i-1}^{\mathrm{z}}$. If $s_i^{\mathrm{c}}$ chooses $a_0$, then $h_i^{\mathrm{c}} = f_i + h_{i-1}^{\mathrm{z}}$; if $a_1$, then $h_i^{\mathrm{c}} = h_{i-1}^{\mathrm{c}}$. In particular, if $s_i^{\mathrm{c}} = a_1 \iff i \le m$ and $s_i^{\mathrm{z}} = a_0$ for all $i$, then by immediate induction:
$$h_i^{\mathrm{z}} = \sum_{j=0}^i f_j = 2^{i+1} - 1 < 2 f_{d-1}, \qquad h_i^{\mathrm{c}} = \begin{cases} 4 f_{d-1} & \text{if } i \le m, \\ 2^{i+1} - 1 & \text{if } i > m. \end{cases} \tag{6}$$
Since $2^{i+1} - 1 < 4 f_{d-1}$ for all $0 \le i < d$, in that configuration $h_{i-1}^{\mathrm{c}} > f_i + h_{i-1}^{\mathrm{z}} = h_i^{\mathrm{z}}$ holds **iff** $i - 1 \le m$, i.e., **$i \le m + 1$**! (This is the exact 1-bit ripple-carry shift of $s_i^{\mathrm{c}}$ in each iteration.)

**Step B: The 5 iterations (as $\gamma \to 1^-$, verified for every $0 \le i < d$ and $0 \le j \le 2$).**
Let $\Delta^\pi(s) := \widetilde{Q}^\pi(s, a_1) - \widetilde{Q}^\pi(s, a_0)$. We track the exact policy table (entries $0, 1$ denote $a_0, a_1$):

| State | $\pi_t = \pi[\mathbf{b}]$ | $\pi_{t+1}$ | $\pi_{t+2}$ | $\pi_{t+3}$ | $\pi_{t+4}$ | $\pi_{t+5} = \pi[\mathbf{b}^+]$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $s_i$ | $[\mathbf{b}]_i$ | $1$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ |
| $s_{i,1}$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ | $1$ |
| $s_{i,2}$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ | $[\mathbf{b}^+]_i$ | $1$ | $1$ |
| $s_{i,3}$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ | $1$ | $1$ | $1$ |
| $s_{i,4}$ | $0$ | $\mathbf{1}_{i<\kappa}$ | $0$ | $0$ | $0$ | $0$ |
| $s_{i,5}$ | $0$ | $\mathbf{1}_{i>\kappa, [\mathbf{b}]_i=0}$ | $0$ | $0$ | $0$ | $0$ |
| $s_d$ | $1$ | $0$ | $0$ | $1$ | $1$ | $1$ |
| $\bar{s}_i$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $1$ | $[\mathbf{b}^+]_i$ |
| $\bar{s}_{i,1}$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ |
| $\bar{s}_{i,2}$ | $[\mathbf{b}]_i$ | $[\mathbf{b}]_i$ | $1$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ |
| $\bar{s}_{i,3}$ | $[\mathbf{b}]_i$ | $1$ | $1$ | $1$ | $1$ | $[\mathbf{b}^+]_i$ |
| $\bar{s}_{i,4}$ | $0$ | $0$ | $0$ | $0$ | $1$ | $0$ |
| $s_i^{\mathrm{c}}$ | $[\mathbf{b}]_i$ | $\mathbf{1}_{i\le \kappa}$ | $\mathbf{1}_{i\le \kappa+1}$ | $\mathbf{1}_{i\le \kappa+2}$ | $\mathbf{1}_{i\le \kappa+3}$ | $[\mathbf{b}^+]_i$ |
| $s_i^{\mathrm{z}}$ | $[\mathbf{b}]_i$ | $0$ | $0$ | $0$ | $0$ | $[\mathbf{b}^+]_i$ |
| $s_{i,j}^{\mathrm{r}}$ | $0$ | $0$ | $0$ | $0$ | $1$ | $0$ |

- **Iteration 1 ($\pi_t = \pi[\mathbf{b}] \to \pi_{t+1}$):**
  All cycle states $s_i, \bar{s}_i$ have limit value $v(\mathbf{b})$, with exact finite-$\gamma$ relation $\widetilde{V}^{\pi_t}(s_i) - \gamma^{6L}\widetilde{V}^{\pi_t}(s_{i+1}) = [\mathbf{b}]_i \gamma^{4L} \mathsf{R}_i(\gamma)$ (and identically for $\bar{s}_i$).
  - For $s_i, s_{i,1..3}$: both actions reach $s_{i+1}$ in $(6-j)L$ steps ($j=0$ for $s_i$); since $s_{i,4} = s_{i,5} = a_0$ and $s_{i,1..3} = a_1$, action $a_1$ collects $+\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$, so all choose $a_1$.
  - For $s_d$: $a_0$ gives $4f_{d-1} + \gamma^L \widetilde{V}(\bar{s}_0)$ vs $a_1$ giving $\gamma^L \widetilde{V}(s_0) = \gamma^L \widetilde{V}(\bar{s}_0)$; $\Delta = -4f_{d-1} < 0 \implies a_0$.
  - For $\bar{s}_{i,3}$: $a_0$ reaches $\bar{s}_{i+1}$ in $3L$ steps with reward $0$; $a_1$ traverses $\bar{s}_{i,4}(a_0)$ to $\bar{s}_{i+1}$ in $3L$ steps collecting $+\gamma^L \mathsf{R}_i(\gamma) > 0 \implies a_1$ for **all** $i$.
  - For $\bar{s}_i, \bar{s}_{i,1}, \bar{s}_{i,2}$: if $[\mathbf{b}]_i = 1$, $a_1$ collects $+\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$ (stays $a_1$); if $[\mathbf{b}]_i = 0$, both actions reach $\bar{s}_{i+1}$ in $(6-j)L$ steps with zero reward (**exact tie**, broken to $a_0$).
  - For $\bar{s}_{i,4}$: $\lim \Delta = -8f_{d-1} < 0 \implies a_0$.
  - For $s_i^{\mathrm{c}}, s_i^{\mathrm{z}}$: by induction, $h_i^{\mathrm{c}} = 4f_{d-1}, h_i^{\mathrm{z}} = 0$ for $i < \kappa$, and $h_i^{\mathrm{c}} = h_i^{\mathrm{z}} = S_i := \sum_{j=0}^i (1 - [\mathbf{b}]_j) f_j \le 2^d - 1 < 2f_{d-1}$ for $i \ge \kappa$. Hence $s_i^{\mathrm{z}}$ gives $\lim \Delta = -f_i < 0 \implies a_0$; $s_i^{\mathrm{c}}$ gives $\lim \Delta = h_{i-1}^{\mathrm{c}} - (f_i + h_{i-1}^{\mathrm{z}})$, which is $> 0$ iff $i \le \kappa$.
  - For $s_{i,0..2}^{\mathrm{r}}$: $a_1$ gives limit $-8f_{d-1} - f_i < 0 \le$ limit of $a_0$ $\implies a_0$.
  - For $s_{i,4}$: $\lim \Delta = (f_i - 4f_{d-1} - \frac{1}{2}) + h_i^{\mathrm{c}}$, which equals $f_i - \frac{1}{2} > 0$ for $i < \kappa$ and $< f_i - 2f_{d-1} < 0$ for $i \ge \kappa$, so $s_{i,4} \to \mathbf{1}_{i<\kappa}$.
  - For $s_{i,5}$: $\lim \Delta = (-f_i - \frac{1}{4}) + h_i^{\mathrm{z}}$: $< 0$ for $i < \kappa$ ($h_i^{\mathrm{z}}=0$), for $i = \kappa$ ($-\frac{1}{4}$), and for $i > \kappa, [\mathbf{b}]_i = 1$ ($h_i^{\mathrm{z}} = h_{i-1}^{\mathrm{z}} < f_i$); and $\ge \frac{3}{4} > 0$ for $i > \kappa, [\mathbf{b}]_i = 0$ (since $h_i^{\mathrm{z}} \ge f_i + f_\kappa \ge f_i + 1$). So $s_{i,5} \to \mathbf{1}_{i > \kappa, [\mathbf{b}]_i = 0}$.

- **Iteration 2 ($\pi_{t+1} \to \pi_{t+2}$):**
  Under $\pi_{t+1}$, $\bar{s}_i$ still has limit value $v(\mathbf{b})$ (with $\widetilde{V}^{\pi_{t+1}}(\bar{s}_{i,3}) = \gamma^L \mathsf{R}_i(\gamma) + \gamma^{3L}\widetilde{V}^{\pi_{t+1}}(\bar{s}_{i+1})$), while $s_d(a_0)$ gives limit $v(\mathbf{b}) + 4f_{d-1}$. By (6) with $m = \kappa$, $h_i^{\mathrm{z}} = 2^{i+1} - 1$ and $h_i^{\mathrm{c}} = 4f_{d-1}$ ($i \le \kappa$) or $2^{i+1} - 1$ ($i > \kappa$). Write $u_i := \lim(\widetilde{V}^{\pi_{t+1}}(s_i) - v(\mathbf{b}))$ ($u_d = 4f_{d-1}$):
  - For $i < \kappa$ ($s_{i,4} = a_1$): $u_i = 2^i - \frac{1}{2}$.
  - For $i > \kappa, [\mathbf{b}]_i = 0$ ($s_{i,4} = a_0, s_{i,5} = a_1$): $u_i = 2^i - \frac{5}{4}$.
  - For $i = \kappa$ or ($i > \kappa, [\mathbf{b}]_i = 1$): $s_{i,4} = s_{i,5} = a_0$, so $u_i = u_{i+1}$ (with exact finite-$\gamma$ gain $+\gamma^{4L}\mathsf{R}_i(\gamma) > 0$).
  In particular $u_i \le 4f_{d-1}$ for all $i$, and $u_0 < 4f_{d-1}$ (since $\mathbf{b} \le 2^d - 3$ implies either $\kappa \ge 1$ giving $u_0 = \frac{1}{2}$, or $\kappa = 0$ with some higher bit $j \ge 1$ having $[\mathbf{b}]_j = 0$, capping $u_0 \le 2^j - \frac{5}{4} < 4f_{d-1}$).
  - For $s_i, s_{i,1..3}$: $\Delta(s_{i,j}) = \gamma^{-jL}\Delta(s_i)$.
    - If $i < \kappa$: $u_{i+1} \ge \min\{2^{i+1} - \frac{1}{2},\, 2^{i+2} - \frac{5}{4},\, 4f_{d-1}\} = 2^{i+1} - \frac{1}{2} > u_i \implies a_0$ ($= [\mathbf{b}^+]_i$).
    - If $i > \kappa, [\mathbf{b}]_i = 0$: $u_{i+1} \ge \min\{2^{i+1} - \frac{5}{4},\, 4f_{d-1}\} = 2^{i+1} - \frac{5}{4} > u_i \implies a_0$ ($= [\mathbf{b}^+]_i$).
    - If $i = \kappa$ or ($i > \kappa, [\mathbf{b}]_i = 1$): $\Delta(s_i) = \gamma^{4L}\mathsf{R}_i(\gamma) > 0 \implies a_1$ ($= [\mathbf{b}^+]_i$).
  - For $s_{i,4}$: $a_1$ yields $2^i - \frac{1}{2}$ ($i \le \kappa$) or $3 \cdot 2^i - 4f_{d-1} - \frac{3}{2} < 0$ ($i > \kappa$), whereas $a_0$ yields $2^i - \frac{5}{4}$ if $(i > \kappa, [\mathbf{b}]_i = 0)$ and $u_{i+1} \ge 2^{i+1} - \frac{5}{4}$ otherwise; in every case $a_1 < a_0 \implies a_0$.
  - For $s_{i,5}$: $a_1$ yields $2^i - \frac{5}{4} < u_{i+1} = a_0 \implies a_0$.
  - For $s_d$: $a_1$ yields $u_0 < 4f_{d-1} = a_0 \implies a_0$.
  - For $\bar{s}_{i,3}$: stays $a_1$ ($\Delta = +\gamma^L\mathsf{R}_i(\gamma) > 0$). For $\bar{s}_{i,2}$: $a_1 \to \bar{s}_{i,3}(a_1) \to \bar{s}_{i,4}(a_0) \to \bar{s}_{i+1}$ gives $\Delta = +\gamma^{2L}\mathsf{R}_i(\gamma) > 0 \implies a_1$ for all $i$.
  - For $\bar{s}_i, \bar{s}_{i,1}$: $+\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$ if $[\mathbf{b}]_i = 1$; exact tie ($\to a_0$) if $[\mathbf{b}]_i = 0$.
  - For $\bar{s}_{i,4}, s_{i,0..2}^{\mathrm{r}}$: since $u_i \le 4f_{d-1}$, $a_1$ gives $\le -4f_{d-1} < 0 \le a_0 \implies a_0$.
  - For $s_i^{\mathrm{c}}$: by (6), $a_1 > a_0 \iff i \le \kappa + 1$. For $s_i^{\mathrm{z}}$: $\Delta = -f_i < 0 \implies a_0$.

- **Iteration 3 ($\pi_{t+2} \to \pi_{t+3}$):**
  Under $\pi_{t+2}$, the chain $s_0 \to \dots \to s_d$ encodes $\mathbf{b}^+$ with $s_d = a_0$ ($\lim \widetilde{V}(s_i) = v(\mathbf{b}) + 4f_{d-1}$ for all $0 \le i \le d$), while $\bar{s}$ still encodes $\mathbf{b}$ (limit $v(\mathbf{b})$) with $\bar{s}_{i,2} = \bar{s}_{i,3} = a_1$.
  - For $s_d$: $a_1$ traverses the $\mathbf{b}^+$-cycle of length $(6d+1)L$, giving $\Delta(s_d) = (1 - \gamma^{(6d+1)L})(\widetilde{V}^{\pi[\mathbf{b}^+]}(s_d) - \widetilde{V}^{\pi_{t+2}}(s_d))$. By (5), $\lim(\widetilde{V}^{\pi[\mathbf{b}^+]}(s_d) - \widetilde{V}^{\pi_{t+2}}(s_d)) = \delta v(\mathbf{b}) - 4f_{d-1} \ge 12f_{d-1} > 0 \implies s_d \to a_1$.
  - For $s_{i,3}$: $a_1 \to s_{i,4}(a_0) \to s_{i,5}(a_0) \to s_{i+1}$ gives $\Delta = +\gamma^L\mathsf{R}_i(\gamma) > 0 \implies a_1$ for all $i$.
  - For $s_i, s_{i,1}, s_{i,2}$: $+\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$ if $[\mathbf{b}^+]_i = 1$; exact tie ($\to a_0$) if $[\mathbf{b}^+]_i = 0$.
  - For $s_{i,4}, s_{i,5}$: by (6) with $m = \kappa + 1$, $a_1$ gives $\le \max(2^i - \frac{1}{2}, 2^i - \frac{5}{4}) < 2f_{d-1} < 4f_{d-1} = a_0 \implies a_0$.
  - For $\bar{s}_{i,1}, \bar{s}_{i,2}, \bar{s}_{i,3}$: all choose $a_1$ ($\Delta = +\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$). For $\bar{s}_i$: $[\mathbf{b}]_i$ (exact tie $\to a_0$ when $[\mathbf{b}]_i = 0$).
  - For $s_i^{\mathrm{c}}$: by (6), $a_1 > a_0 \iff i \le \kappa + 2$. For $s_i^{\mathrm{z}}$: $a_0$.
  - For $s_{i,0..2}^{\mathrm{r}}, \bar{s}_{i,4}$: $a_1$ gives $\le -8f_{d-1} + 4f_{d-1} = -4f_{d-1} < 0 \le a_0 \implies a_0$.

- **Iteration 4 ($\pi_{t+3} \to \pi_{t+4}$):**
  Under $\pi_{t+3}$, the $s$-cycle encodes $\mathbf{b}^+$ with limit value $v(\mathbf{b}^+) = v(\mathbf{b}) + \delta v(\mathbf{b})$ ($\delta v(\mathbf{b}) \ge 16f_{d-1}$ by (5)), while $\bar{s}$ still encodes $\mathbf{b}$ (limit $v(\mathbf{b})$) with $\bar{s}_{i,1..3} = a_1$.
  - For $s_d$: $\lim \Delta = \delta v(\mathbf{b}) - 4f_{d-1} > 0 \implies$ stays $a_1$.
  - For $s_{i,2}, s_{i,3}$: $\Delta = +\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0 \implies a_1$ for all $i$. For $s_i, s_{i,1}$: $[\mathbf{b}^+]_i$ (exact tie $\to a_0$ when $[\mathbf{b}^+]_i = 0$).
  - For $s_{i,4}, s_{i,5}$: by (6) with $m = \kappa + 2$, $a_1 < 2f_{d-1} < 16f_{d-1} \le \delta v(\mathbf{b}) = a_0 \implies a_0$.
  - For $\bar{s}_i, \bar{s}_{i,1..3}$: all choose $a_1$ ($\Delta = +\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0$ for all $i$ since $\bar{s}_{i,1..3} = a_1$).
  - For $\bar{s}_{i,4}$: $a_1$ gives limit $\delta v(\mathbf{b}) - 8f_{d-1} \ge 8f_{d-1} > 0 = a_0 \implies a_1$.
  - For $s_{i,0..2}^{\mathrm{r}}$: $a_1$ gives limit $\delta v(\mathbf{b}) - 8f_{d-1} - f_i > \delta v(\mathbf{b}) - 10f_{d-1} \ge 6f_{d-1} > 4f_{d-1} \ge \max(h_{i-1}^{\mathrm{c}}, f_i + h_{i-1}^{\mathrm{z}}) = a_0 \implies a_1$ (for all $0 \le i < d$).
  - For $s_i^{\mathrm{c}}$: by (6), $a_1 > a_0 \iff i \le \kappa + 3$. For $s_i^{\mathrm{z}}$: $a_0$.

- **Iteration 5 ($\pi_{t+4} \to \pi_{t+5} = \pi[\mathbf{b}^+]$):**
  Under $\pi_{t+4}$, the $s$-cycle encodes $\mathbf{b}^+$ (limit $v(\mathbf{b}^+)$), while $\bar{s}_i = \bar{s}_{i,1..4} = a_1$ and $s_{i,0..2}^{\mathrm{r}} = a_1$. Hence for every $0 \le i < d$:
  $$\widetilde{V}^{\pi_{t+4}}(\bar{s}_i) = \gamma^{5L}\widetilde{V}^{\pi_{t+4}}(s_i) - 8\gamma^{4L} f_{d-1} \quad (\text{limit } v(\mathbf{b}^+) - 8f_{d-1}),$$
  and $\widetilde{V}^{\pi_{t+4}}(\bar{s}_d) = \gamma^L \widetilde{V}^{\pi_{t+4}}(\bar{s}_0) = \gamma^{6L}\widetilde{V}^{\pi_{t+4}}(s_0) - 8\gamma^{5L}f_{d-1} = \gamma^{5L}\widetilde{V}^{\pi_{t+4}}(s_d) - 8\gamma^{5L}f_{d-1}$.
  - For $s_d$: $\lim \Delta = 8f_{d-1} > 0 \implies$ stays $a_1$.
  - For $s_{i,1}, s_{i,2}, s_{i,3}$: $\Delta = +\gamma^{(4-j)L}\mathsf{R}_i(\gamma) > 0 \implies$ all $a_1$.
  - For $s_i$: $+\gamma^{4L}\mathsf{R}_i(\gamma) > 0$ if $[\mathbf{b}^+]_i = 1$; exact tie ($\to a_0$) if $[\mathbf{b}^+]_i = 0$.
  - For $s_{i,4}, s_{i,5}$: since $\widetilde{V}(s_i^{\mathrm{c}}), \widetilde{V}(s_i^{\mathrm{z}}) \to v(\mathbf{b}^+) - 8f_{d-1} - f_i$, $a_1$ yields limit $v(\mathbf{b}^+) - 12f_{d-1} - \frac{1}{2}$ (resp. $v(\mathbf{b}^+) - 8f_{d-1} - 2f_i - \frac{1}{4}$), both strictly $< v(\mathbf{b}^+) = a_0 \implies a_0$.
  - For $\bar{s}_{i,4}$: using $\widetilde{V}(s_i) = [\mathbf{b}^+]_i \gamma^{4L}\mathsf{R}_i(\gamma) + \gamma^{6L}\widetilde{V}(s_{i+1})$ (and $\widetilde{V}(\bar{s}_{i+1}) = \gamma^{5L}\widetilde{V}(s_{i+1}) - 8\gamma^{4L}f_{d-1}$ for $i < d-1$, or $-8\gamma^{5L}f_{d-1}$ for $i = d-1$), we get
    $$\widetilde{Q}(\bar{s}_{i,4}, a_0) - \widetilde{Q}(\bar{s}_{i,4}, a_1) = (1 - [\mathbf{b}^+]_i \gamma^{5L})\mathsf{R}_i(\gamma) + 8(1 - \gamma^{c_i L}) f_{d-1} > 0 \qquad (c_i \in \{6, 7\}),$$
    so $\bar{s}_{i,4} \to a_0$ for all $i$.
  - For $\bar{s}_i, \bar{s}_{i,1..3}$: comparing $a_1$ ($\gamma^{(5-j)L}\widetilde{V}(s_i) - 8\gamma^{(4-j)L}f_{d-1}$) against $a_0$ ($\gamma^{(6-j)L}\widetilde{V}(\bar{s}_{i+1})$) yields exact finite-$\gamma$ identity:
    $$\Delta(\bar{s}_{i,j}) = [\mathbf{b}^+]_i \gamma^{(9-j)L}\mathsf{R}_i(\gamma) - 8\gamma^{(4-j)L}(1 - \gamma^{c_i L}) f_{d-1} \qquad (c_i = 6\text{ if }i < d-1,\ 7\text{ if }i = d-1).$$
    Since $(24d + 4)g_i = (24d+4) 2^{d+1+i} \ge 192 f_{d-1} > 56 f_{d-1} = 8 \cdot 7 f_{d-1}$ and $1 - \gamma^{c_i L} \le c_i(1 - \gamma^L)$, this is strictly $> 0$ (as $\gamma \to 1^-$) iff $[\mathbf{b}^+]_i = 1$, and strictly $< 0$ iff $[\mathbf{b}^+]_i = 0$! Hence $\bar{s}_i, \bar{s}_{i,1..3} \to [\mathbf{b}^+]_i$.
  - For $s_i^{\mathrm{c}}$ and $s_i^{\mathrm{z}}$: $a_0$ goes via $s_{i,0}^{\mathrm{r}}(a_1)$ to $s_{i+1}$ in $7L$ steps, giving $\gamma^L(-8f_{d-1} - f_i + (1 - \gamma^L) + \gamma^{6L}\widetilde{V}(s_{i+1}))$; $a_1$ goes via $s_{i,1/2}^{\mathrm{r}}(a_1)$ to $s_{i,1}$ in $2L$ steps, giving $\gamma^L(-8f_{d-1} - f_i + \gamma^L\widetilde{V}(s_{i,1}))$. Since $\gamma^L\widetilde{V}(s_{i,1}) = [\mathbf{b}^+]_i \gamma^{4L}\mathsf{R}_i(\gamma) + \gamma^{6L}\widetilde{V}(s_{i+1})$,
    $$\Delta(s_i^{\mathrm{c}}) = \Delta(s_i^{\mathrm{z}}) = \gamma^L\bigl([\mathbf{b}^+]_i \gamma^{4L}\mathsf{R}_i(\gamma) - (1 - \gamma^L)\bigr),$$
    which has sign $([\mathbf{b}^+]_i - \frac{1}{2})$ as $\gamma \to 1^-$ (since $(24d+4)g_i > 1$), hence $s_i^{\mathrm{c}}, s_i^{\mathrm{z}} \to [\mathbf{b}^+]_i$.
  - For $s_{i,0..2}^{\mathrm{r}}$: relative to $v(\mathbf{b}^+) - 8f_{d-1}$, action $a_1$ gives limit $-f_i$. For $i = 0$, $s_{-1}^{\mathrm{z}} \to \bar{s}_0$ has limit $0$ and $s_{-1}^{\mathrm{c}} \to \bar{s}_0$ has limit $+4f_{d-1}$, so $a_0$ gives limits $+f_0$ ($s_{0,0}^{\mathrm{r}}$), $+4f_{d-1}$ ($s_{0,1}^{\mathrm{r}}$), and $0$ ($s_{0,2}^{\mathrm{r}}$), all strictly $> -f_0$. For $i \ge 1$, $s_{i-1}^{\mathrm{z}} \xrightarrow{a_0} s_{i-1,0}^{\mathrm{r}}(a_1)$ has limit $-f_{i-1}$ and $s_{i-1}^{\mathrm{c}}$ (via either $s_{i-1,0}^{\mathrm{r}}(a_1)$ or $s_{i-1,1}^{\mathrm{r}}(a_1)$) also has limit $-f_{i-1}$, so $a_0$ gives limits $f_i - f_{i-1} = +f_{i-1}$ ($s_{i,0}^{\mathrm{r}}$), $-f_{i-1}$ ($s_{i,1}^{\mathrm{r}}$), and $-f_{i-1}$ ($s_{i,2}^{\mathrm{r}}$), all strictly $> -f_i$ (as $f_{i-1} < f_i$). Hence all $s_{i,0..2}^{\mathrm{r}} \to a_0$.

This gives $\pi_{t+5} = \pi[\mathbf{b}^+]$, matching the table in every entry!

**Step C: Explicit discount $q$, gap lower bound, and strict tie-breaking $\mathcal{M}_d^{(\varepsilon)}$.**
For every policy $\pi \in \{\pi_t, \dots, \pi_{t+4}\}$ in the table above, every trajectory under $\pi$ eventually enters a single cycle of length $T_d := (6d + 1)L$ (the $s$-cycle for $\pi_t, \pi_{t+3}, \pi_{t+4}$, or the $\bar{s}$-cycle for $\pi_{t+1}, \pi_{t+2}$). Hence, for every $s \in \mathcal{S}_{\mathrm{bin}}$,
$$Q^\pi(s, a_1) - Q^\pi(s, a_0) = \frac{H(\gamma)}{1 - \gamma^{T_d}}, \qquad H(x) \in \mathbb{Z}[x],$$
with $\deg H \le N$ (the union of two transient paths and the cycle visits at most $N$ distinct states) and every coefficient of $H$ bounded in absolute value by $4 r_{\max}$ (each term is a reward or difference of two rewards, and multiplying by $1 - x^{T_d}$ combines at most two terms per degree). If $H \not\equiv 0$, expand $H(x) = \sum_{\ell = \ell_0}^{N} c_\ell (1 - x)^\ell$ with $c_\ell \in \mathbb{Z}$, $c_{\ell_0} \neq 0$ (so $|c_{\ell_0}| \ge 1$), and $0 \le \ell_0 \le N$. Expanding $x^j = (1 - (1 - x))^j$ gives $\sum_{\ell=0}^N |c_\ell| \le 4 r_{\max} \sum_{j=0}^N 2^j < 2^{N+3} r_{\max}$. At $q = 2N + \lceil \log_2 r_{\max} \rceil$ and $\gamma = 1 - 2^{-q}$, we have
$$\left|\sum_{\ell > \ell_0} c_\ell (1 - \gamma)^\ell\right| < (1 - \gamma)^{\ell_0 + 1} \cdot 2^{N+3} r_{\max} \le (1 - \gamma)^{\ell_0} \cdot 2^{3 - N} < \frac{1}{2}(1 - \gamma)^{\ell_0} \le \frac{1}{2}|c_{\ell_0}|(1 - \gamma)^{\ell_0}$$
(since $N = 118d + 9 > 4$). Therefore:
1. $H(\gamma)$ has the exact same sign as $c_{\ell_0} = \lim_{x \to 1^-} \operatorname{sgn} H(x)$, so **every** comparison in Step B holds identically at $\gamma = 1 - 2^{-q}$.
2. Whenever $H \not\equiv 0$, since $1 - \gamma^{T_d} \le T_d(1 - \gamma) < N(1 - \gamma)$ and $\ell_0 \le N$,
   $$\bigl|Q^\pi(s, a_1) - Q^\pi(s, a_0)\bigr| \ge \frac{\frac{1}{2}(1 - \gamma)^N}{N(1 - \gamma)} = \frac{2^{-q(N-1)}}{2N} > 2^{-qN}$$
   (as $2N < 2^q$ for $q > 2N$).

Now form $\mathcal{M}_d^{(\varepsilon)}$: scale all unshifted rewards by $2^{q_{\mathrm{tie}}}$ with $q_{\mathrm{tie}} := q(N + 1) + 4$, add $+1$ to $r(s, a_0)$ at every $s \in \mathcal{S}_{\mathrm{bin}}$, and add the global shift $2^{q_{\mathrm{tie}}} r_{\max}$ to every reward so all rewards lie in $\{0, \dots, R\}$ ($R = 2^{q_{\mathrm{tie}}+1} r_{\max} + 1$). Note that adding $+1$ to $r(s, a_0)$ shifts every state's value $V^\pi(s)$ by at most $\frac{1}{1-\gamma} = 2^q$, hence shifts every action-value difference $Q^\pi(s, a_1) - Q^\pi(s, a_0)$ (relative to the $2^{q_{\mathrm{tie}}}$-scaled $\mathcal{M}_d$) by at most $2^{q+1}$.
- **On every non-tie comparison ($H \not\equiv 0$):** the $2^{q_{\mathrm{tie}}}$-scaled gap has magnitude $> 2^{q_{\mathrm{tie}} - qN} = 2^{q + 4} = 16 \cdot 2^q > 2^{q+1} + 1$, so its sign is strictly preserved with magnitude $> 2^q > \Delta := 2^{-q-1}$.
- **On every exact-tie comparison ($H \equiv 0$):** inspecting Step B, the 12 exact-tie cases are:
  - Iter 1 ($\pi_t$, $[\mathbf{b}]_i = 0$): $\bar{s}_i, \bar{s}_{i,1}, \bar{s}_{i,2}$ (whose immediate successors $\bar{s}_{i,1}, \bar{s}_{i,2}, \bar{s}_{i,3}$ all choose $a_0$);
  - Iter 2 ($\pi_{t+1}$, $[\mathbf{b}]_i = 0$): $\bar{s}_i, \bar{s}_{i,1}$ (successors $\bar{s}_{i,1}, \bar{s}_{i,2}$ all choose $a_0$);
  - Iter 3 ($\pi_{t+2}$): $\bar{s}_i$ for $[\mathbf{b}]_i = 0$ (successor $\bar{s}_{i,1} = a_0$) and $s_i, s_{i,1}, s_{i,2}$ for $[\mathbf{b}^+]_i = 0$ (successors $s_{i,1}, s_{i,2}, s_{i,3}$ all choose $a_0$);
  - Iter 4 ($\pi_{t+3}$, $[\mathbf{b}^+]_i = 0$): $s_i, s_{i,1}$ (successors $s_{i,1}, s_{i,2}$ all choose $a_0$);
  - Iter 5 ($\pi_{t+4}$, $[\mathbf{b}^+]_i = 0$): $s_i$ (successor $s_{i,1} = a_0$).
  In **every** one of the 12 cases, $s$ currently chooses $a_0$ (collecting $+1$ immediately and jumping directly to $s_{i+1}$ or $\bar{s}_{i+1}$ in $(6 - j)L$ steps, $j = 0$ for $s_i, \bar{s}_i$), while $a_1$ collects $0$ immediately, visits the immediate successor $s_{i, j+1}$ (resp. $\bar{s}_{i, j+1}$) at step $L$, which chooses $a_0$ (collecting $+\gamma^L$ and jumping directly to $s_{i+1}$ or $\bar{s}_{i+1}$ at step $(6 - j)L$, with zero unshifted reward on either path and zero intermediate $+1$s since $\mathcal{S}_4 \cap \mathcal{S}_{\mathrm{bin}} = \emptyset$). The downstream $\gamma^{(6-j)L} V(s_{i+1})$ (resp. $\bar{s}_{i+1}$) cancels identically, so in all 12 cases $Q(s, a_0) - Q(s, a_1) = 1 - \gamma^L = 1 - \gamma^2 = 2^{1-q} - 2^{-2q} > 2^{-q} > 2^{-q-1} = \Delta$.

Hence, by induction on $\mathbf{b} = 0, 1, \dots, 2^d - 3$, Howard's greedy PI on $\mathcal{M}_d^{(\varepsilon)}$ starting at $\pi_0 = \pi[\mathbf{0}]$ visits $\pi_0, \pi_1, \dots, \pi_K$ with $K = 5(2^d - 2)$, with zero ties and strict gap $\ge \Delta = 2^{-q-1} > 0$ (in fact $\ge 1 - \gamma^2 > 2^{-q}$) at every state $s \in \mathcal{S}_{\mathrm{bin}}$ and every step $0 \le t < K$. $\square$

---

## Proof of the Main Theorem

Apply Theorem 1 to $\mathcal{M}_d^{(\varepsilon)}$ from Theorem 2:
- $N = 118d + 9 = O(d)$, $f_d = 16d + 1$,
- $r_{\max} = (96d + 16)2^{2d} + 2^{d+1} + 1$, so $q = 2N + \lceil \log_2 r_{\max} \rceil = O(d)$,
- $q_{\mathrm{tie}} = q(N + 1) + 4 = O(d^2)$, so $\log_2(R + 1) = O(d^2)$,
- $\Delta = 2^{-q-1}$, so $\lceil \log_2(1/\Delta) \rceil = q + 1 = O(d)$,
- $M = 2q + \lceil \log_2(R + 1) \rceil + (q + 1) + 6 = O(d^2)$, and $S = 2^{2M}$ has bit-length $O(d^2)$.

Thus $\mathcal{G}_d := \mathcal{G}(\mathcal{M}_d^{(\varepsilon)})$ is a simple, unweighted, unit-cost, strongly connected `PRO` instance with $f_d = 16d + 1$ free edges (at most one per vertex), $|\mathcal{V}_d| = O(N M^2) = O(d^5)$ vertices, $|\mathcal{E}_d| \le 2|\mathcal{V}_d| = O(d^5)$ edges, and all $2^{f_d}$ policies proper, on which `PRI` (`Algorithm 1` of `arXiv:1108.3779`) runs for at least
$$K_d = 5(2^d - 2) = \Omega\!\left(2^{f_d / 16}\right) = 2^{\Omega(|\mathcal{V}_d|^{1/5})} = 2^{\Omega(|\mathcal{E}_d|^{1/5})}$$
iterations, refuting Conjecture 1 of `arXiv:1108.3779`. $\blacksquare$

