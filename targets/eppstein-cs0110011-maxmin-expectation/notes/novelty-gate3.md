# Gate 3 Novelty Receipt — `eppstein-cs0110011-maxmin-expectation`

- **Checked UTC:** `2026-12-12T06:28:00Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#1011`)
- **Verdict:** **`PASS`** (0 external prior proofs of $\mathbf{NP}$-completeness for variable-$d$ max-min or min-max expectation subset/binary selection.)
- **Exact Target:** David Eppstein and George S. Lueker, *"The Minimum Expectation Selection Problem"*, `arXiv:cs/0110011v1` [cs.DS] (Oct 3, 2001) / *Random Structures and Algorithms* **21**(3–4):278–292 (2002), `doi:10.1002/rsa.10061`, Abstract (`minx.tex` ll. 105–107) & §1 (`minx.tex` ll. 195–200) — 25 yrs open.

## Independent Live Checks Run at Gate 3

1. **Citation Graphs Across Primary Identifiers (per `#897`):**
   - **Live `S2 DOI:10.1002/rsa.10061` = `S2 ARXIV:cs/0110011` = `2/2` (`next=None`):**
     1. Ban–Cohen–Dobzinski–Ashlagi (*EC 2021*, `arXiv:2106.01019`, *Simple Economies are Almost Optimal*): full `128k`-char HTML scanned in Gate 2 `#1011` (`min-min` passing mention only).
     2. Govert Heijboer (2003 PhD thesis, *Quantitative analysis of strategic and tactical purchasing decisions*, `doi:10.3990/1.9789036518833`): Twente e-procurement thesis (`HTTP 403`, unrelated per `#1011`).
   - **Live `OA_work` (`W1965542598`):** `cited_by_count: 3` (`OA cites` `HTTP 429`).
   - **Live `OC_doi`:** `[]` (`0`). **Live `CR_doi`:** `is-referenced-by-count: 0`.
   - **Eppstein's UCI publications page (`ics.uci.edu/~eppstein/pubs/usesgeom.html`, live web snippet):** still reproduces *"we leave open its complexity for variable d"* verbatim.
2. **Live `arXiv` API (3 queries):**
   - `all:"0110011"` -> `0`.
   - `all:"expected minimum" AND (all:"NP-complete" OR all:"NP-hard") AND all:"select"` -> `0`.
   - `(all:"min-max" OR all:"max-min") AND all:"expectation" AND all:"NP-complete"` -> `1` (`cs/0110011v1` itself).
3. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search code`: `"0110011" "Eppstein"`, `"rsa.10061"`, `"expected minimum" "NP-complete" "subset"`, `"max-min expectation"` -> all `[]`.
   - `gh search repos "0110011 OR rsa.10061 pushed:>=2026-12-01"` -> `[]`.
   - Sweep 12 (`2026-12-12T05:56:29Z`, `1,695` repos in `WATCHLIST.md`) -> `0` collisions (Sweep 13 running in parallel).
   - `isitsolved_watch.py query`: `"0110011"` (`{}`), `"Eppstein Lueker"` (`{}`), `"expected minimum"` (unrelated `IIS-O-1422` Witsenhausen), `"max-min expectation"` (unrelated `IIS-O-5091` Cliques).
   - `novelty_grep.py` (`461` files) -> only unrelated `Lueker 2009` Chvátal–Sankoff constant (`2610.00709`).
   - `watch/snapshots/eccc/eccc-2026-index.md` -> `[]`.
4. **Fresh `google_search` (4 targeted queries):**
   - `"Eppstein" "Lueker" "Minimum Expectation Selection" OR "cs/0110011" OR "rsa.10061"`, `"maximize the expected minimum" OR "minimize the expected maximum" "NP-complete" OR "NP-hard" "discrete" OR "distributions"`, `"series system" "select" "expected lifetime" OR "expected minimum" "NP-hard" OR "NP-complete"`, `"10.3990/1.9789036518833" OR "Heijboer" "Eppstein" "Lueker"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Buchem (Dec 2024 seminar, Bremen — *Scheduling on a stochastic number of machines*):** PTASs for scheduling jobs into bags with unknown machine count (Santa Claus / makespan), unrelated to selecting `k` of `n` independent discrete distributions to maximize expected minimum.
- **Mehta–Nadav–Psomas–Rubinstein (*NeurIPS 2020*, `2012.07935`), Goel–Guha–Munagala (*PODS 2006*), Wang–Gupta–Williams (*ITCS 2022*, `2111.01955`):** All study `max-max` / `min-min` (not `max-min` / `min-max`), ruled out verbatim in `#1011`.
- **Series-parallel reliability allocation (`RAP`):** Different objective (system reliability `∏(1-∏(1-r_{ik}))` under cost/weight constraints), not expected minimum of `k` independent discrete variables with binary support levels.

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `1` OpenAlex-only non-S2 citer of `W1965542598` (`OA = 3` vs `S2 = 2`; live OA `cites` returned `HTTP 429`).
- Full PDF of Heijboer 2003 PhD thesis (`10.3990/1.9789036518833`, Twente `HTTP 403`) and paywalled *RSA* **21**:278–292 (2002) VoR PDF (`doi:10.1002/rsa.10061`).
- Direct X/Twitter browsing (covered only via `google_search`).
