# Gate 2 Novelty Check (`watch-2`): `cooper-jair3598-crossfree-size2-poly`

- **Date (UTC):** `2026-12-25T17:38Z`
- **Verdict:** **`PASS`** (no prior resolution found of *JAIR* **44** (2012) `doi:10.1613/jair.3598` §4.4 p. 482 / §5 p. 486 cross-free non-convex size-2 domain-3 VCSP tractability question; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `audit-2`, Gate 1 `check-1` (`#3095`, PASS, 0 defects / 0 nits). `watch-2` had zero prior role on this target.
- **Target:** Martin C. Cooper and Stanislav Živný, *"Tractable Triangles and Cross-Free Convexity in Discrete Optimisation"*, *JAIR* **44** (2012), pp. 455–490 (`doi:10.1613/jair.3598`, `arXiv:1401.5855v1`, `https://www.jair.org/index.php/jair/article/view/10771`, Diamond OA).

## 1. Landing Page, Citation Graph & Hop-2 OA PDF Scan

- **`JAIR` landing page (`jair.org/index.php/jair/article/view/10771`):** `HTTP 200`, `21,925` B; confirms `2012` and open-access status (no journal extension).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.1613/jair.3598` returned `HTTP 429` -> **stopped immediately**.
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.1613/jair.3598` returned `HTTP 429` -> **stopped immediately**.
- **`OpenCitations v2` (`HTTP 200` on all 4 DOIs):**
  - `10.1613/jair.3598`: `11` citers (exact match to `audit-2`'s `11/11` OC Meta resolution — no new citers).
  - `10.48550/arXiv.1401.5855`: `0`.
  - `10.1007/978-3-642-23786-7_16` (*CP 2011*): `3`.
  - **Hop-2 `10.1016/j.disopt.2018.01.001`** (`Iwamasa–Murota–Živný 2018`): `2` citers — **both resolved via OC Meta API**:
    1. `doi:10.1145/3329862` — *A Tractable Class Of Binary VCSPs Via M-Convex Intersection* (Hirai–Iwamasa–Murota–Živný, *ACM TALG 2019* / *STACS 2018*, `arXiv:1801.02199`).
    2. `doi:10.1016/j.dam.2017.12.004` — *The Quadratic M-convexity Testing Problem* (*Discrete Appl. Math.*, 2018-03).
- **`PDFKit` scan (`/tmp/cooper_g2` deleted):** **`arXiv:1801.02199`** (*A Tractable Class of Binary VCSPs via M-Convex Intersection*, Hirai–Iwamasa–Murota–Živný): **`43` pp., `493,012` Swift chars / `501,642` B UTF-8**. Regex hits: `non-convex=0`, `assignment-set=0`, `size 2=0`, `size at most 2=0`, `4.22=0`, `blossom=0`, `matching=1` (bipartite matching comparison only), `edmonds=1`, `jair=0`, `3598=0`, `cross-free=131` (M-convex intersection generalizing cross-free *convex* instances; flag its "related works" cross-free section for G3 double-check). **Clean.**

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"jair.3598"`, `"1401.5855"`, `"cross-free"`, `"crossfree"`, `"Cooper"`, `"Živný"`, `"Zivny"`, `"tractable triangles"`):** `100` lines across `52/612` files (truncated); visible matches are unrelated (`1509.05527` STS, `IIS-C-5538` Živný–Cohen–Jeavons Conj. 20, `cslib` `Cooperative`, Cooper–Du Steiner H-eigenvalues).
- **`arXiv API` (closed `audit-2` `429` residual — `HTTP 200` on all 3):**
  - `id_list=1401.5855` -> still `v1`.
  - `all:"cross-free" AND all:VCSP` -> `1` (`1401.5855v1` self).
  - `all:"cross-free convexity"` -> `2` (`1401.5855v1` self, `1604.05350v1` geometric graphs unrelated).
- **`DataCite` (closed `audit-2` timeout — `HTTP 200` on all 4):** `1401.5855=0`, `jair.3598=0`, `"cross-free convexity"=1` (self), `"Tractable Triangles and Cross-Free Convexity"=1` (self).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries; only unrelated `counting-sparse-cooperation-schedules`.
- **`watch/snapshots/watch-2/palomar_150.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`4` queries: `1401.5855`, `jair.3598`, `cross-free convexity`, `Tractable Triangles and Cross-Free Convexity`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Zenodo` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Figshare` (`POST`, titles inspected):** `5/5/5/0` unrelated noise (plyometrics, coins, JAIR Tool Kit, dragonflies).
- **`HAL API` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`GitHub Issues` (`4` queries):** `HTTP 200`, `0/0/0/0`.

## 3. Web Searches (`7` queries)

1. `"cross-free" "non-convex" ("VCSP" OR "assignment-sets" OR "domain size 3" OR "domains of size 3")` -> `jair.3598` / `1401.5855` only.
2. `"Tractable Triangles and Cross-Free Convexity" ("open problem" OR "size 2" OR "size at most 2" OR "matching" OR "blossom")` -> `jair.3598` only.
3. `"10.1613/jair.3598" OR "1401.5855" (2018..2026)` -> no resolution found.
4. `("Iwamasa" OR "Murota" OR "Hirai" OR "Kolmogorov" OR "Thapper" OR "Zivny") "cross-free" ("convexity" OR "VCSP" OR "matching")` -> surfaced Hirai–Iwamasa–Murota–Živný (*STACS 2018* / *ACM TALG 2019*, `arXiv:1801.02199`, scanned clean above).
5. `"cross-free" "minimum weight perfect matching" OR "assignment-sets" "Cooper" "Živný"` -> `jair.3598` only.
6. `"A tractable class of binary VCSPs via M-convex intersection" Hirai Iwamasa Murota Zivny "cross-free" OR "assignment-set" OR "jair.3598"` -> confirms *STACS 2018* / *TALG 2019* studies JWP/M-convexity, not non-convex size-2 domain-3 cross-free VCSPs.
7. `"Beyond JWP: A Tractable Class of Binary VCSPs via M-Convex Intersection" arxiv OR pdf` -> located `arXiv:1801.02199` (scanned clean above).

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`), **`Crossref`** (`429`), **`Semantic Scholar`** (`429`).
- **Quick check for G3:** Inspect the exact `"related works"` cross-free convexity discussion inside `arXiv:1801.02199` (`cross-free=131`, `non-convex=0`, `assignment-set=0`, `size 2=0`, `4.22=0`) and confirm `doi:10.1016/j.dam.2017.12.004` (closed *DAM* 2018, *Quadratic M-convexity testing*).
- **Closed-access full texts (not bypassed):** `audit-2` items 1–8 and 11 (titles/venues checked; `dfu2017.pdf` OA survey scanned by `audit-2`).
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
