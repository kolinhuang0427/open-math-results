# Explicit Initialization Is Necessary for Single-Object Theorem 1

**Reference:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *CJTCS* **1999**, Article 9 (title page date: 2 September 1999, `doi:10.4086/cjtcs.1999.009`), Section 3.1, Theorem 1 (pp. 13–14) and Footnote 5 (p. 14).

## Main Theorem

Without the explicit initialization assumption (i.e., when an MCS only needs to implement an uninitialized object $A$ of type $T$, rather than $A_\rho$ for every legal prefix $\rho$), **Theorem 1 (pp. 13–14) is false** for a single object $A$, even restricted to **deterministic, total, prefix-closed, finite-state** abstract data types.

Specifically, there exists a 4-state deterministic, total, prefix-closed abstract data type $T$ with generic operations $\mathrm{SET}$ and $\mathrm{GO}$ such that:

1. $\mathrm{GO}$ immediately does not commute with itself (item 1 of Kosa's Section 3.1 definition, p. 13, with $\alpha = \rho = \mathrm{set}()()$ and $\mathit{op}_1 = \mathit{op}_2 = \mathrm{go}()(\mathrm{ok})$).
2. For every finite nonempty set of processes $P = \{p_1, \dots, p_n\}$ ($n \ge 1$), every integer maximum message delay $d \ge 1$, every uncertainty $0 \le u \le d$ (in particular, the perfect-clocks setting $u = 0$ of §3), and every family of monotonically increasing clocks $\mathcal{C} = \{C_p\}_{p \in P}$, there is a sequentially consistent MCS implementation $\Pi$ of a single object $A$ of type $T$ (initialized to $s_0$) with
   $$|\mathrm{SET}| = 0 \quad \text{and} \quad |\mathrm{GO}| = 0 < d.$$

Thus the explicit initialization assumption in Theorem 1 is **necessary** (for single-object implementations of deterministic ADTs).

---

## 1. The 4-State Deterministic ADT $T$

Define a deterministic sequential state machine $T$ with:
- State set $Q = \{s_0, s_\rho, s_1, s_2\}$, initial state $s_0$.
- Two generic operations:
  - $\mathrm{SET}$: single operation instance $\mathrm{set}()()$.
  - $\mathrm{GO}$: two operation instances $\mathrm{go}()(\mathrm{ok})$ and $\mathrm{go}()(\mathrm{empty})$.
- Complete deterministic transition function $\delta : Q \times \{\mathrm{set}(), \mathrm{go}()\} \to \{\mathrm{()}, \mathrm{ok}, \mathrm{empty}\} \times Q$:

| State | $\mathrm{set}()$ | $\mathrm{go}()$ |
|---|---|---|
| $s_0$ | $((),\ s_\rho)$ | $(\mathrm{empty},\ s_1)$ |
| $s_\rho$ | $((),\ s_\rho)$ | $(\mathrm{ok},\ s_0)$ |
| $s_1$ | $((),\ s_2)$ | $(\mathrm{empty},\ s_1)$ |
| $s_2$ | $((),\ s_2)$ | $(\mathrm{ok},\ s_2)$ |

A (finite or countably infinite, order type $\le \omega$) sequence of operations $\tau$ is **legal** for $T$ if and only if starting from $q_0 = s_0$, every step $\mathit{op}_k$ in $\tau$ matches the unique transition $\delta(q_{k-1}, \mathrm{call}(\mathit{op}_k)) = (\mathrm{resp}(\mathit{op}_k), q_k)$. Thus $T$ is deterministic, total (every call has a unique legal response in every state), and prefix-closed.

### Verification of the hypothesis of Theorem 1

Take $\rho = \mathrm{set}()()$ and $\mathit{op} = \mathrm{go}()(\mathrm{ok})$ (an instance of $\mathrm{GO}$):
- $\rho$ is legal: $s_0 \xrightarrow{\mathrm{set}()()} s_\rho$.
- $\rho \circ \mathit{op}$ is legal: $s_0 \xrightarrow{\mathrm{set}()()} s_\rho \xrightarrow{\mathrm{go}()(\mathrm{ok})} s_0$.
- $\rho \circ \mathit{op} \circ \mathit{op}$ is **not** legal: after $\rho \circ \mathit{op}$ the state is $s_0$, where $\delta(s_0, \mathrm{go}()) = (\mathrm{empty}, s_1)$, so a second $\mathrm{go}()(\mathrm{ok})$ is illegal.

Hence $\mathrm{GO}$ immediately does not commute with itself (with $\alpha = \rho$ and $\mathit{op}_1 = \mathit{op}_2 = \mathit{op}$, item 1 of Section 3.1, p. 13, holds).

---

## 2. The Zero-Time MCS Implementation $\Pi$ for a Single Object $A$

Each process $p \in P$ maintains four local bits (initially all $0$ / $\mathrm{false}$ / $S_0$):
- $\mathit{tok}_p \in \{0, 1\}$, initially $0$.
- $\mathit{did\_empty}_p \in \{\mathrm{false}, \mathrm{true}\}$, initially $\mathrm{false}$.
- $\mathit{saw\_empty}_p \in \{\mathrm{false}, \mathrm{true}\}$, initially $\mathrm{false}$.
- $\mathit{mode}_p \in \{S_0, S_2\}$, initially $S_0$.

The message alphabet is $\{\mathrm{EMPTY}, \mathrm{UNLOCK}\}$. No timers are ever set ($S = \emptyset$ on every step), and clock values $T$ are never inspected. Every call event produces its matching response event in the **same step** (at the exact same clock time and real time), so every call responds immediately: $|\mathrm{SET}| = |\mathrm{GO}| = 0$.

The transition function of process $p$ on each interrupt event is:

1. **Call $\mathrm{set}()[A, p]$:**
   - Emit response $\mathrm{ret}()[A, p]$ immediately.
   - If $\mathit{mode}_p = S_2$: no state change, no messages.
   - Else if $\mathit{saw\_empty}_p = \mathrm{true}$: set $\mathit{mode}_p := S_2$, and send $\mathrm{UNLOCK}$ to every $q \in P \setminus \{p\}$.
   - Else: set $\mathit{tok}_p := 1$ (no messages).

2. **Call $\mathrm{go}()[A, p]$:**
   - If $\mathit{mode}_p = S_2$: emit response $\mathrm{ret}(\mathrm{ok})[A, p]$ immediately; no state change, no messages.
   - Else if $\mathit{tok}_p = 1$: set $\mathit{tok}_p := 0$, emit response $\mathrm{ret}(\mathrm{ok})[A, p]$ immediately; no messages.
   - Else ($\mathit{mode}_p = S_0$ and $\mathit{tok}_p = 0$):
     - If $\mathit{did\_empty}_p = \mathrm{false}$: set $\mathit{did\_empty}_p := \mathrm{true}$, set $\mathit{saw\_empty}_p := \mathrm{true}$, and send $\mathrm{EMPTY}$ to every $q \in P \setminus \{p\}$.
     - Emit response $\mathrm{ret}(\mathrm{empty})[A, p]$ immediately.

3. **Receive $(p, \mathrm{EMPTY}, q)$:**
   - Set $\mathit{saw\_empty}_p := \mathrm{true}$.
   - If $\mathit{mode}_p = S_0$ and $\mathit{tok}_p = 1$: set $\mathit{mode}_p := S_2$, and send $\mathrm{UNLOCK}$ to every $r \in P \setminus \{p\}$.

4. **Receive $(p, \mathrm{UNLOCK}, q)$:**
   - Set $\mathit{mode}_p := S_2$ (no messages).

*(Note: each process sends $\mathrm{EMPTY}$ at most once to each peer and sends $\mathrm{UNLOCK}$ at most once to each peer, so no message is duplicated. When $|P| = 1$, $P \setminus \{p\} = \emptyset$ and no messages are sent.)*

---

## 3. Proof of Sequential Consistency

Let $\sigma$ be any admissible execution of $\Pi$ on $A$ (for finite $P = \{p_1, \dots, p_n\}$, any integers $0 \le u \le d$, and any monotonically increasing clocks $\{C_p\}_{p \in P}$). Since every call responds in the exact same step in which it is called, every call has a matching response, calls and responses alternate at each process, and $|\mathrm{SET}| = |\mathrm{GO}| = 0$.

### Step 1: Per-process phase decomposition

Say process $p$ enters Phase 2 via **rule (2a)** if it flips $\mathit{mode}_p$ from $S_0$ to $S_2$ on a $\mathrm{set}()$ call (with $\mathit{saw\_empty}_p = \mathrm{true}$) or on receiving $\mathrm{EMPTY}$ (with $\mathit{tok}_p = 1$) — precisely the transitions in which $p$ sends $\mathrm{UNLOCK}$ to all peers. Say $p$ enters Phase 2 via **rule (2b)** if it flips $\mathit{mode}_p$ from $S_0$ to $S_2$ on receiving $\mathrm{UNLOCK}$.

Let $S_2 \subseteq P$ be the set of processes that enter Phase 2 via rule (2a). Notice the protocol invariant $(\mathit{mode}_p = S_0 \land \mathit{saw\_empty}_p = \mathrm{true}) \implies \mathit{tok}_p = 0$ holds at every reachable state (initially $\mathit{saw\_empty}_p = \mathrm{false}$; calling $\mathrm{set}()$ with $\mathit{saw\_empty}_p = \mathrm{true}$ or receiving $\mathrm{EMPTY}$ with $\mathit{tok}_p = 1$ sets $\mathit{mode}_p := S_2$; calling $\mathrm{go}()$ with $\mathit{tok}_p = 0$ preserves $\mathit{tok}_p = 0$). Classifying each call step by its **post-step state** $s'$, the monotone transitions of $(\mathit{did\_empty}_p, \mathit{mode}_p)$ partition every process $p$'s operation sequence $\mathit{ops}(\sigma)|p$ into three contiguous phases (each possibly empty, and of order type $\le \omega$):

- **Phase 0** (call steps whose post-step state $s'$ has $\mathit{did\_empty}'_p = \mathrm{false}$ and $\mathit{mode}'_p = S_0$):
  Every $\mathrm{set}()$ sets $\mathit{tok}_p := 1$; every $\mathrm{go}()$ when $\mathit{tok}_p = 1$ resets $\mathit{tok}_p := 0$ and returns $\mathrm{ok}$. Since $\mathit{ops}(\sigma)|p$ has order type $\le \omega$, Phase 0 decomposes uniquely into:
  - zero or more (possibly $\omega$ many) **complete blocks** $B_{p,j} = \mathrm{set}()^+ \circ \mathrm{go}()(\mathrm{ok})$ (each finite, since every $\mathrm{go}()(\mathrm{ok})$ sits at a finite index), followed by
  - an optional **trailing tail** $T_p$ consisting purely of $\mathrm{set}()$ operations (nonempty only if $p$ has finitely many complete blocks; and if $p$ ever exits Phase 0, $T_p$ is finite, and $T_p \neq \emptyset$ iff $\mathit{tok}_p = 1$ at the exit step).
  *(Note: if $p$ exits Phase 0 into Phase 1, then $\mathit{tok}_p = 0$ at that step, so $T_p = \emptyset$. Also, each complete block $B_{p,j}$ takes state $s_0 \to s_\rho \to \cdots \to s_\rho \to s_0$.)*

- **Phase 1** (call steps whose post-step state $s'$ has $\mathit{did\_empty}'_p = \mathrm{true}$ and $\mathit{mode}'_p = S_0$):
  Entered only on a $\mathrm{go}()$ call returning $\mathrm{empty}$ (which sets $\mathit{did\_empty}_p := \mathit{saw\_empty}_p := \mathrm{true}$ and sends $\mathrm{EMPTY}$ to all peers). While in Phase 1, $\mathit{tok}_p = 0$ (by the invariant above) and no $\mathrm{set}()$ can occur without immediately entering Phase 2 via rule (2a). Hence Phase 1 consists **purely** of $\mathrm{go}()(\mathrm{empty})$ operations (nonempty iff $p$ sends $\mathrm{EMPTY}$). Each $\mathrm{go}()(\mathrm{empty})$ maps $s_0 \to s_1$ and $s_1 \to s_1$.

- **Phase 2** (call steps whose post-step state $s'$ has $\mathit{mode}'_p = S_2$):
  Once $\mathit{mode}_p = S_2$, it never reverts, so every operation in Phase 2 is either $\mathrm{set}()()$ or $\mathrm{go}()(\mathrm{ok})$. Both map $s_2 \to s_2$.

Moreover, **in every execution, $p$ cannot have both Phase 1 nonempty and $T_p$ nonempty** (entering Phase 1 requires $\mathit{tok}_p = 0$, so $T_p = \emptyset$).

Also note a key consequence of Kosa's reliable-delivery and history definitions: if process $q$ sends a message $m$ to process $p \neq q$ at some step of $q$, then $p$ must receive $m$ at some **finite step index** $k_p$ in $p$'s history (since a history is a sequence of order type $\le \omega$). Therefore, **strictly finitely many steps (and hence operations) of $p$ precede the receipt of $m$**. (This holds even without any extra non-Zeno assumption.)

*(Same-time tie-break check: if $\mathrm{set}()$ and $\mathrm{receive}(\mathrm{EMPTY})$ occur at the same clock time at $p$ while $\mathit{mode}_p = S_0, \mathit{tok}_p = 0$, then in either step ordering $p$ ends with $\mathit{mode}_p = S_2$ and sends $\mathrm{UNLOCK}$ to all peers — if $\mathrm{set}()$ comes first, $\mathrm{tok}_p$ becomes $1$ and $\mathrm{receive}(\mathrm{EMPTY})$ fires (2a); if $\mathrm{receive}(\mathrm{EMPTY})$ comes first, $\mathit{saw\_empty}_p$ becomes $\mathrm{true}$ and $\mathrm{set}()$ fires (2a).)*

### Step 2: Construction of a legal serialization $\tau$ of order type $\le \omega$

We split into three exhaustive cases. In every case, each operation in $\mathit{ops}(\sigma)$ is emitted exactly once at a finite index in $\tau$, $\tau|p_i = \mathit{ops}(\sigma)|p_i$ for every $i \in \{1, \dots, n\}$, and $\tau$ follows valid transitions of $T$ from $s_0$.

#### Case 1: No $\mathrm{go}()(\mathrm{empty})$ occurs in $\sigma$.
Then no $\mathrm{EMPTY}$ message is ever sent, so no process enters Phase 1 or Phase 2 (no process ever sets $\mathit{saw\_empty}_p := \mathrm{true}$ or receives $\mathrm{UNLOCK}$). Every $p_i$ consists solely of its Phase 0 blocks $B_{p_i,1}, B_{p_i,2}, \dots$ followed by its trailing tail $T_{p_i}$ (of $\mathrm{set}()$ operations).

- **Subcase 1a:** Some process $p^*$ has infinitely many complete blocks $B_{p^*,1}, B_{p^*,2}, \dots$.
  Construct $\tau$ in rounds $j = 1, 2, 3, \dots$:
  1. For each $i \in \{1, \dots, n\}$ with $p_i \neq p^*$: if $B_{p_i, j}$ exists, emit $B_{p_i, j}$ (transitions $s_0 \to s_\rho \to \cdots \to s_\rho \to s_0$).
  2. Emit all $\mathrm{set}()$ operations of $B_{p^*, j}$ (transitions $s_0 \to s_\rho \to \cdots \to s_\rho$).
  3. For each $i \in \{1, \dots, n\}$ such that $p_i$ has finitely many complete blocks $m_i < j$ and $T_{p_i}$ has a $(j - m_i)$-th operation: emit that $\mathrm{set}()$ operation (stays in $s_\rho$).
  4. Emit the $\mathrm{go}()(\mathrm{ok})$ operation of $B_{p^*, j}$ (transitions $s_\rho \to s_0$).

  Every complete block $B_{p_i, j}$ is emitted in round $j$ in increasing order of $j$; every $k$-th operation of $T_{p_i}$ is emitted in round $m_i + k$ (strictly after $B_{p_i, m_i}$ in round $m_i$) in increasing order of $k$. Every round is finite, so every operation appears at a finite index in $\tau$, and the state invariant holds at every step.

- **Subcase 1b:** Every process $p_i \in P$ has finitely many complete blocks $m_i$.
  First emit $B_{p_i,1} \circ \cdots \circ B_{p_i,m_i}$ for $i = 1, \dots, n$ (strictly finite; starts and ends in $s_0$). Then for $k = 1, 2, \dots$ and $i = 1, \dots, n$, if $T_{p_i}$ has a $k$-th operation, emit that $\mathrm{set}()$ operation (moves $s_0 \to s_\rho \to s_\rho \to \cdots$).

#### Case 2: At least one $\mathrm{go}()(\mathrm{empty})$ occurs in $\sigma$, and no process enters Phase 2 ($S_2 = \emptyset$).
Pick any process $p^*$ that executes a $\mathrm{go}()(\mathrm{empty})$ operation; then $p^*$ sends $\mathrm{EMPTY}$ to all $p \in P \setminus \{p^*\}$. By reliable delivery, every $p_i \neq p^*$ receives $\mathrm{EMPTY}$ from $p^*$ at some finite step index $k_i$ (and sets $\mathit{saw\_empty}_{p_i} := \mathrm{true}$), while $p^*$ sets $\mathit{saw\_empty}_{p^*} := \mathrm{true}$ at its first $\mathrm{go}()(\mathrm{empty})$ step $k_*$.

We claim that for **every** $p_i \in P$, Phase 0 of $p_i$ is **strictly finite** and has **empty trailing tail** $T_{p_i} = \emptyset$:
- Every step of Phase 0 of $p_i$ precedes step $k_i$ (by the invariant $(\mathit{mode}_{p_i} = S_0 \land \mathit{saw\_empty}_{p_i} = \mathrm{true}) \implies \mathit{tok}_{p_i} = 0$, neither $\mathrm{set}()$ nor $\mathrm{go}()(\mathrm{ok})$ can occur in Phase 0 after $k_i$ without forcing entry into Phase 2 via rule (2a), contradicting $S_2 = \emptyset$; if $p_i$ was in Phase 1 at $k_i$, Phase 0 already ended before $k_i$). Thus Phase 0 of $p_i$ has at most $k_i$ steps and is finite.
- If $T_{p_i} \neq \emptyset$, let $s$ be the last $\mathrm{set}()$ of Phase 0 of $p_i$. Since $s$ precedes $k_i$ and no subsequent $\mathrm{go}()(\mathrm{ok})$ occurs in Phase 0, $p_i$ has $\mathit{tok}_{p_i} = 1$ at step $k_i$. (For $p_i = p^*$, this contradicts entering Phase 1 at $k_*$, which requires $\mathit{tok}_{p^*} = 0$; for $p_i \neq p^*$, receiving $\mathrm{EMPTY}$ at $k_i$ with $\mathit{tok}_{p_i} = 1$ fires rule (2a), contradicting $S_2 = \emptyset$.) Hence $T_{p_i} = \emptyset$.

Construct $\tau$ in two stages:
1. **Stage 1 (finite, $s_0 \to s_0$):** Concatenate all complete blocks of Phase 0 of $p_1, \dots, p_n$.
2. **Stage 2 (nonempty, finite or $\omega$, $s_0 \to s_1 \to s_1 \to \cdots$):** For $k = 1, 2, \dots$ and $i = 1, \dots, n$, if Phase 1 of $p_i$ has a $k$-th operation, emit it. *(Nonempty since Phase 1 of $p^*$ is nonempty.)*

Every operation of every $p_i$ appears in order (Phase 0 then Phase 1) at a finite index, and all transitions are legal.

#### Case 3: At least one process enters Phase 2.
Then $S_2 \neq \emptyset$ (a process can only enter Phase 2 via rule (2b) after receiving $\mathrm{UNLOCK}$ from some process in $S_2$). Pick any $p_0 \in S_2$ (without loss of generality $p_0 = p_1$). Then $p_0$ sends $\mathrm{UNLOCK}$ to all $p_i$ ($i \ge 2$) at some finite step index $k_0$. By reliable delivery, every $p_i$ ($i \ge 2$) receives $\mathrm{UNLOCK}$ from $p_0$ at some finite step index $m_i$ and has $\mathit{mode}_{p_i} = S_2$ thereafter. Thus for **every** $i \in \{1, \dots, n\}$, both Phase 0 and Phase 1 of $p_i$ end by step $k_0$ (for $i = 1$) or $m_i$ (for $i \ge 2$), so **both Phase 0 and Phase 1 of every $p_i$ are strictly finite**.

Construct $\tau$ in four stages:
1. **Stage 1 (finite, $s_0 \to s_0$):** Concatenate all complete blocks of Phase 0 of $p_1, \dots, p_n$.
2. **Stage 2 (finite and nonempty, $s_0 \to s_1 \to \cdots \to s_1$):** Concatenate Phase 1 of $p_1, \dots, p_n$ (each is $\mathrm{go}()(\mathrm{empty})^+$).
   *Nonemptiness:* since $p_0 \in S_2$, either (i) $p_0$ entered Phase 2 from Phase 1 on a $\mathrm{set}()$ call, so Phase 1 of $p_0$ is nonempty; or (ii) $p_0$ entered Phase 2 from Phase 0 with $\mathit{did\_empty}_{p_0} = \mathrm{false}$ and $\mathit{saw\_empty}_{p_0} = \mathrm{true}$ (either upon receiving $\mathrm{EMPTY}$ with $\mathit{tok}_{p_0} = 1$, or upon calling $\mathrm{set}()$ after having received $\mathrm{EMPTY}$), which means some $q \neq p_0$ sent $\mathrm{EMPTY}$, so Phase 1 of $q$ is nonempty.
3. **Stage 3 (finite and nonempty, $s_1 \to s_2 \to \cdots \to s_2$):**
   - If $p_0$ entered Phase 2 from Phase 0 with $\mathit{tok}_{p_0} = 1$: emit $T_{p_0}$ (a nonempty finite sequence of $\mathrm{set}()$ operations), and set $Q_1 := \mathrm{Phase}_2(p_0)$.
   - Otherwise ($p_0$ entered Phase 2 on a $\mathrm{set}()$ call $s^*$ with $\mathit{tok}_{p_0} = 0$, either from Phase 0 with $\mathit{saw\_empty}_{p_0} = \mathrm{true}$ or from Phase 1): emit the single operation $s^*$ (which is the first operation of $\mathrm{Phase}_2(p_0)$), and set $Q_1 := \mathrm{Phase}_2(p_0)$ with its leading $s^*$ removed. *(Note that in this subcase, $T_{p_0} = \emptyset$.)*
4. **Stage 4 (finite or $\omega$, $s_2 \to s_2 \to \cdots$):** For each $i \ge 2$, set $Q_i := T_{p_i} \circ \mathrm{Phase}_2(p_i)$. For $k = 1, 2, \dots$ and $i = 1, \dots, n$, if $Q_i$ has a $k$-th operation, emit it.
   *Legality:* every operation in $T_{p_i}$ is $\mathrm{set}()()$ and every operation in $\mathrm{Phase}_2(p_i)$ is $\mathrm{set}()()$ or $\mathrm{go}()(\mathrm{ok})$; all map $s_2 \to s_2$.

*Program order:*
- For $p_1 = p_0$: if $T_{p_0} \neq \emptyset$, then $\mathrm{Phase}_1(p_0) = \emptyset$, so $\tau|p_0$ is (complete blocks of $\mathrm{Phase}_0(p_0)$ in Stage 1) $\circ$ ($T_{p_0}$ in Stage 3) $\circ$ ($\mathrm{Phase}_2(p_0)$ in Stage 4) $= \mathit{ops}(\sigma)|p_0$. If $T_{p_0} = \emptyset$, then $\tau|p_0$ is (complete blocks of $\mathrm{Phase}_0(p_0)$ in Stage 1) $\circ$ ($\mathrm{Phase}_1(p_0)$ in Stage 2) $\circ$ ($s^*$ in Stage 3) $\circ$ ($Q_1$ in Stage 4) $= \mathit{ops}(\sigma)|p_0$.
- For $p_i$ ($i \ge 2$): since $\mathrm{Phase}_1(p_i)$ and $T_{p_i}$ cannot both be nonempty, $\tau|p_i$ is (complete blocks of $\mathrm{Phase}_0(p_i)$ in Stage 1) $\circ$ ($\mathrm{Phase}_1(p_i)$ in Stage 2) $\circ$ ($T_{p_i} \circ \mathrm{Phase}_2(p_i)$ in Stage 4) $= \mathit{ops}(\sigma)|p_i$.

Since Stages 1–3 are finite and Stage 4 is finite or $\omega$, every operation appears at a unique finite index in $\tau$, and $\tau$ is legal for $T$ from $s_0$. $\square$

---

## 4. Scope Remarks

1. **Single object vs. multiple objects:** Theorem 1 (pp. 13–14) states *"In any sequentially consistent implementation of objects of type $T$, $|\mathit{OP}| \ge d$"* and proves the claim for a single object $A$ (in contrast to Theorem 2, p. 15, immediately following it, which explicitly assumes *"at least two objects of type $T$"*). For **two or more** objects $A, B$ of the deterministic 4-state type $T$ above, every sequentially consistent implementation satisfies $|\mathrm{SET}| + 3|\mathrm{GO}| \ge d$ (in particular, $|\mathrm{SET}| = |\mathrm{GO}| = 0$ is impossible): if $|\mathrm{SET}| + 3|\mathrm{GO}| < d$, consider two solo admissible executions (Appendix B, Lemmas 31 and 34, pp. 60–61) with constant message delay $d$ starting at $t = 0$, namely
   - $\alpha_1$: $p_1$ executes $\mathrm{set}[A] \prec \mathrm{go}[B](\mathrm{empty}) \prec \mathrm{go}[A](\mathrm{ok}) \prec \mathrm{go}[A](\mathrm{empty})$ (while $p_2$ takes no calls), and
   - $\alpha_2$: $p_2$ executes $\mathrm{set}[B] \prec \mathrm{go}[A](\mathrm{empty}) \prec \mathrm{go}[B](\mathrm{ok}) \prec \mathrm{go}[B](\mathrm{empty})$ (while $p_1$ takes no calls).
   Both executions finish strictly before time $d$, so no message from either process arrives before time $d$. Replacing $p_2$'s history in $\alpha_1$ with its history in $\alpha_2$ yields an admissible execution whose $\binom{8}{4} = 70$ interleavings are all illegal on $A$ or $B$ (exhaustively checked in `verify.py`). Whether a *deterministic* ADT $T$ can refute Theorem 1 for $\ge 2$ objects simultaneously (without explicit initialization, with unbounded $|\mathrm{SET}|$) remains separate from this single-object refutation.

2. **Non-deterministic sequential specifications (multi-object remark):** Kosa's Section 2 (p. 6) defines a sequential specification merely as *"a set of operations ... and a set of legal operation sequences"*, without requiring determinism. If non-deterministic ADTs are allowed, consider $T'$ with generic operations $\mathrm{PUT}$ ($\mathrm{put}()()$) and $\mathrm{TAKE}$ ($\mathrm{take}()(\mathrm{ok})$, $\mathrm{take}()(\mathrm{empty})$), where a sequence $\tau$ is legal iff every prefix of $\tau$ satisfies $\#\mathrm{take}()(\mathrm{ok}) \le \#\mathrm{put}()()$ (so $\mathrm{take}()(\mathrm{empty})$ is always legal). Then $\rho = \mathrm{put}()()$, $\mathit{op} = \mathrm{take}()(\mathrm{ok})$ satisfies the hypothesis of Theorem 1, yet the zero-message local protocol ($\mathrm{put}()()$ returns $()$ and increments the per-object local counter $\mathit{cnt}_{p,O}$; $\mathrm{take}()()$ returns $\mathrm{ok}$ if $\mathit{cnt}_{p,O} \ge 1$ [decrementing $\mathit{cnt}_{p,O}$] and $\mathrm{empty}$ otherwise) is sequentially consistent with $|\mathrm{PUT}| = |\mathrm{TAKE}| = 0 < d$ for **arbitrary** object sets $\mathcal{O}$ (including $|\mathcal{O}| \ge 2$), **arbitrary** countable process sets $P$ (including countably infinite $P$), all $0 \le u \le d$, all clocks, and all finite or countably infinite executions. *(Proof: interleave the per-process histories by Cantor diagonalization / dovetailing — preserving each process's internal order, every $\mathrm{take}()(\mathrm{ok})$ on object $O$ is preceded by its earlier local $\mathrm{put}()()$ on $O$, keeping $\#\mathrm{put} \ge \#\mathrm{take}()(\mathrm{ok})$ at every prefix for every $O \in \mathcal{O}$, while $\mathrm{take}()(\mathrm{empty})$ is always legal.)*

---

## 5. Exact Finite Verification

[`verify.py`](verify.py) (pure stdlib, zero float/complex/division) verifies under `.venv/bin/python -B -W error -u`:
1. Exact transition table, determinism, totality, prefix-closure of $T$, and the Theorem 1 hypothesis (`GO` immediately does not commute with itself).
2. Exhaustive state-space exploration of ALL reachable executions of $\Pi$ for $n = 2$ up to $L = 6$ call events with arbitrary adversarial message delivery subsets (including delay $0$, out-of-order delivery, and both same-time `call`/`receive` orders), verifying every execution satisfies `|SET| = |GO| = 0`, phase invariants, message uniqueness, and that our exact Case 1a/1b/2/3 serialization algorithm outputs a legal permutation preserving every process's order.
3. Targeted $n = 1$ and $n = 3$ stress executions covering every subcase of Cases 1a, 1b, 2, and 3 (all three rule (2a) entry paths for $p_0$, rule (2b) entry paths from Phase 0 `tok=0`, Phase 0 `tok=1`, and Phase 1, and finite prefixes of mixed infinite-tail executions).
4. Exhaustive check of the 2-object remark (`70/70` interleavings illegal) and the non-deterministic $T'$ remark (`n = 2`, all $31^2 = 961$ pairs of local traces of length $\le 4$ legal).
