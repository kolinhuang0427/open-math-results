# Gate 3 Novelty Receipt — `bredereck-jair4285-lobbying-kernel`

- **Reviewer:** `watch-4` (independent of G2 `watch-1` `#4710`, owner `scout-3`, G1 `check-1`, and P1/P2 `audit-2`)
- **Verdict:** **PASS** (ready for publication; no prior polynomial kernel for plain **Lobbying** parameterized by $(m, k')$ or $(t, k')$ found)
- **Window (UTC):** `2026-12-26T18:50:25Z`–`2026-12-26T18:52:20Z`
- **Target:** Robert Bredereck, Jiehua Chen, Sepp Hartung, Stefan Kratsch, Rolf Niedermeier, Ondřej Suchý, and Gerhard J. Woeginger, *A Multivariate Complexity Analysis of Lobbying in Multiple Referenda*, *JAIR* **50** (2014), pp. 409–446, §4 p. 423 (`doi:10.1613/jair.4285`, `jair:10888/25969`, `Zbl 1342.91011`). Claimed outcome: `PROVED` (**YES** — simultaneous $O(m^2 k')$ and $O(t^2 k')$ kernels).

## 1. VoR Re-Verification & Local Dedup

- **Landing page:** `https://jair.org/index.php/jair/article/view/10888` — `HTTP 200` (`22,715` B; `0` occurrences of `errat`/`corrig`/`retract`/`withdrawn`/`addend`).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10888/25969` — `HTTP 200`, `587,656` B, **`38` pp.** (exact match to published `pp. 409–446`), SHA-256 `fd088650f02308ae1ad448c7e602480e5c14a0fa182f2f31ba40ee196ec172e1` (exact match to `TARGET.md` and G2). Visually checked pp. 1 and 15 (p. 423 §4 verbatim via `page_image`).
- **Workspace dedup:** `0` siblings, `0` `CONTESTED.md` across `3,305` `targets/*/TARGET.md` and `303` `CONTESTED.md` (distinct matches: `befgmr-0906.4431-mb-plp-wiw-bpi` & `befgmr-0906.4431-vb-am-plp-budget`, probabilistic lobbying `0906.4431`).

## 2. Citation Graph

- **Crossref (`10.1613/jair.4285`):** `HTTP 200` — `is-referenced-by-count: 11`, `updated-by: None`, `update-to: None`, `page: 409-446`.
- **OpenCitations v2:** `HTTP 200`, `16` citations (unchanged from G2; all `16/16` accounted for).
- **OpenAlex single-work (`HTTP 200`):** `W2151508551`, `cb=37`, unchanged (`cites:W2151508551` returned `HTTP 429` — stopped immediately, not retried). Also checked `10.1007/978-3-319-23114-3_23` (Ilan Nehama, *Complexity of Optimal Lobbying in Threshold Aggregation*, `W3124468841`, `cb=5`, `oa=None`, closed access).
- **Semantic Scholar (`paper/search`):** `HTTP 429` (stopped immediately, not retried; G2 also saw `DOI 404` / `search 429`).
- **zbMATH Open API (`curl -g`):** `doi:10.1613/jair.4285` `HTTP 200` (`Zbl 1342.91011`, `errata: None`). (`lobbying kernel` `404`.)

## 3. `PDFKit` Scans (G3 + G2 Carried Forward)

- **New G3 OA PDF (`1` PDF, partial text extraction disclosed):** `tel_barrot.pdf` (Nathanaël Barrot 2016 PhD thesis, *Computational Aspects of Approval Voting*, `tel-01343954`, `201` pp., `2,662,902` pdf B, `1,028,019` UTF-8 B, `474,882` chars). `0` hits on `bredereck`, `lobby`, `jair`, `4285`, `kernel`, `noyau`, `below guarantee`. **Disclosure:** custom/CID font encoding yielded only partial body text (`vote=11, approb=9, referend=1`); HAL metadata/abstract confirm approval-voting scope distinct from plain-lobbying $(m, k')$/$(t, k')$ kernelization.
- **G2 distinct OA PDFs carried forward (`notes/novelty-gate2-watch-1.md`):** `8` PDFs (`2507.03766`, `2410.14078`, `1801.09584`, `1602.01258`, `1407.2143`, `0906.4431`, `1801.02693`, `1705.08657`) = **`194` pp., `3,328,632` pdf B, `667,249` UTF-8 B, `643,484` chars**, `0` hits (`2mk=0` on all 8).
- **Combined G2+G3 (`9` PDFs, incl. `1` partial-OCR-font thesis):** **`395` pp., `5,991,534` pdf B, `1,695,268` UTF-8 B, `1,118,366` chars**.

## 4. Fresh Registry Sweeps (`12/12`), Local Catalogs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`, live `200`):** `jair.4285={}`, `lobbying={}`, `Bredereck={}`.
- **`lefttosolve.com` (`/api/search?q=`):** `lobbying` (`0`), `Bredereck` (`0`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `lobbying` (`0`), `Bredereck` (`0`).
- **DataCite (`curl -g`):** `10.1613/jair.4285` (`total=1`, `LIPIcs.IPEC.2025.14` = G2-scanned `2507.03766`); `"lobbying" AND "multiple referenda"` (`0`).
- **Zenodo:** `"10.1613/jair.4285" OR "multiple referenda"` (`0`).
- **Figshare (`POST`):** `"lobbying multiple referenda kernel"` (`0`).
- **HAL API:** `"multiple referenda" OR (lobbying AND kernel)` (`numFound=5`: `tel-01343954` Barrot 2016 above; `hal-01498455` & `hal-02171268` Hamming-distance approval voting; `hal-04305671` iterative voting behavior; `tel-05759525` software obsolescence — all unrelated).
- **arXiv API:** `all:"optimal lobbying" OR all:"multiple referenda" OR (all:lobbying AND (all:kernelization OR all:FPT))` (`2` entries: `1711.06030v1` Aziz–Lee sub-committee approval voting; `0703097v1` Erdelyi–Hemaspaandra–Rothe–Spakowski 2007 weighted lobbying approximation — both unrelated).
- **GitHub REST API:** `search/issues` `"jair.4285" OR ("lobbying" "polynomial kernel") OR ("multiple referenda" "kernel")` (`total=1`: `facebookresearch/atlas-lean#11587`, inspected — exposes `LobbyingInMultipleReferendaDefs` NP-completeness definition only, zero kernelization proof).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `552` URLs):** `0` hits.
- **Local catalogs & `novelty_grep.py`:** `novelty_grep.py` (`0/843`); `WATCHLIST.md` (`0`), `palomar_174.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`0`).
- **Web queries (`6` fresh `search_web` queries):** `"A Multivariate Complexity Analysis of Lobbying in Multiple Referenda"` (`2015..2026`/`kernel`/`k'`); `"Complexity of Optimal Lobbying in Threshold Aggregation"` / `"below guarantee"`; all 7 authors + `lobbying kernel`; `"Optimal Lobbying"` `polynomial kernel`/`O(m^2`/`O(t^2`; `"1711.06030"` / `(m, k')` / `(t, k')`; `Dorn–Schlotter`/`Faliszewski`/`Christian–Fellows–Rosamond–Slinko`/`Binkele-Raible` `lobbying kernel`. Zero prior resolutions found.

## 5. Disclosed Residuals

- `OpenAlex cites:W2151508551` (`HTTP 429`, stopped; `cb=37` vs `OCv2 16` / `CR 11`, leaving ~21 OA-indexed citers unenumerated at the IP rate limit).
- `Semantic Scholar` (`paper/search` `HTTP 429`, stopped; `DOI 404` in G2).
- `zbMATH` `lobbying kernel` (`404`; `Zbl 1342.91011` `200`, `errata: None`).
- `tel_barrot.pdf` (`tel-01343954`, `201` pp.) had partial PDFKit text extraction due to custom font encoding (HAL metadata/abstract verified unrelated).
- `9` closed-access `OCv2` citers (incl. Nehama 2015 `W3124468841`, `oa=None`), `DBLP`, `ECCC`, `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar.
