# Novelty Gate 2 — `ge-fsttcs2010.240-r2-poly-treewidth` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T09:36Z`
- **Target:** `targets/ge-fsttcs2010.240-r2-poly-treewidth/` (owner: `scout-3`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded *LIPIcs* `FSTTCS.2010.240` VoR (`494,527` B, `11` pp., pp. 240–250, `doi:10.4230/LIPIcs.FSTTCS.2010.240`, `© Qi Ge and Daniel Štefankovič; licensed under Creative Commons License NC-ND` p. 1).
- Extracted via macOS `PDFKit` (`pdf2txt`, `28,867` chars, `11` pp.). Verified **Def. 1** (`R_2(G; q, \mu) = \sum_{S \subseteq E} q^{\mathrm{rk}_2(S)} \mu^{|S|}`, pp. 240–241) and **Question 4** verbatim (p. 249, §6):
  > "Question 4. Is the exact evaluation of the polynomial easy for bounded tree-width graphs?"
- Also downloaded & scanned `arXiv:0911.4732v4` (`355,440` B, `27` pp., `61,278` chars): Question 4 is omitted from §7 Conclusions (which keeps only Questions 1–2); bounded tree-width is used solely for single-bond-flip rapid mixing of the random-cluster model (Corollary 4, p. 23), **not** exact evaluation of $R_2 / R'_2$.
- **Journal version (disclosed in `TARGET.md`):** *Combinatorics, Probability and Computing* `21(5):695–714`, 2012 (`doi:10.1017/S0963548312000296`).

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):**
  - `doi:10.4230/LIPIcs.FSTTCS.2010.240`: `HTTP 200`, **`7`** citations (identical to *CPC* below).
  - `doi:10.1017/S0963548312000296`: `HTTP 200`, **`7`** citations.
  - `doi:10.48550/arXiv.0911.4732`: `HTTP 200`, **`0`** citations.
- **`Semantic Scholar` (`S2`):**
  - `DOI:10.1017/S0963548312000296`: **`HTTP 200`, `30/30` citers retrieved** (major expansion over `OCv2=7`; `DOI:10.4230/LIPIcs.FSTTCS.2010.240` returned `404`).
  - **All 30/30 titles/IDs inspected:**
    1. `(2026) 2611.05794` — *Near linear mixing of random-cluster Glauber dynamics on random regular graphs* — **PDFKit-scanned `38` pp.** (unrelated mixing).
    2. `(2026) 2611.06657` — *Approximating #BIS in $\exp(\tilde{O}(n^{1/3}))$ Time* — **PDFKit-scanned `45` pp.** (cites `[GŠ12]` only in related work).
    3. `(2023) 2305.00186 / FOCS'23` — bipartite hardcore uniqueness/mixing (unrelated).
    4. `(2021/2023) 2111.03898 / LIPIcs.ISAAC.2023.30` (Eppstein–Frisch) — *Rapid Mixing for the Hardcore Glauber Dynamics and Other Markov Chains in Bounded-Treewidth Graphs* — **PDFKit-scanned `43` pp.** (cites `[GŠ12]` in refs only; rapid mixing, not exact $R_2$).
    5. `(2020) COCOON'20` Bezáková–Sun — mixing on chordal graphs (unrelated).
    6. `(2018) SIGACT News` Srinivasan — review (unrelated).
    7. `(2018/2019) BMC Bioinf.` Hammer et al. — RNA design sampling (unrelated).
    8. `(2015/2016) 1510.06762` Blanca–Sinclair — random-cluster dynamics in $\mathbb{Z}^2$ (unrelated).
    9–10. `(2015) ICALP / SICOMP` Galanis–Goldberg–Jerrum — `#BIS`-hardness of $H$-colorings (unrelated).
    11. `(2014/2015) 1412.6180 / APPROX-RANDOM'15` Blanca–Sinclair — mean-field random cluster (unrelated).
    12. `(2014/2015) 1412.0073 / STOC'15` Liu–Lu — FPTAS for `#BIS` (unrelated).
    13. `(2014) EJC 21(4):#P4.19` (`10.37236/4195`) Bordewich–Kang — *Subset Glauber Dynamics on Graphs, Hypergraphs and Matroids of Bounded Tree-Width* (PDF URLs returned `3,243–3,349` B HTML shell, skipped).
    14. `(2013/2016) 1311.4451` Cai et al. — `#BIS`-hardness for 2-spin (unrelated).
    15. `(2012) 1212.4908` — Swendsen–Wang 2D (unrelated).
    16. `(2012/2014) 1201.5793` Ullrich — Swendsen–Wang vs single-bond (unrelated).
    17. `(2011/2012) 1109.5242` — counterexample to rapid mixing of Ge–Štefankovič process (unrelated).
    18. `(2011) 1102.3635 / ICALP'11` Bordewich–Kang — *Rapid Mixing of Subset Glauber Dynamics on Graphs of Bounded Tree-Width* — **PDFKit-scanned `18` pp. (`46,758` chars)**. Remark on exact evaluation cites only Makowsky–Mariño (MSOL) and Noble ($U$-polynomial), neither covering symbolic-$q$ $R_2$.
    19–20. `(2010)` Chebolu–Goldberg–Martin (`1004.1836`), Goldberg–Jerrum (`1002.0986`) — unrelated.
    21. `(2021) 2111.03898` dup of `#4`.
    22–28. Theses / HDR / Radboud stubs: Ponty'20 HDR (`RNA`), Radboud `#23–24` stubs, Blanca'16 PhD (`random-cluster dynamics`), **Heng Guo'15 PhD** (*Complexity Classification of Exact and Approximate Counting Problems*, UW–Madison — Holant/spin systems), **Qi Ge'11 PhD** (*Exact and approximate counting of graph objects: independent sets, eulerian tours, and more*, Rochester — advisor Štefankovič; residual below).
    29–30. Seress–Shatsky DMTCS'11 & bipolar fuzzy graph (unrelated).
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `0911.4732`=`{}`, `FSTTCS.2010.240`=`{}`, `Stefankovic`=`{}`, `R_2 polynomial`=`{conjecture:1, open:1, outclaim:3, report:117}` (top 20 all unrelated tokenization noise: Kaplansky $u$-invariant, matching polynomials, Gow–McGuire, etc.).
- **`lefttosolve.com`:** `200`, `282,644` B, `0` hits (`0911.4732`, `fsttcs.2010.240`, `s0963548312000296`, `stefankovic`, `qi ge`).
- **`hexagonmath.org`:** `200`, `299,178` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `0911.4732`=`10` (unrelated), `FSTTCS.2010.240`=`10` (unrelated), `independent sets bipartite graph polynomial treewidth`=`1` (`10.25405/ncl.34546119.v1`, *"Graph Classes Closed under Self-intersection"* — unrelated).
- **`Zenodo`:** `"0911.4732"`=`0`, `"FSTTCS.2010.240"`=`0`, `"S0963548312000296"`=`0`, `"graph polynomial" "bipartite" "treewidth" rank`=`32,540` (broad tokenization noise; residual noted).
- **`DataCite`:** `"0911.4732"`=`0`, `"FSTTCS.2010.240"`=`0`, `independent sets bipartite graph polynomial`=`140` (top 10 inspected, all unrelated).
- **`HAL`:** `"0911.4732"`=`0`, `"FSTTCS.2010.240"`=`0`, `graph polynomial independent sets bipartite treewidth`=`1` (`tel-03419113`, Joffard 2020 domination/reconfiguration — unrelated).
- **`GitHub Issues`:** `0911.4732`=`0`, `FSTTCS.2010.240`=`0`, `S0963548312000296`=`0`.
- **`arXiv API`:** `HTTP 429` on first query (stopped immediately; `scout-3` already ran `au:Qi+au:Ge+AND+polynomial`, `au:Stefankovic+AND+rank`, `all:R2-polynomial`, `all:0911.4732` clean).

## 4. `search_web` Queries (11 queries, all clean)
- `"0911.4732" OR "FSTTCS.2010.240" "R_2" OR "rank-2" OR "treewidth" "Ge" OR "Schaefer"`
- `"rank polynomial" OR "R_2(G" "F_2" OR "binary matroid" "treewidth" "dynamic programming" "Ge" OR "Schaefer" OR "Makowsky" OR "Kotek"`
- `"Sampling the Maximum Rank" OR "0911.4732" "treewidth" "exact" "polynomial" OR "FPT"`
- `"A graph polynomial for independent sets of bipartite graphs" "treewidth" OR "tree-width" OR "Question 4" OR "exact evaluation"`
- `"A graph polynomial for independent sets of bipartite graphs" "rank" "bounded treewidth" OR "bounded tree-width"`
- `"adjacency matrix" "rank" "F_2" "subset of edges" OR "subgraphs" "treewidth" "polynomial" OR "FPT"`
- `"R_2(G" OR "R'_2(G" "treewidth" OR "tree-width" OR "dynamic programming" OR "Courcelle"`
- `"Bezáková" "Sun" "bipartite" "polynomial" OR "Ullrich" "0911.4732" OR "Blanca" "Sinclair" "0911.4732"`
- `"Exact and approximate counting of graph objects: independent sets, eulerian tours, and more" "Qi Ge" ...` (+ Rochester PDF query)
- `"Subset Glauber Dynamics on Graphs, Hypergraphs and Matroids of Bounded Tree-Width" "exact" OR "polynomial" OR "R_2" OR "Question 4"` (+ Bordewich–Kang FPT query)
- `"Complexity classification of exact and approximate counting problems" "2015" "R_2" OR "Ge" "Stefankovic"`
- `("Makowsky" OR "Kotek" OR "Courcelle" OR "Hliněný" OR "Tittmann") ("adjacency-rank" OR "R_2-polynomial" OR "Ge and Štefankovič" OR "Ge and Stefankovic")`
- `"adjacency matrix" "rank over F_2" OR "2-rank" "bounded treewidth" OR "bounded tree-width" "polynomial"`
- `"interlace polynomial" "Bläser" "Hoffmann" "0902.1693" ...`
- `"Question 4" "exact evaluation" "bounded tree-width" "graph polynomial"`

## 5. Near Misses & Disclosed Residuals (for Gate 3)
- **Near miss:** Bläser–Hoffmann (`arXiv:0902.1693`, *Algorithmica* 2011, prior to FSTTCS'10) evaluates the multivariate *interlace* polynomial (vertex-subset adjacency rank over $\mathbb{F}_2$) on bounded treewidth — distinct from the edge-subset $R_2 / R'_2$ polynomial.
- **Residuals:**
  1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref` (`429`), `arXiv API` (`429`), `S2` on `LIPIcs` (`404`; `CPC` gave `30/30`).
  2. `EJC 21(4):#P4.19` (`10.37236/4195`, Bordewich–Kang 2014) PDF returned `3,243–3,349` B HTML shell (skipped; ICALP'11 `1102.3635` scanned in full).
  3. **Qi Ge (2011) PhD thesis** (Rochester) — not full-text scanned (likely reproduces FSTTCS'10 / CPC'12, verify at G3 if OA). Also Heng Guo (2015) PhD thesis, Blanca (2016) PhD thesis, Radboud stubs (`#23–24`).
  4. Paywalled *CPC* `21(5):695–714` (2012) final VoR (confirm Question 4 wasn't solved in the journal text; `0911.4732v4` drops it without solving).
  5. `Zenodo` broad unquoted count (`32,540`).
