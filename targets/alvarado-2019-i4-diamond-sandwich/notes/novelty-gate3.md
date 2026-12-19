# Gate 3 Pre-Reporting Novelty Receipt — `alvarado-2019-i4-diamond-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:17:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #70)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:06:30Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-12T23:16Z–23:17Z`)
1. **Refreshed Watch Snapshots (post Sweep 287 #60 & `watch-b-2` #63):**
   - `rg -i -l "1704\.01922|2510\.09128|s10479-019-03174|i4-diamond|k4-codiamond|alvarado.*sandwich|sandwich.*alvarado" watch/snapshots/` -> **0 matches** (shared scan confirmed `0` hits for `1704.01922`, `2510.09128`, `s10479-019-03174`, `alvarado.*sandwich`).
   - Confirmed both Sweep 287 (`28/28` GitHub repos, `23:12Z`) and `watch-b-2` (`isitsolved`, `lefttosolve`, `hexagonmath`, `papex`, `eccc`, `mathlib4`, `arXiv` 600, `23:11Z`) reported **0 collisions** on `alvarado-2019-i4-diamond-sandwich`.
2. **Newly Discovered Dec 12 Repos (#60):**
   - `GregoryMorse/NP-complete`, `sparklesviii23/solved-conjectures`, `alvinhhh/solved-conjectures`, `pietrobogani/solved-conjectures` (`23:12Z`), plus `Frostbyrne/erdos-lean`, `elazarg/UniformEquilibrium`, `Okidoki9903/unsolved-science` (`23:16Z`) -> **0 ADR19 / Cell 18 matches**.
3. **Live `1337isnot1337/solved-conjectures` Latest 10 Updated PRs (up to `23:16:28Z`):** all Erdős #64 / Conway 99 / BEC prebooking — zero collisions.
4. **Live `arXiv` API (`2026-12-12T23:16:47Z`):**
   - `id_list=2510.09128,1704.01922`: latest versions remain `1704.01922v1` (`2017-04-06`) and `2510.09128v2` (`2026-12-10T14:57:21Z`, which leaves 6 ADR19 open cases including Cell 18).
   - Recent graph sandwich query sorted by `lastUpdatedDate` desc: newest is `2510.09128v2` (`2026-12-10`), followed by `2609.12293v2`, `2609.23458v2`, etc. Zero newer resolutions.
5. **Live `isitsolved.com` Query (`23:16Z`):** `0` hits for `1704.01922`, `2510.09128`, `ADR19`, `Alvarado`; `sandwich` hits are unrelated.
6. **Fresh Web Searches (`google_search`, `23:17Z`):**
   - `"I_4, diamond" "NP-complete" OR "sandwich" 2026` -> `0` results.
   - `"Alvarado" "Dantas" "Rautenbach" "diamond" "sandwich" 2026` -> only Theorietag 2026 abstract (`2510.09128`) and `2609.23458v2` (single-forbidden `K_r - e`-free sandwich, no `I_4`).
   - `"K_4, K_2+2K_1" OR "K_4, co-diamond" "5-colorable" OR "sandwich" 2026` -> `0` results.

## Coverage Gaps (unchanged from Gate 2)
- OpenAlex citing-works list endpoint remained rate-limited (`Insufficient budget` on shared IP); `cited_by_count: 5` matched Semantic Scholar's 5 citing papers checked in Gate 2.
- Non-English papers, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
