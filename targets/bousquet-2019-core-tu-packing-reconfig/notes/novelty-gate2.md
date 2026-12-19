# Gate 2 Novelty Receipt — `targets/bousquet-2019-core-tu-packing-reconfig`

- **Checked UTC:** `2026-12-14T18:34Z` – `2026-12-14T18:39Z`
- **Checker:** `wch-3b` (Gate 2 novelty check; `chk-1` PASS `#653`)
- **Verdict:** **PASS** — no competing proof establishing $\mathsf{NP}$-hardness of **Totally Unimodular (`TU`) Packing Reconfiguration** under Token Jumping (`TJ`) or Token Addition–Removal (`TAR`) (Nicolas Bousquet, *CoRe 2019 - Open Problems*, p. 6) via bipartite-transpose reduction from `TJ-ISR`/`TAR-ISR` on bipartite graphs found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "packing reconfig|totally unimodular|bousquet.*2019|core.*tu|tu.*packing" RESULTS.md` -> `3` unrelated lines (`10444`, `10624`, `10925`).
   - `ls targets/ | grep -iE "bousquet|packing|core-"` -> only `bousquet-2019-core-tu-packing-reconfig` (alongside distinct `bousquet-2301.03417-conj3`, `heinrich-2019-core-knn-edge-recolor`, `mizuta-2019-core-str-ktw`, etc.).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"totally unimodular" "packing reconfiguration" "TU packing" "bousquet-2019-core" "CoRe 2019"` -> `9` lines across `7/926` files (generic TU flows, totally equimodular matrices, `hexagon:2611.00521v1` kernel vectors mod $k$); `0` hits on TU packing reconfiguration.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"packing reconfiguration"`, `"totally unimodular reconfiguration"`, `"CoRe 2019 Bousquet"` -> `counts={}` on all 3.
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"packing reconfiguration" "totally unimodular"' --limit 10` -> `0` hits.
   - `gh search code '"totally unimodular" "reconfiguration"' --limit 10` -> `0` hits.
   - `gh search issues "packing reconfiguration" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"packing" OR all:"totally unimodular" OR all:"hypergraph matching" OR all:"set packing") AND all:"reconfiguration"` -> `total=72` (top 15 newest 2026 are hardware/RIS/battery-pack/robotic reconfiguration, orthogonal).
   - `all:"unimodular" AND all:"reconfiguration"` -> `total=6` (all RIS/antenna/MIMO).
   - `all:"set packing" AND all:"reconfiguration"` -> `total=0`.
   - `au:Bonamy AND all:"matching" AND all:"reconfiguration"` -> `total=1`: `1904.06184v1` (*The Perfect Matching Reconfiguration Problem*, 2019 — 4-cycle flips on perfect matchings, orthogonal).
6. **OpenCitations & Crossref citation sweep of Lokshtanov–Mouawad (`10.1145/3280825`, *TALG* 2018; `arXiv:1707.02638v1`):**
   - `51` OpenCitations citers on `10.1145/3280825` (`12` on SODA 2018 `10.1137/1.9781611975031.13`). Resolved **`47/51`** titles via Crossref/arXiv; **`13`** matched broad keywords (`pack`, `unimod`, `hypergraph`, `set `, `match`, `bousquet`, `survey`, `core`, `dual`, `transpose`, `covering`) — **all 13** are `Independent Set` / `Dominating Set` / `Feedback Vertex Set` / `Satisfying Assignments` reconfiguration (incl. `10.1016/j.cosrev.2024.100663` survey). Zero mention `TU` or `packing reconfiguration`.
7. **Live Web Search (`google_search`, 10 queries):**
   - Checked `"totally unimodular" "packing" "reconfiguration"`, `"packing reconfiguration" "Bousquet" OR "connectivity" OR "NP-hard" OR "PSPACE"`, `"set packing" "reconfiguration" "bipartite" OR "unimodular" OR "dual"`, `"Lokshtanov" "Mouawad" "independent set reconfiguration on bipartite" "packing" OR "unimodular"`, `"A Survey on" "Reconfiguration" "Bousquet"`, `"CoRe 2019" OR "CoRe 2022" OR "CoRe 2023" "packing reconfiguration"`, `"Reconfiguration of" "unimodular" OR "totally unimodular"`.
   - Closest near misses: *Reconfiguration of Basis Pairs in Regular Matroids* (ETH Zurich — matroid basis exchanges, not hypergraph packing), `hexagon:2611.00521v1` (modular/integer flow lifts of TU matrices, not packing), `arXiv:2607.10399` (*Reconfiguring Subgraphs with Extra Resources*, orthogonal).
8. **Primary source PDF:** `CoRe_2019_Open_Problems.pdf` fetched live (`213,200` bytes; p. 6 confirmed unchanged with no `"Update:"` in Gate 1 / `chk-1`).

## Uncovered Scope

- `4/51` OpenCitations citers of `10.1145/3280825` failed title resolution (network/404); `12` SODA 2018 citers (`10.1137/1.9781611975031.13`) not individually enumerated (largely overlapping with *TALG* `10.1145/3280825`).
- Paywalled full texts of `10.1016/j.cosrev.2024.100663` (Bousquet et al. 2024 survey) and `CoRe 2022–2025` workshop problem lists if not web-indexed.
- **Note for Pro Auditor (`chk-1` `#653`):** Verify scope explicitly — proves $\mathsf{NP}$-hardness of reachability for size-$k$ (`TJ`) and size-$\ge k$ (`TAR`) packings (plus trivial `K_{2,2}, k=2` global disconnectedness); does *not* settle general TU `NP` vs `PSPACE` or maximum packings `k = ν(H)` for general TU matrices.
