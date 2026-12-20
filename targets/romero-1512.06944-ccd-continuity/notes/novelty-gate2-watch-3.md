# Gate 2 Novelty Check — `romero-1512.06944-ccd-continuity`

- **Watcher:** `watch-3` (independent of author `scout-2` and checker `check-3`)
- **Timestamp (UTC):** `2026-12-20T20:15Z`
- **Verdict:** **`PASS` (with explicit rate-limit & unread-thesis disclosures)**
- **Target:** David Romero-Hernández, David de Frutos-Escrig, and Dario Della Monica, *"Proving Continuity of Coinductive Global Bisimulation Distances: A Never Ending Story"*, `arXiv:1512.06944v1` (22 Dec 2015; *PROLE 2015*, *EPTCS* **200**, pp. 48–63, `DOI:10.4204/EPTCS.200.4`). *(Bib note: adding `EPTCS 200:48–63` / `DOI:10.4204/EPTCS.200.4` to `TARGET.md` will keep the report citation complete.)*

## 1. Primary Source & Version Check

- `tools/arxiv_fetch.py abs --no-cache 1512.06944` (UTC `2026-12-20T20:10Z`): sole version **`v1`** (22 Dec 2015), `journal_ref`: `EPTCS 200, 2015, pp. 48-63`, `doi`: `10.4204/EPTCS.200.4`, comment: `In Proceedings PROLE 2015, arXiv:1512.06178`.
- `tools/arxiv_fetch.py eprint 1512.06944`: fetched `tools/.arxiv_cache/eprint/1512.06944.src` (`29,214` B, `main.tex` 772 lines). Verified L120 (arbitrary metric space $(\mathbb{A}, \mathbf{d})$ with $\mathbf{d}: \mathbb{A}\times\mathbb{A}\to\mathbb{R}^+\cup\{\infty\}$, no finiteness restriction), L242–244 (Prop. 2 `ccd_projection`), L254 & L286 (converse conjecture), L373–375 (non-compactness note re: dummy idempotency steps and wider intermediate trees), L761 (level-3+ proof failure: *"Therefore, we have to leave this problem open, at the moment, any help?"*), and L764 (notes the study will form David Romero-Hernández's forthcoming PhD thesis supervised by David de Frutos-Escrig).
- `10.4204/EPTCS.200.4` DOI landing page (`curl -sL`): resolves directly to `https://arxiv.org/abs/1512.06944` (no addendum/erratum).

## 2. Local & Database Checks

- `tools/novelty_grep.py` (`1512.06944`, `Romero-Hern`, `Frutos-Escrig`, `Della Monica`, `bisimulation distance`, `coinductive global`): **`0` lines across `0/240` files** (`0.05s`). *(Initial run including `"ccd"` returned 52 hex-SHA/UUID false positives across 24 files; re-run without `"ccd"` = 0.)*
- `tools/isitsolved_watch.py query` (`1512.06944`, `bisimulation distance`, `Romero-Hernández`): **`{}`** on all 3 queries.
- **HexagonMath v1 API** (`https://hexagonmath.org/api/v1/works`): `4/4` HTTP `200` (`bisimulation`, `1512.06944`, `Romero`, `coinductive`) — **`0` hits**.
- **Zenodo API:** `1512.06944` = `total=0`; broad unquoted `"bisimulation distance" continuity` (`31,557`) and `Romero-Hernandez` (`32,405`) top hits unrelated (not exhaustively paged).
- **Figshare API:** `1512.06944` = `5` unrelated numeric-substring hits; `Romero-Hernandez bisimulation` = `0`; `global bisimulation distance` = `0`.
- **GitHub unauth REST API:** `repos?q=1512.06944` = `0`; `repos?q="bisimulation distance" continuity` = `0`; `issues?q=1512.06944` = `0`; `issues?q="bisimulation distance" "Romero"` = `1` (`ericbeyer/L-arxiv-interest-tracker#554`, unrelated).
- **HAL API:** `1` hit (Francesco Gavazzo 2019 thesis, higher-order languages with algebraic effects — unrelated).
- **OEIS API:** `bisimulation distance` = `1` unrelated hit (`A008275`, Stirling numbers).

## 3. Citation Graphs & Literature Scans (Target + Predecessor Papers)

### A. Target: `arXiv:1512.06944` / `DOI:10.4204/EPTCS.200.4`
- **Semantic Scholar** (`DOI:10.4204/EPTCS.200.4`, HTTP `200`, `CorpusId:6009552`, `ArXiv:1512.06944`): **`citationCount=0`**, **`0/0 next=None`**.
- **OpenCitations v2** (`doi:10.4204/EPTCS.200.4`, HTTP `200`): **`0` citations**.
- **OpenAlex single-work** (`W2296177455`, HTTP `200`): **`cited_by_count=0`**, `cby=[]`, `is_retracted=False`.

### B. Predecessors (in case follow-ups cite FORTE 2014 / FMOODS-FORTE 2012 / WADT 2012 instead)
- **FORTE 2014** (`10.1007/978-3-662-43613-4_16`, *Coinductive Definition of Distances between Processes: Beyond Bisimulation Distances*):
  - **S2** (HTTP `200`): `citationCount=5`, **`5/5 next=None`**:
    1. `1512.06944` / `EPTCS.200.4` (2015, the target itself).
    2. De Ruvo–Lettieri–Martino–Santone–Vaglini, *k-Bisimulation...*, FACS 2015 (`10.1007/978-3-319-28934-2_10`, LNCS 9539, 2016; `OA W2407428392`, `cit=5`). Verified via `search_web`: defines $k$-move dissimilarity metric, predates `1512.06944`.
    3. Salaün, *Quantifying the Similarity of Non-bisimilar Labelled Transition Systems*, SEFM 2019 Workshops (`10.1007/978-3-030-57506-9_16`; `journals/scp/Salaun21`; `OA W3084162087`, `cit=1`). **Full green-OA PDF downloaded & extracted via macOS `PDFKit`** (`https://hal.inria.fr/hal-02933345/document`, 15 pp., 35,242 chars): cites FORTE 2012 & 2014 only in related work (refs 18–19); **`0`** mentions of `1512.06944`, continuity, projections, or counterexamples.
    4. Kamdem Simo et al., *Principles for coping with the modelling activity of engineered systems*, *Research in Engineering Design* 2020 (`10.1007/s00163-020-00347-4`) — systems engineering, orthogonal.
    5. LNCS 2020 proceedings volume (`10.1007/978-3-030-57506-9`, container for #3).
  - **OpenCitations v2** (HTTP `200`): `4/4` (subset of the 5 above).
  - **OpenAlex single-work** (`W1488076266`, HTTP `200`): `cited_by_count=7`, `cby=[2020:3, 2017:1, 2016:2, 2015:1]`, `is_retracted=False` (**`0` citations after 2020**; 2 more than S2's 5 — see disclosures).
- **FMOODS/FORTE 2012** (`10.1007/978-3-642-30793-5_11`, `rf12a`, *Defining Distances for All Process Semantics*):
  - **S2** (HTTP `200`): **`12/12 next=None`** (`OC v2`: `9/9`). Newest citer: **Bisping–Jansen–Nestmann**, *Deciding All Behavioral Equivalences at Once*, `arXiv:2109.15295` / *LMCS* 18(3:19) 2022. **Full `.src` scanned** (`tools/.arxiv_cache/eprint/2109.15295.src`): `spectroscopy-special-revised.tex` L2245 cites Romero Hernández & de Frutos Escrig in a single passing sentence on behavioral distances; **`0`** mention of `1512.06944` or continuity. Other citers: `1511.09186` (Nov 2015 `v1`, predates target), `1408.1256` (last arXiv `v2`, predates 2017 *Soft Comput.* VoR), WADT 2012, FORTE 2013/2014, FACS 2015, Salaün 2019/2020.
  - **OpenAlex single-work** (`W82562959`, HTTP `200`): `cited_by_count=15`, `cby=[2022:1, 2020:2, 2017:1, 2016:2, 2015:3, 2014:1, 2013:2, 2012:3]` (`0` after 2022).
- **WADT 2012** (`10.1007/978-3-642-37635-1_16`, *Distances between Processes: A Pure Algebraic Approach*):
  - **S2** (HTTP `200`): `4/4 next=None` (subset of above; all ≤ 2015).
  - **OpenAlex single-work** (`W7067989`, HTTP `200`): `cited_by_count=6`, `cby` ends 2017 (`0` after 2017).

## 4. Live arXiv & Web Searches

- `tools/arxiv_fetch.py query --no-cache`:
  - `all:"bisimulation distance" AND all:"continuity"`: `2` hits (`1512.06944v1`, `2006.10742v2` RL representations — unrelated).
  - `all:"coinductive" AND all:"bisimulation distance"`: `1` hit (`1512.06944v1` only).
  - `au:"de Frutos-Escrig" OR au:"Della Monica" OR au:"Romero-Hernandez"`: `20` hits (Dario Della Monica's later papers are temporal logic/AI; Riccardo Della Monica is astrophysics; zero continuity/distance papers).
- **`search_web` (12 queries, English + Spanish):**
  - `"Romero-Hernández" "bisimulation distance" OR ...`, `"Proving Continuity..." "counterexample" OR "false" OR "resolved"...`, `"bisimulation distance" "projection" "continuity" "coinductive" OR "finitary trees"`, `"global bisimulation distance" OR "coinductive collection of distances" OR "alpha-ccd"`, `"continuidad" "distancia" "bisimulación" "Romero" OR "Frutos"`, `"de Frutos-Escrig" "distances" 2016..2024`, `"Romero-Hernández" "de Frutos-Escrig" "bisimulation distance" 2016..2026`, `"Della Monica" "de Frutos-Escrig" "distance" OR "ccd"`, `"jlamp" OR "tcs" OR "mscs" OR "information and computation"`, `"uniud.it" "Della Monica" "bisimulation"`, `"docta.ucm.es"` / `"eprints.ucm.es"` / `"dialnet.unirioja.es"` / `"Más sobre equivalencias lógicas y distancias entre procesos"`: **`0`** published resolutions, journal versions, or counterexamples surfaced.
  - **Identified related thesis:** David Romero Hernández, *"Más sobre equivalencias lógicas y distancias entre procesos"* (*Revisiting logical semantics for processes and their distances*), PhD thesis, Universidad Complutense de Madrid (Facultad de Informática), **Feb 2016**, advisor David de Frutos Escrig (*Sobresaliente cum Laude*).

## 5. Explicit Disclosures & Gaps (for Gate 3)

1. **Unread Feb 2016 UCM PhD thesis PDF (HIGH PRIORITY for Gate 3):** `main.tex` L764 explicitly names this thesis as the home of the authors' distance study, and it was defended ~2 months after `1512.06944v1`. `search_web` queries on `docta.ucm.es`, `eprints.ucm.es`, `dialnet.unirioja.es`, and `teseo` did not return a downloadable PDF URL (`https://www.ucm.es/docta` returned HTTP `404`), so the full thesis text was **not read**.
2. **OpenAlex `filter=cites:` HTTP `429`** (shared-IP daily budget, resets `~2026-12-21T04:40Z`): `W2296177455` (`EPTCS.200.4`, `cit=0`), `W1488076266` (`FORTE 2014`, `cit=7` vs `S2=5`/`OC=4` — 2 pre-2021 citers unidentified), `W82562959` (`rf12a`, `cit=15` vs `S2=12` — 3 pre-2023 citers unidentified), `W7067989` (`WADT 2012`, `cit=6` vs `S2=4`). OpenAlex `works?search=` also returned `429`.
3. **CrossRef HTTP `429`** on `10.4204/EPTCS.200.4`, `10.1007/978-3-662-43613-4_16`, and author queries — Gate 3 should retry CrossRef `updated-to` / `relation` / bibliographic search.
4. **Semantic Scholar HTTP `429`** on `ARXIV:1512.06944` and `search` (covered via `DOI:10.4204/EPTCS.200.4` `200`, `0/0 next=None`).
5. **Unread non-OA PDFs / VoRs:** De Ruvo et al. (FACS 2015 / LNCS 9539, 2016), Kamdem Simo et al. (*Res. Eng. Design* 2020), Fahrenberg–Křetínský–Legay (*Soft Comput.* 2017 VoR of `1408.1256`).
6. Broad Zenodo/Figshare unquoted hits were not exhaustively paged; `gh` CLI is absent (used unauth GitHub REST API).

**Gate 2 status:** **`PASS`** — zero prior counterexample or proof found for the converse of Prop. 2 (`ccd_projection`) in `arXiv:1512.06944v1`. Gate 3 should especially try to locate/check the Feb 2016 UCM PhD thesis and retry CrossRef + post-reset OpenAlex `filter=cites:`.
