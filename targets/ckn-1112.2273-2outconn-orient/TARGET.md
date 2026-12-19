---
id: ckn-1112.2273-2outconn-orient
title: "NP-completeness of 2-Vertex-Outconnected Orientation on simple undirected graphs"
status: reported
priority: tier-s
category: graph-orientations-p-vs-np
source: "Marek Cygan, Guy Kortsarz, and Zeev Nutov, 'Steiner Forest Orientation Problems', arXiv:1112.2273v2 (10 Dec 2011 / rev. 18 Jul 2012) / ESA 2012 LNCS 7501:347-358 / SIAM J. Discrete Math. 27(3):1503-1513 (2013), Section 4 Conclusions and open problems (orientation.tex L758-759)"
source_arxiv: "1112.2273"
source_version: "v2"
source_published: "2011-12-10"
source_journal: "SIAM J. Discrete Math. 27(3):1503-1513 (2013)"
authors: "Marek Cygan, Guy Kortsarz, Zeev Nutov"
age_years: 15.0
owner: attack-b-1
updated: "2026-12-13T13:10:00Z"
identifiers: ["arXiv:1112.2273", "2-outconnected orientation", "2-vertex-outconnected", "orientation", "node-connectivity", "NP-complete", "Cygan", "Kortsarz", "Nutov"]
---

# `ckn-1112.2273-2outconn-orient`

## Verbatim Problem Statement

Marek Cygan, Guy Kortsarz, and Zeev Nutov (*Steiner Forest Orientation Problems*, `arXiv:1112.2273v2`, Dec. 10, 2011 / *ESA 2012* / *SIAM J. Discrete Math.* **27**(3):1503–1513, 2013, §4 *Conclusions and open problems*, `orientation.tex` L758–759 — **15.0 years open**):

> *"Moreover, even the decision version of determining whether an undirected graph admits a $2$-outconnected orientation is not known to be in P nor NP-complete."*

*(Other open questions in the same section, NOT claimed here: `P-Orientation` on mixed graphs by $|P|$ [`L748–750`], approximation of min-cost node/element-connected orientation [`L755–757`], and true approximation of $k$-edge-connected orientation [`L761–766`].)*

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (Unconditional $\mathsf{NP}$-Completeness):** Deciding whether an undirected graph $G$ with root $s$ admits a $2$-vertex-outconnected orientation from $s$ is **$\mathsf{NP}$-complete**, even on **simple** undirected graphs that are $2$-vertex-connected, have minimum degree $\delta(G) \ge 3$, and admit both a $2$-edge-outconnected orientation and a half-integral fractional $2$-vertex-outconnected orientation. (Hence also $\mathsf{NP}$-complete on undirected multigraphs as in `orientation.tex` L79 and on mixed graphs.)
- **Corollary 1 (Integrality Gap for Fractional / Biset Orientation Relaxation):** Exhibits an explicit $84$-vertex, $170$-edge simple $2$-vertex-connected graph with $\delta \ge 3$ admitting a half-integral fractional $2$-vertex-outconnected orientation $x \in \{0, \frac{1}{2}, 1\}^E$ yet no integral $2$-vertex-outconnected orientation from $s$.
- **Method:** Linear-time reduction from `3-SAT` via a $3$-vertex simple directed-arc diode $\mathrm{Diode}(a \to u)$ (`Lemma 1`, forcing $(a, d)$ in $D - u$), a $4\mu(x)$ in-degree wheel lock on variable cycle $B^x$ (`Lemma 2`), literal coupling in $D - t_{x,j}$, clause enforcement in $D - x_C$, and explicit completeness orientation + explicit arc-disjoint spanning arborescences $(T_1, T_2)$ (`Lemma 3`).
- **Verification:** `.venv/bin/python -B -W error -u targets/ckn-1112.2273-2outconn-orient/verify.py` (AST zero-float & zero-`ast.Div`; exhaustive $128$-orientation diode check, $25$ SAT completeness + explicit $(T_1, T_2)$ arborescence checks up to $n > 200$, exact CP-SAT `UNSAT1`/`SAT0`/`UNSAT2` checks, and exact pure-integer $2x$ half-integral max-flow gap check on $n = 84$).
- **Scope Disclosures:** Excludes `L748–750`, `L755–757`, `L761–766`, restricted classes (planar, Eulerian, $3$-vertex-connected), and $k \ge 3$. Gate 1 clean (`11:35Z` & `11:41Z`, `0` hits across `RESULTS.md`, `hexagonmath`, `isitsolved`, Google; `gh api search/code` returned secondary `429` at `11:41Z` — Gate 2 please run full `S2`/`CR`/`OC` on `1112.2273` + *SIDMA* 2013 + `gh api search/code`!).
