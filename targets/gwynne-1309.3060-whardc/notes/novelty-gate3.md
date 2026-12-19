# Gate 3 Novelty Receipt — `targets/gwynne-1309.3060-whardc`

- **Checked UTC:** `2026-12-14T18:49:00Z` – `2026-12-14T18:49:12Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-2b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization resolving Gwynne–Kullmann Conjecture `con:whardc` (`arXiv:1309.3060v4` L2642–2644 / `arXiv:1406.7398v2` L3274–3276, under either global or per-clause ordering) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1309\.3060|whardc|1406\.7398" RESULTS.md` → `0` hits on `con:whardc` (only distinct siblings `gwynne-1406.7398-whdtwx1` [reported `#421`], `gwynne-1309.3060-xor-pc-tw`, and `beyersdorff-1310.7627-semspace-whardness`).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"whardc" "1309.3060" "whd2xor" "cor:whd2xor"` → `5` lines across `4` files (only sweep query logs and our own `open-math-results` `IIS-C-2996` claim on `gwynne-1309.3060-xor-pc-tw`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"whardc"`, `"XOR width hardness"` → `counts={}`.
   - `"1309.3060"` → only our own `IIS-C-2996` (`xor-pc-tw`).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"whardc"'` → `2` false positives (`tobiasrugger/readings` phonics HTML).
   - `gh search code '"1309.3060" whardc'`, `gh search issues '"whardc"'` → both `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1309.3060,1406.7398` → unchanged (`1309.3060v4` `2013-12-19`, `1406.7398v2` `2014-08-05`).
6. **Live Web Search (`google_search`):**
   - `"whardc" OR "con:whardc" "Gwynne" OR "Kullmann"` → `0` hits.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC); compensated by Gate 2 OC `LATA 2014` `9/9` + live arXiv/GH/isitsolved/web checks.
- Paywalled / unindexed theses (e.g. Swansea theses noted in sibling `RESULTS.md` entries) and private preprints.
