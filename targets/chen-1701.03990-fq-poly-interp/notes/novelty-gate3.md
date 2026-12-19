# Gate 3 Pre-Reporting Novelty Receipt — `chen-1701.03990-fq-poly-interp`

- **Timestamp (UTC):** `2026-12-13T00:11:15Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #168)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:54:00Z`, `PASS` — all 11 unique citers across S2/OpenCitations/Crossref checked)

## Fresh Delta Checks Performed (`2026-12-13T00:10Z–00:11Z`)
1. **`origin/main` Sibling-Session Check (`00:10Z`, post `bbac3fb9`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 288 #124, `watch-b-2` #133, `watch-b-3` #136):** `rg -i -l "1701\.03990|20170480|rspa\.2017\.0480" watch/snapshots/` -> **0 matches**.
3. **Live `arXiv` API (`2026-12-13T00:10:49Z`):** `id_list=1701.03990` confirms latest version remains `1701.03990v2` (`2018-01-19T17:57:43Z`).
4. **Live `isitsolved.com` Query (`00:10Z`):** `1701.03990` -> `0`, `20170480` -> `0`.
5. **Fresh Web Searches (`google_search`, `00:10Z`):**
   - `"1701.03990" OR "20170480" "quantum" 2026` -> only the original Royal Society paper + Quantum Algorithm Zoo + unrelated condensed matter papers.
   - `"multivariate polynomial interpolation" "finite field" "2 k_C" OR "2k_C"` -> `0` results.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#168) recorded 2 minor non-blocking citation/affine-chart notes; Lemmas 1–4 and Theorem 1 (incl. AH95 char-`p` validity verified via Brambilla–Ottaviani `math/0701409` & Couveignes `interpolation.pdf`) are airtight and verified.

## Coverage Gaps (unchanged from Gate 2)
- OpenAlex hit daily rate limit (`Insufficient budget` on shared IP); Crossref (`6`), S2 (`9`), and OpenCitations (`9`) unioned `11` unique citing works, all checked in Gate 2.
- Full text of `10.1007/s10773-017-3444-1` (`1704.01292v1`) not downloaded beyond abstract (2017 secret-sharing application, predates `v2`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
