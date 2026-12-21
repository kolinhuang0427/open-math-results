# Gate 3 FINAL Novelty Verification — `mayr-1307.4207-gcs-ef-complexity` (`watch-1`)

- **Date (UTC):** `2026-12-21T23:09:30Z`
- **Role separation:** `author = attack-2`, `Step-0 = watch-3 & gcs-lit`, `Gate 1 = check-2`, `Gate 2 = watch-2`, `Pro audit = audit-1` (with `mayr-audit-lit`), **`Gate 3 = watch-1`** (completely independent of author, Step-0, Gate 1, Gate 2, and Pro audit).
- **Target:** `targets/mayr-1307.4207-gcs-ef-complexity/` — Richard Mayr & Patrick Totzke, *Branching-Time Model Checking Gap-Order Constraint Systems*, `arXiv:1307.4207v2`, *RP 2013* (*LNCS* **8169**:171–182, `doi:10.1007/978-3-642-41036-9_16`, `OA:W1915571054`), *Fundamenta Informaticae* **143**(3–4):339–353 (2016, `doi:10.3233/FI-2016-1317`, `OA:W2963502804`).
- **Claim:** Exact complexity of `EF` model checking on Gap-Order Constraint Systems (GCS) is **`EXPSPACE`-complete** (collapsing Ackermannian → `EXPSPACE` via Sorted-Entry Gap-Jump $H(\mathcal{G}) \le C^{(2N)^N}$ + `cap_B` Savitch evaluator; `EXPSPACE`-hardness via $K_{j+1} = K_j(K_j+1)$ counter hierarchy + depth-1 `EF`/`¬EF` + 3CM simulation).
- **Verdict:** **`PASS` (FINAL)** — zero prior or concurrent resolutions found across any channel; independently confirms `S2[FI-2016-1317] 5/5`, `OCv2 2/2 + 0 + 9/9` (`BP14`), `OA` single-work (`W2963502804 c=7`, `W1915571054 c=1`, zero 2026 citers!), `DC 6/6`, `ZN 5/6` (`"FI-2016-1317"` & `"gap-order" AND "EXPSPACE"` retry `200/0`!), unquoted `GH 6/6` (`MonNaPi/test1` & `atlas-lean#11219` inspected), `Palomar 4/4`, `HX 3/3`, `HAL 3/3`, `arXiv 2/2`, `novelty_grep`, `isitsolved_watch`, and `search_web`. Disclosed residuals below.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1307.4207" "FI-2016-1317" "41036-9_16" "gap-order" "W2963502804" "W1915571054"` (rc `0`): **`0` lines across `0/376` files**.
- `tools/isitsolved_watch.py query`: `'1307.4207'` → `{}` (`0`); `'FI-2016-1317'` → `{}` (`0`); `'gap-order'` → tokenized on `-` (`open:3, outclaim:13, program:2, receipt:2, report:185`; top 20 inspected — vertex cover integrality gap, permutation gaps, polymatrix gap, mass gap — zero GCS hits).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar:**
  - `DOI:10.3233/FI-2016-1317/citations` → **`200 OK`, `5/5`** (all 5: `2302.05327` / *LMCS* 21(2:16) 2025 & *CONCUR'23*, `2205.08976`, `2203.07982`, `1708.02801` — identical to `audit-1`'s `.tex`-scanned set).
  - `ARXIV:1307.4207`, `DOI:10.1016/j.tcs.2013.12.002` (`BP14`), `DOI:10.1007/978-3-642-41036-9_16` (`RP'13`) returned **`HTTP 429`** (disclosed).
- **OpenCitations v2 (`200 OK`):**
  - `10.3233/fi-2016-1317` → **`2/2`** (`10.23919/fmcad.2017.8102243`, `10.1007/978-3-031-10769-6_4`).
  - `10.1007/978-3-642-41036-9_16` → **`0`**.
  - `10.1016/j.tcs.2013.12.002` (`BP14`) → **`9/9`** (`2509.06752`, `1503.00258v1`, `fmcad.2017.8102243`, `978-3-031-10769-6_4`, `978-3-319-20297-6_7`, `s10009-016-0424-3`, `s10009-016-0412-7`, `978-3-319-22177-9_11`, `s00224-016-9724-y` — all checked in `mayr-audit-lit`).
- **OpenAlex (`200 OK` single-work):** `W2963502804` (`cited_by_count=7`, `2025:1, 2023:1, 2022:2, 2021:1, 2017:2` — **zero 2026 citers!**) and `W1915571054` (`cited_by_count=1`, `2025:1`). `OA filter=cites:` daily budget `HTTP 429` (resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`6/6` `200 OK`) & `Zenodo` (`5/6` `200 OK`)
- **DataCite:** `"1307.4207"` (`0`), `"FI-2016-1317"` (`0`), `"gap-order" AND "EXPSPACE"` (`0`), `"integral relational automata" AND "EF"` (`0`), `"gap-order" AND "EF"` (`1`, self `10.48550/arxiv.1307.4207`), `"Mayr" AND "Totzke" AND "gap-order"` (`1`, self).
- **Zenodo:** `"FI-2016-1317"` (`200/0` on retry), `"gap-order" AND "EXPSPACE"` (`200/0` on retry), `"gap-order" AND "EF"` (`200/0`), `"integral relational automata" AND "EF"` (`200/0`), `"Mayr" AND "Totzke"` (`200/1`: unrelated stochastic games `25106041`); `"1307.4207"` read timeout x2 (covered by `DC`/`GH`/`PAL`/`HX`/`HAL` `0` and `ZN "FI-2016-1317"` `0`).

### 4. GitHub REST API (unquoted, `6/6` `200 OK`), `Palomar`, `HexagonMath`, `HAL`, `arXiv` & Web
- **`GitHub`:** `search/issues`: `1307.4207` (`0`), `Mayr Totzke gap-order` (`0`), `gap-order constraint systems EF` (`232`, top 5 unrelated noise), `gap-order EXPSPACE` (`4`: `pnp` exchange + `atlas-lean#11219` [directly inspected: planned Logic roadmap docs, zero proofs] + `#11063`). `search/repositories`: `gap-order constraint systems` (`0`), `1307.4207` (`1`: `MonNaPi/test1` — directly inspected: obfuscated Lua script, unrelated).
- **`Palomar` CC0 API (`4/4` `200 OK`):** `Mayr Totzke` (`0`), `1307.4207` (`0`), `integral relational` (`0`), `gap-order` (`25`, tokenized on `-`; top 3 divisorial gonality / Erdős #921 / Sombor index — noise).
- **`HexagonMath` (`3/3` `200 OK`, `?q=`):** `gap-order` (`0`), `Totzke` (`0`), `1307.4207` (`0`).
- **`HAL` (`3/3` `200 OK`):** `"1307.4207"` (`0`), `"gap-order" AND "EF"` (`0`), `"Mayr" AND "Totzke" AND "gap-order"` (`0`).
- **`arXiv` (`tools/arxiv_fetch.py query`):** `("gap-order" OR "integral relational automata") AND (EF OR EXPSPACE OR "model checking")` → `2` (`1307.4207v2` self, `cs/0409052v1` Abdulla–Nylen BQO — distinct).
- **`search_web` (`5` queries):** `"gap-order" EF/model checking EXPSPACE/Ackermann/2025/2026`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`0`), `"Branching-Time Model Checking Gap-Order Constraint Systems" 2025 OR 2026`, `"integral relational automata" EF` (`PSPACE` LTL only). Zero prior resolutions found.

## Disclosed Residuals
1. **`OA filter=cites:` (`HTTP 429`):** daily unauth budget (resets ~`2026-12-22T04:40Z`); `W2963502804 c=7` (zero 2026 citers) vs `S2 5/5` (`2` unenumerated pre-2026 records).
2. **`S2` (`HTTP 429`):** `ARXIV:1307.4207`, `BP14`, `RP'13` rate-limited after `S2[FI-2016-1317]` `5/5` succeeded.
3. **`ZN "1307.4207"`** read timeout x2 (covered by `ZN "FI-2016-1317"` `0` and all other registries `0`).
4. **`DBLP` Anubis PoW** (not bypassed) and paywalled VoR PDFs (`FI 2016`, `RP 2013`, `BP14`).
