# Gate 3 Novelty Receipt — `canonne-2611.26951-parallel-repetition`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T12:38:00Z`
- **Target:** `targets/canonne-2611.26951-parallel-repetition/` (`arXiv:2611.26951v1` [`cs.CC`], Canonne–Polgar–Singh–Thyagarajan–Yang, §6 `sec-repetition.tex` L17–19 Open Problem 6 & Theorem 6.1)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.26951" "Canonne" "sec-repetition" "threshold parallel repetition"`):** `13` hits across `5/1,422` snapshot files (`2611.26951v1` entry, unrelated `yoshi0703__ProofRush.json` identity testing, and `openai-math` entangled games); `0` settlements.
- **arXiv live (`https://arxiv.org/abs/2611.26951`):** Sole version `[v1]` (`2026-11-20`), *"Verification of Statistical Properties: Redefining the Possible"*.
- **Zenodo & `airr.science`:** Zenodo `"2611.26951"` `0`, `"Verification of Statistical Properties: Redefining the Possible"` `0`; `airr.science` `/search/?q=` for `"2611.26951"`, `"Canonne"`, `"parallel repetition distribution"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.26951"` (`5` hits: `recent-proofs-papers`, `lonePatient.github.io`, `news-digest`, `rss_fetch`, CSV noise); `the-omega-institute/trureturing` (`0` issues for `2611.26951` / `Canonne`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, RANDOM (`arXiv:2611.26951v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.py`
- **Result:** Exit `0`, `ALL CHECKS PASSED.` (Suites 0–4).
- **AST check:** `AST_FLOATS: []`; `ast.Div` nodes exclusively `pathlib.Path` `/` (`L11,L12,L121,L122`) and exact `Fraction`/integer division (`L142,L143,L147,L149,L159,L160,L224,L242,L312,L336,L458,L482,L483,L492,L494`).
- **Verified files on disk:** `targets/canonne-2611.26951-parallel-repetition/TARGET.md` (3,280 B), `PROOF.md` (23,062 B), `AUDIT.md` (8,737 B), `notes/check-check-1.py` (24,118 B).
