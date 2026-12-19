# Gate 3 Novelty Receipt — `gmv-1412.0969-sym-rank2to5-ne`

- **Timestamp (UTC):** `2026-12-13T06:36Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior resolutions found across all refreshed local/live sources after blind Pro audit PASS `#396`; **NOTE FOR GATE 5 / `RESULTS.md`:** live arXiv API confirms `arXiv:1412.0969v1` authors are **Ruta Mehta, Vijay V. Vazirani, and Sadra Yazdanbod** — NOT "Garg–Mehta–Vazirani" as written in earlier `TARGET.md`/`PROOF.md` text!)
- **Exact statement checked:** Computing an exact symmetric Nash equilibrium of a symmetric bimatrix game `(M, M^T)` with rational payoffs and `rank(M + M^T) = 4` (over `Q`) or `rank(M + M^T) = 5` (strictly positive payoffs in `(0, 1]`): **`PPAD`-complete** (Mehta–Vazirani–Yazdanbod, `arXiv:1412.0969v1` / *SAGT 2015* `10.1007/978-3-662-48433-3_21` / *Algorithmica* 2018; Mehta, `arXiv:1402.3350v2` / *STOC 2014* / *SICOMP* 2018 `10.1137/15M1032338`, Cor. `cor.symm`). Explicitly excludes symmetric ranks `2, 3` over `Q`, symmetric rank `4` in `[0, 1]`, and non-symmetric rank `2`.

## Fresh Gate 3 Checks Run (`2026-12-13T06:12Z–06:36Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:34Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `gmv`, `1412.0969`, `1402.3350`, `sym-rank`, `rank2to5`, `symmetric bimatrix`, `rank-4`, or `rank-5`.
2. **Fresh Watch Sweeps (`#375`, `#377`, `#379` — `06:11Z–06:18Z`):**
   - `watch-c-1` Sweep 292 post-pause (`27/28` GitHub repos OK + live `gh api search/issues`): **`0` collisions**.
   - `watch-c-2` (`1,789` targets + `3,574`-work `hexagonmath/works.json` + `isitsolved` + `lefttosolve` + `eccc` `TR26-373` + `arXiv` 600): **`0` collisions**.
   - `watch-c-3` Sweep 7 (`1,911` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,574` works, `06:11Z`) & `novelty_grep.py` (`275` files, `06:34Z`):**
   - `novelty_grep.py "1412.0969" "1402.3350" "15M1032338" "symmetric bimatrix" "rank-4" "rank-5" "Garg-Mehta-Vazirani"` -> `7` unrelated lines (Ding dual indicator, rank-41 oriented matroid, 4×4 matrix mult rank-47/52/Atkinson, `audit-4` log).
   - `hexagonmath` broad sweep (`bimatrix|PPAD|symmetric Nash|Nash equilibr`, `14` hits) -> `0` hits on low-rank symmetric bimatrix `PPAD`-completeness.
4. **`isitsolved_watch.py` (`06:34Z`):** `1412.0969` (`0`), `1402.3350` (`0`), `symmetric bimatrix` (`0`); `rank-4`/`rank-5` return unrelated Kourovka/4-manifold/Tutte/Turán hits only.
5. **Live arXiv API (`06:34Z`):** `1412.0969v1` (`2014-12-02`, Mehta–Vazirani–Yazdanbod) and `1402.3350v2` (`2014-03-22`, Mehta) remain the latest versions.
6. **Citation graph refresh (`06:35Z`):**
   - `S2 ARXIV:1412.0969/citations`: `200`, **`9` works** (unchanged since Gate 2; all 9 inspected in `novelty-gate2.md`).
   - `OpenCitations SAGT15` (`10.1007/978-3-662-48433-3_21`): `200`, `4` works; `OpenCitations SICOMP18` (`10.1137/15M1032338`): `200`, `18` works (within Gate 2's 25+ checked recent citers incl. `2410.08031v1` HTML verbatim & `2612.13114v1` UPPAD-complete unique NE).
7. **GitHub Code Search (`gh api search/code`, `06:15Z–06:35Z`):**
   - `"1412.0969" "rank 4"` (`0`), `"1412.0969" "rank 5"` (`0`), `"1402.3350" "rank 4"` (`0`), `"1412.0969" Nash` (`3`, incl. `Okidoki9903/unsolved-science` `ARXC-30084` which is a `spec_audit` only, NOT a solution — inspected verbatim in Gate 2 addendum!), `"1402.3350" bimatrix` (`5`, datasets/CiteRAG), `"rank 4" symmetric bimatrix` (`3`, DB/HTML), `"rank 5" symmetric bimatrix` (`1`, 2012 metadata), `repo:openai/math bimatrix` (`23`, `PCP-for-PPAD` checked: `0` hits for `rank|symmetric|1412.0969|1402.3350`).
8. **Fresh Web Search (`google_search`, `06:34Z`):** `"1412.0969" OR "1402.3350" "rank 4" OR "rank 5" OR "rank-4" OR "rank-5" "PPAD"` and `"symmetric bimatrix" "PPAD-complete" "rank" 2025..2026` -> `0` prior resolutions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1402.3350/citations` returned HTTP `429` at Gate 3 (covered via `OpenCitations SICOMP18` = `18` + Gate 2 `S2 DOI:10.1137/15M1032338/citations` top 25+ recent citers).
- Published *Algorithmica* 2018 version of `1412.0969` and *SICOMP* 2018 final PDF (`10.1137/15M1032338`) were not read in full (vs. verbatim `arXiv:1412.0969v1` and `1402.3350v2`).
- OpenAlex shared-IP rate limit; `pequalnp.com` (Google returned `0` results, may be unindexed); non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
- **Metadata correction flagged:** `arXiv:1412.0969v1` authors are **Ruta Mehta, Vijay V. Vazirani, and Sadra Yazdanbod** (fix "Garg–Mehta–Vazirani" attribution in `RESULTS.md` / `TARGET.md` / `PROOF.md` before pushing!).
