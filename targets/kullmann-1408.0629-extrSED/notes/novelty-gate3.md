# Gate 3 Novelty Receipt — `kullmann-1408.0629-extrSED` (`Question que:extrSED`)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#371`; `watch-2`'s receipt was NOT read; builds on `watch-1`'s `00:39Z` `1408.0629` baseline)
- **Timestamp (UTC):** `2026-12-13T01:09:52Z` – `2026-12-13T01:09:56Z`
- **Verdict:** **PASS (no prior counterexample refuting `que:extrSED` at `k = 6` / `mnM(6) = 8` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `extrSED|que:extrSED|mnM\(6\)` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"extrSED" "que:extrSED" "mnM(6)"` → **`0 lines across 0/780 files`**.
2. **Live `isitsolved.com`:** `"extrSED"` (`0`), `"que:extrSED"` (`0`).
3. **Live GitHub Search (`gh search code`):** `"extrSED"` → `[]`.
4. **Web Search (`google_search`):** `"extrSED" OR "que:extrSED" OR "mnM(6)" "Kullmann"` → `0` hits.
5. **Inherited `1408.0629` baseline (`00:39Z`, `kullmann-1408.0629-vertdeghyp/notes/novelty-gate3.md`):** `1408.0629v5` sole version, `Kullmann–Zhao 2013` `10` OC, `Kullmann 2003` `37` OC, `FKS 2002` `65` OC — `0` hits.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
