# Gate 3 Novelty Receipt — `targets/gwynne-1406.7398-whdtwx1`

- **Checked UTC:** `2026-12-14T18:42:51Z` – `2026-12-14T18:43:05Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-2b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization refuting Gwynne–Kullmann Conjecture `conj:whdtwX1` (`arXiv:1406.7398v2` §11 L3305–3308: $\whardness(X_1(F)) \le \twidthin(F) + 1$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1406\.7398|whdtwx1|1309\.3060|gwynne" RESULTS.md` → `0` hits on `conj:whdtwX1` (all matches are distinct sibling targets: `gwynne-1310.5746-*`, `beyersdorff-1310.7627-semspace-whardness`, `gwynne-1309.3060-xor-pc-tw`).
   - Sister targets `gwynne-1309.3060-whardc` (under audit/check) and `gwynne-1406.7398-whdtw` (screened) are distinct conjectures.
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"1406.7398" "whdtwX1" "whdtwx1" "Gwynne" "1309.3060"` → `11` lines across `7` files (only unrelated Ewain Gwynne planar-map papers, `openai__math` Gwynne–Miller FK maps, and our own `open-math-results` claims on `1310.5746`/`whardc`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1406.7398"`, `"whdtwX1"`, `"treewidth hardness"` → `counts={}`.
   - `"Gwynne Kullmann"` → only our own `IIS-C-2998` (`1310.5746` `con:diffw2u2`) and `IIS-C-3492` (`1310.5746` `con:UCWCnoaux*`).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"1406.7398"'` → only our own `kolinhuang0427/open-math-results` (`1309.3060-xor-pc-tw`, `1310.7627`).
   - `gh search code '"whdtwX1"'`, `gh search issues '"1406.7398"'` → both `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1406.7398,1309.3060` → unchanged (`1406.7398v2` `2014-08-05`, `1309.3060v4` `2013-12-19`).
   - `'all:"Gwynne" AND all:"Kullmann" AND (all:"hardness" OR all:"treewidth" OR all:"X_1")'` → only `1406.7398v2` and `1204.6529v5`.
6. **Live Web Search (`google_search`, 2 queries):**
   - `"1406.7398" "whdtwX1" OR "conj:whdtwX1" OR "refute" OR "counterexample"`, `"Gwynne" "Kullmann" "width-hardness" OR "w-hardness" "treewidth" "XOR"` → `0` competing refutations.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC); compensated by Gate 2 OC `LATA 2014` `9/9` + live arXiv/GH/isitsolved/web checks.
- Paywalled / unindexed theses (e.g. Swansea theses noted in sibling `RESULTS.md` entries) and private preprints.
