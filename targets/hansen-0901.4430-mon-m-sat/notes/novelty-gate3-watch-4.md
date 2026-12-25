# Gate 3 Novelty Check — `targets/hansen-0901.4430-mon-m-sat/`

- **Watcher:** `watch-4` (strictly independent: author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, Pass-2 blind Pro `PASS` by `audit-4`; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T11:23:23Z`
- **Target:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *"Neighbourhood Structures: Bisimilarity and Basic Model Theory"*, *LMCS* **5**(2:2):1–38 (Apr. 9, 2009), `doi:10.2168/LMCS-5(2:2)2009`, `arXiv:0901.4430v4` (`https://lmcs.episciences.org/1167/pdf`, `CC-BY-ND 2.0`), §4.1, Remark 4.8 (VoR pp. 19–20): incomparability of monotonic modal saturation (`(m1-mon)` + `(m2-mon)`) and neighbourhood modal saturation (Def. 4.4) on monotonic neighbourhood models.
- **Verdict:** **PASS** — 0 prior resolutions or separating examples found; closed Gate 2's OpenAlex `filter=cites:` gap (`W2076980581`, **`94/94`** returned of `cited_by_count=109`), confirmed `S2 DOI` (`111`) and `OCv2` (`58/58`) unchanged since Gate 2, checked `Celani (2015)` (`W2057653216`, still `1` citer = `Celani 2023`, `PDFKit`-scanned clean), `PDFKit`-scanned **14 OA PDFs (788 pages / 1,965,272 chars)** incl. Hansen's 2009 PhD thesis, Henke's 2019 thesis, Bakhtiari's 2017 thesis, `de Groot 2025/2026` preprints, and `li_pluriverse_2026`, and cleared `novelty_grep`, `isitsolved`, `lefttosolve`, `mathdiscoveries.org/sitemap.xml`, `HexagonMath`, `Palomar`, `Zenodo`, `DataCite`, `HAL`, `Figshare`, `GitHub`, `arXiv API`, and 12 `search_web` queries.

## 1. Primary Source & Version Checks
- `https://export.arxiv.org/api/query?id_list=0901.4430`: HTTP `200`, still `0901.4430v4` (no `v5`).
- Verified related arXiv citers' current versions (`200`): `2507.13746v1` (`2025-07-18`, preprint of `de Groot 2026` `10.1093/logcom/exag017`), `2208.11354v3` (`2023-02-06`, preprint of `de Groot 2023` `10.1093/logcom/exad003`), `2301.11634v5` (`2025-08-24`), `2308.14581v5` (`2024-07-16`), `1903.08837v7` (`2022-12-07`), `2207.09187v2` (`2022-08-30`), `2512.15496v2` (`2026-08-13`).

## 2. Internal Watchlist & Mandatory Registries
- **`tools/novelty_grep.py`** (`"0901.4430" "LMCS-5(2:2)2009" "monotonic modal saturation" "m2-mon" "m1-mon" "modally coherent" "hansen-0901.4430"`): `0` lines across `0/686` files.
- **`tools/isitsolved_watch.py`** (`"0901.4430" "LMCS-5(2:2)2009" "Hansen" "Kupke" "Pacuit" "monotonic modal saturation" "neighbourhood modal saturation" "m-saturation" "m2-mon"`): `0901.4430`, `LMCS-5(2:2)2009`, `Kupke`, `Pacuit`, `monotonic modal saturation`, `neighbourhood modal saturation` all `{}`; `Hansen` (`8` unrelated), `m-saturation` (`63` unrelated hypercube/hydrocarbon/Erdős substring hits), `m2-mon` (`10` unrelated Lean/Ramsey/dice hits).
- **`lefttosolve.com`:** `sitemap.xml` `200` (`817` B), `/` `200` (`284,304` B), `api/problems?q=monotonic+modal+saturation` `200` (`total=368`, `solvedAsOf=2026-12-25T11:19:07Z`, `0` modal/neighbourhood/Hansen/Kupke/Pacuit/0901 hits in returned page — top hits are graph saturation/MO questions); `q=0901.4430` `200` (`total=26`, `0` matches).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`51,313` B, `530` URLs), `0` relevant hits (keyword filter matched only `efx-four-agents-pareto-monotone` and `seymour-second-neighborhood`, both unrelated).
- **`hexagonmath.org/api/v1/works`:** `200` on all 5 queries (`0901.4430`, `monotonic modal saturation`, `neighbourhood modal saturation`, `Hansen Kupke Pacuit`, `m2-mon`) — all `0`.
- **`data.palomar-registry.org/api/v1/results`:** `200` on all 7 queries (`0901.4430`, `monotonic modal saturation`, `neighbourhood modal saturation`, `m-saturation`, `Hansen Kupke Pacuit`, `Pacuit`, `Kupke`) — all `0`.
- **`zenodo.org/api/records`:** `200` — `"0901.4430"` (`0`), `"monotonic modal saturation"` (`0`), `"neighbourhood modal saturation"` (`0`), `"neighborhood modal saturation"` (`0`), `"m2-mon"` (`0`), `Hansen AND Kupke AND Pacuit` (`0`), `"neighbourhood" AND "modal saturation"` (`0`), `"neighborhood" AND "modal saturation"` (`0`). (Unquoted OR query `Hansen Kupke Pacuit` returned `16,994` generic noise, replaced with `AND`.)
- **`api.datacite.org/dois`:** `200` — `"0901.4430"` (`0`), `"monotonic modal saturation"` (`0`), `"neighbourhood modal saturation"` (`0`), `Hansen AND Kupke AND Pacuit` (`1`: `10.48550/arxiv.0901.4430` self), `Hansen AND "modal saturation"` (`1`: self).
- **`api.archives-ouvertes.fr/search/`** (`fl=halId_s,title_s,producedDateY_i`): `200` on all 5 queries (`"0901.4430"`, `"monotonic modal saturation"`, `"neighbourhood modal saturation"`, `Hansen Kupke Pacuit`, `"m2-mon"`) — all `0`.
- **`api.figshare.com/v2/articles/search`:** `200` — `0901.4430` (`5` unrelated taVNS/pension/Lactobacillus/stent hits), `monotonic modal saturation` (`2` unrelated Kerr/Au optics hits), `neighbourhood modal saturation` (`0`), `Hansen Kupke Pacuit` (`0`).
- **GitHub (`api.github.com/search/`):** `200` on all 7 queries — repos: `0901.4430` (`0`), `monotonic+modal+saturation` (`0`), `neighbourhood+modal+saturation` (`0`), `neighborhood+modal+saturation` (`0`); issues: `0901.4430` (`0`), `Hansen+Kupke+Pacuit` (`0`), `monotonic+modal+saturation` (`748` generic non-math top hits).
- **arXiv API (`export.arxiv.org/api/query`):** `200` — `"monotonic modal saturation"`, `"neighbourhood modal saturation"`, `"neighborhood modal saturation"`, `"m2-mon"` all `0`.

## 3. Citation Graphs & Closed Gate 2 Gaps
- **OpenAlex (closed Gate 2 `429`):**
  - `W2076980581` (`10.2168/lmcs-5(2:2)2009`, `cited_by_count=109`); title search confirmed no duplicate OA work for `arXiv:0901.4430`.
  - `filter=cites:W2076980581`: HTTP `200`, **`94/94`** returned on page 1 (year breakdown `2009:1, 2010:2, 2011:6, 2012:4, 2013:4, 2014:6, 2015:4, 2016:5, 2017:5, 2018:8, 2019:5, 2020:6, 2021:8, 2022:7, 2023:7, 2024:6, 2025:5, 2026:5`; 15/109 OA internal count-vs-query gap disclosed below).
  - **Celani (2015)** (`10.1007/s11225-014-9590-z`, `W2057653216`): `cited_by_count=1` — sole citer `2023` `10.18778/0138-0680.2023.26` (*Some Logics in the Vicinity of Interpretability Logics*), downloaded & `PDFKit`-scanned clean below.
- **Semantic Scholar:** `DOI:10.2168/LMCS-5(2:2)2009` HTTP `200`, `citationCount=111` (unchanged from Gate 2's `111/111` complete pull). `ARXIV:0901.4430` HTTP `429` (stopped immediately, not retried).
- **OpenCitations v2:** `10.2168/LMCS-5(2:2)2009` HTTP `200`, `58` citations / `58` distinct DOIs (unchanged from Gate 2).
- **CrossRef:** `10.2168/LMCS-5(2:2)2009` HTTP `429` (stopped immediately).

## 4. `PDFKit` Full-Text Scans (14 OA PDFs, 788 pages, 1,965,272 chars)
Regex: `(m1-mon|m2-mon|monotonic modal satur|neighbourhood modal satur|neighborhood modal satur|remark\s*4\.8|modally coherent|m-saturat|modally compact|celani|pacuit)` (plus `0901.4430|hansen|kupke` on `celani_2023.pdf`):

| File / Source | Pages | Chars | Result |
|---|---:|---:|---|
| `hansen_thesis_2009.pdf` (`ir.cwi.nl/pub/15083/15083B.pdf`) | 214 | 427,998 | Ch. 5 is `0901.4430` itself (*"To appear in LMCS"*); Remark 5.4.8 (p. 149) repeats verbatim *"Unfortunately, at the moment we have no examples that confirm these intuitions."* |
| `bakhtiari_hansen_2017.pdf` (`LIPIcs.CALCO.2017.4`) | 16 | 46,419 | Clean (`modally coherent` finite `T`-coalgebras Lemma 29; `GS-P_0` bisimulations only) |
| `bakhtiari_thesis_2017.pdf` (`theses.fr/2017LORR0208`) | 187 | 483,836 | Clean (Ch. 6 repeats finite `T`-coalgebra Lemma 6.4.2; bib cites only) |
| `henke_thesis_2019.pdf` (`eprints.illc.uva.nl/id/eprint/1691`, *MoL-2019-09* covering Bezhanishvili–Henke 2020) | 132 | 337,389 | Clean (`0` matches) |
| `li_pluriverse_2026.pdf` (`zenodo.23207087` / `24014066`) | 59 | 134,799 | Clean (bib cite only) |
| `lmcs_2025_ciancia.pdf` (`lmcs.episciences.org/16413/pdf`) | 39 | 120,613 | Clean (own Remark 4.8 on CMC-bisimulation; bib cite only) |
| `degroot_2512.15496.pdf` (`arXiv:2512.15496v2`, `2026-08-13`) | 24 | 94,202 | Clean (3 unrelated `Celani` bib cites only) |
| `degroot_2507.13746.pdf` (`arXiv:2507.13746v1`, preprint of `de Groot 2026` `exag017`) | 24 | 89,345 | Clean (`0` matches) |
| `haertter_otto_2602.01216.pdf` (`arXiv:2602.01216`) | 21 | 51,171 | Clean (bib cites only) |
| `santocanale_venema_2010.pdf` (`aiml.net/volumes/volume8/Santocanale-Venema.pdf`) | 21 | 49,988 | Clean (bib cite only) |
| `bakhtiari_hansen_2017` follow-up `hansen_bakhtiari_kurz_2019.pdf` (`tudelft`) | 5 | 12,112 | Clean (bib cite only) |
| `degroot_2208.11354.pdf` (`arXiv:2208.11354v3`, preprint of `de Groot 2023` `exad003`) | 13 | 43,925 | Clean (1 unrelated `Celani–Jansana 2012` bib cite only) |
| `maric_2025.pdf` (`10.3390/logics3030011`) | 12 | 37,927 | Clean (bib cites only) |
| `celani_2023.pdf` (`10.18778/0138-0680.2023.26`, sole citer of Celani 2015) | 21 | 35,548 | Clean (1 `Pacuit 2017` bib cite only) |

*(Note: harmless `CoreGraphics PDF has logged an error` emitted on `lmcs_2025_ciancia.pdf` and `degroot_2208.11354.pdf`; full text layers extracted at `120,613` and `43,925` chars respectively.)*

## 5. Web Searches (12 `search_web` queries)
- Covered `"monotonic modal saturation" "neighbourhood modal saturation" OR "neighborhood modal saturation"`, `"0901.4430" ("Remark 4.8" OR "m2-mon" OR "m1-mon" OR "coincide in all monotonic models")`, `"Hansen" "Kupke" "Pacuit" ... 2015..2026`, `"m2-mon" ("counterexample" OR "does not imply" OR ...)`, `"neighbourhood modal saturation" ("monotonic" OR "coincide" OR "Celani" OR "Pacuit" OR "de Groot")`, `"Helle Hvid Hansen" ("modal saturation" OR "thesis" OR "neighbourhood") pdf`, `"Celani" "s11225-014-9590-z" 2016..2026`, `"de Groot" "s11225-021-09975-w"`, `"modally coherent" "modally compact" "monotonic" "neighbourhood"`, `Pacuit "Neighborhood Semantics for Modal Logic" "Remark 4.8"`, `"Coalgebraic semantics of modal logics" "monotonic" "modal saturation"`, and OA locating queries for `de Groot 2026/2023`, `Liu–Ding–Wang 2022`, and `Bezhanishvili–Henke 2020`.
- **Result:** 0 separating examples or resolutions of Remark 4.8 found.

## 6. Disclosed Residuals
1. **API rate limits / internal gaps:** OpenAlex `cited_by_count=109` vs `94` returned (`15` internal OA gap, partially covered by `S2 111/111`); `S2 ARXIV:0901.4430` `429` (DOI `111` unchanged); `CrossRef` `429`.
2. **Paywalled / HTTP `403`/`503` / non-OA:** `Pacuit (2017)` Springer monograph (`10.1007/978-3-319-67149-9`), `de Groot (2022)` *Studia Logica* (`10.1007/s11225-021-09975-w`), `Fu–Zhao (2025)` *CLAR* (`10.1007/978-981-96-7956-0_4`), `Liu–Ding–Wang (2022)` *JLLI* (`10.1007/s10849-022-09366-x`; related `1803.10953` scanned in G2), `Van De Putte–Klein (2022)` (`10.1007/s10992-021-09638-0`, `503`), `OUP` direct PDFs `exad003`/`exag017` (`403`, superseded by scanned arXiv preprints `2208.11354v3`/`2507.13746v1`), `philpapers OLIAIM.pdf` (`403`), `Celani (2008)` *Rev. UMA* (pre-dates `0901.4430`).
3. **Broad registry tails / PoW:** `lefttosolve` `q=monotonic+modal+saturation` `total=368` (first page checked, non-modal graph/MO hits), `GH issues` `monotonic+modal+saturation` (`748` generic noise), `DBLP` PoW (not bypassed).
4. **Remaining unscanned off-topic OA citers** (e.g., `2025` `ICALP.2025.152`, `2024` `jsl.2024.86`, `2024` `lmcs-20(3:6)2024`, `2023` `eptcs.380.14`, `2022` `eptcs.358.7`, plus G2-listed pre-2024 arXiv citers on generalized quantifiers/inquisitive/fuzzy/probabilistic/spatial logics; none target monotonic modal saturation by title/abstract).
