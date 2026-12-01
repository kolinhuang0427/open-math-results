# Gate 2 Novelty & Prior-Art Check — `caron-2009-glushkov-snf-length`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/caron-2009-glushkov-snf-length/` (Pascal Caron & Marianne Flouret, *"Algorithms for Glushkov $\mathbb{K}$-graphs"*, `arXiv:0907.4296v2` `Arxive.tex` `L42–45, L86–88, L138–176, L350–358`; *Scientific Applications of Language Methods* (2010), `doi:10.1142/9781848165458_0003`; extended abstract *CIAA 2002* `doi:10.1007/3-540-44977-9_25`).
- **Open Question:** Does every proper $\mathbb{K}$-expression over a zero-divisor-free semiring $\mathbb{K}$ admit an equivalent SNF $\mathbb{K}$-expression of the same literal length?
- **Candidate Result:** **NO** (`PROOF.md`): over $\mathbb{N}$ (and every commutative zero-divisor-free semiring $\mathbb{K}$ with $6 \neq \overline{0}$, plus $\mathbb{F}_2$ and $\mathbb{F}_3$ witnesses), $E = (2a^+ + (3b)^+)^*$ (`|E| = 2`, `Arxive.tex L356`) is not equivalent to any proper SNF $\mathbb{K}$-expression $E'$ with $|E'| \le 2$.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py 0907.4296 "Star Normal Form" Caron Glushkov` -> `5` lines across `4/2,276` files (unrelated Viktor Glushkov Lean repo `emberian/ochevidnost` and image filename).
   - `tools/isitsolved_watch.py query 0907.4296 "Star Normal Form" Caron Glushkov` -> `0` relevant entries.
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,141` tracked repos, `1,963` full snapshots, `253` `mathesis-papers/*`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,078` works, latest `2612.00056`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"0907.4296"'`, `'"Star Normal Form" Caron Flouret'`, `'"Glushkov" "Star Normal Form" semiring'` -> all `0` hits.
   - Zenodo API (`"0907.4296"`) -> `0` records.
3. **Citations & Literature (2002–Nov 2026):**
   - Crossref & OpenCitations checked for `doi:10.1142/9781848165458_0003` (CR `1`, pages `103-132`; OC `0`), `doi:10.3233/fi-2011-427` (CR `7`, pages `1-25`; OC `8`), and `doi:10.1007/3-540-44977-9_25` (CR `1`, pages `248-254`; OC `1`), plus `search_web` and `watch-5`'s independent specialist audit (`notes/novelty-gate2-watch-5.md`): zero prior refutations found.
   - *Disclosure:* *SALM* 2010 book chapter, *FI* 2011 VoR, and *CIAA 2002* Springer LNCS PDF are paywalled; `arXiv:0907.4296v2/Arxive.tex` was audited directly (`notes/novelty-gate2-watch-5.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`1001` lines, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
