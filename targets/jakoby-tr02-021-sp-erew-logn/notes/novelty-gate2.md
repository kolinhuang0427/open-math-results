# Gate 2 Novelty Receipt — `jakoby-tr02-021-sp-erew-logn`

- **Checked UTC:** `2026-12-12T00:26:45Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior deterministic `O(log n)`-time, `O(n+m)`-processor EREW PRAM algorithms for directed SP recognition/decomposition found; `CHL01` confirmed errata-free in subsequent *SICOMP*/*PRAM* literature)
- **Exact Target:** Jakoby, Liśkiewicz & Reischuk (`ECCC TR02-021`, March 2002, §9 p. 27; *J. Algorithms* 60(2):85–114, 2006, `DOI:10.1016/j.jalgor.2004.06.010`): deterministic EREW PRAM recognizing directed two-terminal series-parallel graphs and constructing a binary SP-tree in `O(log(n+m))` time, `O(n+m)` processors, `O(n+m)` space (`O(log n)` time, `O(n)` processors for simple SP graphs).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR02-021" "series-parallel" "EREW" "Eppstein" "Jakoby" "de Fluiter" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (hits were `salamon-0904.4512`, Merino–Welsh, `ErewGoldsteinSIC`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR02-021"`, `"series-parallel EREW"`, `"Jakoby"` -> `counts={}` on all three.
3. **Citation Tracking for `JLR06` (`DOI:10.1016/j.jalgor.2004.06.010`):**
   - Counts: `CR c=14`, `OA c=19`, `S2 c=21`, **`OC n=14` — all `14/14` OC DOIs resolved:**
     - `2021-12` `10.1016/j.ipl.2021.106147` (Billstein–Schrader, *integral generalized flows in directed partial 2-trees*)
     - `2021-11` `10.1016/j.dam.2020.12.012` (*Cross–series–parallel digraphs*)
     - `2020` `10.1007/978-3-030-60884-2_33` (*Counting #2SAT on Series-Parallel Formulas*)
     - `2018` `10.1109/access.2018.2850706` (unrelated recommendation)
     - `2017-01` `10.1016/j.dam.2015.10.032` (cactus/block graphs)
     - `2012-06` `10.1109/ccc.2012.15` (surface-embedded reachability)
     - `2010-10` `10.1109/focs.2010.21` (logspace Bodlaender/Courcelle)
     - `2010-06` `10.1109/ccc.2010.36` (Stolee–Bourke–Vinodchandran, planar acyclic reachability)
     - `2010-03` `10.1145/1714450.1714451` (logspace bounded genus reduction)
     - `2009-12` `10.1007/s11464-009-0048-y` (flow games)
     - `2009-02` `10.1007/s00224-009-9172-z` (planar/grid reachability)
     - `2007` `10.1007/978-3-540-77050-3_18` (logspace shortest/longest paths in SP graphs)
     - (Plus 2 pre-2002/undated omitted in `>= 2002` filter; 0 EREW `O(log n)` SP recognition.)
4. **GitHub (`gh search code`):** `"series-parallel" "EREW"`, `"TR02-021"` -> `ICCS_2004_30360223` (`O(log|E| log*|E|)` time using `BF96`!), DBLP/course pages citing `TR02-021`.
5. **Web Search (`google_search`, 5 queries):** `"series-parallel" "EREW" "O(log n)" OR "log n"`, `"Jakoby" "Reischuk" "series-parallel" "EREW" OR "log n"`, `"series-parallel" "PREV_SAME_MIN" OR "ANSV" "EREW"`, `"Bodlaender" "de Fluiter" "series parallel" "O(log n)" OR "log*"`, `"Chong" "Han" "Lam" "spanning" "erratum" OR "bug" OR "flaw" OR "EREW"`:
   - Confirmed `Eppstein (1992)` is `O(log n)` CRCW / `O(log^2 n)` EREW; `Bodlaender–de Fluiter (1996/1997)` is `O(log m log* m)` EREW / `O(log m)` CRCW; **`CHL01` (`J. ACM 2001`)** confirmed errata-free (explicitly cited as settling deterministic `O(log n)` EREW connectivity/MST in Pettie–Ramachandran *SICOMP* and the 2020/2021 EREW MIS paper!).

## Uncovered Gaps

- Crossref search for `JLR04`, `Epp92`, `BF96`, `CHL01` hit HTTP `429`, and `S2` `/citations` for `JLR06` hit HTTP `429` (`~5–7` non-OC citers of `JLR06` outside `OC`'s `14`; Gate 1 checked `OA W1535347174` 19 citers, `Epp92` post-2000 pp. 1–2, and `BF96` 49 citers).
- X/Twitter not directly browsed (web search only).
