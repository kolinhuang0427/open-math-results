# Gate 3 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/goos-suomela-toc2016.v012a019-eulerian-tour-pls/`
- **Verdict:** **`PASS`** (no prior public resolution found — neither an $O(\log n)$-bit proof nor an $\Omega(\Delta)$ / $\Omega(n)$ / super-logarithmic lower bound — for strong **Eulerian tour** `LCP(r)` or KKP strong `PLS`, Göös–Suomela *ToC* **12**(19) 2016, §8 Open Problem 3, p. 29)
- **Reviewer:** `watch-1` (Gate 3; independent of owner `scout-2`, G1 `check-2` `#5018`, G2 `watch-2` `#5022`, P1/P2 `audit-5` `#5056`/`#5081`)
- **UTC window:** `2026-12-26T21:17:41Z` – `2026-12-26T21:20:25Z` (assignment `#5085`)
- **Paper:** Mika Göös and Jukka Suomela, *Locally Checkable Proofs in Distributed Computing*, *Theory of Computing* **12**(19), 2016, pp. 1–33 (`doi:10.4086/toc.2016.v012a019`, `toc:v012a019`, `CC-BY 3.0`; preliminary *PODC 2011*, pp. 159–168, `doi:10.1145/1993806.1993829`). `arXiv:1104.2583` intentionally NOT queried (confirmed unrelated particle-systems paper in G2).
- **Post-G2 upgrade scope checked:** `COUNTEREXAMPLE.md` covers **both** KKP strong PLS (§3.1, p. 8) **and** arbitrary constant-radius `LCP(r)` (§§2.1–2.2, pp. 5–6, Def. 2.2), proving $\Omega(\Delta/r) = \Omega(n/r^2)$ (hence $\Omega(n)$ for constant $r$) for both undirected and directed Eulerian tours (strong formulation §2.3, p. 7).

## 1. Local Deduplication & VoR Visual Verification
- **Targets / `CONTESTED.md` / `RESULTS.md`:** scanned `3,344` `targets/*/TARGET.md` and `303` `CONTESTED.md` files: `0` siblings/duplicates (`ge-1009.5019-4reg-gadget-signature` is `#ET` counting, unrelated), `cont=[]`, `RESULTS.md` `0` hits, `SELF_CONTESTED=False`.
- **Landing page `https://theoryofcomputing.org/articles/v012a019/`:** `HTTP 200`, `8,591` B, errata regex returned only `['Revised: November 3, 2016']` (`0` errata/corrigenda/retractions).
- **VoR PDF `https://theoryofcomputing.org/articles/v012a019/v012a019.pdf`:** `HTTP 200`, `%PDF-1.5`, `555,008` B, **`33` pp.** (`PDFKit`) strictly matching published `pp. 1–33`, SHA-256 `e9f23f4e355781cb120bd4703709ce59e506862b16d30037178502ed1f9b5892` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` verification:** pp. 1 (masthead `THEORY OF COMPUTING, Volume 12 (19), 2016, pp. 1–33`, `CC-BY`, PODC 2011 note), 7 (§2.3 strong vs. weak PLS definitions), 8 (§3.1 KKP strong PLS definition), and 29 (§8 Open Problem 3 verbatim quote) all match `TARGET.md` word-for-word.

## 2. Citation Graph Deltas vs. Gate 2 & Residual Closure
- **Crossref:** `HTTP 429` on `ToC 2016` and `PODC 2011` (stopped immediately — G2 recorded `refby=15` and `refby=36`, `upd=None`).
- **OpenAlex (single-work; `cites:` skipped due to daily IP `429`):** `ToC 2016` `W2184633425` `cb=131`, `retracted=False` (`Δ=0`); `PODC 2011` `W2065963401` `cb=66`, `retracted=False` (`Δ=0`).
- **OpenCitations v2 (`HTTP 200`):** `ToC 2016` `33` rows / `30` DOIs (`Δ=0`); `PODC 2011` `35` rows / `34` DOIs (`Δ=0`); union = **`64` unique DOIs**.
  - **Closed G2 `10`-DOI mapping residual:** mapped all `53/64` `OCv2` DOIs absent from `S2_ToC16` via `OA` single-work (`HTTP 200`, `0` unresolved), covering `100%` of the `64` `OCv2` DOIs across `2011`–`2026`. None resolves §8 Open Problem 3 (`10.1007/978-3-032-11835-6_14` is Esperet–Zeitoun 2026 *Reductions in Local Certification* [arXiv `2502.01551` scanned in G2]; `10.4230/lipics.disc.2025.18`, `stacs.2024.21`, `disc.2018.25`, `icalp.2022.58`, `s00453-021-00823-w`, `tcs.2025.115091`, `jpdc.2022.04.015` all PDFKit-scanned below).
- **Semantic Scholar (`S2`, `HTTP 200`, full pagination):** `ToC 2016` **`120/120`** (`offset=0`: `100`, `offset=100`: `20`, `next=None`) — **closed G2 tail residual `[100:120]`** and inspected all `33` entries from `2024`–`2026` (plus `5` keyword-filtered matches across all `120`). Zero entries solve Eulerian tour `LCP(r)` / `PLS`. Key new items scanned below: `arXiv:2610.38829`, `arXiv:2603.20831`, `arXiv:2006.11869`, `arXiv:1706.03992`, `arXiv:1902.06803`. (`PODC 2011` known `404` from G2; not re-hit.)
- **zbMATH (`HTTP 200`):** `doi:10.4086/toc.2016.v012a019` → `ZBM 6667585` (`Δ=0`); `zb_podc` `502`, `zb_eul_pls` `404`, `zb_eul_cert` `000` (transient).
- **Closed G2 `4` deferred DOI checks:** `10.1007/s00453-021-00823-w` → `arXiv:2005.05863v1`; `10.1145/3382734.3405715` → `arXiv:1902.06803v2`; `10.1016/j.tcs.2025.115091` → `arXiv:2410.14658v2`; `10.1016/j.jpdc.2022.04.015` → `arXiv:1705.04144v2` — **all 4 downloaded and full-text scanned below (`euler=0` on all 4)**.

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail` (back UP, closed G2/transient residual):**
   - `'eulerian tour'`: `open=2` (`IIS-O-5148`, `IIS-O-5038` cycle decompositions), `outclaim=1` (`IIS-C-4356` Reed's partition conj.) — unrelated.
   - `'proof labeling'`: `doc=1, open=14, outclaim=23, receipt=2, report=649` (top hits: online/good edge/graceful tree labeling, graph alignment receipt) — unrelated.
3. **Local snapshots:** `palomar_177.xml` (`2` hits: Diamonds TSP half-vector & 2d-regularization — unrelated); `formal-math-studies-catalog-2026-12-26.json` (`11` hits: Problem 6.6 avoiding Eulerian circuits, Eulerian triangle reversal — unrelated); `watch/WATCHLIST.md` (`5` hits: `flat-coeulerian-graphs`, `quasi-eulerian`, `RandomEulerianCircuitsConjecture` — unrelated); `1337-solved-conjectures/CONTENTS.md` absent locally (disclosed residual).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `4/4` queries `HTTP 200`, `numFound=0/0/0/0` (`hal-03610006` confirmed *Randomized local network computing: Derandomization beyond LCLs*).
6. **`Zenodo` (`/api/records?q=...`, no trailing slash):** `3/3` queries `HTTP 200`, `total=0/0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `3/3` queries `HTTP 200`, `5/5/0` (all unrelated Sun's conjecture / SEC EDGAR / CFD / trig / food insecurity noise).
8. **`DataCite` (`state=findable,registered,draft`):** `4/4` queries `HTTP 200`, `total=0/0/0/0`.
9. **`HexagonMath`:** live `/api/v1/works?q=` (`locally checkable proof`, `eulerian tour`) `HTTP 200`, `0/0`; snapshot `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2115.json` (`50` works) `0` hits.
10. **`LeftToSolve` (`/api/problems?limit=20&q=`):** `4/4` `HTTP 200`, `20/20/7/0` (all unrelated: graceful tree, cycle decomposition, sync Eulerian automata, `e-frac-matching-local`, `ufa-complement-exponential`, `ppad-in-pls`, `e-volume-randomized-gap`).
11. **`GitHub` search API:** `repos` `HTTP 200`, `total=0`; `issues` `"eulerian tour" "proof labeling"` `0`, `"eulerian" "local certification"` `17` unrelated; `"v012a019"` `2` closed issues (`TauCetiProject/TauCetiRoadmapJobs#40836` & `#42042`, `111,635` B spec for formalizing basic local certification defs — verified **`0` hits for `euler`**!).
12. **`arXiv` API (`HTTP 200`, `0` `429`):** `arx_eul_lcp` (`1`: `1805.05228v1` bioinformatics omnitigs, scanned below), `arx_planar_cert` (`2005.05863v1`), `arx_p5_cert` (`2410.14658v2`), `arx_err_sens` (`1705.04144v2`), `arx_rand_lcl` (`1902.06803v2`).

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, strictly disjoint from G2's `9` PDFs)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) | Hits (`euler` / `op3`*) |
|---|---:|---:|---:|---:|---|---|
| `arx_2005_05863v1.pdf` | 26 | 332,585 | 83,323 | 82,101 | `e17ed3d43a6e8473830e5a2712e34248dda63fef3beb0fb7b3f2575ad66053aa` | `0` / `0` (Planarity *Algorithmica* 2021) |
| `arx_1902_06803v2.pdf` | 27 | 685,953 | 78,431 | 77,031 | `f4bcf225a3bd07d2091851622467f5333044a622347e0b39fdd67df2ba98a23f` | `0` / `3` ("node-edge pairs" in ne-LCLs) |
| `arx_2410_14658v2.pdf` | 10 | 508,134 | 32,464 | 32,126 | `2af295564ee03393837b17b6e6d38551bebdb14adc378f6b085f025e10a6e11b` | `0` / `0` ($P_5$-free *TCS* 2025) |
| `arx_1705_04144v2.pdf` | 33 | 706,959 | 116,394 | 113,721 | `c0669c80134aa0f56847cb7a18dcf2bab078461ef3a492fa24a3233c02a57174` | `0` / `0` (Error-sensitive PLS *JPDC* 2022) |
| `arx_2006_11869.pdf` | 18 | 219,622 | 35,656 | 34,122 | `263bc40e201fa269aae34c110ca29befa1ffa7e549c2d0774480e9daafe5dee0` | `0` / `0` (Planarity constant-time) |
| `arx_1706_03992.pdf` | 19 | 294,442 | 46,621 | 45,724 | `48dea2bf24b3f5b47d5e0d291904015dc51d69791f4fe4c68e10020d5b1605ea` | `0` / `0` (Cycle detection *SPAA* 2017) |
| `arx_1805_05228v1.pdf` | 14 | 712,824 | 41,566 | 41,084 | `01a0283c38e3d3a654e279c423df686839d7814371960f42894bf1bfe78877b2` | `3` / `0` (Bioinformatics de Bruijn omnitigs) |
| `lipics_disc_2025_18.pdf`† | 21 | 861,446 | 71,931 | 70,803 | `f1790461a9d4684cd66a7f8bd37f54150cf20f2835da4c883b344ddf6493fba0` | `0` / `0` (*Complexity Landscape*, DISC 2025) |
| `lipics_stacs_2024_21.pdf` | 18 | 790,726 | 60,155 | 59,382 | `2d4a9b2e64d1ea27fc7293bfed7da792b3ea4798a2a919339e4f0b9e651268fa` | `0` / `0` (Local properties, STACS 2024) |
| `lipics_disc_2018_25.pdf` | 17 | 503,765 | 59,104 | 58,507 | `a96b1b796372482d66953015da8bfe406d15d8722383e8cf65c2f64a6001e409` | `0` / `0` (Local Verification of Global Proofs) |
| `lipics_opodis_2021_21.pdf` | 22 | 807,803 | 74,659 | 72,638 | `7aab6209dd0ea10dd37a684fc937216f16ca6e824e0889c79d6e8526b8e19221` | `0` / `0` (Space-time tradeoffs PLS, OPODIS 2021) |
| `lipics_icalp_2022_58.pdf` | 15 | 768,099 | 49,129 | 48,256 | `c34ea744f6f183cf47fdc637d96c736d49e27a1e9c6b9d9c73385450273d35c2` | `0` / `0` (Minor-closed properties, ICALP 2022) |
| `arx_2610_38829.pdf` | 23 | 474,710 | 73,673 | 72,779 | `9c6df327598324760a46ebf8d7279a621786ba218c57485d6224111b6f97d989` | `0` / `1` (own OP3: $\bmod k$ parity cert.) |
| `arx_2603_20831.pdf` | 30 | 937,035 | 103,796 | 102,733 | `d5596af7dc403a05d0ba6a17139f3194a85da78abbd3dd4efc7664e065cb534f` | `0` / `1` (own OP3: 2-label cycle existence) |

*\*`op3` regex: `open problem\s*3|eulerian\s+tour|edge.pair`. †`lipics_disc_2025_18.pdf` is the published *LIPIcs* VoR of `arXiv:2505.20915` (scanned by `scout-2`), distinct from `watch-2`'s `9` G2 PDFs.*

### Disjoint `PDFKit` Totals (verified in Python)
- **G2-only (`watch-2`, `9` PDFs):** `326` pp. / `8,434,250` pdf B / `1,001,849` UTF-8 B / `980,758` chars
- **G3-new (`watch-1`, `14` PDFs):** `293` pp. / `8,604,103` pdf B / `926,902` UTF-8 B / `911,007` chars
- **Combined disjoint G2+G3 (`23` PDFs):** **`619` pp. / `17,038,353` pdf B / `1,928,751` UTF-8 B / `1,891,765` chars** (`0` resolving hits)

*(Temporary directory `/tmp/gs_g3/` deleted after extraction.)*

## 5. Fresh `search_web` Queries (`10` queries, `0` resolving hits)
1. `"Eulerian" ("proof labeling" OR "proof-labeling" OR "locally checkable proof" OR "local certification") ("Omega(" OR "lower bound" OR "LCP(" OR "linear" OR "O(log n)")`
2. `"10.1007/s00453-021-00823-w" OR "10.1145/3382734.3405715" OR "10.1016/j.tcs.2025.115091" OR "10.1016/j.jpdc.2022.04.015" "Eulerian" OR "proof" OR "certification"`
3. `("Göös" OR "Goos") "Suomela" "Eulerian" OR "Open Problem 3" OR "Omega(Delta)" "locally checkable"`
4. `"proof labeling scheme" ("edge-pairing" OR "edge pairing" OR "transition system" OR "Eulerian" OR "Euler tour")`
5. `"Compact Distributed Certification of Planar Graphs" "Eulerian" OR "tour" OR "Open Problem"`
6. `"Error-Sensitive Proof-Labeling Schemes" OR "subquadratic certification scheme for P5-free" "Eulerian" OR "tour"`
7. `"locally checkable proofs" "communication complexity" OR "disjointness" "Omega(n)" OR "Omega(Delta)" "Eulerian" OR "cycle" OR "tour"`
8. `"local certification" "Hamiltonian" OR "Eulerian" "Omega(n)" OR "Omega(Delta)" OR "linear lower bound"`
9. `("locally checkable proofs" OR "local certification" OR "proof-labeling scheme" OR "proof labeling scheme") "Eulerian tour"`
10. `("Göös" OR "Goos") "Suomela" "v012a019" OR "12(19)" OR "Eulerian tours admit"`

*(None found any $\Omega(\Delta)$ / $\Omega(n)$ / super-logarithmic lower bound or $O(\log n)$-bit proof for certifying an Eulerian tour in `LCP(r)` or strong `PLS`; web literature consistently treats "Eulerian graph" as $\mathrm{LCP}(0)$ even-degree check or uses Eulerian subgraphs as a tool in connectivity certification.)*

## 6. Disclosed Residuals
- `Crossref` `HTTP 429` (stopped immediately; G2 `refby=15`/`36` `upd=None` used as baseline); `OA` `cites:` skipped (daily IP `429`); `zbMATH` `zb_podc` `502`, `zb_eul_pls` `404`, `zb_eul_cert` `000`; `S2` `PODC 2011` `404` (G2).
- `1337-solved-conjectures/CONTENTS.md` absent locally.
- Paywalled non-OA citing papers (Springer/ACM/Elsevier) without arXiv/HAL mirrors, plus `DBLP`/`ECCC`/`hal.science` web UI (Anubis PoW / maintenance), MathSciNet, and Google Scholar.
- `hal-03610006` (*Randomized local network computing: Derandomization beyond LCLs*) confirmed via `HAL` API but PDF sits behind `hal.science` UI (skipped).
