# Independent Gate 3 Novelty Audit (`watch-2`): `karhumaki-dmtcs517-prim-not-min-tiler`

- **Date (UTC):** `2026-12-25T16:18Z`
- **Verdict:** **`PASS`** (no prior resolution of *DMTCS* **12:2** (2010) Section 7 Question 3 found; ready to publish)
- **Independence:** Author `audit-3`, Gate 1 `check-1`, Gate 2 `watch-3` (`#3007`, excluded from G3), Pass-1 blind Pro audit `audit-1` (`#3018`, PASS). `watch-2` had zero prior role on this target.
- **Target:** Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, *"Tiling Periodicity"*, *DMTCS* **12:2** (2010), 237–248 (`doi:10.46298/dmtcs.517`, `hal-00990466v1`; *CPM 2007* precursor `doi:10.1007/978-3-540-73437-6_30`), **Section 7, Question 3 (p. 248)** (*"Is it true that all primitive tiling periods are minimal-size tiling periods?"*).

## 1. Citation Graph & Hop-2 Inspection

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.46298/dmtcs.517` returned `HTTP 429` -> **stopped immediately** (G2 `#3007` had `CR 200`: `DMTCS=0`, `CPM07=1`, `update_to=None`).
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.46298/dmtcs.517` returned `HTTP 429` -> **stopped immediately** (G2 `#3007` had `S2 DOI 200`: `7/7` citers, `CPM07=404`).
- **`OpenCitations v2` (`HTTP 200` on all 4 DOIs):**
  - `10.46298/dmtcs.517`: `2` citers (`doi:10.4213/rm9315`, `doi:10.1137/1.9781611973730.36` [*SODA 2015*]).
  - `10.1007/978-3-540-73437-6_30` (*CPM 2007*): same `2` citers.
  - **Hop-2 `rm9315` (`10.4213/rm9315`):** `6` citers — **`6/6` resolved via OC Meta API**, `keyword_hits=0`.
  - **Hop-2 `SODA 2015` (`10.1137/1.9781611973730.36`):** `50` citers — **`44/50` resolved via OC Meta API**, `keyword_hits=0` (`6` unresolved via OC Meta disclosed below).
- **`PDFKit` scan (`/tmp/karh_g3` deleted):**
  - `arXiv:0903.5316v1` (`rm9315`, Muchnik–Pritykin–Semenov 2009, *Sequences close to periodic*): `76` pp., `19,532` Swift chars / `22,469` B UTF-8 — `0` hits for `karhum`/`lifshits`/`tiler`/`tiling period`/`primitive`/`abbabbb`/`question 3`/`minimal`. **Caveat:** sparse Cyrillic-encoding text extraction (`~257` chars/page); predates *DMTCS* 2010. Combined with G2's `2` full-text English scans (`arXiv:2303.06717` `22` pp., `arXiv:1311.6235` `42` pp. = `240,019` chars): `3` PDFs / `140` pp. (`2` full-text English = `64` pp.).

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"dmtcs.517"`, `"hal-00990466"`, `"Tiling Periodicity"`, `"primitive tiling period"`, `"abbabbbabbabbb"`, `"Karhumäki"`, `"Lifshits"`, `"TILERS(w)"`):** `12` lines across `3/711` files — all unrelated Karhumäki papers in `watch/snapshots/watch-1/cslib_atom_*.xml` (Choffrut–Karhumäki, Harju–Karhumäki) and `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (Hromkovič–Seibert–Karhumäki, Harju–Karhumäki, Ibarra–Karhumäki–Okhotin).
- **`DataCite` retry (closes 1 of 2 G2 timeouts):**
  - `"primitive tiling period"`: **`HTTP 200`, `tot=0`** (closed).
  - `"10.46298/dmtcs.517"`: `HTTP 200`, `tot=0`.
  - `"abbabbbabbabbb"`: `HTTP 200`, `tot=0`.
  - `"hal-00990466"`: read timeout (`-1`, disclosed residual).
- **`arXiv API` (`5/5` `HTTP 200`, after adding `search_query=` prefix; initial `4` omitted prefix returning `400`):** `babenko13=0`, `kociumaka12=0`, `tiling_period_word=0`, `abbabbb=0`, `karhumaki_til=0`; `id_list=0903.5316` -> `0903.5316v1`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_148.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`3` queries):** `HTTP 200`, `has_kw=False` for `dmtcs.517`, `hal-00990466`, `primitive tiling period`.
- **`hexagonmath.org/api/v1/works?q=` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Zenodo` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Figshare` (`POST`, titles inspected):** `dmtcs.517` (`n=5` unrelated Ishihara/magnitude images), `hal-00990466` (`0`), `primitive tiling period` (`n=3` unrelated self-assembly/parallelism/cohomology of tiling spaces).
- **`HAL API` (`3` queries):** `dmtcs.517` (`1`: self `hal-00990466`), `hal-00990466` (`1`: self `hal-00990466`), `primitive tiling period` (`0`).
- **`GitHub Issues` (`3` queries):** `HTTP 200`, `0/0/0`.

## 3. Web Searches (`7` queries, checking closed citers & closing G2 empty query #2)

1. `"Tiling Periodicity" "Karhumäki" OR "Karhumaki" "Lifshits" "Rytter" "primitive" "minimal"` -> summarizes KLR 2010 definitions & $O(n \log n \log \log n)$ minimal-tiler algorithm; no Q3 resolution.
2. `"On Minimal and Maximal Suffixes of a Substring" Babenko Kolesnichenko Starikovskaya "tiling" OR "primitive"` -> substring minimal/maximal suffix data structures (CPM 2013 / TCS); classical primitive roots only, unrelated to tiling periods.
3. `"Efficient Data Structures for the Factor Periodicity Problem" Kociumaka Radoszewski Rytter Waleń "tiling" OR "primitive"` -> factor periodicity queries (SPIRE 2012), precursor to `arXiv:1311.6235`; unrelated to Q3.
4. `"Open Problems on Partial Words" Blanchet-Sadri "tiling period" OR "primitive" "minimal"` -> Springer 2008 survey on partial words (predates *DMTCS* 2010); no Q3 counterexample.
5. `"abbabbbabbabbb" OR "Tiling Periodicity" "counterexample" "42" OR "Question 3"` -> no hit matching $w_3$ or a length-42 counterexample (unrelated Greenfeld–Tao Periodic Tiling Conjecture).
6. `"Tiling Periodicity" "Karhumäki" "Lifshits" "Rytter" "Question 3" OR "all primitive tiling periods"` (closes G2 query #2) -> summarizes KLR 2010 §1 questions (no resolution of §7 Q3).
7. `"Remarks on Two Nonstandard Versions of Periodicity in Words" "Blanchet-Sadri" "tiling" OR "non-minimal" OR "counterexample"` -> *IJFCS* **19**(6):1439–1448 (2008, predates *DMTCS* 2010); extends full tilings to partial tilings for partial words with holes & studies quasiperiodic words; no resolution of Q3.

## 4. Disclosed Residuals

- **`OpenAlex`, `Crossref`, `Semantic Scholar`:** `HTTP 429` (not retried; G2 `#3007` had `CR 200` & `S2 DOI 200 7/7`).
- **`DataCite`:** `"hal-00990466"` timed out again (`-1`); `"primitive tiling period"` closed (`200 tot=0`).
- **Hop-2 `OC Meta`:** `6/50` `SODA 2015` citers unresolved via OC Meta API (`44/50` checked clean, plus `6/6` `rm9315` clean).
- **`arXiv:0903.5316v1` (`rm9315`):** `PDFKit` extracted sparse text (`19,532` chars across `76` pp., Cyrillic font encoding); predates *DMTCS* 2010.
- **Closed publisher full texts (not bypassed):** `BabenkoKS13`, `KociumakaRRW12`, `Blanchet-Sadri08`, `Blanchet-Sadri–Bromberg–Zipple 2008` (`libres.uncg.edu` returned `0` B in G2).
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
