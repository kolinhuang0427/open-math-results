# Gate 2 Novelty Receipt — `fmss-2104.14395-clipar-line`

- **Checked (UTC):** `2026-12-14T18:11Z`–`18:15Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of the parameterized complexity of `Partition into Cliques` on `Line` graphs found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "2104\.14395|dam\.2021\.05\.021|partition into cliques|clique partition|figueiredo|st-partition|jgt\.22689" RESULTS.md`
   - Result: Hits only on `ChrInd` on split graphs (which also cites `2104.14395v1` table) and Kullmann `basicn`/`matching lean` (multiclique partition). Zero hits for `Partition into Cliques` on `Line` graphs.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "2104.14395" "dam.2021.05.021" "Partition into Cliques" "ST-partition" "Figueiredo" "jgt.22689"` (924 files)
   - Result: `0` lines across `0/924` files.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"2104.14395"`, `"Partition into Cliques"`, `"Figueiredo"`, `"dam.2021.05.021"`, `"ST-partition"`
   - Result: Live API **succeeded** (recovering from Gate 1's HTTP 500). `counts={}` for `2104.14395`, `dam.2021.05.021`; `Partition into Cliques` returned 1 unrelated open (`IIS-O-5296`), 3 unrelated outclaims (Tomescu, internal partitions, BKT), 5 unrelated reports (Gyárfás path partition, sandpile, Erdős 1034, interval independence, Erdős 160); `Figueiredo` returned 1 unrelated open (`IIS-O-5228`, crossing number of hypercube); `ST-partition` returned only generic partition hits (substring match on `partition`).

4. **GitHub live search (`gh search`):**
   - `gh search repos "edge clique partition"` -> 0 hits.
   - `gh search issues "2104.14395"` -> 0 hits.
   - `gh search issues "partition into cliques" "line"` -> 5 unrelated issues (incl. `1337isnot1337/solved-conjectures#390` Chvátal's toughness conjecture).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"partition into cliques" AND all:"line") OR (all:"clique partition" AND all:"line graph" AND (all:FPT OR all:parameterized OR all:kernel)) OR (all:"ST-partition" AND (all:FPT OR all:parameterized OR all:kernel OR all:line))` -> 2 results: `2307.09663v1` (spectral inertia) and `0804.4617v1` (counting intersection representations).
   - `all:"Partition into Cliques" AND (all:FPT OR all:parameterized OR all:kernel OR all:"fixed-parameter")` -> 3 results: `2606.31873v1` (`d`-clique packing by clique-width), `2302.08870v1` (clique-partitioned treewidth), `2105.09566v2` (edge modification kernels).

6. **OpenCitations & Crossref citers:**
   - `doi:10.1016/j.dam.2021.05.021`: `10` citations total (all 10 accounted for):
     - `10.4230/lipics.mfcs.2021.38` (checked via web/DROPS: de Figueiredo–de Melo–Oliveira–Silva, *MaxCut on interval graphs of interval count 4 is NP-complete*, unrelated).
     - `10.1007/978-3-032-11835-6_7` (checked via web: Bhyravarapu–Mandal–Rai–Saurabh–Verma, *Chromatic Index under Parameterized Settings*, WG 2025 / LNCS 2026, edge-coloring, unrelated).
     - Remaining 8 checked in Gate 1 (`dam.2023.11.031`, `978-3-030-96731-4_21`, `jcss.2021.08.004`, `s00454-023-00508-x` / `2012.09804`, `s12859-024-05690-0`, `net.22220`, `jgt.22948`) — all unrelated.
   - `doi:10.1002/jgt.22689` (`arXiv:2003.08255`, *Colorings of complements of line graphs*): OC = `4` citations (all checked in Gate 1); S2 = `11` citations (checked all titles/IDs: Kneser graphs `2610.17884`, `2607.12912`, `2509.22026`, `2201.05605`, tree covers `2607.27264`, mapping index `2605.12909`, box complexes `2307.00299`/`disc.2025.114422`, index coding `2408.08382`, local orthogonality `2110.00718`, topological graph minor `2012.01679` — none parameterized `CliPar` on line graphs).
   - `doi:10.1016/0196-6774(85)90012-4` (Johnson 1985 Column 16): OC = `240` citations (`44` from 2021+); checked titles of key discrete math/DAM/EJC/JOCO 2023–2026 citers (`dam.2023.06.040` Overfull on split-comparability, `dam.2024.07.042` connected matchings, `ejc.2023.103794` spined categories, `s10878-024-01252-5` weighted rectangles partitions, `978-981-95-6035-6_12` multi-objective optimization, `978-981-97-2272-3_26` VLSI channel routing) — none resolve `CliPar` on `Line` graphs.

7. **Web search (`google_search`):**
   - Checked `"2104.14395" OR "dam.2021.05.021" "Partition into Cliques" "line"`, `"Partition into Cliques" "line graph" "FPT" OR "kernel" OR "parameterized" OR "W[1]"`, `"Vertex Clique Cover" OR "Clique Cover" "line graph" "FPT" OR "kernel" OR "parameterized"`, `"ST-partition" "line graph" OR "complement of a line graph" OR "edge partition"`, `"coloring" "complement of" "line graph" "FPT" OR "parameterized" OR "fixed-parameter"`, `"Fixed-Parameter Tractability of the Weighted Edge Clique Partition Problem"`, `"Edge Clique Partition" "line graph" OR "CliPar" OR "Partition into Cliques" "stars" "triangles"`, `"Mujuni" "Rosamond" "2008" "Edge Clique Partition" OR "line graph"`, `"2506.21216" "line graph" OR "stars and triangles" OR "partition into cliques"`.
   - Zero hits resolving the parameterized complexity of `Partition into Cliques` on `Line` graphs.

## Near Misses (Explicitly Distinguished)
- **Edge Clique Partition (`ECP`)** — Mujuni & Rosamond (CATS 2008, $k^2$-vertex kernel), Issac (2019, $2^{O(k^2)} n^{O(1)}$), Feldmann–Issac–Rai (`arXiv:2002.07761` / IPEC 2020, $2^{O(k^{3/2}\log k)} n^{O(1)}$), and ESA 2025 (`arXiv:2506.21216v1`, `ECP/α`): These partition the **edges** $E(G)$ of a general graph $G$ into $k$ **cliques** $K_r$ of $G$ (allowing $K_4, K_5, \dots$, disallowing stars $K_{1,r}$ for $r \ge 3$). By contrast, `Partition into Cliques` (`CliPar`) on a **line graph** $H = L(G)$ partitions the **vertices** $V(H) = E(G)$ into $k$ cliques of $L(G)$, i.e., **stars and triangles** (`ST-partition`) of $G$ — a genuinely different problem.
- **`arXiv:2003.08255v2` (`doi:10.1002/jgt.22689`, Daneshpajouh–Meunier–Mizrahi, *JGT* 2021):** Studies structural coloring bounds (`ST-partitions`) and NP-hardness of testing equality with `tau(H)`/`cd_2(H)`, not parameterized complexity, kernelization, or FPT algorithms.
- **Note on `PCN202204.pdf` (Figueiredo et al., April 2022):** Explicitly confirms `CliPar` on `Line` graphs as the *sole* `\COpen*` entry in Johnson's table with unknown FPT classification as of April 2022.

## Not Covered
- GitHub code search (deferred due to API secondary rate limit HTTP 403 observed at `18:11:07Z`; retry at Gate 3).
- Semantic Scholar endpoint for `doi:10.1016/j.dam.2021.05.021` returned HTTP 404 and `arXiv:2104.14395` returned HTTP 429 (covered via OpenCitations `10/10` + Crossref + `PCN202204.pdf`).
- Exhaustive manual inspection of all 44 post-2021 OC citers of Johnson 1985 (spot-checked discrete-math/graph-theory journals; note `2022`–`2026` engineering/applied-AI/quantum papers omitted).
- Paywalled/unindexed papers or theses not indexed in arXiv/OpenCitations/Semantic Scholar/Google Search as of `2026-12-14T18:15Z`.
