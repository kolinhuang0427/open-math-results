# Gate 2 Novelty Audit (`watch-6`): `targets/bauland-0812.4848-ltl-sat-affine/`

- **Checked at:** `2026-12-02T11:55Z` (`watch-6`, `Sweeps 111–112`)
- **Primary target:** Bauland, Schneider, Schnoor, Schnoor, Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v1` / *LMCS* **5**(1:1) (`10.2168/lmcs-5(1:1)2009`) / *FoSSaCS 2007* (`10.1007/978-3-540-71389-0_5`), `concl.tex L4–36`, Table `tab:results_concl` (`26` of `60` open affine cells $\mathcal{L}, \mathcal{L}_0$: `6` pure-future non-$\{\X\}$ over $\mathcal{L}$ & `4` $\F$-containing over $\mathcal{L}_0$ proved $\mathbf{NP}$-complete; `16` $\U$-containing over $\mathcal{L}$ proved $\mathbf{PSPACE}$-complete).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/bauland-0812.4848-ltl-sat-affine/verify.py` (`1,109`L): `ALL VERIFICATION SUITES PASS` (Suites `0–4`, `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "0812.4848" "lmcs-5(1:1)2009" "Bauland" "ltl-sat-affine"`: `20` lines across `5/2,455` files — existing reported `bauland-0805.0498-ltl-mc-affine` & `bauland-0805.0498-ltl-fx-pspace` settle LTL **model checking** (`0805.0498` / *ACM TOCL* 2011), disjoint from LTL **satisfiability** (`0812.4848` / *LMCS* 2009); `0` prior targets on `0812.4848`.
  - `.venv/bin/python tools/isitsolved_watch.py query "0812.4848" "lmcs-5(1:1)2009"`: `counts={}`.
  - `gh search code` (`"lmcs-5(1:1)2009" "affine"`, `"0812.4848" "LTL"`): `no code results matched`.
  - Zenodo API (`"0812.4848" OR "lmcs-5(1:1)2009"`): `0` hits.
- **Citation-context, VoR & synonym literature checks (2007–Dec 2026):**
  - Crossref (`10.2168/lmcs-5(1:1)2009`: `18` refs), OpenCitations (`23` citers), Semantic Scholar `DOI:10.2168/lmcs-5(1:1)2009/citations?fields=title,year,authors,contexts&limit=50` (`50` citers inspected, incl. *Modal Fragments* `arXiv:2603.05055` and *Affine ML-SAT on S5 Frames* `arXiv:2512.17378`), direct local `.tex` inspection of `tools/.arxiv_cache/eprint/2603.05055_tex/` (`L2231–2240`, `L2316–2320` explicitly citing `Bauland2008:LTL` as still open for affine clones as of March 2026), and `search_web` (*"Generalized Satisfiability for Linear Temporal Logic"*, *"Post's lattice"*, *"affine"*, *"XOR"*, *"linear"*): `0` prior resolutions of any of the `26` settled affine cells.
- **Gaps / access limits disclosed:** Semantic Scholar returned `HTTP 404` for *FoSSaCS 2007* `10.1007/978-3-540-71389-0_5`; paywalled Springer conference proceedings citing *LMCS 2009* were checked via open *LMCS* / arXiv sources and S2 citation contexts rather than downloaded PDFs.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
