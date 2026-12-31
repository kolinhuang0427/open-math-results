# Counterexample to the LP Bound Conjecture `alpha <= 1.3n`

**Target:** `mamageishvili-1310.8245-lp-13n-bound`
**Source:** Akaki Mamageishvili, Matúš Mihalák, Dominik Müller, *Tree Nash Equilibria in the Network Creation Game*, `arXiv:1310.8245v1` (`cs.GT`, 2013-10-30), Section 4 (`yoo.tex`, lines 896–898):
> "The largest upper bound of $1.3n$ on $\alpha$ appears for $c=13$, and then only decreases, which is why we conjecture: the upper-bound of $\alpha \leq 1.3n$ can be proved by the considered strategy changes."

**Status:** Candidate (pending independent checker & Pro audit).
**Answer:** **FALSE.** At girth $c = 40$ (and already at $c = 20, 25, 30$ in floating-point LP solves), the exact linear program of Section 4 admits a feasible solution with $\alpha = \frac{5723}{4000} = 1.43075 > 1.3$ (LP optimum on the same 8 orbits is $\approx 1.451284$). Thus the considered strategy changes **cannot** prove $\alpha \le 1.3n$ for general girth $c$.

*(Important scope note: this disproves the LP strategy-change conjecture of Sec. 4, NOT the Tree Conjecture "for $\alpha \ge n$, every Nash equilibrium is a tree", which remains open on $[n, 2n]$ after Dippel–Vetta `arXiv:2310.08663v1`.)*

---

## 1. Exact Feasible Solution ($c = 40$, All-Right Orientation)

Set girth $c = 40$ and orient every cycle edge $\{a_i, a_{i+1}\}$ to be bought by player $a_i$ (the "all-right" orientation `(1, 1, ..., 1)` — Case (2) of Sec. 4, line 837). Since no player buys two adjacent cycle edges, the strategy changes of Sec. 4 (lines 841–844) for each player $a_i$ are:
1. **Delete** the bought edge $\{a_i, a_{i+1}\}$ ($\Delta\text{edges} = -1$).
2. **Buy one extra edge** $\{a_i, a_j\}$ for $j \notin \{i-1, i, i+1\}$ ($\Delta\text{edges} = +1$).
3. **Swap** $\{a_i, a_{i+1}\}$ for $\{a_i, a_j\}$ for $j \notin \{i-1, i, i+1\}$ ($\Delta\text{edges} = 0$).

Define a cyclically symmetric distribution $x$ over normalized outer-distance vectors $d \in \{0, 39\}^{40} \subseteq D$ by giving weight $w_k / 4000$ to each of the $40$ cyclic shifts of the vector $d^{(k)}$ (with $d^{(k)}_j = 0$ for $j \in Z_k$ and $d^{(k)}_j = 39$ otherwise):

| $k$ | Zero set $Z_k \subseteq \{0,\ldots,39\}$ | Weight $w_k$ per shift | Orbit fraction $40 w_k / 4000$ |
|---|---|---:|---:|
| 0 | $\{0\}$ | $4$ | $0.04$ |
| 1 | $\{0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39\}$ | $36$ | $0.36$ |
| 2 | $\{0, 4, 8, 12, 16, 20, 24, 28, 32, 36\}$ | $3$ | $0.03$ |
| 3 | $\{0, 5, 10, 15, 20, 25, 30, 35\}$ | $20$ | $0.20$ |
| 4 | $\{0, 7, 14, 21, 28, 35\}$ | $11$ | $0.11$ |
| 5 | $\{0, 8, 16, 24, 32\}$ | $7$ | $0.07$ |
| 6 | $\{0, 11, 22, 33\}$ | $14$ | $0.14$ |
| 7 | $\{0, 20\}$ | $5$ | $0.05$ |

Total weight: $40 \cdot (4 + 36 + 3 + 20 + 11 + 7 + 14 + 5) = 40 \cdot 100 = 4000$, so $\sum_{d \in D} x_d = 1$.

Set:
$$\alpha = \frac{5723}{4000} = 1.43075 > 1.3.$$

### Realizability Note

Every vector $d^{(k)}$ (and every cyclic shift) is realizable as the normalized outer-distance vector of a vertex in an actual graph of girth $40$: place a vertex $v$ with internally disjoint paths of length $40$ to each $a_j$ ($j \in Z_k$). Then every cycle through $v$ has length $\ge 80 > 40$, and subtracting $\min_j d(v, a_j) = 40$ and capping at $39$ yields exactly $d^{(k)}$. Moreover, the single-zero orbit ($k = 0$) has total weight $160 / 4000 \ge 40 / 4000$, so even for $n = 4000$ vertices the $40$ vertices of $C_{40}$ themselves fit inside this orbit.

### Why Earlier Experiments Missed This

The paper (Sec. 4, lines 881–898) only checked up to $c = 15$ with restricted variable samples and not all orientations, observing a peak of $1.3n$ at $c = 13$. Our exploratory LP solves on the all-right orientation with periodic $\{0, c-1\}^c$ orbits give:
- $c = 20$: $\alpha \approx 1.304$ (with random $\{0,19\}^{20}$ vectors);
- $c = 25$: $\alpha \approx 1.349$;
- $c = 30$: $\alpha \approx 1.371$;
- $c = 40$: $\alpha \approx 1.451$ (exact rational witness above: $\frac{5723}{4000} = 1.43075$);
- $c = 200$: $\alpha \approx 1.492$.

*(Bonus sanity check: on $c = 8$ across all 28 orientations with $255 + 5000$ sampled vectors our LP reproduces $\alpha \le 1.031496$ vs. the paper's $191/185 \approx 1.032432$, and on $c = 9$ all-right it reproduces $13/12 \approx 1.083333$ exactly, confirming fidelity to the paper's LP formulation. Furthermore, our $c = 40$ witness even satisfies all 2-extra-edge buys and 1-for-2 swaps!)*

**Verification command:**
```bash
python3 targets/mamageishvili-1310.8245-lp-13n-bound/verify.py
```
