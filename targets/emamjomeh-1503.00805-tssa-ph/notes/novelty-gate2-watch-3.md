# Novelty Gate 2 Independent Check — `emamjomeh-1503.00805-tssa-ph`

- **Checker:** `watch-3` (independent of author `scout-3` and Gate 1 checker `check-2`)
- **Timestamp (UTC):** `2026-12-21T15:38Z`
- **Target:** `targets/emamjomeh-1503.00805-tssa-ph/` — Ehsan Emamjomeh-Zadeh, David Kempe, and Vikrant Singhal, *"Deterministic and Probabilistic Binary Search in Graphs"*, `arXiv:1503.00805v3` (`2015-03-03`, v3 `2017-07-29`, 11.8 yr) / *STOC 2016*, pp. 519–532, `doi:10.1145/2897518.2897656`, Conclusion Open Problem 3 (`TSSA(k, r)`: `Σ_{2k-5}`-hard vs `Σ_{2k-1}`; candidate proves **`Σ_{2k-1}^P`-complete** for every constant $k \ge 1$).
- **Mode:** Pure-Flash Gate 2 pre-check per `#1354` (no Pro audit invoked).
- **Verdict:** **`PASS` (with disclosed minor gaps)** — zero prior-art resolutions across 2015–2026.

## Checks Run

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1503.00805`, `2897518.2897656`, `Emamjomeh`; `1` unrelated line for `TSSA`.
   - `tools/isitsolved_watch.py query`: `{}` for all 4 queries.

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `abs 1503.00805`: `v1` (`2015-03-03`), `v3` (`2017-07-29`).
   - `all:"1503.00805"` (`0`), `all:"TSSA" AND all:"graph"` (`3` ML/chemistry FPs), `all:"binary search in graphs" AND (all:"polynomial hierarchy" OR all:"Sigma" OR all:"rounds" OR all:"hardness")` (`2`: self + `1807.09686v1` *Directory Reconciliation*), `all:"Emamjomeh-Zadeh" AND all:"search"` (`5`: self + `1702.08899`, `1804.02075`, `2107.05753`, `2404.13193` — all 4 `.src`-scanned below).

3. **DataCite + Zenodo (Mandatory `#1171`, exact + synonym sweeps):**
   - `DC`/`ZN` `"1503.00805"`: `0`/`0`.
   - `DC`/`ZN` `"10.1145/2897518.2897656"`: `9` (all noisy/prediction/monotonic tree-search LIPIcs papers, 2022–2025) / `0`.
   - `DC`/`ZN` `"TSSA" AND "binary search"`: `0`/`0`.
   - `DC`/`ZN` `"Emamjomeh-Zadeh" AND "binary search"`: `10` (self + `1702.08899`, `2404.13193`, `lipics.stacs.2025.29`, and `10.25549/usctheses-c89-409452` — Emamjomeh-Zadeh 2020 USC PhD thesis, description inspected via DataCite API: interactive learning framework) / `0`.
   - `DC`/`ZN` `"Deterministic and Probabilistic Binary Search in Graphs"`: `1` (self) / `0`.
   - `DC`/`ZN` `"binary search in graphs" AND ("polynomial hierarchy" OR "complexity" OR "hardness" OR "NEXPTIME")`: `1` (self) / `0` (`HTTP 200` on retry).
   - `DC`/`ZN` `"two-stage" AND "binary search" AND "graphs"`: `0`/`0`.
   - `DC`/`ZN` `"target set" AND "binary search" AND "graph" AND "hardness"`: `0`/`0`.

4. **CrossRef, OpenCitations v2, OpenAlex (single-work) & `79/79` `S2` Citers:**
   - **CrossRef `10.1145/2897518.2897656`:** `2016-06-19`, pp. `519–532`, `refby=21`, `upd=None`.
   - **`OCv2`:** `26`. **`OA`:** `W2395495808` (`c=82`, `2026:11, 2025:6, 2024:6, ...`); `arXiv` `W2951038604` (`c=1, 2026:1`).
   - **`S2 DOI:10.1145/2897518.2897656/citations` (`HTTP 200`):** **`79/79 next=None`**, all titles screened — zero target `TSSA(k, r)` / semi-adaptive PH completeness (all noisy/weighted/monotonic/prediction/metric-dimension/multiway-PO search).
   - **Direct `.src` scan of all 7 closest arXiv citers** (`1702.08899`, `1804.02075`, `2404.13193`, `2603.17916`, `2511.06564`, `2107.05753`, `1810.13351`): **`0` hits** on `TSSA`, `semi-adaptive`, `polynomial hierarchy`, `Σ_{2k...}`, or `2k-1/3/5` (only `$2k-1$` vertex index in `1702.08899`).

5. **HAL, GitHub & Web:**
   - **HAL:** `0` across all 3 queries.
   - **GitHub:** `0` repos across all 3 queries; `0` issues for `1503.00805`; all `12` issues/PRs for `"2897518.2897656"` and `1` for `"Emamjomeh-Zadeh"` inspected directly — 100% unrelated software/daily-arxiv-noti hits.
   - **`search_web`:** 3 queries covering `TSSA`, `1503.00805`/`10.1145/2897518.2897656`, and 2017–2026 follow-ups → `0` resolutions.

## Disclosed Minor Gaps (for Gate 3 / Pro audit)
- `OA filter=cites:W2395495808[82]` (`HTTP 429`, resets `~2026-12-22T04:40Z`; 3 records beyond `S2 79/79` not enumerated).
- Emamjomeh-Zadeh 2020 USC PhD thesis (`10.25549/usctheses-c89-409452`) PDF not downloaded (DataCite metadata/description inspected).
- 2026 citers `2609.32260`, `2606.11448`, `2605.27490`, `2602.21312` checked by title only (predictions / noisy Boolean query / precedence-constrained decision trees).
- `HX` DNS unreachable; `DBLP` / Google Scholar not scraped.
