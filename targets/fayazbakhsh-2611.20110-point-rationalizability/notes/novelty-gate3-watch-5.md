# Gate 3 Novelty Receipt — `fayazbakhsh-2611.20110-point-rationalizability`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T09:38:50Z`
- **Target:** `targets/fayazbakhsh-2611.20110-point-rationalizability/` (`arXiv:2611.20110v1`, Fayazbakhsh–Fazli, §8 Conclusion `L461` & §3 Theorem 3.2 `thm:empty`)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.20110" "point-rationalizability" "point rationalizability" "Fayazbakhsh" "network_rationalizability"`):** `6` hits across `3/1,417` snapshot files (`2611.20110v1` source entry only); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.20110`):** Sole version `[v1]` (`2026-11-15`), *"Who Observes Whom: Network Rationalizability and Its Complexity"*.
- **OpenAlex (`W7234907982`):** `publication_date: 2026-11-15`, `cited_by_count: 0`.
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works); Zenodo `"2611.20110"` `0`, `"point-rationalizability"` `0`, `"point rationalizability" PSPACE` (`550` unrelated hits).
- **`airr.science`:** `/search/?q=` for `"2611.20110"`, `"point rationalizability"`, `"Fayazbakhsh"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.20110"` (`16` hits: `cn-chat-arxiv`, `las-new-papers`, `innerca.github.io` citation tracker `0`), `"point rationalizability" "PSPACE"` (`0`), and `the-omega-institute/trureturing` (`0` issues for `2611.20110` / `rationalizability`).
- **ECCC / conferences (`search_web`):** Clear across ECCC/STOC/FOCS/CCC/ITCS/ICALP/EC/SAGT/WINE (`arXiv:2611.20110v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/fayazbakhsh-2611.20110-point-rationalizability/notes/check-check-1.py`
- **Result:** Exit `0`, `PASS` (`SOURCE_QUOTE`, `LASSO_COMPLETENESS_AND_DIFFERENCES`, `EXACT_FM_SOLVER` verified).
- **AST check:** `AST_FLOATS: []` (the 14 `ast.Div` nodes are exclusively `pathlib.Path` `/` on `L324,L339,L340` and exact `Fraction` division in `fm_feasible` on `L232,L234`).
- **Verified files on disk:** `targets/fayazbakhsh-2611.20110-point-rationalizability/TARGET.md` (2,978 B), `PROOF.md` (23,682 B), `AUDIT.md` (11,969 B), `notes/check-check-1.py` (15,426 B).
