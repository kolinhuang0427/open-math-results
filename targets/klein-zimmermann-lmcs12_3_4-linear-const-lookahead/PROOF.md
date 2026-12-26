# Proof: Linear-Sized Deterministic Automata over Binary Alphabets Requiring Exponential Lookahead

This proof resolves in the affirmative the open question in Section 3 (p. 8) of Klein and Zimmermann, *How Much Lookahead is Needed to Win Infinite Games?*, *Logical Methods in Computer Science* **12**(3:4)2016 (published July 27, 2017; corrected version of `arXiv:1412.3701v4`): both Theorems 3.1 (reachability) and 3.2 (safety) can be achieved with **linear-sized** complete deterministic automata ($\mathcal{O}(n)$ states and transitions) and a **constant-sized** alphabet — indeed, over the **binary** alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$ — simultaneously.

---

## 1. Setup and Core Idea

We use the exact definitions of Klein and Zimmermann (Section 2):

- A complete deterministic automaton is $\mathcal{A} = (Q, \Sigma, q_I, \delta, F)$ with transition function $\delta : Q \times \Sigma \to Q$, accepting set $F \subseteq Q$, and size $|\mathcal{A}| = |Q|$.
- For $\alpha \in \Sigma_I^\omega$ and $\beta \in \Sigma_O^\omega$, write $\binom{\alpha}{\beta} \in (\Sigma_I \times \Sigma_O)^\omega$ for the infinite word whose $t$-th letter ($t \ge 0$) is $\binom{\alpha(t)}{\beta(t)}$.
- $L_\exists(\mathcal{A})$ consists of all words whose unique run visits $F$ at least once (reachability acceptance). $L_\forall(\mathcal{A})$ consists of all words whose unique run visits only states in $F$ (safety acceptance).
- A delay function is $f : \mathbb{N} \to \mathbb{N} \setminus \{0\}$; it is *constant* if $f(i) = 1$ for all $i > 0$. In round $i = 0, 1, 2, \dots$ of $\Gamma_f(L)$, Player I picks $u_i \in \Sigma_I^{f(i)}$ and Player O picks $v_i \in \Sigma_O$, producing $\alpha = u_0 u_1 \cdots$ and $\beta = v_0 v_1 \cdots$. Player O wins iff $\binom{\alpha}{\beta} \in L$.

**Idea.** Instead of forcing Player I to avoid bad $j$-pairs over a growing alphabet $\{1, \dots, n\}$, we force Player I to output a valid $n$-bit **LSB-first binary counter** separated by `#`:
$$W_n := 0^n \# \, \mathrm{bin}_n(1) \# \, \mathrm{bin}_n(2) \# \, \cdots \# \, \mathrm{bin}_n(2^n - 1) \#,$$
where for $m \in \{0, 1, \dots, 2^n - 1\}$, $\mathrm{bin}_n(m) = b_0 b_1 \cdots b_{n-1} \in \{0, 1\}^n$ denotes the unique bit string satisfying $m = \sum_{j=0}^{n-1} b_j 2^j$. Thus $|W_n| = (n+1)2^n$.

For any $m \in \{0, \dots, 2^n - 1\}$, write $m^+ := m + 1$ if $m < 2^n - 1$ and $m^+ := 0$ if $m = 2^n - 1$ (i.e., increment modulo $2^n$). The fundamental local characterization of binary increment is:

**Lemma 1 (Local binary increment).** *For all $n \ge 1$ and all $c, c' \in \{0, 1\}^n$, writing $c = \mathrm{bin}_n(m)$ and $c' = \mathrm{bin}_n(m')$, we have $m' = m^+$ if and only if for every $j \in \{0, \dots, n-1\}$,*
$$c'(j) = c(j) \oplus \mathrm{carry}_j(c),$$
*where $\mathrm{carry}_j(c) := 1$ if $c(r) = 1$ for all $0 \le r < j$, and $\mathrm{carry}_j(c) := 0$ otherwise (in particular, $\mathrm{carry}_0(c) = 1$).*

*Proof.* Let $k \in \{0, \dots, n\}$ be the smallest index such that $c(k) = 0$ (or $k = n$ if $c = 1^n$). Then $\mathrm{carry}_j(c) = 1$ for $0 \le j \le k$ and $\mathrm{carry}_j(c) = 0$ for $k < j < n$. Thus the bit string $d(j) := c(j) \oplus \mathrm{carry}_j(c)$ satisfies $d(j) = 0$ for $0 \le j < k$, $d(k) = 1$ (if $k < n$), and $d(j) = c(j)$ for $k < j < n$. Its integer value is
$$\sum_{j=0}^{n-1} d(j) 2^j = \begin{cases} \displaystyle\sum_{j=k+1}^{n-1} c(j) 2^j + 2^k = \left(\sum_{j=k+1}^{n-1} c(j) 2^j + \sum_{j=0}^{k-1} 2^j\right) + 1 = m + 1 & \text{if } k < n, \\[8pt] 0 & \text{if } k = n \; (m = 2^n - 1), \end{cases}$$
which equals $m^+$. Since $\mathrm{bin}_n$ is a bijection, $c' = d \iff m' = m^+$. $\square$

The key saving from $O(n \log n)$ to $O(n)$ states is that **Player O** chooses *which* position $t_1$ contains an increment error by playing output bit $1$ at $t_1$. The automaton does not need to store the bit index $j$: it simply tracks the 1-bit flag $\mathrm{carry}$ along each block, computes the expected incremented bit $e = \alpha(t_1) \oplus \mathrm{carry}$ when it sees the first $1$, counts forward exactly $n + 1$ positions using $2(n+1)$ states, and checks $\alpha(t_1 + n + 1) \ne e$. Crucially, a **single** output bit $\beta(0) \in \{0, 1\}$ selects between:

- $\beta(0) = 0$: format check ($0^n\#$ prefix, exact block length $n$, and $1^n\#$ detection for reachability or early-`$` detection for safety) — all combined in $3n + 3$ states without any product blow-up;
- $\beta(0) = 1$: increment-error check (plus $1^n\#$ detection for safety) — in $2n + 4$ states.

Because Player O commits to $\beta(0)$ in round $0$ using only **one bit**, Player I's lower bound holds for **every** delay function $f$ with small $f(0)$, even non-constant $f$ with arbitrarily large $f(1), f(2), \dots$.

---

## 2. Base Automata over Constant Alphabets

Fix any integer $n \ge 1$. For both base automata, $\Sigma_O = \{0, 1\}$.

### 2.1. Base Reachability Automaton $\widehat{\mathcal{A}}_n$

Let $\widehat{\Sigma}_I = \{0, 1, \#\}$ and $\Sigma_O = \{0, 1\}$. Define the complete deterministic automaton $\widehat{\mathcal{A}}_n = (\widehat{Q}_n, \widehat{\Sigma}_I \times \Sigma_O, q_I, \widehat{\delta}_n, \{q_{\mathrm{acc}}\})$ with state set $\widehat{Q}_n$ consisting of:

- $q_I, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ ($3$ states; $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are sinks);
- $(s, j)$ for $j \in \{0, \dots, n\}$ ($n + 1$ states: verifying the initial block $0^n\#$);
- $(\mathrm{lw}, i, c)$ for $i \in \{0, \dots, n\}$ and $c \in \{0, 1\}$ ($2n + 2$ states: verifying exact block length $n$ and detecting a block $1^n\#$);
- $(\mathrm{bp}, c)$ for $c \in \{0, 1\}$ ($2$ states: pre-mark phase tracking the carry bit $c$);
- $(\mathrm{bw}, e, d)$ for $e \in \{0, 1\}$ and $d \in \{1, \dots, n+1\}$ ($2n + 2$ states: waiting $n+1$ steps to compare against expected bit $e$).

Total size:
$$|\widehat{\mathcal{A}}_n| = 3 + (n+1) + (2n+2) + 2 + (2n+2) = 5n + 10.$$

For every $a \in \{0, 1, \#\}$ and $b \in \{0, 1\}$, the transition function $\widehat{\delta}_n$ is:

1. **Sinks:** $\widehat{\delta}_n(q_{\mathrm{acc}}, \binom{a}{b}) = q_{\mathrm{acc}}$ and $\widehat{\delta}_n(q_{\mathrm{rej}}, \binom{a}{b}) = q_{\mathrm{rej}}$.
2. **Initial state ($t = 0$, ignoring $\alpha(0)$):**
   $$\widehat{\delta}_n\Bigl(q_I, \binom{a}{b}\Bigr) = \begin{cases} (s, 0) & \text{if } b = 0, \\ (\mathrm{bp}, 1) & \text{if } b = 1. \end{cases}$$
3. **Prefix check $(s, j)$:**
   - If $j < n$: go to $(s, j+1)$ if $a = 0$, else $q_{\mathrm{acc}}$.
   - If $j = n$: go to $(\mathrm{lw}, 0, 1)$ if $a = \#$, else $q_{\mathrm{acc}}$.
4. **Length & all-1s check $(\mathrm{lw}, i, c)$:**
   - If $a = \#$: go to $q_{\mathrm{acc}}$ if $i < n$ or $c = 1$; else (so $i = n$ and $c = 0$) go to $(\mathrm{lw}, 0, 1)$.
   - If $a \in \{0, 1\}$: go to $q_{\mathrm{acc}}$ if $i = n$; else go to $(\mathrm{lw}, i+1, c \cdot a)$ (note $c \cdot a = 1$ iff $c = 1$ and $a = 1$).
5. **Pre-mark increment phase $(\mathrm{bp}, c)$:**
   - If $b = 1$: go to $q_{\mathrm{rej}}$ if $a = \#$; else go to $(\mathrm{bw}, a \oplus c, 1)$.
   - If $b = 0$: go to $(\mathrm{bp}, 1)$ if $a = \#$; else go to $(\mathrm{bp}, c \cdot a)$.
6. **Wait phase $(\mathrm{bw}, e, d)$:**
   - If $d < n + 1$: go to $(\mathrm{bw}, e, d+1)$.
   - If $d = n + 1$: go to $q_{\mathrm{rej}}$ if $a = e$; else go to $q_{\mathrm{acc}}$.

Clearly $\widehat{\mathcal{A}}_n$ is deterministic and complete.

**Proposition 1 (Characterization of $\widehat{L}_n := L_\exists(\widehat{\mathcal{A}}_n)$).** *Let $\alpha \in \widehat{\Sigma}_I^\omega$, $\beta \in \Sigma_O^\omega$, and write $\alpha'(k) := \alpha(k+1)$ for $k \ge 0$.*

- *(a) If $\beta(0) = 0$, then $\binom{\alpha}{\beta} \in \widehat{L}_n$ iff $\alpha'$ does not start with $0^n\#$, or after $0^n\#$ contains a `#`-delimited block of length $\ne n$ (equivalently, contains a finite prefix failing to match $(0^n\#)((0+1)^n\#)^*$ with a length mismatch, i.e., a `#` after fewer than $n$ bits or a non-`#` after $n$ bits), or after $0^n\#$ contains the block $1^n\#$.*
- *(b) If $\beta(0) = 1$, then $\binom{\alpha}{\beta} \in \widehat{L}_n$ iff there exists a least $k_1 \ge 0$ with $\beta(k_1 + 1) = 1$, and for this $k_1$ we have $\alpha'(k_1) \in \{0, 1\}$ and $\alpha'(k_1 + n + 1) \ne \alpha'(k_1) \oplus c_{k_1}$, where $c_{k_1} = 1$ iff every symbol of $\alpha'$ strictly after the most recent `#` before $k_1$ (or from position $0$ if no `#` precedes $k_1$) and strictly before $k_1$ equals $1$.*

*Proof.* At $t = 0$, the run moves to $(s, 0)$ if $\beta(0) = 0$ and to $(\mathrm{bp}, 1)$ if $\beta(0) = 1$; subsequent steps process $\binom{\alpha'(k)}{\beta(k+1)}$ for $k = 0, 1, 2, \dots$.

For (a), the states $(s, 0), \dots, (s, n)$ accept immediately on any mismatch with $\alpha'(0)\cdots\alpha'(n) = 0^n\#$, and otherwise enter $(\mathrm{lw}, 0, 1)$ just before reading $\alpha'(n+1)$. By induction on $k \ge n + 1$, as long as $q_{\mathrm{acc}}$ has not been entered, the state just before reading $\alpha'(k)$ is $(\mathrm{lw}, i, c)$ where $i \in \{0, \dots, n\}$ is the number of symbols in $\{0, 1\}$ since the most recent `#` (starting at $0$ for $k = n+1$), and $c = 1$ iff all $i$ of those symbols equal $1$. Reading `#` accepts iff $i < n$ (a block of length $< n$) or ($i = n$ and $c = 1$, i.e., a block $1^n\#$), and otherwise resets to $(\mathrm{lw}, 0, 1)$. Reading $a \in \{0, 1\}$ accepts iff $i = n$ (a block of length $> n$), and otherwise advances to $(\mathrm{lw}, i+1, c \cdot a)$.

For (b), by induction on $k \ge 0$, as long as $\beta(r+1) = 0$ for all $0 \le r < k$, the state just before reading $\binom{\alpha'(k)}{\beta(k+1)}$ is $(\mathrm{bp}, c_k)$. If $\beta(k+1) = 0$ for all $k \ge 0$, the run remains in $\{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$ forever and never visits $q_{\mathrm{acc}}$. Otherwise let $k_1$ be the least index with $\beta(k_1 + 1) = 1$. On reading $\binom{\alpha'(k_1)}{1}$, if $\alpha'(k_1) = \#$ the run enters the sink $q_{\mathrm{rej}}$; if $\alpha'(k_1) \in \{0, 1\}$ it enters $(\mathrm{bw}, e, 1)$ with $e = \alpha'(k_1) \oplus c_{k_1}$. It then deterministically steps through $(\mathrm{bw}, e, 2), \dots, (\mathrm{bw}, e, n+1)$ on inputs $\alpha'(k_1+1), \dots, \alpha'(k_1+n)$, and on input $\alpha'(k_1+n+1)$ enters $q_{\mathrm{rej}}$ iff $\alpha'(k_1+n+1) = e$, and $q_{\mathrm{acc}}$ otherwise. $\square$

**Lemma 2 (Exact threshold for $\widehat{\mathcal{A}}_n$).** *For every $n \ge 1$:*
1. *Player O wins $\Gamma_f(\widehat{L}_n)$ for every delay function $f$ with $f(0) \ge (n+1)2^n$.*
2. *Player I wins $\Gamma_f(\widehat{L}_n)$ for every delay function $f$ with $f(0) \le (n+1)2^n - 1$.*

*Proof.* Set $T_n := (n+1)2^n - 1$.

*(1) Player O's winning strategy for $f(0) \ge T_n + 1 = (n+1)2^n$.* In round $0$, Player I outputs $u_0$ of length $f(0) \ge T_n + 1$, revealing $\alpha'(0), \dots, \alpha'(T_n - 1)$ (a prefix of length $(n+1)2^n - 1$).
- **Case 1:** $\alpha'(0)\cdots\alpha'(T_n - 1)$ does not start with $0^n\#$ (note $T_n = (n+1)2^n - 1 \ge n + 1$ for all $n \ge 1$, since for $n = 1$ we have $T_1 = 3 \ge 2$ and for $n \ge 2$ we have $(n+1)2^n - 1 \ge 4(n+1) - 1 > n + 1$), or after $0^n\#$ contains a block of length $\ne n$ (i.e., a `#` with $i < n$ or a bit in $\{0, 1\}$ with $i = n$), or contains a complete block $1^n\#$, or ends with a complete block $1^n$ (at positions $T_n - n, \dots, T_n - 1$, where the next symbol $\alpha'(T_n)$ must be either `#` giving $1^n\#$, or a bit in $\{0, 1\}$ giving block length $n+1$). Then Player O plays $\beta(0) = 0$ (and arbitrary moves thereafter). By Proposition 1(a), the run enters $q_{\mathrm{acc}}$ regardless of Player I's continuation.
- **Case 2:** Case 1 fails. Then $\alpha'(0)\cdots\alpha'(T_n - 1) = c_0 \# c_1 \# \cdots \# c_{2^n - 1}$ with $c_0 = 0^n$, every $c_m \in \{0, 1\}^n$ ($0 \le m \le 2^n - 1$), and $c_m \ne 1^n$ for all $0 \le m \le 2^n - 1$. Write $c_m = \mathrm{bin}_n(x_m)$. We cannot have $x_{m+1} = x_m^+$ for all $0 \le m \le 2^n - 2$, because by induction starting from $x_0 = 0$ that would yield $x_m = m$ for all $m$, hence $x_{2^n - 1} = 2^n - 1$, i.e., $c_{2^n - 1} = 1^n$, a contradiction. Therefore there exists $m \in \{0, \dots, 2^n - 2\}$ with $x_{m+1} \ne x_m^+$. By Lemma 1, there exists $j \in \{0, \dots, n-1\}$ such that $c_{m+1}(j) \ne c_m(j) \oplus \mathrm{carry}_j(c_m)$. Set $k_1 := m(n+1) + j$. Note that $\alpha'(k_1) = c_m(j) \in \{0, 1\}$, $c_{k_1} = \mathrm{carry}_j(c_m)$, and
  $$k_1 + n + 1 = (m+1)(n+1) + j \le (2^n - 1)(n+1) + (n - 1) = T_n - 1,$$
  so $\alpha'(k_1 + n + 1) = c_{m+1}(j) \ne \alpha'(k_1) \oplus c_{k_1}$. Player O commits to $\beta(0) = 1$, plays $\beta(k_1 + 1) = 1$, and plays $\beta(t) = 0$ for all other $t \ge 1$. By Proposition 1(b), the run enters $q_{\mathrm{acc}}$ regardless of Player I's continuation.

*(2) Player I's winning strategy for $f(0) \le T_n = (n+1)2^n - 1$.* Let $P_n := 0 \cdot 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^{n-1}$. Its length is
$$|P_n| = 1 + (n+1)(2^n - 1) + (n - 1) = (n+1)2^n - 1 = T_n.$$
(For $n = 1$, $1^{n-1} = \varepsilon$ and $P_1 = 0 \, 0 \#$ of length $3 = T_1$.) In round $0$, Player I plays the prefix of $P_n$ of length $f(0)$, and observes Player O's single bit $\beta(0) \in \{0, 1\}$. For all subsequent rounds, Player I ignores Player O's remaining moves and appends the suffix needed to complete one of two fixed infinite words starting with $P_n$:
- If $\beta(0) = 0$: complete $P_n$ to $P_n \cdot 0 \# \, (0^n \#)^\omega$. Writing $\alpha'(k) = \alpha(k+1)$, we have $\alpha' = 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, (1^{n-1} 0) \# \, (0^n \#)^\omega$. (For $n = 1$, this is $(0 \#)^\omega$.) It starts with $0^n\#$, every `#`-delimited block has length exactly $n$, and no block equals $1^n$ (since $m \le 2^n - 2 < 2^n - 1$, $1^{n-1} 0$ contains a $0$, and $0^n$ contains a $0$). By Proposition 1(a), $\binom{\alpha}{\beta} \notin \widehat{L}_n$.
- If $\beta(0) = 1$: complete $P_n$ to $P_n \cdot 1 \# \, W_n^\omega$. Then $\alpha' = W_n^\omega = (0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 1) \#)^\omega$. Suppose Player O plays a first $1$ at $\beta(k_1 + 1)$ with $\alpha'(k_1) \in \{0, 1\}$. Then $k_1 = m(n+1) + j$ for some $m \ge 0$ and $0 \le j \le n-1$, so $\alpha'(k_1)$ is the $j$-th bit of $c = \mathrm{bin}_n(m \bmod 2^n)$, $c_{k_1} = \mathrm{carry}_j(c)$, and $\alpha'(k_1 + n + 1)$ is the $j$-th bit of $c' = \mathrm{bin}_n((m+1) \bmod 2^n) = \mathrm{bin}_n((m \bmod 2^n)^+)$. By Lemma 1, $\alpha'(k_1 + n + 1) = \alpha'(k_1) \oplus c_{k_1}$. By Proposition 1(b), $\binom{\alpha}{\beta} \notin \widehat{L}_n$.

Because Player I's continuation depends only on $\beta(0)$ (already given at the end of round $0$), this strategy wins for **every** delay function $f$ with $f(0) \le (n+1)2^n - 1$, whether constant or not. $\square$

---

### 2.2. Base Safety Automaton $\widehat{\mathcal{A}}'_n$

Let $\widehat{\Sigma}'_I = \{0, 1, \#, \$\}$ and $\Sigma_O = \{0, 1\}$. Define the complete deterministic automaton $\widehat{\mathcal{A}}'_n = (\widehat{Q}_n, \widehat{\Sigma}'_I \times \Sigma_O, q_I, \widehat{\delta}'_n, \widehat{Q}_n \setminus \{q_{\mathrm{rej}}\})$ on the **same** state set $\widehat{Q}_n$ (just relabelling $(\mathrm{lw}, i, c)$ as $(\mathrm{le}, i, c)$ for clarity), so $|\widehat{\mathcal{A}}'_n| = 5n + 10$. The accepting set is $F' = \widehat{Q}_n \setminus \{q_{\mathrm{rej}}\}$, so a run is in $\widehat{L}'_n := L_\forall(\widehat{\mathcal{A}}'_n)$ iff it never enters the sink $q_{\mathrm{rej}}$.

For every $a \in \{0, 1, \#, \$\}$ and $b \in \{0, 1\}$, the transition function $\widehat{\delta}'_n$ is:

1. **Sinks:** $\widehat{\delta}'_n(q_{\mathrm{acc}}, \binom{a}{b}) = q_{\mathrm{acc}}$ and $\widehat{\delta}'_n(q_{\mathrm{rej}}, \binom{a}{b}) = q_{\mathrm{rej}}$.
2. **Initial state ($t = 0$, ignoring $\alpha(0)$):** $(s, 0)$ if $b = 0$, and $(\mathrm{bp}, 1)$ if $b = 1$.
3. **Prefix check $(s, j)$:**
   - If $j < n$: $(s, j+1)$ if $a = 0$, else $q_{\mathrm{acc}}$ (note $a = \$$ also goes to $q_{\mathrm{acc}}$).
   - If $j = n$: $(\mathrm{le}, 0, 1)$ if $a = \#$, else $q_{\mathrm{acc}}$.
4. **Length & early-`$` check $(\mathrm{le}, i, c)$:**
   - If $a = \$$: $q_{\mathrm{acc}}$.
   - If $a = \#$: $q_{\mathrm{acc}}$ if $i < n$; $q_{\mathrm{rej}}$ if $i = n$ and $c = 1$; $(\mathrm{le}, 0, 1)$ if $i = n$ and $c = 0$.
   - If $a \in \{0, 1\}$: $q_{\mathrm{acc}}$ if $i = n$; else $(\mathrm{le}, i+1, c \cdot a)$.
5. **Pre-mark increment & all-1s phase $(\mathrm{bp}, c)$:**
   - If $a = \$$: $q_{\mathrm{rej}}$.
   - Else if $b = 1$: $q_{\mathrm{rej}}$ if $a = \#$; else $(\mathrm{bw}, a \oplus c, 1)$.
   - Else ($b = 0$): if $a = \#$, go to $q_{\mathrm{acc}}$ if $c = 1$, else $(\mathrm{bp}, 1)$; if $a \in \{0, 1\}$, go to $(\mathrm{bp}, c \cdot a)$.
6. **Wait phase $(\mathrm{bw}, e, d)$:**
   - If $a = \$$: $q_{\mathrm{rej}}$.
   - Else if $d < n + 1$: $(\mathrm{bw}, e, d+1)$.
   - Else ($d = n + 1$): $q_{\mathrm{rej}}$ if $a = e$; else $q_{\mathrm{acc}}$.

Notice how clean the safety duality is: in $\beta(0) = 0$, the sentinel `$` rescues Player O while `1^n#` traps Player O in $q_{\mathrm{rej}}$; in $\beta(0) = 1$, `1^n#` (before any mark) rescues Player O while `$` traps Player O in $q_{\mathrm{rej}}$ unless Player O already caught an increment error strictly before `$`.

**Proposition 2 (Characterization of $\widehat{L}'_n := L_\forall(\widehat{\mathcal{A}}'_n)$).** *Let $\alpha \in (\widehat{\Sigma}'_I)^\omega$, $\beta \in \Sigma_O^\omega$, and $\alpha'(k) := \alpha(k+1)$.*

- *(a) If $\beta(0) = 0$, then $\binom{\alpha}{\beta} \in \widehat{L}'_n$ iff it is NOT the case that $\alpha'$ starts with $0^n\#$ and reaches a complete block $1^n\#$ strictly before any `$`, with every preceding `#`-delimited block having length exactly $n$.*
- *(b) If $\beta(0) = 1$, then $\binom{\alpha}{\beta} \in \widehat{L}'_n$ iff either:*
  1. *there exists an index $k \ge 0$ such that $\alpha'(k) = \#$, $c_k = 1$ (with $c_k$ as in Proposition 1(b); in particular, if all preceding blocks have length $n$, then the block ending at $k$ is $1^n$), no `$` occurs at or before $k$, and $\beta(r + 1) = 0$ for all $0 \le r \le k$; or*
  2. *there exists a least index $k_1 \ge 0$ with $\beta(k_1 + 1) = 1$, no `$` occurs in $\alpha'$ at any index $\le k_1 + n + 1$, $\alpha'(k_1) \in \{0, 1\}$, and $\alpha'(k_1 + n + 1) \ne \alpha'(k_1) \oplus c_{k_1}$; or*
  3. *no `$` ever appears in $\alpha'$ and $\beta(k+1) = 0$ for all $k \ge 0$.*

*Proof.* Immediate by tracing $\widehat{\delta}'_n$, noting that the only ways to enter $q_{\mathrm{rej}}$ are:
- under $\beta(0) = 0$: matching $0^n\#$ through $(s, 0), \dots, (s, n)$, remaining in $(\mathrm{le}, i, c)$ with no `$` and exact length-$n$ blocks, and reading `#` in $(\mathrm{le}, n, 1)$;
- under $\beta(0) = 1$: (i) reading `$` before entering $q_{\mathrm{acc}}$; (ii) playing $\beta(k_1+1) = 1$ on $\alpha'(k_1) = \#$ (or after `$`); or (iii) entering $(\mathrm{bw}, e, 1)$ on $\alpha'(k_1) \in \{0, 1\}$ with no prior `$`, encountering no `$` during steps $k_1+1, \dots, k_1+n+1$, and reading $\alpha'(k_1+n+1) = e$. (Conversely, in case (1), the first such index $k$ moves the run from $(\mathrm{bp}, 1)$ to $q_{\mathrm{acc}}$ before any `$` or mark; in case (2), the run stays in $\{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$ up to $k_1$, enters $(\mathrm{bw}, \alpha'(k_1) \oplus c_{k_1}, 1)$, avoids `$` through $k_1 + n + 1$, and moves to $q_{\mathrm{acc}}$ at $k_1 + n + 1$; in case (3), the run stays in $\{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$ forever and never enters $q_{\mathrm{rej}}$.) $\square$

**Lemma 3 (Exact threshold for $\widehat{\mathcal{A}}'_n$).** *For every $n \ge 1$:*
1. *Player O wins $\Gamma_f(\widehat{L}'_n)$ for every delay function $f$ with $f(0) \ge (n+1)2^n + 1$.*
2. *Player I wins $\Gamma_f(\widehat{L}'_n)$ for every delay function $f$ with $f(0) \le (n+1)2^n$.*

*Proof.* Set $T'_n := (n+1)2^n$.

*(1) Player O's winning strategy for $f(0) \ge T'_n + 1$.* Round $0$ reveals $\alpha'(0), \dots, \alpha'(T'_n - 1)$ of length $(n+1)2^n$.
- **Case 1:** $\alpha'(0)\cdots\alpha'(T'_n - 1)$ fails to start with $0^n\#$, or after $0^n\#$ contains either a `$` or a block of length $\ne n$ strictly before any complete block $1^n\#$. (If `$` occurs simultaneously as the mismatch with $0^n\#$ or inside a block, that is caught immediately by $(s, j)$ or $(\mathrm{le}, i, c)$.) Player O plays $\beta(0) = 0$ (and arbitrary moves thereafter). The run enters $q_{\mathrm{acc}}$ and never visits $q_{\mathrm{rej}}$.
- **Case 2:** Case 1 fails, and $\alpha'(0)\cdots\alpha'(T'_n - 1)$ contains a block $1^n\#$ (with no `$` before it, and all preceding blocks of length $n$). Player O plays $\beta(0) = 1$ and $\beta(t) = 0$ for all $t \ge 1$. On reaching the `#` at the end of the first block $1^n\#$, the run is in $(\mathrm{bp}, 1)$, transitions to $q_{\mathrm{acc}}$, and never visits $q_{\mathrm{rej}}$.
- **Case 3:** Both Cases 1 and 2 fail. Then $\alpha'(0)\cdots\alpha'(T'_n - 1) = c_0 \# c_1 \# \cdots \# c_{2^n - 1} \#$ with $c_0 = 0^n$, every $c_m \in \{0, 1\}^n$ ($0 \le m \le 2^n - 1$), no `$` anywhere in $\alpha'(0)\cdots\alpha'(T'_n - 1)$, and $c_m \ne 1^n$ for all $0 \le m \le 2^n - 1$. Exactly as in Lemma 2 Case 2, by induction and Lemma 1 there exist $m \in \{0, \dots, 2^n - 2\}$ and $j \in \{0, \dots, n-1\}$ with $c_{m+1}(j) \ne c_m(j) \oplus \mathrm{carry}_j(c_m)$. Setting $k_1 := m(n+1) + j$, we have $k_1 + n + 1 \le T'_n - 2 < T'_n$, $\alpha'(k_1) = c_m(j) \in \{0, 1\}$, no `$` at any position $\le k_1 + n + 1$, and $\alpha'(k_1 + n + 1) = c_{m+1}(j) \ne \alpha'(k_1) \oplus c_{k_1}$. Player O plays $\beta(0) = 1$, $\beta(k_1 + 1) = 1$, and $\beta(t) = 0$ for all other $t \ge 1$. The run enters $q_{\mathrm{acc}}$ at step $k_1 + n + 2$ without ever visiting $q_{\mathrm{rej}}$.

*(2) Player I's winning strategy for $f(0) \le T'_n = (n+1)2^n$.* Let $P'_n := 0 \cdot 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^n$. Its length is
$$|P'_n| = 1 + (n+1)(2^n - 1) + n = (n+1)2^n = T'_n.$$
In round $0$, Player I plays the prefix of $P'_n$ of length $f(0)$ and observes $\beta(0) \in \{0, 1\}$. Thereafter Player I ignores all further moves of Player O and completes $P'_n$ to:
- If $\beta(0) = 0$: $P'_n \cdot \# \, \$ \, 0^\omega$. Then $\alpha' = W_n \$ 0^\omega$, which starts with $0^n\#$, has every block before the `#` after $1^n$ of length exactly $n$, contains no `$` before that `#`, and ends block $2^n - 1$ with $1^n\#$. Thus the run enters $q_{\mathrm{rej}}$ at index $T'_n - 1$.
- If $\beta(0) = 1$: $P'_n \cdot \$ \, 0^\omega$. Then $\alpha' = 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^n \$ 0^\omega$ (of length $T'_n$ up to and including `$` at index $k_\$ := T'_n - 1$). Every block has length $n$, no block before `$` equals $1^n$, and `#` occurs only after blocks $c_0, \dots, c_{2^n - 2}$ (each containing at least one $0$, so $c_k = 0$ on every `#` before `$`). Hence Player O cannot enter $q_{\mathrm{acc}}$ from $(\mathrm{bp}, 1)$. If Player O plays no $1$ in $\beta(1), \dots, \beta(k_\$ + 1)$, the run reads `$` in $(\mathrm{bp}, c)$ and enters $q_{\mathrm{rej}}$. Otherwise let $k_1 \le k_\$$ be the least index with $\beta(k_1 + 1) = 1$:
  - If $\alpha'(k_1) \in \{\#, \$\}$, the run immediately enters $q_{\mathrm{rej}}$.
  - If $\alpha'(k_1)$ lies in $c_m$ for $0 \le m \le 2^n - 2$ (say at offset $j \in \{0, \dots, n-1\}$), then $k_1 + n + 1 = (m+1)(n+1) + j \le (2^n - 1)(n+1) + (n - 1) = T'_n - 2 < k_\$$, so no `$` occurs in $\{k_1, \dots, k_1 + n + 1\}$, and by Lemma 1 we have $\alpha'(k_1 + n + 1) = c_{m+1}(j) = c_m(j) \oplus \mathrm{carry}_j(c_m) = \alpha'(k_1) \oplus c_{k_1}$; thus the run enters $q_{\mathrm{rej}}$.
  - If $\alpha'(k_1)$ lies in $c_{2^n - 1} = 1^n$ (at offset $j \in \{0, \dots, n-1\}$), then $k_1 = (2^n - 1)(n+1) + j < k_\$$ and $k_1 + n + 1 = 2^n(n+1) + j \ge T'_n > k_\$$, so the run reads `$` at step $k_\$$ while in $(\mathrm{bw}, e, d)$ (with $d = k_\$ - k_1 \in \{1, \dots, n\}$) and enters $q_{\mathrm{rej}}$.

In every case $\binom{\alpha}{\beta} \notin \widehat{L}'_n$, for every delay function $f$ with $f(0) \le (n+1)2^n$. $\square$

---

## 3. Binary Alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$

We now encode both base automata into the binary alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$ with a constant-factor ($3\times$) state blow-up while preserving determinism, completeness, and exponential lookahead (in fact, doubling the exact threshold).

Define the 2-bit input decoders $\mathrm{dec}_R, \mathrm{dec}_S : \{0, 1\}^2 \to \widehat{\Sigma}_I$ (resp. $\widehat{\Sigma}'_I$) by:
$$\begin{array}{c|cccc}
(a_1, a_2) & (0, 0) & (0, 1) & (1, 0) & (1, 1) \\ \hline
\mathrm{dec}_R(a_1, a_2) & 0 & 1 & \# & 0 \\
\mathrm{dec}_S(a_1, a_2) & 0 & 1 & \# & \$
\end{array}$$
(The aliasing $\mathrm{dec}_R(1, 1) = 0$ is harmless: in $\mathcal{A}_n$, Player I gets no advantage from an extra encoding of $0$.)

Given either base automaton $\widehat{\mathcal{A}} \in \{\widehat{\mathcal{A}}_n, \widehat{\mathcal{A}}'_n\}$ (with $\mathrm{dec} = \mathrm{dec}_R$ for reachability and $\mathrm{dec} = \mathrm{dec}_S$ for safety), define the binary complete deterministic automaton $\mathcal{A} = (Q_n, \{0, 1\} \times \{0, 1\}, q_I, \delta, F)$ as follows. Let $Q_{\mathrm{mid}} := \widehat{Q}_n \setminus \{q_I, q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (size $5n + 7$). The state set $Q_n$ consists of:

- $q_I, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ ($3$ states; $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are sinks);
- $(p_0, q)$ for every $q \in Q_{\mathrm{mid}}$ ($5n + 7$ states: awaiting the first bit of a 2-bit block);
- $(p_1, q, a_1)$ for every $q \in Q_{\mathrm{mid}}$ not of the form $(\mathrm{bp}, c)$, and every $a_1 \in \{0, 1\}$ ($2(5n + 5) = 10n + 10$ states);
- $(p_1, q, a_1, b_1)$ for every $q \in \{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$, and every $a_1, b_1 \in \{0, 1\}$ ($2 \cdot 4 = 8$ states).

Total size (for **both** $\mathcal{A}_n$ and $\mathcal{A}'_n$):
$$|Q_n| = 3 + (5n + 7) + (10n + 10) + 8 = 15n + 28.$$
Because $|\Sigma_I \times \Sigma_O| = 4$, the transition count is exactly $4(15n + 28) = 60n + 112$.

Write $\iota(q) := q$ if $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, and $\iota(q) := (p_0, q)$ otherwise. For every $a, b \in \{0, 1\}$, the transition function $\delta$ is:

1. $\delta(q_{\mathrm{acc}}, \binom{a}{b}) = q_{\mathrm{acc}}$ and $\delta(q_{\mathrm{rej}}, \binom{a}{b}) = q_{\mathrm{rej}}$.
2. $\delta(q_I, \binom{a}{b}) = \iota(\widehat{\delta}(q_I, \binom{0}{b}))$ (so $b = 0 \mapsto (p_0, (s, 0))$, $b = 1 \mapsto (p_0, (\mathrm{bp}, 1))$, ignoring $\alpha(0)$).
3. For $q \in Q_{\mathrm{mid}}$:
   $$\delta\Bigl((p_0, q), \binom{a}{b}\Bigr) = \begin{cases} (p_1, q, a, b) & \text{if } q \in \{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}, \\ (p_1, q, a) & \text{otherwise.} \end{cases}$$
4. For $(p_1, q, a_1)$ (with $q \notin \{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$) and $(p_1, q, a_1, b_1)$ (with $q \in \{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$):
   $$\delta\Bigl((p_1, q, a_1), \binom{a}{b}\Bigr) = \iota\Bigl(\widehat{\delta}\Bigl(q, \binom{\mathrm{dec}(a_1, a)}{0}\Bigr)\Bigr), \qquad \delta\Bigl((p_1, q, a_1, b_1), \binom{a}{b}\Bigr) = \iota\Bigl(\widehat{\delta}\Bigl(q, \binom{\mathrm{dec}(a_1, a)}{b_1}\Bigr)\Bigr).$$

For reachability, set $F_n := \{q_{\mathrm{acc}}\}$ and $L_n := L_\exists(\mathcal{A}_n)$. For safety, set $F'_n := Q_n \setminus \{q_{\mathrm{rej}}\}$ and $L'_n := L_\forall(\mathcal{A}'_n)$.

**Simulation Lemma.** *For all $\alpha, \beta \in \{0, 1\}^\omega$, define $\widehat{\alpha} \in \widehat{\Sigma}^\omega$ and $\widehat{\beta} \in \{0, 1\}^\omega$ by $\widehat{\alpha}(0) = 0$, $\widehat{\beta}(0) = \beta(0)$, and for all $k \ge 0$,*
$$\widehat{\alpha}(k+1) = \mathrm{dec}(\alpha(2k+1), \alpha(2k+2)), \qquad \widehat{\beta}(k+1) = \beta(2k+1).$$
*Then $\binom{\alpha}{\beta} \in L_n \iff \binom{\widehat{\alpha}}{\widehat{\beta}} \in \widehat{L}_n$, and $\binom{\alpha}{\beta} \in L'_n \iff \binom{\widehat{\alpha}}{\widehat{\beta}} \in \widehat{L}'_n$.*

*Proof.* By immediate induction on $k \ge 0$, for as long as the base run has not entered $\{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ by step $k$, the state of $\mathcal{A}$ after reading positions $0, 1, \dots, 2k$ equals $(p_0, \widehat{q}_{k+1})$, where $\widehat{q}_{k+1}$ is the state of $\widehat{\mathcal{A}}$ after reading positions $0, 1, \dots, k$ (noting that for $q \notin \{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$, $\widehat{\delta}(q, \binom{s}{b})$ does not depend on $b$). Moreover, if $\widehat{q}_{k+1} \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, then $\mathcal{A}$ enters that exact same sink at step $2k$ (and stays there forever). Since all non-sink states are rejecting for reachability and accepting for safety, the two runs accept iff each other does. $\square$

---

## 4. Main Theorems

**Theorem 1 (Binary linear-sized reachability lower bound).** *For every integer $n \ge 1$, the complete deterministic reachability automaton $\mathcal{A}_n$ over $\Sigma_I = \Sigma_O = \{0, 1\}$ has $|\mathcal{A}_n| = 15n + 28 \in \mathcal{O}(n)$ states, and for $L_n = L_\exists(\mathcal{A}_n)$:*
1. *Player O wins $\Gamma_f(L_n)$ for every delay function $f$ with $f(0) \ge 2(n+1)2^n - 1$ (in particular, for the constant delay function with $f(0) = 2(n+1)2^n - 1$ and $f(i) = 1$ for $i > 0$).*
2. *Player I wins $\Gamma_f(L_n)$ for every delay function $f$ with $f(0) \le 2(n+1)2^n - 2$.*

*Proof.* Let $T_n := (n+1)2^n - 1$.

*(1)* If $f(0) \ge 2T_n + 1 = 2(n+1)2^n - 1$, then Player I's initial move $u_0 = \alpha(0)\cdots\alpha(f(0)-1)$ specifies all bit pairs $(\alpha(2k+1), \alpha(2k+2))$ for $0 \le k \le T_n - 1$, hence specifies the entire length-$T_n$ prefix $\widehat{\alpha}(1)\cdots\widehat{\alpha}(T_n) = \widehat{\alpha}'(0)\cdots\widehat{\alpha}'(T_n - 1)$. Using Player O's winning strategy $\widehat{\tau}_O$ from Lemma 2(1) on this prefix, Player O chooses $\beta(0) = \widehat{\tau}_O(\widehat{\alpha}(0)\cdots\widehat{\alpha}(T_n)) \in \{0, 1\}$ and, if $\beta(0) = 1$, outputs $\beta(2k_1 + 1) = 1$ (where $k_1 + n + 1 \le T_n - 1$) and $0$ at all other steps $t \ge 1$. (Note that $\beta(2k_1 + 1)$ is output in some round $r \ge 0$, at which point Player I has already produced at least $u_0$, so Player O already knows $k_1$.) By the Simulation Lemma and Lemma 2(1), Player O wins every play.

*(2)* Suppose $f(0) \le 2T_n = 2(n+1)2^n - 2$. Let $\mathrm{enc}_R : \widehat{\Sigma}_I \to \{0, 1\}^2$ be $\mathrm{enc}_R(0) = 00$, $\mathrm{enc}_R(1) = 01$, $\mathrm{enc}_R(\#) = 10$. Recall $P_n = 0 \cdot 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^{n-1}$ of length $T_n$, and define the binary word
$$B_n := 0 \cdot \mathrm{enc}_R(0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^{n-1}) \cdot 0$$
of length $1 + 2(T_n - 1) + 1 = 2T_n = 2(n+1)2^n - 2$. In round $0$, Player I plays the prefix of $B_n$ of length $f(0)$ and observes $\beta(0) \in \{0, 1\}$. Thereafter Player I ignores all further moves of Player O and completes $B_n$ to:
- If $\beta(0) = 0$: $B_n \cdot 0 \cdot \mathrm{enc}_R(\# \, (0^n \#)^\omega)$. Since the last two bits before $\mathrm{enc}_R(\#)$ are $00$ and $\mathrm{dec}_R(0, 0) = 0$, the decoded sequence is $\widehat{\alpha} = P_n \cdot 0 \# \, (0^n \#)^\omega$.
- If $\beta(0) = 1$: $B_n \cdot 1 \cdot \mathrm{enc}_R(\# \, W_n^\omega)$. Since the last two bits before $\mathrm{enc}_R(\#)$ are $01$ and $\mathrm{dec}_R(0, 1) = 1$, the decoded sequence is $\widehat{\alpha} = P_n \cdot 1 \# \, W_n^\omega$.

In both cases, by the Simulation Lemma and the proof of Lemma 2(2), $\binom{\widehat{\alpha}}{\widehat{\beta}} \notin \widehat{L}_n$ regardless of $\widehat{\beta}(1), \widehat{\beta}(2), \dots$, hence $\binom{\alpha}{\beta} \notin L_n$. $\square$

---

**Theorem 2 (Binary linear-sized safety lower bound).** *For every integer $n \ge 1$, the complete deterministic safety automaton $\mathcal{A}'_n$ over $\Sigma_I = \Sigma_O = \{0, 1\}$ has $|\mathcal{A}'_n| = 15n + 28 \in \mathcal{O}(n)$ states, and for $L'_n = L_\forall(\mathcal{A}'_n)$:*
1. *Player O wins $\Gamma_f(L'_n)$ for every delay function $f$ with $f(0) \ge 2(n+1)2^n + 1$ (in particular, for the constant delay function with $f(0) = 2(n+1)2^n + 1$ and $f(i) = 1$ for $i > 0$).*
2. *Player I wins $\Gamma_f(L'_n)$ for every delay function $f$ with $f(0) \le 2(n+1)2^n$.*

*Proof.* Let $T'_n := (n+1)2^n$.

*(1)* If $f(0) \ge 2T'_n + 1 = 2(n+1)2^n + 1$, round $0$ specifies all bit pairs $(\alpha(2k+1), \alpha(2k+2))$ for $0 \le k \le T'_n - 1$, hence specifies the full prefix $\widehat{\alpha}'(0)\cdots\widehat{\alpha}'(T'_n - 1)$ of length $T'_n$. Player O applies the winning strategy from Lemma 3(1) to this prefix, outputting $\beta(0)$ in round $0$ and (in Case 3) setting $\beta(2k_1 + 1) = 1$ and all other $\beta(t) = 0$ (or in Case 2 setting all $\beta(t) = 0$ for $t \ge 1$). By the Simulation Lemma and Lemma 3(1), Player O wins every play.

*(2)* Suppose $f(0) \le 2T'_n = 2(n+1)2^n$. Let $\mathrm{enc}_S : \widehat{\Sigma}'_I \to \{0, 1\}^2$ be $\mathrm{enc}_S(0) = 00$, $\mathrm{enc}_S(1) = 01$, $\mathrm{enc}_S(\#) = 10$, $\mathrm{enc}_S(\$) = 11$. Recall $P'_n = 0 \cdot 0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^n$ of length $T'_n$, and define
$$B'_n := 0 \cdot \mathrm{enc}_S(0^n \# \, \mathrm{bin}_n(1) \# \cdots \# \, \mathrm{bin}_n(2^n - 2) \# \, 1^n) \cdot 1$$
of length $1 + 2(T'_n - 1) + 1 = 2T'_n = 2(n+1)2^n$. In round $0$, Player I plays the prefix of $B'_n$ of length $f(0)$ and observes $\beta(0) \in \{0, 1\}$. Thereafter Player I ignores all further moves of Player O and completes $B'_n$ to:
- If $\beta(0) = 0$: $B'_n \cdot 0 \cdot \mathrm{enc}_S(\$) \cdot 0^\omega$. Since the trailing pair is $10$ with $\mathrm{dec}_S(1, 0) = \#$, the decoded sequence is $\widehat{\alpha} = P'_n \cdot \# \, \$ \, 0^\omega$.
- If $\beta(0) = 1$: $B'_n \cdot 1 \cdot 0^\omega$. Since the trailing pair is $11$ with $\mathrm{dec}_S(1, 1) = \$$, the decoded sequence is $\widehat{\alpha} = P'_n \cdot \$ \, 0^\omega$.

In both cases, by the Simulation Lemma and the proof of Lemma 3(2), $\binom{\widehat{\alpha}}{\widehat{\beta}} \notin \widehat{L}'_n$ regardless of $\widehat{\beta}(1), \widehat{\beta}(2), \dots$, hence $\binom{\alpha}{\beta} \notin L'_n$. $\square$

---

## 5. Consequences for Klein–Zimmermann (2016), Section 3

For every integer $n \ge 1$ (and hence every $n > 1$):

- Both $2(n+1)2^n - 2 > 2^n$ (for $n = 1$: $6 > 2$; for $n \ge 1$: $2(n+1)2^n - 2 \ge 4 \cdot 2^n - 2 > 2^n$) and $2(n+1)2^n > 2^n$, so both Theorems 3.1 and 3.2 of Klein and Zimmermann hold verbatim over the binary alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$ with $|\mathcal{A}_n| = |\mathcal{A}'_n| = 15n + 28 \in \mathcal{O}(n)$.
- Moreover, the lookahead lower bounds are exponential in the automaton size itself: since $n = (|\mathcal{A}_n| - 28)/15$, both $2(n+1)2^n - 2$ and $2(n+1)2^n$ are $\Omega(|\mathcal{A}_n| \cdot 2^{|\mathcal{A}_n|/15}) = 2^{\Omega(|\mathcal{A}_n|)}$ (and for the base automata over $\{0,1,\#\}\times\{0,1\}$ and $\{0,1,\#,\$\}\times\{0,1\}$ of size $5n + 10$, the thresholds are $(n+1)2^n - 1$ and $(n+1)2^n$, both strictly exceeding $2^n$ for all $n \ge 2$ and equal to $\Omega(|\widehat{\mathcal{A}}_n| \cdot 2^{|\widehat{\mathcal{A}}_n|/5}) = 2^{\Omega(|\widehat{\mathcal{A}}_n|)}$).
- By turning $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ into sinks with appropriate even/odd colors (as in Section 2.1 of Klein and Zimmermann), the same linear-sized binary automata immediately yield the same exponential lookahead lower bounds for Büchi, co-Büchi, and parity winning conditions.
