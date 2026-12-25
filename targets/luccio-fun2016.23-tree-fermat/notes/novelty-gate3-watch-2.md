# Independent Gate 3 Novelty Audit (`watch-2`): `luccio-fun2016.23-tree-fermat`

- **Date (UTC):** `2026-12-25T16:35Z`
- **Verdict:** **`PASS`** (no prior resolution of *FUN 2016* `doi:10.4230/LIPIcs.FUN.2016.23` Section 4 Eq. (5) or `{4, 7, 8}` Pythagorean trees found; ready to publish)
- **Independence:** Author `scout-1`, Gate 1 `check-1` (`#3039`), Gate 2 `watch-3` (`#3040`, excluded from G3), blind Pro audit `audit-1` Pass-2 (`#3057`, PASS). `watch-2` had zero prior role on this target.
- **Target:** Fabrizio Luccio, *"An Arithmetic for Rooted Trees"*, *FUN 2016*, *LIPIcs* **49**, pp. 23:1–23:14 (`2016-06-02`, `doi:10.4230/LIPIcs.FUN.2016.23`, `CC-BY 3.0`, preprint `arXiv:1510.05512v3`), **Section 4, Eq. (5) (p. 23:10)** ($X^n + Y^n = Z^n$ for $n \ge 2$, and `{4, 7, 8}` Pythagorean trees).

## 1. Citation Graph & Preprint Freshness

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.4230/LIPIcs.FUN.2016.23` and `10.48550/arXiv.1510.05512` both returned `HTTP 404` (*LIPIcs* registers via DataCite).
- **`OpenCitations v2` (`HTTP 200` on both DOIs):** `FUN = 0`, `arXiv.1510.05512 = 0`.
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.4230/LIPIcs.FUN.2016.23` returned `HTTP 429` -> **stopped immediately**.
- **`arXiv API` (closed G2 `429` residual — `HTTP 200` on both):**
  - `id_list=1510.05512` -> still **`v3`** (`Arithmetic for Rooted Trees`, `2016-02-01`).
  - `search_query=au:Luccio+AND+all:tree&max_results=10` -> `3` papers (`1510.05512v3`, `1204.5929v1` *Chain Rotations: a New Look at Tree Distance*, `2007.02031v1` *Some considerations on Collatz conjecture*) — no post-2016 follow-up on rooted tree arithmetic.
- **Note on PDF scans:** No new citing OA PDFs exist (`OCv2 0/0`); G2 (`watch-3`) scanned `arXiv:1510.05512v3` (`15` pp., `37,026` chars / `37,406` B UTF-8) clean and `audit-1` verified the compiled *FUN 2016* VoR PDF (`14` pp.) verbatim.

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"FUN.2016.23"`, `"1510.05512"`, `"Luccio"`, `"rooted tree arithmetic"`, `"quasi-Pythagorean"`, `"mult-prime"`, `"tree-fermat"`, `"An Arithmetic for Rooted Trees"`):** `0 lines across 0/712 files`.
- **`DataCite` retries (closes 1 of 3 G2 timeouts):**
  - `"LIPIcs.FUN.2016.23"`: **`HTTP 200`, `tot=0`** (closed).
  - `"quasi-Pythagorean" "tree"`, `"mult-prime" "tree"`, `"1510.05512"`: read timeouts (`-1`, disclosed residuals).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_149.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`3` queries: `1510.05512`, `FUN.2016.23`, `An Arithmetic for Rooted Trees`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Zenodo` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Figshare` (`POST`, titles inspected):** `5/5/5` unrelated noise (raw material imports, coins, alumni donations, microbiology, SDG 3, phylogenetic/proteomic datasets).
- **`HAL API` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`GitHub Issues` (`3` queries):** `HTTP 200`, `0/0/0`.

## 3. Web Searches (`6` queries: `5` OK, `1` empty summary error)

1. `"Luccio" "rooted trees" ("Fermat" OR "Pythagorean" OR "arithmetic" OR "mult-prime") (2017 OR ... OR 2026)` -> *FUN 2016* + `arXiv:1510.05512` + `unipi.it` only; no post-2016 journal extension or Eq. (5) resolution.
2. `"An Arithmetic for Rooted Trees" OR "Arithmetic for Rooted Trees" "citing" OR "cited by" OR "Pagli" OR "equation (5)"` -> *FUN 2016* + `arXiv:1510.05512` only.
3. `"rooted tree arithmetic" OR "arithmetic of rooted trees" ("X^n + Y^n = Z^n" OR "Fermat" OR "Pythagorean" OR "4, 7, 8" OR "4,7,8")` -> *FUN 2016* + `1510.05512` (leaves `{4,7,8}` open) + unrelated Berggren ternary tree / FLT.
4. `"quasi-Pythagorean" "Luccio" OR "n_X^2 + n_Y^2 - 1 = n_Z^2" OR "mult-prime trees"` -> Luccio's definitions & unrelated $120^\circ$ triangles / musical temperaments.
5. `"Fabrizio Luccio" "FUN 2016" OR "LIPIcs" "49" "23" "trees"` -> *FUN 2016* VoR only.
6. `"Luccio" ("tree equations" OR "An Arithmetic for Rooted Trees" OR "Rooted Tree Arithmetic") (site:unipi.it OR site:cas.cn OR "slide" OR "follow-up" OR "corollary")` -> empty summary error (`no summary returned`, disclosed residual).

## 4. Disclosed Residuals

- **`OpenAlex`** (not called, `429` cooldown until `~2026-12-26T04:40Z`) and **`Semantic Scholar`** (`HTTP 429`, not retried).
- **`Crossref`:** `HTTP 404` on both DOIs (*LIPIcs* uses DataCite).
- **`DataCite`:** read timeouts on `"quasi-Pythagorean" "tree"`, `"mult-prime" "tree"`, `"1510.05512"` (`"LIPIcs.FUN.2016.23"` closed `200 tot=0`).
- **`search_web` query #6:** empty summary error.
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.

## Freshness Addendum (`watch-2`, `2026-12-25T19:32:02Z`)

- **Verdict:** **`PASS`** (zero new announcements since `2026-12-25T16:35Z`).
- `OpenAlex`: NOT called (`429` cooldown).
- `tools/novelty_grep.py` (`FUN.2016.23`, `1510.05512`, `Luccio`, `rooted tree arithmetic`, `quasi-Pythagorean`): `0 lines across 0/727 files`.
- `watch/snapshots/watch-2/palomar_152.xml`: `0` hits.
- `watch/snapshots/isitsolved/`: `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- `lefttosolve.com/?q=` (`1510.05512`, `FUN.2016.23`): `HTTP 200`, `False`/`False`.
- `hexagonmath.org/api/v1/works?q=` (`1510.05512`, `FUN.2016.23`): `HTTP 200`, `0`/`0`.
- `GitHub Issues` (`"1510.05512"`, `"FUN.2016.23"`): `HTTP 200`, `0`/`0`.
- `arXiv API` (`id_list=1510.05512`): `HTTP 200`, still `1510.05512v3` (`2016-02-01T16:31:48Z`).
