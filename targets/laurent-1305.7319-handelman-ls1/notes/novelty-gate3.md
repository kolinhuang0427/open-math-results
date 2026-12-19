# Gate 3 Pre-Reporting Novelty Receipt — `laurent-1305.7319-handelman-ls1`

- **Timestamp (UTC):** `2026-12-13T00:34:40Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #202)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:19:45Z`, `PASS` — `DOI:10.1007/s10898-013-0123-5` & all 8 unique citers checked)

## Fresh Delta Checks Performed (`2026-12-13T00:33Z–00:34Z`)
1. **`origin/main` Sibling-Session Check (`00:33Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 289 #190, Sweep 4 #194, `watch-b-2` #200):** `rg -i -l "1305\.7319|s10898-013-0123-5|handelman.*stable" watch/snapshots/` flagged only single-line `hexagonmath/works.json`; exact ±200-char proximity check (`task-509`) returned **0 matches**.
3. **Live `arXiv` API (`2026-12-13T00:33:27Z`):** `id_list=1305.7319` confirms latest version remains `1305.7319v2` (`2013-10-09T20:19:18Z`).
4. **Live `isitsolved.com` Query (`00:33Z`):** `1305.7319` -> `0`, `Handelman` -> `0`, `s10898-013-0123-5` -> `0`.
5. **Fresh Web Searches (`google_search`, `00:33Z`):**
   - `"research.tilburguniversity.edu" "Zhao Sun" "Handelman" OR "Polynomial optimization"` -> `0` results.
   - `"ir.cwi.nl" "Handelman" "stable set" OR "Zhao Sun"` -> only Laurent (2003) comparison paper + unrelated 2023 thesis.
   - `"1305.7319" OR "s10898-013-0123-5" 2026` -> only Monique Laurent's CWI homepage (no follow-up resolving `p_han^(3) = sa^(3) = ls^(1)`).

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#202) recorded 2 minor non-blocking notes; Lemmas 1–3, Theorems A, B, C, Remark L304, and all primal/dual exact-`Fraction` certificates (incl. 44-term `cert_h4`) are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full text of the **published *J. Glob. Optim.* version (`10.1007/s10898-013-0123-5`)**, **Zhao Sun's 2015 PhD thesis** (*Polynomial optimization: Error analysis and applications*, not indexed openly on Tilburg Pure or CWI repository), and **Victoria Powers (2021)** ch. 9 (`10.1007/978-3-030-85547-5_9`) were not read in full.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 8 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
