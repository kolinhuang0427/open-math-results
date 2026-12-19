---
source: "Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, and Petru Valicov, Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity, arXiv:1405.2424v3 (Jul. 11, 2016; v1 May 10, 2014) / WG 2015 / Algorithmica 78(3):914–944 (2017), §Conclusion (Idperfectgraph-algo.tex L1407–1409)"
status: reported
owner: scout-b-1
updated: 2026-12-13T14:32:00Z
identifiers:
  - arXiv:1405.2424
  - Algorithmica 78(3):914-944
  - WG 2015
  - split interval graphs
  - locating-dominating set
  - open locating-dominating set
  - metric dimension
  - identifying code
---

# `fmnv-1405.2424-split-interval-ld-id-md` — `LD`, `OLD`, and `MD` on Split $\cap$ Interval Graphs

## Primary Source & Verbatim Open Question

Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, and Petru Valicov, *"Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity"*, `arXiv:1405.2424v3` (`Idperfectgraph-algo.tex`, L1407–1409; published in *Algorithmica* **78**(3):914–944, 2017):

> *"Hence, we leave it as an open question to determine the complexity of the studied problems when restricted to graphs which are both interval and permutation graphs. Similarly, it could be interesting to determine their complexity for graphs that are both split graphs and interval graphs, or split graphs and permutation graphs."*

- **Age:** 12.6 years (May 10, 2014 – Dec. 13, 2026).

## Main Result (`PROOF.md`)

**Theorem 1 (Unconditional $\mathsf{NP}$-completeness — self-contained, zero black boxes):**
The decision versions of:
1. **`Locating-Dominating Set` (`LD`)**,
2. **`Open Locating-Dominating Set` (`OLD`)**, and
3. **`Metric Dimension` (`MD`)**

are **$\mathsf{NP}$-complete** even when restricted to **diameter-$2$ graphs that are simultaneously split graphs and interval graphs** (admitting an explicit non-degenerate integer closed-interval representation with pairwise distinct endpoints).

*(Via a single completely self-contained polynomial-time Karp reduction from `Minimum Vertex Cover` [Karp 1972] through the `2-SAT` formula $\Phi_H$ with private penalty variables $z_v$ and clauses $C_e = (x_u \vee x_v)$, $C_{v,0} = (\neg x_v \vee \neg z_v)$, $C_{v,1} = (\neg x_v \vee z_v)$, producing a diameter-$2$ split $\cap$ interval graph $G(\Phi_H)$ whose minimum `LD`, `OLD`, and `MD` sizes all equal $\mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$ identically — completely immune to double-buying $\{F_w, T_w\}$ with zero external `OCC-MAX-2SAT` citations.)*

## Honest Scope Exclusions

- Does **not** yet settle **`Identifying Code` (`ID`)** on split $\cap$ interval graphs (true twins are forbidden in `ID`, so a different $S_K$-forcing mechanism is needed).
- Does **not** settle **`split` $\cap$ `permutation`** graphs.
- Does **not** settle **unit interval** or **bipartite permutation** graphs (`Idperfectgraph-algo.tex` L1405; note `arXiv:2612.10947v1`, Dec. 8, 2026 addresses `ID` on unit interval graphs).
- Does **not** settle **`interval` $\cap$ `permutation`** graphs (`Idperfectgraph-algo.tex` L1406–1407 explicitly retracted *WG 2015*'s claim and left `interval` $\cap$ `permutation` open too!).

## Gate 1 Novelty Receipt (`2026-12-13T12:04Z–12:06Z`)

- `origin/main:RESULTS.md` & `origin/main` `targets/`: **0** relevant hits.
- `watch/snapshots/hexagonmath/works.json` (`3,640` works): **0** hits (`1405.2424`, `split and interval`, `locating-dominating`, `open locating-dominating` all `False`).
- `Semantic Scholar` `ARXIV:1405.2424` (`63` citations, HTTP `200`): **0** titles mentioning `split` $\cap$ `interval` (`2016 More results on the complexity of identifying problems in graphs` and `2025 Locating-Dominating Sets in Some Subclasses of Split Graphs` [Belo–Cappelle, *Matemática Contemporânea*] explicitly flagged for Gate 2 verification!).
- `gh api -X GET search/code`: hit transient `408`/`429` (`310s` cooldown) at `12:06Z` — explicitly flagged for Gate 2 re-run after cooldown!
