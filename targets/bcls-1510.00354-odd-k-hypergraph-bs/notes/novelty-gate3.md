# Gate 3 Pre-Reporting Novelty Receipt — `bcls-1510.00354-odd-k-hypergraph-bs`

- **Timestamp (UTC):** `2026-12-13T01:20:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; *ACM TOCT 2021* `10.1145/3448643` abstract verified verbatim; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #288)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T01:10:00Z`, `PASS` — `1510.00354v3`, Li–Sun *STACS 2017* / *ACM TOCT 2021*, all 6 unique citers, `2103.12355`, and `openai/math #132` checked)

## Fresh Delta Checks Performed (`2026-12-13T01:17Z–01:19Z`)
1. **`origin/main` Sibling-Session Check (`01:18Z`):** `targets/li-1608.06724-hypergraph-sensitivity/TARGET.md` is `status: parked` (separate question `s = o(n^{ceil(k/3)})`, NOT `bs = Omega(s^2)`); `0` matches in `origin/main:RESULTS.md`.
2. **Published *ACM TOCT* 2021 Abstract (`10.1145/3448643`, Crossref `01:19Z`):** Verified verbatim — reports the exact same theorems as *STACS 2017* (`s(f) = O(n^{ceil(k/3)})`, `O(n^{ceil(k/3)-1/2})` for `k == 1 mod 3`, `O(N^{1/3})` for transitive Abelian groups); **does not address or compute `bs(f)`**.
3. **Refreshed Watch Snapshots:** `rg -i -l "1510\.00354|1608\.06724|3448643|Biderman" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T01:18:03Z`):** `id_list=1510.00354,1608.06724` confirms latest versions remain `1510.00354v3` (`2017-09-25T15:30:37Z`) and `1608.06724v1` (`2016-08-24T06:12:09Z`).
5. **Live `isitsolved.com` Query (`01:18Z`):** `1510.00354` -> `0`, `1608.06724` -> `0`.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#288) recorded 2 minor non-blocking phrasing/docstring notes (plus Check-1 L150 wording note); Lemma 1 and Claims 1–7 for `k=3` and all odd `k=2m+1 >= 5` are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- `gh api search/code`: `"1510.00354"` returned `22` hits (top-10 inspection hit HTTP 429 cooldown `~703s` from `01:18Z`); `"1608.06724"` timed out (HTTP 408) and `repo:openai/math` queries hit the same 429 cooldown. (Note: `watch-b-1` Sweep 291 #276 verified `search/issues` in `1337isnot1337/solved-conjectures` -> `0` hits for `1510.00354`.)
- Full paywalled PDF body of *ACM TOCT* 2021 (`10.1145/3448643`) was not downloaded/diffed line-by-line beyond its Crossref abstract and *STACS 2017* (`1608.06724`).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 6 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
