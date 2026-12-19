# Gate 3 Novelty Receipt — `bb-1305.1726-sigma3-smoothable-rank`

- **Timestamp (UTC):** `2026-12-13T06:50Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior negative answers or counterexamples to Buczyńska–Buczyński's universal-bound Question on `sr_X(p)` for `p in sigma_3(X)` found across all refreshed local/live sources after blind Pro audit PASS `#426`)
- **Exact statement checked:** Weronika Buczyńska & Jarosław Buczyński, *On differences between the border rank and the smoothable rank of a polynomial*, `arXiv:1305.1726v2` / *Glasgow Math. J.* **57**(2):401–413 (2015, `doi:10.1017/S0017089514000378`), §2.3 Question (L332–336): **"Is there a universal bound on `sr_X(p)` for points `p in sigma_3(X)`?"** — answered **NO** (even for smooth, irreducible, nondegenerate rational curves `X subset P^{3m+2}` over any algebraically closed field of char `0`, `m + 1 <= cr_X(p) = sr_X(p) <= 3m + 3`, `br_X(p) = 3` for `m >= 2`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:35Z–06:50Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:49Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1305.1726`, `smoothable`, `smoothable rank`, `cactus rank`, or `sigma3`.
2. **Fresh Watch Sweeps (`#375`, `#377`, `#379` — `06:11Z–06:18Z`):** `watch-c-1` Sweep 292 (`27/28` GitHub repos + live `search/issues`), `watch-c-2` (`1,789` targets + `3,574` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` `TR26-373` + `arXiv` 600), and `watch-c-3` Sweep 7 (`1,911` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,574` works), `novelty_grep.py`, & `isitsolved_watch.py` (`06:36Z`):** `0` relevant hits (`2612.00669` is distinct Bernardi–Oneto–Taufer regularity of minimal apolar schemes).
4. **Live arXiv API (`06:49Z`):** `1305.1726v2` (`2014-03-06T08:02:49Z`) remains latest version.
5. **Citation graph refresh (`06:49Z`):** `OpenCitations GMJ` (`10.1017/S0017089514000378`) = **`19`**, `Crossref GMJ` = **`22`**, `S2 DOI:10.1017/S0017089514000378/citations` = **`31`** (all unchanged; ALL 31 titles + HTML scans of `10` high-risk citers + `2408.02754`/`1406.5145` context checks + `2611.34844`/`2610.18346` checked in Gate 2 -> `0` resolutions).
6. **GitHub Code Search (`gh api search/code`, `06:36Z–06:49Z`):** `"1305.1726" "smoothable"` (`0`), `"sr_X" "sigma_3"` (`0`), `"cactus rank" "smoothable rank" "unbounded"` (`0`), `"smoothable rank" "universal bound"` (`0`), `repo:openai/math "smoothable rank"` (`0`), `"smoothable rank" "sigma_3"` (`1`: Tipler *Stable Toric Sheaves*).
7. **Fresh Web Search (`google_search`, `06:49Z`):** `"universal bound" "smoothable rank" OR "sr_X" "sigma_3" OR "border rank 3"` and `"Buczyński" "Buczyńska" "smoothable rank" 2025..2026` -> `0` resolutions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1305.1726/citations` returned HTTP `429` (covered via `S2 DOI:10.1017/S0017089514000378/citations` = `31` + `OC` `19` + `Crossref` `22`).
- Non-arXiv Polish thesis (*Granice nasyconych ideałów punktów*, 2021) and paywalled *GMJ* 2015 final PDF (vs. verbatim `arXiv:1305.1726v2`) were not read cover-to-cover.
- OpenAlex shared-IP rate limit; `pequalnp.com` (Google returned `0` results, may be unindexed); non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
