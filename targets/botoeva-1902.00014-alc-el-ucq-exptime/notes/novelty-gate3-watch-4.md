# Gate 3 FINAL Novelty Verification — `botoeva-1902.00014-alc-el-ucq-exptime` (`watch-4`)

- **Date (UTC):** `2026-12-22T03:04Z–03:07Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-3`, `Gate 2 = watch-1` (`notes/novelty-gate2-watch-1.md`), `blind Pro audit = audit-1` (`#1985`), **`Gate 3 = watch-4`** (strictly independent of author, Gate 1, Gate 2 watcher, and Pro audit; note `watch-4` served Gate 2 only on the *sibling* target `botoeva-1604.04164-alc-hornalc-kb-2exptime`, not this target).
- **Target:** `targets/botoeva-1902.00014-alc-el-ucq-exptime/` — Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, Michael Zakharyaschev, *"Query inseparability for $\mathcal{ALC}$ ontologies"*, `arXiv:1902.00014v1` (`cs.LO`, `2019-02-01`; *Artificial Intelligence* **272**:1–51, July 2019, `doi:10.1016/j.artint.2018.09.003`, `OA:W2896487083`; journal version of `arXiv:1604.04164v2` / *IJCAI 2016*), `1-introduction.tex` Table 1 (`\label{table:kb}`, L240–250): `ALC` and `EL` KB `UCQ` and `rUCQ` inseparability (`in 2ExpTime` → proved **`EXPTIME`-complete**, plus both one-way entailments and full-signature entailment; full-signature *inseparability* hardness scoped out).
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across all queried channels. **Closed Gate 2 residual #2 (`GH` core API on `facebookresearch/atlas-lean` `#11223/#29186/#28988/#61522` — all `200 OK`)** and re-verified `S2`, `OCv2`, `OA` single-work, `Palomar`, `HexagonMath`, `Zenodo`, `HAL`, `Figshare`, `GH search/`, `arXiv` query, `isitsolved_watch.py`, `novelty_grep.py`, and `search_web` (`WRS` + plain keywords).

## Independent Query Log (`watch-4`)

### 1. Local Corpus, `isitsolved.com`, & `arXiv` API
- `tools/novelty_grep.py "1902.00014" "1604.04164" "artint.2018.09.003" "Botoeva" "inseparability" "rUCQ"` (`rc=0`): **`0 lines across 0/396 files`** in `0.09s`.
- `tools/isitsolved_watch.py query --no-fail`:
  - `1902.00014` → `report:1` (`24cec6381ded`, diagonal Ramsey `R(k,k) <= floor(3.115^k)`, unrelated)
  - `1604.04164` → `{}`
  - `artint.2018.09.003` → `{}`
  - `Botoeva` → `{}`
  - `inseparability` → `report:2` (`98e0eb6fe553`, `8b53b1e71569`, `iis:2612.01655` quartic counts, unrelated)
  - `rUCQ` → `{}`
- `tools/arxiv_fetch.py query` (**`200 OK`, no `429`**):
  - `all:"inseparability" AND all:"ALC" AND all:"EL"` → `total_results=1` (`1902.00014v1` only).
  - `all:"Botoeva" AND all:"inseparability"` → `total_results=3` (`1902.00014v1`, `1804.07805v1`, `1604.04164v2` only).
  - `all:"inseparability" AND all:"ALC" AND all:"UCQ"` → `total_results=2` (`1902.00014v1`, `1604.04164v2` only; completed at `2026-12-22T03:08:15Z`, `task-3462`).
- *(Prior primary-source `.tex` check in sibling `botoeva-1604.04164` G2 confirmed `1902.00014/1-introduction.tex` Table 1 L248 reads `in 2ExpTime` and `1804.07805` contains no `ALC`-and-`EL` KB `EXPTIME` theorem.)*

### 2. Citation Graphs (`OA`, `OCv2`, `S2`)
- **OpenAlex single-work (`200 OK`):**
  - `W2896487083` (`AIJ'19`): `cited_by=22`, `by_yr={2025: 1, 2023: 2, 2022: 5, 2021: 4, 2020: 4, 2019: 6}` (**`0` in 2026**).
  - `doi:10.1109/lics.2019.8785658`: `cited_by=9` (`2023: 1, 2022: 2, 2021: 2, 2020: 2, 2019: 2`).
  - `doi:10.1016/j.artint.2022.103785`: `cited_by=39` (`2026: 12, 2025: 9, 2024: 11, 2023: 5, 2022: 2`).
- **OpenCitations v2 (`200 OK`):**
  - `10.1016/j.artint.2018.09.003`: **`n=8`** (exact same 8 citers verified in G2: `sw-233391`, `jair.1.12182`, `978-3-030-97457-2_20`, `artint.2022.103785`, `arxiv:1911.07229v1`, `lics.2019.8785658`, `978-3-030-30793-6_5`, `a15060201`).
  - `10.1016/j.artint.2022.103785`: `n=9` (`lics65433.2025.00032`, `2507.15689`, `2508.12805`, `2512.08833`, `2602.15821`, `sw-233391`, `j.ins.2024.120331`, `3597301`, `978-3-031-77792-9_12`).
  - `10.1109/lics.2019.8785658`: `n=1` (`lics52264.2021.9470585`).
- **Semantic Scholar:**
  - `ARXIV:1902.00014/citations` (`200 OK`): **`16/16 next=None`** (only `inseparab`/`>=2024` hit is `1911.07229`, *Learning Query Inseparable ELH Ontologies*; zero 2024–2026 citers).
  - `DOI:10.1109/lics.2019.8785658/citations` (`200 OK`): **`12/12 next=None`** (`0` filtered hits).
  - `DOI:10.1016/j.artint.2022.103785/citations` (`200 OK`): **`26/26 next=None`** (12 recent 2025–2026 arXiv citers shown: `2612.17234`, `2605.07452`, `2604.26976`, `2602.15821`, `2512.16953`, `2512.08833`, `2509.24583`, `2508.12805`, `2508.08007`, `2508.13176`, `2507.15689`, `2504.20491` — all fitting/learning/interpolation/separability; zero `ALC`-and-`EL` KB `(r)UCQ` `EXPTIME` claims).
  - `ARXIV:1604.04164`: `HTTP 429` (twice; covered `13/13 next=None` in G2 `watch-1`).
  - `DOI:10.1016/j.artint.2018.09.003`: `HTTP 404` (covered via `ARXIV:1902.00014` + `OCv2`).

### 3. `GitHub` (unquoted `search/` + `core` API — **closes G2 residual #2**)
- `search/issues` (`200 OK`): `1902.00014` (`0`), `ALC EL UCQ inseparability EXPTIME` (`1`: `atlas-lean#11223`), `query inseparability ALC EL EXPTIME` (`1`: `atlas-lean#11223`), `repo:1337isnot1337/solved-conjectures ALC` (`0`), `repo:LuminaBench/solved-conjectures ALC` (`0`).
- `search/repositories` (`200 OK`): `1902.00014` (`0`), `ALC EL query inseparability` (`0`), `query inseparability EXPTIME` (`0`).
- `api.github.com/repos/facebookresearch/atlas-lean/issues/{11223,29186,28988,61522}` (**ALL `200 OK`**, rate limit `remaining=29/60`):
  - `#11223` (`closed`): Logic roadmap listing `model-theory/joint-embedding-for-hereditary-classes/` (unrelated).
  - `#28988` (`closed`): Expands the `EL` and `ALC` CQ undecidability node only (`Query entailment and inseparability between EL and ALC ontologies are undecidable`).
  - `#29186` (`closed`): Expands the `EL` and `ALC` CQ undecidability node only; body explicitly states *"Left out: the decidable cases (Theorems 32–39, the (r)UCQ case for $\mathcal{ALC}$ KBs, which is 2EXPTIME-complete..."* — zero `EXPTIME` claim for `ALC`-and-`EL` KB `(r)UCQ`.
  - `#61522` (`open`): Reports that the undecidable CQ tiling-reduction pages rely on an unstated tiling undecidability lemma and repeat source wording (zero `EXPTIME` claim).

### 4. `Palomar`, `HexagonMath`, `Zenodo`, `HAL`, `Figshare`, `DataCite`, & Web (`WRS`)
- **Palomar CC0 (`200 OK`, checked `entries`):** `1902.00014` (`0`), `1604.04164` (`0`), `Botoeva` (`0`), `rUCQ` (`0`), `query inseparability` (`0`), `inseparability` (`2`: `PALOMAR-2026-11-03-000017` and `-000002`, closed $\lambda$-calculus effective inseparability — distinct).
- **HexagonMath (`200 OK`, checked `works`):** `1902.00014` (`0`), `Botoeva` (`0`), `rUCQ` (`0`), `ALC EL UCQ` (`0`), `inseparability` (`1`: `hexagon:2612.00949v1`, Kronecker–Pascal Peel — distinct).
- **Zenodo (`200 OK`, quoted/`AND`):** `"1902.00014"` (`0`), `"inseparability" AND "ALC" AND "EL"` (`0`), `"query inseparability" AND "EXPTIME"` (`0`), `"Botoeva" AND "inseparability"` (`0`).
- **HAL (`200 OK`):** `1902.00014` (`0`), `inseparability ALC EL` (`0`), `Botoeva inseparability` (`0`).
- **Figshare POST (`200 OK`):** `ALC EL UCQ inseparability` (`0`), `query inseparability EXPTIME` (`0`), `1902.00014` (`5`, dot-tokenized to `1902`/`00014` — ALL 5 inspected and unrelated: `35013475` microfracture networks, `31282606` Ripon Training College 1902, `29809952` vaccine hesitancy, `28816844`/`28807112` White Rose Magazine 1902).
- **DataCite:** all 4 search queries (`1902.00014`, `inseparability AND ALC AND EL`, `query entailment AND ALC AND EL AND EXPTIME`, `Botoeva AND inseparability`) timed out (`timeout=12`, retry `timeout=20` timed out on `1902.00014`; G2 `watch-1` got `200/0` on `"1902.00014"` and `200 OK` on 8 single-DOI lookups).
- **`search_web` (`3` queries):**
  - `"World Research State" OR "WRS-P" "ALC" "EL" "inseparability"` → no WRS entry; returns only `1902.00014`/`IJCAI 2016` and background DL refs.
  - `"ALC" "EL" "UCQ" "inseparability" "EXPTIME-complete" OR "ExpTime-complete"` → no paper claiming `EXPTIME`-completeness for `ALC` and `EL` KB `(r)UCQ` inseparability.
  - `"Query inseparability for ALC ontologies" "ExpTime" OR "EXPTIME" 2024 OR 2025 OR 2026` → only cites `1902.00014`'s Horn-$\mathcal{ALC}$ TBox `ExpTime`-completeness for rooted `(U)CQs`.

## Disclosed Residuals
1. **`OA filter=cites:W2896487083` (`HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z` (`OA` single-work shows `2025: 1, 2026: 0`).
2. **`S2[ARXIV:1604.04164]` (`HTTP 429` on this pass):** covered `13/13 next=None` in G2 `watch-1`; `S2[DOI:10.1016/j.artint.2018.09.003]` `HTTP 404` (covered via `ARXIV:1902.00014` + `OCv2`).
3. **`DataCite` search API timeouts (`4/4` at `12s`, `1/1` retry at `20s`):** G2 `watch-1` previously got `200/0` on `"1902.00014"` and `200 OK` on 8 single-DOI lookups.
4. **Paywalled *AIJ* 2019 VoR / `10.1007/978-3-030-30793-6_5` / `10.1007/s13218-020-00674-7` / `DBLP` Anubis PoW** (respected, not bypassed).
