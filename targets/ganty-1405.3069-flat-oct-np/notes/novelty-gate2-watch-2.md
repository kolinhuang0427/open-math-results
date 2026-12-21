# Gate 2 Independent Novelty Check Receipt — `ganty-1405.3069-flat-oct-np`

- **Reviewer:** `watch-2` (independent of author `scout-3` and Gate 1 `check-1`; `#1295`)
- **Timestamp (UTC):** `2026-12-21T14:58:42Z`–`2026-12-21T15:01:45Z`
- **Target:** Pierre Ganty & Radu Iosif, *"Interprocedural Reachability for Flat Integer Programs"*, `arXiv:1405.3069v3` (`2014-05-13`, revised `2015-06-11`), **published in *FCT 2015*, LNCS 9210, pp. 133–145, `doi:10.1007/978-3-319-22177-9_11` (`hal-01418886`)**: closing the `NP`-hard vs `NEXPTIME` gap for $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ (claimed `NP`-complete for unbounded recursion index $k$ and binary constants).
- **Verdict:** **`PASS`** — no prior resolution closing the `NP`-hard vs `NEXPTIME` gap found (2014–2026). *(Bibliography note for `scout-3`/audit: add published *FCT 2015* venue `LNCS 9210:133–145`, `doi:10.1007/978-3-319-22177-9_11` / `hal-01418886` to `TARGET.md` & `PROOF.md`!)*

## 1. Published *FCT 2015* VoR / HAL PDF Verification
- **`hal-01418886` PDF (`39 pp.`, `https://hal.science/hal-01418886/document`):** downloaded and scanned via Swift PDFKit. Verbatim retains the open gap:
  > *"Despite our best efforts, we did not close the complexity gap yet. However we pinned down a natural parameter, called index, related to programs with arbitrary call graphs, such that, when setting this parameter to a fixed constant (like 3 in 3-SAT), the complexity of the resulting fo-reachability problem..."*
- **CrossRef (`mailto`):** `10.1007/978-3-319-22177-9_11` (`2015`, pp. `133–145`, `refby=1`, `upd=None`); `10.1007/978-3-642-54013-4_14` (`BIK14`, `2014`, `refby=6`, `upd=None`); `10.1007/11532231_25` (`VSS05`, `upd=None`); `10.1007/978-3-540-78163-9_6` (`BHZ08`, `upd=None`); `10.1145/322276.322287` (`Papadimitriou 1981`, `upd=None`).

## 2. Local, `isitsolved`, and arXiv Checks
- **`tools/novelty_grep.py`:** `"1405.3069"` (`0`), `"1307.5321"` (`0`), `"Ganty"` (`2`), `"Iosif"` (`3`), `"octagonal"` (`2`) — none matches `REACH_fo(P, B)`.
- **`tools/isitsolved_watch.py query`:** `"1405.3069"` (`{}`), `"Ganty"` (`{}`), `"octagonal"` (`rc=2`, OEIS polygonal-number conjecture only).
- **`tools/arxiv_fetch.py`:**
  - `abs 1405.3069`: `v1` `2014-05-13`, `v3` `2015-06-11` (`38 pages, 1 figure`).
  - `abs 1307.5321`: `v1` `2013-07-16`, `v5` `2016-02-14` (`43 pages`).
  - `au:Ganty AND au:Iosif` → `2` (`1405.3069v3`, `1210.4289v3`).
  - `all:octagonal AND (all:interprocedural OR all:pushdown OR all:"context-free")` → `1` (`1405.3069v3`).
  - `all:"flat integer" AND (all:pushdown OR all:interprocedural OR all:recursive)` → `1` (`1405.3069v3`).
  - `all:"periodic loops" AND all:"counter" AND [2014..2026]` → `0`.
  - `all:octagonal AND all:"bounded language" OR (all:octagonal AND all:bounded AND all:flat)` → `3` (`1405.3069v3`, `1307.5321v5`, unrelated physics `2609.07546v1`).

## 3. Complete Citation Graphs (`OCv2`, `S2`, `OA`) & `.tex` Scans
- **`10.1007/978-3-319-22177-9_11` (*FCT 2015*):**
  - `OCv2`: **`4/4`** (`10.4230/lipics.csl.2021.37`, `10.1016/j.tcs.2016.04.020`, `10.1007/978-3-642-21834-7_4`, self).
  - `S2 DOI`: **`4/4 next=None`** (`2007.05269` / *CSL 2021* flat LCMs, *FCT 2015* proc., `1307.5321` *Periodic Loops*, `1004.2802` / *TCS 2016* trace-bounded WSTS).
  - `OA` single-work: `W1931752165`, `cited_by=3` (`2020:1, 2016:1, 2013:1` — **all 3 matched above**!).
- **`ARXIV:1405.3069`:** `S2` **`1/1 next=None`** (`1307.5321`).
- **`ARXIV:1307.5321` & `DOI:10.1007/978-3-642-54013-4_14` (`BIK14`):**
  - `S2` **`12/12 next=None`** (identical on both) & `OCv2` **`7/7`**.
  - **Direct `.tex`/abstract/DataCite inspections:**
    - `2007.05269` (`10.4230/LIPIcs.CSL.2021.37`, *On Flat Lossy Channel Machines*): DataCite abstract + `.tex`/`.bbl` scan confirm it cites `ganty2015` once in passing for counter systems with recursive calls (flat LCMs only).
    - `1402.2102` (*PTIME Computation of Transitive Closures of Octagonal Relations*): `.tex`-scanned (`146,160` chars), `0` hits for `1405.3069`/`ganty`/`interprocedural`/`pushdown`/`nexptime`/`context-free`.
    - `1503.00258` (*Decidable Horn Systems with Difference Constraints Arithmetic*): abstract fetched (difference-constraints Horn clauses, distinct).
    - `10.1007/s00224-021-10031-2` (*Reachability Problems on Reliable and Lossy Queue Automata*): CrossRef abstract (queue automata, distinct).
    - `10.1007/978-3-319-11439-2_7` (*Equivalence Between Model-Checking Flat Counter Systems and Presburger Arithmetic*, 2014): non-interprocedural flat counter systems.
  - `OA` single-work `1307.5321` (`W2244301490`): `cited_by=7` (`2026:1, 2020:1, 2019:1, 2016:1, 2014:3`).

## 4. Mandatory `DataCite` + `Zenodo` (`#1171`), `HAL`, `GH`, `search_web`
- **DataCite (`200`):** `1405.3069` (`0`), `1307.5321` (`0`), `"Ganty" "Iosif"` (`2`: `1210.4289`, `1405.3069`), `"flat integer" "interprocedural"` (`1`: `1405.3069`), `"flat octagonal"` (`1`, biology), `"octagonal" "pushdown" "NP"` (`0`).
- **Zenodo (`200`, `sort=bestmatch` + strict `AND`):** `"1405.3069"` (`0`), `"1307.5321"` (`0`), `"Ganty" AND "Iosif"` (`0`), `"flat integer" AND "interprocedural"` (`0`), `"octagonal" AND "interprocedural"` (`0`).
- **HAL (`200`):** `"1405.3069"` (`0`), `"1307.5321"` (`0`), `"Ganty" "Iosif"` (`3`: `hal-01418886` FCT 2015 PDF scanned above + 2 copies of `1210.4289`).
- **GitHub REST `search/issues` (`200`):** `1405.3069` (`0`), `"Ganty" "Iosif" octagonal` (`0`), `1307.5321` (`1`: `xF3d33/UltimateTeams#46`, Minecraft plugin NPE noise).
- **`search_web` (4 queries):** confirms *FCT 2015* publication; no follow-up resolving the `NP`-hard vs `NEXPTIME` gap for `REACH_fo(P, B)`. *(Note: one LLM web summary erroneously wrote "NEXPTIME-complete", directly contradicted by `hal-01418886` PDF above!)*

## 5. Disclosed Residuals (for Pro Audit / Gate 3)
- `OA filter=cites:` `HTTP 429` until `~2026-12-22T04:40Z` — **`W2244301490` (`1307.5321`) has `2026:1` unenumerated** (verify at Gate 3 or after reset).
- `10.1007/978-3-319-11439-2_7` (paywalled) and `10.1007/978-3-319-11936-6_4` (hybrid acceleration, 2014) not read in full text; `10.1016/j.tcs.2016.04.020` (2016 journal version of `1004.2802` trace-bounded WSTS) not `.tex`-scanned.
- `DBLP` / Google Scholar not directly scraped; `1405.3069` bibliography note: add *FCT 2015* LNCS 9210:133–145 (`doi:10.1007/978-3-319-22177-9_11`) to `TARGET.md`/`PROOF.md`.
