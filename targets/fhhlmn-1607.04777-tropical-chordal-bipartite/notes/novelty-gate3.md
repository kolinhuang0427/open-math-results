# Gate 3 Pre-Reporting Novelty Receipt — `fhhlmn-1607.04777-tropical-chordal-bipartite`

- **Timestamp (UTC):** `2026-12-13T01:14:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; `#251` `"j.dam.2017.04.027"` GH retry resolved cleanly; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #272)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:58:40Z`, `PASS` — *DAM* 229:64–81 `DOI:10.1016/j.dam.2017.04.027`, HAL Sept 2024 `hal-01520739v1`, and all 11 unique citers checked)

## Fresh Delta Checks Performed (`2026-12-13T01:12Z–01:13Z`)
1. **Resolved `#251` GH `search/code` Retry:**
   - `"j.dam.2017.04.027"` -> `3` hits, ALL inspected: `pbellot/HALPublications/Scopus/{LRI,IRIF,LIMOS}.csv` (author-lab bibliography exports only).
   - `repo:openai/math "j.dam.2017.04.027"` -> **`0` hits**.
2. **`origin/main` Sibling-Session Check (`01:13Z`):** `0` matches in `origin/main:targets/`; `origin/main:RESULTS.md` matches for `"tropical"` are all unrelated (`arXiv:2609.23078` crystal basis, `k`-tropical matching, `ThrRes`, Newton polytope, Koiran–Portier–Rojas `p`-adic valuations — `0` matches for `1607.04777` or `Foucaud`).
3. **Refreshed Watch Snapshots (post Sweep 5 #253, `watch-b-2` #258, Sweep 291 #276):** `rg -i -l "1607\.04777|01520739|j\.dam\.2017\.04\.027|tropical-colouring|tropical-coloring" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T01:13:07Z`):** `id_list=1607.04777` confirms latest version remains `1607.04777v2` (`2018-01-30T07:04:11Z`).
5. **Live `isitsolved.com` Query (`01:13Z`):** `1607.04777` -> `0`, `j.dam.2017.04.027` -> `0`, `Foucaud` -> `0`.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#272) recorded 1 minor non-blocking reversed-arrow typo on L126; Lemmas 1–2, Corollary, all 4 gadgets on 31v `(H, c_H)`, `0` induced `C_{>=6}` / `0` induced `G_1`, and end-to-end `3-SAT` reduction are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full PDF bodies of **Feder & Hell (*DAM* 2020, `10.1016/j.dam.2019.11.005`)** and **OchemM17 (*IPL* 2017, `10.1016/j.ipl.2017.02.009`)** were not downloaded/read in full (note `Feder–Hell 2020` shows Bronze OA on ScienceDirect).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 11 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
