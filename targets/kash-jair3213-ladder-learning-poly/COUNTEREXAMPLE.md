# Disproof of Exponential Stage-Learning Time in the 3-Player Ladder Game

We follow the exact game and $\epsilon$-stage learner definitions of Kash, Friedman, and Halpern (*JAIR* **40**, 2011, pp. 578 and 588–589).

## 1. Exact Model

Fix an integer $k \ge 5$ and action set $A = \{0, 1, \dots, k\}$ ($|A| = k + 1$). The 3-player game $G_k$ is symmetric, with player 1's payoff $u(x, y, z) \in \{0, 1\}$ (given opponent actions $y, z \in A$) defined by the table on p. 589:
- If $y \neq z$ and $\max(y, z) > 1$: $u(x, y, z) = 1$ if $x = 0$, and $0$ if $x > 0$.
- If $\{y, z\} = \{0, 1\}$: $u(x, y, z) = 1$ if $x = 1$, and $0$ if $x \neq 1$.
- If $y = z < k$: $u(x, y, z) = 1$ if $x = y + 1$, and $0$ if $x \neq y + 1$.
- If $y = z = k$: $u(x, k, k) = 1$ if $x = k$, and $0$ if $x \neq k$.

Notice that every opponent pair $(y, z) \in A^2$ has a **unique** best reply $\mathrm{br}(y, z) \in A$ (paying $1$, while all other actions pay $0$). For any profile $s = (a_1, a_2, a_3) \in A^3$, write $\mathrm{BR}(s) = (\mathrm{br}(a_2, a_3), \mathrm{br}(a_1, a_3), \mathrm{br}(a_1, a_2))$, and observe that $(k, k, k)$ is the unique pure Nash equilibrium (unique fixed point of $\mathrm{BR}$).

In stage $m \ge 0$ (consisting of $\tau$ independent rounds $r = 0, \dots, \tau - 1$), the agents hold a base-action profile $s_m = (a_1, a_2, a_3) \in A^3$. In each round $r$, independently across agents and rounds, agent $i$ plays $a_i$ with probability $1 - \epsilon$ and plays each $b \in A \setminus \{a_i\}$ with probability $\epsilon / (|A| - 1) = \epsilon / k$. At the end of stage $m$, each agent $i$ computes the empirical average payoff $V(b, i)$ over the rounds of stage $m$ in which $i$ played $b$ (with $V(b, i) = 0$ if $b$ was never played), and selects $a_i^{(m+1)} \in \arg\max_{b \in A} V(b, i)$ using an arbitrary (possibly history-dependent or adversarial) tie-breaking rule.

We consider the exact experimental parameters on p. 589:
$$\epsilon = \frac{1}{20}, \qquad \tau = 100(k + 1),$$
and define the first hitting time $T = \min\{m \ge 0 : s_m = (k, k, k)\}$. (In our bounds, every transition event forces the target action to be the **unique** maximizer of $V(\cdot, i)$ for every agent $i$, so tie-breaking is never invoked.)

---

## 2. Main Theorem

**Theorem.** *For every integer $k \ge 5$, every initial base-action profile $s_0 \in A^3$, and every tie-breaking rule, the $\epsilon$-stage learners with $\epsilon = 1/20$ and $\tau = 100(k+1)$ satisfy*
$$\mathbb{E}[T] \le 5 \cdot 2^{999} \cdot k^2.$$
*In particular, the expected learning time is $O(k^2)$, not exponential in $k$.*

### Elementary Inequality

We use the fact that $(1 - 1/x)^x \ge 1/4$ for all real $x \ge 2$. Indeed, $g(x) = x \ln(1 - 1/x)$ has derivative
$$g'(x) = \ln\!\left(1 - \frac{1}{x}\right) + \frac{1}{x - 1} = \frac{1}{x - 1} - \ln\!\left(1 + \frac{1}{x - 1}\right) > 0$$
for all $x > 1$ (since $\ln(1 + u) < u$ for $u > 0$), and $g(2) = \ln(1/4)$.

---

## 3. Lemma 1: Reaching $(1, 1, 1)$ in at Most 4 Steps

For every $s = (a_1, a_2, a_3) \in A^3 \setminus \{(k, k, k)\}$, define a deterministic successor $t(s) = (t_1, t_2, t_3) \in A^3$ by:
- $t(s) = (0, x + 1, x + 1)$ if $s = (x, x, x)$ with $2 \le x \le k - 1$ (the *reset* step);
- $t(s) = \mathrm{BR}(s)$ otherwise.

**Claim 1a (Graph distance $\le 4$).** *From every $s \in A^3 \setminus \{(k, k, k)\}$, iterating $s \mapsto t(s)$ reaches $(1, 1, 1)$ in at most $4$ steps.*

*Proof.* Up to permuting the 3 agents, there are 9 exhaustive cases for $s = (a_1, a_2, a_3) \neq (k, k, k)$:
1. $(1, 1, 1)$: $0$ steps.
2. $(0, 0, 0) \mapsto (1, 1, 1)$: $1$ step.
3. $(1, 0, 0) \mapsto (1, 1, 1)$: $1$ step.
4. $(y, 0, 0)$ with $y \ge 2$: $\mapsto (1, 0, 0) \mapsto (1, 1, 1)$ ($2$ steps).
5. $(x, y, z)$ pairwise distinct (so $\max(x, y, z) \ge 2$; note if $\{y, z\} = \{0, 1\}$ and $x \ge 2$, this maps to $(1, 0, 0) \mapsto (1, 1, 1)$ in $2$ steps, while if all pairs have $\max \ge 2$, it maps to $(0, 0, 0) \mapsto (1, 1, 1)$ in $2$ steps): $2$ steps.
6. $(x, y, y)$ with $x \neq y$ and $y \ge 2$: $\mapsto (y', 0, 0) \mapsto (1, 0, 0) \mapsto (1, 1, 1)$, where $y' = y + 1$ if $y < k$ and $y' = k$ if $y = k$ (note $y' \ge 3 > 1$, so $3$ steps).
7. $(x, 1, 1)$ with $x \ge 2$: $\mapsto (2, 0, 0) \mapsto (1, 0, 0) \mapsto (1, 1, 1)$ ($3$ steps).
8. $(0, 1, 1) \mapsto (2, 1, 1) \mapsto (2, 0, 0) \mapsto (1, 0, 0) \mapsto (1, 1, 1)$ ($4$ steps).
9. $(x, x, x)$ with $2 \le x \le k - 1$: reset gives $(0, x + 1, x + 1)$ with $x + 1 \ge 3 > 1$, which by Case 6 reaches $(1, 1, 1)$ in $3$ more steps ($4$ steps total).

(All-equal profiles are covered by Cases 1, 2, 9; profiles with exactly two equal coordinates are covered by Cases 3, 4 [$y=0$], 8, 7 [$y=1$], and 6 [$y \ge 2$]; pairwise-distinct profiles are covered by Case 5.) $\square$

**Claim 1b (Constant single-stage transition probability).** *For every $k \ge 5$ and every $s \in A^3 \setminus \{(k, k, k)\}$, letting $t = t(s)$, we have*
$$\Pr[s_{m+1} = t \mid s_m = s] \ge 2^{-221}.$$

*Proof.* Write $s = (a_1, a_2, a_3)$ and $t = (t_1, t_2, t_3)$. Note $t \neq s$ because $(k, k, k)$ is the unique fixed point of $\mathrm{BR}$ and a reset moves $(x, x, x)$ to $(0, x+1, x+1) \neq (x, x, x)$. Let $I = \{i \in \{1, 2, 3\} : t_i \neq a_i\}$ and $M = |I| \in \{1, 2, 3\}$.

For each agent $i \in \{1, 2, 3\}$ (writing $\{j, l\} = \{1, 2, 3\} \setminus \{i\}$), define the forbidden set
$$B_i = \bigl(\{0, 1, a_j + 1, a_l + 1, k\} \cap A\bigr) \setminus \{a_i, t_i\},$$
and set $D_i = B_i \cup \{t_i\}$ if $i \in I$, and $D_i = B_i$ if $i \notin I$. Note that $|D_i| \le 6$ and $a_i \notin D_i$. Also define the allowed action set $A_i = A \setminus D_i$.

Observe the key *rogue-zero property*: for any $i \in \{1, 2, 3\}$, any $b \in A_i \setminus \{a_i\}$, and any $v_j, v_l \in A$:
- Since $b \notin B_i$ and $b \notin \{a_i, t_i\}$, we have $b \in \{2, \dots, k - 1\}$ and $b - 1 \notin \{a_j, a_l\}$.
- By the payoff table, for $b \in \{2, \dots, k - 1\}$, we have $u(b, v_j, v_l) = 1$ **if and only if** $v_j = v_l = b - 1$.

For each ordered $M$-tuple of pairwise distinct rounds $\mathbf{r} = (r_i)_{i \in I} \in \{0, \dots, \tau - 1\}^M$, define the event $F_{\mathbf{r}}$ as follows:
1. For each $i \in I$, in round $r_i$:
   - agent $i$ plays $t_i$;
   - if $t = \mathrm{BR}(s)$, or if $t = (0, x+1, x+1)$ is a reset and $i \in \{2, 3\}$, the other two agents $(j, l)$ play $(a_j, a_l)$ (so $i$ receives payoff $u(t_i, a_j, a_l) = 1$, and $a_j \in A_j, a_l \in A_l$);
   - if $t = (0, x+1, x+1)$ is a reset ($2 \le x \le k - 1$) and $i = 1$ (so $t_1 = 0$), agent $2$ plays any action $z \in A_2 \setminus \{x\}$ and agent $3$ plays $x$. Notice $A_2 \setminus \{x\} = A \setminus \{0, 1, x, x+1, k\}$ has size at least $(k + 1) - 5 = k - 4 \ge k / 5$ (since $k \ge 5$). For any such $z$, we have $z \neq x$ and $\max(z, x) \ge x \ge 2$ and $z \ge 2 > 0$, so $u(0, z, x) = 1$, $u(z, 0, x) = 0$, and $u(x, 0, z) = 0$.
2. In every round $r \in R_{\mathrm{rest}} := \{0, \dots, \tau - 1\} \setminus \{r_i : i \in I\}$, each agent $i \in \{1, 2, 3\}$ plays an action in $A_i$.

*Pairwise disjointness.* On $F_{\mathbf{r}}$, for every $i \in I$, agent $i$ plays $t_i$ in round $r_i$, plays in $A_i = A \setminus (B_i \cup \{t_i\})$ in all rounds of $R_{\mathrm{rest}}$, and plays either $a_i \neq t_i$ or (in the reset round $r_1$ for $i = 2$) an action $z \in A \setminus \{0, 1, x, x+1, k\}$ with $z \neq x + 1 = t_2$ in all other special rounds $r_j$ ($j \neq i$). Hence $r_i$ is the **unique** round in which agent $i$ plays $t_i$. Thus the events $F_{\mathbf{r}}$ are pairwise disjoint across distinct tuples $\mathbf{r}$.

*Probability of $F_{\mathbf{r}}$.* In each special round $r_i$, agent $i$ plays $t_i$ with probability $\epsilon/k$, and the other two agents play the prescribed pair with probability $w_i$, where $w_i = (1 - \epsilon)^2$ except in the reset case with $i = 1$, where
$$w_1 = (1 - \epsilon) \cdot |A_2 \setminus \{x\}| \cdot \frac{\epsilon}{k} \ge (1 - \epsilon) \cdot \frac{k}{5} \cdot \frac{\epsilon}{k} = \frac{19}{2000}.$$
In each of the $\tau - M$ rounds of $R_{\mathrm{rest}}$, each agent $i$ independently lands in $A_i$ with probability $1 - |D_i|\epsilon/k \ge 1 - 6/(20k) = 1 - 3/(10k)$. Using $x = 10k/3 \ge 50/3 > 2$ and $3(\tau - M) \le 3(\tau - 1) = 300k + 297 \le 360k = 108x$ (valid for all $k \ge 5$ since $297 \le 300 \le 60k$), we get
$$\prod_{i=1}^{3} \left(1 - \frac{|D_i|\epsilon}{k}\right)^{\tau - M} \ge \left(1 - \frac{1}{x}\right)^{108x} \ge \left(\frac{1}{4}\right)^{108} = 2^{-216}.$$
There are $\tau(\tau-1)\cdots(\tau-M+1) \ge (\tau - 2)^M$ distinct tuples $\mathbf{r}$. For every $i \in I$ with $w_i = (1 - \epsilon)^2$,
$$(\tau - 2)\frac{\epsilon}{k}(1 - \epsilon)^2 = \frac{100k + 98}{20k}\cdot\frac{361}{400} > 5 \cdot \frac{361}{400} = \frac{361}{80} > 1,$$
while in the reset case with $i = 1$,
$$(\tau - 2)\frac{\epsilon}{k}w_1 > 5 \cdot \frac{19}{2000} = \frac{19}{400}.$$
Therefore, in all cases,
$$\sum_{\mathbf{r}} \Pr[F_{\mathbf{r}}] \ge \frac{19}{400} \cdot 2^{-216}.$$

*Conditional success given $F_{\mathbf{r}}$.* Fix any $\mathbf{r}$. We check that the event $G_{\mathbf{r}} := F_{\mathbf{r}} \cap \overline{\mathrm{Bad}_1} \cap \overline{\mathrm{Bad}_2}$ implies $\arg\max_{b \in A} V(b, i) = \{t_i\}$ for every $i \in \{1, 2, 3\}$, where:
- $\mathrm{Bad}_1$: in some round $r \in R_{\mathrm{rest}}$, some agent $i$ plays some $b \in A_i \setminus \{a_i\}$ and receives payoff $1$.
- $\mathrm{Bad}_2$: for some agent $i \in I$, agent $i$ never plays $a_i$ with payoff $0$ during $R_{\mathrm{rest}}$; or for some agent $i \notin I$, agent $i$ never plays $a_i$ with payoff $1$ during $R_{\mathrm{rest}}$.

First verify that $G_{\mathbf{r}}$ forces unique maximizer $t_i$ for every $i$:
- No agent ever plays any action in $B_i$, so $V(b, i) = 0$ for all $b \in B_i$.
- For any $b \in A_i \setminus \{a_i\}$, agent $i$ receives payoff $0$ in every round of $R_{\mathrm{rest}}$ (by $\overline{\mathrm{Bad}_1}$) and also in any special round where such a $b$ is played (namely agent $2$ playing $z$ in reset round $r_1$ gives $u(z, 0, x) = 0$; in all other special rounds, agents play only $a_m$ or $t_m$). Thus $V(b, i) = 0$.
- If $i \in I$, agent $i$ plays $t_i$ uniquely in round $r_i$ and receives payoff $1$, so $V(t_i, i) = 1$; and by $\overline{\mathrm{Bad}_2}$, agent $i$ plays $a_i$ at least once with payoff $0$, so $V(a_i, i) < 1$ (all payoffs lie in $\{0, 1\}$). Hence $\{t_i\}$ is the unique maximizer of $V(\cdot, i)$.
- If $i \notin I$ (so $t_i = a_i$), by $\overline{\mathrm{Bad}_2}$ agent $i$ plays $a_i$ at least once with payoff $1$, so $V(a_i, i) > 0 = V(b, i)$ for all $b \neq a_i$. Hence $\{t_i\}$ is the unique maximizer of $V(\cdot, i)$.

Finally, bound $\Pr[\mathrm{Bad}_1 \mid F_{\mathbf{r}}]$ and $\Pr[\mathrm{Bad}_2 \mid F_{\mathbf{r}}]$. Conditioned on $F_{\mathbf{r}}$, the rounds $r \in R_{\mathrm{rest}}$ are i.i.d. across rounds and independent across agents, with agent $i$ playing $a_i$ with probability $p_i = (1 - \epsilon) / (1 - |D_i|\epsilon/k) \ge 1 - \epsilon = 19/20$, and playing each $b \in A_i \setminus \{a_i\}$ with probability
$$q_i = \frac{\epsilon/k}{1 - |D_i|\epsilon/k} \le \frac{1/(20k)}{1 - 6/(20 \cdot 5)} = \frac{1/(20k)}{94/100} \le \frac{1}{18k}.$$
For $\mathrm{Bad}_1$: fix $r \in R_{\mathrm{rest}}$, $i \in \{1, 2, 3\}$, and $b \in A_i \setminus \{a_i\}$. By the rogue-zero property, payoff $1$ requires $v_j = v_l = b - 1$ with $b - 1 \notin \{a_j, a_l\}$. Thus $\Pr[v_j = b - 1 \mid F_{\mathbf{r}}] \le q_j$ (it is $0$ if $b - 1 \notin A_j$), and similarly for $l$. Hence by a union bound (since $|A_i \setminus \{a_i\}| \le k$ and $|R_{\mathrm{rest}}| < \tau = 100(k+1) \le 120k$ for $k \ge 5$),
$$\Pr[\mathrm{Bad}_1 \mid F_{\mathbf{r}}] \le 3 \cdot k \cdot 120k \cdot \left(\frac{1}{18k}\right)^3 = \frac{360}{5832k} \le \frac{360}{29160} = \frac{1}{81} < \frac{1}{80}.$$
For $\mathrm{Bad}_2$: in any round $r \in R_{\mathrm{rest}}$, all three agents play $(a_1, a_2, a_3)$ with probability $p_1 p_2 p_3 \ge (19/20)^3 = 6859/8000 > 4/5$. Note that if $i \in I$, then $u(a_i, a_j, a_l) = 0$ (for $t = \mathrm{BR}(s)$, because $a_i \neq \mathrm{br}(a_j, a_l)$; for a reset from $(x, x, x)$ with $x < k$, because $u(x, x, x) = 0$). If $i \notin I$, then $t = \mathrm{BR}(s)$ and $a_i = \mathrm{br}(a_j, a_l)$, so $u(a_i, a_j, a_l) = 1$. In either case, each round in $R_{\mathrm{rest}}$ independently satisfies agent $i$'s requirement with probability at least $4/5$. Since $|R_{\mathrm{rest}}| \ge \tau - 3 \ge 597 \ge 4$ for $k \ge 5$, a union bound over the 3 agents yields
$$\Pr[\mathrm{Bad}_2 \mid F_{\mathbf{r}}] \le 3 \cdot \left(\frac{1}{5}\right)^{597} < \frac{3}{625} < \frac{1}{200}.$$
Thus $\Pr[G_{\mathbf{r}} \mid F_{\mathbf{r}}] \ge 1 - \frac{1}{80} - \frac{1}{200} = \frac{393}{400} > \frac{19}{20}$. Summing over the disjoint events $F_{\mathbf{r}}$ gives
$$\Pr[s_{m+1} = t \mid s_m = s] \ge \frac{19}{20} \cdot \frac{19}{400} \cdot 2^{-216} = \frac{361}{8000} \cdot 2^{-216} > 2^{-5} \cdot 2^{-216} = 2^{-221}$$
(since $361 \cdot 32 = 11552 \ge 8000$). $\square$

---

## 4. Lemma 2: Direct Jump $(1, 1, 1) \to (k, k, k)$ in One Stage

**Claim 2.** *For every $k \ge 5$,*
$$\Pr[s_{m+1} = (k, k, k) \mid s_m = (1, 1, 1)] \ge \frac{2^{-115}}{k^2}.$$

*Proof.* At $s = (1, 1, 1)$, set $B = \{0, 2\}$ and $A' = A \setminus \{0, 2, k\} = \{1, 3, 4, \dots, k - 1\}$. Notice that for every $b \in A' \setminus \{1\} = \{3, \dots, k - 1\}$ and any $v_j, v_l \in A$, we have $u(b, v_j, v_l) = 1$ iff $v_j = v_l = b - 1$, where $b - 1 \ge 2 \neq 1$.

For each round $r \in \{0, \dots, \tau - 1\}$, let $F_r$ be the event that in round $r$ all three agents play $(k, k, k)$ (so all three receive payoff $u(k, k, k) = 1$), and in every other round $r' \neq r$ all three agents play in $A'$. Then $r$ is the unique round in which any agent plays $k$, so $F_0, \dots, F_{\tau - 1}$ are pairwise disjoint, and
$$\sum_{r=0}^{\tau - 1} \Pr[F_r] = \tau \left(\frac{\epsilon}{k}\right)^3 \left(1 - \frac{3\epsilon}{k}\right)^{3(\tau - 1)}.$$
Here $\tau (\epsilon/k)^3 = 100(k+1)/(8000 k^3) \ge 1/(80 k^2)$. Putting $x = 20k/3 \ge 100/3 > 2$, we have $3(\tau - 1) = 300k + 297 \le 360k = 54x$ for all $k \ge 5$, so $(1 - 3/(20k))^{3(\tau - 1)} \ge (1/4)^{54} = 2^{-108}$.

Conditioned on $F_r$, the $\tau - 1$ rounds $r' \neq r$ are i.i.d. across rounds and independent across agents, with each agent playing $1$ with probability $p = (1 - \epsilon)/(1 - 3\epsilon/k) \ge 19/20$ and each $b \in \{3, \dots, k - 1\}$ with probability $q = (\epsilon/k)/(1 - 3\epsilon/k) \le 1/(19k)$ (since $3/k \le 1$). Define:
- $\mathrm{Bad}_1$: in some round $r' \neq r$, some agent plays some $b \in \{3, \dots, k - 1\}$ and receives payoff $1$. By a union bound (since $b - 1 \neq 1$, both opponents must play $b - 1$, each with probability $\le q$),
  $$\Pr[\mathrm{Bad}_1 \mid F_r] \le 3 \cdot (k - 3) \cdot (\tau - 1) \cdot \left(\frac{1}{19k}\right)^3 < \frac{3 \cdot k \cdot 120k}{6859 k^3} = \frac{360}{6859k} \le \frac{360}{34295} < \frac{1}{90}.$$
- $\mathrm{Bad}_2$: some agent never plays $1$ with payoff $0$ during the $\tau - 1$ rounds $r' \neq r$. In each such round, $(1, 1, 1)$ occurs with probability $p^3 \ge (19/20)^3 > 4/5$ and gives $u(1, 1, 1) = 0$. Since $\tau - 1 \ge 599 \ge 4$,
  $$\Pr[\mathrm{Bad}_2 \mid F_r] \le 3 \cdot \left(\frac{1}{5}\right)^{599} < \frac{1}{200}.$$

On $F_r \cap \overline{\mathrm{Bad}_1} \cap \overline{\mathrm{Bad}_2}$, every agent $i$ has $V(k, i) = 1$, $V(0, i) = V(2, i) = 0$, $V(b, i) = 0$ for all $b \in \{3, \dots, k - 1\}$, and $V(1, i) < 1$. Thus $\{k\}$ is the unique maximizer of $V(\cdot, i)$ for all three agents, so $s_{m+1} = (k, k, k)$. Consequently,
$$\Pr[s_{m+1} = (k, k, k) \mid s_m = (1, 1, 1)] \ge \left(1 - \frac{1}{90} - \frac{1}{200}\right) \cdot \frac{1}{80 k^2} \cdot 2^{-108} > \frac{19}{1600} \cdot \frac{2^{-108}}{k^2} > \frac{2^{-115}}{k^2}$$
(since $19 \cdot 128 = 2432 \ge 1600$). $\square$

---

## 5. Proof of Main Theorem

Let $p = 2^{-999} / k^2$. For any integer $m \ge 0$ and any history $\mathcal{F}_{5m}$ up to the start of stage $5m$ such that $T > 5m$, we have $s_{5m} \in A^3 \setminus \{(k, k, k)\}$. By Claim 1a, there is a deterministic path $s_{5m} = u_0, u_1, \dots, u_d = (1, 1, 1)$ with $u_{j+1} = t(u_j)$ and $0 \le d \le 4$. Since stage $5m + j$ uses fresh independent randomness, Claim 1b (applied $d$ times) and Claim 2 (applied once at stage $5m + d$) give, since $d + 1 \le 5$:
$$\Pr[T \le 5(m + 1) \mid \mathcal{F}_{5m}] \ge \Pr[s_{5m+1} = u_1, \dots, s_{5m+d} = (1,1,1), s_{5m+d+1} = (k,k,k) \mid \mathcal{F}_{5m}]$$
$$\ge \bigl(2^{-221}\bigr)^d \cdot \frac{2^{-115}}{k^2} \ge 2^{-884} \cdot \frac{2^{-115}}{k^2} = \frac{2^{-999}}{k^2} = p.$$
(Because every transition event produces a unique $\arg\max$, this holds regardless of any history-dependent or adversarial tie-breaking rule.)

Taking expectations over $\{T > 5m\}$ yields $\Pr[T > 5(m + 1)] \le (1 - p)\Pr[T > 5m]$, so by induction $\Pr[T > 5m] \le (1 - p)^m$ for all $m \ge 0$. Since $T$ is a nonnegative integer,
$$\mathbb{E}[T] = \sum_{n=0}^{\infty} \Pr[T > n] = \sum_{m=0}^{\infty} \sum_{j=0}^{4} \Pr[T > 5m + j] \le 5 \sum_{m=0}^{\infty} \Pr[T > 5m] \le 5 \sum_{m=0}^{\infty} (1 - p)^m = \frac{5}{p} = 5 \cdot 2^{999} \cdot k^2.$$
(If $s_0 = (k, k, k)$, then $T = 0 \le 5 \cdot 2^{999} \cdot k^2$ trivially.) $\square$

---

## 6. Corollary: Fixed Stage Length $\tau = \lceil 1/\epsilon^2 \rceil = 400$, $\epsilon = 1/20$

Under the paper's general fixed-stage formula $\tau = \lceil 1/\epsilon^2 \rceil$ (p. 578) with $\epsilon = 1/20$ (so $\tau = 400$), the exact same construction applies for all $k \ge 5$:
- In Claim 1b, $\tau - 2 = 398$, so $(\tau - 2)\epsilon/k = 398/(20k) \ge 19/k$; since $M \le 3$ and $w_1 \ge 19/2000$, we obtain $\sum_{\mathbf{r}} \Pr[F_{\mathbf{r}}] \ge c_1 / k^3$ for a constant $c_1 > 0$ independent of $k$ (with $(1 - 3/(10k))^{1197} \ge (1 - 3/50)^{1197} > 0$). Also $\Pr[\mathrm{Bad}_1 \mid F_{\mathbf{r}}] \le 3k \cdot 400 / (18k)^3 = 1200/(5832k^2) < 1/100$ and $\Pr[\mathrm{Bad}_2 \mid F_{\mathbf{r}}] \le 3 (1/5)^{397} < 1/200$. Hence $\Pr[s_{m+1} = t \mid s_m = s] \ge c'_1 / k^3$.
- In Claim 2, $\tau (\epsilon/k)^3 = 400/(8000 k^3) = 1/(20 k^3)$ and $(1 - 3/(20k))^{1197} \ge (1 - 3/100)^{1197} > 0$, with $\Pr[\mathrm{Bad}_1 \mid F_r] < 1200/(6859 k^2) < 1/100$ and $\Pr[\mathrm{Bad}_2 \mid F_r] \le 3(1/5)^{399} < 1/200$. Hence $\Pr[s_{m+1} = (k,k,k) \mid s_m = (1,1,1)] \ge c'_2 / k^3$.
- Combining at most $4$ steps to $(1, 1, 1)$ plus $1$ jump to $(k, k, k)$ yields $\Pr[T \le 5(m+1) \mid \mathcal{F}_{5m}] \ge (c'_1)^4 c'_2 / k^{15}$, so $\mathbb{E}[T] \le C \cdot k^{15} = O(k^{15})$, again strictly polynomial in $k$.
