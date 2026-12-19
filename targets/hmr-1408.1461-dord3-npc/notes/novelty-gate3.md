# Gate 3 Novelty Receipt — `hmr-1408.1461-dord3-npc`

- **Timestamp (UTC):** `2026-12-13T08:06Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness proofs for `DORD(F)` with fixed `F subseteq D_3` found across all refreshed local/live sources after blind Pro audit PASS `#584`)
- **Exact statement checked:** Pavol Hell, Bojan Mohar, & Arash Rafiey, *Ordering without forbidden patterns*, `arXiv:1408.1461v1` / *ESA 2014* (LNCS 8737:554–565, `doi:10.1007/978-3-662-44777-2_46`), §Conclusion `main.tex` L1473–1490 (note TeX macro `\DORD` renders as `DiOrd` in PDF): **negative resolution** (`DORD(F)` and uniform `DORD_3` are `NP`-complete for explicit fixed 13-pattern `F = F_1 union F_2 subseteq D_3` permitting digons, via `Betweenness`). *(Oriented digon-free variant and L1492 undirected dichotomy conjecture excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T07:46Z–08:06Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `08:05Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1408.1461`, `hmr-`, or `dord`.
2. **Fresh Watch Sweeps (`#578`, `#580`, `#582` — `07:56Z–07:59Z`):** `watch-c-1` Sweep 295 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1408.1461`), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 10 (`1,993` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`08:05Z`):** `1408.1461v1` (`2014-08-07T01:57:54Z`) remains latest version.
4. **Citation graph refresh (`08:05Z`):** `CR ESA14` = **`8`**, `OC ESA14` = **`10`** (succeeded at Gate 3!), `S2 1408.1461` = **`27`** (unchanged; ALL 27 titles + `6/6` arXiv HTML scans `2504.13268`, `2003.05606`, `1812.05913`, `2503.07409`, `1804.05258`, `2112.00154` gave `0` hits in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:47Z–08:05Z`):** `"1408.1461" "NP-complete"` (`2`, metadata), `repo:open-goat/pequalnp-proofs "1408.1461"` (`0`), `"DORD" "Betweenness"` (`4,216`, unrelated code/logs — top 5 checked).
6. **Fresh Web Search (`google_search`, `08:05Z`):** `"Ordering without forbidden patterns" "DiOrd" OR "DORD" "NP-complete" 2015..2026` (`0`), `"Min-Orderable Digraphs" "DORD" OR "forbidden" "three vertices"` (only unrelated comparability/co-TT/12-representable papers).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Non-arXiv 2020 paper *Min-Orderable Digraphs*, 2026 paper *On Graphs Which Have Locally Complete 2-Edge-colourings*, and paywalled *ESA 2014* final PDF (vs. verbatim `1408.1461v1`) were not read cover-to-cover.
- `"DORD" "Betweenness"` GH code search has heavy substring noise (`4,216`, top 5 checked).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
