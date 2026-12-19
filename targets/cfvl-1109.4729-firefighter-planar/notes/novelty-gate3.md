# Gate 3 Novelty Receipt — `cfvl-1109.4729-firefighter-planar`

- **Timestamp (UTC):** `2026-12-13T11:55Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `FPT` or `W[1]`-hardness resolutions of `Maximum k-Vertex Protection` (`MAXPROTECT`) on planar or apex-minor-free graphs found across all refreshed local/live sources after blind Pro audit PASS `#962`)
- **Exact statement checked:** Marek Cygan, Fedor V. Fomin, & Erik Jan van Leeuwen, *Parameterized Complexity of Firefighting Revisited*, `arXiv:1109.4729v1` (Sep 22, 2011) / *IPEC 2011* / merged *J. Comput. System Sci.* **80**(7):1285–1297 (2014, `doi:10.1016/j.jcss.2014.03.001`, `hal-01505557`), §4 Open Problem 1 (`conclusion.tex` L4–6): **`MAXPROTECT` is deterministically `FPT` on planar graphs (`2^{O(k^3 log k)} n^{O(1)}`) and every minor-closed class of bounded local treewidth (apex-minor-free graphs)**. *(Open Problems 2–3, non-minor-closed classes, single-exponential `2^{O(k)}`, and kernelization explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:34Z–11:55Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:53Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md`.
2. **Fresh Watch Sweeps (`#923`, `#924`, `#929` — `11:26Z–11:31Z`; `11:55Z` sweeps imminent):** `0` collisions across `31/31` repos (incl. Sweep 301 live `search/issues` `0/0` on `1109.4729`), `3,640` `hexagonmath` works, `2,145` `WATCHLIST.md` URLs.
3. **Citation graph refresh (`11:53Z`):** `CR JCSS14` = **`20`**, `OC JCSS14` = **`20`**, `S2 JCSS14` = **`28`** (all unchanged; ALL `28 + 22 + 11` S2 titles across *JCSS 2014*, *IPEC 2011*, *ISAAC 2011* + **`3/3` HTML scans** [`1705.10923`, `1711.10227`, `2203.15509`] verified clean in Gate 2!).
4. **Prior Gate 2 Checks (`11:34Z`):** `novelty_grep` `0` relevant, `isitsolved` `0`, `hexagonmath` `3,640` `0`, `gh api` `"1109.4729"` `14` noise, web `0` (`hal-01505557` confirms open).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` remained in secondary `429` cooldown (`retry in 200s` at `11:53Z`, covered by `11:34Z` `"1109.4729"` + Sweep 301 live `search/issues = 0/0`).
- `2101.10814` PDF (no arXiv HTML), Elsevier-paywalled *JCSS* **80** final PDF (vs. `hal-01505557` & `1109.4729v1`), non-arXiv items among the `28` S2 citers, `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
