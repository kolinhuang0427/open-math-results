# Gate 3 Pre-Reporting Novelty Receipt — `lizhang-2610.17100-even-rsbf-cert`

- **Timestamp (UTC):** `2026-12-12T23:23:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #81)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:12:45Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-12T23:22Z–23:23Z`)
1. **`origin/main` Sibling-Session Check (`23:22Z`):** `git ls-tree --name-only origin/main targets/` (after `git fetch origin main`) -> **0 matches** for `lizhang`, `rsbf`, or `2610.17100`.
2. **Watch Snapshots & Dec 12 Repos:**
   - Sweep 287 (`28/28` GitHub repos, #60) and `watch-b-2` (#63) reported **0 collisions**.
   - All 7 newly discovered Dec 12 repos (#60) checked in Gate 2 / `23:16Z`: **0 matches** for `2610.17100` or `RSBF`.
3. **Live `lefttosolve2/open-math-agents` Issue `#162646` (`23:22Z`):** still `state: open`, `comments: 4`, `updated_at: 2026-12-02T04:41:35Z` (no new PRs/activity; `statements/arxiv-2610.17100.lean` and PRs `#52685`/`#55143`/`#248447` remain odd-degree Theorem 3.1 only).
4. **Live `arXiv` API (`2026-12-12T23:23:00Z`):** `id_list=2610.17100` confirms latest version remains `2610.17100v2` (`updated=2026-11-08T01:41:47Z`).
5. **Live `isitsolved.com` Query (`23:22Z`):** `2610.17100` -> `0` hits; `RSBF` -> `1` unrelated report (`c27bc2090043`, balanced 11-var nonlinearity).
6. **Fresh Web Search (`google_search`, `23:22Z`):** `"2610.17100" "even degree" OR "C(F_{d,n})" 2026` -> only `2610.17100` and companion sensitivity paper `2610.17006v2`; zero prior resolutions of `C(F_{d,n})`.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#81) noted 2 non-blocking polish/test-harness notes; proof and theorem statements are exact and verified across all `258,048` inputs for `d=4, n=12..17`, `2,244` adversarial/random cases `d=4..14`, and `168` LB witnesses `d=4..16`.

## Coverage Gaps (unchanged from Gate 2)
- `GuillaumeBAUD-coder/open-math-agents` returned HTTP `422` on GitHub issue search (not searchable via that endpoint).
- Direct X/Twitter posts, paywalled venues, and unpublished preprints are outside bounded coverage.
