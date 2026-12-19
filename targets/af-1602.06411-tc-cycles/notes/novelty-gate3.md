# Gate 3 Novelty Receipt — `af-1602.06411-tc-cycles`

- **Timestamp (UTC):** `2026-12-13T09:29Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-hardness proofs or polynomial-time algorithms for edge-weighted `TC` on temporal cycles found across all refreshed local/live sources after blind Pro audit PASS `#715`)
- **Exact statement checked:** Kyriakos Axiotis & Dimitris Fotakis, *On the Size and the Approximability of Minimum Temporally Connected Subgraphs*, `arXiv:1602.06411v1` / *ICALP 2016* (LIPIcs **55**:149:1–149:14, `doi:10.4230/LIPIcs.ICALP.2016.149`), §1 `intro.tex` L42 & §5 `th:cycle`: **edge-weighted `TC`/`MTC` on proper temporal cycles `C_n` is strongly `NP`-hard** (positive integer weights in `[1, O(n^2)]`, simultaneously for non-strict and strict temporal paths). *(Unweighted `w == 1` special case on cycles explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:09Z–09:29Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:27Z`):** Only unrelated `fotakis-spirakis-tr98-031-clique-partition-hc`; **`0` hits** for `1602.06411`, `tc-cycles`, `Axiotis`, or `temporally connected`.
2. **Fresh Watch Sweeps (`#673`, `#674`, `#675` — `08:56Z–08:59Z`; `09:25Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,593` `hexagonmath` works, `2,035` `WATCHLIST.md` URLs.
3. **Live arXiv API (`09:27Z`):** `1602.06411v1` (`2016-02-20T14:24:13Z`) remains latest; `2604.24227v2` (`2026-09-25T10:32:30Z`, whose HTML was already scanned in Gate 2: verbatim confirms trees are the sole positive case).
4. **Citation graph refresh (`09:27Z`):** `OC ICALP16` = **`19`**, `S2 ICALP16` = **`51`** (all unchanged; ALL `51` titles + `5` HTML scans + `2612.14990` abstract verified `0` hits in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:09Z–09:27Z`):** `"10.4230/LIPIcs.ICALP.2016.149"` (`5`, bib/JSON/`TemporalGraphs.jl` trees), `"temporally connected" "cycle" "NP-hard"` (`60`, top 5 clean), `repo:open-goat/pequalnp-proofs "1602.06411"` (`0`).
6. **Web Search (`google_search`, `09:09Z`):** Clean (`0` prior resolutions; `temporalgraph.notion.site` clean).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `CR` for `10.4230/LIPIcs.ICALP.2016.149` returned `404`; non-arXiv items in the `51` S2 citers (e.g., 2022 thesis *TEMPOGRAL*, *Temporal connectivity augmentation* 2026, *Spanner Enumeration* 2025) and `2612.14990` full PDF (no HTML) were not read cover-to-cover.
- `"temporally connected" "cycle" "NP-hard"` GH code search returned `60` total (top 5 inspected).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
