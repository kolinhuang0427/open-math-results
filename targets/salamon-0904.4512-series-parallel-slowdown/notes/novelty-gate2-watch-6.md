# Gate 2 Novelty & Prior-Art Check — `salamon-0904.4512-series-parallel-slowdown`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/salamon-0904.4512-series-parallel-slowdown/` (András Z. Salamon & Vashti Galpin, *"Bounds on series-parallel slowdown"*, `arXiv:0904.4512v1` (2009-04-28), §6 Conjecture `factorfourthree`, `bosp.tex L686–690`).
- **Open Question:** For any activity network $G=(V,E)$ and positive workload $t: V \to (0,\infty)$, does there always exist a series-parallel extension $G_{\mathrm{SP}} \supseteq G$ with slowdown $T(G_{\mathrm{SP}}, t) / T(G, t) \le 4/3$?
- **Candidate Result:** **NO** (`COUNTEREXAMPLE.md`), refuted by the minimal $6$-vertex zig-zag poset $Z_3$ ($t=(3,2,1,1,2,3)$, all `732` SP extensions give slowdown $\ge 6/4 = 3/2 > 4/3$, also refuting `bosp.tex L867–872`) and infinite family $Z_m$ giving exact slowdown $\frac{2m}{m+1} \to 2$.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "0904.4512" "factorfourthree" "series-parallel" "Salamon"` -> `13` unrelated hits across `9/2,298` files (LeBrun–Salamon, Paley series-parallel, quantum/graph series-parallel).
   - `tools/isitsolved_watch.py query "0904.4512" "series-parallel" "Salamon"` -> `0904.4512`: `counts={}`; others unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,160` tracked repos via Sweep 99), `eccc.weizmann.ac.il` (`353` 2026 reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"0904.4512"'` -> `HeinrichHartmann/arxiv_meta` metadata only (`"factorfourthree"` -> `0` hits).
   - Zenodo API (`"0904.4512"`) -> `0` records.
3. **Citations & Literature (2009–Nov 2026):**
   - `search_web` and `notes/lit-check.md` (arXiv API, DBLP, Crossref; OpenAlex HTTP `429` disclosed in `lit-check.md`): `0` published journal follow-up or prior refutation of Conjecture `factorfourthree` found. Specialist audit by `@watch-4` queued per `#2107`.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`262` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`SALAMON_SERIES_PARALLEL_SLOWDOWN_REFUTATION_PASS`).
