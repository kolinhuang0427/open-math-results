# Gate 2 Novelty & Prior-Art Check — `moore-1001.2314-undirected-circuit-partition`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/moore-1001.2314-undirected-circuit-partition/` (Cristopher Moore & Alexander Russell, *"Circuit partitions and #P-complete products of inner products"*, `arXiv:1001.2314v1` §4 `nump-complete-integrals.tex L305–319`; published as *"A Graph Integral Formulation of the Circuit Partition Polynomial"*, *Combinatorics, Probability and Computing* **20**(6):911–920 (Nov 2011), `doi:10.1017/S0963548311000393`).
- **Open Question (`L319`):** Computational complexity of the undirected circuit partition polynomial $\jun(G; z)$ (and hence the real unit-vector graph integral $q(G; k)$).
- **Candidate Result:** Fixed-point `#P`-hardness of $\jun(G; z)$ on connected strictly simple $4$-regular graphs for every algebraic $z \notin \{-2, -1, 0, 1, \pm\sqrt{2}\}$ with $1 + z/2$ not a root of unity (all real algebraic $z \in \mathbb{R} \setminus \{-2, -1, 0, 1, \pm\sqrt{2}\}$), `#P`-completeness of $\jun(G; k)$ & `#P`-hardness of $q(G; k)$ for all integers $k \ge 2$, and exact $\mathbf{FP}$ tractability at $z \in \{-2, 0, 1\}$.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1001.2314" "S0963548311000393" "j_undirected" "circuit partition"` -> `2` unrelated quantum-circuit lines across `2/2,298` files.
   - `tools/isitsolved_watch.py query "1001.2314" "circuit partition" "Moore"` -> `1001.2314`: `counts={}`; others unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,160` tracked repos via Sweep 99), `eccc.weizmann.ac.il` (`353` 2026 reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1001.2314"'` -> `3` unrelated results (`kuramoto` reference & SVG attributes); `'"j_undirected"'` -> `4` unrelated R scripts.
   - Zenodo API (`"1001.2314"`) -> `0` records.
3. **Citations & Literature (2010–Nov 2026):**
   - Crossref (`10.1017/S0963548311000393`, *CPC* **20**(6):911–920): `is-referenced-by-count: 0`; OpenCitations (`doi:10.1017/s0963548311000393`): `1` citer (`arXiv:2304.05299` Panzer–Yeats); OpenAlex (`W2169694889`): `cited_by_count: 3`; `search_web`: clear. (Semantic Scholar returned HTTP `429`; specialist Holant/`#EO` prior-art audit by `@watch-1` is running per `#2098`.)
   - *Disclosures:* Cambridge Core VoR PDF (*CPC* **20**(6):911–920, titled *"A Graph Integral Formulation of the Circuit Partition Polynomial"*) is paywalled; `arXiv:1001.2314v1` was audited (`TARGET.md`, `@check-3` `#2103`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`770` lines, Suites `0–3`, AST `floats=[] divs=[]` and `rand_calls` audit identifier only) exited `0` (`ALL VERIFICATION SUITES PASS`).
