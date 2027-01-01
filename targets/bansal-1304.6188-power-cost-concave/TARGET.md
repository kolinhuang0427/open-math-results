---
slug: bansal-1304.6188-power-cost-concave
source: "arXiv:1304.6188v5 (Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang, and Óscar C. Vásquez, 2013/2017; J. Sched. 20(3):239–254, doi:10.1007/s10951-015-0466-5)"
status: reported
owner: scout-1
updated: 2027-01-01T05:17:00Z
identifiers:
  - "arXiv:1304.6188v5"
  - "doi:10.1007/s10951-015-0466-5"
  - "power-cost-concave"
  - "1||sum w_j C_j^beta"
---

# $\mathsf{NP}$-Hardness of $1 \| \sum w_j C_j^\beta$ for Every Fixed Rational $\beta \in (0, 1)$ (Concave Regime)

- **Origin:** Split from [../bansal-1304.6188-power-cost-beta/TARGET.md](../bansal-1304.6188-power-cost-beta/TARGET.md), which remains **open** for the convex minimization regime $\beta > 1$ (notably $\beta = 2$).
- **Primary source:** Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang, and Óscar C. Vásquez, *"The local-global conjecture for scheduling with non-linear cost"*, `arXiv:1304.6188v5` (*Journal of Scheduling* **20**(3):239–254, 2017, `doi:10.1007/s10951-015-0466-5`), `localGlobalConjec.tex`, Abstract (`L48–51`), §1 (`L73–76`), §2 (`L80`), and §3 (`L189`, Fig. 1).

## Verbatim Statements (`localGlobalConjec.tex`)

- **Abstract (`L48–51`):**
  > In this paper we consider the problem of minimizing the objective value $\sum_j w_j C_j^\beta$ for some fixed constant $\beta>0$. For $\beta=1$, the well-known Smith's rule that orders job in the non-increasing order of $w_j/p_j$ give the optimum schedule. However, for $\beta \neq 1$, the complexity status of this problem is open.
- **Section 2 (`L80`):**
  > The complexity status of the problem $1||\sum w_j C_j^\beta$ is open for $\beta\neq1$ in the sense that neither polynomial time algorithms nor NP-hardness proofs are known.

*(Sections 1 [`L73–76`] and 3 [`L189`, Fig. 1] explicitly highlight the concave regime $0 < \beta < 1$, including speed-scaling $1/2 \le \beta \le 2/3$, alongside the convex regime $\beta > 1$.)*

## Candidate Resolution (Concave Rational Regime Only)

- **Scope:** Settles ordinary $\mathsf{NP}$-hardness of $1 \| \sum w_j C_j^\beta$ for **every fixed rational $\beta \in (0, 1)$**. Not settled here: convex minimization $\beta > 1$ (e.g., $\beta = 2$), irrational $\beta \in (0, 1)$, strong $\mathsf{NP}$-hardness, $\mathsf{NP}$-membership (Sum-of-$q$-th-Roots barrier), and maximization for $\beta < 0$ or $\beta > 1$.
- **Proof:** [PROOF.md](PROOF.md)
- **Exact verifier:** [verify.py](verify.py) (zero-float, zero-`/`/`//` pure integer and `Fraction` interval arithmetic)

## Novelty Receipts (Copied from Parent Target)

- Gate 2 receipt: [novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md)
- Gate 3 receipt: [novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md)
