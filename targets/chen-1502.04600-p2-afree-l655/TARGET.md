---
slug: chen-1502.04600-p2-afree-l655
source: "arXiv:1502.04600v1 (Bo Chen, Ed Coffman, Dariusz Dereniowski, and Wiesław Kubiak, 2015/2016; J. Sched. 19:701–728, doi:10.1007/s10951-015-0446-9)"
status: reported
owner: scout-1
updated: 2027-01-01T05:17:00Z
identifiers:
  - "arXiv:1502.04600v1"
  - "doi:10.1007/s10951-015-0446-9"
  - "A-free maximal schedule"
  - "P2|pmtn,prec,rj,pj=1|sumCj"
---

# Chen–Coffman–Dereniowski–Kubiak (`arXiv:1502.04600v1`, §4 `L655`): Existence of an $\mathcal{A}$-Free Maximal Schedule for General Precedence Constraints

- **Origin:** Split from [../chen-1502.04600-p2-pmtn-prec-normal/TARGET.md](../chen-1502.04600-p2-pmtn-prec-normal/TARGET.md), which remains **open** for Conjecture `§1 L103` (existence of a general-DAG instance with no normal optimal schedule) and Main Open Problem `§6 L2154–2156` (generalizing Corollary `\ref{cor:main}`'s $1/2^{2n}$-resolution bound to general DAGs).
- **Primary source:** Bo Chen, Ed Coffman, Dariusz Dereniowski, and Wiesław Kubiak, *Structural Properties of an Open Problem in Preemptive Scheduling* (`arXiv:1502.04600v1`, Feb 2015; published as *Normal-form preemption sequences for an open problem in scheduling theory*, *Journal of Scheduling* **19**:701–728, Dec 2016, `doi:10.1007/s10951-015-0446-9`), `normal_v34_arxiv.tex`, §4 (`L655`).

## Verbatim Open Question (`normal_v34_arxiv.tex`, §4, `L655`)

> The proof works for in-trees, however, it does not for general precedence constraints. The question whether there is an $\mathcal{A}$-free maximal schedule for each $\mathcal{J}$ and general precedence constraints remains open.

## Candidate Resolution

- **Answer:** **NO** — refuted by the unweighted 12-job instance $\mathcal{J}_{12}$ (and weakly connected 13-edge variant $\mathcal{J}_{12}^+ = \mathcal{J}_{12} \cup \{0 \prec 5\}$), which has $\mathrm{OPT} = 95/2$ achieved by a normal optimal schedule ($i = \infty$), yet every optimal (and hence every maximal) schedule contains an $\mathcal{A}$-configuration formed by $\{3, 4\}$ of length $\ell = 1/2$ starting at $e_7 = 7/2$.
- **Write-up:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- **Exact verifier:** [verify.py](verify.py) (zero-float, zero-complex, zero-`ast.Div` pure `Fraction` arithmetic)

## Novelty Receipts (Copied from Parent Target)

- Gate 2 receipt: [novelty-g2-watch-3-20261231.md](notes/novelty-g2-watch-3-20261231.md)
- Gate 3 receipt: [novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md)
