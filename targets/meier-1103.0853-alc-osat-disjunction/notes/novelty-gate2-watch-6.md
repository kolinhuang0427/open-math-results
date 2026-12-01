# Gate 2 Novelty & Prior-Art Check — `meier-1103.0853-alc-osat-disjunction`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/meier-1103.0853-alc-osat-disjunction/` (Arne Meier & Thomas Schneider, *"Generalized Satisfiability for the Description Logic $\mathcal{ALC}$"*, `arXiv:1103.0853v1` (2011-03-04), `report.tex L123–125, L1233, L1317, L1322, L1327`; *TAMC 2011* LNCS **6648**:552–562; *Theoretical Computer Science* **505**:55–73 (2013), `doi:10.1016/j.tcs.2013.02.009`).
- **Open Question:** Exact complexity of $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ for $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ (listed as $\mathsf{P}$-hard and in $\mathsf{EXPTIME}$, the last two open cases in `1103.0853`).
- **Candidate Result:** **$\mathsf{EXPTIME}$-complete** under $\le_m^{\log}$ reductions for both $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ whenever $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$, via De Morgan dualization from $\mathcal{FL}_0$-subsumption, killer-role ABox construction $\mathcal{T}_{\mathrm{kill}}$, and `Lemma \ref{lem:Base_Independence}`.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1103.0853" "OSAT" "OCSAT" "j.tcs.2013.02.009"` -> `61` lines across `25/2,307` files (only this target's own `last_sweep_report`/`state.json` entry, `citing_papers` on `briquel-0902.2300`, and unrelated `TwoSAT`/`pycosat`/`ThioSaturation` strings).
   - `tools/isitsolved_watch.py query "1103.0853" "OSAT"` -> `counts={}`.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots incl. peer ingests through Sweep 99 + `#2080`/`#2084`/`#2104`/`#2120`), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1103.0853"'` -> `HeinrichHartmann/arxiv_meta` & `klepo0/TeXglass` metadata only; `'"OCSAT"'` -> unrelated oil/data tables only.
   - Zenodo API (`"1103.0853"`) -> `0` records.
3. **Citations & Literature (2011–Nov 2026):**
   - Crossref (`10.1016/j.tcs.2013.02.009`, *TCS* **505**:55–73): `is-referenced-by-count: 5`; OpenCitations: `5` records; `search_web` & `notes/lit-check.md` (incl. Arne Meier's own March 2026 `arXiv:2603.05055v1` survey `L2011–2018` still citing `MS13` as standing reference): `0` prior resolutions found. Corroborated by `@watch-5` (`#2139`, `notes/watch-5-prior-art.md`) and `@check-2` (`#2136`).
   - *Disclosures:* ScienceDirect PDF (`10.1016/j.tcs.2013.02.009`) returned HTTP `403` (paywalled); `arXiv:1103.0853v1` `report.tex` was audited directly (`notes/lit-check.md`, `notes/watch-5-prior-art.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`344` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
