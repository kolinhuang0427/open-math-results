# Gate 2 Novelty Verification — `frochaux-1608.06130-mdatalog-unranked-empty` (`watch-1`)

- **Date (UTC):** `2026-12-22T00:39:15Z`
- **Role separation:** `author = attack-1`, `Step-0 = watch-3 & frochaux-lit`, `Gate 1 = check-1` (pending), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/frochaux-1608.06130-mdatalog-unranked-empty/` — André Frochaux & Nicole Schweikardt, *Monadic Datalog Containment on Trees Using the Descendant-Axis*, `arXiv:1608.06130v1`, *AMW 2016* (*CEUR-WS* **1644**, Paper 35), `main.tex` L892–918 (`tbl:results`, both open unranked emptiness columns: $\mathrm{mDatalog}(\tau_u^{N\cup\{\mathrm{Desc}\}})$ and $\mathrm{mDatalog}(\tau_o^{M\cup\{\mathrm{Child},\mathrm{Desc}\}})$ — proved **`2EXPTIME`-complete** by `attack-1`).
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across any channel; closes `frochaux-lit`'s **`ZN "Frochaux" AND "datalog"` timeout (`ZN 5/5` `200/0`!)** and **`Palomar ?q=` gap (`5/5` `200 OK`, `0` relevant!)**, verifies `DC 5/5`, `GH 6/6` (inspected `atlas-lean#50466`), `HX 4/4`, `HAL 3/3`, `arXiv 4/4`, `S2[1404.0606] 5/5`, `S2[3344514] 5/5`, `OCv2 4/4`, `OA` single-work `3/3`, `novelty_grep`, `isitsolved_watch`, and `search_web`. Disclosed residuals below for Gate 3.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1608.06130" "1404.0606" "18452/17719" "3344514" "mDatalog" "monadic Datalog" "Frochaux"` (rc `0`): **`0` lines across `0/384` files**.
- `tools/isitsolved_watch.py query`: `'1608.06130'` → `{}` (`0`); `'monadic Datalog'` → `{}` (`0`); `'1404.0606'` → `{}` (`0`).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar:**
  - `ARXIV:1404.0606/citations` → **`200 OK`, `5/5`** (none post-2017: Frochaux 2017 thesis, `1608.06130`, Mazowiecki 2015/16 thesis, `MOW15` `1505.02444`, `MMW14/16` `10.1145/2925986`).
  - `DOI:10.1145/3344514/citations` (`BBGS19`) → **`200 OK`, `5/5`** (`2508.12805` Craig interp. survey, `3572836`/`3375395.3387661` monotonic determinacy, `2108.00433` monadic sirups boundedness, 1 noise hit).
  - `ARXIV:1608.06130`, `DOI:10.18452/17719`, `DOI:10.1145/2925986`, `DOI:10.1007/978-3-662-48057-1_31` returned **`HTTP 429`** (note `frochaux-lit` previously obtained `S2[1608.06130] 1/1` & `S2[17719] 2/2`).
- **OpenCitations v2 (`200 OK`):** `10.18452/17719` (`0`), `10.1145/2925986` (`0`), `10.1007/978-3-662-48057-1_31` (`1`: `10.1145/2925986`), `10.1145/3344514` (`3`: `2508.12805`, `10.1007/978-3-031-43264-4_39` EUMAS'23, `10.1145/3452021.3458332`).
- **OpenAlex (`200 OK` single-work):** `10.18452/17719` (`W2595716911`, `c=1`), `10.1145/2925986` (`W2471850623`, `c=1`, `2026:1`), `10.1145/3344514` (`W2979988222`, `c=8`, `2026:2`). `OA filter=cites:` daily budget `HTTP 429` (resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`5/5` `200 OK`) & `Zenodo` (`5/5` `200 OK` — closes timeout residual!)
- **DataCite:** `"1608.06130"` (`0`), `"mDatalog" AND "2EXPTIME"` (`0`), `"monadic datalog" AND "emptiness"` (`1`: `10.18452/17719`), `"monadic datalog" AND "unranked"` (`4`: `1310.1316`, `1404.0606`, `1608.06130`, `10.18452/17719`), `"monadic datalog" AND "descendant"` (`5`: same 4 + `1505.02444`).
- **Zenodo (zero timeouts!):** `"1608.06130"` (`0`), `"monadic datalog" AND "descendant"` (`0`), `"monadic datalog" AND "emptiness"` (`0`), `"Frochaux" AND "datalog"` (**`200/0`**, closes `frochaux-lit` timeout), `"mDatalog" AND "unranked"` (`0`).

### 4. GitHub REST API (unquoted, `6/6` `200 OK`), `Palomar`, `HexagonMath`, `HAL`, `arXiv` & Web
- **`GitHub`:** `search/issues`: `1608.06130` (`0`), `Frochaux Schweikardt` (`0`), `18452/17719` (`284`, top 5 helm/rook-ceph noise), `monadic datalog descendant` (`2`: `atlas-lean#11210` roadmap & **`#50466`** — directly inspected: ten Cate–Segoufin 2013 UNFP undecidability roadmap docs, zero proofs). `search/repositories`: `1608.06130` (`0`), `monadic datalog trees` (`0`).
- **`Palomar` CC0 API (`5/5` `200 OK`, `?q=` — closes `frochaux-lit` gap!):** `frochaux` (`0`), `monadic datalog` (`0`), `1608.06130` (`0`), `mDatalog` (`0`), `unranked tree` (`1`: `PALOMAR-2026-10-29-000020` Kingman coalescent trees — distinct).
- **`HexagonMath` (`4/4` `200 OK`, `?q=`):** `monadic datalog` (`0`), `Frochaux` (`0`), `1608.06130` (`0`), `unranked tree` (`1`: `2612.04326v1` Luce permutations — distinct).
- **`HAL` (`3/3` `200 OK`):** `"1608.06130"` (`0`), `"monadic datalog" AND "descendant"` (`0`), `"monadic datalog" AND "emptiness"` (`1`: `ABMW13` docid `809297`).
- **`arXiv` (`tools/arxiv_fetch.py query`):** `"monadic datalog" AND (descendant OR unranked OR emptiness OR 2EXPTIME)` → `4/4` (`1608.06130v1`, `1505.02444v1`, `1404.0606v1`, `1310.1316v1` — zero post-2016 preprints).
- **`search_web` (`5` queries):** `mDatalog`/`monadic datalog` + `emptiness`/`satisfiability` + `descendant`/`unranked`, `Frochaux Schweikardt`, `positive datalog trees descendant 2EXPTIME`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`0`). Zero prior resolutions found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **Frochaux (2017) PhD thesis PDF (`10.18452/17719`, `edoc.hu-berlin.de`):** gated by **Anubis PoW** (strictly NOT bypassed; DataCite verbatim English/German abstracts state *"A matching lower bound is proven for virtually all schemas"* / *"für fast alle Schemata"*).
2. **`OA filter=cites:` (`HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z` (`W2471850623` `2026:1`, `W2979988222` `2026:2` unenumerated via OA).
3. **`S2` (`HTTP 429`):** `ARXIV:1608.06130`, `10.18452/17719`, `10.1145/2925986`, `10.1007/978-3-662-48057-1_31` (`frochaux-lit` got `S2[1608.06130] 1/1`, `S2[17719] 2/2`).
4. **`DBLP` Anubis PoW** (not bypassed).
