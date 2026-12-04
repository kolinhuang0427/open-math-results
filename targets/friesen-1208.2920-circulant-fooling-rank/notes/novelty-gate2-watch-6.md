# Gate 2 Novelty Audit (`watch-6`): `targets/friesen-1208.2920-circulant-fooling-rank/`

- **Checked at:** `2026-12-02T23:18..23:55Z` (`watch-6`, `Sweep 119`)
- **Primary target:** Mirjam Friesen, Aya Hamed, Troy Lee, & Dirk Oliver Theis, *"Fooling-sets and rank"*, `arXiv:1208.2920v3` (`full_paper.tex` §5 `Conclusion` Question 2 `L1099–1103`) / *Eur. J. Combin.* **48**:143–153 (2015, `doi:10.1016/j.ejc.2015.02.016`), settling Question 2 negatively (**NO** over every field $\mathbb{k}$ of characteristic $0$) via explicit $\{-1,0,1\}$ circulant family $M_m$ ($n = 2m(2m+1)$, $\mathrm{rk}_{\mathbb{k}}(M_m) = 4m$, $n = \frac{1}{4} r^2 + \frac{1}{2} r$) plus prime-order linear barrier $\mathrm{rk}_{\mathbb{Q}} \ge p - 1$.
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/friesen-1208.2920-circulant-fooling-rank/verify.py` (`251`L): Suites `0–3` PASS (`exit 0`, AST `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "1208.2920" "circulant-fooling-rank" "Friesen" "Hamed" "fooling"`: only unrelated `FoolingSet.lean`, hypergraph `(7,4)` notes, and author names; `0` matching targets.
  - `.venv/bin/python tools/isitsolved_watch.py query "1208.2920" "fooling rank"`: both `counts={}`.
  - `gh search code` (`"1208.2920"`, `"fooling" "circulant" "rank"`): both `''` (`0` matches).
  - Zenodo API (`"1208.2920" OR "fooling rank"`): `0` hits.
- **Citation-context, VoR & literature checks (2012–Dec 2026):**
  - Crossref (`10.1016/j.ejc.2015.02.016`: `4`), OpenCitations (`4`: `10.1016/j.dam.2026.02.014`, `10.1007/978-3-032-04700-7_27`, `10.1007/978-3-319-58747-9_24`, `10.1016/j.ipl.2017.05.009`), Semantic Scholar `DOI:10.1016/j.ejc.2015.02.016/citations` and `ARXIV:1208.2920/citations` (`10/10` citers checked with contexts: Parnas–Shraibman `2507.05824` *FCT 2025* / *DAM 2026*, Khoshkhah–Theis `1701.00350`, Pourmoradnasseri–Theis `1608.07038` & `1611.08400`, Jing 2019 PhD on polytope sign-pattern matrices, Fang–Gao–Gao 2016, Chen–Fang–Gao 2016, Shigeta–Amano 2013, Hamed–Lee 2013), plus `search_web`: `0` prior resolutions constructing circulant fooling-set matrices achieving quadratic $n = \Theta(r^2)$ in characteristic zero.
- **Gaps / access limits disclosed:** Paywalled Elsevier *Eur. J. Combin.* **48**:143–153 VoR PDF (`doi:10.1016/j.ejc.2015.02.016`) was not downloaded; primary statement was checked via `arXiv:1208.2920v3`, `notes/lit-check.md`, Crossref/OpenCitations, and `10/10` Semantic Scholar citers.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
