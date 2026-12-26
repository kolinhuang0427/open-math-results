# Gate 2 Independent Novelty Check — `hefetz-mfcs2018.35-simple-greedy-5-3`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:42:12Z` (initial sweep `2026-12-25T16:40:49Z`; `OCv2`/PDF/Warwick follow-up `2026-12-25T16:42:12Z`)
- **Target:** `targets/hefetz-mfcs2018.35-simple-greedy-5-3/` (`owner: scout-3`, `status: candidate`)
- **Primary source:** Dan Hefetz, Orna Kupferman, Amir Lellouche, and Gal Vardi, *"Spanning-Tree Games"*, *MFCS 2018*, *LIPIcs* Vol. **117**, pp. 35:1–35:16 (`2018-08-27`), `doi:10.4230/LIPIcs.MFCS.2018.35`, `urn:nbn:de:0030-drops-96171`, `CC-BY 3.0` (no journal extension found).
- **Exact claim checked:** §7 p. 35:14 open problem — exact competitive ratio of greedy max strategies on connected simple weighted graphs equals **`5/3`** (`< 2`), plus tie-free strictly positive distinct-weight corollary (`sup = 5/3`).

## 1. Citation Graph Catch & `PDFKit` Full-Text Scans (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`CR`, `10.4230/LIPIcs.MFCS.2018.35`):** `HTTP 404` (*LIPIcs* registers DOIs with DataCite).
- **OpenCitations v2 (`OCv2`, `opencitations.net/index/api/v2/citations/`):**
  - `doi:10.4230/LIPIcs.MFCS.2018.35`: `HTTP 200`, `n=0` *(note: initial typo `api.opencitations.net` returned `404`; fixed URL verified `200`)*.
  - `doi:10.37236/12569` (citer below): `HTTP 200`, `n=0`.
- **Semantic Scholar (`S2 DOI:10.4230/LIPIcs.MFCS.2018.35`):** `HTTP 200`, **`cc=1`, `got=1`** — caught **1 citer missed by `scout-3`**:
  - **Patrick Bennett and Alan Frieze (2025), *"Weighted Tree Games"***, *The Electronic Journal of Combinatorics* **32(2)** `#P17`, `doi:10.37236/12569`, `arXiv:2311.11154` (published `2025-04-25`; `CR 12569` `HTTP 200, ref_by=0, update_to=None`; `S2 12569` `HTTP 200, cc=0`; `OCv2 12569` `HTTP 200, n=0`).
  - Subsequent `S2_SEARCH` returned `HTTP 429` -> stopped S2 immediately.

### `PDFKit` Scans (`2` OA PDFs, `17` pp., `42,216` Swift chars / `43,791` B UTF-8 — both clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| *E-JC* `v32i2p17` (`10.37236/12569`, VoR) | 10 | 22,936 | 23,614 | `hefetz:4`, `kupferman:2`, `lellouche:2`, `vardi:2`, `mfcs:1`, `open problem:1` — cites `[8]` (MFCS18) in passing only as worst-case analogue to random-cost Maker–Breaker complete-graph trees; `0` hits on `5/3`, `competitive`, `simple graph`, `parallel edge`, `girth`. Clean. |
| `arXiv:2311.11154` (preprint) | 7 | 19,280 | 20,177 | `hefetz:4`, `kupferman:2`, `lellouche:2`, `vardi:2`, `mfcs:1`, `greedy:4` (all Maker–Breaker random-cost `K_n` asymptotic `(b+1)ζ(3)`). `0` hits on `5/3`, `competitive`, `simple graph`, `parallel edge`, `girth`. Clean. |
| **G2 Total (`2` OA PDFs)** | **17** | **42,216** | **43,791** | **All clean** |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/712` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs; `4` unrelated `greedy` URLs (`adaptive-greedy-rejection-sampl-synthesis`, `greedy-3k-plus-1-never-stops`).
- **`palomar_149.xml`:** `0` hits across `hefetz`, `kupferman`, `spanning-tree game`, `mfcs.2018.35`, `lellouche`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'MFCS.2018.35'={}`, `'Hefetz'={}`, `'Spanning-Tree Games'={'outclaim': 1}` (`IIS-C-3212`, probabilistic spanning tree embeddings, unrelated).
- **`arXiv` API (`HTTP 200` — closed `scout-3` residual):**
  - `all:"spanning-tree game" OR all:"spanning-tree games"`: `9` results (`1906.02642`, `0703019`, `0909.3221`, `2609.18807`, `1407.1167`, `2603.22843`, `2611.05189`, `2405.11889`, `2009.10988`) — cooperative/Stackelberg/embedding games, distinct.
  - `au:Kupferman AND all:spanning`: `0`.
  - `au:Lellouche OR (au:Hefetz AND all:spanning)`: `10` (Maker–Breaker/rainbow spanning configurations, distinct).
- **`lefttosolve.com` (`LTS` API):** `'MFCS.2018.35'` (`total=2010`, `hits=0`), `'Spanning-Tree Games'` (`total=1132`, `hits=0`), `'Hefetz Kupferman'` (`total=1`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0`.
- **`Zenodo` (`ZN` API):** `'"MFCS.2018.35"'=0`, `'"Spanning-Tree Games"'=0`, `'"Hefetz" "Kupferman"'=146` (broad/fuzzy).
- **`Figshare` (`FS` API):** `'MFCS.2018.35'` (`5`, `rel=0`), `'Spanning-Tree Games'` (`5`, `rel=0`), `'Hefetz Kupferman'` (`0`).
- **`HAL` API:** `'"MFCS.2018.35"'=0`, `'"Hefetz" "Kupferman"'=0`, `'"Spanning-Tree Games"'=2` (`hal-02104152`, `hal-03388816` — cooperative connection/additive games, distinct).
- **`DataCite` (`DC` API):** `'"Hefetz" AND "Kupferman"'=1` (self); `'"Spanning-Tree Games"'=11` (self + `2609.18807` + `2603.22843` + `10.82444/warw.33482530` *"Cost monotonicity, consistency and minimum cost spanning tree games"* 2026 & `10.82444/warw.33481783` *"Minimum cost arborescences"* 2026, both verified unrelated); `'"10.4230/LIPIcs.MFCS.2018.35"'` timed out.
- **`GitHub` (`GH` API):** `GH_REPO total=0`; `GH_ISS total=31` (top 5 unrelated noise).
- **`ornak` full-version PDF (`https://www.cs.huji.ac.il/~ornak/publications/mfcs18a.pdf`):** HTTPS HEAD timed out (same as HTTP in `scout-3`).
- **`search_web` (`5` queries):** `4` queries on Hefetz–Kupferman–Lellouche–Vardi / `5/3` / simple graphs / matroids + `1` query on Bennett–Frieze *"Weighted Tree Games"* — all cite only the MFCS 2018 open bound `[5/3, 2]` or unrelated positional/cooperative games; `0` prior resolutions of the exact `5/3` bound.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`S2_SEARCH`:** hit `HTTP 429` after `S2_DOI` succeeded on `MFCS.2018.35` and `10.37236/12569` (stopped cleanly).
3. **`DC` exact DOI query:** timed out (`"10.4230/LIPIcs.MFCS.2018.35"`).
4. **`ornak/publications/mfcs18a.pdf`:** timed out over both HTTP (`scout-3`) and HTTPS (`watch-4`).
5. **`ZN` broad count (`146`), `GH_ISS` (`31`, top 5 checked), and `DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
