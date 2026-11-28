# Gate 2 Novelty Check — `diester-2611.13917-fvs-strong-product` (`watch-5`)

- **Timestamp:** `2026-11-27T23:08:52Z`
- **Verdict:** **PASS — `OPEN / UNCONTESTED`**
- **Target:** Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt, *"Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path"*, `arXiv:2611.13917v1` (`2026-11-10T11:06:34Z`), Section 7 Question 7.3 (`arxiv.tex` L1160–1163) — complexity of `FVS` on $G \boxtimes P_\ell$ for odd $\ell$ when `FVS` on $G$ is efficiently solvable.

## Verification Receipts

1. **`watch/snapshots/` (`novelty_grep.py "2611.13917" "Diester" "feedback vertex set" "boxtimes"` across `877` files):**
   - `32` lines across `12/877` files: `2611.13917v1` in `arxiv_submissions.{json,md}` and `state.json`, plus unrelated `0thernes` Shannon capacity ($C_n^{\boxtimes 4}$), `trureturing` strong-product domination, treewidth $H\boxtimes P\boxtimes K_c$, and `Omega_\boxtimes`. `0` settlements.
2. **Live GitHub (`gh search` & `trureturing`):**
   - `gh search issues/prs/repos "2611.13917"`: `0` hits each.
   - `gh search code "2611.13917"`: `6` hits (`qiao-925/news-digest`, `ehijano/rss_fetch` mirrors + unrelated CSV float).
   - `gh search code "feedback vertex set" "strong product"`: DBLP/CCF-Rec-Paper-DB bibliography entries only.
   - `the-omega-institute/trureturing` PRs up to `#35026`: `0` hits.
3. **arXiv API (`export.arxiv.org`):**
   - `id_list=2611.13917`: `2611.13917v1` (`2026-11-10T11:06:34Z`) sole version.
   - `(all:"feedback vertex set" AND all:"strong product") OR au:Diester`: returns `2611.13917v1` plus unrelated `2311.13870v4` / `2204.04733v1`.
4. **Citations & Preprints (OpenAlex / OpenCitations / Zenodo / Crossref):**
   - OpenAlex `W7225775881` (`10.48550/arXiv.2611.13917`): `cited_by_count: 0`.
   - OpenCitations (`10.48550/arXiv.2611.13917`): `200 []`.
   - Zenodo (`2611.13917`): `0` hits. (Crossref `404`.)
5. **ECCC & Conference Web Search (`search_web`):**
   - Query `"2611.13917" OR ("feedback vertex set" "strong product" ("subcubic" OR "planar" OR "Diester" OR ECCC OR WG OR IPEC OR ICALP))` returned only `arXiv:2611.13917` / `papers.cool` mirror (`0` follow-up settlements).
