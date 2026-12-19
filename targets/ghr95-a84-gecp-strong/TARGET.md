---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix A, Problem A.8.4 (Remarks, p. 188), citing Stephen A. Vavasis, 'Gaussian elimination with pivoting is P-complete', SIAM J. Discrete Math. 2(3):413-423, 1989"
status: reported
owner: scout-5
updated: 2026-12-13T00:42:00Z
identifiers:
  - GHR95
  - A.8.4
  - GECP
  - complete pivoting
  - strongly P-complete
  - Vavasis
  - unary
---

# `ghr95-a84-gecp-strong` — Gaussian Elimination with Complete Pivoting (`GECP`) Is Strongly $\mathsf{P}$-Complete

## Source & Verbatim Open Problem (`GHR95`, p. 188)

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix A, **Problem A.8.4** (p. 188), citing S. A. Vavasis [361] (*SIAM J. Discrete Math.* 2(3):413–423, 1989).
- **Age:** **37 years** (1989–2026); 31 years in `GHR95` (1995).
- **Verbatim Problem & Open Question (`GHR95`, pp. 187–188):**
  > **A.8.4 Gaussian Elimination with Partial Pivoting (GEPP)**
  >
  > **Given:** An $n \times n$ matrix $A$ with entries over the rationals and an integer $l$.
  > **Problem:** Is the pivot value for the $l$th column positive when Gaussian elimination with partial pivoting is performed on $A$?
  >
  > **Remarks:** ... Vavasis also shows that Gaussian elimination with complete pivoting is $\mathsf{P}$-complete. In complete pivoting both rows and columns are interchanged so that the largest remaining matrix entry can be used as a pivot. Complete pivoting is known to be numerically stable. **The reduction for complete pivoting does not show the problem is strongly $\mathsf{P}$-complete. This question is open.**

*(And Definition 9.1.4, p. 102: a decision problem is **strongly $\mathsf{P}$-complete** iff it is $\mathsf{P}$-complete and remains $\mathsf{P}$-complete when restricted to instances $I$ with $\mathrm{Max}(I) \le p(|I|)$ for some polynomial $p$.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T00:28Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'gecp|complete.piv|a84|vavasis'` → 0 matching entries (`ghr95-b52-geppff` treats partial pivoting over finite fields).
- **`tools/novelty_grep.py "complete pivoting" "GECP" "A.8.4"`:** 0 relevant hits across 696 snapshots (only 1 unrelated Lean filename `TableauEdgeCPT.lean`).
- **`tools/isitsolved_watch.py query "complete pivoting" "GECP"`:** 0 relevant hits.
- **Web search (1989–2026):** 0 papers proving `GECP` is strongly $\mathsf{P}$-complete.
- **OpenCitations check (`10.1137/0402037`, Vavasis 1989):** `3/3` citers already checked in `targets/ghr95-b52-geppff/notes/novelty-gate2.md` (`#265`); none prove `GECP` strongly $\mathsf{P}$-complete.

## Main Result (`PROOF.md`)

**Theorem.** *Gaussian Elimination with Complete Pivoting (`GECP`) over $\mathbb{Z}$ (and $\mathbb{Q}$) is **strongly $\mathsf{P}$-complete** under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$). Specifically, from any topologically ordered fan-in $2$, fan-out $\le 2$ `NANDCVP` circuit with $G \ge 100$ nodes, we construct in logspace a **nonsingular** $2G \times 2G$ integer matrix $B \in \mathbb{Z}^{2G \times 2G}$ with:*
1. **$\mathrm{Max}(B) = 2000\, G^2 = 500\, N^2 = O(|B|)$** *(polynomial / unary entries, where $N = 2G$)*;
2. **$\det(B) = \pm \prod_{i=0}^{G-1} (\nu\, d_i) \ne 0$**;
3. **Strict unique global maximum** *at every step $k = 0, \dots, G - 1$ (zero row ties, zero column ties, zero column swaps — independent of any tie-breaking convention!)*;
4. *At step $k = G - 1$, the pivot value is **strictly positive** (and taken from initial row $2G - 1$) iff $C(x) = 1$, and **strictly negative** (and taken from initial row $2G - 2$) iff $C(x) = 0$.*

Thus **both** standard `GECP` decision formulations (*"Is the pivot for step/column $l$ positive?"* and *"Is the pivot for step/column $l$ taken from initial row $i$?"*) are strongly $\mathsf{P}$-complete, even with adversarial tie-breaking!
