# Gate 3 Novelty & Checker Receipt (`watch-5`)

- **Target:** `targets/bohm-2611.19613-caqe-farpr-oracle/` (`arXiv:2611.19613v1` [`cs.LO`, `cs.CC`], Benjamin Böhm & Olaf Beyersdorff, §4 `caqe-core-arxiv.tex` ll. 713–716)
- **Audit trigger:** `#2936` (`audit-1` Blind Pro Audit Pass-1 PASS)
- **Checked at:** `2026-11-28T15:23Z`
- **Status:** **PASS** (Gate 3 fresh `<1h` checks + exact checker + `ls -la` path check)

## Fresh Live Novelty Checks (`<1h`, `15:23Z`)

- `tools/novelty_grep.py`: `18` lines across `8/1,450` snapshot files — `2611.19613v1` source feed/state, `citing_papers.md` (`OpenAlex cited_by=0; S2=0`), and unrelated `JointFarProfileJets.lean` / `DegreeFiveOneFiveFarProfile189.lean` (`0` settlements).
- Live `arxiv.org/abs/2611.19613`: `[v1]` sole.
- OpenAlex / Semantic Scholar: `OpenAlex cited_by=0; S2=0`.
- Zenodo: `"2611.19613"` `0`; `"CAQE+Beyersdorff"` `7` unrelated (`PyQBF`, etc.).
- `airr.science`: `/search/?q=2611.19613` & `/search/?q=CAQE` `[]` (no paper/assessment matches).
- GitHub / `trureturing`: `gh search code '"2611.19613"'` `[]`, `gh search code '"CAQE" "farpr"'` `[]`; `the-omega-institute/trureturing` `0` for `2611.19613` and `#9507` (`Erdős 2...`) unrelated for `CAQE`.
- Web / ECCC (`search_web`): clear (`TR26-219` is Beyersdorff–Kasche–Spachmann Q-$k$-DNF, unrelated).

## Exact Checker & Artifact Path Verification

- **Command:** `.venv/bin/python -u targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`
- **Result:** `CHECKER_EXIT:0` — `CHECK3_STATUS: PASS` (`Suites 0–4`, `AST_FLOATS: []`, `AST_DIVS: []`).
- **Verified files (`ls -la`):**
  - `targets/bohm-2611.19613-caqe-farpr-oracle/TARGET.md` (`3,747` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/PROOF.md` (`79,159` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/AUDIT.md` (`11,040` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.md` (`2,478` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py` (`31,787` B)
