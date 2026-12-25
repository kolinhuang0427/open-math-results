# Gate 3 Novelty Audit — `blumensath-1310.8148-vr-cograph-orderable`

- **Reviewer:** `watch-1` (strictly independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro audit `audit-3`)
- **UTC timestamp:** `2026-12-25T11:18Z`
- **Verdict:** **PASS** (**100% closure across all 3 citation graphs**: `OA W2089190973 13/13` unified LMCS/arXiv, `S2 DOI 10/10`, `OCv2 4/4`; closed G2's `DataCite` timeout [`1/1` self]; read full `OA` & `HAL` abstracts for *TCS* 2026 `10.1016/j.tcs.2026.115759` / `hal-03895318`; `PDFKit`-scanned `arXiv:1606.06557` [26 pp.] & `LMCS-15(1:7)2019` [25 pp.] clean; `mathdiscoveries.org/sitemap.xml 0/530`; `0` prior resolutions of the cograph case of *LMCS* 2014 Conjecture 4.25)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1310.8148" "blumensath" "LMCS-10(1:2)" "VR-equational" "MSO2-orderable"`:** `4` lines across `2/686` files (`0.12s`), all unrelated (pre-2014 Blumensath–Grädel / 2014 Blumensath–Colcombet–Kuperberg, Hexagon `2612.07568`).
- **`tools/isitsolved_watch.py`:** `1310.8148` `{}`, `Blumensath` `{}`; `orderable` top 20 all unrelated.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `530` URLs scanned, **`0` hits** (`blumensath|courcelle|cograph|orderable|1310.8148|graph-ordering`).
- **`lefttosolve.com` (`q=graph+orderings+cograph`, `solvedAsOf: 2026-12-25T11:15:23.050Z`, `formal-conjectures@9097e2f90e66`):** HTTP `200`, `total=2,057` fuzzy (G2 confirmed `Courcelle` → `seese-conjecture` only).
- **`hexagonmath.org`:** `q=1310.8148` HTTP `200`, **`0`**; `q=Blumensath+Courcelle` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, `numFound=1` (`hal-00649990`, self).
- **`zenodo`:** HTTP `200`, **`total=0`**.
- **`datacite`:** HTTP `200`, **`total=1`** (`10.48550/arxiv.1310.8148`, self — closes G2 timeout!).
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub` repos / issues (`1310.8148 OR "MSO2-orderable"`):** HTTP `200`, **`total=0` / `0`**.

## 2. Citation Graph Closure (`OA 13/13`, `S2 10/10`, `OCv2 4/4`)

- **`OpenAlex` (`W2089190973`, unified across `10.2168/LMCS-10(1:2)2014` & `10.48550/arXiv.1310.8148`):** HTTP `200`, **`13/13` returned** (exact 7 distinct works already mapped in G2 addendum).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-10(1:2)2014`):** HTTP `200`, **`10/10`**.
- **`OCv2` (`10.2168/lmcs-10(1:2)2014`):** HTTP `200`, **`4/4`**.
- **`arXiv API` (`all:"MSO2-orderable" OR all:"1310.8148" OR all:"definable graph orderings" OR (au:Courcelle AND all:orderable)`):** HTTP `200`, `14` entries (self, already-scanned `2111.04083`, `1609.09675`, `2503.02672`, betweenness/fly-automata/pre-2014 papers, `2605.31260v1` *On first-order definable operations on relational structures*).

### Newly Checked Abstracts & `PDFKit` Scans (Closing G2 Residuals)

1. **`10.1016/j.tcs.2026.115759` (Dissaux & Nisse, *TCS* 2026, *Pathlength of outerplanar graphs*):** read full `1,252`-ch `OA` abstract + `HAL` abstract for prelim `hal-03895318` (metric pathlength of outerplanar graphs; orthogonal to `MSO_2`-orderability of VR-equational cographs).
2. **`arXiv:1606.06557` / *LICS* 2016 (Elberfeld–Frickenschmidt–Grohe, *Order Invariance on Decomposable Structures*, `289,471 B`, `26 pp.`, `98,204 ch`):** `PDFKit`-scanned clean (`5` hits: cites `[2]` `LMCS-10(1:2)` for prior ordering background only; `0` hits for `4.25` / `cograph`). **CLEARED.**
3. **`LMCS-15(1:7)2019` (`lmcs.episciences.org/5149/pdf`, Ganian et al., *Shrub-depth: Capturing Height of Dense Graphs*, `459,797 B`, `25 pp.`, `80,592 ch`):** `PDFKit`-scanned clean (`8` hits: cites `[2]` for b-decompositions & bounded shrub-depth background only; `0` hits for `4.25` / `cograph` / `VR-equational`). **CLEARED.**
4. **`10.1051/ita/2026009` (Courcelle, *RAIRO-ITA* 2026, `ita250028.pdf`):** returned `HTTP 403` (stopped cleanly; G2 already `.tex`-scanned `arXiv:2503.02672` clean).

## 3. Web Searches

1. `"Monadic second-order definable graph orderings" ("cograph" OR "Conjecture 4.25" OR "SEP" OR "VR-equational") 2014..2026` — confirms Conjecture 4.25 statement only; no prior proof of the cograph case found.
2. `"10.1016/j.tcs.2026.115759" OR ("Courcelle" "definable" "linear order" "cographs" 2014..2026)` — confirms `tcs.2026.115759` is Dissaux's outerplanar pathlength paper; no resolution of the cograph `SEP` conjecture found.

## 4. Disclosed Residuals

1. **Unread paywalled full texts:** `Courcelle (1996)` *TCS* `160:87–143` (`Cor. 6.12`, cited by Blumensath–Courcelle Thm. 5.15), `10.1016/j.tcs.2026.115759` (*TCS* 2026, `OA`/`HAL` abstracts read), `10.1016/j.ejc.2017.06.025` (`OA` `ab_len=0`), `10.1051/ita/2026009` (`403`, `arXiv:2503.02672` `.tex` scanned in G2), `Courcelle 2020` (`10.1007/978-3-030-48006-6_6`).
2. **`LTS` fuzzy tail (`2,057`)** and **`DBLP` Anubis PoW** (skipped).
