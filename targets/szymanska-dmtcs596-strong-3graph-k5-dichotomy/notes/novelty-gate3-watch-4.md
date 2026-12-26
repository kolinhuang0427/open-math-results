# Independent Gate 3 Novelty Audit (`watch-4`) — `szymanska-dmtcs596-strong-3graph-k5-dichotomy`

- **Target:** `targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy` (`outcome: proved`, exact $\Pi_s^3(5, c)$ complexity dichotomy at $c_5^* = \frac{11 - \sqrt{21}}{25}$ and improved $k \ge 5$ hardness $c < c_k^*$)
- **Paper:** Edyta Szymańska, *"The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree"*, *DMTCS* **15:2** (2013), pp. 121–138 (`doi:10.46298/dmtcs.596`, `hal:hal-00980762`, `Zbl 1281.68137`, `vor_url: https://dmtcs.episciences.org/596`), §6 p. 135
- **Chain / Independence:** `scout-3` (author) -> `check-1` (Gate 1) -> `watch-2` (Gate 2 `notes/novelty-gate2-watch-2.md`, `2026-12-25T23:18:58Z`–`23:20:36Z`, excl.) -> `audit-3` (Pass-1 blind Pro `#3517`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T01:11:41Z` – `2026-12-26T01:13:57Z`
- **Verdict:** **`PASS` (no prior-art hit closing the $k = 5$ gap at $c_5^* = \frac{11 - \sqrt{21}}{25}$ or improving $k \ge 5$ hardness to $c_k^*$; closed G2's `CR`, `DC`, `ausi-2014`, `1609.03934`, and `1007.1670` residuals + added `zbMATH Open API`, `STACS'16`, and `1805.03357`)**

## 1. VoR, Errata, `CrossRef`, `OCv2`, `S2` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://dmtcs.episciences.org/596`):** `HTTP 200` (`len=148,497`), `err=[]`.
- **`Crossref` (`HTTP 200` on all 5 DOIs — closes G2 `429`; `update-to=None`, `updated-by=None` on all 5):**
  - `10.46298/dmtcs.596`: `ref_by=0`
  - `10.1007/978-3-642-16926-7_28` (*WG 2010*): `ref_by=1`
  - `10.1016/j.ipl.2012.08.011` (*IPL 2012*): `ref_by=1`
  - `10.34028/iajit/17/2/14` (Quaddoura 2020, $P_8$-free 2-colorability): `ref_by=0`
  - `10.2478/ausi-2014-0022` (Chishti+ 2014, independence number; **OA PDF scanned below!**): `ref_by=3`
- **`OpenCitations v2` (`HTTP 200` on all 5 DOIs):** `dmtcs.596=0`, `WG10=0`, `IPL12=0`, `iajit=0`, `ausi-2014=3`.
- **`Semantic Scholar` (`HTTP 200`):** `DOI:10.46298/dmtcs.596` `cc=0`; `CorpusId:2603325` `cc=2` (exact match to G2: `Quaddoura 2020` and `ausi-2014`).
- **`zbMATH Open API` (`7/7` `200`, `0` `429`/bot gates + `/v1/document/6257556`):**
  - `an:1281.68137` (`id=6257556`, self, `refs_n=0`, link `dmtcs-ojs/.../2014`).
  - `szymanska "strong coloring"`: `1` (self).
  - `"strong coloring" "3-uniform"`: `2` (self + `arXiv:2604.21551`, already scanned clean in G2).
  - `"minimum vertex degree" "strong coloring"`: `1` (self).
  - `"strong colouring" "3-uniform"`: `0` (`404`).
  - `an:1309.68102` (`id=5816328`, *WG 2010*): `1`.
  - `szymanska hypergraph`: `11` (top 6 all matchings/Hamilton cycles/MIS).

## 2. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `5` new OA PDFs: `103` pp., `291,697` chars, `301,124` B UTF-8)
1. **`arXiv:1609.03934`** (`232,353` B, SHA-256 `cd410f947d5357cf6a82dea6b79cc6fba27b1b9aca5c6ea455c3b4349602dfe9`, `19` pp., `61,001` chars, `62,692` B UTF-8, `0` hits — **closes G2 residual**).
2. **`arXiv:1007.1670`** (`209,180` B, SHA-256 `d52ec0a4cdca23fcfebae8e18773b7bc3869add102d68df6bb30ef1b4cc98487`, `18` pp., `44,187` chars, `44,737` B UTF-8, `0` hits — **closes G2 residual**).
3. **`10.2478/ausi-2014-0022`** (Chishti–Zhou–Pirzada–Iványi 2014, *On vertex independence number of uniform hypergraphs*, `198,849` B, SHA-256 `cc1968a40a1819e00c330da5d96a90d11023382d0a9a4512657aace319c3a62c`, `27` pp., `55,654` chars, `57,448` B UTF-8, `5` hits — bib ref `[154]` only! **closes G2 residual**).
4. **`10.4230/lipics.stacs.2016.38`** (`659,941` B, SHA-256 `59828800829453b5193a8626e1fdeb00147fe737313586bce29139d6662768d9`, `13` pp., `44,649` chars, `45,910` B UTF-8, `7` hits — Hamilton cycles only).
5. **`arXiv:1805.03357`** (`364,443` B, SHA-256 `8fd226e54ed765c3f7909aaf2fbd5292e47302c6c92e6f54b92061904d74213a`, `26` pp., `86,206` chars, `90,337` B UTF-8, `7` hits — Łuczak–Szymańska MIS only).
*(Combined with G2 [`3` PDFs, `52` pp., `126,450` chars, `131,981` B UTF-8]: **`8` distinct OA PDFs, `155` pp., `418,147` chars, `433,105` B UTF-8**, all clean.)*

## 3. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `18` lines across `9/752` files (all unrelated: Hunt–Szymanski LCS, Szymanski hypercube routing).
- **`tools/isitsolved_watch.py query`:** `dmtcs.596`, `hal-00980762`, `Szymanska` -> empty; `strong coloring` -> `IIS-C-2523` (promise coloring) + `IIS-O-5360` (`(2+eps)`-flow) + unrelated reports.
- **`DataCite`:** `"10.46298/dmtcs.596"` (`0`), `"hal-00980762"` (`0`), `Szymanska AND hypergraph` (`3` — **closes G2 timeout**: `10.57709/7059867` 2015 matchings/tilings/Hamilton thesis, `stacs.2016.38` scanned above, `1805.03357` scanned above).
- **`HAL`:** `"dmtcs.596"` (`1` self), `"strong coloring" hypergraph` (`1` self).
- **`Zenodo` (quoted):** `"dmtcs.596"` (`0`), `"strong coloring" AND "3-uniform"` (`0`).
- **`Figshare`:** `"dmtcs.596"` (`5` noise), `"Szymanska" "hypergraph"` (`0`).
- **`HexagonMath`:** `dmtcs.596`, `Szymanska`, `strong coloring 3-uniform` -> `0 / 0 / 0`.
- **`LeftToSolve` (`?q=`):** `dmtcs.596` (`26` fuzzy, top = Erdős #596), `Szymanska` (`0`), `strong coloring 3-uniform` (`2338` fuzzy).
- **`arXiv` API:** `strong coloring + 3-uniform + degree` (`0`), `au:Szymanska + hypergraph` (`3`, all approximate counting of matchings).
- **`palomar_156.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), `0` hits.
- **`search_web` (`4` queries):** `10.34028/iajit/17/2/14` & `10.2478/ausi-2014-0022`, strong coloring 3-uniform `5-color`/Szymańska, `Pi_s^3` / `2/9` / `4/9`, Szymańska 2015–2024. Zero prior resolutions found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- Unread full texts: `Quaddoura 2020` (`10.34028/iajit/17/2/14`, $P_8$-free 2-colorability), `IPL 2012` (`10.1016/j.ipl.2012.08.011`) & `WG 2010` (`10.1007/978-3-642-16926-7_28`) (paywalled), `10.57709/7059867` (2015 thesis on matchings/tilings/Hamilton cycles), and `ausi-2014`'s `3` `OCv2` citers (unrelated independence-number paper).
- `GH` issues not re-run in G3 (G2 left `26/29` hits on `"strong coloring" "3-uniform"` uninspected); broad `LTS` tail; MathSciNet, Google Scholar not queried.
