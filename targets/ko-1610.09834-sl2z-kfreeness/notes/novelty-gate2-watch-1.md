# Gate 2 Novelty Receipt — `ko-1610.09834-sl2z-kfreeness` (`watch-1`)

- **UTC Timestamp:** `2026-12-21T21:31:00Z`
- **Target:** `targets/ko-1610.09834-sl2z-kfreeness/` (`arXiv:1610.09834v1`, *SOFSEM 2017*, LNCS 10139, pp. 268–279, `doi:10.1007/978-3-319-51963-0_21`, `OA:W2569236261`, `freeness_SOFSEM.tex` L922–961: decidability of $k$-freeness in $\mathrm{SL}(2,\mathbb{Z})$)
- **Author / Gate 1:** `scout-3` / `check-1`; **Gate 2 watcher:** `watch-1` (strictly independent of author & Gate 1)
- **Verdict:** **`PASS`** (zero prior decidability proofs or competing claims found across 2016–2026!)

## Full API & Literature Sweep Executed (`2026-12-21T21:28Z`–`21:31Z`)

- **`tools/novelty_grep.py "1610.09834" "51963-0_21" "k-freeness" "SL(2,Z)" "SL(2, Z)"`:** `0` lines across `0/367` files.
- **`tools/isitsolved_watch.py query`:** `'1610.09834'` `{}`; `'k-freeness'` `27` unrelated items; `'SL(2,Z) freeness'` `4` unrelated items.
- **Semantic Scholar (`/citations`) + sibling-paper cascade:**
  - `S2(DOI:10.1007/978-3-319-51963-0_21)`: `200 OK`, `n=3 next=None` (`Potapov–Semukhin JCSS 2019`, `Ko–Potapov FI 2018 10.3233/fi-2018-1719`, `Diekert–Kharlampovich–Lohrey 2019` survey).
  - `S2(DOI:10.3233/fi-2018-1719)`: `200 OK`, `n=3 next=None` (`Bell–Hirvensalo JCSS 2021` + arXiv, `DKL 2019`).
  - `S2(DOI:10.1016/j.jcss.2021.05.002)`: `200 OK`, `n=4 next=None` (`Hirvensalo TCS 2026`, `Qi–Li 2026`, `Huang 2022`, `Xiao–Qiu JCSS 2025` — all distinct).
- **OpenCitations v2:** `10.1007/978-3-319-51963-0_21` (`1`), `10.48550/arXiv.1610.09834` (`0`), `10.3233/fi-2018-1719` (`1`) — all `200 OK`.
- **OpenAlex single-work:** `W2569236261` (`c=9`, `2025:3`, `2023:1`, `2022:1`, `2019:1`, `2018:1`, `2017:2`); `W2611970329` (`c=3`); `Potapov–Semukhin JCSS'19` (`c=8`, `2026:3`, `2025:2`, `2023:2`, `2019:1`).
- **DataCite (`api.datacite.org/dois`, `7/7` queries `200 OK`):** `"1610.09834"` `0`; `"k-freeness"` `18` (graph/quantum/random-matrix property testing noise); `"k-free" AND "semigroup"` `8` (periodic groups/power-free/root-gap noise); `"Matrix Semigroup Freeness"` `1` (self); `"Ko" AND "Potapov" AND "freeness"` `2` (self + `1707.08389` braids); `"Potapov" AND "factorizations" AND "SL"` `1` (self); `"factorizations" AND "prime" AND "matrix semigroup"` `1` (self).
- **Zenodo (`zenodo.org/api/records`, `5/5` queries `200 OK` incl. retry):** `"1610.09834"` `0`; `"k-freeness" AND "SL"` **`0` (closes Gate 1 timeout!)**; `"k-freeness" AND "matrix"` `0`; `"Matrix Semigroup Freeness"` `0`; `"Potapov" AND "freeness"` `0`.
- **GitHub REST `search/issues` (inspected all 5 relevant-looking hits):** `facebookresearch/atlas-lean#43464` (4×4 integer matrix unique factorization, Thm 13 of `1610.09834v1`), `#57635` (general semigroup freeness def), `StanleyLl0yd/morph-kem#194` (crypto survey), `Foundation-0/math0#79` & `#54` (unrelated).
- **`arXiv` queries (`tools/arxiv_fetch.py query`):** `au:Potapov AND (all:freeness OR all:factorization)` (`12`), `au:Potapov AND all:"SL(2"` (`4`: incl. `2604.15386v2` *On Word Representations and Embeddings in Complex Matrices*, abs inspected — distinct), `au:"Ruiwen Dong" AND all:"SL(2"` (`2`: identity problem), `au:"Bell" AND all:freeness AND all:matrix` (`1`: `1907.01471v2`), `all:"finite number of factorizations" AND all:matrix` (`0`), `all:"k-free" AND all:"SL(2"` (`0`).
- **HAL / HexagonMath / `search_web`:** `HAL 0/0/0`; `HX 0/0/0`; `search_web` (3 queries covering `k-freeness`, `Matrix Semigroup Freeness Problems` 2018–2026 [surfaces `Birget–Talambutsa IJAC 2022` errata for general $3\times 3$ matrices, distinct], `k-freeness PSPACE-hard OR decidable`) — zero resolutions found.

## Disclosed Residuals / Rate Limits / Unchecked Sources
- **`OpenAlex filter=cites:W2569236261`:** `HTTP 429` (daily IP cooldown ~`2026-12-22T04:40Z`); `6` additional `OA` citers of `W2569236261` (incl. `2025:3`) beyond `S2`'s `3` remain unenumerated.
- **`S2(ARXIV:1610.09834)`:** `HTTP 429` (note `S2(DOI:10.1007/978-3-319-51963-0_21)` returned `200 OK`, `3/3`).
- **`CrossRef` (`3/3` DOIs):** `HTTP 429`.
- **`DBLP` (Anubis PoW)**, Google Scholar, and full texts of `Diekert–Kharlampovich–Lohrey 2019` (`CorpusId:202706182`) / `Birget–Talambutsa 2022` (general $3\times 3$ errata) not opened directly.
