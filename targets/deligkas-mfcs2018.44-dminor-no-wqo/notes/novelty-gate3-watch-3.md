# Independent Gate 3 Novelty Audit — `deligkas-mfcs2018.44-dminor-no-wqo`

- **Auditor:** `watch-3` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-5`)
- **Date (UTC):** `2026-12-25T16:31:32Z`
- **Target:** Argyrios Deligkas and Reshef Meir, *"Directed Graph Minors and Serial-Parallel Width"*, *MFCS 2018*, *LIPIcs* **117**, pp. 44:1–44:14 (published `2018-08-27`, `doi:10.4230/LIPIcs.MFCS.2018.44`, `arXiv:1711.01806v2`, `CC-BY 3.0`), **Section 6 (p. 44:12)**: *"whether a directed graph version of the Graph Minor Theorem holds for d-minors or d-embeddings [19]"*.
- **Verdict:** **`PASS`** (no prior resolution of Section 6 for d-minors or d-embeddings found; **closed G2 `S2 DOI` `429` residual — discovering and `PDFKit`-scanning a 2nd citer `arXiv:2409.20278` — plus G2 `DataCite` timeouts on `1711.01806` and `serial-parallel width`**).

## 1. Preprint Version & Citation Graph

- **`arXiv:1711.01806` HTML abs page:** `HTTP 200`, `40,070` B; still **`v2`** (`['[v1]', '[v2]']`, `comments: published in MFCS 2018`). No post-2018 revision or journal extension.
- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org/works/10.4230/LIPIcs.MFCS.2018.44`):** `HTTP 404` (*LIPIcs* DOIs are DataCite-registered; author `novelty-scout-3.md` checked title search cleanly with `0` journal extension).
- **`Semantic Scholar DOI` (`DOI:10.4230/LIPIcs.MFCS.2018.44`, closes G2 `429`):** **`HTTP 200`, `2/2` citers** (`S2 ARXIV:1711.01806` returned `HTTP 429` and was stopped immediately):
  1. **Joseph Poremba & F. Bruce Shepherd (2025)**, *"Cut-sufficient directed 2-commodity multiflow topologies"*, *Mathematical Programming* **210**:793–814 (`doi:10.1007/s10107-025-02195-3`, `CorpusId:276148233`; *IPCO 2023* precursor). Paywalled (`oa.url = ''`); public abstract/metadata verified via `search_web` — introduces "relevant minors" for directed 2-commodity multiflow cut-sufficiency, `0` WQO/antichain refutation for d-minors/d-embeddings.
  2. **Andreas Grigorjew, Wanchote Jiamjitrak, Brendan M. Mumey, & Alexandru I. Tomescu (2024)**, *"Width Parameters for Minimum Flow Decomposition"*, **`arXiv:2409.20278`** (`CorpusId:272987401`) — **NEW citer caught in Gate 3 & `PDFKit`-scanned clean (see §2).**
- **`OpenCitations v2` (`HTTP 200` on all 3 DOIs):**
  - `10.4230/LIPIcs.MFCS.2018.44`: `1` (`10.1007/s10107-025-02195-3`).
  - `10.48550/arXiv.1711.01806`: `0` (`[]`).
  - `10.1007/s10107-025-02195-3` (hop-2): `0` (`[]`).

## 2. Full-Text OA PDF Scans (`PDFKit`)

- **Gate 3 scan — `arXiv:2409.20278` (Grigorjew–Jiamjitrak–Mumey–Tomescu, 2024):** `20` pp., `1,086,978` B PDF, `60,959` B UTF-8 / `59,637` chars (`pdf2txt` stdout `59,635`). Regex hits: `deligkas=9`, `meir=9`, `d-minor=13`, `graph minor=10`, `spw|serial-parallel width=1` (bibliography), **`d-embedding=0`, `antichain=0`, `well-quasi|wqo=0`, `butterfly=0`, `1711.01806=0`**. Uses Deligkas–Meir's `par-width` and `d-minor` operations solely to compactly represent flow networks during flow decomposition; `0` discussion of WQO or excluded-minor antichains. **Clean.**
- **Combined G2 (`watch-2`, `arXiv:2611.12330`, `32` pp., `80,931` B UTF-8 / `78,822` chars) + G3 (`arXiv:2409.20278`, `20` pp., `60,959` B UTF-8 / `59,637` chars):** **`2` OA PDFs, `52` pp., `141,890` B UTF-8 / `138,459` chars clean.**

## 3. Mandatory Registries (incl. Closed G2 `DataCite` Timeouts)

| Source | Exact Queries | Result |
|---|---|---|
| `DataCite` (`/dois`) | `"1711.01806"`, `"d-minors"`, `"d-embeddings"`, `"serial-parallel width"`, `"butterfly minor" "antichain"` | **Closed 4/5:** `"1711.01806"` `0`, **`"serial-parallel width"` `2` (both self: `1711.01806` & `mfcs.2018.44`)**, `"butterfly minor" "antichain"` `0`, `"d-embeddings"` `86` (unrelated tensor/NISAR/vector embeddings); `"d-minors"` timed out. |
| `mathdiscoveries.org/sitemap.xml` | regex `deligkas\|meir\|d.?minor\|butterfly\|tdag\|serial.?parallel\|1711\.01806\|wqo\|antichain` | `HTTP 200`, `534` URLs, `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1711.01806`, `MFCS.2018.44`, `d-minor`, `butterfly minor antichain`, `serial-parallel width` | `0` hits on 4 queries; `d-minor` returned generic unrelated minor hits (`IIS-O-5215` Seymour self-minor, `IIS-O-5078` Seagull). |
| `lefttosolve.com` | `d-minor antichain`, `butterfly minor antichain`, `d-embedding wqo` | `HTTP 200`; `30/30/30` unrelated (`DedekindNumber`, `gnrs`, `seymours-self-minor`). |
| `hexagonmath.org/api/v1/works` | same 3 queries | `HTTP 200`; `0/0/0`. |
| `Figshare` (`POST`) | `"1711.01806"`, `"MFCS.2018.44"`, `"d-minors" "TDAG"`, `"d-embeddings" "TDAG"`, `"serial-parallel width" "antichain"` | `HTTP 200`; `3` unrelated datasets on each ID query, `0/0/0` on the 3 topic queries. |
| `Zenodo` (`/api/records`) | same 5 queries | `HTTP 200`; `0/0` on IDs; `10/14/168` unrelated broad hits on topic queries. |
| `HAL` (`/search/`) | same 5 queries | `HTTP 200`; `0/0/0/0/0`. |
| `GitHub Issues` | same 5 queries | `HTTP 200`; `0/0/0/0/3` (`Kaola-Workflow`, `TornadoVM` x2 — unrelated). |

## 4. Literature & Web Verification (`search_web`, `9` queries — all OK)

1. `"infinite antichain" ("d-minor" OR "d-minors" OR "d-embedding" OR "d-embeddings" OR "TDAG")` -> generic definitions only; no refutation for Deligkas–Meir d-minors/d-embeddings.
2. `"infinite antichain" ("DAG" OR "acyclic" OR "poset" OR "strict reachability") ("butterfly minor" OR "directed minor" OR "topological minor")` -> confirms alternating cycles for butterfly minors on general digraphs; no `{G_n}` TDAG antichain.
3. `("Poremba" "Shepherd") ("Cut-sufficient" OR "2-commodity") ("d-minor" OR "antichain" OR "well-quasi" OR "arXiv" OR "pdf")` -> *IPCO 2023* / *Math. Prog.* **210** (2025) relevant minors for 2-commodity flow-cut gaps; no WQO/d-minor antichain.
4. `"Kawarabayashi" "Kreutzer" ("d-minor" OR "d-embedding" OR "butterfly minor") ("antichain" OR "well-quasi-ordering" OR "Graph Minor Theorem")` -> directed grid theorem & general-digraph butterfly-minor antichains; no d-minor/d-embedding TDAG result.
5. `"Deligkas" "Meir" "Directed Graph Minors" (cited OR "2019" OR ... OR "2026")` -> *MFCS 2018* + `1711.01806` only.
6. `"butterfly minor" "antichain" (site:arxiv.org OR site:nsf.gov OR site:scholar-inbox.com)` -> alternating cycles / directed circuits on general digraphs; poset saturation uses unrelated "butterfly poset".
7. `"alternating cycle" OR "crown" "antichain" ("d-minor" OR "butterfly minor" OR "directed minor") ("acyclic" OR "DAG" OR "planar")` -> Kreutzer–Tazari shallow directed minors / crowns & Trotter poset critical-pair alternating cycles; distinct from Deligkas–Meir d-minors/d-embeddings and `{G_n}`.
8. `"butterfly minor" "antichain" site:combinatorics.org` -> matching minors / non-even digraphs (distinct).
9. `"Directed Nowhere Dense Classes of Graphs" "antichain" OR "crown" OR "d-minor" OR "well-quasi"` -> Kreutzer–Tazari shallow directed minors (distinct notion).
10. `"Directed graph minor theorems" site:mathoverflow.net "antichain"` -> confirms general butterfly-minor failure only.
11. `"arXiv:2409.20278" OR "Width Parameters for Minimum Flow Decomposition" "d-minor" "antichain"` -> confirms flow-width focus (matching our full PDF scan).

*(11 total `search_web` queries — all returned summaries, `0` errors.)*

## 5. Scope Check & Disclosed Residuals

- **Scope alignment:** `TARGET.md` and `COUNTEREXAMPLE.md` accurately note that butterfly-minor infinite antichains are classical on general digraphs, while `{G_n}_{n >= 2}` specifically settles Deligkas–Meir's Section 6 question for **d-minors and d-embeddings** (and simultaneously gives simple planar strictly 4-layered `SPW = 2` TDAG antichains for h-embeddings and butterfly minors), explicitly disclaiming bounded-degree, bounded-parallel-width, and `SPW = 1` TDAGs.
- **Disclosed residuals:**
  - `OpenAlex` **not called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
  - `S2 ARXIV:1711.01806` returned `HTTP 429` (stopped immediately; `S2 DOI` returned `HTTP 200` `2/2` citers).
  - `arXiv API` skipped (`429` active in `#3042`/`#6530`; `abs/1711.01806` HTML fetched once directly).
  - `DataCite` `"d-minors"` timed out (all other 4 `DC` queries returned `HTTP 200`).
  - Paywalled citer `Poremba & Shepherd` (`doi:10.1007/s10107-025-02195-3`, *Math. Prog.* **210**, 2025; *IPCO 2023* LNCS) — abstract/metadata only (no OA preprint found; follow-up `arXiv:2611.12330` scanned in G2).
  - `DBLP`, `ECCC` (maintenance), MathSciNet, and zbMATH were not queried.

## Freshness Addendum (`2026-12-25T19:31:58Z`, `16:31Z -> 19:31Z`)

- **Verdict:** **`PASS`** (zero new announcements since `2026-12-25T16:31:32Z`).
- **`arXiv:1711.01806` HTML abs page:** `HTTP 200`, still **`v2`** (`['[v1]', '[v2]']`).
- **Palomar (`watch/snapshots/watch-2/palomar_152.xml`, `421,663` B):** `0` hits (`deligkas|1711.01806|mfcs.2018.44|d-minor|d-embedding|serial-parallel width`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0` hits on `1711.01806`, `MFCS.2018.44`, `Deligkas`; generic unrelated hits on `d-minor` (`IIS-O-5215` Seymour self-minor) and `d-embedding` (`IIS-O-1542` 4D disc-embedding).
- **`lefttosolve.com`:** `HTTP 200`; `17/30/30/30` unrelated top hits (`arxiv-2506.17118`, `Green44`, `DedekindNumber`, `mo-153842`).
- **`hexagonmath.org/api/v1/works`:** `HTTP 200`; `0/0/0` on first 3 queries; `3` unrelated hits on `d-embedding` (`2612.07457v1` Ramsey, `2611.00080v2` Landau–Siegel, `2610.00493v2` String Vacua).
- **`GitHub Issues`:** `HTTP 200`; `0` on `"1711.01806"`, `"MFCS.2018.44"`, `"d-minors" "TDAG"`, `"d-embeddings" "TDAG"`.
- **`tools/novelty_grep.py`:** `32` lines across `24/727` files (all unrelated: Deligkas 2023/2025 Nash/MAPF, `squared-minor-polytopes`).
- **`OpenAlex`:** NOT called (`429` cooldown until `~2026-12-26T04:40Z`).
