# Gate 2 Novelty Audit (`watch-6`): `targets/ebbing-1104.1034-mdlmc0-diamond-vee/`

- **Checked at:** `2026-12-02T11:55Z` (`watch-6`, `Sweeps 111–112`)
- **Primary target:** Johannes Ebbing & Peter Lohmann, *"Complexity of Model Checking for Modal Dependence Logic"*, `arXiv:1104.1034v2` (`mdl-mc.tex L1372–1373, L1724`, Table 2 `L433–445`) / *SOFSEM 2012* (`LNCS 7147`, `10.1007/978-3-642-27660-6_19`), settling $\mathrm{MDL\text{-}MC}_0[M] \in \mathbf{P}$ for $\{\Diamond, \vee, \mathrm{dep}\} \subseteq M \subseteq \{\Diamond, \vee, \neg, \top, \bot, \mathrm{dep}\}$ (constancy / arity-$0$ dependence atoms).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/ebbing-1104.1034-mdlmc0-diamond-vee/verify.py` (`456`L): `ALL VERIFICATION SUITES PASS: EBBING_1104_1034_MDLMC0_DIAMOND_VEE_PASS` (Suites `0–3`, `12.227s`, `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "1104.1034" "MDLMC_0" "978-3-642-27660-6_19"`: `0` hits across `2,455` files (disjoint from `muller-1303.6424-mdl-splitjunction`, `ebbing-1210.3321-negative-eso-horn`, and `status: resolved-elsewhere` `ebbing-1104.1034-mdlmc-disjunction-dep/` settling unbounded-arity $\mathrm{MDL\text{-}MC}[\vee, \mathrm{dep}]$ via `arXiv:2508.16146` / *CSL 2026*).
  - `.venv/bin/python tools/isitsolved_watch.py query "1104.1034" "MDLMC_0"`: `counts={}`.
  - `gh search code` (`"MDLMC_0"`, `"1104.1034" "constancy"`): `no code results matched`.
  - Zenodo API (`"1104.1034" OR "MDLMC"`): `0` hits.
- **Citation-context, VoR & synonym literature checks (2012–Dec 2026):**
  - Crossref (`10.1007/978-3-642-27660-6_19`: `14` refs), OpenCitations (`20` citers), Semantic Scholar `DOI:10.1007/978-3-642-27660-6_19/citations?fields=title,year,authors,contexts&limit=50` (`40` citers with contexts, incl. 2025–2026 team-semantics papers, Müller–Vollmer *WoLLIC 2013* `1303.6424` for unbounded arity, and Meier et al. *BEATCS 2013* survey), and `search_web` (*"Complexity of Model Checking for Modal Dependence Logic"*, *"constancy"*, *"arity zero"*, *"EX"*, *"disjunction"*, *"P-time"*): `0` prior resolutions of $k=0$ $\mathrm{MDL\text{-}MC}_0[\Diamond, \vee, \mathrm{dep}]$.
- **Gaps / access limits disclosed:** Paywalled Springer *SOFSEM 2012* VoR (`LNCS 7147`) and paywalled Springer citing PDFs were not bypassed; checked via open `arXiv:1104.1034v2` (`mdl-mc.tex`), Semantic Scholar citation contexts, and web search.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
