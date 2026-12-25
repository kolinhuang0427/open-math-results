# Gate 3 Novelty Audit — `eguia-dmtcs626-dom-arboricity-bound` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior resolutions of Eguía–Soulignac 2013 §7 p. 72 third question found; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-3`, `check-1` `#3244`, `watch-1` `#3251`, and `audit-1` `#3346`)
- **Start UTC:** `2026-12-25T23:01:37Z`
- **End UTC:** `2026-12-25T23:02:39Z`
- **Target statement:** Martiniano Eguía and Francisco J. Soulignac, *"Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration"*, *DMTCS* **15:1** (2013), pp. 55–74 (`doi:10.46298/dmtcs.626`, `hal-00990606v1`, `arXiv:1103.1917v1`, `dmtcs:626`), §7 p. 72 third question: $o \in O(\alpha(G)m)$ and $o \in O(m^{3/2})$ for twin-free, triangle-free, $C_4$-dominated graphs.

## 1. Key Gate 3 Closures (Beyond `watch-1`'s Gate 2)

- **Closed `hal-00972306` (`doi:10.46298/dmtcs.440`, Groshaus–Szwarcfiter 2008, *On hereditary Helly classes of graphs*):** Resolved canonical Episciences PDF `https://dmtcs.episciences.org/440/pdf` (`HTTP 200`, `110,597` B; avoided Anubis `hal.science`). Full **`PDFKit` scan**: **`8` pp., `21,487` Swift chars, `21,872` B UTF-8** — `biclique-helly=21`, `0` hits on `arboricity`, `c4-dominated`, `m3/2`, `dom(`, `algorithm 6`, `soulignac`, `egu`, `twin-free`. Combined with `watch-1`'s `3` OA PDFs (`78` pp.: `1210.7269`, `1403.1628`, `2201.12610`) = **`4` distinct OA PDFs / `86` pp. clean**.
- **Author arXiv check (`au:Soulignac` + `domination`/`biclique`/`arboricity`):** `5` papers returned (`1103.1917v1` self, `1210.7269v2` scanned in G2, `1005.2211v1` dynamic arboricity 2010 predates 2013, `1808.09591v1` eternal dominating set for interval graphs, `1812.00689v1` total 2-domination of proper interval graphs) — none address §7 p. 72.
- **Citation graph:**
  - `Crossref` (`10.46298/dmtcs.626`): `HTTP 200`, `is-referenced-by-count = 0`, `update-to = None`.
  - `OpenCitations v2`: `dmtcs.626` (`0`), `arXiv.1103.1917` (`0`), `arXiv.1210.7269` (`0`).
  - `Semantic Scholar`: `DOI:10.46298/dmtcs.626` `HTTP 200` (`1/1` = `gst-1210.7269`, scanned in G2); `ARXIV:1103.1917` `HTTP 429` (stopped `S2` immediately).
- **Publisher landing & `arXiv` version:** `https://dmtcs.episciences.org/626` `HTTP 200` (`151,836` B, `errat=False`); `arXiv:1103.1917` still **`v1`**.

## 2. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.626" "hal-00990606" "1103.1917" "biclique-Helly" "C4-dominated" "Eguía" "Soulignac" "1210.7269" "hal-00972306"` | `1` unrelated hit (`IIS-C-5699`, `gst-1210.7269-star-chordal`) across `1/742` files (`0.23s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `biclique-Helly`, `C4-dominated`, `Soulignac`, `dmtcs.626`, `1103.1917` | `0` relevant (`C4-dominated` `1` unrelated TRIP-Stern report) |
| `lefttosolve.com/api/problems` | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `2,060` / `20` fuzzy noise |
| `hexagonmath.org/api/v1/works` | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `0` / `0` |
| `HAL` | `halId_s:hal-00972306`, `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `1` (`dmtcs.440`, scanned above) / `1` (self) / `2` (`self` + `dmtcs.440`) |
| `Zenodo` | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `0` / `0` |
| `Figshare` | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `5` (foraminifera/tissue noise) / `0` |
| `DataCite` | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `0` / `4` (self `1103.1917`, scanned `2201.12610`, 2x `dmtcs.440` scanned above) |
| `GitHub` issues | `"10.46298/dmtcs.626"`, `"biclique-Helly"` | `0` / `0` |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` hits |

- **Web searches (`3` `search_web` queries):** Checked `Soulignac` `biclique-Helly`/`domination`/`arboricity`/`m^{3/2}`/`Algorithm 6`, `C4-dominated` `triangle-free`/`twin-free`, and `On hereditary Helly classes of graphs` (`dmtcs.440`) — `0` prior resolutions found.

## 3. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `S2 ARXIV:1103.1917` returned `HTTP 429` (stopped immediately; `S2 DOI:10.46298/dmtcs.626` returned `200`, `1/1`, and `watch-1` hit `S2 ARXIV:1210.7269` `429`).
- `dmtcs.626` VoR diff vs `1103.1917v1` (not diffed byte-by-byte; VoR PDF verified in Pass 1).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
