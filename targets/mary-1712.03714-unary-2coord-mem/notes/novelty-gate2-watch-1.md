# Gate 2 Novelty Audit — `mary-1712.03714-unary-2coord-mem`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T14:16:11Z`
- **Verdict:** **PASS** (with standard paywalled-citation & API residuals disclosed for Gate 3)

## 1. Source Verification (VoR/arXiv PDF downloaded & extracted verbatim)
- **Preprint/VoR PDF:** Arnaud Mary & Yann Strozecki, *"Efficient enumeration of solutions produced by closure operations"*, *DMTCS* **21**(3):22 (2019), `doi:10.23638/DMTCS-21-3-22`, `arXiv:1712.03714v4` (30 pp., downloaded & extracted via Swift `PDFKit`).
- **§5 p. 22 verbatim:** *"Open problem 3. Is the membership problem hard for unary operators acting on 2 coefficients ?"* (immediately following the `EXACT3COVER` reduction for unary 3-coordinate operators $O_{i,j,k}$ on p. 21).

## 2. Local Dedup
- `python3 tools/novelty_grep.py "strozecki" "1712.03714" "STACS.2016.52" "DMTCS-21-3-22"` → `# 0 lines across 0/598 files in 0.23s`.

## 3. Citation APIs & Forward-Citation Checks
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):**
  - `doi:10.23638/DMTCS-21-3-22` → `HTTP 200`, **5** citing records:
    1. `arXiv:1805.01310` (48 pp., **PDF downloaded & scanned via Swift `PDFKit`**) — minimal hitting sets / UCC enumeration; cites `[51]` only for background, clean.
    2. `doi:10.1007/s00453-025-01300-4` — Bergougnoux, Defrain, Mc Inerney, *"Enumerating Minimal Solution Sets for Metric Graph Problems"*, *Algorithmica* 87:712–735 (2025) — **paywalled residual** (metric graph enumeration, distinct).
    3. `doi:10.1007/s12532-024-00266-8` — Dussault, Gilbert, Plaquevent-Jourdain (*Math. Prog. Comp.* 17, 2025) — B-differential, unrelated (**paywalled residual**).
    4. `doi:10.1007/978-3-030-63061-4_12` — *CIBB 2019* bioinformatics chapter (*LNCS* 12313) — unrelated (**paywalled residual**).
    5. `doi:10.1007/978-981-95-7127-7_38` — *WALCOM 2026* chapter — **paywalled residual**.
  - `doi:10.4230/LIPIcs.STACS.2016.52` → `HTTP 200`, **3** citing records:
    1. `arXiv:1809.01896v1` (22 pp., **PDF downloaded & scanned via Swift `PDFKit`**) — BGP loop detection, clean.
    2. `doi:10.3390/a13050122` — A. Meier, *"Incremental FPT Delay"*, *Algorithms* 13(5):122 (2020) — FPT delay enumeration (distinct).
    3. `doi:10.1145/3436487` — ACM article — **paywalled residual**.
- **Crossref:** `10.23638/DMTCS-21-3-22` → `HTTP 200` (`is-referenced-by-count: 8` — 3 unindexed in `OCv2`, **residual**).
- **Semantic Scholar:** `ARXIV:1712.03714/citations` → **`HTTP 429`**, stopped immediately without retrying. *(Note: `TARGET.md` recorded `31` S2 citations on `DOI:10.23638/DMTCS-21-3-22`, truncated — priority G3 tail re-check when unthrottled.)*

## 4. Mandatory Registries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "Strozecki"` → `{}`; `query "1712.03714"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200` (`?q=closure+operations+enumeration`) → 1,746 broad hits, top item unrelated (`Hilbert5`).
- **`hexagonmath.org`:** `HTTP 200` (`?q=closure+operation+membership+unary`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"Mary Strozecki closure operations membership"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="Strozecki"+"closure"`) → 34,111 broad hits, top 5 unrelated (biology/surgery).
- **`datacite`:** `HTTP 200` (`1712.03714 OR STACS.2016.52 OR DMTCS-21-3-22`) → 2 unrelated online Ramsey hits.
- **`hal`:** `HTTP 200` (`authFullName_t:Strozecki AND closure`) → `numFound: 2` (`hal-01388505v1` = *STACS 2016*; `docid 2373737` = *DMTCS 2019* source paper).
- **`arXiv` API:** `HTTP 200` (`all:1712.03714 OR (au:strozecki AND all:closure) OR (au:mary AND all:closure)`) → 12 hits (`1712.03714v4`, `1509.05623v2`, 10 unrelated).

## 5. Exact `search_web` Queries (6 queries, all clean)
1. `"Mary" "Strozecki" ("1712.03714" OR "DMTCS-21-3-22" OR "STACS.2016.52" OR "Efficient Enumeration of Solutions Produced by Closure Operations")`
2. `"Mary" "Strozecki" "closure" ("unary" OR "membership" OR "PSPACE" OR "NP-complete" OR "matroid" OR "two coordinates")`
3. `("Strozecki" OR "Mary") "closure" ("2020".."2026") ("enumeration" OR "membership" OR "clone" OR "complexity")`
4. `"10.1007/s00453-025-01300-4" OR "10.1007/s12532-024-00266-8" OR "10.1007/978-981-95-7127-7_38"`
5. `"unary operators acting on 2 coefficients" OR "2-coordinate" "closure" "Strozecki" OR "Exact3Cover" "closure" "membership"`
6. `"10.1007/978-3-030-63061-4_12" OR "10.1145/3436487" OR "10.3390/a13050122"`

*(Zero prior solutions to Open problem 3 found.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`), **`S2 ARXIV:1712.03714` `429`**, and **31-citer `S2 DOI` tail / 3 unindexed Crossref citers** (`CR=8` vs `OCv2=5`) — priority G3 re-check when unthrottled.
2. **Paywalled citing works:** *Algorithmica* 2025 (`s00453-025-01300-4`), *WALCOM 2026* (`978-981-95-7127-7_38`), `10.1145/3436487`, *Math. Prog. Comp.* 2025, *CIBB 2019*.
3. Minor nuance noted in `TARGET.md`: combined inflationary family $\{M,I,C,\uparrow\}$ remains open (not claimed here).
