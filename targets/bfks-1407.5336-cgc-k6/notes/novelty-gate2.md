# Gate 2 Novelty Receipt — `bfks-1407.5336-cgc-k6`

- **Timestamp (UTC):** `2026-12-13T08:12Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `NP`-completeness proof or polynomial-time algorithm for `Connected Grundy Coloring` at `k = 6` found in any searched source; live arXiv API confirms `1407.5336v3` & `2411.14533v1`, *DAM* 2018 `10.1016/j.dam.2017.12.022` [`CR` `14`, `OC` `16`] + *COCOON 2015* `10.1007/978-3-319-21398-9_9` [`CR` `3`, `OC` `5`, `S2` **`25`**] checked, ALL `25` S2 titles inspected + `6` high-risk arXiv HTML scans ALL `0` hits for `k = 6`, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all clean)
- **Exact statement checked:** Édouard Bonnet, Florent Foucaud, Eun Jung Kim, & Florian Sikora, *Complexity of Grundy coloring and its variants*, `arXiv:1407.5336v1`/`v3` (Oct 30, 2015) / *COCOON 2015* (`10.1007/978-3-319-21398-9_9`) / *Discrete Appl. Math.* **243**:99–114 (2018, `doi:10.1016/j.dam.2017.12.022`), §5 `conclusions.tex` L19: **`Connected Grundy Coloring` is `NP`-complete for `k = 6` colors** (even on connected graphs). *(`k = 4` and `k = 5` remain open and are explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`08:09Z`), `novelty_grep.py` (`293` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,592` works):** `0` hits across all four.
2. **Live arXiv API (`08:09Z`):** `1407.5336v3` (`2015-10-30T20:16:27Z`) and `2411.14533v1` (`2024-11-21`) remain latest versions. *DAM* 2018 PDF snippet (`J27_Grundy_coloring_DAM_2018.pdf`) confirms verbatim `"... 4,5,6 remains open."`
3. **Exhaustive Citation Tracking (`10.1016/j.dam.2017.12.022` & `10.1007/978-3-319-21398-9_9`):**
   - `CR DAM18`: **`14`**, `OC DAM18`: **`16`** (`S2 DOI` `404`); `CR COCOON15`: `3`, `OC COCOON15`: `5`, `S2 DOI:10.1007/978-3-319-21398-9_9/citations`: **`25`** (ALL 25 titles inspected!).
   - **HTML scanned (`6` highest-risk arXiv citers):** `2411.14533` (*Connected Grundy coloring IP/BRKGA*), `2410.20629` (*Parameterized Saga of First-Fit and Last-Fit*), `2110.14003` (*Connected greedy colourings of perfect graphs*), `2008.07425` (*Grundy Distinguishes Treewidth from Pathwidth*), `1807.09034` (*Connected greedy coloring H-free graphs*), `1805.01953` (*Connected greedy colouring in claw-free graphs*) — **ALL `6/6` gave `0` hits** for `k = 6`, `4, 5, 6`, and `6 colors/colours`!
   - Remaining 19 titles (Digrundy, b-/fall-colorings, block graphs, weak Grundy, Grundy packing, tournament transitivity, half-graphs/bicliques, connected greedy edge colouring, Cameron graphs, weighted coloring on forests): distinct problems/variants.
4. **GitHub Code Search (`gh api search/code`, `08:09Z`):** `"1407.5336"` (`126`, MuJoCo/wikipedia-math/weekly arXiv noise), `"Connected Grundy Coloring" "6"` (`15`, Rafael-Melo / CSIndex CSVs), `"Connected Grundy Coloring" "NP-complete"` (`0`), `repo:open-goat/pequalnp-proofs "1407.5336"` (`0`).
5. **Web Search (`google_search`, `08:09Z–08:11Z`):** `"Connected Grundy Coloring" "6" OR "k = 6" OR "NP-complete" 2015..2026` (`0`), `"1407.5336" ... "4" "5" "6"` (only original talks/COCOON15/DAM18/2411.14533), `"connected greedy" "6" OR "k = 6" "NP-complete"`.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1407.5336/citations` returned HTTP `429` and `S2 DOI:10.1016/j.dam.2017.12.022` returned `404` (covered via `S2 DOI:10.1007/978-3-319-21398-9_9` = `25` + `OC DAM18` = `16` + `CR DAM18` = `14`).
- Non-arXiv 2025–2026 titles (*Further parameterized results on weak Grundy coloring*, *Faster FPT algorithms for Grundy number parameterized by distance to cluster*), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
