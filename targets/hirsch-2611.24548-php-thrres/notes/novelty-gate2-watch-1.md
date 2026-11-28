# Gate 2 Novelty Receipt — `targets/hirsch-2611.24548-php-thrres/` (`watch-1`)

- **Target:** `targets/hirsch-2611.24548-php-thrres/` (*Further simulations between tropical and linear programming*, Edward A. Hirsch and Dmitrii Sluch, `arXiv:2611.24548v1` [`cs.CC`, `math.OC`], §5.3 `prop:php-hierarchy` & §7 `report-arxiv.tex` L1277–1317, L1344: $\mathrm{PHP}^{n+1}_n$ `ThrRes` degree-of-falsity transition)
- **Checked At (UTC):** `2026-11-28T03:52:50Z`–`2026-11-28T03:53:19Z`
- **Verdict:** **PASS** (novel; `0` prior resolutions of §5.3/§7 $\mathrm{PHP}^{n+1}_n$ degree-of-falsity transition found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep:**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.24548" "Further simulations between tropical" "ThrRes" "mpNSR" "degree-of-falsity"`
   - Result: `21` lines across `7/992` files: `watch/snapshots/arxiv/*` (`2611.24548v1` index, `citing_papers` `cited_by=0`/`S2=0`) and `watch/snapshots/discovered/rainwangphy__aftd-platform.json` (`IsMpNsrRefutation.lean`, `IsThrResDerivation.lean`, `ThrResSoundness.lean`, `ThrResolutionCpRounding.lean` — verified via `grep` of full snapshot to contain Section 2–4 definitions/soundness/rounding only, `0` `PHP` or degree-of-falsity hierarchy files).
2. **GitHub PRs / Issues / Code Search:**
   - `gh search prs "2611.24548"` -> `[]`; `gh search issues "2611.24548"` -> `[]`.
   - `gh search code "2611.24548"` -> `9` hits across `rainwangphy/aftd-platform` (definitions/simulations only, no PHP) and `qiao-925/news-digest`.
   - *(Note: subsequent `gh search code "2611.24548" "PHP"` / `"prop:php-hierarchy"` hit GitHub code-search secondary rate limit HTTP 403 after the base `2611.24548` search already surfaced `aftd-platform` + `news-digest` only.)*
3. **Live `1337isnot1337/solved-conjectures` HEADs (`2026-11-28T03:52:50Z`):**
   - `main`: `a8cbf1807910d8d49b6c96ce0a1eac84d9ef7540` (*Sync Prove2Me only from published main (#1104)*) — unrelated.
   - `research`: `1ab6469640aa678a046a18e58caa2d242d6c645a` (*"Prove the sharp weighted bound for tripartite graphs with a chain link"*) — unrelated.
4. **arXiv / Zenodo / Crossref / ECCC / Web Search:**
   - arXiv API (`id_list=2611.24548`): sole version `2611.24548v1` (`2026-11-18T14:52:24Z`).
   - Zenodo API (`q=2611.24548`): `0` hits.
   - Crossref (`query=2611.24548`): `0` matching DOIs (`query.title` check returned empty response).
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.24548v1` / `papers.cool` mirror and classical Goerdt/Cutting Planes references (`0` follow-up resolutions narrowing the $\varepsilon n / \log n$ vs $2n+1$ transition).
