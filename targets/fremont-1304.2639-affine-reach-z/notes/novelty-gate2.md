# Gate 2 Novelty Receipt — `fremont-1304.2639-affine-reach-z`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-13T00:32:55Z` – `2026-12-13T00:44:05Z`
- **Verdict:** **PASS (no prior `PSPACE`-completeness proof for stateless 1D `AffineReach_Z` or `AffineReach_N` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `696` files incl. Sweep 5 & `watch-3b` Sweep 4):**
   - `RESULTS.md` line `7015` is unrelated (`DAG-GEN`).
   - `novelty_grep.py` for `"1304.2639" "1905.05114" "AffineReach" "affine reachability" "Fremont" "1-dimensional affine" "univariate affine"` → **`0 lines across 0/696 files`**.
2. **Live `isitsolved.com`:** `"1304.2639"` (`0`), `"1905.05114"` (`0`), `"Fremont"` (`0`), `"affine reachability"` (`2` unrelated bent-function/Erdős-160 hits).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"1304.2639"` (`[]`), `"1905.05114"` (`[]`), `"AffineReach"` (`[]`).
4. **Live arXiv API:** `all:"1304.2639" OR all:"1905.05114" OR (all:"affine" AND all:"reachability" AND all:"PSPACE" AND all:"integers")` → `total=4`: `2509.02371v1` (continuous Petri nets), `1909.12386v3`/`1909.02579v5` (affine VASS), `1905.05114v3` (source paper leaving stateless `AffineReach_Z` open).
5. **OpenCitations + Crossref Citation Sweeps:**
   - **`FGH13` (`10.1007/978-3-642-40313-2_37`, `16` total, all `5` post-2022 resolved):** `2301.09502v8`/`lmcs-21(2:21)2025`/`LICS'23` (*Identity Problem in special affine group of Z^2*), `10.1145/3632872` (polynomial invariants), `10.1007/s10703-024-00444-3` (porous invariants — Table 1 notes 1D affine decidable).
   - **`Jaax–Kiefer` (`10.4230/LIPIcs.MFCS.2020.49`, `1` total):** `10.1007/s00224-023-10132-0` (unrelated b-coloring). Also `10.1007/978-3-031-72621-7_10` (`1` citer: `10.1007/978-3-032-09524-4_6`, 2D RHPCD co-NP-hard).
6. **Web Search (`google_search`, 3 queries):** Confirmed `1905.05114v3` proves *stateful* 1-register affine reachability `PSPACE`-complete while explicitly leaving *stateless* `AffineReach_Z` open between `NP` and `PSPACE`.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Remaining pre-2023 `FGH13` citers and paywalled proceedings without arXiv/DOI indexing.
