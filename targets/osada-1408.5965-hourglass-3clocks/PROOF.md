# Undecidability of Language Emptiness for 3-Clock Hourglass Automata (`arXiv:1408.5965v1`)

**Target:** `osada-1408.5965-hourglass-3clocks`  
**Status:** Candidate proof (pending independent verification by `check-1` and Gate 2 novelty check by `watch-2`).

## 1. Theorem Statement & Exact Scope

Let an **hourglass automaton** $A = (\Sigma, S, S_i, S_f, X, I, T)$ be defined as in Osada, French, Reynolds, and Smallbone (`arXiv:1408.5965v1`, *GandALF* 2014, EPTCS 161, pp. 175–188, Section 3.1 & Section 4), with **standard Alur–Dill blocking invariants** (time cannot advance in location $s$ if doing so would violate $I(s)$).

> **Theorem.** The (finite-word) language emptiness problem is **undecidable** ($\Pi_1^0$-complete; equivalently, language non-emptiness / reachability is $\Sigma_1^0$-complete) for hourglass automata with **3 clocks** $X = \{x, y, z\}$, even under all of the following simultaneous restrictions:
> 1. unit clock bounds $c_x = c_y = c_z = 1$;
> 2. **no clock stopping/toggling** ($\mu_{\mathrm{toggle}} = \emptyset$ on every transition, so $d(w) \in \{-1, +1\}$ at all times);
> 3. **no clock resets** ($x := 0$ is never used; the only update is the hourglass flip $w := 1 - w$, or equivalently reversing $d(w)$);
> 4. **no diagonal constraints**; all guards and invariants are conjunctions of atomic comparisons $w \prec c$ and $c \prec w$ with $c \in \{0, 1\}$ and $\prec \in \{<, \le\}$.

**Immediate Corollaries.** Language emptiness is undecidable for $\ge 3$ clocks in:
1. The Section 4 extended timed automaton model of `1408.5965` ($x := c_x - x$, $x := 0$, $D : X \to \{-1, 1\}$).
2. The Section 4/5 extended timed automaton model with stopping ($D : X \to \{-1, -0, 0, 1\}$).
3. The Section 3.1 hourglass automaton model under blocking invariants, with or without $\mu_{\mathrm{toggle}}$.

**Explicit Semantic Scope Remark (Silent-Clamping Variant).** Section 3.1 informally notes *"The value of a clock cannot exceed $c_x$ nor go below $0$, so the clock stops progressing past those points."* If a semantics **silently clamps** $dw/dt = 0$ at $w = 0$ (when $d(w)=-1$) and at $w = c_w$ (when $d(w)=+1$) while *still allowing global time to advance*, then the simultaneous-arrival guard $u = 1 \land v = 1$ no longer forces $u$ and $v$ to reach $1$ at the same instant, so the present proof does **not** settle that silent-clamping variant. Our proof applies to the standard Alur–Dill blocking-invariant semantics used in Section 4's region-graph formalization (`inv: 0 <= w <= c_w`, `guard: w = c_w`, and `x := c_x - x` with `c_x = 1`, noting that at $v(x) = c_x$ both $c_x - v(x)$ and the reset $x := 0$ yield $0$).

*(Note: $\Pi_1^0$-membership of emptiness follows from $\Sigma_1^0$-membership of non-emptiness $L(A) \neq \emptyset$, which holds by enumerating finite accepting symbolic transition paths and deciding feasibility of the resulting finite system of linear rational inequalities over delay variables $t_1, \dots, t_k \in \mathbb{R}_{\ge 0}$, e.g., via Fourier–Motzkin elimination.)*

## 2. Exact Equivalence Between Flip-Only TA and Toggle-Free Hourglass Automata

Maintain a direction vector $d = (d_x, d_y, d_z) \in \{-1, +1\}^3$ in the finite control $S$, initialized to $(+1, +1, +1)$ with $v_0 = (0, 0, 0)$. Relate the Section 4 timed-automaton clock values $w_{\mathrm{TA}} \in [0, 1]$ to the physical hourglass values $h(w) \in [0, 1]$ by
$$h(w) = \begin{cases} w_{\mathrm{TA}} & \text{if } d(w) = +1, \\ 1 - w_{\mathrm{TA}} & \text{if } d(w) = -1. \end{cases}$$
- **Time elapse $\delta \ge 0$:** $w_{\mathrm{TA}}' = w_{\mathrm{TA}} + \delta$ corresponds to $h(w)' = h(w) + d(w)\delta$.
- **Flip $w$:** $w_{\mathrm{TA}}' = 1 - w_{\mathrm{TA}}$ and $d(w)' = -d(w)$ preserves $h(w)' = h(w)$ identically. (At $w_{\mathrm{TA}} = 1$, $1 - w_{\mathrm{TA}} = 0$, matching the Section 4 boundary rule $x := 0$.)
- **Boundary guards/invariants:** For $d(w) = +1$, $w_{\mathrm{TA}} = 0 \iff h(w) = 0$ and $w_{\mathrm{TA}} = 1 \iff h(w) = 1$; for $d(w) = -1$, the roles of $0$ and $1$ swap, and $0 < w_{\mathrm{TA}} < 1 \iff 0 < h(w) < 1$ in both cases.
- **Role permutations:** Any permutation of the three clocks $(x, y, z)$ can be tracked purely in the finite control $S$ (factor $3! = 6$).

All gadgets below are written in the $w_{\mathrm{TA}}$ coordinates with $c_x = c_y = c_z = 1$, single flip operator `F(I)` ($w \mapsto 1 - w$ for $w \in I$, taking $0$ time), and delay `W` with invariant $0 \le x, y, z \le 1$ (blocking time beyond $[0, 1]$) and boundary guard $G$.

## 3. Reduction from the Halting Problem for Minsky 2-Counter Machines

Let $M$ be a deterministic Minsky 2-counter machine with counters $(c_1, c_2) \in \mathbb{N}^2$, initially $(0, 0)$, supporting:
- `INC(c_i); goto q'`,
- `DEC_TEST(c_i, q_pos, q_zero)` (if $c_i > 0$, decrement $c_i$ and jump to `q_pos`; else jump to `q_zero`),
- `HALT`.

We encode configuration $(q, c_1, c_2)$ by finite control location $q$ (with $d$ and clock permutation tracked in $S$) and clock valuation
$$(x, y, z) = (a, 0, 0), \qquad a = \frac{1}{m}, \qquad m = 3^{c_1 + 1} 5^{c_2 + 1}.$$
Note that $m \ge 15$ and $0 < a \le 1/15$ always; when $c_1 > 0$, $3a \le 1/15 < 1$; when $c_2 > 0$, $5a \le 1/15 < 1$. Moreover:
$$c_1 > 0 \iff 9 \mid m, \qquad c_2 > 0 \iff 25 \mid m.$$

We verify all six gadgets below. Throughout, every delay step carries location invariant $0 \le x, y, z \le 1$ (so time cannot advance past any clock hitting $1$), and every `F(I)` transition occurs in zero time (we may enforce zero time explicitly on an incoming state if needed, or fuse `F(I)` directly onto the transition leaving the preceding delay location — in standard timed automata, action updates execute atomically with the guarded transition!).

### Gadget 0: `INIT` — $(0, 0, 0) \mapsto (1/15, 0, 0)$
1. Wait with guard $x = 1 \land y = 1 \land z = 1$ (forces $\delta = 1$): $(1, 1, 1)$.
2. `F(y, z)`: $(1, 0, 0)$.
3. Execute `DIV3`: $(1/3, 0, 0)$.
4. Execute `DIV5`: $(1/15, 0, 0)$.

### Gadget 1: `DIV3` — $(a, 0, 0) \mapsto (a/3, 0, 0)$ (for all $0 < a \le 1$)
1. `F(x)`: $(1-a, 0, 0)$.
2. Wait $t$ with guard $x < 1 \land 0 < y < 1 \land 0 < z < 1$: $(1-a+t, t, t)$. Forces $0 < t < a$.
3. `F(y)`: $(1-a+t, 1-t, t)$.
4. Wait $\delta_2$ with guard $y = 1 \land x < 1 \land z < 1$: unique $\delta_2 = t$, requiring $2t < a$ and $2t < 1$. State $(1-a+2t, 1, 2t)$.
5. `F(y, z)`: $(1-a+2t, 0, 1-2t)$.
6. Wait $\delta_3$ with guard $x = 1 \land y < 1 \land z < 1$: unique $\delta_3 = a - 2t > 0$, requiring $a - 2t < 1$ and $1 + a - 4t < 1$ (i.e. $a < 4t$). State $(1, a-2t, 1+a-4t)$.
7. `F(x, y)`: $(0, 1-a+2t, 1+a-4t)$.
8. Wait $\delta_4$ with guard $y = 1 \land z = 1 \land x < 1$: $y$ reaches $1$ at $\delta_4 = a - 2t$ and $z$ reaches $1$ at $\delta_4 = 4t - a$. By the blocking invariant $y \le 1 \land z \le 1$, the guard is satisfiable **if and only if**
   $$a - 2t = 4t - a \iff t = \frac{a}{3}.$$
   At $t = a/3$ and any $0 < a \le 1$, every prior strict inequality holds ($0 < a/3 < a$, $2a/3 < a$, $2a/3 \le 2/3 < 1$, $a < 4a/3$, $\delta_4 = a/3 \le 1/3 < 1$). State $(a/3, 1, 1)$.
9. `F(y, z)`: $(a/3, 0, 0)$.

### Gadget 2: `MUL3` — $(b, 0, 0) \mapsto (3b, 0, 0)$ (for all $0 < b < 1/3$)
*(Exact time-reversal of `DIV3`.)*
1. `F(x)`: $(1-b, 0, 0)$.
2. Wait $\delta_1 = b$ with guard $x = 1 \land y < 1 \land z < 1$: $(1, b, b)$.
3. `F(x, y)`: $(0, 1-b, b)$.
4. Wait $\delta_2 = b$ with guard $y = 1 \land x < 1 \land z < 1$: $(b, 1, 2b)$.
5. `F(y, z)`: $(b, 0, 1-2b)$.
6. Wait $t$ with guard $0 < y < 1 \land x < 1 \land z < 1$: $(b+t, t, 1-2b+t)$. Forces $0 < t < 2b$ and $b+t < 1$.
7. `F(y)`: $(b+t, 1-t, 1-2b+t)$.
8. Wait $\delta_4$ with guard $y = 1 \land z = 1 \land x < 1$: $y$ reaches $1$ at $\delta_4 = t$ and $z$ reaches $1$ at $\delta_4 = 2b - t$. By the blocking invariant, satisfiable **if and only if**
   $$t = 2b - t \iff t = b.$$
   At $t = b$ and any $0 < b < 1/3$, $x = 3b < 1$ and all prior strict inequalities hold. State $(3b, 1, 1)$.
9. `F(y, z)`: $(3b, 0, 0)$.

### Gadget 3: `DIV5` — $(a, 0, 0) \mapsto (a/5, 0, 0)$ (for all $0 < a \le 1$)
1. `F(x)`: $(1-a, 0, 0)$.
2. Wait $t$ with guard $x < 1 \land 0 < y < 1 \land 0 < z < 1$: $(1-a+t, t, t)$. Forces $0 < t < a$.
3. `F(y)`: $(1-a+t, 1-t, t)$.
4. Wait $\delta_2 = t$ with guard $y = 1 \land x < 1 \land z < 1$: $(1-a+2t, 1, 2t)$ ($2t < a, 2t < 1$).
5. `F(y, z)`: $(1-a+2t, 0, 1-2t)$.
6. Wait $\delta_3 = 2t$ with guard $z = 1 \land x < 1 \land y < 1$: $(1-a+4t, 2t, 1)$ ($4t < a, 2t < 1$).
7. `F(y, z)`: $(1-a+4t, 1-2t, 0)$.
8. Wait $\delta_4 = a - 4t > 0$ with guard $x = 1 \land y < 1 \land z < 1$: $(1, 1+a-6t, a-4t)$ ($a < 6t, a-4t < 1$).
9. `F(x, y)`: $(0, 6t-a, a-4t)$.
10. Wait $\delta_5$ with guard $y = 1 \land z = 1 \land x < 1$: $y$ reaches $1$ at $\delta_5 = 1 + a - 6t$ and $z$ reaches $1$ at $\delta_5 = 1 - a + 4t$. By the blocking invariant, satisfiable **if and only if**
    $$1 + a - 6t = 1 - a + 4t \iff t = \frac{a}{5}.$$
    At $t = a/5$ and any $0 < a \le 1$, $\delta_5 = 1 - a/5 \in [4/5, 1)$ and all prior strict inequalities hold ($0 < a/5 < 2a/5 < 4a/5 < a < 6a/5$, $2a/5 \le 2/5 < 1$, $a/5 \le 1/5 < 1$). State $(1 - a/5, 1, 1)$.
11. `F(x, y, z)`: $(a/5, 0, 0)$.

### Gadget 4: `MUL5` — $(b, 0, 0) \mapsto (5b, 0, 0)$ (for all $0 < b < 1/5$)
*(Exact time-reversal of `DIV5`.)*
1. Wait $\delta_1 = 1-b$ with guard $x = 1 \land y < 1 \land z < 1$: $(1, 1-b, 1-b)$.
2. `F(x, y)`: $(0, b, 1-b)$.
3. Wait $\delta_2 = b$ with guard $z = 1 \land x < 1 \land y < 1$: $(b, 2b, 1)$.
4. `F(y, z)`: $(b, 1-2b, 0)$.
5. Wait $\delta_3 = 2b$ with guard $y = 1 \land x < 1 \land z < 1$: $(3b, 1, 2b)$.
6. `F(y, z)`: $(3b, 0, 1-2b)$.
7. Wait $t$ with guard $0 < y < 1 \land x < 1 \land z < 1$: $(3b+t, t, 1-2b+t)$ ($0 < t < 2b, 3b+t < 1$).
8. `F(y)`: $(3b+t, 1-t, 1-2b+t)$.
9. Wait $\delta_5$ with guard $y = 1 \land z = 1 \land x < 1$: $y$ reaches $1$ at $\delta_5 = t$ and $z$ reaches $1$ at $\delta_5 = 2b - t$. By the blocking invariant, satisfiable **if and only if**
   $$t = 2b - t \iff t = b.$$
   At $t = b$ and any $0 < b < 1/5$, $x = 5b < 1$ and all prior strict inequalities hold. State $(5b, 1, 1)$.
10. `F(y, z)`: $(5b, 0, 0)$.

### Gadget 5: `TEST_MOD(p)` ($p \in \{9, 25\}$) — $(a, 0, 0) \mapsto (a, 0, 0)$ branching on $p \mid m$
Given $a = 1/m$ with $m \in \mathbb{N}_{\ge 2}$:
1. Wait $\delta_0 = 1 - a$ with guard $x = 1 \land y < 1 \land z < 1$: $(1, 1-a, 1-a)$.
2. `F(x, z)`: $(0, 1-a, a)$. Swap clock names $(x, z)$ in control, giving $(a, 1-a, 0)$, and set finite counter $r := 1 \bmod p$.
3. **Loop invariant:** $(x, y, z) = (a, 1 - qa, 0)$ with $1 \le q \le m - 1$ and $r = q \bmod p$. Wait with invariant $0 \le x, y, z \le 1$ and two mutually exclusive outgoing transitions:
   - **Branch A** (guard $y = 1 \land x < 1 \land z < 1$): fires iff $qa < 1 - a$ (i.e. $q < m - 1$), at unique delay $\delta = qa$. State is $((q+1)a, 1, qa)$. Apply `F(y)` to get $((q+1)a, 0, qa)$, then wait with guard $x = 1 \land y < 1 \land z < 1$ (unique delay $\delta' = 1 - (q+1)a > 0$), reaching $(1, 1-(q+1)a, 1-a)$. Apply `F(x, z)` to get $(0, 1-(q+1)a, a)$, swap $(x, z)$ in control to restore $(a, 1-(q+1)a, 0)$, set $r := (r + 1) \bmod p$, and repeat.
   - **Branch B** (guard $x = 1 \land y = 1 \land z < 1$): fires iff $qa = 1 - a$ (i.e. $q = m - 1$), at unique delay $\delta = 1 - a$. State is $(1, 1, 1-a)$. Apply `F(x, y, z)` to get $(0, 0, a)$, swap $(x, z)$ in control to restore $(a, 0, 0)$, and jump to `YES` if $(r + 1) \bmod p = 0$ or to `NO` otherwise.

Because $a = 1/m$, the case $x = 1 \land y < 1$ never occurs, and the loop executes exactly $m - 1$ iterations deterministically (starting at $q = 1$, running Branch A for $q = 1, \dots, m - 2$, and exiting via Branch B when $q = m - 1$), preserving $a$ verbatim and outputting `YES` iff $p \mid m$.

## 4. Soundness & Completeness

Connecting `INIT` to the start state of $M$, implementing `INC(c_1)` by `DIV3`, `INC(c_2)` by `DIV5`, `DEC_TEST(c_1, q_pos, q_zero)` by `TEST_MOD(9)` followed by `MUL3` on `YES` (or direct jump on `NO`), `DEC_TEST(c_2, q_pos, q_zero)` by `TEST_MOD(25)` followed by `MUL5` on `YES`, and setting $S_f$ to the `HALT` location (with action labels all equal to a single symbol $\sigma$), every transition sequence is completely deterministic except for the single nondeterministic delay $t$ in each `DIV`/`MUL` gadget, which is uniquely forced to its exact value. Therefore:
$$L(A_M) \neq \emptyset \iff M \text{ halts from } (0, 0).$$

By undecidability of the halting problem for Minsky 2-counter machines, language emptiness for $A_M$ is undecidable ($\Pi_1^0$-complete; equivalently, language non-emptiness $L(A_M) \neq \emptyset$ is $\Sigma_1^0$-complete). $\blacksquare$

## 5. Verification

Run `.venv/bin/python targets/osada-1408.5965-hourglass-3clocks/verify.py` (exact `fractions.Fraction`, zero floats). Verified:
- Symbolic exact forcing equations and output tuples for `DIV3`, `MUL3`, `DIV5`, `MUL5`.
- Linear endpoint bounds ensuring all intermediate clocks stay in $[0, 1]$ for all $a \in (0, 1]$ (`DIV3`, `DIV5`) and all $b \in (0, 1/3)$ / $(0, 1/5)$ (`MUL3`, `MUL5`).
- Adversarial perturbation checks ($t^* \pm 10^{-6}, t^* \pm 10^{-3}$) rejected by all four gadgets.
- Exact `TEST_MOD(9)` and `TEST_MOD(25)` branching and restoration of $a$.
- End-to-end simulation of a 2-counter machine exercising `INIT`, `INC`, `DEC_TEST` (both nonzero and zero branches), reaching `(1/75, 0, 0)` corresponding to `(c1=0, c2=1)`.
