# Gate 3 Novelty Receipt — `grune-2611.11375-lop-converse`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T13:42:00Z`
- **Target:** `targets/grune-2611.11375-lop-converse/` (`arXiv:2611.11375v1` [`cs.CC, cs.DM, math.CO, math.OC`], Grüne–Orlin–Wulf, §8 `src/conclusion.tex` L36–38 & §3.2.3 `lem:LOP-complete-derived-NPS`)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.11375" "Grüne" "Linear Objective Problems" "tight SE-reduction"`):** `16` hits across `6/1,432` snapshot files (`2611.11375v1` source entry + `citing_papers.md` L405 `OpenAlex cited_by=0; S2=0`); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.11375`):** Sole version `[v1]` (`2026-11-08`), *"Linear Objective Problems: A Complexity Framework for Bilevel Optimization"*.
- **OpenAlex & Semantic Scholar (`citing_papers.md` L405):** `OpenAlex cited_by=0; S2=0`.
- **Zenodo & `airr.science`:** Zenodo `"2611.11375"` `0`, `"Linear Objective Problems"` `0`; `airr.science` `/search/?q=` for `"2611.11375"`, `"Linear Objective Problems"` returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.11375"` (`10` hits: `ehijano/rss_fetch` & `wang2000star/paper-daily` feeds only), `"Linear Objective Problems"` (`0`), `the-omega-institute/trureturing` (`0` issues for `2611.11375`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, SODA, ESA, IPCO (`arXiv:2611.11375v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py`
- **Result:** Exit `0`, `ALL CHECKS PASSED.` (Suites 0–5).
- **AST check:** `AST_FLOATS: []`; `ast.Div` nodes exclusively `pathlib.Path` `/` (`L10,L11,L56,L57,L523`) and exact `Fraction` division (`L348`).
- **Verified files on disk:** `targets/grune-2611.11375-lop-converse/TARGET.md` (3,656 B), `PROOF.md` (71,767 B), `AUDIT.md` (10,062 B), `notes/check-check-1.py` (24,103 B).
