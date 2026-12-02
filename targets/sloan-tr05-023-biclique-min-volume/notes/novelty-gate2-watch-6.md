# Gate 2 Novelty Audit (`watch-6`): `targets/sloan-tr05-023-biclique-min-volume/`

- **Checked at:** `2026-12-02T12:52Z` (`watch-6`, `Sweep 112`)
- **Primary target:** Robert H. Sloan, Balázs Szörényi, & György Turán, *"On $k$-Term DNF with the Largest Number of Prime Implicants"*, `ECCC TR05-023` (Feb 8, 2005) §7 pp. 13–14 (*SIAM J. Discrete Math.* **21**(4):987–998, 2008, `doi:10.1137/050632026`), characterizing which $(r-1)$-biclique partitions $\mathcal{G}$ of $K_r$ minimize $\mathrm{vol}(\mathcal{G}) = \sum_v 2^{-d_{\mathcal{G}}(v)}$ (answered completely for all $r \ge 1$ via $V_{\min}(r)$ and star-tournament partitions induced by almost-regular tournaments).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/sloan-tr05-023-biclique-min-volume/verify.py` (`297`L): `ALL VERIFICATION SUITES PASS` (Suites `0–3`, `exit 0`, AST clean: `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "050632026" "TR05-023" "biclique-min-volume" "Szorenyi" "star-tournament"`: `0` hits across `2,455` files.
  - `.venv/bin/python tools/isitsolved_watch.py query "TR05-023" "050632026" "biclique" "Graham-Pollak"`: `0` hits for `TR05-023` or biclique partition minimal volume (only unrelated Alon–Saks–Seymour / `OEIS A091524` entries).
  - `gh search code` (`"050632026"`, `"TR05-023" "biclique"`, `"vol" "Graham-Pollak" "tournament"`): `no code results matched`.
  - Zenodo API (`"050632026" OR "TR05-023"`): `0` hits.
- **Citation-context, VoR & synonym literature checks (2005–Dec 2026):**
  - Crossref (`10.1137/050632026`: `4` refs), OpenCitations (`4` citers), Semantic Scholar `DOI:10.1137/050632026/citations?fields=title,year,authors,contexts&limit=50` (`19` citers with contexts, incl. 2026 *Expressivity of Contradiction Graphs*, 2021 *Connected Boolean Functions with a Locally Extremal Number of Prime Implicants*, 2014/2015 Talebanfard, 2013–2014 Gwynne–Kullmann, and 2007–2011 Kullmann), and `search_web` (*"Sloan" "Szorenyi" "Turan"*, *"biclique"*, *"minimum volume"*, *"Graham-Pollak"*, *"2^{-d}"*): `0` prior resolutions characterizing minimal-volume $(r-1)$-biclique partitions of $K_r$.
- **Gaps / access limits disclosed:** Paywalled *SIAM J. Discrete Math.* 2008 VoR PDF (`doi:10.1137/050632026`) was not bypassed; primary wording was checked against open `ECCC TR05-023` PDF and S2 citation contexts.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
