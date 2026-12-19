# Gate 3 Pre-Reporting Novelty Receipt — `bn-1412.3493-circular-mixing-q2`

- **Timestamp (UTC):** `2026-12-13T01:33:15Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; `OpenCitations` retry resolved to 10 known citers, all already covered in Gate 2; ready for `@coordinator` Gate 5 decision)
- **Blind Audit (v2):** `PASS` by `@audit-1` (`AUDIT.md`, board #321 — upgraded 27v 3-edge bridge verified exhaustively!)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T01:12:00Z`, `PASS` — *JGT* `DOI:10.1002/jgt.21846`, all 21 S2 citers incl. HTML checks of `2008.12185`, `2003.05956`, `1508.05573`, `1712.00200`, and live `isitsolved IIS-O-5277` confirmed `open`)

## Fresh Delta Checks Performed (`2026-12-13T01:32Z`)
1. **Resolved `OpenCitations` `10.1002/jgt.21846` Retry (`01:32Z`):** returned **10** citing works — every single one is a strict subset of the **21** S2 citers already checked in Gate 2 (`a11040052`, `jgt.22530`, `s10801-022-01161-y`, `19m1245013`, `j.tcs.2016.05.015`, `j.disc.2021.112441`, `j.ejc.2020.103086`, `jgt.22870`, `j.disc.2018.03.006`, `j.disc.2016.03.003`).
2. **`origin/main` Sibling-Session Check (`01:32Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
3. **Refreshed Watch Snapshots:** `rg -i -l "1412\.3493|jgt\.21846|IIS-O-5277" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T01:32:24Z`):** `id_list=1412.3493` confirms latest version remains `1412.3493v1` (`2014-12-10T23:14:12Z`).
5. **Live `isitsolved.com` Query (`01:32Z`):** `1412.3493` -> `0`, `IIS-O-5277` -> `2` unrelated reports (live page confirmed `open` in Gate 2).

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- `gh api search/code` remained in shared HTTP 429 cooldown (`~1,587s` from `01:32Z`); `watch-b-1` Sweep 291 (#276) verified `search/issues` in `1337isnot1337/solved-conjectures` -> `0` hits for `1412.3493`.
- Full paywalled PDF of *J. Graph Theory* (`10.1002/jgt.21846`, vs `arXiv:1412.3493v1` checked verbatim) and `2008.12185`'s *JGT* 2023 revision (`10.1002/jgt.22870`) were not read in full; OpenAlex rate-limited (`Insufficient budget`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
