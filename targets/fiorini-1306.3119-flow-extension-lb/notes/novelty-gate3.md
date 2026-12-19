# Gate 3 Pre-Reporting Novelty Receipt — `fiorini-1306.3119-flow-extension-lb`

- **Timestamp (UTC):** `2026-12-13T00:52:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #232)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:42:30Z`, `PASS` — *Math. Program.* 153:117–131 `DOI:10.1007/s10107-015-0862-9`, all 6 unique citers, `Network_Extensions.pdf` Oct 2026, Pashkovich 2012 thesis, Rothvoss, and `GJW16` checked)

## Fresh Delta Checks Performed (`2026-12-13T00:50Z–00:51Z`)
1. **`origin/main` Sibling-Session Check (`00:50Z`, post `3003527b`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 290 #224):** `rg -i -l "1306\.3119|s10107-015-0862-9|uncapacitated flow-based" watch/snapshots/` -> **0 matches**.
3. **Live `arXiv` API (`2026-12-13T00:51:13Z`):** `id_list=1306.3119` confirms latest version remains `1306.3119v1` (`2013-06-13T14:27:42Z`).
4. **Live `isitsolved.com` Query (`00:51Z`):** `1306.3119` -> `0`, `s10107-015-0862-9` -> `0`.
5. **Fresh Web Search (`google_search`, `00:50Z`):** `"1306.3119" "uncapacitated" 2026` -> only Pashkovich's DBLP bibliography (no follow-up resolving §5(iii)).

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#232) recorded 2 minor non-blocking phrasing/docstring notes; Lemmas 1–2, Claims 1–2, exact LPS Ramanujan `X^{4093,q}` construction (`d_q = 4092n+1`, size `>= (1/2)(e^{d_q/615000}-1) = 2^{Omega(d_q)}`), and pure-integer Stirling-free checks all PASS.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full text of the **published *Math. Program.* 153:117–131 (2015)** (`10.1007/s10107-015-0862-9`, vs `arXiv:1306.3119v1` checked verbatim) and **Buchheim–Merkert (2025/2026)** body (`10.1007/s10107-025-02263-8`) were not read in full (paywalled Springer).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 6 unique citing works (Crossref reports `7`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
