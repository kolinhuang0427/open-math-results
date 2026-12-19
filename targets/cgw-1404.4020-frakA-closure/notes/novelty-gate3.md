# Gate 3 Novelty Receipt — `cgw-1404.4020-frakA-closure`

- **Timestamp (UTC):** `2026-12-13T07:24Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs of the closure of `F_A = {<a,b,c> : a - 3b + 2c = 0}` under symmetric ternary constructions found across all refreshed local/live sources after blind Pro audit PASS `#498`; **note journal venue is *Research in the Mathematical Sciences* **3**:18 (2016), `doi:10.1186/s40687-016-0067-8` — NOT *SICOMP* 2016**)
- **Exact statement checked:** Jin-Yi Cai, Heng Guo, & Tyson Williams, *The Complexity of Counting Edge Colorings and a Dichotomy for Some Higher Domain Holant Problems*, `arXiv:1404.4020v1` / *FOCS 2014* (`10.1109/focs.2014.70`) / *Res. Math. Sci.* **3**:18 (2016, `10.1186/s40687-016-0067-8`), Appendix C `Appendix.C.Invariant.tex` L382–389: **closure of `F_A = {<a,b,c> : a - 3b + 2c = 0}` under all `(F_A union T_2 union T_1)`-gates for every domain size `kappa >= 3`** (so `(1, -3, 2)` is a left/row eigenvector of every `3x3` recurrence matrix).

## Fresh Gate 3 Checks Run (`2026-12-13T06:37Z–07:24Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:22Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1404.4020`, `cgw`, or `frakA`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `1404.4020`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:22Z`):** `1404.4020v1` (`2014-04-15T18:52:42Z`) remains latest version.
4. **Citation graph refresh (`07:22Z`):** `OC RMS16` = **`5`**, `CR RMS16` = **`6`**, `OC FOCS14` = **`7`**, `S2 FOCS14` = **`29`** (all unchanged; ALL 29 titles + HTML scans of `7` high-risk Holant citers checked in Gate 2 -> `0` hits).
5. **GitHub Code Search (`gh api search/code`, `06:38Z–07:22Z`):** `"a - 3b + 2c"` (`104`, unrelated Lean/Kvant hits, top 5 checked), `repo:open-goat/pequalnp-proofs "1404.4020"` (`0`), `"1404.4020" Holant` (`8`, metadata/blog), `"Cai" "Guo" "Williams" "closure property" Holant` (`3`, inspected clean), `repo:openai/math Holant` (`0`). (`"1404.4020" "closure"` returned transient HTTP `503` shard error.)
6. **Fresh Web Search (`google_search`, `07:22Z`):** `"a - 3b + 2c" "Holant" OR "ternary" OR "row eigenvector"` (chemistry/concrete FPs), `"s40687-016-0067-8" "closure property" OR "F_A" OR "row eigenvector"` (Cai's CV only).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `"1404.4020" "closure"` GitHub code search returned transient HTTP `503`; `"a - 3b + 2c"` top 5/104 inspected only.
- `S2 ARXIV:1404.4020/citations` (`429`) and `S2 DOI:10.1186/s40687-016-0067-8/citations` (`404`) covered via `S2 DOI:10.1109/focs.2014.70/citations` (`29`) + OpenCitations (`5+7`).
- Full PDF of *Res. Math. Sci.* **3**:18 (2016) (blocked by browse tool) and Tyson Williams's PhD thesis (`pages.cs.wisc.edu/~tdw/...`) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
