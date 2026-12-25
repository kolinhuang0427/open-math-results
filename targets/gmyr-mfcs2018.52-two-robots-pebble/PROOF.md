# Two Fair-Scheduled Robots Cannot Decide Superpolynomial Parallelogram Ratios

**Target:** Gmyr, Hinnenthal, Kostitsyna, Kuhn, Rudolph, and Scheideler, *Shape Recognition by a Finite Automaton Robot*, MFCS 2018, *LIPIcs* **117**:52:1–52:15 (`doi:10.4230/LIPIcs.MFCS.2018.52`), §4 (p. 52:14).

## 1. Model and Main Theorem

An N–NE parallelogram $P(h, \ell)$ of height $h \ge 1$ and length $\ell \ge h$ is the subgraph of the infinite triangular lattice with vertex set $\{0, \dots, h-1\} \times \{0, \dots, \ell-1\}$ (rows $r$ increasing S from $0$ to $h-1$, columns $c$ increasing NE from $0$ to $\ell-1$) and step vectors
$$\mathrm{SELF}=(0,0),\ \mathrm{N}=(-1,0),\ \mathrm{NE}=(0,1),\ \mathrm{SE}=(1,1),\ \mathrm{S}=(1,0),\ \mathrm{SW}=(0,-1),\ \mathrm{NW}=(-1,-1).$$
For $p \in P(h, \ell)$, let $N_1(p) = \{u \in P(h, \ell) : u - p \in \{\mathrm{SELF}, \mathrm{N}, \mathrm{NE}, \mathrm{SE}, \mathrm{S}, \mathrm{SW}, \mathrm{NW}\}\}$. We write $\mathrm{dist}_G(u, v)$ for shortest-path distance in the triangular lattice, so $\mathrm{dist}_G(u, v) \le 1 \iff v \in N_1(u)$.

Let $R_1, R_2$ be two deterministic finite-state robots with state set $Q$ ($|Q| = k \ge 1$). To make the lower bound hold for the weakest *and* strongest standard variants of the MFCS 2018 model simultaneously, we grant $(R_1, R_2)$:
- possibly **distinct** transition functions $\delta_1, \delta_2$;
- a **global compass** (which subsumes robots maintaining initial orientation);
- **full mutual state visibility**: when $R_i$ at $p_i$ performs a look-compute-move step, it observes for each of the seven offsets in $N_1(p_i)$ whether a tile exists, whether $R_{3-i}$ occupies it, and (if so) $R_{3-i}$'s current state $q_{3-i}$ and whether $R_{3-i}$ has halted;
- arbitrary fixed initial tiles $p_1^0, p_2^0$ on column $0$ (or one on column $0$ and one on column $\ell - 1$) and initial states $q_1^0, q_2^0 \in Q$;
- either **FIRST-halt** termination (the first robot to halt determines the verdict) or **BOTH-halt** termination (both robots must halt, and their halting states determine the verdict).

A **fair sequential schedule** is a sequence $\sigma = (i_1, i_2, \dots) \in \{1, 2\}^{\mathbb{N}}$ of robot activations such that every robot that never halts is activated infinitely often. (Every fair sequential execution is also a valid execution in semi-synchronous and fully asynchronous models with instantaneous look-compute-move cycles.) A pair $(R_1, R_2)$ **decides** $\ell = f(h)$ if, for every $P(h, \ell)$ ($h \ge 1$, $\ell \ge h$) and every fair sequential schedule $\sigma$, the execution terminates with verdict YES iff $\ell = f(h)$.

> **Theorem 1.** For every $k \ge 1$, no pair of deterministic $k$-state robots $(R_1, R_2)$ as above can decide whether a parallelogram $P(h, \ell)$ satisfies $\ell = f(h)$ for any function $f : \mathbb{N} \to \mathbb{N}$ with $f(x) = \omega(x^{42k^2 + 6k + 2})$.

> **Corollary 1.** No pair of constant-state robots under arbitrary fair sequential activation can decide any superpolynomial function $f(x) = \omega(x^a)$ ($\forall a \in \mathbb{N}$). In particular, two robots cannot recognize the exponential power-tower functions of Theorem 6 of Gmyr et al. (2018) that a single robot with two pebbles recognizes.

> **Corollary 2.** For every fixed $h \ge 1$ (in particular, line segments $h = 1$) and $k \ge 1$, any length language $L \subseteq \{\ell \in \mathbb{N} : \ell \ge h\}$ decided by two $k$-state robots under arbitrary fair sequential activation is eventually periodic, with period dividing $D b$ where $b \le (14k^2 h)^{42k^2 + 6k}$ and $D = \mathrm{lcm}(1, 2, \dots, 392k^4 h^2)$.

## Scope and Non-Claims

Theorem 1 settles the superpolynomial / Table 1 separation between two fair-scheduled robots and a single robot with two pebbles, and Corollary 2 settles constant-height strips. It does **not** establish exact class inclusion "two robots $\subseteq$ one robot with one pebble" for non-superpolynomial functions $f(x) = O(x^{42k^2+6k+2})$ or for general non-parallelogram tile structures.

---

## 2. Lemma 1: Isolated and Coupled Periodicity on the Infinite Strip

Let $S_h = \{0, \dots, h-1\} \times \mathbb{Z}$ be the doubly-infinite triangular-lattice strip of height $h$. Notice that any robot $R_i$ at tile $(r, c)$ in $P(h, \ell)$ with $1 \le c \le \ell - 2$ observes the exact same tile-occupancy neighborhood as on $S_h$.

**Isolated period sets $D_1, D_2$.** For $i \in \{1, 2\}$ and $(r_0, q_0) \in \{0, \dots, h-1\} \times Q$, execute $R_i$ alone (never observing the other robot) on $S_h$ starting at $(r_0, 0, q_0)$, obtaining $(r_t, c_t, q_t)$ for $t = 0, 1, \dots$. Since $|\{0, \dots, h-1\} \times Q| = kh$, within at most $kh$ steps either $R_i$ halts or there exist $0 \le t_1 < t_2 \le kh$ with $(r_{t_1}, q_{t_1}) = (r_{t_2}, q_{t_2})$. Let $T := t_2 - t_1 \ge 1$ and $\delta := c_{t_2} - c_{t_1}$, so $|\delta| \le T \le kh$.
- If $R_i$ halts before step $t_2$ or $\delta = 0$, define $d_{i,r_0,q_0} := 1$. In the halting case $R_i$ halts within $kh$ steps (hence within columns $[-kh, kh]$); in the $\delta = 0$ case $R_i$ enters a closed loop of length $T \le kh$ contained entirely in columns $[-kh, kh]$ (since $t_1 + u \le t_2 - 1 \le kh - 1$ for all $0 \le u < T$).
- If $\delta \ne 0$, define $d_{i,r_0,q_0} := |\delta| \in \{1, \dots, kh\}$. By translation invariance of $S_h$, for every $q \ge 0$ and $0 \le u < T$,
  $$(r_{t_1 + qT + u}, c_{t_1 + qT + u}, q_{t_1 + qT + u}) = (r_{t_1 + u}, c_{t_1 + u} + q\delta, q_{t_1 + u}).$$
  We call such a trajectory **strictly drifting** in direction $\mathrm{sgn}(\delta)$. For every $t < t_1$, $|c_t| \le t \le kh - 2$; and for $q = 0$, $0 \le u < T$, $\mathrm{sgn}(\delta) c_{t_1 + u} \le t_1 + u \le kh - 1$. Therefore, for every column $c$ satisfying $\mathrm{sgn}(\delta) c \ge kh$ and every integer $m \ge 0$, every visit $t$ to column $c$ (or to $c + m\delta$) satisfies $t = t_1 + qT + u$ with $q \ge 1$, and the map $t \mapsto t + mT$ is an order-preserving bijection from $\{t \ge 0 : c_t = c\}$ onto $\{t \ge 0 : c_t = c + m\delta\}$ preserving $(r_t, q_t)$.

Set $D_i := \{d_{i,r_0,q_0} : (r_0, q_0) \in \{0, \dots, h-1\} \times Q\}$. We claim $|D_i \setminus \{1\}| \le 3k$. For any strictly drifting run with cycle $\mathcal{C} = \{(r_{t_1+u}, c_{t_1+u}, q_{t_1+u}) : 0 \le u < T\}$:
1. If $\mathcal{C}$ visits row $0$ in some state $q^*$, then the deterministic run on $S_h$ starting from $(0, 0, q^*)$ uniquely determines $|\delta|$ (at most $k$ values of $q^*$).
2. If $\mathcal{C}$ visits row $h-1$ in some state $q^*$, then starting from $(h-1, 0, q^*)$ uniquely determines $|\delta|$ (at most $k$ values of $q^*$).
3. If $\mathcal{C}$ visits neither row $0$ nor row $h-1$, then the cycle never observes a row boundary and is vertically translation-invariant; hence $q_{t_1}$ alone uniquely determines $|\delta|$ (at most $k$ values).

Thus $|D_i \setminus \{1\}| \le 3k$ for $i = 1, 2$.

**Coupled period set $D_{\mathrm{pair}}$.** Define a **coupled configuration** on $S_h$ as $(p_1, s)$ where $p_1 = (r_1, c_1)$ is the anchor (the tile of $R_1$) and $s = (q_1, q_2, v, \mathrm{turn})$ records both states, the relative offset $v = p_2 - p_1$ in the 7-element neighborhood $\{\mathrm{SELF}, \mathrm{N}, \mathrm{NE}, \mathrm{SE}, \mathrm{S}, \mathrm{SW}, \mathrm{NW}\}$, and the next robot to activate $\mathrm{turn} \in \{1, 2\}$. The number of coupled local states $s$ is $K_{\mathrm{pair}} := 2 \cdot 7 \cdot k^2 = 14k^2$. Set
$$M := K_{\mathrm{pair}} h = 14 k^2 h.$$
Execute $(R_1, R_2)$ on $S_h$ starting at $((r_1^0, 0), s_0)$ under strict alternation ($\mathrm{turn} \leftarrow 3 - \mathrm{turn}$ after each step), stopping if either robot halts or if $\mathrm{dist}_G(p_1, p_2) = 2$. Since $|\{0, \dots, h-1\} \times S| = M$, within at most $M$ steps either the run stops (halt or separation) or there exist $0 \le t_1 < t_2 \le M$ with $(r_{1,t_1}, s_{t_1}) = (r_{1,t_2}, s_{t_2})$. Let $\delta := c_{1,t_2} - c_{1,t_1}$ ($|\delta| \le M$).
- If the run stops or $\delta = 0$, define $d^{\mathrm{pair}}_{r_1^0, s_0} := 1$ (either stopping or entering a closed loop entirely within anchor columns $[-M, M]$).
- If $\delta \ne 0$, define $d^{\mathrm{pair}}_{r_1^0, s_0} := |\delta| \in \{1, \dots, M\}$. The pair drifts rigidly with period $|\delta|$ along $S_h$ while staying coupled forever, obeying the same order-preserving shift bijection for anchor columns $c$ with $\mathrm{sgn}(\delta) c \ge M$.

Set $D_{\mathrm{pair}} := \{d^{\mathrm{pair}}_{r_1^0, s_0}\}$. We claim $|D_{\mathrm{pair}} \setminus \{1\}| \le 3 K_{\mathrm{pair}} = 42 k^2$. For any drifting coupled cycle $\mathcal{C}$:
1. If $\min(r_1, r_2) = 0$ at some step of $\mathcal{C}$ with state $s^* = (q_1, q_2, v, \mathrm{turn})$, then $r_1 = \max(0, -v_r)$ is uniquely determined by $v$, so $s^*$ uniquely determines $|\delta|$ (at most $K_{\mathrm{pair}}$ values).
2. If $\max(r_1, r_2) = h - 1$ at some step of $\mathcal{C}$ with state $s^*$, then $r_1 = h - 1 - \max(0, v_r)$ is uniquely determined by $v$, so $s^*$ uniquely determines $|\delta|$ (at most $K_{\mathrm{pair}}$ values).
3. If $0 < r_1, r_2 < h - 1$ throughout $\mathcal{C}$, then the cycle never observes a row boundary and is vertically translation-invariant, so $s_{t_1}$ alone uniquely determines $|\delta|$ (at most $K_{\mathrm{pair}}$ values).

**Block length $b$.** Set $e(k) := 42 k^2 + 6k$, $b_0 := \mathrm{lcm}(D_1 \cup D_2 \cup D_{\mathrm{pair}})$, and
$$b := \begin{cases} b_0 & \text{if } b_0 > 2M + 2, \\ (2M + 3) b_0 & \text{otherwise.} \end{cases}$$
Then $b > 2M + 2$, every period in $D_1 \cup D_2 \cup D_{\mathrm{pair}}$ divides $b$, and since $|(D_1 \cup D_2 \cup D_{\mathrm{pair}}) \setminus \{1\}| \le 3k + 3k + 42k^2 = e(k)$ with every element at most $M$, we have $b_0 \le M^{e(k)}$. In the second branch, $b = (2M + 3) b_0 \le (2M + 3)^2 < 9 M^2 < M^3 \le M^{e(k)}$ (since $M \ge 14$ and $e(k) \ge 48$). Thus in both cases,
$$b \le M^{e(k)} = (14 k^2 h)^{42 k^2 + 6k}.$$
Note also that $kh + 1 \le 14 k^2 h = M$ for all $k, h \ge 1$.

---

## 3. Block Decomposition and Adversarial Fair Schedule

Let $P = P(h, \ell)$ with $\ell \ge 8b$. Partition the columns $\{0, \dots, \ell - 1\}$ into:
- Left outer block $O_\ell = [0, \ell_0 - 1]$ with $\ell_0 := b + ((\ell - 2b) \bmod b) \in [b, 2b - 1]$;
- Inner blocks $I_1, \dots, I_N$, each of length $b$, where $N := \lfloor (\ell - 2b) / b \rfloor \ge 6$ and $I_j = [\ell_0 + (j-1)b, \ell_0 + jb - 1]$;
- Right outer block $O_r = [\ell - b, \ell - 1]$ of length $b$.

For any column $c$ in an inner block $I_j$, define its block offset $\tilde{c} := (c - \ell_0) \bmod b \in \{0, \dots, b - 1\}$. Define the outer zones $O_\ell' := O_\ell \cup I_1$ and $O_r' := I_N \cup O_r$, the strictly inner region $\mathcal{I} := I_2 \cup \dots \cup I_{N-1}$, and the buffered zones $O_\ell'' := O_\ell \cup I_1 \cup I_2$ and $O_r'' := I_{N-1} \cup I_N \cup O_r$. Since $N \ge 6$, $O_\ell''$ and $O_r''$ are separated by at least $2b$ columns. For any integer $d \ge 1$, the pumped parallelogram $P' = P(h, \ell + db)$ has the exact same $O_\ell$ (length $\ell_0$), the exact same $O_r$ (length $b$), and $N + d$ inner blocks of length $b$.

### Canonical Pause and Loop-Intersection Rules

When robot $R_a$ runs alone on $P \setminus N_1(p_p)$ (with $R_p = R_{3-a}$ fixed at $p_p$) starting from $(p_a, q_a)$, finiteness of $P$ ensures that within finitely many steps $R_a$ either:
1. enters $N_1(p_p)$ (**MEET**);
2. halts (**HALT**); or
3. repeats a `(tile, state)` pair, entering a simple directed cycle $L_a$ of `(tile, state)` pairs completely disjoint from $N_1(p_p)$ (**LOOP**).

In the **LOOP** case, define the **canonical pause point** $(p_a^*, q_a^*)$ on $L_a$ as follows:
- If $L_a$ visits column $0$, let $(p_a^*, q_a^*)$ be the first `(tile, state)` of $L_a$ on column $0$ (in the order visited after entering $L_a$; equivalently, the first wall-visit tuple `(side, r, q)` on column $0$ in the cycle).
- Else if $L_a$ visits column $\ell - 1$, let $(p_a^*, q_a^*)$ be the first `(tile, state)` of $L_a$ on column $\ell - 1$.
- Else ($L_a$ is **strictly interior**, visiting neither column $0$ nor column $\ell - 1$), let $(p_a^*, q_a^*)$ be the first `(tile, state)` of $L_a$ visited upon entering $L_a$.

Note that if $L_a$ is strictly interior, then $R_a$ never observed a left/right wall before entering $L_a$, so by Lemma 1 every tile of $L_a$ has column within $kh - 1$ of $c(p_a)$.

### The Adversarial Schedule $\sigma$

Maintain the current positions $(p_1, p_2)$, states $(q_1, q_2)$, halt flags, and next-mover variable $\mathrm{turn} \in \{1, 2\}$ (initially $\mathrm{turn} = 1$). Stop once the termination condition holds (FIRST-halt: either robot halted; BOTH-halt: both robots halted). Otherwise:

- **One-halted mode (BOTH-halt only):** If $R_a$ has halted at $p_a^*$ and $R_p$ has not, activate $R_p$ alone on $P$. If $R_p$ halts, finish; if $R_p$ enters a cycle (either disjoint from $N_1(p_a^*)$ or visiting $N_1(p_a^*)$), continue activating $R_p$ forever.
- **Rule A (Coupled, $\mathrm{dist}_G(p_1, p_2) \le 1$):** Activate $R_{\mathrm{turn}}$ once and flip $\mathrm{turn} \leftarrow 3 - \mathrm{turn}$.
- **Rule B (Separated, $\mathrm{dist}_G(p_1, p_2) \ge 2$):** Set $a := \mathrm{turn}$ and $p := 3 - a$. Run $R_a$ alone against fixed $p_p$ until **HALT**, **MEET**, or **LOOP** ($L_a$):
  - **HALT / MEET:** Update $(p_a, q_a)$ (and halt flag if HALT), and set $\mathrm{turn} \leftarrow p$.
  - **LOOP ($L_a$):** Advance $R_a$ along $L_a$ to its canonical pause point $(p_a^*, q_a^*)$ (since $L_a \cap N_1(p_p) = \emptyset$, $R_a$ never observes $R_p$), pause $R_a$ there, and run $R_p$ alone against fixed $p_a^*$ until **HALT**, **MEET**, or **LOOP** ($L_p$):
    - **HALT / MEET:** Update $(p_p, q_p)$ (and halt flag if HALT), and set $\mathrm{turn} \leftarrow a$.
    - **LOOP ($L_p$):** Canonicalize $L_p$ to start at $(p_p^*, q_p^*)$.
      - If $\mathrm{dist}_G(L_a, L_p) \ge 2$ (no tile of $L_p$ lies in $N_1(L_a)$), alternate running $R_a$ once around $L_a$ and $R_p$ once around $L_p$ forever.
      - Otherwise, let $(u_p, q_p')$ be the first element along the rotated cycle $L_p$ (starting at $(p_p^*, q_p^*)$) whose tile lies in $N_1(L_a)$. Advance $R_p$ along $L_p$ to $(u_p, q_p')$ (valid since $L_p \cap N_1(p_a^*) = \emptyset$) and pause $R_p$ at $u_p$. Then let $(u_a, q_a')$ be the first element along the rotated cycle $L_a$ (starting at $(p_a^*, q_a^*)$) whose tile lies in $N_1(u_p)$, advance $R_a$ along $L_a$ to $(u_a, q_a')$ (valid since no earlier element lies in $N_1(u_p)$), and set $\mathrm{turn} \leftarrow p$.
      *(Special case for outer-zone symmetry when both $L_a$ and $L_p$ hit walls $\{0, \ell-1\}$: to ensure the meeting point lies in an identical zone of $P$ and $P'$, use the following deterministic priority: if there exists any element $(v_p, q_p')$ of the rotated cycle $L_p$ with $v_p \in O_\ell' \cup O_r'$ and $v_p \in N_1(L_a)$, let $(u_p, q_p')$ be the first such element along $L_p$ (starting from $(p_p^*, q_p^*)$); otherwise, since every interior segment of $L_a$ and $L_p$ is strictly drifting with period dividing $b$, any witness pair $(v_a, v_p) \in L_a \times L_p$ with $v_p \in I_j$ ($2 \le j \le N-1$) and $v_p \in N_1(v_a)$ has a $b$-shifted copy in $I_2$, so let $(u_p, q_p')$ be the first element along $L_p$ with $u_p \in I_2$ and $u_p \in N_1(L_a)$. Advancing $R_p$ along $L_p$ to $(u_p, q_p')$ and then $R_a$ along $L_a$ to the first element in $N_1(u_p)$ is valid and lands in $O_\ell' \cup I_2 \cup I_{N-1} \cup O_r'$ identically on $P$ and $P'$ up to $+db$ on the right.)*

**Lemma 2 (Fairness).** Every execution produced by $\sigma$ is a valid fair sequential execution.

*Proof.* Every move obeys the exact deterministic look-compute-move rules of $(R_1, R_2)$ (during every solo advance along a cycle or path, the moving robot never enters the $N_1$-neighborhood of the paused robot until the designated stop tile). For fairness: in one-halted mode, the lone non-halted robot is activated forever. If the execution alternates disjoint loops $L_a, L_p$, both robots are activated infinitely often. Otherwise, every finite Rule A step flips $\mathrm{turn}$, and every Rule B invocation ends either by activating both $R_a$ and $R_p$ (LOOP–HALT, LOOP–MEET, or LOOP–LOOP) or by flipping $\mathrm{turn} \leftarrow p$ (HALT or MEET), ensuring no non-halted robot can be skipped for two consecutive phases. Hence every robot that never halts is activated infinitely often. $\square$

---

## 4. Lemma 3: Block-Shift Invariance of Inner Macro-Steps

Consider a coupled state $w = (r_1, c_1, q_1, q_2, v, \mathrm{turn})$ with anchor $c_1 \in \mathcal{I} = I_2 \cup \dots \cup I_{N-1}$ (say $c_1 \in I_j$ with $2 \le j \le N-1$). Define one **macro-step** $F(w)$ as executing $\sigma$ from $w$ until the first moment that either:
1. the robots are again coupled at a new state $w' = (r_1', c_1', q_1', q_2', v', \mathrm{turn}')$ (either back in $\mathcal{I}$ or newly entering $O_\ell' \cup O_r'$);
2. a robot pauses at a wall tile $p_a^* \in \{0, \ell-1\}$ (on a wall-touching cycle $L_a$) while $R_p$ enters column $0$ or column $\ell - 1$ (leaving $\mathcal{I}$); or
3. a robot halts (entering termination / one-halted mode).

**Lemma 3.** From any coupled state $w$ with anchor $c_1 \in I_j$ ($2 \le j \le N-1$):
1. In outcome (1), $|c_1' - c_1| \le 2M$, except when (i) the pair drifts coupled throughout Rule A into $O_\ell' \cup O_r'$, or (ii) in Rule B `(B3)`, $R_a$ pauses on a wall tile $p_a^*$ (on column $0$ or $\ell - 1$) and $R_p$ meets $N_1(p_a^*)$ in $O_\ell \cup O_r$ (without first hitting a wall outside $N_1(p_a^*)$).
2. For any integer $d \ge 0$ and block index $j' \in \{2, \dots, N + d - 1\}$, running $F$ from the block-shifted state $w^{(j')} = (r_1, c_1 + (j'-j)b, q_1, q_2, v, \mathrm{turn})$ on $P' = P(h, \ell + db)$ produces the exact same outcome type, exact same local state $(r_1', \tilde{c}_1', q_1', q_2', v', \mathrm{turn}')$ (with column offset shifted by $(j'-j)b$ for interior outcomes, unchanged for left-outer outcomes, and shifted by $+db$ for right-outer outcomes), and exact same halting state in outcome (3) (including the entire subsequent one-halted run of $R_p$ against the fixed halted tile $p_a^*$), under the following shift hypotheses (with $\mathcal{I}' := I_2 \cup \dots \cup I_{N+d-1}$):
   - *(a) Interior-staying step ($F(w) \in \mathcal{I}$):* holds for every $j' \in \{2, \dots, N + d - 1\}$ such that the shifted Rule A anchor prefix and the shifted target column $c_1' + (j'-j)b$ remain in $\mathcal{I}'$ (automatically satisfied whenever $c_1 + (j'-j)b$ stays at distance $> 2M$ from both boundaries of $\mathcal{I}'$, or has distance to both boundaries of $\mathcal{I}'$ at least as large as $c_1$'s distance to the corresponding boundaries of $\mathcal{I}$).
   - *(b) Short Rule A exit into $O_\ell'$ or $O_r'$ (with $|c_1' - c_1| \le M$, hence from $I_2$ to $O_\ell'$ or from $I_{N-1}$ to $O_r'$):* holds at the boundary-preserving index $j' = j$ (for a left exit into $O_\ell'$) or $j' = j + d$ (for a right exit into $O_r'$).
   - *(c) Long Rule A coupled drift (distance $> M$ to the exited outer zone), Rule B `(B3)` wall-pause meeting in $O_\ell \cup O_r$, outcome (2), or outcome (3):* holds for every $j' \in \{2, \dots, N + d - 1\}$ such that the shifted Rule A anchor prefix remains in $\mathcal{I}'$ (and, for a long Rule A coupled drift, $c_1 + (j'-j)b$ remains at distance $\ge M$ from the exited outer zone). In particular, this holds unconditionally for all $j' \in \{3, \dots, N + d - 2\}$, and whenever $c_1 + (j'-j)b$ has distance to both boundaries of $\mathcal{I}'$ at least as large as $c_1$'s distance on $P$ (or the same distance to the exited boundary and at least as large to the opposite boundary).

*Proof.* Since $b > 2M + 2$ and $c_1 \in [\ell_0 + b, \ell - 2b)$, we have $c_1 - 2M \ge \ell_0 + 2$ and $c_1 + 2M < \ell - b - 2$. In particular, every tile within $2M$ columns of $c_1$ lies strictly inside $I_1 \cup \dots \cup I_N$ (at distance at least $b > kh$ from both walls $0$ and $\ell - 1$ when $c_1 \in I_j$ with $2 \le j \le N-1$).

- **Rule A phase:** While coupled, $(R_1, R_2)$ evolve on $S_h$ (since $c_1 \in [2, \ell-3]$ throughout $\mathcal{I}$). By Lemma 1, within $M$ steps they either:
  - halt (purely local, identical for all $j', d$);
  - enter a closed loop within $M$ columns of $c_1$ (impossible for a decider by Lemma 2, since alternating forever is fair and non-halting);
  - drift strictly with period $\delta \in D_{\mathrm{pair}}$ ($\delta \mid b$) all the way into $O_\ell'$ or $O_r'$ (whenever $c_1 + (j'-j)b$ lies at distance $\ge M$ from the exited boundary, Lemma 1 ensures the entry `(r_1', \tilde{c}_1', s')` into $O_\ell'$ or $O_r'$ is invariant under shifting $c_1$ by $(j'-j)b$ and $\ell$ by $db$; for a short exit of distance $\le M$ from $I_2$ to $O_\ell'$ or from $I_{N-1}$ to $O_r'$, the relative distance to the exited boundary is identical at fixed $j' = j$ on the left or $j' = j + d$ on the right, shifted by $+db$ at $O_r'$); or
  - separate ($\mathrm{dist}_G = 2$) at some $(p_1, p_2)$: since $R_1$ and $R_2$ alternate across at most $M$ Rule A steps (with $M = 14k^2 h$ even), each robot moves at most $M/2$ times, giving $|c(p_1) - c_1| \le M/2$, $|c(p_2) - c_1| \le M/2 + 1 \le M$, and $|c(p_2) - c(p_1)| \le 2$ (in particular, both $c(p_a), c(p_p)$ lie within $M/2 + 1 \le M + 1$ of $c_1$).

- **Rule B phase** (starting with $|c(p_a) - c_1|, |c(p_p) - c_1| \le M + 1$): Run $R_a$ alone on $P \setminus N_1(p_p)$.
  - *(B1) $R_a$ meets $N_1(p_p)$ without hitting wall $0$ or $\ell - 1$:* Since $|c(p_p) - c(p_a)| \le 2$, the target zone $N_1(p_p)$ lies within columns $[c(p_a) - 3, c(p_a) + 3]$. Suppose $R_a$ reaches some step $t$ with $c_t > c(p_a) + kh + 3$ (symmetrically, $c_t < c(p_a) - kh - 3$) without hitting a wall or $N_1(p_p)$. By Lemma 1, on $S_h$ the robot enters a cycle of length $T = t_2 - t_1 \le kh$ at some step $t_1 \le kh - 1$ with shift $\delta$. Since $|c_{t'} - c(p_a)| \le t' \le kh - 2 < kh + 3$ for all $t' < t_1$, we must have $t \ge t_1$; moreover $\delta \ge 1$ (since if $\delta \le 0$, then $c_{t_1 + qT + u} \le c_{t_1 + u} \le c(p_a) + kh - 1$ for all $q \ge 0$, contradicting $c_t > c(p_a) + kh + 3$). Writing $t = t_1 + q_0 T + u_0$, every step $t' = t_1 + qT + u \ge t$ satisfies $t' - t = (q - q_0)T + (u - u_0)$: if $t' \le t + T$, then $c_{t'} \ge c_t - (t' - t) \ge c_t - T \ge c_t - kh > c(p_a) + 3$; and for all $t' > t + T$, shifting back by multiples of $T$ reduces $c_{t'}$ by multiples of $\delta \ge 1$ into $[t, t + T]$, so again $c_{t'} > c(p_a) + 3 \ge c(p_p) + 1$. Thus $R_a$ can never return to $N_1(p_p)$ before hitting wall $\ell - 1$ (and symmetrically for westbound drift). Consequently $R_a$ stays within $kh + 3$ columns of $p_a$ (hence strictly inside $[\ell_0 + 2, \ell - b - 2)$ since $M + 1 + kh + 3 < 2M$), giving a purely local transition with $|c_1' - c_1| \le M + 1 + (kh + 3) + 1 = M + kh + 5 \le 2M$.
  - *(B2) $R_a$ enters a strictly interior loop $L_a$ (disjoint from $N_1(p_p)$ and both walls):* Every tile of $L_a$ has column within $kh - 1$ of $c(p_a)$, hence within $M + kh$ of $c_1$. Pause $R_a$ at $(p_a^*, q_a^*) \in L_a$ and run $R_p$ against $p_a^*$.
    - *(B2a) $R_p$ meets $N_1(p_a^*)$ without hitting a wall:* Purely local, $|c_1' - c_1| \le M + kh + 1 \le 2M$.
    - *(B2b) $R_p$ enters a strictly interior loop $L_p$ without hitting a wall or $N_1(p_a^*)$:* By fairness (Lemma 2), $\mathrm{dist}_G(L_a, L_p) \le 1$ (otherwise $\sigma$ runs forever). The lexicographic meeting $(u_p, u_a)$ lies in $N_1(L_a)$, hence purely local with $|c_1' - c_1| \le M + kh + 1 \le 2M$.
    - *(B2c) $R_p$ hits wall $0$ or $\ell - 1$ (without hitting $N_1(p_a^*)$):* Since $c(p_p) \ge \ell_0 + b - M - 1 > 3M + 3 > kh$ and $\ell - 1 - c(p_p) > 3M + 3 > kh$, Lemma 1 guarantees that $R_p$ reaches the wall in its strictly drifting periodic regime (period dividing $b$), so the wall-entry `(side, r, q)` is independent of $j'$ and $d$. On every subsequent wall-to-wall segment, $R_p$ leaves wall $0$ (resp. $\ell-1$) and enters its drifting cycle within $kh < b$ columns (inside $O_\ell$, resp. $O_r$). Since $L_a \cup N_1(L_a) \subseteq I_{j-1} \cup I_j \cup I_{j+1} \subseteq [\ell_0 + 1, \ell - b - 1)$, every visit of $R_p$ to $N_1(L_a)$ occurs strictly inside its periodic regime (period dividing $b$). Hence the entire sequence of wall visits and the exact order and relative offsets of all visits of $R_p$ to $N_1(L_a)$ are invariant under all $j' \in \{2, \dots, N-1\}$ and $d \ge 0$. In particular:
      - if $R_p$ returns and hits $N_1(p_a^*)$, then $|c_1' - c_1| \le M + kh + 1 \le 2M$ and the result is shift-invariant;
      - if $R_p$ enters a loop $L_p$ touching wall $0$ or $\ell - 1$ (note a closed loop touching a wall stays within $kh < b$ columns of that wall, at distance $\ge 2$ from $L_a$, which is impossible by Lemma 2, so $L_p$ must be a wall-to-wall drifting loop), its canonical wall pause tile $p_p^*$ is the first repeating wall state in the invariant wall-visit sequence (taking col $0$ if visited, else col $\ell-1$), so the first $(u_p, q_p') \in L_p \cap N_1(L_a)$ and $(u_a, q_a') \in L_a \cap N_1(u_p)$ are shift-invariant with $|c_1' - c_1| \le M + kh + 1 \le 2M$;
      - if $R_p$ halts (at distance $\le kh$ from a wall, invariant under $j', d$), either FIRST-halt terminates with the exact same state, or in BOTH-halt mode $R_a$ loops forever in $L_a$ disjoint from $N_1(p_p^*)$ (impossible by Lemma 2).
    - *(B2d) $R_p$ halts without hitting a wall or $N_1(p_a^*)$:* Purely local (within $kh$ columns of $p_p$, invariant under $j', d$). In BOTH-halt mode, $L_a$ must meet $N_1(p_p^*)$ (else non-halting), so $R_a$ advances locally along $L_a$ to the first tile in $N_1(p_p^*)$ and continues on $P$ against fixed $p_p^*$, with every wall crossing invariant by Lemma 1.
  - *(B3) $R_a$ hits wall $0$ or $\ell - 1$ (without hitting $N_1(p_p)$ or halting):* Exactly as in (B2c) with $L_a$ replaced by the singleton $\{p_a\}$: $R_a$'s wall-visit sequence and relative visits to $N_1(p_p)$ are invariant under $j', d$.
    - If $R_a$ hits $N_1(p_p)$, then $|c_1' - c_1| \le M + 2 \le 2M$ (shift-invariant).
    - If $R_a$ enters a wall-touching loop $L_a$ (disjoint from $N_1(p_p)$), it pauses at the invariant canonical wall tile $p_a^*$ (on col $0$ or $\ell-1$) and runs $R_p$ from $p_p$:
      - if $R_p$ enters a strictly interior loop $L_p$ (within $kh - 1$ of $p_p$), then $L_a$ must be a wall-to-wall drifting loop meeting $L_p$ (else non-halting); the invariant lexicographic meeting $(u_a, u_p)$ yields $|c_1' - c_1| \le M + kh + 1 \le 2M$;
      - if $R_p$ meets $N_1(p_a^*)$ (at column $1$ or $0$ when $c(p_a^*) = 0$, or at column $\ell - 2$ or $\ell - 1$ when $c(p_a^*) = \ell - 1$) without first hitting a wall outside $N_1(p_a^*)$: since $c(p_p)$ lies at distance $> b - M > kh$ from both walls, Lemma 1 ensures $R_p$ reaches $N_1(p_a^*)$ in its strictly drifting periodic regime (period dividing $b$), producing outcome (1) with an invariant coupled state in $O_\ell$ (unchanged) or $O_r$ (shifted by $+db$) and $\mathrm{turn} = a$ (under the shift hypothesis of item 2(c));
      - if $R_p$ hits column $0$ or $\ell - 1$ outside $N_1(p_a^*)$, it arrives in an invariant `(side, r, q)` (outcome (2)), and the subsequent outer-zone phase resumes the in-progress Rule B solo run of $R_p$ against the paused wall tile $p_a^*$ (and fixed cycle $L_a$) from that invariant `(side, r, q)` wall entry;
      - if $R_p$ halts locally (within $kh$ of $p_p$), outcome (3) is invariant (and in BOTH-halt mode $L_a$ must meet $N_1(p_p^*)$ identically for all $j', d$).
    - If $R_a$ halts (within $kh$ of a wall), outcome (3) is invariant (and in BOTH-halt mode any subsequent wall trips of $R_p$ against fixed $p_a^*$ are invariant).
  - *(B4) $R_a$ halts without hitting a wall or $N_1(p_p)$:* Purely local within $kh$ of $p_a$. In FIRST-halt mode we stop identically; in BOTH-halt mode $R_p$ runs on $P$ against fixed $p_a^*$, and by Lemma 1 every round trip between $p_a^*$ and walls $0, \ell - 1$ (and any local or near-wall halt) is invariant under all $j' \in \{2, \dots, N-1\}$ and $d \ge 0$. $\square$

The exact same periodicity argument verifies invariance of **outer-zone phases** (where the checkpoint is either coupled in $O_\ell' \cup O_r'$, or separated-with-wall with $R_a$ paused/halted in $O_\ell \cup O_r$ — on wall $0$ or $\ell - 1$, or in a strictly interior loop within $kh$ of a wall — and $R_p$ on wall $0$ or $\ell - 1$ or in $O_\ell' \cup O_r'$): any interior excursion of a lone robot without hitting the other robot either stays within $kh < b$ columns (inside $O_\ell''$ or $O_r''$, which are identical on $P$ and $P'$ up to $+db$ on $O_r''$) or drifts with period dividing $b$ across all inner blocks to the opposite outer zone; and any wall-to-wall loop-intersection pair $(v_a, v_p)$ is shifted into $O_\ell' \cup I_2 \cup I_{N-1} \cup O_r'$, matching identically on $P$ and $P'$ up to $+db$ on the right.

---

## 5. Proof of Theorem 1 and Corollaries

**Proof of Theorem 1.** Suppose for contradiction that $(R_1, R_2)$ decides $\ell = f(h)$ for some $f(x) = \omega(x^{42k^2 + 6k + 2})$. Let $M = 14 k^2 h$ and $b \le M^{42k^2 + 6k}$ be as in Lemma 1. Then
$$\frac{f(h)}{b} \ge \frac{f(h)}{(14 k^2 h)^{42k^2 + 6k}} = \omega(h^2).$$
Choose $h \ge 1$ large enough that $P = P(h, f(h))$ satisfies $f(h) \ge 8b$ and $N - 3 = \lfloor (f(h) - 2b)/b \rfloor - 3 > 392 k^4 h^2$.

Run the fair sequential schedule $\sigma$ (Section 3) on $P = P(h, f(h))$. Since $(R_1, R_2)$ is a decider and $\sigma$ is fair (Lemma 2), $\sigma$ terminates in finitely many steps with verdict **YES**. Decompose this finite run into macro-phases $\pi_1, \dots, \pi_m$, where each $\pi_i$ either:
- stays entirely in outer-zone checkpoints (ending at the next outer-zone checkpoint, at termination, or upon entering a coupled state $w_0 \in I_2 \cup I_{N-1}$), in which case set $d_i := 1$; or
- starts at a coupled state $w_0 \in I_2$ (or symmetrically $w_0 \in I_{N-1}$) and iterates $w_{r+1} = F(w_r)$ through $\mathcal{I}$ until leaving $\mathcal{I}$ (via outcome (1) into $O_\ell' \cup O_r'$, or outcome (2)) or terminating (outcome (3)).

For a phase $\pi_i$ starting at $w_0 \in I_2$:
- **Case 1 (Does not reach $O_r'$):** If $\pi_i$ exits back into $O_\ell'$, hits outcome (2), or terminates before any $w_r$ enters $O_r'$, set $d_i := 1$. By Lemma 3 item 2 (with $j' = j$ when $w_0 \in I_2$, and symmetrically $j' = j + d$ when $w_0 \in I_{N-1}$), every step $w_0, \dots, w_t$ runs identically on $P' = P(h, f(h) + db)$ for any $d \ge 1$.
- **Case 2 (Direct jump to $O_r'$ from $I_2, \dots, I_{N-2}$):** If, for some $t \ge 0$ with $w_0, \dots, w_t \in \mathcal{I}$ and $w_t \in I_j$ for some $2 \le j \le N - 2$ (and before the inner blocks $I_3, \dots, I_{N-1}$ are all visited by $\le 2M$ steps), the step $F(w_t)$ jumps directly into $O_r'$ with $|c_{t+1} - c_t| > 2M$ — either by drifting coupled straight through Rule A into $O_r'$, or via a Rule B `(B3)` wall-pause meeting into $O_r$ — set $d_i := 1$. Since $j \le N - 2$, the horizontal distance from $w_t$ to $O_r'$ is greater than $b > M$ (and greater than $b > kh$ to both walls); thus by Lemma 3 item 2(a) at $j' = j$ on $w_0, \dots, w_{t-1}$ and Lemma 3 item 2(c) at $j' = j$ on $F(w_t)$, $F(w_t)$ enters $O_r'$ (resp. $O_r$) in the exact same local state (shifted by $+db$) on $P'$ for any $d \ge 1$. (If instead such a direct jump leaves from $w_t \in I_{N-1}$, then every block $I_3, \dots, I_{N-1}$ has already been entered by steps of size $\le 2M$, so Case 3 applies.)
- **Case 3 (Visits all of $I_3, \dots, I_{N-1}$ via steps of size $\le 2M$):** Since every step preceding the exit to $O_r'$ satisfies $|c_{r+1} - c_r| \le 2M < b$ (Lemma 3), for every inner block $I_j$ with $j \in \{3, 4, \dots, N-1\}$ there is a first index $r_j$ such that $c_{r_j} \in I_j$, and it satisfies $0 \le \tilde{c}_{r_j} < 2M$. The reduced tuple $\tilde{w}_{r_j} := (r_{1,r_j}, \tilde{c}_{r_j}, q_{1,r_j}, q_{2,r_j}, v_{r_j}, \mathrm{turn}_{r_j})$ takes at most
  $$h \cdot (2M) \cdot K_{\mathrm{pair}} = h \cdot (28 k^2 h) \cdot (14 k^2) = 392 k^4 h^2 < N - 3$$
  distinct values. By the pigeonhole principle, there exist $3 \le j_1 < j_2 \le N - 1$ with $\tilde{w}_{r_{j_1}} = \tilde{w}_{r_{j_2}}$. Set $s := r_{j_1}$, $t' := r_{j_2}$ ($s < t'$, $c_s < c_{t'}$), and
  $$d_i := \frac{c_{t'} - c_s}{b} = j_2 - j_1 \ge 1.$$
  Notice that for every $u \in \{0, \dots, t' - s - 1\}$, $w_{s+u} \in \mathcal{I}$ and $w_{s+u+1} \in \mathcal{I}$ (so $\ell_0 + b \le c_{s+u} < \ell - 2b$). By Lemma 3 item 2(a) and induction, after reaching $w_s$, the trajectory repeats the chunk $(w_s, \dots, w_{t'-1})$ shifted east by $d_i b$ columns per cycle until the first pair $(q^*, u^*)$ with $q^* \ge 1$ and $0 \le u^* < t' - s$ at which the step from $w_{s+u^*} + q^* d_i b$ exits $\mathcal{I}$ (either entering $O_r'$ at $c_{s+u^*} + q^* d_i b$ via a step of size $\le 2M$, a short or long Rule A coupled drift east, or a `(B3)` wall-pause meeting into $O_r$; entering $O_\ell'$ via a long Rule A coupled drift west or a `(B3)` wall-pause meeting into $O_\ell$; or hitting outcome (2) or (3)). Note it cannot make a short exit west into $O_\ell'$ because $q^* \ge 1$ gives $c_{s+u^*} + q^* d_i b \ge \ell_0 + 2b$, at distance $> b > 2M$ from $O_\ell'$.

  Now let $d$ be any positive integer with $d_i \mid d$, and write $d = \alpha d_i$ ($\alpha \ge 1$). On $P' = P(h, f(h) + db)$ (length $\ell' = \ell + db$), for every $0 \le q < \alpha$ and $0 \le u < t' - s$, we have
  $$c_{s+u} + q d_i b \le (\ell - 2b - 1) + (\alpha - 1) d_i b \le \ell' - 3b - 1,$$
  which has distance $> b > 2M$ from $\ell' - 2b$ (excluding mid-step Rule A exits during cycles $0, \dots, \alpha - 1$), and its target $c_{s+u+1} + q d_i b \le c_{s+u} + q d_i b + 2M < \ell' - 2b$ stays in $\mathcal{I}'$, while distance to $\ell_0 + b$ is at least $c_{s+u}$'s distance on $P$; hence by Lemma 3 item 2(a) every step in cycles $0, \dots, \alpha - 1$ executes identically (shifted by $q d_i b$). For every $(q, u) <_{\mathrm{lex}} (q^*, u^*)$, the state $w_{s+u} + (q + \alpha) d_i b = (w_{s+u} + q d_i b) + db$ sits at the exact same offset from $\ell' - 2b$ as $w_{s+u} + q d_i b$ sits from $\ell - 2b$ and strictly farther from $\ell_0 + b$, so by Lemma 3 item 2(a) it also remains in $\mathcal{I}'$ and executes identically. At $(q^* + \alpha, u^*)$, the step begins from $w_{s+u^*} + (q^* + \alpha) d_i b = (w_{s+u^*} + q^* d_i b) + db$, at the exact same offset from $\ell' - 2b$ (and $\ell' - 1$) as on $P$ from $\ell - 2b$ (and $\ell - 1$) and at distance $> b > 2M$ from $\ell_0 + b$, and therefore by Lemma 3 item 2(b)–(c) exits $\mathcal{I}'$ into $O_r'$ at the exact same relative state (shifted by $+db$), exits into $O_\ell'$ (via long coupled drift west or `(B3)` wall-pause meeting into $O_\ell$) identically (unchanged), or hits outcome (2) or (3) identically (with column $\ell' - 1$ shifted by $+db$).

*(The case $w_0 \in I_{N-1}$ crossing west to $O_\ell'$ is handled symmetrically using the first entry into each block $I_j$ for $j = N-2, \dots, 2$, where $b - 2M \le \tilde{c}_{r_j} < b$.)*

Finally, define the finite positive integer
$$d := \mathrm{lcm}(d_1, \dots, d_m) \ge 1,$$
and set $P' := P(h, f(h) + db)$. Clearly $f(h) + db > f(h) \ge h$, so $P'$ is a valid parallelogram with length $\ne f(h)$. By induction on $i = 1, \dots, m$, the fair schedule $\sigma$ on $P'$ exits each macro-phase $\pi_i$ in the exact same relative outer-zone state as on $P$ (unchanged on the left, shifted by $+db$ on the right), and in $\pi_m$ terminates with the exact same halting robot(s), halting state(s), and verdict **YES** — contradicting that $(R_1, R_2)$ must reject $P'$ under every fair sequential schedule. $\square$

**Proof of Corollary 1.** Immediate from Theorem 1 since any $f(x) = \omega(x^a)$ ($\forall a \in \mathbb{N}$) satisfies $f(x) = \omega(x^{42k^2 + 6k + 2})$ for every constant $k \ge 1$. $\square$

**Proof of Corollary 2.** Fix $h \ge 1$ and $k \ge 1$, so $M = 14 k^2 h$ and $b \le M^{42k^2 + 6k}$ are constants independent of $\ell$. Set $T := 392 k^4 h^2$ and $D := \mathrm{lcm}(1, 2, \dots, T)$. For any $\ell \ge (T + 7) b$, we have $N = \lfloor (\ell - 2b)/b \rfloor \ge T + 5$, so there are at least $T + 1$ strictly inner blocks $I_3, \dots, I_{T+3}$ with $T + 3 \le N - 2$ (and symmetrically $I_{N-2}, \dots, I_{N-2-T}$ with $N - 2 - T \ge 3$). In Case 2 of the proof of Theorem 1, any direct jump from $w_t \in I_2, \dots, I_{T+2}$ to $O_r'$ (resp. from $I_{N-1}, \dots, I_{N-1-T}$ to $O_\ell'$) with $|c_{t+1} - c_t| > 2M$ — whether via Rule A coupled drift or via Rule B `(B3)` wall-pause meeting into $O_\ell \cup O_r$ — starts at distance at least $2b > M$ (and $> kh$ from both walls), so Lemma 3 item 2(c) applies with $d_i := 1$. In Case 3, apply the pigeonhole principle to the first $T + 1$ blocks ($I_3, \dots, I_{T+3}$ for eastbound crossings, $I_{N-2}, \dots, I_{N-2-T}$ for westbound crossings). Then every $d_i$ satisfies $1 \le d_i \le T$, so $d_i \mid D$ for all $i = 1, \dots, m$. Thus $P(h, \ell)$ and $P(h, \ell + Db)$ yield the exact same verdict under $\sigma$ (whether YES or NO). Hence $\ell \in L \iff \ell + Db \in L$ for all $\ell \ge (T + 7) b$. $\square$

---

## 6. Computational Sanity Verification

The exact integer script [verify.py](verify.py) (zero floats, zero division operators, zero forbidden imports; AST-checked) confirms:
- Exact isolated and coupled period sets $D_1, D_2, D_{\mathrm{pair}}$ on $S_h$ satisfy $|D_i \setminus \{1\}| \le 3k$, $|D_{\mathrm{pair}} \setminus \{1\}| \le 42k^2$, $\max \le M$, rigid cycle translation, and order-preserving column-visit bijections.
- Exact integer algebra $e(k) = 42k^2 + 6k$, $b \le M^{e(k)}$, $kh + 1 \le M$, $h \cdot (2M) \cdot K_{\mathrm{pair}} = 392k^4 h^2$, and $C(k) = 42k^2 + 6k + 2$ for all $k, h \in \{1, \dots, 10\}$.
- Eight concrete finite-state two-robot protocols (coupled bouncing, wall-pause meeting, period-2 diagonal bouncing, leapfrogging, $h=1$ line parity, split start in $O_\ell$/$O_r$, strictly interior loop with wall-to-wall bounce return, and dual wall-to-wall loop intersection) halt fairly with identical first-halter, halting flags, and halting states on $P(h, \ell)$ and $P'(h, \ell + db)$ for $d \in \{1, 3\}$, while a disjoint-loop protocol is flagged `NONHALT` and line-parity sensitivity distinguishes $\ell$ from $\ell + 1$.
