# Minimal Undecidability Constant $m = 1$ for DTA Membership of Unary $\mathrm{NTA}_{1,m}$

**Target:** Open question in Remark 5.4 and Section 6 (pp. `42:14–42:15`) of Lorenzo Clemente, Sławomir Lasota, and Radosław Piórkowski, *"Determinisability of One-Clock Timed Automata"*, *CONCUR 2020*, *LIPIcs* **171**, pp. `42:1–42:17` (`doi:10.4230/LIPIcs.CONCUR.2020.42`, `CC BY 3.0`; VoR PDF SHA-256 `6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d`).

**Answer:** The exact minimal maximal constant $m$ for which the $\mathrm{DTA}$ membership problem is undecidable for unary ($\Sigma = \{a\}$) one-clock nondeterministic timed automata $\mathrm{NTA}_{1,m}$ without $\varepsilon$-transitions (under weakly monotonic timestamps $0 \le t_1 \le \dots \le t_n$, VoR p. `42:4`) is **$m = 1$**:
- For $m = 0$, every $\mathrm{NTA}_{1,0}$ (over any finite alphabet $\Sigma$) is determinizable into a $\mathrm{DTA}_{1,0}$, so $\mathrm{DTA}$ membership is trivially decidable ("always yes").
- For $m = 1$, $\mathrm{DTA}$ membership (and $\mathrm{DTA}_{-,m'}$ membership for every fixed $m' \ge 1$) is **undecidable** for unary $\mathrm{NTA}_{1,1}$.

*(Literature distinction: the authors' extended journal paper, Logical Methods in Computer Science **18**(2:9), 2022, `doi:10.46298/lmcs-18(2:9)2022`, Theorem 1.3 and Section 8.3.1, proves constant-$1$ undecidability only over a non-unary alphabet and omits the unary Remark 5.4 question. The result below relies on weak monotonicity $0 \le t_1 \le \dots \le t_n$ from VoR p. `42:4`; strict monotonicity remains open.)*

---

## 1. Preliminaries (VoR p. `42:4`, p. `42:13`)

A **timed word** over a finite alphabet $\Sigma$ is a finite sequence $w = (a_1, t_1) \cdots (a_n, t_n) \in (\Sigma \times \mathbb{R}_{\ge 0})^*$ with weakly monotonic timestamps $0 \le t_1 \le t_2 \le \dots \le t_n$. We write $\mathbb{T}(\Sigma)$ for the set of all timed words over $\Sigma$.

An $\mathrm{NTA}_{1,m}$ is a tuple $\mathcal{A} = (\Sigma, L, \{\mathbf{x}\}, I, F, \Delta)$ without $\varepsilon$-transitions, where every clock constraint $\varphi$ is a Boolean combination of atomic comparisons $\mathbf{x} \sim z$ and $\mathbf{x} - \mathbf{x} \sim z$ with $z \in \mathbb{Z}$, $|z| \le m$. Under reset-point semantics, configurations are triples $(p, \mu, t_0) \in L \times \mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0}$ with $\mu \le t_0$. Initial configurations are $(p, 0, 0)$ with $p \in I$; final configurations have $p \in F$. On reading $(a, t)$ with $t \ge t_0$, a rule $(p, a, \varphi, Y, q) \in \Delta$ fires if $t - \mu \models \varphi$, leading to $(q, t, t)$ if $\mathbf{x} \in Y$ and $(q, \mu, t)$ otherwise.

A **4-counter lossy counter machine (4-LCM)** $M = (Q, C, \Delta, q_0)$ has finite control locations $Q$, four counters $C = \{c_1, c_2, c_3, c_4\}$, and transitions $(p, \mathrm{op}, q) \in \Delta$ with $\mathrm{op} \in \{c_s\text{++}, c_s\text{--}, c_s \stackrel{?}{=} 0\}$ ($s \in \{1,2,3,4\}$). Semantics $(p, u) \xrightarrow{\delta} (q, v)$ allows arbitrary counter lossiness: $v \le u[c_s \mapsto u(c_s) + 1]$ for $c_s\text{++}$, $v \le u[c_s \mapsto u(c_s) - 1]$ (requiring $u(c_s) \ge 1$) for $c_s\text{--}$, and $u(c_s) = 0, v \le u$ for $c_s \stackrel{?}{=} 0$. By Theorem 5.1 of the paper (citing Mayr 2003, Theorem 13), deciding whether $\mathrm{Reach}(M) = \{(p, u) : (q_0, \mathbf{0}) \to^* (p, u)\}$ is finite is undecidable.

---

## 2. Theorem 1: Every $\mathrm{NTA}_{1,0}$ Is Recognizable by a $\mathrm{DTA}_{1,0}$

**Theorem 1.** *For every finite alphabet $\Sigma$ and every $\mathcal{A} \in \mathrm{NTA}_{1,0}$ over $\Sigma$, there exists a complete $\mathcal{D}' \in \mathrm{DTA}_{1,0}$ over $\Sigma$ with $\mathcal{L}(\mathcal{D}') = \mathcal{L}(\mathcal{A})$. In particular, $\mathrm{DTA}$ membership for $\mathrm{NTA}_{1,0}$ (including unary $\Sigma = \{a\}$) is decidable in $O(1)$ time (always "yes").*

*Proof.* Let $\mathcal{A} = (\Sigma, L, \{\mathbf{x}\}, I, F, \Delta) \in \mathrm{NTA}_{1,0}$. Because $m = 0$ and clock valuations lie in $\mathbb{R}_{\ge 0}$, every atomic constraint $\mathbf{x} - \mathbf{x} \sim 0$ is constant ($\mathbf{true}$ or $\mathbf{false}$), and every atomic constraint $\mathbf{x} \sim 0$ is equivalent over $\mathbb{R}_{\ge 0}$ to one of $\mathbf{true}$, $\mathbf{false}$, $\mathbf{x} = 0$, or $\mathbf{x} > 0$. Thus the satisfaction of any guard $\varphi$ by a clock valuation $t - \mu \in \mathbb{R}_{\ge 0}$ depends solely on the Boolean bit $\mathrm{eq} := \mathbf{1}[t = \mu]$.

Define the untimed finite NFA $\mathcal{B}$ over the finite alphabet $\Sigma \times \{0, +\}$ with state set $L \times \{0, 1\}$, initial states $I \times \{1\}$, final states $F \times \{0, 1\}$, and transitions: for each $(p, \mathrm{eq}) \in L \times \{0, 1\}$, $a \in \Sigma$, and $d \in \{0, +\}$, put
$$\mathrm{eq}_{\mathrm{mid}} := \begin{cases} \mathrm{eq} & \text{if } d = 0, \\ 0 & \text{if } d = +, \end{cases}$$
and for every rule $(p, a, \varphi, Y, q) \in \Delta$ such that the truth assignment $(\mathbf{x} = 0 \text{ if } \mathrm{eq}_{\mathrm{mid}} = 1,\; \mathbf{x} > 0 \text{ if } \mathrm{eq}_{\mathrm{mid}} = 0)$ satisfies $\varphi$, add the transition
$$(p, \mathrm{eq}) \xrightarrow{(a, d)} (q, \mathrm{eq}'), \qquad \mathrm{eq}' := \begin{cases} 1 & \text{if } \mathbf{x} \in Y, \\ \mathrm{eq}_{\mathrm{mid}} & \text{if } \mathbf{x} \notin Y. \end{cases}$$

For any timed word $w = (a_1, t_1) \cdots (a_n, t_n) \in \mathbb{T}(\Sigma)$, set $t_0 := 0$ and define its untimed abstraction $\alpha(w) := (a_1, d_1) \cdots (a_n, d_n) \in (\Sigma \times \{0, +\})^*$ where $d_i = 0$ if $t_i = t_{i-1}$ and $d_i = +$ if $t_i > t_{i-1}$. By induction on $i \in \{0, \dots, n\}$, $(p, \mu, t_i)$ is reachable in $\mathcal{A}$ on the prefix of length $i$ iff $(p, \mathbf{1}[t_i = \mu])$ is reachable in $\mathcal{B}$ on the prefix of $\alpha(w)$ of length $i$:
- For $i = 0$, $t_0 = \mu = 0$, so $\mathbf{1}[t_0 = \mu] = 1$, matching $I \times \{1\}$.
- For the step $i - 1 \to i$, if $t_i = t_{i-1}$ then $t_i - \mu = t_{i-1} - \mu$, so $\mathbf{1}[t_i = \mu] = \mathbf{1}[t_{i-1} = \mu] = \mathrm{eq}_{\mathrm{mid}}$; if $t_i > t_{i-1}$ then since $\mu \le t_{i-1} < t_i$, we have $t_i - \mu > 0$, so $\mathbf{1}[t_i = \mu] = 0 = \mathrm{eq}_{\mathrm{mid}}$. If $\mathbf{x} \in Y$, the new reset point is $t_i$, giving $\mathbf{1}[t_i = t_i] = 1 = \mathrm{eq}'$; otherwise it remains $\mu$, giving $\mathrm{eq}_{\mathrm{mid}} = \mathrm{eq}'$.

Hence $w \in \mathcal{L}(\mathcal{A}) \iff \alpha(w) \in \mathcal{L}(\mathcal{B})$. Apply powerset determinization to $\mathcal{B}$ to obtain a complete DFA $\mathcal{D}$ over $\Sigma \times \{0, +\}$ with initial state $I \times \{1\}$ and $\mathcal{L}(\mathcal{D}) = \mathcal{L}(\mathcal{B})$. Convert $\mathcal{D}$ to a $\mathrm{DTA}_{1,0}$ $\mathcal{D}'$ over $\Sigma$ with the same control locations, initial state, and accepting states, and with two transitions for every state $S$ and symbol $a \in \Sigma$:
$$(S, a, \mathbf{x} = 0, \{\mathbf{x}\}, \delta_{\mathcal{D}}(S, (a, 0))), \qquad (S, a, \mathbf{x} > 0, \{\mathbf{x}\}, \delta_{\mathcal{D}}(S, (a, +))).$$
The guards $\mathbf{x} = 0$ and $\mathbf{x} > 0$ partition $\mathbb{R}_{\ge 0}$, so $\mathcal{D}'$ is deterministic and complete. Because $\mathcal{D}'$ resets $\mathbf{x}$ on every transition and starts with $t_0 = \mu = 0$, the clock value upon reading $(a_i, t_i)$ is exactly $t_i - t_{i-1}$, so it reads $d_i$ faithfully and simulates $\mathcal{D}$ on $\alpha(w)$. Thus $\mathcal{L}(\mathcal{D}') = \mathcal{L}(\mathcal{A})$. $\square$

*(Remark: The paper's Corollary 5.3 notes that $\mathrm{DTA}_{k,0} = \mathrm{DTA}_{1,0}$ via Ouaknine and Worrell 2004, Lemma 19; Theorem 1 shows that even nondeterminism adds no expressive power at $k = 1, m = 0$.)*

---

## 3. Theorem 2: Undecidability of $\mathrm{DTA}$ Membership for Unary $\mathrm{NTA}_{1,1}$

**Theorem 2.** *Given a unary $\mathrm{NTA}_{1,1}$ $\mathcal{A}$ over $\Sigma = \{a\}$ (without $\varepsilon$-transitions), it is undecidable whether $\mathcal{L}(\mathcal{A})$ is recognized by a $\mathrm{DTA}$ (and likewise whether $\mathcal{L}(\mathcal{A})$ is recognized by a $\mathrm{DTA}_{-,m'}$ for any fixed $m' \ge 1$).*

### 3.1 Burst Encoding of Reversed 4-LCM Runs

Fix a 4-LCM $M = (Q, C, \Delta, q_0)$ with $C = \{c_1, c_2, c_3, c_4\}$. Given a unary timed word $w = (a, t_1) \cdots (a, t_N) \in \mathbb{T}(\{a\})$, partition $\{1, \dots, N\}$ into maximal contiguous runs of equal timestamps; call each such run a **burst** of length $\ell \ge 1$ at timestamp $t$. Consecutive bursts have strictly increasing timestamps.

Assign distinct burst lengths:
- **Counter units:** For $s \in \{1, 2, 3, 4\}$ and flags $\mathrm{new}, \mathrm{dec} \in \{0, 1\}$, assign the length
  $$\ell(s, \mathrm{new}, \mathrm{dec}) := 4(s - 1) + 2 \cdot \mathrm{new} + \mathrm{dec} + 1 \in \{1, \dots, 16\}.$$
  This is a bijection onto $\{1, \dots, 16\}$. For each counter $s$, the `new = 0` lengths are $\{4s - 3, 4s - 2\}$ and the `dec = 0` lengths are $\{4s - 3, 4s - 1\}$.
- **Control–instruction markers:** Set $M_0 := 17$. Assign distinct lengths in $\{17, \dots, R_{\max}\}$ (where $R_{\max} := 16 + |Q| + |\Delta|$, since each $\delta \in \Delta$ has a unique destination state $p$) bijectively to the pairs $(p, \bot)$ ($p \in Q$) and $(p, \delta)$ ($p \in Q$, $\delta \in \Delta$ ending at $p$).

Define the target language $\mathcal{L}_{\mathrm{enc}}(M) \subseteq \mathbb{T}(\{a\})$ to consist of all nonempty unary timed words $w$ satisfying all four conditions (A)–(D):
- **(A) Integer marker skeleton:** $t_1 = 0$, $t_N = n$ for some integer $n \in \mathbb{Z}_{\ge 0}$, and every integer $i \in \{0, 1, \dots, n\}$ carries a burst of length $\ge M_0$.
- **(B) No non-integer markers:** No non-integer timestamp $t \in \mathbb{R}_{\ge 0} \setminus \mathbb{Z}$ carries a burst of length $\ge M_0$.
- **(C) Untimed burst syntax:** Every burst has length in $\{1, \dots, R_{\max}\}$. Writing the burst sequence partitioned at markers (length $\ge M_0$) as
  $$m_n\, u_n\, m_{n-1}\, u_{n-1}\, \cdots\, m_1\, u_1\, m_0\, u_0 \qquad (n \ge 0),$$
  we have:
  1. $m_0 = (q_0, \bot)$ and $u_0 = \emptyset$;
  2. for each $i \in \{1, \dots, n\}$, $m_i = (p_i, \delta_i)$ where $\delta_i = (p_{i-1}, \mathrm{op}_i, p_i) \in \Delta$ (with $p_0 = q_0$);
  3. inside each block $u_i$ ($1 \le i \le n$), counter bursts appear in non-decreasing order of $s \in \{1, 2, 3, 4\}$ (in arbitrary order of $(\mathrm{new}, \mathrm{dec})$ within each $s$);
  4. writing $\#_i(s, \mathrm{new}=1)$, $\#_i(s, \mathrm{dec}=1)$, and $U_i(s)$ for the counts of matching bursts in $u_i$:
     - for $1 \le i \le n$: $\#_i(s, \mathrm{new}=1) \le 1$ if $\mathrm{op}_i = c_s\text{++}$, and $= 0$ otherwise;
     - for $0 \le i < n$: $\#_i(s, \mathrm{dec}=1) = 1$ if $\mathrm{op}_{i+1} = c_s\text{--}$, and $= 0$ otherwise (in particular, when $n \ge 1$, since $u_0 = \emptyset$ forces $\#_0(s, \mathrm{dec}=1) = 0$, necessarily $\mathrm{op}_1 \neq c_s\text{--}$ for all $s \in \{1, 2, 3, 4\}$);
     - $U_i(s) = 0$ if ($1 \le i \le n$ and $\mathrm{op}_i = (c_s \stackrel{?}{=} 0)$), or if ($0 \le i < n$ and $\mathrm{op}_{i+1} = (c_s \stackrel{?}{=} 0)$).
- **(D) Exact unit-time counter matching:** Every counter burst $(s, \mathrm{new}=0, \mathrm{dec}=*)$ at timestamp $t$ is matched by a burst $(s, \mathrm{new}=*, \mathrm{dec}=0)$ (i.e., of length in $\{4s - 3, 4s - 1\}$) at exact timestamp $t + 1$.

*Semantic soundness and completeness of $\mathcal{L}_{\mathrm{enc}}(M)$:*
- Suppose $w \in \mathcal{L}_{\mathrm{enc}}(M)$. By (A) and (B), the markers occur precisely at $0, 1, \dots, n$, so block $u_i$ occupies the open interval $(n - i, n - i + 1)$ for each $i \in \{1, \dots, n\}$ (and $u_0 = \emptyset$ after $t = n$). Set $u_i(c_s) := U_i(s)$ (with $u_0 = \mathbf{0}$). For $i = 1$, condition (D) forces $\#_1(s, \mathrm{new}=0) = 0$ (since $t + 1 > n = t_N$ has no letters); combined with (C.4), $u_1(c_s) \le 1$ if $\mathrm{op}_1 = c_s\text{++}$, $u_1(c_s) = 0$ if $\mathrm{op}_1 = (c_s \stackrel{?}{=} 0)$ or unchanged, and $\mathrm{op}_1 = c_s\text{--}$ is impossible (since it would force $\#_0(s, \mathrm{dec}=1) = 1$, contradicting $u_0 = \emptyset$). For $2 \le i \le n$, shifting by $+1$ maps $(n - i, n - i + 1)$ injectively into $(n - (i - 1), n - (i - 1) + 1)$, so by (D) the `new = 0` bursts of counter $s$ in $u_i$ inject into the `dec = 0` bursts of counter $s$ in $u_{i-1}$:
  $$U_i(s) - \#_i(s, \mathrm{new}=1) \le U_{i-1}(s) - \#_{i-1}(s, \mathrm{dec}=1).$$
  By (C.4), this yields $U_i(s) \le U_{i-1}(s) + 1$ if $\mathrm{op}_i = c_s\text{++}$, $U_i(s) \le U_{i-1}(s) - 1$ (forcing $U_{i-1}(s) \ge 1$) if $\mathrm{op}_i = c_s\text{--}$, $U_i(s) = U_{i-1}(s) = 0$ if $\mathrm{op}_i = (c_s \stackrel{?}{=} 0)$, and $U_i(s) \le U_{i-1}(s)$ otherwise. Thus $(p_0, u_0) \xrightarrow{\delta_1} (p_1, u_1) \to \dots \xrightarrow{\delta_n} (p_n, u_n)$ is a valid run of $M$!
- Conversely, given any valid run $(p_0, u_0) \xrightarrow{\delta_1} \dots \xrightarrow{\delta_n} (p_n, u_n)$ with $u_0 = \mathbf{0}$, track individual counter-unit identities (at step $i$, if $\mathrm{op}_i = c_s\text{++}$ and $u_i(c_s) = u_{i-1}(c_s) + 1$, one surviving unit in $u_i$ is marked `new = 1`; if $\mathrm{op}_i = c_s\text{--}$, one unit in $u_{i-1}$ absent from $u_i$ is marked `dec = 1` — yielding `(new=1, dec=1)` if that unit was just created at step $i - 1$). Assign each unit of counter $s$ a distinct fractional timestamp $\phi \in (\frac{s-1}{5}, \frac{s}{5})$, and place it at timestamp $(n - i) + \phi$ in every block $u_i$ where it is alive. Placing marker $m_i$ at timestamp $n - i$ yields a valid word $w \in \mathcal{L}_{\mathrm{enc}}(M)$.

### 3.2 Recognizing the Complement $\mathbb{T}(\{a\}) \setminus \mathcal{L}_{\mathrm{enc}}(M)$ in Unary $\mathrm{NTA}_{1,1}$

We construct $\mathcal{A} = \mathcal{A}_A \cup \mathcal{A}_B \cup \mathcal{A}_C \cup \mathcal{A}_D$ (disjoint union of initial states, no $\varepsilon$-transitions, using only clock guards $\mathbf{true}$, $\mathbf{x} = 0$, $\mathbf{x} > 0$, $0 < \mathbf{x} < 1$, $\mathbf{x} = 1$, $\mathbf{x} > 1$, so maximal constant $m = 1$):

1. **$\mathcal{A}_A$ (violation of (A)):** Accepts $\varepsilon$ directly (`start` is accepting). From `start`: on $\mathbf{x} > 0$, go to accepting sink `acc` ($t_1 > 0$); on $\mathbf{x} = 0$, reset $\mathbf{x} := 0$ and go to `next_1`. For $1 \le k < M_0$, `next_k` is accepting (catches EOF with $< M_0$ letters at the current integer timestamp), moves to `next_{k+1}` on $\mathbf{x} = 0$, and moves to `acc` on $\mathbf{x} > 0$ (short marker). From non-accepting `next_{M_0}`: self-loop on $\mathbf{x} = 0$; move to accepting `walk` on $0 < \mathbf{x} < 1$; reset $\mathbf{x} := 0$ and move to `next_1` on $\mathbf{x} = 1$; move to `acc` on $\mathbf{x} > 1$ (skipped integer). From accepting `walk` (EOF strictly between integers): self-loop on $0 < \mathbf{x} < 1$; reset $\mathbf{x} := 0$ and move to `next_1` on $\mathbf{x} = 1$; move to `acc` on $\mathbf{x} > 1$.
   - *Correctness:* Every transition is deterministic. It rejects iff $w$ is nonempty, $t_1 = 0$, every integer $i \in \{0, \dots, \lfloor t_N \rfloor\}$ carries a burst of length $\ge M_0$, and $t_N \in \mathbb{Z}$.

2. **$\mathcal{A}_B$ (violation of (B) assuming (A)):** From non-accepting `start`, self-loop on $\mathbf{true}$, or nondeterministically guess a letter, reset $\mathbf{x} := 0$, and enter `chk_1`. Read $M_0 - 1$ more letters with $\mathbf{x} = 0$ to reach non-accepting `chk_{M_0}` (confirming the burst at the guessed timestamp $t$ has length $\ge M_0$). From `chk_{M_0}`, follow the exact same `walk` / `next_1..next_{M_0}` / `acc` transitions as $\mathcal{A}_A$.
   - *Correctness:* If (A) and (B) hold, then any guessed letter starting $M_0$ simultaneous letters must lie at some integer $t = i \in \{0, \dots, n\}$; the loop visits $i, i+1, \dots, n$ (each having length $\ge M_0$) and ends in non-accepting `next_{M_0}` at $t_N = n$, so $\mathcal{A}_B$ rejects. Conversely, if (A) holds and some non-integer $t \in (0, n)$ has a burst of length $\ge M_0$, guessing the first letter at $t$ steps through $t, t+1, \dots$ until either some $t + j < n$ has $< M_0$ letters (accepting via `next_k` or `acc`) or the last $t + j \in (n - 1, n)$ hits EOF at $t_N = n$ with $0 < \mathbf{x} < 1$ (accepting in `walk`).

3. **$\mathcal{A}_C$ (violation of (C)):** Condition (C) is a regular property of the sequence of burst lengths over the finite alphabet $\{1, \dots, R_{\max}, \text{overflow}\}$ (finite state suffices to store the current marker $(p_i, \delta_i)$, previous operation $\mathrm{op}_{i+1}$, current counter $s \in \{1..4\}$, and the bounded flags `new_seen`, `dec_seen` per counter, checking $m_0 = (q_0, \bot)$, $u_0 = \emptyset$, and $\mathrm{op}_1 \neq c_s\text{--}$ when $n \ge 1$). Take a complete DFA $\mathcal{C}$ recognizing the valid burst sequences and complement its accepting states. Run $\mathcal{C}$'s complement on $w$ by resetting $\mathbf{x} := 0$ on every input letter: from an accepting initial state, move on the first letter (guard $\mathbf{true}$) to $(q_{\mathcal{C},0}, 1)$; thereafter track the current burst length capped at $R_{\max} + 1$, continuing the burst on $\mathbf{x} = 0$ and committing the completed burst to $\mathcal{C}$ on $\mathbf{x} > 0$; mark state $(q_{\mathcal{C}}, \ell)$ accepting iff $\delta_{\mathcal{C}}(q_{\mathcal{C}}, \ell)$ is non-accepting in $\mathcal{C}$. Only guards $\mathbf{x} = 0$, $\mathbf{x} > 0$, and $\mathbf{true}$ are used.

4. **$\mathcal{A}_D$ (violation of (D) assuming (A)–(C)):** Take the union of 8 sub-automata $\mathcal{A}_{D,L}$, one for each `new = 0` counter burst length $L = \ell(s, 0, \mathrm{dec}) \in \{4s - 3, 4s - 2\}$ ($s \in \{1..4\}$, $\mathrm{dec} \in \{0, 1\}$), with target set $T_s := \{4s - 3, 4s - 1\}$ and cap $M_0 = 17$. In $\mathcal{A}_{D,L}$:
   - From non-accepting `start`: self-loop on $\mathbf{true}$, or reset $\mathbf{x} := 0$ to `after_prev` (guessing the last letter before the candidate burst; valid since every counter burst is preceded by the marker at $t = 0$).
   - From `after_prev`: on $\mathbf{x} > 0$, reset $\mathbf{x} := 0$ and go to `b_1` (ensuring the candidate burst truly begins here).
   - For $1 \le k < L$: `b_k` goes to `b_{k+1}` on $\mathbf{x} = 0$ (no reset).
   - From accepting `b_L` (which has **no** $\mathbf{x} = 0$ transition, forcing the candidate burst to end at exact length $L$): go to accepting `walk` on $0 < \mathbf{x} < 1$, to `at_1` on $\mathbf{x} = 1$, and to `acc` on $\mathbf{x} > 1$.
   - From accepting `walk`: self-loop on $0 < \mathbf{x} < 1$, go to `at_1` on $\mathbf{x} = 1$, and to `acc` on $\mathbf{x} > 1$.
   - For $1 \le c \le 17$: `at_c` goes to `at_{min(c+1, 17)}` on $\mathbf{x} = 1$; if $c \notin T_s$, `at_c` is accepting and moves to `acc` on $\mathbf{x} > 1$ (if $c \in T_s$, `at_c` is non-accepting and has no $\mathbf{x} > 1$ transition).
   - *Correctness:* A run enters `b_L` iff it picks the exact full span of a burst of length $L$ at some timestamp $t$. Since $\mathbf{x}$ is never reset after `b_1`, `at_c` reads the exact length (capped at $17$) of the burst at timestamp $t + 1$ (or `b_L`/`walk`/`acc` accepts if no letter occurs at $t + 1$). Thus $\mathcal{A}_{D,L}$ accepts iff some burst of length $L$ lacks a matching burst of length in $T_s$ at timestamp $t + 1$.

Combining (1)–(4), $\mathcal{L}(\mathcal{A}) = \mathbb{T}(\{a\}) \setminus \mathcal{L}_{\mathrm{enc}}(M)$: if (A) fails, $\mathcal{A}_A$ accepts; if (A) holds and (B) fails, $\mathcal{A}_B$ accepts; if (C) fails, $\mathcal{A}_C$ accepts; if (A)–(C) hold and (D) fails, $\mathcal{A}_D$ accepts; and if (A)–(D) all hold, none of $\mathcal{A}_A, \mathcal{A}_B, \mathcal{A}_C, \mathcal{A}_D$ accepts.

### 3.3 Finiteness of $\mathrm{Reach}(M) \iff \mathcal{L}(\mathcal{A}) \in \mathrm{DTA}$

**(⇒) If $\mathrm{Reach}(M)$ is finite, then $\mathcal{L}(\mathcal{A}) \in \mathrm{DTA}_{-,1}$ (hence $\in \mathrm{DTA}$).**
Let $K := \max_{(p, u) \in \mathrm{Reach}(M)} \sum_{s=1}^4 u(c_s) < \infty$. Every word in $\mathcal{L}_{\mathrm{enc}}(M)$ contains at most $K$ counter bursts in any open unit interval $(i, i + 1)$, so every closed interval $[t - 1, t]$ contains at most $2K + 2$ bursts (at most $K$ in each of two adjacent open unit intervals, plus at most $2$ integer markers).

Build a complete $\mathrm{DTA}$ $\mathcal{D}$ with $B := 2K + 3$ clocks and constants strictly in $\{0, 1\}$ recognizing $\mathcal{L}_{\mathrm{enc}}(M)$:
- Track the finite-state syntax checker $\mathcal{C}$ for (C) and keep in the finite control a list of active completed bursts lying in $[t - 1, t]$ (at most $2K + 2$ entries), each assigned a distinct clock $x_j$ recording its burst timestamp, along with its burst length $\ell_j$, a flag `matched_j`, and a flag `eq1_j` indicating whether $x_j = 1$ held during the currently open burst `cur` (which holds its own clock $x_{\mathrm{cur}}$, length $\ell_{\mathrm{cur}}$, and flag `is_first`).
- On each letter $a$, the guard classifies every active clock into the mutually exclusive partition $\{\mathbf{x} = 0,\; 0 < \mathbf{x} < 1,\; \mathbf{x} = 1,\; \mathbf{x} > 1\}$ (constants in $\{0, 1\}$ only, hence completely deterministic), with the initial location before the first letter non-accepting (so $\varepsilon \notin \mathcal{L}(\mathcal{D})$):
  - First letter: reject if $x_0 > 0$; otherwise reset $x_0 := 0$ and open `cur` with `len = 1, is_first = true, matched = false`.
  - If $x_{\mathrm{cur}} = 0$: increment $\ell_{\mathrm{cur}}$ (reject if $> R_{\max}$).
  - If $x_{\mathrm{cur}} > 0$: commit `cur` to $\mathcal{C}$ (reject if invalid syntax) and check all active entries `b` using their recorded `eq1_b` flag from when `cur` was read:
    - if `eq1_b` is true and `b` is a marker, verify $\ell_{\mathrm{cur}} \ge M_0$ and mark `matched_b = true`;
    - if `eq1_b` is true and `b` is a `new = 0` burst of counter $s$, verify $\ell_{\mathrm{cur}} \in \{4s - 3, 4s - 1\}$ and mark `matched_b = true`;
    - if `cur` is a marker, not `is_first`, and no active marker had `eq1_b` true, reject (catches non-integer markers);
    - push `cur` into the active list (with `matched = false`), retire every entry `b` with $x_b > 1$ at the new letter's timestamp (rejecting if any retired marker has `matched_b = false` or any retired `new = 0` burst has `matched_b = false`), update `eq1_b := (x_b == 1)` for all remaining active entries, reject if more than $2K + 2$ entries remain active, allocate a free clock for the new burst, reset it to $0$, and set `len = 1, is_first = false, matched = false`.
- At acceptance (EOF): commit `cur` to $\mathcal{C}$ (requiring accepting state, so `cur` is $(q_0, \bot)$ with $u_0 = \emptyset$), verify `cur` is a marker at an integer timestamp (either `is_first` or some active marker has `eq1_b = true`), and verify every remaining active (unexpired) `new = 0` burst has `matched_b = true` (rejecting any `new = 0` burst in $u_1$ whose $t + 1$ falls past $t_N$).

By exact agreement with conditions (A)–(D), $\mathcal{L}(\mathcal{D}) = \mathcal{L}_{\mathrm{enc}}(M)$. Because $\mathrm{DTA}$s (and $\mathrm{DTA}_{B,1}$s) are closed under complementation, $\mathcal{L}(\mathcal{A}) = \mathbb{T}(\{a\}) \setminus \mathcal{L}_{\mathrm{enc}}(M)$ is recognized by a $\mathrm{DTA}_{B,1}$ (hence a $\mathrm{DTA}$).

**(⇐) If $\mathrm{Reach}(M)$ is infinite, then $\mathcal{L}(\mathcal{A}) \notin \mathrm{DTA}$.**
Suppose for contradiction that some $\mathrm{DTA}$ recognizes $\mathcal{L}(\mathcal{A})$. By closure of $\mathrm{DTA}$s under complementation, some complete deterministic $\mathcal{D}'$ with finite control $L'$, $k$ clocks $X'$, and maximal constant $M'$ recognizes $\mathcal{L}_{\mathrm{enc}}(M)$.

Since $Q$ is finite and $\mathrm{Reach}(M) \subseteq Q \times \mathbb{N}^4$ is infinite, there exists a reachable configuration $(p_n, u_n)$ with $u_n(c_s) \ge k + 2$ for some $s \in \{1, 2, 3, 4\}$. Because $u_0 = \mathbf{0}$, necessarily $n \ge 2$ (a single transition increments a counter by at most $1$). Fix a valid run $\pi = (p_0, u_0) \xrightarrow{\delta_1} \dots \xrightarrow{\delta_n} (p_n, u_n)$ and realize it as a valid encoding in $\mathcal{L}_{\mathrm{enc}}(M)$ by assigning distinct fractional timestamps $\phi \in (\frac{s'-1}{5}, \frac{s'}{5})$ to every counter unit alive during $\pi$.

In block $u_n$ (on $(0, 1)$), at most $1$ unit of $c_s$ has `new = 1`, so at least $k + 1$ units of $c_s$ have `new = 0`; select $k + 1$ of them, say $e_1, \dots, e_{k+1}$, ordered by their fractional parts $\phi_1 < \dots < \phi_{k+1}$ in $(\frac{s-1}{5}, \frac{s}{5})$. Choose pairwise disjoint open intervals $I_j = (a_j, b_j) \subset (\frac{s-1}{5}, \frac{s}{5})$ with $\phi_j \in I_j$ containing no other unit's fractional part, ordered $b_1 < a_2 < b_2 < \dots < a_{k+1} < b_{k+1}$. Set $U := \prod_{j=1}^{k+1} I_j \subset \mathbb{R}^{k+1}$.

Let $T_{\mathrm{fix}} \subset [0, 1]$ be the finite set of all other fixed timestamps appearing in the prefix $w_{\mathrm{pre}}$ consisting of $(p_n, \delta_n)\, u_n\, (p_{n-1}, \delta_{n-1})$ (ending with marker $(p_{n-1}, \delta_{n-1})$ at fixed timestamp $1$). Consider the finite family of proper affine hyperplanes in $\mathbb{R}^{k+1}$ given by $\tau_j - \tau_{j'} = z$ ($j \ne j'$) and $\tau_j - t = z$ ($t \in T_{\mathrm{fix}}$) for all integers $z$ with $|z| \le M'$. Because $U$ is open and a finite union of proper affine hyperplanes is closed and nowhere dense, there exist $\vec{\psi} = (\psi_1, \dots, \psi_{k+1}) \in U$ and $\varepsilon > 0$ such that the open ball $B(\vec{\psi}, \varepsilon) \subseteq U$ avoids every hyperplane in the family.

For any $\vec{\tau} \in B(\vec{\psi}, \varepsilon)$, let $w_{\mathrm{pre}}(\vec{\tau})$ be the prefix obtained by placing bursts $e_1, \dots, e_{k+1}$ at $\tau_1, \dots, \tau_{k+1}$ (leaving all timestamps in $T_{\mathrm{fix}}$ fixed), and let $w_{\mathrm{suf}}(\vec{\psi})$ be the fixed suffix starting after marker $(p_{n-1}, \delta_{n-1})$ in which, for every $j \in \{1, \dots, k + 1\}$ and every block $u_i$ ($1 \le i \le n - 1$) in which unit $e_j$ is alive, its burst is placed at timestamp $(n - i) + \psi_j$ (and every unit outside $\{e_1, \dots, e_{k+1}\}$ is placed at its original fractional part plus integer offset $n - i$). Because each $I_j$ contains no other unit's fractional part across the entire run $\pi$ and $\psi_j \in I_j$ preserves all strict timestamp orderings, every block $u_n, \dots, u_1$ preserves (C.3) and every unit $e_j$ matches at exact step $+1$ across all blocks where it is alive. Note that:
1. $w_{\mathrm{pre}}(\vec{\psi}) \cdot w_{\mathrm{suf}}(\vec{\psi}) \in \mathcal{L}_{\mathrm{enc}}(M)$ (so $\mathcal{D}'$ accepts it).
2. The letter count and timestamp order of $w_{\mathrm{pre}}(\vec{\tau})$ are constant across $U$, and every atomic clock comparison evaluated by $\mathcal{D}'$ while reading $w_{\mathrm{pre}}(\vec{\tau})$ compares differences of elements from $T_{\mathrm{fix}} \cup \{\tau_1, \dots, \tau_{k+1}\}$ against integers $z$ with $|z| \le M'$, hence has constant truth value across the connected ball $B(\vec{\psi}, \varepsilon)$.
3. Therefore $\mathcal{D}'$ executes the exact same sequence of transitions on $w_{\mathrm{pre}}(\vec{\tau})$ for all $\vec{\tau} \in B(\vec{\psi}, \varepsilon)$, ending at fixed timestamp $t_{\mathrm{end}} = 1$ in the exact same control state $q \in L'$ and with the same reset-source map $\rho : X' \to T_{\mathrm{fix}} \cup \{\tau_1, \dots, \tau_{k+1}\}$.

Since $|X'| = k < k + 1$, some index $j^* \in \{1, \dots, k + 1\}$ lies outside the image of $\rho$. Define $\vec{\tau}' \in B(\vec{\psi}, \varepsilon)$ by replacing $\psi_{j^*}$ with $\psi_{j^*} + \varepsilon / 2$ and keeping all other coordinates equal to $\psi_j$. Then $\mathcal{D}'$ reaches the exact same configuration $(q, \mu, 1)$ after reading $w_{\mathrm{pre}}(\vec{\tau}')$ as after reading $w_{\mathrm{pre}}(\vec{\psi})$, so $\mathcal{D}'$ accepts $w_{\mathrm{pre}}(\vec{\tau}') \cdot w_{\mathrm{suf}}(\vec{\psi})$. However, the `new = 0` burst $e_{j^*}$ now occurs at timestamp $\psi_{j^*} + \varepsilon / 2 \in I_{j^*}$, and because $I_{j^*}$ contains no other unit's fractional part and $\psi_{j^*} + \varepsilon / 2 \ne \psi_{j^*}$, block $u_{n-1}$ contains no burst at timestamp $1 + \psi_{j^*} + \varepsilon / 2$, violating condition (D). Thus $w_{\mathrm{pre}}(\vec{\tau}') \cdot w_{\mathrm{suf}}(\vec{\psi}) \notin \mathcal{L}_{\mathrm{enc}}(M)$, contradiction.

Therefore $\mathrm{Reach}(M)$ is finite iff $\mathcal{L}(\mathcal{A})$ is recognized by a $\mathrm{DTA}$ (and iff recognized by a $\mathrm{DTA}_{-,m'}$ for any fixed $m' \ge 1$, since for finite $\mathrm{Reach}(M)$ the witness $\mathcal{D}$ uses only constants $\{0, 1\}$). By Theorem 5.1 of the paper (undecidability of 4-LCM finiteness), $\mathrm{DTA}$ membership for unary $\mathrm{NTA}_{1,1}$ is undecidable. $\square$

---

## 4. Independent Computational Verification

The standalone pure-integer script [verify.py](verify.py) (SHA-256 `1f18dbfc172e02c989017b9c632bcc26bc0f0262b4eb4fc1d1ae13918e46e86c`, `sha8=1f18dbfc`, `827` lines, `29,941` bytes, `6,702` AST nodes, imports strictly `{ast, signal, sys}`, `0` `//` (`FloorDiv`), `0` `/`, `0` `**`, `1` `open(__file__)` call, `signal.alarm(30)`) performs:
- Hardened AST self-audit enforcing all import/operator/builtin/`signal.alarm` invariants.
- Exact $m = 0$ determinization (`determinize_nta10`) verified against exact nondeterministic $\mathrm{NTA}_{1,0}$ semantics across three nondeterministic instances (binary and unary, with simultaneous letters, non-resetting `x = 0` checks, and burst-parity transitions; `27` test cases).
- Exact rational `(num, den)` simulation (reduced via `divmod`-based Euclidean GCD) of the full 4-component complement $\mathcal{A}_A \cup \mathcal{A}_B \cup \mathcal{A}_C \cup \mathcal{A}_D$ (enforcing guard constants strictly in $\{0, 1\}$) on a concrete 4-LCM with all three op types (`c++`, `c--`, `c == 0?`), testing `4` valid runs (incl. `n = 0`, 4-step run, lossy drop, and `(new=1, dec=1)`), `19` adversarial mutations targeting every component (incl. empty word, $t_1 > 0$, short marker, skipped integer, non-integer EOF, paired fake non-integer markers, counter reordering, missing `dec = 1`, zero-test violation, bad transition, shifted $t + 1$, missing $t + 1$, wrong counter at $t + 1$, matching against `dec = 1`, nonempty $u_0$, and unmatched `new = 0` in $u_1$), and `2` regression tests on a 2-state 4-LCM with an initial decrement `q0 --c1-- --> q1` (`25` total tests), cross-checked against the exact deterministic circular-buffer $\mathrm{DTA}$ simulation (with marker `matched_b` tracking matching Section 3.3).
- Bijection check for the `16` counter-unit burst codes.

Running `.venv/bin/python -u -B -W error verify.py` returns exit code `0` deterministically with output:

```text
PASS ast_nodes=6702 floor_div_ops=0 open_calls=1 m0_tests=27 m1_tests=25 unit_bijection=16 rules=A,B,C,D dta_buffer=OK
```

*(Note on `A_C`: in `verify.py`, condition (C) is evaluated by resetting the clock on every letter to parse exact burst lengths via `x == 0` vs `x > 0` and running the deterministic syntax checker directly, matching the finite-state automaton $\mathcal{C}$ of Section 3.2.)*

## 5. Limitations & Unchecked Literature

- The undecidability construction exploits **weakly monotonic** timestamps ($0 \le t_1 \le \dots \le t_n$, VoR p. `42:4`); the strictly monotonic variant ($0 \le t_1 < \dots < t_n$) remains open.
- The proof has not undergone external peer review or machine-checked formalization.
- Secondary citing works (Clemente and Skrzypczak, *ICALP 2021*; Wang et al., *Applied Sciences* 2022; Sarwar 2026; Kiaghadi 2026; and Zenodo `25886116`) were screened by title only.
