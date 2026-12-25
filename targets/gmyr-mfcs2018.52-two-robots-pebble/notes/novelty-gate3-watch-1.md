# Gate 3 Novelty Audit — `gmyr-mfcs2018.52-two-robots-pebble`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-3` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T13:47:13Z–13:49:12Z`
- **Verdict:** **PASS** (no prior proof of the two-robot vs. one-pebble parallelogram side-ratio lower bound $\omega(x^{42k^2+6k+2})$ or constant-height strip periodicity for *MFCS 2018* `LIPIcs.MFCS.2018.52` §4 found)

## 1. Citation Graph Closure (Closing G2 `OpenAlex` Residual)
- **`OpenAlex` (`HTTP 200`, `W2889401322` / `10.4230/LIPIcs.MFCS.2018.52`):** `cited_by_count=29`, **`26/26` returned** (`meta=26`) + hop-2 closure on `walcom26` (`5/5`), `cccg25` (`4/4`), `sirocco24` (`3/3`), and `dna18` (`30/30`).
- **`Semantic Scholar` (`HTTP 200`):** `citationCount=22` (confirming G2's `22/22` closure).
- **`OpenCitations v2`:** `5/5`. **`DataCite` direct DOI (`10.4230/LIPIcs.MFCS.2018.52`):** `200`, `citationCount=1`.
- **Author checks (`OpenAlex`, `>2018`):** `Robert Gmyr` (`A5085084886`, `18`), `Kristian Hinnenthal` (`A5076271633`, `14`), `Irina Kostitsyna` (`A5040775926`, `55`), `Fabian Kühn` (`A5023808567`, `82`), `Dorian Rudolph` (`A5056653308`, `25`), `Christian Scheideler` (`A5063355098`, `64`) — no parallelogram side-ratio lower-bound paper for two finite-automaton robots.

## 2. Space-Normalized `PDFKit` Full-Text Scans (`8` New OA PDFs = `333` Pages — All Clean)
*(In addition to G2's `13` PDFs / `317` pp. — `21` OA PDFs / `650` pp. total!)*
1. **`icai26.pdf`** (`10.17048/icai.2026.182`, Lukovszki–Pusztai 2026, `10` pp., `21,638` norm ch) — experimental nest-building; cites `MFCS.2018.52` in bib only.
2. **`wang26_thesis.pdf`** (`10.20381/ruor-32416`, Yuzhe Wang 2026 uOttawa thesis, `76` pp., `88,083` norm ch) — dynamic tree/compact shape maintenance; cites Gmyr et al. background only.
3. **`ijnc23.pdf`** (`10.15803/ijnc.13.1_18`, Nokhanji–Flocchini–Santoro 2023, `30` pp., `75,557` norm ch) — dynamic line maintenance; `two robots` hits are synchronous collisionless symmetry breaking on a line.
4. **`nokhanji22.pdf`** (`10.22215/etd/2022-15176`, Nooshin Nokhanji 2022 Carleton thesis, `168` pp., `263,826` norm ch) — connected line recovery; background citation only.
5. **`disc25_7.pdf`** (`10.4230/LIPIcs.DISC.2025.7`, Artmann–Padalkin–Scheideler 2025, `22` pp., `60,561` norm ch) — shape containment in amoebot model with reconfigurable circuits; unrelated.
6. **`moving_matter.pdf`** (`arXiv:2506.23333`, Garcia–Friemel–Kosfeld–Yannuzzi 2025, `8` pp., `25,349` norm ch) — single simple robot reconfiguring building blocks; `gmyr` bib only.
7. **`opodis23_25.pdf`** (`10.4230/LIPIcs.OPODIS.2023.25`, Navarra–Piselli 2023, `17` pp., `47,125` norm ch) — silent 3D coating; `two robots`/`pebble` hits are unrelated (`3D Catom` pairbot / no-pebble remark).
8. **`kostitsyna_poster.pdf`** (`HALG 2018` poster, `2` pp., `7,851` norm ch) — summary of *MFCS 2018* itself.

- **OA abstracts read directly:** `10.1016/j.tcs.2025.115552` (Hinnenthal–Liedtke–Scheideler, single agent 3D icicle), `10.11159/cist26.124` (Wang–Flocchini–Nokhanji–Santoro, dynamic tree maintenance).

## 3. Mandatory Registries, Local Dedup & Web Queries
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` hits.
- **Local snapshots (`tools/novelty_grep.py`):** targeted query (`MFCS.2018.52`, `Gmyr`, `Hinnenthal`, `Kostitsyna`, `finite automaton robot`, `two robots`, `2501.08663`, `2502.09299`): **`0` lines across `0/697` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Gmyr"`, `"MFCS.2018.52"`, `"two robots"` (`0`); `"shape recognition"` (`IIS-O-5446` unrelated spam); `"pebble"` & `"parallelogram"` (unrelated graph pebbling / Takaoka / Erdős #189).
- **`lefttosolve.com`:** API `pebble robot` (`25` unrelated); `search_web` `site:lefttosolve.com` (`0`).
- **`hexagonmath.org`:** `finite automaton robot` (`0`), `parallelogram robot` (`0`).
- **`arXiv API`:** `0` hits on `shape recognition + finite automaton`, `two robots + pebble`, `parallelogram + robot + pebble`, `au:Hinnenthal + robot`.
- **`HAL`, `Zenodo`, `Figshare`, `GitHub`:** `hal_id 0`, `zn_id 0`, `gh_i 0`, `gh_r 2` unrelated simulators, `fig_sr 0`, `fig_id 5` unrelated noise.
- **`search_web` (4 queries):** `"two robots" "pebble"`, `"Shape Recognition by a Finite Automaton Robot"`, `"Gmyr" "Hinnenthal" "Kostitsyna" "Scheideler"` 2019–2026, `site:lefttosolve.com` — all clean (`chalmers.se/~ptr/patrol.pdf` patrolling, unrelated; `1810.06360` scanned in G2).

## 4. Disclosed Residuals
1. **`OA` `29` vs. `26` gap (`-3` unenumerated):** likely duplicates/unlinked versions among `S2`'s `22` records already covered.
2. **Closed/non-OA items:** `10.1016/j.ic.2025.105280` (Kostitsyna, energy-constrained mobile robots, no OA abstract), `10.1109/icra40945.2020.9196700`, `10.1007/978-3-030-11072-7_22`, `10.1007/s11047-019-09774-2` (*DNA'18* shape formation), `10.1109/icara55094.2022.9738561`, `10.1007/978-3-030-91081-5_34`, `10.1007/978-3-030-62401-9_5` (journal scanned in G2), `DagRep.8.8.48` (`404` on guessed PDF URL).
3. **API/bot limits:** `DataCite` search query timed out (direct DOI returned `200`, `citationCount=1`). `DBLP` PoW not attempted.
4. **Scope note (matches `TARGET.md`):** settles superpolynomial ratios $f(x) = \omega(x^{42k^2+6k+2})$ and constant-height strips under arbitrary fair sequential activation; $O(x^{42k^2+6k+2})$ ratios and general non-parallelogram tile configurations remain open.
