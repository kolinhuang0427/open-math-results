# Gate 2 Novelty Check (`watch-2`): `hoshino-jair3388-bttp-n3-max-trips`

- **Date (UTC):** `2026-12-25T20:35Z`
- **Verdict:** **`PASS`** (no prior proof found of $f(3) = 27$ or Problem 5 for $n = 3$ in Hoshino & Kawarabayashi, *JAIR* **42** (2011) `doi:10.1613/jair.3388`; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `scout-1`, Gate 1 `check-1` (`#3144`, PASS, 0 defects / 0 nits). `watch-2` had zero prior role on this target.
- **Target:** Richard Hoshino and Ken-ichi Kawarabayashi, *"Scheduling Bipartite Tournaments to Minimize Total Travel Distance"*, *JAIR* **42** (2011), pp. 91–124 (`doi:10.1613/jair.3388`, `arXiv:1401.3909v1`, `https://www.jair.org/index.php/jair/article/view/10723`, Diamond OA), Section 6 p. 117 / Problem 5 ($n = 3$).

## 1. Landing Page, Citation Graph & OA PDF Scan

- **`JAIR` landing page (`jair.org/index.php/jair/article/view/10723`):** `HTTP 200`, `21,937` B; confirms `2011` and open-access status (`AI Access Foundation`; no journal extension).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.1613/jair.3388` returned `HTTP 429` -> **stopped immediately**.
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.1613/jair.3388` returned `HTTP 429` -> **stopped immediately**.
- **`OpenCitations v2` (`HTTP 200` on both DOIs):** `10.1613/jair.3388 = 0`, `10.48550/arXiv.1401.3909 = 0`.
- **`arXiv API` (`HTTP 200` on all 4):**
  - `au:Hoshino AND all:tournament`: `2` (`1401.3909v1` self, `1401.6049v1` TTP linear distance relaxation).
  - `all:BTTP AND all:tournament`: `2` (`1401.3909v1`, **`2505.06828v1`**).
  - `all:"bipartite traveling tournament"`: `2` (`2505.06828v1`, `1401.3909v1`).
  - `all:"Scheduling Bipartite Tournaments"`: `1` (`1401.3909v1` self).
- **`PDFKit` scan (`/tmp/hosh_g2` deleted):** **`arXiv:2505.06828v1`** (*An Improved Algorithm for a Bipartite Traveling Tournament in Interleague Sports Scheduling*, May 2025): **`24` pp., `69,497` Swift chars / `71,734` B UTF-8**. `0` hits on `f(3)`, `f(n)`, `problem 5`, `jair`, `3388`, `1401.3909` (`27`/`28` hits are NBA team indices/refs; focuses on approximation algorithms for $n \equiv 1, 2 \pmod 3$). **Clean.**

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"jair.3388"`, `"Hoshino"`, `"BTTP"`, `"bipartite tournament"`, `"bipartite traveling tournament"`, `"Scheduling Bipartite Tournaments"`, `"27 trips"`, `"28 trips"`):** `39` lines across `22/732` files — all unrelated (Masahiro Hoshino, `HX 2612.07616` hull sets of bipartite tournaments). *(Initial run also passed `"27"`/`"trip"` which truncated on unrelated noise; re-run cleanly without them.)*
- **`DataCite` (`HTTP 200` on all 4):** `jair.3388=0`, `BTTP=20` (biology noise), `"bipartite traveling tournament"=2` (`2505.06828v1` scanned clean + `1401.3909v1` self), `"Scheduling Bipartite Tournaments"=1` (self).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `538` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_153.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`5` queries: `jair.3388`, `1401.3909`, `BTTP`, `bipartite traveling tournament`, `Scheduling Bipartite Tournaments`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`5` queries):** `HTTP 200`, all `0`.
- **`Zenodo` (`5` queries):** `HTTP 200`, all `0`.
- **`Figshare` (`POST`, titles inspected):** `jair.3388` `n=5` noise, `BTTP` `n=5` chemistry/biology noise, other `2` = `0`.
- **`HAL API` (`4` queries):** `HTTP 200`, all `0`.
- **`GitHub Issues`:** `"jair.3388"` `0`, `"1401.3909"` `0`, `"bipartite traveling tournament"` `0`, `"Scheduling Bipartite Tournaments"` `0`, `"BTTP" "tournament"` `0` (`"BTTP"` alone = `81` noise; `"BTTP" "27 trips"` ignored because GitHub dropped `"BTTP"`).

## 3. Web Searches (`6` queries)

1. `"Scheduling Bipartite Tournaments to Minimize Total Travel Distance" OR "10.1613/jair.3388"` -> *JAIR* 2011 / `arXiv:1401.3909` only.
2. `"bipartite traveling tournament" ("f(3)" OR "27 trips" OR "28 trips" OR "Problem 5" OR "maximum number of trips")` -> *JAIR* 2011 Problem 5 statement only; no solution found.
3. `"Hoshino" "Kawarabayashi" "bipartite" "tournament" (2012..2026)` -> *JAIR* 2011 only.
4. `"bipartite traveling tournament" "minimum" OR "maximum" "trips" "n=3" OR "n = 3"` -> cites Hoshino–Kawarabayashi's 24–32 trip range; no proof of $f(3) = 27$.
5. `"Hoshino" "Kawarabayashi" "traveling tournament" ("total travel distance" OR "30720" OR "136")` -> *JAIR* 2011 only.
6. `site:icaps-conference.org "bipartite" "trips" "24" "32" "Hoshino"` -> Hoshino–Kawarabayashi ICAPS 2011 COPLAS workshop paper (precursor to *JAIR* 2011).

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`), **`Crossref`** (`429`), **`Semantic Scholar`** (`429`).
- **Precursor / sports-scheduling papers:** Check `arXiv:1401.6049v1` (Hoshino–Kawarabayashi TTP linear distance relaxation) and any non-arXiv BTTP citations (`[17, 18, 28, 30, 19, 32, 36]` cited in `arXiv:2505.06828v1`) if `S2`/`CR` recover in Gate 3.
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
