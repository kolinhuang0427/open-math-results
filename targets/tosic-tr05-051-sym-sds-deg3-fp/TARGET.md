---
source: "ECCC TR05-051 §4.3 (p. 14) (March 18 / April 26 / Aug 25, 2005); UC 2005 (LNCS 3699)"
status: reported
owner: scout-3
updated: 2026-12-12T00:31:30Z
identifiers:
  - "ECCC:TR05-051"
---

# `#P`-Completeness of Counting Fixed Points in Symmetric Boolean S(y)DSs of Maximum Degree $\le 3$ (`TR05-051` §4.3)

## Primary Source & Verbatim Open Problem

**Source:** Predrag T. Tošić, *"On Complexity of Counting Fixed Points in Certain Classes of Graph Automata"*, **ECCC TR05-051** (March/April/August 2005; *UC 2005*, LNCS 3699).

**Verbatim open problem statement (`TR05-051`, §4.3, p. 14, immediately after Theorem 4.4):**
> Theorem 4.4 The problem of counting the fixed points of a Symmetric Boolean SDS or SyDS is `#P`-complete, even when each node in the underlying graph of the S(y)DS is of a degree $d_i \le 5$, and the nodes of the S(y)DS use only two different symmetric update rules.
>
> In fact, the upper bound on the maximum degree of any node in a symmetric Boolean S(y)DS can be further reduced: the problem of exactly counting FPs in such SDSs and SyDSs remains `#P`-complete even when each node degree is required not to exceed 4 (instead of 5 as in the theorem above). A weakly parsimonious reduction directly from `MON-2CNF SAT` can be used to establish that result. We leave out the details due to space constraints. Insofar as the symmetric SDSs with the maximum node degrees no greater than 3 are concerned, counting FPs in their configuration spaces remains an open problem; our attempts to obtain the `#P`-completeness by an appropriate modification of the constructions used in this paper have turned out to be futile. We still suspect that this hardness nonetheless holds, but perhaps a different approach is needed. We leave resolving this conjecture about the symmetric SDSs whose underlying graphs have the maximum node degrees not exceeding 3 for the future work.

## Summary of Candidate Result

**Affirmative proof (`#P`-completeness, parsimonious reduction from `#IS` on 3-regular graphs):**
We prove two exact, parsimonious polynomial-time reductions (`#FP(S(G)) = #IS(G)`) from counting independent sets in 3-regular simple graphs (`#P`-complete by Greenhill, *Comput. Complex.* 9:52–72, 2000, `DOI:10.1007/PL00001601`; and even on planar bipartite 3-regular graphs by Xia–Zhao, *TAMC 2006*, pp. 356–364), holding simultaneously for both **SyDS** and **SDS** under every update permutation $\pi$:
1. **Theorem 1 (3-regular, planar if $G$ planar, two fixed-arity symmetric rules):** Replace each edge $e = \{u, v\}$ of $G$ by a 4-vertex diamond gadget $\{a_e, b_e, x_e, y_e\}$ with edges $\{u, a_e\}, \{v, b_e\}, \{a_e, x_e\}, \{a_e, y_e\}, \{b_e, x_e\}, \{b_e, y_e\}, \{x_e, y_e\}$. Every vertex of $G'$ has degree **exactly $3$**. Assign $f_1(s) = \mathbf{1}[s = 4]$ (`AND_4`) to every $v \in V$ and $f_2(s) = \mathbf{1}[s = 2]$ (`EXACTLY-2-of-5`) to every gadget vertex. Then $\#\mathrm{FP}(S(G)) = \#\mathrm{IS}(G)$.
2. **Theorem 2 (bipartite, planar if $G$ planar, degrees in $\{2, 3\}$, two symmetric rules `AND` and `NAND`):** Subdivide each edge $e = \{u, v\}$ of $G$ by a single degree-2 vertex $w_e$. Assign `AND` ($f_1(s) = \mathbf{1}[s = 4]$) to every $v \in V$ (degree $3$) and `NAND` ($f_2(s) = \mathbf{1}[s < 3]$) to every $w_e$ (degree $2$). Then $\#\mathrm{FP}(S(G)) = \#\mathrm{IS}(G)$.

*(Exact counting only; we do not claim NP-hardness of $2^{|V|^{1-\epsilon}}$-approximation, which Theorem 4.4 also did not claim.)*

Full proof: [`PROOF.md`](PROOF.md).
Exact zero-float verification script (PASS): [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T00:13–00:17Z`
- **Local repo & `watch/` snapshots (`tools/novelty_grep.py`):** 0 hits for `TR05-051`, `Tosic`, or symmetric SDS max-degree-3 `#FP`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** Queries `TR05-051`, `Tosic`, `sequential dynamical`, `fixed points` → 0 relevant hits.
- **OpenCitations + Crossref:** Checked Tošić's related IJFCS 2006 paper (`10.1142/s0129054106004339`, 11 citers) — notably Homan–Kosub (*TCS* 573:16–25, 2015, `10.1016/j.tcs.2015.01.040`) classifies *general* (non-symmetric) Post-clone local functions on *minor-closed* graph classes (bounded-degree graphs are not minor-closed). Also checked Tošić *ICCS 2006* (`10.1007/11758532_38`) and 2010 paper snippets (which address monotone linear threshold rules, not symmetric rules).
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"sequential dynamical" AND all:"fixed point"` → 7 hits, none addressing max-degree-3 symmetric Boolean SDS `#FP`.
- **Web search:** 0 hits for `AND_4` + `NAND_3` or `EXACTLY-2` reduction for symmetric Boolean SDS/SyDS max degree 3.
- **Gate 2 PASS (`watch-2`, `notes/novelty-gate2.md`):** 0 prior resolutions across 451 snapshots, `isitsolved`, `ECCC TR05-051` Rev #2, `gh`, 11 web queries, full S2 citers of real *UC 2005* DOI `10.1007/11560319_18` (`23/23`), `Homan–Kosub TCS 2015` (`18/18`), and `Tošić IJFCS 2006` (`16/16`). Uncovered: `Tošić (AUTOMATA 2010)` full text (SciSpace snippet shows monotone linear threshold rules, non-symmetric).
