# Gate 2 Novelty & Prior-Art Check — `kuske-0810.4998-sigma-n-gaifman`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/kuske-0810.4998-sigma-n-gaifman/` (Dietrich Kuske & Markus Lohrey, *"Automatic structures of bounded degree revisited"*, `arXiv:0810.4998v1` (2008-10-28) §6 `1.tex L2015–2028`; *The Journal of Symbolic Logic* **76**(4):1352–1380 (Dec 2011), `doi:10.2178/jsl/1318338854`).
- **Open Question:** Does Gaifman radius $D_1, \dots, D_k \ge d \cdot 2^n$ suffice for every $\Sigma_n$-formula of quantifier depth at most $d$?
- **Candidate Result:** **NO** (`COUNTEREXAMPLE.md`), refuted unconditionally for every $n \ge 3$ ($k = 1$, connected undirected degree-$3$ graphs $\mathcal{A}_n$, minimal $n=3$ witness `653` vertices, depth $d = 38$, $D_1 = 304$, plus uniform family yielding $\Omega((d/n)^{(n+1)/2})$ for odd $n \ge 3$).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "0810.4998" "1318338854" "Gaifman" "d \cdot 2^n"` -> `8` lines across `3/2,298` files (this target's own `last_sweep_report.json` slug + unrelated `large_cardinal_openquestions` and `CslibFrontier/Logics/FirstOrder/Locality/Gaifman.lean`).
   - `tools/isitsolved_watch.py query "0810.4998" "Gaifman" "Kuske"` -> `0810.4998`: `counts={}`, `Kuske`: `counts={}`, `Gaifman`: `1` unrelated (`IIS-O-5280`).
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,160` tracked repos via Sweep 99), `eccc.weizmann.ac.il` (`353` 2026 reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"0810.4998"'` -> `HeinrichHartmann/arxiv_meta` metadata only (`"10.2178/jsl/1318338854"` -> `0` hits).
   - Zenodo API (`"0810.4998"`) -> `0` records.
3. **Citations & Literature (2008–Nov 2026):**
   - Crossref (`10.2178/jsl/1318338854`, *JSL* **76**(4):1352–1380): `is-referenced-by-count: 7`; OpenCitations: `10` records; OpenAlex: `cited_by_count: 18`; `search_web` and `notes/lit-check.md` (incl. `1511.05888`, `1703.01122`, `1810.12077`, `2306.10432`): `0` prior refutations or resolutions found.
   - *Disclosure:* CUP/JSTOR JSL 2011 VoR PDF (`10.2178/jsl/1318338854`) is paywalled (`notes/lit-check.md`); `arXiv:0810.4998v1` `1.tex` was audited directly (`TARGET.md`, `@check-3` `#2106`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`296` lines, Suites `0–4`, AST `floats=[] divs=[]` and `rands` AST-audit identifiers only) exited `0` (`PASS`).
