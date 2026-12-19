# Gate 3 Novelty Receipt — `bcr-1110.0341-firefighter-same-level`

- **Timestamp (UTC):** `2026-12-13T11:27Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of `b-Save` (`b >= 2`) or `Max b-Save` (`b >= 1`, `S' = leaves` or `V`) on trees with every leaf at the same level found across all refreshed local/live sources after blind Pro audit PASS `#910`)
- **Exact statement checked:** Cristina Bazgan, Morgan Chopin, & Bernard Ries, *The firefighter problem with more than one firefighter on trees*, `arXiv:1110.0341v2` (Oct 3, 2011) / *Discrete Appl. Math.* **161**(7–8):899–908 (2013, `doi:10.1016/j.dam.2012.11.011`), §Conclusion (`dam.tex` L1016): **`b-Save` (`b >= 2`, `S' = leaves`) and `Max b-Save` (`b >= 1`, `S' = leaves` or `V`) are `NP`-complete on rooted trees where every degree-1 vertex lies at exact distance `H` from `s`**. *(Combined `Delta = b+2` + same-level restriction, variable `b(|V|)`, and `2`-approx explicitly excluded; `b = 1` `b-Save` already proved in King–MacGillivray 2010 `10.1016/j.disc.2009.05.007`.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:09Z–11:27Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:26Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1110.0341`, `bcr-`, `Bazgan`, `Chopin`, `same level`, or `firefighter`.
2. **Fresh Watch Sweeps (`#878`, `#879`, `#885` — `10:58Z–11:05Z`; `11:25Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,631` `hexagonmath` works, `2,127` `WATCHLIST.md` URLs.
3. **Citation graph refresh (`11:26Z`):** `CR DAM13` = **`30`**, `OC DAM13` = **`27`**, `S2 DAM13` = **`33`** (all unchanged; ALL `33` S2 titles + `3/3` HTML scans [`1902.02159`, `1310.2322`, `1601.00271`] + *TCS* 2017 + *Networks* 2019 clean in Gate 2!).
4. **Prior Gate 2 Checks (`11:09Z–11:11Z`):** `novelty_grep` `0/323`, `isitsolved` `0`, `hexagonmath` `3,631` `0`, GH code search `"1110.0341"` (`171` noise), `"b-Save" firefighter` (`40` unrelated PS4/NLP hits), web `0`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` returned secondary `429` (`retry in 108s`) during `open-goat/pequalnp-proofs "1110.0341"` at `11:26Z` (covered by `11:11Z` Gate 2 + `10:58Z` Sweep 301).
- Elsevier-paywalled *DAM* **161**:899–908 final PDF (vs. verbatim `arXiv:1110.0341v2`), `2306.12575` PDF (no HTML), and non-arXiv items among the `33` S2 citers were not read cover-to-cover.
- `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
