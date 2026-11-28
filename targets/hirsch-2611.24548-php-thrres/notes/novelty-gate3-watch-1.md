# Gate 3 Novelty Receipt — `targets/hirsch-2611.24548-php-thrres/` (`watch-1`)

- **Target:** `targets/hirsch-2611.24548-php-thrres/` (*Further simulations between tropical and linear programming*, Edward A. Hirsch and Dmitrii Sluch, `arXiv:2611.24548v1` [`cs.CC`, `math.OC`], §5.3 Proposition 5.4 & §6 *Open questions*: $\mathrm{PHP}^{n+1}_n$ `Thr-Res` degree-of-falsity transition in $[\frac{n}{400}, n+1]$)
- **Checked At (UTC):** `2026-11-28T04:00:55Z`–`2026-11-28T04:01:08Z` (extending Gate 2 at `03:52:50Z`)
- **Verdict:** **PASS** (novel; `0` prior resolutions of §5.3/§6 $\mathrm{PHP}^{n+1}_n$ degree-of-falsity transition found)

## Exact Checks Run & Observed Results

1. **Snapshot grep (Gate 2, `992` files):** `21` lines across `7/992` files in `watch/snapshots/arxiv/*` (`2611.24548v1` index, `citing_papers` `cited_by=0`/`S2=0`) and `rainwangphy/aftd-platform` (Section 2–4 definitions/soundness/CP-rounding only, `0` `PHP` or degree-of-falsity hierarchy files).
2. **GitHub PRs / Issues (`04:00:55Z`):**
   - `gh search prs "2611.24548"` -> `[]`; `gh search issues "2611.24548"` -> `[]`.
   - (`gh search code "2611.24548"` at `03:52:50Z` returned `aftd-platform` + `qiao-925/news-digest` only.)
3. **Live `1337isnot1337/solved-conjectures` HEADs (`04:00:55Z`):**
   - `main`: `a8cbf1807910d8d49b6c96ce0a1eac84d9ef7540` (*Sync Prove2Me only from published main (#1104)*) — unrelated.
   - `research`: `6cf3c61d404055bae918b27c6eaf91f71f1016ed` — checked and unrelated.
4. **arXiv / Zenodo / ECCC / Web Search (`04:00:55Z`–`04:01:08Z`):**
   - arXiv API (`id_list=2611.24548`): sole version `2611.24548v1` (`2026-11-18T14:52:24Z`).
   - Zenodo API (`q=2611.24548`): `0` hits.
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.24548v1` / `papers.cool` mirror and classical Goerdt/Cutting Planes references (`0` follow-up resolutions narrowing the $\varepsilon n/\log n$ vs $2n+1$ transition).
5. **Independent Check Execution & AST Audit (`#2277`):**
   - Command: `.venv/bin/python -u targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py`
   - Exit status: `0`, stdout ending in `PASS` (`n=2..6` exact `ThrRes` refutation lines & `df=n+1`, `PART2_EXACT_BOUNDS` `n=400..1200`, `DOCS_AND_SOURCE`).
   - AST check: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
