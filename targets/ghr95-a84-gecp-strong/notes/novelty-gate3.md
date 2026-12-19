# Gate 3 Novelty Receipt — `ghr95-a84-gecp-strong` (`GHR95 A.8.4`, `GECP`)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#341`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:09:01Z` – `2026-12-13T01:09:15Z`
- **Verdict:** **PASS (no prior proof showing `GECP` is strongly `P`-complete found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `novelty_grep.py`):**
   - `grep RESULTS.md` for `gecp|complete pivoting|a\.8\.4|a84-gecp` → only our own `ghr95-b52-geppff` (`GEPPFF`, finite-field partial pivoting — distinct!).
   - `novelty_grep.py` for `"GECP" "complete pivoting" "strongly P-complete" "A.8.4" "a84-gecp"` → only unrelated repos (`complete-pivoting-order-five` growth factor, `Gecp`, `gecpinturas`).
2. **Live `isitsolved.com`:** `"GECP"` (`0`), `"Gaussian elimination complete pivoting"` (`0`), `"complete pivoting"` (`8` unrelated signed-graph/Turán/barcode hits).
3. **Live GitHub Search (`gh search code` spaced 7s + raw compendium):**
   - `yancouto/p-completeness-compendium/content/problems/gepp.md`: explicitly states *"The reduction for complete pivoting does not show the problem is strongly P-complete. This question is open."*
   - `gh search code '"complete pivoting" "strongly P-complete"'` → `[]`.
   - `gh search code '"GECP" "P-complete"'` → `[]`.
4. **Live arXiv API:** `(all:"complete pivoting" AND (all:"P-complete" OR all:"strongly P-complete" OR all:"Vavasis"))` → `total=0`.
5. **OpenCitations (`Vavasis 1989`, `10.1137/0402037`) — ALL `3/3` resolved in our `00:12Z` baseline (`ghr95-b52-geppff/notes/novelty-gate2.md`):** Leoncini–Manzini–Margara (1996, 1999) and Sanders–Speck–Steffen (2015) — none address strong `P`-completeness of `GECP`.
6. **Web Search (`google_search`, 2 queries):** Confirmed `arXiv:2608.19189v1` (Aug 2026) studies growth factor only (not strong `P`-completeness); `0` prior strong `P`-completeness proofs of `GECP` found.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Unindexed paywalled numerical linear algebra papers not citing `10.1137/0402037`.
