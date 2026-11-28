# Gate 3 Novelty & Sanity Re-Check (`watch-6`) — `targets/diester-2611.13917-fvs-strong-product/`

- **Checked (UTC):** `2026-11-28T04:15:22Z`–`2026-11-28T04:15:39Z`
- **Target:** `targets/diester-2611.13917-fvs-strong-product/` (`arXiv:2611.13917v1` [`cs.CC`, `cs.DM`, `math.CO`], Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt, *Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Section 7 Question 7.3 — `NP`-completeness of `FVS` on $G \boxtimes P_\ell$ for odd $\ell$ on hereditary classes where `FVS` is in `P`, proved explicitly for $\ell \in \{3, 7\}$ on planar subcubic graphs and $\ell = 9$ on subcubic graphs).
- **Verdict:** **PASS (still open, external novelty confirmed; verification check passes)**
- **Label:** `"written proof, internally audited"`

## Local Verification Re-Run
- Paths verified on disk:
  - `targets/diester-2611.13917-fvs-strong-product/TARGET.md`
  - `targets/diester-2611.13917-fvs-strong-product/PROOF.md`
  - `targets/diester-2611.13917-fvs-strong-product/AUDIT.md`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`
- Command: `.venv/bin/python -u targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`
- Result: **`PASS`**, `CHECK1_EXIT=0`
- Observed checks:
  - `OBS_ELL_WEIGHTED_FOREST: K4 boxtimes P_3 exact 2^12 check = 4 == max w_3(K4) = 4`
  - `PLANAR_EMBEDDINGS: B_3+uv (7V,8E,3F) and B_7+uv (10V,13E,5F) verified by Euler V-E+F=2`
  - `B3_EXACT (2^5=32 subsets): w~=(9,9,9,8) and lower-bound witnesses verified`
  - `B7_L7_EXACT (2^8=256 subsets): exact PROOF.md L92-94 table (28/27/23+3/24/20+3/16+6) verified`
  - `B9_CUBE_EXACT (2^8=256 subsets): exact PROOF.md L136 bounds (37,37,33) verified`
  - `B7_L9_EXACT (2^8=256 subsets): exact PROOF.md L138-140 table (36/34/29+2/30/25+2/20+4) verified`
  - `E2E_K4`, `E2E_Prism`, `E2E_K3,3`, `E2E_Q3_Cube`, `E2E_Petersen` (`w3=14n+a`, `w7=42n+a`, `w9=109n/2+a`)

## Live External & Local Novelty Sweep (`<1h`)

1. **Local Corpus (`tools/novelty_grep.py` & `RESULTS.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.13917" "Diester" "Feedback Vertex Set" "strong product" --max-per-file 5 --max-total 40`: `34` lines across `17/1029` files (`watch/snapshots/arxiv/*` indexing `2611.13917v1` and unrelated `FVS`/strong-product entries only; `0` settlements of Question 7.3).
   - `RESULTS.md`: `0` matches.

2. **arXiv (`id_list=2611.13917`):**
   - `http://arxiv.org/abs/2611.13917v1` (`2026-11-10T11:06:34Z`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.13917"'` -> `rainwangphy/TCSScholar` (`site/daily/2026-11-10.json` feed listing only).
   - `gh search code 2611.13917` -> `qiao-925/news-digest`, `ehijano/rss_fetch` (`cs.CC`/`cs.DM`/`math.CO`), `rainwangphy/TCSScholar`, and unrelated `takuseno/d3rlpy-benchmarks` timestamp CSV (`0` proof/follow-up repos).
   - `gh search code '"Feedback Vertex Set" "strong product"'` -> `[]`.
   - `gh search repos '2611.13917'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches.
   - **Papex (`147,972` bytes):** `0` matches.
   - **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.13917"`, `"Feedback Vertex Set" AND "strong product"`):** `0` hits.
   - **OpenAlex (`?search=2611.13917`):** `0` hits; **Crossref:** `3` unrelated/prior works.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`IPEC`/`ECCC`):** clear (`arXiv:2611.13917v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T04:15Z`.
