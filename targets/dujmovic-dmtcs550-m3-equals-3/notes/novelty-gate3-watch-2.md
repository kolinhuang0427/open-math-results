# Gate 3 Independent Novelty Audit — `dujmovic-dmtcs550-m3-equals-3`

- **Verdict:** **`PASS`** (ready to publish; no prior-art collision found)
- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1`, `watch-4` [G2], and `audit-5` [Pass 1/2])
- **UTC timestamp:** `2026-12-25T22:47:15Z` – `2026-12-25T22:50Z`
- **Target:** `targets/dujmovic-dmtcs550-m3-equals-3/` (`doi:10.46298/dmtcs.550`, `hal-00990475`, `arXiv:0911.4162v1`, *DMTCS* **13:3** (2011) 39–44, §1 p. 40 conjecture $m(3) = 3$).

## 1. Precursor Expansion & Closed Gate 2 Residuals (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **Precursor `Vandenbussche, West & Yu (2009)`, *On the Pagenumber of $k$-Trees*, *SIAM J. Discrete Math.* 23(3):1455–1464 (`doi:10.1137/080714208`):**
  - `OCv2`: `HTTP 200`, `10` citers.
  - `S2 DOI:10.1137/080714208`: `HTTP 200`, `cc=14` (`14/14` retrieved, `+4` beyond `OCv2`):
    - **New OA PDFs scanned below:** `arXiv:2610.18071` (*Capacitated Stack and Queue Layouts*), `arXiv:2607.19968` (*Stack and Queue Layouts with Defects*, GD 2026), `arXiv:2211.04732` / `theoretics.25.25` (*FOCS 2023*, DAG outerplanar stack number), `arXiv:1907.09994` (*GD 2019*, *Local and Union Page Numbers*).
    - **Already scanned by `scout-3` / `watch-4`:** `arXiv:2202.05327`, `dmtcs.550` (self).
    - **Closed / unretrieved:** `uOttawa 2020` thesis (`10.20381/ruor-24581`, connection error `st=-1`, not bypassed), `Binucci+ 2015/2018` (`10.1007/978-3-319-29516-9_4` / *EJC*), `Ozeki–Nakamoto–Nozaki 2019` (`10.1137/16m1076174`), `Nakamoto–Nozaki 2016` (`10.1016/j.disc.2016.05.006`), `Nakamoto–Ota–Ozeki 2012` (`10.1137/100794651`), `Forest Stack Layouts` (2022, no DOI/arXiv), `CorpusId 51948395` (2016), *SIDMA* bibliography (2012).
- **Closed `10.7155/jgaa.00526` VoR PDF (`https://jgaa.info/index.php/jgaa/article/download/paper526/2412`):** `18` pp., scanned below (cites `dmtcs.550` in bib `[13]` only).
- **Closed `Zenodo 21622662` (*Weighted Book Thickness*, GD 2026):** metadata checked (`pub=2026-05-13`): planar graphs $n \le 9$ (`wbt=wbt2`) and a 99-vertex 2-tree; unrelated to $m(3)=3$.
- **Freshness checks:**
  - `dmtcs.episciences.org/550`: `HTTP 200`, `150,670` B, `has_erratum=false`.
  - `arXiv:0911.4162`: still **`v1`** (`2009-11-21T05:39:48Z`).
  - `arXiv API` extra queries (`5/5` `HTTP 200`): `all:"Vandenbussche" AND all:"stack"` (`0`), `all:"Vandenbussche" AND all:"book thickness"` (`1` self), `all:"smooth" AND all:"degree-4" AND all:"tree"` (`1` self), `all:"3-tree" AND all:"stack number"` (`1`: `2107.13658v2`, scanned in G2), `all:"3-tree" AND all:"book thickness"` (`1` self).
  - `tools/novelty_grep.py "dmtcs.550" "hal-00990475" "0911.4162" "m(3)" "Vandenbussche"`: `0` lines across `0/742` files (`0.25s`).
  - `palomar_155.xml`: `0` hits across all `8` terms; `isitsolved.com` local Sweep 155 snapshots: `0` hits.

## 2. `PDFKit` Scans (`5` new OA PDFs, `132` pp., `385,313` Python chars / `404,307` UTF-8 B; `/tmp/dujm_g3` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`m(3)` / `smooth` / `vwy` / `dmtcs550` / `3-tree` / `1067`) |
|---|---:|---:|---:|---|
| `arxiv_1907_09994.pdf` | 14 | 34,321 | 35,025 | `0 / 0 / 1 / 0 / 1 / 0` (bib cite only) |
| `arxiv_2211_04732.pdf` | 33 | 92,249 | 101,588 | `0 / 1 / 1 / 0 / 4 / 0` (bib cite only) |
| `arxiv_2607_19968.pdf` | 38 | 113,058 | 116,955 | `0 / 0 / 1 / 0 / 5 / 0` (bib cite only) |
| `arxiv_2610_18071.pdf` | 29 | 97,239 | 100,825 | `0 / 0 / 1 / 0 / 1 / 0` (bib cite only) |
| `jgaa_paper526.pdf` | 18 | 48,446 | 49,914 | `0 / 0 / 0 / 1 / 0 / 0` (bib `[13]` only) |
| **G3 Total (`5` PDFs)** | **132** | **385,313** | **404,307** | **All clean** *(combined w/ `scout-3` `5` + `watch-4` `3` = **`13` distinct OA PDFs** clean)* |

## 3. Web Searches (`7` queries)

Queries run: `"Vandenbussche" "West" "Yu" "2009" "book thickness" OR "stack number" "k-trees" doi`, `"Dujmović" "Wood" "m(3)" OR "smooth degree-4" OR "smooth degree-3" "3-tree"`, `"On the Book Thickness of k-Trees" "m(3)" OR "conjecture" "3-tree" "4"`, `"Bannister" "2015" "Lower Bounds and Fixed-Parameter Tractability of Drawing Graphs" "m(3)" OR "3-tree" OR "smooth"`, `"Binucci" "1-Page and 2-Page Drawings" "m(3)" OR "Dujmović" "Wood" "2011"`, `"10.1137/080714208"`, `"Dujmović" "Wood" "2007" "smooth degree-5" OR "book thickness" "k-tree" doi`.

- Confirmed *DCG* 2007 precursor (`10.1007/s00454-007-1318-7`), *SIDMA* 2009 precursor (`10.1137/080714208`), and *DMTCS* 2011 conjecture $m(3) = 3$ still reported open; zero prior resolutions found.

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `Crossref` skipped (active `429` observed 5 min prior on `dmtcs.623`; `watch-4` recorded `CR=0` on `dmtcs.550`).
2. `uOttawa 2020` thesis (`10.20381/ruor-24581`) failed with `st=-1` (not bypassed).
3. Closed / unretrieved citers: `Binucci+ 2015/2018`, `Bannister 2015` thesis, `Ozeki–Nakamoto–Nozaki 2019`, `Nakamoto–Nozaki 2016`, `Nakamoto–Ota–Ozeki 2012`, `SOSA 2026` VoR diff vs `2511.09707`, `Forest Stack Layouts` (2022).
4. `DBLP` / `ECCC` / `hal.science` Anubis PoW / MathSciNet / zbMATH / Google Scholar not bypassed.
