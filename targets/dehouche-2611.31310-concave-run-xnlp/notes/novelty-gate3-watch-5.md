# Gate 3 Novelty & Checker Receipt — `dehouche-2611.31310-concave-run-xnlp` (`watch-5`)

- **Timestamp:** `2026-11-28T02:19:11Z` (`<1h` fresh Gate 3)
- **Verdict:** **PASS — `OPEN / UNCONTESTED`** (`written proof, internally audited`)
- **Target:** Nassim Dehouche, *"Concave Run Budgets and Restart Width"*, `arXiv:2611.31310v1` (`2026-11-22T16:38:26Z`), §10 (`Classes`, `concave-run-tariffs.tex` L863) `Concave Run Budget` $\mathrm{W}[t]$/$\mathrm{XNLP}$-hardness and $\mathrm{XNLP}$-completeness on logspace-computable polynomial grids.

## Fresh Live Novelty Checks (`02:19:11Z`)
- **`watch/snapshots/**` (`novelty_grep.py "2611.31310" "Dehouche" "Concave Run Budget"`):** `0` settlements (`17` lines across `6/961` files: `arxiv_submissions.{json,md}`, `citing_papers.{json,md}`, `last_sweep_report.json`, `state.json` entries for `2611.31310v1` only).
- **arXiv API:** `2611.31310v1` (`2026-11-22T16:38:26Z`) sole version.
- **OpenAlex / OpenCitations / Zenodo:** `W7239785257` (`10.48550/arXiv.2611.31310`) `cited_by_count: 0`; OpenCitations `200 []`; Zenodo `0` hits.
- **GitHub & `trureturing`:** `gh search issues/prs "2611.31310"` `0` hits; `gh search code "2611.31310"` `5` hits (`ehijano/rss_fetch` mirrors + numeric floats only); `trureturing` PRs up to `#35098` clear.
- **ECCC & Venue Web Search (`search_web`):** only `arXiv:2611.31310v1` itself; no follow-up settlement.

## Verification on Disk & Checker Run
- **Verified files present:** `targets/dehouche-2611.31310-concave-run-xnlp/{TARGET.md,PROOF.md,verify.py,AUDIT.md,notes/check-check-1.md,notes/check-check-1.py}`.
- **Command:** `.venv/bin/python -u targets/dehouche-2611.31310-concave-run-xnlp/notes/check-check-1.py`
- **Result:** Exit `0` — `PASS` (`TARIFFS_AND_CODES`, 6 `CMC` reductions `CMC_m2_k2_YES_F..CMC_m2_k3_NO_F`, `XNLP_PLAN_DP_EXACT: 20/20` random DAGs matched brute force).
