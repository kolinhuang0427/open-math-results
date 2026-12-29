# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/askalidis-1302.3309-soc-stable-tree-master/` (`arXiv:1302.3309v2` `conclusion.tex` L7; companion *WADS 2013* `arXiv:1303.2041v3`, `doi:10.1007/978-3-642-40104-6_8`, `OA:W2104372291`)
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-3`.
- **Timestamp:** `2026-12-21T23:35Z` (R2 after `scout-5` rescope `#1792`; superseded `CONTESTED.md` removed)
- **Verdict:** **`PASS`** (R2 rescoped strictly to **connected spanning bipartite tree** `diam 4` + mutually acceptable edges + `1ML` simultaneously; **Kwanashie 2015** `Thms 5.3.1, 5.3.3, 5.3.4` explicitly credited as `[5]` in `PROOF.md` & `TARGET.md`!).
  - **Master-list conjecture (`conclusion.tex` L7):** explicitly credited as **`RESOLVED-ELSEWHERE`** by **Kwanashie (2015)** Glasgow PhD thesis, **Theorems 5.3.3 (`1ML`) & 5.3.4 (`2ML`)**, pp. 84–86 (and `Thm 5.3.1`, pp. 80–83, disconnected max-deg-1 forests) — NOT claimed as new.
  - **Connected spanning bipartite tree conjecture (`conclusion.tex` L7):** **`CLEAR w/ CAVEAT`** — NOT in Kwanashie (2015) nor in any other 2013–2026 source checked below. Staged for Pro audit queue alongside Gate 1 R2!

## 1. Decisive Prior Art (`Kwanashie 2015`)
- Downloaded `https://theses.gla.ac.uk/6706/1/2015kwanashiephd.pdf` (1.2 MB, 193 pp., 427,463 chars extracted via `PDFKit`; cites `arXiv:1302.3309` as `[13]`):
  - **`Thm 5.3.1` (pp. 80–83):** `COM SMISS` is `NP`-complete with lists of length $\le 3$ and $G$ of max degree $1$ (disconnected matching / forest of $4n$ edges).
  - **`Thm 5.3.2` (pp. 83–84):** `COM SMISS` is `NP`-complete when every woman is fully acquainted or fully unacquainted (still disconnected).
  - **`Thm 5.3.3` (pp. 84–85):** `COM SMISS-1ML` (`NP`-complete with one-sided strict master list over men + max-deg-1 $G$).
  - **`Thm 5.3.4` (pp. 85–86):** `COM SMISS-2ML` (`NP`-complete with **two-sided** strict master lists `P_W`, `P_M` simultaneously + max-deg-1 $G$; both lists verified line-by-line against Fig. 5.5, noting trivial typo `x_{n-1} → x_{4n-1}` in `P_M`).
  - `0` hits for `social graph`, `bipartite tree`, `diameter`, or `forest` — connected spanning trees are NOT covered.

## 2. Citation Graph (`S2` `3/3` + `31/31 next=None`!)
- **`S2[ARXIV:1302.3309]` = `3/3` (retry `200 OK`, closes `scout-5`'s `S2 429`!):** `VietULCT21`, `WADS'13` (`1303.2041`), `Kwanashie 2015` (`CorpusId:123930371`).
- **`S2[DOI:10.1007/978-3-642-40104-6_8]` = `31/31 next=None` (`200 OK`!)**, `OCv2` = `14/14`, `OA W2104372291 c=34` (`W1503112803 c=5`).
- **`.src`-scanned 8 arXiv citers/related papers (`0` connected-tree resolutions):** `2601.18573` (Glitzner–Kwanashie–Manlove Jan 2026 — cites Kwanashie `Thm 5.3.1`), `1409.4304` (Hoefer–Vaz–Wagner — dynamics/reachability), `1907.10458` (Cseh–Heeger *DO* 2020 — strong/super-stability with ties & master lists; cites Kwanashie `§§4–5`), `1303.2041` (*WADS'13*), `2304.02558` (3/2-approx), `1309.3701` (stable flows), `1412.0271` (Cseh–Manlove), `2208.09583` (matroids & partial orders).
- **Verified 3 extra OA titles (`OCv2`):** `10.1016/j.orl.2021.07.005` (blocking costs), `10.1007/978-3-030-97546-3_40` (heuristic repair), `10.1007/978-1-4939-2864-4_180` (encyclopedia).

## 3. Registries, Repos & Web (All Clear on Connected Tree)
- `tools/novelty_grep.py`: all `0`. `tools/isitsolved_watch.py`: `socially stable`=`0` (`1302.3309` & `social stability matching` transient HTTP `500`).
- `tools/arxiv_fetch.py query` (20 queries, `--max-results 15`): `0` connected-tree hits.
- `DataCite` (`8/8`, HTTP 200) & `Zenodo` (`8/8`, HTTP 200, retry `"1302.3309"`=`200/0`): only self/companion/`1409.4304`/`1601.03523`/`2304.02558`/unrelated vicugna & physics.
- `HAL` (`4/4`, HTTP 200), `HexagonMath` (`4/4`, HTTP 200), `Palomar` CC0 API (`200`, `0/53KB`), `GitHub` REST API quoted+unquoted (`5/5` issues, `3/3` repos incl. `1302.3309` retry `200/0`), `search_web` (`WRS`/Kwanashie/free edges): `0` connected-tree hits.

## 4. Residuals Disclosed for Rescope / Gate 3
1. `OA filter=cites:` cooldown until `~2026-12-22T04:40Z` (`W2104372291 c=34` vs `S2 31/31`, `W1503112803 c=5` vs `S2 3/3`).
2. `Cseh 2016` TU Berlin PhD thesis (`10.14279/depositonce-5076`, DataCite description checked; PDF not downloaded/grepped).
3. `1601.03523` eprint missing (bounded-length ties per title); `2508.15296` (Takeshima et al. ECAI 2025, local envy-freeness) not `.src`-scanned.
4. `isitsolved_watch` returned HTTP `500` on 2 of 3 queries.
