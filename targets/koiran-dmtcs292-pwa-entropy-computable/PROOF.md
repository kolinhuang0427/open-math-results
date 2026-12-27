# Refutation of Koiran (2001) Question 1: A Continuous Rational Piecewise-Affine Map on $[-1, 1]^6$ with Uncomputable Topological Entropy

**Settlement of Question 1** in Pascal Koiran, *"The Topological Entropy of Iterated Piecewise Affine Maps is Uncomputable"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **4:2** (2001), pp. 351–356 (`doi:10.46298/dmtcs.292`), Section 1, p. 351.

> **Answer to Question 1 (p. 351): NO (Refuted).** There exists an explicit continuous rational piecewise-affine (semilinear) map $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ whose topological entropy (Euclidean metric, natural logarithm $\ln$) is **right-c.e. ($\Pi^0_1$), Turing-equivalent to the halting problem $0'$, uncomputable, and irrational**.

*(Questions 2 and 3 of the same paper remain open; see **Scope and Non-Claims** below.)*

---

## Main Theorem

**Theorem (Main Theorem).** There exists an explicit continuous piecewise-affine map $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ whose graph is a finite Boolean combination of closed halfspaces defined by affine inequalities with rational coefficients (Koiran §2.2, p. 352), such that for the Euclidean metric and natural logarithm $\ln$,
$$h_{\mathrm{top}}(\widetilde{F}) = (b \ln 2)\, S(M) = \frac{b B \ln 2}{B + \beta_0 + 12\alpha},$$
where $b \in \mathbb{Z}_{\ge 8}$, $B := 512$, $\beta_0 \in (0, 384]$ is a computable real number, and $\alpha := \sum_{e \in K} 4^{-e} \in [0, 1/3]$ is the base-$4$ halting constant of a fixed total deterministic semi-infinite-tape one-tape Turing machine $U_0$ with computably enumerable, undecidable halting set $K \equiv_T 0'$. Consequently, $h_{\mathrm{top}}(\widetilde{F})$ is **right-c.e. ($\Pi^0_1$), Turing-equivalent to $0'$, uncomputable, and hence irrational**.

The proof is completely self-contained (modulo Turing 1936 on the undecidability of $K$ and the Variational Principle, Walters 1982, Theorem 8.6) and proceeds in two parts:
- **Part I (§§1–4):** Constructs an explicit total deterministic two-tape Turing machine $M$ (with common finite tape alphabet $\Sigma$, $s_M := |\Sigma| = 2^b$, $b \ge 8$, and finite state set $Q_M$, $q_M := |Q_M| \ge 2$) whose maximum speed $S(M)$ and topological entropy $H_e(M) = (b \ln 2) S(M)$ equal $\frac{B}{B + \beta_0 + 12\alpha}$ and $\frac{b B \ln 2}{B + \beta_0 + 12\alpha}$, respectively.
- **Part II (§§5–7):** Embeds $M$ into an explicit continuous rational piecewise-affine map $F : [0, 1]^6 \to [0, 1]^6$ via a Cantor encoding, a 5D Freudenthal triangulation, and a monotone error/trap coordinate, proves $h_{\mathrm{top}}(F) = H_e(M)$, and conjugates $F$ to $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ via $\psi(x) = 2x - 1$.

---

# Part I: Explicit Two-Tape Turing Machine $M$ with Uncomputable Entropy

*(This part resolves the two-tape entropy question left open by Jeandel, *STACS 2014*, LIPIcs **25**:421–432, `arXiv:1302.1170v1`, in a self-contained way.)*

## 1. Construction of $M$

Fix a total deterministic semi-infinite-tape one-tape Turing machine $U_0 = (Q_U, \Gamma, 0, q_{\mathrm{init}}, q_{\mathrm{halt}}, \delta_U)$ with finite alphabet $\Gamma \supseteq \{0, 1\}$ (padded with unused dummy symbols if needed so $|\Gamma| = 2^k$ and $b := 7 + k \in \mathbb{Z}_{\ge 8}$), blank symbol $0$, distinct initial and halting states $q_{\mathrm{init}} \neq q_{\mathrm{halt}}$ ($\delta_U(q_{\mathrm{halt}}, s) = (q_{\mathrm{halt}}, s, 0)$ for all $s \in \Gamma$), tape cells $1, 2, 3, \dots$ (head starting at cell $1$, clamping at cell $1$ if a transition specifies move $-1$ from cell $1$), whose halting set
$$K := \{e \ge 1 : U_0(1^e) \text{ halts}\}$$
is computably enumerable and undecidable with $K \equiv_T 0'$ (e.g., $K = \{e \ge 1 : \varphi_e(e) \downarrow\}$). Let $t_e \ge 1$ denote the exact first step at which $U_0(1^e)$ enters $q_{\mathrm{halt}}$ (for $e \in K$), and set
$$\alpha := \sum_{e \in K} 4^{-e} \in [0, 1/3].$$

**Moving-tape semantics for $M$.** The machine $M$ acts on the compact configuration space $\mathcal{C}_M := Q_M \times \Sigma^{\mathbb{Z}} \times \Sigma^{\mathbb{Z}}$ via a total deterministic transition function $\delta_M(q, a_1, a_2) = (q', c_1, c_2, \mu_1, \mu_2)$ with $\mu_1, \mu_2 \in \{-1, 0, +1\}$. One step transforms $(q, \sigma^{(1)}, \sigma^{(2)})$ into $(q', \sigma'^{(1)}, \sigma'^{(2)})$, where for each tape $i \in \{1, 2\}$:
$$\sigma'^{(i)}(-\mu_i) = c_i, \qquad \sigma'^{(i)}(k) = \sigma^{(i)}(k + \mu_i) \quad (k \neq -\mu_i).$$
Equivalently, the head reads cell $0$ (symbol $a_i$), writes $c_i$ at cell $0$, and moves by $\mu_i$ cells (re-centering the tape at the new head position). The $n$-step trace of $c = (q_0, \sigma_0^{(1)}, \sigma_0^{(2)}) \in \mathcal{C}_M$ is $T(c)_{|n} := ((q_t, \sigma_t^{(1)}(0), \sigma_t^{(2)}(0)))_{t=0}^{n-1}$, and $T_n(M) := \{T(c)_{|n} : c \in \mathcal{C}_M\}$. By submultiplicativity ($|T_{n+m}(M)| \le |T_n(M)|\, |T_m(M)|$), the limits
$$H_2(M) := \lim_{n \to \infty} \frac{\log_2 |T_n(M)|}{n}, \qquad H_e(M) := \lim_{n \to \infty} \frac{\ln |T_n(M)|}{n} = (\ln 2)\, H_2(M)$$
exist. The maximum speeds are defined via $s_n^{(i)}(c) := |\{\text{head } i \text{ positions in } [0, n)\}|$ (equivalently over $[0, n]$, shifting by at most $1$), $s_n^{\mathrm{sum}}(c) := s_n^{(1)}(c) + s_n^{(2)}(c)$, $s_n^{\max}(c) := \max(s_n^{(1)}(c), s_n^{(2)}(c))$, and $S^*(M) := \limsup_{n \to \infty} \sup_{c \in \mathcal{C}_M} s_n^*(c)/n$ (and analogously for $S^{\mathrm{union}}$ and $S^{\mathrm{pairs}}$).

### 1.1 Alphabet, Tracks, and Padding Convention

Set $\Sigma := \{0, 1\}^7 \times \Gamma$, representing eight tracks $(D, C, M, Q, E, T, H, S)$ on each cell of Tape 1 (and arbitrary symbols of $\Sigma$ on Tape 2), with $s_M := |\Sigma| = 128|\Gamma| = 2^b$ ($b = 7 + k \ge 8$). Define:
- `clean(x)` $\iff x_D = x_M = x_Q = x_E = x_T = x_H = x_S = 0$ (where $0$ is the blank of $\Gamma$ on track $S$; track $C \in \{0, 1\}$ is unrestricted).
- `sentinel` $\$ := (1, 0, 0, 0, 0, 0, 0, 0)$ (track $D = 1$, all other seven tracks $0$).
- `clear_work(x)` $:= (x_D, x_C, 0, 0, 0, 0, 0, 0)$ (clears $M, Q, E, T, H, S$ while preserving $D, C$).

We specify $M$ via a finite set of **macro-states** (grouped into `dead`, `data`, `tick`, `sim`, `pause`, `clean`) with a total deterministic macro-transition function $\delta^{\mathrm{mac}}(q, x_1, x_2) = (q', y_1, y_2, v_1, v_2)$. To form $M$:
- The `data` macro-states $q_{\mathrm{data}, 0}, \dots, q_{\mathrm{data}, B-1}$ execute **unpadded** ($1$ real step per macro-step).
- Every non-`data` macro-state $q$ expands to $4$ real states $(q, 0), (q, 1), (q, 2), (q, 3)$: for $p \in \{0, 1, 2\}$, $(q, p)$ preserves $(x_1, x_2)$, outputs $(v_1, v_2) = (0, 0)$, and moves to $(q, p+1)$; state $(q, 3)$ executes $\delta^{\mathrm{mac}}(q, x_1, x_2)$ and moves to $q_{\mathrm{data}, 0}$ if $q' = q_{\mathrm{data}, 0}$, or to $(q', 0)$ otherwise.

Thus **every non-`data` macro-step takes exactly $4$ real steps**, leaves Tape 2 untouched ($v_2 = 0$), and moves the Tape 1 head by at most $1$ cell ($v_1 \in \{-1, 0, 1\}$). Any unspecified error condition transitions to the absorbing macro-state `dead`, which preserves both symbols and outputs $(v_1, v_2) = (0, 0)$ forever. Note $q_M := |Q_M| \ge 2$.

### 1.2 Macro-Transitions (One "Tick")

A standard tick begins in state $q_{\mathrm{data}, 0}$ with Tape 1 at cell $0$ holding $\$$, cells $1, 2, \dots$ encoding a nonnegative integer $j - 1$ in LSB-first binary on track $C$ (with `clean` on all cells reached), and Tape 2 at an arbitrary cell.

1. **`data` ($B$ real steps, unpadded):** For $0 \le \ell \le B - 1$, $q_{\mathrm{data}, \ell}$ preserves both symbols, outputs $(v_1, v_2) = (0, +1)$, and moves to $q_{\mathrm{data}, \ell+1}$ (for $\ell < B - 1$) or to `tick_start` (for $\ell = B - 1$).

2. **`tick` (increment binary counter $C$ and mark position $m + 1$):** Let $m := v_2(j) \ge 0$ (the $2$-adic valuation of $j$), so cells $1, \dots, m$ have $C = 1$ and cell $m + 1$ has $C = 0$.
   - `tick_start`: verify `x_1 = $` (else `dead`); move $+1$ to `tick_R`.
   - `tick_R`: verify `clean(x_1)` (else `dead`). If $C = 1$, write $C := 0$ and move $+1$ staying in `tick_R`. If $C = 0$, write $C := 1, M := 1$ and move $-1$ to `tick_L`.
   - `tick_L`: while $D = 0$, move $-1$ staying in `tick_L`. When $D = 1$, verify `x_1 = $` (else `dead`) and move $+1$ to `copy_step_R`.
   - Exact duration: $2m + 3$ macro-steps ($8m + 12$ real steps). Postcondition: head at cell $1$; cell $0$ holds $\$$; cells $1, \dots, m$ have `clean` with $C = 0$; cell $m + 1$ has $C = 1, M = 1$ and $D = Q = E = T = H = S = 0$. Cells outside $[0, m + 1]$ are never accessed.

3. **`sim` (decode $m = 2^e(2t - 1)$ and simulate $U_0(1^e)$ for exactly $t$ steps inside $[1, m+1]$):** Rightward scans enter `dead` if $D = 1$ and stop at $M = 1$; leftward scans stop at $D = 1$.
   - **3a (`copy_m`):** Starting at cell $1$, move $+1$ setting $Q := 1$ until $M = 1$ (leaving $Q = 0$ at $m + 1$); return $-1$ to $D = 1$, then move $+1$ to cell $1$. Result: $Q = 1^m$ on $[1, m]$.
   - **3b (`extract_e_t`):** With state flags $(\text{did\_halve}, \text{seen\_any}, \text{parity})$, initially $(0, 0, 0)$, repeatedly scan $+1$ from cell $1$ to $M = 1$, setting `seen_any := 1` and flipping `parity` on each $Q = 1$. At $M = 1$:
     - if `seen_any = 0` ($m = 0$) or (`parity = 1` and `did_halve = 0`, i.e. $m$ is odd): go to `clean_seek0` (moving $-1$).
     - if `parity = 1` and `did_halve = 1`: return $-1$ to $D = 1$ and enter `build_T`.
     - if `parity = 0` and `seen_any = 1`: set `did_halve := 1`, sweep $-1$ to $D = 1$ erasing every second $Q = 1$ (keeping the rightmost, erasing the second-from-right, etc.; require `parity = 0` at $D = 1$, else `dead`), append two $1$s to track $E$ (walking $+1$ past $E = 1$, writing $E := 1$ on two consecutive cells with $E = 0, M = 0$, else `dead`), return $-1$ to $D = 1$, move $+1$ to cell $1$, and repeat.
     - For even $m \ge 2$, write uniquely $m = 2^e(2t - 1)$ with integers $e, t \ge 1$. Since $2e \le 2^e \le m$ and $2t \le 4t - 2 = 2(2t - 1) \le m$, both $L := m + 1 - 2e \ge 1$ and $1 + t \le m$ hold unconditionally. Upon entering `build_T`, $E = 1^{2e}$ on $[1, 2e]$ and $Q$ holds $2t - 1$ ones in $[1, m]$.
   - **3c (`build_T`):** Repeatedly scan $+1$ from cell $1$ to find and erase the first $Q = 1$, flipping `parity` (initially $0$). On odd `parity` ($t$ times), return to $D = 1$, append one $1$ to track $T$ (first $T = 0$ cell with $M = 0$, else `dead`), and return to $D = 1$. On even `parity`, return to $D = 1$. On hitting $M = 1$ with no $Q = 1$ left, verify `parity = 1` (else `dead`), return to $D = 1$, and enter `init_U0`. Result: $Q = 0^{m+1}$, $T = 1^t$ on $[1, t]$ ($t \le m/2 < m+1$).
   - **3d (`init_U0`):** Preserving $E = 1^{2e}$, scan $+1$ from cell $1$ skipping $Q = 1$ until hitting $E = 0$ or $M = 1$ (stop, verify `parity = 0`, else `dead`), or an unmarked $E = 1$ (mark $Q := 1$, flip `parity`; on odd `parity` — exactly $e$ times — return to $D = 1$, append one $1$ to track $S$ at the first cell with $S = 0, M = 0$, else `dead`, and return to $D = 1$; on even `parity`, return to $D = 1$). Then sweep $-1$ to $D = 1$ clearing $Q := 0$, step $+1$ to cell $1$, write $H := 1$, and step $-1$ to $D = 1$. Result: $E = 1^{2e}$, $T = 1^t$, $Q = 0^{m+1}$, $S = 1^e$ on $[1, e]$ (and $0$ on $[e+1, m+1]$), $H = 1$ at cell $1$.
   - **3e (`run_U0`):** Maintain $(q_u, \mathrm{eh}) \in Q_U \times \{0, 1\}$, initially $(q_{\mathrm{init}}, 0)$. Repeat:
     - Walk $+1$ from cell $1$ skipping $T = 1$ (`dead` if $M = 1$ with $T = 1$), step $-1$ (`dead` if $D = 1$), erase $T := 0$, and step $-1$: set $\mathrm{is\_last} := 1$ if $D = 1$, else $\mathrm{is\_last} := 0$ and walk $-1$ to $D = 1$.
     - If $q_u = q_{\mathrm{halt}}$, set $\mathrm{eh} := 1$ and skip the simulation step (going straight to `fin_clear_R(0)` if $\mathrm{is\_last} = 1$, else returning to the loop).
     - Otherwise, walk $+1$ from cell $1$ to the unique cell with $H = 1$ (`dead` if $M = 1$ before $H = 1$), read $s = S$, compute $(q', s', d) = \delta_U(q_u, s)$, write $S := s'$, update $q_u := q'$, and move the $H = 1$ marker by $d \in \{-1, 0, +1\}$ (`dead` if $d = +1$ hits $M = 1$; clamp at cell $1$ if $d = -1$ hits $D = 1$). After at most $t - 1$ steps from cell $1$, the head is at position $\le t \le m/2$, so moving $+1$ lands at position $\le t + 1 \le m < m + 1$, strictly before $M = 1$.
     - If $\mathrm{is\_last} = 1$, set $\mathrm{hit} := 1$ iff $q_u = q_{\mathrm{halt}}$ and $\mathrm{eh} = 0$, return to $D = 1$, and enter `fin_clear_R(hit)`.
     - Since $q_{\mathrm{init}} \neq q_{\mathrm{halt}}$, we have $\mathrm{hit} = 1 \iff e \in K \text{ and } t = t_e$.
   - **3f (`finish_sim`):** Sweep $+1$ from cell $1$ to $M = 1$ clearing $Q, T, H, S := 0$ (preserving $E, M, C$), then sweep $-1$ to $D = 1$.
     - If $\mathrm{hit} = 0$: stay at cell $0$ ($v_1 = 0$) for one idle macro-step `hit0_pad` (verifying `x_1 = $`, else `dead`), then move $+1$ to `clean_R` at cell $1$.
     - If $\mathrm{hit} = 1$: move $+1$ to cell $1$ entering `fin_goto_pause`; walk $+1$ skipping $E = 1$ (`dead` if $M = 1$ with $E = 1$) to the first cell with $E = 0$, which is cell $2e + 1$ (note $2e + 1 = m + 1$ with $M = 1$ when $L = 1$); write $T := 1$ (preserving $M$) and enter `pause_init_R` at cell $2e + 1$.

4. **`pause` (exact $3 \cdot 2^L$ macro-steps / $12 \cdot 2^L$ real steps when $\mathrm{hit} = 1$, with $L = m + 1 - 2e \ge 1$):** Operating solely on $[2e+1, m+1]$ (with $T = 1$ at $2e+1$, $M = 1$ at $m+1$ — both on $m+1$ if $L = 1$ — and $Q = 0^L$, $D = E = H = S = 0$; any violation enters `dead`):
   - `pause_init_R`: require $Q = 0$; if $M = 1$ stay and enter `pause_inc`, else move $+1$ staying in `pause_init_R`.
   - `pause_inc`: if $Q = 0$, write $Q := 1$ and (if $M = 1$ stay in `pause_inc`, else move $+1$ to `pause_ret`). If $Q = 1$, write $Q := 0$ and (if $T = 1$ stay and enter `pause_done0`, else move $-1$ staying in `pause_inc`).
   - `pause_ret`: if $M = 1$ stay and enter `pause_inc`, else move $+1$ staying in `pause_ret`.
   - `pause_done0` $\to$ `pause_done1` $\to$ `pause_done2` $\to$ `clean_R`: $3$ in-place idle macro-steps at cell $2e + 1$.

5. **`clean` (restore clean Tape 1 and return to $q_{\mathrm{data}, 0}$):**
   - `clean_seek0` (entered only for $m = 0$ or odd $m$): move $-1$ to $D = 1$, then move $+1$ to `clean_R`.
   - `clean_R`: verify $D = 0$ (else `dead`), apply `clear_work`. If $M = 1$ (before clearing), move $-1$ to `clean_L`; else move $+1$ staying in `clean_R`.
   - `clean_L`: while $D = 0$, apply `clear_work` and move $-1$. When $D = 1$, verify `x_1 = $` (else `dead`) and transition (staying at cell $0$, $v_1 = v_2 = 0$) to $q_{\mathrm{data}, 0}$.

---

## 2. Exact Timing, Cancellation, and Parameter Choice

**Lemma 1 (Exact pause cancellation).** For every integer $L \ge 1$, starting `pause_init_R` at cell $0$ of $[0, L-1]$ with $T = 1$ at $0$, $M = 1$ at $L-1$, and $Q = 0^L$ (and $D = E = H = S = 0$) terminates at `clean_R` at cell $0$ with $Q = 0^L$ in **exactly $3 \cdot 2^L$ macro-steps** (**$12 \cdot 2^L$ real steps**).

*Proof.* Interpret $Q[0..L-1]$ as an $L$-bit MSB-first integer $y = \sum_{i=0}^{L-1} Q[i] 2^{L-1-i} \in \{0, \dots, 2^L - 1\}$. `pause_init_R` walks $0 \to L - 1$ in $L$ macro-steps. For each $y \in \{0, \dots, 2^L - 2\}$ with $k := v_2(y + 1) \in \{0, \dots, L-1\}$, `pause_inc` flips $k$ trailing $1$s to $0$ moving left ($k$ steps, or $0$ if $k = 0$), flips $Q[L-1-k]: 0 \to 1$ ($1$ step, staying if $k = 0$ else moving right to $L-k$ in `pause_ret`), and `pause_ret` returns to $L-1$ and re-enters `pause_inc` ($k$ steps): total $2k + 1$ macro-steps. For $y = 2^L - 1$, `pause_inc` clears all $L$ bits moving $L-1 \to 0$ and enters `pause_done0` ($L$ steps), followed by $3$ idle steps to `clean_R`. Using $\sum_{j=1}^{2^L - 1} v_2(j) = \sum_{r=1}^{L-1} (2^{L-r} - 1) = 2^L - L - 1$, the macro-step total is
$$L + \sum_{j=1}^{2^L - 1}(2v_2(j) + 1) + L + 3 = 2L + 2(2^L - L - 1) + (2^L - 1) + 3 = 3 \cdot 2^L,$$
so real steps $= 4 \cdot 3 \cdot 2^L = 12 \cdot 2^L$ (including $L = 1$: $1 + 1 + 1 + 3 = 6$ macro-steps, $24$ real steps). $\square$

**Lemma 2 (Non-pause time $w(m)$, quadratic bound, and exact tick duration).** For each $m \ge 0$, let $w(m) \in \mathbb{Z}_{>0}$ be the exact number of real steps in `tick + sim + clean` on a good tick with $v_2(j) = m$, excluding `pause` (equivalently, taking `hit0_pad -> clean_R`). Set
$$P(m) := \begin{cases} 12 \cdot 2^{m + 1 - 2e} & \text{if } m = 2^e(2t - 1) \text{ with } e \in K \text{ and } t = t_e, \\ 0 & \text{otherwise.} \end{cases}$$
Then:
1. Every good tick with parameter $m$ lasts exactly $B + w(m) + P(m)$ real steps ($B$ `data` steps and $w(m) + P(m)$ non-`data` steps), leaves cell $0$ as $\$$, clears $M, Q, E, T, H, S$ on $[1, m+1]$, increments $C[1..m+1]$ from $1^m 0$ to $0^m 1$, never visits outside $[0, m+1]$, and returns to $q_{\mathrm{data}, 0}$ at cell $0$.
2. Exact alignment in `finish_sim` + `clean_R`: for $\mathrm{hit} = 0$, `hit0_pad` ($1$) + `clean_R` ($m+1$) $= m + 2$ macro-steps; for $\mathrm{hit} = 1$, `fin_goto_pause` ($2e+1$) + `clean_R` ($m + 1 - 2e$) $= m + 2$ macro-steps identically.
3. For every $m \ge 0$, $w(m)$ is computable from $m$ and satisfies $8m + 12 \le w(m) \le 64(m + 1)^2$.
4. Hence $\beta_0 := \sum_{m=0}^{\infty} 2^{-(m+1)} w(m) \in (0, 384]$ is a **computable real number**.
5. Because $m_e := 2^e(2t_e - 1)$ are pairwise distinct even integers $\ge 2$,
   $$\sum_{m=0}^{\infty} 2^{-(m+1)} P(m) = \sum_{e \in K} 2^{-(m_e + 1)} \cdot 12 \cdot 2^{m_e + 1 - 2e} = 12 \sum_{e \in K} 4^{-e} = 12\alpha \in [0, 4].$$

*Proof of (3) and (4).* Write $s := m + 1 \ge 1$. Lower bound: `tick` takes $4(2s + 1) = 8m + 12$ real steps. Upper bound (macro-steps): `tick` ($2s + 1$) + `copy_m` ($2s$).
- $m = 0$ ($s = 1$): `extract_e_t` ($1$) + `clean_seek0` ($1$) + `clean_R` ($1$) + `clean_L` ($1$) $= 4$; total $9$ macro-steps ($36 \le 64 \cdot 1^2$).
- Odd $m$ ($s \ge 2$): `extract_e_t` ($s$) + `clean_seek0` ($s$) + `clean_R` ($s$) + `clean_L` ($s$) $= 4s$; total $8s + 1 \le 12s^2$ ($48s^2 \le 64s^2$).
- Even $m = 2^e(2t - 1)$ ($s \ge 3$ odd, $1 \le e, t \le (s - 1)/2$): `extract_e_t` $\le 4es + 2s \le 2s^2$; `build_T` $\le 6ts \le 3s^2$; `init_U0` $\le 5es + 2s + 2 \le 3s^2$; `run_U0` $\le (3s + 5)t \le 2s^2$ (for $s = 3, t = 1$: $14 \le 18$; for $s \ge 5$: $3s + 5 \le 4s$ and $4st \le 2s(s-1) < 2s^2$); `finish_sim` + `hit0_pad` + `clean` $= 4s + 1 \le 2s^2$. Total $\le 12s^2 + 4s + 1 \le 14s^2$, so $w(m) \le 56 s^2 \le 64(m + 1)^2$.

For (4), $\sum_{k=1}^{\infty} k^2 2^{-k} = 6$, and the exact identity $\sum_{k=1}^K k^2 2^{K-k} = 6 \cdot 2^K - (K^2 + 4K + 6)$ gives the computable tail bound
$$\sum_{m = K_0 + 1}^{\infty} 2^{-(m+1)} w(m) \le 64 \cdot \frac{(K_0 + 1)^2 + 4(K_0 + 1) + 6}{2^{K_0 + 1}} \xrightarrow{K_0 \to \infty} 0,$$
proving $\beta_0$ is computable. $\square$

**Parameter choice:** Set $B := 512$. Since $\beta_0 \le 384$ and $12\alpha \le 4$, we have $B = 512 > 384 + 48 > \beta_0 + 12\alpha$. For any finite $F \subseteq K$ and $M_0 \ge 0$, setting $\beta_{M_0} := \sum_{m=0}^{M_0} 2^{-(m+1)} w(m)$, $\alpha_F := \sum_{e \in F} 4^{-e}$, $\gamma_{M_0, F} := \frac{B}{B + \beta_{M_0} + 12\alpha_F}$, and $\eta_{M_0, F} := b \gamma_{M_0, F}$ yields
$$\gamma_{M_0, F} \ge \frac{B}{B + \beta_0 + 12\alpha} > \frac{1}{2} > \frac{1}{4}, \qquad \eta_{M_0, F} \ge b S(M) > \frac{b}{2} > \frac{b}{4} \ge 2 > \frac{1}{8}.$$

---

## 3. Exact Determination of $S(M)$ and $H(M)$

### 3.1 Lower Bounds (Explicit Configuration $c^*$)

For any $x \in \Sigma^{\mathbb{Z}}$, let $c^*(x) \in \mathcal{C}_M$ have state $q_{\mathrm{data}, 0}$, Tape 1 equal to $\$$ at cell $0$ and `0^8` everywhere else, and Tape 2 equal to $x$. For every $r \ge 1$, set $N_r := 2^r - 1$. In $j \in \{1, \dots, 2^r - 1\}$, each $m = v_2(j) \in \{0, \dots, r-1\}$ occurs exactly $2^{r-m-1}$ times, so completing $N_r$ ticks takes
$$n_r := \sum_{j=1}^{2^r - 1} \bigl(B + w(v_2(j)) + P(v_2(j))\bigr) = (2^r - 1)B + 2^r \sum_{m=0}^{r-1} 2^{-(m+1)}(w(m) + P(m)) \le 2^r(B + \beta_0 + 12\alpha).$$
During $[0, n_r)$, Tape 2 visits cells $0, \dots, (2^r - 1)B$ ($s_{n_r}^{(2)} = (2^r - 1)B + 1$), Tape 1 visits $0, \dots, r$ ($s_{n_r}^{(1)} = r + 1$), and distinct head pairs total $(2^r - 1)B + 1 + \sum_{m=0}^{r-1} 2^{r-m-1}(m+1)$. Thus
$$S^{\mathrm{sum}}(M) \ge S^{\max}(M) \ge S^{(2)}(M) \ge \lim_{r \to \infty} \frac{(2^r - 1)B}{2^r(B + \beta_0 + 12\alpha)} = \frac{B}{B + \beta_0 + 12\alpha},$$
and $S^{\mathrm{pairs}}(M) \ge \frac{B + 2}{B + \beta_0 + 12\alpha}$ (via $\sum_{m=0}^{\infty} (m+1)2^{-(m+1)} = 2$). For entropy, all $2^{b(2^r - 1)B}$ assignments to Tape 2 cells $0, \dots, (2^r - 1)B - 1$ produce distinct traces in $T_{n_r}(M)$ (since all timing and Tape 1 actions are independent of Tape 2), so
$$H_2(M) \ge \lim_{r \to \infty} \frac{b(2^r - 1)B}{2^r(B + \beta_0 + 12\alpha)} = \frac{bB}{B + \beta_0 + 12\alpha}.$$

### 3.2 Execution Decomposition and Upper Bounds

Fix any finite $F \subseteq K$ and $M_0 \ge \max(\{0\} \cup \{m_e : e \in F\})$. For any $c \in \mathcal{C}_M$ and $n \ge 1$, call $[a, a') \subseteq [0, n)$ a **good tick** if $M^a(c)$ is in $q_{\mathrm{data}, 0}$ with $\$$ under head 1, completes `data + tick + sim (+ pause) + clean` without entering `dead`, and returns to $q_{\mathrm{data}, 0}$ at step $a'$. The execution on $[0, n)$ decomposes canonically into:
- a **prefix** $R_1 = [0, t_0)$ (or $[0, n)$ if $N = 0$) containing at most two `data` blocks of total length $\le 2B$ (an optional initial block $[0, d_0)$ with $d_0$ fixed by $q_0$, and an optional single block $[s_1, s_1 + d_1)$ entered via `clean_L -> q_{\mathrm{data}, 0}` when $N = 0$ and that tick dies or is truncated at $n$), and outside them at most two non-`data` segments of total length $\le t_0$;
- **$N \ge 0$ consecutive good ticks** spanning $[t_0, t_{\mathrm{end}})$, with parameters $m_1, \dots, m_N$ and initial $(M_0+1)$-bit counter residue $r_0 \in \{0, \dots, 2^{M_0+1}-1\}$;
- a **suffix** $R_2 = [t_{\mathrm{end}}, n)$ (if $N \ge 1$), executing $\min(B, t_2)$ `data` steps followed (if $t_2 > B$) solely by non-`data` steps starting at phase $0$.

Set $\ell_j := w(m_j) + P(m_j)$, $T_{1, \le M_0} := \sum_{m_j \le M_0} \ell_j$, $T_{1, > M_0} := \sum_{m_j > M_0} \ell_j$, so $n = t_0 + NB + T_{1, \le M_0} + T_{1, > M_0} + t_2$. For each $m \in \{0, \dots, M_0\}$, $\{r_0 + 1, \dots, r_0 + N\}$ hits $2^m \pmod{2^{m+1}}$ at least $\lfloor N/2^{m+1} \rfloor > N/2^{m+1} - 1$ times, so letting $C_{M_0, F} := \sum_{m=0}^{M_0} (w(m) + P_F(m))$ (with $P_F(m) = P(m)$ for $m \in \{m_e : e \in F\}$, else $0$), we obtain
$$N \le \frac{n - t_0 - t_2 - T_{1, > M_0} + C_{M_0, F}}{B + \beta_{M_0} + 12\alpha_F}. \tag{$\star$}$$

- **Speed upper bound:** Over any non-`data` segment of length $L$, $v_2 = 0$ and Tape 1 visits $\le \lfloor L/4 \rfloor + 2$ cells. Hence $s_n^{(1)}(c) \le \frac{t_0 + t_2 + T_{1, > M_0}}{4} + M_0 + 8$ and $s_n^{(2)}(c) \le NB + 3B + 3$ (using $m_j + 2 \le 2m_j + 3 \le \ell_j/4$ for $m_j > M_0$). Applying ($\star$) and $\gamma_{M_0, F} > 1/2 > 1/4$ gives $s_n^{\mathrm{sum}}(c) \le \gamma_{M_0, F} n + O_{M_0, F}(1)$. Letting $n \to \infty$, $M_0 \to \infty$, $F \nearrow K$ yields $S^{(2)}(M) = S^{\max}(M) = S^{\mathrm{union}}(M) = S^{\mathrm{sum}}(M) = \frac{B}{B + \beta_0 + 12\alpha}$ (and analogously $S^{\mathrm{avg}} = S/2$, $S^{\mathrm{pairs}} = \frac{B+2}{B + \beta_0 + 12\alpha}$).
- **Entropy upper bound:** Every trace $u = T(c)_{|n} \in T_n(M)$ is uniquely specified by:
  1. $(t_0, t_2, N, T_{1, > M_0}) \in \{0, \dots, n\}^4$: $\le (n + 1)^4$ choices;
  2. Prefix $R_1$: starting state $q_0 \in Q_M$, optional second `data` start $s_1 \in \{\bot, 0, \dots, t_0\}$, at most $2B + 2$ Tape 2 symbols and $\lfloor t_0/4 \rfloor + 6$ initial Tape 1 symbols: $\le (n + 2) q_M \cdot 2^{b(2B + 8 + t_0/4)}$ choices;
  3. Initial residue $r_0 \in \{0, \dots, 2^{M_0 + 1} - 1\}$: $2^{M_0 + 1}$ choices;
  4. Large-tick unary codeword $W$ concatenating $1^{m_j - M_0 - 1} 0$ for each $j$ with $(r_0 + j) \equiv 0 \pmod{2^{M_0 + 1}}$; since $\ell_j \ge 8m_j + 12 > 8(m_j - M_0)$, $|W| \le \lfloor T_{1, > M_0}/8 \rfloor$, giving $\le 2^{T_{1, > M_0}/8 + 1}$ choices (and $(r_0, N, W)$ fixes all Tape 1 activity across the $N$ good ticks);
  5. Tape 2 cells $0, 1, \dots, NB$ during the $N$ good ticks (when $N \ge 1$; includes cell $NB$ even when $t_2 = 0$): $\le 2^{b(NB + 1)}$ choices;
  6. Suffix $R_2$ (when $N \ge 1, t_2 \ge 1$): starts at $q_{\mathrm{data}, 0}$, Tape 1 at $\$$, Tape 2 at cell $NB$ (already fixed in (5)); reads $\le B - 1$ new Tape 2 symbols in `data` and (if $t_2 > B$) at most $1$ further Tape 2 symbol and $\lfloor (t_2 - B)/4 \rfloor + 1$ initial Tape 1 symbols: $\le 2^{b(B + 1 + t_2/4)}$ choices.

  Multiplying (1)–(6), applying ($\star$), and using $\eta_{M_0, F} > b/2 > b/4 \ge 2 > 1/8$ gives
  $$|T_n(M)| \le (n + 1)^4(n + 2) q_M \cdot 2^{M_0 + 2 + b(3B + 10)} \cdot 2^{\eta_{M_0, F}(n + C_{M_0, F})}.$$
  Taking $\frac{1}{n} \log_2$, then $n \to \infty$, $M_0 \to \infty$, $F \nearrow K$ yields
  $$H_2(M) = \frac{bB}{B + \beta_0 + 12\alpha} = b\, S(M), \qquad H_e(M) = (\ln 2)\, H_2(M) = (b \ln 2)\, S(M).$$

## 4. Uncomputability, Right-C.E. Property, Irrationality, and Degree

**Lemma 3.** $\alpha$ is left-c.e., uncomputable, and $\alpha \equiv_T K \equiv_T 0'$.

*Proof.* Letting $K_s := \{e \in \{1, \dots, s\} : U_0(1^e) \text{ halts in} \le s \text{ steps}\}$, $q_s := \sum_{e \in K_s} 4^{-e}$ is computable, nondecreasing, and converges to $\alpha$. Conversely, given an oracle for $\alpha$, decide $e \in K$ inductively for $e = 1, 2, \dots$ maintaining $A_e := \sum_{j < e,\, j \in K} 4^{-j}$: obtain $q \in \mathbb{Q}$ with $|q - \alpha| < \frac{1}{8} 4^{-e}$ and test $d_e := 4^e(q - A_e) > \frac{1}{2}$. Since $0 \le \sum_{j > e, j \in K} 4^{-j} \le \frac{1}{3} 4^{-e}$, $e \notin K \implies d_e < \frac{1}{3} + \frac{1}{8} = \frac{11}{24} < \frac{1}{2}$ while $e \in K \implies d_e > 1 - \frac{1}{8} = \frac{7}{8} > \frac{1}{2}$. Thus $K \le_T \alpha \le_T K$. $\square$

**Corollary 4.** Since $B = 512$ and $\beta_0, \ln 2 > 0$ are computable, $x \mapsto \frac{b B \ln 2}{B + \beta_0 + 12x}$ is a strictly decreasing computable bijection on $[0, 1/3]$ with computable inverse. Choosing computable rational upper bounds $u_s \searrow \ln 2$, the computable nonincreasing sequence $u_s \cdot \frac{bB}{B + \beta_s + 12q_s} \searrow H_e(M)$ shows $H_e(M)$ is **right-c.e. ($\Pi^0_1$)**; moreover $H_e(M) \equiv_T \alpha \equiv_T K \equiv_T 0'$, so $H_e(M)$ is **uncomputable** and hence **irrational**.

---

# Part II: Continuous Rational Piecewise-Affine Embedding in Dimension $d = 6$

Identify $Q_M = \{0, \dots, q_M - 1\}$ ($q_M \ge 2$) and $\Sigma = \{0, \dots, s_M - 1\}$ ($s_M = 2^b \ge 256$), and set
$$B_Q := 2q_M - 1 \ge 3, \qquad R := 2s_M - 1 \ge 511.$$
*(We work first on $[0, 1]^6$ and conjugate to $[-1, 1]^6$ at the end via $\psi(x) = 2x - 1$.)*

## 5. Cantor Encoding, 5D Freudenthal Extension, and Trap Coordinate

### 5.1 Cantor Encoding and Exact Transition Map $\Theta$

Define closed rational intervals
$$J_r := \left[\frac{2r}{B_Q},\; \frac{2r + 1}{B_Q}\right] \quad (r \in Q_M), \qquad I_a := \left[\frac{2a}{R},\; \frac{2a + 1}{R}\right] \quad (a \in \Sigma),$$
the base-$R$ Cantor set $C_{s_M} := \left\{\sum_{k=0}^{\infty} \frac{2\sigma_k}{R^{k+1}} : \sigma_k \in \Sigma\right\} \subseteq \bigcup_{a \in \Sigma} I_a \subseteq [0, 1]$, and the compact union of $q_M s_M^4$ pairwise-disjoint closed rational boxes
$$A_{\mathrm{dom}} := \left(\bigcup_{r \in Q_M} J_r\right) \times \left(\bigcup_{a \in \Sigma} I_a\right)^4 \subseteq [0, 1]^5.$$
Each box $B(r, d_1, a_1, d_2, a_2) := J_r \times I_{d_1} \times I_{a_1} \times I_{d_2} \times I_{a_2}$ is separated from every other box by Euclidean distance $\ge \min(1/B_Q, 1/R)$.

For $v = (q, x_1, y_1, x_2, y_2) \in B(r, d_1, a_1, d_2, a_2)$, let $\delta_M(r, a_1, a_2) = (r', c_1, c_2, \mu_1, \mu_2)$ ($\mu_i \in \{-1, 0, +1\}$). Write $\hat{x}_i := R x_i - 2d_i \in [0, 1]$ and $\hat{y}_i := R y_i - 2a_i \in [0, 1]$, and define $\Theta(v) = (q', x_1', y_1', x_2', y_2')$ by $q' := \frac{2r'}{B_Q}$ and, for each tape $i \in \{1, 2\}$:
$$(x_i', y_i') := \begin{cases} \left(x_i,\; \dfrac{2c_i + \hat{y}_i}{R}\right) & \text{if } \mu_i = 0, \\[8pt] \left(\dfrac{2c_i + x_i}{R},\; \hat{y}_i\right) & \text{if } \mu_i = +1, \\[8pt] \left(\hat{x}_i,\; \dfrac{2d_i}{R} + \dfrac{2c_i + \hat{y}_i}{R^2}\right) & \text{if } \mu_i = -1. \end{cases}$$
Since $x_i, \hat{x}_i, \hat{y}_i \in [0, 1]$ and $c_i, d_i \in \{0, \dots, s_M - 1\}$, we have $x_i', y_i' \in [0, 1]$ (in fact in $\bigcup_a I_a$ when $x_i, y_i \in C_{s_M}$), so $\Theta$ is an exact rational affine map from each box $B \subseteq A_{\mathrm{dom}}$ into $[0, 1]^5$.

On the Cantor slice, define $\Phi : \mathcal{C}_M \to \left\{\frac{2r}{B_Q} : r \in Q_M\right\} \times C_{s_M}^4 \subseteq A_{\mathrm{dom}}$ by
$$\Phi(r, \sigma^{(1)}, \sigma^{(2)}) := \left(\frac{2r}{B_Q},\; \sum_{k=0}^\infty \frac{2\sigma^{(1)}(-1-k)}{R^{k+1}},\; \sum_{k=0}^\infty \frac{2\sigma^{(1)}(k)}{R^{k+1}},\; \sum_{k=0}^\infty \frac{2\sigma^{(2)}(-1-k)}{R^{k+1}},\; \sum_{k=0}^\infty \frac{2\sigma^{(2)}(k)}{R^{k+1}}\right).$$
Direct substitution checks all three cases $\mu_i \in \{-1, 0, +1\}$:
- $\mu_i = 0$: $\sigma'^{(i)}(0) = c_i$ and all other cells unchanged $\implies (x_i', y_i') = (x_i, (2c_i + \hat{y}_i)/R)$.
- $\mu_i = +1$: $\sigma'^{(i)}(-1) = c_i$, $\sigma'^{(i)}(-1-k) = \sigma^{(i)}(-k)$ ($k \ge 1$), $\sigma'^{(i)}(k) = \sigma^{(i)}(k+1)$ ($k \ge 0$) $\implies (x_i', y_i') = ((2c_i + x_i)/R, \hat{y}_i)$.
- $\mu_i = -1$: $\sigma'^{(i)}(-1-k) = \sigma^{(i)}(-2-k)$ ($k \ge 0$), $\sigma'^{(i)}(0) = \sigma^{(i)}(-1) = d_i$, $\sigma'^{(i)}(1) = c_i$, $\sigma'^{(i)}(k) = \sigma^{(i)}(k-1)$ ($k \ge 2$) $\implies (x_i', y_i') = (\hat{x}_i, \frac{2d_i}{R} + \frac{2c_i + \hat{y}_i}{R^2})$.

Hence $\Phi$ is a homeomorphism onto its compact image $\Phi(\mathcal{C}_M)$ and satisfies $\Phi \circ M = \Theta \circ \Phi$.

### 5.2 Continuous Rational Piecewise-Affine Extension via 5D Freudenthal Triangulation

The breakpoints $\{k/B_Q : 0 \le k \le B_Q\}$ on axis $0$ and $\{k/R : 0 \le k \le R\}$ on axes $1$–$4$ partition $[0, 1]^5$ into $B_Q R^4$ closed cubical grid cells. Every grid vertex has axis-$0$ coordinate in $\bigcup_{r \in Q_M} \{2r/B_Q, (2r+1)/B_Q\}$ and axis-$i$ coordinate in $\bigcup_{a \in \Sigma} \{2a/R, (2a+1)/R\}$ ($i = 1, \dots, 4$), so **every grid vertex lies in a unique closed box of $A_{\mathrm{dom}}$** (boxes are pairwise disjoint and their endpoints exhaust the grid).

Triangulate each grid cell $C$ (with normalized local coordinates $u = (u_0, u_1, u_2, u_3, u_4) \in [0, 1]^5$) by the **5D Freudenthal (Kuhn) triangulation** into $5! = 120$ closed 5-simplices
$$\Delta_\pi := \{u \in [0, 1]^5 : 0 \le u_{\pi(0)} \le u_{\pi(1)} \le u_{\pi(2)} \le u_{\pi(3)} \le u_{\pi(4)} \le 1\} \qquad (\pi \in S_5).$$
The $6$ vertices of $\Delta_\pi$ are $v_k$ ($k = 0, \dots, 5$) with $v_k[\pi(j)] = 0$ for $j < 5 - k$ and $1$ for $j \ge 5 - k$, giving unique affine barycentric weights $w_0 = 1 - u_{\pi(4)}$, $w_k = u_{\pi(5-k)} - u_{\pi(4-k)}$ ($1 \le k \le 4$), $w_5 = u_{\pi(0)}$. Extend $\Theta$ affinely on each simplex $\Delta_\pi$ from its $6$ grid vertices: $\Theta(u) := \sum_{k=0}^5 w_k \Theta(v_k)$.
- **Global continuity:** On any shared facet (setting some axis $u_i = 0$ or $1$), restricting the permutations $\pi \in S_5$ to the remaining $4$ coordinates induces the exact same $4! = 24$ 4-simplices on both adjacent cells (the 4D Freudenthal triangulation of the face), and lower-dimensional faces likewise inherit identical total-order triangulations. Since the affine values on a face depend only on its vertex values (which agree uniquely on every grid vertex), $\Theta : [0, 1]^5 \to [0, 1]^5$ is globally continuous.
- **Rational piecewise-affine:** Each simplex is defined by finitely many rational linear inequalities ($0 \le u_{\pi(0)}$, $u_{\pi(j)} \le u_{\pi(j+1)}$, $u_{\pi(4)} \le 1$), and $\Theta$ takes rational values at all grid vertices, so the graph of $\Theta$ is a finite union of rational closed convex polyhedra (hence rational semilinear in the sense of Koiran §2.2).
- **Range and exact agreement on $A_{\mathrm{dom}}$:** By convexity, $\Theta([0, 1]^5) \subseteq [0, 1]^5$. On any box $B \subseteq A_{\mathrm{dom}}$, the original definition of $\Theta$ is already affine on $B$, so its affine interpolation on every simplex inside $B$ reproduces it identically.

### 5.3 Trap Coordinate ($d = 6$)

For any integer $c \ge 2$, let $B_c := 2c - 1$ and define the continuous rational piecewise-affine bump function $b_c : [0, 1] \to [0, 1]$ by
$$b_c(x) := \begin{cases} 0 & \text{if } x \in \left[\dfrac{2a}{B_c}, \dfrac{2a+1}{B_c}\right] \text{ for some } a \in \{0, \dots, c - 1\}, \\[6pt] \min\!\left(2B_c\!\left(x - \dfrac{2a+1}{B_c}\right),\; 2B_c\!\left(\dfrac{2a+2}{B_c} - x\right)\right) & \text{if } x \in \left[\dfrac{2a+1}{B_c}, \dfrac{2a+2}{B_c}\right] \text{ for some } a \in \{0, \dots, c - 2\}. \end{cases}$$
Then $b_c$ is continuous, rational PWA, takes values in $[0, 1]$ (peaking at $1$ on each gap midpoint), and satisfies $b_c(x) = 0 \iff x \in \bigcup_{a=0}^{c-1} [2a/B_c, (2a+1)/B_c]$. Set
$$g(q, x_1, y_1, x_2, y_2) := \max\bigl(b_{q_M}(q),\; b_{s_M}(x_1),\; b_{s_M}(y_1),\; b_{s_M}(x_2),\; b_{s_M}(y_2)\bigr),$$
so $g : [0, 1]^5 \to [0, 1]$ is continuous, rational PWA, and satisfies $g(v) = 0 \iff v \in A_{\mathrm{dom}}$.

Define $F : [0, 1]^6 \to [0, 1]^6$ for $(v, e) \in [0, 1]^5 \times [0, 1]$ by
$$F(v, e) := \bigl(\min(\Theta_0(v), 1 - e),\; \min(\Theta_1(v), 1 - e),\; \min(\Theta_2(v), 1 - e),\; \min(\Theta_3(v), 1 - e),\; \min(\Theta_4(v), 1 - e),\; \min(1, 2e + g(v))\bigr).$$
Because pointwise $\min$ and $\max$ preserve continuity and rational semilinearity (splitting on finitely many rational linear inequalities $L_1(z) \le L_2(z)$ vs $L_2(z) \le L_1(z)$), $F$ is continuous, rational piecewise-affine, and maps $[0, 1]^6$ into $[0, 1]^6$.

---

## 6. Exact Topological Entropy: $h_{\mathrm{top}}(F) = H_e(M)$

Recall Koiran §2.1 (p. 352): using Euclidean distance $d$ on $[0, 1]^6$ and $d_n(z, z') := \max_{0 \le t \le n} d(F^t(z), F^t(z'))$, let $r_n(\varepsilon, F)$ be the minimum size of an $(n, \varepsilon)$-spanning set and $s_n(\varepsilon, F)$ the maximum size of an $(n, \varepsilon)$-separated set; then
$$h_{\mathrm{top}}(F) = \lim_{\varepsilon \to 0^+} \limsup_{n \to \infty} \frac{\ln r_n(\varepsilon, F)}{n} = \lim_{\varepsilon \to 0^+} \limsup_{n \to \infty} \frac{\ln s_n(\varepsilon, F)}{n}.$$

### 6.1 Lower Bound: $h_{\mathrm{top}}(F) \ge H_e(M)$

Let $\mathcal{C} := \Phi(\mathcal{C}_M) \times \{0\} \subseteq A_{\mathrm{dom}} \times \{0\}$. On $\mathcal{C}$, $g(v) = 0$ and $1 - e = 1 \ge \Theta_i(v)$, so $F(v, 0) = (\Theta(v), 0)$. Thus $\widehat{\Phi}(c) := (\Phi(c), 0)$ satisfies $F \circ \widehat{\Phi} = \widehat{\Phi} \circ M$.

Set $\delta_0 := \frac{1}{2}\min(1/B_Q, 1/R) > 0$. For each $n \ge 1$ and each trace $u \in T_{n+1}(M)$, pick $c_u \in \mathcal{C}_M$ with $T(c_u)_{|n+1} = u$. If $u \neq u' \in T_{n+1}(M)$, then for some $t \in \{0, \dots, n\}$, the triples $(q_t, a_{1,t}, a_{2,t})$ of $u$ and $u'$ differ in at least one coordinate. The corresponding coordinates of $F^t(\widehat{\Phi}(c_u))$ and $F^t(\widehat{\Phi}(c_{u'}))$ lie in distinct closed intervals ($J_r \neq J_{r'}$ or $I_a \neq I_{a'}$), which are separated by at least $\min(1/B_Q, 1/R) = 2\delta_0 > \delta_0$. Hence $d_n(\widehat{\Phi}(c_u), \widehat{\Phi}(c_{u'})) > \delta_0$, so $s_n(\delta_0, F) \ge |T_{n+1}(M)|$. Therefore
$$h_{\mathrm{top}}(F) \ge \limsup_{n \to \infty} \frac{\ln |T_{n+1}(M)|}{n} = \lim_{n \to \infty} \frac{n+1}{n} \frac{\ln |T_{n+1}(M)|}{n+1} = H_e(M).$$

### 6.2 Non-Wandering Set $\Omega(F)$

Define $A_\infty := \bigcap_{t=0}^{\infty} \Theta^{-t}(A_{\mathrm{dom}})$, $p^* := (0, 0, 0, 0, 0, 1)$, and $Y := (A_\infty \times \{0\}) \cup \{p^*\}$. Since $A_{\mathrm{dom}}$ is closed and $\Theta$ is continuous, $A_\infty$ is compact with $\Theta(A_\infty) \subseteq A_\infty$; since $g(0) = 0$ and $\min(\Theta_i(0), 0) = 0$, $F(p^*) = p^*$, so $Y$ is compact and $F(Y) \subseteq Y$. Notice that along every orbit $(v_t, e_t) := F^t(v_0, e_0)$, $g \ge 0$ implies $e_{t+1} = \min(1, 2e_t + g(v_t)) \ge \min(1, 2e_t) \ge e_t$.

We show $\Omega(F) \subseteq Y$ by exhibiting a wandering open neighborhood $U$ ($F^t(U) \cap U = \emptyset$ for all $t \ge 1$) around every $(v_0, e_0) \in [0, 1]^6 \setminus Y$:
1. **Case $0 < e_0 < 1$:** Put $\delta := \frac{1}{2}\min(e_0/3, 1 - e_0) > 0$ and $U := [0, 1]^5 \times (e_0 - \delta, e_0 + \delta)$. Note $e_0 + \delta < 1$ and $2(e_0 - \delta) \ge \frac{5}{3} e_0 > \frac{7}{6} e_0 \ge e_0 + \delta$. For any $(w, s) \in U$, $s_1 \ge \min(1, 2(e_0 - \delta)) > e_0 + \delta$, and by monotonicity $s_t > e_0 + \delta$ for all $t \ge 1$, so $F^t(U) \cap U = \emptyset$.
2. **Case $e_0 = 1$ and $v_0 \neq 0$:** Put $\eta := \|v_0\|_\infty / 2 > 0$. Since $v_0 \in [0, 1]^5$, we have $\|v_0\|_\infty \le 1$, hence $\eta \le 1/2$, so $1 - \eta \ge 1/2$. Set $U := \{w \in [0, 1]^5 : \|w - v_0\|_\infty < \eta\} \times (1 - \eta, 1]$. For every $(w, s) \in U$, $s > 1 - \eta \ge 1/2$ implies $2s + g(w) > 1$, so $s_1 = 1$ (hence $s_t = 1$ and $v_t = 0$ for all $t \ge 2$), and $\|v_1\|_\infty \le 1 - s < \eta$. Meanwhile every $(w', s') \in U$ satisfies $\|w'\|_\infty > \|v_0\|_\infty - \eta = \eta$. Thus $F^t(U) \cap U = \emptyset$ for all $t \ge 1$.
3. **Case $e_0 = 0$ and $v_0 \notin A_\infty$:** Let $k \ge 0$ be minimal with $\Theta^k(v_0) \notin A_{\mathrm{dom}}$. Then $F^t(v_0, 0) = (\Theta^t(v_0), 0)$ for $0 \le t \le k$, $\gamma := g(\Theta^k(v_0)) > 0$, and $e_{k+1}(v_0, 0) = \min(1, \gamma) > 0$. Also $F^t(v_0, 0) \neq (v_0, 0)$ for all $1 \le t \le k$ (otherwise $v_0$ would be periodic and remain in $A_{\mathrm{dom}}$ forever, contradicting $\Theta^k(v_0) \notin A_{\mathrm{dom}}$). By Hausdorffness and continuity of $F, F^2, \dots, F^{k+1}$, choose an open neighborhood $U$ of $(v_0, 0)$ with $e$-coordinates strictly below $\frac{1}{2}\min(1, \gamma)$ such that $F^t(U) \cap U = \emptyset$ for $1 \le t \le k$ and $e$-coordinates of $F^{k+1}(U)$ exceed $\frac{1}{2}\min(1, \gamma)$. By monotonicity of $e_t$, $F^t(U) \cap U = \emptyset$ for all $t \ge k + 1$ as well.

### 6.3 Variational Principle Reduction to $\Theta|_{A_\infty}$

Let $\mu$ be any $F$-invariant Borel probability measure on $[0, 1]^6$ ($\mu \circ F^{-1} = \mu$). For any wandering open set $U$ ($F^t(U) \cap U = \emptyset$ for all $t \ge 1$), the preimages $\{F^{-n}(U)\}_{n \ge 0}$ are pairwise disjoint: if $z \in F^{-m}(U) \cap F^{-n}(U)$ with $m < n$, then $F^m(z) \in U$ and $F^{n-m}(F^m(z)) = F^n(z) \in U$, a contradiction. By invariance and countable additivity, $\sum_{n=0}^\infty \mu(U) = \sum_{n=0}^\infty \mu(F^{-n}(U)) \le 1$, so $\mu(U) = 0$. Since $[0, 1]^6 \setminus Y \subseteq [0, 1]^6 \setminus \Omega(F)$ is a countable union of wandering open sets (by second-countability), $\mu(Y) \ge \mu(\Omega(F)) = 1$.

By the Variational Principle for arbitrary continuous (not necessarily invertible) self-maps of compact metric spaces (Walters 1982, Theorem 8.6),
$$h_{\mathrm{top}}(F) = \sup_{\mu} h_\mu(F) = \sup_{\mu} h_\mu(F|_Y) \le h_{\mathrm{top}}(F|_Y),$$
since $F(Y) \subseteq Y$ and $\mu(Y) = 1$ imply $F^{-k}(A) \cap Y = (F|_Y)^{-k}(A \cap Y)$ for all Borel sets $A$, so $h_\mu(F) = h_\mu(F|_Y)$. Finally, if $S \subseteq A_\infty$ is an $(n, \varepsilon)$-spanning set for $\Theta|_{A_\infty}$, then $(S \times \{0\}) \cup \{p^*\}$ is an $(n, \varepsilon)$-spanning set for $F|_Y$ (as $F(v, 0) = (\Theta(v), 0)$ on $A_\infty$ and $F(p^*) = p^*$). Thus $r_n(\varepsilon, F|_Y) \le r_n(\varepsilon, \Theta|_{A_\infty}) + 1 \le 2 r_n(\varepsilon, \Theta|_{A_\infty})$, giving $h_{\mathrm{top}}(F) \le h_{\mathrm{top}}(F|_Y) \le h_{\mathrm{top}}(\Theta|_{A_\infty})$.

### 6.4 Upper Bound: $h_{\mathrm{top}}(\Theta|_{A_\infty}) \le H_e(M)$

Fix $\varepsilon > 0$ and $n \ge 1$. For each $v \in A_\infty$, let $\tau_{n+1}(v) := ((r_t, d_{1,t}, a_{1,t}, d_{2,t}, a_{2,t}))_{t=0}^n$ record the unique box $B(r_t, d_{1,t}, a_{1,t}, d_{2,t}, a_{2,t}) \subseteq A_{\mathrm{dom}}$ containing $\Theta^t(v) = (q^{(t)}(v), x_1^{(t)}(v), y_1^{(t)}(v), x_2^{(t)}(v), y_2^{(t)}(v))$, and let $\mathcal{T}_{n+1}(M) := \{\tau_{n+1}(v) : v \in A_\infty\}$. From $\tau_{n+1}(v)$, define $\delta_M(r_t, a_{1,t}, a_{2,t}) = (r'_t, c_{1,t}, c_{2,t}, \mu_1(t), \mu_2(t))$, the head positions $p_i(0) := 0$, $p_i(t+1) := p_i(t) + \mu_i(t)$, running extrema $m_i(t) := \min_{0 \le s \le t} p_i(s)$, $M_i(t) := \max_{0 \le s \le t} p_i(s)$, and overall extrema $L_i := m_i(n) \le 0$, $R_i := M_i(n) \ge 0$. Set $u(\tau_{n+1}) := ((r_t, a_{1,t}, a_{2,t}))_{t=0}^n$.

**Lemma 5 (Realizability and injectivity: $|\mathcal{T}_{n+1}(M)| \le s_M^2 |T_{n+1}(M)|$).** For every $\tau_{n+1} = \tau_{n+1}(v) \in \mathcal{T}_{n+1}(M)$:
1. $u(\tau_{n+1}) \in T_{n+1}(M)$;
2. There exist unique initial symbols $c_0^{(i)}(j) \in \Sigma$ for $j \in [L_i - 1, R_i]$ ($i \in \{1, 2\}$) such that the map $\tau_{n+1} \mapsto (u(\tau_{n+1}), c_0^{(1)}(L_1 - 1), c_0^{(2)}(L_2 - 1))$ is injective. Hence $|\mathcal{T}_{n+1}(M)| \le s_M^2 |T_{n+1}(M)|$.

*Proof.* First observe that since $\Theta^{t+1}(v)$ lands in $J_{r_{t+1}}$ while $q^{(t+1)}(v) = 2r'_t/B_Q$, we have $r_{t+1} = r'_t$ for all $0 \le t < n$. Fix $i \in \{1, 2\}$. Define $c_0^{(i)}(j) \in \Sigma$ on $[L_i - 1, R_i]$ without overlap:
- $c_0^{(i)}(0) := a_{i,0}$ and $c_0^{(i)}(-1) := d_{i,0}$;
- for each $j \in [1, R_i]$, let $t_j \in \{1, \dots, n\}$ be the unique minimal time with $p_i(t_j) = j$ (which exists by discrete intermediate value, as $p_i(0) = 0$, $\max p_i = R_i$, and $|p_i(t+1) - p_i(t)| \le 1$, so $M_i(t_j) = M_i(t_j - 1) + 1$), and set $c_0^{(i)}(j) := a_{i, t_j}$;
- for each $j \in [L_i - 1, -2]$, let $s_j \in \{1, \dots, n\}$ be the unique minimal time with $p_i(s_j) - 1 = j$ (so $m_i(s_j) = m_i(s_j - 1) - 1$), and set $c_0^{(i)}(j) := d_{i, s_j}$.

Extend $c_0^{(i)}(j) := 0 \in \Sigma$ for all $j \notin [L_i - 1, R_i]$, and let $(r_t^*, c_t^{(i)})$ denote the simulated tape contents (in absolute cell coordinates, head at $p_i(t)$) of $M$ started at $(r_0, c_0^{(1)}, c_0^{(2)})$. We prove by induction on $t = 0, \dots, n$ that $r_t^* = r_t$, $c_t^{(i)}(p_i(t) - 1) = d_{i,t}$, $c_t^{(i)}(p_i(t)) = a_{i,t}$, and there exist $\zeta_t, \eta_t \in [0, 1]$ such that
$$x_i^{(t)}(v) = \sum_{j = m_i(t) - 1}^{p_i(t) - 1} \frac{2 c_t^{(i)}(j)}{R^{p_i(t) - j}} + \frac{\zeta_t}{R^{p_i(t) - m_i(t) + 1}}, \qquad y_i^{(t)}(v) = \sum_{j = p_i(t)}^{M_i(t)} \frac{2 c_t^{(i)}(j)}{R^{j - p_i(t) + 1}} + \frac{\eta_t}{R^{M_i(t) - p_i(t) + 1}},$$
with $\zeta_t$ unchanged whenever $m_i(t) = m_i(t-1)$ and $\eta_t$ unchanged whenever $M_i(t) = M_i(t-1)$.
- *Base ($t = 0$):* $m_i(0) = M_i(0) = p_i(0) = 0$; $r_0^* = r_0$, $c_0^{(i)}(-1) = d_{i,0}$, $c_0^{(i)}(0) = a_{i,0}$; take $\zeta_0 = \hat{x}_i^{(0)}(v) \in [0, 1]$ and $\eta_0 = \hat{y}_i^{(0)}(v) \in [0, 1]$.
- *Step ($t \to t+1$):* By IH, $r_t^* = r_t$, $a_{i,t} = c_t^{(i)}(p_i(t))$, $d_{i,t} = c_t^{(i)}(p_i(t)-1)$, so $M$ executes the exact transition $(r'_t, c_{1,t}, c_{2,t}, \mu_1(t), \mu_2(t))$, giving $r_{t+1}^* = r'_t = r_{t+1}$, $c_{t+1}^{(i)}(p_i(t)) = c_{i,t}$, and $c_{t+1}^{(i)}(j) = c_t^{(i)}(j)$ for $j \neq p_i(t)$. Check the affine update in all three cases:
  - $\mu_i(t) = 0$: $p_i, m_i, M_i$ unchanged; $x_i^{(t+1)} = x_i^{(t)}$ ($\zeta_{t+1} = \zeta_t$) and $y_i^{(t+1)} = (2c_{i,t} + \hat{y}_i^{(t)})/R$ replaces $a_{i,t}$ by $c_{i,t}$ ($\eta_{t+1} = \eta_t$).
  - $\mu_i(t) = +1$: $p_i(t+1) = p_i(t) + 1$, $m_i$ unchanged; $x_i^{(t+1)} = (2c_{i,t} + x_i^{(t)})/R$ prepends $c_{i,t}$ at $p_i(t)$ ($\zeta_{t+1} = \zeta_t$). For $y_i^{(t+1)} = \hat{y}_i^{(t)}$: if $p_i(t+1) \le M_i(t)$, then $M_i$ is unchanged and the leading digit of $y_i^{(t+1)}$ is $c_{t+1}^{(i)}(p_i(t+1))$ with $\eta_{t+1} = \eta_t$; if $p_i(t+1) = M_i(t) + 1$, then $t + 1 = t_{M_i(t+1)}$, $y_i^{(t+1)} = \eta_t \in I_{a_{i,t+1}}$ (as $\Theta^{t+1}(v) \in A_{\mathrm{dom}}$), and $c_{t+1}^{(i)}(M_i(t+1)) = c_0^{(i)}(M_i(t+1)) = a_{i,t+1}$ with $\eta_{t+1} := \hat{y}_i^{(t+1)}(v) \in [0, 1]$.
  - $\mu_i(t) = -1$: $p_i(t+1) = p_i(t) - 1$, $M_i$ unchanged; $y_i^{(t+1)} = 2d_{i,t}/R + (2c_{i,t} + \hat{y}_i^{(t)})/R^2$ replaces $a_{i,t}$ by $c_{i,t}$ and prepends $d_{i,t} = c_{t+1}^{(i)}(p_i(t)-1)$ ($\eta_{t+1} = \eta_t$). For $x_i^{(t+1)} = \hat{x}_i^{(t)}$: if $p_i(t+1) \ge m_i(t)$, then $m_i$ is unchanged and the leading digit is $c_{t+1}^{(i)}(p_i(t+1)-1)$ with $\zeta_{t+1} = \zeta_t$; if $p_i(t+1) = m_i(t) - 1$, then $t + 1 = s_{m_i(t+1)-1}$, $x_i^{(t+1)} = \zeta_t \in I_{d_{i,t+1}}$, and $c_{t+1}^{(i)}(m_i(t+1)-1) = c_0^{(i)}(m_i(t+1)-1) = d_{i,t+1}$ with $\zeta_{t+1} := \hat{x}_i^{(t+1)}(v) \in [0, 1]$.
  Whenever the leading digit is already given by $c_{t+1}^{(i)}$, the remainder term lies in $[0, 1/R]$ (since $\zeta_{t+1}, \eta_{t+1} \in [0, 1]$), so the coordinate lies strictly inside the closed interval $I_{c_{t+1}^{(i)}(\cdot)}$; since the intervals $I_a$ are pairwise disjoint, this forces $d_{i, t+1} = c_{t+1}^{(i)}(p_i(t+1) - 1)$ and $a_{i, t+1} = c_{t+1}^{(i)}(p_i(t+1))$.

By induction, the simulated run realizes $u(\tau_{n+1}) \in T_{n+1}(M)$ (proving (1)). For (2), $u(\tau_{n+1})$ uniquely determines all $r_t, a_{i,t}, c_{i,t}, \mu_i(t)$, hence all $p_i(t), m_i(t), M_i(t), L_i, R_i$, hence $c_0^{(i)}(j)$ for every $j \in [0, R_i]$ directly by definition — and likewise for every $j \in [L_i, -1]$, since the minimal visit time $t_j \in \{1, \dots, n\}$ with $p_i(t_j) = j$ (which exists by discrete intermediate value) finds cell $j$ unwritten prior to $t_j$, so $c_0^{(i)}(j) = c_{t_j}^{(i)}(j) = a_{i, t_j}$ is uniquely fixed by $u(\tau_{n+1})$. Together with $(c_0^{(1)}(L_1 - 1), c_0^{(2)}(L_2 - 1))$, the entire initial tape $c_0^{(i)}$ on $[L_i - 1, R_i]$ is uniquely fixed, so running $M$ recovers $d_{i,t} = c_t^{(i)}(p_i(t) - 1)$ for all $0 \le t \le n$, uniquely reconstructing $\tau_{n+1}$. $\square$

**Lemma 6 (Tail contraction and spanning-set bound).** Fix $\tau_{n+1} \in \mathcal{T}_{n+1}(M)$, and choose $t_{i,L}, t_{i,R} \in \{0, \dots, n\}$ with $p_i(t_{i,L}) = L_i$ and $p_i(t_{i,R}) = R_i$ ($i \in \{1, 2\}$). For every $v \in A_\infty$ with $\tau_{n+1}(v) = \tau_{n+1}$, set
$$\xi_{i,L}(v) := \hat{x}_i^{(t_{i,L})}(v) \in [0, 1], \qquad \xi_{i,R}(v) := \hat{y}_i^{(t_{i,R})}(v) \in [0, 1].$$
Then for any $v, w \in A_\infty$ sharing $\tau_{n+1}$ and every $t \in \{0, \dots, n\}$:
- $q^{(t)}(v) = q^{(t)}(w)$ for all $t \ge 1$ (and $|q^{(0)}(v) - q^{(0)}(w)| \le 1/B_Q$);
- $x_i^{(t)}(v) - x_i^{(t)}(w) = R^{-(p_i(t) - L_i + 1)}\bigl(\xi_{i,L}(v) - \xi_{i,L}(w)\bigr)$;
- $y_i^{(t)}(v) - y_i^{(t)}(w) = R^{-(R_i - p_i(t) + 1)}\bigl(\xi_{i,R}(v) - \xi_{i,R}(w)\bigr)$.

*Proof.* Write $\Delta f^{(t)} := f^{(t)}(v) - f^{(t)}(w)$. Because $v$ and $w$ share $(r_t, d_{1,t}, a_{1,t}, d_{2,t}, a_{2,t})$ and hence $(c_{1,t}, c_{2,t}, \mu_1(t), \mu_2(t))$, all additive constants cancel at every step: $\Delta \hat{x}_i^{(t)} = R\, \Delta x_i^{(t)}$ and $\Delta \hat{y}_i^{(t)} = R\, \Delta y_i^{(t)}$. Thus for all $0 \le t < n$:
$$\Delta x_i^{(t+1)} = R^{-\mu_i(t)}\, \Delta x_i^{(t)} = R^{p_i(t) - p_i(t+1)}\, \Delta x_i^{(t)}, \qquad \Delta y_i^{(t+1)} = R^{\mu_i(t)}\, \Delta y_i^{(t)} = R^{p_i(t+1) - p_i(t)}\, \Delta y_i^{(t)},$$
checked directly for $\mu_i(t) = 0$ ($R^0, R^0$), $\mu_i(t) = +1$ ($R^{-1}, R^{+1}$), and $\mu_i(t) = -1$ ($R^{+1}, R^{-2}\cdot R = R^{-1}$). Telescoping between $t$ and $t_{i,L}$ (resp. $t_{i,R}$), and substituting $\Delta x_i^{(t_{i,L})} = R^{-1}(\xi_{i,L}(v) - \xi_{i,L}(w))$ and $\Delta y_i^{(t_{i,R})} = R^{-1}(\xi_{i,R}(v) - \xi_{i,R}(w))$, yields both identities identically (for both $t \ge t_{i,L}$ and $t < t_{i,L}$, and symmetrically for $t_{i,R}$). $\square$

Now let $m_\varepsilon := \lceil 3/\varepsilon \rceil$, and partition $[0, 1]$ into $m_\varepsilon$ closed subintervals of length $1/m_\varepsilon \le \varepsilon/3$. Assign to each $v \in A_\infty$ the tuple consisting of $\tau_{n+1}(v) \in \mathcal{T}_{n+1}(M)$ together with the 5 subinterval indices of $(q^{(0)}(v), \xi_{1,L}(v), \xi_{1,R}(v), \xi_{2,L}(v), \xi_{2,R}(v)) \in [0, 1]^5$. Any two $v, w \in A_\infty$ in the same class satisfy, for every $t \in \{0, \dots, n\}$:
- $|\Delta q^{(t)}| \le \varepsilon/3$ (in fact $0$ for $t \ge 1$), and
- since $p_i(t) - L_i + 1 \ge 1$, $R_i - p_i(t) + 1 \ge 1$, and $R \ge 3$, $|\Delta x_i^{(t)}| \le R^{-1}(\varepsilon/3) \le \varepsilon/9$ and $|\Delta y_i^{(t)}| \le R^{-1}(\varepsilon/3) \le \varepsilon/9$.

Therefore the Euclidean distance satisfies
$$d(\Theta^t(v), \Theta^t(w)) \le \sqrt{\left(\frac{\varepsilon}{3}\right)^2 + 4\left(\frac{\varepsilon}{9}\right)^2} = \frac{\sqrt{13}}{9}\,\varepsilon < \varepsilon \qquad (\text{as } 13 < 81).$$
Picking one representative from each nonempty class gives an $(n, \varepsilon)$-spanning set of size at most $m_\varepsilon^5 |\mathcal{T}_{n+1}(M)| \le m_\varepsilon^5 s_M^2 |T_{n+1}(M)|$ (by Lemma 5). Hence
$$h_{\mathrm{top}}(\Theta|_{A_\infty}) \le \lim_{\varepsilon \to 0^+} \limsup_{n \to \infty} \frac{\ln(m_\varepsilon^5 s_M^2 |T_{n+1}(M)|)}{n} = \lim_{n \to \infty} \frac{\ln |T_{n+1}(M)|}{n} = H_e(M).$$

## 7. Completion of Proof (Conjugation to $[-1, 1]^6$)

Combining §§6.1–6.4 gives $h_{\mathrm{top}}(F) = H_e(M)$. Define the affine homeomorphism $\psi : [0, 1]^6 \to [-1, 1]^6$ by $\psi(z) := 2z - \mathbf{1}$ (with $\psi^{-1}(w) = \frac{1}{2}(w + \mathbf{1})$), and set $\widetilde{F} := \psi \circ F \circ \psi^{-1} : [-1, 1]^6 \to [-1, 1]^6$. Then $\widetilde{F}$ is continuous, rational piecewise-affine (as a composition of rational affine bijections with a rational PWA map), and satisfies $d(\psi(z), \psi(z')) = 2 d(z, z')$, so $r_n(2\varepsilon, \widetilde{F}) = r_n(\varepsilon, F)$ and therefore
$$h_{\mathrm{top}}(\widetilde{F}) = h_{\mathrm{top}}(F) = H_e(M) = (b \ln 2)\, S(M).$$
By Corollary 4, $h_{\mathrm{top}}(\widetilde{F})$ is right-c.e. ($\Pi^0_1$), Turing-equivalent to $0'$, uncomputable, and irrational. This refutes Koiran (2001) Question 1. $\square$

---

## Verification Summary

`verify.py` (pure Python standard library, `1,275` lines, AST-audited with `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=12112`; only `float`/`complex` occurrences are the prose word `"floats"` in the module docstring at line `1` and the string literals/type references inside `ast_self_audit` at lines `42` and `55`; zero divisions, mods, powers, shifts, or bitwise operators) executed with `.venv/bin/python -B -W error -u verify.py` (exit `0`, `0.50s`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] open_calls=1 nodes=12112
CLEAN_KOIRAN01_PWA_Q1_OK max_w_m=0 max_w=36 conj_cases=825 freudenthal=120 facets=24 nw_checks=13 inj_checks=8736
ALL_CHECKS_PASSED
```

*(Part I checks: exact pause counter $L=1..12$; decoding bounds $m=2..200$, partial-sum identities $6$ and $2$, base-4 gap $8+3<12<24-3$; full TM ticks $m=0..10, 14, 20$, $L=1$ at $m=2, 4$, early-halt rejection at $m=6, 14$, left-wall clamp at $m=6$, $w(m) \le 64(m+1)^2$ for $m=0..25$; exact $c^*$ trajectory $r=4,5,6$, $v_2$ residue bounds $r_0 \in [0,31], N \in [1,128]$; adversarial starts and $B=512$ inequalities. Part II checks: `825` exact rational move-conjugacy cases for $s_M \in \{2,3\}$; 5D Freudenthal `120` simplices and `24 == 24` matching on all `5` shared 4-facets; exact barycentric interior affine match at asymmetric $B_Q=5, R=3$; trap/gap bumps, fixed point $p^*$, `13` non-wandering checks incl. extreme $e_0=1, \|v_0\|_\infty=1, s=51/100$ and $\|v_0\|_\infty=1/100$, $[-1,1]^6$ conjugation; 10-step TM-to-Cantor conjugacy; 6-step tail-contraction scaling and $13 < 81$; `8,736` exhaustive discrete-IVT injectivity checks for $n=0,1,2$.)*

---

## Scope and Non-Claims

- This proof settles **Question 1 (p. 351) ONLY** (`NO`, refuted at dimension $d = 6$; Koiran §2.2 places no upper bound on $d$).
- **Question 2 (p. 352; Abstract p. 351)** — whether every non-negative computable real is the topological entropy of a rational piecewise-affine map — and **Question 3 (p. 351)** — whether there exists a fixed $n$ for which nilpotency of saturated linear functions in dimension $n$ is undecidable — remain **open and are NOT claimed**.
- Smaller dimensions $d \le 5$ are not claimed.
- Finite checks in `verify.py` illustrate and audit the explicit constructions; the general undecidability of $K$ (Turing 1936) and the Variational Principle (Walters 1982, Theorem 8.6) are standard cited theorems.
- **Not externally peer reviewed and not formalized in Lean 4.**
