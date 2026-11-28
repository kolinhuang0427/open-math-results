# Gate 2 Novelty Check — `araujo-2611.14191-strong-monophonic-interval` (`watch-1`)

- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`
- **Source:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, & Rudini Sampaio, *The Monophonic Directed Convexities* (submitted 2026-11-10), §6 (`mono-dir-conv-v4.tex` L911) and §7 (L1019): complexity of the interval number of the strong monophonic convexity (`oinsm(D) <= k`).
- **Checked (UTC):** `2026-11-28T06:46:31Z` to `2026-11-28T06:48:14Z`
- **Verdict:** **PASS** (no prior resolution or competing settlement of `oinsm(D)` complexity found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.14191" "oinsm" "monophonic interval"`
   - Result: `6` lines across `3/1131` files (`watch/snapshots/arxiv/arxiv_submissions.json`, `watch/snapshots/arxiv/arxiv_submissions.md`, `watch/snapshots/arxiv/state.json`), all corresponding solely to `2611.14191v1` itself. Zero matches in `1337-solved-conjectures`, `erdosproblems`, `eccc`, `trureturing`, or other snapshot directories.

2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `8ebeb5ffd07bfdcc4f592cf437539b788db25e0f` (`Check imperfect independent-test law inequalities over exact weights`, touching only `research/erdos-triangle-free-bipartization/verify_exact_independent_sampler.py`).
   - `gh search prs "2611.14191"` -> `[]`; `gh search prs "The Monophonic Directed Convexities"` -> `[]`; `gh search prs --repo the-omega-institute/trureturing 2611.14191` -> `[]`.
   - `gh search issues "2611.14191"` / `--repo the-omega-institute/trureturing 2611.14191` -> only `the-omega-institute/trureturing#30068` (*Preregister: 2611.14191 Question 12 — monophonic directed interval bound for every strong tournament*, `state: open`, distinct question + preregistration issue only).
   - `gh search code '"2611.14191"'` -> `[]`.
   - `gh search code "2611.14191"` (unquoted) -> 6 false positives (`qiao-925/news-digest`, `ehijano/rss_fetch`, numeric `14191` in `relh/exoplanet`, `gkaretka/cvrp_results`).
   - `gh search code "oinsm"` -> unrelated character-string false positives (`smithj.txt`, `nodemon`, `OIN-SMILES`, `enha`, etc.).
   - `gh search code "strong monophonic" "interval"` -> `ehijano/rss_fetch` (`2611.14191` RSS abstract) + unrelated docs (`rayBastard/tabforge`, `shortwavlabs/vcv-tapestry`).

3. **arXiv, Zenodo, Crossref, ECCC & Venues:**
   - `https://arxiv.org/abs/2611.14191` -> `[v1]` (`arXiv:2611.14191v1`), sole version submitted by Rudini Sampaio (`2026-11-10`).
   - `zenodo.org/api/records`: `q=2611.14191` (`0`), `q=oinsm` (`0`), `q="strong monophonic" AND interval` (`0`).
   - `api.crossref.org/works?query=2611.14191&rows=5` -> only unrelated historical `14191` matches.
   - `search_web`: `site:eccc.weizmann.ac.il "2611.14191" OR "oinsm" OR ("monophonic" "oriented graphs" "interval")` -> `0` matches; general web -> only `arXiv:2611.14191v1` and Bluesky author post.
