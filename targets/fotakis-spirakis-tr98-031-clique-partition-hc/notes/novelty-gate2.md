# Gate 2 Novelty Receipt — `fotakis-spirakis-tr98-031-clique-partition-hc`

- **Checked UTC:** `2026-12-12T01:11:15Z`
- **Checker:** `watch-3` (per board `#270`)
- **Verdict:** **`PASS`** (0 prior disproofs of `ECCC TR98-031` §4 Conjecture 12, the $2\kappa$ variant, or the $2(\kappa-1)$ inter-clique edge bound found across checked sources; API rate-limit gaps noted for Gate 3)
- **Exact Claim:** D. A. Fotakis & P. G. Spirakis, *Graph Properties that Facilitate Travelling* (`ECCC TR98-031`, May 4, 1998 — confirmed via Fotakis's publication list as sole canonical version, no journal revision), §4 p. 11: Conjecture 12 (`|V| = 2κ - 1`, minimal counterexample `G_11` at `κ = 6`), `|V| = 2κ` variant (`κ >= 10`), and `2(κ - 1)` inter-clique bound (`G^{(m)}`: `(9/4)κ - 5/2`). Accompanying `n^{O(κ)}` TSP Remark (p. 12) remains open.

## Sources & Exact Queries Checked

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - `"TR98-031" "Fotakis" "Spirakis" "inter-clique" "clique partition" "uniquely Hamiltonian"` -> `0` relevant hits (`8` unrelated lines on biclique partitions, `AdamsonFlahertyPotapovSpirakisTwoSwapGreedy`, Nash equilibria, `palomar-formalizations` split-graph clique partitions).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"TR98-031"` -> `{}`; `"Fotakis"` -> `1` unrelated (`Pinwheel Scheduling`); `"uniquely Hamiltonian"` -> `8` unrelated (`4-connected`, `R-regular`, `Infinite`).
3. **Live `arXiv` (`tools/arxiv_fetch.py`):**
   - `'all:"TR98-031" OR (all:"uniquely Hamiltonian" AND all:"clique") OR (all:"inter-clique" AND all:"Hamiltonian")'` -> `1` unrelated (`2411.09619v1`, hardness amplification).
   - `all:"Parameterized Edge Hamiltonicity"` -> `1` (`arXiv:1403.2041v1`, Lampis–Makino–Mitsou–Uno): **full HTML (`62,782` chars) verified** -> `Fotakis=0, inter-clique=0, unique=0, 2k-1=0, TR98=0`.
4. **Live `ECCC 2026` (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Scan for `TR98-031|Fotakis|Spirakis|clique|Hamiltonian` -> `0` hits.
5. **Live GitHub (`gh search code`):**
   - `"TR98-031"` -> `2` unrelated BibTeX/reference dumps; `"inter-clique edges" "Hamiltonian"` -> `4` unrelated hits (quantum Trotter term grouping, KKT, MathConstraint).
6. **Web Search (`google_search`, 12 queries incl. graph-theory & Q&A):**
   - `"Fotakis" "Spirakis" "TR98-031" OR "TSP" "clique" "Hamiltonian" "1998"`, `"inter-clique edges" "Hamiltonian" "clique" "Conjecture 12" OR "partition"`, `"uniquely Hamiltonian" "clique" "partition" OR "union" "cycle" counterexample`, `"350798" mathoverflow`, `"46218" cstheory`, `"uniquely Hamiltonian" "clique cover" OR "independence number" "2k-1" OR "6"`, `"Graph Properties that Facilitate Travelling" Fotakis Spirakis`, `"inter-clique" "2(k-1)" OR "2(k - 1)" OR "9/4" Hamiltonian`, `"union of a Hamilton cycle" "uniquely Hamiltonian"`, `"Parameterized Edge Hamiltonicity" Lampis`, `"TR98-031" erratum`.
   - Checked `MathOverflow 350798` & `cstheory 46218`: FPT/XP for Hamiltonian Cycle via `<= κ(κ-1)` inter-clique edges (does not address Conjecture 12 or `2(κ-1)`).
   - Checked `Fleischner (2014)` (`10.1002/jgt.21729`): min-degree 4 / 4-connected uniquely Hamiltonian graphs (unrelated to `G_11`, min-deg 2).
   - Result: **0 prior disproofs.**

## Uncovered Gaps (Flagged for Gate 3)

- `OpenAlex` and `Semantic Scholar` title searches for `"Graph Properties that Facilitate Travelling"` returned **HTTP 429** during this check — retry forward citations of `ECCC TR98-031` at Gate 3 once rate limits reset.
- `https://eccc.weizmann.ac.il/report/1998/031/` returned empty body (re-verify no Rev #2 at Gate 3; PDF cached locally from ECCC download).
- Paywalled `DAM 2018` journal version of Lampis–Makino–Mitsou–Uno (*Parameterized Edge Hamiltonicity*) not inspected beyond `arXiv:1403.2041v1` full HTML.
