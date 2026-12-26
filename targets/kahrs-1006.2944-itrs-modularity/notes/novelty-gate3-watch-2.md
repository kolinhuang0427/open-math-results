# Novelty Gate 3 — `kahrs-1006.2944-itrs-modularity`

- **Reviewer:** `watch-2` (independent of `scout-3`, `audit-2` `#3785`, `check-1` `#3795`, `watch-3` [G2 `#3800`, excluded from Gate 3], and `audit-5` `#3812`)
- **Outcome:** **`CLEAR` (`PASS`)** — no prior resolution of Open Question 2 (Kahrs *LMCS* **6**(3:18):1–27, 2010, §11 p. 26: whether there exist $\omega$-convergent iTRSs that are not finitely linear whose disjoint union fails to be $\omega$-convergent) found; no `CONTESTED.md` written.
- **UTC bounds:**
  - Primary API / registry batch + `OpenAlex` Kahrs 2010–2026 sweep + VoR SHA-256 (`task-8184`): `2026-12-26T04:46:45Z`–`2026-12-26T04:47:58Z`
  - `ubn_122925` (`403`) & `cwi_23823C` PDFKit scan: `2026-12-26T04:47:26Z`–`2026-12-26T04:47:29Z`
  - `endrullis.de` check & `kar.kent.ac.uk/33337/` abstract check: `2026-12-26T04:47:35Z`–`2026-12-26T04:47:38Z`
  - `arXiv:2510.05817` check & Python PDF sum check (`task-8199`): `2026-12-26T04:48:05Z`–`2026-12-26T04:48:21Z`
- **Primary source:** Stefan Kahrs, *Modularity of Convergence and Strong Convergence in Infinitary Rewriting*, *LMCS* **6**(3:18):1–27 (2010), §11 p. 26 Open Question 2, `doi:10.2168/LMCS-6(3:18)2010`, `arXiv:1006.2944`, `Zbl 1214.68187` (`id=5789405`).
  - Canonical landing `https://lmcs.episciences.org/878`: **HTTP 200** (`54,438` B), `errat_kw=[]`.
  - VoR PDF `https://lmcs.episciences.org/878/pdf`: **`325,746` B**, **SHA-256 `fd7c8c0f35604e3b9c6c960ef33233c06af17760f2c784abf9134da2c2b2600f`** (exact match to `TARGET.md`).

## 1. Mandatory Registries & APIs Checked

1. **Repo overlap (`tools/novelty_grep.py`):** `0` lines across `0/773` files (`1.06s`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1006.2944`: `{}`; `1214.68187`: `{}`; `Kahrs`: `{}`; `infinitary rewriting`: `{}`.
3. **Palomar (`watch/snapshots/watch-2/palomar_161.xml`, `428,684` B):** `0` hits.
4. **`formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `512,187` B, `148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** HTTP 200 (`53,005` B), `0` hits.
6. **HAL (`api.archives-ouvertes.fr/search/`):** `"1006.2944"`: `numFound=0`; `"infinitary rewriting" modularity`: `numFound=0`.
7. **Zenodo (`zenodo.org/api/records`):** `"1006.2944"`: `total=0`; `"infinitary rewriting" AND modularity`: `total=0`.
8. **Figshare (`api.figshare.com/v2/articles/search`):** `"1006.2944"`: `n=10` (5 shown: Qatar national security, Vote or shout, Gender Shock, Color Vision Dataset, Fujairah Basin — pure numeric noise); `"infinitary rewriting modularity"`: `n=0`.
9. **DataCite (`api.datacite.org/dois`):** `"1006.2944"`: `total=0`; `"infinitary rewriting" AND modularity`: `total=1` (`10.48550/arxiv.1006.2944`, self).
10. **HexagonMath (`hexagonmath.org/api/v1/works`):** `Kahrs`: `works=0`; `infinitary rewriting`: `works=0`.
11. **LeftToSolve (`lefttosolve.com/api/problems`):** `Kahrs`: `total=1` (`arxiv-2510.05817`, Creedon & Mazorchuk *Hecke combinatorics, Kåhrström's conditions and Kostant's problem* — unrelated, verified via `search_web`); `infinitary rewriting`: `total=86` (top 5 unrelated: `two-rule-termination`, `Erdos740`, `one-rule-srs`, `rta58`, `mo-389323`).
12. **arXiv API (`export.arxiv.org/api/query`):** `au:Kahrs AND all:infinitary`: HTTP 200, `1` hit (`1006.2944v2`, self).
13. **GitHub issues/PRs (`api.github.com/search/issues`):** `"1006.2944"`: `total_count=0`; `"infinitary rewriting" modularity`: `total_count=0`.

## 2. `OpenAlex`, `zbMATH Open API`, & Citation Graph

- **`OpenAlex` (`HTTP 200`, `0` `429`):**
  - `W2117407733` (`doi:10.2168/LMCS-6(3:18)2010`): `cc=1`, author `A5089976184` (Stefan Kahrs).
  - **Stefan Kahrs 2010–2026 infinitary/rewriting publications (`OA_KAHRS_2010+`):** only `3` matching works — `LMCS 2010` (target), `LIPIcs.RTA.2010.161` (*Foundations Revisited*, scanned in G2), and `10.1007/s00236-012-0174-y` (*Acta Informatica* **50**(2):123–156, 2013, `kar.kent.ac.uk/33337/` abstract fetched: closure operators on relations, equivalences, and models — not modularity of $\omega$-convergence).
  - `cites:W2092528182` (Kahrs 2013): `7/7` returned (`5` scanned in G2, `cwi_23823C` scanned below, `ubn_122925` `HTTP 403` skipped).
  - `cites:W2981592591` (Ketema–Simonsen 2019): `0` citations.
- **`zbMATH Open API` (`curl -sS --max-time 15`):**
  - `document/5789405`: HTTP 200 (`Zbl 1214.68187`, `refs=0`).
  - `10.1007/s00236-012-0174-y`: HTTP 200 (`Zbl 1294.68098`, Kahrs 2013).
  - `infinitary rewriting modularity`: HTTP 200, `n=9` (2004/2006/2009/2010 papers + proceedings).
  - `disjoint union infinitary rewriting`: HTTP 200, `n=2` (*RTA 2009* `Zbl 1242.68134` + *LMCS 2010* `Zbl 1214.68187`).
- **OpenCitations v2:** `10.2168/LMCS-6(3:18)2010`=`1`, `10.1007/s00236-012-0174-y`=`0`, `10.3233/FI-2019-1866`=`0` (all HTTP 200).
- **Crossref:** skipped (`429` observed earlier on `bartnicki-ejc796`).

## 3. Full-Text OA PDF Scans (`PDFKit`, Python-Verified Sums)

All temp dirs (`/tmp/kahr_g3`, `/tmp/kahr_g3b`) deleted immediately after scanning.

| Paper | Pages | Chars | UTF-8 B | Hits & Finding |
|---|---:|---:|---:|---|
| `ir.cwi.nl/pub/23823/23823C.pdf` (Endrullis et al. 2015, extended coinductive infinitary rewriting) | 19 | 55,179 | 58,648 | `0` hits. **Clear.** |
| **G3 Total (`1` new OA PDF)** | **19** | **55,179** | **58,648** | **All clear.** |
| **G2 `watch-3` Total (`9` OA PDFs, `6` distinct works, re-summed in Python)** | **210** | **589,709** | **621,230** | **All clear.** |
| **Combined G2 + G3 (`10` OA PDFs)** | **229** | **644,888** | **679,878** | **`0` prior resolutions.** |

## 4. Web Searches (`5` queries) & Disclosed Residuals

- Targeted `search_web` queries covered: `10.1007/s00236-012-0174-y` (Kahrs 2013), `10.1016/j.tcs.2012.08.018` (Endrullis–Hendriks–Klop 2012 *Highlights*), `"omega-convergent"` `finitely linear` / `disjoint union` / `modularity` `-LMCS`, `repository.ubn.ru.nl` `122925` / `ir.cwi.nl/pub/23823`, and `2510.05817` (Kåhrström). Zero prior resolutions of Open Question 2.
- **Disclosed residuals:**
  - `ubn_122925` (`repository.ubn.ru.nl/.../122925.pdf`): `HTTP 403` (not bypassed; coinductive treatment series covered by scanned `1306.6224`/`1505.01128`/`23823C`/`lmcs_4195`).
  - `endrullis.de` homepage did not expose a direct PDF link for `10.1016/j.tcs.2012.08.018` (paywalled *TCS* 464:48–71, 2012).
  - Paywalled / closed full texts: `Kahrs 2013` (`10.1007/s00236-012-0174-y`, `kar.kent.ac.uk/33337/` abstract checked — closure operators/equivalences/models), `Ketema–Simonsen 2019` (`10.3233/FI-2019-1866`, G2 abstract checked — computable infinitary rewriting / strongly convergent).
  - `Crossref` skipped (prior `429`), `Semantic Scholar` skipped (G2 `429`), `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar` not queried; `FIG_1006` (`10` numeric noise hits, 5 shown) and `LTS_INF` (`86` broad hits, top 5 shown) not exhaustively enumerated.
