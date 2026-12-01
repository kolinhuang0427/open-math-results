# Counterexample to the Upper Bound Conjecture (`arXiv:1309.1779v6`, Conjecture `UpperBoundConjecture`)

## 1. Statement Refuted

In Joosten, Soler-Toscano, and Zenil, *Fractal Dimension versus Process Complexity* (`arXiv:1309.1779v6`, `RevisedJoostenSolerZenilJournal.tex` `L517–519`; *Adv. Math. Phys.* 2016, Article ID `5030593`), **Conjecture `UpperBoundConjecture`** asserts:

> For each $n \in \omega$ and each TM $\tau$ in $(n, 2)$ space,
> $$d(\tau) = 1 + \liminf_{x \to \infty} \frac{\log(s_\tau(x))}{\log(t_\tau(x))}.$$

We construct an explicit deterministic Turing machine $\tau \in (5, 2)$ that halts on every unary input, satisfies $d(\tau) = 1$, and has $1 + \liminf_{x \to \infty} \frac{\log(s_\tau(x))}{\log(t_\tau(x))} = \frac{3}{2}$, refuting the conjecture for $n = 5$ (and hence every $n \ge 5$, since `(5, 2)` embeds into `(n, 2)` per `L163`).

---

## 2. Explicit 5-State, 2-Symbol Counterexample Machine $\tau \in (5, 2)$

Following `L153–169`, the one-way infinite tape has cells $c_0, c_1, c_2, \dots$ extending infinitely to the left from right edge $c_0$, tape alphabet $\{0 \text{ (white)}, 1 \text{ (black)}\}$, states $\{q_1, q_2, q_3, q_4, q_5\}$ starting in $q_1$ at $c_0$, mandatory move $L$ (`pos -> pos + 1`) or $R$ (`pos -> pos - 1`) at every step (`L160`), and termination upon executing `R` from `pos = 0` (`L166`).

Transition table $\delta(q, c) = (c', q', d)$:

| State \ Read | `0` (white) | `1` (black) |
|---|---|---|
| $q_1$ (init) | `(0, q_1, R)` *(unused on $m \ge 1$)* | `(1, q_2, L)` |
| $q_2$ (erase) | `(1, q_3, R)` | `(0, q_2, L)` |
| $q_3$ (seek right) | `(0, q_3, R)` | `(1, q_4, L)` |
| $q_4$ (seek left) | `(0, q_4, L)` | `(0, q_5, R)` |
| $q_5$ (shift / halt) | `(1, q_3, R)` | `(0, q_1, R)` *(halts at $c_0$)* |

---

## 3. Exact All-$m$ Analysis ($m \ge 1$)

Let unary input $m \ge 1$ place `1` on $\{c_0, \dots, c_{m-1}\}$ and `0` on $\{c_m, c_{m+1}, \dots\}$, with head at `pos = 0` in state $q_1$ (Note: `L169` uses $m = x$ black cells while `L408` uses $m = x+1$ black cells; both satisfy $m \ge 1$ for all $x \ge 1$, or $x \ge 0$, with identical asymptotics).

We count the number of black cells $b_t$ in row $t$ at the start of step $t$ for $0 \le t \le t(m) - 1$ (note that at termination $t = t(m)$, the tape is all `0`, so including or excluding the halted row adds $0$ black cells).

### Phase 0: Initialization ($m+1$ steps, $t = 0, \dots, m$)
1. At $t = 0$, `pos = 0`, state $q_1$, tape $1^m 0^\infty$ ($b_0 = m$): $\tau$ reads `1`, writes `1`, moves `L` to `pos = 1`, enters $q_2$.
2. For $t = 1, \dots, m-1$ (empty if $m = 1$), `pos = t`, state $q_2$, $c_t = 1$: before step $t$, tape is `1` on $\{0, t, \dots, m-1\}$ so $b_t = m - t + 1$; $\tau$ writes `0`, moves `L`, stays in $q_2$.
3. At $t = m$, `pos = m`, state $q_2$, $c_m = 0$: before step $m$, tape is `1` only at $c_0$ ($b_m = 1$); $\tau$ writes `1` at $c_m$, moves `R` to `pos = m-1`, enters $q_3$.

Thus, after step $m$ (start of $t = m+1$):
- Tape has `1` **exclusively** on $\{c_0, c_m\}$ ($2$ black cells).
- Head is at `pos = m-1` in state $q_3$.
- Cells visited during Phase 0: $\{c_0, \dots, c_m\}$.
- Black cells summed over $t = 0, \dots, m$:
  $$B_0(m) = m + \sum_{j=1}^m j = \frac{m(m+3)}{2}.$$

### Phase 1: Marker Shrinking Rounds ($k = m, m-1, \dots, 2$; empty if $m = 1$)
**Loop invariant at start of Round $k$ ($k \ge 2$):** Tape has `1` exclusively on $\{c_0, c_k\}$, head is at `pos = k-1`, state is $q_3$.

Trace Round $k$:
1. **$k-1$ steps (`pos = k-1, ..., 1`):** In $q_3$ reading `0`, $\tau$ writes `0` and moves `R` until `pos = 0`. Each row has $2$ black cells.
2. **$1$ step (`pos = 0`):** In $q_3$ reading $c_0 = 1$, $\tau$ writes `1`, moves `L` to `pos = 1`, enters $q_4$ ($2$ black cells).
3. **$k-1$ steps (`pos = 1, ..., k-1`):** In $q_4$ reading `0`, $\tau$ writes `0` and moves `L` until `pos = k` ($2$ black cells per row).
4. **$1$ step (`pos = k`):** In $q_4$ reading $c_k = 1$, $\tau$ writes `0`, moves `R` to `pos = k-1`, enters $q_5$ ($2$ black cells before write).
5. **$1$ step (`pos = k-1 >= 1`):** In $q_5$ reading $c_{k-1} = 0$, $\tau$ writes `1`, moves `R` to `pos = k-2`, enters $q_3$ ($1$ black cell before write).

Round $k$ takes $(k-1) + 1 + (k-1) + 1 + 1 = 2k + 1$ steps, uses $2(2k) + 1 = 4k + 1$ black cells, stays within $\{c_0, \dots, c_k\}$, and restores the invariant for $k-1$.

### Phase 2: Final Halting Round ($k = 1$, $3$ steps)
Start: tape has `1` exclusively on $\{c_0, c_1\}$, `pos = 0`, state $q_3$.
1. `pos = 0`, $q_3$, $c_0 = 1$: writes `1`, moves `L` to `pos = 1`, enters $q_4$ ($2$ black cells).
2. `pos = 1`, $q_4$, $c_1 = 1$: writes `0`, moves `R` to `pos = 0`, enters $q_5$ ($2$ black cells).
3. `pos = 0`, $q_5$, $c_0 = 1$: writes `0`, moves `R` off the tape edge (`pos = -1`), **halting** ($1$ black cell).

Phase 2 takes $3$ steps and contributes $2 + 2 + 1 = 5$ black cells, leaving an all-`0` tape.

---

## 4. Closed-Form Totals and Dimension Separation

Summing Phases 0, 1, and 2 for every $m \ge 1$:
- **Time:**
  $$t_\tau(m) = (m+1) + \sum_{k=2}^m (2k+1) + 3 = (m+1) + (m^2 + 2m - 3) + 3 = m^2 + 3m + 1.$$
- **Space:** The furthest visited cell is $c_m$, so $s_\tau(m) = m$ (distance from $c_0$; or $m+1$ if counting visited cell cardinality).
- **Black cells:**
  $$N(\tau, m) = \frac{m(m+3)}{2} + \sum_{k=2}^m (4k+1) + 5 = \frac{m^2 + 3m}{2} + (2m^2 + 3m - 5) + 5 = \frac{5m^2 + 9m}{2}$$
  (or $\frac{5m^2 + 7m}{2}$ if excluding initial row $t=0$).

Hence, for all $m \ge 1$:
1. $t_\tau(m) \le N(\tau, m) \le 3\,t_\tau(m)$ (and if $t=0$ is excluded, $t_\tau(m) \le N'(\tau, m) \le 3\,t_\tau(m)$ holds for all $m \ge 1$ as well: $N'(1) = 6 \ge 5$). Taking logs and dividing by $\log t_\tau(m) \to \infty$ gives:
   $$1 \le \frac{\log N(\tau, m)}{\log t_\tau(m)} \le 1 + \frac{\log 3}{\log(m^2 + 3m + 1)} \xrightarrow[m\to\infty]{} 1 \implies d(\tau) = 1.$$
2. $m^2 \le t_\tau(m) \le 5 m^2$ (and $(m+1)^2 \le 4 m^2$, $t_\tau(m) \le 5 (m+1)^2$). Therefore:
   $$\frac{\log s_\tau(m)}{\log t_\tau(m)} \xrightarrow[m\to\infty]{} \frac{1}{2} \implies 1 + \liminf_{x\to\infty} \frac{\log s_\tau(x)}{\log t_\tau(x)} = \frac{3}{2}.$$

Thus $d(\tau) = 1 \ne \frac{3}{2}$, refuting Conjecture `UpperBoundConjecture` (`L517–519`).
