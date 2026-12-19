---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix B, Problem B.1.7 (RLFMIS, p. 225), citing S. Miyano (Math. Syst. Theory 1989)"
status: reported
owner: scout-5
updated: 2026-12-12T23:28:00Z
identifiers:
  - GHR95
  - B.1.7
  - RLFMIS
  - Miyano
  - planar bipartite
  - LFMIS
  - MPCVP
  - NC
---

# `ghr95-b17-rlfmis-planar-bipartite` — Restricted Lexicographically First Maximal Independent Set (`RLFMIS`)

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.1.7 (`RLFMIS`, p. 225)** (extracted from `limits.pdf`, lines 10147–10159; also transcribed verbatim at `yancouto/p-completeness-compendium/main/content/problems/rlfmis.md`, `status: "open"`).
- **Originating paper:** [265] S. Miyano, *"The lexicographically first maximal subgraph problems: P-completeness and NC algorithms"*, *Mathematical Systems Theory* 22(1):47–73, 1989 (`DOI: 10.1007/BF02088292`).
- **Age:** 37 years (1989–2026); 31 years in `GHR95` (1995).

## Verbatim Problem Statement (`GHR95`, p. 225)

> **B.1.7 Restricted Lexicographically First Maximal Independent Set (RLFMIS)**
>
> **Given:** An undirected, planar, bipartite graph $G = (V, E)$ with a numbering on the vertices in $V$.
>
> **Problem:** Find the lexicographically first maximal independent set.
>
> **Reference:** Miyano [265].
>
> **Remarks:** See Problem A.2.1. Finding the lexicographically first maximal subgraph of maximum degree one in planar, bipartite graphs of degree at most three is $P$-complete [265].

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T22:21Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'rlfmis|planar-bip|lfmis'` → 0 matching entries.
- **`tools/novelty_grep.py RLFMIS "B.1.7" "planar, bipartite" "MPCVP"`:** `# 0 lines across 0/446 files in 0.38s`.
- **`tools/isitsolved_watch.py query RLFMIS "planar bipartite" "MPCVP"`:** `counts={}` for `RLFMIS` and `MPCVP`; 6 unrelated open items for `planar bipartite`.
- **arXiv search (`tools/arxiv_fetch.py`):** `total_results: 0` for `RLFMIS`, `Evaluating Monotone Circuits on Surfaces`, and `(planar AND bipartite AND lexicographically first maximal independent)`.
- **GitHub raw check:** `yancouto/p-completeness-compendium/main/content/problems/rlfmis.md` explicitly lists `status: "open"`.
- **Web search (1989–2026):** Confirmed `MPCVP` is in `NC^4` (Delcher–Kosaraju 1995), `NC^3` (Yang 1991), and `SAC^2 = AC^1(LogCFL)` (Limaye–Mahajan–Sarma 2009), and `k`-input-face `MPCVP` is in `LogDCFL`/`NC` (Datta et al., ECCC 2022/147 / WALCOM 2025), all assuming **bimodal** fan-in-2 planar embeddings. No paper connects `RLFMIS` to `MPCVP` or resolves unrestricted non-bimodal planar bipartite `LFMIS`.
- **Uncovered scope:** Closed-access full texts of Miyano (1989), Yang (1991), Delcher–Kosaraju (1995), and Ramachandran–Yang (1996); non-indexed proceedings/theses.

## Resolution Summary

**`GHR95 B.1.7` (`RLFMIS`) is completely settled (see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py)):**

- **Theorem 1 (Full Unrestricted `RLFMIS`):** `RLFMIS` on arbitrary undirected planar bipartite graphs (any maximum degree $\Delta(G)$, without requiring an embedding or bipartition on input) lies in **deterministic $\mathsf{NC}^4 \subseteq \mathsf{NC}$**.
  - Exact $\mathsf{L}$ reduction to (possibly non-bimodal, unbounded-fan-in) monotone planar circuit evaluation (`min → max`, $A = \mathrm{AND}$ [src $1$], $B = \mathrm{OR}$ [src $0$]).
  - **Automatic Bimodality Lemma:** every single-sink, one-input-face planar DAG is *automatically strictly bimodal* (4-line Jordan-curve proof), so every subcircuit $C'_{f, v}(0), C'_{f, v}(1)$ evaluates in $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$ via Limaye–Mahajan–Sarma (2009, Lemmas 4.3 & 4.1, Proposition 5.4).
  - **Self-contained $O(\log n)$-round elimination:** deleting $K = \bigcup_f K_f$ leaves zero killing edges into $V \setminus K$, every $K_f$ is witness-connected to $S_f$, merging overlapping $K_f$'s yields pairwise-disjoint connected sets whose singleton adjacency graph $H$ is a **simple planar minor** of $C^*$, and deleting a deterministic $\mathsf{NC}^2$ MIS of $\{v \in S_1 : \deg_H(v) \le 6\}$ guarantees $k' \le \frac{48}{49} k$ input faces per round ($\le O(\log n)$ rounds total $\implies \mathsf{NC}^4 \subseteq \mathsf{NC}$).
- **Theorem 2 (Sharper Bound for $\Delta(G) \le 5$):** Any planar bipartite graph with $\le 2$ alternating in/out blocks per vertex (including all $\Delta(G) \le 5$ graphs) bimodalizes locally in $\mathsf{L}$ via the 4-cycle gadget into a bimodal fan-in-2 fan-out-2 monotone planar circuit, placing `RLFMIS` ($\Delta \le 5$) in **$\mathsf{SAC}^2 = \mathsf{AC}^1(\mathsf{LogCFL}) \subseteq \mathsf{NC}^3$** (Limaye–Mahajan–Sarma 2009, Theorem 5.8).
