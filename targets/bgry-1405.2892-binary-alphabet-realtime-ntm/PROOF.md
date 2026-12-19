# Proof: Binary Working Alphabet Suffices for Weak $O(\log\log n)$-Space Realtime NTMs on Unary Nonregular Languages

**Target:** `targets/bgry-1405.2892-binary-alphabet-realtime-ntm`  
**Primary source:** Z. Bednárová, V. Geffert, K. Reinhardt, and A. Yakaryilmaz, *"New Results on the Minimum Amount of Useful Space"*, `arXiv:1405.2892v2` (August 4, 2015), Section 2.1, Theorem 1 (`t:realtime-TM`, lines 265–273) [also *IJFCS* 27(2):259–281, 2016].

**Status:** Unconditional, complete, constructive affirmative resolution. Uses only Theorem 1 (`t:realtime-TM`) of `arXiv:1405.2892v2` as input (and works for *every* unary nonregular language accepted by a realtime single-worktape NTM in weak $O(\log\log n)$ space — yielding `{1^{22m} : 1^m ∈ AM}` directly from their 64-symbol construction).

---

## 1. Main Theorem

### Theorem 1 (Constant-Factor Unary Padding Eliminates Arbitrary Worktape Alphabets)

Let $M$ be any realtime nondeterministic Turing machine with a single worktape (semi-infinite growing to the left with right endmarker $\dashv$, blank symbol $\#$, and finite non-blank writable alphabet $\Gamma_0$ of size $k = |\Gamma_0| \ge 1$), no input endmarker, and unary input alphabet $\{1\}$, recognizing a unary language $L \subseteq \{1\}^*$ in weak space $S(m)$ (where $S(m)$ denotes the minimum number of worktape cells used on an accepting run on $1^m$).

Let
$$c := 2 \left\lceil \frac{\lceil \log_2(2(k + 1)) \rceil}{2} \right\rceil \ge 2$$
(the smallest even integer with $2^c \ge 2(k + 1)$), and set $B := 3c - 2$.

Then there exists a realtime nondeterministic Turing machine $M'$ with a single worktape using **only the binary working alphabet $\{0, 1\}$** (plus blank symbol $\#$; it never reads, writes, or touches $\dashv$, so it works identically on a doubly-infinite tape with total alphabet $\{0, 1, \#\}$ and on a semi-infinite tape growing to the left with $\dashv$) such that:
1. **(Exact Language)** $L(M') = L' := \{1^{Bm} : 1^m \in L\}$.
2. **(Nonregularity Preserved)** If $L$ is nonregular, then $L'$ is nonregular.
3. **(Realtime & Strict Head Movement)** On every step, $M'$ advances its input head strictly right by one symbol (zero input stay moves) and moves its worktape head strictly left or right by one cell (zero worktape stay moves).
4. **(Space Preserved up to Constant Factor)** For every $1^{Bm} \in L'$ with $m \ge 1$, $M'$ has an accepting run using at most $c(S_{\mathrm{nb}}(m) + 1)$ non-blank worktape cells (where $S_{\mathrm{nb}}(m)$ is the number of non-blank cells used by $M$'s accepting run) and at most $c(V(m) + 1)$ visited worktape cells (where $V(m)$ is the number of cells $h \ge 0$ visited by $M$'s accepting run); for $m = 0$, it uses $0$ cells.

### Corollary (Resolution of `arXiv:1405.2892v2`, §2.1 lines 270–273)

Applying Theorem 1 to the realtime single-worktape NTM of `arXiv:1405.2892v2` Theorem 1 (`t:realtime-TM`), which recognizes the unary nonregular language $\mathrm{AM} = \{1^n \mid f(n) \text{ is not a power of } 2\}$ in weak $O(\log\log n)$ space using $\Gamma_0 = \{[b_1,\dots,b_6] : b_i \in \{0,1\}\}$ ($k = 64$, hence $c = 8$ and $B = 22$), yields a realtime single-worktape NTM over the **binary working alphabet $\{0, 1\}$** (plus blank $\#$, never touching $\dashv$) recognizing the unary nonregular language
$$L' = \{1^{22m} : 1^m \in \mathrm{AM}\}$$
in weak $O(\log\log n)$ space. (Note: the same construction also preserves *middle* and — for monotone non-decreasing space bounds — *strong* space bounds up to the same constant factor $c$.)

*(Remark: The same holds with a doubly-infinite starting tape or if $M$ starts on cell $0$ rather than on $\dashv$, as handled explicitly in Section 2. The proof also applies directly to any nonregular unary language accepted by a realtime single-worktape NTM in weak $O(\log\log n)$ space, answering the stated open question for Theorem 1; keeping the exact unpadded language $\mathrm{AM}$ is outside our proved statement.)*

---

## 2. Explicit Construction of $M'$

Index the cells of $M$'s semi-infinite worktape to the left of $\dashv$ by $h = 0, 1, 2, \dots$ (with cell $0$ immediately to the left of $\dashv$, and $\dashv$ at position $-1$). Suppose $M$ has finite state set $Q$, initial state $q_0 \in Q$, accepting states $F \subseteq Q$, and transition relation
$$\delta \subseteq Q \times (\Gamma_0 \cup \{\#, \dashv\}) \times Q \times (\Gamma_0 \cup \{\#, \dashv\}) \times \{\leftarrow, \downarrow, \rightarrow\},$$
where any transition reading $\dashv$ writes $\dashv$ and moves in $\{\leftarrow, \downarrow\}$, and any transition reading a symbol in $\Gamma_0 \cup \{\#\}$ writes a symbol in $\Gamma_0 \cup \{\#\}$ and moves in $\{\leftarrow, \downarrow, \rightarrow\}$ (moving $\rightarrow$ from cell $0$ lands on $\dashv$).

### 2.1 Binary Block Encoding

Since $2^c \ge 2(k + 1) = |(\Gamma_0 \cup \{\#\}) \times \{0, 1\}|$, fix any injective encoding
$$\mathrm{enc} : (\Gamma_0 \cup \{\#\}) \times \{0, 1\} \hookrightarrow \{0, 1\}^c,$$
writing $\mathrm{enc}(a, r) = (e_0, e_1, \dots, e_{c-1}) \in \{0, 1\}^c$. Note that $\mathrm{enc}(a, r)$ never contains the blank symbol $\#$.

Index the cells of $M'$'s worktape to the left of its starting position by $0, 1, 2, \dots$, grouping them into contiguous blocks of length $c$:
$$\text{block } h := \text{cells } \{hc, hc + 1, \dots, hc + c - 1\} \qquad (h \ge 0).$$
Here bit $0$ is at position $hc$ (rightmost) and bit $c - 1$ is at position $hc + c - 1$ (leftmost).

### 2.2 State Space and Invariant

Each state of $M'$ stores:
- the simulated state $q \in Q$ of $M$;
- `phase` $\in \{0, 1, \dots, B - 1\}$ (where $B = 3c - 2$; initial value $0$);
- `at_marker` $\in \{0, 1\}$ (1 iff $M$'s head is currently on $\dashv$; initialized to $1$ if $M$ starts on $\dashv$, or $0$ if $M$ starts on cell $0$);
- `cell0_init` $\in \{0, 1\}$ (initialized to $0$; set to $1$ permanently the first time a simulated transition executes with `at_marker` $= 0$, which necessarily occurs at cell $h = 0$);
- a finite buffer `buf` storing up to $c$ read symbols from $\{0, 1, \#\}$ during phases $0, \dots, c - 1$;
- the chosen transition target `(q', w_bits, d)` during phases $c, \dots, B - 1$ (where `w_bits` $\in \{0, 1\}^c \cup \{\#^c\}$ and $d \in \{\leftarrow, \downarrow, \rightarrow\}$), plus the read-only flag `hit_rightmost` $\in \{0, 1\}$ indicating whether the current cell has $r = 1$.

Because $|Q|, |\Gamma_0|, c$ are fixed constants independent of the input length, this state set is finite.

**Accepting states of $M'$:** A state of $M'$ is accepting if and only if `phase` $= 0$ and $q \in F$.

**Block-Boundary Invariant (after reading $Bm$ input symbols `1`, for every $m \ge 0$):**
At `phase` $= 0$, the configuration `(q, at_marker, cell0_init, tape')` corresponds to a valid configuration of $M$ after $m$ steps with state $q$, head at $\dashv$ (if `at_marker` $= 1$, with $M'$'s head at position $0$) or at cell $h \ge 0$ (if `at_marker` $= 0$, with $M'$'s head at position $hc$), and tape contents encoded as follows:
1. If `cell0_init` $= 0$, then $M$'s entire tape (cells $h \ge 0$) is blank $\#$, $M'$'s entire tape is blank $\#$, and if `at_marker` $= 0$ then $h = 0$.
2. If `cell0_init` $= 1$, then:
   - block $0$ contains $\mathrm{enc}(a_0, 1) \in \{0, 1\}^c$, where $a_0 \in \Gamma_0 \cup \{\#\}$ is the content of $M$'s cell $0$ (in particular, block $0$ is never $\# ^c$);
   - for every $h \ge 1$, block $h$ contains $\#^c$ if $M$'s cell $h$ has content $\#$, or $\mathrm{enc}(a_h, 0) \in \{0, 1\}^c$ if $M$'s cell $h$ has content $a_h \in \Gamma_0$.

Note that the blank tape satisfies the invariant at $m = 0$ (before reading any input symbol).

### 2.3 Transition Rules (One $B$-Step Block Simulating One Step of $M$)

Every transition reads the next input symbol `1` and advances the input head strictly right by $1$. Every worktape move is strictly `L` (increasing position by $+1$) or `R` (decreasing position by $-1$); there are no stay moves. Note $c \ge 2$ is even, so $c/2 \ge 1$ is a positive integer and $B = 3c - 2 \ge 4$ is even.

- **Case A: `at_marker` $= 1$ (head starts at position $0$, simulating $M$ reading $\dashv$).**
  1. Steps $0, \dots, c - 2$ ($c - 1$ steps): leave every read symbol unchanged; move `L` (moving from position $0$ to position $c - 1$).
  2. Step $c - 1$: leave the read symbol unchanged; nondeterministically choose $(q', \dashv, d) \in \delta(q, \dashv)$ (with $d \in \{\leftarrow, \downarrow\}$); move `R` (to position $c - 2$).
  3. Steps $c, \dots, 2c - 3$ ($c - 2$ steps): leave every read symbol unchanged; move `R` (returning to position $0$).
  4. Steps $2c - 2, \dots, 3c - 3$ ($c$ steps — recall $c \ge 2$ is even): leave every read symbol unchanged; move `L` for the first $c/2$ steps (to position $c/2$) and `R` for the last $c/2$ steps (returning to position $0$).
  5. At the end of step $3c - 3 = B - 1$: reset `phase` $:= 0$, update $q := q'$, and set `at_marker` $:= 0$ if $d = \leftarrow$ (leaving `at_marker` $:= 1$ if $d = \downarrow$). Keep `cell0_init` unchanged.

  *Verification of Case A:* Total steps $= (c - 1) + 1 + (c - 2) + c = 3c - 2 = B$. Head returns to position $0$. Every cell on $M'$'s tape is unchanged. (If `cell0_init` $= 0$ and $d = \leftarrow$, then `at_marker` becomes $0$ at position $0$, i.e., $h = 0$, preserving invariant (1).) Worktape head stays within $[0, c - 1]$ (max excursion $c - 1$ cells above $0$, never modifying any blank cell).

- **Case B: `at_marker` $= 0$ (head starts at position $hc$, simulating $M$ reading cell $h \ge 0$).**
  1. **Phase 1 — Read block $h$ (steps $0, \dots, c - 2$):** For $t = 0, \dots, c - 2$, read symbol $\sigma_t \in \{0, 1, \#\}$ at position $hc + t$, record $\sigma_t$ in `buf`, **rewrite $\sigma_t$ unchanged**, and move `L` to position $hc + t + 1$.
  2. **Step $c - 1$ — Decode, guess transition, begin write:** Read symbol $\sigma_{c-1}$ at position $hc + c - 1$. Let $\mathbf{u} = (\sigma_0, \dots, \sigma_{c-1})$. Decode $(a, r)$ as follows:
     - if $\mathbf{u} = \#^c$ and `cell0_init` $= 0$: set $(a, r) := (\#, 1)$ (guaranteed $h = 0$ by invariant (1));
     - else if $\mathbf{u} = \#^c$ and `cell0_init` $= 1$: set $(a, r) := (\#, 0)$ (guaranteed $h \ge 1$ by invariant (2));
     - else: $\mathbf{u} = \mathrm{enc}(a, r)$ uniquely determines $(a, r) \in (\Gamma_0 \cup \{\#\}) \times \{0, 1\}$ by injectivity of $\mathrm{enc}$.

     Nondeterministically choose $(q', b, d) \in \delta(q, a)$ (with $b \in \Gamma_0 \cup \{\#\}$ and $d \in \{\leftarrow, \downarrow, \rightarrow\}$). Define the replacement block $\mathbf{w} = (w_0, \dots, w_{c-1})$ by:
     $$\mathbf{w} := \begin{cases} \mathrm{enc}(b, 1) & \text{if } r = 1, \\ \#^c & \text{if } r = 0 \text{ and } b = \#, \\ \mathrm{enc}(b, 0) & \text{if } r = 0 \text{ and } b \in \Gamma_0. \end{cases}$$
     Write $w_{c-1}$ at position $hc + c - 1$, record `(q', w, d, r)` in finite control, and move `R` to position $hc + c - 2$.
  3. **Phase 2 — Finish writing block $h$ (steps $c, \dots, 2c - 3$):** For $t = c, \dots, 2c - 3$ (writing index $j = 2c - 2 - t \in \{c - 2, \dots, 1\}$), write $w_j$ at position $hc + j$ and move `R` to position $hc + j - 1$. (When $c = 2$, this phase has $0$ steps and after step $c - 1 = 1$ the head is already at position $hc$.)
  4. **Phase 3 — Write bit $0$ and reposition (steps $2c - 2, \dots, 3c - 3$):** There are $c$ steps remaining (with $c \ge 2$ even). On step $2c - 2$ (at position $hc$), write $w_0$ at position $hc$. On all remaining steps $2c - 1, \dots, 3c - 3$, leave the read symbol unchanged. The head moves over these $c$ steps are:
     - if $d = \leftarrow$: move `L` on all $c$ steps (ending at position $(h + 1)c$);
     - if $d = \rightarrow$ and $r = 0$ (so $h \ge 1$): move `R` on all $c$ steps (ending at position $(h - 1)c$);
     - if $d = \downarrow$, OR ($d = \rightarrow$ and $r = 1$, i.e., $h = 0$): move `L` on the first $c/2$ steps (to $hc + c/2$) and `R` on the last $c/2$ steps (ending back at $hc$).
  5. At the end of step $3c - 3 = B - 1$: reset `phase` $:= 0$, update $q := q'$, set `cell0_init` $:= 1$, and set `at_marker` $:= 1$ if ($d = \rightarrow$ and $r = 1$) (else keep `at_marker` $:= 0$).

  *Verification of Case B:* Total steps $= (c - 1) + 1 + (c - 2) + c = 3c - 2 = B$.
  - For $c = 2$ ($B = 4$): step $0$ reads $\sigma_0$ at $2h$ and moves `L` to $2h+1$; step $1$ reads $\sigma_1$ at $2h+1$, picks transition, writes $w_1$ at $2h+1$, and moves `R` to $2h$; step $2$ writes $w_0$ at $2h$ and makes the 1st Phase-3 move (`L` for $\leftarrow, \downarrow$, or ($\rightarrow, r=1$); `R` for ($\rightarrow, r=0$)); step $3$ makes the 2nd Phase-3 move (`L` for $\leftarrow$; `R` for ($\rightarrow, r=0$); `R` returning to $2h$ for $\downarrow$ or ($\rightarrow, r=1$)).
  - In all cases, block $h$ now holds $\mathbf{w}$, all other blocks are untouched, `cell0_init` becomes $1$ (with block $0$ holding $\mathrm{enc}(\cdot, 1) \ne \#^c$ if $h = 0$, and block $0$ untouched if $h \ge 1$ since `cell0_init` was already $1$), and the head ends at $(h + 1)c$ (for $d = \leftarrow$), $(h - 1)c$ (for $d = \rightarrow, h \ge 1$), $0$ with `at_marker` $= 1$ (for $d = \rightarrow, h = 0$), or $hc$ (for $d = \downarrow$).
  - Finally, if $M$'s computation reaches a pair $(q, a)$ with no outgoing transition in $\delta$, $M'$ simply rejects (halts with no transition) on that branch.

---

## 3. Proofs of Claims (1)–(4)

1. **Exact Language ($L(M') = \{1^{Bm} : 1^m \in L\}$):**
   By induction on $m \ge 0$ using the Block-Boundary Invariant verified in Cases A and B, the $B$-step blocks of $M'$ are in exact one-to-one correspondence with the single steps of $M$ (matching every nondeterministic choice $(q', b, d) \in \delta(q, a)$). Because $M'$ stops immediately upon reading the last input symbol (no endmarker) and its accepting states all have `phase` $= 0$ and $q \in F$:
   - If $B \nmid n$, then after reading $1^n$, `phase` $= n \bmod B \ne 0$, so $M'$ rejects on all paths.
   - If $n = Bm$ ($m \ge 0$), then after reading $1^{Bm}$, `phase` $= 0$, and $M'$ reaches an accepting state iff $M$ reaches a state in $F$ after reading $1^m$. (For $m = 0$, $M'$ starts in `phase` $= 0$ with $q = q_0$, accepting iff $q_0 \in F$.)
   Hence $L(M') = L' = \{1^{Bm} : 1^m \in L\}$.

2. **Nonregularity Preserved:**
   Suppose for contradiction that $L'$ is regular, recognized by a DFA $D' = (Q', \Sigma, \delta', q'_0, F')$ with $\Sigma = \{1\}$. Define a DFA $D = (Q', \Sigma, \delta_D, q'_0, F')$ by setting $\delta_D(s, 1) := (\delta')^B(s, 1)$ (applying $\delta'(\cdot, 1)$ exactly $B$ times). By induction on $m \ge 0$, $\hat\delta_D(q'_0, 1^m) = \hat\delta'(q'_0, 1^{Bm})$, so $1^m \in L(D) \iff 1^{Bm} \in L(D') = L' \iff 1^m \in L$. Thus $L$ would be regular, a contradiction.

3. **Realtime, Strict Head Movement, and Binary Working Alphabet:**
   - Every transition advances the input head right by $1$ symbol (realtime, zero input stay moves).
   - Every transition moves the worktape head strictly `L` or `R` (zero worktape stay moves).
   - Every written symbol lies in $\{0, 1, \#\}$; $\dashv$ is never read, written, or moved onto (so the worktape alphabet excluding blank is strictly $\{0, 1\}$, and the total tape alphabet on a doubly-infinite tape is $\{0, 1, \#\}$).

4. **Weak Space Bound:**
   Consider a minimum-space accepting run of $M$ on $1^m$ ($m \ge 1$) using $S(m)$ non-blank cells (or $V(m)$ visited cells $h \ge 0$). In the corresponding accepting run of $M'$ on $1^{Bm}$:
   - The only blocks ever made non-blank are block $0$ (if `cell0_init` becomes $1$) and blocks $h$ for which $M$ writes a symbol in $\Gamma_0$ to cell $h$. Since each block has length $c$, the total number of non-blank cells ever created is at most $c(S_{\mathrm{nb}}(m) + 1)$.
   - For visited cells: if $M$'s maximum visited cell index is $h_{\max} \ge 0$ (so $V(m) = h_{\max} + 1$), then during Phase 1/2/3 at cell $h \le h_{\max}$, $M'$'s head reaches at most position $hc + c - 1$ (and for $d = \leftarrow$ to $h + 1 \le h_{\max}$, position $(h+1)c \le h_{\max}c$). Hence all visited positions lie in $[0, c(h_{\max} + 1) - 1]$, which has size $c V(m) \le c(V(m) + 1)$. If $M$ stays on $\dashv$ throughout (so $V(m) = 0$), Case A visits only positions in $[0, c - 1]$, i.e., $c = c(V(m) + 1)$ cells.
   - Since $m = n / B$, whenever $S_{\mathrm{nb}}(m) = O(\log\log m)$ (resp. $V(m) = O(\log\log m)$), we have $c(S_{\mathrm{nb}}(m) + 1) = O(\log\log(n/B)) = O(\log\log n)$ (resp. $c(V(m) + 1) = O(\log\log n)$).
   - For $m = 0$ (input $\varepsilon$), $M'$ makes $0$ transitions and uses $0$ cells.

   (The exact same bijection holds for *middle* space, and for *strong* space assuming the space bound is monotone non-decreasing, since every run of $M'$ on $1^{Bm + t}$ with $0 \le t < B$ simulates at most $m + 1$ steps of $M$.)

5. **Proof of Corollary:**
   In `arXiv:1405.2892v2` (Theorem 1 / `t:realtime-TM`, Section 4 footnote L787–788), $M$ is a realtime single-worktape NTM recognizing the unary nonregular language $\mathrm{AM}$ in weak $O(\log\log n)$ space with $\Gamma_0 = \{[b_1, \dots, b_6] : b_i \in \{0, 1\}\}$, so $k = 64$. Check $2(k + 1) = 130 \le 256 = 2^8$ and $2^6 = 64 < 130$, so $c = 8$ and $B = 3(8) - 2 = 22$. Applying Theorem 1 gives a realtime single-worktape NTM over $\{0, 1\}$ (plus blank $\#$) recognizing the unary nonregular language $L' = \{1^{22m} : 1^m \in \mathrm{AM}\}$ in weak $O(\log\log n)$ space. $\blacksquare$
