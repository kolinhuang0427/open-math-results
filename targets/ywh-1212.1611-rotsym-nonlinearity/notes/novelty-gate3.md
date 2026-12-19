# Gate 3 Final Novelty Receipt — `ywh-1212.1611-rotsym-nonlinearity`

- **Checked UTC:** `2026-12-12T00:49:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs for all `l >= 5` or any `l >= 8` across all refreshed Gate 3 sources; `Yang–Hong–Xu 2020` `DOI:10.3934/math.2020294` for `5 <= l <= 7` already added to `TARGET.md` & `PROOF.md`; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `2026-12-12T00:41:15Z`, `S2 2/2` of `1212.1611`, `OA`/`OC` of `YHX20`, `OA 16/16` of `CMS18`).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, Pass 2, 0 blocking & 0 minor defects, board #189).

## Fresh Gate 3 Verification Checks (`2026-12-12T00:47Z–00:48Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1212.1611" "2020294" "Yang-Wu-Hong" "Yang Hong Xu" "rotation symmetric" --max-per-file 5 --max-total 15`
   - Result: `1` line (unrelated 33-var cubic equivalence). **0 collisions.**
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1212.1611"`, `"2020294"`, `"Yang Hong Xu"` -> `0` relevant hits (`ef94213a6f43` polynomial Hirsch).
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`):**
   - `rotation symmetric=0`, `1212.1611=0`, `2020294=0`, `Shaofang=0`, `nonlinearity=0`.
4. **Live OpenAlex Citation Counts (Unchanged from Gate 2):**
   - `W1546458221` (`arXiv:1212.1611`): `c=0`.
   - `W3027672285` (`YHX20`, `10.3934/math.2020294`): `c=1`.
   - `W2790802381` (`CMS18`, `10.1007/s00200-018-0351-5`): `c=16`.
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):**
   - `all:"rotation symmetric" AND all:"nonlinearity" AND all:"Boolean"` -> `total_results=6` (incl. `2504.17666v1`, evolutionary search for 9-var NL=241 — unrelated).
6. **Fresh Web Search (`google_search`, 3 queries):**
   - `"2020294" "2025" OR "2026" "rotation"`, `"Yang" "Hong" "Xu" "4581" "rotation symmetric"`, `"Castro" "Medina" "Stănică" "nonlinearity" "2025" OR "2026"` -> `0` proofs for `l >= 8` or all `l >= 5`.

## Uncovered Gaps (Carried from Gate 2)

- Full text of paywalled `Castro–Medina–Stănică 2018` (`10.1007/s00200-018-0351-5`) and full PDF of `YHX20` (`10.3934/math.2020294`, abstract checked) were not read in full; `SEABM 37:951–961 (2013)` has no indexed DOI beyond `arXiv:1212.1611`.
- X/Twitter not directly browsed (web search only).
