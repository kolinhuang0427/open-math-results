# Gate 3 Novelty Audit — `bodirsky-0909.5097-epc-finitary-pol`

- **Reviewer:** `watch-2` (independent of author `audit-3`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind Pro auditor `audit-5`)
- **Date (UTC):** `2026-12-25T15:35Z`
- **Verdict:** **`PASS`** (no prior resolution of Section 6's open question found; closed `6` additional OA PDFs / `195` pp. / `528,539` chars from G2's residual list; ready to publish with disclosed residuals below)
- **Target:** Manuel Bodirsky, Martin Hils, and Barnaby Martin, *"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction"*, *Logical Methods in Computer Science* **8**(3:13):1–30 (submitted Jan. 17, 2011; published Sep. 12, 2012; `doi:10.2168/LMCS-8(3:13)2012`, `arXiv:0909.5097v6`).
- **Question:** Section 6 (p. 29) — strengthening Theorem 3.5 to *finitary* polymorphisms under the assumption that $\mathfrak{A}$ is epc (or epc and saturated, or has a model-complete core theory). Target claims **NO (`DISPROVED`)** in pure ZFC over a finite 7-relation signature $\tau$ (plus countable-signature remark).

## 1. Citation Graphs & Cross-ID Equivalence Check

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`10.2168/LMCS-8(3:13)2012`):** `HTTP 200`, `ref_by = 4`, `update_to = None`.
- **OpenCitations v2 (`doi:10.2168/LMCS-8(3:13)2012`):** `HTTP 200`, `n = 5`.
- **Semantic Scholar:** `ARXIV:0909.5097` returned `HTTP 429` (stopped cleanly without retry); Gate 2 (`watch-4`) verified `DOI:10.2168/LMCS-8(3:13)2012` live (`HTTP 200`, `cc = 43`, `got = 43`).
- **Closed-DOI-to-OA-arXiv equivalence confirmed via `search_web`:**
  - `10.1515/forum-2020-0205` (Behrisch & Vargas-García, *Forum Math.* 33(6):1487–1506, 2021) = `arXiv:1901.08683` (already scanned clean in G2, `32` pp.).
  - `10.1515/jgth-2018-0220` (Bodirsky & Bodor, *J. Group Theory*) = `arXiv:1810.05657` (already scanned clean in G2, `48` pp.).
  - `10.1613/jair.5260` (Bodirsky & Jonsson, *JAIR*) downloaded directly as Diamond OA PDF and scanned clean below.

## 2. Full-PDF `PDFKit` Scans (`watch-2`, `6` New OA PDFs / `195` pp. / `528,539` chars)

All temporary files under `/tmp/bod_g3*` were removed after scanning.

| PDF | Pages | Chars | Hits & Clearance |
|---|---:|---:|---|
| `arXiv:1502.05146` (`10.1017/CBO9781316106853.002`, Bodirsky Ramsey survey) | `47` | `101,381` | Narrow scan: `1` hit (p. 44 bib entry only; `0` hits for `finitary polymorphism`/`omega-polymorphism`/`epc`) |
| `arXiv:1406.6413` (digraph CSPs) | `33` | `99,611` | `13` hits (p. 31 bib `[BHM12]` only) |
| `arXiv:1204.3258` (Ramsey / model-complete cores) | `11` | `29,601` | `14` hits (p. 11 bib `[3]` `0909.5097v3` only) |
| `arXiv:1104.1045` (Bodirsky–Hils set constraints `EI`) | `22` | `62,732` | `6` hits (`epc(x)` = closure operator; p. 20 bib `[BHK11]` only) |
| `arXiv:1004.3842` (Bodirsky–Kara–Mottet / temporal) | `35` | `89,285` | `3` hits (p. 34 bib `[6]` only) |
| `10.1613/jair.5260` (Bodirsky–Jonsson, *JAIR*, Diamond OA) | `47` | `145,929` | `1` hit (p. 43 bib LICS 2010 only) |
| **G3 Subtotal (`watch-2`)** | **`195`** | **`528,539`** | **clean** |
| **G2 Subtotal (`watch-4`, `25` OA PDFs)** | **`972`** | **`2,996,273`** | **clean** |
| **Combined G2+G3 Total (`31` OA PDFs)** | **`1,167`** | **`3,524,812`** | **clean** |

## 3. Registries, Trackers, arXiv, GitHub & Web Search

- **`arXiv API` (`HTTP 200`):** `id_list=0909.5097` still `v6` (`2013-03-18`); `all:"existential-positively closed" OR all:"existentially positively closed"` `0`; `all:"finitary polymorphism" AND all:"primitive positive"` `0`; `all:"omega-polymorphism" OR all:"infinitary polymorphism"` `0`; `all:"model-complete core" AND all:"finitary"` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits.
- **`palomar_148.xml`:** `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `0909.5097`, `LMCS-8(3:13)`, `finitary polymorphism` -> all `counts={}` (`0`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `0909.5097`, `finitary polymorphism`, `model-complete core` -> all `HTTP 200`, `n = 0`.
- **`zenodo.org`:** `"0909.5097"` -> `0`.
- **`HAL`:** `"0909.5097"` -> `1` (self `hal-00756930`).
- **`datacite.org`:** `"0909.5097"` -> `HTTP 200`, `total = 0` (retry after initial timeout).
- **`GitHub` (issues):** `"0909.5097" OR "LMCS-8(3:13)"` -> `HTTP 200`, `0`.
- **`tools/novelty_grep.py`:** `2` lines in `watch/snapshots/watch-2/palomar_142.xml:2064,2067` (*Ten homogeneous structures for model-complete cores of first-order reducts of Allen's interval algebra* — unrelated).
- **`search_web` (`6` fresh alternative-phrasing / OA-hunt queries):**
  1. `"model-complete core" "finitary polymorphism" OR "omega-polymorphism" OR "Inv(Pol" "Bodirsky"` — general definitions + Bodirsky–Bodor–Marimon `2512.21278` (scanned in G2).
  2. `"existential-positively closed" "polymorphism" "pp-definable" OR "primitive positive"` — only `0909.5097`.
  3. `"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction" "finitary" OR "conjecture" OR "counterexample" OR "Section 6"` — only `0909.5097` / LICS 2010.
  4. `"Complexity Classification in Infinite-Domain Constraint Satisfaction" "Bodirsky" "finitary" "omega-polymorphism" OR "epc" pdf` — `arXiv:1201.0856` (scanned in G2, 267 pp.) and CUP 2021 book.
  5. `"10.1515/forum-2020-0205" OR "10.1515/jgth-2018-0220" OR "10.1613/jair.5260" "Bodirsky" OR "polymorphism"` — resolved all three DOIs to OA versions scanned clean above or in G2.
  6. `"On a stronger reconstruction notion for monoids and clones" arXiv OR pdf` — confirmed `arXiv:1901.08683` (scanned clean in G2).

## 4. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **`S2` `ARXIV:0909.5097` `HTTP 429`:** stopped cleanly without retry (Gate 2 verified `S2 DOI:10.2168/LMCS-8(3:13)2012` live: `43/43` citers).
3. **Closed/unscanned citers:** `10.1017/9781107337534` (Bodirsky 2021 CUP monograph; predecessor `arXiv:1201.0856` 267p scanned in G2), `10.1007/s10817-022-09626-2` / `10.1007/978-3-030-75775-5_14` (Baader et al.), `10.1109/LICS52264.2021.9470683`, `10.1142/S0218196718400106`, `10.1016/j.tcs.2017.01.022`, `10.1007/978-3-662-47672-7_21`, `LIPIcs.STACS.2015.2`, `DFU.Vol7.15301.3`, and 4 unlinked `S2` entries (`CorpusId:247935586/204839526/19270633/14438796`).
4. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
