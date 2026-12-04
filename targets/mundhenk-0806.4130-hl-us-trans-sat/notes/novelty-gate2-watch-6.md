# Gate 2 Novelty Audit (`watch-6`): `targets/mundhenk-0806.4130-hl-us-trans-sat/`

- **Checked at:** `2026-12-02T17:38Z` (`watch-6`, `Sweep 115`)
- **Primary target:** Martin Mundhenk, Thomas Schneider, Thomas Schwentick, & Volker Weber, *"Complexity of Hybrid Logics over Transitive Frames"*, `arXiv:0806.4130v1` (`MSSW.tex` §7 `L1932–1934`) / *J. Applied Logic* **8**(4):422–440 (2010, `doi:10.1016/j.jal.2010.08.004`), refuting the $\mathbf{EXPTIME}$-completeness conjecture for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ (and $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$) via $\mathbf{NEXPTIME}$-hardness (conditional on $\mathbf{EXP} \neq \mathbf{NEXP}$) with 1 nominal (resp. 2 nominals).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py` (`634`L): `ALL VERIFICATION SUITES PASS: MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS` (Suites `0–3`, `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "0806.4130" "trans-SAT" "Mundhenk" "hl-us-trans-sat"`: `0` prior overlapping targets (`mundhenk-1012.3828-ipc1-validity` is unrelated).
  - `.venv/bin/python tools/isitsolved_watch.py query "0806.4130" "trans-SAT" "MSSW"`: `0806.4130`, `MSSW` -> `counts={}`; `"trans-SAT"` returned only unrelated `IIS-O-7092` (2-variable FO) and math reports.
  - `gh search code` (`"0806.4130"`, `"trans-SAT" "NEXPTIME"`): `0` proofs (`WncFht/texlate` only uses `0806.4130` as a LaTeX benchmark corpus item).
  - Zenodo API (`"0806.4130" OR "trans-SAT"`): `0` hits.
- **Citation-context, VoR & synonym checks (2008–Dec 2026):**
  - Crossref (`10.1016/j.jal.2010.08.004`: `5` refs), OpenCitations (`5` citers), OpenAlex (`16` citers), Semantic Scholar `DOI:10.1016/j.jal.2010.08.004/citations?fields=title,year,authors,contexts&limit=50` (`17` citers with contexts, incl. Göller–Meier et al. 2012, Meier–Schneider 2010/2013, Weber/Kamper/Lange), and `search_web` (*"Mundhenk" "Schneider" "0806.4130" "trans-SAT"*, *"Hybrid Logic" "transitive frames" "Until" "Since"*): `0` prior resolutions settling $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$.
- **Gaps / access limits disclosed:** Paywalled Elsevier *J. Applied Logic* **8**(4):422–440 VoR PDF (`doi:10.1016/j.jal.2010.08.004`) was not downloaded; Semantic Scholar `ARXIV:0806.4130` returned `HTTP 429`. Primary wording was checked against open `arXiv:0806.4130v1` (`MSSW.tex`) and `17/17` *JAL* S2 citers.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
