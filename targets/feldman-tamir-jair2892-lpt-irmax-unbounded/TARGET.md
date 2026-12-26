---
id: feldman-tamir-jair2892-lpt-irmax-unbounded
title: "Unbounded Maximum Improvement Ratio (IR_max = Omega(m)) for LPT-Originated Coalitional Deviations"
source: "Michal Feldman and Tami Tamir, Approximate Strong Equilibrium in Job Scheduling Games, Journal of Artificial Intelligence Research 36 (2009), pp. 387-414, Section 4 (p. 399) and Section 8 Open Problem 2 (p. 406)"
identifiers:
  - "doi:10.1613/jair.2892"
  - "jair:10631"
  - "arXiv:1401.3494"
doi: "10.1613/jair.2892"
vor_url: "https://www.jair.org/index.php/jair/article/view/10631"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10631/25420"
license: "© 2009 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2009-07"
published: "2009-11"
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T00:50:59Z
---

# Disproof of the $2 - \frac{1}{m}$ Conjecture and Constant Bound on $\mathrm{IR}_{\max}$ for LPT Schedules

## Source Statement (Verbatim)

In *Approximate Strong Equilibrium in Job Scheduling Games*, Journal of Artificial Intelligence Research 36 (2009), pp. 387–414 (Submitted 07/09; published 11/09), Feldman and Tamir define the maximal improvement ratio $\mathrm{IR}_{\max}(s)$ of a schedule $s$ on $m$ identical machines (Section 2.2, p. 393, Definition 2.2) over all profitable deviations $s' = (s_{-\Gamma}, s'_{\Gamma})$ of coalitions $\Gamma \subseteq N$ (explicitly allowing a coalition member $j \in \Gamma$ to remain on its machine if it strictly reduces its cost).

In Section 4 (p. 399), immediately before Theorem 4.3, they write:

> The above bound is tight, as demonstrated in Figure 4 for $m = 3$ (where the improvement ratio is $2 - \frac{1}{m} = \frac{5}{3}$). Moreover, this figure shows that this lower bound can be generalized for any $m \ge 3$. Note that the coalitional deviation in this example obeys the flower structure. We believe that this example is tight, as the flower structure seems to enable the largest possible decrease in the load of a single machine. The job of load $1 + \varepsilon$ that remains on $M_1$ improves its cost from $2m - 1 + \varepsilon$ to $m(1 + \varepsilon)$, that is, for this job, $j$, $IR(j) = \frac{2m-1+\varepsilon}{m(1+\varepsilon)} = 2 - \frac{1}{m} - \delta$.

In Section 8 (*Conclusions and Open Problems*, p. 406), they write:

> As for $IR_{max}$, it is bounded by a constant for LPT schedules, but there is no universal bound for NE schedules.
> ...
> **2.** For $IR_{max}$ of LPT-originated deviations, and $m \ge 3$ we presented a lower bound of $2 - \frac{1}{m}$ and a matching upper bound of $\frac{5}{3}$ for $m = 3$. Closing this gap for a general $m$ is left as an open problem.

## Outcome

**Disproved ($\mathrm{IR}_{\max}$ is not bounded by $2 - \frac{1}{m}$, nor by any constant independent of $m$, for LPT schedules with $m \ge 5$).**

1. **Concrete $m = 5$ counterexample.** An explicit 17-job integer instance on $m = 5$ identical machines with job sizes in $\{100, 101, 102, 103, 104\}$ has a valid LPT schedule (and pure Nash equilibrium) with loads $(404, 304, 304, 404, 304)$ and a strictly profitable 12-job coalitional deviation yielding loads $(208, 403, 403, 303, 403)$. The job of size $104$ remaining on $M_0$ achieves improvement ratio $404 / 208 = 101 / 52 \approx 1.9423 > 9 / 5 = 1.8 = 2 - \frac{1}{5}$.
2. **Unbounded tie-free infinite family for all $m \ge 5$.** For every integer $m \ge 5$ and every integer $K \ge m$, there is an explicit instance $I_{m,K}$ with $n = m^2 - 2m + 2$ **strictly distinct** positive integer job sizes whose LPT assignment $s_{m,K}$ is **unique** up to relabeling empty initial machines (every step $t \ge m$ has a unique minimum-load machine, so no tie-breaking rule is needed), and which admits a strictly profitable coalitional deviation $s'_{m,K}$ such that
   $$\mathrm{IR}_{\max}(s_{m,K}) \ge \frac{L_0}{L'_0} > \frac{(m - 1)K}{2K + 2m - 1} \xrightarrow{K \to \infty} \frac{m - 1}{2}.$$
   In particular, $\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2} = \Omega(m)$ for all $m \ge 5$, disproving both the conjectured tightness of $2 - \frac{1}{m}$ (already at $m = 5$) and the Section 8 (p. 406) statement that $\mathrm{IR}_{\max}$ is bounded by a constant for LPT schedules.
3. **Robustness to migrating-only $\mathrm{IR}_{\max}$.** Even if one restricted $\mathrm{IR}_{\max}$ to *migrating* coalition members ($s_j \neq s'_j$), the job of size $N + (m - 1)u + G - 1$ migrating from $M_{m-1}$ to $M_0$ in the very same deviation $s'_{m,K}$ satisfies
   $$\mathrm{IR}^{s_{m,K}, s'_{m,K}}(j_R^*) = \frac{L_{m-1}}{L'_0} > \frac{(m - 2)K}{2K + 2m - 1} \xrightarrow{K \to \infty} \frac{m - 2}{2},$$
   which already exceeds $2 - \frac{1}{m}$ for all $m \ge 6$ and is still unbounded ($\Omega(m)$).

The underlying reason the conjecture fails is that for $m \ge 5$, LPT-originated deviations need not obey the flower structure of Definition 2.5 (p. 394): a non-hub edge between machines $M_1$ and $B = M_{m-2}$ enables $M_0$ to shed $m - 3$ jobs while remaining strictly profitable for every participating machine.

## Files

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — complete self-contained proof of the concrete $m = 5$ counterexample and the tie-free infinite family $I_{m,K}$ for all $m \ge 5$ and $K \ge m$, including exact load bounds and robustness to migrating-only $\mathrm{IR}_{\max}$.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, zero divisions, zero modulo, zero exponentiation, AST self-audit) checking the 17-job $m = 5$ instance, the unperturbed family for $m = 5 \dots 20$, and the strictly tie-free unique-LPT family for $m = 5 \dots 30$.

## Scope and Non-Claims

- This result refutes the conjectured tightness of $2 - \frac{1}{m}$ (Section 4, p. 399), refutes the constant-bound statement for LPT schedules (Section 8, p. 406), and establishes $\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2}$ for all $m \ge 5$ (and $\ge \frac{m - 2}{2}$ for migrating jobs only).
- It does **not** determine the exact supremum of $\mathrm{IR}_{\max}(s)$ over all LPT schedules for $m \ge 4$ (no matching upper bound for $m \ge 5$ is proved here, and the case $m = 4$ is not settled).
- It does **not** contradict Theorem 4.2 ($m = 3$, $\mathrm{IR}_{\max}(s) \le \frac{5}{3}$), Theorem 4.3, Corollary 3.10 ($\mathrm{IR}_{\min}$ for LPT), or Theorem 5.1 / Section 5 ($\mathrm{DR}_{\max}$).
- `verify.py` uses pure integer arithmetic (`+`, `-`, `*`, exact cross-multiplication) with zero divisions, zero modulo, zero bit-shifts, and zero floating-point operations.
