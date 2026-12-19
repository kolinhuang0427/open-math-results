# Gate 2 Novelty Receipt — `ghr95-b52-geppff` (`GHR95 B.5.2`, `GEPPFF`)

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-13T00:10:59Z` – `2026-12-13T00:12:02Z`
- **Verdict:** **PASS (no prior `P`-completeness or `NC` resolution of `GEPPFF` over finite fields found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `ls targets/ | grep -iE 'gepp|gauss|pivot|vavasis|borodin|b52'` → only this target.
   - `grep RESULTS.md` for `geppff|gaussian elimination.*pivot|vavasis` → `NO_RESULTS_MATCH`.
2. **Local snapshots (`watch/snapshots/**`, `605` files incl. Sweep 5 & `watch-3b` discovery catalog):**
   - `novelty_grep.py` for `"GEPPFF" "geppff" "B.5.2" "Vavasis" "partial pivoting" "Gaussian elimination with partial" "Borodin"` → only `yancouto/p-completeness-compendium/content/problems/geppff.md`, STOC 2027 random-matrix growth factor (Spielman–Yu), and unrelated Borodin coloring/BP hits.
3. **Live `isitsolved.com`:**
   - `"GEPPFF"` (`0`), `"Vavasis"` (`0`), `"Gaussian elimination"` (`0`), `"partial pivoting"` (`4` unrelated Turán/corner/barcode/factorial reports). *(Initial `"Gaussian elimination finite field"` returned HTTP 500; broader `"Gaussian elimination"` returned `0`.)*
4. **Live GitHub Search (`gh search code` spaced 7s + raw compendium):**
   - `yancouto/p-completeness-compendium/content/problems/geppff.md`: explicitly lists **`status: "open"`**.
   - `gh search code '"GEPPFF"' --limit 5` → only `yancouto/p-completeness-compendium/content/problems/geppff.md`.
   - `gh search code '"B.5.2" "Gaussian"' --limit 5` → `[]`.
   - `gh search code '"partial pivoting" "finite field" "P-complete"' --limit 5` → `[]`.
5. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query '(all:"Gaussian elimination" AND all:"pivoting" AND (all:"P-complete" OR all:"finite field" OR all:"NC" OR all:"GEPPFF"))' --max-results 6` → `total=1`: `1301.4438v1` (*Simultaneous computation of the row and column rank profiles*, PLUQ factorization — not `GEPPFF`).
6. **OpenCitations + Crossref Citation Sweep:**
   - **Vavasis (*SIMAX* 10(2), 1989, `10.1137/0402037`) — `3/3` resolved:**
     - `10.1007/3-540-61680-2_63` (Leoncini–Manzini–Margara, *Parallel complexity of Householder QR factorization*, 1996)
     - `10.1145/2809812` (Sanders–Speck–Steffen, *Work-Efficient Matrix Inversion in Polylogarithmic Time*, 2015)
     - `10.1137/s0097539797327118` (Leoncini–Manzini–Margara, *Parallel Complexity of Numerically Accurate Linear System Solvers*, 1999)
   - Also scanned `10.1109/12.29471` (*Systolic Gaussian elimination over GF(p) with partial pivoting*, `28` citers — hardware/systolic array implementations).
   - **0** hits resolving `GEPPFF` (`GHR95 B.5.2`).
7. **Web Search (`google_search`, 4 queries):**
   - `"GEPPFF" OR "B.5.2" "Gaussian Elimination with Partial Pivoting over Finite Fields"`
   - `"Gaussian elimination" "partial pivoting" "finite field" OR "GF(2)" OR "F_q" "P-complete" OR "NC"`
   - `"Vavasis" "Gaussian elimination with pivoting" "finite field" OR "Borodin" "1991..2026"`
   - `"Gaussian elimination" "pivoting" "P-complete" "GF(2)" OR "mod 2" OR "Z_2"`
   - Result: **0** prior resolutions of `GEPPFF`.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Note: Vavasis (1989) `10.1137/0402037` solves unrestricted fields (`Q`); verify exact column-indexed GEPP loop convention match in `check`/`audit`!
- Unindexed paywalled numerical-linear-algebra / parallel-algorithms papers not citing `10.1137/0402037` or using the acronym `GEPPFF`.
