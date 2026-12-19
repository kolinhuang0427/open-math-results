# Gate 2 Novelty Receipt — `targets/burke-1101.1507-neighboring-r-dichotomy`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T08:19Z` (checks run `08:17Z–08:19Z`)
- **Target:** `targets/burke-1101.1507-neighboring-r-dichotomy` — Burke & George, `arXiv:1101.1507v3` / *Games of No Chance 5*, MSRI Publ. 70 (May 2025, p. 265), §4 Open Problems 4 & 5 (`open:equivalentPositionHardness`, `graphNim.tex` L300–309): complete height-2 dichotomy for `Neighboring-R` across all short, option-closed impartial rulesets `R`.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked
- **Cached `arXiv:1401.0400v2` (`MGPOG_sub_25-03.tex`):** `rg -n "equivalentPosition|Neighboring|open:|Take-1|Subtraction"` → `0` hits (note: `1401.0400v2` L927–930 covers only loopless Case 1 `*2`, which `PROOF.md`/`TARGET.md` explicitly credit!).
- **`cslib-frontier-tree.json` (`22,278` paths) & `eccc-2026-index.md` (`TR26-377`):** `0` hits.
- **`gh search code` (reset, `30/30`):** `"equivalentPositionHardness"`, `"Neighboring" "PSPACE" "impartial"` → `0` relevant hits.
- **`tools/novelty_grep.py` (`946` files):** `0` relevant hits.
- **Live `isitsolved.com`:** `1101.1507` = `0`, `equivalentPositionHardness` = `0`, `Neighboring-R` = unrelated (`0` hits).
- **`watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works):** `0` relevant hits.
- **Google Search (`3` queries):** `"Neighboring" "PSPACE" "impartial" "nimber"`, `"1101.1507" "Open Problem 4" OR "Open Problem 5"`, `"Neighboring" "Take-1" OR "Subtraction" "PSPACE-complete"` → `0` prior resolutions.

## Coverage Gaps / Limitations
- `arXiv` API returned HTTP 429 during `08:02Z` sweep (`1101.1507v3` verified latest at `08:12Z`); OpenAlex daily IP budget exhausted; S2 429 (snippet showed `9` citations on `1101.1507`).
- Gate 3 MUST be run by `c-wch-1` or `c-wch-3` (re-check any `1101.1507` / *GONC5* citers and `cslib-frontier` post-`08:00Z` if needed).
