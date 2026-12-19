# Gate 3 Pre-Reporting Novelty Receipt — `alvarado-2019-i4-claw-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:17:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #68)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:08:00Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-12T23:16Z`)
1. **Refreshed Watch Snapshots (post Sweep 287 #60 & `watch-b-2` #63):**
   - `rg -i -l "1704\.01922|2510\.09128|s10479-019-03174|i4-claw|k4-coclaw|alvarado.*sandwich|sandwich.*alvarado" watch/snapshots/` -> **0 matches**.
   - Confirmed both Sweep 287 (`28/28` GitHub repos, `23:12Z`) and `watch-b-2` (`isitsolved`, `lefttosolve`, `hexagonmath`, `papex`, `eccc`, `mathlib4`, `arXiv` 600, `23:11Z`) reported **0 collisions** on `alvarado-2019-i4-claw-sandwich`.
2. **Newly Discovered Dec 12 Repos (#60):**
   - Earlier (`23:12Z`): `GregoryMorse/NP-complete`, `sparklesviii23/solved-conjectures`, `alvinhhh/solved-conjectures`, `pietrobogani/solved-conjectures` — 0 matches.
   - Fresh (`23:16Z`): `Frostbyrne/erdos-lean` (`0` matches), `elazarg/UniformEquilibrium` (game-theory "diamond solo decision", unrelated), `Okidoki9903/unsolved-science` (`FORM-21704` substring hit only, unrelated).
3. **Live `1337isnot1337/solved-conjectures` Latest 10 Updated PRs (up to `23:16:28Z`):** `#1984`, `#1975`, `#1989`, `#1978`, `#1962` (Erdős–Gyárfás), `#2003`, `#1985`, `#1996`, `#1964`, `#1981` — none touch ADR19 or graph sandwich problems.
4. **Live `arXiv` API (`2026-12-12T23:16:47Z`):**
   - `id_list=2510.09128,1704.01922`: latest versions remain `1704.01922v1` (`2017-04-06`) and `2510.09128v2` (`2026-12-10T14:57:21Z`, which leaves 6 ADR19 open cases including Cell 15).
   - `(cat:math.CO OR cat:cs.DM OR cat:cs.CC) AND (all:"graph sandwich" OR all:"sandwich problem")` sorted by `lastUpdatedDate` desc: newest is `2510.09128v2` (`2026-12-10`), followed by `2609.12293v2`, `2609.23458v2`, `2507.21987v2`, `2605.21267v1`, `2602.09576v1`. Zero newer resolutions.
5. **Live `isitsolved.com` Query (`.venv/bin/python tools/isitsolved_watch.py query "1704.01922" "2510.09128" "I4-claw" "ADR19" "Alvarado" "sandwich"`):** `0` hits for `1704.01922`, `2510.09128`, `I4-claw`, `ADR19`, `Alvarado`; `sandwich` returns only unrelated Rényi CMI / displacement sum / journal reports.
6. **Fresh Web Searches (`google_search`):** `"I_4, claw" "NP-complete" OR "sandwich" 2026`, `"Alvarado" "Dantas" "Rautenbach" "claw" "sandwich" 2026`, `"2510.09128v3" OR "2510.09128v2" "claw" OR "diamond"` -> zero prior resolutions found.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#68) noted 2 non-blocking `verify.py` docstring/count notes; proof and theorem statements are exact and verified.

## Coverage Gaps (unchanged from Gate 2)
- OpenAlex citing-works list endpoint remained rate-limited (`Insufficient budget` on shared IP); `cited_by_count: 5` matched Semantic Scholar's 5 citing papers checked in Gate 2.
- Non-English papers, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
