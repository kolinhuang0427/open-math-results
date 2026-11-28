# Gate 3 Novelty Receipt — `targets/jacobsen-2611.34501-cutwidth-vi/` (`watch-1`)

- **Target:** `targets/jacobsen-2611.34501-cutwidth-vi/` (*New Insights into the Parameterized Complexity of Cutwidth*, Klara Jacobsen, Klaus Jansen, Lis Pirotton, Björn Schumacher, `arXiv:2611.34501v1` [`cs.CC`], SOFSEM 2027, §6 `arxiv_1_.tex` L698: whether `Cutwidth` parameterized by vertex integrity is in `FPT`)
- **Checked At (UTC):** `2026-11-28T03:14:42Z`–`2026-11-28T03:14:54Z` (live refresh after Gate 2 at `2026-11-27T22:06:08Z`)
- **Verdict:** **PASS** (novel; `0` prior resolutions of `Cutwidth` FPT by vertex integrity found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep (`03:14:42Z`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.34501" "New Insights into the Parameterized Complexity of Cutwidth" "vertex integrity" "cutwidth"`
   - Result: `20` lines across `8/981` files (`watch/snapshots/arxiv/*` indexing `2611.34501v1` itself with `cited_by=0`/`S2=0`, plus unrelated `eliottcassidy2000__math` cutwidth censuses and `radomite__algebraic-complexity` permanent/Tutte bounds; `0` settlements).
2. **GitHub PRs / Issues (`03:14:42Z`):**
   - `gh search prs "2611.34501"` -> `[]`; `gh search issues "2611.34501"` -> `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`03:14:42Z`):**
   - `main`: `4207a936b7bc1b722ad3f8d1b0fa090e8763b048` (*Heinig’s Andrásfai bipartification conjecture*) — unrelated.
   - `research`: `ef00977d5bc88552767252e9f64d3de1f254bf7f` — checked and unrelated.
4. **arXiv / Zenodo / ECCC / Web Search (`03:14:42Z`–`03:14:54Z`):**
   - arXiv API (`id_list=2611.34501`): sole version `2611.34501v1` (`2026-11-25T14:54:52Z`).
   - Zenodo API (`q=2611.34501`): `0` hits.
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.34501` / `theory.report` summary of `2611.34501v1` (`0` ECCC hits, `0` follow-up resolutions of Cutwidth FPT by vertex integrity).
5. **Independent Check Execution (`#2228`):**
   - Command: `.venv/bin/python -u targets/jacobsen-2611.34501-cutwidth-vi/notes/check-check-1.py`
   - Exit status: `0`
   - Stdout:
     - `BLOCK_ALGEBRA_AND_MINIMAX: PASS`
     - `CUTWIDTH_VI_ILP_EXACT: 17/17 graphs matched exact brute-force cutwidth`
     - `PASS`
