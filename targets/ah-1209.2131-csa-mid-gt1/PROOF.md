# Disproof of the Abhishek–Hajek `MID ≤ 1` Conjecture (`arXiv:1209.2131v1`)

## 1. Exact Problem Model

Following Vineet Abhishek and Bruce Hajek, *On the Incentive to Deviate in Core Selecting Combinatorial Auctions* (`arXiv:1209.2131v1`, §2, `paper.tex` lines 109–185):

- There is a finite set of items $M$ and a finite set of single-parameter buyers $N$. Each buyer $j \in N$ submits a single bid $b_j \ge 0$ for a fixed bundle $S_j \subseteq M$.
- A coalition $T \subseteq N$ is *feasible* if the bundles $\{S_j : j \in T\}$ are pairwise disjoint. Let $\mathcal{T}$ be the set of all feasible coalitions.
- An allocation (winning coalition) $W \in \mathcal{T}$ is *efficient* if
  $$\sum_{j \in W} b_j = \max_{T \in \mathcal{T}} \sum_{j \in T} b_j.$$
- The *Vickrey price vector* $\mathbf{v} = (v_j : j \in W)$ is defined by
  $$v_j = \max_{T \in \mathcal{T} : j \notin T} \sum_{i \in T} b_i \;-\; \sum_{i \in W \setminus \{j\}} b_i.$$
- A payment vector $\mathbf{p} = (p_j : j \in W)$ lies in the *core* with respect to $(W, \mathbf{b})$ if $p_j \le b_j$ for all $j \in W$ (individual rationality) and
  $$\sum_{i \in W \setminus C} p_i \ge \sum_{j \in C \setminus W} b_j \qquad \text{for all } C \in \mathcal{T}.$$
  Taking $C = W \setminus \{j\}$ gives $p_j \ge 0$.
- The *quadratic payment rule* (Euclidean Vickrey-nearest core-selecting rule) selects the unique minimizer $\mathbf{p}^*(\mathbf{b})$ of the strictly convex quadratic program `QUADRATIC(A, b, v, β)`:
  $$\min_{\mathbf{p} \in \mathbb{R}^{|W|}} \; (\mathbf{p} - \mathbf{v})^\top (\mathbf{p} - \mathbf{v}) \qquad \text{subject to } \mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}, \; \mathbf{p} \le \mathbf{b},$$
  where the rows of $\mathbf{A}$ are the indicator vectors of $W \setminus C$ and $\beta_C = \sum_{j \in C \setminus W} b_j$ for $C \in \mathcal{T}$.
- By strict convexity and linearity of the constraints (`paper.tex` lines 173–185), $\mathbf{p}$ is the unique optimal solution if and only if there exist multipliers $\boldsymbol{\lambda} \ge \mathbf{0}$ and $\boldsymbol{\mu} \ge \mathbf{0}$ satisfying the KKT conditions:
  $$\mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}, \quad \mathbf{p} \le \mathbf{b}, \quad \mathbf{p} = \mathbf{v} + \mathbf{A}^\top \boldsymbol{\lambda} - \boldsymbol{\mu}, \quad \boldsymbol{\lambda}^\top(\boldsymbol{\beta} - \mathbf{A}\mathbf{p}) = 0, \quad \boldsymbol{\mu}^\top(\mathbf{p} - \mathbf{b}) = 0.$$
- For a winning buyer $0 \in W$, the *marginal incentive to deviate* (`MID`) at $\mathbf{b}$ is the derivative $\frac{dp_0^*}{db_0}$ (holding all other bids fixed). Abhishek and Hajek conjecture (`paper.tex` Abstract L75–77, §1 L96) that $\mathrm{MID} \le 1$ in general for the quadratic payment rule.

---

## 2. Explicit Counterexample

Let $M = \{0, 1, 2, 3, 4, 5\}$ ($6$ items) and $N = \{0, 1, 2, 3, 4, 5, L_0, L_1, L_2, L_3\}$ ($10$ single-parameter buyers):

- **Six single-item buyers** $0, 1, 2, 3, 4, 5$ with bundles $S_i = \{i\}$ and bids
  $$b_0 = 5 + t, \qquad b_1 = b_2 = b_3 = b_4 = b_5 = 5,$$
  where $t$ ranges over the closed interval $\bigl[\tfrac{4}{3},\, 3\bigr]$ (so $b_0 \in \bigl[\tfrac{19}{3},\, 8\bigr]$).
- **Four package buyers** $L_0, L_1, L_2, L_3$ with bundles and fixed bids:
  $$\begin{aligned}
  L_0 &: S_{L_0} = \{0, 1, 3\}, && \beta_0 = 15, \\
  L_1 &: S_{L_1} = \{0, 2, 3, 4\}, && \beta_1 = 20, \\
  L_2 &: S_{L_2} = \{0, 1, 2, 4\}, && \beta_2 = 19, \\
  L_3 &: S_{L_3} = \{0, 3, 5\}, && \beta_3 = 15.
  \end{aligned}$$

*(Remark on competing single-item bids: If one additionally includes six losing single-item buyers bidding any value in $[0, 1]$ — e.g., $1$ — on $\{0\}, \dots, \{5\}$ respectively, as in the star-network convention of §3.1, every claim below holds verbatim with identical $W$, $\mathbf{v}(t)$, core region, and $\mathbf{p}^*(t)$, because replacing any buyer $i \in W$ by a losing single-item buyer lowers the coalition sum by at least $4 > 0$.)*

Define the $4 \times 6$ incidence matrix $\mathbf{A}$ whose rows are the indicator vectors of $S_{L_0}, S_{L_1}, S_{L_2}, S_{L_3}$:
$$\mathbf{A} = \begin{pmatrix}
1 & 1 & 0 & 1 & 0 & 0 \\
1 & 0 & 1 & 1 & 1 & 0 \\
1 & 1 & 1 & 0 & 1 & 0 \\
1 & 0 & 0 & 1 & 0 & 1
\end{pmatrix}, \qquad \boldsymbol{\beta} = \begin{pmatrix} 15 \\ 20 \\ 19 \\ 15 \end{pmatrix}.$$

---

## 3. Theorem and Proof

**Theorem.** For every $t \in \bigl[\tfrac{4}{3},\, 3\bigr]$ (equivalently, $b_0 \in \bigl[\tfrac{19}{3},\, 8\bigr]$):

1. $W = \{0, 1, 2, 3, 4, 5\}$ is the unique efficient allocation.
2. The Vickrey price vector is $\mathbf{v}(t) = (5,\, 5 - t,\, 5 - t,\, 5 - t,\, 5 - t,\, 5 - t)$.
3. The unique optimal payment vector $\mathbf{p}^*(t)$ of `QUADRATIC(A, b, v, β)` is
   $$\mathbf{p}^*(t) = \frac{1}{15}\bigl(72 + 16t,\; 69 - 8t,\; 72 - 4t,\; 84 - 8t,\; 72 - 4t,\; 69 - 8t\bigr).$$

In particular, for every $b_0 \in \bigl(\tfrac{19}{3},\, 8\bigr)$,
$$p_0^*(b_0) = \frac{16}{15} b_0 - \frac{8}{15}, \qquad \mathrm{MID}_0(b_0) = \frac{dp_0^*}{db_0} = \frac{16}{15} > 1.$$
Evaluating at the two integer bids $b_0 = 7$ ($t = 2$) and $b_0 = 8$ ($t = 3$) gives $p_0^*(7) = \tfrac{104}{15}$ and $p_0^*(8) = 8$, so increasing buyer $0$'s winning bid by $1$ increases buyer $0$'s payment by $\tfrac{16}{15} > 1$. Even restricting to strictly interior points (where all $\lambda_r > 0$ and all $v_i < p_i^* < b_i$), moving from $b_0 = 7$ ($t = 2$) to $b_0 = \tfrac{15}{2}$ ($t = \tfrac{5}{2}$) increases $p_0^*$ from $\tfrac{104}{15}$ to $\tfrac{112}{15}$, again with exact slope $\tfrac{16}{15} > 1$.

### Proof

**Step 1: Classification of all feasible coalitions.**
Because item $0$ belongs to every package $S_{L_0}, S_{L_1}, S_{L_2}, S_{L_3}$, no feasible coalition $T \in \mathcal{T}$ can contain two distinct package buyers. Thus every feasible coalition $T \in \mathcal{T}$ is either:
- a subset $T \subseteq W$, or
- $T = \{L_r\} \cup U$ for a unique $r \in \{0, 1, 2, 3\}$ and some subset $U \subseteq W \setminus S_{L_r}$.

**Step 2: Unique efficiency of $W$.**
The total bid of $W$ is $\sum_{i \in W} b_i = 30 + t$.
- For any proper subset $T \subsetneq W$, $\sum_{i \in T} b_i \le 30 + t - \min_i b_i = 25 + t < 30 + t$.
- For any $r \in \{0, 1, 2, 3\}$ and $U \subseteq W \setminus S_{L_r}$, since all $b_i > 0$,
  $$\sum_{j \in \{L_r\} \cup U} b_j \le \beta_r + \sum_{i \in W \setminus S_{L_r}} b_i = (30 + t) - \left(\sum_{i \in S_{L_r}} b_i - \beta_r\right).$$
  Evaluating $\sum_{i \in S_{L_r}} b_i - \beta_r$ for $r = 0, 1, 2, 3$ yields:
  - $r = 0$: $(5 + t) + 5 + 5 - 15 = t > 0$,
  - $r = 1$: $(5 + t) + 5 + 5 + 5 - 20 = t > 0$,
  - $r = 2$: $(5 + t) + 5 + 5 + 5 - 19 = t + 1 > 0$,
  - $r = 3$: $(5 + t) + 5 + 5 - 15 = t > 0$.

Since $t \ge \tfrac{4}{3} > 0$, every alternative feasible coalition has strictly smaller total bid than $W$. Hence $W$ is the unique efficient allocation.

**Step 3: Exact Vickrey prices.**
Fix any $i \in W$. By Step 1, a feasible coalition $T \in \mathcal{T}$ with $i \notin T$ maximizes $\sum_{j \in T} b_j$ at either $T = W \setminus \{i\}$ (giving $v_i \ge 0$) or $T = \{L_r\} \cup (W \setminus S_{L_r})$ for some $r$ with $i \in S_{L_r}$ (giving $\beta_r - \sum_{j \in S_{L_r} \setminus \{i\}} b_j$).
- For $i = 0$ (which lies in all four $S_{L_r}$): the four values $\beta_r - \sum_{j \in S_{L_r} \setminus \{0\}} b_j$ are $15 - 10 = 5$, $20 - 15 = 5$, $19 - 15 = 4$, and $15 - 10 = 5$. Thus $v_0(t) = \max\{0, 5, 5, 4, 5\} = 5$.
- For $i \in \{1, 2, 3, 4, 5\}$: for each $r$ with $i \in S_{L_r}$, $\sum_{j \in S_{L_r} \setminus \{i\}} b_j = (5 + t) + 5(|S_{L_r}| - 2) = 5(|S_{L_r}| - 1) + t$, so $\beta_r - \sum_{j \in S_{L_r} \setminus \{i\}} b_j = 5 - t$ for $r \in \{0, 1, 3\}$ and $4 - t$ for $r = 2$. Every $i \in \{1, 2, 3, 4, 5\}$ belongs to at least one of $S_{L_0}, S_{L_1}, S_{L_3}$:
  - $1 \in S_{L_0}$, $2 \in S_{L_1}$, $3 \in S_{L_0}$, $4 \in S_{L_1}$, $5 \in S_{L_3}$.
  Since $5 - t \ge 2 > 0$ for all $t \in \bigl[\tfrac{4}{3}, 3\bigr]$, we obtain $v_i(t) = 5 - t$ for all $i \in \{1, 2, 3, 4, 5\}$.

**Step 4: Core constraints.**
By Step 1, the coalition core constraints $\sum_{i \in W \setminus C} p_i \ge \sum_{j \in C \setminus W} b_j$ are precisely:
- for $C \subseteq W$: $\sum_{i \in W \setminus C} p_i \ge 0$, which is implied by $p_i \ge 0$ for all $i \in W$;
- for $C = \{L_r\} \cup U$ with $U \subseteq W \setminus S_{L_r}$: $\sum_{i \in S_{L_r}} p_i + \sum_{i \in (W \setminus S_{L_r}) \setminus U} p_i \ge \beta_r$, which (given $p_i \ge 0$) is strongest when $U = W \setminus S_{L_r}$, giving $\sum_{i \in S_{L_r}} p_i \ge \beta_r$, i.e., $\mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}$.

Together with individual rationality $\mathbf{p} \le \mathbf{b}$ and $p_i \ge 0$, the core polytope is $\{\mathbf{p} \in \mathbb{R}^6 : \mathbf{A}\mathbf{p} \ge \boldsymbol{\beta},\; \mathbf{0} \le \mathbf{p} \le \mathbf{b}\}$.

**Step 5: Exact KKT verification.**
Define the multiplier vector $\boldsymbol{\lambda}(t) \in \mathbb{R}^4$ and $\boldsymbol{\mu}(t) = \mathbf{0} \in \mathbb{R}^6$ by:
$$\lambda_0(t) = \frac{6 - 2t}{15}, \qquad \lambda_1(t) = \frac{9 + 2t}{15}, \qquad \lambda_2(t) = \frac{9t - 12}{15}, \qquad \lambda_3(t) = \frac{7t - 6}{15}.$$
1. *Dual feasibility ($\boldsymbol{\lambda}(t) \ge \mathbf{0}$, $\boldsymbol{\mu}(t) \ge \mathbf{0}$):* For $t \in \bigl[\tfrac{4}{3}, 3\bigr]$,
   - $6 - 2t \ge 0$ (strict for $t < 3$),
   - $9 + 2t \ge \tfrac{35}{3} > 0$,
   - $9t - 12 \ge 0$ (strict for $t > \tfrac{4}{3}$),
   - $7t - 6 \ge \tfrac{10}{3} > 0$.
   Thus $\boldsymbol{\lambda}(t) \ge \mathbf{0}$ on $\bigl[\tfrac{4}{3}, 3\bigr]$ and $\boldsymbol{\lambda}(t) > \mathbf{0}$ strictly on $\bigl(\tfrac{4}{3}, 3\bigr)$.

2. *Stationarity ($\mathbf{p}^*(t) = \mathbf{v}(t) + \mathbf{A}^\top \boldsymbol{\lambda}(t) - \boldsymbol{\mu}(t)$):* Computing each coordinate of $\mathbf{v}(t) + \mathbf{A}^\top \boldsymbol{\lambda}(t)$ directly:
   $$\begin{aligned}
   p_0^*(t) &= 5 + \lambda_0 + \lambda_1 + \lambda_2 + \lambda_3 = 5 + \frac{(6-2t)+(9+2t)+(9t-12)+(7t-6)}{15} = 5 + \frac{16t - 3}{15} = \frac{72 + 16t}{15}, \\
   p_1^*(t) &= (5 - t) + \lambda_0 + \lambda_2 = \frac{75 - 15t + (6-2t) + (9t-12)}{15} = \frac{69 - 8t}{15}, \\
   p_2^*(t) &= (5 - t) + \lambda_1 + \lambda_2 = \frac{75 - 15t + (9+2t) + (9t-12)}{15} = \frac{72 - 4t}{15}, \\
   p_3^*(t) &= (5 - t) + \lambda_0 + \lambda_1 + \lambda_3 = \frac{75 - 15t + (6-2t) + (9+2t) + (7t-6)}{15} = \frac{84 - 8t}{15}, \\
   p_4^*(t) &= (5 - t) + \lambda_1 + \lambda_2 = \frac{72 - 4t}{15}, \\
   p_5^*(t) &= (5 - t) + \lambda_3 = \frac{75 - 15t + (7t-6)}{15} = \frac{69 - 8t}{15}.
   \end{aligned}$$

3. *Tightness of all four package-core constraints ($\mathbf{A}\mathbf{p}^*(t) = \boldsymbol{\beta}$), giving complementary slackness $\boldsymbol{\lambda}^\top(\boldsymbol{\beta} - \mathbf{A}\mathbf{p}^*) = 0$:*
   $$\begin{aligned}
   p_0^* + p_1^* + p_3^* &= \frac{(72 + 16t) + (69 - 8t) + (84 - 8t)}{15} = \frac{225}{15} = 15 = \beta_0, \\
   p_0^* + p_2^* + p_3^* + p_4^* &= \frac{(72 + 16t) + (72 - 4t) + (84 - 8t) + (72 - 4t)}{15} = \frac{300}{15} = 20 = \beta_1, \\
   p_0^* + p_1^* + p_2^* + p_4^* &= \frac{(72 + 16t) + (69 - 8t) + (72 - 4t) + (72 - 4t)}{15} = \frac{285}{15} = 19 = \beta_2, \\
   p_0^* + p_3^* + p_5^* &= \frac{(72 + 16t) + (84 - 8t) + (69 - 8t)}{15} = \frac{225}{15} = 15 = \beta_3.
   \end{aligned}$$

4. *Individual rationality ($\mathbf{p}^*(t) \le \mathbf{b}(t)$) and nonnegativity ($\mathbf{p}^*(t) \ge \mathbf{v}(t) > \mathbf{0}$):*
   Since $\mathbf{A}$ has nonnegative entries and $\boldsymbol{\lambda}(t) \ge \mathbf{0}$, we have $p_i^*(t) \ge v_i(t) \ge 2 > 0$ for every $i \in \{0, \dots, 5\}$ and every $t \in \bigl[\tfrac{4}{3}, 3\bigr]$. For the upper bounds $b_i(t) - p_i^*(t)$:
   - $b_0(t) - p_0^*(t) = (5 + t) - \frac{72 + 16t}{15} = \frac{3 - t}{15} \ge 0$ (strict for $t < 3$),
   - $b_1(t) - p_1^*(t) = b_5(t) - p_5^*(t) = 5 - \frac{69 - 8t}{15} = \frac{6 + 8t}{15} > 0$,
   - $b_2(t) - p_2^*(t) = b_4(t) - p_4^*(t) = 5 - \frac{72 - 4t}{15} = \frac{3 + 4t}{15} > 0$,
   - $b_3(t) - p_3^*(t) = 5 - \frac{84 - 8t}{15} = \frac{8t - 9}{15} \ge \frac{5}{45} > 0$ (since $t \ge \tfrac{4}{3}$).
   Since $\boldsymbol{\mu}(t) = \mathbf{0}$, complementary slackness $\boldsymbol{\mu}^\top(\mathbf{p}^* - \mathbf{b}) = 0$ holds trivially.

   *(Direct optimality sanity check without quoting KKT: for every feasible $\mathbf{p}$ with $\mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}$, $\|\mathbf{p} - \mathbf{v}\|_2^2 - \|\mathbf{p}^* - \mathbf{v}\|_2^2 = \|\mathbf{p} - \mathbf{p}^*\|_2^2 + 2(\mathbf{p}^* - \mathbf{v})^\top(\mathbf{p} - \mathbf{p}^*) = \|\mathbf{p} - \mathbf{p}^*\|_2^2 + 2\boldsymbol{\lambda}^\top(\mathbf{A}\mathbf{p} - \boldsymbol{\beta}) \ge \|\mathbf{p} - \mathbf{p}^*\|_2^2$, proving directly that $\mathbf{p}^*(t)$ is the unique global minimizer.)*

5. *Conclusion:* Substituting $t = b_0 - 5$ into $p_0^*(t) = \frac{72 + 16t}{15}$ gives
   $$p_0^*(b_0) = \frac{16}{15} b_0 - \frac{8}{15} \qquad \text{for all } b_0 \in \left[\frac{19}{3},\, 8\right].$$
   Hence $\mathrm{MID}_0(b_0) = \frac{dp_0^*}{db_0} = \frac{16}{15} > 1$ everywhere on $\bigl(\tfrac{19}{3}, 8\bigr)$ (and the right-hand derivative at $b_0 = \tfrac{19}{3}$, as well as the left-hand derivative at $b_0 = 8$, equals $\tfrac{16}{15} > 1$). This refutes the Abhishek–Hajek conjecture. $\square$

---

## 4. Note on Boundary Values & MRC Variant

- At $t = 2$ ($b_0 = 7$): $\mathbf{v} = (5,3,3,3,3,3)$, $\boldsymbol{\lambda} = (\tfrac{2}{15}, \tfrac{13}{15}, \tfrac{2}{5}, \tfrac{8}{15})$, $\mathbf{p}^* = (\tfrac{104}{15}, \tfrac{53}{15}, \tfrac{64}{15}, \tfrac{68}{15}, \tfrac{64}{15}, \tfrac{53}{15})$.
- At $t = 3$ ($b_0 = 8$): $\mathbf{v} = (5,2,2,2,2,2)$, $\boldsymbol{\lambda} = (0, 1, 1, 1)$, $\mathbf{p}^* = (8, 3, 4, 4, 4, 3)$.
- **Why this does not violate Proposition `prop.marg_core` (star networks):** The four losing package bundles $\{0,1,3\}$, $\{0,2,3,4\}$, $\{0,1,2,4\}$, $\{0,3,5\}$ overlap heavily outside item $0$ (item $3$ lies in $L_0, L_1, L_3$; items $1,2,4$ each lie in two losing bundles). In a star network, each non-$0$ winner belongs to only one losing package, so every non-$0$ winner receives at most one multiplier $\lambda_j$ and the Markov-type bound `eq.iiiccc`–`eq.Jhat_bnd` enforces $\mathrm{MID}_0 \le 1$. Here, the overlap lets $\sum_{i \in S_{L_r} \setminus \{0\}} \Lambda_i$ exceed $|S_{L_r} \setminus \{0\}|\lambda_r$, keeping $p_0^*(t) < b_0(t)$ strictly while $\dot{p}_0^* = \frac{16}{15} > 1$.
- **Scope note on MRC:** This counterexample specifically refutes the conjecture for the `QUADRATIC` (Vickrey-nearest core-selecting) rule (`paper.tex` L96). On this same instance, the minimum revenue core (`MRC`) forces $p_0^{\mathrm{MRC}}(b_0) = b_0$ (slope $1$) across $b_0 \in [\tfrac{19}{3}, 8]$ (verified in `verify.py` via exact complementary-slackness duality), so whether `MID > 1` can occur for the MRC quadratic rule remains open.
