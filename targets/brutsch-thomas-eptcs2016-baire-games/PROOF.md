# Direct Algorithm and Elementary Complexity for Deterministic $\mathbb{N}$-Memory Parity Games in the Baire Space

- **Target:** Benedikt Brütsch and Wolfgang Thomas, *Playing Games in the Baire Space*, Cassting'16/SynCoP'16, *EPTCS* **220**, pp. 13–25, 2016 (`doi:10.4204/EPTCS.220.2`, `arXiv:1608.00653`), Section "Summary and Perspectives", Open Items 1 and 2.
- **Verification script:** [verify.py](verify.py) (pure-integer verifier, SHA-256 prefix `144f950b`, `774` lines, `29209` B, `5509` AST nodes, `1` exact `//` op at line `116`).
- **Result summary:** For a deterministic $\mathbb{N}$-memory parity automaton $\mathcal{A}$ with $n = |Q|$ control states and priorities in $\{0, \dots, d\}$ ($d < n$):
  1. **Direct MSO-free winner determination and elementary upper bound:** Winner determination reduces directly (with zero MSO logic) to a unary one-counter parity game $\mathcal{P}$ with $|Q_{\mathcal{P}}| = 2^{2^{O(n \log n)}}$ control states and $\max(d + 2, 3) = O(n)$ priorities, placing winner determination in **`2EXPSPACE`** ($\mathrm{SPACE}(2^{2^{O(n \log n)}})$) via Serre (2006). (This collapses the non-elementary tower obtained by reducing through MSO over $(\mathbb{N}, \mathrm{Succ})$.)
  2. **Direct MSO-free pushdown winning strategy:** Applying Walukiewicz (2001) to $\mathcal{P}$ yields an explicit MSO-free pushdown winning strategy (in elementary time, `3EXPTIME` in $n$, without invoking MSO or the reachability-to-parity step of *EPTCS* **220**). Note that pure $\mathbb{N}$-memory transducer extraction without an auxiliary pushdown stack is **not** claimed here (see *What Is Not Established*).
  3. **Lower bound:** Deciding the winner of $\Gamma(L(\mathcal{A}))$ is **`PSPACE`-hard** via a self-contained polynomial-time Chinese Remainder Theorem reduction from `TQBF`.

---

## 1. Disclosure of Prior Journal Version and Model Conventions

In the journal version *Solving Infinite Games in the Baire Space* (*Fundamenta Informaticae* **186**(1–4), pp. 63–88, 2022, `doi:10.46298/fi.8743`, `doi:10.3233/FI-222119`, `arXiv:2111.10881`), Brütsch and Thomas:
- note explicitly (Section 1) that *EPTCS* **220** proposed constructing MSO-definable winning strategies for parity games from reachability games, and that a gap in that justification motivated establishing strategies directly for parity games in the 2022 journal paper;
- distinguish *EPTCS* **220**'s deterministic $\mathbb{N}$-memory parity automata (whose intra-column transitions are 2-way deterministic finite-state moves) from *FI* **186**'s more general $\mathbb{N}$-MSO-automata (whose transitions are arbitrary MSO formulas); and
- explicitly state (Section 2 and Conclusion, Open Problem 1) that they provide no complexity analysis and leave a direct MSO-free construction and complexity bounds open.

The proof below applies to *EPTCS* **220**'s deterministic $\mathbb{N}$-memory parity automata, reduces directly to a one-counter **parity** game $\mathcal{P}$ (bypassing *EPTCS* **220**'s reachability-to-parity step entirely), and records maximum priorities $c_{\max}$ across every macro-transition (repairing the omission of priorities in *EPTCS* **220**'s informal reduction sketch).

### Formal Model (*EPTCS* **220**, Section 3.1 & Section 4.1)

A deterministic $\mathbb{N}$-memory parity automaton is $\mathcal{A} = (Q, q_0, \Delta, c)$ with finite state set $Q$ ($n := |Q| \ge 1$), initial state $q_0 \in Q$, priority function $c : Q \to \{0, \dots, d\}$ (by compressing unused priorities we may assume $d \le n - 1$), and total deterministic transition function
$$\delta : Q \times \{1, \bot, \#\} \times \{0, 1\}^2 \to Q \times D, \qquad D = \{\uparrow, \downarrow, \rightarrow, \diamond\},$$
with no $\downarrow$ transition on $\#$. A sequence $\alpha = a_0 a_1 a_2 \dots \in \mathbb{N}^\omega$ is encoded by the grid $g_\alpha(v, h) = \#$ if $v = 0$, $1$ if $1 \le v \le a_h$, and $\bot$ if $v > a_h$. In column $h$ with memory token at $i \in \mathbb{N}$ and memory update token at $j \in \mathbb{N}$ (initially $j = 0$), at vertical row $v$ the automaton senses $(g_\alpha(v, h), (b_1, b_2))$ with $b_1 = \mathbf{1}[v = i]$ and $b_2 = \mathbf{1}[v = j]$:
- $\uparrow$ increments $v$ by $1$;
- $\downarrow$ decrements $v$ by $1$;
- $\diamond$ sets $j := v$ (leaving $v$ and $i$ unchanged);
- $\rightarrow$ terminates the column, sets the next column's memory token to $i' := j$ and update token to $j' := 0$, and advances $h$ to $h + 1$.

A run $\pi$ is accepting iff $\max(\mathrm{Inf}(c(\pi)))$ is even. In the Gale–Stewart game $\Gamma(L(\mathcal{A}))$, Player 1 (Input) chooses $a_0, a_2, a_4, \dots \in \mathbb{N}$ and Player 0 (Output) chooses $a_1, a_3, a_5, \dots \in \mathbb{N}$ in alternation; Player 0 wins iff $a_0 a_1 a_2 \dots \in L(\mathcal{A})$. (As in *EPTCS* **220**, Section 4.1, we assume $Q = Q_0 \sqcup Q_1$ alternates along macro-transitions — achievable by doubling $Q$ to $2|Q|$ states — with $q_0 \in Q_1$.)

**Column-entry convention:** Section 4.1 of *EPTCS* **220** defines the game arena $G_{\mathcal{A}}$ on vertex set $Q \times \mathbb{N}$, where each column $h$ with input $m = a_h$ begins at $(p, v = 0, i, j = 0)$ and ends upon executing $\rightarrow$ in state $q$ with update token $j$, yielding macro-edge $(p, i) \xrightarrow{m} (q, j)$. (Section 3.1's formal step rule writes $v_{\ell+1} = v_\ell$ on $\rightarrow$; our upper bound follows Section 4.1's macro-transition convention where every column starts at row $0$, while our `PSPACE`-hardness reduction explicitly returns to row $0$ (`#`) before every $\rightarrow$, so the lower bound holds verbatim under both rules.) If a column computation never executes $\rightarrow$, we classify that column as diverging with outcome `diverge_win` (if $\max(\mathrm{Inf}(c))$ of the infinite intra-column run is even) or `diverge_lose` (if odd), removing any implicit termination assumption.

---

## 2. Uniform Crossing Summaries, Excursion Bound, and Periodicity

Let $a \in \{1, \bot\}$ and consider a uniform vertical block of $k \ge 1$ consecutive rows labeled $a$ with neither token inside the block ($b_1 = b_2 = 0$ on all $k$ rows).

### Definition 1 (Block Crossing Summary $S_a(k)$)

Define the deterministic crossing summary
$$S_a(k) : Q \times \{L, R\} \to \bigl(Q \times \{L, R\} \times \{0, \dots, d\}\bigr) \cup \{\mathrm{loop}_{\mathrm{even}}, \mathrm{loop}_{\mathrm{odd}}, \mathrm{stop}\}$$
by starting $\mathcal{A}$ inside the block $\{1, \dots, k\}$ at row $1$ (if side $= L$) or row $k$ (if side $= R$) in state $p \in Q$ reading $(a, (0, 0))$:
- If the run executes $\diamond$ or $\rightarrow$ before exiting $\{1, \dots, k\}$ or repeating a pair $(v, q)$, set $S_a(k)(p, \mathrm{side}) := \mathrm{stop}$.
- If the run repeats a pair $(v, q)$ inside $\{1, \dots, k\}$ (with simple cycle max priority $c_{\mathrm{cyc}}$), set $S_a(k)(p, \mathrm{side}) := \mathrm{loop}_{\mathrm{even}}$ if $c_{\mathrm{cyc}}$ is even, and $\mathrm{loop}_{\mathrm{odd}}$ if odd.
- Otherwise the run first leaves $\{1, \dots, k\}$ via $\downarrow$ from row $1$ (exit side $L$) or $\uparrow$ from row $k$ (exit side $R$), arriving at the adjacent row outside the block in state $q'$; set $S_a(k)(p, \mathrm{side}) := (q', \mathrm{side}', c_{\max})$, where $c_{\max}$ is the maximum of $c(s)$ over all states $s$ occupied **inside** $\{1, \dots, k\}$ (including the entry state $p$ and the state executing the exiting step, excluding the post-exit state $q'$).

### Lemma 1 (Ultimate Periodicity of $S_a(k)$)

There exist effectively computable integers $\ell_0, \ell \ge 1$ with
$$\ell_0, \ell \;\le\; \bigl(2n(d + 1) + 3\bigr)^{4n} \;=\; 2^{O(n \log n)}$$
such that $S_a(k + \ell) = S_a(k)$ for all $k > \ell_0$ and all $a \in \{1, \bot\}$.

*Proof.* Concatenate a left block of length $k_1$ (with summary $S_1$) and a right block of length $k_2$ (with summary $S_2$). Starting at $(p, \mathrm{side})$ (in block $1$ at side $L$ if $\mathrm{side} = L$; in block $2$ at side $R$ if $\mathrm{side} = R$), simulate alternating block crossings tracking $(\mathrm{block}, \mathrm{side}, q) \in \{1, 2\} \times \{L, R\} \times Q$ and the running maximum of the returned $c_{\max}$ values:
- Returning $\mathrm{stop}$ yields $\mathrm{stop}$; returning $\mathrm{loop}_{\mathrm{even}} / \mathrm{loop}_{\mathrm{odd}}$ yields the same.
- Exiting block $1$ at $L$ or block $2$ at $R$ terminates with that $(q', \mathrm{side}')$ and accumulated $c_{\max}$.
- Exiting block $1$ at $R$ re-enters block $2$ at $L$ in state $q'$ (and symmetrically block $2$ at $L$ re-enters block $1$ at $R$).
- Repeating a triple $(\mathrm{block}, \mathrm{side}, q)$ produces a deterministic cycle whose maximum priority is the maximum of the returned $c_{\max}$ values around the cycle, yielding $\mathrm{loop}_{\mathrm{even}}$ or $\mathrm{loop}_{\mathrm{odd}}$.

Since the post-exit state of one block equals the entry state of the next and is excluded from the first block's $c_{\max}$, no state is omitted and $c_{\max}$ is exact. Writing $S_a(k + 1) = S_a(k) \otimes S_a(1)$ shows $S_a(k)$ uniquely determines $S_a(k + 1)$. The number of possible summaries $S_a$ is at most $N_S := (2n(d+1) + 3)^{2n}$. By pigeonhole, for each $a \in \{1, \bot\}$ there exist $\ell_{0,a} \ge 0$ and $\ell_a \ge 1$ with $\ell_{0,a} + \ell_a \le N_S$ such that $S_a(k + \ell_a) = S_a(k)$ for all $k > \ell_{0,a}$. Setting $\ell_0 := \max(\ell_{0,1}, \ell_{0,\bot}, 1)$ and $\ell := \mathrm{lcm}(\ell_1, \ell_\bot) \le \ell_1 \ell_\bot \le N_S^2 = (2n(d+1) + 3)^{4n}$ proves the lemma. $\square$

### Lemma 2 (Single-Excursion Bound $B_{\mathrm{step}}$ and Infinite Block Summary $S_a^\infty$)

Set
$$B_{\mathrm{step}} \;:=\; n \cdot \bigl(n(d + 1) + 3\bigr)^n \;=\; 2^{O(n \log n)}.$$
Consider any uniform block $(x_0, b)$ labeled $a \in \{1, \bot\}$ (possibly $b = +\infty$) containing no tokens $i, j$. Suppose $\mathcal{A}$ leaves $x_0$ moving $\uparrow$ into $(x_0, b)$, and let $r \in (x_0, b)$ be the maximum row visited before the run next hits $x_0$, hits $b$, executes $\diamond$ or $\rightarrow$, or repeats a configuration $(v, q)$:
1. If the run executes $\diamond$ or $\rightarrow$ before hitting $x_0$ or $b$, then $r - x_0 \le B_{\mathrm{step}}$ (and the symmetric bound holds when entering $(a, x_0)$ moving $\downarrow$ from $x_0$).
2. On the half-infinite block $(x_0, +\infty)$, the exact outcome from entering $x_0 + 1$ in state $p$ — either returning to $x_0$ with $(q', c_{\max})$, executing $\diamond$ or $\rightarrow$ at offset $d' \in [1, B_{\mathrm{step}}]$ with $(q', c_{\max})$, or diverging as $\mathrm{loop}_{\mathrm{even}}$ / $\mathrm{loop}_{\mathrm{odd}}$ — is completely determined within rows $[x_0 + 1, x_0 + B_{\mathrm{step}} + 1]$.

*Proof.* For each row $x \in (x_0, r]$, let $q_x \in Q$ be the state upon the first visit to $x$ after leaving $x_0$, and define the left-reflection map
$$L_x : Q \to \bigl(Q \times \{0, \dots, d\}\bigr) \cup \{\mathrm{hit}_{x_0}, \mathrm{loop}, \mathrm{stop}\}$$
mapping a state $q$ entering $x - 1$ moving $\downarrow$ to the outcome of running $\mathcal{A}$ inside $[x_0 + 1, x - 1]$: either returning to $x$ moving $\uparrow$ in state $q'$ with maximum priority $c_{\max}$ visited inside $[x_0 + 1, x - 1]$ (including $q$, excluding $q'$), or first hitting $x_0$ ($\mathrm{hit}_{x_0}$), repeating a configuration ($\mathrm{loop}$), or executing $\diamond$/$\rightarrow$ ($\mathrm{stop}$). There are at most $B_{\mathrm{step}} = n(n(d+1)+3)^n$ distinct pairs $(q_x, L_x)$.

Suppose $r \ge x_0 + B_{\mathrm{step}} + 1$. By pigeonhole, there exist $x_0 < u < v \le x_0 + B_{\mathrm{step}} + 1$ with $(q_u, L_u) = (q_v, L_v)$. Let $\tau$ be the finite segment of the run from the first visit to $u$ (in state $q_u$) to the first visit to $v$ (in state $q_v$). By hypothesis, $\tau$ stays in $[x_0 + 1, v]$, never hits $x_0$, never executes $\diamond$ or $\rightarrow$, and interacts with $[x_0 + 1, u - 1]$ solely through $L_u$ (never invoking $\mathrm{hit}_{x_0}$, $\mathrm{loop}$, or $\mathrm{stop}$).

Let $\Delta := v - u \ge 1$. Because all rows in $(x_0, b)$ are uniform $(a, (0, 0))$ and $L_v = L_u$, induction on $t \ge 0$ shows that whenever $v + t\Delta < b$, the shifted trajectory $\tau + t\Delta$ executes faithfully from first entering $v + t\Delta$ in state $q_u$ to first entering $v + (t+1)\Delta$ in state $q_u$ (without hitting $x_0$, $\diamond$, or $\rightarrow$), with $L_{v + (t+1)\Delta} = L_v = L_u$ and identical maximum priority $c_\tau$ on every lap (since $L_u$ records exact $c_{\max}$ values).
- If $b < +\infty$, for the smallest $t \ge 0$ with $v + (t+1)\Delta \ge b$, the prefix of $\tau + t\Delta$ up to offset $b - (v + t\Delta) \le \Delta$ reaches row $b$ before hitting $x_0$, $\diamond$, or $\rightarrow$, contradicting $r < b$ (proving (1)).
- If $b = +\infty$, the run marches rightward through $v + t\Delta$ for all $t \ge 0$ forever, repeating $\tau$ modulo translation, so $\max(\mathrm{Inf}(c)) = c_\tau$ — determining $\mathrm{loop}_{\mathrm{even}}$ vs. $\mathrm{loop}_{\mathrm{odd}}$ (proving (2), noting that repeating $(v, q)$ inside $[x_0 + 1, x_0 + B_{\mathrm{step}}]$ likewise determines $\mathrm{loop}_{\mathrm{even}}$ vs. $\mathrm{loop}_{\mathrm{odd}}$). $\square$

### Lemma 3 (Pebble-Cycle Period $L$, Exit-Distance Bound $B$, and Finite Status Relation $R$)

Define
$$\hat\ell_0 := \max(\ell_0, B_{\mathrm{step}}) + 1, \qquad B := \hat\ell_0 + (n\ell + 1) B_{\mathrm{step}} = 2^{O(n \log n)},$$
$$L_0 := 2B + 1, \qquad M := n\ell B_{\mathrm{step}} = 2^{O(n \log n)}, \qquad L := \mathrm{lcm}(1, 2, \dots, M) \le 4^M = 2^{2^{O(n \log n)}}.$$
(The inequality $\mathrm{lcm}(1, \dots, M) \le 4^M$ is standard from Chebyshev's bound; note $\ell \le M$, so $\ell \mid L$.)

For any $x \in \mathbb{N}$, define its **$(L_0, L)$-status** $\mathrm{st}(x) \in \{0, 1, \dots, L_0 + L\}$ by
$$\mathrm{st}(x) := \begin{cases} x & \text{if } x \le L_0, \\ L_0 + 1 + \bigl((x - (L_0 + 1)) \bmod L\bigr) & \text{if } x > L_0. \end{cases}$$
Let $S := \{0, 1, \dots, L_0 + L\}$ and $\mathrm{cmp}(i, m) \in \{<, =, >\}$. Define the finite set of macro-outcomes
$$E' \;:=\; \bigl(Q \times \{\text{``0''}, \text{``I''}, \text{``M''}\} \times \{-B, \dots, B\} \times \{0, \dots, d\}\bigr) \cup \{\mathrm{diverge\_win}, \mathrm{diverge\_lose}\}.$$

**Claim (Necessity of $L$ beyond $\ell$):** Note why $\ell$ alone does not suffice even when $S_a(k)$ includes $\mathrm{stop}$: a 3-state automaton with states $q_0, q_1, q_2$ that steps $\uparrow$ from $q_0$ to $q_1$, steps $\uparrow$ from $q_1$ to $q_2$, and places $\diamond$ in $q_2$ (returning to $q_0$) has $S_1(k)$ constant for all $k \ge 3$ ($\ell_0 = 3, \ell = 1$), yet advances $j$ by $\Delta = 2$ on every $\diamond$-step, so the landing parity relative to $m$ depends on $m \bmod 2$. Defining $L = \mathrm{lcm}(1, \dots, M)$ captures all possible pebble-cycle step sizes $|\Delta_C| \le M$.

**Theorem 1 (Exactness of the $(L_0, L)$-Status Relation $R$).** For every $(p, i, m) \in Q \times \mathbb{N}^2$, the intra-column computation of $\mathcal{A}$ on column $\# 1^m \bot^\omega$ starting at $(p, v = 0, i, j = 0)$ either:
1. terminates with $\rightarrow$ at $(q, j_T)$ and maximum priority $c_{\max} \in \{0, \dots, d\}$ (over all states occupied during the column up to and including the state executing $\rightarrow$, excluding the next column's initial state $q$), with $|j_T - x| \le B$ for some $x \in \{0, i, m\}$; or
2. diverges with $\max(\mathrm{Inf}(c))$ even ($\mathrm{diverge\_win}$) or odd ($\mathrm{diverge\_lose}$).

Moreover, the resulting outcome $e \in E'$ is uniquely determined by $\bigl(p, \mathrm{st}(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp}(i, m)\bigr)$ and is effectively computable, yielding a finite computable relation $R \subseteq Q \times S^3 \times \{<, =, >\} \times E'$ restricted to realizable tuples $(\mathrm{st}(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp}(i, m))$ (those realized by at least one $(i, m) \in \mathbb{N}^2$).

*Proof.* The marked rows $0$, $i$, and $m$ partition $\mathbb{N}$ into at most three open uniform blocks of the form $(a, b)$ with $a \in \{0, i, m\}$, $b \in \{i, m, +\infty\}$, and $a < b$, labeled constantly by $1$ (if $b \le m$) or $\bot$ (if $a \ge m$). Call a block $(a, b)$ **short** if $b - a \le L_0 = 2B + 1$ and **long** otherwise (including $b = +\infty$). Note that $\mathrm{st}(i)$, $\mathrm{st}(m)$, $\mathrm{st}(|i - m|)$, and $\mathrm{cmp}(i, m)$ fix:
- which blocks exist, whether each block is short (and if so, its exact length!) or long (and if long, its length modulo $L$, hence modulo $\ell$);
- the complete crossing summary $S_1$ or $S_\bot$ of every block (by Lemma 1, since $L_0 > \ell_0$ and $\ell \mid L$) and $S_\bot^\infty$ of the top block (by Lemma 2(2));
- hence the exact boundary-reflection maps (with $c_{\max}$ and $\mathrm{loop}_{\mathrm{even}}/\mathrm{loop}_{\mathrm{odd}}$) at every marked row $x \in \{0, i, m\}$ looking outward into neighboring blocks when no pebble $j$ lies in that block.

Track the position of the memory update token $j_s$ at each $\diamond$-placement (starting with $j_0 = 0$ and state $q_0^{\mathrm{col}} = p$). Call rows within distance $\hat\ell_0$ of $\{0, i, m\}$ the **boundary zones**, and for each long block $(a, b)$ call $I_{a,b} := (a + \hat\ell_0, b - \hat\ell_0)$ its **interior strip**.

*Case A (Short block or boundary zone):* Inside every short block (length $\le 2B + 1$) and inside $[x - \hat\ell_0, x + \hat\ell_0]$ around each $x \in \{0, i, m\}$, there are at most $O(B)$ exact positions. Any move leaving $j_s$ inside a boundary zone or short block either stays there, executes $\rightarrow$, diverges, or enters an interior strip $I_{a,b}$ of a long block $(a, b)$. By Lemma 2(1), if it enters $I_{a,b}$ directly from $a$ (or from $j_s \in [a, a + \hat\ell_0]$ without hitting $a$ again), the first $\diamond$ placed in $I_{a,b}$ lands at $a + d_0$ with $d_0 \in [\hat\ell_0 + 1, \hat\ell_0 + B_{\mathrm{step}}]$ (and symmetrically from $b$, at $b - d_0$). Notice that since $b - a \ge 2B + 2$ on every long block, $\hat\ell_0 + B_{\mathrm{step}} < B < b - a - \hat\ell_0$, so the left and right $B$-neighborhoods of $a$ and $b$ are strictly disjoint.

*Case B (Evolution inside an interior strip $I_{a,b}$ of a long block):* Suppose $j_s \in I_{a,b}$ with state $q_s \in Q$. Because $j_s - a > \hat\ell_0 > \max(\ell_0, B_{\mathrm{step}})$ and $b - j_s > \hat\ell_0$:
- Whenever the run from $j_s$ moves into $(a, j_s)$ and reaches $a$, it reflects off $a$ using the fixed outward summary $L_a$ (determined by $\mathrm{st}(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp}$) and re-enters $(a, j_s)$ heading $\uparrow$; if it then hits $\mathrm{stop}$ inside $(a, j_s)$ before returning to $j_s$, by Lemma 2(1) this happens at $a + d'$ with $1 \le d' \le B_{\mathrm{step}} < \hat\ell_0$, i.e., exiting into the boundary zone $[a, a + \hat\ell_0]$ at an offset $d'$ independent of $j_s - a$. If instead it returns to $j_s$, the return state and $c_{\max}$ depend only on $S_a(j_s - a - 1)$ and $L_a$, hence only on $r := (j_s - a) \bmod \ell$ (since $j_s - a - 1 \ge \hat\ell_0 > \ell_0$).
- Symmetrically, any excursion into $(j_s, b)$ reaching $b$ either exits into $[b - \hat\ell_0, b]$ at a fixed offset $b - d'$ ($1 \le d' \le B_{\mathrm{step}}$) or returns to $j_s$ with state and $c_{\max}$ determined solely by $(b - j_s) \bmod \ell = ((b - a) - r) \bmod \ell$ (or fixed $S_\bot^\infty$ when $b = +\infty$).
- Any excursion executing $\diamond$ or $\rightarrow$ before hitting $a$ or $b$ lands at $j_{s+1} = j_s + \delta$ with $|\delta| \le B_{\mathrm{step}}$ (Lemma 2(1)), with step priority $c_{\mathrm{step}}$ and target state $q_{s+1}$ independent of $j_s - a$ (and depending on $j_s$ only through $r \in \{0, \dots, \ell - 1\}$ if it reflected off $a$ or $b$ first).

Thus, while $j_s \in I_{a,b}$, the macro-step $(q_s, r) \mapsto (q_{s+1}, r', \delta, c_{\mathrm{step}})$ defines a deterministic functional graph on the at most $n\ell$ vertices $Q \times \{0, \dots, \ell - 1\}$ that is completely fixed by $(\mathrm{st}(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp})$.

Starting an interior crossing at $j_0 = a + d_0$ ($d_0 \in [\hat\ell_0 + 1, \hat\ell_0 + B_{\mathrm{step}}]$; the case from $b$ is symmetric), follow the unique path in this functional graph. Within at most $n\ell$ steps, it either:
1. executes $\rightarrow$ (so $j_T - a \le \hat\ell_0 + (n\ell + 1) B_{\mathrm{step}} = B$, proving exit-distance bound $B$);
2. diverges via a local loop or $S_a$/$S_\bot^\infty$ (determining $\mathrm{diverge\_win}$ or $\mathrm{diverge\_lose}$);
3. exits to $[a, a + \hat\ell_0]$ or $[b - \hat\ell_0, b]$ (note that stepping from $j_{\mathrm{prev}} < b - \hat\ell_0$ by $\delta \le B_{\mathrm{step}} < \hat\ell_0$ lands strictly in $[b - \hat\ell_0, b - 1]$, and similarly on the left); or
4. closes a simple cycle $C$ at steps $s_1 < s_2 \le n\ell$ with net shift $\Delta_C := j_{s_2} - j_{s_1}$ satisfying $|\Delta_C| \le (s_2 - s_1) B_{\mathrm{step}} \le n\ell B_{\mathrm{step}} = M$, and cycle maximum priority $c_C := \max_{s_1 \le s < s_2} c_{\mathrm{step}}^{(s)}$.

During steps $0, \dots, s_2$, the offset from $a$ never exceeds $\hat\ell_0 + (n\ell + 1) B_{\mathrm{step}} = B$, and since $b - a \ge 2B + 2$ on every long block, $B < b - a - \hat\ell_0$. Thus the transient and at least one full iteration of $C$ complete strictly inside $I_{a,b}$ (never hitting the right strip $[b - \hat\ell_0, b]$):
- If $\Delta_C = 0$, the run repeats $C$ forever inside $I_{a,b}$ ($\mathrm{diverge\_win}$ iff $c_C$ even).
- If $\Delta_C < 0$, the run shifts leftward by $\Delta_C$ per lap until first hitting $[a, a + \hat\ell_0]$; the exact landing offset $j_{\mathrm{exit}} - a \in [1, \hat\ell_0]$, exit state, and accumulated $c_{\max}$ (including $c_C$) are fixed independently of $b - a$.
- If $\Delta_C > 0$ and $b = +\infty$, the run marches rightward forever ($\mathrm{diverge\_win}$ iff $c_C$ even).
- If $\Delta_C > 0$ and $b < +\infty$, the run shifts rightward by $\Delta_C$ per lap (never touching $[a, a + \hat\ell_0]$ on later laps since $\Delta_C > 0$ strictly raises the minimum offset relative to lap $0$) until the exact first lap $t \ge 1$ and step $u \in [s_1, s_2)$ where $d_1 + t\Delta_C + \delta^{(u)} \ge b - a - \hat\ell_0$ (or a bounce off $b$ exits to $[b - B_{\mathrm{step}}, b - 1]$). Both $t \Delta_C$ and the exit offset $b - j_{\mathrm{exit}} \in [1, \hat\ell_0]$, exit step $u$, exit state, and accumulated $c_{\max}$ (which includes $c_C$ since $t \ge 1$) depend on $b - a$ solely through $(b - a - d_1) \bmod \Delta_C$, which is completely fixed by $(b - a) \bmod L$ because $1 \le \Delta_C \le M$ implies $\Delta_C \mid L$.

Finally, compose the finite deterministic transitions across the boundary zones and any short blocks (at most $3(2\hat\ell_0 + 1) + 2L_0 = O(B)$ rows total) and interior crossings (summarized above) starting from $(p, j_0 = 0)$: either $\rightarrow$ is reached at some $j_T$ within distance $B$ of $\{0, i, m\}$ (giving $(q, t, k, c_{\max})$ with $t \in \{\text{``0''}, \text{``I''}, \text{``M''}\}$ and $k \in \{-B, \dots, B\}$), or a state in the finite boundary-zone graph repeats (yielding $\mathrm{diverge\_win}$ or $\mathrm{diverge\_lose}$ according to the maximum priority on the cycle). Every step depends solely on $(p, \mathrm{st}(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp}(i, m))$ and is effectively computable. $\square$

*(Remark on exact tie-breaking for $j_T$: if $|j_T - x| \le B$ holds for multiple $x \in \{0, i, m\}$, fix a canonical priority order, e.g., ``0'', then ``I'', then ``M''; since $R$ encodes the unique chosen $(q, t, k, c_{\max})$, any fixed choice works.)*

---

## 3. Direct Reduction to a Unary One-Counter Parity Game $\mathcal{P}$

To guarantee that every tuple selected in $\mathcal{P}$ admits an input witness $m \in \mathbb{N}$ at the **current** stack height $h = i$ (not merely at some other $i'$ with the same $(L_0, L)$-status), we track the memory token $i$ in $\mathcal{P}$ with the raised threshold
$$L_0^* \;:=\; 2L_0 + L, \qquad S^* \;:=\; \{0, 1, \dots, L_0^* + L\},$$
defining its **$(L_0^*, L)$-status** $\mathrm{st}^*(x) \in S^*$ by
$$\mathrm{st}^*(x) \;:=\; \begin{cases} x & \text{if } x \le L_0^*, \\ L_0^* + 1 + \bigl((x - (L_0^* + 1)) \bmod L\bigr) & \text{if } x > L_0^*, \end{cases}$$
while retaining threshold $L_0$ for $\mathrm{st}(m), \mathrm{st}(|i - m|) \in S$. Note that the projection $\pi : S^* \to S$ given by $\pi(r^*) := r^*$ if $r^* \le L_0$ and $\pi(r^*) := L_0 + 1 + ((r^* - (L_0 + 1)) \bmod L)$ if $r^* > L_0$ satisfies $\pi(\mathrm{st}^*(x)) = \mathrm{st}(x)$ identically for all $x \in \mathbb{N}$ (since $\mathrm{st}^*(x) \equiv x \pmod L$ and $\mathrm{st}^*(x) > L_0 \iff x > L_0$). Define the finite relation $R^* \subseteq Q \times S^* \times S^2 \times \{<, =, >\} \times E'$ of tuples $(p, r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp}, e)$ such that $(r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp})$ is realized by at least one $(i', m') \in \mathbb{N}^2$ (meaning $\mathrm{st}^*(i') = r_i^*$, $\mathrm{st}(m') = r_m$, $\mathrm{st}(|i' - m'|) = r_{\mathrm{diff}}$, $\mathrm{cmp}(i', m') = \mathrm{cmp}$) and $(p, \pi(r_i^*), r_m, r_{\mathrm{diff}}, \mathrm{cmp}, e) \in R$.

**Witness Realizability Lemma.** *If $(r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp})$ is realized by some $(i', m') \in \mathbb{N}^2$, then for **every** $i \in \mathbb{N}$ with $\mathrm{st}^*(i) = r_i^*$ there exists $m \in \mathbb{N}$ with $\mathrm{st}(m) = r_m$, $\mathrm{st}(|i - m|) = r_{\mathrm{diff}}$, and $\mathrm{cmp}(i, m) = \mathrm{cmp}$.*

*Proof.* If $r_i^* \le L_0^*$, then $i = r_i^* = i'$ is exact, so $m := m'$ works. Otherwise $r_i^* > L_0^*$, so $i, i' \ge 2L_0 + L + 1$ and $i \equiv i' \equiv r_i^* \pmod L$. (Note that $\mathrm{st}$ is idempotent and satisfies $\mathrm{st}(x) \equiv x \pmod L$ for all $x \in \mathbb{N}$.)
- If $\mathrm{cmp}$ is $=$, take $m := i$: then $|i - m| = 0 = r_{\mathrm{diff}}$ and $\mathrm{st}(m) = \pi(r_i^*) = \mathrm{st}(i') = \mathrm{st}(m') = r_m$.
- If $\mathrm{cmp}$ is $<$, then $r_{\mathrm{diff}} = \mathrm{st}(m' - i') \ge 1$; take $m := i + r_{\mathrm{diff}}$. Then $m > i > L_0$, $\mathrm{st}(m - i) = \mathrm{st}(r_{\mathrm{diff}}) = r_{\mathrm{diff}}$, and $m \equiv i' + (m' - i') = m' \pmod L$ (with $m' > i' > L_0$), so $\mathrm{st}(m) = \mathrm{st}(m') = r_m$.
- If $\mathrm{cmp}$ is $>$, note that $r_m \le L_0 \land r_{\mathrm{diff}} \le L_0$ is impossible since it would give $i' = m' + (i' - m') = r_m + r_{\mathrm{diff}} \le 2L_0 < 2L_0 + L + 1 \le i'$. For the remaining three cases:
  - if $r_m \le L_0 < r_{\mathrm{diff}}$, set $m := r_m = m'$, giving $i - m \ge (2L_0 + L + 1) - L_0 = L_0 + L + 1 > L_0$ and $i - m \equiv i' - m' \pmod L$, hence $\mathrm{st}(i - m) = r_{\mathrm{diff}}$;
  - if $r_{\mathrm{diff}} \le L_0 < r_m$, set $m := i - r_{\mathrm{diff}}$, giving $m < i$ (as $r_{\mathrm{diff}} \ge 1$), $\mathrm{st}(i - m) = r_{\mathrm{diff}}$, $m \ge L_0 + L + 1 > L_0$, and $m \equiv i' - (i' - m') = m' \pmod L$, hence $\mathrm{st}(m) = r_m$;
  - if $r_m > L_0$ and $r_{\mathrm{diff}} > L_0$, set $m := r_m \in [L_0 + 1, L_0 + L]$, giving $\mathrm{st}(m) = r_m$, $i - m \ge (2L_0 + L + 1) - (L_0 + L) = L_0 + 1 > L_0$, and $i - m \equiv i' - m' \pmod L$, hence $\mathrm{st}(i - m) = r_{\mathrm{diff}}$. $\square$

We now construct the finite-control unary one-counter parity game $\mathcal{P}$ (stack alphabet $\{1\}$ with bottom marker $\#$, so stack height $h \in \mathbb{N}$ stores the memory token $i$, supporting push $+1$, pop $-1$, and zero-test $h = 0$). Control states track $(p, r_i^*) \in Q \times S^*$ where $p \in Q$ (owned by Player $0$ if $p \in Q_0$, Player $1$ if $p \in Q_1$) and $r_i^* = \mathrm{st}^*(i)$. The initial configuration is $((q_0, 0), h = 0)$.

### Exact `Refresh*(h_mod)` Zero-Test Bounce Gadget

When a macro-step finishes at a new stack height $h' \ge 0$ whose exact residue $h_{\mathrm{mod}} := h' \bmod L$ is known (without knowing whether $h' \le L_0^*$), $\mathcal{P}$ deterministically computes $\mathrm{st}^*(h')$ without altering $h'$ using $O(L_0^*)$ intermediate states (carrying $h_{\mathrm{mod}} \in \{0, \dots, L - 1\}$, so $O(L_0^* L)$ states total):
1. Pop up to $L_0^* + 1$ times, counting $u = 0, 1, \dots, L_0^* + 1$.
2. If zero ($h = 0$) is encountered after exactly $u \le L_0^*$ pops (so $h' = u$), push $u$ copies of $1$ back and set $\mathrm{st}^*(h') := u$.
3. Otherwise (all $L_0^* + 1$ pops succeeded, so $h' \ge L_0^* + 1$), push $L_0^* + 1$ copies of $1$ back and set
$$\mathrm{st}^*(h') \;:=\; L_0^* + 1 + \bigl((h_{\mathrm{mod}} - (L_0^* + 1)) \bmod L\bigr).$$
(Checking $h' = L_0^* + 1$: all $L_0^* + 1$ pops succeed, $h_{\mathrm{mod}} \equiv L_0^* + 1 \pmod L$, and the formula returns $L_0^* + 1 = \mathrm{st}^*(L_0^* + 1)$.)

### Simulating One Macro-Transition from $(p, r_i^*)$ at Stack Height $h = i$

The owning player $\sigma \in \{0, 1\}$ (with $p \in Q_\sigma$) selects a tuple $\rho = (p, r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp}, e) \in R^*$ matching the current $(p, r_i^*)$:
- **Case $e = \mathrm{diverge\_win}$:** Move to a dedicated sink state `WIN_SINK` with a self-loop of priority $2$ (even, Player 0 wins).
- **Case $e = \mathrm{diverge\_lose}$:** Move to a dedicated sink state `LOSE_SINK` with a self-loop of priority $3$ (odd, Player 1 wins).
- **Case $e = (q, \text{``0''}, k, c_{\max})$** ($k \in \{0, \dots, B\}$; note $k \ge 0$ by realizability of $\rho$): Pop until zero-test succeeds ($h = 0$), push $k$ copies of $1$, set $r_{\mathrm{new}}^* := k$ (exact since $k \le B < L_0 < L_0^*$), and proceed to the priority-emitting exit vertex $(q, r_{\mathrm{new}}^*, c_{\max} + 2)$.
- **Case $e = (q, \text{``I''}, k, c_{\max})$** ($k \in \{-B, \dots, B\}$): If $k \ge 0$, push $k$; if $k < 0$, pop $|k|$ times (routing to opponent's winning sink on premature zero, which cannot occur for realizable $\rho$ because $r_i^*$ is exact when $i \le L_0^*$ and $i \ge L_0^* + 1 > B$ otherwise). Run `Refresh*` with $h_{\mathrm{mod}} := (r_i^* + k) \bmod L$ to obtain $r_{\mathrm{new}}^*$ (noting that $\mathrm{st}^*(x) \equiv x \pmod L$ holds for all $x \in \mathbb{N}$!).
- **Case $e = (q, \text{``M''}, k, c_{\max})$** ($k \in \{-B, \dots, B\}$):
  - *Subcase $\mathrm{cmp}$ is $=$:* Leave $h = i$, apply $+k$ (or pop $|k|$), and run `Refresh*` with $(r_i^* + k) \bmod L$.
  - *Subcase $\mathrm{cmp}$ is $<$:* Initialize $s_h := \pi(r_i^*)$ and $s_d := 0$. Repeatedly push $+1$ (incrementing $s_h$ and $s_d$ via the $(L_0, L)$-status successor function: $s \mapsto s + 1$ if $s < L_0 + L$, and $L_0 + L \mapsto L_0 + 1$). At any step with $s_d \ge 1$ and $(s_h, s_d) = (r_m, r_{\mathrm{diff}})$, the player may stop (now $h$ is a genuine witness $m > i$ with $\mathrm{st}(m) = r_m$ and $\mathrm{st}(m - i) = r_{\mathrm{diff}}$!), apply $+k$ (or pop $|k|$), and run `Refresh*` with $(r_m + k) \bmod L$.
  - *Subcase $\mathrm{cmp}$ is $>$:* Initialize $s_d := 0$ and $h_{\mathrm{mod}} := r_i^* \bmod L$. Repeatedly pop $-1$ (failing to opponent's winning sink if zero is hit before stopping, except stopping at $h = 0$ is allowed when $r_m = 0$), updating $s_d$ via the $(L_0, L)$-status successor and $h_{\mathrm{mod}} \mapsto (h_{\mathrm{mod}} - 1) \bmod L$. At any step with $s_d \ge 1$, $s_d = r_{\mathrm{diff}}$, and $h_{\mathrm{mod}} = r_m \bmod L$, the player stops and **verifies** $\mathrm{st}(h) = r_m$:
    - If $r_m \le L_0$: pop $r_m$ times and verify $h = 0$ (failing to opponent's winning sink if premature zero or if $h > 0$ after $r_m$ pops). Push $r_m + k$ (guaranteed $\ge 0$ by realizability of $\rho$) and set $r_{\mathrm{new}}^* := r_m + k$ (exact since $r_m + k \le L_0 + B < 2L_0 < L_0^*$).
    - If $r_m > L_0$: pop $L_0 + 1$ times without hitting zero (failing to opponent's winning sink if zero is hit; success proves $h \ge L_0 + 1$, which together with $h \bmod L = r_m \bmod L$ forces $\mathrm{st}(h) = r_m$ exactly!). Push $(L_0 + 1) + k$ (always positive since $L_0 + 1 + k = 2B + 2 + k \ge B + 2 > 0$ for all $k \in \{-B, \dots, B\}$) and run `Refresh*` with $(r_m + k) \bmod L$.

*(Exactness of $\mathrm{st}(x) \equiv x \pmod L$ and $\mathrm{st}^*(x) \equiv x \pmod L$: for $x \le L_0$ resp. $x \le L_0^*$, the status equals $x$; above the threshold, adding and subtracting the threshold plus $1$ preserves the residue modulo $L$.)*

### Priority Assignment (Preventing Stalling Cheats)

- All intermediate stack-adjustment and `Refresh*` states owned by **Player 0** carry priority **$1$** (odd).
- All intermediate stack-adjustment and `Refresh*` states owned by **Player 1** carry priority **$0$** (even).
- The exit vertex $(q, r_{\mathrm{new}}^*, c_{\max} + 2)$ carries priority **$c_{\max} + 2 \ge 2$** (preserving parity and strictly dominating $0$ and $1$), and transitions silently in one step to $(q, r_{\mathrm{new}}^*)$ (with priority $0$ for Player 1 / $1$ for Player 0).
- `WIN_SINK` carries priority **$2$** (even) and `LOSE_SINK` carries priority **$3$** (odd).

*(Correctness against stalling: the only potentially unbounded loop inside a macro-transition is pushing $+1$ forever in Subcase $\mathrm{cmp}$ $<$. If Player 0 stalls there forever, $\max(\mathrm{Inf}(c)) = 1$, losing for Player 0; if Player 1 stalls there forever, $\max(\mathrm{Inf}(c)) = 0$, losing for Player 1. Every other loop exits in finitely many steps.)*

### Exact Equivalence and Complexity Bounds

**Theorem 2 (Equivalence).** Player 0 wins $\Gamma(L(\mathcal{A}))$ from $(q_0, 0)$ if and only if Player 0 wins $\mathcal{P}$ from $((q_0, 0), h = 0)$.

*Proof.* Any legal move $(p, i) \xrightarrow{m} (q, j)$ in $G_{\mathcal{A}}$ with outcome $e$ determines a unique realizable tuple $\rho = (p, \mathrm{st}^*(i), \mathrm{st}(m), \mathrm{st}(|i - m|), \mathrm{cmp}(i, m), e) \in R^*$; the owning player selects $\rho$ in $\mathcal{P}$, stops at $h = m$ (if $t = \text{``M''}$), passes the zero-test deterministically, reaches stack height $h' = j$ with stored status $\mathrm{st}^*(j)$, and emits priority $c_{\max} + 2$ (or enters `WIN_SINK`/`LOSE_SINK` on divergence). Conversely, any non-stalling, non-failing macro-round in $\mathcal{P}$ starting at $((p, \mathrm{st}^*(i)), h = i)$ selecting $\rho = (p, \mathrm{st}^*(i), r_m, r_{\mathrm{diff}}, \mathrm{cmp}, e) \in R^*$ yields a genuine witness $m \in \mathbb{N}$ at the **current** height $i$ satisfying $\mathrm{st}(m) = r_m$, $\mathrm{st}(|i - m|) = r_{\mathrm{diff}}$, and $\mathrm{cmp}(i, m) = \mathrm{cmp}$: directly from the stopping height $h = m$ when $t = \text{``M''}$, and directly from the **Witness Realizability Lemma** when $t \in \{\text{``0''}, \text{``I''}\}$ or $e \in \{\mathrm{diverge\_win}, \mathrm{diverge\_lose}\}$. By Theorem 1 (since $\pi(\mathrm{st}^*(i)) = \mathrm{st}(i)$), the intra-column computation on $(p, i, m)$ produces the exact outcome $e$, arriving at $((q, \mathrm{st}^*(j)), h = j)$ and emitting $c_{\max} + 2$ (or entering the matching divergence sink). Since every completed macro-round emits $c_{\max} + 2 \ge 2$ dominating intermediate priorities $0$ and $1$, and stalling loses immediately for the stalling player, $\max(\mathrm{Inf}(c_{\mathcal{P}}))$ is even iff $\max(\mathrm{Inf}(c_{\mathcal{A}}))$ is even. $\square$

**Control-state count and upper bound:** In $\mathcal{P}$, the control states store $(p, \rho, s_h, s_d, h_{\mathrm{mod}}, u, \mathrm{phase})$, where $|Q| = n$, $|S^*| = L_0^* + L + 1 = 2L_0 + 2L + 1 = O(L_0 + L)$, $|R^*| = O(n (L_0 + L)^3)$ (since $e$ is uniquely determined by $(p, r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp})$), $s_h, s_d \in S$ ($|S| = L_0 + L + 1$), $h_{\mathrm{mod}} \in \{0, \dots, L - 1\}$, $u \in \{0, \dots, L_0^* + 1\}$, and $O(1)$ phase bits (plus $O(n(L_0 + L)(d + 1))$ exit states and $O(L_0^* L)$ `Refresh*` states parameterized by $(q, k, \mathrm{owner})$). Thus
$$|Q_{\mathcal{P}}| \;=\; O\bigl(n \cdot (L_0 + L)^7 \cdot L_0^*\bigr) \;=\; 2^{2^{O(n \log n)}},$$
with $d_{\mathcal{P}} := \max(d + 2, 3) = O(n)$ priorities.

- **Winner determination (`2EXPSPACE`):** By Serre (2006), *Parity Games Played on Transition Graphs of One-Counter Processes* (*FoSSaCS 2006*, *LNCS* **3921**, pp. 337–351), deciding the winner of a unary one-counter parity game is in `PSPACE` in the size of the game description ($|Q_{\mathcal{P}}|$ and $d_{\mathcal{P}}$). Hence deciding the winner of $\Gamma(L(\mathcal{A}))$ lies in
$$\mathrm{SPACE}\bigl(\mathrm{poly}(|Q_{\mathcal{P}}|)\bigr) \;=\; \mathrm{SPACE}\bigl(2^{2^{O(n \log n)}}\bigr) \;=\; \mathrm{2EXPSPACE}.$$
- **Direct MSO-free pushdown winning strategy:** By Walukiewicz (2001), *Pushdown Processes: Games and Model-Checking* (*Information and Computation* **164**(2), pp. 234–263), solving a pushdown parity game $\mathcal{P}$ takes time exponential in $|Q_{\mathcal{P}}|$ (hence elementary, `3EXPTIME` in $n$) and constructs a winning strategy realized by a deterministic **pushdown transducer** (with no MSO logic invoked at any step). Note that because Serre (2006) shows one-counter parity games in general require exponential memory (not positional strategies) and Walukiewicz's pushdown strategy stores stack annotations along the stack $1^i$, converting that pushdown strategy directly into a pure $\mathbb{N}$-memory transducer (without an auxiliary stack) is **not** established here.

---

## 4. `PSPACE`-Hardness via Self-Contained CRT `TQBF` Reduction

**Theorem 3.** Deciding the winner of $\Gamma(L(\mathcal{A}))$ for a deterministic $\mathbb{N}$-memory parity automaton $\mathcal{A}$ is `PSPACE`-hard.

*(Remark: Serre 2006 establishes `DP`-hardness, not `PSPACE`-completeness, for unary one-counter parity games; accordingly we reduce directly from `TQBF` without assuming `PSPACE`-completeness of one-counter parity games.)*

*Proof.* Let $\Psi = \exists x_1 \forall x_2 \dots Q_k x_k\, \varphi(x_1, \dots, x_k)$ be a quantified 3-CNF formula with $k \ge 1$ variables and $m \ge 1$ clauses $C_1, \dots, C_m$. Compute the first $k$ primes $p_1 < p_2 < \dots < p_k$ in deterministic $\mathrm{poly}(k)$ time (by Chebyshev's bound / prime number theorem, $p_k = O(k \log k)$).

Encode Boolean assignments $(x_1, \dots, x_k) \in \{0, 1\}^k$ via the Chinese Remainder Theorem as residues $x_t := i \bmod p_t \in \{0, 1\}$ of the memory token $i \in \mathbb{N}$. We construct a deterministic $\mathbb{N}$-memory parity automaton $\mathcal{A}$ (with priorities in $\{0, 1, 2\}$, where Player 0 wins iff $\max(\mathrm{Inf}(c))$ is even) simulating $\Psi$ in $k + 1$ columns:

1. **Column $0$ (Player 1 dummy move):** Starting at $(v = 0, i = 0, j = 0)$, $\mathcal{A}$ ignores Player 1's input $a_0$, executes $\diamond$ at row $0$ ($j := 0$), and executes $\rightarrow$ at row $0$ (`#`) into state $\mathrm{round}_1$ (Player 0's turn).
2. **Column $j$ for $1 \le j \le k$** (played by Player 0 if $j$ is odd, corresponding to $\exists x_j$, and by Player 1 if $j$ is even, corresponding to $\forall x_j$): Let $i \in \mathbb{N}$ be the previous column's memory token and $m_j := a_j \in \mathbb{N}$ be the current player's chosen number. Starting at row $0$ (`#`):
   - **Consistency check ($m_j \equiv i \pmod{p_t}$ for each $t = 1, \dots, j - 1$ sequentially):**
     1. Compute $r := i \bmod p_t$: check if $b_1 = 1$ at row $0$ (if so, $i = 0$ and $r := 0$); otherwise walk $\uparrow$ tracking $v \bmod p_t$ until hitting $b_1 = 1$ at row $i$ and record $r := i \bmod p_t$.
     2. Walk $\downarrow$ back to `#` carrying $r \in \{0, \dots, p_t - 1\}$.
     3. Compute $s := m_j \bmod p_t$: walk $\uparrow$ tracking $v \bmod p_t$ until first reading $\bot$ (at row $m_j + 1$), and record $s := (v - 1) \bmod p_t$ (if row $1$ is $\bot$, then $m_j = 0$ and $s := 0$).
     4. Walk $\downarrow$ back to `#`. If $r \neq s$, immediately enter `LOSE_SINK` (if $j$ is odd, Player 0 cheated) or `WIN_SINK` (if $j$ is even, Player 1 cheated).
   - **Validity check ($m_j \bmod p_j \in \{0, 1\}$):** Walk $\uparrow$ from `#` tracking $v \bmod p_j$ until first reading $\bot$ (row $m_j + 1$), obtaining $x_j := (v - 1) \bmod p_j$. If $x_j \notin \{0, 1\}$, walk $\downarrow$ back to `#` and enter the opponent's winning sink (`LOSE_SINK` if $j$ odd, `WIN_SINK` if $j$ even).
   - **Update memory token:** Step $\downarrow$ once from row $m_j + 1$ to row $m_j$ (landing at `#` if $m_j = 0$, since row $1$ is the first $\bot$), execute $\diamond$ (setting $j_{\mathrm{tok}} := m_j$), and walk $\downarrow$ back to `#`.
   - If $j < k$, execute $\rightarrow$ at `#` into state $\mathrm{round}_{j+1}$.
   - **Clause evaluation ($j = k$):** For each clause $C_u = (\ell_{u,1} \vee \ell_{u,2} \vee \ell_{u,3})$ ($u = 1, \dots, m$) in sequence, check its three literals one by one: for a literal over variable $x_t$, walk $\uparrow$ from `#` tracking $v \bmod p_t$ until first $\bot$, record $x_t := (v - 1) \bmod p_t$, and walk $\downarrow$ back to `#`. If the literal holds, jump immediately to clause $u + 1$; if all three literals of $C_u$ fail, enter `LOSE_SINK`. If all $m$ clauses pass, enter `WIN_SINK`.
3. **Sinks:** In `WIN_SINK` (priority $2$), on `#` execute $\rightarrow$ staying in `WIN_SINK` forever (even $\max(\mathrm{Inf}(c)) = 2$, Player 0 wins). In `LOSE_SINK` (priority $1$), on `#` execute $\rightarrow$ staying in `LOSE_SINK` forever (odd $\max(\mathrm{Inf}(c)) = 1$, Player 1 wins). All other states carry priority $0$. (Unreachable transitions default to staying in `LOSE_SINK` with $\rightarrow$ at `#`, making $\mathcal{A}$ total and terminating on every reachable column.)

**Size and polynomial time:** Round $j$'s consistency checks use $\sum_{t=1}^{j-1} O(p_t^2)$ states, so across $j = 1, \dots, k$ this totals $O(k^2 p_k^2) = O(k^4 \log^2 k)$ states. Validity checks and $\diamond$-updates use $O(k p_k)$ states. Evaluating $m$ 3-CNF clauses sequentially uses $O(m p_k) = O(m k \log k)$ states. Hence $|Q| = O(k^4 \log^2 k + m k \log k)$, constructible in deterministic $\mathrm{poly}(k, m)$ time. (Every $\rightarrow$ is executed at row $0$ (`#`), so the reduction is valid under both Section 3.1's $v_{\ell+1} = v_\ell$ rule and Section 4.1's column-reset convention. Moreover, $Q$ trivially alternates if needed by adding dummy Player 0/1 pass transitions, or keeping `WIN_SINK`/`LOSE_SINK` alternating.)

**Correctness:** Since $p_1, \dots, p_k$ are pairwise coprime, by the Chinese Remainder Theorem for every partial assignment $(x_1, \dots, x_{j-1}) \in \{0, 1\}^{j-1}$ realized by $i$ (meaning $i \bmod p_t = x_t$ for all $t < j$) and every choice $x_j \in \{0, 1\}$, there exists $m_j \in \{0, 1, \dots, \prod_{t=1}^j p_t - 1\} \subset \mathbb{N}$ satisfying $m_j \equiv i \pmod{p_t}$ ($1 \le t < j$) and $m_j \bmod p_j = x_j$. Conversely, any player choosing $m_j$ that violates consistency or $m_j \bmod p_j \in \{0, 1\}$ loses immediately at the opponent's sink. After round $k$, every variable satisfies $x_t = m_k \bmod p_t \in \{0, 1\}$, and Player 0 wins iff $\varphi(x_1, \dots, x_k)$ evaluates to true. By induction from $j = k$ down to $j = 1$, Player 0 has a winning strategy in $\Gamma(L(\mathcal{A}))$ iff $\Psi$ is true. $\square$

---

## What Is Not Established

1. **Tight complexity between `PSPACE`-hard and `2EXPSPACE`:** There remains a large gap between the `PSPACE`-hardness lower bound (Theorem 3) and the `2EXPSPACE` ($\mathrm{SPACE}(2^{2^{O(n \log n)}})$) upper bound (Theorem 2 via Serre 2006). In particular, whether the movable-$\diamond$ cycle period $L = \mathrm{lcm}(1, \dots, M)$ can be improved from $2^{2^{O(n \log n)}}$ to $2^{O(n \log n)}$ (which would yield `EXPSPACE`) or bypassed without enumerating cycle moduli remains open.
2. **Pure MSO-free $\mathbb{N}$-memory transducer extraction (remainder of Open Item 1):** Section 3 constructs an explicit MSO-free **pushdown** winning strategy (via Walukiewicz 2001). Extracting a pure **$\mathbb{N}$-memory transducer** (with no auxiliary stack $A^i$) directly and MSO-freely — without relying on Carayol–Hague (2014), which covers reachability rather than parity, and accounting for Serre's (2006) exponential memory lower bound for one-counter parity games — is not proved here.
3. **Section 3.1 vs. Section 4.1 row-reset mismatch:** The upper bound follows Section 4.1's macro-transition arena $G_{\mathcal{A}}$ on $Q \times \mathbb{N}$ (each column starting at row $0$); Section 3.1's step rule writes $v_{\ell+1} = v_\ell$ on $\rightarrow$, which would track an extra vertical counter $v \in \mathbb{N}$ unless automata reset to row $0$ before $\rightarrow$. (Theorem 3's `PSPACE`-hardness reduction explicitly returns to row $0$ before every $\rightarrow$ and holds under both rules.)
4. **Other open items and *FI* **186** model:** Open Items 3–6 of *EPTCS* **220** (logical frameworks, stronger decidable models, plays over $\Sigma^*$, binary-tree MSO), as well as elementary complexity for *FI* **186**'s more general $\mathbb{N}$-MSO-automata, are outside the scope of this proof.
5. **Formalization and external review:** This proof has not been formalized in Lean 4 or another proof assistant, and has not undergone external peer review.
6. **Literature access residuals:** Full texts of Benedikt Brütsch's 2018 RWTH Aachen PhD thesis (*Strategies in Infinite Games: Structured Reactive Programs and Transducers over Infinite Alphabets*), Brütsch–Landwehr–Thomas (2017, *LNCS*, `doi:10.1007/978-3-319-53733-7_6`), Bollig–Lehaut–Sznajder (2018 *ATVA*, `doi:10.1007/978-3-030-01090-4_22`; 2023 *FMSD*, `doi:10.1007/s10703-023-00431-0`), and Mathieu Lehaut's 2020 PhD thesis (`tel-03987575v1`) were not inspected in full.
