# Gate 2 Novelty & Prior-Art Check — `holzer-0906.3051-data-independent-decidability`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/holzer-0906.3051-data-independent-decidability/` (Markus Holzer, Martin Kutrib & Andreas Malcher, *"Multi-Head Finite Automata: Characterizations, Concepts and Open Problems"*, *EPTCS* **1** (2009), `arXiv:0906.3051v1`, `csp.tex L884–916, L1025–1034`, Open Problem (2); *Theoretical Computer Science* **412**(1–2):83–96 (2011), `doi:10.1016/j.tcs.2010.08.024`).
- **Open Question (Problem (2)):** Decidability and complexity questions (emptiness, non-emptiness, equivalence, etc.) for $k$-head data-independent finite automata ($\mathrm{1DIFA}(k), \mathrm{1NIFA}(k), \mathrm{2DIFA}(k), \mathrm{2NIFA}(k)$).
- **Candidate Result:** Complete classification (`PROOF.md`): $k = 1$ gives $\mathrm{REG}$ (decidable); for $k \ge 2$ (`1DIFA(k)`/`1NIFA(k)` over `{0,1}` under strict $T \times Q$ obliviousness), non-emptiness is $\Sigma_1^0$-complete, emptiness/universality/equivalence/inclusion/`1DFA(2)` data-independence testing are $\Pi_1^0$-complete, infiniteness/finiteness/regularity/context-freeness are undecidable ($\Sigma_1^0$/$\Pi_1^0$-hard), and membership is decidable in $O(|S|kn)$ time; unary `2DIFA(k)` ($k \ge 2$) emptiness/finiteness are undecidable via 2CM simulation (`O(|S|n^k)` membership). *(Open Problems (1) and (3) are resolved elsewhere and outside scope.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "0906.3051" "1DIFA" "2DIFA" "data-independent"` -> `0` lines across `0/2,301` files.
   - `tools/isitsolved_watch.py query "0906.3051" "data-independent" "Holzer"` -> `0906.3051` & `Holzer`: `counts={}`; `data-independent` hits unrelated.
   - Existing targets `holzer-0906.3051-data-indep-multihead-hierarchy` and `holzer-0906.3051-data-independent-hierarchy` track ONLY Open Problem (3) (`resolved-elsewhere`).
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,163` tracked repos incl. peer-ingested `by-eureka/eureka`, `earakely-scale/erdos`, `ronut01/erdos1002-lean`), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"0906.3051"'` -> `HeinrichHartmann/arxiv_meta` metadata only; `'"1DIFA"'` -> `0` hits; `'"10.1016/j.tcs.2010.08.024"'` -> `MSafiullah02/SearchEngine` JSON metadata only.
   - Zenodo API (`"0906.3051"`) -> `0` records.
3. **Citations & Literature (2009–Dec 2026):**
   - Crossref (`10.1016/j.tcs.2010.08.024`, *TCS* **412**:83–96): `is-referenced-by-count: 41`; OpenCitations: `41` records; `search_web` & `notes/lit-check.md` (incl. `1208.2755`, *JCSS* 2020, `2509.22912v2`): `0` prior resolutions of Open Problem (2) found.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`1,000` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
