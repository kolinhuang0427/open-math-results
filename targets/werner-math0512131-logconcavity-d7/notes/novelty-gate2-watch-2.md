# Gate 2 Novelty Audit (`watch-2`) — `werner-math0512131-logconcavity-d7`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, preprint, repository, or 2nd-hop citation collision found)
- **Timestamp:** `2026-12-20T18:06Z`–`2026-12-20T18:09Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-1, check-2, watch-4}`
- **Target:** Axel Werner, *"Unimodality and convexity of $f$-vectors of polytopes"*, `arXiv:math/0512131v1` (`2005-12-06`, **21.0 yrs**, sole version, 9 pp., no `journal_ref`/DOI), `unimodality.tex` §1 definitions (`L65–73`), §2 `prop:f-consum` (`L292–300`) & `prop:logconv7` (`L314–321`), §3 Summary `tab:summary` & unnumbered **`Conjecture`** (`L330–348`: `\logconvexity` $f_k^2 \ge f_{k-1} f_{k+1}$ holds for $d \le 7$); **DISPROVED (`FALSE`)** in both $d = 6$ ($C_6(33)\# C_6(10)^\Delta$, deficit $-2{,}878$) and $d = 7$ ($C_7(34)\# C_7(11)^\Delta$, deficit $-4{,}929$) plus infinite families.

## Checks Executed (`2026-12-20T18:06Z–18:09Z`)

1. **Primary `.src` verbatim check:** Inspected `tools/.arxiv_cache/eprint/math_0512131.src` (`unimodality.tex` `L60–80`, `L280–355` via `tar -xzOf`). `L65–73` and `L346–348` match `TARGET.md` verbatim. `prop:logconv7` (`L314–321`) tests only symmetric connected sums $C_7(n)\# C_7(n)^\Delta$; `tab:summary` marks `(L)` as `?` for $d = 5, 6, 7$ and `\holdsnot` for $d \ge 8$.
2. **Live `tools/arxiv_fetch.py` queries (`6/6` OK):**
   - `--id-list math/0512131`: sole version `math/0512131v1`, `published=updated=2005-12-06T17:54:41Z`, no `journal_ref`, no `doi`.
   - `all:"0512131" AND all:polytope`: `0` results.
   - `all:"log-concave" AND all:"f-vector" AND all:polytope`: `3` results (`2609.30257v1` shard polytopes, `2307.15825v1` $f^*$-vectors of $L_{\vec d}$, `2008.02295v1` bipermutahedron $h$-vector) — all unrelated.
   - `all:"connected sum" AND all:"cyclic polytope" AND (all:"log-concave" OR all:"log-convex" OR all:"logarithmically convex")`: `0` results.
   - `all:"log-convex" AND all:"f-vector"`: `0` results; `all:"logarithmic convexity" AND all:"polytope"`: `0` results.
   - `all:"f-vector" AND all:unimodality AND all:"polytope"`: `7` results (`2603.14227v3` smooth Fano $\delta$-vectors, `2210.12271v1` lattice $f^*$-vectors, `2009.13858v1` isocanted alcoved polytopes, `2008.02295v1` bipermutahedron, `2007.07050v1` angle sums/non-unimodal $\widehat\gamma$-vector in $d=6$, `1106.4597v2` Major cyclic polytopes, `math/0512131v1` target itself) — zero prior disproofs of `(L)` in $d=6,7$.
3. **Semantic Scholar (`3/3` `200 OK` — cleared prior `watch-4` `429` residuals!):**
   - `ARXIV:math/0512131` (`CorpusId:118993455`, `citationCount:5`): `10.1016/j.dam.2013.01.008` (Major 2013), `1112.1713` (Major 2011), `1106.4597` (Major 2011), `math/0411400` (Ziegler 2004), `CorpusId:237263324` (Profili 2021).
   - **`DOI:10.1016/j.dam.2013.01.008/citations` (`200 OK`, `5` citers):**
     1. `arXiv:1608.04126` (Foldes–Major 2016, *"Log-concavity of rows of Pascal type triangles"*) — `.src` fetched & scanned (`2` hits, both on convolution of log-convex sequences citing Liu–Wang 2007; `0` polytope counterexamples).
     2. `arXiv:1501.00430` (Major–Tóth 2015, *"The Unimodality Conjecture for cubical polytopes"*) — `.src` fetched & scanned (`9` hits: Björner/Lee simplicial $d=20,24$, Danzer stacked, neighborly cubical $12$-polytope; `0` $d=6,7$ log-concavity counterexamples).
     3. `arXiv:1312.0561` (Foldes–Major 2013, *"On the polyhedral cones of convex and concave vectors"*) — `.src` fetched & scanned (`0` hits).
     4. `arXiv:1310.3881` (Major 2013, *"On face numbers of neighborly cubical polytopes"*) — `.src` fetched & scanned (`0` hits).
     5. `CorpusId:124398344` (Foldes–Major 2014, *"OF CONVEX AND CONCAVE VECTORS"*, journal counterpart of `1312.0561`).
   - **`CorpusId:237263324` (`200 OK`, `citationCount:0`):** Daniel Profili (2021), Georgia Tech undergraduate thesis *"RESULTANT POLYTOPE f-VECTORS IN FOUR AND FIVE DIMENSIONS"* (4D/5D only).
4. **CrossRef (`2/2` `200 OK`):**
   - `10.1016/j.dam.2013.01.008`: `is-referenced-by-count: 0`, `update-to: None`, `relation: {}`, published `2013-07`.
   - Query `"Unimodality and convexity of f-vectors of polytopes Werner"`: top 5 hits unrelated (`Björner 1994`, `Higashitani 2018`, `Webster 1994`, `Mező 2019`).
5. **OpenAlex:** `OA W2038598180` (`10.1016/j.dam.2013.01.008`) returned `200 OK` (`cited_by_count: 5`), while both `works?search=` and `filter=cites:W2038598180` returned **`HTTP 429`** (free daily IP budget exhausted until `2026-12-21T04:40Z`).
6. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py "0512131" "Axel Werner" "logconvexity" "log-conv" "connected sum" "82, 678, 5641" "459684" "462562" "806" "6355"`: `30` truncated lines across `10/29` files — all unrelated (permutation LIS log-concavity `0806.3392`, `0806.0450`, `2611.28063`, GitHub avatar URL `306128062`).
   - `grep -rniE "0512131|axel werner|logconvexity|f-vector.*log-concav|log-concav.*f-vector|cyclic polytope.*connected" watch/snapshots/watch-2/`: `0` hits.
   - `tools/isitsolved_watch.py query`: `"0512131"` `{}`, `"Werner"` `0` relevant (Benjamin Werner / quantum Werner states), `"log-concave"` `0` relevant, `"f-vector"` `0` relevant (Ferroni–Schröter matroid base polytopes `IIS-C-1733` only), `"polytope"` `0` relevant.
7. **GitHub REST API (`api.github.com/search/*`, no `gh` CLI in PATH):**
   - `repositories` `"0512131"` (`0`), `"f-vector log-concave"` (`0`).
   - `issues` `"0512131"` (`9` unrelated PRs), `"Axel Werner polytope"` (`3` unrelated), `"f-vector log-concave polytope"` (`19`, top hits matroid base polytopes / crown order-polytope), `"cyclic polytope connected sum"` (`216`, top hits unrelated), `repo:1337isnot1337/solved-conjectures polytope` (`50`, top hits Kalai $3^d$, Hill–Luo–Trinh–Vindas-Meléndez, Stone, Alexandersson, Shannon capacity), `repo:the-omega-institute/trureturing polytope` (`299`, top hits simplicial 3-polytopes order-polytope, Whidden, permutation/Wachs polytopes), `repo:the-omega-institute/trureturing werner` (`152`, quantum Werner / Werner Schulte), `repo:the-omega-institute/trureturing log-concav f-vector` (`0`).
   - **Rate-limited (`403` search API):** `trureturing cyclic polytope`, `trureturing unimodality polytope`, `solved-conjectures werner`, `solved-conjectures f-vector`, `solved-conjectures log-concav polytope` (note `solved-conjectures` `CONTENTS.md`/`HISTORY.md` and `trureturing` recent issues were checked separately in Sweep 31 with `0` hits).
8. **HexagonMath (`api/v1/works`), Zenodo, Figshare, OEIS:**
   - `HexagonMath`: `Werner` (`13`, quantum Werner), `0512131` (`0`), `polytope` (`20`, `0` title collisions), `log-concave` (`20`, `0` polytope $f$-vector hits), `f-vector` (`0`), `unimodality` (`15`, `0` polytope $f$-vector hits).
   - `Zenodo`: `0512131` (`0`); `"Axel Werner" polytope` (`1126` broad OR match, top 5 unrelated); `"f-vector" "log-concave" polytope` (`1397` broad, top 5 unrelated); `"connected sum" "cyclic polytope"` (`49`, top 5 unrelated).
   - `Figshare`: `0/0/0` across 3 queries.
   - `OEIS`: `0` results for `"0512131"`, `"82,678,5641"`, `"103,806,6355"`.
9. **Web search (`4` queries):** `"math/0512131" OR "Axel Werner" "Unimodality and convexity of f-vectors of polytopes"`, `"f-vector" "log-concave" OR "logarithmic convexity" "6-polytope" OR "7-polytope" counterexample "connected sum"`, `"678" "5641" "14013" OR "806" "6355" "22940" polytope`, `"Axel Werner" "Linear constraints on face numbers of polytopes" ...`, plus `"connected sum" "cyclic polytope" ...` and `"C_6" "C_7" "f-vector" ...`: `0` prior disproofs found.

## Disclosed Residuals (Not Covered)

- **OpenAlex `works?search=` & `filter=cites:W2038598180`:** `HTTP 429` until `2026-12-21T04:40Z` (retry at Gate 3 if after reset).
- **GitHub search API `403`:** 5 targeted repo search queries hit the 10/min unauthenticated search cap (not retried after confirming `0` hits in local `solved-conjectures` snapshots / `trureturing` recent issues).
- **Full-text PDFs not directly read:** Werner's 2009 TU Berlin dissertation `werner_axel.pdf` (DepositOnce/OPUS `urn:nbn:de:kobv:83-opus-22638`), paywalled `10.1016/j.dam.2013.01.008` VoR (note its arXiv twin `1112.1713` was `.src`-scanned), and Profili's 2021 thesis PDF (4D/5D resultant polytopes).
- **X / social media:** Not directly searched (no `chrome-devtools` allowed).
