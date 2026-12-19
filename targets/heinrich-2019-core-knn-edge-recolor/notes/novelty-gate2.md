# Gate 2 Novelty Receipt — `heinrich-2019-core-knn-edge-recolor`

- **Checked (UTC):** `2026-12-14T18:12Z`–`18:17Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (extra-rigorous check per `#572` across edge-recoloring, Kempe-equivalence, Glauber-dynamics, and Latin-square/rook's-graph literature; no prior resolution of Heinrich's CoRe 2019 p. 5 `K_{n,n}` with `n+1` colors found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "heinrich|core.2019|k_\{3,3\}|k_\{n,n\}|latin square.*recolor|edge.*recolor" RESULTS.md`
   - Result: Hits only on unrelated `K_{3,3}` test graphs in `cook-coullard-turan-1987`, `fiorini-1306.3119`, `hmn-1602.07827`, `bfk-1108.0064`, `amms11-1-io-sumcj`, and `kliemann-1507.08249`. Zero hits for Heinrich, CoRe 2019, or edge-coloring reconfiguration.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "CoRe_2019" "CoRe 2019" "Joffard" "Parreau" "edge-coloring-reconfiguration" "edge recoloring" "K_{n,n,n}" "k_min"` (924 files)
   - Result: 8 lines across 4 files, all unrelated (Palomar entry on *"Weighted edge recoloring and 1-factorization across a cut"*, `check_minors.py`, `BigMac1`, `hexagonmath` `k_min`).

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"CoRe 2019"`, `"Heinrich"`, `"edge recoloring"`, `"K_{n,n}"`, `"edge coloring reconfiguration"`
   - Result: Live API succeeded. Zero relevant hits (`Heinrich` = Jacobian Conjecture; `edge recoloring` = Decay-Ramsey / distinguishing game; `edge coloring reconfiguration` = `IIS-C-2523` circle configurations / promise graph coloring; `CoRe 2019` = unrelated generic hits).

4. **GitHub live search (`gh search`):**
   - `gh search repos "edge coloring reconfiguration"` -> 0 hits.
   - `gh search issues "CoRe 2019" "edge"` -> 5 unrelated 2013–2019 software bugs.
   - `gh search issues "K_{3,3}" "recoloring"` -> 5 unrelated issues (incl. `1337isnot1337/solved-conjectures#139` Minc's list, `#1712` Bouchet's conjecture, `vibemathing/problem-opg-37271-star-chromatic-index-cubic`).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"edge-coloring" OR all:"edge coloring" OR all:"edge-colouring") AND (all:"reconfiguration" OR all:"recoloring" OR all:"recolouring" OR all:"Glauber") AND (all:"bipartite" OR all:"Latin" OR all:"K_{n,n}" OR all:"K_{3,3}")` -> 2 unrelated results: `2604.09449v2` (*Colour-balanced subgraphs*, Hogan–Scott–Tsarev 2026) and `1903.03311v1` (*Optimal proper connection of graphs*, Fujita 2019).
   - `(all:"rook" AND all:"coloring" AND (all:"reconfiguration" OR all:"recoloring" OR all:"Glauber")) OR (all:"CoRe 2019") OR (all:"Heinrich" AND all:"edge")` -> 65 results, top 20 scanned (e.g., `2611.39623v1` twin-width 2, unrelated physics/2-club papers).

6. **Targeted Web & Literature Search (`google_search`, 16 queries):**
   - Checked:
     - `"edge coloring" "reconfiguration" "K_{n,n}" OR "complete bipartite" "n+1" "Latin square"`
     - `"CoRe 2019" "Heinrich" "K_{n,n}" OR "edge coloring" OR "perfect matching"`
     - `"edge-coloring reconfiguration" "bipartite" "n+1" "connected" OR "disconnected"`
     - `"3x3" "Latin square" "4-edge-coloring" "disconnected" OR "recoloring" OR "528"`
     - `"edge-colouring" OR "edge-coloring" "reconfiguration" "K_{3,3}" OR "K3,3" OR "bipartite" "Delta + 1" OR "Δ + 1"`
     - `"reconfiguring" "edge colorings" OR "edge-colorings" "bipartite" "Latin square" OR "1-factorization"`
     - `"Bonamy" "Heinrich" OR "Bousquet" "edge coloring" OR "edge-coloring" "reconfiguration" "Delta+1" OR "Δ+1" OR "k_min"`
     - `"Latin square" "4-coloring" OR "four colors" "recoloring" OR "Kempe" OR "single-edge" OR "reconfiguration"`
     - `"Asratian" OR "Kamalian" OR "Mkrtchyan" OR "Vardanyan" "edge-coloring" "reconfiguration" "bipartite" OR "K_{n,n}"`
     - `"3n+1" "K_{n,n,n}" "edge coloring" "reconfiguration" OR "recoloring"`
     - `"complete bipartite" "proper" "edge" "coloring" "connected" "Delta+1" OR "Δ+1" "recoloring"`
     - `"Heinrich" "Joffard" "Noel" "Parreau" OR "CoRe 2019" "recoloring" "edge"`
     - `"K_3" "K_3" "4-coloring" OR "4-colouring" "reconfiguration" OR "recoloring" OR "Glauber" OR "ergodic"`
     - `"rook's graph" OR "rooks graph" "4-coloring" OR "4-colouring" "recoloring" OR "reconfiguration" OR "Kempe" OR "Glauber"`
     - `"HJNP19" OR "Heinrich" "Joffard" "Noel" "Parreau" "bipartite" OR "K_{n,n}" OR "K_{3,3}" OR "K_{d,d}"`
     - `"528" "1056" "coloring" OR "colouring" "rook" OR "K3" OR "Latin"`
     - `"Glauber dynamics" "4-coloring" OR "4-colouring" "K_{3,3}" OR "3x3" OR "rook" OR "1056"`
     - `"Delcourt" "Heinrich" "Perarnau" "edge-colorings" "connected" OR "ergodic" OR "bipartite"`
     - `"Bousquet" "Heinrich" "edge" "recoloring" OR "reconfiguration"`
     - `"reconfiguration" "Latin square" "n+1" OR "4 symbols" OR "extra symbol"`
     - `"K_{3,3}" "4-edge-coloring" OR "4-edge-colouring" OR "4-coloring" "reconfiguration" OR "ergodic" OR "Kempe"`
     - `"proper 4-colorings" OR "proper 4-colourings" "Paley" OR "rook" OR "3x3" OR "L(K_{3,3})"`
   - Result: Zero hits answering Heinrich's `K_{n,n}` with `n+1` colors question or proving disconnectedness of `4`-edge-colorings of `K_{3,3}` (equivalently `4`-vertex-colorings of the rook's graph $K_3 \square K_3$).

## Near Misses (Explicitly Distinguished)
- **`[HJNP19]` (Heinrich–Joffard–Noel–Parreau, unpublished manuscript 2019, cited in `CoRe_2019_Open_Problems.pdf` p. 5, `arXiv:2307.08080v2`, `arXiv:2501.11541v1`, `LIPIcs.ICALP.2025.54`):** Resolves the *earlier* question on `k_min = 2Δ` using **Kneser graphs** (`k = 2Δ - 1` is non-ergodic), as noted by `"Update:"` in `CoRe 2019` p. 5; `LIPIcs.ICALP.2025.54` cites `CoRe_2019_Open_Problems.pdf` directly as the reference for `[HJNP19]`, and Heinrich's `K_{n,n}` (`n+1` colors) question carries no update.
- **Kempe-chain equivalence papers (`Asratian 2009`, `McDonald–Mohar–Scheide 2012`, `Asratian–Casselgren 2016`, Bonamy–Heinrich–... `arXiv:2107.07900v1`, Bonamy–Bousquet–Feghali–Johnson `arXiv:1510.06964v3` / `hal-02467364`, `arXiv:2610.35701v1`):** All study **Kempe-chain swaps** (maximal bicolored components), under which `(Δ+1)`-edge-colorings of bipartite graphs *are* connected. Heinrich's question explicitly restricts to **single-edge recoloring** (Glauber dynamics).
- **`arXiv:2501.11541v1` (De Meyer–Kardoš–Lagoutte–Perarnau, Jan 2025):** Studies monotonic single-edge recoloring from *improper* `(Δ+1)`-edge-colorings to *some* proper `(Δ+1)`-edge-coloring (not connectivity between proper colorings).
- **`arXiv:2307.08080v2` (Wang–Zhang–Zhang, STOC 2024) & `LIPIcs.ICALP.2025.54` (2025):** Rapid mixing / correlation decay for `q >= (2+o(1))Δ` and `q >= 3Δ` respectively.
- **`Delcourt–Heinrich–Perarnau` (*RSA* 2020) & `arXiv:2610.30625` (Oct 2026):** Single-edge Glauber dynamics on **trees** (`q >= Δ+1`).
- **`arXiv:2611.33120v1` (Nov 2026):** Polynomial decompositions for contingency-table / design switches, not single-edge recoloring of `K_{3,3}`.

## Not Covered
- GitHub code search (deferred due to API secondary rate limit HTTP 403 observed at `18:11:07Z`; retry at Gate 3).
- Remaining 45/65 entries from `arXiv heinrich2` (mostly physics/engineering matches on surname `Heinrich`).
- Unindexed blog posts, StackExchange/MathOverflow answers, workshop slides, or non-indexed course homework notes mentioning $4$-colorings of $K_3 \square K_3$ (note: *if* a classical textbook/MO note ever mentioned the 2 components of `L(K_{3,3})` with 4 colors, flag for extra care at Gate 3 with targeted MO/SE query!).
