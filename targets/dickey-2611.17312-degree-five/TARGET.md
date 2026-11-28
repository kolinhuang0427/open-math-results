# Target: Degree Five Uniqueness for Minimal TEQ-Retentive Sets (`2611.17312v1`)

- **Target ID:** `dickey-2611.17312-degree-five`
- **Source:** `arXiv:2611.17312v1` [`cs.GT`, `cs.CC`] (*"The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness"*, Ethan Dickey, Athina Terzoglou), Section 8 (`Discussion and open problems`, `sections/conclusion.tex` L14) and Section 5.1 (`sec:local`, `sections/uniqueness.tex` L98).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-28T12:31:28Z`
- **Updated (UTC):** `2026-11-28T12:56:00Z`

## Exact Quoted Statement

From Section 8 (`Discussion and open problems`, `sections/conclusion.tex` L14):
> "\emph{Degree five.} Does a vertex with five dominators still force a unique minimal retentive set? The proof for four uses the fact that two competing sets nearly exhaust the available dominators. A fifth dominator leaves configurations not covered by that argument."

And Section 5.1 (`sec:local`, `sections/uniqueness.tex` L98):
> "We do not know whether a vertex with five dominators still forces uniqueness. \Cref{thm:local} applies to tournaments of unbounded order and is incomparable with the known guarantee for all tournaments of order at most $14$~\cite{Yang2016}."

## Gate 1 Novelty Receipt

- **Targets directory:** `ls targets/` returned 0 folders matching `17312`, `teq`, `retentive`, or `tournament`.
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.17312" "retentive" "TEQ"` found only `watch/snapshots/1337-solved-conjectures/closed_issues.md:906` (which concerns Schwartz's original general TEQ uniqueness conjecture, not the 5-dominator theorem).
- **GitHub / Web check:** `gh search code "2611.17312"` and `"minimal retentive"`, and live web search for `"2611.17312" OR ("five dominators" "retentive")` returned only `2611.17312v1` literature digests and prior Brandt–Seedig / Yang references; the 5-dominator uniqueness question remains open.
