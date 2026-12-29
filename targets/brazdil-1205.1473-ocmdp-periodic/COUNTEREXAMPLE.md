# Counterexample to Optimal Eventually Periodic Strategies in OC-MDPs (`arXiv:1205.1473`)

**Label:** Written proof (explicit counterexample), internally verified by exact integer-rational computation ([`verify.py`](verify.py); not externally peer-reviewed).

---

## 1. Exact Model Definition (`arXiv:1205.1473`, `defs.tex`)

An OC-MDP is a tuple $\mathcal{A} = (Q, (Q_0, Q_1), \delta, P)$ where:
- $Q = Q_0 \sqcup Q_1$ is finite and nonempty ($Q_0$ stochastic, $Q_1$ non-deterministic);
- $\delta \subseteq Q \times \{+1, 0, -1\} \times Q$ satisfies $\delta(q) := \{(q, i, r) \in \delta\} \neq \emptyset$ for all $q \in Q$, and for each ordered pair $(q, r) \in Q \times Q$ there is at most one $i$ with $(q, i, r) \in \delta$;
- For every $q \in Q_0$, $P_q$ is a positive rational probability distribution over $\delta(q)$ summing to $1$.

A run starting at $q(n)$ ($n \ge 1$) terminates at the least step $j \ge 0$ such that the counter hits $0$ (i.e. $\omega(j) = r(0)$ for some $r \in Q$), with termination time $T(\omega) = j$ (or $\infty$ if never). The value is $\mathrm{val}(q(n)) := \inf_\sigma \mathbb{E}^\sigma[q(n)]$. A strategy $\sigma$ is *optimal* if $\mathbb{E}^\sigma[q(n)] = \mathrm{val}(q(n))$ (either globally for all $q(n)$ with $n \ge 1$, or from the fixed initial configuration $q_{\mathrm{init}}(1)$).

A strategy $\sigma$ is *eventually periodic* in the sense of `intro.tex` if there exist integers $N \ge 1$ and $T \ge 1$ such that for all $q \in Q_1$ and all $n_1, n_2 \ge N$ with $n_1 \equiv n_2 \pmod T$, $\sigma(q(n_1)) = \sigma(q(n_2))$ (and for history-dependent strategies, the chosen action distribution on $q(n)$ depends only on $n \bmod T$ for $n \ge N$).

---

## 2. The Explicit 10-State OC-MDP $\mathcal{A}$

Let:
- $Q_0 := \{q_{\mathrm{init}},\, q_1,\, q_1',\, q_2,\, q_3,\, q_3',\, q_L,\, q_{b1},\, q_{b2}\}$ ($9$ stochastic states);
- $Q_1 := \{q_0\}$ ($1$ non-deterministic state);
- Transitions $\delta$ and probabilities $P$:

| Source | Type | Outgoing rules $(q, i, r)$ with probability |
|---|---|---|
| $q_{\mathrm{init}}$ | $Q_0$ | $(+1, q_{\mathrm{init}})$ with $\frac{1}{2}$, $\;(0, q_0)$ with $\frac{1}{2}$ |
| $q_0$ | $Q_1$ | action $H$: $(0, q_1)$; $\;$ action $L$: $(0, q_L)$ |
| $q_1$ | $Q_0$ | $(-1, q_2)$ with $1$ |
| $q_1'$ | $Q_0$ | $(-1, q_2)$ with $1$ |
| $q_2$ | $Q_0$ | $(0, q_3)$ with $\frac{1}{2}$, $\;(-1, q_3')$ with $\frac{1}{2}$ |
| $q_3$ | $Q_0$ | $(0, q_1)$ with $\frac{1}{2}$, $\;(-1, q_1')$ with $\frac{1}{2}$ |
| $q_3'$ | $Q_0$ | $(0, q_1)$ with $\frac{1}{2}$, $\;(-1, q_1')$ with $\frac{1}{2}$ |
| $q_L$ | $Q_0$ | $(0, q_{b1})$ with $\frac{1}{8}$, $\;(-1, q_{b2})$ with $\frac{7}{8}$ |
| $q_{b1}$ | $Q_0$ | $(-1, q_{b2})$ with $\frac{2}{3}$, $\;(0, q_{b1})$ with $\frac{1}{3}$ |
| $q_{b2}$ | $Q_0$ | $(-1, q_{b1})$ with $\frac{2}{3}$, $\;(0, q_{b2})$ with $\frac{1}{3}$ |

Check validity against `defs.tex`:
- All counter updates lie in $\{+1, 0, -1\}$.
- Every state has at least one outgoing transition.
- In every row, all target states $r$ are pairwise distinct, so each ordered pair $(q, r)$ has at most one transition rule.
- For every $q \in Q_0$, all probabilities are strictly positive rationals summing to $1$:
  $\frac{1}{2}+\frac{1}{2}=1$, $1=1$, $1=1$, $\frac{1}{2}+\frac{1}{2}=1$, $\frac{1}{2}+\frac{1}{2}=1$, $\frac{1}{2}+\frac{1}{2}=1$, $\frac{1}{8}+\frac{7}{8}=1$, $\frac{2}{3}+\frac{1}{3}=1$, $\frac{2}{3}+\frac{1}{3}=1$.

---

## 3. Exact Closed-Form Value Functions

Notice that none of the $8$ states in $S_{\mathrm{sub}} := \{q_1, q_1', q_2, q_3, q_3', q_L, q_{b1}, q_{b2}\}$ is non-deterministic, none has a $+1$ transition, and none can reach $q_0$ or $q_{\mathrm{init}}$. Thus for every $q \in S_{\mathrm{sub}}$ and every $n \ge 0$, the expected termination time $f(q, n) := \mathrm{val}(q(n)) = \mathbb{E}[q(n)]$ is independent of the strategy $\sigma$, with $f(q, 0) = 0$.

### 3.1. Almost-Sure Finite Termination & Uniqueness on $S_{\mathrm{sub}}$

- On $\{q_{b1}, q_{b2}\}$, every step decrements the counter by $1$ independently with probability $\frac{2}{3}$ (and leaves it unchanged with probability $\frac{1}{3}$). Thus the termination time from $q_{b1}(n)$ or $q_{b2}(n)$ ($n \ge 1$) is a negative binomial random variable with mean
  $$f(q_{b1}, n) = f(q_{b2}, n) = \frac{3}{2} n \qquad \text{for all } n \ge 0.$$
  (Check Bellman equations for $n \ge 1$: $1 + \frac{2}{3} \cdot \frac{3}{2}(n-1) + \frac{1}{3} \cdot \frac{3}{2} n = 1 + n - 1 + \frac{n}{2} = \frac{3}{2} n$.)
- On $q_L$, for every $n \ge 1$ (including $n = 1$, where $f(q_{b2}, 0) = 0$):
  $$f(q_L, n) = 1 + \frac{1}{8} f(q_{b1}, n) + \frac{7}{8} f(q_{b2}, n-1) = 1 + \frac{1}{8}\cdot\frac{3}{2} n + \frac{7}{8}\cdot\frac{3}{2}(n-1) = \frac{3}{2} n - \frac{5}{16}.$$
- On $\{q_1, q_1', q_2, q_3, q_3'\}$, write $h_j(n) := f(q_j, n)$ ($j = 1, 2, 3$). Since $q_1, q_1'$ have identical outgoing distributions and $q_3, q_3'$ have identical outgoing distributions, $f(q_1', n) = h_1(n)$ and $f(q_3', n) = h_3(n)$ for all $n \ge 0$. Every 3-step block starting from $q_1(n)$ takes the counter down by $1$ (via $q_1 \xrightarrow{-1} q_2$) plus two independent $\mathrm{Bernoulli}(\frac{1}{2})$ decrements, so the termination time is bounded deterministically by $3n$ (hence finite expectation for every $n \ge 1$), and $h_1, h_2, h_3$ satisfy the exact triangular recurrence:
  - $h_1(0) = h_2(0) = h_3(0) = 0$;
  - for every $n \ge 1$:
    $$h_1(n) = 1 + h_2(n-1), \qquad h_3(n) = 1 + \frac{1}{2} h_1(n) + \frac{1}{2} h_1(n-1), \qquad h_2(n) = 1 + \frac{1}{2} h_3(n) + \frac{1}{2} h_3(n-1).$$
  (Note the strictly acyclic dependency order at each level $n$: $h_1(n)$ uses only $h_2(n-1)$; $h_3(n)$ uses $h_1(n), h_1(n-1)$; $h_2(n)$ uses $h_3(n), h_3(n-1)$. In particular, the exact values are unique rationals for every $n \ge 0$.)

  Eliminate $h_2$ and $h_3$ for $n \ge 2$:
  - Substitute $h_3(n)$ and $h_3(n-1)$ into $h_2(n)$ (for $n \ge 2$):
    $$h_2(n) = 1 + \frac{1}{2}\Bigl(1 + \frac{1}{2} h_1(n) + \frac{1}{2} h_1(n-1)\Bigr) + \frac{1}{2}\Bigl(1 + \frac{1}{2} h_1(n-1) + \frac{1}{2} h_1(n-2)\Bigr) = 2 + \frac{1}{4} h_1(n) + \frac{1}{2} h_1(n-1) + \frac{1}{4} h_1(n-2).$$
  - Since $h_1(n) = 1 + h_2(n-1)$ for all $n \ge 1$, for every $n \ge 3$ we substitute $h_2(n-1)$:
    $$h_1(n) = 3 + \frac{1}{4} h_1(n-1) + \frac{1}{2} h_1(n-2) + \frac{1}{4} h_1(n-3),$$
    i.e., $4 h_1(n) - h_1(n-1) - 2 h_1(n-2) - h_1(n-3) = 12$ for all $n \ge 3$.

  Check initial values directly from the triangular recurrence:
  - $n = 0$: $h_1(0) = h_2(0) = h_3(0) = 0$.
  - $n = 1$: $h_1(1) = 1$, $h_3(1) = 1 + \frac{1}{2}(1) + 0 = \frac{3}{2}$, $h_2(1) = 1 + \frac{1}{2}(\frac{3}{2}) + 0 = \frac{7}{4}$.
  - $n = 2$: $h_1(2) = 1 + \frac{7}{4} = \frac{11}{4}$.

### 3.2. Exact Factorization into Linear Drift Plus Complex-Root Oscillation

Define the difference sequence
$$r_n := h_1(n) - \frac{3}{2} n + \frac{5}{16} \qquad (n \ge 0).$$
Then:
- $r_0 = 0 - 0 + \frac{5}{16} = \frac{5}{16}$,
- $r_1 = 1 - \frac{3}{2} + \frac{5}{16} = -\frac{3}{16}$,
- $r_2 = \frac{11}{4} - 3 + \frac{5}{16} = \frac{1}{16}$.

**Claim.** $4 r_n + 3 r_{n-1} + r_{n-2} = 0$ for all $n \ge 2$.

*Proof.* Set $s_n := 4 r_n + 3 r_{n-1} + r_{n-2}$ for $n \ge 2$.
- Base ($n = 2$): $s_2 = 4(\frac{1}{16}) + 3(-\frac{3}{16}) + \frac{5}{16} = \frac{4 - 9 + 5}{16} = 0$.
- Step ($n \ge 3$): Note that for any $n \ge 3$,
  $$s_n - s_{n-1} = 4 r_n - r_{n-1} - 2 r_{n-2} - r_{n-3}.$$
  Since $h_1(n) = r_n + \frac{3}{2} n - \frac{5}{16}$, we compute:
  - $4(\frac{3}{2} n) - \frac{3}{2}(n-1) - 2(\frac{3}{2}(n-2)) - \frac{3}{2}(n-3) = \frac{3}{2}(4n - n + 1 - 2n + 4 - n + 3) = \frac{3}{2}(8) = 12$;
  - $(4 - 1 - 2 - 1)(-\frac{5}{16}) = 0$.
  Hence $s_n - s_{n-1} = \bigl(4 h_1(n) - h_1(n-1) - 2 h_1(n-2) - h_1(n-3)\bigr) - 12 = 12 - 12 = 0$. By induction, $s_n = s_2 = 0$ for all $n \ge 2$. $\square$

### 3.3. Value and Optimal Actions at $q_0(n)$ and Reachability from $q_{\mathrm{init}}(1)$

At every $n \ge 1$, the two actions at $q_0(n)$ yield exact expected termination times:
- Action $H$ ($q_0 \xrightarrow{0} q_1$): $\;1 + h_1(n) = \frac{3}{2} n + \frac{11}{16} + r_n$;
- Action $L$ ($q_0 \xrightarrow{0} q_L$): $\;1 + f(q_L, n) = \frac{3}{2} n + \frac{11}{16}$.

Thus the action-cost gap is exactly
$$\Delta(n) := \bigl(1 + h_1(n)\bigr) - \bigl(1 + f(q_L, n)\bigr) = r_n \qquad \text{for all } n \ge 1.$$
Therefore:
- $\mathrm{val}(q_0(n)) = \frac{3}{2} n + \frac{11}{16} + \min(0, r_n)$.
- Whenever $r_n < 0$, action $H$ is **strictly uniquely optimal** at $q_0(n)$.
- Whenever $r_n > 0$, action $L$ is **strictly uniquely optimal** at $q_0(n)$.
- (Note $r_n = 0$ occurs only at $n = 3$, as shown in §4.)

Moreover, starting from the single initial configuration $q_{\mathrm{init}}(1)$, every run leaves $q_{\mathrm{init}}$ along a unique finite path $q_{\mathrm{init}}(1) q_{\mathrm{init}}(2) \cdots q_{\mathrm{init}}(m) q_0(m)$ ($m \ge 1$) of probability $2^{-m} > 0$, and never returns to $q_0$ or $q_{\mathrm{init}}$. Under any strategy $\sigma$ (even history-dependent and randomized), letting $\alpha_m \in [0, 1]$ be the probability that $\sigma$ chooses $H$ on that unique history ending at $q_0(m)$:
$$\mathbb{E}^\sigma[q_{\mathrm{init}}(1)] = \sum_{m=1}^\infty 2^{-m}\Bigl(m + \frac{3}{2} m + \frac{11}{16} + \alpha_m r_m\Bigr),$$
which converges absolutely (since $|r_m| \le R \cdot 2^{-m}$ from §4, indeed $\mathrm{val}(q_{\mathrm{init}}(1)) \le \sum_{m=1}^\infty 2^{-m}(\frac{5}{2} m + \frac{11}{16}) = 5 + \frac{11}{16} = \frac{91}{16} < \infty$). Subtracting $\mathrm{val}(q_{\mathrm{init}}(1))$ gives
$$\mathbb{E}^\sigma[q_{\mathrm{init}}(1)] - \mathrm{val}(q_{\mathrm{init}}(1)) = \sum_{m=1}^\infty 2^{-m}\bigl(\alpha_m \max(0, r_m) + (1 - \alpha_m)\max(0, -r_m)\bigr) \ge 0.$$
Since $2^{-m} > 0$ for every $m \ge 1$, **every** optimal strategy $\sigma$ (whether global or only optimal from $q_{\mathrm{init}}(1)$, whether pure/memoryless or history-dependent/randomized) **must** assign $\alpha_m = 1$ (pure action $H$) whenever $r_m < 0$, and $\alpha_m = 0$ (pure action $L$) whenever $r_m > 0$.

---

## 4. Irrational Rotation & Non-Periodicity Proof

The characteristic polynomial of $4 r_n + 3 r_{n-1} + r_{n-2} = 0$ is $4\lambda^2 + 3\lambda + 1 = 0$. Its discriminant is $3^2 - 4(4)(1) = -7 < 0$, so its roots are the distinct non-real complex conjugates
$$\lambda = \frac{-3 + i\sqrt{7}}{8} = \frac{1}{2} e^{i\theta}, \qquad \bar\lambda = \frac{-3 - i\sqrt{7}}{8} = \frac{1}{2} e^{-i\theta},$$
where $|\lambda|^2 = \frac{9 + 7}{64} = \frac{1}{4}$ (so $|\lambda| = \frac{1}{2}$) and $\cos\theta = -\frac{3}{4}$, $\sin\theta = \frac{\sqrt{7}}{4}$ (so $\theta \in (\frac{\pi}{2}, \pi)$).

Because $r_n \in \mathbb{R}$ and $(r_0, r_1) = (\frac{5}{16}, -\frac{3}{16}) \neq (0, 0)$, there exists a nonzero complex constant $C = \frac{R}{2} e^{i\phi}$ ($R > 0$, $\phi \in \mathbb{R}$) such that
$$r_n = C \lambda^n + \bar C \bar\lambda^n = R \cdot 2^{-n} \cos(n\theta + \phi) \qquad \text{for all } n \ge 0.$$

**Lemma (Irrationality of $\theta / (2\pi)$).** For every integer $m \ge 1$, $2\cos(m\theta) \notin \mathbb{Z}$. In particular, $\theta / (2\pi) \notin \mathbb{Q}$ and $r_n = 0$ has at most one solution $n \ge 0$ (namely $n = 3$).

*Proof.* Define $u_m := 2\cos(m\theta)$ and $a_m := 2^m u_m$. By the cosine addition identity, $u_0 = 2$, $u_1 = 2\cos\theta = -\frac{3}{2}$, and $u_m = u_1 u_{m-1} - u_{m-2} = -\frac{3}{2} u_{m-1} - u_{m-2}$ for all $m \ge 2$. Multiplying by $2^m$ yields
$$a_0 = 2, \qquad a_1 = -3, \qquad a_m = -3 a_{m-1} - 4 a_{m-2} \quad (m \ge 2).$$
Thus $a_m \in \mathbb{Z}$ for all $m \ge 0$, and $a_m \equiv -3 a_{m-1} \equiv a_{m-1} \pmod 2$ for all $m \ge 2$. Since $a_1 = -3$ is odd, **$a_m$ is odd for every integer $m \ge 1$**. Therefore $2\cos(m\theta) = a_m / 2^m$ cannot be an integer (since $2^m \ge 2$ does not divide odd $a_m$).
- If $\theta / (2\pi) = p / q \in \mathbb{Q}$ with $q \ge 1$, then $2\cos(q\theta) = 2\cos(2\pi p) = 2 \in \mathbb{Z}$, contradiction.
- If $r_m = r_n = 0$ with $m > n \ge 0$, then $(m - n)\theta \in \pi \mathbb{Z}$, so $2\cos((m - n)\theta) = \pm 2 \in \mathbb{Z}$, contradiction. (Direct check gives $r_3 = 0$, so $n = 3$ is the unique zero of $r_n$.) $\square$

**Theorem (No optimal eventually periodic strategy exists).** For every $N \ge 1$ and every $T \ge 1$, there exist $n_1, n_2 \ge N$ with $n_1 \equiv n_2 \pmod T$ such that $r_{n_1} < 0$ and $r_{n_2} > 0$. Consequently, $\mathcal{A}$ admits no optimal eventually periodic strategy (global, single-start from $q_{\mathrm{init}}(1)$, pure, memoryless, or history-dependent randomized).

*Proof.* Fix $N \ge 1$ and $T \ge 1$. Since $\theta / (2\pi) \notin \mathbb{Q}$, the angle $\psi := T\theta$ satisfies $\psi / (2\pi) \notin \mathbb{Q}$. For any $\varepsilon > 0$, by the pigeonhole principle on the unit circle $S^1 = \mathbb{R} / 2\pi\mathbb{Z}$, there exist integers $0 \le j_1 < j_2$ such that $d := (j_2 - j_1)\psi \bmod 2\pi$ has arc-length distance $\mathrm{dist}_{S^1}(d, 0) < \varepsilon$. Moreover $d \neq 0$ because $\psi / (2\pi) \notin \mathbb{Q}$. Stepping forward by $s := j_2 - j_1 \ge 1$ walks around $S^1$ in nonzero steps of size $< \varepsilon$, so $\{m\psi + (N\theta + \phi) \bmod 2\pi : m \ge 0\}$ visits every open arc of length $\ge \varepsilon$ on $S^1$. Choosing $\varepsilon = \frac{\pi}{2}$ yields $m_1, m_2 \ge 0$ such that $(N + m_1 T)\theta + \phi \in (\frac{\pi}{2}, \frac{3\pi}{2}) \pmod{2\pi}$ (so $\cos < 0$, hence $r_{n_1} < 0$ at $n_1 := N + m_1 T$) and $(N + m_2 T)\theta + \phi \in (-\frac{\pi}{2}, \frac{\pi}{2}) \pmod{2\pi}$ (so $\cos > 0$, hence $r_{n_2} > 0$ at $n_2 := N + m_2 T$).

Thus any optimal strategy must play pure action $H$ at $q_0(n_1)$ and pure action $L$ at $q_0(n_2)$, despite $n_1, n_2 \ge N$ and $n_1 \equiv n_2 \pmod T$. Since $N, T \ge 1$ were arbitrary, no optimal strategy is eventually periodic. $\blacksquare$
