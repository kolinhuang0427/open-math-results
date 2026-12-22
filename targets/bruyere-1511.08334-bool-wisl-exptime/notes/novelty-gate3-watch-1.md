# Gate 3 FINAL Novelty Verification — `bruyere-1511.08334-bool-wisl-exptime` (`watch-1`)

- **Date (UTC):** `2026-12-22T00:07:30Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-2`, `Gate 2 = watch-2`, `Pro audit = audit-2` (with `bruyere-audit-lit`), **`Gate 3 = watch-1`** (completely independent of author, Gate 1, Gate 2, and Pro audit).
- **Target:** `targets/bruyere-1511.08334-bool-wisl-exptime/` — V. Bruyère, Q. Hautem, J.-F. Raskin, *On the Complexity of Heterogeneous Multidimensional Quantitative Games*, `arXiv:1511.08334v3`, *CONCUR 2016* (*LIPIcs* **59**:11:1–11:15, `doi:10.4230/LIPIcs.CONCUR.2016.11`, `OA:W2963953509`), `Conclusion.tex` L6 item (ii) (`EXPTIME`-complete + exponential-memory synthesis for arbitrary Boolean combinations of `{WMP, Inf, Sup, LimInf, LimSup}`, collapsing `EXPSPACE`).
- **Verdict:** **`PASS` (FINAL)** — zero prior explicit resolutions found across any channel (note `[BFRT24]`/`[HLP24]` related-work context already disclosed in `PROOF.md` & `TARGET.md` per `audit-2` R2); **closes `audit-2`'s `S2 ARXIV:1511.08334/citations` `429` (`18/18` `200 OK`!) AND `ZN` timeouts (`6/6` `200/0`!)**, adds sibling `S2[CDRR15]` (`53/53`, post-2022 checked), `OCv2` (`8/8 + 1/1 + 1/1`), `OA` single-work (`W2963953509 c=19`, `2026:1`), `DC 6/6`, unquoted `GH 6/6`, `Palomar 5/5`, `HX 4/4`, `HAL 3/3`, `arXiv` (`2605.12191v3`, `2405.18048v4`, self), `novelty_grep`, `isitsolved_watch`, and `search_web`. Disclosed residuals below (incl. `orbi.umons.ac.be` self-signed TLS on Hautem 2018 thesis — never bypassed).

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1511.08334" "CONCUR.2016.11" "W2963953509" "WISL" "heterogeneous multidimensional" "window mean-payoff"` (rc `0`): **`0` lines across `0/382` files**.
- `tools/isitsolved_watch.py query`: `'1511.08334'` → `{}` (`0`); `'window mean-payoff'` → `{}` (`0`); `'Hautem'` → `{}` (`0`).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar:**
  - `ARXIV:1511.08334/citations` → **`200 OK`, `18/18`** (closes `audit-2` `S2 429` residual! 2017–2024: `BFRT24` `10.1145/3651162`, `2304.11563` *LMCS* 21(2:19) 2025, `2205.04197`, `2203.01285`, `2202.13485`, `2105.06686`, `1907.01359`, `1901.03571`, `1812.09298`, `1808.05791`, `1707.05968`, `1706.00652`, `FSTTCS.2023.1`, lex $\omega$-regular — none explicitly settles `Conclusion.tex` (ii)).
  - Sibling **`DOI:10.1016/j.ic.2015.03.010/citations` (`CDRR15`)** → **`200 OK`, `53` citers**; all post-2022 & keyword-matched entries inspected (`2611.28606`, `2608.03662`, `2605.12191` *CONCUR'26* MDP sure-almost-sure WMP, `2509.04129`, `2501.05384`, `2412.13369` [abstract fetched: multiple MP under local stability], `FokkinkG24`, `2405.18048` *CONCUR'25*, `2312.12325`, `2307.08442`, `2304.11563`, `1808.05791`, `1511.08334` — zero Boolean-`WISL` `EXPTIME` proofs).
  - `DOI:10.4230/LIPIcs.CONCUR.2016.11` and `DOI:10.1145/3651162` returned `HTTP 429` (covered via `ARXIV:1511.08334` `18/18` and `OCv2` below).
- **OpenCitations v2 (`200 OK`):**
  - `10.4230/lipics.concur.2016.11` → **`8/8`** (incl. `W4393954539` = *Stochastic Window Mean-Payoff Games* `10.1007/978-3-031-57228-9_3`, `BFRT24`).
  - `10.1145/3651162` (`BFRT24`) → **`1/1`** (`2308.09443`, abstract fetched: Stackelberg–Pareto reachability — distinct).
  - `10.1007/978-3-031-57228-9_4` (`HLP24`) → **`1/1`** (`W4412544410` = *Full LTL Synthesis over Infinite-State Arenas*, 2025 — distinct).
- **OpenAlex (`200 OK` single-work):** `W2963953509` (`cited_by_count=19`, `2026:1, 2025:1, 2024:4, 2023:1, 2022:3, 2021:1, 2020:1, 2019:3, 2018:2, 2017:2`). `OA filter=cites:W2963953509` → **`HTTP 429`** (daily unauth budget, resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`6/6` `200 OK`) & `Zenodo` (`6/6` `200 OK` — closes `4/5` timeout residual!)
- **DataCite:** `"1511.08334"` (`0`), `"CONCUR.2016.11"` (`0`), `"WISL" AND "EXPTIME"` (`0`), `"heterogeneous multidimensional" AND "games"` (`2`: self pair), `"window mean-payoff" AND "Boolean"` (`6`: `CONCUR.2026.36`/`2605.12191`, `CONCUR.2025.16`/`2405.18048`, self `CONCUR.2016.11`), `"Hautem" AND "window"` (`4`: `1606.01831`/`1609.05952` window parity + self pair).
- **Zenodo (zero timeouts after retry!):** `"1511.08334"` (`0`), `"CONCUR.2016.11"` (`0`), `"window mean-payoff" AND "Boolean"` (`0`), `"heterogeneous multidimensional" AND "games"` (`0`), `"Hautem" AND "window"` (`0`), `"Emerson-Lei" AND "window mean-payoff"` (`200/0` on retry).

### 4. GitHub REST API (unquoted, `6/6` `200 OK`), `Palomar`, `HexagonMath`, `HAL`, `arXiv` & Web
- **`GitHub`:** `search/issues`: `1511.08334` (`0`), `CONCUR.2016.11` (`0`), `Bruyere Hautem Raskin` (`0`), `window mean-payoff Boolean` (`20`, top 5 unrelated noise); `search/repositories`: `1511.08334` (`0`), `window mean-payoff Boolean` (`0`).
- **`Palomar` CC0 API (`5/5` `200 OK`):** `1511.08334`, `window mean-payoff`, `WISL`, `Bruyere`, `Hautem` → all **`0`**.
- **`HexagonMath` (`4/4` `200 OK`, `?q=`):** `window mean-payoff`, `Bruyere`, `Hautem`, `1511.08334` → all **`0`**.
- **`HAL` (`3/3` `200 OK`):** `"1511.08334"`, `"window mean-payoff" AND "Boolean"`, `"heterogeneous multidimensional" AND "games"` → all **`0`**.
- **`arXiv` (`tools/arxiv_fetch.py query`):** `("window mean-payoff" OR WISL) AND (Boolean OR EXPTIME OR EXPSPACE OR "Emerson-Lei")` → `3` (`2605.12191v3`, `2405.18048v4`, self `1511.08334v3`); `au:Hautem` timed out (disclosed).
- **`search_web` (`6` queries):** Quentin Hautem 2018 PhD thesis (`orbi.umons.ac.be` not accessed — TLS cert error not bypassed; no external mirror or Boolean-`WISL` resolution indexed), `"window mean-payoff" "Boolean" EXPTIME/EXPSPACE 2016..2026`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`0`), `site:d-nb.info` (Brázdil et al. stability — distinct), `"On the Complexity of Heterogeneous Multidimensional" 2025/2026/WRS`. Zero explicit resolutions found.

## Disclosed Residuals
1. **Quentin Hautem 2018 UMONS PhD thesis** (*The Complexity of Combining Objectives in Two-Player Games*, `orbi.umons.ac.be` self-signed TLS — not bypassed; no OA mirror found).
2. **`OA filter=cites:W2963953509` (`HTTP 429`):** daily unauth budget (resets ~`2026-12-22T04:40Z`); `c=19` (`2026:1`, `2025:1` accounted for).
3. **`S2[CONCUR.2016.11]` & `S2[BFRT24]`** `429` (covered via `S2[1511.08334] 18/18` & `OCv2`), **`arXiv` `au:Hautem`** read timeout, **`DBLP` Anubis/empty** (not bypassed).
