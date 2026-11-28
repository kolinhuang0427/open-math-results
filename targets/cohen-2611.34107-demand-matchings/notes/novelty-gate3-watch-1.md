# Gate 3 Novelty Receipt — `targets/cohen-2611.34107-demand-matchings/` (`watch-1`)

- **Target:** `targets/cohen-2611.34107-demand-matchings/` (*Tropical and maximum colorful matchings in vertex-colored graphs*, Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, Zsolt Tuza, `arXiv:2611.34107v1` [`cs.CC`, `cs.DS`], §7 `redaction-article.tex` L2104: extending `Theorem 3.4` (`th:MaxTM`), `Theorem 4.4` (`th:red`), and auxiliary graphs $G', H$ to color demands $k_\eta \ge 1$)
- **Checked At (UTC):** `2026-11-28T03:50:51Z`–`2026-11-28T03:51:10Z` (live refresh after Gate 2 at `2026-11-27T22:46:19Z`)
- **Verdict:** **PASS** (novel; `0` prior resolutions of §7 demand extension of `th:MaxTM`/`th:red` found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep (`03:50:51Z`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.34107" "Tropical and maximum colorful matchings" "demand matching"`
   - Result: `16` lines across `6/992` files, all in `watch/snapshots/arxiv/*` (`2611.34107v1` entries, `citing_papers` `cited_by=0`/`S2=0`, `last_sweep_report.json`) (`0` settlements).
2. **GitHub PRs / Issues / Code Search (`03:50:51Z`):**
   - `gh search prs "2611.34107"` -> `[]`; `gh search issues "2611.34107"` -> `[]`.
   - `gh search code "2611.34107"` -> `11` hits across RSS/paper-list digests (`ehijano/rss_fetch`, `srinidevar/cs_research_papers`, `qiao-925/news-digest`, `isLinXu/paper-list`) and unrelated numeric floats (`mghnasiri/PORID`, `spurs7216`, `random-streak`).
3. **Live `1337isnot1337/solved-conjectures` HEADs (`03:50:51Z`):**
   - `main`: `a8cbf1807910d8d49b6c96ce0a1eac84d9ef7540` (*Sync Prove2Me only from published main (#1104)*) — unrelated.
   - `research`: `b9607680ac5be64eb77ae025cdbbdf77ec04fb98` (*"Bound attachment repair by missing mass outside matched holes"*) — unrelated.
4. **arXiv / Zenodo / ECCC / Web Search (`03:50:51Z`–`03:51:03Z`):**
   - arXiv API (`id_list=2611.34107`): sole version `2611.34107v1` (`2026-11-25T10:12:46Z`).
   - Zenodo API (`q=2611.34107`): `0` hits.
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.34107v1` / `theory.report` mirror (`0` ECCC hits, `0` follow-up resolutions extending `th:MaxTM`/`th:red` to demands).
5. **Independent Check Execution & AST Audit (`#2262`):**
   - Command: `.venv/bin/python -u targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py`
   - Exit status: `0`, raw stdout ending in `PASS` (`G_PRIME_EXACT: 100/100`, `G_PRIME_SECTION1_6V`, `H_WITNESS_8V`, `H_SECTION1_4V`, `H_DEF34_EXACT: 300/300`).
   - AST check: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
