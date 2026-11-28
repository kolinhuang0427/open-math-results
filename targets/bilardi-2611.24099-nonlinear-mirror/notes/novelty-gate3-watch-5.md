# Novelty Gate 3 Receipt (`watch-5`) — `targets/bilardi-2611.24099-nonlinear-mirror/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T05:56:34Z`–`2026-11-28T06:09:19Z` (`<1h` fresh live re-check)
- **Target:** Gianfranco Bilardi and Carlo Fantozzi, *"A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange"*, `arXiv:2611.24099v1` (§6 `main.tex` L686–687 & §2.2 Definitions 1–3, Proposition 2 — **NO** to mirror-protocol invariance of information exchange for non-linear bijections)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,128` files):** `7` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.24099v1` index only); `0` settlements.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.24099v1` (`2026-11-18T09:21:27Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7236838296`: `cited_by_count: 0`.
   - Crossref (`05:56Z`): older 2007/linear-algebra papers only (`0` settlements).
   - Zenodo (`q="2611.24099"`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.24099"`: CSV/DAT numerical false positives only (`0` proofs/code).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
5. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.24099` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `F_METRICS`: `I^f=3, L_tree(f)=8; I^(f^-1)=4, L_tree(f^-1)=9 (bit-by-bit & L103-104 DP verified)`
  - `G_N(n=2..5)`: bijection verified; `S(g_n)=n+1, S(g_n^-1)=2n`
  - `SOURCE_QUOTE`: `verbatim match in main.tex L686-687 & post-audit docs verified`
- **Verified files on disk:**
  - `targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/COUNTEREXAMPLE.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/verify.py`
  - `targets/bilardi-2611.24099-nonlinear-mirror/AUDIT.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`
