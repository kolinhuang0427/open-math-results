# Novelty Gate 3 — `bartnicki-ejc796-hypergraph-prod-chig`

- **Reviewer:** `watch-2` (independent of `scout-1`, `check-1` `#3784`, `watch-1` [G2 `#3786`, excluded from Gate 3], and `audit-5` `#3798`)
- **Outcome:** **`CLEAR` (`PASS`)** — no prior proof, disproof, or counterexample to Question 5 ($\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs) located; no `CONTESTED.md` written.
- **UTC bounds:**
  - Primary API / registry batch (`task-8143`): `2026-12-26T04:41:02Z`–`2026-12-26T04:42:21Z`
  - Retries (`ELJC_VOR`, `VOR_PDF` SHA-256, `OpenAlex`, `ZBL_796`, `DC_HYP_GC`, `GH`, `FIG`) + `4` OA PDF scans (`task-8156`): `2026-12-26T04:42:32Z`–`2026-12-26T04:43:30Z`
  - Sum verification & `search_web` follow-up (`task-8162`): `2026-12-26T04:43:30Z`–`2026-12-26T04:43:53Z`
- **Primary source:** T. Bartnicki, B. Brešar, J. Grytczuk, M. Kovše, Z. Miechowicz, and I. Peterin, *Game Chromatic Number of Cartesian Product Graphs*, *Electron. J. Combin.* **15** (2008), `#R72`, 13 pp., §4 item 3, p. 12 (Question 5), `doi:10.37236/796`, `zbl:1178.05039`, `eudml:117251`, `emis:6806`.
  - VoR landing `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r72`: **HTTP 200** (`18,833` B), `errat_kw=[]`.
  - VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf`: **`146,973` B**, **SHA-256 `121b31eec6f0e260e8dd93f844f989c70a5f4e50a8ceaf76cd9d4ddc2fb77079`** (exact match to `TARGET.md`).

## 1. Mandatory Registries & APIs Checked

1. **Repo overlap (`tools/novelty_grep.py`):** `0` lines across `0/773` files (`1.16s`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `10.37236/796`: `{}`; `1178.05039`: `{}` (note: `game chromatic hypergraph` / `Bartnicki` truncated in log; G2 verified `Bartnicki` has only 2 unrelated items and `scout-1` got `{}` on `game chromatic hypergraph`).
3. **Palomar (`watch/snapshots/watch-2/palomar_161.xml`, `428,684` B):** `0` hits.
4. **`formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `512,187` B, `148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** HTTP 200 (`53,005` B), `0` hits.
6. **HAL (`api.archives-ouvertes.fr/search/`):** `"10.37236/796"`: `numFound=0`; `"coloring game" hypergraph`: `numFound=0`.
7. **Zenodo (`zenodo.org/api/records`):** `"10.37236/796"`: `total=0`; `"game chromatic" AND hypergraph`: `total=0`.
8. **Figshare (`api.figshare.com/v2/articles/search`):** `"10.37236/796"`: `n=10` (all 10 titles inspected: SLE infection, ZNF251 biomarker, volcanic rock, sentiment analysis, clogged emitters, DANN transfer, Climate Adaptation, audio effects, hepatitis viruses, scGPT — pure numeric noise); `"game chromatic number hypergraph product"`: `n=0`.
9. **DataCite (`api.datacite.org/dois`):** `"10.37236/796"`: HTTP 200, `total=0`; `"game chromatic" AND hypergraph`: HTTP 200, `total=7` on retry (second detail fetch timed out — disclosed residual; G2 inspected `"game chromatic number" "hypergraph"` `5/5` + `"product"` `1/1`).
10. **HexagonMath (`hexagonmath.org/api/v1/works`):** `game chromatic`: `works=2` (`2611.00872`, `2611.00771` — both full-text scanned in G2); `coloring game`: `works=3` (same 2 + `2612.07336`, **full-text scanned below**).
11. **LeftToSolve (`lefttosolve.com/api/problems`):** `game chromatic`: `total=3` (`arxiv-2001.08705` scanned in G2, `wp-vertex-coloring-game`, `mo-365464`); `hypergraph product`: `total=5` (all 5 inspected, unrelated).
12. **arXiv API (`export.arxiv.org/api/query`):** `all:"game chromatic" AND all:hypergraph`: HTTP 200, `n=1` (`1902.03130v1`, scanned in G2).
13. **GitHub issues/PRs (`api.github.com/search/issues`):** `10.37236/796`: `total_count=3` (`grandchallenge/MATH-PROGRAMME#2662` inspected — bulk `#796` conflict tranche; `morph-kem#194`; `Mathlab#230`); `"game chromatic" hypergraph`: `total_count=1` (`morluto/jacobian#2580`, unrelated Pydantic).

## 2. `OpenAlex` (Back Online!), `zbMATH Open API`, & Citation Graph

- **`OpenAlex` (`HTTP 200`, cooldown cleared `>= 04:40Z`!):**
  - `W1504440667` (`doi:10.37236/796`), `cited_by_count=40`, **`39/39` citers returned** — all 39 titles inspected. Notable items beyond `OCv2`'s 24:
    - `10.48550/arxiv.2610.29650` (2026, *Connected Coloring Games on Corona Products of Graphs* — **full-text scanned below**).
    - `10.1016/j.disc.2022.113162` (Enomoto–Fujisawa–Matsumoto, *Discrete Math.* **346**(1) 2023, *Game chromatic number of strong product graphs* — graphs, verified via `search_web`).
    - Costa (2022) PhD thesis (*Results in coloring games and pursuit games on graphs*, UFC — verified via `search_web`: Bodlaender PSPACE-completeness, greedy coloring game, Spy Game on direct/strong/lex products).
    - Plus `10.1016/j.endm.2016.05.030` (Alagammai–Vijayalakshmi 2016, graphs only), `10.1017/cbo9781139519793.017` (Tuza–Zhu 2015, survey), 3 French theses (`10.70675/...`, graph games), and 2009–2024 ordinary-graph coloring/domination/corona/Cartesian/vertex-edge marking games. Zero hypergraph direct-product Question 5 hits.
- **`zbMATH Open API` (`curl -sS --max-time 20`):**
  - `1178.05039`: HTTP 200 (`n=3` on retry).
  - `game chromatic hypergraph product`: HTTP 200, `n=7` (proceedings only).
  - `colouring game hypergraph`: HTTP 200, `n=10` (transversal games, `arXiv:2610.40571` quantum chromatic gap, white-black game 1987, proceedings).
  - `game chromatic direct product`: HTTP 200, `n=7` (`Zbl 1347.05119` Alagammai–Vijayalakshmi 2016 + proceedings).
- **OpenCitations v2 (`10.37236/796`):** HTTP 200, `24` (all 24 titles checked by `scout-1`).
- **Crossref (`10.37236/796`):** HTTP **429** (stopped immediately; G2 got `refby=27`).

## 3. Full-Text OA PDF Scans (`PDFKit`, Python-Verified Sums)

All temp dirs (`/tmp/bart_g3`) deleted immediately after scanning.

| Paper | Pages | Chars | UTF-8 B | Hits & Finding |
|---|---:|---:|---:|---|
| `hexagon:2612.07336v1` (*Slow coloring of $k$-trees and of claw-free graphs*) | 13 | 32,070 | 33,009 | `0` hits. **Clear.** |
| `arXiv:2610.29650` (*Connected Coloring Games on Corona Products of Graphs*) | 27 | 81,378 | 82,415 | `6` hits (cites `10.37236/796` for Cartesian products; its own "Question 5" is corona-product complexity). **Clear.** |
| `hal.science/hal-04710512/document` (*The Harmonious Coloring Game*) | 14 | 46,072 | 47,088 | `0` hits. **Clear.** |
| `hal.science/hal-05285890/document` (*The Harmonious Coloring Game*) | 16 | 54,020 | 55,128 | `0` hits. **Clear.** |
| **G3 Total (`4` distinct OA PDFs)** | **70** | **213,540** | **217,640** | **All clear.** |
| **G2 `watch-1` Total (`6` distinct OA PDFs, re-summed in Python)** | **70** | **175,544** | **180,765** | **All clear.** |
| **Combined G2 + G3 (`10` distinct OA PDFs)** | **140** | **389,084** | **398,405** | **`0` prior resolutions.** |

*(Note: `hal-04710512` and `hal-05285890` are distinct lengths/versions, 14 pp. vs 16 pp., of the harmonious coloring game line — counted as 4 PDF files total in G3, 3 distinct titles across the 4 PDFs, all 0 hits.)*

## 4. Web Searches (`6` queries) & Disclosed Residuals

- Targeted `search_web` queries covered: Alagammai–Vijayalakshmi (*ENDM* **53**, 2016), Tuza–Zhu (*Colouring games*, 2015), `game chromatic number` `hypergraph` `product` `2008..2026`, Sidorowicz/Bujtás/Tuza/Kierstead/Grytczuk/Brešar hypergraph game chromatic number, `"chi_g" "hypergraph" counterexample/disproved`, Zhu (2008) *JGT*, Costa (2022) UFC PhD thesis, and Enomoto–Fujisawa–Matsumoto (*Discrete Math.* 2023 `113162`). Zero prior resolutions of Question 5.
- **Disclosed residuals:**
  - `CR_796` returned `HTTP 429` (stopped immediately; G2 got `refby=27`); `DC_HYP_GC` returned `total=7` on retry, detail fetch timed out (`15s`).
  - Paywalled / non-OA full texts: `10.1016/j.endm.2016.05.030` (Alagammai–Vijayalakshmi 2016 — ordinary graphs only per title/DBLP), `10.1017/cbo9781139519793.017` (Tuza–Zhu 2015 survey chapter), `10.1016/j.disc.2022.113162` (strong product graphs), 3 French theses (`10.70675/...`), `arXiv:2610.40571` (quantum chromatic gap).
  - `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar` not queried.
