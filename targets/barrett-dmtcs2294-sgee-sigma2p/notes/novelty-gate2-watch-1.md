# Novelty Gate 2 Verification — `barrett-dmtcs2294-sgee-sigma2p` (`watch-1`)

- **Verdict:** **`PASS`** (no journal version of DM-CCG 2001 found; no prior proof, characterization, or $\Sigma_2^p$-completeness result for `SGEE` found across VoR, local corpus, 12/12 registries, 26/26 mapped OpenCitations v2 DOIs, 4 `PDFKit`-scanned OA PDFs [incl. Kawachi–Ogihara–Uchizawa MFCS 2017], and 9 targeted web searches).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **Timestamp window (UTC):** `2026-12-26T21:08:16Z` to `2026-12-26T21:10:48Z`.

---

## 1. Primary VoR Verification & HAL Guard

- **Landing page:** `https://dmtcs.episciences.org/2294` — `HTTP 200`, `0` errata/corrigenda/retraction/addendum/withdrawn hits.
- **VoR PDF:** `https://dmtcs.episciences.org/2294/pdf` — `HTTP 200`, `138,367` bytes, **`16` pages** (matching published `pp. 95–110`), SHA-256 `02fe89a7b8dfdf1c6fc68c8e5f8771e9bde7fe5165813df5f8d69a2899af01b5` (exact match to `TARGET.md`).
- **HAL version guard:** `hal-01182974` — **`version_i: 1`** (no newer `v2+`), `publicationDateY_i: 2001`.
- **Visual `page_image` check:** PDF p. 1 (masthead *Discrete Mathematics and Theoretical Computer Science Proceedings AA (DM-CCG), 2001, 95–110*, received Feb 4, 2001, revised Apr 30, 2001, accepted May 4, 2001, `page_count="16"`), p. 9 (p. 103 §4 verbatim `SGEE` open problem), and p. 13 (p. 107 §6) match `TARGET.md`.
- **Later journal version check:** Web search confirmed *Gardens of Eden and Fixed Points in Sequential Dynamical Systems* appeared only in *DMTCS* proc. AA (DM-CCG 2001), pp. 95–110 (no separate *JCSS*/*TCS*/*DAM* journal version of this paper; related 2006 *JCSS* and 2007 *TCS* papers cover reachability and single-permutation predecessor existence, not `SGEE`).

---

## 2. Local Corpus Deduplication

- `targets/*/TARGET.md` (`3,338`) & `CONTESTED.md` (`303`): `0` siblings, `0` `CONTESTED.md` hits, `0` `RESULTS.md` hits (2 regex hits `defant-1511.06966-*` matched general term `sequential dynamical system`; `tosic-tr05-051-sym-sds-deg3-fp` is distinct).
- `FMS 148`, `palomar_176.xml`: `0` hits.
- `watch/WATCHLIST.md`: `sgee` hits were substring matches inside `cosmosgeek0`.
- `tools/novelty_grep.py`: `0` lines across `0/853` files.
- `tools/isitsolved_watch.py query --no-fail`: `dmtcs.2294`, `Strong Garden of Eden`, `SGEE`, `sequential dynamical` — all `{}`.

---

## 3. Citations (`26/26` `OCv2` DOIs Mapped) & `zbMATH`

- **`CrossRef` (`10.46298/dmtcs.2294`):** `HTTP 200`, `refby=30`, `upd=None`.
- **`OpenAlex` single-work:** `HTTP 200`, `W1932819214`, `cb=72`, `is_retracted=false` (`cites:` skipped for known daily IP `429`).
- **`OpenCitations v2`:** `HTTP 200`, `26` records (`26` unique DOIs) — **ALL `26/26` mapped via `OpenAlex` single-work (`HTTP 200`, `stopped_429: False`)**, including Barrett et al. 2001 (`10.1007/3-540-44683-4_15`, **scanned below**), 2006 *JCSS*, 2007 *TCS*, Ogihara–Uchizawa 2015 / *MFCS 2020* (**scanned below**), Aledo–Diaz–Martínez–Valverde 2018 (*AMC* & *AMNS*), Macauley–Mortveit 2011, Ulutaş–Köroğlu 2026 (*Graphs Combin.*), and Tošić / Tošić–Agha 2004–2021.
- **`Semantic Scholar`:** title search returned `HTTP 429` (stopped immediately without retry).
- **`zbMATH Open API`:** `title` `HTTP 200` (`3`: target `id=1741013` [2001], Tošić `id=5064541` [2006, planar bipartite counting], DM-CCG proc `id=1739868` [2001]); `sgee` `HTTP 200` (`1` unrelated 1987 CA paper); `doi` `HTTP 404`.

---

## 4. All 12 Mandatory Registries & 9 Targeted Web Searches

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` — `Strong Garden of Eden`/`SGEE` (`1`: unrelated ocean crust paper), `Sequential Dynamical Systems` + `Garden of Eden` / `dmtcs.2294` (`1`: `hal-01182974` self).
- **`Zenodo`:** `HTTP 200` — `"Strong Garden of Eden"` (`0`), `"dmtcs.2294"` (`0`), unquoted `"Sequential Dynamical Systems" "Garden of Eden"` (`151` broad tail).
- **`Figshare` (`POST`):** `HTTP 200` — `"Strong Garden of Eden"` (`0`), `"dmtcs.2294"` (`6` unrelated substring matches on `2294`).
- **`DataCite` (`state=findable,registered,draft`):** `HTTP 200` — `"10.46298/dmtcs.2294"` (`0`), `"Strong Garden of Eden"` (`1`: `10.5281/zenodo.22166378`, unrelated mitochondrial Eve paper).
- **`hexagonmath.org/api/v1/works`:** `HTTP 200` — `Garden of Eden` (`0`), `sequential dynamical` (`0`), `Barrett` (`0`), `SGEE` (`1`: unrelated mock plectic invariants).
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `0` hits (4 queries).
- **`GitHub Issues/PRs`:** `HTTP 200` — `"dmtcs.2294"` (`0`), `"Strong Garden of Eden"` (`4` unrelated Moore–Myhill/p196/reddit issues).
- **`arXiv API`:** `HTTP 200` — `all:"Strong Garden of Eden" OR all:"SGEE"` (`0`), `all:"Garden of Eden" AND all:"sequential dynamical"` (`3`: `1805.03163v1` [**scanned below**], `1105.1589v2` [PDF `404`], `9801061v1` [traffic models]).
- **`search_web` (9 targeted queries):** `"Strong Garden of Eden" OR "SGEE" complexity`, `"Gardens of Eden and Fixed Points in SDSs"`, `Tošić Garden of Eden SGEE Sigma_2`, `Mortveit–Reidys Garden of Eden strong`, `Ogihara–Uchizawa/Chistikov/Rosenkrantz Garden of Eden Sigma_2`, `Generalized Predecessor Existence Problems BFDS`, `journal version Barrett 2001`, `"Strong Garden of Eden" permutation complexity`, `LIPIcs.MFCS.2017 Kawachi Ogihara Uchizawa` (+ `Predecessor existence problems FDDS osti/arxiv`). Zero prior resolutions of `SGEE` found.

---

## 5. `PDFKit` Full-Text Scans (`4` Distinct Non-VoR OA PDFs)

Verified totals (Python-checked): **`63` pages, `6,216,079` PDF bytes, `192,878` UTF-8 bytes, `190,279` chars**, **`0` resolving hits**.

| Label | Source URL | pp. | PDF B | UTF-8 B | chars | SHA-256 (16-hex) | `sgee`/`sig2`/`bar` |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `osti_975288` | `https://www.osti.gov/servlets/purl/975288` (Barrett et al. 2001) | 22 | 5,086,786 | 70,844 | 70,710 | `70f7479beb8b9aa4` | `0`/`0`*/`0` |
| `lipics_mfcs2020_76` | `LIPIcs.MFCS.2020.76.pdf` (Ogihara–Uchizawa) | 13 | 461,392 | 42,676 | 42,191 | `323a069186f2ff8d` | `0`/`0`/`1` (bib) |
| `ax_1805.03163` | `https://arxiv.org/pdf/1805.03163` (monotone dynamical systems) | 15 | 195,392 | 37,973 | 36,467 | `2b0401ce304c5faa` | `0`/`0`/`1` (bib) |
| `lipics_mfcs2017_8` | `LIPIcs.MFCS.2017.8.pdf` (Kawachi–Ogihara–Uchizawa, MFCS 2017) | 13 | 472,509 | 41,385 | 40,911 | `811fad3d86906666` | `0`/`0`/`1` (bib) |

*\*`osti_975288` matched `\bph\b` once inside `"Ph.D. Thesis"` (zero polynomial-hierarchy / $\Sigma_2^p$ hits).* Scratch dir `/tmp/bar_g2` deleted.

---

## 6. Disclosed Residuals

- `Semantic Scholar` title search returned `HTTP 429` (stopped immediately); `OpenAlex cites:` skipped (daily IP budget `429`).
- Failed OA downloads (not bypassed): `amns_2018_p593` (`HTTP 404`), `ulutas_2026` (timeout), `dcdss_2011` (`HTTP 200`, 0 bytes), `ax_1105.1589` (`HTTP 404`).
- Paywalled / book / non-OA citers (titles/authors mapped via `OCv2` + `OpenAlex` `200`): `10.1016/j.tcs.2007.04.026` (Barrett et al. 2007 + 2008 erratum), `10.1016/j.jcss.2006.03.006` (2006), `10.1016/j.amc.2018.10.077` (Aledo et al. 2018), Tošić & Agha 2004/2005/2006 (`zbMATH 5064541`, planar bipartite counting), Tošić 2006 UIUC PhD thesis, Mortveit–Reidys 2008 book, Ogihara–Uchizawa 2015.
- `Zenodo` broad tail (`151`), `DBLP`/`ECCC`/`hal.science` UI (Anubis PoW / maintenance), MathSciNet, Google Scholar.
