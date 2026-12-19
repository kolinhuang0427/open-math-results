# Gate 2 Novelty Receipt — `alvarado-2019-i4-claw-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:08:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; explicitly confirmed open as of `2026-12-10` in `arXiv:2510.09128v2` Section 7)
- **Exact statement checked:** Complexity (`NP`-complete) of the `{I_4, claw}`-free (equivalently `{K_4, K_3 + K_1}`-free = `{K_4, K_3 + P_1}`-free = `{K_4, co-claw}`-free) Graph Sandwich Problem (Alvarado–Dantas–Rautenbach 2019, `arXiv:1704.01922`, Fig. 1 blank cell `%15`, *Ann. Oper. Res.* 280:47–63, DOI `10.1007/s10479-019-03174-6`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`)
- Tool: `.venv/bin/python tools/novelty_grep.py "claw" "co-claw" "K_3 + K_1" "K_3+K_1" "K_3+P_1" "K_3 + P_1" "K_{1,3}" "I_4, claw" "ADR19"` (snapshots `2026-12-12T22:22Z–22:25Z`, 211 files): `30` lines across `17/211` files (all reviewed via `task-44.log`); hits include `arXiv:2612.15887v1` (diamond reductions for 3-colourability of claw-free graphs — inspected abstract below, unrelated), Cameron–Clow claw-free path-perfect (`1337isnot1337/solved-conjectures`), `arXiv:2610.00713` (claw-free perfect graphs chromatic-choosable), `IIS-C-3583` (unavoidable claws in tournaments), `ArtificialZeng/AI-Has-Taste` (flower snark claw sets), `1337isnot1337` PR `#1962` (Erdős–Gyárfás triangle deficits). Zero matches for ADR19 Cell 15 or `{I_4, claw}`-free sandwich.
- Regex sweep shared with Cell 18 (`rg -i -l "1704\.01922|2510\.09128|s10479-019-03174|codiamond|alvarado.*sandwich|sandwich.*alvarado" watch/snapshots/`): zero hits in `lefttosolve/`, `arxiv/`, `eccc/`, `github/`, `isitsolved/`, `hexagonmath/`, `papex/`, `citations/`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "claw" "coclaw" "co-claw" "K3+K1"` (plus `sandwich`, `Alvarado`, `Rautenbach`, `1704.01922`, `2510.09128` run for Cell 18 at `23:04Z`):
  - `coclaw`: `0` hits; `Alvarado`/`1704.01922`/`2510.09128`: `0` hits
  - `claw` / `co-claw`: `21–22` hits (`IIS-C-1624` Cameron–Clow claw-free path-perfect, `IIS-C-3583` tournament claws, `IIS-C-3274`, etc.) — unrelated
  - `K3+K1`: `1` hit (`IIS-O-5079` Total Colouring Conjecture) — unrelated

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"I_4, claw"` (`0`), `"K_4, co-claw"` (`0`), `"co-claw" sandwich` (`0`), `"K_3 + K_1" sandwich` (`1`: `Nipunchugh10/pyxel/visual_engine/notebook.ipynb`, unrelated), `"1704.01922"` (`9`, DBLP XML + noise), `"2510.09128"` (`15`, RSS XML + `anaxia-research/anaxia` radar listing `2510.09128v2` as open candidate).
- `search/code` in `openai/math`: `"claw" sandwich` (`2` hits: `PointedBallSandwich.lean` and `InvariantIsing.lean` — unrelated), `coclaw` (`0`), `"co-claw"` (`0`), `Alvarado` (`0`), `1704.01922` (`0`).
- `search/issues` in `1337isnot1337/solved-conjectures`:
  - `is:issue ("claw" OR "coclaw")`: `11` hits (Cameron–Clow, Matthews–Sumner, Erdős–Hajnal, etc. — unrelated)
  - `is:pr ("claw" OR "coclaw")`: `4` hits (PR `#1962` Erdős–Gyárfás, `#1006`/`#1009`/`#1830` Cameron–Clow — unrelated)
  - `is:issue ("K_3+K_1" OR "K3+K1" OR "co-claw")`: `3` hits (`#174`, `#1780`, `#1007` — unrelated)
  - `is:issue Alvarado`: `0` hits
- `search/repositories`: `"graph sandwich" OR "ADR19"` (`6` hits: `YIZHIXIAOLUREN1/chordal-sandwich` checked via README — strongly chordal bounded clique / tree-depth threshold, unrelated; two 2020/2023 class repos; unrelated `adr19xx`).

### 4. Citation Tracking & Direct Primary-Source Checks
- **Semantic Scholar `ARXIV:1704.01922/citations` (`23:04Z`):** `5` citing papers — `2609.23458` (`K_r-e`-free sandwich, HTML checked: `0` occurrences of `claw`/`i_4`/`k_4`), `2602.09576` (`M`-partition sandwich, HTML checked: `0` occurrences of `claw`/`I_4`), `2511.08515` (extensional ESO, cites ADR19 in References only), `2510.09128v2` (Bodirsky & Guzmán-Pro, updated `2026-12-10T14:57:21Z`, HTML checked: explicitly states *"This leaves only six open cases"* after settling `{I_4, P_4}` and `{I_4, C_4}`; `0` occurrences of `claw`), and `10.12957/cadinf.2022.70585` (*Why are they called Trivially Perfect Graphs?*).
- **Semantic Scholar `ARXIV:2510.09128/citations`:** `2` citing papers (`2602.09576`, `2501.03789` — neither solves ADR19 Cell 15).
- **Crossref `10.1007/s10479-019-03174-6`:** `is-referenced-by-count: 0`.
- **OpenAlex `W2607186789`:** `cited_by_count: 5` (list endpoint rate-limited on shared IP).

### 5. Live arXiv API Queries (`2026-12-12T23:05Z–23:07Z`)
- `id_list=2612.15887`: *Diamond reductions for 3-colourability of claw-free graphs* (`2026-12-09`) — concerns 3-colourability of `(claw, diamond, H)`-free graphs, not `{I_4, claw}`-free graph sandwich.
- `(all:"co-claw" OR all:"K_3 K_1" OR all:"K_3 P_1" OR all:"coclaw") AND (all:sandwich OR all:"K_4" OR all:"I_4")`: `3` hits (`1012.6013v2` Bessel integral, `2408.05027v2` co-gem-free vertex-critical, `2505.07727v2` odd clique minors for `alpha<=2`) — none settle ADR19 Cell 15.
- `all:"graph sandwich" OR all:"sandwich problem"` (desc, top 20, run at `23:04Z`): no paper settles ADR19 Cell 15.

### 6. Web Searches (`google_search`)
- `"I_4, claw" OR "4K_1, claw" OR "K_4, K_3+K_1" OR "K_4, K_3 + K_1" OR "K_4, co-claw" OR "K_4,K_3+K_1"`
- `"claw-free" "I_4-free" OR "alpha" "3" "graph sandwich" OR "sandwich problem"`
- `"K_3 + K_1" OR "K_3+P_1" OR "co-claw" "K_4" "NP-complete" OR "sandwich" OR "chromatic" OR "5-colorable"`
- `"I_4, claw" "NP-complete" OR "polynomial" OR "open"`
- `"claw" "sandwich problem" "Alvarado" OR "Bodirsky" OR "Golumbic"`
- `"2612.15887" "Diamond reductions for 3-colourability of claw-free graphs"`
- Plus shared ADR19/`2510.09128`/`lefttosolve`/`isitsolved`/ECCC queries documented in `targets/alvarado-2019-i4-diamond-sandwich/notes/novelty-gate2.md`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2510.09128v2` (Dec 10, 2026):** Settles `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17), explicitly leaving 6 open cases; does not mention `{I_4, claw}`-free (Cell 15).
- **`arXiv:2612.15887v1` (Dec 9, 2026):** Studies 3-colourability of `(claw, diamond, H)`-free graphs — unrelated problem.
- **`arXiv:2610.00713`:** *Claw-free perfect graphs are chromatic-choosable* — unrelated property.
- **ADR19 Theorems 2.8, 2.9, 2.12 (`1704.01922`):** Settle `{paw, claw}`, `{paw, co-claw}`, and `{claw, co-claw}` in `P`, NOT `{I_4, claw}`.
- **Hadwiger's conjecture for `{co-claw, co-gem}`-free graphs (`ResearchGate 399295730`):** Different second forbidden subgraph (`co-gem`, not `K_4`), and Hadwiger's conjecture rather than Graph Sandwich complexity.
- **`1337isnot1337/solved-conjectures` `#1005` / `IIS-C-1624`:** Cameron–Clow's claw-free path-perfect conjecture — unrelated.

## Coverage Gaps
- OpenAlex citing-works list endpoint hit shared-IP rate limit (`Insufficient budget`); `cited_by_count: 5` matches Semantic Scholar's 5 citing papers.
- `watch/snapshots/` were from `2026-12-12T22:22–22:25Z` (concurrently refreshing via `@watch-b-1`/`@watch-b-2`); live `gh api`, arXiv API, and web searches bridged that gap.
- Non-English literature, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
