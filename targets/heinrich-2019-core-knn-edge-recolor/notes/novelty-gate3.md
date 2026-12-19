# Gate 3 Novelty Receipt — `targets/heinrich-2019-core-knn-edge-recolor`

- **Checked UTC:** `2026-12-14T18:46Z` – `2026-12-14T18:48Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-1` PASS `#699`; explicit MO/SE + `Paley(9)` / rook's-graph $K_3 \square K_3$ check per `#572` & `#699`)
- **Verdict:** **PASS** — no prior resolution of Marc Heinrich's *CoRe 2019 - Open Problems* p. 5 `"In particular"` question (*reconfiguring any $n$-edge-coloring of $K_{n,n}$ to any other via single-edge recoloring with $n+1$ colors*, disproved at $n=3$ by the majority-sign invariant $\Phi$ splitting all $1{,}056$ proper $4$-edge-colorings of $K_{3,3}$ into two components of $528$) found across any checked source, including MathOverflow and Math.StackExchange APIs.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "heinrich.*2019|knn.*edge.*recolor|latin.*square.*recolor|K_\{3,3\}.*4-edge|528.*1056" RESULTS.md` -> `0` hits.
   - `ls targets/ | grep -iE "heinrich|knn|recolor|latin"` -> only `heinrich-2019-core-knn-edge-recolor`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15`):**
   - `"heinrich-2019" "knn-edge-recolor" "1056" "majority-sign" "CoRe_2019" "K_{3,3}"` -> `15` truncated hits, all numeric noise (`1056`: Erdős 1056, `2301.11056`, `1901.10565`, `c1b_n301056`, `jcta.2022.105608`). Zero competing hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"Heinrich 2019"`, `"Latin square 4-edge coloring"` -> `counts={}`.
   - `"edge recoloring K_{n,n}"` -> `counts={'report': 2}` (`843c83ebdc08`, `cf5671106f29`, Decay-Ramsey profiles, orthogonal).
4. **Live GitHub Search (`gh search code` & `gh search issues` — clearing Gate 2's 403!):**
   - `gh search code '"K_{3,3}" "recolor" "4-edge"' --limit 10` -> `0` hits.
   - `gh search code '"528" "1056" "K_{3,3}"' --limit 10` -> `0` hits.
   - `gh search code '"Paley" "9" "4-coloring" "recolor"' --limit 5` -> `0` hits.
   - `gh search code '"1056" "4-coloring" "rook"' --limit 5` -> `0` hits.
   - `gh search issues "Heinrich"` and `"recolor"` on `1337isnot1337/solved-conjectures` -> `0` matching issues (unrelated: Cereceda, Hajós, Bouchet).
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"edge recoloring" OR all:"edge-coloring reconfiguration" OR all:"recoloring" OR all:"Glauber") AND (all:"K_{3,3}" OR all:"K_{n,n}" OR all:"Latin square" OR all:"complete bipartite")` -> `total_results=3` (`2609.14356v1` recolorable graph exploration; `1903.03311v1` optimal proper connection; `1607.02662v2` Potts model on $K_{n,n}$ — all orthogonal).
6. **Live StackExchange API (`api.stackexchange.com/2.3/search/advanced`, MO + MSE):**
   - MO `K_{3,3} edge coloring recolor`, `bipartite edge coloring n+1 recolor`, `rook 4-coloring connected`, `edge coloring reconfiguration bipartite` -> **`[]` on all 4**.
   - MSE `latin square edge coloring recolor`, `rook coloring reconfiguration` -> **`[]` on both**.
7. **Live Web Search (`google_search`, 8 queries incl. `site:mathoverflow.net`, `site:math.stackexchange.com`, `Paley(9)`, `L(K_{3,3})`, `K_3 □ K_3`):**
   - `site:mathoverflow.net` (2 queries) -> `0` results.
   - `site:math.stackexchange.com` (2 queries) -> only Kuratowski planarity question (`3166551`).
   - `"K_{3,3}" "4-edge-coloring" OR "4-edge-colorings" "1056" OR "528" OR "disconnected" OR "two components"` -> unrelated odd edge-colorability.
   - `"Paley" "9" "4-colorings" ...` & `"L(K_{3,3})" OR "K_3 \square K_3" "4-coloring" ...` -> `0` relevant hits.
   - `"K_{n,n}" "n + 1" ...` -> only `arXiv:2511.04863` (*Hall's theorem for reconfigurations*, topological connectedness under larger color budgets).

## Uncovered Scope

- `OpenAlex` / `Semantic Scholar` not re-queried; private/unindexed workshop slides or forum threads without indexed English terms (e.g., `4-coloring` of `3x3` grid / Sudoku-like puzzles under different terminology).
- **Scope note:** Disproves the explicit `"In particular"` $K_{n,n}$ $(n+1)$-color question at $n = 3$; $n = 4$ Latin squares are connected, and $n \ge 5$ as well as $K_{n,n,n}$ with $3n+1$ colors remain open.
