# Gate 2 Novelty Receipt — `okamoto-2008-forest-counting`

- **Timestamp (UTC):** `2026-12-14T06:24Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (0 prior polynomial-time or `#P`-completeness resolutions found for Question 1 — counting forests `#Forests(G) = T_G(2, 1)` on cographs — across untruncated `origin/main:RESULTS.md`, `origin/main:targets/`, `407` local snapshot files, `isitsolved` live API, `S2`/`OC` forward citers of Gebauer–Okamoto 2009, Giménez–Hliněný–Noy 2006/2005, and Dagstuhl 08431, `tools/arxiv_fetch.py` queries & TeX scans, `gh api` code/issue/PR searches, and web search.)
- **Exact statement checked:** Yoshio Okamoto, *Forest Counting in Graph Classes*, *Dagstuhl Seminar 08431 Open Problems* (`doi:10.4230/DagSemProc.08431.3`, 2008, p. 5) / Heidi Gebauer & Yoshio Okamoto, *Fast Exponential-Time Algorithms for the Forest Counting and the Tutte Polynomial Computation in Graph Classes*, *Int. J. Found. Comput. Sci.* **20**(1):25–44 (2009, `doi:10.1142/S0129054109006437`) — **Question 1 (cographs):** *"Is the problem `#P`-complete or polynomial-time solvable when $\mathcal{G}$ is the class of cographs?"* (Resolved in deterministic $O(n^3)$ arithmetic time for `#Forests(G) = T_G(2, 1)`, and $O(n^4)$ arithmetic time for $T_G(x, 1)$, improving Giménez–Hliněný–Noy *SIDMA* 2006's $\exp(O(n^{2/3}))$. Question 2 on unit interval graphs and off-$y=1$ evaluations $T_G(x, y)$ are explicitly excluded.)
- **Editorial metadata note:** `TARGET.md` L9 lists `IJFCS 20(1):19–33`, whereas DBLP lists `20(1):25–44 (2009)`; confirm page range before final report.

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` (`06:17Z–06:18Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`10,975` lines): regex `okamoto|gebauer|gim[eé]nez|hlin[eě]n[yý]|08431|S0129054109006437|050645208` = `3` orthogonal hits (`L5313` Lampis MSO, `L9605` Ito reconfiguration); `forest.{0,40}cograph|cograph.{0,40}forest|#Forests|T_G(2,1)|T_G(x,1)` = **`0`**; `\btutte\b` = `12` orthogonal hits (incl. `goldberg-cs0605140-tutte-y1` inapproximability for $x < -1, y = 1$).
   - `git ls-tree --name-only origin/main targets/` (`okamoto|gebauer|forest|cograph|tutte`): `0` collisions (`bdes-1704.00379-cograph-pthin` is proper thinness; `goldberg-*-tutte-y1*` are inapproximability).
2. **Local Snapshots (`06:17Z–06:19Z`):**
   - Strict regex scan over `407` files in `watch/snapshots/**` (incl. `1337isnot1337/solved-conjectures`): `1` orthogonal hit (`isitsolved/reports.md:9`, `iis:2612.01442` Chan–Pak constant). (`novelty_grep.py` hits on `cograph` were substring matches for `lexicographic`.)
   - `watch/snapshots/hexagonmath/works.json` (`3,712` works): `2` orthogonal hits (`2612.00103v3`, `2611.00568v2`); `28` `\bforests?\b` hits, all orthogonal.
3. **Live `isitsolved` API (`tools/isitsolved_watch.py query`, `06:17Z–06:22Z`):**
   - `okamoto` (`1`: Fujisaki–Okamoto), `gebauer` (`0`), `forest counting` / `counting forests` (`2` open, `5` outclaim, `6` report — all orthogonal, e.g. `IIS-O-5463` induced forest, `9e58653d165a` dense spanning-forest constant), `cograph` (`1`: `IIS-C-2071` cographic characterization), `08431` / `S0129054109006437` / `050645208` (`0` each).
4. **Forward Citation Graphs (`06:18Z–06:22Z`):**
   - **Gebauer–Okamoto *IJFCS* 2009 (`10.1142/S0129054109006437`):** `OC=2`, `S2=3/3` (matching publisher page `Cited By 3` on worldscientific.com): Wan–Chen (2019, `10.1007/s40305-019-00241-4`, bounded treewidth $k$-component spanning forests, `OC=0`), Brand–Roth (2017 / `arXiv:1611.01823`, `#W[1]`-hard counting $k$-edge trees/forests; `OC=6` secondary citers incl. `10.1007/s00453-023-01114-2` *Parameterised Counting in Logspace* & `10.1007/s00453-021-00805-y` *Partially Injective Homomorphisms*), Björklund–Husfeldt–Kaski–Koivisto (*FOCS* 2008 / `arXiv:0711.2585`, vertex-exponential $2^n$ Tutte). OpenAlex reported `cited_by_count=5` (`W2170912089`) before shared-IP `429` (likely preprint+venue duplicates).
   - **Giménez–Hliněný–Noy *SIDMA* 2006 (`10.1137/050645208`):** `OC=17/17` (matching SIAM `17` citations), `S2=44/44` paginated (all 2013+ citers inspected): Kassenova et al. (*Symmetry* 2024, `10.3390/sym16070842`, Potts-to-dichromatic knot polynomial, `OC=0`), `2003.04605` (Maximizing Happiness), `1910.08915` (CRC Handbook Tutte survey — TeX `ARXIV-graphs.tex:346` scanned: `y=1` open in exp-time dichotomy; no poly-time Tutte/forest on cographs/clique-width), `1905.12151` (packings), `1903.10010` (bipartite graphs as polynomials), `1608.04883` (chromatic poly approx), Kotek–Makowsky 2015 (`1505.06617`, `OC=1` 2016 book chapter *Logic-Based Computation of Graph Polynomials* — TeX `iran2g-arxiv.tex:546` scanned: *"The Tutte polynomial does not seem to be an $\MSOL$-Ising polynomial"*), `1402.2135` (power-bounded cw), Ganian–Hliněný–Obdržálek 2013 (`10.1016/j.ejc.2012.07.024`, `OC=14` checked), Menibus–Uno 2011 (`1806.00791`, `OC=0` — maximal matchings, path matchings/linear forests, paths; NOT general forests).
   - **GHN *WG 2005* (`10.1007/11604686_6`):** `OC=8/8` (overlaps SIDMA 2006 citers + `10.1007/978-3-030-61792-9_8`, unretrieved on S2 404).
   - **Dagstuhl 08431 (`10.4230/DagSemProc.08431.3`):** `OC=0`, S2 `404` (DROPS PDF verified verbatim via web search).
5. **`tools/arxiv_fetch.py` (`06:19Z–06:24Z`):**
   - `all:"forest" AND all:"cograph"`: `10/10` orthogonal (`2609.26006`, `2607.21494`, `2511.04826`, `2312.01516`, `2001.00798`, `1912.03705`, `1908.00491`, `1907.07286` vertex arboricity, `1710.02300`, `1204.2124`).
   - `all:"Tutte polynomial" AND all:"cograph"`: `2/2` orthogonal (`2509.11460v1` cographic matroids, `1408.3962v3` partial orientations).
   - Full summaries read for `1505.06617`, `1611.01823`, `1910.08915`, `2411.06177`, `2003.04605`, `1903.10010`, `1608.04883`, `1402.2135`, `1905.12151`, `1806.00791`; eprint TeX scanned for `1505.06617` and `1910.08915`.
6. **Live GitHub API (`gh api`, `06:18Z–06:22Z`):**
   - `search/code`: `"S0129054109006437"` (`1`: IRSurvey bib), `"DagSemProc.08431.3"` (`0`), `"050645208"` (`36` numeric noise), `repo:open-goat/pequalnp-proofs forest cograph` (`0`).
   - `search/issues`: `"S0129054109006437" is:issue` (`0`), `"DagSemProc 08431" is:issue` (`0`), `okamoto forest is:issue` (`26`, top incl. `We-Solve/research#324` = Gebauer–Gundert–Moser–Okamoto 2011 `1109.3390` rainbow 3-forests, orthogonal), `okamoto forest is:pr` (`11`, top incl. `lefttosolve2#4612` = `1109.3390`, orthogonal), `forest cograph is:issue` (`15`, orthogonal; `trureturing#40153/22575/28942` inspected and orthogonal), narrow `repo:lefttosolve2/open-math-agents` (`cograph OR "forest counting" OR "counting forests" OR S0129054109006437` `8` PRs/`5` issues; `okamoto` `1` PR `#4612`) = all orthogonal.
7. **Web Search (`google_search`, `06:17Z–06:20Z`):** `10+` queries (`"counting forests" cographs polynomial time`, `"forest" "cographs" "Tutte polynomial" "T(2,1)" OR "T(x,1)"`, `"Dagstuhl" "08431" okamoto`, `"Gebauer" "Okamoto" "forests" cographs`, `"number of forests" "cograph"`, `"Tutte polynomial" "cographs" 2007..2026`, `"counting" "acyclic edge subsets" OR "spanning forests" "cographs"`, `"T(x,1)" OR "T(2,1)" "clique-width"`, `"cograph" "Tutte polynomial" "O(n^3)"`, `"unrooted" "spanning forests" "cographs"`, `"forest-join" cograph`): **`0`** resolutions.

## Near Misses Verified Orthogonal

- **Cherkashin–Petrov–Prozorov (`arXiv:2411.06177v2`, 2024+)** & *Tree Enumeration Polynomials on Separable Permutations* (`ECA 2024`): factor the vertex-degree spanning-tree enumerator of the cone $\tilde{G} = G + v_0$, which counts **rooted** spanning forests weighted by $\prod_{C} |C|$ (Matrix-Tree Theorem), NOT unrooted `#Forests(G) = T_G(2, 1)`.
- **Menibus–Uno (*TAMC* 2011 / `arXiv:1806.00791`):** counts maximal matchings, **path matchings (linear forests)**, and paths in $O(n^{f(k)})$ on bounded clique-width; does NOT count arbitrary forests.
- **Gebauer–Gundert–Moser–Okamoto (2011, `arXiv:1109.3390`)** (`We-Solve#324`, `lefttosolve2#4612`): 3-uniform hypergraph rainbow 3-forests (Strausz's conjecture); unrelated to graph forest counting.
- **Wan–Chen (2019, `10.1007/s40305-019-00241-4`):** bounded treewidth, not cographs (unbounded treewidth).
- **Brand–Roth (*CSR* 2017 / `arXiv:1611.01823`):** `#W[1]`-hardness of counting $k$-edge forests parameterized by $k$ on general graphs, not cographs.

## Honest Coverage Gaps (re-check at Gate 3)

- CrossRef API returned `429`; OpenAlex returned `cited_by_count=5` for Gebauer–Okamoto before hitting shared-IP daily quota `429` on `filter=cites:` (and on GHN).
- DBLP API returned `500`/empty HTML (Anubis challenge; not bypassed).
- S2 returned `429` on `Gebauer-Okamoto CATS 2007` (`CorpusId:14276227`) and S2 keyword searches, and `404` on `DagSemProc.08431.3`, `10.1007/11604686_6`, and 5 secondary OC DOIs (`10.1007/978-3-030-61792-9_8`, `10.1007/978-3-031-43380-1_4`, `10.4230/lipics.stacs.2023.11`, `10.1016/j.jcss.2021.04.005`, `10.4230/lipics.icalp.2021.108`).
- `gh api search/code` & `search/issues` hit rate limit on trailing `repo:1337isnot1337/solved-conjectures` & `repo:open-goat/pequalnp-proofs` issue queries (local `1337` snapshot scanned cleanly; `open-goat` `code_search=0`).
- Full PDFs of pre-2013 GHN citers, `2411.06177v2` full TeX, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
