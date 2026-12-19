# Gate 3 Novelty Receipt — `targets/bousquet-2019-core-tu-packing-reconfig`

- **Checked UTC:** `2026-12-14T18:49:02Z` – `2026-12-14T18:49:17Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-3b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization answering Bousquet's `CoRe 2019` p. 6 question on `Packing Reconfiguration` for totally unimodular matrices (`TJ`/`TAR` reachability $\mathsf{NP}$-hardness via bipartite transpose of `Lokshtanov–Mouawad` *TALG* 2019) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "bousquet.*2019|tu-packing|packing reconfiguration|totally unimodular.*reconfig|3280825" RESULTS.md` → `0` hits.
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"packing reconfiguration" "totally unimodular" "bousquet-2019" "3280825" "1707.02638" "tu-packing"` → `8` lines across `7` files, all unrelated (TU flow rounding, totally equimodular matrices, bipartite vertex cover LP, integer/modular kernel circuit vectors in `hexagonmath`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"packing reconfiguration"`, `"totally unimodular reconfiguration"`, `"Bousquet 2019"`, `"unimodular hypergraph"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"packing reconfiguration" "totally unimodular"'`, `'"CoRe 2019" "packing reconfiguration"'`, `gh search issues '"packing reconfiguration" unimodular'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'all:"packing reconfiguration" OR (all:"totally unimodular" AND all:"reconfiguration")'` → `1` unrelated optics paper (`2010.10854v1`).
6. **Citation sweep (`10.1145/3280825`, Lokshtanov–Mouawad *TALG* 2019):**
   - OpenCitations count `51` unchanged from Gate 2 (`47/51` resolved in Gate 2; all 13 keyword hits are ISR/DSR/FVS/SAT).
7. **Live Web Search (`google_search`):**
   - `"packing reconfiguration" "totally unimodular" OR "unimodular" "NP-hard" OR "PSPACE" OR "Bousquet"` → `0` hits.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC); compensated by Gate 2 OC `47/51` + live arXiv/GH/isitsolved/web checks.
- The 4 unresolved OC citers of `10.1145/3280825` noted in Gate 2 and unindexed private preprints.
