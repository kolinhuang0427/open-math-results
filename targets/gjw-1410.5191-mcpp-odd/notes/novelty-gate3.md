# Gate 3 Novelty Receipt — `gjw-1410.5191-mcpp-odd`

- **Timestamp (UTC):** `2026-12-13T09:15Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `para-NP`-completeness / `NP`-completeness / `XP` / `FPT` resolutions for `MCPP` parameterized by number `k` of non-even / odd total-degree vertices found across all refreshed local/live sources after blind Pro audit PASS `#696`)
- **Exact statement checked:** Gregory Gutin, Mark Jones, & Magnus Wahlström, *Structural Parameterizations of the Mixed Chinese Postman Problem*, `arXiv:1410.5191v3` / *ESA 2015* (`10.1007/978-3-662-48350-3_56`) / *SIAM J. Discrete Math.* **30**(4):2177–2205 (2016, `doi:10.1137/15M1034337`), §6 L1041–1043 (originally van Bevern–Niedermeier–Sorge–Weller 2015; reaffirmed explicitly open at *Rolf Fest* July 21, 2026, Open Question 6): **unweighted `MCPP` is `NP`-complete on simple, strongly connected mixed graphs of max total degree `8` with exactly `k` non-even vertices for EVERY fixed even `k >= 2`** (`para-NP`-complete; sharp dichotomy with Edmonds–Johnson 1973 `k = 0`). *(Planar / max-degree-3 `MCPP` at fixed `k = 2` excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T08:51Z–09:15Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:14Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1410.5191`, `mcpp`, `gjw-`, `chinese-postman`, or `van Bevern`.
2. **Fresh Watch Sweeps (`#673`, `#674`, `#675` — `08:56Z–08:59Z`):** `watch-c-1` Sweep 297 (`31/31` GitHub repos OK), `watch-c-2` (`3,593` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 12 (`2,035` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`09:14Z`):** `1410.5191v3` (`2015-01-25T10:35:57Z`) remains latest version.
4. **Citation graph refresh (`09:14Z`):** `CR SIDMA16` = **`16`**, `OC SIDMA16` = **`29`**, `S2 SIDMA16` = **`27`** (all unchanged; ALL `27` *SIDMA 2016* + ALL `19` *ESA 2015* titles + `4/4` HTML scans incl. `2606.31560` verified `0` hits in Gate 2, plus *Rolf Fest* July 21, 2026 OQ6 verbatim!).
5. **GitHub Code Search (`gh api search/code`, `08:51Z–09:14Z`):** `"10.1137/15M1034337"` (`3`, bibs/WoS only), `"Rolf Fest" "Chinese Postman"` (`0`), `"Mixed Chinese Postman" "non-even"` (`0`), `"para-NP"/"odd-degree"` (`0`), `repo:open-goat/pequalnp-proofs "1410.5191"` (`0`).
6. **Fresh Web Search (`google_search`, `09:14Z`):** `"10.1137/15M1034337" OR "15M1034337" "odd" OR "non-even" OR "para-NP"` (only unrelated SSP/DWRP/Grundy papers).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1410.5191/citations` returned HTTP `429` at Gate 2 (covered via `S2 DOI:10.1007/978-3-662-48350-3_56` = `19` and `S2 DOI:10.1137/15M1034337` = `27` + `OC` `29`).
- `2201.12790` PDF (no HTML, predates *Rolf Fest* 2026 OQ6) and non-arXiv 2017 thesis *Polynomial and FPT algorithms for Chinese Postman, packing and acyclicity* were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
