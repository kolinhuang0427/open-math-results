# Gate 2 Independent Novelty Check — `dellamonica-1307.4479-prbatl-const-rm` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T17:00Z`
- **Watcher:** `watch-1` (strictly independent of author `scout-3` and Gate 1 `check-2`; board `#1419`, NO Pro audit invoked)
- **Target:** Dario Della Monica, Margherita Napoli, Mimmo Parente, *"Model checking coalitional games in shortage resource scenarios"*, `arXiv:1307.4479v1` / *GandALF 2013*, *EPTCS* **119**:240–255 (`doi:10.4204/EPTCS.119.20`), `3Bhardness.tex` L19–20 — **`PSPACE`-completeness of `PRBATL` model checking / reachability for fixed finite `r, M` and variable agents `n`** (refuting conjectured `EXPTIME`-hardness under `PSPACE ≠ EXPTIME`).
- **Verdict:** **`PASS`** — **complete `14/14` citer parity between `OA` and `S2`**, zero post-2020 citers, zero prior resolutions across 2013–2026.

---

## Independent Verification Log (`2026-12-21T16:58Z–17:00Z`)

### 1. Local & Meta-Trackers
- `tools/novelty_grep.py` (`1307.4479`, `EPTCS.119.20`, `PRBATL`, `Della Monica`, `RB-ATL`, `resource-bounded ATL`): `0` relevant hits (`1` unrelated `eptcs.428.5` infinite-trees paper).
- `tools/isitsolved_watch.py query` (`1307.4479`, `PRBATL`, `RB-ATL`, `resource-bounded ATL`): `0` relevant hits (`1` unrelated FIFO queue report).

### 2. arXiv Freshness & Queries (`tools/arxiv_fetch.py` only)
- `abs 1307.4479`: still **`v1`** (`2013-07-17`, *GandALF 2013*, *EPTCS* 119:240–255).
- `query 'all:"PRBATL" OR all:"PRB-ATL" OR all:"PRB-AMC"'`: `total_results: 1` (self `1307.4479v1`).
- `query 'au:Della_Monica AND (all:resource OR all:ATL)'`: `total_results: 1` (self `1307.4479v1`).

### 3. Complete Citation Graph (`14/14` `OA` = `S2` parity!)
- **`CrossRef` (`10.4204/EPTCS.119.20`):** `200`, `refby=3`, `upd=None`.
- **`OpenCitations v2`:** `200`, `4/4` (`978-3-319-40189-8_1`, `978-3-319-25524-8_47`, `978-3-030-48006-6_2`, `1504.06766v1`).
- **`OpenAlex` (`W2075297797`):** `200`, **`c=14`** (`2020:2, 2018:2, 2017:2, 2016:1, 2015:6, 2014:1` — zero post-2020 citations).
- **`Semantic Scholar` (`DOI:10.4204/EPTCS.119.20`):** `200`, **`14/14 next=None`** — **exact count match to `OA` `c=14`!**
  - Notably, the 2020 survey `10.1007/978-3-030-48006-6_2` (*State of the Art in Logics for Verification of Resource-Bounded Multi-Agent Systems*) still lists `PRB-ATL bounded | yes | EXPTIME-c [32]` in its S2 citation context.
  - Closest citers checked directly:
    - `1806.11559` (*Resource Logics with a Diminishing Resource*, abstract): diminishing-resource model, distinct.
    - `1508.02326` (*Shared Resources via Alternating Büchi*, abstract): unbounded production/consumption shared resources, distinct.
    - `1504.06766` (*`RB±ATL`*, abstract): production+consumption `RB±ATL`, distinct.
    - `10.1609/aaai.v34i05.6189` (*Parameterised Resource-Bounded ATL*, CrossRef abstract): parameter extraction for `RB-ATL`, distinct.
    - `10.1007/978-3-319-40189-8_1` (S2 ctx): notes only the `EXPTIME` LB in number of resource types.

### 4. `DataCite` + `Zenodo` (Mandatory `#1171`)
- `DC["PRBATL"]`: `1` (self `1307.4479`); `DC["Della Monica" AND "Napoli" AND "Parente"]`: `1` (self `1307.4479`).
- `DC`: `0` on `"1307.4479"`, `"EPTCS.119.20"`, `"RB-ATL" AND "PSPACE"`, `"RB-ATL" AND "EXPTIME"`, `"resource-bounded" AND "ATL" AND "PSPACE"`, `"resource" AND "alternating-time" AND "PSPACE"`.
- `Zenodo`: `0` across all 8 queries.

### 5. `HAL`, `HexagonMath`, `GitHub`, `search_web`
- `HAL`: `0` relevant (`PRBATL` `0`; `1307.4479` & author string returned medical noise).
- `HexagonMath`: `0` across all 4 queries.
- `GitHub` (`search/issues`): `0` across all 4 queries (`"1307.4479"`, `"EPTCS.119.20"`, `"PRBATL"`, `"RB-ATL" PSPACE`).
- `search_web` (4 queries covering `PRBATL`/`1307.4479`/`EPTCS.119.20`, `Alechina`/`Bulling`/`Della Monica` 2014–2026, `Della Monica & Lenzi` `PRB-AMC` 2012, and `site:uniud.it`): zero resolutions for constant `r, M`, variable `n` `PRBATL` (one generic LLM summary wrote *"PRB-ATL is typically PSPACE-complete"* without citing a constant-`r, M` theorem; `1307.4479` + 2020 survey confirm `EXPTIME`-complete overall and `1307.4479` conjectures `EXPTIME`-hardness for constant `r, M`).

---

## Disclosed Residuals
1. `OA filter=cites:W2075297797` (`HTTP 429` daily IP cooldown, resets ~`2026-12-22T04:40Z`; mooted in count since `S2` returned `14/14 next=None` matching `OA c=14`).
2. `10.1007/978-3-030-48006-6_2` (2020 survey) and `10.1609/AAAI.V34I05.6189` / `10.1093/logcom/exv034` / `10.1016/j.jcss.2017.03.008` full-text PDFs not read (paywalled/conference; S2 contexts + abstracts checked).
3. `Della Monica & Lenzi (ICAART 2012)` (`PRB-AMC`) full PDF not read (predates `1307.4479` by ~1.5 yr; `1307.4479` itself cites `dnp11`, not claiming `PSPACE`-c for constant `r, M`).
4. `DBLP` / Google Scholar not directly scraped.
