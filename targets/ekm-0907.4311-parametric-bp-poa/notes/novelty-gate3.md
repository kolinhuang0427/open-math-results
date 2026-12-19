# Gate 3 Novelty Receipt — `ekm-0907.4311-parametric-bp-poa`

- **Timestamp (UTC):** `2026-12-13T06:40Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior disproofs or improvements over EKM's `t = 2` `1.464571` lower bound found across all refreshed local/live sources after blind Pro v2 audit PASS `#408`)
- **Exact statement checked:** Leah Epstein, Elena Kleiman, & Julián Mestre, *Parametric Packing of Selfish Items and the Subset Sum Algorithm*, `arXiv:0907.4311v1` (Jul 24, 2009; *WINE 2009* `10.1007/978-3-642-10841-9_8`; *Algorithmica* **74**:833–866, 2016, `doi:10.1007/s00453-014-9942-0`) and Kleiman's thesis `arXiv:1110.6407v1`, Theorem 20 / lower-bound conjecture for `t = 2` (`alpha in (1/3, 1/2]`): **disproved** via explicit parametric instance family `I_M` achieving asymptotic pure `PoA >= 1147/783 ≈ 1.464879 > 44605/30456 ≈ 1.464572 >= LB_2`.

## Fresh Gate 3 Checks Run (`2026-12-13T06:12Z–06:40Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:38Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `ekm`, `0907.4311`, `1110.6407`, `parametric`, `parametric bin`, or `1147/783`.
2. **Fresh Watch Sweeps (`#375`, `#377`, `#379` — `06:11Z–06:18Z`):**
   - `watch-c-1` Sweep 292 post-pause (`27/28` GitHub repos OK + live `gh api search/issues`): **`0` collisions**.
   - `watch-c-2` (`1,789` targets + `3,574`-work `hexagonmath/works.json` + `isitsolved` + `lefttosolve` + `eccc` `TR26-373` + `arXiv` 600): **`0` collisions**.
   - `watch-c-3` Sweep 7 (`1,911` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,574` works, `06:11Z`) & `novelty_grep.py` (`275` files, `06:38Z`):**
   - `novelty_grep.py "0907.4311" "1110.6407" "s00453-014-9942-0" "parametric bin packing" "1147/783"` -> `1` unrelated `audit-4` log line.
   - `hexagonmath` broad sweep (`bin packing|selfish packing|cost-shar`) -> `0` selfish/parametric bin packing hits (`2610.00395` is classical 3-item LP rounding).
4. **`isitsolved_watch.py` (`06:38Z`):** `0` hits for `0907.4311`, `1110.6407`, `parametric bin packing`, `selfish bin packing`.
5. **Live arXiv API (`06:38Z`):** `0907.4311v1` (`2009-07-24`) and `1110.6407v1` (`2011-10-28`) remain latest versions.
6. **Citation graph refresh (`06:39Z`):**
   - `OpenCitations ekm-Algo16` (`10.1007/s00453-014-9942-0`): `200`, `15` works; `Crossref`: `18` works.
   - `OpenCitations ekm-WINE09` (`10.1007/978-3-642-10841-9_8`): `200`, `16` works.
   - `S2 ARXIV:0907.4311/citations`: `200`, `35` works (matches Gate 2 full inspection; zero disproofs/improvements over `LB_2`).
7. **GitHub Code Search (`gh api search/code`, `06:15Z–06:17Z`):** `"0907.4311" Epstein` (`2`, metadata), `"1110.6407" Kleiman` (`2`, metadata), `"s00453-014-9942-0"` (`0`), `"1147/783" packing` (`0`), `"1147/783" "1.464"` (`46`, 3D `.obj` vertex coordinates), `"parametric bin packing" PoA` (`0`), `repo:openai/math "bin packing"` (`8`, classical additive hardness / configuration IP gap, NOT game PoA).
8. **Web check (`google_search`, `06:13Z–06:38Z`):** Confirmed `Dósa & Epstein` (*Discrete Optimization* 38, 2020) and `arXiv:2204.09202v2` do not alter EKM's `t = 2` bound; `s00453-014-9942-0` + `"1.464"/"1.465"/"conjecture"` returned `0` hits.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- **Springer-paywalled *Algorithmica* 2016 (`10.1007/s00453-014-9942-0`) final PDF** was not readable directly to re-verify verbatim whether the `t = 2` conjecture wording changed from `arXiv:0907.4311v1` / `1110.6407v1` (both checked verbatim).
- Paywalled `Dósa & Epstein` (*IPL* 150:6–12, 2019; *Discrete Optimization* 38, 2020) PDFs were not read cover-to-cover.
- OpenAlex shared-IP rate limit; `pequalnp.com` (Google returned `0` results, may be unindexed); non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
