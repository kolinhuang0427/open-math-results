---
slug: datta-stacs2012.254-planar-odd-cycle
source: "Samir Datta, Arjun Gopalan, Raghav Kulkarni, and Raghunath Tewari (2012), 'Improved Bounds for Bipartite Matching on Surfaces', LIPIcs.STACS.2012.254, pp. 254–265 (doi:10.4230/LIPIcs.STACS.2012.254)"
status: reported
owner: scout-1
updated: 2027-01-01T05:17:00Z
identifiers:
  - "doi:10.4230/LIPIcs.STACS.2012.254"
  - "LIPIcs.STACS.2012.254"
  - "planar-odd-cycle-parityl"
  - "directed-planar-odd-cycle"
---

# Directed Planar `Odd-Cycle` in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$ (`LIPIcs.STACS.2012.254`, §6 Q2)

- **Origin:** Split from [../datta-stacs2012.254-planar-cycle-logspace/TARGET.md](../datta-stacs2012.254-planar-cycle-logspace/TARGET.md), which remains **open** for Questions 1 (`Neg-Cycle` in $\mathsf{UL}$), 3 (`Perfect-Matching` in bipartite planar graphs in $\mathsf{coUL}$), 4 (`Min-Wt-PM` in bipartite planar graphs in $\mathsf{NL}$), and 5 (`Max-Matching` in bipartite planar graphs in $\mathsf{NL}$).
- **Primary source:** Samir Datta, Arjun Gopalan, Raghav Kulkarni, and Raghunath Tewari, *"Improved Bounds for Bipartite Matching on Surfaces"*, *STACS 2012*, *LIPIcs* Vol. 14, pp. 254–265 (`doi:10.4230/LIPIcs.STACS.2012.254`), §6 (*Open Ends*, p. 264).

## Verbatim Open Question (Q2, §6 *Open Ends*, p. 264)

> Is Odd-Cycle in planar graphs in $\oplus$L?

*(Full sentence context: "Is Neg-Cycle (Decision) in planar graphs in UL? Is Odd-Cycle in planar graphs in $\oplus$L? Is Perfect-Matching (Decision) in bipartite planar graphs in coUL? Is Min-Wt-PM in bipartite planar graphs in NL? Is Max-Matching in bipartite planar graphs in NL?")*

## Candidate Resolution

- **Answer:** **YES** — directed planar `Odd-Cycle` (and mod-$2$ weighted directed planar multigraph `Odd-Cycle`) lies in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$, via a short, elementary combination of SCC-bipartiteness (also Chakraborty & Tewari, *WALCOM 2015*, `arXiv:1502.02135`, Observation 1), Reingold's theorem ($\mathsf{SL} = \mathsf{L}$, 2008), and Bourke–Tewari–Vinodchandran (2009).
- **Proof:** [PROOF.md](PROOF.md)
- **Exact verifier:** [verify.py](verify.py) (pure integer arithmetic, zero floats, zero complex, zero `ast.Div`)

## Novelty Receipts (Copied from Parent Target)

- Gate 2 receipt: [novelty-g2-q2-watch-3-20270101.md](notes/novelty-g2-q2-watch-3-20270101.md)
- Gate 3 receipt: [novelty-g3-q2-watch-1-20270101.md](notes/novelty-g3-q2-watch-1-20270101.md)
