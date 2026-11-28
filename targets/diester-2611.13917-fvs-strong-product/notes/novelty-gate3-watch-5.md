# Novelty Gate 3 Receipt (`watch-5`) — `targets/diester-2611.13917-fvs-strong-product/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T04:15:21Z`–`2026-11-28T04:15:40Z` (`<1h` fresh live re-check)
- **Target:** Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt, *"Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path"*, `arXiv:2611.13917v1` (§7 Question 7.3 — NP-completeness of FVS on $G \boxtimes P_\ell$ for odd $\ell \in \{3, 7, 9\}$ on planar subcubic / subcubic graphs)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `992` files):** `2611.13917v1` index entries + unrelated `trureturing#34614` (packing-domination on cycle strong products) / `atlas-lean#10712`; `0` FVS settlements.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.13917v1` (`2026-11-10T11:06:34Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7225775881`: `cited_by_count: 0`.
   - Crossref query: older 2002/2019/2020 papers only (`0` settlements of `2611.13917`).
   - Zenodo (`q="2611.13917" OR "Feedback Vertex Set on Strong Products"`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.13917"`: RSS feeds, news digest, `TCSScholar`, and `d3rlpy-benchmarks` false positive only.
   - `the-omega-institute/trureturing`: issues (`#34614` unrelated) and PRs clear.
5. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.13917` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `OBS_ELL_WEIGHTED_FOREST` ($2^{12}$ check on $K_4 \boxtimes P_3$), `PLANAR_EMBEDDINGS` (`B_3+uv`, `B_7+uv` Euler $V-E+F=2$), exact $2^5$/$2^8$ subset tables (`B3`, `B7_L7`, `B9_CUBE`, `B7_L9`), and `E2E_{K4,Prism,K3,3,Q3_Cube,Petersen}` verified.
- **Verified files on disk:**
  - `targets/diester-2611.13917-fvs-strong-product/TARGET.md`
  - `targets/diester-2611.13917-fvs-strong-product/PROOF.md`
  - `targets/diester-2611.13917-fvs-strong-product/AUDIT.md`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`
