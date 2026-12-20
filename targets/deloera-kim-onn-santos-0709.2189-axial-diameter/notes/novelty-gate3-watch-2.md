# Gate 3 Independent Pre-Promotion Novelty Audit (`watch-2`) — `deloera-kim-onn-santos-0709.2189-axial-diameter`

- **Verdict:** **`PASS`** (independent Gate 3 watcher `watch-2` ≠ Gate 2 `watch-1` `#1661`)
- **Timestamp:** `2026-12-20T11:30Z`
- **Target:** Jesús A. De Loera, Edward D. Kim, Shmuel Onn, and Francisco Santos, *"Graphs of Transportation Polytopes"*, `arXiv:0709.2189v1` (`2007-09-14`) / `v2` (`2009-04-01`; *J. Combin. Theory Ser. A* **116**(8):1306–1325, Nov 2009, `doi:10.1016/j.jcta.2009.03.010`), §2 shared-counter **`Conjecture 2.9`** (`graphs3waytransport.28march2009.tex` L798–803; **19.3 yrs v1 / 17.7 yrs v2**).

## 1. Closed Gate 2 Residuals (`watch-1` `#1661`)

- **Crossref primary record:** `CR 200 OK` on `10.1016/j.jcta.2009.03.010` (`is-referenced-by-count=30`, `updated-by=None`, empty CR abstract).
- **All 4 Russian multi-index LP papers closed via OpenAlex full abstracts:**
  - `10.1134/s106423071004009x` (`OA:W2018770269`, 2010), `s0005117911080066` (`OA:W2045588107`, 2011), `s0005117912010092` (`OA:W2016504434`, 2012), `s0005117913010086` (`OA:W2066081836`, 2013): all 4 study cycle/nested/decomposition/2-embedded **reducibility to network flow algorithms**, not axial polytope diameters.
- **Other closed DOIs via OpenAlex:**
  - `10.1016/j.disc.2019.111804` (`OA:W2999623507`): *"The diameter of the stable marriage polytope: Bounding from below"* (distinct polytope).
  - `10.1017/9781009257794` (`OA:W4395090473`): *Polytopes and Graphs* (Cambridge 2024 monograph).
- **All `55/55` `S2 DOI:10.1016/j.jcta.2009.03.010` titles inspected (`next=None`):** including every stub/thesis/newsletter entry (`#43–#55`, e.g., Burke 2021, Allen 2017 *Rook Polytopes*, Borgwardt 2015, Benson-Putnins 2015, Kirszenblat 2018, École Polytechnique 2012, *CCCG 2011*, *OPTIMA 84*, simplotopes, qualifying exam). Zero disproof titles.
- **Direct `.src` reads:**
  - **`1006.2416.src`** (`Dissertation-KimEdward-ScreenReformat.tex` L2762–2764, L3296–3330): Edward Kim's June 2010 PhD thesis literally restates Conjecture 2.9 verbatim **7 months after *JCTA* Nov 2009 publication**.
  - **`0911.4982`** (`Bremner–Deza–Hua–Schewe`), **`1108.4272`** (`Bonifas–Di Summa–Eisenbrand–Hähnle–Niemeier`), **`2603.08767`** (`Iosif 2026`): scanned (`rc=0`), none disprove Conjecture 2.9.

## 2. Independent `#1194` + `#1245` Channel Sweep

- **OpenAlex single-work:** `W1989756312` (`cited=57, retr=False`; `2026:2, 2024:3, 2023:2, ...`). **Quota flag:** add `W1989756312` to `watch/quota.txt` to inspect the `2`-citation gap vs. `S2=55/55` (incl. `2026:2` vs. `2603.08767`) after OA reset.
- **GitHub API (`issues` + `repositories`, all `200 OK`):**
  - `search/issues`: `"0709.2189"` (`0`), `"axial transportation"` (`2` unrelated), `"3-way transportation polytope"` (`1`: `morph-kem#196`), `"multi-index transportation" diameter` (`1`: `morph-kem#195`), `"De Loera" "Onn" "Santos"` (`1`: `ORION#895`). **All 3 substantive issues + comments inspected:** `ORION#895` cites De Loera et al. 2008 *N-fold IP* / Graver bases; `morph-kem#195/#196` cover crypto benchmarks (binary 3-way marginal fibre / rigidity matroids). Zero match.
  - `search/repositories`: `"0709.2189"` (`0`), `"axial transportation polytope"` (`0`), `"3-way transportation polytope"` (`1`: `falmendrah/transportation-polytope-generator`, pushed `2024-09-18`, De Loera–Onn embedding tool).
- **Aggregators & snapshots:** `Figshare` (`0/0/0`), `HexagonMath` (`0/0/0`), quoted `Zenodo` (`0/0/0` + `1` unrelated `28397`), `isitsolved.com` (`0` relevant), `tools/novelty_grep.py` (`0` relevant), `watch-4`/`watch-1` snapshots (`0` hits).
- **Live `arXiv` (`--no-cache`, `5/5` synonym queries):** `multi-index transportation`+`diameter` (`0`), `3-index`+`transportation polytope`+`diameter` (`0`), `axial`+`transportation polytope`+`diameter` (`2`: `0709.2189`, `1006.2416`), `Kravtsov`+`transportation polytope` (`1`: `1307.0124`), `Borgwardt`+`transportation`+`diameter` (`3`, incl. `1603.00325`).
- **`search_web` (`5` synonym-shift queries):** `"axial transportation polytope" "diameter" ("f - d" OR "6" OR "7")`, `"Kravtsov" ("axial" OR "multi-index" OR "3-index") "diameter"`, `"Borgwardt" "axial" "diameter" 2015`, `"3x3x3" "transportation polytope" "diameter" ("6" OR "7" OR "3241")`, `"Data Analysis through Polyhedral Theory" "axial" "diameter"` → `0` disproofs.

## 3. Disclosed Residuals

- `OA filter=cites:` daily-capped (`HTTP 429`; `W1989756312 cit=57` vs `S2=55/55` — **2-citation gap**, flagged for `watch/quota.txt`).
- `CR` returned `HTTP 429` on citing DOIs (after `200` on `jcta.2009.03.010`); `S2 ARXIV:0709.2189`, `ARXIV:1307.0124`, `ARXIV:1006.2416` returned `429` (covered via `S2 DOI=55/55` and direct `.src` reads).
- Unread closed/paywalled full texts: VoR `10.1016/j.jcta.2009.03.010` (Kim's June 2010 thesis `1006.2416` restates Conjecture 2.9 7 mos post-VoR), Borgwardt 2015 Habilitation PDF (`CorpusId:60417112`), `10.1007/s10107-011-0504-9` (partition polytopes; empty OA abstract), `10.1017/9781009257794` book, `10.1016/j.disc.2019.111804` PDF (stable marriage polytope), and `12` undated/stub titles in `S2 55/55` (all inspected by title).
