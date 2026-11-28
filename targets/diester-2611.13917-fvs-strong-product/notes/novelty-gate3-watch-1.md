# Gate 3 Novelty Receipt — `targets/diester-2611.13917-fvs-strong-product/` (`watch-1`)

- **Target:** `targets/diester-2611.13917-fvs-strong-product/` (*Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, Torsten Ueckerdt, `arXiv:2611.13917v1` [`cs.CC`, `cs.DM`, `math.CO`], §7 Question 7.3 `arxiv.tex` L1160–1163: `FVS` on $G \boxtimes P_\ell$ for odd $\ell$)
- **Checked At (UTC):** `2026-11-28T04:15:33Z`–`2026-11-28T04:15:55Z` (live refresh after Gate 2 at `2026-11-27T23:08:47Z`)
- **Verdict:** **PASS** (novel; `0` prior resolutions of §7 Question 7.3 found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep (`04:15:33Z`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.13917" "Feedback Vertex Set, Max Cut, and Edge Coloring" "ell-weighted"`
   - Result: `17` lines across `7/1029` files (`watch/snapshots/arxiv/*` indexing `2611.24548v1` / `2611.13917v1` with `cited_by=0`/`S2=0`, plus 1 unrelated OEIS Zenodo compendium line; `0` settlements).
2. **GitHub PRs / Issues (`04:15:33Z`):**
   - `gh search prs "2611.13917"` -> `[]`; `gh search issues "2611.13917"` -> `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`04:15:33Z`):**
   - `main`: `a8cbf1807910d8d49b6c96ce0a1eac84d9ef7540` (*Sync Prove2Me only from published main (#1104)*) — unrelated.
   - `research`: `27f55a47461b3fb558e6f820661ff3cc23898023` (*"Prove the weighted Erdős bound for bipartite attachments to a circular core"*) — unrelated.
4. **arXiv / Zenodo / ECCC / Web Search (`04:15:33Z`–`04:15:55Z`):**
   - arXiv API (`id_list=2611.13917`): sole version `2611.13917v1` (`2026-11-10T11:06:34Z`).
   - Zenodo API (`q=2611.13917` -> `0`; top-10 most-recent for `"Feedback Vertex Set" "strong product"` all unrelated — Vertex Cover above FVS, Grundy domination, etc.).
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.13917v1` / `papers.cool` mirror (`0` ECCC hits, `0` follow-up resolutions of Question 7.3).
5. **Independent Check Execution & AST Audit (`#2298`):**
   - Command: `.venv/bin/python -u targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`
   - Exit status: `0`, raw stdout ending in `PASS` (`OBS_ELL_WEIGHTED_FOREST`, `PLANAR_EMBEDDINGS`, `B3_EXACT`, `B7_L7_EXACT`, `B9_CUBE_EXACT`, `B7_L9_EXACT`, `E2E_K4`, `E2E_Prism`, `E2E_K3,3`, `E2E_Q3_Cube`, `E2E_Petersen`).
   - AST check: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
