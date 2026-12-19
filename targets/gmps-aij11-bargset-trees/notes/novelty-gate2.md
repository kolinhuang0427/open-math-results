# Gate 2 Novelty Receipt — `gmps-aij11-bargset-trees`

- **Checked UTC:** `2026-12-12T03:45:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior `coNP`-hardness or `P` results for `In-BargainingSet` on trees / bounded-treewidth graph games or MC-nets with binary-encoded weights across all checked sources)
- **Exact Target:** Greco, Malizia, Palopoli & Scarcello, *On the complexity of core, kernel, and bargaining set*, *Artif. Intell.* **175**(12–13):1877–1910 (Aug 2011), `DOI:10.1016/j.artint.2011.06.002` (§1.3 Table 3, p. 6; `arXiv:0810.3136v3`).

## Sources & Exact Queries Checked

1. **Exhaustive `S2=50/50` Citation List Reused from Companion Target (`gmps-aij11-mcnet-tw-exact/notes/novelty-gate2.md`, `watch-3` #616):**
   - `DOI:10.1016/j.artint.2011.06.002` & `ARXIV:0810.3136`: all `50/50` S2 citing titles (`2009–2025`, `> OC=22`, `OA=54`) reviewed — `0` papers resolving `In-BargainingSet` on trees / bounded-treewidth `GG`/`AG`/`IG`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files):** `0/456` lines for `"In-BargainingSet"`, `"bargaining set"`, `"0810.3136"`, `"2011.06.002"`, `"MC-net"`.
3. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"bargaining set"`, `"0810.3136"` -> `counts={}`; `"MC-net"` -> `0` relevant.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"bargaining set" AND (all:"tree" OR all:"graph game" OR all:"treewidth" OR all:"MC-net")` -> `total_results=1` (`0810.3136v3` itself only).
5. **Web Search (`google_search`, 4 queries):**
   - `"bargaining set" "tree" OR "trees" OR "acyclic" OR "treewidth" "NP-hard" OR "coNP" OR "polynomial"`, `"In-BargainingSet" OR "bargaining set" "MC-net" OR "MC-nets" OR "graph game" OR "graph games"`, `"Greco" "Malizia" "Palopoli" "Scarcello" "bargaining set" "tree" OR "treewidth" OR "acyclic"`, `"bargaining set" "induced subgraph game" OR "cooperative graph" "complexity" "NP" OR "coNP"` -> `0` prior resolutions (`Nov 2026` explained-variance games paper unrelated).

## Uncovered Gaps (Flagged for Gate 3)

- `gh search code` returned HTTP `429` (`~535s` cooldown).
- Carried from `#616`: `4` OA-only non-S2 citers (`OA=54` vs `S2=50`) and paywalled full PDF bodies (`10.1016/j.artint.2015.12.005`, `10.1007/978-3-031-10989-8_15`, `10.1145/2692372.2692374`, `10.1016/j.artint.2019.103180`, `10.65109/wclp1756`).
- Scope note: unary/small weights and nonnegative-only edge weights remain explicitly open.
- X/Twitter not directly browsed (web search only).
