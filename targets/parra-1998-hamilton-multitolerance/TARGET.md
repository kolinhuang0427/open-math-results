---
id: parra-1998-hamilton-multitolerance
title: "Computational complexity of Hamiltonian Cycle and Hamiltonian Path on multitolerance graphs"
status: reported
owner: attack-c-1
updated: "2026-12-14T09:32:00Z"
source_id: doi:10.1137/15M1039468
source_year: 1998
source_url: https://arxiv.org/abs/1412.1543
venue: "Parra (1998); Golumbic & Trenk (2004); Archontia C. Giannopoulou & George B. Mertzios, SIAM J. Discrete Math. 30(3):1685–1725 (2016), doi:10.1137/15M1039468 (arXiv:1412.1543v2; prelim. STACS 2015, LIPIcs.STACS.2015.354)"
age_years: 28.0
tags: [multitolerance-graphs, split-graphs, hamiltonian-cycle, hamiltonian-path, graph-algorithms, p-vs-np]
---

# `parra-1998-hamilton-multitolerance`

*(Clean split from [`targets/gomo-1982-hamilton-tolerance/`](../gomo-1982-hamilton-tolerance/): resolves **multitolerance graphs** completely while leaving **tolerance graphs** explicitly open/parked in `targets/gomo-1982-hamilton-tolerance/`.)*

## Problem Statement (Verbatim, `arXiv:1412.1543v2`, `Dominating-Multitolerance_Arxiv_140516.tex` L226–235 & L3713–3715)

> *"In spite of this, the complexity status of some algorithmic problems on tolerance and multitolerance graphs still remains open, three decades after the introduction of tolerance graphs in [GoMo82]. Arguably the two most famous and intriguing examples of such problems are the **minimum dominating set** problem and the **Hamilton cycle** problem (see e.g. [Spinrad03, page 314])."*
> *"A major open problem in tolerance and multitolerance graphs is to establish the computational complexity of the **Hamiltonicity problems**. We hope that the two new geometric representations can provide new insights also for these problems."*

- **Input:** A multitolerance graph $G = (V, E)$, **given together with a geometric representation** (interval-and-tolerant-points representation or 2D shadow representation).
- **Question:** Decide whether $G$ contains a Hamiltonian cycle or Hamiltonian path (`P` vs `NP`-complete)?
- **ISGCI status:** Explicitly listed as `Unknown to ISGCI` for both `Hamiltonian cycle` and `Hamiltonian path` on `multitolerance` graphs (verified `2026-12-14T08:38Z`).

## Resolution Summary (`PROOF.md` + `verify.py`)

- **Theorem 1 (Multitolerance Graphs — `NP`-complete):** Both **`Hamiltonian Cycle`** and **`Hamiltonian Path`** are **$\mathsf{NP}$-complete on split multitolerance graphs**, even when given with explicit $O(\log n)$-bit rational representations in **both** the Parra (1998) / Golumbic–Trenk (2004) / Giannopoulou–Mertzios (*SIAM J. Discrete Math.* **30**(3):1685–1725, 2016) interval-and-tolerant-points model and Mertzios's 2D shadow representation!
- **Proof outline:** 6-line Universal Two-Interval Split Multitolerance Lemma (Lemma 1) + 5-vertex degree-3 gadget reduction from `Cubic Bipartite Hamiltonian Cycle` (Akiyama–Nishizeki–Saito 1980) for `Hamiltonian Cycle` ($|I| = |K| = 3n$) and twin-split + degree-1 pendants for `Hamiltonian Path` ($|I'| = 3n + 3 = |K'| + 1$).
- **Verification:** Pure `int`/`Fraction` (`verify.py`, `-B -W error -u`, `0` floats/complex/`ast.Div`) across `16/16` FULL-graph SAT checks (up to `65` vertices with `32`-cliques, including 2-connected $H_{10}$ with Ham-Path YES / Ham-Cycle NO at both non-hub split $x_0 = 0$ and 2-separator hub split $x_0 = 9$), with `0` mismatches between both geometric definitions.
- **Explicit open scope boundary:** **Tolerance graphs remain open** and are tracked separately in `targets/gomo-1982-hamilton-tolerance/` (`status: parked`).

## Novelty Receipts (`2026-12-14T08:58Z–09:27Z`)

- Gate 2 PASS (`notes/novelty-gate2.md`, `2026-12-14T08:58Z`) & fresh Gate 3 PASS (`notes/novelty-gate3.md`, `2026-12-14T09:27Z`): `0` prior resolutions across untruncated `origin/main:RESULTS.md` & `targets/`, `450` snapshots, `hexagonmath` (`3,885`), live `isitsolved` (`0/0/0/0`), `Okidoki9903/unsolved-science`, `OC` (`15m1039468=4`, `1412.1543=0`, `STACS15.354=0`), `S2 15M1039468=4/4`, `ISGCI` `Unknown`, `gh api`, and web search.
