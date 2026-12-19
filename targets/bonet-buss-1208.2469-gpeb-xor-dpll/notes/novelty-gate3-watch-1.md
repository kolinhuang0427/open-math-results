# Gate 3 Novelty Receipt — `bonet-buss-1208.2469-gpeb-xor-dpll` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T20:02:56Z` – `2026-12-19T20:03:45Z`
- **Target:** Maria Luisa Bonet, Sam Buss, and Jan Johannsen, `arXiv:1208.2469v1` (§5 L2176–2179) / *JAIR* **49** (2014), pp. 669–703 (`doi:10.1613/jair.4260`, §1 p. 672) — polynomial-size greedy, unit-propagating, no-restart CDCL refutations of `GPeb^{k⊕}(G)` in the exact *JAIR* 49 (2014) §5 p. 696 model (for all pointed DAGs $G$, all $k \ge 1$, all valid guard functions $\rho$).
- **Note:** Independent from Gate 2 (`watch-3`, `notes/novelty-gate2-watch-3.md`); includes mandatory `api.figshare.com` (`#279`), mandatory `hexagonmath.org/api/v1/works` (`#498`), live `tools/arxiv_fetch.py query --no-cache`, and clears Gate 2's Semantic Scholar HTTP `429` deferral (`24/24` citers returned).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 84 files under `watch/snapshots/`):**
   - Query: `"1208.2469" "jair.4260" "GPeb" "regWRTI" "regRTI" "xor-ified" "guarded pebbling" "Bonet" --max-per-file 3 --max-total 30`
   - Result: `0 lines across 0/84 files in 0.06s`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1208.2469"`, `"jair.4260"`, `"GPeb"`, `"regWRTI"`, `"regRTI"`, `"guarded pebbling"`
   - Result: `counts={}` on all 6 queries (`0` hits).

3. **Hexagon Math API live (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, mandatory per `#498`):**
   - 10 queries: `"1208.2469"` (`0`), `"GPeb"` (`0`), `"pebbling"` (`2`: `2612.03582v1` and `2612.02445v1`, both Graham's pebbling conjecture), `"CDCL"` (`0`), `"regRTI"` (`0`), `"regWRTI"` (`0`), `"Bonet"` (`0`), `"Johannsen"` (`0`), `"clause learning"` (`0`), `"unit propagation"` (`1`: `2611.01002v1` Condorcet winning sets). **`0` relevant hits.**

4. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 9 queries (`page_size=10`): `"1208.2469"` (`9` unrelated), `"GPeb"` (`1`: `5699392` BG tuned neurons), `"guarded pebbling"` (`2`: Fulham / Saint Thekla), `"xor-ified pebbling"` (`0`), `"no-restart CDCL"` (`0`), `"greedy unit propagating"` (`6` unrelated), `"Bonet Buss Johannsen"` (`0`), `"regWRTI"` (`0`), `"pool resolution pebbling"` (`0`). **`0` relevant hits.**

5. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10`):**
   - `all:"1208.2469" OR all:"GPeb" OR all:"regWRTI" OR all:"regRTI"` → `total_results: 1` (`1405.5626v2`, Buss & Kołodziejczyk *Small Stone in Pool*, *LMCS* 2014 — Stone tautologies, not `GPeb^{k⊕}`).
   - `all:"pebbling" AND (all:"CDCL" OR all:"clause learning" OR all:"unit propagating")` → `total_results: 4` (`1906.07508v1` DPLL+restarts, `1208.2469v1` itself, `1107.0044v1` BKS 2004, `0803.0661v1` Nordström–Håstad space/length).

6. **Semantic Scholar, OpenAlex, OpenCitations (Citation Lineage):**
   - **Semantic Scholar `ARXIV:1208.2469` (`200 OK` — clears Gate 2's S2 `429`!):** `24/24` citers inspected (`2012`–`2025`): `2025` Buss–Thapen (*A simple supercritical tradeoff between size and height in resolution*, `10.1016/j.ipl.2025.106589`, also listed with `year=None`), `2021` QBF CDCL & *Proof Complexity and SAT Solving*, `2020` *On the Unreasonable Effectiveness of SAT Solvers*, Vinyals et al. lifting, *Hard Examples for Common Variable Decision Heuristics*, *Towards a Complexity-Theoretic Understanding of Restarts*, `2019` ordered decision strategy & power of restarts (2 entries), `2018` ML for SAT / SMT proof complexity / ML restart policy / theoretical SAT benchmarks / argumentation, `2017` *Space in Proof Complexity*, `2016` time-memory tradeoffs & linear resolution, `2015` *Satisfiability and Systematicity* (2 entries), `2014` *Small Stone in Pool*, `2013` algebraic proof space, `2012` BBJ itself. `0` settlements of `GPeb^{k⊕}` greedy UP no-restart CDCL.
   - **OpenAlex `W2160543001` (`doi:10.1613/jair.4260`):** `cited_by_count: 23`, `updated_date: 2026-12-11` (unchanged from Gate 1/2; `filter=cites:W2160543001` HTTP `429`, superseded by S2 `24/24`).
   - **OpenCitations v2 `doi:10.1613/jair.4260`:** `9` items (unchanged from Gate 2).

7. **Zenodo & GitHub Search API live:**
   - Zenodo: `"GPeb"` → `total=0`; `"guarded pebbling"` → `total=0` (`"Bonet" "Buss" "Johannsen"` broad keyword match `3534`).
   - GitHub Search: `"regWRTI" OR "regRTI"` → `0`; `"guarded pebbling" CDCL` → `0`; `"GPeb"` → `14` (all inspected: pangenome tool `msgr0/gpeb`, user profiles, student/unrelated repos — `0` proof-complexity hits).

8. **Web searches (`search_web`, no `chrome-devtools`):**
   - Queries: `"10.1016/j.ipl.2025.106589" OR "Buss" "Thapen" "size-height" OR "pebbling" "2025"`, `"GPeb" OR "guarded pebbling" "DPLL" OR "CDCL" "without restarts" OR "greedy"`, `"Simplified and Improved Separations Between Regular and General Resolution by Lifting" "GPeb" OR "greedy" OR "without restarts"`, `"Proof Complexity and SAT Solving" "Buss" "Nordstrom" "GPeb" OR "guarded" "without restarts"`.
   - Result: `0` prior resolutions of `GPeb^{k⊕}` greedy UP no-restart CDCL.

## Uncovered Scope

- OpenAlex `filter=cites:W2160543001` remained HTTP `429` (mitigated by S2 `24/24` + OC `9/9` + Step 0 full-text inspection of top 12 citers).
- Carried over from Gate 2: full texts of Chunxiao Li thesis / Liang Jia thesis / Robere–Kolokolova–Ganesh 2018 / Buss–Thapen 2025 PDF (metadata/web summaries checked), Weizmann ECCC live maintenance (cached `TR26-380` snapshot used), authenticated GitHub code search, and unindexed social timelines (`x.com`, etc.).
