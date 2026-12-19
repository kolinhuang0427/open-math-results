# Gate 3 Novelty Receipt — `dgr-1407.7799-matrix-partitions`

- **Timestamp (UTC):** `2026-12-13T10:17Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples or proofs of Conjecture 1 (`#M-Partitions` vs `#List-M-Partitions` dichotomy) found across all refreshed local/live sources after blind Pro audit PASS `#796`)
- **Exact statement checked:** Martin Dyer, Leslie Ann Goldberg, & David Richerby, *Counting `4 x 4` Matrix Partitions of Graphs*, `arXiv:1407.7799v4` (Jun 29, 2016) / *Discrete Appl. Math.* **210**:151–162 (2016, `doi:10.1016/j.dam.2016.05.001`), Conjecture 1 (`conj:dichotomy` L446–451, `conjecturetoquote` L557–560): **DISPROVED** via explicit `8 x 8` symmetric matrix `M in {0, 1, *}^{8 x 8}` whose `#List-M-Partitions` is `#P`-complete yet whose unlisted `#M-Partitions` is in **`FP` (`O(n^5)`)**. *(Minimum counterexample size in `{5,6,7,8}` and corrected general dichotomy criterion explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:59Z–10:17Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `10:16Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1407.7799`, `dgr-`, `matrix partition`, `derectangularis`, or `Richerby`.
2. **Fresh Watch Sweeps (`#768`, `#770`, `#778` — `09:57Z–10:02Z`):** `watch-c-1` Sweep 299 (`30/31` repos OK + live `search/issues` `0/0` on `1407.7799`), `watch-c-2` (`3,605` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 14 (`2,083` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`10:16Z`):** `1407.7799v4` (`2016-06-29T14:19:49Z`, `10.1016/j.dam.2016.05.001`) remains latest version.
4. **Citation graph refresh (`10:16Z`):** `CR DAM16` = **`0`**, `OC DAM16` = **`0`** (unchanged; `S2 GGMRY 1306.5176` = `3` titles clean in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:59Z–10:16Z`):** `"10.1016/j.dam.2016.05.001"` (`2`, `IRSurvey` & `GDMC2024`), `"derectangularising" OR "derectangularizing"` (`0`), `repo:open-goat/pequalnp-proofs "1407.7799"` (`0`).
6. **Web Search (`google_search`, `09:59Z`):** Clean (`0` prior counterexamples).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2` returned `404` for `10.1016/j.dam.2016.05.001` and `1407.7799` at Gate 2 (covered via `CR` `0`, `OC` `0`, and `S2 GGMRY 1306.5176` = `3`); the 3 non-arXiv 2016–2019 works citing `1306.5176` and Elsevier-paywalled *DAM* **210**:151–162 final PDF (vs. verbatim `1407.7799v4`) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
