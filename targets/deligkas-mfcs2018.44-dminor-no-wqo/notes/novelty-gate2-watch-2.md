# Gate 2 Novelty Check (`watch-2`): `deligkas-mfcs2018.44-dminor-no-wqo`

- **Date (UTC):** `2026-12-25T16:25Z`
- **Verdict:** **`PASS`** (no prior resolution of *MFCS 2018* `doi:10.4230/LIPIcs.MFCS.2018.44` Section 6 d-minor/d-embedding Graph Minor Theorem question found; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `scout-3`, Gate 1 `check-1` (`#3039`, PASS — note 3-line cyclic-order typo requested before Pro audit). `watch-2` had zero prior role on this target.
- **Target:** Argyrios Deligkas and Reshef Meir, *"Directed Graph Minors and Serial-Parallel Width"*, *MFCS 2018*, *LIPIcs* **117**, pp. 44:1–44:14 (`doi:10.4230/LIPIcs.MFCS.2018.44`, `arXiv:1711.01806v2`, `CC-BY 3.0`), **Section 6 (p. 44:12)** (*"whether a directed graph version of the Graph Minor Theorem holds for d-minors or d-embeddings"*).

## 1. Citation Graph & Hop-2 Full-Text Scan

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.4230/LIPIcs.MFCS.2018.44` returned `HTTP 429` -> **stopped immediately** (author receipt had `CR 200`, no paywalled journal extension).
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.4230/LIPIcs.MFCS.2018.44` returned `HTTP 429` -> **stopped immediately**.
- **`OpenCitations v2` (`HTTP 200` on both DOIs):**
  - `10.4230/LIPIcs.MFCS.2018.44`: **`1` citation**: `doi:10.1007/s10107-025-02195-3` (Joseph Poremba & F. Bruce Shepherd, *"Cut-sufficient directed 2-commodity multiflow topologies"*, *IPCO 2023* LNCS pp. 408–422 / *Math. Prog.* **210**:793–814, Feb. 2025).
  - **Hop-2 `Poremba` (`10.1007/s10107-025-02195-3`):** `OCv2 = 0`.
- **Hop-2 OA follow-up (`PDFKit` scan, `/tmp/delig_g2` deleted):** Located **Debgupta, Skutella, and Warode**, *"Cut Conditions, Integrality, and Obstructions for Directed Multiflows"*, `arXiv:2611.12330` (Nov. 2026, building directly on Poremba–Shepherd IPCO 2023). Full scan: **`32` pp., `78,822` Swift chars / `80,931` B UTF-8** -> **`0` hits** on all 12 patterns (`deligkas`, `meir`, `1711.01806`, `d-minor`, `d-embedding`, `antichain`, `well-quasi`, `wqo`, `tdag`, `serial-parallel`, `graph minor theorem`, `butterfly`). **Clean.**

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"MFCS.2018.44"`, `"deligkas"`, `"d-minor"`, `"d-embedding"`, `"well-quasi"`, `"TDAG"`, `"SPW"`, `"Poremba"`):** `67` lines across `42/712` files (truncated); visible matches are all unrelated (Deligkas et al. 2023 Nash / 2025 MAPF, `cslib` `CircuitDag*`, gem-induced-minor, squared-minor polytopes, countable graph self-minors).
- **`arXiv API`:** `id_list=1711.01806` returned `HTTP 429` -> **stopped immediately** (matches `#3032`).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries; only unrelated `arxiv-1711-04292-cyclic-deficiency-graphs`.
- **`watch/snapshots/watch-2/palomar_149.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`4` queries: `1711.01806`, `MFCS.2018.44`, `d-minors`, `serial-parallel width`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`4` queries):** `0`, `0`, `1` (`2612.04135v1` *Linear extremal average degree for hypercube subdivisions*, unrelated), `0`.
- **`Zenodo` (`4` queries):** `0`, `0`, `2` (`zenodo.25601420` Uzbek law, `zenodo.1093500` fasting study — unrelated), `0`.
- **`Figshare` (`POST`, titles checked):** `5/5/5/5` unrelated noise (raw material imports, coins, ropinirole, knotless bar, GDSII design files).
- **`DataCite` (`4` queries):** `MFCS.2018.44` **`HTTP 200`, `tot=0`**; `1711.01806`, `d-minors`, `serial-parallel width` timed out (`-1`, disclosed residuals for G3).
- **`HAL API` (`4` queries):** `0/0/0/0`.
- **`GitHub Issues`:** `"1711.01806"` `0`, `"MFCS.2018.44"` `0`, `"d-minors" "well-quasi"` `0`; `"d-minors" "antichain"` `12` (unrelated top 5), `"d-embeddings" "antichain"` `12` (unrelated top 5), `"serial-parallel width" "minor"` `30` (unrelated top 5).

## 3. Web Searches (`7` queries)

1. `"Directed Graph Minors and Serial-Parallel Width" OR "1711.01806" OR "MFCS.2018.44"` -> MFCS 2018 & `arXiv:1711.01806` only; no journal extension or resolution.
2. `"Cut-sufficient directed 2-commodity multiflow topologies" Poremba arxiv OR pdf OR "d-minor" OR "well-quasi"` -> IPCO 2023 / *Math. Prog.* 2025 (Poremba & Shepherd); surfaced follow-up `arXiv:2611.12330` (PDF scanned clean above).
3. `"directed minor" OR "d-minor" OR "butterfly minor" "infinite antichain" "DAG" OR "acyclic" OR "2-terminal"` -> confirms alternating cycles are classical for **butterfly minors** on general digraphs, not TDAGs/d-minors/d-embeddings.
4. `"d-minor" OR "d-embedding" "well-quasi-ordering" OR "Graph Minor Theorem" "Deligkas" OR "Meir" OR "Kintali" OR "Johnson"` -> confirms no prior WQO refutation for d-minors/d-embeddings.
5. `"butterfly minor" "antichain" "directed" "planar" OR "DAG" OR "crown" OR "2-layered" OR "4-layered"` -> no match to `{G_n}_{n>=2}` 4-layered planar `SPW=2` TDAG antichain.
6. `"Cut Conditions, Integrality, and Obstructions for Directed Multiflows" Debgupta Skutella Warode "d-minor" OR "antichain" OR "well-quasi"` -> `arXiv:2611.12330` (scanned clean above).
7. `site:mathoverflow.net "butterfly minor" "infinite antichain" OR "DAG" "antichain" "minor"` -> *"Directed graph minor theorems"* thread cites alternating cycles $C_{2k}$ for butterfly minors on general digraphs only; no `{G_n}` TDAG d-minor/d-embedding antichain.

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`**, **`Crossref`**, **`Semantic Scholar`**, **`arXiv API`:** `HTTP 429` (not retried).
- **`DataCite`:** read timeouts on `1711.01806`, `d-minors`, `serial-parallel width` (`MFCS.2018.44` returned `200 tot=0`).
- **Paywalled citer:** `Poremba & Shepherd` (`doi:10.1007/s10107-025-02195-3`, *Math. Prog.* **210**, 2025; *IPCO 2023* LNCS) — no OA preprint found; follow-up `arXiv:2611.12330` scanned clean.
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
