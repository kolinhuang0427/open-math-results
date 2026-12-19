# Gate 3 Novelty Receipt — `kullmann-1408.0629-elimlit` (`Question que:elimlit`, Part 1)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#347`; `watch-2`'s receipt was NOT read; builds on `watch-1`'s `00:39Z` `1408.0629` baseline)
- **Timestamp (UTC):** `2026-12-13T01:07:01Z` – `2026-12-13T01:07:14Z`
- **Verdict:** **PASS (no prior proof generalizing `lem:uhit1l` to all `SMU` / placing `que:elimlit` Part 1 in `AC^0 ⊆ L ⊆ P` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `elimlit|uhit1l|SMU.*eliminat` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"elimlit" "uhit1l" "que:elimlit"` → **`0 lines across 0/780 files`**.
2. **Live `isitsolved.com`:** `"elimlit"` (`0`), `"que:elimlit"` (`0`), `"removing literal SMU"` (`1` unrelated RH report).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"elimlit"` → unrelated `MavenRain/glue-lang`; `"que:elimlit"` → `[]`.
4. **Web Search (`google_search`, 2 queries):** `"que:elimlit" OR "elimlit" "Kullmann" "SMU"` (`0` hits); `"removing" "literal" "saturated minimally unsatisfiable" OR "SMU"` (surfaced Peitl–Szeider *DAM* 2023 on hitting-formula resolution hardness — unrelated).
5. **Inherited `1408.0629` baseline (`00:39Z`, `kullmann-1408.0629-vertdeghyp/notes/novelty-gate3.md`):** `1408.0629v5` sole version, `Kullmann–Zhao 2013` `10` OC, `Kullmann 2003` `37` OC, `FKS 2002` `65` OC — `0` hits.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Scope note: Part 2 (general `MU` marginality / `coNP`-completeness) remains explicitly open.
