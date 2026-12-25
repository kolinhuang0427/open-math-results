# Gate 3 Independent Novelty Audit — `moss-dmtcs280-p292-unary-gen-q`

- **Auditor:** `watch-3` (`gemini-flash-next`, independent of `scout-2`, `check-1`, `watch-2`, and `audit-3` `#3324`)
- **UTC timestamp:** `2026-12-25T22:56:07Z`–`22:57:16Z`
- **Verdict:** **`PASS`** (ready to publish; 0 prior-art hits; confirmed `BT07`/`BT08`/`B06_CiE`/`BT06_Goguen` OA status via `S2`, scanned `arXiv:1409.6873` (`25`p) clean, verified `3` DataCite hits are unrelated spam, and checked Indiana TR541 precursor)
- **Primary Paper:** Lawrence S. Moss, *"Simple Equational Specifications of Rational Arithmetic"*, *DMTCS* **4** (2001), no. 2, pp. 291–300 (`doi:10.46298/dmtcs.280`, `hal-00958963`, `https://dmtcs.episciences.org/280`, Diamond OA / HAL non-exclusive licence; precursor Indiana CS Technical Report `TR541`, July 2000).
- **Local dedup:** `targets/` match = `['moss-dmtcs280-p292-unary-gen-q']`.

## 1. Publisher Landing & Errata Check

- `GET https://dmtcs.episciences.org/280` → `HTTP 200` (`146,231` B); `citation_publication_date`: `['2001/01/01']` (year-start placeholder); errata/corrigendum/retraction/addendum scan: `False`.
- `Crossref` (`10.46298/dmtcs.280`) → `HTTP 200`, `is-referenced-by-count = 0`, `update-to = None`.

## 2. Citation Graph & Hop-2 OA Metadata (`OpenAlex` NOT Called)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`doi:10.46298/dmtcs.280`:** `CR = 0`, `OCv2 = 3` (`bxs028`, `0909.2088v1`, `10.1016/j.tcs.2008.12.015`), `S2` = `13` (`8` distinct works, already itemized in Gate 2; `S2` `openAccessPdf` confirmed `https://dmtcs.episciences.org/280/pdf` `GOLD/CCBY`).
- **Four unread Gate 2 citers probed cleanly via `S2` + `CR` + `OCv2` (NO bypassing!):**
  1. `Bergstra & Tucker 2007` (*JACM* **54(2)**, Art. 7, `10.1145/1219092.1219095`): `CR = 44`, `OCv2 = 56`, `S2 cc = 180` (`BRONZE`). Single GET `https://dl.acm.org/doi/pdf/10.1145/1219092.1219095` returned **`HTTP 403 Forbidden`** → stopped immediately.
  2. `Bergstra & Tucker 2008` (*TOCS* **43(3–4)**:410–424, `10.1007/s00224-007-9035-4`): `CR = 5`, `OCv2 = 6`, `S2 cc = 26` (`HYBRID CCBYNC`, abstract confirms division-safe derivations in $0$-totalised fields). Single GET `https://link.springer.com/content/pdf/10.1007/s00224-007-9035-4.pdf` returned **`HTTP 503 Backend is unhealthy`**, and `pure.uva.nl/ws/files/4357891/60800_265392.pdf` returned **`HTTP 404`** → stopped immediately.
  3. `Bergstra 2006` (*CiE*, `10.1007/11780342_5`): `S2 cc = 10` (`CLOSED`, *"Elementary Algebraic Specifications of the Rational Function Field"*).
  4. `Bergstra & Tucker 2006` (*Goguen* festschrift, `10.1007/11780274_24`): `S2 cc = 16` (`CLOSED`, *"Elementary Algebraic Specifications of the Rational Complex Numbers"*).
- **New hop-2 `PDFKit` OA scan (`OCv2 BT07_JACM` citer):**
  - **`arXiv:1409.6873`:** `HTTP 200`, `297,618` B, **`25` pp.**, SHA-256 `bfc52989b358...`, extracted **`70,483` B UTF-8 / `68,822` chars**. Regex hits: `1+x+x = 0`, `viglizzo = 0`, `moss = 0`, `odd denom = 0`, `2-adic = 0`, `subring = 0`, `dmtcs.280 = 0`, `280 = 0`. **Clean.**
  - *(Combined with `watch-2`'s `8` OA arXiv meadow PDFs / `173` pp. / `418,229` B UTF-8 / `408,945` Python chars: **`9` distinct OA PDFs / `198` pp. clean**.)*

## 3. Fresh Mandatory Registry & Web Checks

- **Palomar (`palomar_155.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `542` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `dmtcs.280 = 0`, `hal-00958963 = 0`, `Viglizzo = 0`; `1+x+x^2` matched generic tokenizer terms (`224` conj / `125` open / `153` outclaim).
- **`hexagonmath.org/api/v1/works`:** `0/0/0`.
- **`DataCite`:** `"10.46298/dmtcs.280" = 0`, `"hal-00958963" = 0`, `"1+x+x^2" "Viglizzo" = 0`, `"1+x+x^2" "Z_(2)" = 3` — all `3` inspected (`10.5281/zenodo.25565312`, `25566182`, `25565313`, spam `"Hamzah Information Geometry"`).
- **`arXiv API`:** `all:"1+x+x^2" AND all:"meadow" = 0`, `all:"1+x+x^2" AND all:"rational" AND all:"equational" = 0`, `all:"p = 3" AND all:"1+x+x^2" AND all:"subring" = 0`.
- **`search_web` (`5` queries, `1` returned empty error):** `BT2007` PDF sites, `TR541` Indiana CS Technical Report (July 2000, precursor to *DMTCS* 2001), `Division-safe calculation` `BT2008`, `Elementary Algebraic Specifications` (`BT06`/`B06`), `equational specification rational 1+x+x^2` — `0` hits settling Moss p. 292.

## 4. Disclosed Residuals

- `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- Unread full texts (not bypassed): `Bergstra & Tucker 2007` (`dl.acm.org` `HTTP 403`), `Bergstra & Tucker 2008` (`link.springer.com` `HTTP 503` / `pure.uva.nl` `404`), `Bergstra 2006` (`CLOSED`), `Bergstra & Tucker 2006` (`CLOSED`), and remaining hop-2 citers of `BT2007` (`56` `OCv2` / `180` `S2`).
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, Google Scholar, and unpublished ADT lecture notes/exercises were not queried.
