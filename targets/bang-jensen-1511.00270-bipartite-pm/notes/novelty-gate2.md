# Gate 2 Novelty Receipt — `bang-jensen-1511.00270-bipartite-pm`

- **Checked UTC:** `2026-12-12T04:57:04Z–04:58:50Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Jørgen Bang-Jensen's open problem (`arXiv:1511.00270v1`, IML Problem Collection, Nov 2015, `problemcollection.tex` §2.3 L146–148: *"given a 2-edge-coloured bipartite graph `B=(U,V,E)`; decide whether `B` has two edge-disjoint perfect matchings `M_1, M_2` so that every edge of `M_1` has colour 1, while `M_2` may use edges of both colours?"*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1511.00270"`, `"Bang-Jensen"`, `"2608.24031"`, `"edge-disjoint perfect matchings"`, `"monochromatic"`.
   - Result: **0 relevant hits** (only unrelated `2612.07611` sparse arc-disjoint spanning strong subdigraphs in dense digraphs).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1511.00270"`, `"Bang-Jensen"`, `"2608.24031"`, `"edge-disjoint perfect matching"`.
   - Result: **0 relevant hits**.
3. **Live GitHub Code Search (`gh search code "1511.00270"`):**
   - Succeeded: 5 hits — Erdős Problem 1032 (§5.1), `BiCliques.lean` (§9.4), `clank-lab` Falgas-Ravry (§4.4), `arxiv-missing-in-ss.txt`. **0 hits** on §2.3!
4. **Full Eprint Greps of Closest Papers:**
   - **`arXiv:2608.24031v2`** (*Complexity of Arc-Decompositions involving Perfect Matchings and Cycle Factors*, Aug/Oct 2026): proves NP-completeness for digraph arc-decompositions `(perfect matching, no odd cycle)`, `(perfect matching, strong)`, `(perfect matching, B^+)`, and `(cycle factor, no odd cycle)`, and cites Holyer (1981) for uncoloured general graphs. **0 mentions** of `1511.00270` or 2-edge-coloured bipartite graphs.
   - **`arXiv:2409.15388v2`** (V. Mkrtchyan, *An NP-hardness result for the colored constrained maximum 2-edge-colorable subgraph problem in bipartite graphs*, Oct 2025): proves NP-hardness of **vertex-constrained** maximum 2-edge-colorable subgraph `ν_2^W(G)` (`W(z) ∈ {{1}, {1, 2}}`) in bipartite graphs of max degree 3 via `ν_2^W(G_I) = ν(G_I) + L(G_I)` where `M_2` is only a *maximum* matching (not perfect; `G_I` has degree-1 vertices). **0 mentions** of `1511.00270`, Bang-Jensen, or edge-coloured disjoint *perfect* matchings.
5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"two edge-disjoint perfect matchings"` -> **0 hits**.
6. **Web Search (`google_search`, 8 queries across 2 batches, incl. synonyms):**
   - Covered `1511.00270`, `2608.24031`, `"two edge-disjoint perfect matchings"` + `"bipartite"`, `"Bang-Jensen"` + `"edge-disjoint"` + `"perfect matchings"`, `"disjoint perfect matchings"` + `"red"/"blue"`, `"2-factor"` + `"bipartite"` + `"perfect matching"` + `"red"/"subset"/"colour"` + `"NP-complete"`, `"every edge of colour 1"`, and `"IML programme" "Graphs, Hypergraphs, and Computing"`.

## Near Misses Reviewed

- **Mkrtchyan (`arXiv:2409.15388v2`, Oct 2025):** Closest in spirit — proves NP-hardness for vertex-color-constrained `ν_2^W(G)` in `Δ ≤ 3` bipartite graphs (with `M_1` forced to be a perfect matching covering `{1}`-vertices and `M_2` maximized). Does not address edge-colored `(E_1, E_1 ∪ E_2)` disjoint *perfect* matchings.
- **`arXiv:2608.24031v2` (Oct 2026):** Digraph `(perfect matching, P_2)` arc-decompositions (unrelated to 2-edge-coloured bipartite perfect matchings).
- **Fomin et al. (2020) / `arXiv:2112.05403v2`:** Diverse bipartite matchings (uncolored, polynomial-time via 2-factor / max-weight packing).

## Uncovered Gaps

- Semantic Scholar returned HTTP 429 on `ARXIV:1511.00270` and OpenAlex free daily IP quota was exhausted earlier; note `gh search code "1511.00270"` explicitly shows `1511.00270` in `arxiv-missing-in-ss.txt`!
- X/Twitter not directly browsed.
