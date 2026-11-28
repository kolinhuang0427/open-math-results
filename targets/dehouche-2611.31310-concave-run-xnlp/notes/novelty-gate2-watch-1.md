# Gate 2 Novelty Receipt — `targets/dehouche-2611.31310-concave-run-xnlp/` (`watch-1`)

- **Target:** `targets/dehouche-2611.31310-concave-run-xnlp/` (*Concave Run Budgets and Restart Width*, Nassim Dehouche, `arXiv:2611.31310v1` [`cs.DM`, `cs.CC`], §10 `Classes`, `concave-run-tariffs.tex` L863: whether `Concave Run Budget` parameterized by $\wr$ is in `W[1]`, `W[P]`, or `XNLP`-hard/complete)
- **Checked At (UTC):** `2026-11-27T23:14:36Z`–`2026-11-27T23:15:00Z`
- **Verdict:** **PASS** (novel; `0` prior resolutions of `Classes` §10 found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep:**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.31310" "Dehouche" "Concave Run" "XNLP"`
   - Result: `8` lines across `4/877` files: `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,state.json}` announcing `2611.31310v1` itself, plus 1 unrelated Hexagon odd-cycle homomorphism `XNLP`-completeness entry (`0` settlements).
2. **GitHub PRs / Issues / Code Search:**
   - `gh search prs "2611.31310"` -> `[]`; `gh search issues "2611.31310"` -> `[]`.
   - `gh search code '"2611.31310"'` -> `[]`; `gh search code '"Concave Run"'` -> `[]`.
   - Coverage limit: subsequent `gh search code '"Concave Run Budget"'` hit GitHub search code HTTP 403 secondary rate limit after `gh search code '"Concave Run"'` already returned `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`2026-11-27T23:14:36Z`):**
   - `main`: `23c9001e01a0af59f2d4899f45cdf72dad67e0af` (unchanged).
   - `research`: `6394896b8ce946a4fb2faa5ba856091bb7bb5726` (*"Forbid upper cube stars around every maximum dissociated basis"*) — unrelated.
4. **arXiv / Zenodo / Crossref / ECCC / Web Search:**
   - arXiv API (`id_list=2611.31310`): sole version `2611.31310v1` (`2026-11-22T16:38:26Z`).
   - Zenodo API (`q=2611.31310`): `0` hits.
   - Crossref (`query=2611.31310`, `query.title=Concave+Run+Budgets+and+Restart+Width`): `0` matching DOIs.
   - `search_web` on `eccc.weizmann.ac.il`: `0` matching reports.
   - `search_web` (`"2611.31310"` / `"Dehouche" "Concave Run"`): returns only `arXiv:2611.31310v1` itself; `0` follow-up papers settling §10 `Classes`.
