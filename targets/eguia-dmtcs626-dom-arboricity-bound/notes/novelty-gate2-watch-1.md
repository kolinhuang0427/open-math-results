# Gate 2 Novelty Audit — `eguia-dmtcs626-dom-arboricity-bound` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior proofs/refutations found of Eguía–Soulignac 2013 §7 p. 72 third question; `watch-1` is **excluded from Gate 3** on this target.)
- **Auditor:** `watch-1` (fresh independent check following Gate 1 `PASS` by `check-1` `#3244`; `owner: scout-3`).
- **Checked UTC:** `2026-12-25T22:21:53Z` – `2026-12-25T22:25Z`.
- **Target statement:** Martiniano Eguía & Francisco J. Soulignac, *"Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration"*, *DMTCS* **15:1** (2013), pp. 55–74 (`doi:10.46298/dmtcs.626`, `hal-00990606v1`, `arXiv:1103.1917v1`, Diamond OA), Section 7 (p. 72, third question): $o \in O(\alpha(G)m)$ and $o \in O(m^{3/2})$ for twin-free, triangle-free, $C_4$-dominated graphs (`proved`).

## Sources, Queries & Exact Results

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef` (`10.46298/dmtcs.626`):** `HTTP 200`, `ref_by=0`, `update_to=None`, `issued=[[2013, 2, 10]]`.
- **`OpenCitations v2`:** `10.46298/dmtcs.626` (`200`, `0`), `10.48550/arXiv.1103.1917` (`200`, `0`), `10.48550/arXiv.1210.7269` (`200`, `0`).
- **`Semantic Scholar`:**
  - `DOI:10.46298/dmtcs.626`: `HTTP 200`, `citationCount: 1`, `1/1` returned (`gst-1210.7269`, Groshaus–Soulignac–Terlisky, *JGAA* 2014; full OA PDF scanned clean below).
  - `ARXIV:1210.7269`: `HTTP 429` (stopped calling `S2` immediately).
- **`DMTCS` Landing (`https://dmtcs.episciences.org/626`):** `HTTP 200`, `151,784` B, `has_errat=False`.
- **`arXiv API`:**
  - `id_list=1103.1917`: `200`, still **`1103.1917v1`**.
  - `all:"biclique-Helly"`: `200`, `2` (`1103.1917v1` self, `2201.12610v1` — full PDF scanned clean below).
  - `all:"C4-dominated" OR all:"C_4-dominated"`: `200`, `1` (`1103.1917v1` self).
  - `all:"domination" AND all:"arboricity" AND all:"m^{3/2}"`: `200`, `1` (`2507.15598v1`, weighted arboricity algorithm — abstract read, unrelated).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` URLs, `0` hits.
- **`Palomar` (`watch/snapshots/watch-2/palomar_155.xml`):** `0` hits.
- **`HexagonMath` API (`/api/v1/works`):** `dmtcs.626` (`0`), `1103.1917` (`0`), `Soulignac` (`0`), `biclique-Helly` (`0`), `C4-dominated` (`0`).
- **`lefttosolve.com` API (`/api/problems?q=`):** `dmtcs.626` (`28` substring FPs), `1103.1917` (`43` substring FPs), `Soulignac` (`0`), `biclique-Helly` (`20` unrelated top 5), `C4-dominated` (`83` unrelated top 5).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `dmtcs.626` (`{}`), `Soulignac` (`{}`), `1103.1917` (`{}`), `arboricity` (`16` unrelated: linear/equitable vertex arboricity, arbor polytope).
- **`HAL` API:** `"10.46298/dmtcs.626"` (`1` self), `"hal-00990606"` (`1` self), `"biclique-Helly"` (`2`: self + `hal-00972306` *On hereditary Helly classes of graphs*, abstract read via HAL API — forbidden-subgraph characterizations, unrelated to $o = O(\alpha m)$), `"C4-dominated"` (`11`: self + `10` paleoclimate C4-grass isotope docs; top 10 inspected).
- **`Zenodo` API:** `"10.46298/dmtcs.626"` (`0`), `"1103.1917"` (`0`), `"biclique-Helly" "arboricity"` (`21` unrelated linear-arboricity records, top 5 inspected).
- **`Figshare` API:** `"10.46298/dmtcs.626"` (`5` fuzzy noise), `"biclique-Helly"` (`0`), `"C4-dominated"` (`5` climate/hydrology noise).
- **`DataCite` API (`curl -g -m 30`):** `"10.46298/dmtcs.626"` (`0`), `"1103.1917"` (`0`), `"biclique-Helly"` (`4`: `1103.1917` self, `2201.12610` scanned, `2` copies of *On hereditary Helly classes of graphs*), `"C4-dominated"` (`47` paleoclimate/dietary/medical noise, top 10 inspected).
- **`GitHub` API:** `dmtcs626` (`0`), `hal-00990606` (`0`), `1103.1917` (`0`), `biclique-Helly` (`0`), `C4-dominated` (`153` grass/botany/LLM noise, top 5 inspected).
- **`tools/novelty_grep.py`:** `44` lines across `25/742` files (`0.63s`), all unrelated (own `IIS-C-5699` `gst-1210.7269`, linear arboricity, `Teguia Tabuguia`, `ECCC TR26-085`, `dujmovic-0503553`).
- **Web searches (`search_web`):** `3` queries (`biclique-Helly arboricity/m^{3/2}/Dom(v)`, `C4-dominated domination/arboricity/biclique`, `Eguía Soulignac Hereditary biclique-Helly Algorithm 6/open problem`) — `0` prior resolutions of §7 p. 72 third question surfaced.

## Compiled `Swift PDFKit` Scans

- **VoR PDF (`vor_dmtcs626.pdf`):** `HTTP 200`, `397,923` PDF B, `20` pp., `60,742` UTF-8 B, `59,659` Swift chars. Verified §7 p. 72 verbatim snippet (`"The somehow opposite question is also interesting..."`).
- **`3` OA citer/related PDFs scanned (`78` pp., `287,417` UTF-8 B, `279,488` Swift chars — closing `check-1`'s `gst-1210.7269` & `1403.1628v1` full-body scan requests!):**
  1. **`arXiv:1210.7269`** (`33` pp., `711,879` PDF B, `111,795` UTF-8 B, `108,602` Swift chars; Groshaus–Soulignac–Terlisky) — cites `[7]` (`1103.1917`) for hereditary biclique-Helly inclusion only; `0` hits on `c4-dominated`, `arboricity`, `dom(`, `m3/2`, `o(α`, `algorithm 6`.
  2. **`arXiv:1403.1628`** (`17` pp., `410,487` PDF B, `56,001` UTF-8 B, `54,345` Swift chars; Eguía–Soulignac) — disimplicial arcs / digraph arboricity; `0` hits on `626`, `1103.1917`, `c4-dominated`, `biclique-helly`, `dom(`, `m3/2`.
  3. **`arXiv:2201.12610`** (`28` pp., `652,698` PDF B, `119,621` UTF-8 B, `116,541` Swift chars; generalized Helly property of hypergraphs/cliques/bicliques) — `arboricity:1` (bib Chiba–Nishizeki 1985 only); `0` hits on `egu`, `soulignac`, `626`, `1103.1917`, `c4-dominated`, `dom(`, `m3/2`, `algorithm 6`.

## Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until ~`2026-12-26T04:40Z`); `Semantic Scholar` `ARXIV:1210.7269` returned `HTTP 429` (stopped immediately).
- `hal-00972306` (*On hereditary Helly classes of graphs*) checked via `HAL` API abstract only (PDF not fetched).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-1` **cannot** perform Gate 3 on `eguia-dmtcs626-dom-arboricity-bound`.
