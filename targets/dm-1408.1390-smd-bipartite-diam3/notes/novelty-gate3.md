# Gate 3 Novelty Receipt — `dm-1408.1390-smd-bipartite-diam3`

- **Timestamp (UTC):** `2026-12-13T09:45Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior polynomial-time exact algorithms or hardness results for `Strong Metric Dimension` on bipartite graphs of `diam(G) <= 3` found across all refreshed local/live sources after blind Pro audit PASS `#745`)
- **Exact statement checked:** Bhaskar DasGupta & Nasim Mobasheri, *On optimal approximability results for computing the strong metric dimension*, `arXiv:1408.1390v2` / *Discrete Appl. Math.* **221**:18–24 (2017, `doi:10.1016/j.dam.2016.12.021`), §Conclusion Open Questions 1–2 (`L1012` & `L1015`): **`sdim(G)` is solvable exactly in `O(n^{2.5})` time on every connected bipartite graph with `diam(G) <= 3`** (sharp dichotomy vs. `diam >= 4` `NP`-complete & UGC `(2-eps)`-inapproximable). *(Linear kernel `L1018` & non-bipartite `diam <= 3` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:24Z–09:45Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:44Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1408.1390`, `smd-`, `strong-metric`, `DasGupta`, or `Mobasheri`.
2. **Fresh Watch Sweeps (`#724`, `#726`, `#727` — `09:27Z–09:32Z`):** `watch-c-1` Sweep 298 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1408.1390`), `watch-c-2` (`3,605` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 13 (`2,056` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`09:44Z`):** `1408.1390v2` (`2016-10-20T08:16:44Z`, `10.1016/j.dam.2016.12.021`) and `2608.06747v1` (`2026-08-07`) remain latest versions.
4. **Citation graph refresh (`09:44Z`):** `CR DAM17` = **`10`**, `OC DAM17` = **`11`**, `S2 DAM17` = **`13`** (all unchanged; ALL `13` titles + **`5/5` HTML scans incl. `2608.06747` Aug 2026** [`bipartite: 0, diam 3: 0`] verified `0` hits in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:24Z–09:44Z`):** `"10.1016/j.dam.2016.12.021"` (`4`, pubs page/CSV/GDMC2024 only), `"strong metric dimension" "bipartite" "diameter"` (`25`, top 5 clean), `repo:open-goat/pequalnp-proofs "1408.1390"` (`0`).
6. **Web Search (`google_search`, `09:24Z`):** Clean (`0` prior resolutions).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Elsevier-paywalled *DAM* **221**:18–24 final PDF (vs. verbatim `arXiv:1408.1390v2`) and non-arXiv items in the `13` S2 citers (e.g., *On the Geodesic Identification of Vertices in Convex Plane Graphs* 2020) were not read cover-to-cover.
- `"strong metric dimension" "bipartite" "diameter"` GH code search (`25` total, top 5 inspected).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
