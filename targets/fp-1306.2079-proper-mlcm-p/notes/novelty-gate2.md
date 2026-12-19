# Gate 2 Novelty Receipt — `fp-1306.2079-proper-mlcm-p`

- **Timestamp (UTC):** `2026-12-13T08:32Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior polynomial-time exact algorithm for general `Proper-MLCM-P` on orientably embedded graphs found in any searched source; `origin/main` + `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, live arXiv `1306.2079v3`, `CR` `9`/`OC` `8`/ALL **`22` S2 citers**, `5/5` arXiv HTML scans, David Eppstein's Sept 2025 blog, `gh api search/code`, and web search all clean)
- **Exact statement checked:** Martin Fink & Sergey Pupyrev, *Metro-Line Crossing Minimization: Hardness, Approximations, and Tractable Cases*, `arXiv:1306.2079v3` / *GD 2013* (LNCS 8242:328–339, `doi:10.1007/978-3-319-03841-4_29`), §Conclusion Open Problem 3 (`L1349`): **`Proper-MLCM-P` is solvable exactly in strongly polynomial time `O((|V|+|E|)^2 |L|^4)` on every graph with a fixed orientable embedding** (via canonical CCW/CW terminal encoding turning Cases `(f2)`/`(f3)` submodular -> `s-t` min-cut + discrete braid/port realization). *(`Proper-MLCM` without periphery condition, Open Problems 1–2, non-orientable embeddings, and non-simple lines explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`08:30Z`):** Only unrelated `finkel-0809.1812-regular-omega-power-sigma2`; **`0` hits** in `origin/main:targets/` or `origin/main:RESULTS.md` for `1306.2079`, `MLCM`, `metro-line`, `Pupyrev`, or `Martin Fink`.
2. **`novelty_grep.py` (`298` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `08:30Z`):** `0` hits across all three.
3. **Live arXiv API (`08:30Z`):** `1306.2079v3` (`2013-06-18T17:17:50Z`) remains latest version.
4. **Exhaustive Citation Tracking (`10.1007/978-3-319-03841-4_29` & `ARXIV:1306.2079`):**
   - `CR GD13`: **`9`**, `OC GD13`: **`8`**, `S2 ARXIV:1306.2079/citations`: **`22`** (ALL 22 titles inspected!).
   - **HTML scanned (`5` arXiv citers):** `2612.06797`, `2302.14213`, `1909.10173`, `1710.02226`, `1608.08027` — **ALL `5/5` gave `0/0/0/0`** for `Proper-MLCM`, `MLCM-P`, `min-cut|submodular`, and `1306.2079`!
   - **GitHub blog check (`08:31Z`):** `11011110/blog` (David Eppstein, `2025-09-04-metro-map-metaphor.md`) cites `1306.2079` purely as background for *Visualizing Treewidth* (`2508.19935`).
   - Remaining titles (transit map layout surveys, flexible base grids, OpenStreetMap, route packing, concentric circles, block crossings `jgaa.00351`, storylines, ordered bundles): none solve general `Proper-MLCM-P`.
5. **GitHub Code Search (`gh api search/code`, `08:30Z`):** `"1306.2079"` (`225`, weekly arXiv/Eppstein blog/3D data), `"Proper-MLCM-P"` (`0`), `"MLCM-P" "polynomial"` (`2`, unrelated `metrograph-labs`/`deepayan`), `repo:open-goat/pequalnp-proofs "1306.2079"` (`0`).
6. **Web Search (`google_search`, `08:30Z`):** `"1306.2079" OR "Proper-MLCM-P" OR "MLCM-P" "polynomial" OR "NP-hard" OR "min-cut"`, `"metro-line crossing minimization" "periphery" "consistent" OR "orientable" OR "submodular" 2014..2026`, `"Fink" "Pupyrev" "metro-line crossing minimization" "JGAA" OR "GD 2013" OR "open problem"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Paywalled *GD 2013* LNCS 8242:328–339 final PDF (vs. verbatim `1306.2079v3`), `2508.19935` (*Visualizing Treewidth* — check HTML at Gate 3 if available), and non-arXiv transit-map theses/surveys were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
