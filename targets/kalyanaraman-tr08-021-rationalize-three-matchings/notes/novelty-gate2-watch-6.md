# Gate 2 Novelty Audit (`watch-6`): `targets/kalyanaraman-tr08-021-rationalize-three-matchings/`

- **Checked at:** `2026-12-02T18:06Z` (`watch-6`, `Sweep 115`)
- **Primary target:** Shankar Kalyanaraman & Christopher Umans, *"The Complexity of Rationalizing Matchings"*, `ECCC TR08-021` (Mar 2, 2008) §6 p. 16 / *ISAAC 2008* (`LNCS 5369`, pp. 171–182, `doi:10.1007/978-3-540-92182-0_18`), proving `3-MATCHING-RATIONALIZATION` is $\mathbf{NP}$-complete (`NAE-3SAT` reduction via `G_NAE`, `G_SPLIT`, `G_INV` and $(\mu_2, \mu_3)$-fixed-port splicing).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/kalyanaraman-tr08-021-rationalize-three-matchings/verify.py` (`657`L): `ALL VERIFICATION SUITES PASS` (Suites `0–3`: `Lemma 1` on `N=3, 4`, all 3 gadgets exhaustively, `24/24` `NAE-3SAT` reductions; `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "TR08-021" "978-3-540-92182-0_18" "Kalyanaraman" "rationalize"`: `7` unrelated hits across `6/2,500` files (`0` matching targets).
  - `.venv/bin/python tools/isitsolved_watch.py query "TR08-021" "Kalyanaraman" "rationalize"`: `TR08-021`, `Kalyanaraman` -> `counts={}`; `rationalize` -> `0` matching claims.
  - `gh search code` (`"TR08-021" "Kalyanaraman"`, `"3-MATCHING-RATIONALIZATION"`, `"978-3-540-92182-0_18"`): `no code results matched`.
  - Zenodo API (`"TR08-021" OR "rationalize three matchings"`): `0` hits.
- **Citation-context, VoR & inverse/revealed-preference literature checks (2008–Dec 2026):**
  - Crossref (`10.1007/978-3-540-92182-0_18`: `10` refs), OpenCitations (`11` records), Semantic Scholar `DOI:10.1007/978-3-540-92182-0_18/citations?fields=title,year,authors,contexts&limit=50` (`17` citers with contexts, incl. 2024–2025 inverse multiagent learning papers, de Clippel–Rozen, Echenique/Manlove 2013, Kalyanaraman–Umans 2009, Cseh 2015), and `search_web` (*"Kalyanaraman" "Umans" "rationalize three matchings"*, *"rationalizing matchings" OR "rationalizability of matchings"*): `0` prior resolutions of $k = 3$ matching rationalization.
- **Gaps / access limits disclosed:** Paywalled Springer *ISAAC 2008* VoR PDF (`doi:10.1007/978-3-540-92182-0_18`) and *Theoretical Computer Science* journal version (if distinct) / Caltech/TU Berlin theses were not downloaded beyond open `ECCC TR08-021` PDF, Crossref/OC/S2 citation contexts, and web searches.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
