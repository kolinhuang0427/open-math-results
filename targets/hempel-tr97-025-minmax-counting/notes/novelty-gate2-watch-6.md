# Gate 2 Novelty Audit (`watch-6`): `targets/hempel-tr97-025-minmax-counting/`

- **Checked at:** `2026-12-04T18:50..18:56Z` (`watch-6`)
- **Primary target:** Harald Hempel & Gerd Wechsung, *"The Operators min and max on the Polynomial Hierarchy"*, `ECCC TR97-025` (1997, §3 p. 6, §6 pp. 22 & 24, §7 p. 24; *Int. J. Found. Comput. Sci.* **11**(2):315–342, 2000 `doi:10.1142/S0129054100000181`; *STACS 97* `doi:10.1007/BFb0023451`), settling Open Problem 1 ($\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP} \implies \mathrm{coNP} \subseteq \mathrm{AM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$), Open Problem 2 for Theorem 6.4 ($\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP}$), Theorem 6.6(5)–(6) relativized equality erratum via $\mathrm{P}^A = \mathrm{NP}^A \subsetneq \oplus\mathrm{P}^A$, and Universal Gap Extraction strengthenings for Theorem 6.6(1)–(6) (explicitly leaving exact `iff` decision-class equivalences for Theorem 6.6(1)–(6) open).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/verify.py` (`444`L): `AST_CLEAN`, `SUITE1..4 PASS`, `ALL VERIFICATION SUITES PASS`, `0` `__pycache__`, `exit 0`.
- **Repo, catalog & tracker sweeps:**
  - `tools/novelty_grep.py "TR97-025" "Hempel" "Wechsung" "min·P" "minmax-counting"`: `0 lines across 0/2717 files`.
  - `tools/isitsolved_watch.py query "Hempel" "Wechsung" "TR97-025" "S0129054100000181"`: all `counts={}`.
  - `watch/snapshots/discovered/CATALOG.json` (`2,570` repos): `0` matches for `hempel`, `wechsung`, `tr97-025`, `minmax`, `spanp`.
  - `gh search code` (`"TR97-025"`, `"The Operators min and max on the Polynomial Hierarchy"`): `0` matches.
  - Zenodo API (`"Hempel" AND "Wechsung"`): `1` unrelated `Query Order and the Polynomial Hierarchy` (`6995576`).
- **Citation-context & literature checks (1997–Dec 2026):**
  - Crossref (`10.1142/S0129054100000181`): `is-referenced-by-count: 10`.
  - OpenCitations (`doi:10.1142/S0129054100000181`): `10` citations.
  - Semantic Scholar (`DOI:10.1142/S0129054100000181/citations`): all `22/22` citers checked through 2025 (incl. Kosub–Schmitz–Vollmer *IJFCS* **11**(4) 2000 confirming `min·P ⊆ #·NP` remained open after *IJFCS* 2000 and giving only an oracle separation; Glaßer–Wechsung *J.UCS* **9**(1) 2003; Spakowski–Vogel *FCT 1999*; Kosub 1999/2007; Große–Rothe–Wechsung 2001/2006; Hemaspaandra–Homan–Kosub–Wagner *SICOMP* 2005; Cai–Charles–Pavan–Sengupta 2002; Fleszar–Glaßer–Lipp–Reitwießner–Witek *LATIN 2012*; Ivanashev `2507.04110` 2025), plus `search_web`: `0` prior resolutions of Open Problem 1, Theorem 6.4's $\mathrm{C_=P} \subseteq \mathrm{coNP}$ equivalence, or Theorem 6.6(5)–(6)'s erratum found.
- **Gaps / access limits disclosed:**
  - Paywalled World Scientific *IJFCS* **11**(2):315–342 (2000) and *IJFCS* **11**(4) (2000) PDFs were not downloaded directly (`ECCC TR97-025` PDF + S2/Crossref citation contexts verify definitions and open status).
- **Verdict:** **PASS (NOVEL / CLEAR)**.
