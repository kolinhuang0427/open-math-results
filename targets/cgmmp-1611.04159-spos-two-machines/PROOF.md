# Disproof of the `SPoS = 1` Conjecture for Two Unrelated Machines (`arXiv:1611.04159`)

We unconditionally **disprove** the conjecture of Chen, Giessler, Mamageishvili, Mihalák, and Penna (*"Sequential Solutions in Machine Scheduling Games"*, `arXiv:1611.04159v1` / `v4`, `main.tex` L902–906; *Journal of Scheduling* 27(4):363–373, Aug 2024):

> **Conjecture (`main.tex` L904–906).** For two machines, the $\mathbf{SPoS}$ is $1$.

> **Theorem (Disproof).** There exists an explicit $5$-job, $2$-machine unrelated scheduling instance $P$ with strictly positive integer processing times (and $p_{1,j} > p_{2,j}$ for every job $j$) such that:
> 1. $\mathrm{OPT}(P) = 238$, uniquely attained by assigning $M_1 \leftarrow \{J_2, J_4\}$ and $M_2 \leftarrow \{J_0, J_1, J_3\}$ (loads $(238, 238)$); every other assignment has makespan at least $257$.
> 2. For **every** arrival permutation $\sigma \in S_5$ ($5! = 120$ total), backward induction encounters **no ties at any of the $31$ internal decision nodes** (strict margin $|c_1 - c_2| \ge 1$ at all $120 \times 31 = 3{,}720$ internal nodes), so $\sigma$ has a **unique** subgame-perfect equilibrium (independent of tie-breaking model: favorable, adversarial, fixed-machine, per-job, or arbitrary history-dependent).
> 3. Every permutation $\sigma \in S_5$ yields equilibrium makespan $\mathrm{SPE}(P, \sigma) \ge 257$ (ranging from $257$ to $299$).
>
> Consequently, $\mathrm{SPoS}(P) = \frac{257}{238} > 1$, so $\mathrm{SPoS} \ge \frac{257}{238} > 1$ for two unrelated machines (already at $n = 5$ jobs).

*(Remark: As noted in `notes/scout-b-2-probe.md`, $\mathrm{SPoS}(n = 3) = 1$ holds unconditionally under strict/favorable/fixed-machine tie-breaking. Our $5$-job counterexample has zero ties across all $120$ full game trees, refuting the conjecture simultaneously under every tie-breaking convention.)*

---

## 1. The Counterexample Instance $P$

Let $n = 5$ jobs $J_0, J_1, J_2, J_3, J_4$ and $m = 2$ unrelated machines $M_1, M_2$ have processing times:

| Job | $J_0$ | $J_1$ | $J_2$ | $J_3$ | $J_4$ |
|---|---:|---:|---:|---:|---:|
| $p_{1,j}$ ($M_1$) | 78 | 117 | 98 | 81 | 140 |
| $p_{2,j}$ ($M_2$) | 65 | 107 | 86 | 66 | 128 |

All $10$ entries are strictly positive integers, and $p_{1,j} > p_{2,j}$ for all $j \in \{0, 1, 2, 3, 4\}$ (so $P$ is even strictly faster on $M_2$ for every job). Note $\sum_j p_{1,j} = 514$ and $\sum_j p_{2,j} = 452$.

---

## 2. Proof of (1): Unique Optimum $\mathrm{OPT}(P) = 238$

We verify all $2^5 = 32$ partitions $(S_1, S_2)$ of $\{0, 1, 2, 3, 4\}$ directly by $|S_1|$:

- **$|S_1| = 0$:** $(0, 452)$, makespan $452$.
- **$|S_1| = 1$:** $l_2 = 452 - p_{2,j} \ge 452 - 128 = 324$, so makespan $\ge 324$.
- **$|S_1| = 4$ or $5$:** $l_1 \ge 514 - 140 = 374$, so makespan $\ge 374$.
- **$|S_1| = 2$ ($\binom{5}{2} = 10$ partitions):**
  1. $S_1 = \{0, 1\}$: $(195, 280)$, makespan $280$.
  2. $S_1 = \{0, 2\}$: $(176, 301)$, makespan $301$.
  3. $S_1 = \{0, 3\}$: $(159, 321)$, makespan $321$.
  4. $S_1 = \{0, 4\}$: $(218, 259)$, makespan $259$.
  5. $S_1 = \{1, 2\}$: $(215, 259)$, makespan $259$.
  6. $S_1 = \{1, 3\}$: $(198, 279)$, makespan $279$.
  7. $S_1 = \{1, 4\}$: $(257, 217)$, makespan $257$.
  8. **$S_1 = \{2, 3\}$:** $(179, 300)$, makespan $300$.
  9. **$S_1 = \{2, 4\}$:** $(238, 238)$, **makespan $238$** *(unique optimum!)*.
  10. $S_1 = \{3, 4\}$: $(221, 258)$, makespan $258$.
- **$|S_1| = 3$ ($\binom{5}{3} = 10$ partitions):**
  1. $S_1 = \{0, 1, 2\}$: $(293, 194)$, makespan $293$.
  2. $S_1 = \{0, 1, 3\}$: $(276, 214)$, makespan $276$.
  3. $S_1 = \{0, 1, 4\}$: $(335, 152)$, makespan $335$.
  4. $S_1 = \{0, 2, 3\}$: $(257, 235)$, makespan $257$.
  5. $S_1 = \{0, 2, 4\}$: $(316, 173)$, makespan $316$.
  6. $S_1 = \{0, 3, 4\}$: $(299, 193)$, makespan $299$.
  7. $S_1 = \{1, 2, 3\}$: $(296, 193)$, makespan $296$.
  8. $S_1 = \{1, 2, 4\}$: $(355, 131)$, makespan $355$.
  9. $S_1 = \{1, 3, 4\}$: $(338, 151)$, makespan $338$.
  10. $S_1 = \{2, 3, 4\}$: $(319, 172)$, makespan $319$.

Thus $\mathrm{OPT}(P) = 238$, uniquely achieved by $S_1^* = \{2, 4\}$, $S_2^* = \{0, 1, 3\}$, and every other assignment has makespan at least $257$.

---

## 3. Proof of (2) and (3): Exhaustive Backward Induction over All $5! = 120$ Permutations

For each permutation $\sigma = (j_0, j_1, j_2, j_3, j_4) \in S_5$, unmemoized exact integer backward induction computes the equilibrium outcome $\bigl(l_1(u), l_2(u)\bigr)$ at every node $u$ of the depth-$5$ complete binary decision tree (with $32$ leaves and $31$ internal nodes), comparing the final $M_1$-load $c_1$ if player $j_d$ chooses $M_1$ against the final $M_2$-load $c_2$ if player $j_d$ chooses $M_2$.

Across all $120 \times 31 = 3{,}720$ internal nodes:
- **Zero ties occur:** $\min |c_1 - c_2| = 1 > 0$. Therefore every single player at every single history (on-path and off-path) has a strictly optimal choice, so the SPE of $(P, \sigma)$ is completely unique and independent of tie-breaking rules.
- **Exact distribution of the $120$ unique SPE outcomes** (partitioning all $120$ permutations into $9$ classes, none equal to the optimal assignment $S_1^* = \{2, 4\}, S_2^* = \{0, 1, 3\}$):

| # permutations | $S_1$ ($M_1$) | $S_2$ ($M_2$) | $(l_1, l_2)$ | Makespan |
|---:|---|---|---:|---:|
| 40 | $\{1, 4\}$ | $\{0, 2, 3\}$ | $(257, 217)$ | **257** |
| 30 | $\{0, 2, 3\}$ | $\{1, 4\}$ | $(257, 235)$ | **257** |
| 6 | $\{3, 4\}$ | $\{0, 1, 2\}$ | $(221, 258)$ | 258 |
| 14 | $\{1, 2\}$ | $\{0, 3, 4\}$ | $(215, 259)$ | 259 |
| 6 | $\{0, 4\}$ | $\{1, 2, 3\}$ | $(218, 259)$ | 259 |
| 14 | $\{0, 1, 3\}$ | $\{2, 4\}$ | $(276, 214)$ | 276 |
| 4 | $\{1, 3\}$ | $\{0, 2, 4\}$ | $(198, 279)$ | 279 |
| 4 | $\{0, 1\}$ | $\{2, 3, 4\}$ | $(195, 280)$ | 280 |
| 2 | $\{0, 3, 4\}$ | $\{1, 2\}$ | $(299, 193)$ | 299 |
| **120** | — | — | — | **min = 257, max = 299** |

The complete $120$-row per-permutation certificate (listing each $\sigma$, its unique SPE choice string, loads, makespan, and the first player along the unique OPT path $(M_2, M_2, M_1, M_2, M_1)$ who strictly deviates with exact `dev_cost < stay_cost`) is recorded in `notes/certificate-120-perms.md`.

*(Note on why the minimum is attained at $257$ and why the conjecture fails: the optimal schedule assigns $J_2 = (98, 86)$ and $J_4 = (140, 128)$ to $M_1$ ($238$), and $J_0 = (78, 65), J_1 = (117, 107), J_3 = (81, 66)$ to $M_2$ ($238$). In particular, the single tightest deviation is witnessed by the full $3{,}720$-node check in `verify.py`; for example, on $\sigma = (0, 1, 4, 3, 2)$, player $J_1$ at position $1$ strictly prefers $M_1$ ($257 < 258$), on $\sigma = (2, 0, 3, 1, 4)$, player $J_1$ at position $3$ strictly prefers $M_1$ ($215 < 238$), and on $\sigma = (0, 3, 4, 2, 1)$, player $J_2$ at position $3$ strictly prefers $M_2$ ($217 < 238$)!)*

---

## 4. Conclusion and Verification

Since $\mathrm{OPT}(P) = 238$ and $\min_{\sigma \in S_5} \mathrm{SPE}(P, \sigma) = 257$ with zero ties anywhere across all $120$ decision trees,
$$\mathrm{SPoS} \;\ge\; \mathrm{SPoS}(P) \;=\; \frac{257}{238} \;\approx\; 1.079832 \;>\; 1,$$
refuting the conjecture that $\mathrm{SPoS} = 1$ for two unrelated machines.

Independent zero-float unmemoized verification:
```bash
.venv/bin/python -B -W error -u targets/cgmmp-1611.04159-spos-two-machines/verify.py
```
outputs:
```
PASS OPT: unique OPT = 238 at M1={2,4}, M2={0,1,3} (238,238); 2nd-best = 257
PASS SPE: 120/120 perms, 3720 internal nodes, ties=0, min_margin=1
PASS SPoS(P) = 257/238 = 257/238 (> 1); max SPE = 299
ALL CHECKS PASSED
```
$\square$
