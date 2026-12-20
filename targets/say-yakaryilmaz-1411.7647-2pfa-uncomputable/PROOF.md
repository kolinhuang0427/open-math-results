# Bounded-Error `2pfa`s with Uncomputable Transitions Recognize Uncountably Many (and Undecidable) Languages

**Target:** A. C. Cem Say and Abuzer Yakaryılmaz, *"Magic coins are useful for small-space quantum machines"*, `arXiv:1411.7647v1` [cs.CC] (Nov 27, 2014; *Quantum Information and Computation* **17**(11–12):1027–1043, 2017), §Open questions (`2QCFAs_with_arbitrary_amplitudes_-_say_yakaryilmaz_-_TR.tex`, l. 816):

> *"Wang [Wan92] showed that the class of all languages recognized by 2pfa's using rational transition probabilities is strictly contained in the class of all deterministic context-sensitive languages. Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?"*

**Main Result (Theorem 1):** **Yes** — and adding sublogarithmic space, a counter, pebbles, or multiple heads does not change the answer (**yes** for all of them). Specifically, for every $\varepsilon \in (0, 1/2)$ and every subset $L \subseteq \mathbb{N}_{\ge 1}$, there exists a binary language $\mathcal{U}_L^{\mathrm{bin}} \subseteq \{0, 1\}^*$ recognized with two-sided error strictly less than $\varepsilon$ (and concrete constants giving error $< 1/16$) by a **1-head, constant-state two-way probabilistic finite automaton (`2pfa`)** with zero auxiliary space, halting with probability $1$ and finite expected running time on every input, whose transition probabilities lie in $\{0, r_L, 1 - r_L, 1\}$ for a single real number $r_L \in [1/4, 2^{-1/2}]$. Moreover:
1. The map $L \mapsto \mathcal{U}_L^{\mathrm{bin}}$ is injective, so this class contains $2^{\aleph_0}$ (uncountably many) binary languages.
2. Whenever $L$ is undecidable (e.g., the Halting Problem), $\mathcal{U}_L^{\mathrm{bin}}$ is undecidable (and $r_L$ is uncomputable).
3. Since a 1-head `2pfa` is a restricted special case of `2pfa`s augmented with $o(\log n)$ space, a counter, pebbles, or multiple heads, the answer to the second question is **no** (all of these models recognize uncountably many and hence undecidable languages with bounded error; note Dimitrijevs–Yakaryılmaz, `arXiv:1608.00417v1`, previously settled `o(log n)`-space PTMs and counter machines, while explicitly leaving `O(1)`-space binary `2pfa`s open on l. 548).

---

## 1. Model Conventions

A (1-head) two-way probabilistic finite automaton (`2pfa`) is a tuple $M = (Q, \Sigma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$, where $Q$ is a finite set of states, $\Sigma$ is a finite input alphabet (with end-markers $\vdash, \dashv \notin \Sigma$), $q_0 \in Q$ is the initial state, $q_{\mathrm{acc}}, q_{\mathrm{rej}} \in Q$ are distinct halting (accepting and rejecting) states, and for every non-halting state $q \in Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and symbol $\sigma \in \Sigma \cup \{\vdash, \dashv\}$, the transition function $\delta(q, \sigma, \cdot, \cdot)$ is a probability distribution over $Q \times \{-1, 0, +1\}$ that never moves left on $\vdash$ or right on $\dashv$. An input $w \in \Sigma^*$ is written on the read-only tape as $\vdash w \dashv$, with the head initially on $\vdash$ in state $q_0$.

$M$ *recognizes* a language $\mathcal{L} \subseteq \Sigma^*$ *with bounded error* $\varepsilon \in (0, 1/2)$ if on every $w \in \mathcal{L}$ it halts in $q_{\mathrm{acc}}$ with probability $> 1 - \varepsilon$, and on every $w \notin \mathcal{L}$ it halts in $q_{\mathrm{acc}}$ with probability $< \varepsilon$ (and halts with probability $1$ on every input).

*(Remarks on stricter variants:*
1. ***No stationary moves (`{-1, +1}` only):*** *Every stationary transition (`move = 0`) can be replaced by a 2-step bounce `(+1, -1)` (or `(-1, +1)` when reading $\dashv$), preserving exact halting probabilities and finite expected time.*
2. ***Only a single non-trivial coin `{r_L, 1 - r_L}`:*** *Every fair coin flip (`1/2`) used in the proof can be simulated exactly with `{r_L, 1 - r_L}` via von Neumann's extractor: flip the `r_L`-coin twice; output `H` on `(1, 0)`, `T` on `(0, 1)`, and repeat on `(0, 0)` or `(1, 1)`. Since $r_L \in [1/4, 2^{-1/2}]$, each attempt succeeds with probability $2 r_L (1 - r_L) \ge 2 \cdot \frac{1}{4} \cdot \frac{3}{4} = \frac{3}{8}$ (as $x \mapsto 2x(1-x)$ is concave on $[1/4, 2^{-1/2}]$, taking value $\frac{3}{8} = 0.375$ at $x = 1/4$ and $\sqrt{2} - 1 > 0.414 > \frac{3}{8}$ at $x = 2^{-1/2}$), giving exact probability $1/2$ and finite expected time $\le 8/3$ attempts.*
3. ***Binary alphabet:*** *Every symbol in the 4-letter alphabet $\Gamma = \{0, 1, \#, \$\}$ is encoded by the fixed-length 2-bit code $\phi(0) = 00, \phi(1) = 01, \phi(\#) = 10, \phi(\$) = 11$. A `2pfa` over $\{0, 1\}$ checks in Pass 0 that the input has even length and contains only valid 2-bit codewords, and simulates each 1-cell move over $\Gamma$ by a 2-cell move over $\{0, 1\}$, preserving exact probabilities.)*

---

## 2. Encoding $L \subseteq \mathbb{N}_{\ge 1}$ into a Single Coin $r_L$ and Language $\mathcal{U}_L$

Fix any subset $L \subseteq \mathbb{N}_{\ge 1}$. Define the digit sequence $(d_j)_{j \ge 1}$ by
$$d_j := \begin{cases} 2 & \text{if } j \in L, \\ 1 & \text{if } j \notin L, \end{cases}$$
and define the real numbers
$$\beta_L := \sum_{j=1}^{\infty} \frac{d_j}{4^j}, \qquad r_L := 2^{1 - 1/\beta_L}.$$

**Lemma 1 (Well-Separated Base-4 Encoding).**
1. $\beta_L \in [1/3, 2/3]$ and $r_L \in [1/4, 2^{-1/2}] \subset (0, 1)$.
2. For every integer $n \ge 1$ and every integer $k \in \mathbb{Z}$,
   $$\left|\beta_L - \frac{k}{4^n}\right| \ge \frac{1}{3 \cdot 4^n}.$$
   In particular, $4^n \beta_L \notin \mathbb{Z}$, and $\lfloor 4^n \beta_L \rfloor = \sum_{j=1}^n d_j 4^{n-j}$ satisfies $1 \le \lfloor 4^n \beta_L \rfloor \le 4^n - 1$ and $\lfloor 4^n \beta_L \rfloor \equiv d_n \pmod 4$.
3. Define the language over $\Gamma = \{0, 1, \#, \$\}$:
   $$\mathcal{U}_L := \bigl\{\, 0^{4^0} \# 0^{4^1} \# \cdots \# 0^{4^n} \$ 0^k 1^{4^n - k} \;\big|\; n \ge 1,\; 0 \le k \le 4^n,\; k/4^n < \beta_L \,\bigr\},$$
   and its binary encoding $\mathcal{U}_L^{\mathrm{bin}} := \phi(\mathcal{U}_L) \subseteq \{0, 1\}^*$. Then $L \mapsto \mathcal{U}_L^{\mathrm{bin}}$ is injective, and if $L$ is undecidable then $\mathcal{U}_L^{\mathrm{bin}}$ is undecidable (and $r_L$ is uncomputable).

*Proof.* (1) Since $\sum_{j=1}^{\infty} 4^{-j} = 1/3$ and $1 \le d_j \le 2$, we have $\beta_L \in [1/3, 2/3]$, hence $1/\beta_L \in [3/2, 3]$, $1 - 1/\beta_L \in [-2, -1/2]$, and $r_L = 2^{1 - 1/\beta_L} \in [1/4, 2^{-1/2}]$.

(2) Write $4^n \beta_L = m_n + \theta_n$, where $m_n := \sum_{j=1}^n d_j 4^{n-j} \in \mathbb{Z}$ and $\theta_n := \sum_{j=n+1}^\infty d_j 4^{n-j} = \sum_{t=1}^\infty d_{n+t} 4^{-t}$. Since every $d_{n+t} \in \{1, 2\}$, we have $1/3 \le \theta_n \le 2/3$. Thus for any $k \in \mathbb{Z}$, $|4^n \beta_L - k| = |(m_n - k) + \theta_n| \ge 1/3$ (if $k \le m_n$, it is $\ge \theta_n \ge 1/3$; if $k \ge m_n + 1$, it is $\ge 1 - \theta_n \ge 1/3$). Dividing by $4^n$ gives $|\beta_L - k/4^n| \ge 1/(3 \cdot 4^n)$. Since $0 < \theta_n < 1$, we have $\lfloor 4^n \beta_L \rfloor = m_n$. Since $n \ge 1$ and $d_j \in \{1, 2\}$, we have $m_n \ge \sum_{j=1}^n 4^{n-j} = (4^n - 1)/3 \ge 1$ and $m_n \le 2(4^n - 1)/3 < 4^n$. Finally, $m_n = 4 \sum_{j=1}^{n-1} d_j 4^{n-1-j} + d_n \equiv d_n \pmod 4$.

(3) Fix any $n \ge 1$ and let $w(n, k) := 0^{4^0} \# 0^{4^1} \# \cdots \# 0^{4^n} \$ 0^k 1^{4^n - k}$ for $0 \le k \le 4^n$. By (2),
$$w(n, k) \in \mathcal{U}_L \iff k < 4^n \beta_L \iff k \le \lfloor 4^n \beta_L \rfloor = m_n.$$
Therefore $\lfloor 4^n \beta_L \rfloor = \max\{k \in \{0, \dots, 4^n\} : \phi(w(n, k)) \in \mathcal{U}_L^{\mathrm{bin}}\}$, and hence $n \in L \iff (\lfloor 4^n \beta_L \rfloor \bmod 4) = 2$. This recovers $L$ uniquely from $\mathcal{U}_L^{\mathrm{bin}}$ (proving injectivity) and gives a Turing reduction from $L$ to $\mathcal{U}_L^{\mathrm{bin}}$ (proving $\mathcal{U}_L^{\mathrm{bin}}$ is undecidable whenever $L$ is undecidable). Likewise, if $r_L$ were computable, then $\beta_L = 1/(1 - \log_2 r_L)$ would be computable to error $< 1/(6 \cdot 4^n)$ for any $n$, which by (2) determines $m_n = \lfloor 4^n \beta_L \rfloor$ and hence $L$, contradiction. $\square$

---

## 3. Exact Construction of the `1`-Head `2pfa` $M_L$

Given any target error bound $\varepsilon \in (0, 1/2)$, choose positive integers $b, C, B \ge 1$ such that
$$2^{-b} \le \frac{\varepsilon}{2}, \qquad C := 2b + 2, \qquad 4^{-B} \le \frac{\varepsilon}{2}.$$
(For the concrete bound $\varepsilon = 1/16$, take $b = 4, C = 10, B = 10$, giving total error strictly below $1/16$ using the direct product bound of Theorem 1.)

We describe $M_L$ over $\Gamma = \{0, 1, \#, \$\}$ (extended to $\{0, 1\}$ via $\phi$ as in Section 1). $M_L$ uses only fair coins (`1/2`, simulable from `{r_L, 1 - r_L}` by von Neumann's trick) and the coin `{r_L, 1 - r_L}`.

### 3.1 Pass 0: Deterministic Format Check

In one left-to-right pass (and return to $\vdash$), $M_L$ deterministically verifies that the input $w$ belongs to the regular language
$$R := 0 \, (\# \, 0^+)^+ \, \$ \, (0^* 1^* \setminus \{\varepsilon\}),$$
i.e., $w = 0^{t_0} \# 0^{t_1} \# \cdots \# 0^{t_n} \$ u$ with $n \ge 1$, $t_0 = 1$, $t_i \ge 1$ for all $1 \le i \le n$, and $u = 0^k 1^{t_{n+1} - k}$ with $t_{n+1} := |u| \ge 1$ and $0 \le k \le t_{n+1}$. If $w \notin R$, $M_L$ halts immediately in $q_{\mathrm{rej}}$.

### 3.2 Elementary Freivalds Race Subroutine

For any separator $\sigma \in \{\#, \$\}$ dividing a left block $X$ (length $x \ge 1$) from a right block $Y$ (length $y \ge 1$), and any positive integer multipliers $(\alpha, \gamma)$, define $\mathrm{Race}(\alpha, \gamma)$ starting with the head on $\sigma$ as follows:

Repeat the following attempt until an outcome (`WIN_A` or `WIN_B`) is produced:
1. Flip a fair coin (`1/2`).
2. **If Heads (`LEFT`):** walk left across $X$ (stopping at the preceding separator or $\vdash$); on each symbol of $X$, flip $\alpha$ independent fair coins. If **all** $\alpha x$ coins land Heads, walk right back to $\sigma$ and return **`WIN_A`**; otherwise walk right back to $\sigma$ and start a new attempt.
3. **If Tails (`RIGHT`):** walk right across $Y$ (stopping at the following separator or $\dashv$); on each symbol of $Y$, flip $\gamma$ independent fair coins. If **all** $\gamma y$ coins land Heads, walk left back to $\sigma$ and return **`WIN_B`**; otherwise walk left back to $\sigma$ and start a new attempt.

*(Note: because every block is bounded by distinct delimiters $\vdash, \#, \$, \dashv$, walking back to $\sigma$ is completely deterministic with $O(1)$ states: from the left end of $X$, scan right to the first delimiter in $\{\#, \$\}$; from the right end of $Y$, scan left to the first delimiter in $\{\#, \$\}$. Notice also the exact number of states needed to flip $\alpha$ coins per cell is only $\alpha + O(1)$, independent of $w$.)*

**Lemma 2 (Exact Race Probability).** *Starting on $\sigma$, $\mathrm{Race}(\alpha, \gamma)$ terminates with probability $1$ and finite expected time, returning to $\sigma$ with*
$$\Pr[\mathrm{WIN\_A}] = q := \frac{1}{1 + 2^{\alpha x - \gamma y}}, \qquad \Pr[\mathrm{WIN\_B}] = 1 - q.$$
*Consequently, the probability $q(1 - q)$ that two independent calls return `WIN_A` followed by `WIN_B` satisfies:*
1. *If $\alpha x = \gamma y$, then $q = 1/2$ and $q(1 - q) = 1/4$.*
2. *If $\alpha x \neq \gamma y$ and $C \mid \alpha, \gamma$ (so $|\alpha x - \gamma y| \ge C$), then*
   $$q(1 - q) \le \frac{2^C}{(2^C + 1)^2} < \frac{1}{2^C} = \frac{4}{2^C} \cdot \frac{1}{4}.$$

*Proof.* In each attempt, `WIN_A` occurs with probability $p_A := \frac{1}{2} 2^{-\alpha x} > 0$, `WIN_B` with probability $p_B := \frac{1}{2} 2^{-\gamma y} > 0$, and retry with probability $1 - p_A - p_B < 1$. Thus the subroutine terminates with probability $1$ in expected $1/(p_A + p_B) < \infty$ attempts, and
$$\Pr[\mathrm{WIN\_A}] = \frac{p_A}{p_A + p_B} = \frac{2^{-\alpha x}}{2^{-\alpha x} + 2^{-\gamma y}} = \frac{1}{1 + 2^{\alpha x - \gamma y}}.$$
Setting $r := 2^{|\alpha x - \gamma y|} \ge 1$, we have $q(1 - q) = \frac{r}{(1 + r)^2}$. If $\alpha x = \gamma y$, then $r = 1$ and $q(1-q) = 1/4$. If $|\alpha x - \gamma y| \ge C$, then $r \ge 2^C$; since $r \mapsto \frac{r}{(1+r)^2}$ has derivative $\frac{1 - r}{(1+r)^3} \le 0$ on $[1, \infty)$, it is non-increasing, so $q(1 - q) \le \frac{2^C}{(2^C + 1)^2} < \frac{2^C}{2^{2C}} = 2^{-C}$. $\square$

### 3.3 Phase 1: Power-of-4 Structure Check (Exact Amplification via $q(1 - q)$)

Let $w = 0^{t_0} \# 0^{t_1} \# \cdots \# 0^{t_n} \$ u \in R$ ($n \ge 1$, $t_0 = 1$, $t_{n+1} = |u| \ge 1$). Write $\mathcal{W}_{\mathrm{good}}$ for the property that $t_i = 4 t_{i-1}$ for all $1 \le i \le n$ (i.e., $t_i = 4^i$) **and** $t_{n+1} = t_n$ (i.e., $|u| = 4^n$).

Phase 1 repeats the following independent global round, each starting with the head on $\vdash$:
1. Flip a fair coin (`1/2`) to choose **`TEST`** or **`REF`**.
2. **If `TEST`:**
   - Move right deterministically across $0^{t_0}$ to the first `#` (separator $1$).
   - For each separator $i = 1, \dots, n$ (symbol `#`), run two independent calls to $\mathrm{Race}(4C, C)$ between $0^{t_{i-1}}$ and $0^{t_i}$. If the first does not return `WIN_A`, or the second does not return `WIN_B`, walk left all the way to $\vdash$ and restart Phase 1. Otherwise move right across $0^{t_i}$ to the next delimiter (`#` or `$`).
   - At the unique `$` (separator $n + 1$), run two independent calls to $\mathrm{Race}(C, C)$ between $0^{t_n}$ and $u$ (treating both `0` and `1` in $u$ as counted symbols). If the first does not return `WIN_A`, or the second does not return `WIN_B`, walk left all the way to $\vdash$ and restart Phase 1. Otherwise move right across $u$ to $\dashv$ and **enter Phase 2**.
3. **If `REF`:**
   - Sweep left-to-right from $\vdash$ to $\dashv$. At every separator in $\{\#, \$\}$ (there are exactly $n + 1$ of them), flip $2$ independent fair coins; if either lands Tails, walk left to $\vdash$ and restart Phase 1.
   - Upon reaching $\dashv$ with all $2(n + 1)$ coins Heads, flip $b$ independent fair coins; if all $b$ land Heads, **halt in $q_{\mathrm{rej}}$**; otherwise walk left to $\vdash$ and restart Phase 1.

**Lemma 3 (Phase 1 Exact Analysis).** *On every $w \in R$, Phase 1 terminates with probability $1$ and finite expected time. Writing $P_{\mathrm{enter}}$ for the probability that Phase 1 enters Phase 2:*
1. *If $w$ satisfies $\mathcal{W}_{\mathrm{good}}$, then $P_{\mathrm{enter}} = \frac{1}{1 + 2^{-b}} \ge 1 - \frac{\varepsilon}{2}$.*
2. *If $w$ violates $\mathcal{W}_{\mathrm{good}}$, then $P_{\mathrm{enter}} \le \frac{1}{1 + 2^{C - b - 2}} < 2^{-b} \le \frac{\varepsilon}{2}$.*

*Proof.* Let $q_i := \frac{1}{1 + 2^{C(4 t_{i-1} - t_i)}}$ for $1 \le i \le n$, and $q_{n+1} := \frac{1}{1 + 2^{C(t_n - t_{n+1})}}$. Because each failed sub-test walks back to $\vdash$ and starts a fresh round, the global rounds are i.i.d. with exact probabilities
$$p_{\mathrm{enter}} = \frac{1}{2} \prod_{i=1}^{n+1} q_i (1 - q_i), \qquad p_{\mathrm{rej}} = \frac{1}{2} \cdot 2^{-b} \cdot 4^{-(n+1)}.$$
Since $p_{\mathrm{rej}} > 0$ and every `Race` call terminates with probability $1$ in finite expected time (Lemma 2), Phase 1 terminates with probability $1$ in finite expected time, with $P_{\mathrm{enter}} = \frac{p_{\mathrm{enter}}}{p_{\mathrm{enter}} + p_{\mathrm{rej}}}$.

- If $w$ satisfies $\mathcal{W}_{\mathrm{good}}$, Lemma 2(1) gives $q_i(1 - q_i) = 1/4$ for all $1 \le i \le n + 1$, so $p_{\mathrm{enter}} = \frac{1}{2} \cdot 4^{-(n+1)}$. The factor $\frac{1}{2} \cdot 4^{-(n+1)}$ cancels completely:
  $$P_{\mathrm{enter}} = \frac{1}{1 + 2^{-b}} \ge 1 - 2^{-b} \ge 1 - \frac{\varepsilon}{2}.$$
- If $w$ violates $\mathcal{W}_{\mathrm{good}}$, then some index $i^* \in \{1, \dots, n + 1\}$ fails its equality check. By Lemma 2(2), $q_{i^*}(1 - q_{i^*}) < 2^{-C} = \frac{4}{2^C} \cdot \frac{1}{4}$, while for every $i \neq i^*$ we unconditionally have $q_i(1 - q_i) \le 1/4$. Therefore
  $$p_{\mathrm{enter}} < \frac{1}{2} \cdot \frac{4}{2^C} \cdot 4^{-(n+1)} = 2^{1 - C} \cdot 4^{-(n+1)},$$
  and since $C = 2b + 2$,
  $$\frac{p_{\mathrm{rej}}}{p_{\mathrm{enter}}} > \frac{2^{-1 - b}}{2^{1 - C}} = 2^{C - b - 2} = 2^b \ge \frac{2}{\varepsilon} \implies P_{\mathrm{enter}} = \frac{1}{1 + p_{\mathrm{rej}}/p_{\mathrm{enter}}} < \frac{1}{1 + 2^b} < 2^{-b} \le \frac{\varepsilon}{2}. \quad \square$$

### 3.4 Phase 2: Comparing $k / 4^n$ Against $\beta_L$ via a Single `r_L`-Coin

Assume Phase 1 entered Phase 2 on $w = 0^{t_0} \# \cdots \# 0^{t_n} \$ 0^k 1^{M - k} \in R$, where $M := t_{n+1} \ge 1$ and $0 \le k \le M$. (Note that when $w$ satisfies $\mathcal{W}_{\mathrm{good}}$, we have $M = 4^n$.) First move left deterministically from $\dashv$ to the unique `$`.

Define the single **comparison trial** starting on `$`: repeat until an outcome (`YES` or `NO`) is emitted:
1. Flip a fair coin (`1/2`).
2. **If Heads (`E_0`):** scan right across all `0`s of $u$ (stopping at the first `1` or $\dashv$). On each `0`, flip $4$ independent `{r_L, 1 - r_L}`-coins; if **all** $4k$ coins return `1`, walk left to `$` and emit **`YES`**; otherwise walk left to `$` and start a new attempt. *(If $k = 0$, zero `0`s are scanned and `YES` is emitted immediately with probability $1$.)*
3. **If Tails (`E_1`):** scan right across all `0`s of $u$ (ignoring them), then across all `1`s of $u$ until $\dashv$. On each `1`, flip $4$ independent fair coins; if **all** $4(M - k)$ coins return Heads, walk left to `$` and emit **`NO`**; otherwise walk left to `$` and start a new attempt. *(If $k = M$, zero `1`s are scanned and `NO` is emitted immediately with probability $1$.)*

Now run **amplified batches** of $B$ independent comparison trials (counting `0..B-1` and tracking whether all outcomes so far are `YES` or all are `NO` in $2B + O(1)$ finite states):
- If all $B$ trials emit `YES`, **halt in $q_{\mathrm{acc}}$**.
- If all $B$ trials emit `NO`, **halt in $q_{\mathrm{rej}}$**.
- Otherwise, reset the batch counter and start a new batch of $B$ trials.

**Lemma 4 (Phase 2 Exact Analysis).** *On every $w \in R$, Phase 2 terminates with probability $1$ and finite expected time. When $w$ satisfies $\mathcal{W}_{\mathrm{good}}$ (so $M = 4^n$):*
1. *If $k / 4^n < \beta_L$ (i.e., $w \in \mathcal{U}_L$), then $\Pr[\text{Phase 2 accepts}] \ge \frac{1}{1 + 4^{-B}} \ge 1 - \frac{\varepsilon}{2}$.*
2. *If $k / 4^n > \beta_L$ (i.e., $w \notin \mathcal{U}_L$), then $\Pr[\text{Phase 2 accepts}] \le \frac{1}{1 + 4^B} < \frac{\varepsilon}{2}$.*

*Proof.* In each attempt of a comparison trial, `YES` occurs with probability $p_0 := \frac{1}{2} r_L^{4k} > 0$ and `NO` with probability $p_1 := \frac{1}{2} 2^{-4(M-k)} > 0$ (since $r_L \in [1/4, 2^{-1/2}] \subset (0, 1)$, and $r_L^0 = 2^0 = 1$). Hence each trial terminates with probability $1$ in finite expected time, emitting `YES` with probability
$$p := \frac{p_0}{p_0 + p_1} = \frac{p_0 / p_1}{1 + p_0 / p_1}.$$
Each batch of $B$ trials ends in halting with probability $p^B + (1 - p)^B \ge 2 \cdot 2^{-B} = 2^{1 - B} > 0$, so Phase 2 terminates with probability $1$ in finite expected time with exact acceptance probability
$$\Pr[\text{Phase 2 accepts}] = \frac{p^B}{p^B + (1 - p)^B} = \frac{1}{1 + ((1 - p)/p)^B} = \frac{1}{1 + (p_1 / p_0)^B}.$$

Now assume $M = 4^n$. Substituting $r_L = 2^{1 - 1/\beta_L}$ gives
$$\frac{p_0}{p_1} = \frac{2^{4k(1 - 1/\beta_L)}}{2^{4k - 4M}} = 2^{4M - 4k/\beta_L} = 2^{\frac{4M}{\beta_L}(\beta_L - k/M)}.$$
By Lemma 1(1)–(2), we have $\beta_L \in [1/3, 2/3]$ and $|\beta_L - k/M| \ge \frac{1}{3M}$.
- If $k / M < \beta_L$: $\frac{4M}{\beta_L}(\beta_L - k/M) \ge \frac{4M}{2/3} \cdot \frac{1}{3M} = 2$, so $p_0 / p_1 \ge 4$, hence $p_1 / p_0 \le 1/4$, and
  $$\Pr[\text{Phase 2 accepts}] = \frac{1}{1 + (p_1 / p_0)^B} \ge \frac{1}{1 + 4^{-B}} \ge 1 - 4^{-B} \ge 1 - \frac{\varepsilon}{2}.$$
- If $k / M > \beta_L$: $\frac{4M}{\beta_L}(k/M - \beta_L) \ge \frac{4M}{2/3} \cdot \frac{1}{3M} = 2$, so $p_1 / p_0 \ge 4$, and
  $$\Pr[\text{Phase 2 accepts}] = \frac{1}{1 + (p_1 / p_0)^B} \le \frac{1}{1 + 4^B} < 4^{-B} \le \frac{\varepsilon}{2}. \quad \square$$

---

## 4. Putting Everything Together

**Theorem 1.** *For every $\varepsilon \in (0, 1/2)$ and every subset $L \subseteq \mathbb{N}_{\ge 1}$, the 1-head `2pfa` $M_L$ (with parameters $b, C, B$ as in Section 3, simulated over $\{0, 1\}$ via $\phi$) halts with probability $1$ and finite expected time on every input $x \in \{0, 1\}^*$, uses only transition probabilities in $\{0, r_L, 1 - r_L, 1\}$ (using von Neumann's extractor for fair coins), and recognizes $\mathcal{U}_L^{\mathrm{bin}}$ with two-sided error strictly less than $\varepsilon$. Consequently:*
1. *1-head `2pfa`s with uncomputable transition probabilities recognize uncountably many ($2^{\aleph_0}$) binary languages with bounded error, and in particular recognize undecidable languages (taking any undecidable $L \subseteq \mathbb{N}_{\ge 1}$).*
2. *The same holds for `2pfa`s augmented with sublogarithmic space, a counter, pebbles, or multiple heads, so none of these resources changes the affirmative answer to Say and Yakaryılmaz's open question.*

*Proof.* Let $x \in \{0, 1\}^*$. Halting with probability $1$ and finite expected time holds by Pass 0 (deterministic linear time), Lemma 3 (Phase 1), Lemma 4 (Phase 2), and the finite expected overhead ($8/3$ attempts per fair coin) of von Neumann's extractor. Check $\Pr[M_L \text{ accepts } x]$ across all four exhaustive cases (writing $x = \phi(w)$ when Pass 0 succeeds):
1. **$x \notin \phi(R)$** ($x \notin \mathcal{U}_L^{\mathrm{bin}}$): Pass 0 rejects deterministically, so $\Pr[\text{accept}] = 0 < \varepsilon$.
2. **$w \in R$ violates $\mathcal{W}_{\mathrm{good}}$** ($w \notin \mathcal{U}_L$): by Lemma 3(2), $\Pr[\text{accept}] \le P_{\mathrm{enter}} < \varepsilon / 2 < \varepsilon$.
3. **$w \in R$ satisfies $\mathcal{W}_{\mathrm{good}}$ and $k / 4^n > \beta_L$** ($w \notin \mathcal{U}_L$): by Lemma 4(2), $\Pr[\text{accept}] = P_{\mathrm{enter}} \cdot \Pr[\text{Phase 2 accepts}] \le 1 \cdot \frac{\varepsilon}{2} < \varepsilon$.
4. **$w \in R$ satisfies $\mathcal{W}_{\mathrm{good}}$ and $k / 4^n < \beta_L$** ($w \in \mathcal{U}_L$): by Lemmas 3(1) and 4(1),
   $$\Pr[\text{accept}] = P_{\mathrm{enter}} \cdot \Pr[\text{Phase 2 accepts}] \ge \left(1 - \frac{\varepsilon}{2}\right)^2 = 1 - \varepsilon + \frac{\varepsilon^2}{4} > 1 - \varepsilon.$$

For the concrete choice $(b, C, B) = (4, 10, 10)$: valid members are accepted with probability $\ge \frac{16}{17} \cdot \frac{4^{10}}{4^{10} + 1} > 0.9411 > 15/16$, invalid-length strings with probability $< \frac{1}{17} < 1/16$, and wrong-$k$ strings with probability $\le \frac{1}{4^{10} + 1} < 10^{-6} < 1/16$.

Statements (1) and (2) follow immediately from Lemma 1(3) (and the fact that there are $2^{\aleph_0}$ subsets of $\mathbb{N}_{\ge 1}$ while every 1-head `2pfa` is trivially a special case of `o(log n)`-space PTMs, `2pfa`s with a counter, pebbles, or multiple heads). $\square$

---

## 5. Honest Scope Notes and What Is Not Established

1. **Alphabet:** Theorem 1 constructs binary languages $\mathcal{U}_L^{\mathrm{bin}} \subseteq \{0, 1\}^*$ (matching Wang [Wan92] and the unrestricted `2pfa` question in `arXiv:1411.7647v1` l. 816). It does **not** resolve the unary-alphabet variant (whether 1-head unary `2pfa`s with uncomputable transitions can recognize non-regular or undecidable languages; note `arXiv:1608.00417v1` l. 542 lists unary $o(\log \log n)$-space sweeping PTMs as open).
2. **Expected running time:** On inputs of length $N = \Theta(4^n)$, our `2pfa` has finite expected running time that is singly exponential in $N$ (doubly exponential in $n$) (in Phase 1, `p_rej` $= \Theta(4^{-n})$ and each `Race` takes expected time $2^{\Theta(N)}$). This matches the unrestricted-time `2pfa` model of Wang [Wan92] and `arXiv:1411.7647v1` l. 816 (recall polynomial-expected-time `2pfa`s recognize only regular languages [Dwork–Stockmeyer 1990]).
3. **Verification:** Exact rational/integer arithmetic verification of Lemmas 1–4, Pass 0, `von Neumann` simulation, binary encoding $\phi$, and an explicit small-parameter end-to-end `2pfa` Markov-chain check are provided in `verify.py`. This proof is not formalized in Lean 4, and internal audit / finite verification are not external peer review.
4. **Prior results on the second sentence:** For completeness, Dimitrijevs–Yakaryılmaz (`arXiv:1608.00417v1`, *NCMA 2016*) already established uncountably many bounded-error languages for $o(\log n)$-space PTMs (unary sweeping $O(\log \log n)$ space, binary arbitrary small $\omega(1)$ space) and counter machines (`2pfa` with 1 counter), while explicitly leaving `O(1)`-space binary `2pfa`s open on l. 548. Theorem 1 closes the core 1-head `2pfa` question directly (and thereby subsumes the counter, pebble, and multi-head sub-questions).
5. **Note on concrete vs. arbitrary $\varepsilon$:** In Section 3, `r_L` does not even depend on $\varepsilon$ — the same language $\mathcal{U}_L^{\mathrm{bin}}$ is recognized with error $< \varepsilon$ for every $\varepsilon \in (0, 1/2)$ by increasing only the finite-state constants $(b, C, B)$.
