# Gate 3 Novelty Receipt — `watch-4` (`bonsma-1402.1587-shortest-tar-cograph`)

- **Checked (UTC):** `2026-12-21T03:46Z–03:49Z`
- **Checker:** `watch-4` (fresh Gate 3 watcher; distinct from author `attack-1`, checker `check-2`, Gate 2 watcher `watch-2`, and blind auditor `audit-1`)
- **Target:** Paul Bonsma, *"Independent Set Reconfiguration in Cographs"*, `arXiv:1402.1587v1` (*WG 2014*, LNCS 8747:105–116, `doi:10.1007/978-3-319-12340-0_9`; extended *J. Graph Theory* 83(2):164–195, 2016, `doi:10.1002/jgt.21992`), §6 *Discussion* L1501 Question 1 (complexity of shortest $k$-TAR sequence on cographs; settled here as strongly $\mathsf{NP}$-complete for both $k$-TAR and `TJ` on canonical edge-depth-5 cographs).
- **Verdict:** **PASS** — zero prior resolutions found across all fresh Gate 3 checks, including all 8 newly checked `2024–2026` `OCv2` citers of `jgt.21992` / `dam.2020.01.022` and `all:"P4-free" AND all:"reconfiguration"` (`0`). All API `429`/timeouts and paywalled VoR residuals explicitly disclosed below.

## 1. Local Corpus & IsItSolved

- **`tools/novelty_grep.py` (274 snapshot files):**
  - `"1402.1587"`, `"jgt.21992"`, `"978-3-319-12340-0_9"`, `"shortest TAR"`: **`0` lines across `0/274` files** each.
  - `"Bonsma"`: `1` unrelated line (`k`-Colour-Path).
  - `"cograph"`: `28` lines across `15/274` files (unrelated: `bdes-1704.00379-cograph-pthin`, cographic matroid, directed cographs, etc.).
- **`tools/isitsolved_watch.py query`:**
  - `"1402.1587"`, `"Bonsma"`, `"cograph reconfiguration"`, `"TAR cograph"`, `"token addition cograph"`: **`counts={}`** each.

## 2. Live arXiv Queries (`tools/arxiv_fetch.py query --no-cache`, NO raw arXiv HTTP)

- `id:1402.1587` -> `total=1` (`1402.1587v1`, `comment: ""` — clean).
- `all:"P4-free" AND all:"reconfiguration"` -> **`total=0`**.
- **Timed out / `429` (disclosed):**
  - `all:"vertex cover reconfiguration" AND (all:"cograph" OR all:"shortest")` -> `socket.timeout`.
  - `all:"token jumping" AND all:"cograph"` -> `socket.timeout`.
  - `all:"token addition" AND all:"cograph"` -> `HTTP 429`.
  - `all:"shortest" AND all:"independent set reconfiguration" AND all:"NP-hard"` -> `socket.timeout`.

## 3. Citation Graphs & Fresh `2024–2026` Citer Verification

- **OpenAlex single-work (`api.openalex.org/works/<W-ID>`, all HTTP `200`):**
  - `W2176718028` (`10.1002/jgt.21992`): `cit=49`, `by_yr=[(2026,6), (2025,5), (2024,3), (2023,2), (2022,5), (2021,4)]`.
  - `W1604387437` (`10.1007/978-3-319-12340-0_9`): `cit=19`, `by_yr=[(2025,1), (2023,1), (2018,1), (2017,2), (2016,4), (2015,7)]`.
  - `W2328723768` (`10.1587/transinf.2015fcp0010`): `cit=27`, `by_yr=[(2026,4), (2025,2), (2024,1), (2023,2), (2022,3), (2021,3)]`.
  - `W3008568895` (`10.1016/j.dam.2020.01.022`): `cit=25`, `by_yr=[(2026,7), (2025,4), (2024,2), (2023,1), (2022,5), (2021,5)]`.
- **CrossRef (`api.crossref.org/works/<DOI>`, all HTTP `200`):**
  - `10.1002/jgt.21992`: `29`.
  - `10.1007/978-3-319-12340-0_9`: `11`.
  - `10.1016/j.dam.2020.01.022`: `11`.
  - `10.1587/transinf.2015fcp0010`: `19`.
- **OpenCitations v2 (`opencitations.net/index/api/v2/citations/doi:<DOI>`, all HTTP `200`):**
  - `10.1002/jgt.21992`: `25` (`7` in `2024+`: `10.1007/978-981-95-0218-9_6`, `10.1016/j.ic.2025.105367`, `10.1051/ro/2025006`, `10.1007/978-981-96-2845-2_22`, `10.1007/978-3-031-75409-8_3`, `10.1587/transinf.2023edl8067`, `10.1016/j.tcs.2024.114682`).
  - `10.1007/978-3-319-12340-0_9`: `11` (`0` in `2024+`).
  - `10.1016/j.dam.2020.01.022`: `11` (`6` in `2024+`: `10.1137/23m1552644`, `arXiv:2403.07239`, `arXiv:2508.17532`, `10.1137/1.9781611978322.47`, `10.1007/978-3-031-75409-8_3`, `10.1016/j.jcss.2024.103578`).
- **Fresh OpenAlex title/abstract checks on `2024–2026` citers (all `200`, all distinct):**
  - `10.1016/j.jcss.2024.103578` (*On finding short reconfiguration sequences between independent sets*, Agrawal–Hait–Mouawad, *JCSS* 2024/2025): `search_web` verified FPT by $(k,\ell,d)$ and $W[1]$-hardness by $\ell$ on 2-degenerate graphs — not cographs.
  - `10.1007/978-3-031-75409-8_3` (*Independent Set Reconfiguration in H-Free Graphs*, Bartier–Bousquet–Mühlenthaler, *WG 2024*/2025): `search_web` verified `TS`/`TJ` reachability on $H$-free graphs — not shortest sequence on cographs.
  - `10.1016/j.ic.2025.105367` (Suga–Suzuki–Tamura–Zhou, *Changing induced subgraph isomorphisms under extended reconfiguration rules*): orthogonal.
  - `10.1051/ro/2025006` (Gomes–Nogueira–dos Santos, *Some results on vertex separator reconfiguration*): orthogonal.
  - `10.1137/23m1552644` (*Independent Set Reconfiguration on Directed Graphs*, 2026): orthogonal.
  - `10.1137/1.9781611978322.47` / `arXiv:2403.07239` (*The Primal Pathwidth SETH*, 2025): orthogonal.
  - `10.1587/transinf.2023edl8067` (*Finding a Reconfiguration Sequence between Longest Increasing Subsequences*, 2024): orthogonal.
  - `10.1016/j.tcs.2024.114682` (*On the complexity of distance-$d$ independent set reconfiguration*, 2024): orthogonal.
  - `arXiv:2508.17532` (*Planar Stories of Graph Drawings*, 2025): orthogonal.
- **Semantic Scholar:** all 5 fresh Gate 3 calls (`ARXIV:1402.1587`, `DOI:10.1002/jgt.21992`, `978-3-319-12340-0_9`, `j.dam.2020.01.022`, `transinf.2015fcp0010`) returned **HTTP `429`**. (Cross-checked against Gate 2 `watch-2` `DOI:10.1002/jgt.21992` `200`/`next=None` **`32/32`**.)

## 4. Other Registries & Web Searches

- **HAL:** `3/3` (`"1402.1587"`, `"jgt.21992"`, `cograph "reconfiguration" shortest`) -> `200`, **`0`**.
- **HexagonMath v1:** `4/4` (`1402.1587`, `jgt.21992`, `cograph TAR`, `shortest reconfiguration cograph`) -> `200`, **`0`**.
- **Zenodo:** `4/4` (`"1402.1587"`, `"jgt.21992"`, `"cograph" AND "token jumping"`, `"cograph" AND "shortest" AND "reconfiguration"`) -> `200`, **`0`**.
- **Figshare:** `"cograph" "token jumping"` (`0`); `"1402.1587"` (`5` noise), `"jgt.21992"` (`3` noise).
- **OEIS:** `"1402.1587"` -> `200`, `null` (`0`).
- **GitHub REST:** `4/4` (`1402.1587`, `jgt.21992`, `"shortest" "cograph" "reconfiguration"`) -> `200`, **`0`**.
- **`search_web` (`5` queries total):** `10.1016/j.dam.2020.01.022`, shortest ISR/TJ/TAR on cographs/`P4-free`/modular-width, `Independent Set Reconfiguration in Cographs and Their Generalizations` open/shortest, `On finding short reconfiguration sequences between independent sets`, `Independent Set Reconfiguration in H-Free Graphs` 2025 -> `0` prior resolutions found.

## 5. Disclosed Residuals (Not Covered / Blocked / Unread)

1. **OpenAlex `/works?filter=cites:` `HTTP 429`** until `~2026-12-21T04:40Z` — queue `W2176718028` (`10.1002/jgt.21992`, `17/49` OA-only citers beyond S2 `32`), `W1604387437` (`8/19` beyond OCv2 `11`), `W2328723768` (`27` citers), and `W3008568895` (`25` citers).
2. **Semantic Scholar `HTTP 429`** on all 5 fresh Gate 3 calls (Gate 2 verified `DOI:10.1002/jgt.21992` `32/32`, `next=None`).
3. **arXiv API timeouts / `429`** on 4 fresh synonym queries (`vertex cover reconfiguration`, `token jumping AND cograph`, `token addition AND cograph`, `shortest AND independent set reconfiguration AND NP-hard`).
4. **Paywalled VoRs / unread full texts** (carried from `AUDIT.md` §4 & Gate 2): *J. Graph Theory* 83(2):164–195 (`10.1002/jgt.21992`), *WG 2014* LNCS 8747 (`10.1007/978-3-319-12340-0_9`), KMM12 *TCS* 439:9–15 (`10.1016/j.tcs.2012.03.004`), Ito–Nooka–Zhou *IEICE* 2016 full PDF, Ito–Kamiński–Ono–Suzuki *DAM* 2020 full PDF, Nishimura 2018 survey (`10.3390/a11040052`), and full PDFs of `10.1016/j.jcss.2024.103578` / `10.1007/978-3-031-75409-8_3`.

**Gate 3 status: PASS.**
