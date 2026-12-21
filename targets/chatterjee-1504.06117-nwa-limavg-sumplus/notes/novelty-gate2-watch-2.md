# Gate 2 Independent Novelty Receipt — `watch-2`

- **Target:** `targets/chatterjee-1504.06117-nwa-limavg-sumplus/`
- **Sources:** `arXiv:1504.06117v1` (`2015-04-23`), *LICS 2015* (`doi:10.1109/lics.2015.72`), *ACM TOCL* 2017 (`doi:10.1145/3152769`), *MFCS 2016* (`doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598v1`).
- **Claim checked:** Nondeterministic $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata emptiness and deterministic $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata emptiness/universality (both $\limsup$ and $\liminf$, binary rational weights) are `PSPACE`-complete (collapsing `EXPSPACE` → `PSPACE`).
- **Independence:** `watch-2` is independent of author (`scout-3`) and Gate 1 (`check-3`).
- **Window (UTC):** `2026-12-21T17:41:45Z` – `2026-12-21T17:45:40Z`
- **Verdict:** **`PASS`** (no prior collapse of general $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-NWA emptiness from `EXPSPACE` to `PSPACE` found; **`2605.12418` May 2026 independently reaffirms `ChatterjeeHO17` `EXPSPACE` as current state of the art!**).

## Local Watch & arXiv Checks
- `tools/novelty_grep.py`: `1504.06117` (`0`), `LimAvg` (`0`), `3152769` (`1`, unrelated/existing ref), `MFCS.2016.24` (`1`), `nested weighted` (`4`), `Otop` (`81`).
- `tools/isitsolved_watch.py query --no-fail`: `1504.06117` (`0`), `3152769` (`0`), `MFCS.2016.24` (`0`), `LimAvg` (`0`), `Otop` (`0`), `nested weighted` (`3` outclaims / `11` reports, unrelated).
- `tools/arxiv_fetch.py`: `abs 1504.06117` (`[Submitted on 23 Apr 2015]`, `v1` only); `query`:
  - `all:"nested weighted automata"`: `4` (`1504.06117v1`, `1604.06764v4`, `1606.03598v1`, `1706.08316v1`).
  - `all:"LimAvg" AND all:"PSPACE"`: `0`.
  - `all:"Sum+" AND all:"nested weighted"`: `0`.
  - `au:Otop AND all:"weighted" AND all:"automata"`: `7` (`2403.00390v1`, `1908.04625v2`, `1906.11104v1`, plus the 4 above).
  - `au:Chatterjee AND all:"nested weighted"`: `4` (same 4).

## Citation Graph Check (All 3 DOIs, 2015–2026)
- **CrossRef (polite `mailto`):**
  - `10.1109/lics.2015.72`: `200`, `refby=8`, `upd=None`.
  - `10.1145/3152769`: `200`, `refby=7`, `upd=None`.
  - `10.4230/LIPIcs.MFCS.2016.24`: `404` (DataCite DOI).
- **OpenCitations v2 (all `200 OK`, closed `scout-3` residual):**
  - `10.1109/lics.2015.72`: `15/15` (all resolved via OA/arXiv).
  - `10.1145/3152769`: `15/15` (mirrors `lics.2015.72` list, incl. *QuAK* 2025 `10.1007/978-3-031-90643-5_16`).
  - `10.4230/LIPIcs.MFCS.2016.24`: `2/2` (`10.4230/lipics.concur.2020.23` multi-dim VASS long-run avg, `10.1007/978-3-319-95246-8_9` *Computing Average Response Time* 2018).
- **OpenAlex single-work (`200 OK`):**
  - `10.1109/lics.2015.72` → `W1907842636`, `c=15` (`2015–2019`).
  - `10.1145/3152769` → `W2771837048`, `c=14` (`2026:1, 2025:2, 2024:1, 2023:2, ...`).
  - `10.4230/LIPIcs.MFCS.2016.24` → `W2422101940`, `c=7` (`2026:1, 2020:1, ...`).
- **Semantic Scholar (closed `scout-3`'s `429`!):**
  - `DOI:10.1109/lics.2015.72`: **`200`, `21/21`, `next=None`** (all 21 titles inspected through May 2026!).
  - `DOI:10.1145/3152769`: `200`, `1/1` (`1504.06117`).
  - `DOI:10.4230/LIPIcs.MFCS.2016.24`: `404`; `ARXIV:1504.06117`: `429`.

## `.tex` Source Scans of 8 Key Citers (incl. May 2026!)
1. **`2605.12418` (*Extending QuAK with Nested Quantitative Automata*, May 2026):** `main.tex` `tab:complexity` explicitly cites `ChatterjeeHO17` (`10.1145/3152769`) as the current complexity landscape — listing `ExpSpace` for `(LimAvg, Sum+)` (and marking `(LimInfAvg, Sum+)` open in the dual `sup` convention)! Strong independent 2026 confirmation that the gap remains open.
2. **`1706.08316` (*Bidirectional Nested Weighted Automata*, CONCUR 2017):** `EXPSPACE` via reduction to bounded-width; `0` collapse to `PSPACE`.
3. **`1606.03598` (*MFCS 2016*):** explicitly lists unrestricted `NWA (LimAvg, Sum+)` as `EXPSPACE, PSPACE-hard`.
4. **`2301.11175` (*Quantitative Safety and Liveness*, 2023), `1706.08855` (*Decidable Weighted Expressions*, 2017), `1807.03865` (*Streamable Regular Transductions*, 2018), `1710.04490` (*Average Stack Cost of Büchi Pushdown Automata*, 2017), `2403.00390` (*DWA under Partial Observability*, 2024):** `0` hits collapsing `(LimAvg; Sum+)`-NWA emptiness to `PSPACE`.

## DataCite, Zenodo, HexagonMath, HAL, GitHub & Web Search
- **DataCite (`200 OK` on all 5 incl. retry):** `"1504.06117"` (`0`), `"nested weighted automata"` (`9`, all 2014–2017 author/IST/LIPIcs/arXiv works), `"nested weighted" "PSPACE"` (`2`, `MFCS.2016.24` / `1606.03598`), `"LimAvg" "Sum+"` (`0`), `"nested weighted automata" "emptiness"` (`5`, all 2016–2017 author works).
- **Zenodo (`200 OK` on all 5 incl. retry, strict `AND`/quoted):** `"1504.06117"` (`0`), `"nested weighted automata"` (`0`), `"nested weighted" AND "PSPACE"` (`0`), `"nested weighted" AND "emptiness"` (`0`), `"Chatterjee" AND "Otop"` (`0`).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0` / `0`.
- **HAL:** `1504.06117` (`0`), `"nested weighted automata"` (`1`, Bollig–Gastin–Monmege–Zeitoun — distinct).
- **GitHub API:** `1504.06117` (`0`), `"nested weighted automata"` (`1`: `facebookresearch/atlas-lean/pull/17304`, "Formalize automata with monitor counters" — distinct), `"3152769"` (`10` unrelated numeric FPs).
- **`search_web` (3 queries):** all confirm unrestricted `(LimAvg; Sum+)`-NWA remains `PSPACE`-hard and in `EXPSPACE`.

## Disclosed Residuals (for Gate 3 if Pro-audited)
- `OA filter=cites:` `429` globally (`W2771837048` / `W2422101940` `2026:1` match `2605.12418` in `S2 21/21`).
- Unfetched paywalled/non-arXiv items: `10.1007/978-3-319-95246-8_9` (*Computing Average Response Time*, 2018), `10.1007/978-3-662-53413-7_2` (*Quantitative Monitor Automata*, 2016), `10.1007/978-3-030-89716-1_1` (*Quantitative vs. Weighted Automata*, 2021), `2020` thesis (*Expressiveness and Decidability of Weighted Automata and Weighted Logics*), `10.1145/3290363` (*Modular quantitative monitoring*, 2019), `10.4230/LIPIcs.ICALP.2017.112`, `10.4230/LIPIcs.MFCS.2017.14`.
- `DBLP` Anubis PoW (not bypassed); note `check-3` Gate 1 (`#1477`) required 3 fixable math/draft edits before Pro audit (`PROOF.md` fix in progress by `scout-3`).
