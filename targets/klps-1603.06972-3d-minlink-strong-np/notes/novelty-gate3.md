# Gate 3 Novelty Receipt — `klps-1603.06972-3d-minlink-strong-np`

- **Timestamp (UTC):** `2026-12-13T13:54Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior strong $\mathsf{NP}$-hardness proofs or pseudopolynomial algorithms for `MinLinkPath^{2,3}` found across all refreshed local/live sources after blind Pro v2 re-audit PASS `#1098`!)
- **Exact statement checked:** Irina Kostitsyna, Maarten Löffler, Valentin Polishchuk, & Frank Staals, *On the Complexity of Minimum-Link Path Problems*, `arXiv:1603.06972v1` (Mar 22, 2016) / *SoCG 2016* (`LIPIcs.SoCG.2016.49`) / *J. Comput. Geom.* **8**(2):80–108 (2017, `doi:10.20382/jocg.v8i2a5`), §Conclusion (`spider.tex` L1263): **`MinLinkPath^{2,3}` (3D diffuse reflection minimum-link path in regular closed connected 3D polyhedral domains with zero-width knife-edge slits matching `L632`) is strongly $\mathsf{NP}$-hard** via `3-SAT` (exact integer vertices in `[0, 160K] × [-200, 1300] × [0, 40]`, `K = O(nm)`). *(2D `MinLinkPath^{1,2}`, free-bend `MinLinkPath^{3,3}`, edge-bend `MinLinkPath^{1,3}`, terrain-restricted `MinLinkPath^{2,3}`, and strictly positive-clearance non-touching obstacles explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T13:04Z–13:54Z`, `<50m` since G2, live refresh `<2m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `13:53Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md`.
2. **Citation graph refresh (`13:53Z`):** `OC JoCG17` (`10.20382/jocg.v8i2a5`) = **`1`**, `S2 JoCG17` = **`24`** (both unchanged; `S2 ARXIV:1603.06972` hit transient `429` vs. `24` in Gate 2 — ALL `24/24` titles + *WADS 2025* `LIPIcs.WADS.2025.34` + *RusAutoCon 2020* + **`3/3` HTML scans** [`2109.00042`, `1902.06471`, `1802.06699`] verified clean in Gate 2!).
3. **Live GitHub Issue/PR & Web-Indexed GitHub Search (`13:53Z`):**
   - `"1603.06972" is:issue`: **`0`**; `is:pr`: `1` (`facebookresearch/atlas-lean#15399` TOPP statement formalization, inspected in Gate 2).
   - `site:github.com "1603.06972" OR "MinLinkPath"`: **`0`**!
   - Prior Gate 2 `gh api search/code` (`13:05Z–13:07Z`): `"MinLinkPath" OR "strongly NP-hard" "minimum-link"` = **`0`**, `"1603.06972"` = `9` (GDMC/CSV noise).
4. **Prior Gate 2 & Watch Checks (`12:55Z–13:10Z`):** `novelty_grep` `0/345`, `hexagonmath` `3,652` `0`, `isitsolved` `0` relevant, web `0`, `#1041/#1044/#1045` (`12:55Z` sweeps) `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `repo:open-goat/pequalnp-proofs "1603.06972"` remained in `gh api search/code` secondary `429` cooldown (`~316s` at `13:51Z`, covered by live `site:github.com "1603.06972" OR "MinLinkPath" = 0` + Gate 2 `"MinLinkPath" = 0` + `search/issues = 0/1`); `S2 ARXIV:1603.06972` hit transient `429` at `13:53Z` (covered by identical `S2 JoCG17 = 24`).
- *JoCG* **8**(2):80–108 final PDF (vs. verbatim `1603.06972v1`), non-arXiv theses among the `24` S2 citers, `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
