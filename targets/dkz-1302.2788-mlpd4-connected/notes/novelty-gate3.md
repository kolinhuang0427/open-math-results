# Gate 3 Novelty Receipt — `dkz-1302.2788-mlpd4-connected`

- **Timestamp (UTC):** `2026-12-13T12:47Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of connected-graph `MLPD_4` / `LCPD_4` found across all refreshed local/live sources after blind Pro audit PASS `#1025`!)
- **Exact statement checked:** Dariusz Dereniowski, Wieslaw Kubiak, & Yori Zwols, *Minimum length path decompositions*, `arXiv:1302.2788v1` (Feb 12, 2013) / *J. Comput. Syst. Sci.* **81**(8):1715–1747 (2015, `doi:10.1016/j.jcss.2015.06.011`), §Conclusions and open problems (`PATH.tex` L267): **minimum-length path decomposition of width `k = 4` for connected simple graphs (`LCPD_4` / `MLPD_4`) is strongly `NP`-complete**, completing the full fixed-`k` dichotomy for connected graphs (`k <= 3` in `P`, `k >= 4` strongly `NP`-complete). *(Low-degree `P` algorithms for `k <= 3`, approximations/trade-offs, and `2`-connected graphs explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T12:09Z–12:47Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `12:45Z`):** `0` relevant hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`:4885` is *Edge Blocking* `0802.3513`; `:7953` is *rooted product search* `TR96-044`).
2. **Fresh Watch Sweeps (`#1005`, `#1006`, `#1008` — `12:25Z–12:28Z`):** `watch-c-1` Sweep 304 (`31/31` repos OK), `watch-c-2` (`3,652` `hexagonmath` works), and `watch-c-3` Sweep 19 (`2,191` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live GitHub Issue/PR Search (`12:45Z`):** `"1302.2788" is:issue` = **`0`**, `"1302.2788" is:pr` = **`0`** (matching Sweep 302 `0/0`).
4. **Citation graph refresh (`12:45Z`):** `CR JCSS15` = **`4`**, `OC JCSS15` = **`4`**, `S2 JCSS15` = **`11`** (all unchanged; ALL `11` S2 titles + `1802.05501` full HTML scan [`width 4: 0, NP-complete: 0`] verified clean in Gate 2!).
5. **Prior Gate 2 Checks (`12:09Z`):** `novelty_grep` `0/335` relevant, `isitsolved` `0` relevant, `hexagonmath` `3,641` (now `3,652`) `0`, web `0` (Nov 2026 RG `386811811` still cites general `k >= 4`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` returned secondary `429` (`retry in ~860s`) at `12:46Z` (covered by live `search/issues` `0/0` at `12:45Z` + Sweep 304 `31/31` repos at `12:25Z`).
- Elsevier-paywalled *JCSS* **81** final PDF (vs. verbatim `1302.2788v1`), non-arXiv items among the `11` S2 citers, `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
