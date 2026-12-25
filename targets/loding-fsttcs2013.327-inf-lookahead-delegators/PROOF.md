# Proof: Undecidability of Lookahead Delegators for One-Counter and Pushdown Automata

## 1. Definitions and Statement (`FSTTCS.2013.327`, §2 & §6)

Let $\mathbb{N} := \{0, 1, 2, \dots\}$.

A **nondeterministic one-counter automaton (`1-CA`)** (realtime, i.e., $\varepsilon$-free, accepting by final state) is a tuple $\mathcal{A} = (Q_{\mathcal{A}}, \Gamma, \Delta, q_{\mathrm{init}}, F)$ where $Q_{\mathcal{A}}$ is a finite set of control states, $\Gamma$ is a finite input alphabet, $q_{\mathrm{init}} \in Q_{\mathcal{A}}$ is the initial state, $F \subseteq Q_{\mathcal{A}}$ is the set of accepting states, and
$$\Delta \subseteq Q_{\mathcal{A}} \times \Gamma \times \{Z, P\} \times Q_{\mathcal{A}} \times \{-1, 0, +1\}$$
is a finite transition relation (with no decrement from counter $0$, i.e., no tuple $(q, \sigma, Z, q', -1) \in \Delta$). A **configuration** is a pair $(q, c) \in Q_{\mathcal{A}} \times \mathbb{N}$. Writing $\mathrm{flag}(c) := Z$ if $c = 0$ and $\mathrm{flag}(c) := P$ if $c > 0$, a transition $(q, \sigma, \mathrm{flag}(c), q', u) \in \Delta$ steps $(q, c) \xrightarrow{\sigma} (q', c + u)$. A word $w = \sigma_1 \cdots \sigma_m \in \Gamma^*$ is **accepted** by $\mathcal{A}$ if there is a run $(q_{\mathrm{init}}, 0) = (p_0, c_0) \xrightarrow{\sigma_1} (p_1, c_1) \xrightarrow{\sigma_2} \cdots \xrightarrow{\sigma_m} (p_m, c_m)$ with $p_m \in F$. We say $\mathcal{A}$ is **deterministic (`D1CA`)** if for every $(q, \sigma, z) \in Q_{\mathcal{A}} \times \Gamma \times \{Z, P\}$ there is a unique $(q', u)$ with $(q, \sigma, z, q', u) \in \Delta$, and **total** (complete) if there is at least one. Every `1-CA` is in particular a realtime nondeterministic pushdown automaton (`NPDA`) with stack alphabet $\{\bot, I\}$ (empty counter encoded as bottom symbol $\bot$).

Extending Definition 1 of `FSTTCS.2013.327` (p. 329) to `1-CA` (where transitions inspect the zero-test flag $z \in \{Z, P\}$): for $k \in \mathbb{N}$, a **(control-state) $k$-lookahead delegator** for $\mathcal{A}$ is a function
$$f : Q_{\mathcal{A}} \times \{Z, P\} \times \Gamma\Gamma^{\le k} \to Q_{\mathcal{A}} \times \{-1, 0, +1\}$$
such that:
1. *(Consistency)* For every $q \in Q_{\mathcal{A}}$, $z \in \{Z, P\}$, $\sigma \in \Gamma$, and $u \in \Gamma^{\le k}$, if $f(q, z, \sigma u) = (q', \delta)$, then $(q, \sigma, z, q', \delta) \in \Delta$. (In our construction below, every reachable nondeterministic choice occurs at $(q_{\mathrm{init}}, Z, \diamond)$ with $\delta = 0$, so $f$ does not even need to inspect $z$ to break nondeterminism; the flag $z$ is included only so that deterministic `CHK` transitions can obey consistency.)
2. *(Acceptance preservation)* For every $w = \sigma_1 \cdots \sigma_m \in L(\mathcal{A})$, the unique run $(p_0, c_0) = (q_{\mathrm{init}}, 0)$, $(p_i, c_i) = (q_i', c_{i-1} + \delta_i)$ where $(q_i', \delta_i) = f(p_{i-1}, \mathrm{flag}(c_{i-1}), \sigma_i \cdots \sigma_{\min(m, i+k)})$ ($1 \le i \le m$), ends with $p_m \in F$.

*(For `NPDA`, the flag $z \in \{Z, P\}$ in the domain of a control-state delegator is replaced by the top-of-stack symbol $\gamma_0 \in \Gamma_{\mathrm{st}}$, matching standard `NPDA` transitions.)* A **(configuration-aware) $k$-lookahead delegator** is defined identically, except $f$ may additionally inspect the full current counter value $c \in \mathbb{N}$ (or, for `NPDA`, the full current stack contents $\gamma \in \Gamma_{\mathrm{st}}^*$). We say $\mathcal{A}$ has a **bounded-lookahead delegator** if it has a $k$-lookahead delegator for some $k \in \mathbb{N}$.

*(Note: Löding's February 2023 erratum to `FSTTCS.2013.327` affects only the finite-state NFA Lemma 3, Theorems 11 and 15, and Corollary 16; the present proof relies exclusively on Definition 1 and the §6 open question.)*

The three decision problems of `FSTTCS.2013.327` (§1, p. 328) are:
- **$k$-Delegator** (for fixed $k \in \mathbb{N}$): given $\mathcal{A}$, does $\mathcal{A}$ admit a $k$-delegator?
- **Delegator**: given $\mathcal{A}$ and $k \in \mathbb{N}$, does $\mathcal{A}$ admit a $k$-delegator?
- **Bounded-Delegator**: given $\mathcal{A}$, does $\mathcal{A}$ admit a bounded-lookahead delegator?

**Theorem 1.** For **both** one-counter automata (`1-CA`) and pushdown automata (`NPDA`)—and for **both** control-state and configuration-aware delegators—the problems **$k$-Delegator** (for every fixed $k \in \mathbb{N}$), **Delegator**, and **Bounded-Delegator** are all **undecidable** ($\Pi^0_1$-hard). In fact, this holds even when the input automaton is restricted to be **realtime ($\varepsilon$-free), total, with all states reachable from $q_{\mathrm{init}}$, ambiguity at most $2$, and a single nondeterministic choice** (occurring at $(q_{\mathrm{init}}, 0)$ with counter update $0$).

*(Note on `0`-delegators and `1-CA` ambiguity: Theorem 1 in particular shows that deciding whether a realtime `1-CA` or `NPDA` admits a deterministic sub-automaton recognizing the same language is undecidable.)*

## 2. Valid Halting Computations of 2-Counter Minsky Machines

A **deterministic 2-counter Minsky machine** is a tuple $M = (Q, q_0, q_{\mathrm{halt}}, \delta)$ with finite state set $Q$, initial state $q_0 \in Q$, halting state $q_{\mathrm{halt}} \in Q$, and a function $\delta$ assigning to each $q \in Q \setminus \{q_{\mathrm{halt}}\}$ one of:
- $\mathrm{inc}(i, q')$ ($i \in \{1, 2\}$, $q' \in Q$): increment counter $i$ by $1$ and move to $q'$;
- $\mathrm{decjz}(i, q_0', q_1')$ ($i \in \{1, 2\}$, $q_0', q_1' \in Q$): if counter $i$ is $0$, leave both counters unchanged and move to $q_0'$; otherwise decrement counter $i$ by $1$ and move to $q_1'$.

A configuration is $(q, a_1, a_2) \in Q \times \mathbb{N} \times \mathbb{N}$. $M$ **halts** if there exists a finite run $(q_0, 0, 0) = (r_0, a_{1,0}, a_{2,0}) \to \cdots \to (r_H, a_{1,H}, a_{2,H})$ ($H \ge 0$) with $r_t \neq q_{\mathrm{halt}}$ for all $0 \le t < H$ and $r_H = q_{\mathrm{halt}}$. Halting of deterministic 2-counter Minsky machines is $\Sigma^0_1$-complete (Minsky 1967), so non-halting is $\Pi^0_1$-complete (and undecidable).

Fix the alphabet $\Sigma := Q \cup \{1, \#\}$ (with $1, \# \notin Q$ distinct symbols). Encode a configuration $(q, a_1, a_2)$ as the word
$$\mathrm{enc}(q, a_1, a_2) := q\, 1^{2^{a_1} 3^{a_2}} \in Q \cdot 1^+.$$
Set $m_1 := 2$ and $m_2 := 3$. By unique prime factorization, for any $a_1, a_2 \in \mathbb{N}$ and $n = 2^{a_1} 3^{a_2} \ge 1$:
- $a_i > 0 \iff m_i \mid n$;
- incrementing counter $i$ maps $n \mapsto m_i n$;
- decrementing counter $i$ (when $m_i \mid n$) maps $n \mapsto n / m_i$;
- leaving both counters unchanged maps $n \mapsto n$.

Define the language of **valid halting computation encodings**:
$$\mathrm{VALC}(M) := \bigl\{c_0 \# c_1 \# \cdots \# c_H \# \in \Sigma^* : H \ge 0,\; c_0 = q_0 1,\; \forall t < H\;(r_t \neq q_{\mathrm{halt}} \wedge c_t \to_M c_{t+1}),\; r_H = q_{\mathrm{halt}}\bigr\},$$
where each $c_t = r_t 1^{n_t} \in Q \cdot 1^+$ and we write $r 1^n \to_M r' 1^{n'}$ (for $r \in Q \setminus \{q_{\mathrm{halt}}\}$, $r' \in Q$, $n, n' \ge 1$) to mean:
- if $\delta(r) = \mathrm{inc}(i, q')$: $r' = q'$ and $n' = m_i n$;
- if $\delta(r) = \mathrm{decjz}(i, q_0', q_1')$: either ($m_i \mid n$, $r' = q_1'$, and $n' = n / m_i$), or ($m_i \nmid n$, $r' = q_0'$, and $n' = n$).

**Lemma 2.** $\mathrm{VALC}(M) \neq \emptyset \iff M$ halts.

*Proof.* ($\Leftarrow$) If $(r_t, a_{1,t}, a_{2,t})_{0 \le t \le H}$ is a halting run, then $c_t := \mathrm{enc}(r_t, a_{1,t}, a_{2,t})$ gives $c_0 \# \cdots \# c_H \# \in \mathrm{VALC}(M)$ since $2^0 3^0 = 1$ and the arithmetic identities above hold at every step.

($\Rightarrow$) Conversely, if $c_0 \# \cdots \# c_H \# \in \mathrm{VALC}(M)$ with $c_t = r_t 1^{n_t}$, an immediate induction on $t \in \{0, \ldots, H\}$ shows that there exist unique $(a_{1,t}, a_{2,t}) \in \mathbb{N}^2$ with $n_t = 2^{a_{1,t}} 3^{a_{2,t}}$ and that $(r_0, a_{1,0}, a_{2,0}) \to \cdots \to (r_t, a_{1,t}, a_{2,t})$ is a valid run of $M$ with $r_j \neq q_{\mathrm{halt}}$ for $j < t$ (base: $n_0 = 1 = 2^0 3^0$, $r_0 = q_0$; step: the divisibility equivalence $a_{i,t} > 0 \iff m_i \mid n_t$ preserves the form $2^{a_{1,t+1}} 3^{a_{2,t+1}}$ and enforces the exact transition rule of $\delta(r_t)$). Since $r_H = q_{\mathrm{halt}}$, $M$ halts. $\square$

## 3. Splitting $\mathrm{VALC}(M)$ into Two Deterministic One-Counter Languages

Define two languages over $\Sigma$:
- $L_{\mathrm{even}} := \bigl\{c_0 \# c_1 \# \cdots \# c_H \# : H \ge 0,\; c_0 = q_0 1,\; \forall t \le H\,(c_t \in Q \cdot 1^+),\; \forall t < H\,(r_t \neq q_{\mathrm{halt}}),\; r_H = q_{\mathrm{halt}},\; \forall \text{ even } t < H\,(c_t \to_M c_{t+1})\bigr\}$.
- $L_{\mathrm{odd}} := \bigl\{c_0 \# c_1 \# \cdots \# c_H \# : H \ge 0,\; c_0 = q_0 1,\; \forall t \le H\,(c_t \in Q \cdot 1^+),\; \forall t < H\,(r_t \neq q_{\mathrm{halt}}),\; r_H = q_{\mathrm{halt}},\; \forall \text{ odd } t < H\,(c_t \to_M c_{t+1})\bigr\}$.

Clearly $L_{\mathrm{even}} \cap L_{\mathrm{odd}} = \mathrm{VALC}(M)$.

**Lemma 3.** Both $L_{\mathrm{even}}$ and $L_{\mathrm{odd}}$ are recognized by effectively constructible **total, realtime deterministic one-counter automata** (`D1CA`) over any finite alphabet $\Gamma \supseteq \Sigma$.

*Proof.* We construct a `D1CA` checking a single transition $c_t \to_M c_{t+1}$ using the exact push-then-check module:

1. **Push phase** (entered at `PUSH_Q` with counter $0$, reading $c_t = r_t 1^{n_t}$ followed by `#`):
   - On $q_{\mathrm{halt}}$, enter `HALT_WAIT1` (counter $0$), require $1^+$ to enter `HALT_WAIT_HASH`, and on `#` enter `ACC` (accepting state). Any further input symbol from `ACC` enters the non-accepting sink `DEAD`. (This enforces $r_t = q_{\mathrm{halt}} \iff t = H$ and $n_t \ge 1$.)
   - On $r \in Q \setminus \{q_{\mathrm{halt}}\}$ with $\delta(r) = \mathrm{inc}(i, q')$, enter `PUSH_INC(i, q', has1=0)`. Each `1` increments the counter by $+1$ and sets `has1=1`. On `#` (if `has1=1`), the counter holds $n_t \ge 1$; jump to `CHK_Q(q', skip=0, step=m_i)`.
   - On $r \in Q \setminus \{q_{\mathrm{halt}}\}$ with $\delta(r) = \mathrm{decjz}(i, q_0', q_1')$, enter `PUSH_DEC(i, q_0', q_1', rem=0, has1=0)` with $\mathrm{rem} \in \{0, \ldots, m_i - 1\}$. Each `1` updates $\mathrm{rem} \leftarrow (\mathrm{rem} + 1) \bmod m_i$, sets `has1=1`, and increments the counter by $+1$ precisely when the new $\mathrm{rem}$ equals $0$. Thus after reading $n_t \ge 1$ ones, $n_t = m_i \cdot c + \mathrm{rem}$ where $c$ is the counter value. On `#` (if `has1=1`):
     - if $\mathrm{rem} = 0$ (so $m_i \mid n_t$ and $c = n_t / m_i \ge 1$), jump to `CHK_Q(q_1', skip=0, step=1)`;
     - if $\mathrm{rem} > 0$ (so $m_i \nmid n_t$, $1 \le \mathrm{rem} < m_i$, and $c = \lfloor n_t / m_i \rfloor \ge 0$), jump to `CHK_Q(q_0', skip=rem, step=m_i)`.

2. **Check phase** (entered at `CHK_Q(q_exp, skip, step)` with $0 \le \mathrm{skip} < \mathrm{step} \le 3$ and counter $c_{\mathrm{init}} \ge 0$, reading $c_{t+1} = r_{t+1} 1^{n_{t+1}}$ followed by `#`):
   - Require the state symbol to equal `q_exp` (otherwise jump to `DEAD`), entering `CHK(q_exp, skip, phase=0, step, has1=0)`.
   - On `1`: if $\mathrm{skip} > 0$, decrement `skip` by $1$ (leaving the counter unchanged) and set `has1=1`. Otherwise ($\mathrm{skip} = 0$), set `has1=1` and advance $\mathrm{phase} \leftarrow (\mathrm{phase} + 1) \bmod \mathrm{step}$; when $\mathrm{phase}$ wraps from $\mathrm{step} - 1$ to $0$, decrement the counter by $-1$ if $c > 0$, or jump to `DEAD` if $c = 0$.
   - On `#`: accept the block **if and only if** `has1=1`, $\mathrm{skip} = 0$, $\mathrm{phase} = 0$, and $c = 0$ (tested via the zero-test flag $Z$). In that case, jump to `ACC` if `q_exp = q_halt`, or back to `PUSH_Q` (with counter $0$!) if `q_exp ≠ q_halt`. Otherwise jump to `DEAD`.

*Correctness of the block check:* The condition `skip = 0, phase = 0, c = 0, has1 = 1` holds on `#` precisely when $n_{t+1} \ge 1$ and $n_{t+1} = \mathrm{skip}_{\mathrm{init}} + \mathrm{step} \cdot c_{\mathrm{init}}$:
- For $\mathrm{inc}(i, q')$: $n_{t+1} = 0 + m_i n_t = m_i n_t$ (and $n_t \ge 1 \implies n_{t+1} \ge 2$).
- For $\mathrm{decjz}(i, q_0', q_1')$ with $m_i \mid n_t$: $n_{t+1} = 0 + 1 \cdot (n_t / m_i) = n_t / m_i$ (and $n_t \ge m_i \implies n_{t+1} \ge 1$).
- For $\mathrm{decjz}(i, q_0', q_1')$ with $n_t = m_i c_{\mathrm{init}} + \mathrm{rem}$ ($1 \le \mathrm{rem} < m_i$): $n_{t+1} = \mathrm{rem} + m_i c_{\mathrm{init}} = n_t$ (and $\mathrm{rem} \ge 1 \implies n_{t+1} \ge 1$).

3. **Initialization for $c_0 = q_0 1$:**
   - In both automata, from `START` read $q_0$ and then a single `1` (counter stays $0$; any extra `1` jumps to `DEAD`).
   - On the following `#`:
     - If $q_0 = q_{\mathrm{halt}}$, both automata jump to `ACC` (so $H = 0$ gives $q_0 1 \# \in L_{\mathrm{even}} \cap L_{\mathrm{odd}}$).
     - If $q_0 \neq q_{\mathrm{halt}}$:
       - $D_{\mathrm{odd}}$ jumps to `PUSH_Q` (counter $0$), so it skips $c_0$ and checks $(c_1, c_2), (c_3, c_4), \ldots$ (and allows halting in `PUSH_Q` at any odd $H$ or in `CHK` at any even $H$).
       - $D_{\mathrm{even}}$ jumps directly to the post-`c_0` check state: if $\delta(q_0) = \mathrm{inc}(i, q')$, jump to `CHK_Q(q', skip=0, step=m_i)` with counter increment $+1$ (so counter $= 1 = n_0$); if $\delta(q_0) = \mathrm{decjz}(i, q_0', q_1')$, since $n_0 = 1$ gives $m_i \nmid 1$ and $1 = m_i \cdot 0 + 1$, jump to `CHK_Q(q_0', skip=1, step=m_i)` with counter increment $0$. Thus $D_{\mathrm{even}}$ checks $(c_0, c_1), (c_2, c_3), \ldots$ (and allows halting in `CHK` at any odd $H$ or in `PUSH_Q` at any even $H$).

All missing transitions (including any symbol in $\Gamma \setminus \Sigma$ or any symbol after `ACC`) go to the non-accepting sink `DEAD` (self-looping on all of $\Gamma$ with counter update $0$). Notice that `START`, `PUSH_Q`, `CHK_Q`, `CHK`, `HALT_WAIT1`, `HALT_WAIT_HASH`, `ACC`, and `DEAD` form a finite set of states, every transition is deterministic, and no $\varepsilon$-transitions are used. By induction on the number of `#`-delimited blocks, $L(D_{\mathrm{even}}) = L_{\mathrm{even}}$ and $L(D_{\mathrm{odd}}) = L_{\mathrm{odd}}$. $\square$

**Corollary 4.** The complement $\overline{L_{\mathrm{odd}}} := \Gamma^* \setminus L_{\mathrm{odd}}$ is recognized by a total, realtime `D1CA` $D_{\mathrm{odd}}^c$ obtained from $D_{\mathrm{odd}}$ by replacing the accepting set $F_{\mathrm{odd}} = \{\mathrm{ACC}\}$ with $Q_{\mathrm{odd}} \setminus \{\mathrm{ACC}\}$.

## 4. Construction of $\mathcal{A}_M$ and Proof of Theorem 1

Introduce five fresh distinct symbols $\diamond, a, \$, c, d \notin \Sigma$ and set $\Gamma := \Sigma \cup \{\diamond, a, \$, c, d\}$. Given $M$, construct the realtime `1-CA` $\mathcal{A}_M$ over $\Gamma$ as the disjoint union of:
- fresh states $q_{\mathrm{init}}, p_1, p_1', p_2, p_2'$, an accepting sink $p_{\mathrm{acc}} \in F$, and a non-accepting sink $q_{\mathrm{dead}} \notin F$,
- the total `D1CA` $D_{\mathrm{odd}}^c$ (accepting $\Gamma^* \setminus L_{\mathrm{odd}}$; note its sink `DEAD_odd` is accepting),
- the total `D1CA` $D_{\mathrm{even}}$ (accepting $L_{\mathrm{even}}$; note its sink `DEAD_even` is non-accepting),

with transitions (for both zero-test flags $z \in \{Z, P\}$ unless stated; all updates $0$ outside $D_{\mathrm{odd}}^c, D_{\mathrm{even}}$):
- From $q_{\mathrm{init}}$: on $\diamond$, **nondeterministically** transition to $p_1$ or $p_2$ (update $0$, for both $z \in \{Z, P\}$; note that $(q_{\mathrm{init}}, \diamond, P)$ is never entered in any run since $q_{\mathrm{init}}$ has in-degree $0$ and initial counter $0$, so $(q_{\mathrm{init}}, \diamond, Z)$ is the sole reachable nondeterministic transition); on any $\sigma \in \Gamma \setminus \{\diamond\}$, go to $q_{\mathrm{dead}}$.
- From $p_1$: on $a$, loop in $p_1$; on $\$$, go to $p_1'$; otherwise go to $q_{\mathrm{dead}}$.
- From $p_1'$: on $c$, go to $p_{\mathrm{acc}}$; on $d$, go to the start state of $D_{\mathrm{odd}}^c$; otherwise go to $q_{\mathrm{dead}}$.
- From $p_2$: on $a$, loop in $p_2$; on $\$$, go to $p_2'$; otherwise go to $q_{\mathrm{dead}}$.
- From $p_2'$: on $d$, go to the start state of $D_{\mathrm{even}}$; otherwise go to $q_{\mathrm{dead}}$.
- From $p_{\mathrm{acc}}$: on all $\sigma \in \Gamma$, loop in $p_{\mathrm{acc}}$.
- From $q_{\mathrm{dead}}$: on all $\sigma \in \Gamma$, loop in $q_{\mathrm{dead}}$.

Finally, delete any states unreachable from $q_{\mathrm{init}}$ (which preserves totality and exact language). The resulting `1-CA` $\mathcal{A}_M$ is clearly effectively computable from $M$, realtime, total, all-reachable, has ambiguity at most $2$, has a single nondeterministic choice (at $q_{\mathrm{init}}$ on $\diamond$, with counter update $0$ for both branches), and accepts
$$L(\mathcal{A}_M) = \diamond a^* \$ \bigl(c \Gamma^* \cup d \overline{L_{\mathrm{odd}}} \cup d L_{\mathrm{even}}\bigr).$$

### Correctness

We show that the following four statements are equivalent:
1. $M$ does not halt.
2. $\mathcal{A}_M$ admits a control-state $0$-delegator.
3. For every $k \in \mathbb{N}$, $\mathcal{A}_M$ admits a control-state $k$-delegator (and hence a configuration-aware $k$-delegator).
4. $\mathcal{A}_M$ admits a configuration-aware bounded-lookahead delegator (for some $k \in \mathbb{N}$).

- **(1) $\Rightarrow$ (2):** Assume $M$ does not halt. By Lemma 2, $\mathrm{VALC}(M) = L_{\mathrm{even}} \cap L_{\mathrm{odd}} = \emptyset$, so $L_{\mathrm{even}} \subseteq \overline{L_{\mathrm{odd}}}$. Therefore
  $$L(\mathcal{A}_M) = \diamond a^* \$ \bigl(c \Gamma^* \cup d \overline{L_{\mathrm{odd}}}\bigr).$$
  Define the control-state $0$-delegator $f$ by setting $f(q_{\mathrm{init}}, z, \diamond) := (p_1, 0)$ (for $z \in \{Z, P\}$) and setting $f(q, z, \sigma)$ to the unique transition in $\Delta$ from $(q, \sigma, z)$ for every other triple $(q, z, \sigma)$. (This is well-defined because all states other than $q_{\mathrm{init}}$ are deterministic, and at $q_{\mathrm{init}}$ on $\sigma \neq \diamond$ the unique transition goes to $(q_{\mathrm{dead}}, 0)$.) On every word $w = \diamond a^m \$ y \in L(\mathcal{A}_M)$, $f$ routes into $p_1$, reads $a^m \$$ to $p_1'$, and accepts $y$ (via $p_{\mathrm{acc}}$ if $y \in c \Gamma^*$, or via $D_{\mathrm{odd}}^c$ if $y \in d \overline{L_{\mathrm{odd}}}$). Thus $f$ is a valid $0$-delegator.

- **(2) $\Rightarrow$ (3):** Any control-state $0$-delegator $f_0$ yields a control-state $k$-delegator $f_k(q, z, \sigma u) := f_0(q, z, \sigma)$ for every $k \in \mathbb{N}$, which in turn is a configuration-aware $k$-delegator (depending on $c$ only through $\mathrm{flag}(c)$).

- **(3) $\Rightarrow$ (4):** Immediate (take $k = 0$).

- **(4) $\Rightarrow$ (1):** Suppose $f$ is a configuration-aware $k$-delegator for $\mathcal{A}_M$ for some $k \in \mathbb{N}$. Consider the length-$(k+1)$ lookahead word $u := \diamond a^k \in \Gamma \Gamma^{\le k}$. At the start of any word beginning with $\diamond a^k \$$, the automaton is in configuration $(q_{\mathrm{init}}, 0)$ and the first lookahead window is precisely $u = \diamond a^k$, so $f$ must make a single choice $(p, 0) := f((q_{\mathrm{init}}, 0), \diamond a^k)$ with $p \in \{p_1, p_2\}$.
  - We cannot have $p = p_2$: consider $w_c := \diamond a^k \$ c \in L(\mathcal{A}_M)$ (length $k + 3$, first window $\diamond a^k$). Following $f$, $\mathcal{A}_M$ moves to $(p_2, 0)$, reads $a^k \$$ to $(p_2', 0)$, and reads $c$ to $(q_{\mathrm{dead}}, 0) \notin F$, rejecting $w_c$, a contradiction.
  - Hence $p = p_1$. Suppose for contradiction that $M$ halts. By Lemma 2, there exists $v \in \mathrm{VALC}(M) = L_{\mathrm{even}} \cap L_{\mathrm{odd}} \subseteq \Sigma^*$. Consider $w_v := \diamond a^k \$ d v$ (length $k + 3 + |v| \ge k + 3$, first window $\diamond a^k$). Since $v \in L_{\mathrm{even}}$, we have $w_v \in L(\mathcal{A}_M)$. Following $f$, $\mathcal{A}_M$ moves to $(p_1, 0)$, reads $a^k \$$ to $(p_1', 0)$, reads $d$ into the start configuration of $D_{\mathrm{odd}}^c$, and thereafter runs deterministically as $D_{\mathrm{odd}}^c$ on $v$. Because $v \in L_{\mathrm{odd}}$, $D_{\mathrm{odd}}^c$ rejects $v$, contradicting that $f$ accepts $L(\mathcal{A}_M)$.

  Therefore $M$ does not halt.

Because $M \mapsto \mathcal{A}_M$ is computable and non-halting of deterministic 2-counter Minsky machines is $\Pi^0_1$-complete, all three decision problems ($k$-`Delegator` for any fixed $k \in \mathbb{N}$, `Delegator`, and `Bounded-Delegator`) are $\Pi^0_1$-hard (hence undecidable) for realtime `1-CA`. Interpreting the counter as a unary stack over $\{\bot, I\}$ (zero-test $=$ top symbol is $\bot$) embeds $\mathcal{A}_M$ directly as a realtime, total, ambiguity-$\le 2$ `NPDA` with identical behavior for both control-state and stack-aware delegators, proving Theorem 1 for `NPDA` as well. $\square$
