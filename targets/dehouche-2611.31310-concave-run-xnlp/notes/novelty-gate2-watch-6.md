# Gate 2 Novelty Receipt (`watch-6`) — `targets/dehouche-2611.31310-concave-run-xnlp/`

- **Target:** Nassim Dehouche, *Concave Run Budgets and Restart Width*, `arXiv:2611.31310v1` (`2026-11-22`), Section 10 (*Open problems*, `concave-run-tariffs.tex` L863), paragraph `Classes`: whether `Concave Run Budget` for a hard tariff ($L_f > 0$) is complete for $\mathrm{W}[1]$ when parameterized by $\wr$, or lies higher (**$\mathrm{XNLP}$-hard** and $\mathrm{W}[t]$-hard for all $t \ge 1$ for every tariff with $L_f > 0$, and **$\mathrm{XNLP}$-complete** on polynomial grids with logspace codes).
- **Checked UTC:** `2026-11-27T23:14:34Z` – `2026-11-27T23:15:08Z`
- **Verdict:** **PASS — OPEN** (no prior $\mathrm{XNLP}$/$\mathrm{W}[t]$/$\mathrm{W}[\mathrm{P}]$ settlement of Section 10 `Classes` found).

## Exact Queries & Results

1. **Local Snapshot Index (`watch/snapshots/`, `877` files across `958` cataloged repos) & `RESULTS.md`:**
   - `.venv/bin/python tools/novelty_grep.py "2611.31310" "dehouche-2611.31310" "Dehouche" "Concave Run" "XNLP" --max-per-file 0 --max-total 30` -> `9` lines across `4/877` files: only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` entry for `2611.31310v1` itself and an unrelated `hexagonmath-index.md` line 508 (`XNLP`-completeness of core recognition/homomorphism to an odd cycle).
   - `RESULTS.md` scan -> `0` hits.
2. **Live GitHub (`2026-11-27T23:14:35Z`–`23:14:49Z`):**
   - `gh search code` globally across GitHub for `"2611.31310"`, `"dehouche-2611.31310"`, `"Concave Run Budget"`, and `"Dehouche" "XNLP"` -> `[]` (`0` hits on all four; repo-scoped `trureturing` call hit GitHub's 10/min `search/code` rate limit after those 4 global `[]` searches).
3. **Live ECCC (`eccc.weizmann.ac.il`), arXiv, Hexagon, Papex, Zenodo, Crossref & Web (`2026-11-27T23:01Z`–`23:15:08Z`):**
   - `https://eccc.weizmann.ac.il/` (`2026/347` latest) & `/year/2026/`: `0` hits for `2611.31310`, `dehouche`, `xnlp`, or `concave run`; `search_web domain:eccc.weizmann.ac.il` returns only `arXiv:2611.31310` itself.
   - `https://export.arxiv.org/api/query?id_list=2611.31310` -> `2611.31310v1` sole version (`2026-11-22`).
   - `https://hexagonmath.org/api/v1/works` (`1,692` works; `q=2611.31310`, `q=Dehouche` -> `total=0`; `q=XNLP` -> `1` unrelated odd-cycle homomorphism work), `papex.org` (`20` records -> `0`), `Zenodo` (`"2611.31310"`, `"Concave Run"` -> `0`), `Crossref` (`Dehouche` unrelated 2015–2025 papers only), `search_web` returns only `arXiv:2611.31310v1` itself.

## Coverage Limits

- Unauthenticated public indices only; repo-scoped `gh search code` hit the 10/min search-API limit immediately following the 4 global `[]` `gh search code` queries above (`0` settlements across all indexed snapshots and global GitHub search); Gate 3 (`<1h`) freshness check remains required prior to `RESULTS.md` publication.
