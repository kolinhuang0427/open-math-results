# Gate 3 Novelty Receipt — `targets/kullmann-1604.01288-basicn`

- **Checked UTC:** `2026-12-14T18:38:32Z` – `2026-12-14T18:39:15Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-3b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling Kullmann–Zhao's Finiteness Conjecture for unsatisfiable hitting clause-sets (`con:basicn` in `arXiv:1604.01288v1` / `con:finhit` in `arXiv:1408.0629v5`) for arbitrary deficiency $k$ found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1604\.01288|1408\.0629|basicn|finhit|2212\.14685" RESULTS.md` → `0` hits on `con:basicn`/`con:finhit` (all matches are distinct sibling targets: `uhit-sed-minvdeg`, `lean-full-clauses`, `vertdeghyp`, `elimlit`, `maxvdegns`, `extrSED`).
   - Sister target `kullmann-1604.01288-concfinhitstr` is a distinct conjecture ($4k-5$ bound).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"1604.01288" "basicn" "finhit" "2212.14685" "maxnhitdef"` → `1` false positive (`openai__math/tree.txt:12733: lean/OAI/AlgebraicGeometry/ComplexPoint/BasicNe.lean`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1604.01288"`, `"finhit"`, `"2212.14685"` → `counts={}`.
   - `"basicn"` → `counts={'report': 24}` (all unrelated `rh-lean-roadmap` book prose checks).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"1604.01288"'`, `'"basicn" OR "finhit" Kullmann'` → both `[]`.
   - `gh search issues '"1604.01288"'` → `1` hit: `ApacheWang/open-np-hard-research#9` (`2026-07-25`, *"Certify constant kernels for unsatisfiable hitting clause-sets of deficiency three"*), inspected directly — strictly certifies the known `delta=3` theorem (`NV(3)=7`) from `1604.01288`, does NOT address general deficiency $k$ or `con:basicn`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1604.01288,1408.0629,2212.14685` → unchanged (`1604.01288v1` `2016-04-05`, `1408.0629v5` `2017-01-20`, `2212.14685v4` `2026-09-08`, cleared in Gate 2).
6. **Live Web Search (`google_search`, 2 queries):**
   - `"1604.01288" OR "con:basicn" OR "con:finhit" "Kullmann"`, `"2212.14685" "minimal-subcubes" OR "basicn" OR "finhit" OR "UHIT"` → `0` competing proofs (`Peitl–Szeider 2023`, `Alon–Balogh IJM 2025`, `EJC 2023` all distinct).

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC); compensated by Gate 2 `EJC23` `6/6` + `2212.14685v4` eprint check + live arXiv/GH/web checks.
- Paywalled / unindexed full texts and private preprints.
