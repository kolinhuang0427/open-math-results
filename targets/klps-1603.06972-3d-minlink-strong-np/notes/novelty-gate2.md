# Gate 2 Novelty Receipt — `klps-1603.06972-3d-minlink-strong-np`

- **Timestamp (UTC):** `2026-12-13T13:10Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1051`: **ZERO prior strong $\mathsf{NP}$-hardness proofs or pseudopolynomial algorithms for `MinLinkPath^{2,3}`** found across `arXiv:1603.06972` [`S2=24`], ***Journal of Computational Geometry* 8(2):80–108 (2017, `doi:10.20382/jocg.v8i2a5`, `OC=1, S2=24`)**, *SoCG 2016* (`10.4230/LIPIcs.SoCG.2016.49`, `OC=0`), **`3/3` full-text arXiv HTML scans**, *WADS 2025* `LIPIcs.WADS.2025.34`, *RusAutoCon 2020*, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,652`], `isitsolved`, `novelty_grep.py` [`345`], `gh api search/code` & `search/issues`, and web search!)
- **Exact statement checked:** Irina Kostitsyna, Maarten Löffler, Valentin Polishchuk, & Frank Staals, *On the Complexity of Minimum-Link Path Problems*, `arXiv:1603.06972v1` (Mar 22, 2016) / *SoCG 2016* (`LIPIcs.SoCG.2016.49`) / *J. Comput. Geom.* **8**(2):80–108 (2017, `doi:10.20382/jocg.v8i2a5`), §Conclusion (`L1263`): **`MinLinkPath^{2,3}` (3D diffuse reflection minimum-link path in closed connected 3D polyhedral domains with zero-width knife-edge slits matching `L632`) is strongly $\mathsf{NP}$-hard** via `3-SAT` (exact integer vertices in `[0, 160K] × [-200, 1300] × [0, 40]`, `K = O(nm)`). *(2D `MinLinkPath^{1,2}`, free-bend `MinLinkPath^{3,3}`, edge-bend `MinLinkPath^{1,3}`, terrain-restricted `MinLinkPath^{2,3}`, and strictly positive-clearance non-touching obstacles explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`13:04Z`), `novelty_grep.py` (`0/345`), `isitsolved_watch.py` (`0` relevant), & `hexagonmath/works.json` (`3,652` works, `0`):** `0` relevant hits.
2. **Exhaustive Citation Tracking (ALL 3 identifiers — ALL `24/24` S2 titles inspected!):**
   - `10.20382/jocg.v8i2a5` (*JoCG* **8**(2):80–108, 2017, Special Issue on SoCG'16): `OC=1, S2=24` (`CR` `404`).
   - `10.4230/LIPIcs.SoCG.2016.49` (*SoCG 2016*): `OC=0` (`CR`/`S2` `404`).
   - `S2 ARXIV:1603.06972`: **`24`** (exact same `24` works!).
   - **Flagged non-arXiv titles verified (`#1050`):**
     - *Link Diameter, Radius and 2-Point Link Distance Queries in Polygonal Domains* (Hagedoorn & Polishchuk, *WADS 2025*, `LIPIcs.WADS.2025.34`): 2D polygonal domain link queries/diameter/center/radius only.
     - *On Algorithms for the Minimum Link Disjoint Paths Problem* (Rego & Voronov, *RusAutoCon 2020*): forestry/logging-road disjoint paths heuristics/algorithms.
   - **Full-text HTML scanned (`3` high-risk citers):** `2109.00042` (`52 KB`: `0` hits), `1902.06471` (`75 KB`: `0` hits), `1802.06699` (`52 KB`: `0` hits).
3. **GitHub Code & Issue/PR Searches (`13:05Z–13:10Z`):**
   - `"MinLinkPath" OR "strongly NP-hard" "minimum-link"`: **`0`**!
   - `"1603.06972"`: `9` (GDMC2024 JSON, `db_arxiv_CG.csv`, numeric CSV/EOs noise).
   - `"1603.06972" is:issue`: **`0`**; `is:pr`: `1` — inspected **`facebookresearch/atlas-lean#15399`** (*"[computational geometry] Add the algorithmic questions from The Open Problems Project"*, open-problem statement formalization only!).
4. **Web Search (`google_search`, `13:04Z`):** 3 queries covering `MinLinkPath/minimum-link 3D strongly NP-hard`, `1603.06972 Kostitsyna...`, `minimum-link diffuse reflection pseudopolynomial` -> `0` prior resolutions (`1809.10269v2` GCS unrelated).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry in ~1354s`) on `repo:open-goat/pequalnp-proofs "1603.06972"` at `13:09Z`; re-run at Gate 3 (`"1603.06972"` + `"MinLinkPath"` + `search/issues` already cleared!).
- *JoCG* **8**(2):80–108 PDF (vs. verbatim `1603.06972v1` — check `L1263` unchanged if needed), non-arXiv theses among the `24` S2 citers (e.g., *2019 Global Curve Simplification*, *2017 Sum of Square Roots*, *2026 Line Segment Visibility*), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
