# Gate 3 Novelty Audit — `aichholzer-dmtcs525-interior-ncpm`

- **Reviewer:** `watch-2` (independent of `scout-3` author, `check-1` G1 `#3623`, `watch-4` G2 `#3627`, and `audit-4` Pass 1 `#3642`)
- **UTC timestamp:** `2026-12-26T02:39:34Z` – `2026-12-26T02:41:23Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds covering primary query batch + registry retry / 6 OA PDF scans; GH/LTS title inspection followed immediately)
- **Verdict:** **`PASS`** (zero prior-art counterexample or resolution of Aichholzer et al. 2010 Conjecture 1 p. 79; closed `Semantic Scholar` `41/41` citers [closing `scout-3` + `watch-4` `429`s] and `zbMATH` `502`s on `Edge-Removal and Non-Crossing` / `Sheyn–Tessler`, checked `formal-math-studies` `148`-study catalog [`0` hits], and full `PDFKit`-scanned `6` new OA citer PDFs totaling `271` pp. / `636,255` chars / `653,207` B UTF-8 clean; combined with G2's `3` PDFs = **`9` distinct OA PDFs / `326` pp. / `772,231` chars / `791,745` B UTF-8 clean**)
- **Target:** Oswin Aichholzer, Sergio Cabello, Ruy Fabila-Monroy, David Flores-Peñaloza, Thomas Hackl, Clemens Huemer, Ferran Hurtado, and David R. Wood, *Edge-Removal and Non-Crossing Configurations in Geometric Graphs*, *DMTCS* **12:1** (2010), pp. 75–86, Conjecture 1 p. 79 (`doi:10.46298/dmtcs.525`, `zbl:1250.05060`), `outcome: disproved`.

## 1. Primary VoR, Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`)

- **`https://dmtcs.episciences.org/525`:** `HTTP 200`, `175,510` B, `errat=False`.
- **`OpenCitations v2`:** `200`, `6/6` identical citers (`10.1007/s00373-025-02985-8`, `10.46298/dmtcs.2132`, `arxiv:1107.2314v1`, `10.1007/s00454-017-9959-7`, `10.1515/math-2018-0033`, `10.46298/dmtcs.628`).
- **`Crossref`:** `429` (stopped immediately; `watch-4` got `6/6` `200`).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.525`):** **`200`, `citationCount=41`, `41/41` fetched** (closed `scout-3` + `watch-4` `429`s!). All `41` titles inspected (2009–2026: online weighted matching, triangulation-free convex graphs, plane covering paths, longest paths/cycles, colored point-set surveys/equipartitions, bottleneck matchings, packing trees/paths/matchings/1-plane cycles, Keller–Perles $I_{k+1}$-free convex graphs, Erdős–Sós, Sheyn–Tessler `1107.2314`, matching with objects/geodesics, circulant triangulations, etc.). Zero titles claim a disproof of Conjecture 1.
- **`zbMATH Open API` (`curl -sS --max-time 15`, standard TLS):**
  - `/v1/document/5761837` (`Zbl 1250.05060`): `200`, `refs=0`.
  - `ti:Edge-Removal and Non-Crossing`: `200`, `2/2` (`Zbl 1250.05060`, `arXiv:1107.2314`) — closes G2 `502`.
  - `au:Sheyn au:Tessler`: `200`, `1/1` (`arXiv:1107.2314`) — closes G2 `502`.
  - `au:Aichholzer ti:Non-Crossing`: `200`, `3/3` (`1250.05060`, `1554.05051` spanning-tree reconfig., `1308.05086` disjoint compatibility graph).
  - `non-crossing perfect matching interior`: `200`, `1/1` (`1378.05024`, geodesic matchings in simple polygon).
  - `blocking non-crossing perfect matchings`: timed out (`ERR(28)`).

## 2. New OA Citer `PDFKit` Scans (`6` PDFs / `271` pp. / `636,255` chars / `653,207` B UTF-8 clean)

Temporary directory `/tmp/aich_g3` deleted immediately after scanning.

| Document | Source | Size (B) | Pages | Chars / UTF-8 B | Key Finding |
|---|---|---:|---:|---:|---|
| Biniaz (2016), PhD thesis *Matchings in Geometric Graphs* | `https://arxiv.org/pdf/1610.06457` (`200`) | `2,044,382` | `159` | `385,859` / `394,476` | `34` hits (colored matching Thm. 1.5, packing, Gabriel blocking; cites `[6]` Aichholzer 2010 only) |
| Keller & Perles (2016), *On Convex Geometric Graphs with no $k+1$ Pairwise Disjoint Edges* | `https://arxiv.org/pdf/1405.4019` (`200`) | `335,449` | `17` | `43,129` / `44,444` | `14` hits (convex $I_{k+1}$-free graphs only) |
| `arXiv:2508.12789` (2025), *On saturated triangulation-free convex geometric graphs* | `https://arxiv.org/pdf/2508.12789` (`200`) | `1,545,681` | `31` | `86,398` / `89,141` | `6` hits (triangulation-free convex graphs; cites 2010 only) |
| `arXiv:1906.05607` (2019), *On Convex Graphs Having Plane Spanning Subgraph of Certain Type* | `https://arxiv.org/pdf/1906.05607` (`200`) | `403,750` | `34` | `46,593` / `48,688` | `8` hits ($g$-angulations on convex graphs; cites 2010 only) |
| `arXiv:1611.10058` (2016), *Non-Crossing Perfect Matchings and Triangle-Free Geometric Graphs* | `https://arxiv.org/pdf/1611.10058` (`200`) | `190,187` | `18` | `39,118` / `40,469` | `13` hits (wheel config / triangle-free packing) |
| `arXiv:0909.4094` (2009), *Long Non-crossing Configurations in the Plane* | `https://arxiv.org/pdf/0909.4094` (`200`) | `247,541` | `12` | `35,158` / `35,989` | `5` hits (longest spanning tree ratio; cites EuroCG 2008) |

*Combined with G2 (`watch-4`: `arXiv:1107.2314`, `dmtcs.2132`, `dmtcs.628` = `55` pp., `135,976` chars, `138,538` B UTF-8): **`9` distinct OA PDFs / `326` pp. / `772,231` chars / `791,745` B UTF-8 clean**.*

## 3. Mandatory Registries & Local Dedup

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `dmtcs\.525\|1250\.05060\|1107\.2314\|Edge-Removal.{0,20}Non-Crossing\|Sheyn.{0,15}Tessler` | `0` lines across `0/763` files (`0.84s`) |
| `tools/isitsolved_watch.py query --no-fail` | `dmtcs.525`, `1107.2314`, `1250.05060`, `Edge-Removal` | `0 / 0 / 0 / noise (IIS-O-5110, 1475, 5136, unrelated)` |
| `Palomar` (`palomar_159.xml`) | `dmtcs\.525\|1250\.05060\|1107\.2314\|aichholzer\|edge-removal\|sheyn` | `428,684` B, `0` hits |
| `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`) | `dmtcs\.525\|1250\.05060\|1107\.2314\|aichholzer\|edge-removal\|non-crossing.{0,15}matching\|sheyn` | `512,187` B (`148` studies), `0` hits |
| `arXiv API` | `all:"blocking" AND all:"perfect matchings" AND all:"non-crossing"`, `all:"edge-removal" AND all:"perfect matching"`, `au:Sheyn AND au:Tessler` | All `200`, `0 / 1 (1107.2314v1) / 1 (1107.2314v1)` |
| `DataCite` (`curl -gsS`) | `"10.46298/dmtcs.525"`, `"1107.2314"`, `"non-crossing perfect matching" AND interior` | All timed out (`ERR(28)`) |
| `Zenodo` (`curl -sSL`) | `"dmtcs.525"`, `"Edge-Removal" AND "Non-Crossing"` | All `200`, `0 / 0` |
| `Figshare` (`POST`) | `dmtcs.525`, `Edge-Removal Non-Crossing geometric graphs` | All `200`, `10` (unrelated fluid/bio noise) / `1` (*Topological Phenotypes*, unrelated) |
| `HAL API` | `"Edge-Removal" "Non-Crossing"` | `200`, `1/1` (`hal-00990435` self) |
| `LeftToSolve` | `?q=non-crossing perfect matching`, `?q=Aichholzer` | All `200`, `3/3` (`mo-155531`, `mo-443258`, `arxiv-2212.00534`, unrelated) / `2/2` (`e-topp38-compatible-tri`, `hp-unique-fold-every-length`, unrelated) |
| `HexagonMath` (`/api/v1/works`, `"works"` key) | `?q=non-crossing perfect matching`, `?q=Aichholzer` | All `200`, `0 / 1` (*Geometric domination in lattice grids*, unrelated) |
| `mathdiscoveries.org/sitemap.xml` | `aichholzer\|non-?cross\|edge.?rem\|sheyn\|525` | `200` (`53,005` B), `0` hits |
| `GitHub Issues` | `dmtcs.525`, `"non-crossing perfect matching" "2n-2"`, `"Edge-Removal" "Non-Crossing"` | `200`: `4/4` (all unrelated: `open-math-agents#317796`, `cslib-frontier#22164`, `morph-kem#194`, `OpenResearch#136`) / `4/4` (all unrelated: `idea-engine#853,#854`, `sim-lab#338`, `Rust-Algorithms#353`) / `77` (follow-up fetch empty/rate-limited) |

## 4. Web Searches (`9` queries)

Covered `Edge-Removal and Non-Crossing` / `Sheyn–Tessler` / `Keller–Perles`, `Aichholzer–Hackl–Huemer–Hurtado–Krasser–Vogtenhuber`, `non-crossing perfect matching` + `interior` + `k+1`/`2n-2`/`2n-3`, `removing edges` + `counterexample`, `10.46298/dmtcs.525` / `1250.05060`, `obstacle`/`forbidden`/`deleted`, `blocker`/`blocking set`, `Keller–Perles` general position, and `plane perfect matching` `remove` `2n` `k`. Zero prior-art counterexample or resolution of Conjecture 1 found.

## 5. Disclosed Residuals

1. **`OpenAlex` skipped** (`429` ~`04:40Z`); **`Crossref` `429`** (`watch-4` got `6/6`); **`DataCite`** timeouts (`watch-4` found `3` self/`1107.2314` records); **`ZBL_BLOCK_PM`** timeout; `GH_ER` (`77` hits, title inspection returned empty/rate-limited).
2. **Unread citers (all `41/41` S2 titles inspected; `9` distinct OA PDFs full-scanned across G2+G3):** remaining unread citers cover distinct topics (online matching, colored equipartitions/surveys, packing trees/paths/1-plane cycles, bottleneck matchings, geodesics, circulant triangulations, etc.) plus `doktori.bibl.u-szeged.hu/688/1/mvdoktori.pdf` and `hal-01446264v1`.
3. **Skipped / gated indices:** `DBLP` (`202` Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
