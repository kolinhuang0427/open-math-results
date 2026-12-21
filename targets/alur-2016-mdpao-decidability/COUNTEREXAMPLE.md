# Counterexample: Two-Register `MDPAO`s Do **Not** Always Admit Eventually-Periodic Optimal Strategies

- **Target:** `targets/alur-2016-mdpao-decidability/` (*CSL 2016*, *LIPIcs* **62**:29:1–29:20, `doi:10.4230/LIPIcs.CSL.2016.29`; **10.3 yrs**)
- **Owner:** `scout-3` | **Updated:** `2026-12-21T23:05:00Z`

## Main Theorem

**Theorem.** There exists an explicit **9-state, 2-register, 2-action** Markov Decision Process with Alternative Objectives (`MDPAO`, strictly under the exact semantics of Alur–Faella–Kannan–Singhania, [1, §2–§3, pp. 29:4–29:6], where register updates $\delta(q, \gamma)$ apply **only on non-terminating state transitions** and terminating transitions pay the **current** register valuation $\nu_n(x)$ or $\nu_n(y)$) with initial state $q_{\mathrm{init}} \in Q$, such that:
- registers $X = \{x, y\}$ and action set $\Gamma = \{\alpha, \beta\}$ ($|\Gamma| = 2$);
- **non-negative binary** register updates $\delta(q, \gamma) \in \{(0, 0), (0, 1), (1, 0), (1, 1)\} \subseteq \{0, 1\}^2$;
- **exact rational** transition probabilities $p(q, \gamma, \cdot) \in \mathbb{Q} \cap [0, 1]$ satisfying $\sum_{z \in X} p(q, \gamma, z) \ge \frac{1}{24} > 0$ for **every** $(q, \gamma) \in Q \times \Gamma$ (so $p_{\max}^0 = \frac{23}{24} < 1$);
- every configuration $(q_0, (m, 0))$ ($m \ge 1$) is reachable from the single initial configuration $(q_{\mathrm{init}}, (0, 0))$ along the **unique** state history $q_{\mathrm{init}}^m q_0$ at time step $m$ with strictly positive probability $2^{-(m+1)} > 0$;
- identical asymptotic slopes ($\mathrm{slope}_{q_0, x} = 0$, $\mathrm{slope}_{q_0, y} = 1$) and identical constant offsets ($\frac{19}{22}$) for both actions at $q_0$ (a tie-full instance);

such that **no optimal strategy** (under any tie-breaking rule) is **eventually periodic**. Specifically, for every integer $N \ge 1$ and every period $T \ge 1$, the arithmetic progression $\{N + m T : m \in \mathbb{N}\}$ contains both an integer $n_1$ where $\alpha$ is the **strictly unique** optimal action at $(q_0, (n_1, 0))$ and an integer $n_2$ where $\beta$ is the **strictly unique** optimal action at $(q_0, (n_2, 0))$. This simultaneously refutes eventually-periodic optimal strategies across:
1. global path-oblivious strategies $\sigma : Q \times V \to \Gamma$ (as in [1, Theorem 13 & Fig. 4]);
2. single-initial-configuration path-oblivious strategies from $(q_{\mathrm{init}}, (0, 0))$ (as in [1, §2 Problem, Theorem 8, §6.3]);
3. $\omega$-strategies $\pi = (\sigma_0, \sigma_1, \dots) \in S^\omega$ with $S = \Gamma^Q$ from $(q_{\mathrm{init}}, (0, 0))$ (as in [1, §6.2], since $\sigma_m(q_0)$ acts exclusively at $(q_0, (m, 0))$); and
4. full history-dependent and randomized strategies.

*(This answers negatively the concrete open question posed in [1, §8 p. 29:20]: "whether it is always the case that two-register MDPAOs admit optimal strategies that are eventually periodic (see Section 6)." Note: it does **not** settle the decidability of computing exact optimal expected costs for general MDPAOs, nor the minimum expected accumulated reward problem for OC-MDPs.)*

---

## Related Work & Distinction

The recent preprint by **Guilmant, Luca, Mayr, Ouaknine, and Worrell (2026)** [2] (`arXiv:2609.19438`) disproves Kučera's solvency-game periodicity conjecture [3] by constructing a 1-state OC-MDP (solvency game, gains in $\{-3, -2, -1, +1\}$, minimizing the *probability of eventual ruin*) whose unique optimal strategy is aperiodic, via a closely analogous mechanism: canceling common characteristic-polynomial factors down to an order-2 complex-root recurrence with an irrational rotation angle (via Niven's theorem [9]). Solvency games and two-register `MDPAO`s are distinct models with different objectives — solvency games have no per-step termination, require positive survival probability, and minimize eventual ruin probability, whereas `MDPAO`s require $\sum_{z \in X} p(q, \gamma, z) > 0$ at every step and minimize expected cost upon termination (reducing in [1, §6.1] to minimum expected accumulated reward in a terminating OC-MDP with $\{-1, 0, 1\}$ updates [5, 6]). Earlier work on OC-MDPs includes expected termination time [4], positivity-hardness on MDPs [7], and concisely represented strategies in OC-MDPs [8]; [2] does not mention `MDPAO`s or [1], and the present counterexample independently resolves [1, §8] directly within the exact `MDPAO` model.

---

## 1. The 9-State, 2-Register, 2-Action `MDPAO` $\mathcal{M}$

Set $Q := \{q_{\mathrm{init}}, q_0, q_H, q_1, q_3, q_{3b}, q_{3c}, q_L, q_{\mathrm{pay}}\}$, initial state $q_{\mathrm{init}}$, $X := \{x, y\}$, $\Gamma := \{\alpha, \beta\}$. Every unspecified probability is $0$. At states with a single effective transition ($q_{\mathrm{init}}, q_1, q_3, q_{3b}, q_{3c}, q_{\mathrm{pay}}$), $\beta$ is an identical copy of $\alpha$:

| State $q$ | Action $\gamma$ | Update $\delta(q, \gamma)$ | Transitions $p(q, \gamma, \cdot)$ | $\sum_{z \in X} p$ |
| :--- | :--- | :--- | :--- | :---: |
| $q_{\mathrm{init}}$ | $\alpha, \beta$ | $(1, 0)$ | $q_{\mathrm{init}} : \tfrac{1}{2},\; q_0 : \tfrac{1}{4},\; y : \tfrac{1}{4}$ | $\tfrac{1}{4}$ |
| $q_0$ | $\alpha$ | $(0, 0)$ | $q_H : \tfrac{1}{2},\; y : \tfrac{1}{2}$ | $\tfrac{1}{2}$ |
| $q_0$ | $\beta$ | $(0, 0)$ | $q_L : \tfrac{3}{4},\; q_{\mathrm{pay}} : \tfrac{5}{176},\; y : \tfrac{39}{176}$ | $\tfrac{39}{176}$ |
| $q_H$ | $\alpha$ | $(0, 0)$ | $q_1 : \tfrac{1}{3},\; q_3 : \tfrac{1}{2},\; q_{\mathrm{pay}} : \tfrac{1}{8},\; y : \tfrac{1}{24}$ | $\tfrac{1}{24}$ |
| $q_H$ | $\beta$ | $(0, 0)$ | $x : 1$ | $1$ |
| $q_1$ | $\alpha, \beta$ | $(0, 1)$ | $q_H : \tfrac{3}{4},\; y : \tfrac{1}{4}$ | $\tfrac{1}{4}$ |
| $q_3$ | $\alpha, \beta$ | $(0, 1)$ | $q_{3b} : \tfrac{1}{2},\; y : \tfrac{1}{2}$ | $\tfrac{1}{2}$ |
| $q_{3b}$ | $\alpha, \beta$ | $(0, 1)$ | $q_{3c} : \tfrac{1}{2},\; y : \tfrac{1}{2}$ | $\tfrac{1}{2}$ |
| $q_{3c}$ | $\alpha, \beta$ | $(0, 1)$ | $q_H : \tfrac{1}{2},\; y : \tfrac{1}{2}$ | $\tfrac{1}{2}$ |
| $q_L$ | $\alpha$ | $(0, 1)$ | $q_L : \tfrac{1}{2},\; y : \tfrac{1}{2}$ | $\tfrac{1}{2}$ |
| $q_L$ | $\beta$ | $(0, 0)$ | $x : 1$ | $1$ |
| $q_{\mathrm{pay}}$ | $\alpha, \beta$ | $(1, 1)$ | $q_{\mathrm{pay}} : \tfrac{4}{5},\; y : \tfrac{1}{5}$ | $\tfrac{1}{5}$ |

Check row sums:
- $(q_{\mathrm{init}}, *)$: $\frac{1}{2} + \frac{1}{4} + \frac{1}{4} = 1$;
- $(q_0, \beta)$: $\frac{3}{4} + \frac{5}{176} + \frac{39}{176} = \frac{132 + 5 + 39}{176} = \frac{176}{176} = 1$;
- $(q_H, \alpha)$: $\frac{1}{3} + \frac{1}{2} + \frac{1}{8} + \frac{1}{24} = \frac{8 + 12 + 3 + 1}{24} = \frac{24}{24} = 1$;
- all other rows sum visibly to $1$. Every state-action satisfies $\sum_{z \in X} p(q, \gamma, z) \ge \frac{1}{24} > 0$, and every update lies in $\{0, 1\}^2$.

Under the exact Bellman operator $T$ of [1, §3 p. 29:6]:
$$(Tg)(q, (x_0, y_0)) = \min_{\gamma \in \Gamma}\left(\sum_{z \in X} p(q, \gamma, z)\,\nu_0(z) + \sum_{q' \in Q} p(q, \gamma, q')\,g(q', (x_0, y_0) + \delta(q, \gamma))\right),$$
where $\nu_0(x) = x_0$ and $\nu_0(y) = y_0$ (terminating transitions pay the **current** valuation before $\delta$). Note that $\mathcal{M}$ is a DAG of four layers: $q_{\mathrm{init}}$ transitions to $q_{\mathrm{init}}, q_0, y$; $q_0$ transitions strictly into the three non-interacting components $q_{\mathrm{pay}}$, $\{q_L\}$, and $\{q_H, q_1, q_3, q_{3b}, q_{3c}\}$ (with $q_H$ also exiting to $q_{\mathrm{pay}}$).

---

## 2. Exact Value Functions $f(q, x, y) = f(q, x - y, 0) + y$

Write $f(q, n) := f(q, n, 0)$ for the minimum expected cost starting at state $q$ with register valuation $(n, 0)$ ($n \in \mathbb{Z}$). By translation invariance ([1, Lemma 3]), $f(q, x, y) = f(q, x - y, 0) + y$ for all $(x, y) \in \mathbb{Z}^2$, and likewise $f_\sigma(q, x, y) = f_\sigma(q, x - y, 0) + y$ for every strategy $\sigma$ (every path's cost shifts by $+y$). Moreover, by [1, Lemmas 1–2], the optimal value function $f$ is the **unique** fixed point of $T$ in the space $\mathcal{L}$ of linearly bounded functions (the Lemma 1 bound $f_\perp \le f_\sigma \le f_\top$ and monotone convergence $T^k f_\perp \to f$ apply verbatim to all randomized history-dependent strategies, since at every step the conditional expectation given the history is bounded below by choosing the minimizing action of $T$).

### 2.1 Component $q_{\mathrm{pay}}$
From $(q_{\mathrm{pay}}, (n, 0))$, $\alpha$ and $\beta$ are identical with $\delta = (1, 1)$: with probability $\frac{1}{5}$ the process terminates at $y = 0$ (cost $0$), and with probability $\frac{4}{5}$ it moves to $(q_{\mathrm{pay}}, (n+1, 1))$ (expected cost $1 + f(q_{\mathrm{pay}}, n)$). Equivalently, it terminates at step $k \ge 1$ with probability $\bigl(\frac{4}{5}\bigr)^{k-1}\frac{1}{5}$ and register value $y = k - 1$, so for all $n \in \mathbb{Z}$:
$$f(q_{\mathrm{pay}}, n) = \sum_{k=1}^{\infty} (k - 1)\Bigl(\frac{4}{5}\Bigr)^{k-1}\frac{1}{5} = \frac{4/5}{1 - 4/5} = 4.$$
*(Bellman check: $\frac{1}{5}\cdot 0 + \frac{4}{5}(1 + 4) = 4$.)*

### 2.2 Component $L$ ($\{q_L\}$)
Define $l : \mathbb{Z} \to \mathbb{Q}$ by:
$$l(n) := \begin{cases} n & \text{if } n \le 0, \\ 1 - \bigl(\tfrac{1}{2}\bigr)^n & \text{if } n \ge 0. \end{cases}$$
*(Consistent at $n = 0$: $1 - 1 = 0$.)*
- **Bellman check:** At $(q_L, (n, 0))$, action $\beta$ terminates at $x = n$ (cost $n$), and action $\alpha$ ($\delta = (0, 1)$) terminates at $y = 0$ with probability $\frac{1}{2}$ (cost $0$) or moves to $(q_L, (n, 1))$ with probability $\frac{1}{2}$ (cost $1 + l(n - 1)$), giving $\frac{1}{2} + \frac{1}{2} l(n - 1)$:
  - If $n \le 0$: $\frac{1}{2} + \frac{1}{2}(n - 1) - n = -\frac{n}{2} \ge 0$ (strict for $n < 0$, tie $0 = 0$ at $n = 0$), so $\min(n, \frac{1}{2} + \frac{1}{2} l(n - 1)) = n = l(n)$.
  - If $n \ge 1$: $\frac{1}{2} + \frac{1}{2}(1 - 2^{-(n-1)}) = 1 - 2^{-n} < 1 \le n$, so $\min(n, \frac{1}{2} + \frac{1}{2} l(n - 1)) = l(n)$.
- **Exactness ($f(q_L, n) = l(n)$ for all $n \in \mathbb{Z}$):** Every path from $(q_L, (n, 0))$ terminates at $(n, y_k)$ with $y_k \ge 0$, so $f(q_L, n) \ge \min(n, 0)$ (hence $l(n) - f(q_L, n) \le 1$), while the path-oblivious strategy $\sigma_L$ picking $\beta$ for $n \le 0$ and $\alpha$ for $n \ge 1$ yields $n$ for $n \le 0$ and $\sum_{k=1}^n (k - 1)2^{-k} + n 2^{-n} = 1 - 2^{-n} = l(n)$ for $n \ge 1$ (so $f(q_L, n) \le l(n)$). Put $D := \sup_{n \in \mathbb{Z}}(l(n) - f(q_L, n)) \in [0, 1]$; from $f(q_L, n) = \min(n, \frac{1}{2} + \frac{1}{2} f(q_L, n - 1))$, if $\beta$ achieves the minimum then $l(n) - f(q_L, n) \le 0$, and otherwise $l(n) - f(q_L, n) \le \frac{1}{2}(l(n - 1) - f(q_L, n - 1)) \le \frac{1}{2} D$, yielding $D \le \frac{1}{2} D$, so $D = 0$.

### 2.3 Component $H$ ($\{q_H, q_1, q_3, q_{3b}, q_{3c}\}$)
From $(q_H, (n, 0))$, action $\beta$ exits to $x$ at cost $n$. Under action $\alpha$ ($\delta = (0, 0)$):
- From $(q_1, (n, 0))$ ($\delta = (0, 1)$): exits to $y = 0$ (prob $\frac{1}{4}$, cost $0$) or moves to $(q_H, (n, 1))$ (prob $\frac{3}{4}$, cost $1 + f(q_H, n - 1)$), giving $f(q_1, n) = \frac{3}{4} + \frac{3}{4} f(q_H, n - 1)$.
- From $(q_3, (n, 0))$: unrolling $q_3 \to q_{3b} \to q_{3c} \to q_H$ (each with $\delta = (0, 1)$, prob $\frac{1}{2}$ exit to $y$ at current register value $0$, prob $\frac{1}{2}$ continue with $y$ incremented by $1$):
  - $f(q_{3c}, m) = \frac{1}{2}\cdot 0 + \frac{1}{2}(1 + f(q_H, m - 1)) = \frac{1}{2} + \frac{1}{2} f(q_H, m - 1)$,
  - $f(q_{3b}, m) = \frac{1}{2}\cdot 0 + \frac{1}{2}(1 + f(q_{3c}, m - 1)) = \frac{3}{4} + \frac{1}{4} f(q_H, m - 2)$,
  - $f(q_3, n) = \frac{1}{2}\cdot 0 + \frac{1}{2}(1 + f(q_{3b}, n - 1)) = \frac{7}{8} + \frac{1}{8} f(q_H, n - 3)$.
- Combining at $q_H$ ($\frac{1}{3}$ to $q_1$, $\frac{1}{2}$ to $q_3$, $\frac{1}{8}$ to $q_{\mathrm{pay}}$ with value $4$, $\frac{1}{24}$ to $y$ with value $0$):
  $$F_\alpha(f)(n) := \frac{1}{3}\Bigl(\frac{3}{4} + \frac{3}{4} f(n - 1)\Bigr) + \frac{1}{2}\Bigl(\frac{7}{8} + \frac{1}{8} f(n - 3)\Bigr) + \frac{1}{8}\cdot 4 + \frac{1}{24}\cdot 0 = \frac{19}{16} + \frac{1}{4} f(n - 1) + \frac{1}{16} f(n - 3).$$

Define $h : \mathbb{Z} \to \mathbb{Q}$ recursively by:
$$h(n) := \begin{cases} n & \text{if } n \le 1, \\ \dfrac{19}{16} + \dfrac{1}{4} h(n - 1) + \dfrac{1}{16} h(n - 3) & \text{if } n \ge 2. \end{cases}$$
- **Bellman check:**
  - If $n \le 1$: $F_\alpha(h)(n) - n = \frac{19}{16} + \frac{1}{4}(n - 1) + \frac{1}{16}(n - 3) - n = \frac{12 - 11n}{16} \ge \frac{1}{16} > 0$, so $\min(n, F_\alpha(h)(n)) = n = h(n)$ strictly.
  - If $n \ge 2$: by strong induction $h(m) < 2$ for all $m \le n - 1$ (since $h(m) = m \le 1 < 2$ for $m \le 1$), whence $h(n) < \frac{19}{16} + \bigl(\frac{1}{4} + \frac{1}{16}\bigr)\cdot 2 = \frac{29}{16} < 2 \le n$, so $\min(n, F_\alpha(h)(n)) = h(n)$ strictly.
- **Exactness ($f(q_H, n) = h(n)$ for all $n \in \mathbb{Z}$):** Contraction with factor $\frac{1}{4} + \frac{1}{16} = \frac{5}{16} < 1$ (equivalently, uniqueness of $T$'s fixed point in $\mathcal{L}$ by [1, Lemmas 1–2]):
  - *Lower bound:* Every path from $(q_H, (n, 0))$ exits with $x = n$ or $y \ge 0$ (cost $\ge \min(n, 0)$), so $0 \le D := \sup_{n \in \mathbb{Z}} \max(0, h(n) - f(q_H, n)) \le 2 < \infty$; the Bellman inequality yields $D \le \frac{5}{16} D$, hence $D = 0$.
  - *Upper bound:* Consider $\sigma_H$ choosing $\beta$ for $n \le 1$ and $\alpha$ for $n \ge 2$. Each return to $q_H$ occurs with probability $\frac{5}{16}$ and increases $y$ by at most $3$ (leaving $x = n$ fixed). If a path exits after $k \ge 0$ returns to $q_H$: exiting to $y$ pays $y \le 3k + 2$; exiting to $q_{\mathrm{pay}}$ adds expected cost $y + 4 \le 3k + 4$; exiting via $\beta$ at $q_H$ occurs only when $n - y \le 1$, so it pays $n \le y + 1 \le 3k + 1$. In every case the conditional expected cost given $k$ returns is at most $3k + 4$, so $f_{\sigma_H}(q_H, n) \le \sum_{k=0}^{\infty} \bigl(\frac{5}{16}\bigr)^k (3k + 4) < \infty$ uniformly for all $n \ge 2$ (and $f_{\sigma_H}(q_H, n) = n = h(n)$ for $n \le 1$). Putting $D' := \sup_{n \in \mathbb{Z}} \max(0, f_{\sigma_H}(q_H, n) - h(n)) < \infty$, the recurrence yields $D' \le \frac{5}{16} D'$, hence $D' = 0$.

---

## 3. Exact Closed Form of the Action Gap $\Delta(n)$ at $q_0$

For every $n \ge 1$, the exact expected costs of actions $\alpha$ and $\beta$ at $(q_0, (n, 0))$ are:
$$f_\alpha(q_0, n) = \frac{1}{2}\, h(n), \qquad f_\beta(q_0, n) = \frac{3}{4}\, l(n) + \frac{5}{176}\cdot 4 = \frac{3}{4}\, l(n) + \frac{5}{44}.$$
Put $c^* := \frac{19}{11}$ (unique solution of $c^* = \frac{19}{16} + \frac{5}{16} c^*$) and $g(n) := h(n) - c^*$. Then $g(n)$ satisfies
$$g(n) = \frac{1}{4}\, g(n - 1) + \frac{1}{16}\, g(n - 3) \qquad \forall n \ge 2,$$
with initial values:
$$g(-1) = -1 - \frac{19}{11} = -\frac{30}{11}, \qquad g(0) = -\frac{19}{11}, \qquad g(1) = 1 - \frac{19}{11} = -\frac{8}{11}.$$
Its characteristic polynomial factors exactly over $\mathbb{Q}$ as:
$$\lambda^3 - \frac{1}{4}\lambda^2 - \frac{1}{16} = \Bigl(\lambda - \frac{1}{2}\Bigr)\Bigl(\lambda^2 + \frac{1}{4}\lambda + \frac{1}{8}\Bigr).$$
Projecting $(g(-1), g(0), g(1))$ onto the $\lambda_0 = \frac{1}{2}$ eigenspace gives:
$$C_0 := g(1) + \frac{1}{4} g(0) + \frac{1}{8} g(-1) = -\frac{8}{11} - \frac{19}{44} - \frac{30}{88} = \frac{-64 - 38 - 30}{88} = -\frac{132}{88} = -\frac{3}{2}.$$

Define $r_n := g(n) - C_0 \cdot \bigl(\frac{1}{2}\bigr)^n = g(n) + \frac{3}{2}\cdot \bigl(\frac{1}{2}\bigr)^n$.
1. **Order-2 complex-root recurrence for all $n \ge 1$:** Check directly:
   - $r_{-1} = -\frac{30}{11} + 3 = \frac{3}{11}$;
   - $r_0 = -\frac{19}{11} + \frac{3}{2} = -\frac{5}{22}$;
   - $r_1 = -\frac{8}{11} + \frac{3}{4} = \frac{1}{44}$.
   At $n = 1$: $-\frac{1}{4} r_0 - \frac{1}{8} r_{-1} = \frac{5}{88} - \frac{3}{88} = \frac{2}{88} = \frac{1}{44} = r_1$. By linearity, since $r_n = \frac{1}{4} r_{n-1} + \frac{1}{16} r_{n-3}$ for all $n \ge 2$, the sequence $w_n := r_n + \frac{1}{4} r_{n-1} + \frac{1}{8} r_{n-2}$ satisfies $w_1 = 0$ and $w_n = \frac{1}{2} w_{n-1}$ for all $n \ge 2$ (from $(\lambda - \frac{1}{2})(\lambda^2 + \frac{1}{4}\lambda + \frac{1}{8}) = \lambda^3 - \frac{1}{4}\lambda^2 - \frac{1}{16}$), so $w_n = 0$ identically! Hence:
   $$r_n = -\frac{1}{4}\, r_{n-1} - \frac{1}{8}\, r_{n-2} \qquad \forall n \ge 1.$$
2. **Exact cancellation of constant and $(1/2)^n$ terms in $\Delta(n)$:** For every $n \ge 1$,
   $$f_\beta(q_0, n) = \frac{3}{4}\Bigl(1 - \bigl(\tfrac{1}{2}\bigr)^n\Bigr) + \frac{5}{44} = \Bigl(\frac{33}{44} + \frac{5}{44}\Bigr) - \frac{3}{4}\cdot\bigl(\tfrac{1}{2}\bigr)^n = \frac{19}{22} - \frac{3}{4}\cdot\bigl(\tfrac{1}{2}\bigr)^n = \frac{1}{2} c^* + \frac{1}{2} C_0\cdot\bigl(\tfrac{1}{2}\bigr)^n.$$
   Therefore, for **every** $n \ge 1$:
   $$\Delta(n) := f_\alpha(q_0, n) - f_\beta(q_0, n) = \frac{1}{2}\bigl(c^* + g(n)\bigr) - \Bigl(\frac{1}{2} c^* + \frac{1}{2} C_0\cdot\bigl(\tfrac{1}{2}\bigr)^n\Bigr) = \frac{1}{2}\, r_n.$$
   Thus at $(q_0, (n, 0))$ ($n \ge 1$):
   - $\alpha$ is the **strictly unique** optimal action iff $r_n < 0$;
   - $\beta$ is the **strictly unique** optimal action iff $r_n > 0$.

---

## 4. Proof of Non-Eventual-Periodicity (Irrational Angle + Pigeonhole Density)

The characteristic quadratic $\lambda^2 + \frac{1}{4}\lambda + \frac{1}{8} = 0$ has discriminant $\frac{1}{16} - \frac{1}{2} = -\frac{7}{16} < 0$, with complex-conjugate roots $\lambda_\pm = \rho_0 e^{\pm i\theta}$, where $\rho_0 := \frac{1}{2\sqrt{2}} > 0$ and $\theta \in (\pi/2, \pi)$ satisfies $\cos\theta = -\frac{1}{2\sqrt{2}}$ and $\sin\theta = \frac{\sqrt{7}}{2\sqrt{2}}$. Hence the unique real solution of $r_n = -\frac{1}{4} r_{n-1} - \frac{1}{8} r_{n-2}$ ($n \ge 0$) is:
$$r_n = R\, \rho_0^n \cos(n\theta + \phi),$$
where $u := r_0 = -\frac{5}{22} \neq 0$, $v := \frac{r_1 + u/8}{\sqrt{7}/8}$, $R := \sqrt{u^2 + v^2} > 0$, and $\phi \in [0, 2\pi)$ satisfies $\cos\phi = u/R$ and $\sin\phi = -v/R$.

**Lemma (Irrationality of $\theta / (2\pi)$).** $\theta / (2\pi) \notin \mathbb{Q}$.

*Proof.* We have $2\cos(2\theta) = 2(2\cos^2\theta - 1) = 2\bigl(\frac{1}{4} - 1\bigr) = -\frac{3}{2}$. Define $P_0(t) := 2$, $P_1(t) := t$, and $P_{k+1}(t) := t P_k(t) - P_{k-1}(t)$ for $k \ge 1$. By induction, each $P_k \in \mathbb{Z}[t]$ ($k \ge 1$) is **monic** and satisfies $P_k(2\cos\alpha) = 2\cos(k\alpha)$. If $\theta / (2\pi) = a/b \in \mathbb{Q}$ ($a \in \mathbb{Z}, b \ge 1$), then $P_b(-3/2) = P_b(2\cos(2\theta)) = 2\cos(4\pi a) = 2$, so $-\frac{3}{2}$ is a rational root of the monic integer polynomial $P_b(t) - 2 \in \mathbb{Z}[t]$, contradicting the Rational Root Theorem since $-\frac{3}{2} \notin \mathbb{Z}$. $\square$ *(Equivalently, $\theta / \pi \notin \mathbb{Q}$ by Niven [9, Cor. 3.12].)*

**Proof of Theorem.** Fix any integers $N \ge 1$ and $T \ge 1$, and put $\psi := T\theta \bmod 2\pi \in [0, 2\pi)$; since $\theta / (2\pi) \notin \mathbb{Q}$ and $T \ge 1$, $\psi / (2\pi) \notin \mathbb{Q}$.

Partition $[0, 2\pi)$ into $5$ half-open arcs of length $2\pi/5 < \pi/2$. By pigeonhole, among $\{0, \psi, 2\psi, 3\psi, 4\psi, 5\psi\} \bmod 2\pi$ there exist $0 \le j_1 < j_2 \le 5$ in the same arc; put $d := j_2 - j_1 \ge 1$, and let $\eta \in (-\pi, \pi]$ be the unique representative of $d\psi$ modulo $2\pi$. Then $0 < |\eta| < 2\pi/5 < \pi/2$ ($\eta \neq 0$ since $d\psi / (2\pi) \notin \mathbb{Q}$). As $s = 0, 1, 2, \dots$ increases, the points $(N\theta + \phi + s\eta) \bmod 2\pi$ step around $\mathbb{R}/2\pi\mathbb{Z}$ with non-zero step size $|\eta| < \pi/2$, so they cannot skip over any open arc of length $\pi/2$. In particular:
- there exists $s_1 \ge 0$ with $(N + s_1 d T)\theta + \phi \in (3\pi/4, 5\pi/4) \pmod{2\pi}$, giving $\cos < 0$, hence $r_{n_1} < 0$ and $\Delta(n_1) < 0$ (so $\alpha$ is **strictly uniquely** optimal at $n_1 := N + s_1 d T$);
- there exists $s_2 \ge 0$ with $(N + s_2 d T)\theta + \phi \in (-\pi/4, \pi/4) \pmod{2\pi}$, giving $\cos > 0$, hence $r_{n_2} > 0$ and $\Delta(n_2) > 0$ (so $\beta$ is **strictly uniquely** optimal at $n_2 := N + s_2 d T$).

Notice $n_1, n_2 \ge N$ and $n_1 \equiv n_2 \equiv N \pmod{T}$. Starting from the single initial configuration $(q_{\mathrm{init}}, (0, 0))$, every $(q_0, (m, 0))$ ($m \ge 1$) is reached along the unique history $q_{\mathrm{init}}^m q_0$ at time step $m$ with probability $2^{-(m-1)} \cdot \frac{1}{4} = 2^{-(m+1)} > 0$. Any optimal strategy (global path-oblivious $\sigma : Q \times V \to \Gamma$, single-initial-state path-oblivious from $(q_{\mathrm{init}}, (0, 0))$, $\omega$-strategy $\pi = (\sigma_0, \sigma_1, \dots) \in (\Gamma^Q)^\omega$ — since $\sigma_m(q_0)$ acts exclusively at $(q_0, (m, 0))$ — or full history-dependent randomized strategy) must therefore choose $\alpha$ with probability $1$ at $(q_0, (n_1, 0))$ (step $n_1$) and $\beta$ with probability $1$ at $(q_0, (n_2, 0))$ (step $n_2$), contradicting eventual periodicity with start $N$ and period $T$. $\blacksquare$

---

## Verification

Pure stdlib `fractions.Fraction` exact arithmetic in [verify.py](verify.py) (`AST_BAD: []`, exit `0`, all 6 suites `PASS`):
- **Suite 0:** Self-contained zero-float AST audit (`AST_BAD: []`; no `float`, `complex`, `/`, `//`, `**`, `%`).
- **Suite 1:** Exact *CSL 2016* Fig. 1 semantics self-check using the exact same `eval_state_action` helper (`f_{α^ω}(0, 0) = 1` and `f_{(αβ)^ω}(0, 0) = 1/3`, confirming terminating transitions pay current `ν_0(x), ν_0(y)` before `δ`).
- **Suite 2:** Model validity (`9` states incl. `q_init`, `2` registers, `2` actions, `δ ∈ {0, 1}^2`, every row sums to `Fraction(1)`, every `∑_X p ≥ 1/24 > 0`) plus exact reachability probability `2^{-(m+1)} > 0` for `(q_0, (m, 0))` along `q_init^m q_0` (`m = 1..50`).
- **Suite 3:** Exact Bellman optimality for all 9 states across `n ∈ [-20, 400]` at both `(n, 0)` and shifted `(n+7, 7)`, verifying `f(q_pay, n) = 4`, `l(n)`, `h(n) < 2 ≤ n` for `n ≥ 2`, `F_α(h)(n) > n` for `n ≤ 1`, and exact cancellation `Δ(n) = (1/2) r_n` for `n ∈ [1, 400]`.
- **Suite 4:** Exact factorization `(λ - 1/2)(λ^2 + (1/4)λ + 1/8) = λ^3 - (1/4)λ^2 - 1/16`, `C_0 = -3/2`, `r_n = -(1/4)r_{n-1} - (1/8)r_{n-2}`, `r_0 = -5/22 ≠ 0`, `2 cos(2θ) = -3/2`, and monic Chebyshev polynomials `P_1..P_9` verifying `P_b(-3/2) ≠ 2`.
- **Suite 5:** Non-periodicity check refuting every candidate period `T ∈ {1..30}` on `n ∈ {1..400}` (incl. `T = 13`), with exact optimal action prefix printed.

## References

1. R. Alur, M. Faella, S. Kannan, and N. Singhania. *Hedging Bets in Markov Decision Processes.* In J.-M. Talbot and L. Regnier (eds.), *CSL 2016*, *LIPIcs* **62**, pp. 29:1–29:20, 2016 (`doi:10.4230/LIPIcs.CSL.2016.29`).
2. Q. Guilmant, F. Luca, R. Mayr, J. Ouaknine, and J. Worrell. *On Periodic and Aperiodic Optimal Strategies in Solvency Games.* `arXiv:2609.19438` (2026), `doi:10.48550/arXiv.2609.19438`.
3. A. Kučera. *Playing Games with Counter Automata.* *RP 2012*, LNCS 7550, pp. 29–41, 2012 (`doi:10.1007/978-3-642-33512-9_4`).
4. T. Brázdil, A. Kučera, P. Novotný, and D. Wojtczak. *Minimizing Expected Termination Time in One-Counter Markov Decision Processes.* *ICALP 2012*, LNCS 7392, pp. 141–152, 2012 (`doi:10.1007/978-3-642-31585-5_16`; `arXiv:1205.1473`).
5. T. Brázdil, V. Brožek, K. Etessami, A. Kučera, and D. Wojtczak. *One-Counter Markov Decision Processes.* *SODA 2010*, pp. 863–874, 2010 (`doi:10.1137/1.9781611973075.70`).
6. T. Brázdil, V. Brožek, K. Etessami, and A. Kučera. *Approximating the termination value of one-counter MDPs and stochastic games.* *Inform. and Comput.* **222**:121–138, 2013 (`doi:10.1016/j.ic.2012.01.008`).
7. J. Piribauer and C. Baier. *Positivity-hardness results on Markov decision processes.* *TheoretiCS* **3**, Art. 9, 2024 (`doi:10.46298/theoretics.24.9`).
8. M. Ajdarów, J. C. A. Main, P. Novotný, and M. Randour. *Taming Infinity One Chunk at a Time: Concisely Represented Strategies in One-Counter MDPs.* *ICALP 2025*, *LIPIcs* **334**, pp. 138:1–138:19, 2025 (`doi:10.4230/LIPIcs.ICALP.2025.138`).
9. I. Niven. *Irrational Numbers.* Carus Mathematical Monographs **11**, MAA, 1956, Cor. 3.12, p. 41 (`doi:10.5948/9781614440116`).
