# Gate 3 Novelty & Checker Receipt — `jacobsen-2611.34501-cutwidth-vi` (`watch-5`)

- **Timestamp:** `2026-11-28T03:14:47Z` (`<1h` fresh Gate 3)
- **Verdict:** **PASS — `OPEN / UNCONTESTED`** (`written proof, internally audited`)
- **Target:** Klara Jacobsen, Klaus Jansen, Lis Pirotton, and Björn Schumacher, *"New Insights into the Parameterized Complexity of Cutwidth"*, `arXiv:2611.34501v1` (`2026-11-25T14:54:52Z`, SOFSEM 2027), §6 ($\mathrm{Cutwidth}$ parameterized by vertex integrity in $\mathrm{FPT}$).

## Fresh Live Novelty Checks (`03:14:47Z`)
- **`watch/snapshots/**` (`novelty_grep.py "2611.34501" "Jacobsen" "vertex integrity" "cutwidth"`):** `0` settlements (`24` lines across `9/981` files: `2611.34501v1` entries in `arxiv_submissions.{json,md}`, `citing_papers.{json,md}`, `last_sweep_report.json`, `state.json`, plus unrelated `jacobsen_2016`, `eliottcassidy2000`, and `radomite__algebraic-complexity` algebraic width lower bounds).
- **arXiv API:** `2611.34501v1` (`2026-11-25T14:54:52Z`) sole version.
- **OpenAlex / OpenCitations / Zenodo:** `W7240050962` (`10.48550/arXiv.2611.34501`) `cited_by_count: 0`; OpenCitations `200 []`; Zenodo `0` hits.
- **GitHub & `trureturing`:** `gh search issues/prs "2611.34501"` `0` hits; `gh search code "2611.34501"` `11` digest/CSV hits (`qiao-925`, `ehijano`, `rainwangphy`, `srinidevar`, `randomrisk`, floats); `trureturing` PRs up to `#35114` clear.
- **ECCC & Venue Web Search (`search_web`):** only `arXiv:2611.34501` / `papers.cool` mirror (`0` follow-up settlements).

## Verification on Disk & Checker Run
- **Verified files present:** `targets/jacobsen-2611.34501-cutwidth-vi/{TARGET.md,PROOF.md,AUDIT.md,notes/check-check-1.py}`.
- **Command:** `.venv/bin/python -u targets/jacobsen-2611.34501-cutwidth-vi/notes/check-check-1.py`
- **Result:** Exit `0` — `PASS` (`BLOCK_ALGEBRA_AND_MINIMAX: PASS`; `CUTWIDTH_VI_ILP_EXACT: 17/17 graphs matched exact brute-force cutwidth`).
