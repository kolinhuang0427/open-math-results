# Complete Proof: Simultaneous $O(c_A)$-Accept- and $O(c_R)$-Reject-Competitive Online Combining

**Target:** Yossi Azar, Avrim Blum, David P. Bunde, and Yishay Mansour, *Combining Online Algorithms for Acceptance and Rejection*, *Theory of Computing*, Volume 1 (2005), Article 6, pp. 105–117, Section 6 (p. 114).

**Question resolved (YES, via a ratio-oblivious randomized combiner using $10$ equiprobable choices, $< 4$ random bits):** Given a (possibly randomized, possibly preemptive) $c_A$-accept-competitive online algorithm $A$ and a (possibly randomized, possibly preemptive) $c_R$-reject-competitive online algorithm $R$ for any monotone online resource allocation problem (§2, p. 108), is there a single online algorithm achieving competitive ratio $O(c_A)$ for benefit and $O(c_R)$ for cost simultaneously?

---

## Theorem

Let $A$ and $R$ be (possibly randomized, possibly preemptive) online algorithms for a monotone online resource allocation problem (§2, p. 108) with competitive ratios $c_A \ge 1$ for benefit and $c_R \ge 1$ for cost, respectively. There exists an explicit, **ratio-oblivious**, randomized preemptive online combining algorithm $\mathrm{ALG}$ that knows neither $c_A$ nor $c_R$, draws a single pair $(b, c) \in \{0, 1\} \times \{0, 1, 2, 3, 4\}$ uniformly at random once at startup (independent of the request sequence $\sigma$ and of the internal randomness of $A$ and $R$), simulates one execution of $A$ and one execution of $R$, and satisfies, for every request sequence $\sigma$ and every prefix $\sigma_t$ ($t \ge 1$):

1. **Pointwise cost guarantee (holds even against an adaptive adversary):** For every outcome $(b, c)$ and every realization of the internal randomness of $A$ and $R$,
   $$\mathrm{COST}_{\mathrm{ALG}}(\sigma_t) \le 17\,\mathrm{COST}_R(\sigma_t),$$
   and hence $\mathbb{E}[\mathrm{COST}_{\mathrm{ALG}}(\sigma_t)] \le 17 c_R\,\mathrm{COST}_{\mathrm{OPT}}(\sigma_t)$.
2. **Expected benefit guarantee (oblivious adversary):** For every realization of the internal randomness of $A$ and $R$,
   $$\mathbb{E}_{b,c}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10}\,\mathrm{BENEFIT}_A(\sigma_t),$$
   and hence $\mathbb{E}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10 c_A}\,\mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma_t)$.

---

## Model Recap and Basic Facts

For a request sequence $\sigma = (1, 2, \dots)$ with prefix $\sigma_t = \{1, \dots, t\}$, let $A_t \subseteq [t]$ and $R_t \subseteq [t]$ denote the feasible sets of currently accepted (unpreempted) requests maintained by the single simulated executions of $A$ and $R$ after step $t$ (with $A_0 = R_0 = \emptyset$). Thus:
- $\mathrm{BENEFIT}_A(\sigma_t) = |A_t|$, $\mathrm{BENEFIT}_R(\sigma_t) = |R_t|$, and $\mathrm{COST}_R(\sigma_t) = t - |R_t| \ge 0$.
- Because an online algorithm may only accept the newly arriving request $t$ and may preempt previously accepted requests, $A_t \subseteq A_{t-1} \cup \{t\}$ and $R_t \subseteq R_{t-1} \cup \{t\}$ for all $t \ge 1$. Consequently, $|R_t| \le |R_{t-1}| + 1$, so $\mathrm{COST}_R(\sigma_t) \ge \mathrm{COST}_R(\sigma_{t-1})$ is non-decreasing in $t$.
- By feasibility of $A_t$, $|A_t| \le \mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma_t) \le t$ for every realization of $A$.
- By monotonicity (§2, p. 108), any subset of a feasible set $R_s$ or $A_s$ ($s \le t$) is feasible.
- For any algorithm maintaining held set $H_t \subseteq [t]$, $\mathrm{BENEFIT}(\sigma_t) = |H_t|$ and $\mathrm{COST}(\sigma_t) = t - |H_t|$.

---

## Algorithm $\mathrm{ALG}$

At startup ($t = 0$), draw $(b, c) \in \{0, 1\} \times \{0, 1, 2, 3, 4\}$ uniformly at random. The algorithm maintains a global control state driven solely by $t$ and $\mathrm{COST}_R(\sigma_t)$ (independent of $(b, c)$), together with two "players" $0, 1$, each comprising five deterministic sub-copies $(b, 0), \dots, (b, 4)$; the algorithm executes the decisions of copy $(b, c)$.

Let $H_t(i, j) \subseteq [t]$ denote the set held by copy $(i, j)$ after step $t$. Three per-player modes are used (all defined cleanly without retroactive acceptances):
- **$\mathrm{TRACK\_R}(i, a)$** (with anchor $a \le t$): All five sub-copies $(i, 0), \dots, (i, 4)$ maintain $R_t \cap [a, t]$ (accepting $t$ iff $t \in R_t$, and preempting any $x \in [a, t-1]$ preempted by $R$).
- **$\mathrm{IDLE}(i)$**: All five sub-copies hold $\emptyset$ (preempting any previously held requests and rejecting all new requests).
- **$\mathrm{HOLDER}(i, t_H, S)$** (with entry time $t_H \le t$ and frozen feasible set $S \subseteq [t_H - 1]$):
  - Sub-copies $(i, 0), (i, 1), (i, 2), (i, 3)$ hold the fixed set $S$ (neither accepting nor preempting any request).
  - Sub-copy $(i, 4)$ maintains $A_t \cap [t_H, t]$ (at entry step $t_H$, preempting $S$ and accepting $t_H$ iff $t_H \in A_{t_H}$; at later steps $t > t_H$, accepting $t$ iff $t \in A_t$ and preempting any $x \in [t_H, t-1]$ preempted by $A$).

The global control state starts at $\mathbf{BOTH\_R}$ ($t = 0$, $R_0 = \emptyset$). Upon arrival of request $t \ge 1$, first advance the simulated runs of $A$ and $R$ to obtain $A_t, R_t$ and $K_t := \mathrm{COST}_R(\sigma_t) = t - |R_t|$, then execute the unique applicable rule below (taking the first matching branch):

1. **In $\mathbf{BOTH\_R}$:**
   - If $2 K_t > t$: transition to $\mathbf{H\_WAIT}(p = 0, t_H = t, S = R_{t-1})$; run $\mathrm{HOLDER}(0, t, R_{t-1})$ and $\mathrm{IDLE}(1)$.
   - Else: stay in $\mathbf{BOTH\_R}$; run $\mathrm{TRACK\_R}(0, 1)$ and $\mathrm{TRACK\_R}(1, 1)$.

2. **In $\mathbf{H\_WAIT}(p, t_H, S)$** (let $q := 1 - p$):
   - If $4 K_t \le t$: transition to $\mathbf{H\_RACE}(p, t_H, S, t_R = t)$; continue $\mathrm{HOLDER}(p, t_H, S)$ and start $\mathrm{TRACK\_R}(q, t)$.
   - Else: stay in $\mathbf{H\_WAIT}(p, t_H, S)$; continue $\mathrm{HOLDER}(p, t_H, S)$ and $\mathrm{IDLE}(q)$.

3. **In $\mathbf{H\_RACE}(p, t_H, S, t_R)$** (let $q := 1 - p$):
   - If $2 K_t > t$: transition to $\mathbf{H\_WAIT}(p, t_H, S)$; continue $\mathrm{HOLDER}(p, t_H, S)$ and switch to $\mathrm{IDLE}(q)$.
   - Else if $t \ge 4 t_R$: transition to $\mathbf{DUAL\_R}(p, a_p = t, a_q = t_R)$; start $\mathrm{TRACK\_R}(p, t)$ and continue $\mathrm{TRACK\_R}(q, t_R)$.
   - Else: stay in $\mathbf{H\_RACE}(p, t_H, S, t_R)$; continue $\mathrm{HOLDER}(p, t_H, S)$ and continue $\mathrm{TRACK\_R}(q, t_R)$.

4. **In $\mathbf{DUAL\_R}(p, a_p, a_q)$** (let $q := 1 - p$):
   - If $2 K_t > t$: transition to $\mathbf{H\_WAIT}(p' = q, t_H = t, S = R_{t-1} \cap [a_q, t-1])$; run $\mathrm{HOLDER}(q, t, S)$ and $\mathrm{IDLE}(p)$.
   - Else: stay in $\mathbf{DUAL\_R}(p, a_p, a_q)$; continue $\mathrm{TRACK\_R}(p, a_p)$ and continue $\mathrm{TRACK\_R}(q, a_q)$.

---

## Proof of Correctness

### Lemma 1 (Online Validity and Feasibility)
At every step $t \ge 1$ and for every copy $(i, j) \in \{0, 1\} \times \{0, 1, 2, 3, 4\}$:
1. $H_t(i, j) \subseteq H_{t-1}(i, j) \cup \{t\}$ (no previously rejected or preempted request is ever accepted later).
2. $H_t(i, j)$ is a feasible set.

*Proof.* Every transition either keeps a player's previously held set $S$ unchanged, drops it to $\emptyset$, starts $\mathrm{TRACK\_R}(i, t)$ (holding $R_t \cap \{t\} \subseteq \{t\}$), starts $\mathrm{HOLDER}(i, t, S)$ where $S$ is literally what all five sub-copies of player $i$ already held at the end of step $t - 1$ (either $R_{t-1}$ from $\mathbf{BOTH\_R}$, or $R_{t-1} \cap [a_q, t-1]$ from $\mathbf{DUAL\_R}$), or continues $\mathrm{TRACK\_R}(i, a)$ / $\mathrm{HOLDER}(i, t_H, S)$. Because $R_t \subseteq R_{t-1} \cup \{t\}$ and $A_t \subseteq A_{t-1} \cup \{t\}$, continuing $\mathrm{TRACK\_R}(i, a)$ satisfies
$$R_t \cap [a, t] \subseteq (R_{t-1} \cap [a, t-1]) \cup \{t\},$$
and continuing sub-copy $(i, 4)$ of $\mathrm{HOLDER}(i, t_H, S)$ satisfies
$$A_t \cap [t_H, t] \subseteq (A_{t-1} \cap [t_H, t-1]) \cup \{t\},$$
while sub-copies $(i, 0..3)$ satisfy $S \subseteq S \cup \{t\}$. Thus (1) holds. For (2), $H_t(i, j)$ is always one of $\emptyset$, a subset of $R_t$, a subset of $A_t$, or a subset of the feasible set $R_{t_H - 1}$ from step $t_H - 1$; by monotonicity of feasibility (§2, p. 108), every copy is always feasible. $\square$

---

### Lemma 2 (State Invariants)
After executing step $t \ge 1$, the global state satisfies the corresponding invariant(s):
- **(I1) $\mathbf{BOTH\_R}$:** $2 K_t \le t$.
- **(I2) $\mathbf{H\_WAIT}(p, t_H, S)$:** $4 K_t > t$ and $4|S| \ge t_H - 1$.
- **(I3) $\mathbf{H\_RACE}(p, t_H, S, t_R)$:** $2 K_t \le t$, $t < 4 t_R$, $t_R \le 4 K_t$, and $4|S| \ge t_H - 1$.
- **(I4) $\mathbf{DUAL\_R}(p, a_p, a_q)$:** $2 K_t \le t$, $4 a_q = a_p \le t$, and $a_q \le 4 K_t$.

*Proof.* By induction on $t \ge 1$ (with base case $t = 0$ in $\mathbf{BOTH\_R}$, $2 K_0 = 0 \le 0$). Note that the algorithm executes at most one transition per step $t$.

- **Entry to $\mathbf{BOTH\_R}$:** Can only stay in $\mathbf{BOTH\_R}$ when $2 K_t \le t$, establishing (I1).

- **Entry/stay in $\mathbf{H\_WAIT}(p, t_H, S)$:**
  - *Cost bound $4 K_t > t$:* If entered from $\mathbf{BOTH\_R}$, $\mathbf{H\_RACE}$, or $\mathbf{DUAL\_R}$, we had $2 K_t > t$, so $4 K_t \ge 2 K_t > t$ (as $K_t \ge 0$). If staying from $\mathbf{H\_WAIT}$, the guard $4 K_t \le t$ failed, so $4 K_t > t$.
  - *Frozen-set bound $4|S| \ge t_H - 1$:*
    - If entered from $\mathbf{BOTH\_R}$ at $t_H = t = 1$: $S = R_0 = \emptyset$, so $4|S| = 0 = t_H - 1$.
    - If entered from $\mathbf{BOTH\_R}$ at $t_H = t \ge 2$: by (I1) at step $t - 1$, $2 K_{t-1} \le t - 1$, so $|S| = |R_{t-1}| = (t - 1) - K_{t-1} \ge \frac{t - 1}{2}$, giving $4|S| \ge 2(t - 1) \ge t_H - 1$.
    - If entered from $\mathbf{DUAL\_R}(p', a_{p'}, a_q)$ at $t_H = t$: by (I4) at step $t - 1$, $2 K_{t-1} \le t - 1$ and $4 a_q = a_{p'} \le t - 1$. Since $S = R_{t-1} \cap [a_q, t - 1]$ and $|[a_q, t - 1]| = t - a_q$, removing at most $K_{t-1}$ elements not in $R_{t-1}$ leaves $|S| \ge (t - a_q) - K_{t-1}$. Multiplying by $4$:
      $$4|S| \ge 4t - 4a_q - 4K_{t-1} \ge 4t - (t - 1) - 2(t - 1) = t + 3 > t - 1 = t_H - 1.$$
    - If staying in $\mathbf{H\_WAIT}$ or returning from $\mathbf{H\_RACE}$, $(t_H, S)$ is unchanged, so $4|S| \ge t_H - 1$ holds by the inductive hypothesis (I2) or (I3).

- **Entry/stay in $\mathbf{H\_RACE}(p, t_H, S, t_R)$:**
  - If entered from $\mathbf{H\_WAIT}(p, t_H, S)$ at $t_R = t$: we have $4 K_t \le t$ (so $2 K_t \le t$), $t_R = t \ge 1$ (so $t < 4 t_R$), and $4|S| \ge t_H - 1$ by (I2) at step $t - 1$. Moreover, note $t \ge 2$ (at $t = 1$, $K_1 \in \{0, 1\}$, so if $\mathbf{H\_WAIT}$ is entered at $t = 1$ then $K_1 = 1$ and $4 K_1 = 4 > 1$, so $\mathbf{H\_RACE}$ cannot be entered at $t = 1$). By (I2) at step $t - 1$, $4 K_{t-1} > t - 1$; since both sides are integers, $4 K_{t-1} \ge t = t_R$. By monotonicity of $K$, $t_R \le 4 K_{t-1} \le 4 K_t$.
  - If staying from $\mathbf{H\_RACE}(p, t_H, S, t_R)$: both guards $2 K_t > t$ and $t \ge 4 t_R$ failed, so $2 K_t \le t$ and $t < 4 t_R$; $t_R \le 4 K_{t-1} \le 4 K_t$ by (I3) and monotonicity of $K$; and $4|S| \ge t_H - 1$ by (I3).

- **Entry/stay in $\mathbf{DUAL\_R}(p, a_p, a_q)$:**
  - If entered from $\mathbf{H\_RACE}(p, t_H, S, t_R)$ at step $t$: the guard $2 K_t > t$ failed (so $2 K_t \le t$), and the guard $t \ge 4 t_R$ fired. Because (I3) held at step $t - 1$, we had $t - 1 < 4 t_R$, and since $t$ and $4 t_R$ are integers, $t = 4 t_R$. Setting $a_p = t$ and $a_q = t_R$ gives $4 a_q = a_p \le t$, and (I3) plus monotonicity of $K$ gives $a_q = t_R \le 4 K_{t-1} \le 4 K_t$.
  - If staying from $\mathbf{DUAL\_R}(p, a_p, a_q)$: the guard $2 K_t > t$ failed (so $2 K_t \le t$), $4 a_q = a_p \le t - 1 < t$, and $a_q \le 4 K_{t-1} \le 4 K_t$ by (I4) and monotonicity of $K$. $\square$

---

### Proof of Theorem

Fix any request sequence $\sigma$, any prefix length $t \ge 1$, and any realization of the internal randomness of $A$ and $R$.

**1. Pointwise cost bound.** Let $(b, c) \in \{0, 1\} \times \{0, 1, 2, 3, 4\}$ be arbitrary. We check $\mathrm{COST}_{(b,c)}(\sigma_t) = t - |H_t(b, c)| \le 17 K_t$ in each of the four global states using Lemma 2:
- **$\mathbf{BOTH\_R}$:** $H_t(b, c) = R_t$, so $\mathrm{COST}_{(b,c)}(\sigma_t) = K_t \le 17 K_t$.
- **$\mathbf{H\_WAIT}$:** By (I2), $t < 4 K_t$, so $\mathrm{COST}_{(b,c)}(\sigma_t) \le t < 4 K_t \le 17 K_t$.
- **$\mathbf{H\_RACE}$:** By (I3), $t < 4 t_R \le 16 K_t$, so $\mathrm{COST}_{(b,c)}(\sigma_t) \le t < 16 K_t \le 17 K_t$.
- **$\mathbf{DUAL\_R}(p, a_p, a_q)$:** For player $i \in \{p, q\}$, $H_t(i, c) = R_t \cap [a_i, t]$, so $|H_t(i, c)| \ge |R_t| - (a_i - 1)$, i.e., $\mathrm{COST}_{(i,c)}(\sigma_t) \le K_t + a_i - 1$. By (I4), $a_q \le 4 K_t$ and $a_p = 4 a_q \le 16 K_t$. Hence $\mathrm{COST}_{(b,c)}(\sigma_t) \le K_t + 16 K_t - 1 < 17 K_t$.

*(Note that if $K_t = 0$, monotonicity forces $K_s = 0$ for all $s \le t$, so the algorithm stays in $\mathbf{BOTH\_R}$ and $\mathrm{COST}_{(b,c)}(\sigma_t) = 0 = 17 K_t$.)* Taking expectation over $(b, c)$ and the internal randomness of $A$ and $R$ yields
$$\mathbb{E}[\mathrm{COST}_{\mathrm{ALG}}(\sigma_t)] \le 17\,\mathbb{E}[\mathrm{COST}_R(\sigma_t)] \le 17 c_R\,\mathrm{COST}_{\mathrm{OPT}}(\sigma_t).$$

**2. Expected benefit bound.** We prove $\sum_{b=0}^{1} \sum_{c=0}^{4} |H_t(b, c)| \ge |A_t|$, i.e., $\mathbb{E}_{b,c}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10}\,\mathrm{BENEFIT}_A(\sigma_t)$, in each of the four global states:
- **$\mathbf{BOTH\_R}$:** By (I1), $2 K_t \le t$, so $|R_t| = t - K_t \ge \frac{t}{2}$. All $10$ copies hold $R_t$, so
  $$\sum_{b,c} |H_t(b, c)| = 10|R_t| \ge 5t \ge t \ge |A_t|.$$
- **$\mathbf{DUAL\_R}(p, a_p, a_q)$:** By (I4), $2 K_t \le t$ and $4 a_q \le t$. The $5$ copies $(q, 0..4)$ hold $R_t \cap [a_q, t]$, whose size satisfies
  $$4|R_t \cap [a_q, t]| \ge 4\bigl((t - a_q + 1) - K_t\bigr) = 4t - 4a_q - 4K_t + 4 \ge 4t - t - 2t + 4 = t + 4 > t \ge |A_t|.$$
  Hence $\sum_{b,c} |H_t(b, c)| \ge 5|R_t \cap [a_q, t]| > |A_t|$.
- **$\mathbf{H\_WAIT}(p, t_H, S)$ and $\mathbf{H\_RACE}(p, t_H, S, t_R)$:** By (I2) and (I3), $4|S| \ge t_H - 1$. The $4$ copies $(p, 0..3)$ hold $S$, and copy $(p, 4)$ holds $A_t \cap [t_H, t]$, whose size satisfies $|A_t \cap [t_H, t]| \ge |A_t| - (t_H - 1)$. Therefore,
  $$\sum_{b,c} |H_t(b, c)| \ge 4|S| + |A_t \cap [t_H, t]| \ge (t_H - 1) + \bigl(|A_t| - (t_H - 1)\bigr) = |A_t|.$$

Taking expectation over the internal randomness of $A$ and $R$ (independent of $(b, c)$) gives
$$\mathbb{E}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10}\,\mathbb{E}[\mathrm{BENEFIT}_A(\sigma_t)] \ge \frac{1}{10 c_A}\,\mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma_t). \qquad \square$$

---

## Remarks

1. **Exactness of constants:** Notice that in $\mathbf{H\_WAIT}$ at $t = 1$ with $K_1 = 1$ and $A_1 = \{1\}$, we have $\sum_{b,c} |H_1(b,c)| = 1 = |A_1|$, so the benefit constant $10$ is exact.
2. **Comparison to `S2` and `RO`:** Like `RO` (§4), $\mathrm{ALG}$ is completely ratio-oblivious (uses neither $c_A$ nor $c_R$) and yields per-instance guarantees against the single simulated executions of $A$ and $R$; unlike `S2` and `RO`, it eliminates the factor-$c_A$ blowup in the rejection ratio completely, at the cost of drawing one uniform index from $\{0, 1\} \times \{0, 1, 2, 3, 4\}$ (fewer than $4$ random bits; oblivious adversary for the benefit guarantee, while the cost guarantee holds pointwise even against an adaptive adversary).
3. **Scope note on deterministic combiners:** This proof uses randomness (10 equiprobable strategies) to resolve §6 (p. 114). Whether a purely *deterministic* combiner can achieve $(O(c_A), O(c_R))$ simultaneously for all monotone problems is not claimed here.
