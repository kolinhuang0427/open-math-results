# Gate 2 Novelty Receipt (`watch-1`) — `navarro-2000-s2g-edit-distance`

- **Verdict:** **`PASS`** (no prior paper, preprint, repository, or competing result beats $O(n^3)$ / $O(n^2\ell)$ for exact dense sequence-to-graph Levenshtein edit distance with edits in query only)
- **Timestamp (UTC):** `2026-12-20T18:38Z`–`2026-12-20T18:40Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `scout-4` and checker `check-3`)
- **Target:** Gonzalo Navarro (*LATIN 1998* / *TCS* 237(1–2):455–463, 2000, `doi:10.1016/S0304-3975(99)00333-3`) & Jain–Zhang–Gao–Aluru (*RECOMB 2019* / *JCB* 27(4):640–654, 2020, `doi:10.1089/cmb.2019.0066`) — exact dense sequence-to-graph (hypertext) edit distance (edits in query only, arbitrary directed cycles allowed) in $\tilde{O}(n^2\ell / n^\delta)$ ($\ell \ge n$; $O(n^{2.9802})$ at $\ell = n$ under `WXXZ24`, $O(n^{2.9980})$ under Strassen), transferring Ce Jin `arXiv:2612.28350v1` + `viterbi-1967-bounded-weight-subcubic` (`#480`).
- **Minor Gate 1 metadata note:** `TARGET.md` L39 searched `1904.10035`, which is an unrelated quantum-resources paper (*"A comonadic view of simulation and quantum resources"*), not JZGA 2020.

## Checks Executed (`2026-12-20T18:38Z`–`2026-12-20T18:40Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"S0304-3975(99)00333-3" "cmb.2019.0066" "1904.10035" "2305.10577" "sequence-to-graph" "hypertext" "S2G" "approximate pattern matching on hypertext" "2612.28350"`
   - Result: `6` lines across `5/232` files — only `watch-3/arxiv-recent.md` entry for `2612.28350v1` itself plus JS/URL substring false positives (`CLvDmS2G.js`, `ARR-2026-1S2G...`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"hypertext"`, `"1904.10035"`, `"2612.28350"`, `"S2G"`, `"JZGA"`: `0` hits (`{}`).
   - `"Navarro"`: `8` hits (Gabriel Navarro finite-group conjectures / McKay–Navarro) — all unrelated.
   - `"sequence-to-graph"`: broad token hits (`IIS-O-5250`, `IIS-O-5228`, etc.) — all unrelated.
3. **Semantic Scholar Complete Citation Graphs (cleared Gate 1 `429`!):**
   - `DOI:10.1016/S0304-3975(99)00333-3` (**Navarro 2000**): **`200 OK`, COMPLETE (`78/78` citers, `next=None`)** — inspected all 78 titles/venues. Nearest items checked: `2311.10204` (`BGKL24` NFA Acceptance Hypothesis lower bounds), `2505.04549` (Cotumaccio 2025, Wheeler generalized automata $\varepsilon$-transitions), `2402.16205` (Enhanced Graph Pattern Matching / matching statistics), `10.1145/3588334` (Equi–Mäkinen–Tomescu–Gagie 2023 lower bounds), `2212.07870` (funnels/parameterized DAGs), `10.1016/J.IC.2021.104748` / `2001.01961` (Dondi–Mauri–Zoppis NP-hardness/FPT for graph edits), `10.4230/OASIcs.Grossi.7` (Equi 2025 Festschrift conditional lower bounds), `10.1016/j.tcs.2026.115770` (Dondi–P 2026 representing paths in digraphs), `10.1145/3832810.3832911` (parallel contraction hierarchies, 2026), `10.1093/bioinformatics/btag561` (Theseus output-sensitive sparse affine-gap DP, 2026). None breaks worst-case $O(n^3)$ / $O(n^2\ell)$ exact dense S2G edit distance.
   - `DOI:10.1089/cmb.2019.0066` (**JZGA 2020**): **`200 OK`, COMPLETE (`63/63` citers, `next=None`)** — inspected all 63 titles (incl. `2611.29410` Motivo, `2602.05186` co-linear chaining, `2305.10577` GTED, `2109.05290` labeled direct product, `10.5753/eniac.2026.31457` ILP/BRKGA vertex label modification, and noisy entry #63 `) 2026: 27`). None breaks worst-case $O(n^3)$ / $O(n^2\ell)$ exact dense S2G edit distance.
   - `ARXIV:2612.28350` & `ARXIV:2305.10577`: **`HTTP 429`** on S2 (note `2612.28350` is only 3 days old).
4. **Live arXiv (`tools/arxiv_fetch.py --no-cache`) + Source Inspection:**
   - `--id-list 2612.28350,2305.10577,1904.10035`: verified `2612.28350v1` (*A Note on NFA Acceptance*, Boolean NFA only), `2305.10577v2` (Graph Traversal Edit Distance / Eulerian trails), `1904.10035v1` (unrelated).
   - Direct `.tex` grep of `tools/.arxiv_cache/eprint/2612.28350/main.tex`: **`0` hits** for `edit distance`, `sequence-to-graph`, `string-to-graph`, `hypertext`, `navarro`, `jain`, `alignment`, `approximate`.
   - `2505.04549v1`, `2402.16205v1`, `2311.10204v2`, `2212.07870v2`, `2109.05290v1`, `2001.01961v1`, `2602.05186v2`, `2201.12454v1`, `1901.05264v3`: all read/verified orthogonal (no subcubic dense S2G edit distance).
   - `all:"sequence-to-graph" AND all:"edit distance"`, `all:"hypertext" AND all:"edit distance"`, `all:"string-to-graph" OR (all:"text-to-graph" AND all:"edit")`, `all:"labeled graph" AND all:"edit distance" AND (all:"subcubic" OR all:"truly subcubic" OR all:"matrix multiplication")`, `all:"pattern matching" AND all:"labeled graph" AND all:"approximate"`: `0` subcubic exact dense S2G edit distance papers.
   - Checked `arXiv:2610.06783v1` (Alman–Vassilevska Williams, Oct 2026): covers `3SUM`, `APSP`, `Exact Triangle`, `Zero-Weight k-Clique`, and hinted rectangular `OMv` (plus tree edit distance via APSP); does **not** settle dense exact S2G edit distance.
   - Verified `targets/viterbi-1967-bounded-weight-subcubic/TARGET.md` (`#480`, `reported`): covers bounded/few-distinct-weight Viterbi and exact all-$k$ **mismatch** (Hamming), not unbounded-$k$ Levenshtein edit distance.
5. **OpenCitations v2, CrossRef, OpenAlex:**
   - **OpenCitations v2 (`200 OK`):** `10.1016/S0304-3975(99)00333-3` (`60` citers), `10.1089/cmb.2019.0066` (`40` citers) — both lower than S2's `78` / `63`.
   - **CrossRef:** **`HTTP 429`** on both DOIs at `18:38Z` (Gate 1 recorded `200 OK` at `18:12Z`: `cit=66` Navarro 2000, `cit=37` JZGA 2020).
   - **OpenAlex `filter=cites:`:** **`HTTP 429`** (daily IP cap exhausted until ~`2026-12-21T04:40Z`).
6. **GitHub REST Search (`5/5` `200 OK`):**
   - `repositories?q=sequence-to-graph edit distance`: `0`.
   - `repositories?q=2612.28350`: `0`.
   - `issues?q="sequence-to-graph" "subcubic"`: `2` unrelated (`truth-mines/pull/580`, `daily-arxiv-ai4bio/issues/1`).
   - `issues?q="pattern matching on hypertext"`: `0`.
   - `issues?q="2612.28350"`: `0`.
7. **HexagonMath (single-keyword API per `#1862`), Zenodo (exact phrase!), Figshare:**
   - **HexagonMath** (`limit=15`): `Navarro` (`2`, Alperin–McKay–Navarro / Galois–McKay), `hypertext` (`0`), `subcubic` (`15`), `alignment` (`15`), `S2G` (`0`), `Viterbi` (`0`), `edit` (`15`) — `0` S2G / hypertext / edit-distance hits.
   - **Zenodo (exact phrase):** `"sequence-to-graph"` (`7`: GraphAligner, AStarix, test datasets, benchmarks — no subcubic algorithm), `"string-to-graph"` (`0`), `"pattern matching on hypertext"` (`0`), `"2612.28350"` (`0`), `"S0304-3975(99)00333-3"` (`0`), `"cmb.2019.0066"` (`0`), `"graph alignment" "edit distance" "subcubic"` (`374` broad, top 5 unrelated).
   - **Figshare:** `sequence-to-graph edit distance`, `pattern matching on hypertext`, `2612.28350` — all unrelated / empty.
8. **Web Search (`6` queries):**
   - `"sequence-to-graph" "edit distance" "subcubic" OR "O(n^3)" OR "matrix multiplication" OR "truly subcubic"`, `"approximate pattern matching on hypertext" "Navarro" ...`, `"2612.28350" OR "NFA Acceptance Hypothesis" "edit distance" OR "sequence-to-graph" ...`, `"Theseus: fast and optimal affine-gap sequence-to-graph alignment" OR "Contraction Hierarchies for Parallel Sequence-to-Graph Alignment" OR "10.1016/j.tcs.2026.115770"`, `"2610.06783" "Alman" ...`, `"viterbi-1967-bounded-weight-subcubic" OR "Sequence-to-Graph Alignment" "O(n^{2." ...` — `0` prior subcubic worst-case exact dense S2G edit distance algorithms found.

## Disclosed Not-Covered Residuals

- **OpenAlex `filter=cites:`:** `HTTP 429` (daily IP cap exhausted until ~`2026-12-21T04:40Z`; retry at Gate 3 if after reset).
- **CrossRef DOI lookups & S2 citations for `2612.28350`/`2305.10577`:** `HTTP 429` (note `2612.28350` `.src` checked directly and Gate 1 got CrossRef `200 OK` on both primary DOIs).
- **OpenCitations v2 individual DOI diff:** Counts (`60`/`40`) retrieved and smaller than S2 (`78`/`63`), but individual citing DOIs were not diffed against S2's list.
- **Paywalled full-text PDFs not directly read:** `10.1016/j.tcs.2026.115770` (Dondi–P 2026), `10.1145/3832810.3832911` (parallel contraction hierarchies 2026), `10.1016/J.IC.2021.104748` (arXiv twin `2001.01961` read), `10.4230/OASIcs.Grossi.7` (Equi 2025 Festschrift — note title is *Conditional Lower Bounds*), `10.1145/3588334` (Equi et al. TALG 2023), and X/social media (no `chrome-devtools` allowed).
