# Proof: Uncomputable (and Irrational) Speed and Entropy of a Two-Tape Turing Machine

**Settlement of Jeandel (`arXiv:1302.1170v1`, §Open Problems, L1056–1061; *STACS 2014*, LIPIcs 25:421–432, p. 432).**

## Main Theorem

**Theorem 1.** There exists an explicit total deterministic two-tape Turing machine $M$ (with a single common finite tape alphabet $\Sigma$ and finite state set $Q_M$) whose maximum speed $S(M)$ and topological entropy $H(M)$ are **both right-c.e. ($\Pi^0_1$), uncomputable, and hence irrational** (and in fact Turing-equivalent to the halting problem $0'$).

Specifically, let $U_0 = (Q_U, \Gamma, 0, q_{\mathrm{init}}, q_{\mathrm{halt}}, \delta_U)$ be a fixed total deterministic semi-infinite-tape one-tape Turing machine with finite alphabet $\Gamma \supseteq \{0, 1\}$ (padded with dummy unused symbols if desired so $|\Gamma| = 2^k$ and $b := 7 + k \in \mathbb{Z}_{\ge 8}$), blank symbol $0$, distinct initial and halting states $q_{\mathrm{init}} \neq q_{\mathrm{halt}}$ ($\delta_U(q_{\mathrm{halt}}, s) = (q_{\mathrm{halt}}, s, 0)$ for all $s \in \Gamma$), tape cells $1, 2, 3, \dots$ (head starting at cell $1$, clamping at cell $1$ if a transition specifies move $-1$ from cell $1$), whose halting set
$$K := \{e \ge 1 : U_0(1^e) \text{ halts}\}$$
is computably enumerable and undecidable (with $K \equiv_T 0'$, e.g. $K = \{e \ge 1 : \varphi_e(e) \downarrow\}$). Let $t_e \ge 1$ denote the exact first step at which $U_0(1^e)$ enters $q_{\mathrm{halt}}$ (for $e \in K$), and define
$$\alpha := \sum_{e \in K} 4^{-e} \in [0, 1/3].$$
Then for the machine $M$ constructed in §1 (with alphabet $\Sigma := \{0, 1\}^7 \times \Gamma$, $|\Sigma| = 2^b$, and fixed integer parameter $B := 512$):
1. **Speed:**
   $$S(M) = \frac{B}{B + \beta_0 + 12\alpha} \in \left(\tfrac{1}{2}, 1\right),$$
   where $\beta_0 := \sum_{m=0}^{\infty} 2^{-(m+1)} w(m) \in (0, 384]$ is a computable real number (explicitly defined in §2). This exact formula holds for $S^{\mathrm{sum}}(M)$, $S^{\max}(M)$, $S^{(2)}(M)$, and $S^{\mathrm{union}}(M)$; moreover $S^{\mathrm{avg}}(M) = S(M)/2$ and $S^{\mathrm{pairs}}(M) = \frac{B + 2}{B + \beta_0 + 12\alpha}$. Every one of these quantities is right-c.e., uncomputable (with Turing degree $\equiv_T 0'$), and hence irrational.
2. **Entropy:** In base $2$ (bits per step),
   $$H_2(M) = b \, S(M) = \frac{b B}{B + \beta_0 + 12\alpha} \in \left(\tfrac{b}{2}, b\right),$$
   and in natural logarithms (nats per step), $H_e(M) = (b \ln 2)\, S(M)$. Both are right-c.e., uncomputable (with Turing degree $\equiv_T 0'$), and hence irrational.

> **Remark (simultaneous settlement of both primary formulations).** The `arXiv:1302.1170v1` Open Problems ask for an example where the speed is not a rational number and the entropy is not a computable real number; the *STACS 2014* version of record asks for an example where neither the speed nor the entropy is a computable number. Since every rational number is computable, Theorem 1 settles both formulations simultaneously with a single machine $M$.

---

## 1. Construction of the Two-Tape Turing Machine $M$

### 1.1 Alphabet, Tracks, and Padding Convention

Set $\Sigma := \{0, 1\}^7 \times \Gamma$, representing eight tracks $(D, C, M, Q, E, T, H, S)$ on each cell of Tape 1 (and arbitrary symbols of $\Sigma$ on Tape 2), with $|\Sigma| = 128|\Gamma| = 2^b$ ($b = 7 + k \ge 8$). Define:
- `clean(x)` $\iff x_D = x_M = x_Q = x_E = x_T = x_H = x_S = 0$ (where $0$ is the blank of $\Gamma$ for track $S$; track $C \in \{0, 1\}$ is unrestricted).
- `sentinel` $\$ := (1, 0, 0, 0, 0, 0, 0, 0)$ (i.e., $D = 1$ and all other seven tracks $0$).
- `clear_work(x)` $:= (x_D, x_C, 0, 0, 0, 0, 0, 0)$ (clears $M, Q, E, T, H, S$ while preserving $D, C$).

We specify $M$ via a finite set of **macro-states** (grouped into `dead`, `data`, `tick`, `sim`, `pause`, `clean`) with a total deterministic macro-transition function $\delta^{\mathrm{mac}}(q, x_1, x_2) = (q', y_1, y_2, v_1, v_2)$. To obtain the actual total deterministic machine $M$:
- The `data` macro-states $q_{\mathrm{data}, 0}, \dots, q_{\mathrm{data}, B-1}$ execute **unpadded** (1 real step per macro-step).
- Every non-`data` macro-state $q$ expands to 4 real states $(q, 0), (q, 1), (q, 2), (q, 3)$: for $p \in \{0, 1, 2\}$, $(q, p)$ ignores the tape, writes back $(x_1, x_2)$, outputs $(v_1, v_2) = (0, 0)$, and moves to $(q, p+1)$; state $(q, 3)$ executes $\delta^{\mathrm{mac}}(q, x_1, x_2)$ and moves to $q_{\mathrm{data}, 0}$ if $q' = q_{\mathrm{data}, 0}$, or to $(q', 0)$ otherwise.

Thus **every non-`data` macro-step takes exactly $4$ real steps**, leaves Tape 2 completely untouched ($v_2 = 0$), and moves the Tape 1 head by at most $1$ cell ($v_1 \in \{-1, 0, 1\}$). Any unspecified error condition below transitions to the absorbing macro-state `dead`, which preserves both symbols and outputs $(v_1, v_2) = (0, 0)$ forever.

### 1.2 Macro-Transitions (One "Tick")

A standard tick begins in state $q_{\mathrm{data}, 0}$ with Tape 1 at cell $0$ holding $\$$, cells $1, 2, \dots$ representing a nonnegative integer $j - 1$ in LSB-first binary on track $C$ (with `clean` holding on all cells reached), and Tape 2 at an arbitrary cell.

1. **`data` ($B$ real steps, unpadded):**
   For $0 \le j \le B - 1$, $q_{\mathrm{data}, j}$ preserves both symbols, outputs $(v_1, v_2) = (0, +1)$, and moves to $q_{\mathrm{data}, j+1}$ (for $j < B - 1$) or to `tick_start` (for $j = B - 1$).

2. **`tick` (increment binary counter $C$ and mark position $m + 1$):**
   Let $m := v_2(j) \ge 0$ (the $2$-adic valuation of $j$), so cells $1, \dots, m$ have $C = 1$ and cell $m + 1$ has $C = 0$.
   - `tick_start`: verify `x_1 = $` (else `dead`); move $+1$ to `tick_R`.
   - `tick_R`: verify `clean(x_1)` (else `dead`). If $C = 1$, write $C := 0$ and move $+1$ staying in `tick_R`. If $C = 0$, write $C := 1, M := 1$ and move $-1$ to `tick_L`.
   - `tick_L`: while $D = 0$, move $-1$ staying in `tick_L`. When $D = 1$, verify `x_1 = $` (else `dead`) and move $+1$ to `copy_step_R` (entering Sub-phase 3a `copy_m`).
   - Exact macro-steps: $2(m + 1) + 1 = 2m + 3$. Real steps: $8m + 12$.
   - Postcondition: head at cell $1$; cell $0$ holds $\$$; cells $1, \dots, m$ have `clean` with $C = 0$; cell $m + 1$ has $C = 1, M = 1$ and $D = Q = E = T = H = S = 0$. (Cells $> m + 1$ and $< 0$ are never accessed during this tick.)

3. **`sim` (decode $m = 2^e(2t - 1)$ and simulate $U_0(1^e)$ for exactly $t$ steps inside $[1, m+1]$):**
   All rightward scans in `sim` enter `dead` if $D = 1$, and terminate at $M = 1$ (never moving right past $M = 1$). All leftward scans terminate at $D = 1$ (never moving left past $D = 1$).
   - **Sub-phase 3a (`copy_m`):** Starting at cell $1$, move $+1$ setting $Q := 1$ until $M = 1$ (leaving $Q = 0$ at cell $m + 1$); return $-1$ to $D = 1$, then move $+1$ to cell $1$. Result: $Q = 1^m$ on $[1, m]$.
   - **Sub-phase 3b (`extract_e_t`):** Repeat with state flags $(\text{did\_halve}, \text{seen\_any}, \text{parity})$, initially $(0, 0, 0)$:
     - Scan $+1$ from cell $1$ to $M = 1$, setting `seen_any := 1` and flipping `parity` on each $Q = 1$.
     - At $M = 1$: if `seen_any = 0` ($m = 0$), go to `clean_seek0` (moving $-1$). If `parity = 1` and `did_halve = 0` ($m$ is odd), go to `clean_seek0`. If `parity = 1` and `did_halve = 1`, return $-1$ to $D = 1$ and enter `build_T`. If `parity = 0` and `seen_any = 1`, set `did_halve := 1` and sweep $-1$ to $D = 1$ erasing every second $Q = 1$ (keeping the rightmost, second-from-right erased, etc.; require `parity = 0` at $D = 1$, else `dead`), then append two $1$s to track $E$ (walking $+1$ from cell $1$ past $E = 1$, writing $E := 1$ on two consecutive cells with $E = 0, M = 0$, else `dead`), return $-1$ to $D = 1$, move $+1$ to cell $1$, and repeat.
     - For even $m \ge 2$, write uniquely $m = 2^e(2t - 1)$ with integers $e, t \ge 1$. Note that $2e \le 2^e \le m$ (since $2e \le 2^e$ for all $e \ge 1$) and $2t \le 4t - 2 = 2(2t - 1) \le 2^e(2t - 1) = m$, so both $L := m + 1 - 2e \ge 1$ and $1 + t \le m$ hold unconditionally. Upon entering `build_T`, $E = 1^{2e}$ on $[1, 2e]$ and $Q$ contains exactly $2t - 1$ ones in $[1, m]$.
   - **Sub-phase 3c (`build_T`):** Repeatedly scan $+1$ from cell $1$ to find the first $Q = 1$, erase it, and flip `parity` (initially $0$). On odd `parity` (1st, 3rd, $\dots$, $(2t-1)$-th one — exactly $t$ times), return to $D = 1$, append one $1$ to track $T$ (first $T = 0$ cell with $M = 0$, else `dead`), and return to $D = 1$. On even `parity`, simply return to $D = 1$. When a scan hits $M = 1$ with no $Q = 1$ remaining, verify `parity = 1` (else `dead`), return to $D = 1$, and enter `init_U0`. Result: $Q = 0^{m+1}$, $T = 1^t$ on $[1, t]$ ($t \le m/2 < m+1$).
   - **Sub-phase 3d (`init_U0`):** Leaving $E = 1^{2e}$ intact, temporarily mark processed cells of $E$ using track $Q$: repeatedly scan $+1$ from cell $1$ skipping $Q = 1$ until hitting either $E = 0$ or $M = 1$ (stop, verify `parity = 0`, else `dead`), or an unmarked $E = 1$ (mark $Q := 1$, flip `parity`; on odd `parity` — exactly $e$ times — return to $D = 1$, append one $1$ to track $S$ at the first cell with $S = 0, M = 0$, else `dead`, and return to $D = 1$; on even `parity`, return to $D = 1$). Then sweep $-1$ to $D = 1$ clearing $Q := 0$, step $+1$ to cell $1$, write $H := 1$, and step $-1$ to $D = 1$. Result: $E = 1^{2e}$, $T = 1^t$, $Q = 0^{m+1}$, $S = 1^e$ on $[1, e]$ (and $0$ on $[e+1, m+1]$), $H = 1$ at cell $1$.
   - **Sub-phase 3e (`run_U0`):** Maintain state $(q_u, \mathrm{eh}) \in Q_U \times \{0, 1\}$, initially $(q_{\mathrm{init}}, 0)$. Repeat:
     - Walk $+1$ from cell $1$ skipping $T = 1$ (if $M = 1$ with $T = 1$, `dead`), step $-1$ (`dead` if $D = 1$), erase $T := 0$, and step $-1$: set $\mathrm{is\_last} := 1$ if $D = 1$, else $\mathrm{is\_last} := 0$ and walk $-1$ to $D = 1$.
     - If $q_u = q_{\mathrm{halt}}$, set $\mathrm{eh} := 1$ and skip the simulation step (going straight to `fin_clear_R` if $\mathrm{is\_last} = 1$, or back to the loop if $\mathrm{is\_last} = 0$).
     - Otherwise, walk $+1$ from cell $1$ to the unique cell with $H = 1$ (`dead` if $M = 1$ before $H = 1$), read $s = S$, compute $(q', s', d) = \delta_U(q_u, s)$, write $S := s'$, update $q_u := q'$, and move the $H = 1$ marker by $d \in \{-1, 0, +1\}$ (if $d = +1$ and moving into $M = 1$, `dead`; if $d = -1$ and moving into $D = 1$, clamp by stepping $+1$ back to cell $1$ and restoring $H := 1$). Note that after at most $t - 1$ steps from cell $1$, the head is at position $\le t \le m/2$, so moving $+1$ lands at position $\le t + 1 \le m < m + 1$, strictly before $M = 1$.
     - If $\mathrm{is\_last} = 1$, set $\mathrm{hit} := 1$ iff $q_u = q_{\mathrm{halt}}$ and $\mathrm{eh} = 0$, return to $D = 1$, and enter `fin_clear_R`.
     - Because $q_{\mathrm{init}} \neq q_{\mathrm{halt}}$, we have $\mathrm{hit} = 1 \iff e \in K \text{ and } t = t_e$.
   - **Sub-phase 3f (`finish_sim`):** Sweep $+1$ from cell $1$ to $M = 1$ clearing $Q, T, H, S := 0$ (preserving $E, M, C$), then sweep $-1$ to $D = 1$.
     - If $\mathrm{hit} = 0$: at $D = 1$ (cell $0$), stay at cell $0$ ($v_1 = 0$) and execute one idle macro-step `hit0_pad` (verifying `x_1 = $`, else `dead`), then move $+1$ to `clean_R` at cell $1$.
     - If $\mathrm{hit} = 1$: at $D = 1$ (cell $0$), move $+1$ ($v_1 = +1$) to cell $1$ entering `fin_goto_pause`; walk $+1$ skipping $E = 1$ (`dead` if $M = 1$ with $E = 1$) until the first cell with $E = 0$, which is cell $2e + 1$ (note $2e + 1 = m + 1$ with $M = 1$ when $L = 1$); write $T := 1$ (preserving $M$) and enter `pause_init_R` **at cell $2e + 1$**.

4. **`pause` (exact $3 \cdot 2^L$ macro-steps / $12 \cdot 2^L$ real steps when $\mathrm{hit} = 1$, with $L = m + 1 - 2e \ge 1$):**
   Operating solely on $[2e+1, m+1]$ (where $T = 1$ marks the left endpoint $2e+1$, $M = 1$ marks the right endpoint $m+1$ — both hold on cell $m+1$ if $L = 1$ — and $Q = 0^L$, $D = E = H = S = 0$; any violation enters `dead`):
   - `pause_init_R`: require $Q = 0$; if $M = 1$ stay and enter `pause_inc`, else move $+1$ staying in `pause_init_R`.
   - `pause_inc`: if $Q = 0$, write $Q := 1$ and (if $M = 1$ stay in `pause_inc`, else move $+1$ to `pause_ret`). If $Q = 1$, write $Q := 0$ and (if $T = 1$ stay and enter `pause_done0`, else move $-1$ staying in `pause_inc`).
   - `pause_ret`: if $M = 1$ stay and enter `pause_inc`, else move $+1$ staying in `pause_ret`.
   - `pause_done0` $\to$ `pause_done1` $\to$ `pause_done2` $\to$ `clean_R`: 3 in-place idle macro-steps at cell $2e + 1$.

5. **`clean` (restore clean Tape 1 and return to $q_{\mathrm{data}, 0}$):**
   - `clean_seek0` (entered only for $m = 0$ or odd $m$): move $-1$ to $D = 1$, then move $+1$ to `clean_R`.
   - `clean_R`: verify $D = 0$ (else `dead`), apply `clear_work` ($M, Q, E, T, H, S := 0$, preserving $C$). If $M = 1$ (before clearing), move $-1$ to `clean_L`; else move $+1$ staying in `clean_R`.
   - `clean_L`: while $D = 0$, apply `clear_work` and move $-1$. When $D = 1$, verify `x_1 = $` (else `dead`) and transition (staying at cell $0$, $v_1 = v_2 = 0$) to $q_{\mathrm{data}, 0}$.

---

## 2. Exact Timing, Cancellation, and Parameter Choice

**Lemma 1 (Exact pause cancellation).** For every integer $L \ge 1$, starting `pause_init_R` at cell $0$ of $[0, L-1]$ with $T = 1$ at $0$, $M = 1$ at $L-1$, and $Q = 0^L$ (and $D = E = H = S = 0$) terminates at `clean_R` at cell $0$ with $Q = 0^L$ in **exactly $3 \cdot 2^L$ macro-steps**, i.e., **exactly $12 \cdot 2^L$ real steps**.

*Proof.* Label cells $0, \dots, L-1$ from MSB ($0$, marked $T = 1$) to LSB ($L - 1$, marked $M = 1$), storing an $L$-bit unsigned integer $y = \sum_{i=0}^{L-1} Q[i]\, 2^{L-1-i} \in \{0, \dots, 2^L - 1\}$.
- `pause_init_R` walks $0 \to L - 1$ verifying $Q = 0$ and enters `pause_inc` at cell $L - 1$ in exactly **$L$** macro-steps.
- For each $y \in \{0, 1, \dots, 2^L - 2\}$, write $k := v_2(y + 1) \in \{0, \dots, L - 1\}$. At the start of incrementing $y$ to $y + 1$, the head is at $L - 1$ in `pause_inc`, with $Q[L-1-i] = 1$ for $0 \le i < k$ and $Q[L-1-k] = 0$.
  - If $k = 0$: `pause_inc` flips $Q[L-1]: 0 \to 1$ and stays at $L - 1$ in `pause_inc` ($1 = 2k + 1$ macro-step).
  - If $k \ge 1$: `pause_inc` moves left $k$ times flipping $1 \to 0$ ($k$ macro-steps), flips $Q[L-1-k]: 0 \to 1$ and moves right to $L - k$ entering `pause_ret` ($1$ macro-step), and `pause_ret` moves right $k - 1$ times to $L - 1$ plus $1$ step at $L - 1$ re-entering `pause_inc` ($k$ macro-steps): total $2k + 1$ macro-steps.
- For $y = 2^L - 1$ (all $Q[i] = 1$), `pause_inc` flips all $L$ bits $1 \to 0$ moving from $L - 1$ to $0$, sees $T = 1$ at $0$, and enters `pause_done0` at $0$ in exactly **$L$** macro-steps.
- `pause_done0` $\to$ `pause_done1` $\to$ `pause_done2` $\to$ `clean_R` takes **$3$** macro-steps at cell $0$.

Using the standard identity $\sum_{j=1}^{2^L - 1} v_2(j) = \sum_{r=1}^{L-1} \lfloor (2^L - 1)/2^r \rfloor = \sum_{r=1}^{L-1} (2^{L-r} - 1) = 2^L - L - 1$, the total macro-step count is:
$$L + \sum_{j=1}^{2^L - 1} (2v_2(j) + 1) + L + 3 = 2L + 2(2^L - L - 1) + (2^L - 1) + 3 = 3 \cdot 2^L.$$
Multiplying by $4$ real steps per macro-step gives $12 \cdot 2^L$ real steps identically (including $L = 1$: $1 + 1 + 1 + 3 = 6 = 3 \cdot 2^1$ macro-steps, $24 = 12 \cdot 2^1$ real steps). $\square$

**Lemma 2 (Non-pause time $w(m)$, polynomial bound, and exact tick duration).**
For each $m \ge 0$, define $w(m) \in \mathbb{Z}_{>0}$ to be the exact number of real steps spent in `tick + sim + clean` on a good tick with $v_2(j) = m$, excluding `pause` (equivalently, the real-step count when `fin_clear_L` always takes `hit0_pad -> clean_R`). Define
$$P(m) := \begin{cases} 12 \cdot 2^{m + 1 - 2e} & \text{if } m = 2^e(2t - 1) \text{ with } e \in K \text{ and } t = t_e, \\ 0 & \text{otherwise.} \end{cases}$$
Then:
1. Every good tick with parameter $m$ has exact total duration $B + w(m) + P(m)$ real steps (with exact $B$ `data` steps and $w(m) + P(m)$ non-`data` steps), leaves cell $0$ as $\$$, clears $M, Q, E, T, H, S$ on $[1, m+1]$, increments $C[1..m+1]$ from $1^m 0$ to $0^m 1$, never accesses cells outside $[0, m+1]$, and returns to $q_{\mathrm{data}, 0}$ at cell $0$.
2. Notice the exact alignment in `finish_sim` + `clean_R`: when $\mathrm{hit} = 0$, `hit0_pad` ($1$) + `clean_R` ($m+1$) = $m + 2$ macro-steps; when $\mathrm{hit} = 1$, `fin_goto_pause` ($2e+1$) + `clean_R` ($m + 1 - 2e$) = $m + 2$ macro-steps identically. Hence the total duration really equals $B + w(m) + P(m)$ with zero residual term.
3. For every $m \ge 0$, $w(m)$ is computable from $m$ (by simulating the deterministic macro-transitions on $1^m 0$ with `pause` omitted) and satisfies
   $$8m + 12 \le w(m) \le 64(m + 1)^2.$$
4. Therefore $\beta_0 := \sum_{m=0}^{\infty} 2^{-(m+1)} w(m)$ satisfies $0 < \beta_0 \le 64 \sum_{k=1}^{\infty} k^2 2^{-k} = 64 \cdot 6 = 384$, and **$\beta_0$ is a computable real number**.
5. For the pause series,
   $$\sum_{m=0}^{\infty} 2^{-(m+1)} P(m) = \sum_{e \in K} 2^{-(m_e + 1)} \cdot 12 \cdot 2^{m_e + 1 - 2e} = 12 \sum_{e \in K} 4^{-e} = 12\alpha \in [0, 4],$$
   where $m_e := 2^e(2t_e - 1)$ are pairwise distinct even integers $\ge 2$ (by unique factorization $m = 2^e(2t - 1)$).

*Proof of (3) and (4).* Let $s := m + 1 \ge 1$. The lower bound $w(m) \ge 4(2s + 1) = 8m + 12$ comes from `tick` alone. For the upper bound (in macro-steps):
- `tick`: $2s + 1$; `copy_m`: $2s$.
- If $m = 0$ ($s = 1$): `extract_e_t` (1, stepping $1 \to 0$) + `clean_seek0` (1, at $0 \to 1$) + `clean_R` (1, $1 \to 0$) + `clean_L` (1, at $0$) = $4$, total $9$ macro-steps ($36$ real steps $\le 64 \cdot 1^2$).
- If $m$ is odd ($s \ge 2$): `extract_e_t` ($s$, stepping $m+1 \to m$) + `clean_seek0` ($s$, stepping $m \to 0 \to 1$) + `clean_R` ($s$, stepping $m+1 \to m$) + `clean_L` ($s$, stepping $m \to 0$) = $4s$, total $8s + 1 \le 12s^2$ ($48s^2 \le 64s^2$).
- If $m = 2^e(2t - 1)$ is even ($s \ge 3$, so $1 \le e \le (s-1)/2$ and $1 \le t \le (s-1)/2$):
  - `extract_e_t`: $e$ halving rounds each taking $\le s + s + 2e + 2e \le 4s$ macro-steps, plus the final scan and return ($2s$), giving $\le 4es + 2s \le 2s^2$.
  - `build_T`: $t$ odd-parity copies ($\le 4s$ each), $t - 1$ even-parity skips ($\le 2s$ each), plus final scan and return ($2s$), giving $\le 6ts \le 3s^2$.
  - `init_U0`: $e$ odd-parity copies ($\le 6e < 3s$ each), $e$ even-parity skips ($\le 4e < 2s$ each), plus final scan, clearing $Q$, setting $H$, returning to $0$ ($\le 2s + 2$), giving $\le 5es + 2s + 2 \le 3s^2$ (since $s \ge 3$ and $2e \le s - 1$).
  - `run_U0`: $t$ iterations; iteration $i$ (with $k = t + 1 - i \le (s-1)/2$ ones left in $T$) takes $(k + 1) + 1 + 1 + \max(1, k - 1) \le s + 3$ macro-steps to decrement $T$ and return to $0$, plus at most $s + 2 + s = 2s + 2$ macro-steps to find $H$, execute $\delta_U$ (including optional clamp at cell $0$), and return to $0$ (fewer if $q_u = q_{\mathrm{halt}}$), giving at most $(3s + 5)t$ macro-steps total. For $s = 3$ ($t = 1$), $(3 \cdot 3 + 5)\cdot 1 = 14 \le 18 = 2s^2$; for $s \ge 5$, $3s + 5 \le 4s$ and $4st \le 2s(s - 1) < 2s^2$ (note $s$ is odd since $m$ is even). Thus `run_U0` uses at most $2s^2$ macro-steps for all $s \ge 3$.
  - `finish_sim` + `hit0_pad` + `clean`: `fin_clear_R` ($s$) + `fin_clear_L` ($s$) + `hit0_pad` ($1$) + `clean_R` ($s$) + `clean_L` ($s$) $= 4s + 1 \le 2s^2$ (since $s \ge 3$).
  - Sum: $(2s + 1) + 2s + 2s^2 + 3s^2 + 3s^2 + 2s^2 + 2s^2 = 12s^2 + 4s + 1 \le 14s^2$ (since $4s + 1 \le 2s^2$ for $s \ge 3$). Multiplying by $4$ gives $w(m) \le 56 s^2 \le 64(m + 1)^2$.

For (4), $\sum_{k=1}^{\infty} k^2 2^{-k} = 6$ (since for $|x| < 1$, $\sum_{k=1}^\infty k^2 x^k = \frac{x(1+x)}{(1-x)^3}$, giving $\frac{3/4}{1/8} = 6$ at $x = 1/2$), and the tail satisfies
$$\sum_{m = K_0 + 1}^{\infty} 2^{-(m+1)} w(m) \le 64 \sum_{k = K_0 + 2}^{\infty} k^2 2^{-k} = 64 \cdot \frac{(K_0 + 1)^2 + 4(K_0 + 1) + 6}{2^{K_0 + 1}} \xrightarrow{K_0 \to \infty} 0,$$
using the exact identity $\sum_{k=1}^{K} k^2 2^{K-k} = 6 \cdot 2^K - (K^2 + 4K + 6)$ (verified by induction: $K=1 \implies 1 = 12 - 11$; step $K \to K+1$: $2(6\cdot 2^K - K^2 - 4K - 6) + (K+1)^2 = 6\cdot 2^{K+1} - (K^2 + 6K + 11) = 6\cdot 2^{K+1} - ((K+1)^2 + 4(K+1) + 6)$). Given $\varepsilon > 0$, choose $K_0$ with this explicit tail bound $< \varepsilon$ and sum the finite computable partial sum $\sum_{m=0}^{K_0} 2^{-(m+1)} w(m)$. Hence $\beta_0$ is computable. $\square$

**Choice of $B$:** Set $B := 512$. Since $\beta_0 \le 384$ and $12\alpha \le 4$, we have $B = 512 > 384 + 48 > \beta_0 + 12\alpha$, so for every finite subset $F \subseteq K$ and every integer $M \ge 0$, setting
$$\beta_M := \sum_{m=0}^{M} 2^{-(m+1)} w(m), \qquad \alpha_F := \sum_{e \in F} 4^{-e},$$
$$\gamma_{M, F} := \frac{B}{B + \beta_M + 12\alpha_F}, \qquad \eta_{M, F} := b \, \gamma_{M, F} = \frac{bB}{B + \beta_M + 12\alpha_F},$$
we have unconditionally:
$$\gamma_{M, F} \ge \frac{B}{B + \beta_0 + 12\alpha} > \frac{1}{2} > \frac{1}{4}, \qquad \eta_{M, F} \ge b \, S(M) > \frac{b}{2} > \frac{b}{4} \ge 2 > \frac{1}{8}.$$

---

## 3. Exact Determination of $S(M)$ and $H(M)$

### 3.1 Lower Bounds (Explicit Configuration $c^*$)

Fix any Tape 2 configuration $x \in \Sigma^{\mathbb{Z}}$, and let $c^*(x) \in \mathcal{C}$ have state $q_{\mathrm{data}, 0}$, Tape 1 equal to $\$$ at cell $0$ and `0^8` (`CLEAN_CELL`) at every cell $i \neq 0$, and Tape 2 equal to $x$.

For every integer $r \ge 1$, set $N_r := 2^r - 1$. By Lemma 2(1) and induction on $j = 1, \dots, N_r$, tick $j$ starts with $C = j - 1$ LSB-first on $[1, \infty)$ (all $0$s beyond cell $r$), has parameter $m_j = v_2(j) \in \{0, \dots, r - 1\}$, and takes exactly $B + w(m_j) + P(m_j)$ real steps. Among $j \in \{1, \dots, 2^r - 1\}$, each $m \in \{0, \dots, r - 1\}$ occurs **exactly** $2^{r - m - 1}$ times (the odd multiples of $2^m$ in $\{1, \dots, 2^r - 1\}$), and no $m \ge r$ occurs. Hence the exact time to complete $N_r$ ticks is
$$n_r := \sum_{j=1}^{2^r - 1} \bigl(B + w(m_j) + P(m_j)\bigr) = (2^r - 1) B + 2^r \sum_{m=0}^{r-1} 2^{-(m+1)}\bigl(w(m) + P(m)\bigr) \le 2^r (B + \beta_0 + 12\alpha).$$
During the first $n_r$ steps:
- Tape 2 visits cells $0, 1, \dots, (2^r - 1)B$ (so $s^{(2)}_{n_r}(c^*(x)) = (2^r - 1)B + 1$).
- Tape 1 visits cells $0, 1, \dots, r$ (so $s^{(1)}_{n_r}(c^*(x)) = r + 1$).
- Distinct head-position pairs visited equal $(2^r - 1)B + 1 + \sum_{m=0}^{r-1} 2^{r-m-1}(m + 1)$ (since tick $j$ visits $(0, (j-1)B), \dots, (0, jB - 1)$ in `data` and $(0, jB), (1, jB), \dots, (m_j + 1, jB)$ in `tick + sim + pause + clean`, with $(0, jB)$ shared with tick $j + 1$).

Therefore:
$$S^{\mathrm{sum}}(M) \ge S^{\max}(M) \ge S^{(2)}(M) \ge \limsup_{r \to \infty} \frac{s^{(2)}_{n_r}(c^*(x))}{n_r} \ge \lim_{r \to \infty} \frac{(2^r - 1)B}{2^r(B + \beta_0 + 12\alpha)} = \frac{B}{B + \beta_0 + 12\alpha},$$
(likewise $S^{\mathrm{union}}(M) \ge S^{(2)}(M)$, $S^{\mathrm{avg}}(M) = S^{\mathrm{sum}}(M)/2$), and using $\sum_{m=0}^{\infty} (m + 1) 2^{-(m+1)} = 2$,
$$S^{\mathrm{pairs}}(M) \ge \lim_{r \to \infty} \frac{(2^r - 1)B + 2^r \sum_{m=0}^{r-1} (m+1)2^{-(m+1)}}{2^r(B + \beta_0 + 12\alpha)} = \frac{B + 2}{B + \beta_0 + 12\alpha}.$$

For entropy, as $x \in \Sigma^{\mathbb{Z}}$ ranges over all $|\Sigma|^{(2^r - 1)B} = 2^{b(2^r - 1)B}$ assignments to cells $0, 1, \dots, (2^r - 1)B - 1$ of Tape 2, the `data` steps read those exact symbols directly into the trace $T(c^*(x))_{|n_r}$ (since the timing $n_r$ and all Tape 1 behavior depend only on Tape 1, which is fixed). Hence $|T_{n_r}| \ge 2^{b(2^r - 1)B}$ (and $|T_{n_r + 1}| \ge 2^{b(2^r - 1)B}$ if trace indexing starts at step $1$), yielding
$$H_2(M) = \lim_{n \to \infty} \frac{\log_2 |T_n|}{n} \ge \lim_{r \to \infty} \frac{b(2^r - 1)B}{2^r(B + \beta_0 + 12\alpha)} = \frac{bB}{B + \beta_0 + 12\alpha}.$$

### 3.2 Decomposition of an Arbitrary Execution

Fix any finite subset $F \subseteq K$ and any integer $M_0 \ge \max(\{0\} \cup \{m_e : e \in F\})$, where $m_e = 2^e(2t_e - 1)$. (Using $M_0$ to distinguish from the machine name $M$.)

Let $c \in \mathcal{C}$ be any configuration and $n \ge 1$. Call a time interval $[a, a') \subseteq [0, n)$ a **good tick** if $M^a(c)$ is in state $q_{\mathrm{data}, 0}$, the cell under Tape 1 head holds $\$$, the machine completes `data` + `tick` + `sim` (+ `pause` if $\mathrm{hit} = 1$) + `clean` without entering `dead`, and returns to $q_{\mathrm{data}, 0}$ at step $a'$. Note that by construction, every good tick starts at the cell $p_0$ where `$` sits, finds `clean` cells with $C = 1^{m_j} 0$ on $[p_0 + 1, p_0 + m_j + 1]$, never visits outside $[p_0, p_0 + m_j + 1]$, and leaves `$` at $p_0$, `clean` cells with $C = 0^{m_j} 1$ on $[p_0 + 1, p_0 + m_j + 1]$, and head 1 back at $p_0$.

Consequently, the execution on $[0, n)$ partitions canonically into:
- A **prefix** $R_1 = [0, t_0)$ before the first good tick (or $R_1 = [0, n)$ if no good tick occurs). In every case $R_1$ contains at most two contiguous `data` blocks of total length at most $2B$:
  1. an optional initial block $[0, d_0)$ with $0 \le d_0 \le B$ if $c$ starts in `data` (note $d_0$ is fixed by the starting state $q_0$ up to truncation at $t_0$);
  2. an optional single block $[s_1, s_1 + d_1)$ with $d_1 \le B$ entered via `clean_L -> q_{\mathrm{data}, 0}` when $N = 0$ and that tick enters `dead` or is truncated at $n$ (note that if a tick entered at `q_{\mathrm{data}, 0}` returned to `q_{\mathrm{data}, 0}` without dying, it would be a good tick, contradicting the minimality of $t_0$ or $N = 0$; and once a tick enters `dead` it never re-enters `data`).
  Outside these at most two blocks, $R_1$ consists of at most two non-`data` segments of total length $\le t_0$.
- **$N \ge 0$ consecutive good ticks** spanning $[t_0, t_{\mathrm{end}})$, with parameters $m_1, \dots, m_N$. Let $r_0 \in \{0, \dots, 2^{M_0 + 1} - 1\}$ be the integer encoded LSB-first by $C[p_0 + 1], \dots, C[p_0 + M_0 + 1]$ at time $t_0$. By induction on $j = 1, \dots, N$, those $M_0 + 1$ bits encode $(r_0 + j - 1) \bmod 2^{M_0 + 1}$ at the start of tick $j$, and:
  - if $(r_0 + j) \not\equiv 0 \pmod{2^{M_0 + 1}}$, then $m_j = v_2(r_0 + j) \le M_0$;
  - if $(r_0 + j) \equiv 0 \pmod{2^{M_0 + 1}}$, then $m_j \ge M_0 + 1$.
  Set $\ell_j := w(m_j) + P(m_j)$ and partition the non-`data` time of the $N$ good ticks into
  $$T_{1, \le M_0} := \sum_{\substack{1 \le j \le N \\ m_j \le M_0}} \ell_j, \qquad T_{1, > M_0} := \sum_{\substack{1 \le j \le N \\ m_j > M_0}} \ell_j,$$
  so that $n = t_0 + NB + T_{1, \le M_0} + T_{1, > M_0} + t_2$ with $t_2 := n - t_{\mathrm{end}}$.
- A **suffix** $R_2 = [t_{\mathrm{end}}, n)$ (if $N \ge 1$): starts at $q_{\mathrm{data}, 0}$ with Tape 1 at $p_0$, executes at most $B$ `data` steps, and then stays strictly in non-`data` states until step $n$ (otherwise tick $N + 1$ would have returned to $q_{\mathrm{data}, 0}$ without dying, contradicting maximality of $N$).

For each fixed $m \in \{0, \dots, M_0\}$, the set $\{r_0 + 1, \dots, r_0 + N\}$ contains $N$ consecutive integers, so it hits the residue class $2^m \pmod{2^{m+1}}$ (i.e., $v_2 = m$) at least $\lfloor N / 2^{m+1} \rfloor > N / 2^{m+1} - 1$ times. Since $m_e \le M_0$ for all $e \in F$, we obtain
$$T_{1, \le M_0} \ge \sum_{m=0}^{M_0} \left(\frac{N}{2^{m+1}} - 1\right)\bigl(w(m) + P_F(m)\bigr) = N(\beta_{M_0} + 12\alpha_F) - C_{M_0, F},$$
where $P_F(m) := P(m)$ if $m = m_e$ for some $e \in F$ (else $0$), and $C_{M_0, F} := \sum_{m=0}^{M_0} (w(m) + P_F(m))$ depends only on $(M_0, F)$, not on $c$ or $n$. Rearranging $n \ge t_0 + t_2 + T_{1, > M_0} + N(B + \beta_{M_0} + 12\alpha_F) - C_{M_0, F}$ yields
$$N \le \frac{n - t_0 - t_2 - T_{1, > M_0} + C_{M_0, F}}{B + \beta_{M_0} + 12\alpha_F}. \tag{$\star$}$$

### 3.3 Speed Upper Bounds

During any contiguous segment of length $L$ consisting solely of non-`data` steps, $v_2 = 0$ and Tape 1 moves at most once every $4$ steps (possibly on step $1$ if starting mid-macro-step at phase $p = 3$), so Tape 1 visits at most $\lfloor L/4 \rfloor + 2$ distinct cells and Tape 2 visits at most $1$ cell. Applying this to $R_1$ (at most two `data` blocks of total length $\le 2B$ and at most two non-`data` segments), $R_2$ (at most one `data` block of length $\le B$ and at most one non-`data` segment starting at phase $0$), the $N$ good ticks with $m_j \le M_0$ (all confined to $[p_0, p_0 + M_0 + 1]$ on Tape 1, hence at most $M_0 + 2$ Tape 1 cells total), and each good tick with $m_j > M_0$ (at most $\ell_j / 4$ Tape 1 cells, since $\ell_j \ge 8m_j + 12$ and it visits $m_j + 2 \le 2m_j + 3 \le \ell_j / 4$ cells):
- $s_n^{(1)}(c) \le \frac{t_0 + t_2 + T_{1, > M_0}}{4} + M_0 + 8$,
- $s_n^{(2)}(c) \le NB + 3B + 3$.

Adding and applying ($\star$) with $\gamma_{M_0, F} > \frac{1}{2} > \frac{1}{4}$:
$$s_n^{\mathrm{sum}}(c) = s_n^{(1)}(c) + s_n^{(2)}(c) \le \gamma_{M_0, F}\bigl(n - t_0 - t_2 - T_{1, > M_0} + C_{M_0, F}\bigr) + \frac{t_0 + t_2 + T_{1, > M_0}}{4} + (M_0 + 3B + 11)$$
$$\le \gamma_{M_0, F}\, n + \gamma_{M_0, F}\, C_{M_0, F} + M_0 + 3B + 11.$$
Dividing by $n$ and taking $\sup_c$ then $n \to \infty$ gives $S^{\mathrm{sum}}(M) \le \gamma_{M_0, F}$. Letting $M_0 \to \infty$ and $F \nearrow K$ yields $\beta_{M_0} \to \beta_0$ and $\alpha_F \to \alpha$, so
$$S^{\mathrm{sum}}(M) \le \frac{B}{B + \beta_0 + 12\alpha}.$$
Since $s_n^{(2)}(c) \le s_n^{\max}(c) \le s_n^{\mathrm{sum}}(c)$ and $s_n^{(2)}(c) \le |V_n^{(1)} \cup V_n^{(2)}| \le s_n^{(1)}(c) + s_n^{(2)}(c) = s_n^{\mathrm{sum}}(c)$ hold for every $c$ and $n$, all four speeds $S^{(2)}(M), S^{\max}(M), S^{\mathrm{union}}(M), S^{\mathrm{sum}}(M)$ are sandwiched between $\frac{B}{B + \beta_0 + 12\alpha}$ (§3.1) and $\frac{B}{B + \beta_0 + 12\alpha}$, so all four equal $\frac{B}{B + \beta_0 + 12\alpha}$ exactly, and $S^{\mathrm{avg}}(M) = S^{\mathrm{sum}}(M)/2$.

For $S^{\mathrm{pairs}}(M)$, each good tick with $m_j \le M_0$ adds at most $B + m_j + 1$ new head-position pairs, and the count of $m_j = m$ in $\{r_0 + 1, \dots, r_0 + N\}$ is at most $\lceil N / 2^{m+1} \rceil < N / 2^{m+1} + 1$. Thus the pairs from $T_{1, \le M_0}$ plus `data` contribute at most $N(B + 2) + (M_0 + 1)^2$ pairs (plus $3B + 8$ from $R_1, R_2$ and $\frac{t_0 + t_2 + T_{1, > M_0}}{4}$ from non-`data` moves). Since $\frac{B + 2}{B + \beta_{M_0} + 12\alpha_F} > \frac{1}{2} > \frac{1}{4}$, the identical calculation yields $S^{\mathrm{pairs}}(M) \le \frac{B + 2}{B + \beta_{M_0} + 12\alpha_F} \to \frac{B + 2}{B + \beta_0 + 12\alpha}$.

### 3.4 Entropy Upper Bound

We count $|T_n|$ for the same fixed $(M_0, F)$ and any $n \ge 1$. Note that over any non-`data` segment of length $L$, the machine is deterministic, $v_2 = 0$, and Tape 1 visits at most $\lfloor L/4 \rfloor + 2$ distinct cells (at most $\lfloor L/4 \rfloor + 1$ if starting at phase $0$); hence knowing the starting state, the single Tape 2 symbol under the head, and the initial symbols of those $\le \lfloor L/4 \rfloor + 2$ Tape 1 cells uniquely determines the entire trace segment (even when cells are overwritten and revisited).

Every trace $u = T(c)_{|n} \in T_n$ is uniquely determined by:
1. **Partition parameters** $(t_0, t_2, N, T_{1, > M_0}) \in \{0, \dots, n\}^4$ (at most $(n + 1)^4$ choices; take $t_0 = n, t_2 = N = T_{1, > M_0} = 0$ if no good tick occurs).
2. **Prefix $R_1$ of length $t_0$:** starting state $q_0 \in Q_M$ ($|Q_M|$ choices, determining the length $d_0 \in [0, \min(B, t_0)]$ of any initial `data` block $[0, d_0)$) and the optional start time $s_1 \in \{\bot, 0, \dots, t_0\}$ of a second `data` block $[s_1, s_1 + d_1)$ of length $d_1 \le B$ entered via `clean_L -> q_{\mathrm{data}, 0}` (at most $n + 2$ choices; when present, $d_1 = \min(B, t_0 - s_1)$). Each of the at most two `data` blocks keeps Tape 1 fixed ($1$ cell) and reads at most $B$ Tape 2 symbols; each of the at most two non-`data` segments (of total length $L_a + L_b \le t_0$) keeps Tape 2 fixed ($1$ cell) and reads at most $\lfloor L_a/4 \rfloor + 2$ (resp. $\lfloor L_b/4 \rfloor + 2$) initial Tape 1 symbols, listed in order of first visit. Total symbols read: at most $2B + 2$ on Tape 2 and $\lfloor t_0/4 \rfloor + 6$ on Tape 1, yielding at most $(n + 2)|Q_M| \cdot 2^{b(2B + 8 + t_0/4)}$ distinct prefix traces.
3. **Initial counter residue $r_0 \in \{0, \dots, 2^{M_0 + 1} - 1\}$** ($2^{M_0 + 1}$ choices).
4. **Large-tick unary codeword $W \in \{0, 1\}^*$:** for each $j \in \{1, \dots, N\}$ with $(r_0 + j) \equiv 0 \pmod{2^{M_0 + 1}}$ (so $m_j \ge M_0 + 1$), write $1^{m_j - M_0 - 1} 0$ (length $m_j - M_0 \ge 1$) and concatenate these codewords in order of $j$. Since each such tick has $\ell_j \ge w(m_j) \ge 8m_j + 12 > 8(m_j - M_0)$, we have $|W| \le \lfloor T_{1, > M_0} / 8 \rfloor$. Summing over all lengths $0 \le |W| \le \lfloor T_{1, > M_0} / 8 \rfloor$ gives at most $2^{T_{1, > M_0}/8 + 1}$ choices for $W$.
   *(Check uniqueness: splitting $W$ after each $0$ recovers every $m_j > M_0$, while $(r_0, j)$ determines every $m_j \le M_0$. Since each good tick's Tape 1 reads only `$` at $p_0$ and $C = 1^{m_j} 0$ on `clean` cells $[p_0 + 1, p_0 + m_j + 1]$, $(r_0, N, W)$ uniquely determines the complete Tape 1 symbol and state sequence of all $N$ good ticks, including the exact positions of the $NB$ `data` steps.)*
5. **Tape 2 symbols during the $N$ good ticks:** when $N \ge 1$, the $NB + 1$ Tape 2 symbols at relative cells $0, 1, \dots, NB$ (at most $2^{b(NB + 1)}$ choices; $0$ symbols if $N = 0$). During each tick's non-`data` phase ($1 \le j \le N$), Tape 2 rests on cell $jB$ — all of which are included among $\{0, \dots, NB\}$, including cell $NB$ even when $t_2 = 0$ ($R_2 = \emptyset$).
6. **Suffix $R_2$ of length $t_2$:** when $N \ge 1$ and $t_2 \ge 1$, $R_2$ starts in fixed state $q_{\mathrm{data}, 0}$ with Tape 1 at `$` (known) and Tape 2 at cell $NB$ (already specified in Item 5). It executes $d_2 = \min(B, t_2)$ `data` steps (reading at most $B - 1$ new Tape 2 symbols beyond cell $NB$) and then, if $t_2 > B$, stays strictly in non-`data` states at phase $0$ (reading at most $1$ additional Tape 2 symbol, cell $NB + B$, and at most $\lfloor (t_2 - B)/4 \rfloor + 1 \le \lfloor t_2/4 \rfloor + 1$ initial Tape 1 symbols in order of first visit); total at most $2^{b(B + 1 + t_2/4)}$ suffix traces (also trivially bounding $t_2 = 0$ and $N = 0$).

Multiplying (1)–(6) and summing over all $(t_0, t_2, N, T_{1, > M_0})$ gives
$$|T_n| \le (n + 1)^4(n + 2) |Q_M| \cdot 2^{M_0 + 2 + b(3B + 10)} \cdot \max_{t_0, t_2, N, T_{1, > M_0}} 2^{bNB + \frac{b}{4}(t_0 + t_2) + \frac{1}{8} T_{1, > M_0}}.$$
Applying ($\star$) and using $\eta_{M_0, F} > \frac{b}{2} > \frac{b}{4} \ge 2 > \frac{1}{8}$:
$$bNB + \frac{b}{4}(t_0 + t_2) + \frac{1}{8} T_{1, > M_0} \le \eta_{M_0, F}(n - t_0 - t_2 - T_{1, > M_0} + C_{M_0, F}) + \frac{b}{4}(t_0 + t_2) + \frac{1}{8} T_{1, > M_0} \le \eta_{M_0, F}\, n + \eta_{M_0, F}\, C_{M_0, F}.$$
Taking $\frac{1}{n} \log_2 |T_n|$ and letting $n \to \infty$ kills all $O(\log n)$ and constant terms, yielding $H_2(M) \le \eta_{M_0, F}$. Letting $M_0 \to \infty$ and $F \nearrow K$ yields
$$H_2(M) \le \frac{bB}{B + \beta_0 + 12\alpha}.$$
Combining with §3.1 gives $H_2(M) = \frac{bB}{B + \beta_0 + 12\alpha} = b \, S(M)$ and $H_e(M) = (\ln 2) H_2(M) = (b \ln 2) S(M)$.

*(If trace indexing in Definition 2.3 starts at $i = 1$ rather than $i = 0$, the trace shifts by $1$ step, changing $|T_n|$ by at most $|\Sigma|^2 |Q_M|$ and leaving $H(M)$ unchanged.)*

---

## 4. Uncomputability, Right-C.E. Property, Irrationality, and Degree

**Lemma 3 ($\alpha$ is left-c.e., uncomputable, and $\alpha \equiv_T K \equiv_T 0'$).**
Let $K_s := \{e \in \{1, \dots, s\} : U_0(1^e) \text{ halts in} \le s \text{ steps}\}$. Then $q_s := \sum_{e \in K_s} 4^{-e}$ is a computable nondecreasing sequence of rationals with $\lim_{s \to \infty} q_s = \alpha$, so $\alpha$ is left-c.e. (and trivially $\alpha \le_T K$). Conversely, suppose we have an oracle computing rational approximations to $\alpha$ to any given precision. We decide $e \in K$ recursively for $e = 1, 2, \dots$ while maintaining $A_e := \sum_{j < e,\, j \in K} 4^{-j}$ (with $A_1 = 0$): request a rational $q$ with $|q - \alpha| < \frac{1}{8} 4^{-e}$ and compute $d_e := 4^e(q - A_e)$. Writing $\alpha - A_e = 4^{-e}\mathbf{1}_{e \in K} + R_e$ with $0 \le R_e \le \sum_{j > e} 4^{-j} = \frac{1}{3} 4^{-e}$:
- If $e \notin K$: $4^e(\alpha - A_e) \in [0, 1/3]$, so $d_e < \frac{1}{3} + \frac{1}{8} = \frac{11}{24} < \frac{1}{2}$.
- If $e \in K$: $4^e(\alpha - A_e) \in [1, 4/3]$, so $d_e > 1 - \frac{1}{8} = \frac{7}{8} > \frac{1}{2}$.

Hence $e \in K \iff d_e > \frac{1}{2}$, and we set $A_{e+1} := A_e + 4^{-e}\mathbf{1}_{d_e > 1/2}$. Thus $K \le_T \alpha$, so $\alpha \equiv_T K \equiv_T 0'$; in particular $\alpha$ is uncomputable. $\square$

**Proof of Theorem 1.**
Since $B = 512 \in \mathbb{Z}_{>0}$ and $\beta_0$ is computable (Lemma 2(4)), the maps
$$f_S(x) := \frac{B}{B + \beta_0 + 12x}, \qquad f_P(x) := \frac{B + 2}{B + \beta_0 + 12x}, \qquad f_{H_2}(x) := b\, f_S(x), \qquad f_{H_e}(x) := (b\ln 2)\, f_S(x)$$
are strictly decreasing computable bijections on $[0, 1/3]$ with computable inverses (e.g., $x = \frac{1}{12}(\frac{B}{f_S(x)} - B - \beta_0)$, and $\ln 2 > 0$ is computable). Therefore:
- Each of $S(M)$, $S^{\mathrm{avg}}(M) = S(M)/2$, $S^{\mathrm{pairs}}(M)$, $H_2(M)$, and $H_e(M)$ is **right-c.e.** ($\Pi^0_1$ / upper semicomputable): since $\beta_M = \sum_{m=0}^M 2^{-(m+1)} w(m) \nearrow \beta_0$ and $q_s = \sum_{e \in K_s} 4^{-e} \nearrow \alpha$ are computable nondecreasing sequences converging from below (and choosing a computable nonincreasing sequence of rational upper bounds $u_k \searrow \ln 2$), the computable nonincreasing sequences
  $$\frac{B}{B + \beta_M + 12q_M} \searrow S(M), \qquad \frac{B}{2(B + \beta_M + 12q_M)} \searrow S^{\mathrm{avg}}(M), \qquad \frac{B + 2}{B + \beta_M + 12q_M} \searrow S^{\mathrm{pairs}}(M),$$
  $$\frac{bB}{B + \beta_M + 12q_M} \searrow H_2(M), \qquad u_M \cdot \frac{bB}{B + \beta_M + 12q_M} \searrow H_e(M)$$
  converge monotonically from above to their exact limits (note $\beta_M + 12q_M \le \beta_0 + 12\alpha$ in the denominator implies $\frac{B}{B + \beta_M + 12q_M} \ge \frac{B}{B + \beta_0 + 12\alpha}$, and $u_M \ge \ln 2 > 0$ in the numerator preserves the inequality for $H_e(M)$),
- Each has Turing degree **$\equiv_T \alpha \equiv_T K \equiv_T 0'$**, so **none is computable**, and
- Since every rational number is computable, **none is rational**. $\square$

---

## 5. Verification Summary

`verify.py` (pure Python stdlib, zero floats, zero `ast.Div`, zero forbidden imports; executed with `.venv/bin/python -B -W error -u`) implements the full explicit total deterministic 8-track two-tape machine $M$ and verifies:
- **Suite 0:** AST purity check.
- **Suite 1:** Exact `pause` duration ($3 \cdot 2^L$ macro-steps / $12 \cdot 2^L$ real steps) for $L = 1, \dots, 12$, leaving $Q = 0^L$ and head at cell $0$.
- **Suite 2:** Decoding inequalities $m = 2^e(2t-1)$ ($2e \le m$, $2t \le m$, $L \ge 1$, $1 + t \le m$) for all even $m \in [2, 200]$; exact closed-form partial-sum identities for $\sum k^2 2^{-k} = 6$ and $\sum k 2^{-k} = 2$ ($K = 1, \dots, 29$); base-4 decision gap inequality (`11 < 12 < 21` scaled by $24$).
- **Suite 3:** Full end-to-end ticks of $M$ on three concrete toy machines $U_0$ (`e=1 -> t_1=2, e=2 -> t_2=3, e>=3 loop`; `e=1 -> t_1=1` testing $L = 1$ at $m = 2, 4$; and left-wall clamp tester at cell $1$): exact $P(m) = 12 \cdot 2^{m+1-2e}$, exact early-halt rejection (`m=14`, `m=6`), exact `w(m) + P(m)` cancellation with `hit0_pad`, and $w(m) \le 64(m+1)^2$ for $m = 0, \dots, 25$.
- **Suite 4:** Full simulation of $c^*$ over $N = 2^r - 1$ ticks ($r = 4, 5, 6, 7$), matching the exact step count, $s^{(1)}_{n_r} = r + 1$, $s^{(2)}_{n_r} = NB + 1$, exact `pairs` count $NB + 1 + \sum_{m=0}^{r-1} 2^{r-m-1}(m+1)$, and $\lfloor N/2^{m+1} \rfloor \le \mathrm{count}(m) \le \lceil N/2^{m+1} \rceil$ for all $r_0 \in [0, 31], N \in [1, 128]$.
- **Suite 5:** Adversarial initial configurations (`$1^\omega`, missing `$`, stray flags on every track, mid-phase starts in `pause`/`clean`, dirty `Q=1` in `pause_init_R`) plus exact integer verification of $B = 512 > 384 + 48$ ($\gamma_{M_0, F} > 1/2 > 1/4$, $\eta_{M_0, F} > b/2 > b/4 \ge 2 > 1/8$).
- **Note on non-formalized step:** `verify.py` verifies the concrete TM transition logic on finite toy $U_0$ machines; the undecidability of the halting set $K$ of a universal semi-infinite-tape deterministic 1-tape TM $U_0$ is standard (Turing 1936).
