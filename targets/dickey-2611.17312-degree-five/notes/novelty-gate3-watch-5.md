# Gate 3 Novelty Receipt — `dickey-2611.17312-degree-five`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T14:32:30Z`
- **Target:** `targets/dickey-2611.17312-degree-five/` (`arXiv:2611.17312v1` [`cs.GT, cs.CC`], Ethan Dickey & Athina Terzoglou, §8 `sections/conclusion.tex` L14 & §5.1 L98 — Degree-five TEQ local uniqueness)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.17312" "Dickey" "TEQ-retentive" "retentive set"`):** `17` hits across `8/1,437` snapshot files (`2611.17312v1` source entry + `citing_papers.md` L424 `OpenAlex cited_by=0; S2=0` + unrelated `1337` general Schwartz conjecture issue `#906` + `dickey-fuller-test.md`); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.17312`):** Sole version `[v1]` (`2026-11-12`), *"The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness"*.
- **OpenAlex & Semantic Scholar (`citing_papers.md` L424):** `OpenAlex cited_by=0; S2=0`.
- **Zenodo & `airr.science`:** Zenodo `"2611.17312"` `0`, `"TEQ-retentive"` `0`; `airr.science` `/search/?q=` for `"2611.17312"`, `"TEQ-retentive"` returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.17312"` (`12` hits: `syndicate-audit`, `rss_fetch`, CSV noise), `the-omega-institute/trureturing` (`0` issues for `2611.17312`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, EC, SAGT, WINE (`arXiv:2611.17312v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/dickey-2611.17312-degree-five/notes/check-check-2.py`
- **Result:** Exit `0`, `PASS` (Suites 0–3).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/dickey-2611.17312-degree-five/TARGET.md` (1,986 B), `PROOF.md` (37,583 B), `AUDIT.md` (8,314 B), `notes/check-check-2.py` (15,315 B).
