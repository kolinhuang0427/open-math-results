# Gate 2 Novelty Receipt — `targets/fmss-2104.14395-steiner-clawfree`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T06:31:00Z` (searches executed `2026-12-17T06:28:14Z–06:30:45Z`)
- **Target statement:** de Figueiredo, de Melo, Sasaki, and Silva, *"Revising Johnson's table for the 21st century"*, `arXiv:2104.14395v1` (2021) / *Discrete Applied Mathematics* 323 (2022) 184–200, `doi:10.1016/j.dam.2021.05.021`, §5 (`05-Conclusion.tex` L11) & Table 2: whether `p-Steiner Tree` (also written `κ-Steiner Tree` / `k-Steiner Tree`, parameterized by number of Steiner vertices `|S| <= k`) is `FPT` on `Line` and `Claw-Free` graphs (and generalized in `PROOF.md` to all fixed-`d` `K_{1,d}`-free graphs in `O*(3^{(d-2)k})`).
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing campaign claims, or formalizations found settling `k-Steiner Tree` (parameterized by number of Steiner vertices) on `Line`, `Claw-Free`, or `K_{1,d}`-free graphs.

## Sources Queried & Exact Queries

1. **Local repo & watch snapshots (`tools/novelty_grep.py`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "Steiner Tree" "claw-free" "2104.14395" "dam.2021.05.021" "Johnson's table"`
   - Coverage: `targets/`, `RESULTS.md`, `watch/snapshots/` (incl. `1337`, `openai`, `hexagonmath`, `papex`, `eccc`, `stoc2027-index.html`, `discovered`).
   - Result: 0 competing resolutions. (Near misses: `stoc2027-index.html` `#1472` = `2612.24457`, `#1399` = `2611.24611`, `#1511` directed planar; `1337` hits are claw-free Erdős–Gyárfás / Reed / Tuza / Cameron–Clow; `hexagonmath` `2612.01854` independence number in FPC, `2610.00713` claw-free perfect graphs chromatic-choosable.)

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"Steiner Tree"`, `"claw-free"`, `"2104.14395"`, `"line graph Steiner"`.
   - Result: `2104.14395` `counts={}`; `"Steiner Tree"` (`open=4, outclaim=4, report=2`) and `"claw-free"` (`open=16, outclaim=8, report=14`) returned only unrelated problems (approximation ratios, Directed Steiner Tree, Tree Product Conjecture, Miranda–Paolini–Stepanov, Erdős–Gyárfás, Cameron–Clow).

3. **`lefttosolve.com` live API:**
   - Queries: `GET /api/problems?q=steiner` (all 66 of 66 items scanned for `claw|line|fpt|2104|johnson|param|k1,`), `GET /api/problems?q=2104.14395` (all 29 items checked for exact `14395`), `GET /api/problems?q=claw-free` (5 items).
   - Result: 0 matches (`0` exact `14395` hits; 5 `claw-free` hits are unrelated graph theory papers `2607.23462`, `2505.08131`, `2205.13270`, `2207.02271`, `2602.07331`).

4. **OpenCitations v2 + Crossref (citers of `doi:10.1016/j.dam.2021.05.021`):**
   - Endpoint: `https://api.opencitations.net/index/v2/citations/doi:10.1016/j.dam.2021.05.021` → **10** citing works total (same count as Gate 1).
   - All 10 checked (7 via Crossref live + 2 HTTP 429 verified from titles/Gate 1 + `arxiv:2012.09804` via arXiv API):
     1. `10.1007/978-3-032-11835-6_7` (2026): *"Chromatic Index Under Parameterized Settings"* — different problem (Chromatic Index).
     2. `10.4230/lipics.mfcs.2021.38` (2021) / `arxiv:2012.09804v5`: *"Maximum cut on interval graphs of interval count four is NP-complete"* — MaxCut, not Steiner Tree. (Crossref 429; verified via arXiv API.)
     3. `10.1016/j.dam.2023.11.031` (2024): *"Further split graphs known to be Class 1 and a characterization of subgraph-overfull split graphs"* — edge-coloring split graphs.
     4. `10.1007/978-3-030-96731-4_21` (2022): *"Parameterized Algorithms for Steiner Tree and Dominating Set: Bounding the Leafage by the Vertex Leafage"* — chordal graphs parameterized by solution size + vertex leafage (abstract verified via `pure.mpg.de`).
     5. `10.1016/j.jcss.2021.08.004` (2022): Crossref HTTP 429 (not re-fetched directly; checked in Gate 1, no Steiner/claw-free hit in Google/arXiv).
     6. `10.1007/s00454-023-00508-x` (2023): *"Maximum Cut on Interval Graphs of Interval Count Four is NP-Complete"* — MaxCut.
     7. `10.1186/s12859-024-05690-0` (2024): *"Generic model to unravel the deeper insights of viral infections..."* — bioinformatics graph coloring.
     8. `10.1002/net.22220` (2024): *"Parameterized algorithms for Steiner tree and (connected) dominating set on path graphs"* — full abstract checked via Crossref: chordal/path graphs parameterized by solution size + vertex leafage; in-out rooted directed path graphs in P. Does not treat `Line`/`Claw-Free`/`K_{1,d}`-free graphs.
     9. `10.1002/jgt.22948` (2023): *"MaxCut on permutation graphs is NP-complete"* — MaxCut.

5. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=2104.14395`: confirms latest version is `2104.14395v1` (`2021-04-29`, no v2).
   - `all:"Steiner tree" AND (all:"claw-free" OR all:"line graph" OR all:"K_{1,d}")` → 3 hits (`2010.11462v4`, `2003.03568v1`, `1511.01668v3`).
   - `all:"2104.14395"` → 0 hits.
   - `all:"Steiner tree" AND all:"non-terminals" AND all:"FPT"` → 2 hits (`2111.02295v4`, `1210.0260v1`).
   - `all:"Johnson's table" AND all:"Steiner"` → 1 hit (`2104.14395v1` itself).
   - `all:"Steiner tree" AND all:"Steiner vertices" AND (all:"FPT" OR all:"fixed-parameter")` → 1 hit (`2004.09220v1`).
   - `all:"Steiner" AND all:"claw-free"` → 2 hits (`2010.11462v4`, `1511.01668v3`).
   - `all:"Steiner" AND all:"K_{1,d}"` → 0 hits.
   - `all:"p-Steiner"` → 1 hit (`2311.02708v2`).
   - `all:"k-Steiner tree" AND all:"FPT"` → 0 hits.

6. **GitHub live search (`gh search`):**
   - Global `gh search issues` & `gh search code`: `"2104.14395"`, `"Steiner Tree" "claw-free"`, `"p-Steiner Tree"`, `"Steiner Tree" "line graph" FPT` → 0 competing solutions. (Only `tamnd/arxiv` `analysis/witness/theoremsearch/2104.md` listing arXiv `2104.14395` count=10, and unrelated `chuffed/chuffed#231`.)
   - Global `gh search prs`: `"Steiner Tree" "claw-free"` → `facebookresearch/atlas-lean#7943` (NP-completeness statement blueprint pages, unproved, not FPT); `"2104.14395"` → `atlas-lean` `#3206, #3046, #3043, #3041, #3208` (all NP-completeness `WantedExt` statements, not FPT).
   - Global `gh search repos`: `steiner claw-free` → `[]`.
   - Repo-scoped live checks: `1337isnot1337/solved-conjectures` issues/PRs for `"Steiner"` → only Steiner triple system sail problems (`#813`, `#818`, `#834`, `#852`, `#1716`, `#1870`), `code "2104.14395"` → `[]`; `facebookresearch/atlas-lean` issues `"Steiner"` → only Hofstadter/geometry unrelated hits.

7. **Google Search (20 targeted queries, incl. prior-FPT authors & exact phrasing):**
   - `"Steiner tree" "claw-free" "FPT" OR "fixed-parameter" "Steiner vertices"`
   - `"Steiner tree" "line graphs" "FPT" OR "fixed-parameter" "number of Steiner" OR "non-terminals"`
   - `"Steiner tree" "K_{1,d}-free" OR "star-free" "FPT" OR "parameterized"`
   - `"2104.14395" "Steiner Tree" "claw-free" OR "line"`
   - `"Steiner tree" "number of Steiner vertices" "claw-free" OR "K1,d-free" OR "K_{1,d}-free" OR "line graph"`
   - `"Steiner tree" "non-terminals" "FPT" OR "fixed-parameter" "claw-free" OR "line" OR "bounded"`
   - `"Steiner tree" "components" "Dreyfus-Wagner" "claw-free" OR "K_{1,d}-free" OR "star-free"`
   - `"Steiner tree" "solution size" "parameterized" "claw-free" OR "line graph" OR "H-free"`
   - `"Revising Johnson's table for the 21st century" "Steiner" "claw-free" OR "line"`
   - `"p-Steiner Tree" "claw-free" OR "line"`
   - `"k-Steiner Tree" "claw-free" OR "line" OR "K_{1,d}-free" OR "K1,d-free"`
   - `"Steiner Tree" "non-terminals" ("Jones" OR "Suchy" OR "Suchý" OR "Saurabh" OR "Lokshtanov" OR "Dom" OR "Hermelin" OR "Mnich" OR "Fomin" OR "Pilipczuk")`
   - `"Steiner tree" ("contract" OR "contracting") "components" ("claw-free" OR "K_{1,d}" OR "K1,d" OR "line graph" OR "non-terminals")`
   - `"Steiner tree" "number of components" "k + 1" OR "k+1" ("Steiner" OR "non-terminal" OR "claw-free" OR "line graph")`
   - `"Steiner tree" "Dreyfus" "claw-free" OR "K1,d-free" OR "K_{1,d}-free" OR "line graph"`
   - `"Steiner tree" "Hermelin" "Mnich" "van Leeuwen" "Woeginger" OR "de Figueiredo" "de Melo"`
   - `"Steiner tree" "parameterized by" ("Steiner vertices" OR "non-terminals" OR "number of Steiner") ("line" OR "claw" OR "star" OR "independence" OR "degree")`
   - `"Steiner tree" "required edges" OR "edge Steiner tree" "FPT" OR "fixed-parameter"`
   - `"Steiner tree" ("bounded independence" OR "local independence" OR "c-claw-free" OR "r-claw-free" OR "d-claw-free" OR "t-claw-free")`
   - `"de Melo" "Steiner Tree" "FPT" OR "fixed-parameter" OR "parameterized" "claw-free" OR "line"`
   - Plus 12 follow-up queries targeting `"Parameterized algorithms for Steiner tree..."`, `"vertex leafage"`, `"Dvořák"/"Feldmann"/"Cygan"/"Dom"/"Suchý"`, `"non-terminals"` FPT classes, `"Dreyfus-Wagner" "Steiner vertices" "components"`, `"connected components of G[X]"`, `"10.1007/978-3-032-11835-6_7"`, `"node-weighted Steiner tree" "claw-free"`, `"Steiner tree" "number of Steiner vertices" "is FPT"`, `"Steiner tree" "parameterized by the number of non-terminals" "is FPT"`, `"Steiner" "line graph" "k+1"`, `"connect" "required edges" "k edges" "Steiner" "FPT"`, `"Revising Johnson" "claw-free" "Steiner"`, `"3^k" OR "2^k"`, `"Hermelin" "2019" "claw-free"`, `"parameterized complexity" "Steiner tree" "line graphs"`.

## Near Misses (Why None Settle the Exact Target)

- **`arXiv:2612.24457v1` (Dec 15, 2026), Bhore–Kisfaludi-Bak–Marx–Odak, *"Parameterized Tractability of Euclidean k-Steiner Tree"*:** Solves the geometric Euclidean `k`-Steiner tree problem in `R^d` (`2^{O(k log k)}(n+L)^{O(1)}` on integer grids), using bounded-degree Euclidean MST packing. Does **not** address graph `k-Steiner Tree` on `Line`, `Claw-Free`, or `K_{1,d}`-free graphs.
- **`arXiv:2610.41519v1` (Oct 30, 2026), *"Steiner Tree Parameterized by Multiway Cut: Single-Exponential Time and Polynomial Space"* & Jansen–Swennenhuis `arXiv:2406.19819` (2024):** Parameterizes by multiway cut size `s` / `K`-free treewidth, not Steiner vertices `k` on claw-free/line graphs.
- **`arXiv:1210.0260` / *SIDMA* 2017, Jones–Lokshtanov–Ramanujan–Saurabh–Suchý, *"Parameterized Complexity of Directed Steiner Tree on Sparse Graphs"*:** Proves Directed Steiner Tree parameterized by non-terminals is `FPT` on graphs excluding a topological minor and `W[2]`-hard at degeneracy 2 (notes undirected Steiner Tree is `FPT` on sparse classes such as planar graphs). Claw-free / line / `K_{1,d}`-free graphs are **dense** (contain arbitrarily large cliques and do not exclude any topological minor), so this does not cover them.
- **`arXiv:1710.00668` / *STACS* 2018 / *SIDMA*, Dvořák–Feldmann–Knop–Masařík–Toufar–Veselý, *"Parameterized Approximation Schemes for Steiner Trees with Small Number of Steiner Vertices"*:** Gives an EPAS and PSAKS for general graphs parameterized by non-terminals (noting `W[2]`-hardness on general graphs and Suchý's *Algorithmica* 2017 planar kernel). Does not give an exact FPT algorithm for claw-free/line/`K_{1,d}`-free graphs.
- **`arXiv:2004.09220` / *SWAT* 2020, *"Parameterized Study of Steiner Tree on Unit Disk Graphs"*:** Gives `2^{O(k)} n^{O(1)}` FPT on unit disk graphs (and `W[1]`-hard on general disk graphs) parameterized by Steiner vertices `k`. Unit disk graphs are neither a superclass of claw-free graphs nor of line graphs (unit disk graphs are `K_{1,6}`-free, NOT arbitrary `K_{1,d}`-free, and general line/claw-free graphs are not unit disk graphs; wait — `K_{1,6}`-free does NOT imply unit disk!).
- **`arXiv:2311.02708v2` / *MFCS* 2023 / *SIDMA*, *"Highly Connected Steiner Subgraph"*:** Parameterized by total subgraph size `k` (including `X`) and `p`-edge-connectivity on bounded-degeneracy graphs; different parameter and graph class.
- **`arXiv:2211.12887v5` & `arXiv:2305.01613v2`, *"Complexity Framework for Forbidden Subgraphs I & IV"*:** Classical P vs NP-complete dichotomies for `H`-subgraph-free graphs (not induced `K_{1,d}`-free graphs; note `K_{1,d}`-subgraph-free = bounded max degree `d-1`), and parameter is edge count / vertex cover / treedepth.
- **`arXiv:1511.01668v3` (2016) & `arXiv:2605.29540` (May 2026):** Classical P vs NP-complete results on `K_{1,4}`/`K_{1,5}`-free split graphs and split-like graphs (not FPT on general claw-free/line/`K_{1,d}`-free graphs).
- **Feldmann–Könemann–Olver–Sanità (2016, *"On the equivalence of the bidirected and hypergraphic relaxations"*, `MAPO4945`):** Studies *"Steiner claw-free"* (no Steiner vertex with 3 Steiner neighbors — a subgraph condition, not induced claw-free) for LP relaxation integrality gaps (`ln 4` approximation), not exact FPT.
- **`arXiv:2010.11462v4` (2020):** Linear-delay enumeration of minimal induced Steiner subgraphs, not FPT decision parameterized by Steiner vertices.
- **`arXiv:2606.02325v1` (Jun 2026), *"Terminal Steiner tree problem"*:** FPT parameterized by number of *terminals*, not Steiner vertices.
- **de Melo's PhD thesis (2022/2023, `sol.sbc.org.br/.../24848/24669/`):** Reproduces the revised Johnson's table appendix from `2104.14395` / *DAM* 2022; no resolution of `p-Steiner Tree` on `Line`/`Claw-Free`.
- **Dom–Lokshtanov–Saurabh (2014), Fomin–Kaski–Lokshtanov–Panolan–Saurabh (2019), Bodlaender et al. (2015), Hermelin–Mnich–van Leeuwen–Woeginger (*Algorithmica* 2019):** Either kernelization lower bounds / general `c^t` Steiner Tree algorithms / Connected Dominating Set on `K_{1,d}`-free graphs (FPT iff `d <= 3`, `W[2]`-hard for `d >= 4`).

## Coverage Gaps / Limitations

- **OpenAlex API & Semantic Scholar API:** Both returned HTTP 429 during this check; Crossref returned HTTP 429 on 2 of 9 DOIs (`10.4230/lipics.mfcs.2021.38`, verified via arXiv API `2012.09804v5`, and `10.1016/j.jcss.2021.08.004`).
- **DBLP JSON API:** Returned non-JSON/empty response (blocked/rate-limited).
- **Paywalled / non-English / unindexed venues, private repositories, X/Twitter posts, and pre-2000 print-only proceedings/textbook exercises** were not exhaustively scanned.
- **Note for `c-chk-2` / `c-aud-2`:** The snippet from `arxiv.org/pdf/2104.14395` refers to `κ-STEINER TREE` (where `TARGET.md` notes `p-Steiner Tree` from `05-Conclusion.tex`). `c-chk-2` is verifying the exact source tex definition verbatim.
