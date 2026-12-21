# Gate 2 Novelty Verification — `bozzelli-1106.1239-pmc-ef-decidable` (`watch-1`)

- **Date (UTC):** `2026-12-21T22:11:30Z`
- **Role separation:** `author = attack-1`, `Step-0 = watch-3 & bozzelli-lit`, `Gate 1 = check-1` (`PASS` `#1693`), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/bozzelli-1106.1239-pmc-ef-decidable/` — Laura Bozzelli, *"New results on pushdown module checking with imperfect information"*, `arXiv:1106.1239v1` (`2011-06-07`), *GandALF 2011*, *EPTCS* **54**:162–177 (`doi:10.4204/EPTCS.54.12`, `OA:W2015563316`), `GandalfPaper31.tex` L649–650 (decidability of PMC with imperfect information for stable environment-only OPDs with visible stack content depth against `CTL(EF, AG)` — **disproved** by `attack-1`, `coRE`-hard even for a single fixed 14-prop formula).
- **Verdict:** **`PASS`** — zero prior or concurrent disproofs/solutions found; closes `bozzelli-lit`'s Zenodo timeout on `"10.4204/EPTCS.54.12"`, adds sibling `S2[BMP10]` (`44` citers) cascade, direct `atlas-lean` PR inspection, synonym sweeps (`partial observation`, `incomplete information`, `stack height`, `EF-fragment`), and **Palomar Registry CC0 API** check (`0` hits across `3,725` entries). Disclosed residuals below for Gate 3.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1106.1239" "EPTCS.54.12" "W2015563316" "CTL(EF, AG)" "visible stack content depth"`: **`0` lines across `0/374` files** (rc `0`).
- `tools/isitsolved_watch.py query`: `'1106.1239'` → `{}` (`0`); `'pushdown module checking'` → `{}` (`0`).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`200 OK`):**
  - `DOI:10.4204/EPTCS.54.12/citations` → **`8/8` citers** (2007–2024: `JamrogaMMP24`, `BozzelliMP20/26` `2003.04728`, `CoesterSS19`, `BozzelliM17` `1709.02107`, `JamrogaM15` PRIMA, `JamrogaM15` AAMAS, `JamrogaM14` AAMAS, `ALMSV13` `10.1016/j.ic.2012.11.005` — none resolves `CTL(EF, AG)`).
  - Sibling **`DOI:10.1007/s10703-010-0093-x/citations` (`BMP10`, *FMSD* 2010)** → **`44` citers**; all post-2019 entries inspected (`JamrogaMMP24`, `FerrandoMMS23` HYASM, `BozzelliMP19/23` ITL for VPD, `BozzelliMP20/22` timed formalisms, `MaubertMS20` `2007.15458`, `BozzelliMP20/26` `2003.04728`) — zero `CTL(EF, AG)` resolutions.
  - `DOI:10.1007/978-3-540-74407-8_31` (`AMV07`) → `404` on S2 (note journal version `ALMSV 2013` `10.1016/j.ic.2012.11.005` was swept `40/40` in `bozzelli-lit`).
- **OpenCitations v2 (`200 OK`):** `4/4` (`10.1007/978-3-030-25027-0_4`, `10.4204/eptcs.256.19`, `10.1007/978-3-031-75778-5_17`, `10.1007/978-3-319-25524-8_15`).
- **OpenAlex (`200 OK` single-work):** `W2015563316`, `cited_by_count=10` (`2024:2, 2020:1, 2019:1, 2017:1, 2015:3, 2014:2`). `OA filter=cites:W2015563316` → **`HTTP 429`** (daily unauth budget, resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`7/7` `200 OK`) & `Zenodo` (`6/6` `200 OK` — closes Step-0 timeout!)
- **DataCite:**
  - `"10.4204/EPTCS.54.12"` → `1` (self: `10.48550/arxiv.1106.1239`)
  - `"EF-fragment" AND "pushdown"` → `0`
  - `"pushdown" AND "module checking" AND "incomplete"` → `0`
  - `"pushdown" AND "module checking" AND "partial observation"` → `0`
  - `"pushdown" AND "module checking" AND "stack height"` → `0`
  - `"observable pushdown" AND "module checking"` → `0`
  - `"CTL(EF, AG)" OR "CTL(EF,AG)"` → `0`
- **Zenodo (zero timeouts after retry!):**
  - `"10.4204/EPTCS.54.12"` → **`200 / 0`** (closes `bozzelli-lit` timeout residual)
  - `"EF-fragment" AND "pushdown"` → `200 / 0`
  - `"pushdown" AND "module checking" AND "incomplete"` → `200 / 0`
  - `"pushdown" AND "module checking" AND "AG"` → **`200 / 0`** (retry succeeded)
  - `"visible stack" AND "module checking"` → `200 / 0`
  - `"stack height" AND "module checking"` → `200 / 0`

### 4. GitHub REST API (unquoted, `6/7` `200 OK`) & Direct PR Inspection
- Directly inspected `facebookresearch/atlas-lean`:
  - `#51871` (open): expands existing Theorem 3 / Theorem 4 (`CTL(EF, EX, AG, AX)` PCP reduction from §4.1 only — zero mention of `CTL(EF, AG)`).
  - `#39182` (open): formalizes Section 2 definitions in `CSLibExt/Logics/ModuleChecking.lean`.
  - `#9200` (open): planned complexity/FMT roadmap entries.
- `search/issues`: `CTL EF AG pushdown` (`3`: `#51871` + 2 unrelated), `Bozzelli module checking` (`5`: `#39182`, `#51871`, roadmap `#11227`/`#11231`, 1 unrelated), `incomplete information pushdown module checking` (`435`, top 5 unrelated SQL/runtime noise). `stack height module checking` returned connection error (disclosed).

### 5. `arXiv`, `HAL`, `HexagonMath`, `Palomar Registry`, & `search_web`
- **`arXiv` (`tools/arxiv_fetch.py query`):** `("pushdown module checking" OR "observable pushdown") AND (EF OR AG OR undecidable OR PCP)` → `2` (self `1106.1239v1`, `0805.3462v2` Ferrante–Murano–Parente); `"module checking" AND ("partial observation" OR "incomplete information") AND pushdown` → `0`.
- **`HAL` (`3/3` `200 OK`):** `"EF-fragment" AND "pushdown"` (`0`), `"pushdown" AND "module checking" AND "incomplete"` (`0`), `"stack height" AND "module checking"` (`0`).
- **`HexagonMath` (`5/5` `200 OK`, `?q=`):** `module checking`, `pushdown module`, `Bozzelli`, `EF fragment`, `imperfect information pushdown` → all `0`.
- **Palomar Registry CC0 API (`data.palomar-registry.org/api/v1/results?q=...`, `3,725` total):** `bozzelli` (`0`), `1106.1239` (`0`), `CTL` (`0`), `imperfect information` (`0`), `pushdown` (`3`: Ciobanu–Turaev visibly pushdown groups + `langlib` — distinct), `module checking` (`3`: cycle mixing + Ammann–Beenker — distinct).
- **`search_web` (6 queries):** `incomplete information`/`partial observation`/`imperfect information` + `EF`/`AG`/`UB`, `CTL(EF, AG)`/`EF-fragment`, `stack height`/`stack depth`/`visible stack`, `WRS`/`lean4human`/`trureturing`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`0`). Zero prior resolutions found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`OA filter=cites:W2015563316` (`HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z` (`2` pre-2020 recs unenumerated beyond `S2 8/8` + `OCv2 4/4`).
2. **`GH_issues:stack height module checking`:** transient `Errno 61 Connection refused` (covered by `DC`/`ZN`/`HAL` `0` on `stack height` + `module checking`).
3. **`S2[AMV07]` `404`** (covered via `ALMSV13` `S2 40/40` in `bozzelli-lit`) and **`DBLP` Anubis/non-JSON** (not bypassed).
