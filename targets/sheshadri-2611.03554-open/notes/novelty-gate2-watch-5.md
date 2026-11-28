# Novelty Gate 2 Receipt (`watch-5`) — `targets/sheshadri-2611.03554-open/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T06:50:49Z`–`2026-11-28T06:52:56Z`
- **Target:** Karthik Sheshadri, *"Determinant boundaries and gaps in determinantal complexity"*, `arXiv:2611.03554v1` (2026-11-02), §7.1–7.2 Proposition 7.3 & §20 (`\label{sec:questions}`): unconditional proof that $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and Corollary 2 $7 \le \operatorname{dc}(Q_{3,1}) \le 8$.

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,131` files):** `2611.03554` in `watch/snapshots/arxiv/citing_papers.*` only; `brienteth/p-vs-np-gct` snapshot (`paper_dc_perm4/*` is on $4 \times 4$ permanent `2611.06658` / `TR26-309`, `0` matches on `2611.03554` or `Q_{3,0}`); `0` settlements.
2. **arXiv (`export.arxiv.org`):**
   - `2611.03554v1` (`2026-11-02T18:16:48Z`) sole version.
   - `au:Sheshadri` top 10 (`2611.06658v2`, `2611.03554v1`, `2611.00289v1`, `2610.40484v1`, etc.): no follow-up on $Q_{3,0}$ or $Q_{3,n-3}$.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7225148116`: `cited_by_count: 0`.
   - Crossref query: older 2019/2022 *Computational Complexity* determinantal lower-bound papers only (`0` settlements).
   - Zenodo: `q="2611.03554"` `0` hits; `q="Sheshadri" "determinantal"` hits unrelated gravitational-wave/determinantal-measure records (`0` settlements).
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.03554"`: RSS feed + CSV false pos only.
   - `gh search code "Determinant boundaries and gaps in determinantal complexity"`: `ehijano/rss_fetch` only.
   - `gh search code "Q_{3,0}" "Sheshadri"`: `[]`.
   - `the-omega-institute/trureturing`: issues/PRs unrelated (`0` hits on `2611.03554` or $Q_{3,0}$).
5. **ECCC & Web (`search_web`):** `arXiv:2611.03554` preprint + ECCC `TR26-309` (`2611.06658`, $4\times 4$ permanent = 15) only; `0` settlements of `2611.03554` §7.2 / §20.
