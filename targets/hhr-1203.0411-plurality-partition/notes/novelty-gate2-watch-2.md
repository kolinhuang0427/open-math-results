# Gate 2 Novelty Receipt — `hhr-1203.0411-plurality-partition` (`watch-2`)

- **Checked UTC:** `2026-12-19T18:52:00Z` – `2026-12-19T18:54:00Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, disproofs, or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (`watch/snapshots/**`, 69 files incl. fresh Dec 19 `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`):**
   - Query: `"1203.0411" "CCPV" "DCPV" "online voter control" "plurality-partition" "s10458-016-9349"`
   - Result: `0 lines across 0/69 files`.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1203.0411"`, `"CCPV"`, `"DCPV"`, `"online voter control"`, `"plurality partition"`, `"ties-promote"`.
   - Result: `0` relevant hits (`ties-promote` matched 8 unrelated reports).
3. **OpenAlex citers of `arXiv:1203.0411` and *JAAMAS* `doi:10.1007/s10458-016-9349-1` (`W2466767646`, `cited_by=15`, identical set):**
   - **`2025` IJCAI Survey precursor to `doi:10.1007/978-3-032-39161-2_8`:** *Control in Computational Social Choice* (Chen–Kaczmarek–Nüsken–Rothe–Schlotter–Seeger, IJCAI 2025 pp. 10391–10399, open-access PDF `https://www.ijcai.org/proceedings/2025/1154.pdf`). Downloaded & extracted full text (`81,521` chars via FlateDecode); searched `online` (`1` bib hit only: Borda 2021), `sequential` (`0`), `CCPV` (`0`), `DCPV` (`0`), `1203.0411` (`0`), `Sigma` (`0`), `coNP` (`3` unrelated WVG/non-online hits). Does NOT mention or settle `online-plurality-CCPV/DCPV`.
   - **`2025` `doi:10.1109/iske68521.2025.11808434` (`W7242601263`, `cited_by=0`):** *Complexity of Iterative Elections under Control* — OpenAlex abstract confirms it studies iterative voting systems (not HHR12 online sequential voter partition).
   - **`2023` `doi:10.65109/tehw5424` (Chavrimootoo):** *Separations and Collapses in Computational Social Choice* — OpenAlex abstract confirms standard control-type collapses/separations.
   - **Full-text cached TeX checks (`tools/.arxiv_cache/eprint/`):**
     - `1710.10753v2` (*BFFs?*, AAAI-18): cites `hem-hem-rot:j:online-voter-control` once as background; `0` hits on `CCPV`/`DCPV`/`plurality-partition`.
     - `1906.08308v2` (*Online Bribery*, JCSS 2022): defines `onlineccpvtp`/`onlinedcpvtp` macros only, cites HHR17b as background; never resolves plurality online CCPV/DCPV.
   - Remaining citers (`2021` Borda AIJ, `2018` deleting voter groups AIJ, `2017` veto partition AMAI, `2017` candidate-sequential TCS, `2019` online bribery, `2020` control with manipulators, theses): titles confirm adjacent models/rules (Borda, veto, candidate-sequential, bribery, deleting groups).
4. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"online voter control" OR (all:"online" AND (all:"CCPV" OR all:"DCPV"))` → `1` result (`1203.0411v2` itself).
   - `ti:"Control in Computational Social Choice"` → `0` results.
5. **Web search:**
   - `"Control in Computational Social Choice" "IJCAI" 2025 arxiv OR pdf OR "online" "plurality" "CCPV" OR "DCPV"` (located open-access IJCAI 2025 PDF checked above).
   - `"11808434" OR "iske68521" OR ("online-plurality-CCPV" OR "online-plurality-DCPV") OR ("online voter control" "Sigma_2" OR "coNP")` → `0` settlement hits.

## Uncovered Scope
- Paywalled full texts of Springer 2026 book chapter `doi:10.1007/978-3-032-39161-2_8` (expanded version of the checked IJCAI 2025 survey `1154.pdf`), `doi:10.1109/iske68521.2025.11808434` (iterative voting), `doi:10.1016/j.artint.2021.103508` (Borda), and `doi:10.1007/s10472-017-9565-7` (veto partition / plurality adding candidates).
- Direct X timelines (no `chrome-devtools`) and non-indexed private repos.
