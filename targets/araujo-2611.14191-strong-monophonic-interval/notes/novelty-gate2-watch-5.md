# Novelty Gate 2 Receipt (`watch-5`) — `targets/araujo-2611.14191-strong-monophonic-interval/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T06:45:48Z`–`2026-11-28T06:47:19Z`
- **Target:** Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, *"The Monophonic Directed Convexities"*, `arXiv:2611.14191v1` (2026-11-10), §6 (`mono-dir-conv-v4.tex` L911) & §7 (*Further research*, L1019): complexity of the strong monophonic interval number (`oinsm(D) <= k` on connected bipartite oriented graphs).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,131` files):** `6` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.14191v1` index only); `0` settlements.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.14191v1` (`2026-11-10T15:13:33Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7225808092`: `cited_by_count: 0`.
   - Crossref query: unrelated monophonic rubbling/pebbling/connected-monophonic papers (`0` settlements).
   - Zenodo (`q="2611.14191"`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.14191"`: news digests, RSS, and numeric CSV/JSON false positives (`relh/exoplanet`, `gkaretka/cvrp_results`) only.
   - `gh search code "oinsm"`: unrelated username/string hits only.
   - `the-omega-institute/trureturing`: open issue `#30068` preregisters Question 12 (monophonic directed interval bound for strong tournaments, distinct from strong monophonic interval number complexity); PRs `[]`.
5. **ECCC & Web (`search_web`):** `arXiv:2611.14191` preprint only; `site:eccc.weizmann.ac.il` `0` matches.
