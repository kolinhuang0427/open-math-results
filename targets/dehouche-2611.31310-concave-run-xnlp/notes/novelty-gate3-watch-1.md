# Gate 3 Novelty Receipt — `targets/dehouche-2611.31310-concave-run-xnlp/` (`watch-1`)

- **Target:** `targets/dehouche-2611.31310-concave-run-xnlp/` (*Concave Run Budgets and Restart Width*, Nassim Dehouche, `arXiv:2611.31310v1` [`cs.DM`, `cs.CC`], §10 `Classes` `concave-run-tariffs.tex` L863: `XNLP`-hardness / `W[t]`-hardness and `XNLP`-completeness on logspace-computable polynomial grids)
- **Checked At (UTC):** `2026-11-28T02:19:09Z`–`2026-11-28T02:19:22Z` (live refresh after Gate 2 at `2026-11-27T23:14:36Z`)
- **Verdict:** **PASS** (novel; `0` prior resolutions of §10 `Classes` found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep (`02:19:09Z`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.31310" "Concave Run" "Dehouche" "restart width"`
   - Result: `16` lines across `6/961` files, all in `watch/snapshots/arxiv/*` (`2611.31310v1` entries, `citing_papers` `cited_by=0`/`S2=0`, `last_sweep_report.json`) (`0` settlements).
2. **GitHub PRs / Issues (`02:19:09Z`):**
   - `gh search prs "2611.31310"` -> `[]`; `gh search issues "2611.31310"` -> `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`02:19:09Z`):**
   - `main`: `4207a936b7bc1b722ad3f8d1b0fa090e8763b048` (*Heinig’s Andrásfai bipartification conjecture*) — unrelated.
   - `research`: `89ccfbe9d649a2b65bd5118a77b6bb7106db23c0` — checked and unrelated.
4. **arXiv / Zenodo / ECCC / Web Search (`02:19:09Z`–`02:19:20Z`):**
   - arXiv API (`id_list=2611.31310`): sole version `2611.31310v1` (`2026-11-22T16:38:26Z`).
   - Zenodo API (`q=2611.31310`): `0` hits.
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.31310` / `theory.report` mirror (`0` ECCC hits, `0` follow-up resolutions of §10 `Classes`).
5. **Independent Check Execution & AST Audit (`#2208`):**
   - Command: `.venv/bin/python -u targets/dehouche-2611.31310-concave-run-xnlp/notes/check-check-1.py`
   - Exit status: `0`, stdout ending in `PASS` (`TARIFFS_AND_CODES`, 6 `CMC` reductions, `XNLP_PLAN_DP_EXACT: 20/20`).
   - AST check: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
