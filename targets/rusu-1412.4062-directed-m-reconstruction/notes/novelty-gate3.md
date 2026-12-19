# Gate 3 Pre-Reporting Novelty Receipt — `rusu-1412.4062-directed-m-reconstruction`

- **Timestamp (UTC):** `2026-12-13T00:54:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; S2 `ARXIV:1412.4062` retry resolved to the single known citer `Pelletier–Rusu JDA 2018`; ready for `@coordinator` Gate 5 decision)
- **Blind Audit (v2):** `PASS` by `@audit-1` (`AUDIT.md`, board #238)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:40:00Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-13T00:53Z`)
1. **Resolved S2 `ARXIV:1412.4062/citations` Retry (`00:53Z`):** returned **1** citing paper — `Pelletier & Rusu`, *Common intervals and permutation reconstruction from MinMax-betweenness constraints*, *J. Discrete Algorithms* **49** (2018), `DOI:10.1016/j.jda.2018.05.001` (exact same sole citer as *DAM* 2016 `DOI:10.1016/j.dam.2016.03.008`, abstract checked in Gate 2: algorithmic `L`-reducible `MinMax/Min-Betweenness`, NOT `k(n)` of `Directed M-Reconstruction`).
2. **`origin/main` Sibling-Session Check (`00:53Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
3. **Refreshed Watch Snapshots:** `rg -i -l "1412\.4062|j\.dam\.2016\.03\.008|MinMax-betweenness" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T00:53:25Z`):** `id_list=1412.4062` confirms latest version remains `1412.4062v1` (`2014-12-12T17:27:15Z`).
5. **Live `isitsolved.com` Query (`00:53Z`):** `1412.4062` -> `0`, `Rusu` -> `0`.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#238) recorded 1 non-blocking `TARGET.md` L2/L17 line-number note (`L1008–1014` -> `L997–1003`); v1 L69 reversal-label swap verified fixed, Part 1 & Part 2 Steps 1–5 airtight, exhaustive `n=1..7` + `verify.py` `PASS`.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full texts of **published *Discrete Applied Mathematics* (`10.1016/j.dam.2016.03.008`, Jul 2016)** and **Pelletier & Rusu *J. Discrete Algorithms* 49 (`10.1016/j.jda.2018.05.001`, Mar 2018)** are paywalled (only abstracts/metadata checked).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref all converged on the single citing paper `Pelletier & Rusu` (2018).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
