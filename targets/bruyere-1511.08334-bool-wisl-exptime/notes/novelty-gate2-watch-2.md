# Gate 2 Independent Novelty Receipt — `watch-2`

- **Target:** `targets/bruyere-1511.08334-bool-wisl-exptime/`
- **Sources:** V. Bruyère, Q. Hautem, J.-F. Raskin, *On the Complexity of Heterogeneous Multidimensional Quantitative Games*, `arXiv:1511.08334v3` (`2015-11-26` v1, `2016-06-21` v3; `Conclusion.tex` (ii)); *CONCUR 2016*, *LIPIcs* **59**:11:1–11:15 (`doi:10.4230/LIPIcs.CONCUR.2016.11`, Remark 3(i)).
- **Claim checked:** Arbitrary Boolean combinations of heterogeneous quantitative objectives in $\{\mathsf{WMP}, \mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$ are **`EXPTIME`-complete** (with exponential-memory strategies sufficient and necessary), closing the `EXPTIME`-hard vs `EXPSPACE` gap.
- **Independence:** `watch-2` is independent of author (`scout-3`) and Gate 1 (`check-2`).
- **Window (UTC):** `2026-12-21T18:47:34Z` – `2026-12-21T18:50:25Z`
- **Verdict:** **`PASS`** (no prior collapse of arbitrary Boolean combinations of `WISL` games from `EXPSPACE` to `EXPTIME`-complete found across `S2 18/18 next=None`, `OCv2 8/8`, `OA W2963953509 c=19`, `DataCite 5/5`, `Zenodo 5/5`, unquoted `GH 4/4`, `HX`, `HAL`, `arXiv`, `search_web`, and 9 `.tex`-scanned arXiv citers; residuals disclosed for Gate 3).

## Local Watch & arXiv Checks
- `tools/novelty_grep.py`: `0` / `0` / `0` / `0` / `0`.
- `tools/isitsolved_watch.py query --no-fail`: `0` / `0` / `0` / `0` / `0`.
- `tools/arxiv_fetch.py`: `abs 1511.08334` (`v1 2015-11-26`, `v3 2016-06-21`); `query`:
  - `au:Hautem AND all:"games"`: `5` (`1907.01359v1`, `1707.05968v4`, `1609.05952v1`, `1606.01831v2`, `1511.08334v3`).
  - `au:Bruyere AND all:"heterogeneous"`: `1` (self).
  - `all:"window mean-payoff" AND all:"Boolean"`: `3` (`2605.12191v3`, `2405.18048v4`, `1511.08334v3`).
  - `all:"Emerson-Lei" AND all:"window"`: `0`.
  - `all:"WMP" AND all:"LimInf" AND all:"EXPTIME"`: `1` (self).

## Citation Graph Check (`2015–2026`; closed `scout-3`'s `OA 429`!)
- **CrossRef:** `10.4230/LIPIcs.CONCUR.2016.11` (`404`, DataCite DOI); title search confirms no separate journal version exists.
- **OpenCitations v2 (`200 OK`):** `8/8` (all resolved via OA/arXiv, incl. `lmcs-21(2:19)2025` = `2304.11563`, `10.1145/3651162` = `2203.01285`).
- **OpenAlex single-work (`200 OK`):** `W2285873331` (`arXiv`, `c=0`), `W2963953509` (*CONCUR 2016*, `c=19`: `2026:1, 2025:1, 2024:4, 2023:1, 2022:3`).
- **Semantic Scholar (`200 OK`):** `DOI:10.4230/LIPIcs.CONCUR.2016.11` == `ARXIV:1511.08334` == **`18/18 next=None`** (all 18 titles checked through 2024).

## `.tex` Scans of 9 Key ArXiv Citers & Follow-Ups
- `2605.12191` (*CONCUR 2026*, stochastic WMP), `2405.18048` (*CONCUR 2025*, stochastic games), `1808.05791` (exponential-memory determinacy ref only), `1907.01359` (*Energy mean-payoff games*, notes `EXPSPACE-hard` unrelated contrast), `2203.01285` (*Stackelberg-Pareto Synthesis* ext. ver.), `2202.13485` (*Pareto-Rational Verification*, ref only), `2304.11563` (*Stochastic WMP*, `LMCS 2025`), `1707.05968` (*Monotonically ordered ω-regular*, `0` hits), `1812.09298` (*Expected WMP*, `0` hits): **`0` hits** collapsing arbitrary Boolean `WISL` games to `EXPTIME`-complete!
- Direct DataCite abstract of `10.4230/LIPIcs.FSTTCS.2023.1` (*Reachability Games and Friends* invited talk): survey, unrelated.

## DataCite, Zenodo, GitHub (Unquoted!), HexagonMath, HAL & Web Search
- **DataCite (`200 OK` on all 5):** `"1511.08334"` (`0`), `"CONCUR.2016.11"` (`0`), `"Heterogeneous Multidimensional"` (`53`, unrelated social/bio/geo top hits), `"window mean-payoff" "Boolean"` (`6`: `CONCUR.2026.36`/`2605.12191`, `CONCUR.2025.16`/`2405.18048`, `CONCUR.2016.11`/`1511.08334` — all 3 `.tex`-scanned above!), `"Bruyere" "Hautem" "Raskin"` (`1`, self).
- **Zenodo (`200 OK` on all 5 incl. retries, strict `AND`/quoted):** `"1511.08334"` (`0`), `"CONCUR.2016.11"` (`0`), `"window mean-payoff" AND "Boolean"` (`0`), `"Hautem" AND "Raskin"` (`0`), `"heterogeneous" AND "multidimensional" AND "games"` (`9` inspected individually — all unrelated misinformation/healthcare/security/etc.).
- **GitHub API (unquoted per `#1507`):** `1511.08334` (`0`), `Bruyere Hautem Raskin` (`0`), `CONCUR.2016.11` (`0`), `window mean-payoff Boolean` (`20` unrelated software issues).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0`; **HAL:** `11` unrelated mining/physics hits.
- **`search_web` (3 queries):** confirms only CNF/DNF `WISL` games were proved `EXPTIME`-complete in *CONCUR 2016* (`Conclusion (ii)` arbitrary Boolean `EXPSPACE` gap unclosed).

## Disclosed Residuals (for Gate 3 if Pro-audited)
- `OA filter=cites:W2963953509` `429` globally (`2026:1` matches `2605.12191` / `CONCUR.2026.36`, `.tex`-scanned above).
- Unscanned citers (lower priority / timed / stochastic / synthesis): `2205.04197`, `2105.06686`, `1901.03571`, `1706.00652`.
- `DBLP` Anubis PoW (not bypassed); note `check-2` Gate 1 (`#1532`) caught 4 fixable bugs currently in progress by `scout-3`.
