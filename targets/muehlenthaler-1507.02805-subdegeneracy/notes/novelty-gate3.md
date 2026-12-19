# Gate 3 Pre-Reporting Novelty Receipt — `muehlenthaler-1507.02805-subdegeneracy`

- **Timestamp (UTC):** `2026-12-13T00:00:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #147)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:50:45Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-12T23:59Z–2026-12-13T00:00Z`)
1. **`origin/main` Sibling-Session Check (`23:59Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 288 #124, `watch-b-2` #133, `watch-b-3` #136):** `rg -i -l "1507\.02805|subdegeneracy|subdeg\(" watch/snapshots/` -> **0 matches**.
3. **Live `isitsolved.com` Query (`23:59Z`):** `1507.02805` -> `0`, `subdegeneracy` -> `0`.
4. **Live `arXiv` API (`2026-12-12T23:59:53Z`):** `id_list=1507.02805` remains `1507.02805v1` (`2015-07-10T08:26:53Z`).
5. **Fresh Web Searches (`google_search`, `23:59Z`):**
   - `"subdegeneracy" "Kempe" 2014..2026` -> `0` results.
   - `"Connectedness of Clash-free Timetables" "Bonamy" OR "Feghali" OR "Bousquet" OR "Paulusma"` -> surfaced MDPI *Introduction to Reconfiguration* survey (`1999-4893/11/4/52`), Mühlenthaler's official publications list (`pagesperso.g-scop.grenoble-inp.fr/moritzmuhlenthaler/publications/`), and ORCID (`0000-0002-2729-127X`) — zero resolutions of `subdeg(F, G)`.
   - `"Mühlenthaler" "subdegeneracy" "algorithm" OR "heuristic" OR "optimal"` -> only `1507.02805v1` / `PATAT 2014` (`2_19.pdf`) itself.
6. **Semantic Scholar Retry (`23:59Z`):** HTTP `429` (still rate-limited on shared IP; carried forward transparently below).

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#147) recorded 1 non-blocking prose note on L88; Parts 1–3, exact min-max theorem `subdeg(F, G) = mu(F, G)`, optimality for all tie-breaks, and `O(|V|+|E|)` algorithm are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- **Semantic Scholar API returned HTTP `429`** and **OpenAlex** remained rate-limited (`Insufficient budget` on shared IP); OpenCitations returned `0` indexed citations for `doi:10.48550/arXiv.1507.02805` and Crossref indexed no journal version. Citing papers of `PATAT 2014` / `1507.02805v1` were therefore not exhaustively enumerated via API.
- **Mühlenthaler's 2015 PhD thesis / Springer monograph** (*Fairness in Academic Course Timetabling*, LNEMS `978-3-319-12799-6`), **Alexander Raß's** non-arXiv work, and German-language theses (e.g. `opus4.kobv.de`) were not inspected in full.
- Non-English papers, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
