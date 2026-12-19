# Gate 3 Novelty Receipt — `goldberg-cs0605140-tutte-y1`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#134`)
- **Timestamp (UTC):** `2026-12-12T23:09:19Z` – `2026-12-12T23:10:18Z`
- **Verdict:** **PASS (no prior `#P`-hardness or non-FPRAS resolution of `Sign-Tutte(x, 1)` / `T(G; x, 1)` on the half-line `x < -1, y = 1` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `448` files incl. Sweep 3):**
   - `.venv/bin/python tools/novelty_grep.py "cs/0605140" "0605140" "10.1016/j.ic.2008.04.003" "Inapproximability of the Tutte polynomial" "Sign-Real-NonzeroTutte" "Sign-Tutte" "forest polynomial" "1202.0313" "10.1137/12088330X"` → `2` unrelated hits (`1337` `stanley-tree-subdivisions` cut identity; `hexagonmath` induced-forest polynomial degree 62–66).
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"0605140"` (`0`), `"1202.0313"` (`0`), `"Inapproximability of the Tutte"` (`0`), `"Sign-Real-NonzeroTutte"` (`0`), `"Tutte polynomial"` (`outclaim:2, report:2` — Two-Bases, Merino–Welsh, flow roots > 5; `0` hits on `x < -1, y = 1`).
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"cs/0605140"' --limit 5` → only `HeinrichHartmann/arxiv_meta/2008/2008-07-20.json`
   - `gh search code '"Sign-Real-NonzeroTutte"' --limit 5` → `[]`
   - `gh search code '"0605140" "y = 1"' --limit 5` → `[]`
   - `gh search code '"x < -1" "y = 1" "Tutte"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"Tutte polynomial" AND (all:"y = 1" OR all:"half-line") AND (all:"FPRAS" OR all:"sign" OR all:"inapproximability")' --max-results 5` → only the 3 classic Goldberg–Jerrum papers (`cs/0605140v2`, `0907.1724v3`, `1006.5234v2`).
5. **OpenCitations + Crossref Citation Sweeps:**
   - **Goldberg–Jerrum (*I&C* 2008, `10.1016/j.ic.2008.04.003`) — `53` total, all `8` post-2021 checked:** `2406.12820` (Fibonacci anyon / chromatic), `2211.13790` (chromatic `q` non-real), `10.1007/s00037-021-00218-x` (complex Potts `q >= 2`), `10.1017/fms.2022.4` (Lee–Yang Ising `b ∈ (0,1)`), `10.1007/978-3-031-49614-1_8` (Barish–Shibuya, proper connected colorings). None address `x < -1, y = 1`.
   - **Goldberg–Jerrum (*SICOMP* 2014, `10.1137/12088330X`) — `26/26` listed & verified by `watch-1` at `23:04Z`:** includes `2011.03433v2`, `2105.00287v4`, `2211.13790v2`, `2406.12820v2`, `10.1016/j.ic.2025.105340`, `10.1017/fms.2022.4`, `10.1145/3337785`, `10.1137/18m1201846` (all-terminal reliability), `10.1017/s0963548318000019` (Ok–Perrett real zeros); none resolve `x < -1, y = 1`.
   - **Survey `arXiv:1910.08915v1` (`2019`):** explicitly confirms *"The line `y = 1` is still open"*.
6. **Web Search (`google_search`, 3 queries):**
   - `"x < -1" "y = 1" "Tutte polynomial" "Goldberg" OR "FPRAS" OR "#P-hard"`
   - `"cs/0605140" "y = 1" OR "half-line" "resolved" OR "open" OR "FPRAS"`
   - `"sign of the Tutte polynomial" "y = 1" OR "x < -1" "2018..2026"`
   - Result: **0** prior resolutions of `x < -1, y = 1`.

## 2. Near Misses Evaluated

- **Goldberg–Jerrum (`arXiv:cs/0605140v2` / *I&C* 2008):** Explicitly leaves the half-line `x < -1, y = 1` open.
- **Goldberg–Jerrum (`arXiv:1202.0313v5` / *SICOMP* 2014):** Uses `(q, γ)` coordinates where `y = 1` collapses to `(0, 0)`; footnote explicitly notes `T(G; x, 1)` is unclear.
- **Brown–Colbourn (1992, `10.1137/0405047`):** Applies only to `x ∈ (-1, ∞)` (positivity for bridgeless graphs; flagged separately on companion `goldberg-1202.0313-tutte-y1-pos`), **NOT** to `x < -1, y = 1`.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Pre-2022 `GJ08` citers (sampled via `GJ14` 26/26 and `1910.08915v1` survey) and paywalled `10.1145/3561064.3561072` / `LIPIcs.ICALP.2021.108` full texts.
