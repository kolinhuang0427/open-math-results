# Gate 2 Novelty Receipt — `targets/ito-2009-list-edge-coloring-trees`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:11Z` (checks run `07:08Z–07:11Z`)
- **Target:** `targets/ito-2009-list-edge-coloring-trees` — Ito–Kamiński–Demaine (WADS 2009 / *DAM* 160(15):2199–2207, 2012, `doi:10.1016/j.dam.2012.05.014`) / Osawa–Suzuki–Ito–Zhou (`arXiv:1609.00109v1` / *IEICE Trans. Fundamentals* E101-A(1):232–238, 2018, `doi:10.1587/transfun.E101.A.232`, §1.2 L93–96): **`LIST EDGE-COLORING RECONFIGURATION` (`LECR`) on trees is `PSPACE`-complete** (radius-2 trees, `1 <= |L(e)| <= 4`, `|C| = |V_D| + 2|E_D|` linear in `|V(T)|`, `k` part of the input).
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Local repo, watch snapshots & `cslib-community/cslib-frontier`
- `ls -d targets/*list-edge* targets/*edge-color* targets/*ito-2009* targets/*1609.00109* targets/*subway*`: `0` prior targets.
- `.venv/bin/python tools/novelty_grep.py "1609.00109" "list edge-coloring" "list edge coloring" "LECR" "Subway Shuffle" "2003.09914"`: only unrelated hits (`1337#2233` List Edge-Coloring *Conjecture*, `hexagon:2612.01071` acyclic list edge coloring, `hexagon:2612.00667` subexp edge coloring, `IIS-C-3767` Schauz on-line List Edge Coloring). `0` hits on `LECR` / trees.
- `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278`-path Tier-1 snapshot): `cslib hits: []` (`0` paths matching `reconfig`, `edgecolor`, `listcolor`, `subway`, `edge_color`).
- `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.

### 2. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail 1609.00109 "edge coloring reconfiguration" "list edge" "Subway Shuffle" "2003.09914"`: `1609.00109` = `0`, `Subway Shuffle` = `0`, `2003.09914` = `0`, `edge coloring reconfiguration` = `1` unrelated (`IIS-C-2523`), `list edge` = unrelated coloring conjectures/reports.
- `lefttosolve.com/api/problems?q=edge+coloring+reconfiguration&limit=5`: `1` unrelated hit (`arxiv-2401.12883`, *Counting subgraphs of coloring graphs*).
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): only `2612.01071` (acyclic list edge coloring) and `2612.00667` (subexp exact edge coloring) — `0` reconfiguration hits.

### 3. arXiv API & Citation Graphs (OpenCitations v2, Crossref, OpenAlex)
- `tools/arxiv_fetch.py query --id-list 1609.00109,2003.09914 --no-cache`: `1609.00109v1` (`2016-09-01`) and `2003.09914v2` (`2020-05-01`, Brunner–Chung–Demaine–Hendrickson–Hesterberg–Suhl–Zeff, *1x1 Rush Hour with Fixed Blocks is PSPACE-complete*) are both latest.
- `tools/arxiv_fetch.py query '(all:"list edge" AND all:reconfiguration) OR (all:"edge-coloring reconfiguration" AND all:tree) OR (all:"list coloring reconfiguration" AND all:tree) OR all:"Subway Shuffle"' --max-results 20 --no-cache`: `3` results (`2010.09271v1`, `2003.09914v2`, `1609.00109v1`).
- OpenCitations v2:
  - `doi:10.1016/j.dam.2012.05.014` (`IKD12`): `52` citers (unchanged from Gate 1); all `3/3` `>= 2024` resolved via Crossref (`10.1016/j.jcss.2025.103733` gap-preserving reductions, `10.1007/s00453-024-01262-z` reconfiguration of atoms, `10.1016/j.cosrev.2024.100663` parameterized reconfig survey) — none solve `LECR` on trees.
  - `doi:10.1587/transfun.E101.A.232` (`OSIZ18`): `1` citer (`>= 2024: 0`).
  - `doi:10.1587/transinf.E95.D.737` (`IKZ12`): `12` citers (`>= 2024: 0`).
- OpenAlex `W1970459509` (`IKD12`, `cited_by: 64`): free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`), so full OpenAlex list not fetched.

### 4. Reconfiguration bibliographies & GitHub live search
- **Tohoku Web Survey on Combinatorial Reconfiguration** (`https://www.ecei.tohoku.ac.jp/alg/coresurvey/`): *Edge coloring* section (`ref.10.7.4.89.html`) lists only `IKD09/12`, `IKZ12`, Kempe equivalence (subcubic/subquartic, cubic 3-edge-colored), and `OsawaSIZ17/18`.
- **`hoanganhduc/core-pubs` `core.bib`** (checked live via `gh api`): all `edge.color` entries are `ItoKD09`, `ItoKD12`, `BelcastroH14`, `OsawaSIZ17`, `OsawaSIZ18`, and `Cranston23` (planar Kempe equivalence). `0` entries settle `LECR` on trees.
- `gh search code`: `"list edge-coloring reconfiguration"`, `"1609.00109" "tree"`, `"Subway Shuffle" "edge" "coloring"` → `0` competing solutions.

### 5. Google Search (`8` queries)
- Covered `"list edge-coloring reconfiguration" "tree"`, `"list coloring reconfiguration" "block graph" OR "line graph" OR "claw-free" "PSPACE"`, `"1609.00109"`, `"Ito" "Kamiński" "Demaine" "edge-coloring" "trees" "PSPACE"`, `"Subway Shuffle" "edge coloring" OR "list coloring"`, `"2003.09914" "list" OR "coloring"`, `"List Edge-Coloring Reconfiguration" "PSPACE-complete" OR "polynomial"`, `"combinatorial reconfiguration" "list edge-coloring" "trees"`. `0` prior proofs or algorithms settling `LECR` on trees. *(Note: `HIZ15` `arXiv:1407.4235v1` proves `k`-list vertex coloring reconfiguration is `PSPACE`-complete on threshold graphs / pathwidth-2 bipartite series-parallel graphs, not `LECR` on trees.)*

## Coverage Gaps / Limitations
- OpenAlex `W1970459509` (`cited_by: 64`) IP daily budget exhausted until `12:13 UTC`; Semantic Scholar API rate-limited.
- Note for auditor / Gate 5: verify `CHARTER.md` L15 scope cleanly (`k` part of the input, matching `OSIZ16` §1.1 & `IKD12`, while fixed constant total color count `k >= 4` on trees and `|L(e)| <= 3` remain explicitly disclosed as open).
- Paywalled / unindexed venues (e.g., Japanese IPSJ/IEICE articles without English DOI abstracts) and `2012–2023` `IKD12` citers beyond Gate 1/Tohoku/core-pubs were not exhaustively re-fetched.
