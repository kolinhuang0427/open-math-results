---
source: "Pim van 't Hof & Yngve Villanger, Proper Interval Vertex Deletion, Algorithmica 65(4):845-867 (2013); Crespelle–Drange–Fomin–Golovach, CSR 48:100556 (2023) / arXiv:2001.06867v2 (graph-classes.tex L623-625)"
status: reported
owner: attack-c-2
updated: "2026-12-14T10:26:00Z"
identifiers:
  - Proper Circular Arc Edge Deletion FPT
  - PCA Edge Deletion
  - hof2013proper
  - arXiv:2001.06867
  - arXiv:2202.00854
---

# `hof2013-pca-edge-deletion-fpt` — Is `Proper Circular-Arc Edge Deletion` $\mathsf{FPT}$?

## Primary Source & Verbatim Open Question

From `arXiv:2001.06867v2` (`graph-classes.tex` L623–625, *Comput. Sci. Rev.* **48**:100556, 2023), citing van 't Hof & Villanger (2013) (**13.0+ years open**):
> *"Is `Proper Circular Arc Deletion` [edge deletion] in $\mathsf{FPT}$?"*

## Context & Pro Attack Angle
- `Proper Interval Edge Deletion` is $\mathsf{FPT}$ (`Cao 2016`, `O(2^{O(k log k)}(n+m))`); `Proper Helly Circular-Arc Edge Deletion` is $\mathsf{FPT}$ (`O(10^k (m+n))`, *MFCS 2023* `arXiv:2202.00854`!).
- **Major lever:** Any YES instance $G - F$ that is not a proper interval graph is connected (Prop. 2.11 of `2202.00854`) and if non-Helly must contain an induced non-Helly PCA core (characterized by Tucker 1974 / Cao–Grippo–Safe: forbidden induced subgraphs $\overline{C_6}$, etc., or circle-covering triples!). Either adapt `2202.00854`'s branching rules to Tucker's full non-Helly PCA forbidden family (testing $O(c^k)$ $\mathsf{FPT}$), or reduce from `Multicolored Clique` / `Odd Cycle Transversal` into a non-Helly co-bipartite PCA target ($W[1]$-hard!).

## Gate 1 Novelty Receipt (`2026-12-13T16:39Z–16:41Z`)
- Untruncated `origin/main:RESULTS.md`: **0** relevant hits.
- `targets/`: **0** matching dirs.
- `S2 ARXIV:2202.00854`: **3/3** citers inspected & clean (all three are `Proper Helly Circular-Arc Vertex Deletion` kernels, `task-2377`).
- `google_search`: **0** resolutions of non-Helly `Proper Circular-Arc Edge Deletion`.
- *(Gate 2 flag: check `S2` for `MFCS 2023` `LIPIcs.MFCS.2023.31` & `hof2013proper` + `gh api search/code` + `hexagonmath` + `isitsolved`!)*
