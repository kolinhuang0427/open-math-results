# Proof: An Unbounded-Error `2PCA` Recognizes `USQUARE` in $O(n^2)$ Expected Time

This resolves the open question of Abuzer Yakaryılmaz (`arXiv:1309.4767v2`, Sept 18, 2013, `L352`: *"Moreover, $\mathtt{USQUARE}$ is a nonstochastic language [Tur81], not recognizable by 2PFAs with unbounded-error. Indeed, it is not known whether using a counter can help for 2PFAs."*) and the explicit open problem noted by Marzio De Biasi and Abuzer Yakaryılmaz (`arXiv:1311.0849v2`, July 8, 2014, Section 1: *"up to our knowledge, there is not any known nondeterministic, alternating, or probabilistic one-counter automaton for it [$\mathtt{USQUARE} = \{a^{n^2} \mid n \ge 1\}$]"*).

---

## Model Definition (matching `arXiv:1309.4767v2` & `arXiv:1207.3880v1`)

A **two-way probabilistic one-counter automaton (`2PCA`)** $\mathcal{P}$ has:
- a read-only input tape holding $\cent a^n \$$ at cells $0, 1, \dots, n, n+1$ (the head never leaves $\{0, \dots, n+1\}$ and moves in $\{\leftarrow, \downarrow, \rightarrow\}$),
- a single classical counter $c \in \mathbb{Z}_{\ge 0}$ initialized to $0$, whose status is $0$ (if $c = 0$) or $\pm$ (if $c > 0$), updated by $\Delta c \in \{-1, 0, +1\}$ per step (never decremented when $c = 0$),
- a finite set of classical states with initial state $s_1$ and disjoint halting states $s_a$ (accept) and $s_r$ (reject),
- probabilistic transitions governed solely by the current state, scanned tape symbol, and counter status; every probabilistic step in our construction is a single **fair coin flip** $(\frac{1}{2}, \frac{1}{2})$ (zero quantum memory).

$\mathcal{P}$ recognizes a language $L \subseteq \{a\}^*$ with **unbounded error** (strict cutpoint $\frac{1}{2}$) if $\mathcal{P}$ halts with probability $1$ on every $w \in \{a\}^*$, with $\Pr[\mathcal{P} \text{ accepts } w] > \frac{1}{2}$ for all $w \in L$ and $\Pr[\mathcal{P} \text{ accepts } w] < \frac{1}{2}$ for all $w \notin L$. (Equivalently, $\Pr[\mathrm{acc}] - \Pr[\mathrm{rej}] > 0 \iff w \in L$ and $< 0 \iff w \notin L$.)

---

## Theorem 1

**Theorem 1.** *There exists an explicit `2PCA` $\mathcal{P}$ (using only fair $\frac{1}{2}$-coin flips) that recognizes $\mathtt{USQUARE} := \{a^{m^2} \mid m \ge 1\}$ with strict cutpoint $\frac{1}{2}$ (unbounded error), halts with probability $1$ on every input $a^n$ in expected time $O(n^2)$, and satisfies $0 \le c \le n$ on every step of every computation path.*

*(Since $\mathtt{USQUARE}$ is non-stochastic [Tur81] and thus not recognizable by any unbounded-error `2PFA`, this strictly separates unbounded-error `2PCA`s from unbounded-error `2PFA`s, as asked in `arXiv:1309.4767v2` `L352`.)*

---

## Exact Subroutines

All subroutines preserve the invariant that the head never exits $\{0, \dots, n+1\}$ and $c$ is never decremented from $0$. Whenever `HALT_FAIR` is called, $\mathcal{P}$ flips one fair coin and enters $s_a$ on Heads, $s_r$ on Tails (contributing $0$ to $\Pr[\mathrm{acc}] - \Pr[\mathrm{rej}]$).

### Subroutine 1: `SAMPLE_INV_I`
- **Precondition:** $h = 0$ (scanning $\cent$) and $c = i$ with $1 \le i \le n$.
- **Procedure:**
  1. Move right and decrement $c$: now $(h, c) = (1, i - 1)$. *(Invariant: $h + c = i$.)*
  2. While $h > 0$ (symbol $\neq \cent$) and $c > 0$ (status $= \pm$): flip a fair coin; on Heads set $(h, c) \leftarrow (h + 1, c - 1)$, on Tails set $(h, c) \leftarrow (h - 1, c + 1)$.
  3. If $h = 0$ (symbol $= \cent$): return $A = 0$.
  4. Otherwise ($c = 0$, so $h = i$): repeatedly move left while incrementing $c$ until scanning $\cent$ ($h = 0$), then return $A = 1$.

**Lemma 1.** *For every $1 \le i \le n$, `SAMPLE_INV_I` stays within $0 \le h \le i \le n$ and $0 \le c \le i$, terminates with probability $1$ in at most $2i$ expected steps, restores $(h, c) = (0, i)$, and outputs $A = 1$ with exact probability $\frac{1}{i}$.*

*Proof.* Throughout step 2, every move changes $(h, c)$ by $(+1, -1)$ or $(-1, +1)$, maintaining $h + c = i$ and $0 \le h, c \le i \le n$ (stopping before $h$ or $c$ can go outside $[0, i]$). Thus step 2 is a simple symmetric random walk of $h$ on $\{0, 1, \dots, i\}$ starting at $h = 1$ with absorbing boundaries $0$ and $i$. (For $i = 1$, $c = 0$ immediately, so step 2 takes $0$ steps and returns $A = 1$ with probability $1 = \frac{1}{1}$ after $1$ left step restoring $(0, 1)$.) For $i \ge 2$, by the standard gambler's ruin identity on $\{0, 1, \dots, i\}$, the walk terminates with probability $1$, hits $i$ before $0$ with exact probability $\frac{1}{i}$, and takes expected time $1 \cdot (i - 1) = i - 1$. In step 4, the invariant $h + c = i$ forces $c = i$ upon reaching $h = 0$ (taking $i$ steps); in step 3, $h = 0$ already implies $c = i$ ($0$ extra steps). Total expected steps: $1 + (i - 1) + \frac{1}{i} \cdot i = i + 1 \le 2i$. $\square$

### Subroutine 2: `SAMPLE_INV_N`
- **Precondition:** $h = 0$ (scanning $\cent$), $c = i$ ($1 \le i \le n$), and $n \ge 1$.
- **Procedure:** Leave $c$ unchanged throughout.
  1. Move right twice to $h = 2$. If scanning $\$$ (i.e., $n = 1$), move left twice to $\cent$ and return $B = 1$.
  2. Loop (invariant $2 \le h \le n$): flip a fair coin.
     - **Heads:** move right ($h \leftarrow h + 1$). If scanning $\$$ ($h = n + 1$), walk left to $\cent$ ($h = 0$) and return $B = 1$.
     - **Tails:** move left ($h \leftarrow h - 1$), then peek left by moving left one more cell ($h - 2$). If scanning $\cent$ (meaning $h$ had reached $1$, and we are now at $h = 0$), return $B = 0$. Otherwise ($h - 2 \ge 1$, so $h \ge 3$), move right once to restore the head to $h - 1 \ge 2$ and continue the loop.

**Lemma 2.** *For every $n \ge 1$, `SAMPLE_INV_N` leaves $c = i$ untouched, stays within $0 \le h \le n + 1$, terminates with probability $1$ in at most $4n$ expected steps, restores $h = 0$, and outputs $B = 1$ with exact probability $\frac{1}{n}$.*

*Proof.* For $n = 1$, step 1 scans $\$$ at $h = 2$, walks back in $2$ steps ($4$ total), and returns $B = 1$ with probability $1 = \frac{1}{1}$. For $n \ge 2$, each loop iteration transitions from position $h \in \{2, \dots, n\}$ to $h + 1$ with probability $\frac{1}{2}$ (taking $1$ step, absorbing at $n + 1$ with $B = 1$) or to $h - 1$ with probability $\frac{1}{2}$ (taking $2$ steps if $h - 1 = 1$, absorbing at $h = 0$ with $B = 0$; or $3$ steps if $h - 1 \ge 2$). This is a simple symmetric random walk on $\{1, 2, \dots, n + 1\}$ starting at $2$, so by gambler's ruin it absorbs with probability $1$, hits $n + 1$ before $1$ with exact probability $\frac{2 - 1}{(n + 1) - 1} = \frac{1}{n}$, and runs for expected $1 \cdot (n - 1) = n - 1$ iterations. Each iteration takes at most $2$ expected steps ($\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 3 = 2$, or $\frac{3}{2}$ on the step hitting $1$), plus the initial $2$ steps and return walk of length $n + 1$ when $B = 1$ (expected $\frac{n+1}{n} \le 2$), so total expected steps $\le 2 + 2(n - 1) + 2 = 2n + 2 \le 4n$. $\square$

### Subroutine 3: `CHECK_ADVANCE`
- **Precondition:** $h = 0$ (scanning $\cent$) and $c = i$ with $1 \le i \le n$.
- **Procedure:**
  1. Walk right while decrementing $c$ until $c = 0$ (arriving at $h = i$, $c = 0$, scanning $a$).
  2. Move right once to peek at cell $i + 1$:
     - If scanning $\$$ (meaning $i = n$): walk left to $\cent$ ($h = 0, c = 0$) and return `DONE`.
     - If scanning $a$ (meaning $i < n$): move left while incrementing $c$ until scanning $\cent$ ($h = 0, c = i + 1$), and return `CONT`.

Clearly `CHECK_ADVANCE` is deterministic, takes at most $2i + 2 \le 2n + 2$ steps, maintains $0 \le c \le i + 1 \le n$ (since $i + 1$ is only written when $i < n$), and distinguishes $i = n$ from $i < n$ exactly.

---

## Full Machine $\mathcal{P}$ on Input $\cent a^n \$$

1. **Initialization ($n = 0$ check and parity $n \bmod 2$):**
   Move right from $\cent$ to $h = 1$. If scanning $\$$ ($n = 0$), immediately enter $s_r$ (reject). Otherwise ($n \ge 1$), walk right to $\$$ toggling a $1$-bit parity flag `par` on every $a$, then walk left back to $\cent$. Set `sgn := +1` if $n$ is even (`par = 0`), or `sgn := -1` if $n$ is odd (`par = 1`). Thus `sgn` $= (-1)^n$.

2. **Random branch choice:** Flip one fair coin.
   - **Branch 0 (probability $\frac{1}{2}$):** Increment $c$ from $0$ to $1$ ($i = 1$). Repeat:
     - Flip two fair coins to select $D \in \{1, 2, 3, 4\}$ uniformly:
       - $D = 1$: call `SAMPLE_INV_I` four times (obtaining $A_1, A_2, A_3, A_4$). If $A_1 A_2 A_3 A_4 = 1$, flip `sgn := -sgn`; otherwise call `HALT_FAIR`.
       - $D = 2$: call `SAMPLE_INV_N` two times (obtaining $B_1, B_2$). If $B_1 B_2 = 1$, flip `sgn := -sgn`; otherwise call `HALT_FAIR`.
       - $D \in \{3, 4\}$: call `SAMPLE_INV_I` twice ($A_1, A_2$) and `SAMPLE_INV_N` once ($B_1$). If $A_1 A_2 B_1 = 1$, keep `sgn`; otherwise call `HALT_FAIR`.
     - Call `CHECK_ADVANCE`. If `DONE`, halt in $s_a$ if `sgn = -1`, or in $s_r$ if `sgn = +1`. If `CONT`, continue with $i \leftarrow i + 1$.

   - **Branch 1 (probability $\frac{1}{2}$):** Flip one fair coin; if Tails, call `HALT_FAIR`. Otherwise increment $c$ from $0$ to $1$ ($i = 1$). Repeat:
     - Flip two fair coins to select $D \in \{1, 2, 3, 4\}$ uniformly; if $D \neq 1$, call `HALT_FAIR`.
     - Call `SAMPLE_INV_I` four times ($A_1, A_2, A_3, A_4$) and `SAMPLE_INV_N` twice ($B_1, B_2$). If all six equal $1$, continue; otherwise call `HALT_FAIR`.
     - Call `CHECK_ADVANCE`. If `DONE`, enter $s_a$ (accept). If `CONT`, continue with $i \leftarrow i + 1$.

*(Note: Branch 0 requires storing only the 1-bit `sgn`, a 2-bit counter of remaining calls in the current case, and the phase state — a fixed finite number of classical states independent of $n$!)*

---

## Proof of Theorem 1

### 1. Counter bound, probability-1 halting, and expected time
For $n = 0$, $\mathcal{P}$ rejects deterministically in $1$ step with $c = 0$. For $n \ge 1$, the initialization pass takes $2n + 2$ steps with $c = 0$. Each iteration $i \in \{1, \dots, n\}$ of either branch makes at most $4$ calls to `SAMPLE_INV_I` (expected $\le 8i \le 8n$ steps), at most $2$ calls to `SAMPLE_INV_N` (expected $\le 8n$ steps), one call to `CHECK_ADVANCE` ($\le 2n + 2$ steps), and $O(1)$ coin flips. By Lemmas 1–2 and linearity of expectation, every path maintains $0 \le c \le n$ and never exits $\{0, \dots, n+1\}$, the machine halts with probability $1$, and the total expected runtime is $O(n^2)$.

### 2. Exact acceptance probability
For $n = 0$, $\Pr[\mathcal{P} \text{ accepts } \varepsilon] = 0 < \frac{1}{2}$, matching $\varepsilon \notin \mathtt{USQUARE}$.

Now fix $n \ge 1$. For any computation subtree $T$, let $\Delta(T) := \Pr[T \text{ reaches } s_a] - \Pr[T \text{ reaches } s_r]$. Note that `HALT_FAIR` contributes $\Delta = 0$.

- **Branch 0:** By Lemmas 1–2, all calls in iteration $i$ are mutually independent given $(h, c) = (0, i)$, with $\Pr[A_1 A_2 A_3 A_4 = 1] = i^{-4}$, $\Pr[B_1 B_2 = 1] = n^{-2}$, and $\Pr[A_1 A_2 B_1 = 1] = i^{-2} n^{-1}$. Let $M_i(s)$ be the value of $\Delta$ for executing iterations $i, i+1, \dots, n$ starting with sign $s \in \{+1, -1\}$. By backward induction on $i$:
  - After iteration $n$ completes with sign $s$, the halting rule accepts iff $s = -1$, contributing $-s$.
  - Given sign $s$ at the start of iteration $i$,
    $$M_i(s) = \frac{1}{4} \cdot \frac{1}{i^4} M_{i+1}(-s) + \frac{1}{4} \cdot \frac{1}{n^2} M_{i+1}(-s) + \frac{1}{2} \cdot \frac{1}{i^2 n} M_{i+1}(s).$$
    By induction $M_{i+1}(-s) = -M_{i+1}(s)$, so
    $$M_i(s) = \left(-\frac{1}{4i^4} - \frac{1}{4n^2} + \frac{1}{2i^2 n}\right) M_{i+1}(s) = -\frac{1}{4}\left(\frac{1}{i^2} - \frac{1}{n}\right)^2 M_{i+1}(s) = -\frac{(n - i^2)^2}{4 i^4 n^2} M_{i+1}(s).$$
  Since Branch 0 begins with $s = (-1)^n$ and terminates with multiplier $-s$,
  $$\Delta(\text{Branch } 0) = M_1\big((-1)^n\big) = -(-1)^n \prod_{i=1}^n \left(-\frac{(n - i^2)^2}{4 i^4 n^2}\right) = -\frac{\prod_{i=1}^n (n - i^2)^2}{4^n (n!)^4 n^{2n}}.$$

- **Branch 1:** The initial coin passes with probability $\frac{1}{2}$ (otherwise `HALT_FAIR` contributes $0$). Iteration $i$ continues with independent probability $\frac{1}{4} \cdot \frac{1}{i^4} \cdot \frac{1}{n^2}$ (otherwise `HALT_FAIR` contributes $0$), and completing iteration $n$ accepts (contributing $+1$). Hence
  $$\Delta(\text{Branch } 1) = +\frac{1}{2} \cdot \prod_{i=1}^n \frac{1}{4 i^4 n^2} = +\frac{1/2}{4^n (n!)^4 n^{2n}}.$$

- **Combined result:** Averaging Branch 0 and Branch 1 with probability $\frac{1}{2}$ each,
  $$\Delta(\mathcal{P}, a^n) = \frac{1}{2}\big(\Delta(\text{Branch } 0) + \Delta(\text{Branch } 1)\big) = \frac{1}{2 \cdot 4^n (n!)^4 n^{2n}}\left(\frac{1}{2} - \prod_{i=1}^n (n - i^2)^2\right).$$
  Since $\mathcal{P}$ halts with probability $1$, $\Pr[\mathcal{P} \text{ accepts } a^n] = \frac{1}{2} + \frac{1}{2}\Delta(\mathcal{P}, a^n)$, giving
  $$\Pr[\mathcal{P} \text{ accepts } a^n] = \frac{1}{2} + \frac{1}{4 \cdot 4^n (n!)^4 n^{2n}}\left(\frac{1}{2} - \prod_{i=1}^n (n - i^2)^2\right).$$

- **Membership equivalence:**
  - If $a^n \in \mathtt{USQUARE}$, then $n = m^2$ for some integer $m \ge 1$. Since $1 \le m \le m^2 = n$, the factor $i = m$ vanishes, so $\prod_{i=1}^n (n - i^2)^2 = 0 < \frac{1}{2}$, hence $\Pr[\mathcal{P} \text{ accepts } a^n] > \frac{1}{2}$.
  - If $a^n \notin \mathtt{USQUARE}$ with $n \ge 1$, then $n - i^2$ is a nonzero integer for every $i \in \{1, \dots, n\}$, so $(n - i^2)^2 \ge 1$ for every $i$, giving $\prod_{i=1}^n (n - i^2)^2 \ge 1 > \frac{1}{2}$, hence $\Pr[\mathcal{P} \text{ accepts } a^n] < \frac{1}{2}$.

Thus $\mathcal{P}$ recognizes $\mathtt{USQUARE}$ with strict cutpoint $\frac{1}{2}$ (unbounded error). $\square$

---

## Remark (Higher Powers and Polynomials)
Replacing the pair of calls to `SAMPLE_INV_I` (representing $p_i = i^{-2}$) by $d$ independent calls gives $p_i = i^{-d}$, so the exact same fair-coin `2PCA` recognizes $\{a^{m^d} \mid m \ge 1\}$ with strict cutpoint $\frac{1}{2}$ for every fixed integer $d \ge 2$ in expected time $O(n^2)$ and counter bound $0 \le c \le n$.
