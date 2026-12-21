# Gate 3 FINAL Novelty Verification — `doyen-fsttcs2014.121-locsync-subset-expspace` (`watch-1`)

- **Date (UTC):** `2026-12-21T22:03:00Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-2`, `Gate 2 = watch-2`, `Pro audit = audit-2` (with `doyen-audit-lit`), **`Gate 3 = watch-1`** (completely independent of author, Gate 1, Gate 2, and Pro audit).
- **Target:** `targets/doyen-fsttcs2014.121-locsync-subset-expspace/` — L. Doyen, L. Juhl, K. G. Larsen, N. Markey, M. Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* **29**:121–132 (`doi:10.4230/LIPIcs.FSTTCS.2014.121`, `OA:W1892400794`).
- **Claim:** `Lemma 4` (p. 126) and `Lemma 7` (p. 128) — location-synchronization from a subset $S$ in deterministic complete weighted automata under lower-bounded (or trivial/no-back-edge) safety — are **`EXPSPACE`-complete** (collapsing `2-EXPSPACE` → `EXPSPACE` via self-contained Rackoff-for-VASS induction).
- **Verdict:** **`PASS` (FINAL)** — zero prior or concurrent collapse of `Lemma 4` or `Lemma 7` to `EXPSPACE`-complete found across any channel; closes `audit-2`'s `3/5` Zenodo timeout residual (`6/6` `200 OK`!) and inspects 2 previously unread `S2` abstracts (`2005.01374`, `1604.06384`) plus `GitHub` hits (`atlas-lean#9312`, `trureturing#30343`). Disclosed API residuals below.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "FSTTCS.2014.121" "location-synchronizing" "LSV-13-15" "tel-01153942" "W1892400794" "synchronizing words"` (rc `0`): `7` lines across `3/369` files (cellular-automata HexagonMath snapshots & DFA/Černý OA-recheck notes — zero weighted-automata safety hits).
- `tools/isitsolved_watch.py query`:
  - `'FSTTCS.2014.121'` → `{}` (`0`).
  - `'location-synchronizing'` → `2` unrelated reports (`4496c0c470fb`, `5858a56c9075`).
  - `'weighted automata'` → `outclaim: 2` (`IIS-C-3487` probabilistic WA `0909.1647`, `IIS-C-5533` Iván `1403.5729` matrix semigroups — distinct), `report: 8` (unrelated).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`200 OK`):**
  - `DOI:10.4230/LIPIcs.FSTTCS.2014.121/citations` → **`21/21` citers** (all 21 titles inspected, incl. `#1` `(2025/2026) Studying homing and synchronizing sequences for Timed Finite State Machines with output delays`, `journals/tcs/VinarskiiRRK26` / `arXiv:2507.14526`, previously `.tex`-scanned in Gate 2).
  - Sibling `DOI:10.1007/978-3-662-49630-5_15/citations` (*FoSSaCS 2016*): **`11` citers**; post-2022 entries are `(2026) Synchronization of Parikh Automata` (`10.1007/s00224-025-10225-y`, `PSPACE`-c. end-of-run semilinear model — distinct) and `(2023) Conformance Checking and Pushdown Reactive Systems` (`10.19153/cleiej.25.3.2`).
  - `S2[ARXIV:1604.01942]`, `S2[DOI:10.4230/LIPIcs.CONCUR.2015.142]`, and 2 `S2 /paper/search` queries returned **`HTTP 429`**.
- **OpenCitations v2 (`200 OK`):** `3/3` (`10.4230/lipics.concur.2021.17`, `10.1016/j.ipl.2023.106392`, `10.1007/978-3-031-33264-7_10` — all accounted for in union `22` of `doyen-audit-lit`).
- **OpenAlex (`200 OK` single-work):** `W1892400794`, `cited_by_count=28` (`2026:3` — `2507.14526` *TCS* 2026 and `10.1007/s00224-025-10225-y` *TCS* 2026 accounted for, 1 2026 citer and ~6 total beyond the 22 S2+OCv2 union unenumerated). `OA filter=cites:W1892400794` → **`HTTP 429`** (daily unauth budget, resets ~`2026-12-22T04:40Z`).

### 3. `arXiv` (`tools/arxiv_fetch.py`)
- `(synchronizing OR synchronization OR "directing word") AND ("weighted automata" OR "energy automata" OR "energy game")` → `2` (`2103.16185v1` Ruszil, `1403.5729v3` Iván — both distinct).
- `("location-synchronizing" OR "LSV-13-15" OR "FSTTCS.2014.121") OR (synchronizing AND Rackoff)` → `5` (`1403.5729v3` + 4 unrelated).
- **Abstracts checked (`tools/arxiv_fetch.py abs`, closing `watch-2` unread list):** `2005.01374` (*Synchronization of Deterministic Visibly Push-Down Automata*, Fernau & Wolf) and `1604.06384` (*Computation Tree Logic for Synchronization Properties*, Chatterjee & Doyen) — both distinct.

### 4. DataCite (`7/7` `200 OK`) & Zenodo (`6/6` `200 OK` — closes timeout residual!)
- **DataCite:**
  - `"FSTTCS.2014.121"` → `0`
  - `"LSV-13-15"` → `0`
  - `"location-synchronizing" AND "weighted"` → `1` (`10.48550/arxiv.1403.5729`, Iván — distinct)
  - `"synchronizing" AND "weighted" AND "EXPSPACE"` → `1` (self: `10.4230/lipics.fsttcs.2014.121`)
  - `"synchronizing" AND "VASS"` → `0`
  - `"weighted automata" AND "Rackoff"` → `0`
  - `"synchronizing" AND "weighted" AND "Rosier"` → `0`
- **Zenodo (zero timeouts!):**
  - `"FSTTCS.2014.121"` → `0`
  - `"LSV-13-15"` → `0`
  - `"location-synchronizing"` → `0`
  - `"synchronizing" AND "weighted automata"` → `0`
  - `"synchronizing" AND "weighted" AND "EXPSPACE"` → `0`
  - `"synchronizing" AND "VASS"` → `0`

### 5. GitHub REST API (unquoted, `7/7` `200 OK`) & Direct Issue/PR Inspections
- `search/issues`: `FSTTCS.2014.121` (`0`), `LSV-13-15` (`533`, top 5 unrelated noise), `location-synchronizing weighted` (`3`, unrelated noise), `Shirmohammadi synchronizing` (`2`: `facebookresearch/atlas-lean#39672` & `#41013` — register automata undecidability), `doyen synchronizing weighted` (`1`: `facebookresearch/atlas-lean/pull/9312` — **directly inspected**: merged roadmap docs PR stating *"No Lean or proof credit is added"*, mentions only Černý synchronizing automata).
- `search/repositories`: `FSTTCS.2014.121` (`0`), `doyen synchronizing weighted` (`0`).
- **Direct check of `the-omega-institute/trureturing#30343`** (found via `site:github.com/the-omega-institute` web search; closed `2026-11-14`): quantitative unweighted DFA pairwise-to-subset coalescence bound `(|S|-1)*L` — completely distinct from weighted-automata safety location-synchronization.

### 6. HAL, HexagonMath & Web Search
- **HAL (`3/3` `200 OK`):** `"FSTTCS.2014.121"` (`0`), `"location-synchronizing"` (`0`), `"LSV-13-15"` (`0`).
- **HexagonMath (`6/6` `200 OK`, `?q=`):** `location-synchronizing` (`0`), `synchronizing weighted` (`0`), `LSV-13-15` (`0`), `Doyen` (`0`), `weighted automata` (`2`: `2612.05567v1` CRA, `2612.04945v1` wire cost — distinct), `Shirmohammadi` (`2`: `2612.01153v1` polytope, `2612.00267v3` RIT — distinct).
- **`search_web` (9 queries):** `2025/2026` citing works, `location-synchronizing` + `EXPSPACE`/`2-EXPSPACE`/`Rackoff`/`Rosier`/`VASS`, `Doyen Juhl Larsen Markey Shirmohammadi`, `WRS`/`lean4human`/`trureturing`/`HexagonMath`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`trureturing#30343` inspected above), `10.1007/s00224-025-10225-y`/`10.1007/978-3-662-49630-5_15` (`PSPACE`-c. Parikh automata), `site:arxiv.org/abs/26`, `Rosier Yen synchronizing`. Zero prior resolutions found; `Lemma 4` and `Lemma 7` continue to be cited as `EXPSPACE`-hard and in `2-EXPSPACE`.

## Disclosed Residuals
1. **`OA filter=cites:W1892400794` (`HTTP 429`):** daily unauth budget (resets ~`2026-12-22T04:40Z`); ~`6` OA citers beyond the `22` S2+OCv2 union (incl. `1` of `3` `2026` citers) remain unenumerated.
2. **`S2` (`HTTP 429`):** sibling `S2[1604.01942]`, `S2[CONCUR.2015.142]`, and 2 `S2` search queries rate-limited after `S2[FSTTCS.2014.121]` (`21/21`) and `S2[FoSSaCS'16]` (`11/11`) succeeded.
3. **`DBLP` Anubis PoW** (not bypassed) and paywalled full PDFs (`10.1016/j.ipl.2023.106392`, `10.1007/978-3-031-33264-7_10`, `10.1007/s00224-025-10225-y`).
