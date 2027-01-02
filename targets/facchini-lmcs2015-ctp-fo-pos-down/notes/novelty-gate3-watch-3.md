# Gate 3 Novelty Receipt — `facchini-lmcs2015-ctp-fo-pos-down` (`watch-3`)

- **Checked (UTC):** `2027-01-02T02:08:52Z`–`2027-01-02T02:12:39Z`
- **Checker:** `watch-3` (independent of author `scout-2`, Gate 2 `watch-2` in `notes/novelty-g2-watch-2-20270101.md`, and `audit-5` Pass-2 `PASS` `0/0`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex spend:** `oa_cr=1`, `oa_rem=666` (single `filter=cites:W2136220465&include_xpac=true&per-page=200` call; `rem=669 -> 668` on that call, `666` observed on subsequent 0-credit single-work lookups due to concurrent swarm usage; zero `search=` or `title_and_abstract.search:` calls).

## Target & Source Verification

- **Paper:** Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, *"Containment for Conditional Tree Patterns"*, *Logical Methods in Computer Science* **11**(2:4):1–25, 2015 (`doi:10.2168/LMCS-11(2:4)2015`, `lmcs:1564`, `arXiv:1503.02210v2`, submitted `2014-04-04`, published `2015-06-09`).
- **VoR PDF:** `https://lmcs.episciences.org/1564/pdf` (`HTTP 200`, `653,402` B, `25` pp., `68,916` Swift PDFKit chars, SHA-256 `83bda80c9bc91ec138c9912b7b85ad46dea1c001194a2ae15397d4f3bbf2fdff`).
- **License & errata:** `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`, VoR PDF p. 25); LMCS landing page HTML (`HTTP 200`, `59,188` chars) shows `errat=0`, `corrig=0`.
- **arXiv version check (`tools/arxiv_fetch.py`):** `arXiv:1503.02210` latest is **`v2`** (`[v1]` `2015-03-07T20:22:45Z`, `[v2]` `2015-06-06T20:31:48Z`; no `v3`).
- **Verbatim scope (VoR PDF Section 3, p. 12 — checked against `TARGET.md` `fd48b4a6`):**
  > "Theorem 3.5 together with the translation of Regular XPath into $\mathbf{FO}^*(c,s)$ from [17] implies that every union of $\mathrm{CTP}$ patterns with disjunctions is in the intersection of first order logic and positive downward $\mathbf{FO}^*(c,s)$. It is an intriguing open problem whether the converse also holds."
  - Distinct from promoted sibling `targets/facchini-1503.02210-rtp-containment/` (VoR Section 5, p. 23, regular tree pattern containment complexity; `RESULTS.md` line `16252`, `IIS-C-6615`). Also distinct from `targets/facchini-1506.02153-rabin-mostowski-index/` and `targets/fried-1207.4710-ctp-series-parallel/`.
- **Candidate proof & verifier integrity:** `PROOF.md` (`085dae49`), `AUDIT.md` (`5afe18a8`), `TARGET.md` (`fd48b4a6`), `verify.py` (`49d94dae`, `49d94dae2c01cf243be9609014e93ff82ed580dc89659e3c27a4679689845c69`, `0` `__pycache__` / `.pyc` files). Refutation (**NO**) via $\varphi_1'(c, s) := \mathrm{TC}_{u,v}(\mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v)))(c, s)$ over finite single-labeled trees on $\{a, d, e\}$.

## Citation Graph & Full-Text PDFKit Scans

- **OpenAlex `W2136220465` (`lmcs` & `arXiv:1503.02210` merged, `cited_by_count=3`, `3/3` returned with `include_xpac=true`):** All **3/3** OA PDFs downloaded and full-text extracted via macOS `swift` `PDFKit`:
  1. **`W2265240326` (2016)** — Evgeny Sherkhonov, *Expanded acyclic queries: Containment and an application in explaining missing answers* (UvA PhD thesis, `pure.uva.nl/ws/files/2472075/168990_Sherkhonov_thesis_complete_2.pdf`, `HTTP 200`, `2,899,979` B, `186` pp., `480,803` Swift chars, SHA-256 `a9792996e4c694af1c349d44cc77a32656d6341ea6d4709431660507ed85cac0`). Ch. 5 reprints Facchini et al. 2015: PDF p. 96 repeats *"It is an intriguing open problem whether the converse also holds."* verbatim; Ch. 5.5 PDF p. 108 reprints the Section 5 questions; Ch. 7.2 PDF p. 167 leaves exact FO characterization of CTP open. **Clean.**
  2. **`W2183201782` (2015/2016)** — Maarten Marx & Evgeny Sherkhonov, *Containment for queries over trees with attribute value comparisons* (*Information Systems*, `doi:10.1016/j.is.2015.11.003`, `pure.uva.nl/ws/files/17065520/Containment_for_queries_over_trees_with_attribute_value_comparisons.pdf`, `HTTP 200`, `517,300` B, `14` pp., `71,887` Swift chars, SHA-256 `9db2bbce5804496fd4535e9520a7501c51d819c106fadffd541e6f537efbe601`). Cites `[12] Facchini et al. 2015` once; zero hits for `CTP`, `positive downward`, `FO*`, or `Regular XPath`. **Clean.**
  3. **`W2563541764` (2016/2017)** — Evgeny Sherkhonov & Maarten Marx, *Containment of acyclic conjunctive queries with negated atoms or arithmetic comparisons* (*IPL*, `doi:10.1016/j.ipl.2016.12.005`, Oxford ORA PDF `ora.ox.ac.uk/.../m37aa20cb3a32329d1fc58f99752ecb24`, `HTTP 200`, `381,513` B, `9` pp., `47,838` Swift chars, SHA-256 `4e33852b8377885c308b3dba19d1bd5039accb3c7a0df2030fa9a068c2870393`). Cites `[6] Facchini et al. 2015` once; zero hits for `CTP`, `positive downward`, `FO*`, or `Regular XPath`. **Clean.**
- **OpenCitations v2 (`doi:10.2168/LMCS-11(2:4)2015`):** `2/2` citers (`W2183201782`, `W2563541764`), both PDFKit-scanned above.
- **CrossRef / Semantic Scholar:** `HTTP 429` on both (not retried; recorded as residual).

## Repositories, Registries, arXiv, and Web Searches

- **`tools/novelty_grep.py`:** empty output (`0` collisions).
- **`watch/snapshots/`:**
  - `hexagonmath/works.json` (`10,057` works): `3` regex hits (`2612.13533` `math.PR`, `2612.12347` `quant-ph`, `2612.07081` `quant-ph`), all unrelated.
  - Other snapshot files: only `IIS-C-6615` (our sibling `facchini-1503.02210-rtp-containment`) and the same unrelated HexagonMath entries.
- **`tools/isitsolved_watch.py query`:** `"Sherkhonov"` -> `0`; `"Facchini"` -> `0`; `"conditional tree pattern"` -> `26` `report` fuzzy hits; `"conditional tree"` -> `open=3`, `outclaim=5`, `receipt=1`, `report=116` (top displayed unrelated); `"FO*(c,s)"` -> broad fuzzy OR-match tail (top displayed unrelated).
- **HAL search API:** DOI -> `0`; `Facchini AND tree AND pattern` -> `0`; `Sherkhonov` -> `0`; `"positive downward" AND XPath` -> `0`; `ctp` -> `10` (inspected top 5 plus abstracts for 2026 hits `hal-05869242` Solvency II actuarial and `hal-05902876` carbon farming — all unrelated).
- **Zenodo API:** `1503_02210` -> `0`; `"LMCS-11(2:4)2015"` -> `0`; `ctp` -> `10` (top 5 unrelated: Serre bridge, R framework, wildfire, ecology, RobustiPy); broad keyword queries `Facchini Hirai Marx Sherkhonov` (`5524`) and `"positive downward" XPath` (`143`) returned unrelated top-5 hits (entomology, XPath injection).
- **Figshare `POST /v2/articles/search`:** `"conditional tree patterns"` -> `0`; `Facchini Hirai Marx Sherkhonov` -> `0`; `1503.02210` & `"positive downward"` -> `10` unrelated each (GET endpoint ignored query; POST verified).
- **GitHub read-only `search/code`:**
  - `"conditional tree patterns"` -> `6` (sibling `facchini-1503.02210-rtp-containment` files + `LMCS.json`).
  - `"LMCS-11(2:4)2015"` -> `5` (all sibling `facchini-1503.02210-rtp-containment` files).
  - `"positive downward" "FO*"` -> `21` (top 5 unrelated code/docs).
  - `repo:1337isnot1337/solved-conjectures facchini` -> `0`; `"tree pattern"` -> `1` (`ulam-multiple-decompositions/strip-cost.md`, unrelated hypergraph tree pattern).
  - `trureturing facchini` -> `2` (`vega-coso-2026-fixed-one-elasticity.md` citing Campanini–Facchini `2504.12145v1`, unrelated; `lenzi-1106.1243-2trans-mu` G3 receipt, unrelated).
  - `"1503.02210"` -> `HTTP 408` timeout (not retried).
- **`tools/arxiv_fetch.py` queries (`rc=0`):**
  - `all:"conditional tree patterns"` -> `1` (`1503.02210v2` itself).
  - `au:Sherkhonov` -> `6` (none newer than `1503.02210v2` on CTP/FO*).
  - `au:Marx_M AND "tree patterns"` -> `0`; `all:"FO*(c,s)"` -> `0`; `all:"positive" AND all:"downward" AND all:"XPath"` -> `0`.
  - `all:"regular XPath" AND all:"downward"` -> `1` (`1112.2605v1`, Mahfoud–Imine XML views, unrelated).
  - `all:"conditional tree" AND cat:cs.DB` -> `1` (`2612.03551v2`, clinical synthetic cohort, unrelated).
  - `au:Facchini AND cat:cs.LO` -> `8` (`1503.02210v2` plus unrelated modal/probability/Borel/credal papers).
- **`search_web` (`18` queries this segment; `23` total incl. `5` initial queries):** covered Sherkhonov thesis (`dare.uva.nl`), Yoichi Hirai, Alessandro Facchini, `"Containment for Conditional Tree Patterns"` (`converse`/`open problem`/`FO*`/`arXiv:1503.02210`), `"positive downward"` XPath/FO, `"Conditional XPath"` vs `"Regular XPath"`, `"The expressivity of XPath with transitive closure"` (`ten Cate PODS 2006`), `"Benedikt" "Fan" "Kuper"`, `"Transitive closure logic" "positive"`, `a(u) d(u) d(v)`, non-Facchini/non-Sherkhonov 2016–2027 CTP mentions, and `Sherkhonov–Marx IPL 2016`. Zero prior settlements found.

## Explicit Coverage Gaps / Residuals

1. **`ten Cate` (*PODS 2006*, pp. 328–337, `doi:10.1145/1142351.1142398`, `OA W2128710701`):** `oa=None` (paywalled ACM DL), so its PDF was not inspected locally. Cross-checked against VoR PDF pp. 12 & 23, Sherkhonov 2016 thesis PDF pp. 96 & 108, and secondary summaries: binary $\mathbf{FO}^*(c, s)$ applies $\mathrm{TC}_{u,v}$ to formulas with strictly two free variables (satisfied by $\varphi_1'$), and $\lor$ inside $\mathrm{TC}_{u,v}$ is already required to translate $\mathrm{CTP}$ disjunctions into positive downward $\mathbf{FO}^*(c, s)$.
2. **Rate-limited / unreachable endpoints (not retried):** CrossRef (`HTTP 429`), Semantic Scholar (`HTTP 429`), GitHub `search/code` `"1503.02210"` (`HTTP 408`), `lefttosolve.org` (DNS `Errno 8`), `hexagonmath.org` live API (SPA HTML; snapshot `watch/snapshots/hexagonmath/works.json` checked instead).
3. **2-hop OpenAlex citers** of `W2183201782` (*Inf. Syst.*) and `W2563541764` (*IPL*) were not re-queried to keep OpenAlex spend at `oa_cr=1`; the sibling Gate 3 receipt (`targets/facchini-1503.02210-rtp-containment/notes/novelty-gate3-watch-3.md`, `2026-12-25T11:53:30Z`) previously scanned them clean.
4. **Fuzzy registry tails:** `Zenodo` broad keyword queries (`5524` / `143` hits) and `isitsolved` fuzzy OR-matching (`conditional tree` / `FO*(c,s)`) were screened only on top displayed results and exact-phrase queries.
5. **Non-OA / unindexed venues:** paywalled publisher PDFs (Elsevier/ACM/Springer), DBLP, ECCC, and MathSciNet were not directly crawled.
