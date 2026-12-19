---
id: cfvl-1109.4729-firefighter-planar
title: "Fixed-parameter tractability of Maximum k-Vertex Protection (MAXPROTECT) on planar graphs"
status: reported
priority: tier-s
category: parameterized-complexity-planar-graphs
source: "arXiv:1109.4729v1 (Cygan, Fomin & van Leeuwen, Sep 2011; IPEC 2011 LNCS 7112:13-26; merged journal version Bazgan, Chopin, Cygan, Fellows, Fomin & van Leeuwen, J. Comput. System Sci. 80(7):1285-1297, 2014 / hal-01505557), Section 4 Open Problem 1 (conclusion.tex L4-6)"
source_arxiv: "1109.4729"
source_version: "v1"
source_published: "2011-09-22"
source_journal: "J. Comput. System Sci. 80(7):1285-1297 (2014)"
authors: "Marek Cygan, Fedor V. Fomin, Erik Jan van Leeuwen"
age_years: 15.2
owner: attack-b-1
updated: "2026-12-13T11:59:00Z"
identifiers: 1109.4729, Cygan, Fomin, van Leeuwen, Bazgan, Chopin, Fellows, firefighter, MAXPROTECT, Maximum k-Vertex Protection, planar graphs, apex-minor-free, bounded local treewidth, FPT, unbreakable tree decomposition
---

# Target: `Maximum k-Vertex Protection` (`MAXPROTECT`) on Planar Graphs

## Verbatim Problem Statement

Marek Cygan, Fedor V. Fomin, and Erik Jan van Leeuwen (*Parameterized Complexity of Firefighting Revisited*, `arXiv:1109.4729v1`, Sep. 22, 2011 — **15.2 years open**; repeated verbatim in the merged journal version with C. Bazgan, M. Chopin, and M. R. Fellows, *J. Comput. System Sci.* **80**(7):1285–1297, 2014 / `hal-01505557`, §4 Open Problems; `conclusion.tex` L4–6):

> *"We have shown that `Saving k Vertices` is in FPT on graphs of bounded local treewidth, and thus on planar graphs, by showing that the problem is in FPT parameterized by $k$ and the treewidth of a graph. While `Maximum k-Vertex Protection` is also in FPT parameterized by $k$ and the treewidth, **we do not know if the problem is in FPT on planar graphs, and leave it as an open problem.**"*

*(Also posed in `conclusion.tex` L7–10, NOT claimed here: Open Problem 2 on whether `Firefighter` is solvable in $2^{o(n)}$ time on $n$-vertex planar or outerplanar graphs, and Open Problem 3 on $2^{o(k)} n^{O(1)}$ on trees.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (Unconditional Affirmative Resolution of Open Problem 1):** `Maximum k-Vertex Protection` (`MAXPROTECT`, both optimization and decision variants) is **deterministically fixed-parameter tractable on planar graphs**, solvable in time **$2^{O(k^3 \log k)} \cdot n^{O(1)}$** (and $2^{O(k^3 \log k)} \cdot n$ given a compact $(k, k)$-unbreakable tree decomposition of $G$ of adhesion $\le k$), with explicit optimal strategy reconstruction.
- **Theorem 2 (Generalization):** The identical framework shows `MAXPROTECT` is deterministically in $\mathsf{FPT}$ on **every minor-closed class of graphs of bounded local treewidth** (i.e., every **apex-minor-free** graph class, including graphs of bounded Euler genus).
- **Method:** Exact $(2k+2)$-state local characterization `(L1)–(L4)` + compact rooted $(k, k)$-unbreakable tree decomposition of adhesion $\le k$ (`Cygan et al., ACM TALG 2021`, `arXiv:1810.06864v3`, Theorem 1.1 & Lemma 2.3) + planarity of contracted child bag-minors $\widetilde{G}_t$ + double-layer Baker shifting ($D = 4k + 2$, $2k + 1$ residues, Case I forced `U` and Case II forced `B(>=k)` yielding slab treewidth $\le 15k^2 + 6k$ via a self-contained planar dual spanning-tree proof) + exact bottom-up adhesion DP via nice tree decomposition of width $\le 15k^2 + 7k$.
- **Verification:** `.venv/bin/python -B -W error -u targets/cfvl-1109.4729-firefighter-planar/verify.py` (`ALL CHECKS PASSED`, pure stdlib, AST zero floats & zero `ast.Div`).
- **Honest Scope Disclosures:** Does not settle Open Problems 2 or 3 of `1109.4729`, non-minor-closed bounded local treewidth classes (e.g., bounded degree), single-exponential $2^{O(k)}$ dependence, or kernelization (no poly kernel on trees of max degree 4 by `1109.4729` Theorem 3.10).

## Gate 1 Novelty Check (`2026-12-13T08:47Z` & `10:55Z`)

- `git show origin/main:RESULTS.md`: `0` hits.
- `origin/main` & local `targets/`: `0` hits.
- `tools/novelty_grep.py`: `0` hits across `298+` files.
- `watch/snapshots/hexagonmath/works.json` (`3,605` works): `0` hits.
- Web & journal check (`10:55Z`): Confirmed verbatim open in merged *JCSS* 2014 (`hal-01505557`), *TCS* 2016 (Fomin–Heggernes–van Leeuwen), 2023 survey, and *PLOS ONE* Feb 2026 (`PMC12880756`) — `0` prior resolutions found (`gh api search/code` hit HTTP 429 during start check; Gate 2 to run full `S2`/`CR`/`OC` + `gh api search/code` audit!).
