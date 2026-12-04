# Exact Complexity of `SynchroGame on Budget` (`arXiv:1205.2174v2` §4, Open Problem 2)

## Main Theorem

**Theorem (Exact Complexity of `SynchroGame on Budget`).**
Under the standard binary encoding of the weight function $\gamma : Q \times \Sigma \to \mathbb{Z}_+$ and budget $B \in \mathbb{Z}_+$ (Fominykh–Martyugin–Volkov, `arXiv:1205.2174v2` §3, line 584), the decision problem **`SynchroGame on Budget`** (`arXiv:1205.2174v2` §4, lines 748–753) is **$\mathbf{EXPTIME}$-complete** under polynomial-time many-one reductions.

Moreover:
1. The same $\mathbf{EXPTIME}$-completeness holds for the **sum-cost variant** $\gamma_{\mathrm{sum}}(w) := \sum_{q \in Q} \gamma(q, w)$ mentioned in §3 (lines 546–548).
2. If $\gamma$ and $B$ are instead given in **unary**, then `SynchroGame on Budget` is **$\mathbf{PSPACE}$-complete** (both for $\gamma$ and for $\gamma_{\mathrm{sum}}$).

---

## 1. Formal Problem Definition

Let $\mathcal{A} = (Q, \Sigma, \gamma)$ be a deterministic weighted automaton (DWA), where $(Q, \Sigma)$ is a complete deterministic finite automaton (with transition action $(q, a) \mapsto q \cdot a$) and $\gamma : Q \times \Sigma \to \mathbb{Z}_+$ maps each transition to a positive integer ($\gamma(q, a) \ge 1$). For $w = a_1 \cdots a_k \in \Sigma^*$ and $q \in Q$,
$$
\gamma(q, w) := \sum_{i=0}^{k-1} \gamma\bigl(q \cdot (a_1 \cdots a_i),\, a_{i+1}\bigr), \qquad
\gamma(w) := \max_{q \in Q} \gamma(q, w), \qquad
\gamma_{\mathrm{sum}}(w) := \sum_{q \in Q} \gamma(q, w).
$$
In the synchronization game on $\mathcal{A}$ with budget $B \in \mathbb{Z}_+$, Alice and Bob alternate choosing letters $a_1, a_2, \dots \in \Sigma$ (Alice plays $a_1, a_3, \dots$; Bob plays $a_2, a_4, \dots$). Alice wins immediately as soon as $|Q \cdot w| = 1$ (after either Alice's or Bob's move) provided the resulting word $w = a_1 \cdots a_k$ satisfies $\gamma(w) \le B$ (respectively $\gamma_{\mathrm{sum}}(w) \le B$); Bob wins if he either keeps $|Q \cdot w| \ge 2$ indefinitely or forces $\gamma(w) > B$ (respectively $\gamma_{\mathrm{sum}}(w) > B$).

---

## 2. Upper Bound: Membership in $\mathbf{EXPTIME}$ (via $\mathbf{APSPACE} = \mathbf{EXPTIME}$)

**Theorem 1 ($\mathbf{EXPTIME}$ Upper Bound).**
`SynchroGame on Budget` (both for $\gamma$ and for $\gamma_{\mathrm{sum}}$) belongs to $\mathbf{APSPACE} = \mathbf{EXPTIME}$.

**Proof.**
We handle trivial inputs first: if $|Q| = 1$, then $|Q \cdot \varepsilon| = 1$ with $\gamma(\varepsilon) = 0 \le B$ (or if a non-empty word is required, Alice wins iff $\exists a \in \Sigma$ with $\gamma(q_0, a) \le B$); if $|Q| \ge 2$ and $\Sigma = \emptyset$, Alice has no moves and loses. Assume henceforth $|Q| \ge 2$ and $\Sigma \neq \emptyset$.

**Part A (Primary max-cost $\gamma$).**
For any prefix $u \in \Sigma^*$, define the compressed cost vector $c_u : Q \to \{0, 1, \dots, B\} \cup \{\bot\}$ by
$$
c_u(p) := \begin{cases}
\max\{\gamma(q, u) : q \in Q,\; q \cdot u = p\} & \text{if } p \in Q \cdot u, \\
\bot & \text{if } p \notin Q \cdot u.
\end{cases}
$$
**Lemma 1 (Markov Cost Compression).**
For every $u \in \Sigma^*$ and $a \in \Sigma$, $Q \cdot (ua) = (Q \cdot u) \cdot a$, and whenever $\max_{q \in Q} \gamma(q, ua) \le B$,
$$
c_{ua}(p') = \max\bigl\{ c_u(p) + \gamma(p, a) : p \in Q \cdot u,\; p \cdot a = p' \bigr\} \quad \text{for all } p' \in Q \cdot (ua),
$$
and more generally for every $v \in \Sigma^*$,
$$
\gamma(uv) = \max_{p \in Q \cdot u} \bigl( c_u(p) + \gamma(p, v) \bigr).
$$
*Proof of Lemma 1.* For every $q \in Q$, $\gamma(q, uv) = \gamma(q, u) + \gamma(q \cdot u, v)$. Grouping by $p = q \cdot u \in Q \cdot u$ gives
$$
\max_{q \in Q} \gamma(q, uv) = \max_{p \in Q \cdot u} \Bigl( \max\{\gamma(q, u) : q \cdot u = p\} + \gamma(p, v) \Bigr) = \max_{p \in Q \cdot u} \bigl( c_u(p) + \gamma(p, v) \bigr).
$$
Specializing to $v = a$ yields the one-step update rule for $c_{ua}$. $\square$

By Lemma 1, the residual game after prefix $u$ depends only on $(c_u, \mathrm{turn})$ where $\mathrm{turn} = |u| \bmod 2 \in \{0, 1\}$. An alternating Turing machine (ATM) $\mathcal{M}_{\max}$ executes as follows:
1. Initialize $c(p) := 0$ for all $p \in Q$ and $\mathrm{turn} := 0$.
2. Loop:
   - Compute $P := \{p \in Q : c(p) \neq \bot\}$.
   - If $|P| = 1$, halt and **accept** (Alice has synchronized within budget $B$).
   - If $\max_{p \in P} c(p) \ge B$, halt and **reject** (since $|P| \ge 2$ and $\gamma(p, a) \ge 1$ for all $p, a$, every next move pushes $\max c > B$).
   - If $\mathrm{turn} = 0$, existentially choose $a \in \Sigma$; if $\mathrm{turn} = 1$, universally choose $a \in \Sigma$.
   - Update $c'(p') := \max\{c(p) + \gamma(p, a) : p \in P,\; p \cdot a = p'\}$ (or $\bot$ if empty). If $\max_{p' : c'(p') \neq \bot} c'(p') > B$, halt and **reject**. Otherwise set $c := c'$ and $\mathrm{turn} := 1 - \mathrm{turn}$.

Every entry $c(p)$ lies in $\{0, \dots, B\} \cup \{\bot\}$, so storing $(c, \mathrm{turn})$ requires $O(|Q| \log(B + 2))$ bits, and checking $c(p) + \gamma(p, a) \le B$ takes $O(|\langle \mathcal{A}, B \rangle|)$ scratch space (even when some $\gamma(p, a) > B$), which is polynomial in the binary input length $|\langle \mathcal{A}, B \rangle|$. Since $\gamma(p, a) \ge 1$, $\max_{p} c(p)$ strictly increases by at least $1$ on every iteration, so $\mathcal{M}_{\max}$ halts on every branch in at most $B + 1$ iterations. Thus $\mathcal{M}_{\max}$ is a halting $\mathbf{APSPACE}$ machine deciding `SynchroGame on Budget`. By Chandra–Kozen–Stockmeyer (1981), $\mathbf{APSPACE} = \mathbf{EXPTIME}$.

**Part B (Sum-cost variant $\gamma_{\mathrm{sum}}$).**
For any $u \in \Sigma^*$ and $p \in Q$, let $m_u(p) := |\{q \in Q : q \cdot u = p\}| \in \{0, \dots, |Q|\}$ and $S_u := \sum_{q \in Q} \gamma(q, u)$. Then $S_{ua} = S_u + \sum_{p \in Q} m_u(p)\gamma(p, a)$ and $m_{ua}(p') = \sum_{p : p \cdot a = p'} m_u(p)$. Since $\gamma \ge 1$, $S_{ua} \ge S_u + |Q|$ on every move, so an ATM tracking $(m_u, S_u, \mathrm{turn})$ uses $O(|Q|\log(|Q|+1) + \log(B+1))$ state bits (plus $O(|\langle \mathcal{A}, B \rangle|)$ scratch bits) and halts in $\le B + 1$ iterations, also placing $\gamma_{\mathrm{sum}}$ in $\mathbf{APSPACE} = \mathbf{EXPTIME}$.

**Part C (Unary encoding).**
If $\gamma$ and $B$ are given in unary, then $B$ itself is bounded by the input length $|\langle \mathcal{A}, B \rangle|$, so $\mathcal{M}_{\max}$ (and the sum-cost ATM) performs at most $B + 1$ loop iterations, each taking $\operatorname{poly}(|\langle \mathcal{A}, B \rangle|)$ alternating Turing machine steps, and hence runs in $\operatorname{poly}(|\langle \mathcal{A}, B \rangle|)$ total alternating time ($\mathbf{APTIME} = \mathbf{PSPACE}$). For the matching lower bound, invoke the $\mathbf{PSPACE}$-hardness reduction from `QSAT` in `arXiv:1205.2174v2` Theorem 4 (lines 423–438): given a `QSAT` formula $\psi$ on $n$ variables, its DFA $\mathcal{A}(\psi)$ satisfies that $\psi$ is true if and only if Alice wins the synchronization game on $\mathcal{A}(\psi)$ with a total move sequence $w$ of length $|w| \le n$ (Alice and Bob alternating). Assigning unit transition weights $\gamma \equiv 1$ gives $\gamma(w) = |w|$ and $\gamma_{\mathrm{sum}}(w) = |Q(\psi)| \cdot |w|$, so setting $B := n$ (respectively $B_{\mathrm{sum}} := |Q(\psi)| \cdot n$) in unary yields a polynomial-time reduction from `QSAT`. Thus the unary problem is $\mathbf{PSPACE}$-complete for both $\gamma$ and $\gamma_{\mathrm{sum}}$. $\blacksquare$

---

## 3. Lower Bound: $\mathbf{EXPTIME}$-Hardness

**Theorem 2 ($\mathbf{EXPTIME}$-Hardness).**
`SynchroGame on Budget` (both for $\gamma$ and for $\gamma_{\mathrm{sum}}$) is $\mathbf{EXPTIME}$-hard under polynomial-time many-one reductions.

### 3.1. Bounded-Space Alternating Turing Machine Normalization

Let $L \in \mathbf{EXPTIME} = \mathbf{APSPACE}$ be any language, decided by a standard single-tape alternating Turing machine $M'$ using space $p'(|x|)$ over a finite work alphabet $\Gamma \supseteq \{0, 1, \sqcup, \triangleright, \triangleleft\}$ (with endmarkers / blank symbol distinguishing input $x \in \{0, 1\}^n$ from blank cells). By encoding each symbol of $\Gamma$ as a fixed-length binary block of $k = \lceil \log_2 |\Gamma| \rceil$ bits (so each read/write/move step of $M'$ becomes a constant-size sequence of single-bit reads/writes and head shifts) and binarizing transition fan-out via auxiliary $\exists$- and $\forall$-states, we obtain in polynomial time from $x \in \{0, 1\}^n$ a binary-tape ATM $M = (Q_M, \{0, 1\}, \delta_M, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ and space bound $m = k \cdot p'(|x|) = \operatorname{poly}(|x|)$ ($m \ge 1$) such that:
- $Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (pairwise disjoint).
- Tape cells are indexed $1, \dots, m$ over alphabet $\{0, 1\}$; the initial configuration on $x$ has state $q_0$, head position $h_0 = 1$, and initial tape $T_0 \in \{0, 1\}^m$ equal to the polynomial-time-computable $k$-bit block encoding of the initial tape of $M'$ on $x$.
- For each $q \in Q_\exists \cup Q_\forall$ and $b \in \{0, 1\}$, $\delta_M(q, b) = (t_0, t_1)$ provides two transitions $t_r = (q'_r, b'_r, d_r) \in Q_M \times \{0, 1\} \times \{-1, 0, +1\}$ ($r \in \{0, 1\}$), moving the head to $h' = \min(m, \max(1, h + d_r))$.

Consider the finite configuration graph on $\mathcal{C} := Q_M \times \{1, \dots, m\} \times \{0, 1\}^m$, which has size
$$
C := |\mathcal{C}| = |Q_M| \cdot m \cdot 2^m.
$$
Let $\mathrm{Win}_\exists \subseteq \mathcal{C}$ be the attractor of $\{q_{\mathrm{acc}}\} \times \{1, \dots, m\} \times \{0, 1\}^m$: the smallest set containing all $q_{\mathrm{acc}}$-configurations such that $(q, h, T) \in \mathrm{Win}_\exists$ whenever $q \in Q_\exists$ has at least one successor in $\mathrm{Win}_\exists$, or $q \in Q_\forall$ has both successors in $\mathrm{Win}_\exists$. Set $\mathrm{Lose}_\exists := \mathcal{C} \setminus \mathrm{Win}_\exists$.

**Lemma 2 (Bounded Horizon & Positional Losing Strategy).**
1. If $x \in L$ (i.e., $c_0 = (q_0, 1, T_0) \in \mathrm{Win}_\exists$), then Player $\exists$ has a winning strategy from $c_0$ that reaches $q_{\mathrm{acc}}$ along every play in at most $C$ steps.
2. If $x \notin L$ (i.e., $c_0 \in \mathrm{Lose}_\exists$), then there is a positional choice function $r^* : \{(q, h, T) \in \mathrm{Lose}_\exists : q \in Q_\forall\} \to \{0, 1\}$ such that:
   - Every $c \in \mathrm{Lose}_\exists$ has $q \neq q_{\mathrm{acc}}$;
   - For $c = (q, h, T) \in \mathrm{Lose}_\exists$ with $q \in Q_\exists$, both successors lie in $\mathrm{Lose}_\exists$;
   - For $c = (q, h, T) \in \mathrm{Lose}_\exists$ with $q \in Q_\forall$, the $r^*(c)$-successor lies in $\mathrm{Lose}_\exists$.

*Proof.* By the standard attractor rank $\operatorname{rank}(c) = \min\{k : c \in W_k\}$ where $W_0 = \{q_{\mathrm{acc}}\} \times [m] \times \{0,1\}^m$ and $W_{k+1}$ adds $Q_\exists$-configs with a successor in $W_k$ and $Q_\forall$-configs with both successors in $W_k$, we have $\mathrm{Win}_\exists = W_C$ (since $W_0 \subsetneq W_1 \subsetneq \cdots$ stabilizes by step $C = |\mathcal{C}|$), proving (1). Part (2) is immediate from the closure of $\mathrm{Win}_\exists$. $\square$

### 3.2. Construction of $(\mathcal{A}, B)$

Set the budget
$$
B := 4C + 3 = 4 |Q_M| m 2^m + 3.
$$
Note that $B$ has binary length $m + O(\log m) = \operatorname{poly}(|x|)$. Define the control-label set
$$
S_{\mathrm{ctrl}} := \bigl(Q_M \times \{1, \dots, m\}\bigr) \;\sqcup\; \bigl(Q_\forall \times \{\mathrm{ask}, 0, 1\} \times \{1, \dots, m\}\bigr),
$$
and form two bipartite simulation layers $Q_A, Q_B$ together with two special states $q_{\mathrm{start}}, z$:
$$
Q_X := \bigl\{(s, X) : s \in S_{\mathrm{ctrl}}\bigr\} \;\sqcup\; \bigl\{(i, b, X) : 1 \le i \le m,\; b \in \{0, 1\}\bigr\} \quad (X \in \{A, B\}),
$$
$$
Q := \{q_{\mathrm{start}}, z\} \sqcup Q_A \sqcup Q_B.
$$
Here $z$ acts as a persistent dummy sink coin (which stays at $z$ at cost $1$ throughout every valid play, and absorbs all of $Q_B$ if Bob ever plays an illegal letter), while $q_{\mathrm{start}}$ enforces that Alice opens Move $1$ with `init`.

The alphabet $\Sigma$ consists of:
1. `init` (initializes the configuration in $Q_B \cup \{z\}$);
2. `bob_0`, `bob_1` (Bob's two legal response letters from $Q_B$);
3. `win_sync` (Alice's synchronizing finisher, legal only at $(q_{\mathrm{acc}}, h, A)$);
4. `ex_{q,h,b,r}` for each $q \in Q_\exists$, $h \in [m]$, $b, r \in \{0, 1\}$ (one-move $\exists$-step);
5. `ask_{q,h}` for each $q \in Q_\forall$, $h \in [m]$ (Alice requests Bob's universal choice at $(q, h)$);
6. `un_{q,r,h,b}` for each $q \in Q_\forall$, $r \in \{0, 1\}$, $h \in [m]$, $b \in \{0, 1\}$ (Alice executes Bob's chosen universal branch $r$).

Define $\delta : Q \times \Sigma \to Q$ and $\gamma : Q \times \Sigma \to \{1, B+1\} \subseteq \mathbb{Z}_+$ as follows:

- **On `init`:** Every transition has cost $\gamma(\cdot, \mathrm{init}) = 1$. Let $s_0 := (q_0, 1)$.
  - $\delta(q_{\mathrm{start}}, \mathrm{init}) = (s_0, B)$, and $\delta((s, A), \mathrm{init}) = (s_0, B)$ for all $s \in S_{\mathrm{ctrl}}$;
  - $\delta((i, b, A), \mathrm{init}) = (i, T_0[i], B)$ for all $i \in [m], b \in \{0, 1\}$;
  - $\delta(u, \mathrm{init}) = z$ for all $u \in Q_B \cup \{z\}$.
  *(Thus $Q \cdot \mathrm{init} = \{z, (s_0, B)\} \cup \{(i, T_0[i], B) : i \in [m]\}$.)*

- **On `bob_r` ($r \in \{0, 1\}$):**
  - On $q_{\mathrm{start}}$: $\delta(q_{\mathrm{start}}, \mathrm{bob}_r) = q_{\mathrm{start}}$ with cost $B+1$.
  - On $Q_A$: $\delta(u, \mathrm{bob}_r) = u$ with cost $B+1$ for all $u \in Q_A$.
  - On $z$: $\delta(z, \mathrm{bob}_r) = z$ with cost $1$.
  - On $Q_B$: every transition has cost $1$:
    - $\delta((i, b, B), \mathrm{bob}_r) = (i, b, A)$;
    - $\delta(((q, \mathrm{ask}, h), B), \mathrm{bob}_r) = ((q, r, h), A)$ for $q \in Q_\forall, h \in [m]$;
    - $\delta((s, B), \mathrm{bob}_r) = (s, A)$ for all other $s \in S_{\mathrm{ctrl}}$.

- **On `win_sync`:**
  - On $q_{\mathrm{start}}$: $\delta(q_{\mathrm{start}}, \mathrm{win\_sync}) = q_{\mathrm{start}}$ with cost $B+1$.
  - On $z \cup Q_B$: $\delta(u, \mathrm{win\_sync}) = z$ with cost $1$.
  - On $(i, b, A)$: $\delta((i, b, A), \mathrm{win\_sync}) = z$ with cost $1$.
  - On $(s, A)$ ($s \in S_{\mathrm{ctrl}}$): $\delta((s, A), \mathrm{win\_sync}) = z$, with cost **$1$** if $s = (q_{\mathrm{acc}}, h)$ for some $h \in [m]$, and cost **$B+1$** otherwise.

- **On Alice's simulation letters** (`ex_{q,h,b,r}`, `ask_{q,h}`, `un_{q,r,h,b}`):
  Each such letter $\sigma$ specifies an expected control state $s_{\mathrm{exp}} \in S_{\mathrm{ctrl}}$, a target control state $s_{\mathrm{next}} \in S_{\mathrm{ctrl}}$, and optionally a read/write cell $h \in [m]$ with expected bit $b \in \{0, 1\}$ and written bit $b' \in \{0, 1\}$ (for `ask_{q,h}`, no cell is tested or modified):
  - For `ex_{q,h,b,r}`: $s_{\mathrm{exp}} = (q, h)$, $\delta_M(q, b)_r = (q', b', d)$, $h' = \min(m, \max(1, h+d))$, $s_{\mathrm{next}} = (q', h')$.
  - For `ask_{q,h}`: $s_{\mathrm{exp}} = (q, h)$, $s_{\mathrm{next}} = (q, \mathrm{ask}, h)$.
  - For `un_{q,r,h,b}`: $s_{\mathrm{exp}} = (q, r, h)$, $\delta_M(q, b)_r = (q', b', d)$, $h' = \min(m, \max(1, h+d))$, $s_{\mathrm{next}} = (q', h')$.

  The action of $\sigma$ on $Q$ is:
  - $\delta(q_{\mathrm{start}}, \sigma) = q_{\mathrm{start}}$ with cost $B+1$;
  - $\delta(u, \sigma) = z$ with cost $1$ for all $u \in \{z\} \cup Q_B$;
  - $\delta((s, A), \sigma) = (s_{\mathrm{next}}, B)$, with cost **$1$** if $s = s_{\mathrm{exp}}$ and cost **$B+1$** if $s \neq s_{\mathrm{exp}}$;
  - For $(i, v, A)$:
    - If $\sigma$ tests/writes cell $h$ and $i = h$: $\delta((h, v, A), \sigma) = (h, b', B)$, with cost **$1$** if $v = b$ and cost **$B+1$** if $v \neq b$;
    - Otherwise: $\delta((i, v, A), \sigma) = (i, v, B)$ with cost $1$.

Clearly $|Q| = O(|Q_M| m) = \operatorname{poly}(|x|)$, $|\Sigma| = O(|Q_M| m) = \operatorname{poly}(|x|)$, all weights lie in $\{1, B+1\}$ with $O(m)$-bit binary encodings, and $(\mathcal{A}, B)$ is constructed in $\operatorname{poly}(|x|)$ deterministic time.

### 3.3. Correctness of the Reduction

For any $(s, T) \in S_{\mathrm{ctrl}} \times \{0, 1\}^m$ and $X \in \{A, B\}$, denote the canonical position
$$
\Pi_X(s, T) := \{z, (s, X)\} \cup \bigl\{(i, T[i], X) : 1 \le i \le m\bigr\}.
$$
Notice $|\Pi_X(s, T)| = m + 2 \ge 3$ and $z$ holds a coin in $\Pi_X(s, T)$.

**($\Rightarrow$) $x \in L \implies$ Alice wins within budget $B$.**
Assume $c_0 \in \mathrm{Win}_\exists$. By Lemma 2(1), Player $\exists$ has a winning strategy in $M$ reaching $q_{\mathrm{acc}}$ in $k \le C$ TM steps. Alice plays in $\mathcal{A}$ as follows:
1. **Move 1 (Alice):** Play `init`. Every transition has cost $1$, producing $P_1 = \Pi_B((q_0, 1), T_0)$.
2. **Move 2 (Bob):** If Bob plays any $\sigma \notin \{\mathrm{bob}_0, \mathrm{bob}_1\}$, then $\delta(u, \sigma) = z$ with cost $1$ for every $u \in P_1$, so $P_2 = \{z\}$ and $\gamma(w) = 2 \le B$: Alice wins immediately. Otherwise Bob plays `bob_r` ($r \in \{0,1\}$), producing $P_2 = \Pi_A((q_0, 1), T_0)$ at accumulated cost $2$ on every coin.
3. **Simulation invariant:** Whenever it is Alice's turn at $P_t = \Pi_A((q, h), T)$ with $(q, h, T) \in \mathrm{Win}_\exists$ at rank $d \ge 0$ and accumulated cost $\le 2 + 4(C - d)$ on every state:
   - **If $q = q_{\mathrm{acc}}$:** Alice plays `win_sync`. Every state in $P_t$ transitions to $z$ with cost $1$, yielding $\{z\}$ at total cost $\le 2 + 4C + 1 = 4C + 3 = B$. Alice wins.
   - **If $q \in Q_\exists$ (rank $d \ge 1$):** Choose $r \in \{0, 1\}$ such that the $r$-successor $(q', h', T')$ of $(q, h, T)$ has rank $\le d - 1$. Alice plays `ex_{q,h,T[h],r}` (all coins in $P_t$ pay cost $1$, moving to $\Pi_B((q', h'), T')$). On Bob's reply: if Bob plays $\sigma \notin \{\mathrm{bob}_0, \mathrm{bob}_1\}$, all coins in $P_{t+1}$ collapse to $\{z\}$ at cost $\le (B-1)+1 = B$ and Alice wins; if Bob plays `bob_0` or `bob_1`, all coins move at cost $1$ to $\Pi_A((q', h'), T')$ with rank $\le d - 1$ and cost increased by $+2 \le 4$.
   - **If $q \in Q_\forall$ (rank $d \ge 1$):** Alice plays `ask_{q,h}` (cost $1$ on $P_t$, moving to $\Pi_B((q, \mathrm{ask}, h), T)$). If Bob plays $\sigma \notin \{\mathrm{bob}_0, \mathrm{bob}_1\}$, all coins collapse to $\{z\}$ at cost $\le B$ and Alice wins. Otherwise Bob plays `bob_r` ($r \in \{0,1\}$), moving at cost $1$ to $\Pi_A((q, r, h), T)$. Alice then plays `un_{q,r,h,T[h]}` (cost $1$, moving to $\Pi_B((q', h'), T')$ where $(q', h', T')$ is the $r$-successor of $(q, h, T)$, hence rank $\le d - 1$). Again, any non-`bob` reply by Bob immediately yields $\{z\}$ at cost $\le B$; any `bob` reply yields $\Pi_A((q', h'), T')$ at cost $+4$.

By induction on $d \le C$, Alice forces synchronization with $\gamma(w) \le 4C + 3 = B$.

**($\Leftarrow$) $x \notin L \implies$ Bob prevents synchronization within budget $B$.**
Assume $c_0 \in \mathrm{Lose}_\exists$, and let $r^*$ be Bob's positional losing strategy from Lemma 2(2). Define Bob's strategy $\sigma_B$ on $\mathcal{A}$:
- If $P_t = \Pi_B((q, \mathrm{ask}, h), T)$ with $(q, h, T) \in \mathrm{Lose}_\exists$ and $q \in Q_\forall$, Bob plays `bob_{r^*(q,h,T)}`.
- At every other Bob position, Bob plays `bob_0`.

We claim that against $\sigma_B$, at every step $t \ge 1$ (after $t$ moves $w_{\le t} = w_1 \cdots w_t$, so Move $t+1$ is next) for which $\max_{q \in Q} \gamma(q, w_{\le t}) \le B$, the active coin set $P_t = Q \cdot w_{\le t}$ satisfies:
- If $t \ge 1$ is **odd** (before Bob's move $w_{t+1}$): $P_t = \Pi_B(s, T)$ where either $s = (q, h)$ with $(q, h, T) \in \mathrm{Lose}_\exists$, or $s = (q, \mathrm{ask}, h)$ with $q \in Q_\forall$ and $(q, h, T) \in \mathrm{Lose}_\exists$.
- If $t \ge 2$ is **even** (before Alice's move $w_{t+1}$): $P_t = \Pi_A(s, T)$ where either $s = (q, h)$ with $(q, h, T) \in \mathrm{Lose}_\exists$, or $s = (q, r, h)$ with $q \in Q_\forall$ and the $r$-successor of $(q, h, T)$ belongs to $\mathrm{Lose}_\exists$.

*Proof of invariant (by induction on $t \ge 1$):*
- **Base case ($t = 1$):** Before Move $1$, $q_{\mathrm{start}} \in P_0 = Q$. Either $w_1 \neq \mathrm{init}$, in which case $q_{\mathrm{start}}$ incurs cost $B+1$ (contradicting $\le B$), or $w_1 = \mathrm{init}$ and $P_1 = \Pi_B((q_0, 1), T_0)$, which satisfies the odd-$t$ invariant since $(q_0, 1, T_0) \in \mathrm{Lose}_\exists$.
- **Odd $t \ge 1$ to $t+1$ (Bob's move):** With $P_t = \Pi_B(s, T)$ satisfying the odd-$t$ invariant, Bob plays `bob_0` (or `bob_{r^*(q,h,T)}` when $s = (q, \mathrm{ask}, h)$). All edges out of $Q_B \cup \{z\}$ on `bob_r` have cost $1$, and by construction $P_{t+1} = \Pi_A(s', T)$ satisfies the even-$t$ invariant (in particular, when $s = (q, \mathrm{ask}, h)$ with $(q, h, T) \in \mathrm{Lose}_\exists$, $s' = (q, r^*(q,h,T), h)$ has its $r^*$-successor in $\mathrm{Lose}_\exists$ by Lemma 2(2)).
- **Even $t \ge 2$ to $t+1$ (Alice's move):** With $P_t = \Pi_A(s, T)$ satisfying the even-$t$ invariant, suppose Alice plays $a \in \Sigma$ without immediately incurring cost $B+1$:
  - She cannot play `bob_0` or `bob_1` (cost $B+1$ on all of $Q_A$).
  - She cannot play `win_sync`: under the even-$t$ invariant, $s$ is either $(q, h)$ with $(q, h, T) \in \mathrm{Lose}_\exists$ (so $q \neq q_{\mathrm{acc}}$ by Lemma 2(2)) or $(q, r, h)$, and in both cases $(s, A) \in P_t$ incurs cost $B+1$ on `win_sync`.
  - If she plays `init`, then $P_{t+1} = \Pi_B((q_0, 1), T_0)$, satisfying the odd-$t$ invariant since $(q_0, 1, T_0) \in \mathrm{Lose}_\exists$.
  - If she plays `ex_{q,h,b,r}`, then $(s, A) \in P_t$ and $(h, T[h], A) \in P_t$ force $s = (q, h)$, $q \in Q_\exists$, and $b = T[h]$ (otherwise cost $B+1$), moving to $P_{t+1} = \Pi_B((q', h'), T')$ where $(q', h', T')$ is the $r$-successor of $(q, h, T)$, which lies in $\mathrm{Lose}_\exists$ by Lemma 2(2).
  - If she plays `ask_{q,h}`, then $(s, A) \in P_t$ forces $s = (q, h)$ with $q \in Q_\forall$ and $(q, h, T) \in \mathrm{Lose}_\exists$, moving to $P_{t+1} = \Pi_B((q, \mathrm{ask}, h), T)$ and preserving the odd-$t$ invariant.
  - If she plays `un_{q,r,h,b}`, then $(s, A) \in P_t$ and $(h, T[h], A) \in P_t$ force $s = (q, r, h)$ and $b = T[h]$, moving to $P_{t+1} = \Pi_B((q', h'), T')$ where $(q', h', T')$ is the $r$-successor of $(q, h, T)$, which lies in $\mathrm{Lose}_\exists$ by the even-$t$ invariant.

Because $|P_t| = m + 2 \ge 3$ for every $t \ge 1$ with $\gamma(w_{\le t}) \le B$, and every step increases $\gamma$ by at least $1$, Alice can never reach $|P_t| = 1$ with $\gamma(w_{\le t}) \le B$.

**Sum-cost variant ($\gamma_{\mathrm{sum}}$).**
Set $B_{\mathrm{sum}} := |Q| \cdot (4C + 3)$ and use the exact same automaton $\mathcal{A}$ with weights in $\{1, B_{\mathrm{sum}} + 1\}$. On any legal play of length $k \le 4C + 3$, each of the $|Q|$ starting states pays $1$ per move, so $\gamma_{\mathrm{sum}}(w) = |Q| \cdot k \le B_{\mathrm{sum}}$. Conversely, any transition of weight $B_{\mathrm{sum}} + 1$ traversed by an active coin immediately forces $\gamma_{\mathrm{sum}}(w) \ge B_{\mathrm{sum}} + 1 > B_{\mathrm{sum}}$, and Bob's invariant keeps $|P_t| \ge 3$ at every step of cost $\le B_{\mathrm{sum}}$. Thus `SynchroGame on Budget` under $\gamma_{\mathrm{sum}}$ is also $\mathbf{EXPTIME}$-hard, and hence $\mathbf{EXPTIME}$-complete. $\blacksquare$
