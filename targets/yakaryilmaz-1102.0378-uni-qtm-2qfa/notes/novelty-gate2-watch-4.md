# Gate 2 Novelty Receipt — `watch-4` (`yakaryilmaz-1102.0378-uni-qtm-2qfa`)

- **Checked (UTC):** `2026-12-21T02:59Z–03:02Z`
- **Checker:** `watch-4` (independent of author `scout-1` and checker `check-3`)
- **Target:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds* (PhD thesis, Boğaziçi Univ.), `arXiv:1102.0378v1` [cs.CC; quant-ph] (2011-02-02), Ch. 2 §2.1.2 Open Problem L1874–1881 (context: companion `arXiv:1007.3624v2` / *I&C* 209(6):873–892, 2011, `doi:10.1016/j.ic.2011.01.008`, L1864–1869): *"Given a QTM (resp., 2QFA) $\mathcal{M}$, does there always exist a uni-QTM (resp., uni-2QFA) $\mathcal{M}'$ such that $f_{\mathcal{M}}(w) = f_{\mathcal{M}'}(w)$ for all $w \in \Sigma^*$?"*
- **Verdict:** **PASS** — zero prior resolutions of `uni-QTM` / `uni-2QFA` exact simulation (with stationary move $\downarrow$) found across all queried local tools, citation graphs, decompressed `.tex` scans of 12 citing/related papers, live arXiv synonym queries, registries, and web searches. Rate-limited and unread residuals explicitly disclosed below for Gate 3.

## 1. Local Corpus, Siblings & IsItSolved

- **Sibling disjointness:** Verified `ls targets/` shows 15 other `yakaryilmaz`/`say-yakaryilmaz` targets (`ldiv-oneway`, `lpal-llt-1bqspace`, `nqfa-head-power`, etc.) — all disjoint from `uni-QTM` / `uni-2QFA`.
- **`tools/novelty_grep.py` (270 snapshot files):**
  - `"1102.0378"`, `"1007.3624"`, `"uni-QTM"`, `"uni-2QFA"`, `"unidirectional QTM"`, `"unidirectional 2QFA"`, `"Yakaryılmaz"`, `"10.1016/j.ic.2011.01.008"`: **`0` lines across `0/270` files** each.
  - `"Margolus"`: `1` unrelated line (Ma'qeli Persian script block CA).
  - `"Yakaryilmaz"`: `5` lines (all our own `open-math-results` claims in `watch/snapshots/isitsolved/claims.md`: `1102.3093`, `1411.7647`, `1309.4767`, `1105.0165`).
- **`tools/isitsolved_watch.py query`:** `"1102.0378"`, `"1007.3624"`, `"uni-QTM"`, `"uni-2QFA"`, `"Yakaryilmaz"`, `"unidirectional quantum"` -> **`counts={}`** each.

## 2. Live arXiv Metadata & Synonym Queries (`tools/arxiv_fetch.py`, NO raw arXiv HTTP)

All 8 queries completed `exit 0`:
- `id:1102.0378` -> `total=1` (`1102.0378v1`, `comment`: *"Bogazici University (Istanbul) PhD thesis, 183 pages"* — clean).
- `id:1007.3624` -> `total=1` (`1007.3624v2`, `comment`: *"A preliminary version of this paper appeared in the Proceedings of the Fourth International Computer..."* — clean).
- `all:"quantum Turing machine" AND all:"unidirectional"` -> `total=0`.
- `all:"two-way quantum finite" AND all:"unidirectional"` -> `total=0`.
- `all:"uni-QTM" OR all:"uni-2QFA"` -> `total=0`.
- `all:"quantum finite automaton" AND all:"Margolus"` -> `total=0`.
- `all:"QTM" AND all:"stationary" AND all:"unitary"` -> `total=0`.
- `all:"2QFA" AND all:"stationary" AND all:"unitary"` -> `total=0`.

## 3. Citation Graphs (`S2`, `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`)

- **Semantic Scholar:**
  - `ARXIV:1102.0378/citations`: HTTP `200`, **`6/6`, `next=None`** (`1507.01988` Ambainis–Yakaryılmaz, `1404.2761` Rashid–Yakaryılmaz, `1102.3093`, `1102.0666`, `1007.3624`, `1011.1201`).
  - `ARXIV:1007.3624/citations` and `DOI:10.1016/j.ic.2011.01.008/citations`: HTTP `429`.
- **OpenAlex single-work (HTTP `200`):**
  - `10.48550/arXiv.1102.0378` (`W1563408502`): `cited_by_count=7`, `counts_by_year=[(2021,1), (2015,1), (2014,1), (2012,1)]`.
  - `10.1016/j.ic.2011.01.008` (`W2164423904`): `cited_by_count=96`, `counts_by_year=[(2026,2), (2025,2), (2022,2), (2021,7), (2020,1), (2019,8), (2018,4), (2017,4), (2016,8), (2015,9), (2014,14), (2013,9), (2012,10)]`.
- **CrossRef (`api.crossref.org`):**
  - `10.1016/j.ic.2011.01.008`: HTTP `200`, `is-referenced-by-count=59`.
  - `2020–2022` `OCv2` journal citers inspected via CrossRef (`200`, all unrelated to `uni-QTM`/`uni-2QFA`): `10.1007/s11128-025-05005-z` (*Classical and quantum Merlin–Arthur automata*, Yakaryılmaz 2025 — preprint `2212.13801` scanned below!), `10.1016/j.jcss.2022.02.002` (Bell), `10.1016/j.ic.2021.104783` (Yamakami), `10.1016/j.ic.2021.104694` (Yamakami), `10.1016/j.jcss.2021.01.006` (Daviaud et al.), `10.1007/978-3-030-87993-8_6` (Khadieva–Yakaryılmaz), `10.1007/978-3-030-93489-7_16` (Yakaryılmaz), `10.23638/dmtcs-22-1-13` (Naumovs–Dimitrijevs–Yakaryılmaz).
- **OpenCitations v2 (`opencitations.net`):**
  - `10.1016/j.ic.2011.01.008`: HTTP `200`, `71` citers (`10` from 2020+, `11` arXiv citers total: `2508.21020`, `1804.09077`, `1602.04732`, `1407.7342`, `1402.3449`, `1309.4767`, `1203.0113`, `1112.2844`, `1102.1199`, `1101.5227`, `1507.01988`).

## 4. Direct `.tex`/`.bbl` Source Scans (14 Papers Decompressed & Scanned)

Regex: `uni-?qtm|uni-?2qfa|unidirect|margolus|householder|stationary.{0,30}(move|head|step)|fixed.{0,20}direction|1102\.0378|BV97|Bernstein.{0,15}Vazirani`:
- **Cached eprint tarballs (12 scanned, `0` hits on `uni-QTM`/`uni-2QFA`/`unidirectional`/`Margolus`/`Householder`):** `1011.1201`, `1102.0666`, `1102.3093` (v1 & v2), `1309.4767`, `1402.3449`, `1404.2761`, `1407.7342`, `1602.04732`, `2508.21020` (*QIP ⊆ AM(2QCFA)*, 2025), `1507.01988` (Ambainis–Yakaryılmaz survey), `1901.07992` (Bhatia–Kumar survey).
- **`arXiv:2212.13801` (*Classical and quantum Merlin–Arthur automata*, Yakaryılmaz, Dec. 2025 *QIP* `10.1007/s11128-025-05005-z`):** freshly extracted via `tools/arxiv_fetch.py`, `0` hits across `arxiv2024-July.{tex,bbl}`.
- **`arXiv:1808.01701` (Molina–Watrous 2019, *Revisiting the simulation of quantum Turing machines by quantum circuits*, *Proc. R. Soc. A*):** freshly extracted via `tools/arxiv_fetch.py` — `6` hits for `stationary` (only noting stationary heads share the causal structure needed for **circuit** simulation; `1` bib hit for `Margolus` as coauthor of Barenco et al.); **`0` hits** on `uni-QTM`, `uni-2QFA`, `unidirectional`, `fixed direction`, `Householder`, `Yakaryılmaz`, `1102.0378`, or `1007.3624`.

## 5. Other Registries & Web Searches

- **HAL:** `5/5` (`"uni-QTM"`, `"uni-2QFA"`, `"1102.0378"`, `"1007.3624"`, `"unidirectional" "QTM"`) -> HTTP `200`, **`0`**.
- **HexagonMath v1:** `5/5` (`1102.0378`, `1007.3624`, `uni-QTM`, `uni-2QFA`, `Yakaryilmaz`) -> HTTP `200`, **`0`**.
- **Zenodo:** `4/4` (`"1102.0378"`, `"1007.3624"`, `"uni-QTM" OR "uni-2QFA"`, `"quantum Turing machine" AND "unidirectional"`) -> HTTP `200`, **`0`**.
- **Figshare:** `"uni-QTM" OR "uni-2QFA"` (`0`); `"1102.0378"` (`5` unrelated noise hits).
- **OEIS:** `"1102.0378"` -> HTTP `200`, `None` (`0`).
- **GitHub REST:** repos `1102.0378` (`0`), `uni-2QFA` (`0`); issues `"uni-QTM" OR "uni-2QFA"` (`0`), `1102.0378` (`1` benchmark FP `lava-sh/crc32c-rs#131`).
- **`search_web` (`8` queries):** checked BV97 / Ozawa–Nishimura (`quant-ph/9811069`) / Molina–Watrous / Yakaryılmaz / `uni-QTM` / `uni-2QFA` / `Margolus` / `Householder` / `isometry` / `stationary` / `10.1016/j.ic.2011.01.008` / `2508.21020` / `1804.09077` -> `0` prior resolutions found.

## 6. Residuals Disclosed for Gate 3

1. **OpenAlex `/works?filter=cites:` `HTTP 429`** until `~2026-12-21T04:40Z` (`W2164423904` has `96` citers incl. `2` in 2026 and `2` in 2025; `W1563408502` has `7` vs `6` on S2 — check the 1 extra citer post-`04:40Z`).
2. **Semantic Scholar `HTTP 429`** on `ARXIV:1007.3624/citations` and `DOI:10.1016/j.ic.2011.01.008/citations`.
3. **Unscanned arXiv citers of `10.1016/j.ic.2011.01.008` (`OCv2`):** `1203.0113`, `1112.2844`, `1102.1199`, `1101.5227` (pre-2013), and `1804.09077` (Daviaud et al. probabilistic automata containment).
4. **Paywalled journal citers (titles checked, full texts unread):** `10.1016/j.ic.2021.104783` & `10.1016/j.ic.2021.104694` (Yamakami), `10.1007/978-3-030-87993-8_6` & `10.1007/978-3-030-93489-7_16` (Yakaryılmaz 2021), plus `61` pre-2020 `OCv2` citers (primarily QFA/automata theory) and `quant-ph/9811069` (Ozawa–Nishimura 2000, predates `1102.0378`). Note for Gate 3: scan `1203.0113`, `1112.2844`, `1102.1199`, `1101.5227` and check Yamakami's 2021–2025 papers + `quant-ph/9811069` / Nishimura–Ozawa (2002/2005) / Arrighi–Nesme–Werner (2011) explicitly for `uni-QTM` / `uni-2QFA`.

**Gate 2 status: PASS.**
