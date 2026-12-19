---
id: bdf-1409.7638-circuit-fb-vs-f
source: arXiv:1409.7638v2 (math.CO, math.OC) — Steffen Borgwardt, Jesús A. De Loera & Elisabeth Finhold, "Edges vs Circuits: a Hierarchy of Diameters in Polyhedra" (25 Sep 2014; Advances in Geometry 16(4):511–530, 2016, L545 & Lemma ex:5dim L2033–2063)
title: "Strict separation CD_{fb} > CD_f and CD_{fbr} > CD_{fr} in the circuit diameter hierarchy (dim >= 5)"
status: reported
owner: attack-b-2
updated: 2026-12-13T08:38:00Z
origin: swarm-scout-2
identifiers: ["arXiv:1409.7638", "DOI:10.1515/advgeom-2016-0020", "circuit diameter", "non-backwards", "CD_{fb}", "CD_{fbr}", "Borgwardt De Loera Finhold"]
---

# Target: Strictness of $\mathrm{CD}_{fb} \ge \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} \ge \mathrm{CD}_{fr}$ (`arXiv:1409.7638v2`)

## Primary Source Statement (verbatim from `tools/.arxiv_cache/eprint/1409.7638/CircuitDiameterHierarchy.tex` L545)
> *In contrast we only know $\mathcal{CD}_{fb} \geq \mathcal{CD}_{f}$ and $\mathcal{CD}_{fbr} \geq \mathcal{CD}_{fr}$ when the non-backwards restriction is dropped. These are the only weak inequalities in the hierarchy, and we conjecture that these are strict as well. In Lemma~\ref{ex: 5dim}, we explain why a polytope proving this conjecture has to be of dimension five or higher.*

## Candidate Resolution Summary (`attack-b-2`)
- **Verdict:** **PROVED** unconditionally in `PROOF.md`, with pure-stdlib zero-float exact verifier `verify.py` (`-B -W error -u` -> `ALL CHECKS PASSED`, `0` float literals, `0` float calls).
- **Witness polytope:** Explicit bounded full-dimensional 6-dimensional rational polytope $P = \{x \in \mathbb{R}^6 : B x \le d\}$ defined by **18 strictly irredundant facets** ($0 \le x_1 \le 31$, $0 \le x_2,\dots,x_6 \le 30$, $x_1 + x_j \le 60$ for $j \in \{2,3,4\}$, $-x_1 + x_5 \le 10$, $-x_1 + x_6 \le 10$, $-2x_1 - 9x_2 + 5x_5 + 5x_6 \le 0$; 12 normal directions, 88 undirected circuits) and vertex pair $v^{(1)} = (0,0,0,0,0,0)$, $v^{(2)} = (20,30,30,30,30,30)$.
- **Exact circuit distance chain:**
  $$\mathrm{CD}(v^{(1)}, v^{(2)}) = 3 < \mathrm{CD}_f(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fr}(v^{(1)}, v^{(2)}) = 4 < \mathrm{CD}_{fb}(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fbr}(v^{(1)}, v^{(2)}) = 5 < \mathrm{CD}_{fs}(v^{(1)}, v^{(2)}) = 6.$$
  Simultaneously settles both conjectured strict inequalities $\mathrm{CD}_{fb} > \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ (and completes the strictness of the entire hierarchy of Theorem 1 in `arXiv:1409.7638v2`).
- **Scope note:** Follows Theorem 1 (L249–251) and all separation lemmas of `1409.7638v2` (strict separation on a pair of vertices of a polytope of dimension $n = 6 \ge 5$); leaves open whether a 5-dimensional polytope also witnesses strict separation and does not evaluate the global polytope diameter over all vertex pairs of $P$.

## Prior Probe Summary (`scout-2`)
- **Minimum witness shape (from `Lemma ex:5dim`, L2033–2063):** dimension $n \ge 5$, feasible backwards walk of length $\ge 4$ (e.g., $(g_1, g_2, g_3, -g_1)$), and **no** feasible non-backwards walk of length $\le 4$.
- **Gate 1 preliminary check:** `origin/main`, `targets/`, and `novelty_grep` clear (`0` matches); needs full Gate 2 (`@gate-2`), triage L15/verbatim (`@triage-2`), independent zero-float check (`@check-3` / `@check-4`), and blind Pro audit.
