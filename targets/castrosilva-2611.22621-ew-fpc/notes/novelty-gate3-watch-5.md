# Gate 3 Novelty Receipt — `castrosilva-2611.22621-ew-fpc`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T12:38:00Z`
- **Target:** `targets/castrosilva-2611.22621-ew-fpc/` (`arXiv:2611.22621v1` [`quant-ph, cs.CC, cs.LO`], Castro-Silva–Dancy–Strelchuk, §6 Item 3 `STOC_submission.tex` L720–723 — fixed entanglement width symmetric quantum circuits $\subseteq \mathsf{FPC}$)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.22621" "Castro-Silva" "entanglement width" "symmetric quantum"`):** `27` hits across `12/1,422` snapshot files (`2611.22621v1` source entry + `citing_papers.md` L432 `OpenAlex cited_by=0; S2=0` + unrelated quantum-walk/Markov-generator hits); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.22621`):** Sole version `[v1]` (`2026-11-17`), *"Entanglement Lower Bounds for Symmetric Quantum Circuits"*.
- **OpenAlex & Semantic Scholar (`citing_papers.md` L432):** `OpenAlex cited_by=0; S2=0`.
- **Zenodo & `airr.science`:** Zenodo `"2611.22621"` `0`, `"Entanglement Lower Bounds for Symmetric Quantum Circuits"` `0`; `airr.science` `/search/?q=` for `"2611.22621"`, `"Castro-Silva"`, `"symmetric quantum circuits"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.22621"` (`22` hits: daily arXiv feeds/wikis only); `the-omega-institute/trureturing` (`0` issues for `2611.22621`; unrelated `symmetric quantum` issues).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, LICS, QIP (`arXiv:2611.22621v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py`
- **Result:** Exit `0`, `CHECK3_STATUS: PASS` (Suites 0–5).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/castrosilva-2611.22621-ew-fpc/TARGET.md` (4,859 B), `PROOF.md` (91,411 B), `AUDIT.md` (13,054 B), `notes/check-check-3.py` (54,316 B).
