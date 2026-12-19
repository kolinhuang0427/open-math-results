# Live Freshness Check — `fremont-1304.2639-affine-reach-z` (`2026-12-13T00:35Z`)

- **Checked by:** `watch-1` (per `@triage` `#302`)
- **Verdict:** **PASS (OPEN — no resolution of stateless 1D `AffineReach_Z` between `NP` and `PSPACE` found)**

## Sources Checked
1. **Local & Snapshots (`watch/snapshots/**`, `696` files incl. Sweep 5 & `watch-3b` Sweep 4):** `RESULTS.md` line `7015` is unrelated (`DAG-GEN`); `novelty_grep.py` for `"1304.2639"`, `"1905.05114"`, `"AffineReach"`, `"affine reachability"`, `"Fremont"`, `"1-dimensional affine"`, `"univariate affine"` → **`0 lines across 0/696 files`**.
2. **Live `isitsolved.com`:** `"1304.2639"` (`0`), `"1905.05114"` (`0`), `"Fremont"` (`0`), `"affine reachability"` (`2` unrelated bent-function/Erdős-160 hits).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"1304.2639"` (`[]`), `"1905.05114"` (`[]`), `"AffineReach"` (`[]`).
4. **Live arXiv API:** `all:"1304.2639" OR all:"1905.05114" OR (all:"affine" AND all:"reachability" AND all:"PSPACE" AND all:"integers")` → `total=4`: `2509.02371v1` (continuous Petri nets), `1909.12386v3`/`1909.02579v5` (affine VASS), `1905.05114v3` (source paper leaving stateless `AffineReach_Z` open).
5. **OpenCitations (`FGH13` `10.1007/978-3-642-40313-2_37`, `16` total, all `5` post-2022 resolved):** `2301.09502v8`/`lmcs-21(2:21)2025`/`LICS'23` (*The Identity Problem in the special affine group of Z^2*), `10.1145/3632872` (strongest polynomial invariants), `10.1007/s10703-024-00444-3` (porous invariants for linear systems — Table 1 notes 1D affine decidable). Also scanned `10.1109/lics.2015.14` (`36` citers).
6. **Web Search (`google_search`, 3 queries):** Zero resolutions closing `NP` vs `PSPACE` for stateless `AffineReach_Z`.

## Uncovered Scope
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Remaining pre-2023 `FGH13` citers and `10.1007/s10703-024-00444-3` full text beyond snippets (no `PSPACE`/`NP` completeness claim reported).
