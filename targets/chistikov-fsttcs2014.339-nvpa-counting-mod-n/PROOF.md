# Proof: Nondeterministic VPA State Complexity of $\{a^{tn} b^{tn} : t \ge 0\}$ is $\Theta(\sqrt{n})$

We settle Open Question 3 of Dmitry Chistikov, *"Notes on Counting with Finite Machines"*, FSTTCS 2014, LIPIcs Vol. 29, pp. 339–350 (Section 6, p. 349).

## Theorem

For every integer $n \ge 1$, let $L_n = \{a^{tn} b^{tn} : t = 0, 1, 2, \dots\}$ over the partitioned alphabet $\Sigma = \Sigma_{\mathrm{call}} \cup \Sigma_{\mathrm{ret}} \cup \Sigma_{\mathrm{int}}$ with $\Sigma_{\mathrm{call}} = \{a\}$, $\Sigma_{\mathrm{ret}} = \{b\}$, and $\Sigma_{\mathrm{int}} = \emptyset$.

1. **(Upper bound)** For every $n \ge 1$, there exists an $\varepsilon$-free (in fact unambiguous) nondeterministic visibly pushdown automaton $A_n = (Q, \{q_{\mathrm{init}}\}, P, \delta, F)$ recognizing $L_n$ such that:
   - $|Q| \le 4\lfloor\sqrt{n}\rfloor + 2 \le 4\sqrt{n} + 2$ (and at most $4\sqrt{n} + 3$ if a dead sink state is added to make the transition relation total),
   - $|P| \le 4$ (constant stack alphabet),
   - every call state has at most $2$ outgoing transitions, every $(q, b, \gamma)$ pair has at most $1$ return transition, and $|\delta| \le 5\lfloor\sqrt{n}\rfloor + 5 \le 5\sqrt{n} + 5$,
   - every accepting run ends in $F$ with empty stack, and every non-accepting run either has no continuation or ends outside $F$ (so acceptance by final state and acceptance by final state with empty stack coincide on all words in $\Sigma^*$).

2. **(Lower bound)** For every $n \ge 1$, every (possibly nondeterministic) visibly pushdown automaton $A = (Q, Q_0, P, \delta, F)$ recognizing $L_n$—with arbitrary finite stack alphabet $P$, arbitrary set of initial states $Q_0 \subseteq Q$, and under either final-state or final-state-and-empty-stack acceptance (and whether or not return transitions may inspect the bottom-of-stack marker $\bot$)—satisfies
   $$|Q| \ge \lceil \sqrt{n} \rceil.$$
   Moreover, restricting $A$ to the states $Q' \subseteq Q$ and transitions $\delta' \subseteq \delta$ visited in an accepting run on $a^n b^n$ (with initial state $\{q_0\}$) still accepts $a^n b^n$ and only a subset of $L_n$, so $|Q'| \ge \lceil\sqrt{n}\rceil$ and hence $|\delta| \ge |\delta'| \ge |Q'| - 1 \ge \lceil\sqrt{n}\rceil - 1$ (and if every state is reachable from $Q_0$, then $|\delta| \ge |Q| - |Q_0|$).

Consequently, the state complexity (as well as $|Q| + |P|$, $|Q|\cdot|P|$, and transition complexity $|\delta|$) of recognizing $L_n$ with nondeterministic VPAs is $\Theta(\sqrt{n})$ for all $n \ge 1$.

*(Remark: For $n = 0$, $L_0 = \{\varepsilon\}$ is trivially recognized with $1$ state.)*

---

## Proof of Part 1 (Upper Bound)

### Model Verification

Following Chistikov [FSTTCS 2014, Section 5, p. 346] and Alur–Madhusudan [J. ACM 56(3):16:1–43, 2009], a nondeterministic VPA over $\Sigma_{\mathrm{call}} = \{a\}$, $\Sigma_{\mathrm{ret}} = \{b\}$, $\Sigma_{\mathrm{int}} = \emptyset$ is specified by:
- a finite set of control states $Q$, initial state $q_{\mathrm{init}} \in Q$, and accepting states $F \subseteq Q$,
- a finite stack alphabet $P$ (disjoint from the bottom-of-stack symbol $\bot$),
- call transitions $\delta_c \subseteq Q \times \{a\} \times Q \times P$, written $q \xrightarrow{a / +\gamma} q'$, which push $\gamma \in P$ onto the stack without inspecting the top symbol,
- return transitions $\delta_r \subseteq Q \times \{b\} \times P \times Q$, written $q \xrightarrow{b / -\gamma} q'$, which pop $\gamma \in P$ when $\gamma$ is the top symbol of the stack (none of our transitions pop $\bot$, so the automaton behaves identically under the convention where $\bot$ cannot be popped and the convention where $\bot$ is kept when returning on an empty stack),
- no internal transitions and no $\varepsilon$-transitions.

A configuration is a triple $(q, s, u)$ with $q \in Q$, stack $s \in P^* \bot$ (top symbol on the left), and remaining input $u \in \{a, b\}^*$. The initial configuration on input $w$ is $(q_{\mathrm{init}}, \bot, w)$. A word $w$ is accepted iff there is a run $(q_{\mathrm{init}}, \bot, w) \vdash^* (q, s, \varepsilon)$ with $q \in F$.

*(Note on totality: Adding a single non-accepting sink state $q_{\mathrm{sink}}$ with $q_{\mathrm{sink}} \xrightarrow{a / +0} q_{\mathrm{sink}}$ and $q_{\mathrm{sink}} \xrightarrow{b / -\gamma} q_{\mathrm{sink}}$ for all $\gamma \in P \cup \{\bot\}$, and routing every missing $(q, a)$ or $(q, b, \gamma)$ transition to $q_{\mathrm{sink}}$, makes the transition relation total without changing $L(A_n)$ and adds only $1$ state.)*

### Idea

For $n = qm + r$ with $m \approx \sqrt{n}$, $q \approx \sqrt{n}$, and $1 \le r \le m$, the automaton splits each $a^{tn}$ nondeterministically into $t$ blocks of the form $a^{k_j m + r}$ ($k_j \ge 0$), pushing a marker $M$ at the end of each block and pushing $1$ at the start of each length-$m$ subblock (with $0$ filling the remaining $m - 1$ positions and the $r - 1$ positions before $M$, and $1_0$ replacing the very first $1$ to mark the bottom of the stack). The push phase therefore guarantees that the spacing between consecutive $1$/$1_0$ symbols is *always* exactly $m - 1$ zeros, without remembering $k_j$. When reading $b$'s, the pop phase reads the stack in reverse: on each block, it pops $M$ and $r - 1$ zeros, and then counts the number of $1$ (or $1_0$) symbols before the next $M$ (ignoring the $0$ symbols, whose exact count is already guaranteed by the push phase!), verifying $k_j = q$ using only $q + 1$ states. The bottom marker $1_0$ is popped at the end of the last block and transitions to the dead-end accepting state $q_{\mathrm{acc}}$, forcing $|b| = |a| = tn$ and empty stack.

### Small Cases ($n = 1, 2$)

- **$n = 1$ ($L_1 = \{a^t b^t : t \ge 0\}$):**
  $Q = \{q_{\mathrm{init}}, p_0, c_0, q_{\mathrm{acc}}\}$, $F = \{q_{\mathrm{init}}, q_{\mathrm{acc}}\}$, $P = \{0, 1_0\}$.
  - Call transitions: $q_{\mathrm{init}} \xrightarrow{a/+1_0} p_0$, $p_0 \xrightarrow{a/+0} p_0$.
  - Return transitions: $p_0 \xrightarrow{b/-0} c_0$, $p_0 \xrightarrow{b/-1_0} q_{\mathrm{acc}}$, $c_0 \xrightarrow{b/-0} c_0$, $c_0 \xrightarrow{b/-1_0} q_{\mathrm{acc}}$.
  - Sizes: $|Q| = 4 \le 4\lfloor\sqrt{1}\rfloor + 2 = 6$, $|P| = 2 \le 4$, $|\delta| = 6 \le 5\lfloor\sqrt{1}\rfloor + 5 = 10$.
  - Correctness: Accepting state $q_{\mathrm{init}}$ accepts $\varepsilon$ and has no incoming transitions. Any nonempty accepted word must start with $a$ (pushing $1_0$ at bottom, moving to $p_0$), read $s - 1 \ge 0$ more $a$'s (pushing $0^{s-1}$), then switch irreversibly to $b$'s (no $a$-transitions leave $\{c_0, q_{\mathrm{acc}}\}$ and no $b$-transition re-enters $p_0$), pop $0^{s-1}$ staying in $c_0$ (if $s \ge 2$), and pop $1_0$ entering the dead-end accepting state $q_{\mathrm{acc}}$ with empty stack. Thus $L(A_1) = \{a^s b^s : s \ge 0\} = L_1$.

- **$n = 2$ ($L_2 = \{a^{2t} b^{2t} : t \ge 0\}$):**
  $Q = \{q_{\mathrm{init}}, p_0, p_1, c_0, c_1, q_{\mathrm{acc}}\}$, $F = \{q_{\mathrm{init}}, q_{\mathrm{acc}}\}$, $P = \{0, 1, 1_0\}$.
  - Call transitions: $q_{\mathrm{init}} \xrightarrow{a/+1_0} p_1$, $p_1 \xrightarrow{a/+0} p_0$, $p_0 \xrightarrow{a/+1} p_1$.
  - Return transitions: $p_0 \xrightarrow{b/-0} c_0$, $c_0 \xrightarrow{b/-1} c_1$, $c_1 \xrightarrow{b/-0} c_0$, $c_0 \xrightarrow{b/-1_0} q_{\mathrm{acc}}$.
  - Sizes: $|Q| = 6 \le 4\lfloor\sqrt{2}\rfloor + 2 = 6$, $|P| = 3 \le 4$, $|\delta| = 7 \le 5\lfloor\sqrt{2}\rfloor + 5 = 10$.
  - Correctness: Accepting state $q_{\mathrm{init}}$ accepts $\varepsilon$ and has no incoming transitions. For nonempty words, call transitions can only reach $p_0$ (the unique push state with an outgoing $b$-transition) after reading $a^{2t}$ for some $t \ge 1$, producing stack $(01)^{t-1} 0 1_0 \bot$ (top on the left). Return transitions switch irreversibly to $\{c_0, c_1, q_{\mathrm{acc}}\}$ (no $a$-transitions leave $\{c_0, c_1, q_{\mathrm{acc}}\}$ and no $b$-transition re-enters $\{q_{\mathrm{init}}, p_0, p_1\}$), pop $0$ to $c_0$, alternate $1 \to c_1$ and $0 \to c_0$ exactly $t - 1$ times, and pop $1_0$ at $c_0$ to enter the dead-end accepting state $q_{\mathrm{acc}}$ with empty stack. Thus $L(A_2) = L_2$.

### General Case ($n \ge 3$)

Let $m = \max(2, \lfloor \sqrt{n} \rfloor)$. Write $n - 1 = q m + r'$ with integers $q \ge 0$ and $0 \le r' \le m - 1$, and set $r = r' + 1$. Then:
$$n = qm + r, \qquad 1 \le r \le m.$$
Let us verify the parameter bounds:
- For $n = 3$: $m = 2$, $q = 1$, $r = 1$.
- For $n \ge 4$: $m = \lfloor \sqrt{n} \rfloor \ge 2$, and since $m^2 \le n \le (m + 1)^2 - 1 = m^2 + 2m$, we have $m^2 - 1 \le n - 1 \le m^2 + 2m - 1$, so $1 \le m - 1 \le q \le m + 1$.

Define $A_n = (Q, \{q_{\mathrm{init}}\}, P, \delta, F)$ as follows:
- Stack alphabet: $P = \{0, 1, 1_0, M\}$ (so $|P| = 4$).
- States (all pairwise distinct):
  $$Q = \{q_{\mathrm{init}}, q_{\mathrm{acc}}\} \;\cup\; \{p_0, p_1, \dots, p_{m-1}\} \;\cup\; \{u_1, \dots, u_{r-1}\} \;\cup\; \{v_1, \dots, v_{r-1}\} \;\cup\; \{c_0, c_1, \dots, c_q\}.$$
  (When $r = 1$, the sets $\{u_1, \dots, u_{r-1}\}$ and $\{v_1, \dots, v_{r-1}\}$ are empty.)
  For uniform notation, write $v_0 := c_0$.
- Accepting states: $F = \{q_{\mathrm{init}}, q_{\mathrm{acc}}\}$.
- **Call transitions** ($\Sigma_{\mathrm{call}} = \{a\}$, stack-independent, each pushing one symbol in $P$):
  1. $q_{\mathrm{init}} \xrightarrow{a / +1_0} p_1$ (valid since $m \ge 2$).
  2. $p_i \xrightarrow{a / +0} p_{(i+1) \bmod m}$ for each $i = 1, \dots, m - 1$.
  3. $p_0 \xrightarrow{a / +1} p_1$.
  4. Remainder gadget of length $r$:
     - If $r = 1$: $p_0 \xrightarrow{a / +M} p_0$.
     - If $r \ge 2$: $p_0 \xrightarrow{a / +0} u_1$, $u_i \xrightarrow{a / +0} u_{i+1}$ for $i = 1, \dots, r - 2$, and $u_{r-1} \xrightarrow{a / +M} p_0$.
- **Return transitions** ($\Sigma_{\mathrm{ret}} = \{b\}$, popping one symbol in $P$):
  1. $p_0 \xrightarrow{b / -M} v_{r-1}$ (which is $c_0$ when $r = 1$).
  2. $v_i \xrightarrow{b / -0} v_{i-1}$ for each $i = r - 1, \dots, 1$.
  3. For each $k = 0, \dots, q - 1$: $c_k \xrightarrow{b / -0} c_k$ and $c_k \xrightarrow{b / -1} c_{k+1}$.
  4. $c_{q-1} \xrightarrow{b / -1_0} q_{\mathrm{acc}}$ (valid since $q \ge 1$).
  5. $c_q \xrightarrow{b / -M} v_{r-1}$ (which is $c_0$ when $r = 1$).

### Size Bounds

- **States:** $|Q| = 2 + m + (r - 1) + (r - 1) + (q + 1) = m + q + 2r + 1$.
  - For $n = 3$: $|Q| = 2 + 1 + 2 + 1 = 6 = 4\lfloor\sqrt{3}\rfloor + 2$.
  - For $n \ge 4$: $m = \lfloor\sqrt{n}\rfloor$, $q \le m + 1$, and $r \le m$, so
    $$|Q| \le m + (m + 1) + 2m + 1 = 4m + 2 = 4\lfloor\sqrt{n}\rfloor + 2 \le 4\sqrt{n} + 2.$$
- **Stack alphabet:** $|P| = 4$.
- **Transitions:** Counting each item above:
  - Call transitions: $1 + (m - 1) + 1 + r = m + r + 1$.
  - Return transitions: $1 + (r - 1) + 2q + 1 + 1 = 2q + r + 2$.
  - Total: $|\delta| = m + 2q + 2r + 3$.
    - For $n = 3$: $|\delta| = 2 + 2 + 2 + 3 = 9 \le 5\lfloor\sqrt{3}\rfloor + 5 = 10$.
    - For $n \ge 4$: $|\delta| \le m + 2(m + 1) + 2m + 3 = 5m + 5 = 5\lfloor\sqrt{n}\rfloor + 5 \le 5\sqrt{n} + 5$.
- **Out-degree:** Every state in $Q_{\mathrm{push}}$ has at most $2$ outgoing call transitions (only $p_0$ has $2$). Every pair $(q, \gamma) \in Q \times P$ has at most $1$ outgoing return transition (the return phase is deterministic; $c_{q-1}$ has $3$ return transitions in total, one for each of $0, 1, 1_0$, and every other state has at most $2$).

### Correctness Proof ($L(A_n) = L_n$)

Let $Q_{\mathrm{push}} = \{q_{\mathrm{init}}, p_0, \dots, p_{m-1}, u_1, \dots, u_{r-1}\}$ and $Q_{\mathrm{pop}} = \{v_1, \dots, v_{r-1}, c_0, \dots, c_q, q_{\mathrm{acc}}\}$. Notice that $Q = Q_{\mathrm{push}} \sqcup Q_{\mathrm{pop}}$.

**Step 1 (Shape of accepted words).**
- No transition leads back to $q_{\mathrm{init}}$. Thus $\varepsilon$ is accepted (since $q_{\mathrm{init}} \in F$, with empty stack $\bot$), and no nonempty accepted word can end in $q_{\mathrm{init}}$.
- No call transition leaves $Q_{\mathrm{pop}}$, and $q_{\mathrm{acc}} \in Q_{\mathrm{pop}}$ is the only accepting state in $Q_{\mathrm{pop}}$.
- The only return transition leaving $Q_{\mathrm{push}}$ starts at $p_0$ and enters $Q_{\mathrm{pop}}$.
- Hence every nonempty accepting run on a word $w$ must split as $w = a^x b^y$ with $x, y \ge 1$, where:
  1. starting at $(q_{\mathrm{init}}, \bot)$, reading $a^x$ follows call transitions and ends at $(p_0, w_s \bot)$ for some stack word $w_s \in P^x$ (here $w_s$ is written bottom-to-top, so its reversal $w_s^R$ is top-to-bottom);
  2. starting at $(p_0, w_s \bot)$, reading $b^y$ follows return transitions and ends in $q_{\mathrm{acc}}$.

**Step 2 (Exact characterization of the push phase).**
In the call transitions, starting from $q_{\mathrm{init}}$, the automaton is forced to execute the unique length-$m$ path
$$q_{\mathrm{init}} \xrightarrow{a/+1_0} p_1 \xrightarrow{a/+0} p_2 \xrightarrow{a/+0} \cdots \xrightarrow{a/+0} p_{m-1} \xrightarrow{a/+0} p_0,$$
pushing $1_0 0^{m-1}$. From $p_0$, each excursion returning to $p_0$ without revisiting $p_0$ strictly in between is either:
- the length-$m$ cycle $p_0 \xrightarrow{a/+1} p_1 \xrightarrow{a/+0} \cdots \xrightarrow{a/+0} p_0$, pushing $1 0^{m-1}$, or
- the length-$r$ remainder gadget $p_0 \to (u_1 \to \cdots \to u_{r-1}) \to p_0$, pushing $0^{r-1} M$.

Therefore, a stack word $w_s \in P^+$ (bottom-to-top) is reachable at $p_0$ from $(q_{\mathrm{init}}, \bot)$ on input $a^{|w_s|}$ and has top symbol $M$ (as required by the unique return transition $p_0 \xrightarrow{b/-M} v_{r-1}$ leaving $p_0$) if and only if it decomposes uniquely as
$$w_s = 1_0 0^{m-1} (1 0^{m-1})^{k_1 - 1} 0^{r-1} M \;\cdot\; \prod_{j=2}^{t} \Big( (1 0^{m-1})^{k_j} 0^{r-1} M \Big)$$
for some integer $t \ge 1$ and integers $k_1 \ge 1$, $k_2, \dots, k_t \ge 0$. (Excursions ending in a length-$m$ cycle leave $0$ on top of the stack, on which $p_0$ has no return transition.)

Moreover, note that $1_0$ appears *strictly once* in $w_s$, as its very first (bottommost) symbol, and $M$ appears strictly $t$ times, at the end of each block $j = 1, \dots, t$. Also note that the length of block $j$ is $k_j m + r$, so
$$x = |w_s| = \sum_{j=1}^{t} (k_j m + r).$$

**Step 3 (Exact characterization of the pop phase).**
Read $w_s^R$ (top-to-bottom) starting from $p_0$:
$$w_s^R = M 0^{r-1} (0^{m-1} 1)^{k_t} \;\cdot\; M 0^{r-1} (0^{m-1} 1)^{k_{t-1}} \;\cdots\; M 0^{r-1} (0^{m-1} 1)^{k_1 - 1} 0^{m-1} 1_0.$$
Every state in $\{p_0\} \cup Q_{\mathrm{pop}}$ has *at most one* outgoing return transition for any given stack symbol in $P$, so the pop phase is completely deterministic!

Let us trace the unique deterministic run on each block from $j = t$ down to $j = 1$:
- Entering a block $j$ at $p_0$ (for $j = t$) or at $c_q$ (for $j < t$) with top symbol $M$, the unique transition pops $M$ and moves to $v_{r-1}$.
- The next $r - 1$ symbols are $0^{r-1}$; the unique transitions move $v_{r-1} \to v_{r-2} \to \cdots \to v_1 \to v_0 = c_0$ (for $r = 1$, $0$ transitions are taken and we are already at $c_0$).
- **For each block $j \ge 2$:** the remaining symbols of block $j$ followed by the start of block $j - 1$ are $(0^{m-1} 1)^{k_j} M$. From $c_0$, each $0$ leaves $c_k$ unchanged and each $1$ increments $c_k$ to $c_{k+1}$ (for $0 \le k \le q - 1$). Notice that $c_k$ has no $M$-transition for $k < q$, and $c_q$ has no $0$- or $1$-transition.
  - If $k_j < q$, the automaton reaches $c_{k_j}$ facing $M$ and rejects.
  - If $k_j > q$, after $q$ copies of $0^{m-1} 1$ the automaton reaches $c_q$ facing $0$ and rejects.
  - If $k_j = q$, the automaton reaches $c_q$ facing the $M$ of block $j - 1$ (and never sees $1_0$ since $j \ge 2$), pops $M$, and moves to $v_{r-1}$ to begin block $j - 1$.
- **For block $j = 1$:** the remaining symbols down to $\bot$ are $(0^{m-1} 1)^{k_1 - 1} 0^{m-1} 1_0 \bot$.
  - If $k_1 < q$, the automaton reaches $c_{k_1 - 1}$ (with $k_1 - 1 < q - 1$), pops $0^{m-1}$ staying at $c_{k_1 - 1}$, faces $1_0$ (which has no transition from $c_k$ for $k \neq q - 1$), and rejects.
  - If $k_1 > q$, after $q - 1$ copies of $0^{m-1} 1$ the automaton reaches $c_{q-1}$, pops $0^{m-1}$, faces $1$ (not $1_0$), moves to $c_q$, faces $0$ (no transition from $c_q$), and rejects.
  - If $k_1 = q$, after $q - 1$ copies of $0^{m-1} 1$ the automaton reaches $c_{q-1}$, pops $0^{m-1}$ staying at $c_{q-1}$, pops $1_0$, and enters $q_{\mathrm{acc}}$ with empty stack $\bot$.

Since $q_{\mathrm{acc}}$ has no outgoing transitions and no earlier configuration in $Q_{\mathrm{pop}}$ is accepting, the run accepts if and only if $k_1 = k_2 = \dots = k_t = q$ and $y = |w_s| = x$ (all symbols of $w_s$ are popped and no extra $b$ remains).

When $k_1 = \dots = k_t = q$, we have
$$x = y = \sum_{j=1}^{t} (qm + r) = tn.$$
Conversely, for every integer $t \ge 1$, choosing $k_1 = \dots = k_t = q$ produces a unique valid accepting run on $a^{tn} b^{tn}$, ending in $q_{\mathrm{acc}}$ with empty stack $\bot$. (And for $t = 0$, $q_{\mathrm{init}} \in F$ accepts $\varepsilon$ with empty stack $\bot$.)

Therefore, $L(A_n) = \{a^{tn} b^{tn} : t = 0, 1, 2, \dots\} = L_n$, and $A_n$ is even unambiguous! $\square$

*(Remark: The same construction adapts to Salomaa's language $\{a_{i_1} \cdots a_{i_{tn}} b_{i_{tn}} \cdots b_{i_1} : i_s \in \{1, 2\}, t \ge 0\}$ by replacing $P$ with $\{1, 2\} \times \{0, 1, 1_0, M\}$ of size $8$, keeping $|Q| \le 4\sqrt{n} + 2$.)*

---

## Proof of Part 2 (Lower Bound)

Let $A = (Q, Q_0, P, \delta, F)$ be any (possibly nondeterministic) visibly pushdown automaton recognizing $L_n = \{a^{tn} b^{tn} : t = 0, 1, 2, \dots\}$, where $a \in \Sigma_{\mathrm{call}}$ and $b \in \Sigma_{\mathrm{ret}}$, with arbitrary finite stack alphabet $P$, arbitrary initial state set $Q_0 \subseteq Q$, and no $\varepsilon$-transitions.

If $n = 1$, then $Q_0 \neq \emptyset$ (as $\varepsilon \in L_1$) implies $|Q| \ge 1 = \lceil \sqrt{1} \rceil$.

Now suppose $n \ge 2$. Since $a^n b^n \in L_n$, there exists an accepting run of $A$ on $a^n b^n$. Let:
- $q_0, q_1, \dots, q_n \in Q$ (with $q_0 \in Q_0$) be the sequence of states visited while reading $a^n$, pushing stack symbols $\gamma_1, \gamma_2, \dots, \gamma_n \in P$ (so step $s$ is $q_{s-1} \xrightarrow{a / +\gamma_s} q_s$ for $1 \le s \le n$), and
- $r_0, r_1, \dots, r_n \in Q$ (with $r_0 = q_n$ and $r_n \in F$) be the sequence of states visited while reading $b^n$.

Because every $a$ pushes exactly one symbol and every $b$ pops exactly one symbol, immediately before reading the $k$-th $b$ ($1 \le k \le n$), the stack contents (top-to-bottom) are precisely $\gamma_{n+1-k} \gamma_{n-k} \cdots \gamma_1 \bot$. In particular, the bottom-of-stack marker $\bot$ is never exposed during $b^n$, and the $k$-th return transition is $r_{k-1} \xrightarrow{b / -\gamma_{n+1-k}} r_k$.

Consider the $n$ pairs of states
$$(q_i, r_{n-i}) \in Q \times Q \qquad \text{for } i = 1, 2, \dots, n.$$
Suppose for contradiction that $|Q|^2 < n$. By the Pigeonhole Principle, there exist indices $1 \le i < j \le n$ such that
$$q_i = q_j \qquad \text{and} \qquad r_{n-i} = r_{n-j}.$$
Set $d = j - i$ and $m = n - d$. Since $1 \le i < j \le n$, we have $1 \le d \le n - 1$ and hence $1 \le m \le n - 1$.

We splice out the middle segments to obtain a valid accepting run of $A$ on $a^m b^m$:
1. Start at $(q_0, \bot, a^m b^m)$ and follow the prefix $q_0 \to q_1 \to \cdots \to q_i$ on $a^i$, pushing $\gamma_1, \dots, \gamma_i$. The stack is now $\gamma_i \cdots \gamma_1 \bot$ (top on the left).
2. Since $q_i = q_j$ and call transitions do not inspect the stack (whether or not $\bot$ is allowed to be inspected on returns), follow $q_j \to q_{j+1} \to \cdots \to q_n = r_0$ on $a^{n-j}$, pushing $\gamma_{j+1}, \dots, \gamma_n$. (If $j = n$, this segment has length $0$ and $q_i = q_n = r_0$.) The stack is now $\gamma_n \cdots \gamma_{j+1} \gamma_i \cdots \gamma_1 \bot$.
3. Read $b^{n-j}$ following $r_0 \to r_1 \to \cdots \to r_{n-j}$. The top $n - j$ symbols of the stack are precisely $\gamma_n, \dots, \gamma_{j+1}$, matching the exact symbols popped along this segment of the original run. (If $j = n$, this segment has length $0$.) Upon reaching $r_{n-j}$, the stack is precisely $\gamma_i \cdots \gamma_1 \bot$.
4. Since $r_{n-j} = r_{n-i}$ and the stack $\gamma_i \cdots \gamma_1 \bot$ is *identical* to the stack at configuration $r_{n-i}$ of the original run, follow $r_{n-i} \to r_{n-i+1} \to \cdots \to r_n \in F$ on $b^i$, popping $\gamma_i, \dots, \gamma_1$ and ending in $(r_n, \bot, \varepsilon)$ with $r_n \in F$ and empty stack $\bot$.

Thus $a^m b^m$ is accepted by $A$ (under both final-state acceptance and final-state-with-empty-stack acceptance). However, $1 \le m \le n - 1$, so $a^m b^m \notin L_n$—a contradiction!

Hence $|Q|^2 \ge n$, and since $|Q|$ is an integer, $|Q| \ge \lceil \sqrt{n} \rceil$. (Removing states unreachable from $Q_0$ gives $|\delta| \ge |Q| - |Q_0|$. Moreover, for $n \ge 2$, the sub-automaton $A' = (Q', \{q_0\}, P, \delta', \{r_n\})$ formed by the states and transitions appearing in the accepting run on $a^n b^n$ satisfies $a^n b^n \in L(A') \subseteq L(A) = L_n$, so the same argument gives $|Q'| \ge \lceil \sqrt{n} \rceil$; since every state in $Q'$ is reachable from $q_0$ via $\delta'$, we obtain $|\delta| \ge |\delta'| \ge |Q'| - 1 \ge \lceil \sqrt{n} \rceil - 1$, which also holds trivially for $n = 1$.) $\square$

*(Note: The lower bound actually matches Theorem 6 of Chistikov [2014] because its proof uses only that $a^n b^n \in L_n$ and $a^m b^m \notin L_n$ for all $1 \le m \le n - 1$; we gave the complete self-contained argument above so no detail is left implicit.)*

---

## Conclusion

Combining Parts 1 and 2, for every integer $n \ge 1$, the minimum number of control states of a nondeterministic visibly pushdown automaton recognizing $\{a^{tn} b^{tn} : t = 0, 1, 2, \dots\}$ satisfies
$$\lceil \sqrt{n} \rceil \;\le\; |Q| \;\le\; 4\lfloor \sqrt{n} \rfloor + 2$$
(with constant stack alphabet $|P| \le 4$ and transition count $\lceil \sqrt{n} \rceil - 1 \le |\delta| \le 5\lfloor \sqrt{n} \rfloor + 5$), so the state complexity is $\Theta(\sqrt{n})$ for all $n \ge 1$.
