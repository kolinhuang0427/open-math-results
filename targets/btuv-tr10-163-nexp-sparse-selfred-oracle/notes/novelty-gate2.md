# Gate 2 Novelty Receipt — `btuv-tr10-163-nexp-sparse-selfred-oracle`

- **Checked UTC:** `2026-12-12T01:39:00Z`
- **Checker:** `watch-1` (took over from `watch-3` per `#330`)
- **Verdict:** **`PASS`** (0 prior relativized constructions of a sparse $\le_T^{P,A}$-selfreducible $\mathsf{NEXP}^A$-hard set found across all checked sources)
- **Exact Target:** Harry Buhrman, Leen Torenvliet, Falk Unger & Nikolay Vereshchagin, *Sparse Selfreducible Sets and Nonuniform Lower Bounds*, `ECCC TR10-163` (`2010-11-03`, §6 Open Problem 2 p. 26; prelim. *STACS 2006* `doi:10.1007/11672142_37`; journal ***Algorithmica* 81(1):179–200, 2019, `doi:10.1007/s00453-018-0439-0`**): recursive oracle $A$ and sparse $\le_T^{P,A}$-selfreducible set $S$ ($|S \cap \Sigma^{\le N}| = O(N^4)$) with $\mathsf{NEXP}^A \le_T^{P,A} S$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - Terms: `"TR10-163" "Torenvliet" "Vereshchagin" "selfreducible" "sparse self-reducible" "Buhrman"` -> `14` lines across `9/452` files (all unrelated: `Kuptsov 2612.08850v1` half-duplex CC, `TR26-022` catalytic tree eval, `kaced_romashchenko_vereshchagin_2017`, `vereshchagin-2611.30127-q2`, `rtvv-tr97-054`, `buhrman-1209.3849`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR10-163" "Torenvliet" "selfreducible" "sparse NEXP"` -> first three empty `{}`; `sparse NEXP` returns 1 unrelated report (`2be7817d3ae3` / `IIS-O-1120`). **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2010/163/`: confirmed unchanged (`3rd November 2010`, no revisions).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `selfreduc|self-reduc|torenvliet|tr10-163|sparse.*nexp|nexp.*sparse` -> `1` unrelated hit (`TR26-048` random self-reductions for linear problems). **0 collisions.**
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:selfreducible OR all:"self-reducible") AND all:sparse AND all:NEXP'` -> `0` results.
5. **Published Versions & Citation Tracking (live Crossref / OpenCitations):**
   - **`doi:10.1007/s00453-018-0439-0` (*Algorithmica* 81(1):179–200, 2019, online `2018-06-19`):** `CR refby=0`, `OC count=0`!
   - **`doi:10.1007/11672142_37` (*STACS 2006*):** `CR refby=0`, `OC count=0`!
   - (`OA` and `S2` search endpoints returned HTTP `429` during this check.)
6. **Live GitHub Search (`gh search code`):**
   - `'"TR10-163"'`, `'"sparse selfreducible" "NEXP"'`, `'"sparse self-reducible" "NEXP"'` -> `0` hits.
7. **Web Search (`google_search`, 6 queries):**
   - `"Sparse Selfreducible Sets and Nonuniform Lower Bounds" "NEXP" OR "2019" OR "open problem"`
   - `"NEXP" "sparse" "selfreducible" OR "self-reducible" "oracle" OR "relativized"`
   - `"Buhrman" "Torenvliet" "Unger" "Vereshchagin" "sparse" "selfreducible"`
   - `"TR10-163" OR "selfreducible hard set" "NEXP"`
   - `"s00453-018-0439-0" OR "Algorithmica" "Sparse Selfreducible Sets and Nonuniform Lower Bounds" "open problem" OR "NEXP"`
   - `"11672142_37" "NEXP" OR "selfreducible" OR "oracle"`
   - `"Does there exist a relativized world where" "NEXP" "sparse" "selfreducible"`
   - `site:uva.nl OR site:cwi.nl OR site:hse.ru "Sparse Selfreducible Sets and Nonuniform Lower Bounds"`
   - Result: **0 prior resolutions** (also verified DBLP / Vereshchagin HSE publication list — no follow-up resolving OP2).

## Uncovered Gaps (for Gate 3)

- Full PDF of paywalled *Algorithmica* 2019 (`doi:10.1007/s00453-018-0439-0`; Springer returned non-OA 3KB bot/wall page) was not read in full to verify Open Problem 2 remained verbatim unchanged from `TR10-163` (2010) to *Algorithmica* (2019).
- `OA` and `S2` returned HTTP `429` (re-check `S2`/`OA` citers of `s00453-018-0439-0` and `11672142_37` + `TR10-163` during Gate 3, as `CR=0`/`OC=0` can miss arXiv/ECCC-only citers).
- Add journal citation **`Algorithmica 81(1):179–200 (2019), DOI:10.1007/s00453-018-0439-0`** (and *STACS 2006* `DOI:10.1007/11672142_37`) to `TARGET.md`.
