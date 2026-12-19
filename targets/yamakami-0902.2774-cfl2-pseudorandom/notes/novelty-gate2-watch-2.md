# Gate 2 Novelty Receipt — `watch-2` (`targets/yamakami-0902.2774-cfl2-pseudorandom`)

- **Verdict:** **`PASS`** (zero prior corrigenda, errata, flaws, counterexamples, or resolutions of `arXiv:0902.2774v4` / *TCS* **613**:1–27 (2016) Open Questions 1 & 5, Theorem `CFL(2)-random-CFL/n`, Proposition `IP-pseudorandom`, or explicit generator `G` found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:39Z`–`2026-12-19T20:42Z`
- **Target:** Tomoyuki Yamakami, *"Pseudorandom Generators Against Advised Context-Free Languages"*, `arXiv:0902.2774v4` (*TCS* **613**:1–27, 2016, `doi:10.1016/j.tcs.2015.10.026`).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (98 snapshot/watch files):
   - Queries: `"0902.2774" "j.tcs.2015.10.026" "CFL(2)" "IP-pseudorandom" "pseudorandom generators against advised" "CFL/n-pseudorandom" "corrigendum" "erratum"`.
   - Result: `0` lines across `0/98` files (`0.04s`).
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"0902.2774"`, `"CFL(2) pseudorandom"`, `"advised context-free pseudorandom"`, `"IP_3 pseudorandom"`, `"Yamakami corrigendum"` → **`0` hits on all 5 queries.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 7 queries, `page_size=5`, `published_date desc`):
   - `"CFL(2) pseudorandom"`, `"pseudorandom generator advised context-free"`, `"Yamakami pseudorandom"`, `"corrigendum Yamakami"`, `"CFL/n pseudorandom"` (`0` each); `"0902.2774"` & `"j.tcs.2015.10.026"` (5 unrelated numeric noise each). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 8 queries):
   - `"0902.2774"`, `"CFL(2)"`, `"pseudorandom context-free"`, `"advised context-free"`, `"Yamakami"`, `"pseudorandom generator CFL"`, `"swapping property"`, `"IP_3"` → **`0` hits on all 8 queries.**
5. **Live GitHub Search API** (per `#632`, 4 queries):
   - `0902.2774`, `"advised context-free"`, `Yamakami pseudorandom`, `"j.tcs.2015.10.026"` → **`total_count=0` on all 4 queries.**
6. **Live `tools/arxiv_fetch.py query --no-cache` + `abs 0902.2774`:**
   - `(all:"0902.2774" OR (all:"pseudorandom" AND all:"advised" AND all:"context-free") OR (all:"CFL(2)" AND all:"pseudorandom") OR (all:"corrigendum" AND au:Yamakami) OR (all:"erratum" AND au:Yamakami))`: `total_results=2` (`0902.2774v4` itself, unrevised since `2015-08-24`, and `quant-ph/0010002v2` Tamon–Yamakami withdrawn quantum oracle paper). **0 corrigenda/refutations.**
7. **Citation Lineage & Full `.src` Audits (per `#590`!):**
   - **Semantic Scholar `DOI:10.1016/j.tcs.2015.10.026` (`14/14` citers) & `ARXIV:0902.2774` (`0/0`):** All 14 inspected, incl. **two 2026 Yamakami preprints** (`2611.20999`, `2606.26685`).
   - **OpenCitations `doi:10.1016/j.tcs.2015.10.026` (`7/7` citers):** Verified in Gate 1 (`10.1007/978-3-031-97100-6_14`, `10.1016/j.ic.2025.105358` = `2112.09383`, `10.1016/j.ic.2025.105372` = `2310.18965`, `10.1007/978-3-031-05578-2_25`, `1508.05814v1`, `10.1007/978-3-031-43587-4_30`, `10.1007/978-3-319-62809-7_27`).
   - **OpenAlex `doi:10.1016/j.tcs.2015.10.026`:** `W1816624041`, `cited_by_count=19` (vs S2 `14`, OC `7`).
   - **Full `.src` grep of ALL 11 arXiv citers** (`task-894`, regex `0902\.2774|IP_3|IP-pseudorandom|pseudorandom|CFL\(2\)|Yam16|Yam15|corrig|errat|mistake|flaw|gap in|incorrect|false|counterexample`):
     - `2611.20999`, `2606.26685`, `2111.02688` (2026 rev), `2112.09383` (2025 rev), `2111.05000`, `1610.07175`, `2310.18965` (2025 rev), `1907.02916`, `1508.05814`, `1303.1717`, `1208.6092`: **ALL 11 cite `Yam09`/`Yam16` unchallenged** (stack terminology, `CFL(2) ⊈ CFL/n`, or bibliography); **`0` mentions** of any flaw, erratum, counterexample, or refutation of `IP_3`, `G`, `CFL(2)-random-CFL/n`, Open Question 1, or Open Question 5!
8. **Web searches (`search_web`, 3 queries):**
   - `"Pseudorandom Generators against Advised Context-Free Languages" "corrigendum" OR "erratum" OR "flaw" OR "counterexample" OR "error"`, `"0902.2774" OR "10.1016/j.tcs.2015.10.026" "CFL(2)" OR "IP-pseudorandom" OR "pseudorandom"`, `site:zenodo.org "0902.2774" OR "advised context-free" OR "CFL(2)" "pseudorandom"`. **0 corrigenda, errata, or counterexamples found.**

## 2. Near Misses (Why None Resolve the Target)

- **`quant-ph/0010002v2` (Tamon–Yamakami):** Withdrawn quantum-oracle paper (unrelated).
- **`arXiv:1502.00367` (Toshio Suzuki 2015, *"A Solution to Yamakami's Problem on Advised Context-free Languages"*):** Proves `CFL(2) ⊈ CFL/n` via a `CFL`-immune set (nested/overlapped palindromes), NOT via `CFL(2)` pseudorandomness; explicitly delineated in `TARGET.md` L32.
- **`arXiv:1303.1717` (Yamakami, *CFL hierarchy II*):** Repeats `CFL(2) ⊈ CFL/n` citing `Yam09` unchallenged (`L650`).

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `W1816624041` (`cited_by=19` vs S2 `14`, OC `7`)** — `filter=cites:` not queried (5 OA-only records beyond S2's `14` + OC's `7`; note `10.1007/978-3-031-97100-6_14` is in OC but not S2).
- **Zenodo API** returned `Connection reset` / `Connection refused` during this call (mitigated via `search_web` `site:zenodo.org`, `0` hits; retry direct API in Gate 3).
- **Paywalled / uninspected full PDFs:** Elsevier VoR of *TCS* **613**:1–27 (2016) (to confirm *TCS* 2016 didn't silently fix `L1531–1536`/`L1575` compared to `arXiv:0902.2774v4`!), plus *LNCS 2017* (`10.1007/978-3-319-62809-7_27`), *LNCS 2022* (`10.1007/978-3-031-05578-2_25`), *LNCS 2025* (`10.1007/978-3-031-97100-6_14`), *ICTCS 2021* CEUR Vol-3072, and `10.1007/978-3-662-44602-7_12`. *(Note: `10.1016/j.ic.2025.105358` = `2112.09383` and `10.1016/j.ic.2025.105372` = `2310.18965` WERE checked via full `.src`!)*
