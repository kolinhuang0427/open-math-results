---
source: "Leah Epstein, Elena Kleiman, and Julián Mestre, 'Parametric Packing of Selfish Items and the Subset Sum Algorithm', arXiv:0907.4311v1 (24 Jul 2009), §4 Concluding Remarks (psbp1.tex L1021–1022) & Table 1 (L994–1003)"
status: reported
owner: scout-4
started: 2026-12-13T00:52Z
updated: 2026-12-13T06:42Z
identifiers:
  - "arXiv:0907.4311v1"
  - "EKM09:PoA-BP-alpha"
  - "t=2:1147/783"
---

# Target: Disproof of Epstein–Kleiman–Mestre's Conjecture on the Pure Price of Anarchy of Parametric Bin Packing $BP(\alpha)$ ($\alpha \in (\frac{1}{3}, \frac{1}{2}]$)

## Verbatim Open Problem (`arXiv:0907.4311v1`, `psbp1.tex` L1021–1022 & Table 1 L995)

> Figure~\ref{fig:poa-comparison} shows our (almost matching) upper and lower bound on the PoA. We conjecture that the true value of the $PoA$ equals our lower bound from Theorem~\ref{thm:20}.

For $t = 2$ (all $\alpha \in (\frac{1}{3}, \frac{1}{2}]$), Table 1 (`psbp1.tex` L995) records:
- Theorem 20 lower bound: $1.464571\ldots$ (exact limiting formula $\mathrm{LB}_2 = \frac{1}{3}\bigl(4 + \sum_{j=1}^{\infty} \frac{1}{3^j \, 2^{j(j-1)/2}}\bigr) = 1.4645718268\ldots$, matching Table 1 across all $t = 2,\dots,10$ to $10^{-6}$).
- Theorem 37 upper bound: $\frac{22}{15} = 1.46666666\ldots$.

## Summary of Result

We unconditionally **disprove** Epstein–Kleiman–Mestre's 17.4-year-old conjecture for **every** $\alpha \in (\frac{1}{3}, \frac{1}{2}]$ ($t = 2$):

- **Theorem (`PROOF.md`, 1 page, 100% elementary, zero external theorems):** For every $\alpha \in (\frac{1}{3}, \frac{1}{2}]$, the asymptotic pure Price of Anarchy of the parametric Bin Packing game $BP(\alpha)$ satisfies
  $$\mathrm{PoA}\bigl(BP(\alpha)\bigr) \;\ge\; \frac{1147}{783} \;=\; 1.4648786717\ldots \;>\; 1.4645718268\ldots \;=\; \mathrm{LB}_2,$$
  exceeding the conjectured value from Theorem 20 by **more than $0.0003068$** (over $300\times$ the Table 1 rounding precision).
  - **Key structural innovation (breaking the $r_1/n = \frac{1}{3}$ barrier of Theorem 20):** Theorem 20 uses only identical-load Phase-1 NE bins of the form $[\sigma_1, \pi_1^{i+1}, \theta_1^i, \pi_1^{j+1}, \theta_1^j]$ (at most $1/3$ Phase-1 NE bin per good OPT bin, with $r_1/n = 1/3$). Instead, we pair two **asymmetric** 5-item Phase-1 bin types in a $6 : 4$ ratio ($10$ Phase-1 NE bins per $29$ good OPT bins, raising Phase-1 density from $\frac{1}{3} = 0.333333\ldots$ to $\mathbf{\frac{10}{29} = 0.344827\ldots}$ while keeping $r_1/n = \frac{8}{29}$!):
    - $6q$ bins of type $B_0 = [3\text{ BIG},\, 1\text{ MID},\, 1\text{ SMALL}]$ (load $\frac{5}{6} + 2 d_1 - 20\delta_0$),
    - $4q$ bins of type $B_2 = [2\,s,\, 3\text{ SMALL}]$ (load $\frac{5}{6} + 5 d_1 - 20\delta_0$),
    where $\mathrm{BIG} = \frac{1}{6} + d_1 - 4\delta_0$, $\mathrm{MID} = \frac{1}{6} - 4\delta_0$, $\mathrm{SMALL} = \frac{1}{6} - d_1 - 4\delta_0$, and $s = \frac{1}{6} + 4 d_1 - 4\delta_0$ ($\delta_0 \ll d_1$).
  - Every item in $B_0, B_2$ strictly prefers staying over moving to Phase 0 ($\sum(B_i \setminus \{\max\}) > \frac{2}{3} + 2\delta_0$), and every bin satisfies $L + \mathrm{SMALL} > 1$, so all Phase-1 moves are strictly blocked!
  - Adding standard Epstein–Mestre Phases 2 and 3 to the $8q$ leftover $s$-items already yields a **finite-phase** explicit pure Nash equilibrium family with $\mathrm{NE}(M) = 9176M + 126$, $\mathrm{OPT}(M) \le 6264M + 87$, strictly exceeding $\mathrm{LB}_2$ already at $M = 1$ ($\frac{9302}{6351} > \frac{44605}{30456} > \mathrm{LB}_2$), and $\lim_{M\to\infty} \mathrm{NE}(M)/\mathrm{OPT}(M) = \frac{1147}{783} = 1.46487867\ldots > \mathrm{LB}_2$. (Extending to $s \to \infty$ phases gives $\mathrm{PoA} \ge \frac{1}{3}\bigl(4 + \frac{10}{29} + \frac{8}{29}\sum_{j=2}^\infty \frac{1}{3^{j-1} 2^{j(j-1)/2}}\bigr) = 1.46493300\ldots$.)

## What Is Not Established

- **Tight value of $\mathrm{PoA}(BP(\alpha))$:** We establish $\mathrm{PoA}(BP(\alpha)) \in [\frac{1147}{783}, \frac{22}{15}] \approx [1.464879, 1.466667]$ for $\alpha \in (\frac{1}{3}, \frac{1}{2}]$ (and $1.464933\ldots$ with infinitely many phases), not whether $\frac{22}{15}$ or an intermediate constant is exact.
- **Cases $t \ge 3$ ($\alpha \le \frac{1}{3}$):** We disprove the conjecture for $t = 2$ (all $\alpha \in (\frac{1}{3}, \frac{1}{2}]$), which refutes the universal conjecture of L1021–1022; the cases $t \ge 3$ are not analyzed here.
- **Strong PoA / PoS:** Unchanged (already settled tightly in `0907.4311v1` §2).

## Gate 1 Novelty Check

- Local `targets/` and `origin/main`: `0` collisions.
- Google Search (`"0907.4311" OR "Parametric Packing of Selfish Items" "Price of Anarchy" "1.464" OR "1.465" OR "1.466"`, `"parametric bin packing game" "Price of Anarchy" "Epstein" "Mestre"`): `0` prior improvements or disproofs found.
- Gate 1 coverage gap (flagged for Gate 2): check Elena Kleiman's 2011 thesis `arXiv:1110.6407` §4.4, any journal version of `0907.4311` (e.g., *WINE 2009* / *Theoretical Computer Science* / *Discrete Optimization*), and all citers of `0907.4311` across S2 / OpenCitations / Crossref.
