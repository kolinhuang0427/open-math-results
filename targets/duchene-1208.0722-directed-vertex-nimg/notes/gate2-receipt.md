# Gate 2 Novelty Receipt — `targets/duchene-1208.0722-directed-vertex-nimg`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:01Z` (checks run `06:57Z–07:01Z`)
- **Target:** `targets/duchene-1208.0722-directed-vertex-nimg` — Duchêne & Renault, *"Vertex Nim played on graphs"*, `arXiv:1208.0722v1` / *Theoretical Computer Science* 516 (2014) 20–27, `doi:10.1016/j.tcs.2013.11.025`, §2 Remark (`v6.tex` L135–137): Stockman's **Directed `Vertex NimG`** (normal play, remove-then-move `NimG-RM`, weight-`0` vertices kept, moving from `0` loses) is `PSPACE`-complete for `w ≡ 1` (and every fixed `c >= 1`, `PSPACE`-hard for unbounded binary weights), even on strongly connected oriented digraphs.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Primary source & cached game-complexity papers
- `tools/arxiv_fetch.py query --id-list 1208.0722 --no-cache`: sole arXiv version is **`1208.0722v1`** (`2012-08-03T12:06:04Z`).
- `tools/.arxiv_cache/eprint/1208.0722/v6.tex` L120–150: confirms the exact Remark asking about directed remove-then-move `Vertex NimG` (*"conjecture that this game should be at least as hard as the game Geography (nevertheless the reduction needs to be done)"*).
- `tools/.arxiv_cache/eprint/1401.0400/MGPOG_sub_25-03.tex` (Renault & Schmidt, *TCS* 2015, `doi:10.1016/j.tcs.2015.06.034`): inspected Tables 1–4 (L430–451, L703–724). `NimG-RM` normal is listed as Polynomial only for *undirected* graphs (citing Duchêne–Renault 2014); does **not** address directed normal-play `Vertex NimG` (`NimG-RM`).
- `tools/.arxiv_cache/eprint/1101.1507/graphNim.tex` (Burke & George, *"A PSPACE-complete Graph Nim"*, `v3`): covers *undirected* `Neighboring Nim` (`NimG-MR` with self-loops, `w <= 2`) and asks about graphs without self-loops; does **not** treat directed `NimG-RM`.

### 2. Local repo & watch snapshots
- `ls -d targets/*1208.0722* targets/*nimg* targets/*duchene* targets/*stockman*`: `targets/duchene-1208.0722-adjacent-nim-ones` (different game: weight-1 `Adjacent Nim`) and `targets/rs-1401.0400-misere-nimg-mr-bipartite` (different game: undirected misère `NimG-MR`).
- `.venv/bin/python tools/novelty_grep.py "1208.0722" "NimG" "Stockman" "Duchêne" "Duchene" "Vertex NimG"`: only unrelated `hexagon:2612.02224` (binary rewrite games). `0` resolutions.

### 3. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail 1208.0722 NimG "Vertex NimG" Stockman "Adjacent Nim" "Duchêne"`: all `counts={}` (`0` hits).
- `lefttosolve.com/api/problems?q=NimG&limit=20`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `nimg` or `1208.0722`.

### 4. arXiv API & Citation graph (Crossref, OpenCitations v2, OpenAlex)
- `tools/arxiv_fetch.py query '(all:NimG OR all:"Nim on graphs" OR all:"Adjacent Nim" OR (all:Stockman AND all:Nim) OR (all:Duchêne AND all:Nim))' --max-results 20 --no-cache`: `9` results (`2509.05064v2`, `1803.02621v3`, `1707.07966v2`, `1502.04068v2`, `1401.0400v2`, `1208.0722v1`, `1206.5359v2`, `1101.1507v3`, `1010.1455v1`) — none solve directed `NimG-RM`.
- Crossref `10.1016/j.tcs.2013.11.025` (Duchêne–Renault, *TCS* 516, 2014): `is-referenced-by-count: 11`.
- OpenCitations v2 `doi:10.1016/j.tcs.2013.11.025`: **ALL `9/9` citers resolved** via Crossref:
  1. `10.1016/j.tcs.2026.115793` (Liang–Khoussainov–Yang, 2026, *Topological network-control games*) — different game.
  2. `10.1007/978-3-031-49193-1_11` (Liang–Khoussainov–Yang, *Topological Network-Control Games*) — different game.
  3. `10.1016/j.tcs.2025.115123` (Liang–Khoussainov–Xiao, 2025, *Network control games played on graphs*) — different game.
  4. `10.1007/978-981-96-1093-8_2` (Liang–Khoussainov–Yang, 2025, *Topological Network-Control Games Played on Graphs*) — different game.
  5. `10.1007/s00182-015-0489-3` (Duchêne–Dufour–Heubach, 2015, *Building Nim*) — different game.
  6. `10.1155/2016/1476359` (Adams–Dixon–Elder, 2016, *Combinatorial Analysis of a Subtraction Game on Graphs* / `Grim`) — different game.
  7. `10.1016/j.tcs.2015.06.034` (Renault–Schmidt, 2015, `arXiv:1401.0400v2`) — checked verbatim above.
  8. `10.2139/ssrn.4781351` (Liang–Khoussainov–Xiao, 2024, *Network Control Games Played on Graphs*) — different game.
  9. `10.1109/focs52979.2021.00119` (Burke–Ferland–Teng, FOCS 2021, *Grundy-Values in Undirected Geography*) — undirected Geography.
- OpenCitations v2 `doi:10.1016/j.tcs.2015.06.034` (Renault–Schmidt, *TCS* 2015): **ALL `2/2` citers resolved**: `10.1214/16-aap1190` (Basu–Holroyd–Martin 2016, random trapping games) and `10.1109/focs52979.2021.00119` (Burke–Ferland–Teng FOCS 2021).
- OpenAlex `W2020150749` (`10.1016/j.tcs.2013.11.025`, `cited_by: 15`): free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`), so full OpenAlex citer list could not be fetched.

### 5. Google Search (13 queries) & Notable Near-Miss Flagged
- Covered `"Vertex NimG" OR "NimG" "PSPACE"`, `"NimG" "Stockman" "directed"`, `"1208.0722" "PSPACE"`, `"Duchêne" "Renault" "NimG"`, `"Vertex Geography" "NimG"`, `"Nim on graphs" "remove" "move" "PSPACE"`, `site:github.com "NimG"`, `"The complexity of NimG"`, `"NimG-RM" "directed"`, `"14391" "NimG"`, `"Vertex Nim played on graphs" "conjecture"`, `"Vertex NimG" "remove then move"`, `"Vertexnim" "directed"`.
- **Near-miss / ambiguity flagged for Gate 3 & auditor:** **Dagstuhl Seminar 14391** (Sept 2014, https://www.dagstuhl.de/14391) summary under *Game Theory* states in passing: *"the game NimG, a generalization of both Nim and Geography, is polynomial-time solvable when restricted to undirected, bipartite graphs, whereas NimG is known to be PSPACE-complete for general graphs, both directed and undirected."* Note: the text does not distinguish `NimG-MR` (move-then-remove, where directed `w ≡ 1` is immediately `Directed Vertex Geography` and undirected `w <= 2` with self-loops is Burke–George 2011) from `NimG-RM` (remove-then-move, where undirected normal is actually **polynomial** per Duchêne–Renault 2014 — contradicting the summary if read as `NimG-RM`!). Thus Dagstuhl 14391 appears to refer to `NimG-MR` (and/or misère `NimG-RM` on bipartite graphs from Renault–Schmidt 2014/2015), **not** directed normal-play `NimG-RM`.

## Coverage Gaps / Limitations
- OpenAlex free daily IP budget exhausted (`resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- Paywalled *TCS* 516 (2014) camera-ready PDF not diffed against `arXiv:1208.0722v1`, and Stockman's (2004) unpublished thesis/presentation (*"The game of Nim on graphs: NimG"*) was not accessible directly.
- Note for Gate 3 (`c-wch-1` or `c-wch-3`): verify whether any Stockman 2004 / Burke–George / Renault–Schmidt / Dagstuhl 14391 talk PDF actually proved directed `NimG-RM` `PSPACE`-completeness (and note `cslib-frontier` doesn't cover NimG — verified via `gh`).
