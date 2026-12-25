# Proof: Sub-Exponential-State `mp2s`-Automata Solve $\mathrm{Disj}_n$ with $o(\sqrt{n})$ Forward Heads

**Source:** Nicole Schweikardt, *"Lower Bounds for Multi-Pass Processing of Multiple Data Streams"*, *STACS 2009*, *LIPIcs* Vol. 3, pp. 51–62 (`doi:10.4230/LIPIcs.STACS.2009.1857`; `arXiv:0902.1605`, CC-BY-ND 3.0).

**Open question (§5, p. 59):**
> *"Are $\sqrt{n}$ heads really necessary for solving the set disjointness problem when only a sub-exponential number of states are available?"*

**Answer:** **NO.** We prove that for every integer $n \ge 2$ and every integer $1 \le k_f \le \lceil\sqrt{n}\rceil$, there is an explicit deterministic forward-only `mp2s`-automaton with parameters $(\mathbb{D}_n, m, k_f, 0)$ solving $\mathrm{Disj}_n$ with $m \le n + 2s \sum_{j=0}^{b} \binom{2n}{j}$, where $b \le \lfloor (n-1)/k_f \rfloor$. Consequently, **every** unbounded head count $k_f(n) = \omega(1)$ with $k_f(n) \le \lceil\sqrt{n}\rceil$ solves $\mathrm{Disj}_n$ with strictly sub-exponential state count $m = 2^{o(n)}$; moreover, for every constant $\alpha \in (0, 1/2)$, setting $k_f(n) = \lceil n^\alpha \rceil$ gives $m = 2^{O(n^{1-\alpha} \lg n)}$.

> **Scope note on "sub-exponential".** Under the standard complexity-theoretic meaning $m = 2^{o(n)}$ — and even under the stronger polynomial-exponent meaning $m = 2^{n^{1-\varepsilon}}$ for any fixed $\varepsilon \in (0, 1/2)$ — the answer is unconditionally **NO**. For the strictly smaller regime $m = 2^{o(\sqrt{n})}$ (including $m = 2^{n^{1/3}}$ from Remark 4.4 and $m = \mathrm{poly}(n)$), the question of whether $k_f = o(\sqrt{n})$ forward heads suffice remains open; our construction hits $\lg m = O(c\sqrt{n}\lg n)$ at $k_f = \lceil\sqrt{n}/c\rceil$.

---

## 1. Model and Problem Definitions (Schweikardt §2–§4)

For integer $n \ge 2$, $\mathbb{D}_n := \{a_1, b_1, \dots, a_n, b_n\}$ has $|\mathbb{D}_n| = 2n$. In $\mathrm{Disj}_n$, the input consists of two streams $\vec{S} = s_1 \cdots s_n \in \mathbb{D}_n^n$ and $\vec{T} = t_1 \cdots t_n \in \mathbb{D}_n^n$ (arbitrary symbols, duplicates allowed). The automaton must accept iff $\{s_1, \dots, s_n\} \cap \{t_1, \dots, t_n\} = \emptyset$.

A forward-only `mp2s`-automaton $\mathcal{A}$ with parameters $(\mathbb{D}_n, m, k_f, 0)$ (so $k = 2k_f$ total heads and $k_b = 0$) consists of:
- a finite state set $Q$ of size $|Q| = m \ge 2$,
- a start state $q_0 \in Q$ and an accepting subset $F \subseteq Q$,
- $k_f$ forward heads $h_{S,1}, \dots, h_{S,k_f}$ on $\vec{S}$ and $k_f$ forward heads $h_{T,1}, \dots, h_{T,k_f}$ on $\vec{T}$, all initialized at position $1$,
- a deterministic transition function
  $$\delta : Q \times (\mathbb{D}_n \cup \{\mathrm{end}\})^{2k_f} \longrightarrow Q \times \{\mathrm{advance}, \mathrm{stay}\}^{2k_f}.$$

Each head marked `advance` moves one step to the right (from position $n$, it moves to $\mathrm{end}$, which reads $\mathrm{end}$ thereafter; we always set `stay` for heads already reading $\mathrm{end}$). The computation halts as soon as all $2k_f$ heads read $\mathrm{end}$, and accepts iff the current state belongs to $F$.

Throughout, $\lg$ denotes $\log_2$ and $\ln$ denotes the natural logarithm.

---

## 2. Main Theorem

**Theorem 1.** *Let $n \ge 2$ and $1 \le k_f \le \lceil\sqrt{n}\rceil$ be integers. Define*
$$q := \lceil n / k_f \rceil, \qquad s := \lceil q / k_f \rceil, \qquad b := k_f (s - 1).$$
*Then:*
1. *(Parameter bounds)* $1 \le s \le q \le n$, $(k_f - 1) q \le n - 1$, and $0 \le b \le q - 1 = \lfloor (n - 1) / k_f \rfloor$.
2. *(Exact automaton)* *There exists a deterministic forward-only `mp2s`-automaton $\mathcal{A}_{n,k_f}$ with parameters $(\mathbb{D}_n, m, k_f, 0)$ that halts on every input $(\vec{S}, \vec{T}) \in \mathbb{D}_n^n \times \mathbb{D}_n^n$ in at most $(k_f - 1)q + k_f(n + s) + n$ steps, solves $\mathrm{Disj}_n$, and has exact state count*
   $$m = (k_f - 1) q + 1 + 2 \sum_{t=0}^{s-1} \sum_{j=0}^{\min(k_f t,\, 2n)} \binom{2n}{j}.$$
3. *(Upper bound on $m$)* *In particular, $m \le n + 2s \sum_{j=0}^{b} \binom{2n}{j}$. When $k_f = \lceil\sqrt{n}\rceil$, we have $s = 1$, $b = 0$, and $m \le n + 2$, recovering Proposition 4.2 of Schweikardt (2009).*

### Proof of Part 1 (Parameter bounds)

Since $1 \le k_f \le n$, we have $1 \le q = \lceil n / k_f \rceil \le n$, and similarly $1 \le s = \lceil q / k_f \rceil \le q \le n$.

For $(k_f - 1) q \le n - 1$:
- If $k_f = 1$, then $(k_f - 1) q = 0 \le n - 1$.
- If $k_f \ge 2$, recall that $q = \lceil n / k_f \rceil$ gives $q - 1 < n / k_f$, hence $k_f(q - 1) \le n - 1$ (both sides are integers).
  - *Case $q \ge k_f$:* $(k_f - 1) q = k_f(q - 1) + (k_f - q) \le (n - 1) + 0 = n - 1$.
  - *Case $q < k_f$:* $q \le k_f - 1$. Because $k_f \le \lceil\sqrt{n}\rceil$, we have $k_f - 1 < \sqrt{n}$, so $(k_f - 1)^2 < n$, hence $(k_f - 1) q \le (k_f - 1)^2 \le n - 1$.

For $b \le q - 1 = \lfloor (n - 1) / k_f \rfloor$:
- Since $s = \lceil q / k_f \rceil$, we have $s - 1 < q / k_f$, so $b = k_f(s - 1) < q$, and by integrality $b \le q - 1$.
- Also $q = \lceil n / k_f \rceil$ implies $q - 1 < n / k_f \le q$, so $k_f(q - 1) \le n - 1 < k_f q$, i.e., $q - 1 = \lfloor (n - 1) / k_f \rfloor$.
- Finally, $s \ge 1$ gives $b \ge 0$. $\square$

---

### Construction of $\mathcal{A}_{n, k_f}$

#### State space $Q$, start state $q_0$, accepting set $F$

Define the disjoint union $Q := Q_1 \sqcup Q_2 \sqcup \{q_{\mathrm{rej}}\}$, where:
- $Q_1 := \{ (\mathrm{p1}, \mathrm{pos}) : 1 \le \mathrm{pos} \le (k_f - 1) q \}$ (empty when $k_f = 1$), of size $(k_f - 1) q$;
- $Q_2 := \{ (\mathrm{p2}, p, t, B) : p \in \{0, 1\},\; 0 \le t \le s - 1,\; B \subseteq \mathbb{D}_n,\; |B| \le k_f t \}$, of size $2 \sum_{t=0}^{s-1} \sum_{j=0}^{\min(k_f t,\, 2n)} \binom{2n}{j}$;
- $q_{\mathrm{rej}}$ is a single rejecting sink state.

Hence
$$|Q| = (k_f - 1) q + 1 + 2 \sum_{t=0}^{s-1} \sum_{j=0}^{\min(k_f t,\, 2n)} \binom{2n}{j}.$$
Note that when $s = 1$, $Q_2 = \{(\mathrm{p2}, 0, 0, \emptyset), (\mathrm{p2}, 1, 0, \emptyset)\}$ has size $2$, so $|Q| = (k_f - 1)q + 3 \le n + 2$. For general $s$, every $t \in \{0, \dots, s-1\}$ satisfies $k_f t \le k_f(s - 1) = b$, so $|Q_2| \le 2s \sum_{j=0}^{b} \binom{2n}{j}$, and $(k_f - 1)q + 1 \le n$, giving $m \le n + 2s \sum_{j=0}^{b} \binom{2n}{j}$.

The start state is $q_0 := (\mathrm{p1}, 1)$ if $k_f \ge 2$, and $q_0 := (\mathrm{p2}, 0, 0, \emptyset)$ if $k_f = 1$.
The accepting set is $F := Q \setminus \{q_{\mathrm{rej}}\}$.

#### Helper notation for a transition input

Given current head symbols $(x_1, \dots, x_{k_f}, y_1, \dots, y_{k_f}) \in (\mathbb{D}_n \cup \{\mathrm{end}\})^{2k_f}$ (where $x_i$ is read by $h_{S,i}$ and $y_l$ is read by $h_{T,l}$):
- Let $S_{\mathrm{vis}} := \{ x_i : 1 \le i \le k_f,\; x_i \ne \mathrm{end} \}$ be the set of data items currently under non-$\mathrm{end}$ heads on $\vec{S}$.
- Let $e_T := |\{ l \in \{1, \dots, k_f\} : y_l = \mathrm{end} \}|$ and $r_{\mathrm{obs}} := e_T + 1 \in \{1, \dots, k_f + 1\}$.
- Define `adv_all_S` to mark `advance` for every $h_{S,i}$ with $x_i \ne \mathrm{end}$, and `stay` for all other heads.
- Define `adv_all` to mark `advance` for every head (on $\vec{S}$ or $\vec{T}$) not reading $\mathrm{end}$, and `stay` for heads reading $\mathrm{end}$.

#### Transition function $\delta$

Every unlisted edge case below defaults to staying in the same state and executing `adv_all` (ensuring $\delta$ is total on all of $Q \times (\mathbb{D}_n \cup \{\mathrm{end}\})^{2k_f}$ and always halts). On valid inputs from $\mathbb{D}_n^n \times \mathbb{D}_n^n$, only the primary branches below are ever executed.

1. **Sink state $q_{\mathrm{rej}}$:** Stay in $q_{\mathrm{rej}}$ and execute `adv_all`.

2. **Phase 1 — state $(\mathrm{p1}, \mathrm{pos}) \in Q_1$ (only when $k_f \ge 2$):**
   Let $i := \lfloor (\mathrm{pos} - 1) / q \rfloor + 1 \in \{1, \dots, k_f - 1\}$.
   - If $x_{k_f} = \mathrm{end}$ (unreachable on valid inputs since $(k_f - 1)q \le n - 1$), go to $(\mathrm{p2}, 0, 0, \emptyset)$ and execute `stay` on all heads.
   - Otherwise, mark `advance` on every $h_{S, j}$ with $j \in \{i + 1, \dots, k_f\}$ and $x_j \ne \mathrm{end}$, and `stay` on all other heads (including $h_{S, 1}, \dots, h_{S, i}$ and all $h_{T, l}$).
   - If $\mathrm{pos} < (k_f - 1) q$, transition to $(\mathrm{p1}, \mathrm{pos} + 1)$; if $\mathrm{pos} = (k_f - 1) q$, transition to $(\mathrm{p2}, 0, 0, \emptyset)$.

3. **Phase 2 — state $(\mathrm{p2}, p, t, B) \in Q_2$:**
   - **Branch 2T (all $\vec{T}$-heads finished: $r_{\mathrm{obs}} = k_f + 1$):**
     Stay in $(\mathrm{p2}, p, t, B)$ and execute `adv_all_S`.
   - **Branch 2A (round rollover: $r_{\mathrm{obs}} \le k_f$ and $(r_{\mathrm{obs}} - 1) \bmod 2 \ne p$):**
     Transition to $(\mathrm{p2}, 1 - p, 0, \emptyset)$ and execute `adv_all_S`.
   - **Branch 2B (buffering: $r_{\mathrm{obs}} \le k_f$, $(r_{\mathrm{obs}} - 1) \bmod 2 = p$, and $t < s - 1$):**
     Set $B' := B \cup S_{\mathrm{vis}}$. Since $|B| \le k_f t$ and $|S_{\mathrm{vis}}| \le k_f$, we have $|B'| \le k_f (t + 1)$, so $(\mathrm{p2}, p, t + 1, B') \in Q_2$. Transition to $(\mathrm{p2}, p, t + 1, B')$ and execute `adv_all_S`.
   - **Branch 2C (scanning: $r_{\mathrm{obs}} \le k_f$, $(r_{\mathrm{obs}} - 1) \bmod 2 = p$, and $t = s - 1$):**
     Let $l^* \in \{1, \dots, k_f\}$ be the least index such that $y_{l^*} \ne \mathrm{end}$ (exists since $r_{\mathrm{obs}} \le k_f$).
     - If $y_{l^*} \in B \cup S_{\mathrm{vis}}$, transition to $q_{\mathrm{rej}}$ and execute `adv_all`.
     - Otherwise, stay in $(\mathrm{p2}, p, s - 1, B)$, mark `advance` on $h_{T, l^*}$ only, and `stay` on all other heads.

*(Parity note: the single bit $p \in \{0, 1\}$ resolves the boundary when $h_{T, r}$ advances from $t_n$ to $\mathrm{end}$. Because $r_{\mathrm{obs}}$ jumps from $r$ to $r + 1$ on that single step, $(r_{\mathrm{obs}} - 1) \bmod 2$ flips relative to $p$, uniquely triggering Branch 2A exactly once to advance all remaining $\vec{S}$-heads and reset $(t, B) := (0, \emptyset)$ for round $r + 1$. This works uniformly for $s = 1$ as well as $s \ge 2$.)*

---

### Proof of Part 2 (Correctness and Termination)

Fix any valid input $(\vec{S}, \vec{T}) \in \mathbb{D}_n^n \times \mathbb{D}_n^n$. Identify the position $\mathrm{end}$ with the integer $n + 1$.

**Claim 1 (End of Phase 1).** *Upon first entering $Q_2$, the automaton is in state $(\mathrm{p2}, 0, 0, \emptyset)$ after exactly $(k_f - 1) q$ steps; every head $h_{T, l}$ ($1 \le l \le k_f$) is at position $1$; and every head $h_{S, i}$ ($1 \le i \le k_f$) is at position $(i - 1) q + 1 \in \{1, \dots, n\}$.*

*Proof of Claim 1.* If $k_f = 1$, this holds immediately at step $0$. Suppose $k_f \ge 2$. By induction on $\mathrm{pos} \in \{1, \dots, (k_f - 1) q\}$, immediately before executing the transition from $(\mathrm{p1}, \mathrm{pos})$ (at step $\mathrm{pos} - 1$), letting $i = \lfloor (\mathrm{pos} - 1)/q \rfloor + 1$:
- for $1 \le j \le i$, $h_{S, j}$ is at position $(j - 1) q + 1$;
- for $i + 1 \le j \le k_f$, $h_{S, j}$ is at position $\mathrm{pos} \le (k_f - 1) q \le n - 1$ (so $x_{k_f} \ne \mathrm{end}$);
- all $h_{T, l}$ are at position $1$.

The base case $\mathrm{pos} = 1$ ($i = 1$) is the initial configuration (where $h_{S, 1}$ is at $(1 - 1)q + 1 = 1$ and $h_{S, 2}, \dots, h_{S, k_f}$ are at $\mathrm{pos} = 1$). In the step from $\mathrm{pos} < (k_f - 1) q$ to $\mathrm{pos} + 1$, heads $h_{S, 1}, \dots, h_{S, i}$ stay at $(j - 1) q + 1$, while heads $h_{S, i+1}, \dots, h_{S, k_f}$ advance from $\mathrm{pos}$ to $\mathrm{pos} + 1$. Letting $i' = \lfloor \mathrm{pos} / q \rfloor + 1$:
- if $q \nmid \mathrm{pos}$, then $i' = i$, preserving both bullets immediately;
- if $q \mid \mathrm{pos}$, then $\mathrm{pos} = i q$ and $i' = i + 1$, so head $h_{S, i+1}$ has just arrived at $\mathrm{pos} + 1 = i q + 1 = (i' - 1) q + 1$; hence $h_{S, 1}, \dots, h_{S, i'}$ sit at $(j - 1) q + 1$ and $h_{S, i'+1}, \dots, h_{S, k_f}$ sit at $\mathrm{pos} + 1$.

At $\mathrm{pos} = (k_f - 1) q$ (where $i = k_f - 1$), only $h_{S, k_f}$ advances, from $(k_f - 1) q$ to $(k_f - 1) q + 1 \le n$ (by Part 1), and the state becomes $(\mathrm{p2}, 0, 0, \emptyset)$. All $h_{T, l}$ remain at $1$. $\square$

For each round $r \in \{1, \dots, k_f\}$, define the set of symbols of $\vec{S}$ assigned to round $r$:
$$S_r := \bigl\{\, s_{(i-1)q + (r-1)s + j + 1} \;:\; 1 \le i \le k_f,\; 0 \le j \le s - 1,\; (i-1)q + (r-1)s + j + 1 \le n \,\bigr\}.$$

**Claim 2 (Round invariant).** *For each $r \in \{1, \dots, k_f\}$, define the round-$r$ entry configuration $C_r$ by:*
- *state is $(\mathrm{p2}, (r - 1) \bmod 2, 0, \emptyset)$,*
- *for $1 \le l < r$, $h_{T, l}$ is at $n + 1$ ($\mathrm{end}$); for $r \le l \le k_f$, $h_{T, l}$ is at $1$,*
- *for $1 \le i \le k_f$, $h_{S, i}$ is at $\min\bigl((i - 1)q + (r - 1)s + 1,\; n + 1\bigr)$.*

*Starting from $C_r$, the automaton executes exactly $(s - 1)$ steps of Branch 2B and then either:*
- *(i) if $S_r \cap \{t_1, \dots, t_n\} \ne \emptyset$, enters $q_{\mathrm{rej}}$ within at most $n$ steps of Branch 2C, and then stays in $q_{\mathrm{rej}}$ advancing all non-$\mathrm{end}$ heads until halting and rejecting;*
- *(ii) if $S_r \cap \{t_1, \dots, t_n\} = \emptyset$, executes exactly $n$ steps of Branch 2C (moving $h_{T, r}$ to $\mathrm{end}$), and then:*
  - *if $r < k_f$, executes $1$ step of Branch 2A and arrives at configuration $C_{r+1}$;*
  - *if $r = k_f$, reaches $r_{\mathrm{obs}} = k_f + 1$ and executes at most $n$ steps of Branch 2T (advancing all remaining non-$\mathrm{end}$ $\vec{S}$-heads to $\mathrm{end}$), halting in a state of $F$ and accepting.*

*Proof of Claim 2.* In $C_r$, we have $e_T = r - 1$, so $r_{\mathrm{obs}} = r \le k_f$ and $(r_{\mathrm{obs}} - 1) \bmod 2 = (r - 1) \bmod 2 = p$.

*Buffering phase (Branch 2B).* By induction on $t \in \{0, 1, \dots, s - 1\}$, after $t$ transitions from $C_r$, the state is $(\mathrm{p2}, (r-1) \bmod 2, t, B_t)$ where
$$B_t = \bigl\{\, s_{(i-1)q + (r-1)s + j + 1} : 1 \le i \le k_f,\; 0 \le j < t,\; (i-1)q + (r-1)s + j + 1 \le n \,\bigr\},$$
every $h_{T, l}$ is unchanged (so $r_{\mathrm{obs}} = r$ still holds), and every $h_{S, i}$ is at $\min\bigl((i-1)q + (r-1)s + t + 1,\, n + 1\bigr)$. The base case $t = 0$ is $C_r$ ($B_0 = \emptyset$). For $t < s - 1$, Branch 2B applies, sets $B_{t+1} = B_t \cup S_{\mathrm{vis}}$ (adding precisely those $s_{(i-1)q + (r-1)s + t + 1}$ with $(i-1)q + (r-1)s + t + 1 \le n$), advances every non-$\mathrm{end}$ $h_{S, i}$ by $1$ (keeping heads at $n+1$ stationary), and leaves all $\vec{T}$-heads stationary.

*Scanning phase (Branch 2C).* At $t = s - 1$, all $\vec{S}$-heads sit at $\min\bigl((i-1)q + (r-1)s + s,\, n + 1\bigr)$, so
$$B_{s-1} \cup S_{\mathrm{vis}} = S_r.$$
Also $r_{\mathrm{obs}} = r \le k_f$, $(r_{\mathrm{obs}} - 1) \bmod 2 = p$, and the least index $l^*$ with $y_{l^*} \ne \mathrm{end}$ is exactly $l^* = r$. While $h_{T, r}$ moves through positions $u = 1, 2, \dots, n$, neither the state (until $q_{\mathrm{rej}}$) nor any $\vec{S}$-head nor any $h_{T, l}$ ($l \ne r$) moves, so $l^* = r$ and $B_{s-1} \cup S_{\mathrm{vis}} = S_r$ remain invariant throughout.
- If $S_r \cap \{t_1, \dots, t_n\} \ne \emptyset$, let $u_0 \in \{1, \dots, n\}$ be the least index with $t_{u_0} \in S_r$. After $u_0 - 1$ non-rejecting Branch 2C steps, $h_{T, r}$ sits at $u_0$, reads $y_r = t_{u_0} \in B_{s-1} \cup S_{\mathrm{vis}}$, transitions to $q_{\mathrm{rej}}$, and advances all non-$\mathrm{end}$ heads. Thereafter, $q_{\mathrm{rej}}$ advances all non-$\mathrm{end}$ heads until all $2k_f$ heads reach $n + 1$, halting in $q_{\mathrm{rej}} \notin F$ (reject). Notice that at the moment $q_{\mathrm{rej}}$ is entered, $h_{T, r}$ is at $u_0 \le n$, so the computation has not halted early.
- If $S_r \cap \{t_1, \dots, t_n\} = \emptyset$, then for all $u = 1, \dots, n$, $t_u \notin S_r$, so Branch 2C executes $n$ times, advancing $h_{T, r}$ from $1$ to $n + 1$ ($\mathrm{end}$) while leaving all other heads and the state $(\mathrm{p2}, (r-1)\bmod 2, s - 1, B_{s-1})$ unchanged.
  - If $r < k_f$: now $h_{T, 1}, \dots, h_{T, r}$ are at $n + 1$ and $h_{T, r+1}, \dots, h_{T, k_f}$ are at $1$, so $r_{\mathrm{obs}} = r + 1 \le k_f$ and $(r_{\mathrm{obs}} - 1) \bmod 2 = r \bmod 2 \ne (r - 1) \bmod 2 = p$. Branch 2A fires, resetting the state to $(\mathrm{p2}, r \bmod 2, 0, \emptyset)$ and advancing each non-$\mathrm{end}$ $h_{S, i}$ from $\min((i-1)q + rs, n+1)$ to $\min((i-1)q + rs + 1, n+1)$, while keeping all $\vec{T}$-heads stationary. This is exactly $C_{r+1}$.
  - If $r = k_f$: now all $h_{T, l}$ are at $n + 1$, so $r_{\mathrm{obs}} = k_f + 1$. Branch 2T fires repeatedly, keeping state $(\mathrm{p2}, (k_f - 1)\bmod 2, s - 1, B_{s-1}) \in F$ and advancing all non-$\mathrm{end}$ $\vec{S}$-heads by $1$ per step until all reach $n + 1$ (at most $n$ steps), halting in $F$ (accept). $\square$

**Claim 3 (Complete coverage of $\vec{S}$).** $\bigcup_{r=1}^{k_f} S_r = \{s_1, \dots, s_n\}$.

*Proof of Claim 3.* The inclusion $\subseteq$ is immediate from the condition $(i-1)q + (r-1)s + j + 1 \le n$. Conversely, let $u \in \{1, \dots, n\}$. Since $k_f q \ge n$, Euclidean division of $u - 1 \in \{0, \dots, n - 1\}$ by $q$ yields $u - 1 = (i - 1) q + v$ with $1 \le i \le k_f$ and $0 \le v \le q - 1$. Since $k_f s \ge q$, Euclidean division of $v \in \{0, \dots, q - 1\}$ by $s$ yields $v = (r - 1) s + j$ with $1 \le r \le k_f$ and $0 \le j \le s - 1$. Then $u = (i - 1)q + (r - 1)s + j + 1 \le n$, so $s_u \in S_r$. $\square$

Combining Claims 1, 2, and 3:
- If $\{s_1, \dots, s_n\} \cap \{t_1, \dots, t_n\} \ne \emptyset$, then by Claim 3 there is a least $r \in \{1, \dots, k_f\}$ with $S_r \cap \{t_1, \dots, t_n\} \ne \emptyset$. By induction using Claim 2(ii), the automaton reaches $C_r$, and by Claim 2(i) it enters $q_{\mathrm{rej}}$, halts, and rejects.
- If $\{s_1, \dots, s_n\} \cap \{t_1, \dots, t_n\} = \emptyset$, then by induction using Claim 2(ii), the automaton passes through $C_1, C_2, \dots, C_{k_f}$, halts in $F$, and accepts.

*Total step count:*
- Accepting runs: $(k_f - 1)q$ (Phase 1) $+ k_f (s - 1)$ (Branch 2B) $+ k_f n$ (Branch 2C) $+ (k_f - 1)$ (Branch 2A) $+ \le n$ (Branch 2T) $\le (k_f - 1)q + k_f(n + s) + n$.
- Rejecting runs at round $r$: $(k_f - 1)q + r(s - 1) + (r - 1)(n + 1) + u_0$ steps to enter $q_{\mathrm{rej}}$. Because the rejecting transition itself executes `adv_all`, every head (on both $\vec{S}$ and $\vec{T}$, including untouched heads $h_{T, r+1}, \dots, h_{T, k_f}$) is at position $\ge 2$ upon entering $q_{\mathrm{rej}}$, so at most $(n + 1) - 2 = n - 1$ additional steps occur in $q_{\mathrm{rej}}$. The total step count is therefore at most
  $$(k_f - 1)q + r(s - 1) + (r - 1)(n + 1) + u_0 + (n - 1) \le (k_f - 1)q + k_f(n + s) + n - 2 < (k_f - 1)q + k_f(n + s) + n.$$

Finally, for $k_f = \lceil\sqrt{n}\rceil$, we have $k_f^2 \ge n$, so $n / k_f \le k_f$, and since $k_f$ is an integer, $q = \lceil n / k_f \rceil \le k_f$. Therefore $s = \lceil q / k_f \rceil = 1$, $b = 0$, and $m = (k_f - 1) q + 3 \le n + 2$ by Part 1. This completes the proof of Theorem 1. $\square$

---

## 3. Resolution of the Open Question (Sub-Exponential States with $o(\sqrt{n})$ Heads)

**Lemma 2 (Binomial sum bound).** *For all integers $n \ge 2$ and $2 \le k_f \le \lceil\sqrt{n}\rceil$, letting $b = k_f(s - 1)$, the state count $m$ of $\mathcal{A}_{n, k_f}$ satisfies*
$$m \le 3n \cdot (2 e k_f)^{n / k_f}, \qquad \text{and hence} \qquad \lg m \le \lg(3n) + \frac{n}{k_f} \lg(2 e k_f).$$

*Proof.* If $b = 0$ ($s = 1$), then $m \le n + 2 \le 3n \le 3n \cdot (2 e k_f)^{n / k_f}$ trivially.

Suppose $b \ge 1$. Let $N := 2n$. By Theorem 1(1) and $k_f \ge 2$, we have
$$0 < b \le \frac{n - 1}{k_f} < \frac{n}{k_f} \le \frac{n}{2} < N.$$
Since $0 < b / N < 1$, for every $j \in \{0, \dots, b\}$ we have $(b / N)^j \ge (b / N)^b$. Applying the binomial theorem and $1 + x \le e^x$:
$$\sum_{j=0}^{b} \binom{N}{j} \le \left(\frac{N}{b}\right)^b \sum_{j=0}^{b} \binom{N}{j} \left(\frac{b}{N}\right)^j \le \left(\frac{N}{b}\right)^b \left(1 + \frac{b}{N}\right)^N \le \left(\frac{N}{b}\right)^b e^b = \left(\frac{e N}{b}\right)^b.$$
Consider $f(x) := x \ln(e N / x)$ for $x \in (0, N)$. Its derivative is $f'(x) = \ln(e N / x) - 1 = \ln(N / x) > 0$, so $f$ is strictly increasing on $(0, N)$. Since $0 < b < n / k_f < N$, we obtain $f(b) < f(n / k_f)$, and exponentiating yields
$$\sum_{j=0}^{b} \binom{2n}{j} \le \left(\frac{e \cdot 2n}{n / k_f}\right)^{n / k_f} = (2 e k_f)^{n / k_f}.$$
Finally, by Theorem 1(3) and $s \le n$,
$$m \le n + 2s \sum_{j=0}^{b} \binom{2n}{j} \le n + 2n (2 e k_f)^{n / k_f} \le 3n (2 e k_f)^{n / k_f},$$
and taking $\lg$ yields $\lg m \le \lg(3n) + \frac{n}{k_f} \lg(2 e k_f)$. $\square$

**Corollary 3 (Negative answer to §5, p. 59).**
1. *(Every unbounded $k_f(n) = \omega(1)$ gives $m = 2^{o(n)}$)* For any function $k_f : \mathbb{N}_{\ge 2} \to \mathbb{N}$ satisfying $k_f(n) \to \infty$ and $2 \le k_f(n) \le \lceil\sqrt{n}\rceil$ for all sufficiently large $n$ — e.g., $k_f(n) = \lceil \lg \lg n \rceil$ or $k_f(n) = \lceil (\lg n)^2 \rceil$ — Lemma 2 gives
   $$\frac{\lg m(n)}{n} \le \frac{\lg(3n)}{n} + \frac{\lg(2 e k_f(n))}{k_f(n)} \xrightarrow[n \to \infty]{} 0,$$
   so $m(n) = 2^{o(n)}$ while $k_f(n) = o(\sqrt{n})$ (for any $k_f(n) = o(\sqrt{n})$).
2. *(Polynomial-exponent sub-exponential states $m = 2^{n^{1-\varepsilon}}$)* For every constant $\alpha \in (0, 1/2)$, setting $k_f(n) := \lceil n^\alpha \rceil$ (which satisfies $2 \le k_f(n) \le \lceil\sqrt{n}\rceil$ for all $n \ge 2$) yields
   $$\lg m(n) \le \lg(3n) + n^{1 - \alpha} \lg\bigl(2 e (n^\alpha + 1)\bigr) = O(n^{1 - \alpha} \lg n).$$
   In particular, for every constant $\varepsilon \in (0, 1/2)$, choosing $\alpha := (\varepsilon + 1/2)/2$ gives $k_f(n) = o(\sqrt{n})$ forward heads and $m(n) = 2^{o(n^{1-\varepsilon})}$ states.

---

## 4. Consistency with Theorem 4.3 of Schweikardt (2009)

Theorem 4.3 rules out $(\mathbb{D}_n, m, k_f, 0)$ whenever, for $k = 2k_f$ and $v = k_f^2 + 1$,
$$k^2 v \lg(n + 1) + k v \lg m + v (1 + \lg v) \le n.$$
For our automaton with $k_f \ge 2$, the hypothesis of Theorem 4.3 is always violated:
- if $s = 1$ (i.e., $k_f^2 \ge n$), then already $v = k_f^2 + 1 > n$, so $v(1 + \lg v) > n$;
- if $s \ge 2$, then $s - 1 \ge s/2 \ge n / (2 k_f^2)$, so $b = k_f(s - 1) \ge n / (2 k_f)$ and $m \ge \binom{2n}{b} \ge (2n / b)^b \ge (2 k_f)^{n / (2 k_f)}$, giving $\lg m \ge \frac{n}{2 k_f} \lg(2 k_f) \ge \frac{n}{k_f}$ and hence $k v \lg m \ge 2(k_f^2 + 1) n \ge 10 n > n$.

(In fact we verify the strict violation explicitly in `verify.py` for all tested $(n, k_f)$.)

More broadly, our bound gives $\lg m = O\!\left(\frac{n}{k_f} \lg k_f\right)$ while Theorem 4.3 requires $\lg m = \Omega\!\left(\frac{n}{k_f^3}\right)$ (for $k_f \le (n/\lg n)^{1/4}$). For $m = 2^{n^{1/3}}$ (Remark 4.4), Theorem 4.3 forbids $k_f \le c n^{2/9}$ (Remark 4.4 cites $n^{1/5}$), whereas Corollary 3(2) achieves $m = 2^{O(n^{1-\alpha}\lg n)}$ down to $k_f = n^\alpha$ for every $\alpha \in (0, 1/2)$; the gap $m = 2^{o(\sqrt{n})}$ (e.g., $m = 2^{n^{1/3}}$ with $k_f$ between $\Theta(n^{2/9})$ and $o(\sqrt{n})$, or $m = \mathrm{poly}(n)$ with $k_f$ between $\Theta((n/\lg n)^{1/4})$ and $o(\sqrt{n})$) remains open.
