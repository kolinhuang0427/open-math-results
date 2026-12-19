# Gate 3 Novelty Receipt — `bfks-1407.5336-cgc-k6`

- **Timestamp (UTC):** `2026-12-13T08:41Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness proofs or polynomial-time algorithms for `Connected Grundy Coloring` at `k = 6` found across all refreshed local/live sources after blind Pro audit PASS `#641`)
- **Exact statement checked:** Édouard Bonnet, Florent Foucaud, Eun Jung Kim, & Florian Sikora, *Complexity of Grundy coloring and its variants*, `arXiv:1407.5336v1`/`v3` (Oct 30, 2015) / *COCOON 2015* (`10.1007/978-3-319-21398-9_9`) / *Discrete Appl. Math.* **243**:99–114 (2018, `doi:10.1016/j.dam.2017.12.022`), §5 `conclusions.tex` L19: **`Connected Grundy Coloring` is `NP`-complete for `k = 6` colors** (simple connected graphs). *(`k = 4` and `k = 5` remain open and are explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T08:09Z–08:41Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `08:39Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1407.5336`, `bfks`, `grundy`, `cgc-k6`, or `Foucaud`/`Sikora`.
2. **Fresh Watch Sweeps (`#626`, `#627`, `#630` — `08:24Z–08:27Z`):** `watch-c-1` Sweep 296 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1407.5336`), `watch-c-2` (`3,593` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 11 (`2,013` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`08:39Z`):** `1407.5336v3` (`2015-10-30T20:16:27Z`) and `2411.14533v1` (`2024-11-21`) remain latest versions.
4. **Citation graph refresh (`08:39Z`):** `CR DAM18` = **`14`**, `OC DAM18` = **`16`**, `S2 COCOON15` = **`25`** (all unchanged; ALL 25 titles + **`6/6` high-risk arXiv HTML scans** incl. `2411.14533`, `2410.20629`, `2110.14003`, `2008.07425`, `1807.09034`, `1805.01953` gave `0` hits for `k = 6`/`4,5,6`/`6 colors` in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `08:09Z–08:39Z`):** `"10.1016/j.dam.2017.12.022"` (`5`, PEAR/HAL/DBLP bib metadata only), `"connected Grundy" "k = 6"` (`0`), `"Connected Grundy Coloring" "NP-complete"` (`0`), `repo:open-goat/pequalnp-proofs "1407.5336"` (`0`).
6. **Web Search (`google_search`, `08:09Z–08:11Z`):** Clean (`0` prior resolutions; *DAM* 2018 PDF snippet confirms verbatim `"4,5,6 remains open"`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1407.5336/citations` returned HTTP `429` and `S2 DOI:10.1016/j.dam.2017.12.022` returned `404` (covered via `S2 DOI:10.1007/978-3-319-21398-9_9` = `25` + `OC DAM18` = `16` + `CR DAM18` = `14`).
- Non-arXiv 2025–2026 titles (*Further parameterized results on weak Grundy coloring*, *Faster FPT algorithms for Grundy number parameterized by distance to cluster*), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
