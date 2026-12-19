# Gate 3 Novelty Receipt — `targets/fmss-2104.14395-clipar-line`

- **Checked UTC:** `2026-12-14T18:51:16Z` – `2026-12-14T18:51:30Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-2b`, assigned per `#724`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization giving an FPT algorithm / $2k^2$ kernel for `Clique Partition` (`ST-partition`) on line graphs (`Figueiredo–Machado–Sá–Silva`, `arXiv:2104.14395v1` / *DAM* 2021) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "2104\.14395|clipar|clique partition.*line graph|st-partition|dam\.2021\.05\.021" RESULTS.md` → `0` hits on `CliPar` / `ST-partition` (only unrelated split-graph edge coloring citing `2104.14395v1` `table.tex` L58).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"2104.14395" "clipar" "ST-partition" "dam.2021.05.021" "TriPart"` → `11` truncated substring false positives (`ConvexClipArea`, `Tripartite`, etc.); `0` relevant hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"2104.14395"`, `"CliPar"` → `counts={}`.
   - `"clique partition line graph"` → `4` unrelated reports (Gyárfás path partition, sandpile toppling, Erdős #1034, claw-free cycles).
   - `"ST-partition"` → top 20 all unrelated (Kelvin, friendly/unfriendly partitions, Saxl, Beneš, etc.).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"2104.14395"'` → only `tamnd/arxiv` metadata index (`analysis/witness/theoremsearch/2104.md`).
   - `gh search code '"clique partition" "line graph" FPT'`, `gh search issues '"2104.14395"'` → both `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 2104.14395` → still `2104.14395v1` (`2021-04-29T15:10:48Z`, unchanged).
   - `'(all:"clique partition" OR all:"edge clique partition") AND all:"line graph" AND (all:"FPT" OR all:"kernel" OR all:"parameterized")'` → `0` results.
6. **Citation sweep (`10.1016/j.dam.2021.05.021`):**
   - OpenCitations count `10` unchanged from Gate 2 (`10/10` cleared in Gate 2).
7. **Live Web Search (`google_search`, 2 queries):**
   - `"2104.14395" OR "CliPar" "line graph" FPT OR kernel OR parameterized`, `"star-triangle" OR "ST-partition" "clique partition" "line graph" FPT` → `0` competing resolutions.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC); compensated by Gate 2 OC `10/10` + S2 `jgt.22689` `11/11` + live arXiv/GH/isitsolved/web checks.
- Paywalled / unindexed full texts and private preprints.
