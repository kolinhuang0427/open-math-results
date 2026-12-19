# Gate 2 Novelty Receipt — `bach-1702.04067-nonunique-goal`

- **Checked UTC:** `2026-12-12T03:18:06Z–03:18:55Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found answering Bach–Dusart–Hellerstein–Kletenik's optimal-goal-function uniqueness question (`arXiv:1702.04067v3`, Sep 27, 2017 / *Discrete Applied Mathematics* 238, 1–13, 2018, `DOI:10.1016/j.dam.2017.10.022`, L204–205 & L1822–1824) or exhibiting the `n = 3` non-uniqueness counterexample `f(x_0, x_1, x_2) = x_0 ∧ (x_1 ⊕ x_2)`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1702.04067"`, `"goal value"`, `"goal function"`, `"Hellerstein"`, `"Kletenik"`, `"Dusart"`.
   - Result: **0 relevant hits** (only Pierre Dusart prime-counting bounds!).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1702.04067"`, `"goal function"`, `"Hellerstein"`, `"Kletenik"`.
   - Result: **0 relevant hits**.
3. **Published Author Copy (*DAM* 238, 2018) Verified:**
   - Indexed snippet of `http://www.sci.brooklyn.cuny.edu/~kletenik/publications/goalvalue.pdf` (Elsevier author preprint dated **June 25, 2018**, after `1702.04067v3`) retains verbatim: *"An interesting open question is whether each Boolean function has a unique optimal goal function."* (No counterexample was added after `v3`.)
4. **arXiv (`tools/arxiv_fetch.py`):**
   - Metadata fetched for `2610.40844`, `2609.36508`, `2601.06723`, `2111.08793`, `2010.11381`, `1806.10660`.
   - **`2111.08793` (*DAM* 309, 2022, Gkenosis–Grammel–Hellerstein–Kletenik) full eprint extracted & grepped** (`symmetricdam.tex`): 0 mentions of uniqueness; notes it is still open even to give a construction achieving minimum possible goal value for every symmetric function.
5. **Citation Tracking (`DOI:10.48550/arXiv.1702.04067` & `DOI:10.1016/j.dam.2017.10.022`):**
   - Crossref (`10.1016/j.dam.2017.10.022`): 2 cites.
   - S2 (`10.1016/j.dam.2017.10.022`): null.
   - **S2 (`10.48550/arXiv.1702.04067`): ALL 9/9 citing works fetched and screened (2018–2026):**
     1. `2026 | Stochastic Minimum Spanning Tree Identification with Binary Weights` (`2610.40844`) — MST-ID/WD.
     2. `2026 | On Extensions of the Unanimous Vote Problem` (`2609.36508`) — unanimous vote adaptivity gap.
     3. `2026 | Approximating Matroid Basis Testing for Partition Matroids using Budget-In-Expectation` (`2601.06723`, SODA 2026, Hellerstein–Plank–Schewior) — partition matroids.
     4. `2022 | Submodularity In Machine Learning and Artificial Intelligence` (`2202.00132`) — survey.
     5. `2021 | The Stochastic Boolean Function Evaluation Problem for Symmetric Boolean Functions` (`2111.08793`, *DAM* 309, 2022) — full eprint grepped above.
     6. `2021 | Critical Properties and Complexity Measures of Read-Once Boolean Functions` (`10.1007/s10472-021-09734-6`) — web check with `"unique"|"uniqueness"|"goal function"` returned 0 hits.
     7. `2020 | Query strategies for priced information, revisited` (`2010.11381`, Blanc–Lange–Tan) — influence-based query strategies.
     8. `2018 | Revisiting the Approximation Bound for Stochastic Submodular Cover` (`10.1613/JAIR.1.11242`) — Adaptive Greedy approximation bound.
     9. `2018 | The Stochastic Score Classification Problem` (`1806.10660`, ESA 2018) — score classification algorithms.
6. **Web Search (`google_search`, 7 queries across 2 batches):**
   - Covered `1702.04067`, `goalvalue.pdf`, `ISAIM 2016`, `ESA 2018`, `DAM 238`, `10.1007/s10472-021-09734-6`, `2010.11381`, and `2111.08793`.

## Near Misses Reviewed

- **Gkenosis, Grammel, Hellerstein & Kletenik (`arXiv:2111.08793v3`, *DAM* 309, 2022):** Gives a submodular goal function with value `< n(n+1)/2` for symmetric Boolean functions (full `.tex` checked: does NOT address uniqueness).
- **Bach, Dusart, Hellerstein & Kletenik (`goalvalue.pdf`, Elsevier author copy, Jun 25, 2018):** Still states optimal goal-function uniqueness as open.

## Uncovered Gaps

- `gh search code` was in shared HTTP 429 cooldown (`~1552s` reset reported at `03:04:13Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (9/9 citers).
- Full PDF of `10.1007/s10472-021-09734-6` (paywalled) and `2202.00132` survey not downloaded.
- X/Twitter not directly browsed.
