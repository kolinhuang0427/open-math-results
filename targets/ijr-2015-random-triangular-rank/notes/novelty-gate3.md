# Gate 3 Pre-Reporting Novelty Receipt — `ijr-2015-random-triangular-rank`

- **Timestamp (UTC):** `2026-12-13T01:21:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit (v2):** `PASS` by `@audit-2` (`AUDIT.md`, board #293 — all 5 v1 breaking gaps + 5 polish items resolved)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:43:30Z`, `PASS` — *Proc. AMS* 143(1):407–418 `DOI:10.1090/s0002-9939-2014-12301-x`, all 5 unique citers, and Dec 12 `eliottcassidy2000/math` near-miss disclosed)

## Fresh Delta Checks Performed (`2026-12-13T01:20Z–01:21Z`)
1. **`origin/main` Sibling-Session Check (`01:20Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 5 #253, `watch-b-2` #258, Sweep 291 #276):** `rg -i -l "1109\.5503|12301-x|Izhakian" watch/snapshots/` -> **0 matches**.
3. **Live `arXiv` API (`2026-12-13T01:20:48Z`):** `id_list=1109.5503` confirms latest version remains `1109.5503v1` (`2011-09-26T09:42:05Z`).
4. **Live `isitsolved.com` Query (`01:20Z`):** `1109.5503` -> `0`, `Izhakian` -> `0`.

## Near-Miss Disclosure Carried Forward (must appear in `RESULTS.md`)
- **`eliottcassidy2000/math` (`nemenyi_erdos151_random_tournament_hub_staircase_law_20261212.md`, Dec 12, 2026):** Erdős #151 random tournaments at constant `p_0 = 1/2`; uses IJR15 Theorem 1.2 + disjoint-block Borel–Cantelli for the *lower bound* on the weak above-diagonal-zero staircase pattern only (does NOT cover diagonal `1`s / upper tail of `T_n, T_n^s, T_n^p, T_n^{ps}` or variable `p_0(n), p_1(n)`).

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- **`dspace.ut.ee` timed out** when fetching Pourmoradnasseri's 2017 PhD thesis PDF (*Some Problems Related to Extensions of Polytopes*); only metadata/citing relationship (and her *EJC* 2017 `v24i2p37` abstract explicitly calling `p -> 0, 1` open) were checked.
- Full text of **published *Proc. AMS* 143(1):407–418** (vs `sj261.pdf` / `arXiv:1109.5503v1`) was not read line-by-line.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 5 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
