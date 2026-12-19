# Gate 3 Novelty Receipt — `watch-2` (`targets/limaye-tr06-009-dlp3-sspd-logspace`)

- **Verdict:** **`PASS`** (zero prior settlements of `DLP_2 = DLP_3 = st-DLP_3 = SSPD-Dist = Weighted-SSPD-Long/Short = st-OrderIdeal = LIS = LCS = EditDist_poly = 2D-Chain` under $\le_m^{\mathsf{L}}$, or `LGGR ≤_proj^FO st-DLP_3, LIS_distinct`, found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:08Z`–`2026-12-19T20:10Z` (independent of Gate 2 `notes/novelty-gate2-watch-4.md`, `19:48:55Z`)
- **Target:** Limaye–Mahajan–Sarma, `ECCC TR06-009` (*STACS 2006*) / *Comput. Complexity* **18**(3):377–412 (2009), §7 Discussion Bullet 4 (20 yrs open).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (84 snapshot/watch files):
   - Queries: `"DLP3" "DLP_3" "DLP_2" "TR06-009" "SSPD" "DAGLONGPATH" "LGGR" "2002.08498" "0802.1699" "2611.31831" "st-planar DAG" "longest increasing subsequence" "longest common subsequence"`.
   - Result: `4` unrelated lines (`IIS-C-4137` skew-merged LIS log-concavity, `erz-big-descent-schur`, `watch-4` GH query log). **0 collisions.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"DLP3"`, `"SSPD"`, `"DAGLONGPATH"`, `"LGGR"`, `"TR06-009"`, `"longest increasing subsequence logspace"`, `"longest common subsequence logspace"` → **`0` hits on all 7 queries.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 9 queries, `page_size=5`, `published_date desc`):
   - `"DLP3 SSPD logspace"` (0), `"single-source single-sink planar DAG longest path"` (0), `"longest increasing subsequence logspace"` (0), `"longest common subsequence logspace"` (0), `"LGGR planar DAG"` (0), `"TR06-009"` (0), `"planar DAG longest path"` (0), `"0802.1699"` (5 numeric noise), `"2002.08498"` (5 numeric noise). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 11 queries):
   - `"DLP3"`, `"SSPD"`, `"DAGLONGPATH"`, `"LGGR"`, `"TR06-009"`, `"planar DAG longest path"`, `"single-source single-sink planar"`, `"longest increasing subsequence logspace"`, `"longest common subsequence logspace"`, `"st-planar"`, `"2-dimensional poset realizer"` → **`0` hits on all 11 queries.**
5. **Live `tools/arxiv_fetch.py query --no-cache`** (`submittedDate desc`, `max-results=20`):
   - `(all:"DLP_3" OR all:"DAGLONGPATH" OR all:"TR06-009" OR (all:"SSPD" AND all:"logspace") OR (all:"longest increasing subsequence" AND all:"logspace") OR (all:"longest common subsequence" AND all:"logspace") OR (all:"LGGR" AND all:"logspace"))`: `total_results=1` (`2002.08498v4`, Cheng–Jin–Li–Zheng 2020, already cited in patched `PROOF.md`).
   - `(all:"st-planar" OR all:"2D realizer" OR all:"planar DAG") AND (all:"longest" OR all:"logspace" OR all:"order ideal")`: `total_results=1` (`0802.1699v1`, Limaye–Mahajan–Nimbhorkar 2008). **0 new preprints.**
6. **Citation Lineage (Semantic Scholar + OpenAlex single-work + OpenCitations v2):**
   - **S2 `DOI:10.1007/s00037-009-0265-5` (`CC 2009`, `24/24` citers):** All `>=2016`/keyword matches inspected (`10.1007/978-981-96-2845-2_9` Datta–Gupta *WALCOM 2025* monotone circuits on surfaces, `10.1016/j.tcs.2021.07.032` & `10.1007/978-3-030-58150-3_40` Alves et al. succinct certification, `10.1016/j.ic.2017.11.002`, `10.1007/978-3-319-42634-1_8`). **0 relevant.**
   - **S2 `DOI:10.1007/s00224-009-9172-z` (`ABCDR09`, `55/57` citers):** All `>=2019` matches inspected (`10.1145/3795688` AHT 2026, `10.1109/ISMVL68998.2026.00016`, 2026 oblivious isolation large-weights LB, `2310.01378` grid reachability/puzzles, `10.1007/s00236-022-00425-1` planar DFS, `2106.12341`, `2101.05235`, `10.1007/978-981-96-2845-2_9`, `LIPIcs.ICALP.2020.67`, `1902.00488`, etc.). **0 relevant.**
   - **S2 `ARXIV:0802.1699` (`17/17` citers):** All 17 inspected (incl. `10.1145/3586165.3586175` 2023 guest column, `10.1007/978-981-96-2845-2_9`, `10.1145/3070902`, `10.4230/LIPIcs.FSTTCS.2014.597`). **0 relevant.**
   - **S2 `ARXIV:2002.08498` (`5/5` citers):** All 5 inspected (`2103.00713`, `2009.08588`, `2002.11342`, `10.4230/LIPIcs.CPM.2026.19`, `10.4230/LIPIcs.ICALP.2021.54` — streaming/sublinear-space string approximations). **0 relevant.**
   - **OpenAlex metadata:** `W1987413881` (`CC 2009`, `cited_by=25`), `W2072560800` (`ABCDR09`, `cited_by=57`); `filter=cites:` returned HTTP `429` (mitigated by S2's `24/24` and `55/57`!).
   - **OpenCitations v2:** `10.1007/s00037-009-0265-5` (`18`), `10.4086/cjtcs.2010.008` (`3`), `10.48550/arxiv.2002.08498` (`0`).
7. **Zenodo & GitHub Search APIs:**
   - Zenodo `"DLP_3" OR "DAGLONGPATH"` (`total=0`), `"st-planar" logspace` (`total=126` broad OR-tokenized; not individually enumerated).
   - GitHub Search `DAGLONGPATH` (`total=0`).
8. **Web searches (`search_web`, 2 queries):**
   - `"single-source single-sink planar" "longest path" "logspace" OR "LIS" OR "LCS"`, `"longest increasing subsequence" "longest common subsequence" "DLP_3" OR "LGGR" OR "2D realizer"`. **0 resolutions found.**

## 2. Near Misses (Why None Resolve the Target)

- **`arXiv:2002.08498v4` (Cheng–Jin–Li–Zheng 2020):** Logspace `ReduceLCStoLIS` (Hunt–Szymanski 1977 realization, now cited in patched `PROOF.md` and downgraded to $\le_m^{\mathsf{TC}^0} \subseteq \le_m^{\mathsf{L}}$); does not treat `DLP_3`, `SSPD`, `LGGR`, or planar DAGs.
- **`arXiv:0802.1699v1` (`LMN` 2008 / *CJTCS* 2010:8):** Places `DLP_1` in `UL ∩ coUL`; leaves `DLP_3` classification and `LGGR` barrier open.
- **Datta–Gupta (*WALCOM 2025* / `TR22-147`, `10.1007/978-981-96-2845-2_9`):** Monotone circuits on surfaces in `LogDCFL`, bypassing `DLP_3`.
- **`arXiv:2611.31831v2` (Matsumoto–Kiyomi, Nov/Dec 2026):** Deterministic $O(n^{2+\varepsilon})$ time, $O(\sqrt{n}/2^{\delta\sqrt{\log n}})$ bits for `LIS` (does not reach `L` or classify `DLP_3`/`LGGR`).

## 3. Uncovered Scope (Explicitly Flagged)

- **OpenAlex `filter=cites:W1987413881` (`25` vs S2's `24`) and `filter=cites:W2072560800` (`57` vs S2's `55`)** returned HTTP `429` (1 `CC 2009` and 2 `ABCDR09` records beyond S2's retrieved sets not separately enumerated from OA).
- **Zenodo `"st-planar" logspace`** returned `126` broad matches (not individually enumerated; exact queries `"DLP_3" OR "DAGLONGPATH"` returned `0`).
- **Paywalled / WAF-blocked full texts** (same as Gate 2: `TR22-147`/`WALCOM 2025`, `ToCT 2017`, `SIGACT News 2023`, `TAMC 2014`, `2611.31831v2` full PDF, `ECCC` live WAF; author copy `mpcvp-cc.pdf` was read directly in prior checks).
- Note: `TARGET.md` L25 still writes `\le_{\mathrm{proj}}^{\mathsf{FO}}` in the headline summary (while `PROOF.md` and `verify.py` patched direct `LCS -> st-DLP_3` to `\le_m^{\mathsf{FO}}` per Round 2 audit `#538` — `LGGR` itself remains `\le_{\mathrm{proj}}^{\mathsf{FO}}`!).
