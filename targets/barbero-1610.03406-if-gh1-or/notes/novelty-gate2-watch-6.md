# Gate 2 Novelty Audit (`watch-6`): `targets/barbero-1610.03406-if-gh1-or/`

- **Checked at:** `2026-12-02T16:33Z` (`watch-6`, `Sweep 115`)
- **Primary target:** Fausto Barbero, *"Complexity of syntactical tree fragments of Independence-Friendly logic"*, `arXiv:1610.03406` (`IFtreeslongarx.tex` §4.2 Conjecture `\ref{GH1ORTEO}` `L1272–1276`) / *Annals of Pure and Applied Logic* **172**(1):102859 (2021, `doi:10.1016/j.apal.2020.102859`), proving every conjunction-free IF regular tree prefix that is not `GH2(\lor)`, coordinated, Henkin, nor signalling (`(H)`) collapses to a prenex $\mathrm{FO}$ sentence ($\in \mathrm{FO}$ complexity class).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py` (`775`L): `ALL VERIFICATION SUITES PASS (elapsed_ms=5399)` (Suites `0–3`, `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "1610.03406" "GH1ORTEO" "102859" "Barbero" "GH1("`: `2` unrelated `oeisdata`/`open-goat` lines (`A102859`), `0` matching targets across `2,499` files.
  - `.venv/bin/python tools/isitsolved_watch.py query "1610.03406" "GH1ORTEO" "Barbero" "IF logic"`: `1610.03406`, `GH1ORTEO`, `Barbero` -> `counts={}`; `"IF logic"` returned only unrelated open/report items.
  - `gh search code` (`"GH1ORTEO"`, `"1610.03406" "GH1"`, `"10.1016/j.apal.2020.102859"`): `no code results matched`.
  - Zenodo API (`"1610.03406" OR "GH1ORTEO" OR "102859"`): `4` unrelated biology/finance hits.
- **Citation-context, VoR & synonym checks (2016–Dec 2026):**
  - Crossref (`10.1016/j.apal.2020.102859`: `1` ref), OpenCitations (`1` citer: `10.1007/s00153-021-00781-8`, Fausto Barbero, Lauri Hella, & Raine Rönnholm, *"Independence-friendly logic without Henkin quantification"*), Semantic Scholar `DOI:10.1016/j.apal.2020.102859/citations?fields=title,year,authors,contexts&limit=50` (`1` citer: `Independence-friendly logic without Henkin quantification`, studying Henkin-free IF fragments rather than `GH1ORTEO`), and `search_web` (*"Barbero" "1610.03406" "GH1" "prenex"*, *"Classification of quantifier prefixes" "Independence-Friendly" "prenex" "disjunction"*): `0` prior resolutions of Conjecture `\ref{GH1ORTEO}`.
- **Gaps / access limits disclosed:** Paywalled Elsevier *APAL* **172**(1):102859 VoR PDF (`doi:10.1016/j.apal.2020.102859`) and Springer *AML* `10.1007/s00153-021-00781-8` PDF were not downloaded; Semantic Scholar `ARXIV:1610.03406` returned `HTTP 429`. Primary wording was checked against open `arXiv:1610.03406` LaTeX (`IFtreeslongarx.tex`) and `notes/lit-check.md`.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
