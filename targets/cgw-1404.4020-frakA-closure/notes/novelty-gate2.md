# Gate 2 Novelty Receipt — `cgw-1404.4020-frakA-closure`

- **Timestamp (UTC):** `2026-12-13T06:41Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof of the closure of `F_A = {<a,b,c> : a - 3b + 2c = 0}` under symmetric ternary constructions found in any searched source; note journal publication is ***Research in the Mathematical Sciences* 2016**, `doi:10.1186/s40687-016-0067-8` — NOT *SICOMP* 2016! — and *FOCS 2014*, `doi:10.1109/focs.2014.70`; ALL `29` S2 citers of *FOCS 2014* + `5`/`7` OpenCitations + HTML scans of `7` high-risk Holant citers + `origin/main` + `hexagonmath` [`3,574`] + `gh api search/code` + web search checked)
- **Exact statement checked:** Jin-Yi Cai, Heng Guo, & Tyson Williams, *The Complexity of Counting Edge Colorings and a Dichotomy for Some Higher Domain Holant Problems*, `arXiv:1404.4020v1` / *FOCS 2014* (`10.1109/focs.2014.70`) / *Res. Math. Sci.* **3**:18 (2016, `10.1186/s40687-016-0067-8`), Appendix C `Appendix.C.Invariant.tex` L382–389: **closure of `F_A = {<a,b,c> : a - 3b + 2c = 0}` under all `(F_A union T_2 union T_1)`-gates for every domain size `kappa >= 3`** (so `(1,-3,2)` is a left/row eigenvector of every `3x3` recurrence matrix). *(Metadata note: `TARGET.md` cites "SICOMP 2016"; Crossref confirms the journal venue is *Research in the Mathematical Sciences* 2016, `10.1186/s40687-016-0067-8`.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`06:37Z`):** `0` hits for `1404.4020`, `cgw`, or `frakA` (`RESULTS.md` L4335 only cites separate Boolean Holant paper `1204.6445v3`).
2. **`hexagonmath/works.json` (`3,574` works, `06:11Z`):** `0` hits for `1404\.4020|Holant|matching.{0,20}partition.{0,20}tensor|edge coloring.{0,20}dichotomy`.
3. **`isitsolved_watch.py` (`06:38Z`):** `1404.4020` (`counts={}`); `Holant` (`1` unrelated Boolean decision-Holant dichotomy `IIS-O-7463`).
4. **Live arXiv API (`06:37Z`):** `1404.4020v1` (`2014-04-15T18:52:42Z`) remains latest version.
5. **Citation Tracking (`10.1109/focs.2014.70` & `10.1186/s40687-016-0067-8`):**
   - **OpenCitations `10.1186/s40687-016-0067-8`:** `5` works; **OpenCitations `10.1109/focs.2014.70`:** `7` works; **Crossref:** `6` each.
   - **Semantic Scholar `DOI:10.1109/focs.2014.70/citations` (`status=200`, `29` works — ALL titles inspected):**
     - **HTML scanned (`7` high-risk Holant papers):** `2611.38707`, `2504.14074` (plain text `0` hits for `a-3b`, `1,-3,2`, `row eigenvector`), `2403.14150`, `2307.16078`, `2010.04910`, `1505.02993`, `1904.02362` — **ALL `7` gave `0` hits** for `3b+2c`, `1,-3,2`, `row eigenvector`, `F_A`, or `closure property`!
     - Remaining titles (counting edge colorings, `#CSP^d` `LIPIcs.ITCS.2021.40`, delta-matroids, log-concave FPTAS, Tyson Williams thesis): none claim to prove Appendix C's `F_A` closure property.
6. **GitHub Code Search (`gh api search/code`, `06:38Z`):** `"1404.4020" Holant` (`8`, metadata/blog/Saranga); `"Cai" "Guo" "Williams" "closure property" Holant` (`3`: inspected `1904.02362` & `964_author_proof.tex`, both `0` hits); `repo:openai/math Holant` (`0`).
7. **Web Search (`google_search`, `06:37Z–06:39Z`):** `"1404.4020" OR "Cai" "Guo" "Williams" "closure property" "matching" OR "Holant"`, `"Advances in the Computational Complexity of Holant Problems" "Tyson Williams" "3b + 2c" OR "row eigenvector" OR "closure"` -> no resolution found (only generic `"row eigenvector of M"` quote from prior Boolean Holant work).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1404.4020/citations` (`429`) and `S2 DOI:10.1186/s40687-016-0067-8/citations` (`404`) — covered via `S2 DOI:10.1109/focs.2014.70/citations` (`29`) + OpenCitations (`5+7`).
- Direct browse of `link.springer.com/article/10.1186/s40687-016-0067-8` (blocked by browser tool) and full PDF download of Tyson Williams's PhD thesis (`pages.cs.wisc.edu/~tdw/...`) were not read cover-to-cover.
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
