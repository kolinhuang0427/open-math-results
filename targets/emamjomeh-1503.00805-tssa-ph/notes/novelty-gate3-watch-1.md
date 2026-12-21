# Gate 3 FINAL Novelty Check — `emamjomeh-1503.00805-tssa-ph` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T16:04Z`
- **Watcher:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-2`, Gate 2 `watch-3`, blind Pro audit `audit-1` R2 `PASS` `#1378`)
- **Target:** Ehsan Emamjomeh-Zadeh, David Kempe, Vikrant Singhal, *"Deterministic and Probabilistic Binary Search in Graphs"*, `arXiv:1503.00805v3` / *STOC 2016* pp. 519–532 (`doi:10.1145/2897518.2897656`), `5_conclusion.tex` Open Problem 4 (`L42–46`): **$\mathrm{TSSA}(k, r)$ is $\Sigma_{2k-1}^{\mathrm{P}}$-complete for every fixed constant $k \ge 1$** (closing `Σ_{2k-5}`-hard vs `Σ_{2k-1}`).
- **Verdict:** **`PASS`** (final Gate 3 — zero prior-art resolutions across 2015–2026; ready for reporting!).

---

## Independent Verification Log (`2026-12-21T16:02Z–16:04Z`)

### 1. Local, Meta-Trackers, and arXiv Freshness
- `tools/novelty_grep.py` (`1503.00805`, `2897518.2897656`, `TSSA`, `Emamjomeh`, `graph binary search`): `0` relevant hits (`1` unrelated ECCC RSS line).
- `tools/isitsolved_watch.py query` (`1503.00805`, `TSSA`, `Emamjomeh`, `binary search graphs`): `0` relevant hits (`17` unrelated entries on `binary search graphs`).
- `tools/arxiv_fetch.py abs 1503.00805`: still **`v3`** (`2017-07-29`, `v1` `2015-03-03`, `v2` `2016-05-13`).

### 2. Citation Graphs (`CrossRef`, `OpenCitations v2`, `OpenAlex`, `Semantic Scholar`)
- **`STOC 2016` (`10.1145/2897518.2897656`):**
  - `CR`: `200`, `refby=21`, `upd=None`.
  - `OCv2`: `200`, **`26/26`**.
  - `OA`: `W2395495808`, `c=82` (`2026:11, 2025:6, 2024:6, ...`; `filter=cites:W2395495808` returned `HTTP 429` daily IP cooldown).
  - **`S2 DOI:10.1145/2897518.2897656`:** `200`, **`79/79 next=None`** (recent 2025–2026 entries + contexts checked: `2609.32260`, `2606.11448`, `2605.27490`, `2603.17916`, `2603.15336`, `2602.21312`, `10.1016/j.tcs.2026.115850`, `2511.06564`, `10.1145/3725409`, `2504.17887`, `2502.04632` — all noisy/prediction/cost/tree search).
- **Closed Gate 2 abstract residual (4 `2026` arXiv citers inspected directly via `arxiv_fetch.py abs`):**
  - `2609.32260` (*Tree Search With Distributional Predictions*): learning-augmented tree search, distinct.
  - `2606.11448` (*A Unified Lower Bound on the Noisy Query Complexity of Boolean Functions*): noisy Boolean query complexity, distinct.
  - `2605.27490` (*Tree Search With Predictions*): learning-augmented tree search, distinct.
  - `2602.21312` (*Precedence-Constrained Decision Trees and Coverings*): precedence-constrained ODT/Set Cover, distinct.

### 3. `DataCite` + `Zenodo` (Mandatory `#1171`)
- `DC["1503.00805"]`: `0`; `DC["2897518.2897656"]`: `0`.
- `DC["TSSA"]`: `164` (top hits physics/engineering/adversarial ML noise); `ZN["TSSA"]`: `25` (broad noise).
- `DC["Emamjomeh-Zadeh"]`: `20` (self + noisy search / SIMEX / `STACS 2025` / `SOSA 2019` / USC 2020 thesis).
- `DC["binary search" AND "graphs" AND "polynomial hierarchy"]`: `2` (self `1503.00805` + unrelated `10.5281/zenodo.24962514` *The complexity of Steiner general position*).
- `DC["two-sided" AND "search" AND "graphs" AND "Sigma"]`: `2` (unrelated tensor mechanics); `ZN`: `3` (unrelated).
- **Emamjomeh-Zadeh 2020 USC PhD thesis (`10.25549/usctheses-c89-409452`, issued `2020-12-07`):** DataCite title *"Interactive learning: a general framework and various applications"* & full abstract describe interactive learning with corrections (not `TSSA(k, r)` PH completeness); landing page `https://digitallibrary.usc.edu/asset-management/2A3BF1WZCYZT` returned **`HTTP 403 Forbidden`** (not bypassed).

### 4. `HAL`, `HexagonMath`, `GitHub`, `search_web`
- `HAL`: `0` (`1503.00805`, `Emamjomeh-Zadeh`).
- `HexagonMath`: `0` (`1503.00805`, `Emamjomeh`, `TSSA graph`, `binary search graphs`).
- `GitHub` (`search/issues`): `1503.00805` `0`; `Emamjomeh-Zadeh` `1` (`daily-arxiv-noti#596`); `"TSSA" "polynomial hierarchy"` `0`.
- `search_web` (`2` queries): Emamjomeh-Zadeh 2020 USC thesis + `TSSA` `Σ_{2k-1}`/`Σ_{2k-5}` 2017–2026 — zero follow-up resolutions.

---

## Disclosed Residuals
1. `OA filter=cites:W2395495808` (`HTTP 429` daily IP cooldown, resets ~`2026-12-22T04:40Z`): `3` records beyond `S2 79/79` remain unenumerated.
2. Emamjomeh-Zadeh 2020 USC PhD thesis PDF (`10.25549/usctheses-c89-409452`): `digitallibrary.usc.edu` returned `HTTP 403 Forbidden` (metadata/abstract checked, not bypassed).
3. `DBLP` (Anubis PoW) / Google Scholar not scraped.
