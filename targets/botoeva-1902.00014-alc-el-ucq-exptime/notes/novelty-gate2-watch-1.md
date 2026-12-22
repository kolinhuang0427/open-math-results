# Gate 2 Novelty Verification — `botoeva-1902.00014-alc-el-ucq-exptime` (`watch-1`)

- **Date (UTC):** `2026-12-22T02:16:30Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-3` (R1 fixable `FAIL` `#1930`, R2 pending), **`Gate 2 = watch-1`** (completely independent; distinct from `watch-4` on sibling `1604.04164` Horn-ALC target).
- **Target:** `targets/botoeva-1902.00014-alc-el-ucq-exptime/` — Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, Michael Zakharyaschev, *Query inseparability for $\mathcal{ALC}$ ontologies*, `arXiv:1902.00014v1` (*AIJ* **272**:1–51, July 2019, `doi:10.1016/j.artint.2018.09.003`; journal version of `arXiv:1604.04164v2` / *IJCAI 2016*), `1-introduction.tex` Table 1 (`\label{table:kb}`, L240–250): `ALC` and `EL` KB `UCQ` and `rUCQ` inseparability (`in 2ExpTime` → proved **`EXPTIME`-complete**, plus both one-way entailments & full-sig entailment; full-sig *inseparability* hardness scoped out).
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across any channel. **Closed ALL Gate 2 residuals flagged in `#1929`:** **`S2[ARXIV:1902.00014]` (`16/16 next=None`)**, **`S2[ARXIV:1604.04164]` (`13/13 next=None`)**, **`100%` (`8/8`) of `OCv2[AIJ'19]` citers** (identified the 1 remaining citer as **`arXiv:1911.07229v1`**, *Learning Query Inseparable $\mathcal{ELH}$ Ontologies*), and **`10.1007/978-3-030-30793-6_5`** (Bajraktari, Ortiz, Xiao, *Optimizing Horn-$\mathcal{SHIQ}$ Reasoning for OBDA*, ISWC 2019, `c=2`). Also ran `S2` sibling cascade (`103785` `26/26`, `LICS'19` `12/12`, `JAIR'20` `10/10`), `ZN 5/5`, `Palomar 5/5`, `HX 5/5`, `HAL 4/4`, `GH search 6/6`, `novelty_grep`, `isitsolved_watch`, `1902.00014.src`/`1804.07805.src` grep, and `search_web`.

## Exhaustive Independent Query Log

### 1. Local Corpus, `isitsolved.com`, & Primary-Source Check
- `tools/novelty_grep.py "1902.00014" "1604.04164" "artint.2018.09.003" "inseparability" "rUCQ"` (rc `0`): **`0` lines across `0/394` files**.
- `tools/isitsolved_watch.py query`: `'1902.00014'` → `report:1` (`R(k,k) <= floor(3.115^k)`, unrelated); `'1604.04164'` → `{}`; `'inseparability'` → `report:2` (`iis:2612.01655`, unrelated).
- **Local `.src` scan:** `1902.00014.src` `1-introduction.tex:248` confirms verbatim `UCQ and rUCQ & 2\ExpTime-complete & in 2\ExpTime \\` (older commented line `:234` identical); `1804.07805.src` (*Inseparability and Conservative Extensions Survey*, 2016/18) confirms only $\mathcal{EL}$ *TBox* `ExpTime`-completeness and $\mathcal{ALC}$ KB `2ExpTime` — zero $\mathcal{ALC}$-and-$\mathcal{EL}$ KB `ExpTime` result.

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`200 OK`, closes `S2` residual!):**
  - `ARXIV:1902.00014/citations` → **`16/16 next=None`**: `10.24963/kr.2023/41`, `10.3233/sw-233391`, `2303.04598`/`lmcs-21(4:6)2025` (FOML interpolants), `10.3390/a15060201`, `2202.05689` (existential rules conservative extensions), `10.24963/kr.2021/47` (module notions), `2106.15513`, `2007.02669`, `2007.01610`/`artint.2022.103785` (logical separability), `10.1007/s13218-020-00674-7` (Horn DL OMQ), `2011.09858`/`jair.1.12182` (Horn DLs w/ inverses), `1911.07229` (learning $\mathcal{ELH}$), `10.24963/ijcai.2019/233`, `1904.06919`/`LICS.2019.8785658`, plus 2 untitled entries (`sw-233391` rebuttal + Birkbeck BIROn). **Zero `ALC`-and-`EL` KB `(r)UCQ` `EXPTIME` resolutions.**
  - `ARXIV:1604.04164/citations` → **`13/13 next=None`**: `2011.09858`, `10.1007/978-3-030-19570-0_23` ($\mathcal{ELH}^r$), `1902.00014`, `HernichLPW17/18`, `Gutiérrez-Basulto18`, `JungLM17`, `1611.02453`, `1804.07805`, `PanMJVZ16`, `ChenLM18`, `phd/ethos/Zhao18a` (FAME semantic forgetting — checked via `search_web`, unrelated), 2017 invited talk abstract.
  - **Sibling cascade (`200 OK`):** `DOI:10.1016/j.artint.2022.103785` (**`26/26 next=None`**, incl. 2025–2026 `2612.17234`, `2605.07452`, `2604.26976`, `2602.15821`, `2512.16953`, `2512.08833`, `2509.24583`, `2508.12805`, `2508.08007`, `2508.13176`, `2507.15689`, `2504.20491` — all fitting/learning/interpolation/separability), `DOI:10.1109/LICS.2019.8785658` (**`12/12 next=None`**), `DOI:10.1613/jair.1.12182` (**`10/10 next=None`**).
  - `S2[DOI:10.1016/j.artint.2018.09.003]` → `404` (covered via `ARXIV:1902.00014` + `OCv2`).
- **OpenCitations v2 (`200 OK`):**
  - `10.1016/j.artint.2018.09.003` → **`8/8`** (closes the 1 remaining citer = **`arxiv:1911.07229v1`** — DataCite abstract verified: learning query-inseparable $\mathcal{ELH}$ ontologies; plus **`10.1007/978-3-030-30793-6_5`** verified via OA = Bajraktari, Ortiz, Xiao, *Optimizing Horn-$\mathcal{SHIQ}$ Reasoning for OBDA*, ISWC 2019, `c=2`).
  - `10.1007/978-3-030-30793-6_5` → `1` (`10.1007/s13218-020-00672-9`, *Querying Rich Ontologies*).
  - `10.1016/j.artint.2022.103785` → `9/9`; `10.1613/jair.1.12182` → `2/2` (`2512.08833`, `10.1145/3485447.3511924`).
- **OpenAlex single-work (`200 OK`):** `AIJ'19` (`W2896487083`, `c=22`, **`by_yr={2025: 1, 2023: 2, 2022: 5, 2021: 4, 2020: 4, 2019: 6}`**, **`0` in 2026**), `10.1007/978-3-030-30793-6_5` (`W2980860856`, `c=2`, `2020:1, 2019:1`), `artint.2022.103785` (`c=39`, `2026:12`), `jair.1.12182` (`c=8`, `2026:2`), `sw-233391` (`c=6`, `2026:1`), `LICS'19` (`c=9`). `OA filter=cites:W2896487083` → `HTTP 429` (daily reset ~`2026-12-22T04:40Z`).

### 3. `Zenodo`, `Palomar`, `HexagonMath`, `HAL`, `GitHub`, `DataCite` & Web
- **Zenodo (`5/5` `200 OK`):** all `0` (`"1902.00014"`, `"inseparability" AND "ALC" AND "EL"`, `"inseparability" AND "UCQ" AND "EL"`, `"query inseparability" AND "EXPTIME"`, `"Botoeva" AND "inseparability"`).
- **Palomar CC0 (`5/5` `200 OK`, `totals: 3732`):** `1902.00014`/`botoeva`/`rUCQ`/`query inseparability` (`0`); `inseparability` (`2`: closed $\lambda$-calculus effective inseparability — distinct).
- **HexagonMath (`5/5` `200 OK`, `?q=`):** `1902.00014`/`Botoeva`/`rUCQ`/`query entailment ALC` (`0`); `inseparability` (`1`: `2612.00949v1` Kronecker–Pascal — distinct).
- **HAL (`4/4` `200 OK`):** all `0`.
- **GitHub `search/` (`6/6` `200 OK`, unquoted):** `issues:1902.00014` (`0`), `issues:ALC EL inseparability EXPTIME` (`1`: `atlas-lean#11223`), `issues:Botoeva inseparability` (`6`: `atlas-lean#61522/#28988/#29186/#11223`, `lost-rob0t/prolog-rlm#412/#398` — Prolog RLM framework via `search_web`), `issues:rUCQ inseparability` (`2`: `#29186/#11223`), `repos` (`2` queries, both `0`).
- **DataCite:** `"1902.00014"` (`200/0`) + single-DOI lookups `1911.07229`, `2512.08833`, `2604.26976`, `2612.17234`, `2011.09858`, `2202.05689`, `2508.12805`, `2303.04598` all `200 OK` (abstracts verified); 3 multi-term `DC` search queries timed out (`-1`, cancelled).
- **`search_web` (`4` queries):** `"inseparability" "ALC" "EL" "UCQ" "EXPTIME"`, `"Query inseparability for ALC ontologies" 2024 OR 2025 OR 2026`, `site:lean4human.org OR site:github.com/the-omega-institute`, Zhao 2018 thesis (`phd/ethos/Zhao18a`), `lost-rob0t/prolog-rlm`. Zero prior resolutions found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`OA filter=cites:W2896487083` (`HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z` (`OA` shows `2025: 1, 2026: 0` — likely `2512.08833` or `2303.04598` LMCS 2025).
2. **`GH` issue bodies `#29186/#28988/#61522` (`HTTP 403`):** `GH core` at `5/60` (resets ~`02:39Z`; `scout-3` previously checked they cover undecidability Thms 20/21/22/24/43 only).
3. **`DataCite` 3 multi-term search timeouts** (cancelled after single-DOI lookups succeeded; `scout-3` previously got `DC` `0`).
4. **Paywalled *AIJ* 2019 VoR / `10.1007/978-3-030-30793-6_5` / `10.1007/s13218-020-00674-7` / `DBLP` Anubis PoW** (not bypassed).
