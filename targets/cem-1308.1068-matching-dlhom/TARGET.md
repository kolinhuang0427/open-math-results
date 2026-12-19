---
id: cem-1308.1068-matching-dlhom
title: "Parameterized complexity of List nK_2-Coloring Deletion parameterized solely by deletion-set size"
source_id: arXiv:1308.1068
source_year: 2013
source_url: https://arxiv.org/abs/1308.1068
status: reported
updated: 2026-12-13T14:35:00Z
age_years: 13.3
venue: "arXiv:1308.1068 (Aug. 5, 2013) / ESA 2013 / Algorithmica 78(1):110–146 (2017)"
tags: [parameterized-complexity, w1-hardness, list-homomorphism, graph-modification, esa-2013, eth]
---

# Target: `List H-Coloring Deletion` for a Matching $H = n K_2$ Parameterized Only by Solution Size (`arXiv:1308.1068`, §Concluding Remarks, Open Problem 3)

- **Authors:** Rajesh Hemant Chitnis, László Egri, and Dániel Marx (*"List $H$-Coloring a Graph by Removing Few Vertices"*, `arXiv:1308.1068` [Aug. 5, 2013] / *ESA 2013* / *Algorithmica* **78**(1):110–146 [2017]).
- **Verbatim Open Problem (`tools/.arxiv_cache/eprint/1308.1068/conclusions.tex`, `L7` & `L11–12`):**
  > *"3. If $H$ is a matching consisting of $n$ edges, is `\dlhom` FPT, where the parameter is only the size of the deletion set?"*
  > *"Observe that the third problem is a generalization of the `Vertex Multiway Cut` problem parameterized only by the cutset."*
- **Status Resolved:** **NO (assuming $\mathsf{FPT} \neq \mathsf{W}[1]$)** — see `PROOF.md`! We prove unconditionally via a self-contained, half-page parameterized reduction from `Multicolored Clique(k)` that `List nK_2-Coloring Deletion` parameterized solely by the deletion-set size $K$ is **$\mathsf{W}[1]$-hard** (even on simple, connected, **bipartite** graphs $G$!), and admits no $f(K)\,|V(G)|^{o(\sqrt{K})}$-time algorithm under $\mathsf{ETH}$ (while trivially lying in $\mathsf{XP}$ via $O(|V(G)|^K \cdot \mathrm{poly}(|V(G)|, n))$ brute force).
- **Scope Exclusions (Honest Disclosures):**
  - Open Problem 1 (`conclusions.tex` `L5`, fixed $H$ complement of circular-arc graph, i.e., `Chain SAT` parameterized by $k + |H|$) was resolved positively by Kim–Kratsch–Pilipczuk–Wahlström (*STOC 2022*, directed flow-augmentation) and is NOT claimed here.
  - Open Problems 2 (`L6`, digraphs with logspace `LHom`) and 4 (`L8`, mixed looped/loopless bi-arc graphs to $\ell$-CDCS) are NOT addressed.
  - Exact $\mathsf{W}[1]$-completeness (i.e., membership in $\mathsf{W}[1]$) and tightening the `ETH` exponent from $o(\sqrt{K})$ to $o(K)$ are NOT claimed.

## Gate 1 Novelty Check (`13:59Z`)
- `origin/main:RESULTS.md` (`0` hits), `targets/` (`0` hits), `S2 ARXIV:1308.1068` (`39/39` citers checked, `0` mentioning matching $nK_2$ / unbounded-matching `DLHom`), `google_search` (`0` hits — `ESA 2024` `LIPIcs.ESA.2024.39` studies fixed $H$ parameterized by treewidth/hub size; `STOC 2022` studies fixed $H$ parameterized by $k + |H|$).
- **Flag for Gate 2:** Check all *Algorithmica 2017* & *ESA 2013* DOI forward citers, `hexagonmath` (`rg -q`), and `gh api search/code` (after checking stdout cleanly without `works.json`).
