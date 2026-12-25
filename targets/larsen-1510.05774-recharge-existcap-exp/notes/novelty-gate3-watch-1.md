# Gate 3 Novelty Audit — `larsen-1510.05774-recharge-existcap-exp`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-3` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T13:03:37Z–13:06:10Z`
- **Verdict:** **PASS** (no prior resolution of *QAPL 2016* Problem 4 — `EXPSPACE`-completeness or tight double-exponential capacity bounds for average-bounded recharge games with existentially quantified capacity — found)

## 1. Citation Graph Closure (Closing G2's Prominent `OA 2026:4` & `S2 429` Residuals)
- **`OpenAlex` (`HTTP 200`, `W1804150711` covering `EPTCS.227.1` & `arXiv:1510.05774`):** `cited_by_count=13`, **`12/12` returned** (`meta=12`, incl. ALL **`2026:4`** citers flagged by G2!).
- **`Semantic Scholar` (`HTTP 200`, `DOI:10.4204/EPTCS.227.1`):** **`10/10` fetched** (surfacing **1 additional 2026 Zenodo paper** plus Zimmermann's 2018 Habilitation!).
- **`OpenCitations v2`:** `5/5`. **`Crossref`:** `HTTP 429` (stopped cleanly; G2 already obtained `is_ref=5`).
- **ALL 5 2026 Zenodo citing papers (`4` from `OA` + `1` from `S2`) `PDFKit`-scanned (space-normalized):**
  1. `W7222918379` (`10.5281/zenodo.23484606`, **Mantis Discovery**, Sept. 2026, *Repetition under a Deadline: Memory Bounds and Capacity Profiles*, `17` pp., `47,191` raw / `41,715` norm chars): cites `[5]` once in intro background ("recharge and average-energy games allow recurring replenishment under different objectives"); `0` `EXPSPACE`/`average-bounded`/`Problem 4`.
  2. `W7241953040` (`10.5281/zenodo.24732725`, **Ivo Vajc**, 1 Dec. 2026, *Universal Adaptive Reconstruction in Fault-Prone Relational Networks*, `7` pp., `23,000` raw / `19,449` norm chars): cites `[5]` once in intro background ("capacity-based recharge games"); `0` `EXPSPACE`/`average-bounded`.
  3. `W7241972255` (`10.5281/zenodo.24731760`, **Ivo Vajc**, 1 Dec. 2026): served identical `RT_SLEEP_Cycle_I.pdf` (`7` pp., scanned above).
  4. `W7242583484` (`10.5281/zenodo.24842074`, **M. R. Anderson**, 2026, *Persistence and Change under Admissibility Constraints*, `314` pp.; PhilPapers returned `403`, fetched official **Zenodo v1.3 OA PDF** `25259322`): cites Larsen–Laursen–Zimmermann 2016 once as prior energy-game treatment ("No priority is claimed for these methods"); `0` `EXPSPACE`/`average-bounded`.
  5. `S2 CorpusId:298580731` (`10.5281/zenodo.25494326`, **Ivo Vajc**, 21 Dec. 2026, *Regenerative Capacity, Recurrent Obstruction Laws... (RT-REGENESIS, Part II)*, `16` pp., `53,108` raw / `44,988` norm chars): cites `[7]` once in background list ("Energy, consumption and multiweighted games [5, 6, 7, 10, 11]"); `0` `recharge`/`EXPSPACE`/`average-bounded`.
- **Additional key OA PDFs `PDFKit`-scanned (`12` distinct non-self PDFs total = `1,438` pp.; `1,455` pp. incl. `cispa_paper.pdf` self):**
  - **S. L. R. Laursen (2016)**, PhD thesis (`10.5278/vbn.phd.engsci.00182`, `176` pp., `344,062` raw / `285,910` norm chars): Paper D p. 139 reproduces Problem 4's open problem verbatim ("However, it is an open problem whether these games can be solved in exponential time... absence of good upper bounds on the necessary capacity").
  - **M. Zimmermann (2018)**, Habilitation talk slides *Tradeoffs in Infinite Games* (`people.cs.aau.dk/~mzi/slides/WissenschaftlicherVortrag.pdf`, `162` pp., `50,775` raw chars): `0` `recharge`/`EXPSPACE`. Homepage `people.cs.aau.dk/~mzi/` confirms NO journal extension of *QAPL 2016* (rejecting a `search_web` LLM conflation with *Bouyer et al.* *Acta Informatica* 2018).
  - **P. Bouyer (2017)**, Dagstuhl slides (`dagstuhl17.pdf`, `46` pp.) & **Bouyer–Hofman–Markey–Randour–Zimmermann** *FoSSaCS 2017* (`hal-01566431`, `23` pp.): lower-bounded average-energy games; `recharge` used only for positive weights.
  - **Lemke & Bisping** (`LIPIcs.CONCUR.2025.29`, `19` pp.), **Ajdarów–Main–Novotný–Randour** (`LIPIcs.ICALP.2025.138`, `19` pp.), **Randour** (`arXiv:2509.04129v1`, `18` pp.), **Fijalkow** 2026 *Games on Graphs* (`arXiv:2305.10546`, `621` pp.): `0` `1510.05774`/`average-bounded`/Problem 4 hits.
- **Hop-2 `OpenAlex` closure:** `cav20_cmdp` (`W3025243458` `23/23`), `acta16_ae` (`W2964021571` `48/48`), `fossacs17` (`W2546285752` `19/19`), `eptcs312` (`W2999854810` `0/0`). Authors `Larsen` (`A5069362159`, `159` works `>2020`), `Laursen` (`A5076369061`, `0`), `Zimmermann` (`A5064596121`, `64` — contains namesake non-CS records; verified actual homepage directly).

## 2. Mandatory Registries, Local Dedup & Web Queries
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` hits.
- **Local snapshots (`tools/novelty_grep.py`):** `4` unrelated lines across `3/692` files.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"recharge"`, `"1510.05774"`, `"energy game"`, `"EPTCS.227"` — all `0` (`counts={}`).
- **`lefttosolve.com`:** API `recharge games` (`126` unrelated); `search_web` `site:lefttosolve.com` (`0`).
- **`hexagonmath.org`:** `recharge games` (`0`), `average-energy` (`0`).
- **`arXiv API`:** `1510.05774` still `v2`; `recharge games` (`1`: self), `average-bounded AND recharge` (`0`), `average-energy games` (`4`: known 2015–2016 cluster).
- **`HAL`, `Zenodo`, `DataCite`, `Figshare`:** `0` non-self hits.
- **`GitHub` API:** `3` unrelated repos; top `5` issues checked directly (`cslib-frontier#22405/#22290`, `atlas-lean#41158/#40388/#32647` — unrelated EXPSPACE/PSPACE Lean formalizations).
- **`search_web` (5 queries):** Problem 4/`EXPSPACE`/`average-bounded`, `"Limit Your Consumption"` 2023–2026, `"average-energy games" "recharge"` 2020–2026, `site:lefttosolve.com`, `"Tradeoffs in Infinite Games" 2018` — all clean (redirects followed and PDFs verified directly).

## 3. Disclosed Residuals
1. **`OA` `13` vs. `12` gap:** `1` unenumerated citation record in `W1804150711` (likely `S2` `2014 Cortier` spurious link, `2019 pbpc022e_ch11` power-driven computing, or `RT-REGENESIS Part II` already scanned via `S2`).
2. **Closed/paywalled non-recharge items:** `Shafik–Yakovlev–Das` *IEEE TC* 2018 & `pbpc022e_ch11` 2019 (real-power hardware computing), `Fu et al.` *IPL* 2022 (`10.1016/j.ipl.2022.106342`, Consumption MDPs), `van Rooyen–Timm` 2026 (Dining Philosophers games). `PhilPapers` returned `403` (Anderson 2026 read via Zenodo OA PDF `25259322`).
3. **API/bot limits:** `Crossref` returned `429` (stopped cleanly; G2 got `is_ref=5`). `DBLP`/`ECCC` PoW not attempted. Unauthenticated GH code search unavailable.
4. **Disambiguation:** `OA` `A5064596121` mixes non-CS namesake records for `Martin Zimmermann`; compensated by checking `people.cs.aau.dk/~mzi/` directly.
