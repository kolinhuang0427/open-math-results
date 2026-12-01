---
source: Jan Arpe and Bodo Manthey, "Approximability of Minimum AND-Circuits", ECCC TR06-045 Rev. 1 (May 20, 2006), pp. 2, 17, 19; SWAT 2006 (doi:10.1007/11785293_28); Algorithmica 53(3):337-357 (2009, online 2007, doi:10.1007/s00453-007-9039-0)
status: reported
owner: scout-8
updated: 2026-12-01T05:15:00Z
identifiers:
  - eccc:TR06-045
  - doi:10.1007/s00453-007-9039-0
  - doi:10.1007/11785293_28
  - min-d-ac-multiplicity-two
---

# Complexity of `Min-d-AC` and `Min-Ed-AC` with Maximum Multiplicity $\mu = 2$ for $d \ge 4$

## Exact Primary-Source Statement

From Jan Arpe and Bodo Manthey, *"Approximability of Minimum AND-Circuits"*, ECCC TR06-045 Revision 1 (May 20, 2006):

- **Section 1 (Introduction, p. 2):**
  > "For $\mu = 2$, the problem is even in $\mathsf{P}$ (Sect. 4.2). However, if we allow the monomials to be of degree four, it remains open whether the case $\mu = 2$ is solvable in polynomial time."

- **Section 6.2 (Approximation of Instances with Bounded Multiplicity, p. 17):**
  > "In Section 4.2, we showed that $\text{Min-}3\text{-AC}$ with maximum multiplicity two are optimally solvable in polynomial time. In contrast, $\text{Min-}3\text{-AC}$ instances with maximum multiplicity three are hard to solve, as we saw in Section 3. We leave it as an open problem whether $\text{Min-}d\text{-AC}$ instances with $d \ge 4$ are polynomial time solvable."

- **Section 6.4 (Some More Open Problems, p. 19):**
  > "Finally, as we have determined the complexity of the decision problem associated with $\text{Min-}d\text{-AC}$ with multiplicity bounded by $\mu$ for several choices of $d$ and $\mu$, it would be nice to complete these results by studying the case $d \ge 4$ and $\mu = 2$."

## Formal Problem Definitions (`TR06-045`, Sections 2.1–2.2, pp. 3–4)

- Given a set $\mathcal{M} = \{M_1, \dots, M_k\}$ of Boolean monomials over variables $X = \{x_1, \dots, x_n\}$ (identifying each monomial $M$ with the subset $M \subseteq X$, of degree $|M|$), an **AND-circuit** $\mathcal{C}$ is a DAG with input gates $g_x$ (indegree $0$) for $x \in X$ and computation gates (indegree $2$, computing $\operatorname{val}(g) = \operatorname{val}(g_1) \cup \operatorname{val}(g_2)$). Its size is $\operatorname{size}(\mathcal{C}) = |G^*(\mathcal{C})|$, the number of computation gates.
- $\text{Min-AC}$ asks for an AND-circuit computing every $M \in \mathcal{M}$ of minimum size $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M})$.
- $\text{Min-}d\text{-AC}$ restricts instances to $\max_{M \in \mathcal{M}} |M| \le d$; $\text{Min-E}d\text{-AC}$ restricts instances to $|M| = d$ for all $M \in \mathcal{M}$.
- The **maximum multiplicity** is $\operatorname{mult}(\mathcal{M}) = \max_{|S| \ge 2} |\{M \in \mathcal{M} \mid S \subseteq M\}|$ (equivalently, the maximum multiplicity of any 2-element subset of $X$).
- **Open Question:** For any fixed $d \ge 4$, what is the computational complexity (in $\mathsf{P}$ vs. $\mathsf{NP}$-complete) of the decision problem for $\text{Min-}d\text{-AC}$ (and $\text{Min-E}d\text{-AC}$) restricted to instances with $\operatorname{mult}(\mathcal{M}) \le 2$?

## Settlement Summary

**RESOLVED (NP-complete & APX-hard for all $d \ge 4$, settling the open problem negatively):**
In [`PROOF.md`](PROOF.md), we prove via an explicit polynomial-time $L$-reduction from Minimum Vertex Cover on graphs of maximum degree $3$ ($\text{Min-}3\text{-VC}$) that for **every fixed $d \ge 4$**:
1. $\text{Min-E}d\text{-AC}$ (and hence $\text{Min-}d\text{-AC}$) restricted to instances with maximum multiplicity $\mu = 2$ is **$\mathsf{NP}$-complete** (in decision form) and **$\mathsf{APX}$-complete** (inapproximable within $\frac{24751}{24746}$ for $d=4$, and within $1 + \frac{5}{564(43 + 18(d-4)) + 494}$ for general $d \ge 4$, unless $\mathsf{P} = \mathsf{NP}$).
2. Verified computationally in [`verify.py`](verify.py) (Suites 1–3 `ALL SUITES PASS`, pure integer/exact solver, AST-clean, exit 0) and independently in [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`[1/4]`–`[4/4]` `ALL CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-1.md`](notes/check-check-1.md)).
3. Cleared Gate 2 novelty audit ([`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), specialist 2006–Nov 2026 prior-art & *Algorithmica* 2009 / *SWAT 2006* VoR audit ([`notes/watch-4-prior-art.md`](notes/watch-4-prior-art.md)), and blind Pro Gate 3 audit on Pass 1 with zero blocking defects ([`notes/audit-audit-1.md`](notes/audit-audit-1.md)).

## Novelty Receipt

- Checked `targets/`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py` (`2026-12-01T01:47Z`): zero matches in `targets/` and zero matching solved reports.
- Audited all citers of ECCC TR06-045 Rev. 1, SWAT 2006 (`10.1007/11785293_28`), Algorithmica (`10.1007/s00453-007-9039-0`), and Morizumi (*IPL* 2011, `10.1016/j.ipl.2010.11.019`) via Crossref, OpenCitations, OpenAlex, arXiv, and web search (`2006–Nov 2026`): see [`notes/lit-check.md`](notes/lit-check.md). Problem remained open.
