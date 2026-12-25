# Proof: Limit-Sure Without Almost-Sure Under Memoryless Regular Strategies in SG-LCS

## 1. Setup and Definitions (from *LMCS* 10(4:21)2014, §§2, 5.1, 5.3)

Fix any loss rate $\lambda \in (0, 1)$, single channel $C = \{c\}$, and unary message alphabet $M = \{1\}$.
In an SG-LCS $\mathcal{L} = (S, S_0, S_1, C, M, T, \lambda, \mathrm{Col})$ of rank $n$:
- Configurations of the induced game $\mathcal{G} = (\mathcal{S}, \mathcal{S}_0, \mathcal{S}_1, \mathcal{S}_R, \to, P, \mathrm{Col})$ are triples $(s, 1^m, i) \in S \times \{1\}^* \times \{0, 1\}$ with $\mathrm{Col}(s, 1^m, i) = \mathrm{Col}(s)$.
- From $(s, 1^m, 1) \in \mathcal{S}_1$ (Player 1), a transition $s \xrightarrow{\mathrm{op}} s'$ in $T$ moves to $(s', 1^{m'}, 0) \in \mathcal{S}_R$, where $m' = m$ for $\mathrm{nop}$, $m' = m + 1$ for $c!1$, and $m' = m - 1$ for $c?1$ (enabled iff $m \ge 1$). If no transition in $T$ is enabled at $(s, 1^m, 1)$, the default self-loop $(s, 1^m, 1) \to (s, 1^m, 0)$ is added (§5.1, p. 13).
- From $(s, 1^m, 0) \in \mathcal{S}_R$, each of the $m$ messages is independently dropped with probability $\lambda$ and kept with probability $1 - \lambda$: for every $0 \le j \le m$,
  $$P\bigl((s, 1^m, 0),\, (s, 1^j, 1)\bigr) = \binom{m}{j} \lambda^{m - j} (1 - \lambda)^j > 0.$$
  In particular, $P((s, 1^m, 0), (s, \varepsilon, 1)) = \lambda^m$ and $P((s, 1^m, 0), (s, 1^m, 1)) = (1 - \lambda)^m$.
- **Parity condition (§2, p. 5):** Player 1 wins a run iff the maximal color occurring infinitely often is **odd** ($\text{1-Parity} = \bigvee_{i \text{ odd}} (\Diamond\Box\, [\mathcal{S}]_{\mathrm{Col} \le i} \wedge \Box\Diamond\, [\mathcal{S}]_{\mathrm{Col} = i})$).
- **Strategies (§2, pp. 4–5; §5.3, p. 16):** A *memoryless* strategy $f_1 \in \mathcal{F}^1_\emptyset(\mathcal{G})$ depends only on the current configuration $(s, 1^m, 1)$. A *memoryless regular SG-LCS strategy* is a finite list of guarded rules $(s_i, X_i, \mathrm{op}_i \to s'_i)$ with pairwise disjoint regular guards $X_i \subseteq \{1\}^*$ per control state $s_i$, where every word in $X_i$ starts with $1$ whenever $\mathrm{op}_i = c?1$. Every total memoryless strategy is finite-memory ($|M| = 1$). A *finite-memory* strategy $f_1 \in \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G})$ is induced by a finite memory structure $\mathcal{M} = (M, m_0, \tau, \mu)$ with $\tau : \mathcal{S}_1 \times M \to \mathcal{S}$ and $\mu : \mathcal{S} \times M \to M$, inducing the transition system $\mathcal{T} = (\mathcal{S} \times M, \leadsto)$ where $(u_1, \nu_1) \leadsto (u_2, \nu_2)$ iff $\nu_2 = \mu(u_1, \nu_1)$ and either $u_1 \in \mathcal{S}_1, u_2 = \tau(u_1, \nu_1)$ or $u_1 \in \mathcal{S}_R, P(u_1, u_2) > 0$.
- **Finite attractor (§5.2, Lemma 5.2):** Every SG-LCS with $0 < \lambda < 1$ has the finite attractor $\mathcal{A} = S \times \{\varepsilon\} \times \{0, 1\}$.
- **Limit-sure winning (§6, p. 20):** Player 1 wins *limit-surely* from $u$ within a strategy class $\mathcal{F} \subseteq \mathcal{F}^1_{\mathrm{all}}(\mathcal{G})$ iff for every $\varepsilon > 0$ there exists $f \in \mathcal{F}$ with $\mathbb{P}_{\mathcal{G}, u, f}(\text{1-Parity}) \ge 1 - \varepsilon$ (equivalently, $\sup_{f \in \mathcal{F}} \mathbb{P}_{\mathcal{G}, u, f}(\text{1-Parity}) = 1$; this also implies $\ge \varepsilon$ for every $\varepsilon < 1$, matching the typo on p. 20).

*(Note: All games below have $S_0 = \emptyset$, so Player 0 has no choices and the class of opponent strategies is irrelevant.)*

---

## 2. Helper Lemma (Almost-Sure Pump to Threshold $k$)

**Lemma 1.** *Let $s$ be a control state of a $1$-channel, $1$-letter SG-LCS with loss rate $\lambda \in (0, 1)$ having a self-loop $s \xrightarrow{c!1} s$. For any integer $k \ge 1$, if a strategy $f_1$ chooses $s \xrightarrow{c!1} s$ at every configuration $(s, 1^m, 1)$ with $m < k$, then starting from any $(s, 1^{m_0}, 1)$ with $m_0 \ge 0$, the run hits $\{(s, 1^m, 1) : m \ge k\}$ with probability $1$. Moreover, if $m_0 \le k$, the first hit occurs at exact length $m = k$.*

*Proof.* Define one round to consist of $k$ consecutive send-and-loss steps starting from any $(s, 1^m, 1)$ with $0 \le m < k$. If zero messages are lost on each of the $k$ random steps, the channel length increments by $+1$ on each step (stopping early upon hitting $k$ if $m > 0$). For every $r$ with $0 \le r < k$, the probability of zero losses from $(s, 1^{r+1}, 0)$ is $(1 - \lambda)^{r+1} \ge (1 - \lambda)^k$. Hence, from every $(s, 1^m, 1)$ with $m < k$, the probability of hitting $\{(s, 1^{m'}, 1) : m' \ge k\}$ within $k$ steps is at least
$$\delta_k := (1 - \lambda)^{k^2} > 0,$$
uniformly in $m$ and past history. By induction on $N \ge 1$, the probability of remaining in $\{m < k\}$ for $N k$ steps is at most $(1 - \delta_k)^N \to 0$ as $N \to \infty$ (since $0 < \delta_k \le 1$). Thus the hitting probability is $1$. Finally, each step increases the channel length by at most $1$ (sending one $1$ and dropping $0$ or more $1$'s), so starting from $m_0 \le k$ the chain cannot skip over $k$. $\blacksquare$

---

## 3. Theorem 1: Minimal $3$-State, $2$-Color Counterexample $\mathcal{G}$

Define $\mathcal{L} = (\{p, q, w\}, \emptyset, \{p, q, w\}, \{c\}, \{1\}, T, \lambda, \mathrm{Col})$ of rank $1$ (with any $\lambda \in (0, 1)$) by:
- **Colors:** $\mathrm{Col}(p) = 0$, $\mathrm{Col}(q) = 0$, $\mathrm{Col}(w) = 1$.
- **Transitions $T$:**
  $$p \xrightarrow{c!1} p, \qquad p \xrightarrow{\mathrm{nop}} q, \qquad q \xrightarrow{c?1} w, \qquad q \xrightarrow{\mathrm{nop}} q, \qquad w \xrightarrow{\mathrm{nop}} w.$$
Let $\mathcal{G}$ be the induced game (which has finite attractor $\mathcal{A} = \{p, q, w\} \times \{\varepsilon\} \times \{0, 1\}$ by Lemma 5.2).

**Theorem 1.** *From every initial configuration $u_0 = (p, 1^{m_0}, 1)$ ($m_0 \ge 0$):*
1. *(Limit-sure and w.p.p. under memoryless regular strategies)* *For every integer $k \ge 1$, there is a total memoryless regular SG-LCS strategy $\sigma_k \in \mathcal{F}^1_\emptyset(\mathcal{G}) \subseteq \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G})$ with*
   $$\mathbb{P}_{\mathcal{G}, u_0, \sigma_k}(\text{1-Parity}) = 1 - \lambda^{\max(m_0, k)} \ge 1 - \lambda^k > 0.$$
   *In particular, for every $\varepsilon > 0$, choosing $k \ge 1$ with $\lambda^k \le \varepsilon$ gives $\mathbb{P}_{\mathcal{G}, u_0, \sigma_k}(\text{1-Parity}) \ge 1 - \varepsilon$.*
2. *(Not almost-sure under arbitrary strategies)* *For **every** strategy $f_1 \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G})$ (memoryless, finite-memory, or infinite-memory),*
   $$\mathbb{P}_{\mathcal{G}, u_0, f_1}(\text{1-Parity}) < 1.$$

*Proof.*
**(1)** For each $k \ge 1$, define $\sigma_k$ by the $5$ guarded rules:
$$(p, \{1^m : m < k\},\, c!1 \to p), \quad (p, \{1^m : m \ge k\},\, \mathrm{nop} \to q),$$
$$(q, 1^+,\, c?1 \to w), \quad (q, \{\varepsilon\},\, \mathrm{nop} \to q), \quad (w, 1^*,\, \mathrm{nop} \to w).$$
The guards $\{1^m : m < k\}$ (finite), $\{1^m : m \ge k\}$ (cofinite), $1^+$, $\{\varepsilon\}$, and $1^*$ are all regular; guards at each state partition $1^*$; and the guard $1^+$ on $c?1$ ensures every word starts with $1$. Thus $\sigma_k$ is a valid total memoryless regular SG-LCS strategy (hence in $\mathcal{F}^1_\emptyset(\mathcal{G}) \subseteq \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G})$).

Starting from $u_0 = (p, 1^{m_0}, 1)$, let $M := \max(m_0, k)$. By Lemma 1, $\sigma_k$ reaches $(p, 1^M, 1)$ with probability $1$ (immediately if $m_0 \ge k$, or at the first hit of $k$ if $m_0 < k$). From $(p, 1^M, 1)$, $\sigma_k$ executes $p \xrightarrow{\mathrm{nop}} q$, reaching $(q, 1^M, 0)$. The random step then moves to:
- $(q, \varepsilon, 1)$ with exact probability $\lambda^M$. Thereafter $\sigma_k$ takes $q \xrightarrow{\mathrm{nop}} q$ forever and the channel stays empty, so the run remains in $\{(q, \varepsilon, 1), (q, \varepsilon, 0)\}$ (maximal color $0$, even), violating $\text{1-Parity}$.
- $(q, 1^j, 1)$ for some $1 \le j \le M$ with exact probability $1 - \lambda^M$. Then $\sigma_k$ takes $q \xrightarrow{c?1} w$, reaching $(w, 1^{j-1}, 0)$, and thereafter stays in $w$ forever (maximal color $1$, odd), satisfying $\text{1-Parity}$.

Hence $\mathbb{P}_{\mathcal{G}, u_0, \sigma_k}(\text{1-Parity}) = 1 - \lambda^M \ge 1 - \lambda^k > 0$. Since $\lambda \in (0, 1)$, $\lambda^k \to 0$ as $k \to \infty$, so for every $\varepsilon > 0$ some $k \ge 1$ satisfies $\lambda^k \le \varepsilon$, yielding $\mathbb{P} \ge 1 - \varepsilon$.

**(2)** Let $f_1 \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G})$ be any strategy, and fix any total extension $g_1$ of $f_1$. Let $E$ be the event that the run leaves control state $p$ (i.e., visits some configuration with control state $q$ or $w$). On $E^c$, every configuration has control state $p$ (color $0$), so $\text{1-Parity}$ fails. If $\mathbb{P}(E) = 0$, then $\mathbb{P}_{\mathcal{G}, u_0, g_1}(\text{1-Parity}) = 0 < 1$. Otherwise $\mathbb{P}(E) > 0$. Because $p$ only transitions to $p$ or $q$, the first visit outside $p$ must occur at a state $(q, 1^m, 0)$ at some step $t \ge 1$ (odd) and some $m \ge 0$. Thus $E = \bigsqcup_{t \ge 1,\, m \ge 0} E_{t,m}$ is a countable disjoint union, so there exist $t, m$ with $\mathbb{P}(E_{t,m}) > 0$. Conditioned on any finite history in $E_{t,m}$, the very next transition is the random loss step from $(q, 1^m, 0)$, which reaches $(q, \varepsilon, 1)$ with probability $\lambda^m > 0$. From $(q, \varepsilon, 1)$, the only transition in $T$ enabled at $q$ is $q \xrightarrow{\mathrm{nop}} q$, and the channel remains $\varepsilon$ forever, so *every* continuation has maximal color $0$ (even) and fails $\text{1-Parity}$. Therefore
$$\mathbb{P}_{\mathcal{G}, u_0, g_1}(\neg\, \text{1-Parity}) \ge \mathbb{P}(E_{t,m}) \cdot \lambda^m > 0,$$
hence $\mathbb{P}_{\mathcal{G}, u_0, g_1}(\text{1-Parity}) < 1$. Since this holds for every total extension $g_1$ of $f_1$, we have $\mathbb{P}_{\mathcal{G}, u_0, f_1}(\text{1-Parity}) < 1$. $\blacksquare$

*(Note on the parity sets of §4: In $\mathcal{G}$, $C_1(\mathcal{G}) = (\{w\} \times 1^* \times \{0, 1\}) \cup (\{q\} \times 1^+ \times \{1\})$ and $C_2(\mathcal{G}) = \{(q, \varepsilon, 0), (q, \varepsilon, 1)\}$, so $(p, \varepsilon, 1) \in \mathcal{G} \setminus (C_1(\mathcal{G}) \cup C_2(\mathcal{G}))$.)*

---

## 4. Theorem 2: $6$-State, $3$-Color Strengthening $\mathcal{G}^*$ (Infinite Memory Wins Almost Surely)

To address the stronger reading where the *same* game also admits an almost-sure winning infinite-memory strategy (as in `Figure 3(B)`), define $\mathcal{L}^* = (\{p, q, w, b_0, b_1, b_2\}, \emptyset, \{p, q, w, b_0, b_1, b_2\}, \{c\}, \{1\}, T^*, \lambda, \mathrm{Col}^*)$ of rank $2$ (any $\lambda \in (0, 1)$) by:
- **Colors:** $\mathrm{Col}^*(p) = \mathrm{Col}^*(q) = \mathrm{Col}^*(b_0) = 0$, $\mathrm{Col}^*(w) = \mathrm{Col}^*(b_1) = 1$, $\mathrm{Col}^*(b_2) = 2$.
- **Transitions $T^*$:**
  $$p \xrightarrow{c!1} p, \quad p \xrightarrow{\mathrm{nop}} q, \quad q \xrightarrow{c?1} w, \quad q \xrightarrow{\mathrm{nop}} b_0, \quad w \xrightarrow{\mathrm{nop}} w,$$
  $$b_0 \xrightarrow{c!1} b_0, \quad b_0 \xrightarrow{\mathrm{nop}} b_1, \quad b_1 \xrightarrow{c?1} b_0, \quad b_1 \xrightarrow{\mathrm{nop}} b_2, \quad b_2 \xrightarrow{\mathrm{nop}} b_0.$$
Note that the sub-SG-LCS $\mathcal{L}_{3b}$ on $\{b_0, b_1, b_2\}$ is verbatim `Figure 3(B)` (p. 19), closed under all outgoing transitions, with finite attractor $\mathcal{A}_{3b} = \{b_0, b_1, b_2\} \times \{\varepsilon\} \times \{0, 1\}$ (Lemma 5.2).

**Theorem 2.** *From $u_0 = (p, \varepsilon, 1)$ (in fact, from any $(p, 1^{m_0}, 1)$):*
1. *(Limit-sure and w.p.p. under memoryless regular strategies)* *For every $k \ge 1$, the total memoryless regular strategy $\sigma_k^* \in \mathcal{F}^1_\emptyset(\mathcal{G}^*)$ achieves exact winning probability $1 - \lambda^{\max(m_0, k)} \ge 1 - \lambda^k \to 1$.*
2. *(Not almost-sure under any finite-memory strategy)* *For **every** $f_1 \in \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G}^*)$ (even allowing arbitrary non-regular channel inspection), $\mathbb{P}_{\mathcal{G}^*, u_0, f_1}(\text{1-Parity}) < 1$.*
3. *(Almost-sure under infinite memory)* *There exists an infinite-memory strategy $f_1^\infty \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G}^*)$ with $\mathbb{P}_{\mathcal{G}^*, u_0, f_1^\infty}(\text{1-Parity}) = 1$.*

*Proof.*
**(1)** Extend $\sigma_k$ from Theorem 1 by replacing $(q, \{\varepsilon\}, \mathrm{nop} \to q)$ with $(q, \{\varepsilon\}, \mathrm{nop} \to b_0)$ and adding:
$$(b_0, 1^*, \mathrm{nop} \to b_1), \quad (b_1, 1^+, c?1 \to b_0), \quad (b_1, \{\varepsilon\}, \mathrm{nop} \to b_2), \quad (b_2, 1^*, \mathrm{nop} \to b_0).$$
All guards are regular and disjoint per control state, and every $c?1$ guard is $1^+$. From $(p, 1^{m_0}, 1)$ ($M = \max(m_0, k)$), by Lemma 1 the run reaches $(p, 1^M, 1)$ a.s., jumps to $(q, 1^M, 0)$, enters $w$ (winning a.s.) with probability $1 - \lambda^M$, and lands in $(q, \varepsilon, 1)$ with probability $\lambda^M$. From $(q, \varepsilon, 1)$, $\sigma_k^*$ deterministically loops $(q, \varepsilon, 1) \to (b_0, \varepsilon, 0) \to (b_0, \varepsilon, 1) \to (b_1, \varepsilon, 0) \to (b_1, \varepsilon, 1) \to (b_2, \varepsilon, 0) \to (b_2, \varepsilon, 1) \to (b_0, \varepsilon, 0) \cdots$, visiting color $2$ infinitely often with probability $1$ (losing). Hence $\mathbb{P}_{\mathcal{G}^*, u_0, \sigma_k^*}(\text{1-Parity}) = 1 - \lambda^M$.

**(2)** Let $f_1 = \mathrm{strat}_{\mathcal{M}} \in \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G}^*)$ with finite memory structure $\mathcal{M} = (M, m_0, \tau, \mu)$. If the run never leaves $p$ with positive probability, then $\mathbb{P}(\text{1-Parity}) = 0 < 1$. Otherwise, as in Theorem 1(2), there is a finite path of positive probability from $((p, 1^{m_0}, 1), m_0)$ to some $((q, 1^m, 0), \nu)$ in the induced transition system $\mathcal{T}$. From there, losing all $m$ messages has probability $\lambda^m > 0$, reaching $((q, \varepsilon, 1), \nu')$ where $\nu' = \mu((q, 1^m, 0), \nu)$. At $(q, \varepsilon, 1)$, $c?1$ is disabled, so the unique enabled transition is $q \xrightarrow{\mathrm{nop}} b_0$, forcing a transition to $((b_0, \varepsilon, 0), \nu'')$ (and then $((b_0, \varepsilon, 1), \nu''')$). Let $p_0 > 0$ be the probability of hitting this configuration $((b_0, \varepsilon, 1), \nu''')$.

Once in $\mathcal{S}_{3b} \times M$, the run stays forever inside the sub-system $\mathcal{T}_{3b}$ induced by $\mathcal{G}_{3b}$ and $f_1$. Since $\mathcal{A}_{3b}$ is a finite attractor of $\mathcal{G}_{3b}$ and $M$ is finite, $\mathcal{A}_{3b} \times M$ is a finite attractor of $\mathcal{T}_{3b}$ (§2, p. 6): almost surely the run enters a bottom SCC (BSCC) $B$ of $\mathcal{T}_{3b}$, and $F := B \cap (\mathcal{A}_{3b} \times M)$ is finite and nonempty. We claim every BSCC $B$ of $\mathcal{T}_{3b}$ satisfies $\mathbb{P}(\text{1-Parity} \mid \text{enter } B) = 0$:
- If $B$ contains no state with control state $b_1$, then every state in $B$ has color in $\{0, 2\}$ (both even), so $\text{1-Parity}$ fails surely inside $B$.
- Otherwise, $B$ contains some $((b_1, 1^r, 1), \eta)$. Because $\mathcal{G}_{3b}$ is sink-free and bipartite, every state in $B$ has a predecessor in $B$ (pick a successor $y \in B$; strong connectivity gives a path $y \to^* x$ in $B$). Thus there is a predecessor $((b_1, 1^{r'}, 0), \eta_0) \in B$ with $r' \ge r$ and $\eta = \mu((b_1, 1^{r'}, 0), \eta_0)$. Since $\varepsilon \preccurlyeq 1^{r'}$, we have $P((b_1, 1^{r'}, 0), (b_1, \varepsilon, 1)) = \lambda^{r'} > 0$. Because the memory update $\mu$ depends only on the source pair $((b_1, 1^{r'}, 0), \eta_0)$ (§2, p. 5), the edge $((b_1, 1^{r'}, 0), \eta_0) \leadsto ((b_1, \varepsilon, 1), \eta)$ lies in $\mathcal{T}_{3b}$, so $((b_1, \varepsilon, 1), \eta) \in B$ (as $B$ is a BSCC). At $(b_1, \varepsilon, 1)$, $c?1$ is disabled, so the unique enabled transition is $b_1 \xrightarrow{\mathrm{nop}} b_2$, giving a target state $v_2 := ((b_2, \varepsilon, 0), \mu((b_1, \varepsilon, 1), \eta)) \in B$ of color $2$. For each $u \in F$, strong connectivity of $B$ gives a finite path in $B$ from $u$ to $v_2$ of length $L_u \ge 0$ and probability $p_u > 0$. Put $L_* := \max_{u \in F} L_u$ and $p_* := \min_{u \in F} p_u > 0$ (well-defined since $F$ is finite and nonempty). Define stopping times $\tau_1 < \tau_2 < \cdots$ inductively: $\tau_1$ is the first visit to $F$ after entering $B$, and $\tau_{r+1}$ is the first visit to $F$ at time $\ge \tau_r + L_*$. Since $F$ is visited infinitely often a.s. after entering $B$, all $\tau_r$ are finite a.s.; conditioned on $\tau_r$, the probability of visiting $v_2$ during $[\tau_r, \tau_r + L_*]$ is at least $p_* > 0$ uniformly. Hence for any $N_0 \ge 1$ and $K \ge 1$, the probability of avoiding $v_2$ during all rounds $r = N_0, \dots, N_0 + K - 1$ is at most $(1 - p_*)^K \to 0$ as $K \to \infty$. Thus $v_2$ (color $2$, the maximum color in $\mathcal{G}_{3b}$) is visited infinitely often a.s., so $\text{1-Parity}$ fails a.s. on $B$.

Since there are countably many BSCCs (as $\mathcal{T}_{3b}$ is countable), $\mathbb{P}(\text{1-Parity} \mid \text{hit } ((b_0, \varepsilon, 1), \nu''')) = 0$, whence $\mathbb{P}_{\mathcal{G}^*, u_0, f_1}(\text{1-Parity}) \le 1 - p_0 < 1$.

**(3)** Define $f_1^\infty \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G}^*)$ from $u_0 = (p, \varepsilon, 1)$ (or any $(p, 1^{m_0}, 1)$):
- At $p$, take $p \xrightarrow{\mathrm{nop}} q$.
- At $q$, take $q \xrightarrow{c?1} w$ if the channel is nonempty (winning surely in $w$), or $q \xrightarrow{\mathrm{nop}} b_0$ if empty.
- Upon entering $b_0$ for the $i$-th time ($i = 1, 2, \dots$), execute $b_0 \xrightarrow{c!1} b_0$ while $|c| < i$, and execute $b_0 \xrightarrow{\mathrm{nop}} b_1$ once $|c| \ge i$.
- At $b_1$, execute $b_1 \xrightarrow{c?1} b_0$ if $|c| \ge 1$, or $b_1 \xrightarrow{\mathrm{nop}} b_2$ if $|c| = 0$.
- At $b_2$, execute $b_2 \xrightarrow{\mathrm{nop}} b_0$.

If the run enters $w$, it wins surely. Otherwise it enters $b_0$ (round $i = 1$). On each round $i \ge 1$, by Lemma 1 the run hits $\{(b_0, 1^m, 1) : m \ge i\}$ with probability $1$ and moves to $(b_1, 1^m, 0)$ with $m \ge i$, visiting color $1$. The random loss step empties the channel with probability $\lambda^m \le \lambda^i$; only on that event does the run visit $b_2$ (color $2$) before returning to $b_0$ for round $i + 1$. Since $\sum_{i=1}^\infty \lambda^i = \frac{\lambda}{1 - \lambda} < \infty$, the first Borel–Cantelli lemma implies $\mathbb{P}(b_2 \text{ visited i.o.}) = 0$, while $b_1$ (color $1$) is visited in every round $i$ (hence i.o. a.s.). Therefore $\mathbb{P}_{\mathcal{G}^*, u_0, f_1^\infty}(\text{1-Parity}) = 1$. $\blacksquare$

---

## 5. Remark on Non-Absorbing Components (`Figure 3(A)`)

In Theorem 1, $w$ is an absorbing state of color $1$, which is a valid SG-LCS parity objective (equivalent to reachability $\Diamond w$). By contrast, in a single-component game like `Figure 3(A)` where every run visiting color $1$ must return to $p$ with empty/bounded channel, no memoryless strategy can win even with positive probability: for any fixed $f_1 \in \mathcal{F}^1_\emptyset$ with $f_1(p, 1^k, 1) = (q, 1^k, 0)$ for some minimal $k$, the run hits $k$ before exiting and loses all $k$ messages with probability $\lambda^k > 0$ on every attempt, so it returns to $r$ only finitely often a.s. (and if no such $k$ exists, it stays in $p$ forever).
