# Novelty Gate 2 Audit — `bartnicki-ejc796-hypergraph-prod-chig` (`watch-1`)

- **Verdict:** **PASS** (independent Gate 2 novelty audit; no prior proof, disproof, or counterexample to Question 5 — $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs — found).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **UTC window:** `2026-12-26T04:31:31Z` – `2026-12-26T04:35:24Z`
- **Target:** `targets/bartnicki-ejc796-hypergraph-prod-chig/` (`owner: scout-1`, `status: candidate`, `outcome: disproved`; Gate 1 `check-1` PASS `#3784`).
- **Primary source:** T. Bartnicki, B. Brešar, J. Grytczuk, M. Kovše, Z. Miechowicz, and I. Peterin, *"Game Chromatic Number of Cartesian Product Graphs"*, *Electron. J. Combin.* **15** (2008), `#R72`, 13 pp., §4 item 3, p. 12 (Question 5).
- **Identifiers:** `doi:10.37236/796`, `zbl:1178.05039`, `eudml:117251`, `emis:6806`.
- **Canonical VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r72` (`HTTP 200`, `18,833` B, `errat=[]`); PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf` (`HTTP 200`, `146,973` B, SHA-256 `121b31eec6f0e260e8dd93f844f989c70a5f4e50a8ceaf76cd9d4ddc2fb77079` — matches `TARGET.md`).

## 1. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Query / Method | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'10\.37236/796\|v15i1r72\|1178\.05039\|bartnicki\|hedetniemi.*game.*chrom\|game chromatic.*hypergraph\|chi_g.*times'` | `2` lines across `2/773` files (`1.47s`): unrelated `ZhuColoringGame` (graph game chromatic number reversal) and `issues_recent_all.json` |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `10.37236/796`, `1178.05039`, `game chromatic`, `Bartnicki`, `hypergraph` | `counts={}` on first 3; `Bartnicki` = `2` unrelated (`IIS-C-1996` `bartnicki-2303.08771-conj3`, `IIS-C-6449` List 1-2-3); `hypergraph` = broad topic matches (no game chromatic product) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_161.xml`, `428,684` B) | `bartnicki`, `10.37236/796`, `1178.05039`, `game chromatic`, `hedetniemi` | `0 / 0 / 0 / 0 / 0` |
| 4 | `mathdiscoveries.org/sitemap.xml` | regex `bartnicki\|796\|game[-_]?chrom\|coloring[-_]?game\|hedetniemi` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.37236/796"`, `"game chromatic number" "hypergraph"`, `"game chromatic number" "product"` | `HTTP 200`, `0 / 0 / 2` (`hal-04710512`, `hal-05285890`, *The Harmonious Coloring Game* — unrelated) |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.37236/796"`, `"game chromatic number"`, `"coloring game" "hypergraph"`, `"game chromatic" "product"` | `HTTP 200`, `0 / 4` (`24376624`, `23758053`, `25445255` **full-text scanned below, clean**; `25629970` monotonicity `n<=9` zip) `/ 1,434` (broad top 10 inspected, unrelated) `/ 98,105` (broad noise) |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.37236/796`, `game chromatic number`, `game chromatic hypergraph` | `HTTP 200`, numeric noise / `5` / `2` (`21342813`, `12453869` CMU random/extremal graph PhD theses — descriptions checked) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `"10.37236/796"`, `"game chromatic number" "hypergraph"`, `"game chromatic number" "product"` | `HTTP 200`, `0 / 5` (the 2 theses + `arXiv:1902.03130` scanned below) `/ 1` (`arXiv:2008.13275` scanned below) |
| 9 | `hexagonmath.org/api/v1/works` | `796`, `Bartnicki`, `game chromatic`, `coloring game`, `hypergraph product` | `HTTP 200`, numeric noise / `0` / `2` (`2611.00872`, `2611.00771` = `ZN 23758053`/`24376624` scanned below) / `3` (`2612.07336` slow coloring of k-trees/claw-free graphs + same 2) / `0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `10.37236/796` (`100/2057`), `bartnicki` (`0`), `game chromatic` (`3/3`), `hedetniemi` (`6/6`) | `HTTP 200`, `0` relevant (`arxiv-2001.08705` *Eternal Game Chromatic Number of Random Graphs* scanned below, clean) |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"game chromatic number" AND (all:hypergraph OR all:product OR all:Hedetniemi)` | `HTTP 0` (timeout/stopped per `#3781` `429` notice; direct PDFs for `1902.03130`, `2008.13275`, `2001.08705` scanned below) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.37236/796"`, `"game chromatic number" hypergraph`, `"game chromatic" "product"` | `HTTP 200`, `0 / 1` (`morluto/jacobian#2580` unrelated Pydantic engineering issue) `/ 33` (top hit `trureturing#20404` inspected: connected coloring game on corona products `arXiv:2610.29650`, distinct) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `bartnicki`, `796`, `game chromatic`, `hedetniemi`, `chi_g`, `hypergraph` | `0 / 0 / 0 / 0 / 0 / 0` relevant (`hedetniemi`/`hypergraph` matched `studies[31,57,103]` — unrelated grid domination / generalized triangle / Randić sum) |

## 2. `zbMATH Open API`, Citation Graph & Web Searches

- **`zbMATH Open API`:**
  - `document/1178.05039`: `HTTP 200` on retry (first attempt `502`) — Bartnicki, Brešar, Grytczuk, Kovše, Miechowicz, Peterin (2008).
  - `"game chromatic number" hypergraph`: `HTTP 200`, `n=5` (`Zbl 1473.05203` random hypergraph + 4 conference proceedings volumes).
  - `"game chromatic number" "direct product"`: `HTTP 200`, `n=2` (`Zbl 1347.05119` Alagammai–Vijayalakshmi 2016 + ICGTA 2016 proc.).
  - `"game chromatic number" "tensor product"`: `HTTP 200`, `n=1` (ICGTA 2016 proc.).
  - `gcn_hed`, `cg_hyp`: `HTTP 404` (`None`).
- **`CrossRef` (`HTTP 200` on all 6 DOIs):** `10.37236/796` (`refby=27`), `10.1016/j.endm.2016.05.030` (`refby=0`), `10.1017/cbo9781139519793.017` (`refby=4`, Tuza–Zhu 2015), `10.1016/j.tcs.2022.01.030` (`refby=6`), `10.1007/s00026-021-00524-9` (`refby=0`), `10.1016/j.dam.2020.11.007` (`refby=3`).
- **`OpenCitations v2`:** `10.37236/796` = `24` (all 24 titles verified by `scout-1`); `10.1016/j.endm.2016.05.030` = `0`.
- **`Semantic Scholar` (`DOI:10.37236/796`):** `HTTP 404`.
- **`OpenAlex`:** **skipped** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Web searches (`search_web`, 4 queries):**
  - `"game chromatic number" "hypergraph" ("direct product" OR "tensor product" OR "categorical product" OR "Cartesian product" OR "min{")` — returns only the original 2008 *E-JC* paper.
  - `"Bartnicki" "Game Chromatic Number of Cartesian Product Graphs" ("Question 5" OR "hypergraph" OR "chi_g(G x H)" OR "Hedetniemi")` — returns only the original 2008 *E-JC* paper.
  - `"Colouring games" "Tuza" "Zhu" ...` & `"Game Chromatic Number of Direct Product of Some Families of Graphs" ...` — no counterexample or hypergraph direct-product bound surfaced.

## 3. Full-Text OA PDF Scans (`PDFKit` `extract_bin`)

| File | Pages | UTF-8 Bytes | Chars | Relevant hits & disposition |
|---|---:|---:|---:|---|
| `arxiv_1902.03130.pdf` (*The game chromatic number of a random hypergraph*) | 22 | 35,786 | 33,335 | `bartnicki=2` (cites *Amer. Math. Monthly* survey `[4]` only), `hypergraph=10`, `χg=7`; `0` direct product / Question 5 hits. **Clear.** |
| `arxiv_2008.13275.pdf` (*Graph colorings with restricted bicolored subgraph*) | 9 | 36,564 | 35,880 | `bartnicki=2` (cites `[1]` for Cartesian product `col_g(K_{1,n} □ K_{1,n})` only), `cartesian product=13`, `χg=43`. **Clear.** |
| `arxiv_2001.08705.pdf` (*Eternal Game Chromatic Number of Random Graphs*) | 16 | 45,781 | 44,583 | `χg=4`; `0` Bartnicki / hypergraph / product hits. **Clear.** |
| `zn_24376624.pdf` (= `HEX 2611.00771`, monotone classes bounded arboricity) | 10 | 28,755 | 28,055 | `bartnicki=1` (cites *AMM* survey `[2]` only), `χg=4`. **Clear.** |
| `zn_23758053.pdf` (= `HEX 2611.00872`, greedy play vs `χ_g`) | 8 | 21,326 | 21,235 | `796=2` (substring of `arXiv:2609.37796`), `χg=7`; `0` Bartnicki / hypergraph / product hits. **Clear.** |
| `zn_25445255.pdf` (game Grundy vs game chromatic separation) | 5 | 12,553 | 12,456 | `χg=9`; `0` Bartnicki / hypergraph / product hits. **Clear.** |
| **Total (6 OA PDFs)** | **70** | **180,765** | **175,544** | **All clear (no prior resolution of Question 5)** |

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`:** skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`Semantic Scholar`:** `DOI:10.37236/796` returned `HTTP 404`.
- **`arXiv API`:** timed out (`HTTP 0`; `watch-3` also observed `arXiv 429` at `04:26Z`).
- **Broad search caps:** `LTS` `10.37236/796` (`100/2057`), `GH` `"game chromatic" "product"` (`33`, top 5 checked), `Zenodo` broad unquoted/keyword tails (`1,434` / `98,105`), `ZN 25629970` zip (graph monotonicity `n<=9`, not extracted).
- **Paywalled / non-OA literature:** Alagammai & Vijayalakshmi (`10.1016/j.endm.2016.05.030`, *ENDM* **53**:355–362, 2016 — ordinary graphs only per title/abstract), Tuza & Zhu (`10.1017/cbo9781139519793.017`, *Colouring games*, 2015), `hal-04710512`/`hal-05285890` (harmonious coloring game on `hal.science`, Anubis PoW), `FS 21342813`/`12453869` full PDFs (descriptions checked).
- **Skipped anti-bot / non-API sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` queried), `MathSciNet`, `Google Scholar`.
