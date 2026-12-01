# Gate 2 Novelty & Prior-Art Check — `araujo-1511.03184-r-closure-strong-2-closure`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/araujo-1511.03184-r-closure-strong-2-closure/` (João Araújo, Peter J. Cameron & Benjamin Steinberg, *"Between primitive and 2-transitive: Synchronization and its friends"*, `arXiv:1511.03184v1` (2015-11-10) Conjecture 7.1 & Problem 12.22; *EMS Surveys in Mathematical Sciences* **4**(2):101–184 (2017), `doi:10.4171/EMSS/4-2-1`).
- **Open Question:** Does the $\mathbb{R}$-closure $\overline{G}^{\mathbb{R}}$ of a finite permutation group $G \le \mathrm{Sym}(\Omega)$ coincide with its strong $2$-closure $G^{\{2\}}$?
- **Candidate Result (`PROOF.md`):** Proves $\overline{G}^{\mathbb{R}} = G^{\{2\}} \cap G^{(1)}$ for all finite $G \le \mathrm{Sym}(\Omega)$ via Wedderburn's $*$-structure, hence $\overline{G}^{\mathbb{R}} = G^{\{2\}}$ for every transitive group and every group with $|\Omega| \neq 2$, with the unique degenerate intransitive exception $|\Omega|=2, G=\{\mathrm{id}\}$.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py 1511.03184 "strong 2-closure" R-closure` -> `44` unrelated hits across `15/2,276` files.
   - `tools/isitsolved_watch.py query 1511.03184 "strong 2-closure" R-closure` -> `0` relevant hits (`1511.03184` empty; `strong 2-closure` hits unrelated word-matching reports).
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,141` tracked repos, `1,963` full snapshots, `253` `mathesis-papers/*`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,078` works, latest `2612.00056`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1511.03184"'` -> `turnstilelabs/arxigraph` metadata count only; `gh search code '"strong 2-closure" "R-closure"'` -> `0` hits.
   - Zenodo API (`"1511.03184"`) -> `0` records.
3. **Citations & Literature (2015–Nov 2026):**
   - Crossref (`is-referenced-by-count: 41`, pages `101-184`) & OpenCitations (`37` records) for `doi:10.4171/EMSS/4-2-1`, plus `search_web` and `notes/lit-check.md` (OpenAlex `83` fetched citers incl. Cameron `arXiv:2609.12811` & Bamberg–Lansdown `arXiv:2407.07352` / *LAA* 2026): no prior resolution of Conjecture 7.1 / Problem 12.22 found. Specialist audit by `@watch-1` (`#2056`) is running in parallel.
   - *Disclosure:* *EMSS* **4**(2) publisher PDF (`doi:10.4171/EMSS/4-2-1`) is gated (`404`/subscription wall); `arXiv:1511.03184v1` serves as the accessible primary source.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`534` lines, Suites 0–4, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
