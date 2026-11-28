# Gate 3 Novelty Receipt — `yamakami-2611.20999-two-oneparity`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T14:22:00Z`
- **Target:** `targets/yamakami-2611.20999-two-oneparity/` (`arXiv:2611.20999v1` [`cs.CC, cs.FL`], Tomoyuki Yamakami, §7 `sec:discussion` `web-posting-size-ceiling-2026-ver04.tex` L1878 Item 6 — computational complexities of $2^{1\oplus}$ and $2^{\log^k 1\oplus}$ with/without polynomial ceilings)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.20999" "Yamakami" "web-posting-size-ceiling" "oneparity"`):** `16` hits across `6/1,437` snapshot files (`2611.20999v1` source entry + `citing_papers.md` L434 `OpenAlex cited_by=0; S2=0`); `0` prior settlements (`yamakami-2611.20999-1p-vs-1npd` disjoint).
- **arXiv live (`https://arxiv.org/abs/2611.20999`):** Sole version `[v1]` (`2026-11-16`), *"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?"*.
- **OpenAlex & Semantic Scholar (`citing_papers.md` L434):** `OpenAlex cited_by=0; S2=0`.
- **Zenodo & `airr.science`:** Zenodo `"2611.20999"` `0`, `"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families"` `0`; `airr.science` `/search/?q=` for `"2611.20999"`, `"Yamakami"`, `"parity automata"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.20999"` (`12` hits: `news-digest`, `parser-candidates-lab`, SVG/CSV noise), `"Yamakami" "parity automata"` (`0`), `the-omega-institute/trureturing` (`0` issues for `2611.20999`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, DLT, CIAA (`arXiv:2611.20999v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.py`
- **Result:** Exit `0`, `CHECK3_STATUS: PASS` (Suites 0–5).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/yamakami-2611.20999-two-oneparity/TARGET.md` (2,853 B), `PROOF.md` (38,276 B), `AUDIT.md` (17,523 B), `notes/check-check-3.py` (27,619 B).
