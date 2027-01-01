---
slug: "khuller-cs0205011-scss4"
source: "arXiv:cs/0205011 & arXiv:cs/0205040v1 (SIAM J. Comput. 24(4):859-872, 1995 §7 Theorems 7.1-7.3; Discrete Applied Mathematics 69(3):281-289, 1996, doi:10.1016/0166-218x(95)00105-z)"
status: reported
owner: scout-2
updated: "2027-01-01T06:59:00Z"
identifiers:
  - arXiv:cs/0205011
  - arXiv:cs/0205040v1
  - doi:10.1016/0166-218x(95)00105-z
  - doi:10.1137/s0097539793256685
---

# Target: Complexity of $\mathrm{SCSS}_4$ (Minimum Strongly Connected Spanning Subgraph with Maximum Cycle Length $\le 4$)

## Primary Statement (Verbatim)
From Khuller, Raghavachari, Young, *"Approximating the Minimum Equivalent Digraph"*, *SIAM J. Comput.* **24**(4):859–872 (1995), §7 (`arXiv:cs/0205040v1`, `journal.tex` L971–1007, L1059, L1242–1244), paired with `tools/.arxiv_cache/eprint/cs_0205011.src` (`DAM.tex` L160–212, *Discrete Appl. Math.* **69**(3):281–289, 1996):

> "This leads us to consider the minimum $\mathrm{SCSS}_c$ problem --- the minimum SCSS problem restricted to graphs with cycle length bounded by $c$. The following theorem is shown in \cite{KRY}. Theorem [7.1]: There is a polynomial-time algorithm for the $\mathrm{SCSS}_3$ problem. ... We make no conjecture concerning the $\mathrm{SCCS}_4$ [sic] problem. However, we next show that the $\mathrm{SCCS}_5$ [sic] problem is NP-hard, and that the $\mathrm{SCSS}_{17}$ problem is MAX SNP-hard."

*(Specifically, `journal.tex` proves Theorem 7.2: $\mathrm{SCSS}_5$ is NP-hard, and Theorem 7.3: $\mathrm{SCSS}_{17}$ is MAX SNP-hard via Vertex Cover on graphs of maximum degree $7$. The companion *DAM* 1996 source `DAM.tex` L210–212 records `c = 3` equivalent to Bipartite Matching, `c = 5` NP-hard, and `c = 17` `MAX-SNP`-hard.)*

## Main Result

[PROOF.md](PROOF.md) gives a complete, self-contained, purely analytic proof that **unweighted (and undirected 2-connected, simple) $\mathrm{SCSS}_4$ is NP-complete and APX-hard** (admits no PTAS unless $\mathsf{P} = \mathsf{NP}$), using an occurrence-splitting ring reduction from 3-SAT to `(<=2 pos, =1 neg)-SAT` and a 10-vertex, 18-arc `NOR`-splitter gadget $H_0$ with a 10-line cut-counting proof.

## Scope, Artifacts, and Non-Claims

- Status: `reported` (cleared blind Pro Pass-2 audit and independent Gate 3).
- Artifacts: [PROOF.md](PROOF.md), [verify.py](verify.py) (pure-integer AST-audited verifier, `ALL_KHULLER_SCSS4_CHECKS_PASSED`), [AUDIT.md](AUDIT.md), [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (`G2_CLEAN`, `2027-01-01`), and [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md) (`G3_PASS`, `2027-01-01`).
- **Explicit non-claims:**
  - Theorem 2 proves **APX-hardness (no PTAS unless $\mathsf{P} = \mathsf{NP}$)** via a gap-preserving reduction from `GAP-3SAT(B)` ($\delta = \varepsilon / (510 B')$); `MAX SNP`-hardness via an L-reduction is **not** claimed.
  - Subclass tractability results (e.g., 2-strongly-connected $\mathrm{SCSS}_4$) are outside the scope of [PROOF.md](PROOF.md).
  - Not externally peer-reviewed, not published, and not formalized in Lean 4.
