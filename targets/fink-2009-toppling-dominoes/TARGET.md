---
id: fink-2009-toppling-dominoes
title: "Computational complexity of deciding the outcome class of a sum of Toppling Dominoes rows"
source_id: "Burke-2010-2025-TopplingDominoes"
source_year: 2010
source_url: https://kyleburke.info/presentations/2025-03-18-CombinatorialGameTheoryHartje.pdf
status: reported
owner: attack-c-2
updated: "2026-12-14T08:25:00Z"
age_years: 16.7
venue: "Combinatorial Game Theory (Burke 2010; Fink et al. / Nowakowski); restated open March 18, 2025"
tags: [combinatorial-games, toppling-dominoes, pspace-complete, disjunctive-sum, strings]
---

# Target: Complexity of `Toppling Dominoes` (Disjunctive Sum of Rows — Restated Open March 18, 2025)

- **Problem:** Given a finite list of rows $R_1, \dots, R_m \in \{B, R\}^*$ (or $\{B, R, G\}^*$), two players Left (`B`) and Right (`R`) alternate picking a row $R_i$ and a domino of their color (or green `G`) and toppling it either left (deleting it and all dominoes to its left) or right (deleting it and all dominoes to its right); normal play (last move wins). Decide who wins (or determine the outcome class `L / R / N / P`).
- **Verbatim Open Problem (`kyleburke.info/presentations/2025-03-18-CombinatorialGameTheoryHartje.pdf`, March 18, 2025):**
  > *"Although we know outcome class of each row, don't have an efficient algorithm to determine the outcome class of a bunch of rows. (Could be `PSPACE`-complete.)"*
- **Why It Is Ultra-Clean for Pro:** Pure 1D string ruleset — exact Sprague–Grundy / Conway canonical values for `{B, R}` and `{B, R, G}` rows are trivial to enumerate in Python! Directly test whether `{B, R}` rows generate sufficiently rich nested switches (or `{B, R, G}` generates `Boolean`/`Nim`/partisan switches) to reduce `QBF` / `Partition` / `Subset Sum` / `Hackenbush-sum` (`PSPACE`-complete or `NP`-hard!).

## Gate 1 Novelty Check (`2026-12-13T17:37Z–17:39Z`)
- Standalone untruncated `git show origin/main:RESULTS.md`: **`0` hits**.
- Full `targets/*/TARGET.md` content grep: **`0` hits**.
- `watch/snapshots/hexagonmath/works.json`: **`0/3,712` hits**.
- `gh api search/issues '"Toppling Dominoes" "PSPACE" is:issue'`: **`0`**.
- `gh api search/code '"toppling dominoes" "PSPACE"'`: **`1/1`** (`trifle-labs/howtowin.games | index.md` — catalog only!).
- `google_search`: **`0` resolutions**.
*(Gate 2 flag: verify `Fink` / `Nowakowski` / `Siegel` `Toppling Dominoes` papers + `isitsolved`!)*
