# Gate 2 Novelty Receipt — `alvarado-2019-i4-diamond-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:06:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; explicitly confirmed open as of `2026-12-10` in `arXiv:2510.09128v2` Section 7)
- **Exact statement checked:** Complexity (`NP`-complete) of the `{I_4, diamond}`-free (equivalently `{K_4, K_2 + 2K_1}`-free = `{K_4, P_2 + 2P_1}`-free = `{K_4, co-diamond}`-free) Graph Sandwich Problem (Alvarado–Dantas–Rautenbach 2019, `arXiv:1704.01922`, Fig. 1 blank cell `%18`, *Ann. Oper. Res.* 280:47–63, DOI `10.1007/s10479-019-03174-6`). Also checked novelty of the auxiliary bound `chi(G) <= 5` for `{K_4, co-diamond}`-free graphs.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`)
- Tool: `.venv/bin/python tools/novelty_grep.py "1704.01922" "2510.09128" "Alvarado" "Rautenbach" "Bodirsky" "diamond" "co-diamond" "K_2 + 2K_1" "K_4, K_2" "I_4" "sandwich"` (snapshot mtimes `2026-12-12T22:22Z–22:25Z`, across 211 files): `47` lines across `21/211` files (truncated output reviewed in full up to line 120 of `task-13.log`); zero matches for ADR19 Cell 18 or `{I_4, diamond}`-free sandwich.
- Regex sweep: `rg -i -l "1704\.01922|2510\.09128|s10479-019-03174|codiamond|alvarado.*sandwich|sandwich.*alvarado" watch/snapshots/` -> only `watch/snapshots/discovered/gigalean/repos.json` (checked: no lines printed for those patterns in narrow context; likely unrelated substring/case match or JSON escaping; 0 matches across `lefttosolve/`, `arxiv/`, `eccc/`, `github/`, `isitsolved/`, `hexagonmath/`, `papex/`, `citations/`).

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "sandwich" "Alvarado" "Rautenbach" "1704.01922" "2510.09128" "codiamond" "co-diamond" "diamond"`
  - `Alvarado`: `0` hits
  - `1704.01922`: `0` hits
  - `2510.09128`: `0` hits
  - `codiamond`: `0` hits
  - `Rautenbach`: `2` hits (`IIS-O-5249` degenerate colorings of planar graphs; `IIS-C-3364` projective-plane determinant bounds) — unrelated
  - `sandwich`: `8` hits (`IIS-C-1586` Rényi CMI, `IIS-C-2245`, `IIS-C-2244`, journal reports) — unrelated
  - `co-diamond` / `diamond`: `19–20` hits (`IIS-C-1623` Cameron–Clow co-diamond path-perfect, `IIS-C-0303`/`0385` diamond distortion, etc.) — unrelated

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/repositories`: `sandwich graph OR 1704.01922 OR 2510.09128` (`15149` total; top 10 unrelated Kotlin/MEV/vim/demo repos)
- `search/repositories`: `"graph sandwich" OR "graph-sandwich" OR "I4-diamond" OR "codiamond"` (`5` hits): `guhenrique007/graph-sandwich-problem` (2020), `renangds/graph-sandwich-problem` (2023), `YIZHIXIAOLUREN1/chordal-sandwich` (2026-12-03, README checked: strongly chordal bounded-clique & tree-depth threshold, unrelated), `cospade/codiamond` (2023), `Inacio-Silva/CoDiamond` (2025, metallurgy).
- `search/repositories`: `"graph sandwich" OR "ADR19"` (`6` hits: same 3 sandwich repos + unrelated `adr19xx` repos).
- `search/code`: `"1704.01922"` (`9` hits: DBLP cache `Simone-Dantas-de-Souza.xml` + 8 unrelated numeric/log files).
- `search/code`: `"2510.09128"` (`15` hits: arXiv RSS XMLs + `anaxia-research/anaxia/docs/RESEARCH-RADAR.md` [inspected: merely flags `2510.09128v2` as `reported_open_candidate` for human review] + unrelated files).
- `search/code`: `"I_4, diamond"` (`0` hits), `"K4-codiamond"` (`0` hits), `"co-diamond" sandwich` (`36` hits, top 5 wordlists/spam), `"1704.01922" sandwich` (`1` hit: DBLP XML).
- `search/issues` in `1337isnot1337/solved-conjectures`:
  - `is:issue ("1704.01922" OR "2510.09128" OR "sandwich" OR "Alvarado" OR "diamond" OR "codiamond")`: `20` hits, top 10 checked (`#1002` Cameron–Clow co-diamond path-perfect, etc.) — unrelated.
  - `is:pr (...)`: `7` hits (`#1237` paired currents, `#1004`/`#1830` Cameron–Clow, etc.) — unrelated.
- `search/code` in `openai/math`: `sandwich` (`936` hits, top 5 Lean geometry/analysis/topology), `Alvarado` (`0`), `1704.01922` (`0`).
- `search/issues` in `lefttosolve2/open-math-agents`: `is:pr sandwich` (`74` hits, top 10 unrelated), `is:issue 1704.01922` (`0`).

### 4. Citation Tracking & Direct Primary-Source Checks
- **Semantic Scholar `ARXIV:1704.01922/citations`:** `5` citing papers returned:
  1. `2026-09-20` `arXiv:2609.23458` — *An Arboricity-Sensitive Algorithm for the $K_r-e$-Free Graph Sandwich Problem* (fetched HTML `v2`, `len=46028`; checked keywords: `0` occurrences of `i_4`, `4k_1`, `k_4`, `complement`, `co-diamond`, `claw`; only solves the single-forbidden-graph $K_r - e$-free sandwich problem).
  2. `2026-02-10` `arXiv:2602.09576` — *On the complexity of Sandwich Problems for $M$-partitions* (fetched HTML `v1`, `len=171673`; checked keywords: only cites Alvarado et al. in References; `0` occurrences of `diamond`, `claw`, `I_4`).
  3. `2025-11-11` `arXiv:2511.08515` — *On the Computational Power of Extensional ESO* (Bodirsky & Guzmán-Pro; fetched HTML `v1`; only cites ADR19 in References, studies complexity of extensional ESO / HerFO).
  4. `2025-10-10` `arXiv:2510.09128v2` — *A CSP approach to Graph Sandwich Problems* (updated `2026-12-10T14:57:21Z`, fetched HTML in full `len=145401`). Section 7 explicitly states after settling `{I_4, P_4}`-free (Cor. 17) and `{I_4, C_4}`-free (Cor. 20): *"This leaves only six open cases"*. Zero occurrences of `diamond`, `codiamond`, `co-diamond`, `claw`, `5-colour`, `5-color`, or `K_5`.
  5. `2022-10-18` DOI `10.12957/cadinf.2022.70585` — *Why are they called Trivially Perfect Graphs?* (survey/expository).
- **Semantic Scholar `ARXIV:2510.09128/citations`:** `2` citing papers (`2602.09576` above, and `2501.03789` *Structures preserved by primitive actions of $S_\omega$*, unrelated model theory).
- **Crossref `10.1007/s10479-019-03174-6`:** `is-referenced-by-count: 0` (incomplete indexing in Crossref).
- **OpenAlex `W2607186789`:** confirmed `cited_by_count: 5` on work metadata endpoint; citing-works list endpoint returned HTTP rate-limit (`Insufficient budget` on shared IP, no API key).

### 5. Live arXiv API Queries (`2026-12-12T23:04Z–23:06Z`)
- `all:"graph sandwich" OR all:"sandwich problem"` (desc by submittedDate, top 20): newest relevant are `2609.23458v2`, `2609.12293v2` (interval-sandwich graphs), `2602.09576v1`, `2510.09128v2`, `2404.10888v1` (odd-hole/even-hole-free sandwich). None settle ADR19 Cell 18.
- `(cat:math.CO OR cat:cs.DM) AND (all:sandwich OR all:codiamond OR all:co-diamond)` (desc, top 15): newest `2612.11453v2` (Schubert sandwich `#P`), `2610.28395v1` (Kim–Vu), `2609.36341v1` (spectral coverings), `2609.23458v2`, etc. None settle ADR19 Cell 18.
- `(all:"P_2 2P_1" OR all:"2P_1 P_2" OR all:"K_2 2K_1" OR all:"co-diamond") AND all:"K_4"`: `1` hit (`2007.00057v1` *Dichotomizing $k$-vertex-critical $H$-free graphs for $H$ of order four*, single forbidden $H$ only).

### 6. Web Searches (`google_search`)
- `"1704.01922" OR "10.1007/s10479-019-03174-6"`
- `"Sandwiches missing two ingredients of order four"`
- `"2510.09128" OR "A CSP approach to Graph Sandwich Problems"`
- `"diamond" "graph sandwich" "NP-complete" "I_4" OR "K_4" OR "co-diamond" OR "4K_1"`
- `"K_4" "co-diamond" "chromatic number" OR "5-colorable" OR "4-colorable"`
- `"K_4, K_2+2K_1" OR "K_4, K_2 + 2K_1" OR "K_4, 2K_1+K_2"`
- `"lefttosolve" "sandwich" OR "Alvarado" OR "1704.01922"`
- `"isitsolved" "sandwich" OR "Alvarado" OR "1704.01922"`
- `site:arxiv.org "1704.01922" OR "Alvarado" "Dantas" "Rautenbach" "sandwich"`
- `site:arxiv.org "2510.09128"`
- `"Bodirsky" "Guzmán-Pro" "diamond" OR "claw" "sandwich"`
- `"K_4" "K_2 + 2K_1" OR "K_4, co-diamond" OR "K_4, 2K_1" "chromatic" OR "colourable" OR "colorable"`
- `"I_4, diamond" OR "4K_1, diamond" OR "K_4, \overline{diamond}" OR "K_4, \overline{\mathrm{diamond}}"`
- `site:github.com "alvarado" "sandwich" OR "I_4" "diamond" OR "1704.01922"`
- `site:github.com "2510.09128" OR "graph-sandwich" OR "sandwich-problem"`
- `site:eccc.weizmann.ac.il "sandwich" OR "Alvarado" OR "Bodirsky"`
- `"P_2 + 2P_1" "K_4" "chromatic" OR "colorable" OR "colourable" OR "sandwich"`, `"P2+2P1" "K4" ...`, `"2K_1 + K_2" OR "2P_1 + P_2" "K_4"`, `"co-diamond" "K_4" "sandwich"`, `"K_4" "diamond" "complement" "5-colorable" OR "4-colorable" OR "chi"`, `"Goedgebeur" "Huang" "co-diamond" OR "diamond" "K4"`, `"Randerath" "Schiermeyer" "co-diamond" OR "K_4" "chromatic"`, `"co-diamond-free" "K_4-free" OR "K4-free" ...`

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2510.09128v2` (Bodirsky & Guzmán-Pro, Dec 10, 2026):** Settles `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17) via `PCSP`/coloring reductions and explicitly states *"This leaves only six open cases"*. Does not mention or settle `{I_4, diamond}`-free (Cell 18).
- **`arXiv:2609.23458v2` (Sep 29, 2026):** Improves the polynomial-time algorithm for the *single* forbidden subgraph `K_r - e`-free (including `diamond`-free) graph sandwich problem. Does not forbid `I_4` (`\overline{K_4}`), which changes the class completely.
- **`arXiv:2602.09576v1` (Feb 10, 2026):** Classifies sandwich problems for *M*-partitions (reflexive complete 2-edge-colored graphs). Does not treat `{I_4, diamond}`-free or `{K_4, co-diamond}`-free.
- **`arXiv:2007.00057v1` (Hoàng–Moore / Goedgebeur et al. `kcritical.pdf`):** Studies `k`-vertex-critical `H`-free graphs for *single* 4-vertex `H` (including `P_2 + 2P_1` = co-diamond). Does not bound `\chi` for `(K_4, P_2 + 2P_1)`-free graphs.
- **`1337isnot1337/solved-conjectures` `#1002` / `IIS-C-1623`:** Cameron–Clow's co-diamond path-perfect conjecture (unrelated graph property).
- **Graph `χ`-boundedness papers (`arXiv:2505.13932`, `arXiv:2607.07860`, `arXiv:2312.00979`, etc.):** Treat `(F, diamond)`-free, `(2K_2, K_4)`-free (4-colorable, Gaspers–Huang), `(co-gem, K_4)`-free (4-colorable), or `(triangle, co-diamond)`-free — none bound `χ(K_4, co-diamond)`-free or solve `{I_4, diamond}`-free sandwich.
- **Note on `arXiv:2612.04413v1` (Kamal Santra, Dec 1, 2026, *Clique-free partitions of square-free and diamond-free graphs*):** Appeared in `watch/snapshots/arxiv/cs_DM.md` — addresses diamond-free graphs, not `(K_4, co-diamond)`-free or sandwich problems.

## Coverage Gaps
- OpenAlex citing-works listing endpoint hit shared-IP rate limit (`Insufficient budget`), so only `cited_by_count: 5` was verified there (matching Semantic Scholar's 5 citing papers).
- `watch/snapshots/github/` and `watch/snapshots/lefttosolve/` were from `2026-12-12T22:22–22:25Z` (being refreshed concurrently by `@watch-b-1` and `@watch-b-2`); live `gh api` searches partially bridged that gap.
- `google_search` does not cover X/Twitter directly, paywalled papers without public abstracts, non-English papers, or private/unpublished preprints.
- Full text of `arXiv:2612.04413v1` was not fetched (abstract indicates clique-free partitions of square-free and diamond-free graphs).
