# Gate 2 Novelty Receipt — `bang-jensen-1511.00270-mixed-2factor`

- **Checked UTC:** `2026-12-12T04:59:57Z–05:01:20Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Jørgen Bang-Jensen's open problem (`arXiv:1511.00270v1`, IML Problem Collection, Nov 2015, `problemcollection.tex` §2.3 L140–144: *"Is there a polynomial algorithm for deciding whether the underlying graph `UG(D)` of a digraph `D` contains a 2-factor `C_1, C_2, ..., C_k` such that `C_1` is a directed cycle in `D`, while `C_i`, `i > 1` does not have to respect the orientations of arcs in `D`?"*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files) & `isitsolved.com` Live Query:**
   - Terms: `"mixed 2-factor"`, `"2-factor"`, `"UG(D)"`, `"directed and undirected cycles"`, `"directed and undirected"`.
   - Result: **0 relevant hits**.
2. **Live GitHub Code Search (`gh search code "1511.00270"`):** Run at `04:58Z` (5 hits, all other sections §4.4/§5.1/§9.4; `0` hits on §2.3).
3. **Citation Tracking of Bang-Jensen's Precursor Papers (ALL S2 citers fetched and screened):**
   - **`DOI:10.1016/j.jctb.2013.10.005`** (Bang-Jensen–Kriesell–Maddaloni–Simonsen, *Vertex-disjoint directed and undirected cycles in general digraphs*, *JCTB* 106:1–14, 2014 / `arXiv:1106.5885`): **8/8 S2 citers screened** (`1805.02999`, `10.1002/jgt.22006`, `10.1016/j.tcs.2016.05.034` abstract checked — vertex 2-partitions, `10.1016/j.dam.2015.04.020` *Restricted cycle factors*, `10.1016/j.tcs.2014.01.011`, `10.1016/j.tcs.2012.12.007`, `10.1016/j.tcs.2012.03.003`, 1 unrelated steel paper). **Full eprint of `1106.5885` grepped** (`2-factor|two-factor|spanning|open problem|question`) — non-spanning disjoint `(dicycle, undirected cycle)` only!
   - **`DOI:10.1016/j.tcs.2009.08.034`** (*Disjoint directed and undirected paths and cycles in digraphs*, *TCS* 410:5138–5144, 2009): **14/14 S2 citers screened** (0 hits on mixed 2-factor).
   - **`DOI:10.1002/jgt.22006`** (*Arc-Disjoint Directed and Undirected Cycles in Digraphs*, *JGT* 83:406–420, 2016): **1/1 S2 citers screened**.
4. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"2-factor" AND all:"directed cycle" AND all:"underlying"` -> **0 hits**.
5. **Web Search (`google_search`, 5 queries across 2 batches):**
   - Covered `"Vertex-disjoint directed and undirected cycles"`, `"2-factor" "directed cycle" "underlying graph"`, `"UG(D)" "2-factor"`, `"C_1 is a directed cycle"`, and `"Restricted cycle factors and arc-decompositions of digraphs"`.
   - Result: **0 relevant hits** (Bang-Jensen's own 2026 CV & Shandong course page also checked in snippets — no resolution listed).

## Near Misses Reviewed

- **Bang-Jensen, Kriesell, Maddaloni & Simonsen (`arXiv:1106.5885` / *JCTB* 106:1–14, 2014):** Proves NP-completeness for *two* (non-spanning) vertex-disjoint cycles `(B directed, C undirected)` with `t(D) = 1`; does NOT solve the spanning 2-factor version!
- **Bang-Jensen & Casselgren (*DAM* 193:80–93, 2015, `10.1016/j.dam.2015.04.020`):** Restricted *directed* cycle factors and arc-decompositions (not mixed directed/undirected 2-factors of `UG(D)`).

## Uncovered Gaps

- Paywalled PDFs of *DAM* 193:80–93 (`10.1016/j.dam.2015.04.020`) and *Combinatorica* 31(6):639–668 (`10.1007/s00493-011-2670-z`) were not downloaded (both pre-date or focus on non-spanning/directed cycle factors).
- S2 returned HTTP 429 on `ARXIV:1511.00270` (absent from S2 per `arxiv-missing-in-ss.txt`) and OpenAlex daily IP quota was exhausted.
- X/Twitter not directly browsed.
