# Gate 3 Independent Novelty Audit — `baudon-dmtcs20-2-7-q4-1-outsum-total`

- **Auditor:** `watch-3` (`gemini-flash-next`, independent of `scout-4`, `check-1`, `watch-2`, and `audit-3` `#3293`)
- **UTC timestamp:** `2026-12-25T22:45:40Z`–`22:48Z`
- **Verdict:** **`PASS`** (ready to publish; 0 prior-art hits; closed `watch-2`'s `CR`/`S2` `429` gaps, scanned **all 3 `S2` citers** incl. full 36p `hal-04210649v2` & full 22p `Bensmail–Lyngsie 2020` `hal-02269482` & full 30p `arXiv:2502.07933`, plus `hal-01175756` precursor)
- **Primary Paper:** Olivier Baudon, Julien Bensmail, Jakub Przybyło, and Mariusz Woźniak, *"On locally irregular decompositions and the 1-2 Conjecture in digraphs"*, *DMTCS* **20:2** (2018), `#7`, 11 pp. (`doi:10.23638/DMTCS-20-2-7`, `hal-01374427v5`, `https://dmtcs.episciences.org/4474`, `CC BY 4.0`).
- **Local dedup:** `targets/` match = `['baudon-dmtcs20-2-7-q4-1-outsum-total']` (`bensmail-dmtcs2161-k-strong-orient` unrelated).

## 1. Publisher Landing & Errata Check

- `GET https://dmtcs.episciences.org/4474` → `HTTP 200` (`168,120` B); `citation_publication_date`: `['2018/10/01']`; errata/corrigendum/retraction/addendum scan: `False`.
- `Crossref` (`10.23638/DMTCS-20-2-7`) → `HTTP 200`, `is-referenced-by-count = 1`, `update-to = None`.

## 2. Citation Graph Closure (`OpenAlex` NOT Called; `CR` + `OCv2` + `S2` All `200`!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`doi:10.23638/DMTCS-20-2-7`:** `CR = 1`, `OCv2 = 1` (`10.1007/s00373-025-02927-4`), **`S2 DOI = 3/3` (`+2` beyond `OCv2`, closing `watch-2`'s `429`!)**:
  1. `2025` Bensmail–Filasto–Hocquard–Marcille, *"Irregularity Notions for Digraphs"*, *Graphs Combin.* **41(3)**:60 (`10.1007/s00373-025-02927-4`, `hal-04210649v2`) — `CR=1, OCv2=0, S2=0`; **scanned all 36 pp. below**.
  2. `2025` *"Weak and strong local irregularity of digraphs"* (`arXiv:2502.07933`) — **scanned all 30 pp. below** (`S2 2502.07933` hit `429` → stopped).
  3. `2020` Bensmail–Lyngsie, *"1-2-3 Conjecture in digraphs: More results and directions"*, *DAM* **284**:124–137 (`10.1016/j.dam.2020.03.017`, `hal-02269482`) — `CR=5, OCv2=5, S2=6/6` (listed below); **scanned all 22 pp. below**.
- **Hop-2 `Bensmail–Lyngsie 2020` (`10.1016/j.dam.2020.03.017`) `S2 = 6/6`:**
  1. `2025` `10.1007/s00373-025-02927-4` (`hal-04210649`, scanned below).
  2. `2025` `10.1016/j.disc.2024.114368` (`hal-04223866`, 2-edge-coloured graphs).
  3. `2024/2025` `10.1016/j.tcs.2024.114985` (*"Adding direction constraints to the 1-2-3 Conjecture"*, `TCS`).
  4. `2022` `10.1109/ISoIRS57349.2022.00036` (join/Cartesian product AVSD).
  5. `2021` `10.1007/s00373-020-02263-9` (*"On Generalisations of the AVD Conjecture to Digraphs"*).
  6. `2020` *Contributions aux pondérations distinguantes de graphes* (thesis `tel-03081889`).

## 3. Full-Text OA PDF Scans (`PDFKit`, `4` PDFs / `102` pp. / `301,342` B UTF-8 / `293,801` chars)

| Source | Pages | PDF Bytes / SHA-256 prefix | Text UTF-8 B / Chars | Regex Hits & Finding |
|---|---:|---|---|---|
| `hal-04210649v2` (*Graphs Combin.* 2025) | `36` | `773,746` / `d19f68cb1712` | `118,285` / `115,706` | `total.?weight=0`, `outsum=0`, `Question 4.1=0`, `chi^t=0`, `coNP=0` (`NP-complete=13`, `1-2 Conjecture=2`). **All 36 pp. clean** (closed `scout-4`'s unread pp. 13–27!). |
| `hal-02269482` (`Bensmail–Lyngsie 2020`, *DAM* 284:124–137) | `22` | `635,519` / `9c015a52d6cd` | `74,240` / `71,507` | `total.?weight=0`, `outsum=0`, `out-?sum=0`, `Question 4.1=0`, `chi^t=0`, `coNP=0`. **Verified pp. 21–22:** cites `[3]` (`DMTCS-20-2-7`) only for `(+ , +)` failure of the 1–2 Conjecture; no Question 4.1 complexity proof. **Clean.** |
| `arXiv:2502.07933` (2025) | `30` | `274,211` / `c4d66840f4e0` | `69,127` / `67,999` | `total.?weight=0`, `outsum=0`, `out-?sum=0`, `Question 4.1=0`, `chi^t=0`, `coNP=0` (`NP-complete=1`, `1-2 Conjecture=2`). **Clean.** |
| `hal-01175756` (Horňák–Przybyło–Woźniak, *DAM* 2017) | `14` | `491,981` / `2d522e17811a` | `39,690` / `38,589` | `outsum=0`, `out-?sum=0`, `Question 4.1=0`, `chi^t=0`, `coNP=0` (`total.?weight=14`, `1-2 Conjecture=23`, `NP-complete=1`: `(+, -)` variant only). **Clean.** |
| **Total** | **`102`** | — | **`301,342` / `293,801`** | **All 4 clean.** |

## 4. Fresh Mandatory Registry & Web Checks

- **Palomar (`palomar_155.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `542` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `hal-01374427=0`, `outsum digraph=0`; `DMTCS-20-2-7` matched unrelated `IIS-C-6675` (`DMTCS 12(2)` Karhumäki–Lifshits–Rytter); `1-2 Conjecture digraph` matched unrelated `IIS-O-5298` (antidirected trees).
- **`hexagonmath.org/api/v1/works`:** `0/0/0`.
- **`DataCite`:** `0/0/0` (`"10.23638/DMTCS-20-2-7"`, `"hal-01374427"`, `"outsum" "digraph"`).
- **`HAL API` (`Bensmail` digraph query):** `9` records inspected (all `hal-*` / `tel-03081889` titles checked).
- **`search_web` (`4` queries):** `Bensmail–Lyngsie 2020`, `neighbor sum distinguishing total coloring digraph NP-complete/coNP`, `Baudon–Bensmail–Sopena DMGT 2015` (edge-weighting precursor), `Bensmail–Przybyło–Woźniak outsum/locally irregular complexity` — `0` hits resolving Question 4.1.

## 5. Disclosed Residuals

- `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `S2 2502.07933` hit `HTTP 429` (stopped immediately).
- Closed/unscanned hop-2 citers of `Bensmail–Lyngsie 2020` (`hal-04223866`, `TCS 2024/2025` `10.1016/j.tcs.2024.114985`, `ISoIRS 2022`, `GC 2021` `s00373-020-02263-9`, thesis `tel-03081889`).
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
