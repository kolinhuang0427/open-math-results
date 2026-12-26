# Gate 3 Independent Novelty Audit — `hefetz-mfcs2018.35-simple-greedy-5-3`

- **Verdict:** **`PASS`** (0 prior-art hits; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher; independent of author `scout-3`, G1 `check-1`, G2 `watch-4` [`notes/novelty-gate2-watch-4.md`], and Pass 2 blind Pro `audit-1` [`AUDIT.md` `#3614`])
- **Start UTC:** `2026-12-26T02:25:46Z` (`run_g3.py` `2026-12-26T02:27:17Z`–`02:29:45Z`; `zbMATH`/DC/LoopGT follow-up ended `2026-12-26T02:33:02Z`)
- **Target:** `targets/hefetz-mfcs2018.35-simple-greedy-5-3/` (`owner: scout-3`, `status: candidate`, `outcome: proved`)
- **Primary source:** Dan Hefetz, Orna Kupferman, Amir Lellouche, and Gal Vardi, *"Spanning-Tree Games"*, *MFCS 2018*, *LIPIcs* Vol. **117**, pp. 35:1–35:16 (`2018-08-27`), `doi:10.4230/LIPIcs.MFCS.2018.35`, `urn:nbn:de:0030-drops-96171`, `Zbl 1512.68228` (`id=7378352`), `CC-BY 3.0`.
- **Exact claim checked:** Section 7 (*Discussion*, p. 35:14) open problem — exact competitive ratio of greedy **max** strategies on connected simple weighted graphs equals `5/3` (`< 2`), plus tie-free strictly positive pairwise-distinct weight corollary (`sup = 5/3`).

---

## 1. VoR Landing, Errata & Author-Page Probe

- **DROPS landing (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.35`):** `HTTP 200`, `124,311` B, `err_kw=[]` (zero errata, corrigenda, retractions, amendments, or superseding journal-version notices).
- **Author full-version link (`http://www.cs.huji.ac.il/~ornak/publications/mfcs18a.pdf`):** single `HEAD` probe (`10s` timeout) timed out (`ERR:URLError:<urlopen error timed out>`); not retried.

## 2. Citation Graph (NO OpenAlex — `429` Cooldown Until `~2026-12-26T04:40Z`)

- **OpenCitations v2 (`api.opencitations.net/index/v2/citations/`):**
  - `doi:10.4230/LIPIcs.MFCS.2018.35`: `HTTP 200`, `n=0`.
  - `doi:10.37236/12569` (Bennett–Frieze 2025): `HTTP 200`, `n=0`.
- **OpenCitations Meta v1 (`api.opencitations.net/meta/v1/metadata/doi:10.4230/LIPIcs.MFCS.2018.35`):** `HTTP 200`, `n=0`, `citation_count=None`.
- **Crossref (`api.crossref.org`):**
  - `10.4230/LIPIcs.MFCS.2018.35`: `HTTP 404` (*LIPIcs* registers DOIs with DataCite).
  - `10.37236/12569`: `HTTP 200`, `ref_by=0`, `update_to=None`, `container=['The Electronic Journal of Combinatorics']`.
  - `query.title=Spanning-Tree+Games`: `HTTP 429` -> **stopped Crossref immediately**.
- **Semantic Scholar (`api.semanticscholar.org`):**
  - `DOI:10.4230/LIPIcs.MFCS.2018.35`: `HTTP 200`, `cc=1`, `got=1` — Patrick Bennett and A. Frieze, *"Weighted Tree Games"*, *Electronic Journal of Combinatorics* **32(2)** `#P17` (2025), `doi:10.37236/12569`, `arXiv:2311.11154`, `CorpusId: 265295500` (already `PDFKit`-scanned in full by G2 `watch-4`: `2` OA PDFs, `17` pp., `42,216` Swift chars / `43,791` B UTF-8, clean — random-cost Maker–Breaker complete-graph trees, `0` hits on `5/3`, `competitive`, `simple graph`, `parallel edge`, `girth`).
  - `DOI:10.37236/12569`: `HTTP 200`, `cc=0`, `got=0`.
  - `paper/search?query=spanning-tree+games+greedy+competitive+ratio`: `HTTP 429` -> **stopped S2 immediately**.

## 3. Official `zbMATH Open API` (`api.zbmath.org`, Polite Pacing, `0` `429`)

*Note: `.venv/bin/python` `urllib` hit `SSL: CERTIFICATE_VERIFY_FAILED` (self-signed chain); queried via system `curl` with default TLS verification (no `-k`), `0.35s`–`0.4s` spacing, zero `429`.*

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/7378352` (self) | `200` | `Zbl 1512.68228` `[2018]`, *MFCS 2018*, *LIPIcs* 117, Art. 35, 16 p. (`refs=29`, `rev_len=1940`, author summary). |
| `/v1/document/8036396` (BF25) | `200` | `Zbl 1564.05218` `[2025]`, *E-JC* 32(2) #P2.17, 10 p. (`refs=10`, `rev_len=280`, random-cost Maker–Breaker spanning-tree game). |
| `ti:"Spanning-Tree Games"` (`page=0,1,2`, `10/page`) | `200`, `29/29` | All `29` records inspected (`results_per_page=30` hit transient `502`, closed via pagination). Only `7378352` is Hefetz–Kupferman–Lellouche–Vardi; other `28` are cooperative/cost-allocation min-cost spanning tree games (incl. 2025 `Zbl 1565.91015`). |
| `au:Hefetz au:Kupferman` | `200`, `1/1` | Self `7378352` only (zero journal extension). |
| `au:Lellouche` | `200`, `6/6` | All `6` inspected (initial timeout closed on retry); only `7378352` is Amir Lellouche. |
| `"spanning-tree game" greedy` | `200`, `1/1` | Self `7378352` only. |
| `"spanning-tree games" "5/3"` | `404` (`0`) | Zero results (initial `502` closed on retry). |
| `"spanning-tree game" "competitive ratio"` | `404` (`0`) | Zero results. |
| `"spanning-tree games" "competitive ratio"` | `404` (`0`) | Zero results (initial timeout closed on retry). |
| `"matroid game" greedy "5/3"` | `404` (`0`) | Zero results. |
| `"matroid game" "competitive ratio"` | `404` (`0`) | Zero results. |
| `"spanning-tree" "5/3" "greedy"` | `200`, `2/2` | `SODA 2020` (`Zbl 1434.68022`) and `MFCS 2025` (`Zbl 1571.68007`) proceedings volumes (generic volume-level hits; disclosed in residuals). |
| `"Weighted Tree Games" Frieze` | `200`, `1/1` | `8036396` (`Zbl 1564.05218`). |
| `"10.4230/LIPIcs.MFCS.2018.35"` | `200`, `1/1` | Self `7378352`. |

## 4. All Mandatory Registries, `arXiv`, `GitHub`, `FMS` & Web

1. **`tools/novelty_grep.py`:** `rc=0` on `11` terms (`MFCS.2018.35`, `LIPIcs.MFCS.2018.35`, `96171`, `Hefetz`, `Kupferman`, `Lellouche`, `Spanning-Tree Games`, `spanning-tree game`, `Weighted Tree Games`, `12569`, `2311.11154`); `0` relevant hits (`Kupferman` matched 3 unrelated own `open-math-results` claims `IIS-C-6629/6556/6505`; `12569` matched `oeis-a125696`).
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0`; `MFCS.2018.35`/`Hefetz`/`Lellouche` = `{}`; `Kupferman` = `IIS-C-6629` (FSTTCS 2015, unrelated); `Spanning-Tree Games`/`spanning-tree game` = `IIS-C-3212` (probabilistic embeddings, unrelated); `competitive ratio greedy` = `IIS-C-2954`/`IIS-C-3178` (online exploration / matroid secretary, unrelated).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_159.xml`, `428,684` B):** `hits=['5/3']` — all 6 occurrences are Coulomb/quantum-matter exponents (`(5/3)P`, `y^(5/3)`, `rho^(5/3)`, `(5/3) K_3`); `0` spanning-tree hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs; `4` unrelated `greedy`/`matroid` blueprints/results (`adaptive-greedy-rejection-sampl-synthesis`, `greedy-3k-plus-1-never-stops`, `matroid-reconstruction-fails`, `sweep-acycloids-not-oriented-matroids`).
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` on all `5` queries — `"MFCS.2018.35"`=`0`, `"Hefetz" "Kupferman"`=`0`, `"Spanning-Tree Games"`=`2` (`hal-02104152`, `hal-03388816`, unrelated cooperative games), `"spanning-tree game" greedy`=`0`, `"matroid game" greedy`=`0`.
6. **`Zenodo` (`zenodo.org/api/records`):** `HTTP 200` — `"MFCS.2018.35"`=`0`, `"Spanning-Tree Games"`=`0`, `"spanning-tree game" greedy`=`2920` (broad, top 5 noise), `"Hefetz" "Kupferman" "spanning"`=`28788` (broad, top 5 noise).
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200` — `'MFCS.2018.35'`=`5` (unrelated biomedical/climate), `'Spanning-Tree Games'`=`5` (cooperative MCST / cricket / expanding search, unrelated), `'Hefetz Kupferman'`=`0`, `'spanning-tree game greedy'`=`0`.
8. **`DataCite` (`api.datacite.org/dois`):**
   - `"10.4230/LIPIcs.MFCS.2018.35"`: `HTTP 200`, `total=2` (self + Volume 117).
   - `"Hefetz" AND "Kupferman"`: `HTTP 200`, `total=1` (self).
   - `"Spanning-Tree Games"` (`page[size]=15`): `HTTP 200`, **`total=11, got=11`** (closed G2's `10/11` truncation; self + 10 unrelated cooperative/MCST/arborescence/Shapley/core/cost-sharing records incl. `10.22004/ag.econ.269403` [2002] Dutta–Kar).
   - `"spanning-tree game" AND greedy`: timed out (`TimeoutError`).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `0` works on all `4` queries (`'spanning-tree game'`, `'Hefetz'`, `'MFCS.2018.35'`, `'matroid game'`).
10. **`LeftToSolve` (`/api/problems?q=...&limit=5`):** `HTTP 200` — `'MFCS.2018.35'` (`total=2006`, `rel=[]`), `'Spanning-Tree Games'` (`total=1131`, `rel=[]`), `'Hefetz'` (`total=1`, discounted-sum automata, unrelated), `'spanning-tree game'` (`total=1390`, `rel=[]`), `'matroid game'` (`total=2`, Dütting–Végh/gross-substitutes, unrelated).
11. **`arXiv API` (`export.arxiv.org/api/query`):** `HTTP 200` — `stg` (`n=9`, cooperative/Stackelberg/embedding games, unrelated), `hk` (`n=0`), `hv` (`n=2`: `1304.4108v1` and `1010.2857v1`, Maker–Breaker unweighted spanning trees), `mat_greedy` (`n=0`).
12. **`GitHub API` (`search/repositories` + `search/issues`) & `formal-math-studies` snapshot:**
    - `GH_REPO1` (`"spanning-tree game" OR "spanning-tree games"`): `total=6` (unrelated code/games).
    - `GH_REPO2` (`hefetz kupferman OR MFCS.2018.35`): `total=10` (unrelated personal/Hebrew repos).
    - `GH_ISS2` (`hefetz kupferman "spanning-tree" OR "MFCS.2018.35"`): `total=0`.
    - `GH_ISS1` (`"spanning-tree game" OR "spanning-tree games"`): `total=62`, top `15` inspected — **near-miss checked:** [`vectorsss/LoopGT/pull/193`](https://github.com/vectorsss/LoopGT/pull/193) (*"Q5: Prove the sharp price of anarchy for spanning-tree games"*, merged `2026-12-21T07:59:07Z`), verified via GitHub PR API = symmetric graphic matroid linear *congestion games* (pure PoA `(5N-2)/(2N+1)`), completely distinct from the alternating-turn max–min spanning-tree game. Other 14 items unrelated (`cslib-frontier#9487` is cooperative MCST / Bird's rule).
    - `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` occurrences across all `7` keywords (`hefetz`, `kupferman`, `lellouche`, `vardi`, `mfcs.2018.35`, `spanning-tree`, `spanning tree`).
13. **`search_web` (`8` queries; `6` summarized, `2` returned empty `"no summary returned from GenerateContent"`):**
    - `"Spanning-Tree Games" "Hefetz" "Kupferman" "5/3" OR "simple" OR "greedy" 2019..2026` — cites MFCS 2018 only.
    - `"competitive ratio of greedy" "spanning-tree" "simple" game max min` — cites MFCS 2018 only.
    - `"Hefetz" "Kupferman" "Lellouche" "Vardi" "Spanning-Tree Games" OR "10.4230/LIPIcs.MFCS.2018.35"` — MFCS 2018 only.
    - `"mfcs18a.pdf" OR "ornak/publications" "Spanning-Tree Games"` — MFCS 2018 only.
    - `"matroid game" "greedy" "competitive ratio" "5/3" OR "spanning-tree"` — cites MFCS 2018 `[5/3, 2]` only.
    - `"Dan Hefetz" "spanning-tree" OR "Gal Vardi" "spanning-tree" OR "Amir Lellouche" "spanning-tree"` — MFCS 2018 only.
    - `0` prior resolutions of the exact `5/3` simple-graph competitive ratio.

## 5. Disclosed Residuals

1. `OpenAlex`: skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. `Crossref` title search & `Semantic Scholar` `paper/search`: `HTTP 429` (stopped immediately; `CR BF25`, `S2 MFCS18`, and `S2 BF25` all succeeded `HTTP 200`).
3. `DBLP` (Anubis PoW `202`) and `ECCC` (maintenance page): skipped without bypass.
4. `http://www.cs.huji.ac.il/~ornak/publications/mfcs18a.pdf`: timed out on single `10s` `HEAD` probe (also timed out in `scout-3`/`watch-4`).
5. `DataCite` `"spanning-tree game" AND greedy`: timed out once (exact DOI, authors, and all `11/11` `"Spanning-Tree Games"` hits succeeded).
6. `zbMATH` `"spanning-tree" "5/3" "greedy"` returned `2` full proceedings volumes (`SODA 2020`, `MFCS 2025`), individual papers inside closed volumes not enumerated.
7. Broad/truncated tails: `Zenodo` (`2920`/`28788`), `LeftToSolve` (`2006`/`1131`/`1390` — top 5 sampled), `GitHub` issues (`62` — top 15 inspected), `2/8` `search_web` queries returned no summary (`"spanning-tree game" "competitive ratio" "5/3" OR "better than 2"` and `"spanning-tree game" "5/3" OR "5/3 and 2" OR "better than 2"`).
8. `MathSciNet` and `Google Scholar`: not queried (closed/anti-bot).
