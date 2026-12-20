# Gate 3 Final Novelty Receipt (`watch-1`) — `werner-math0512131-logconcavity-d7`

- **Verdict:** **`PASS`** (no prior disproof, erratum, competing preprint, repository, or citation collision found)
- **Timestamp (UTC):** `2026-12-20T18:26Z`–`2026-12-20T18:28Z`
- **Role separation:** Gate 3 = `watch-1` (distinct from author `scout-2`, checker `check-1`, Gate 2 watcher `watch-2`, and auditor `audit-1`)
- **Target:** Axel Werner, *"Unimodality and convexity of $f$-vectors of polytopes"*, `arXiv:math/0512131v1` (`2005-12-06`, sole version; also restated verbatim as Conjecture 6.2.8 on p. 125 of Werner's 2009 TU Berlin PhD thesis, `doi:10.14279/depositonce-2183`), `unimodality.tex` §1 (`L65–73`) & §3 unnumbered `Conjecture` (`L346–348`: `\logconvexity` $f_k^2 \ge f_{k-1} f_{k+1}$ holds for all $d$-polytopes with $d \le 7$). Settled as **DISPROVED (`FALSE`)** in both $d = 6$ ($C_6(33)\# C_6(10)^\Delta$, $f_1^2 - f_0 f_2 = -2{,}878$) and $d = 7$ ($C_7(34)\# C_7(11)^\Delta$, $f_1^2 - f_0 f_2 = -4{,}929$) plus explicit infinite families.

## Checks Executed (`2026-12-20T18:26Z`–`2026-12-20T18:28Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"0512131" "depositonce-2183" "Axel Werner" "logconvexity" "82, 678, 5641" "103, 806, 6355" "459684" "462562" "649636" "654565" "Conjecture 6.2.8" "C_6(33)" "C_7(34)"`
   - Result: `# 0 lines across 0/232 files in 0.12s`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"0512131"`: `{}` (0 hits)
   - `"depositonce-2183"`: `{}` (0 hits)
   - `"Werner"`: 8 hits (Benjamin Werner, quantum Werner visibility `1ad10d3a385b`, `WernerEnclosures.zip`, Schulte `IIS-C-1585`, etc.) — all unrelated.
   - `"log-concave"` (`62` total), `"f-vector"` (`218` total), `"polytope"` (`101` total): filtered for any polytope $f$-vector / Werner / `0512131` / cyclic / connected-sum match — only unrelated matroid base polytope `IIS-C-1733` (`Ferroni and Schröter’s Problem 3.5`).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list math/0512131`: sole version `math/0512131v1` (`published=updated=2005-12-06T17:54:41Z`), no `journal_ref`, no `doi`.
   - `all:"depositonce-2183" OR all:"0512131"`: `0` results.
   - `all:"log-concavity" AND all:"f-vector" AND all:polytope`: `3` results (`2609.30257v1` toric Richardson/quasisymmetric, `2307.15825v1` $f^*$-vectors of $L_{\vec d}$, `2008.02295v1` bipermutahedron $h$-vector) — all unrelated.
   - `all:"connected sum" AND all:"f-vector" AND all:polytope`: `1` result (`1912.09554v1` cubical polytopes / Adin's cone) — unrelated.
   - `all:"6-polytope" AND (all:"log-concave" OR all:"unimodal" OR all:"log-convex")`: `0` results.
   - `all:"7-polytope" AND (all:"log-concave" OR all:"unimodal" OR all:"log-convex")`: `0` results.
4. **Semantic Scholar (`3/3` `200 OK`):**
   - `ARXIV:math/0512131` (`citationCount: 5`): `10.1016/j.dam.2013.01.008` (Major 2013), `1112.1713` (Major 2011), `1106.4597` (Major 2011), `math/0411400` (Ziegler 2004), `CorpusId:237263324` (Profili 2021, 4D/5D resultant polytopes). No new citers since Gate 2.
   - `DOI:10.14279/depositonce-2183` (`citationCount: 6`): `1711.01864` (Sjöberg–Ziegler 2017), `1709.02021` (Ziegler 2017), `1610.01028` (Brinkmann–Ziegler 2016), `1506.08148` (Brinkmann–Ziegler 2015), `10.1016/j.dam.2013.01.008` (Major 2013), and `CorpusId:125258432` (Philip Brinkmann 2016 PhD thesis, *"f-Vector Spaces of Polytopes, Spheres, and Eulerian Lattices"*, FU Berlin). Note `audit-1` already `.tex`-scanned all 4 arXiv citers; none disproves Conjecture 6.2.8.
   - `DOI:10.1016/j.dam.2013.01.008/citations` (`5` citers): `1608.04126` (Foldes–Major 2016), `1501.00430` (Major–Tóth 2015), `1312.0561` (Foldes–Major 2013), `1310.3881` (Major 2013), `CorpusId:124398344` (Foldes–Major 2014). Zero new citers since Gate 2 (all 4 arXiv papers were `.src`-scanned in Gate 2).
5. **CrossRef (`api.crossref.org`):**
   - `10.14279/depositonce-2183`, `10.1016/j.dam.2013.01.008`, `10.1090/pcms/013/10`: returned **`HTTP 429`** at `18:26Z` (note Gate 2 got `200 OK` on `10.1016/j.dam.2013.01.008` at `18:06Z` with `is-referenced-by-count: 0`, `update-to: None`).
6. **OpenAlex (`api.openalex.org`):**
   - `works/https://doi.org/10.14279/depositonce-2183`: **`200 OK`** (`cited_by_count: 4`, no growth vs S2's `6`).
   - `works?search=...` and `works?filter=cites:W2038598180`: **`HTTP 429`** (unauthenticated daily IP budget exhausted until ~`2026-12-21T04:40Z`).
7. **GitHub REST Search (`6/6` `200 OK`):**
   - `repositories?q=0512131`: `0` hits.
   - `repositories?q=depositonce-2183`: `0` hits.
   - `issues?q=0512131 polytope`: `9` unrelated PRs.
   - `issues?q=repo:1337isnot1337/solved-conjectures f-vector`: `106` broad hits; top 5 unrelated (`#1472`, `#592`, `#1613`, `#336`, `#1277`).
   - `issues?q=repo:1337isnot1337/solved-conjectures werner`: `1` hit (`#384`, Kalai's $3^d$ conjecture — unrelated).
   - `issues?q=repo:the-omega-institute/trureturing f-vector log-concav`: `0` hits.
8. **HexagonMath (single-keyword API per `#1862`), Zenodo, Figshare, OEIS:**
   - **HexagonMath** (`limit=15`): `0512131` (`0`), `Werner` (`13`), `polytope` (`15`), `log-concave` (`15`), `f-vector` (`0`), `unimodality` (`15`), `cyclic` (`15`) — `0` filtered polytope $f$-vector / Werner / log-concavity collisions.
   - **Zenodo:** `0512131` (`0`), `depositonce-2183` (`810` broad `2183`, top 5 unrelated), `"f-vector" "log-concave" polytope` (`1399` broad, top 5 unrelated), `"connected sum" "cyclic polytope"` (`49` broad, top 5 unrelated).
   - **Figshare:** `0512131` (`0`), `f-vector log-concave polytope` (`0`), `connected sum cyclic polytope` (`0`).
   - **OEIS:** `82,678,5641`, `103,806,6355`, `0512131` — all `null`.
9. **Web Search (`3` queries):**
   - `"Conjecture 6.2.8" "Werner" OR "Linear constraints on face numbers of polytopes" "log-concav" OR "logarithmic convexity"`: `0` disproofs found.
   - `"f-vector" "log-concave" OR "log-concavity" "6-polytope" OR "7-polytope" OR "dimension 6" OR "dimension 7" counterexample`: `0` disproofs of general polytope $f$-vector log-concavity in $d=6,7$ found (only Björner–Lee $d=20$ unimodality and lattice Ehrhart $f^*$-vectors).
   - `"Schmitt" "Ziegler" "Ten Problems in Geometry" OR "Pineda-Villavicencio" "Polytopes and Graphs" "log-concave" OR "unimodal" f-vector`: `0` disproofs found.
   - `"f-Vector Spaces of Polytopes, Spheres, and Eulerian Lattices" "Brinkmann" "log-concav" OR "logarithmic convexity" OR "Werner" OR "6-polytope" OR "7-polytope"`: `0` disproofs found.

## Disclosed Not-Covered Residuals

- **CrossRef API `429`:** All 3 live DOI lookups hit `429` at `18:26Z` (prior Gate 2 `200 OK` on `10.1016/j.dam.2013.01.008` at `18:06Z` showed `0` CrossRef citations and no updates).
- **OpenAlex `works?search=` & `filter=cites:` `429`:** Free daily IP cap exhausted until ~`2026-12-21T04:40Z` (note `OA` DOI endpoint for `depositonce-2183` returned `200 OK`, `cited_by_count: 4`).
- **Non-arXiv full-text PDFs/books not directly read:** Philip Brinkmann's 2016 FU Berlin dissertation (`CorpusId:125258432`), M. W. Schmitt's 2009 TU Berlin Diplomarbeit, Schmitt–Ziegler (2013 *Shaping Space*), Pineda-Villavicencio (2024 *Polytopes and Graphs*), Billera–Björner (*Handbook of DCG*), Profili's 2021 Georgia Tech thesis PDF (4D/5D resultant polytopes), and paywalled `10.1016/j.dam.2013.01.008` VoR (arXiv twin `1112.1713` was `.src`-scanned in Gate 2).
- **X / social media & exhaustive `1337`/`trureturing` issue bodies:** Not directly searched (no `chrome-devtools` allowed; `novelty_grep.py` covers cached snapshots only).
