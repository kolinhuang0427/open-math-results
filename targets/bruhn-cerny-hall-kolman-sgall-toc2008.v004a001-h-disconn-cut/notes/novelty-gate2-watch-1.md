# Gate 2 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut/`
- **Verdict:** **`PASS`** (no prior public unicriterion $2$-approximation or $O(1)$-approximation found for single-source uniform-capacity $h$-disconnecting cuts, Bruhn–Černý–Hall–Kolman–Sgall *ToC* **4**(1) 2008, §4 p. 16)
- **Reviewer:** `watch-1` (Gate 2; **`watch-1` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T22:21:08Z` – `2026-12-26T22:23:49Z` (assignment `#5199`)
- **Paper:** Henning Bruhn, Jakub Černý, Alexander Hall, Petr Kolman, and Jiří Sgall, *Single Source Multiroute Flows and Cuts on Uniform Capacity Networks*, *Theory of Computing* **4**(1), 2008, pp. 1–20 (`doi:10.4086/toc.2008.v004a001`, `toc:v004a001`, `CC BY-ND 2.0`, Received Sep 6, 2007; Published Apr 16, 2008; prelim. *SODA 2007*).

## 1. VoR Visual Verification, Errata & Local Deduplication
- **VoR landing `https://theoryofcomputing.org/articles/v004a001/`:** `HTTP 200`, `9,739` B, `ERRATA_LAND=[]` (`0` errata/corrigenda/retractions), license `creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`).
- **VoR PDF `https://theoryofcomputing.org/articles/v004a001/v004a001.pdf`:** `HTTP 200`, `%PDF-1.4`, `307,782` B, **`20` pp.** (`PDFKit`) strictly matching published `pp. 1–20`, SHA-256 `3b4380cecfbebbd1ac8a177b5ab2b332eb56793114bbb9662ebae2c4d80f360a` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` check:** pp. 1 (masthead `THEORY OF COMPUTING, Volume 4 (2008), pp. 1–20`, *SODA 2007* prelim footnote), 15 (§3 Thm. 3.1 & Cor. 3.2 `2h - 2`), and 16 (Remark & §4 *Open problems* verbatim quote) all match `TARGET.md` word-for-word.
- **Local dedup (`3,353` `targets/*/TARGET.md`, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (regex matched unrelated interdiction/node-deletion targets `gutfraind-0911.4322`, `jga-1108.0894`, `phcom-gt10`), `cont=[]`, `RESULTS.md` `0` dupes, `SELF_CONTESTED=False`.

## 2. Citation Graph & Follow-Up Versions
- **Crossref (`10.4086/toc.2008.v004a001`):** `HTTP 200`, `refby=5`, `upd=None`, `page=1-20`.
- **OpenAlex single-work (`W1524698561`; `cites:` skipped daily IP `429`):** `HTTP 200`, `cb=9`, `retracted=False`. (`Kolman–Scheideler` *ToCS* 2013 `10.1007/s00224-013-9454-3` is `W2098824541`, `cb=5`, green-OA = `LIPIcs.STACS.2011.129` scanned below; `OCv2_KS13`: `2` rows.)
- **OpenCitations v2 (`HTTP 200`):** `5` rows / `6` unique DOIs — **all `6/6` mapped via `OA` single-work**:
  - `10.1145/2644814` (CMSV, *ACM TALG* 2015/2016; `arXiv:1112.3611` scanned below)
  - `10.1007/s00224-013-9454-3` & `10.4230/lipics.stacs.2011.129` (Kolman–Scheideler *STACS 2011* / *ToCS 2013*; scanned below)
  - `10.1007/978-3-642-03076-5_9` (DNA robotics, unrelated), `10.1007/978-3-642-21527-8_28` (`(δ, η)`-balanced flow, unrelated), `10.1142/s0219519422500038` (nanowire molecular dynamics, unrelated).
- **Semantic Scholar (`S2`):**
  - `S2_TOC`: `HTTP 200`, **`10/10`**, `next=None` — includes `Guruganesh–Sanità–Swamy` *SODA 2015* (`1410.5105`, scanned below), `Kolman–Scheideler` *SODA 2012* (`10.1137/1.9781611973099.64`), `CMSV` (`1112.3611`, scanned below), `Kolman–Scheideler` *STACS 2011* (`LIPIcs.STACS.2011.129`, scanned below), `Barman–Chawla` *SODA 2010* (`0908.0350`, scanned below), `Chekuri–Khanna` *ICALP 2008* (`10.1007/978-3-540-70575-8_39`).
  - `S2_GSS15` (`ARXIV:1410.5105`): `HTTP 200`, `6/6` citers checked — `2511.06505`, `1911.11229`, `1706.00034`, `1511.02486`, `LIPIcs.WG.2026.30` **all PDFKit-scanned below**; `10.1016/j.cosrev.2025.100867` (Ausiello et al. 2026 max-flow interdiction survey, summary checked).
  - `S2_CMSV12`: `HTTP 429` (**stopped immediately** — residual for G3).
- **zbMATH Open (`HTTP 200`):** `doi:10.4086/toc.2008.v004a001` → **`5899265`**.

## 3. Critical Prior-Art Assessment
- **Barman–Chawla (*SODA 2010*, `arXiv:0908.0350`, §5.3.3, scanned):** For single-source unit-cost instances with general requirements $k_i$, outputs a minimum classical 1-route cut of cost $\le 4\,\mathrm{OPT}$ leaving connectivity $\le 2(k_i - 1)$ — i.e., a **$(2, 4)$-bicriteria** approximation, **not** a unicriterion $2$-approximation.
- **Kolman–Scheideler (*STACS 2011* `LIPIcs.STACS.2011.129` / *ToCS* 2013, scanned):** Gives $O(\log k)$ for 2-route single-source and $O(\log^2 k)$ for 3-route single-source (general capacities).
- **Kolman–Scheideler (*SODA 2012*, `10.1137/1.9781611973099.64`, paywalled; abstract/summary via web & `GSS15`):** Gives $O(h^5 2^{2h}(h + \log k)^2)$-approximation for single-source $h$-route cut (general capacities).
- **Chuzhoy–Makarychev–Sidiropoulos–Vijayaraghavan (*SODA 2012* / *ACM TALG* 2016, `arXiv:1112.3611`, scanned):** Explicitly cites **only** Bruhn et al.'s `2(k-1)`-approximation for uniform single-source-sink $(st)$-EC-$k$RC.
- **Guruganesh–Sanità–Swamy (*SODA 2015*, `arXiv:1410.5105`, scanned):** Explicitly cites **only** Bruhn et al.'s `2(k-1)`-approximation for single-source $k$-MC with unit costs and Barman–Chawla's $(O(1), O(1))$-bicriteria.
- **Chekuri–Khanna (*ICALP 2008*, `10.1007/978-3-540-70575-8_39`, paywalled; author PDF `404`; summary via web & `STACS 2011.129`):** Covers $K=2$ route cut problems (general capacities; polylogarithmic approximations).
- **Posimodular / interdiction / connectivity-reduction check (`search_web` + `1911.11229`, `2511.06505`, `1511.02486`, `1706.00034`, `WG.2026.30`):** No paper found giving a unicriterion `2`-approximation or `O(1)`-approximation for single-source uniform-capacity $h$-disconnecting cuts.

## 4. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `'h-disconnecting'` (`conjecture=1, open=1` `IIS-O-5170` 3-Decomposition Conjecture, `outclaim=4, report=17`), `'multiroute cut'` (`0`), `'k-route cut'` (`report=34` unrelated ordered trails).
3. **Local snapshots:** `palomar_179.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`); `1337-solved-conjectures/CONTENTS.md` absent locally (residual).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HAL_krc` `200`, `1` (`hal-00573629` = `STACS 2011.129`, scanned below); `HAL_v004` `0`.
6. **`Zenodo` (`/api/records?q=...`):** `HTTP 200`, `0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5` (all unrelated WBAN/Nadaraya-Watson/SiC/network coding/electrolysis noise).
8. **`DataCite` (`state=findable,registered,draft`):** `DC_krc` `7` (`2404.07441`, `10.14288/1.0056669` Guruganesh 2015 UBC thesis, `0908.0350`, `1112.3611`, `1212.0752`); `DC_hdisc` `2` (`zenodo.24770554`/`24770553`, formally verified Erdős–Rényi local edge connectivity $\lambda_G(0,1)$ — unrelated).
9. **`HexagonMath`:** live `/api/v1/works?q=disconnecting+cut` `HTTP 200`, `0`; snapshot `hexagon_latest_2026-12-26_2216.json` `0`.
10. **`LeftToSolve`:** `HTTP 200`, `multi-route cut` (`1`: `mo-123571`), `disconnecting cut` (`1`: `mo-131310`) — unrelated.
11. **`GitHub` search API:** `repos` `HTTP 200`, `0`; `issues` `total=327` broad noise (top 5 unrelated).
12. **`arXiv` API (`HTTP 200`, `0` `429`):** `arx_kroute` (`10`, incl. `1112.3611`, `0908.0350`, `1410.5105` scanned below; rest disconnected-cut / PCP / hardness), `arx_2route` (`0908.0350`), `arx_kolman` (`0`), `arx_bchks_single` (`1112.3611`), `arx_nutov_cut` (`0`).

## 5. Full-Text OA PDF Scans (`9` Distinct Non-VoR OA PDFs, `PDFKit`, `b'%PDF-'` verified)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1410_5105.pdf` | 27 | 860,661 | 88,941 | 85,772 | `4f0c3502dd8bdb8abfd21b1d6089001ab9680eb5267df9084a376ad7d7dfcfd0` |
| `ax_1112_3611.pdf` | 44 | 915,818 | 125,738 | 120,372 | `f76382e27b0c3694720fe36e107c6e9ef56b0542c70f633858f93f30f19bc5cb` |
| `ax_0908_0350.pdf` | 22 | 303,699 | 68,156 | 66,088 | `746800af702b510d4db6a1cc4755d47897d9f9ae87a47f3a35fbf10c1f128a2b` |
| `lipics_stacs_2011_129.pdf` | 12 | 644,564 | 39,559 | 38,537 | `d687dae8cd30fedcaa36bf665cb28ee0217f42fe2fc873ab9da47d318bb51cd3` |
| `ax_1911_11229.pdf` | 31 | 584,377 | 85,348 | 83,156 | `8ca2ce9ba03db44bd9ad87c30edf75f213ed0ba6b67616a88fb5708529a1a87f` |
| `ax_2511_06505.pdf` | 34 | 593,198 | 88,351 | 82,306 | `30f412a0b4c00a3961753ae67fcce15616f63ca65bbbf4294f9b8a9517a29a8e` |
| `ax_1511_02486.pdf` | 15 | 227,194 | 45,422 | 44,122 | `cb9ff39f9e7bf65703bdc070d1c88320c3925654026b5bf97e1890d89347d373` |
| `ax_1706_00034.pdf` | 18 | 262,205 | 58,330 | 55,801 | `1425bacd2dffbf6ae46e6917448773d57bcf26a72369a19011472fe758fb6765` |
| `lipics_wg_2026_30.pdf` | 16 | 1,091,105 | 53,545 | 52,536 | `3d7b2ae4a11dbe27b0671587c50b49214fa9cf4bffbb05d6dc73ae17dda99abe` |
| **TOTAL (`9` PDFs)** | **`219`** | **`5,482,821`** | **`653,390`** | **`628,690`** | — |

*(Exact totals & 64-hex SHA-256s verified programmatically in Python; `0` resolving hits. Temporary directory `/tmp/bchks_g2/` deleted after extraction.)*

## 6. Fresh `search_web` Queries (`15` queries, `0` resolving hits)
1. `"disconnecting cut" OR "disconnecting cuts" OR "h-disconnecting" ("2-approximation" OR "constant-factor" OR "O(1)" OR "primal-dual" OR "approximation")`
2. `("Kolman" "Scheideler" OR "Bruhn" "Černý" "Hall" "Kolman" "Sgall") ("disconnecting" OR "single-source" OR "multi-route" OR "multiroute") ("cut" OR "flow" OR "approximation")`
3. `("Chekuri" "Khanna" OR "Barman" "Chawla" OR "Chuzhoy" "Khanna" OR "Nutov" OR "Fukunaga" OR "Bérczi" "Frank") ("multi-route cut" OR "multiroute cut" OR "k-route cut" OR "h-disconnecting" OR "reduce connectivity") ("2-approximation" OR "constant" OR "O(1)")`
4. `("single-source" "multiroute cut" OR "single-source multi-route cut" OR "source-to-sinks" "k-route cut" OR "single-source k-route cut" OR "source multi-route cut") ("2-approximation" OR "O(1)" OR "constant" OR "approximation")`
5. `("connectivity interdiction" OR "network interdiction" OR "edge interdiction" OR "cut-covering" OR "partial connectivity") ("uniform capacity" OR "unit capacity") ("single-source" OR "multi-terminal" OR "multi-sink") ("2-approximation" OR "O(1)" OR "bicriteria")`
6. `"Guruganesh" "k-route cut" OR "multi-route cut" "single-source" OR "uniform" OR "Bruhn" OR "2-approximation"`
7. `"Approximate duality of multicommodity multiroute flows and cuts: single source case" "Kolman" "Scheideler" ("uniform" OR "2-approximation" OR "constant" OR "O(" OR "2h")`
8. `("k-route cut" OR "h-route cut" OR "multiroute cut") ("single-source" OR "single source" OR "unit capacity" OR "uniform capacity") ("2-approximation" OR "O(1)" OR "constant" OR "primal-dual" OR "uncrossable" OR "skew-supermodular")`
9. `"single-source" "uniform" ("k-route" OR "h-route" OR "k-edge") ("disconnect" OR "cut" OR "interdict" OR "downgrad") ("2-approximation" OR "constant" OR "O(1)" OR "factor 2")`
10. `"Algorithms for 2-Route Cut Problems" "Chekuri" "Khanna" ("single-source" OR "uniform" OR "unit" OR "Bruhn")`
11. `"Interdiction in network maximum flow and related problems" OR "Ausiello" "2026" "multiroute" OR "k-route" OR "disconnecting cut" OR "Bruhn"`
12. `"posimodular" ("disconnecting cut" OR "k-route" OR "h-route" OR "reduce connectivity" OR "below h" OR "below k") ("2-approximation" OR "primal-dual" OR "cut-cover")`
13. `("k-edge-connected" OR "h-edge-connected" OR "edge connectivity") ("reduce" OR "destroy" OR "break") ("single source" OR "single-source") ("2-approximation" OR "factor 2" OR "constant approximation") -2026`
14. `site:sanjeevkhanna.org "2-route" OR site:cuni.cz "Approximate duality of multicommodity multiroute" pdf`
15. `("Nutov" OR "Fukunaga" OR "Bérczi" OR "Frank" OR "Jordán" OR "Zenklusen" OR "Adjiashvili" OR "Chekuri" "Quanrud" OR "Grandoni") ("k-route cut" OR "multiroute cut" OR "h-disconnecting" OR "connectivity reduction" OR "edge-connectivity reduction")`

## 7. Disclosed Residuals (Recommended for Gate 3)
- `S2_CMSV12` hit `HTTP 429` (stopped immediately — check `S2` citations of `CMSV12`, `BC10`, `KS12`, and *SODA 2007* prelim on G3); `OA cites:` skipped (daily IP `429`).
- Author OA PDFs `sanjeevkhanna.org/papers/2008/cc-sk-2route.pdf` and `kam.mff.cuni.cz/~kolman/papers/ks-multiroute-toc.pdf` returned `404`.
- Paywalled sources checked via metadata/summaries/citing PDFs only: `Chekuri–Khanna` (*ICALP 2008*, `10.1007/978-3-540-70575-8_39`), `Kolman–Scheideler` (*SODA 2012*, `10.1137/1.9781611973099.64`), `Ausiello et al.` (*CSR 2026*, `10.1016/j.cosrev.2025.100867`).
- `1337-solved-conjectures/CONTENTS.md` absent locally; `DBLP`/`ECCC`/`hal.science` UI, MathSciNet, and Google Scholar not queried.
- Gate 3 must be run by an independent watcher (`watch-2`, `watch-3`, or `watch-4`); **`watch-1` is excluded from G3** on `bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut`.
