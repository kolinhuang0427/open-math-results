# Gate 2 Novelty Receipt — `kulkarni-tr12-063-matroid-rand-qc`

- **Checked UTC:** `2026-12-12T02:47:08Z–02:48:05Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found improving Kulkarni–Santha (`ECCC TR12-063`, May 2012; *CIAC 2013*, `DOI:10.1007/978-3-642-38233-8_25`) from `R(f_M) = Ω(n / log n)` to `Ω(n)` for independent sets of arbitrary bridgeless matroids.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"TR12-063"`, `"Kulkarni"`, `"Santha"`, `"bridgeless matroid"`, `"matroid"`, `"MFCS.2016.17"`.
   - Result: 0 relevant hits (only unrelated Radon/CFH/average line-length matroid repos and Lee–Santha semigroup product).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR12-063"`, `"bridgeless matroid"`, `"matroid"`, `"query complexity"`.
   - Result: 0 relevant hits (unrelated matroid secretary/prophet/Rota basis/switch/Chow items).
3. **GitHub Live Search (`gh search code`):**
   - Queries: `"TR12-063"`, `"bridgeless matroid" "query complexity"`, `"Kulkarni" "Santha" "matroid"`, `"matroid" "randomized query complexity"`, `"978-3-642-38233-8_25"`.
   - Result: 0 relevant hits (only DBLP/bibliography entries for CIAC 2013 and unrelated papers).
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `2607.15548`, `2306.12103`, `2111.12900` metadata fetched (all near misses below).
   - `all:"bridgeless matroid"` -> 1 result (`1310.1777`, Janson–Sorkin VCG auction costs).
5. **Citation Tracking (`DOI:10.1007/978-3-642-38233-8_25`, OpenAlex `W2179181384`):**
   - **Semantic Scholar: ALL 19/19 citing works fetched and screened (2013–2026):**
     - `2026 | Quantum states supported by matroids` (`2607.15548`) — entanglement of basis superpositions.
     - `2023 | Quantum and classical query complexities for determining connectedness of matroids` (`2306.12103`) — independence-oracle connectedness (`Ω(n^2)` randomized, `O(n^{3/2})` / `Ω(n)` quantum).
     - `2021 | Quantum speedup and limitations on matroid property problems` (`2111.12900`) — independence-oracle girth/uniform/Eulerian/paving property testing.
     - `2015 | Graph Properties in Node-Query Setting: Effect of Breaking Symmetry` (`1510.08267`, **`10.4230/LIPIcs.MFCS.2016.17`** — resolved directly via `drops.dagstuhl.de` HTML, HTTP 200).
     - Remainder: parity queries, XOR log-rank, alternation/sparsity/sensitivity, 3-uniform hypergraph evasiveness, diameter vs certificate complexity, subgraph isomorphism, AND communication complexity, *Gems in decision tree complexity revisited* (2013), *Evasiveness through a circuit lens* (2013), *Homology of Boolean functions...* (2015).
   - **OpenAlex `W2179181384`:** `cited_by_count=16` (fewer than S2's 19); citer listing hit OpenAlex free daily IP budget HTTP 429 (`Rate limit exceeded`).
6. **Web Search (`google_search`, 17 queries across 3 batches):**
   - Covered `10.4230/LIPIcs.MFCS.2016.17`, `bridgeless matroid` + randomized query complexity / `Ω(n)`, Kulkarni–Santha, `R(f_M)`, ear decomposition, transversal-complement basis partition, `2610.03914` (`R_10` span-program pre-geometry), *Gems in decision tree complexity revisited*, *Evasiveness through a circuit lens*, and *Homology of Boolean functions*.

## Near Misses Reviewed

- **`10.4230/LIPIcs.MFCS.2016.17` (`arXiv:1510.08267`, *"Graph Properties in Node-Query Setting: Effect of Breaking Symmetry"*):** Flagged in Gate 1; directly fetched `drops.dagstuhl.de` metadata. Studies hereditary graph properties under node queries via Sunflower Lemma — unrelated.
- **`arXiv:2610.03914` (Oct 2, 2026, *"Quantum Query Complexity and Span Programs from Pre-Geometry"*):** Studies span programs & adversary bounds for pointed `R_{10}` closure (`Ω(N^{0.7324...})` randomized, `O(N^{0.6500...})` quantum) — different problem.
- **`arXiv:2306.12103` (Huang–Feng–Li 2023) & `arXiv:2111.12900` (Huang–Luo–Li 2021):** Study *independence-oracle* queries to test connectedness / girth / uniform / Eulerian / paving properties of an unknown matroid, NOT membership `f_M(x)` for a fixed bridgeless matroid `M`.
- **`arXiv:1310.1777` (Janson–Sorkin 2013):** Average-case VCG auction costs for bases of bridgeless matroids — unrelated.

## Uncovered Gaps

- OpenAlex citer listing hit the shared IP's daily free budget (16 citers vs 19 screened on Semantic Scholar; any OpenAlex-only citer not in S2 was not listed).
- Full text of *Gems in decision tree complexity revisited* (2013), *Evasiveness through a circuit lens* (2013), and the 2015 simplicial homology paper were not directly downloaded (checked via abstracts/search snippets only).
- X/Twitter and unindexed lecture notes (e.g., decision-tree complexity courses using Yao's minimax on matroids) not exhaustively searched.
