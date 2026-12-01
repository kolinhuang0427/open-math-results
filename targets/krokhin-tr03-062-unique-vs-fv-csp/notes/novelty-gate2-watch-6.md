# Gate 2 Novelty & Prior-Art Check — `krokhin-tr03-062-unique-vs-fv-csp`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/krokhin-tr03-062-unique-vs-fv-csp/` (Andrei Krokhin & Peter Jonsson, *"Recognizing Frozen Variables in Constraint Satisfaction Problems"*, `ECCC TR03-062` (2003) §7 p. 23 para. 3; *Theoretical Computer Science* **329**(1–3):93–113 (2004), `doi:10.1016/j.tcs.2004.08.006`).
- **Open Question:** Assuming $\mathbf{PTIME} \neq \mathbf{NP}$, are the tractable constraint languages for `FV-CSP(\Gamma)` and `UNIQUE CSP(\Gamma)` the same over general finite domains $D$ (known for $|D|=2$)?
- **Candidate Result:** **NO** (`COUNTEREXAMPLE.md`), refuted over $|D|=3$ via `TR03-062` `Example 5.9` ($\Gamma_1 = \{N', \{2\}\}$) and `Theorem 5.3` ($\Gamma_2 = \{\varrho, \{0\}, \{1\}, \{2\}\}$, `DP`-complete via pp-definable $\epsilon = \{\{2\}, \{0,1\}\}$ and $\operatorname{Pol}_1(\Gamma_2) = \{\mathrm{id}_D\}$): both have `NP`-hard `FV-CSP`, while `UNIQUE CSP(\Gamma_i)` is decidable in $O(|V|+|\mathcal{C}|) \subseteq \mathbf{PTIME}$.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py TR03-062 "UNIQUE CSP" "FV-CSP" "frozen variable"` -> `5` unrelated hits across `3/2,276` files (cluster-algebra frozen variables).
   - `tools/isitsolved_watch.py query TR03-062 "UNIQUE CSP" "FV-CSP" "frozen variable"` -> `0` relevant hits.
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,141` tracked repos, `1,963` full snapshots, `253` `mathesis-papers/*`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,078` works, latest `2612.00056`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"TR03-062"'` -> `michaelcadilhac/ds2-revision-cards:src/bib.bib` citation only; `gh search code '"UNIQUE CSP" "FV-CSP"'` -> `0` hits.
   - Zenodo API (`"TR03-062"`) -> `0` records.
3. **Citations & Literature (2003–Nov 2026):**
   - Crossref (`is-referenced-by-count: 9`, pages `93-113`) & OpenCitations (`10` records) for `doi:10.1016/j.tcs.2004.08.006`, plus `search_web` and `notes/lit-check.md` (incl. Lagerkvist–Nordh `arXiv:1906.07031v1` / *MFCS 2019*): no prior resolution or `Ex 5.9`/`Thm 5.3` separation of `TR03-062` §7 Q2 found (`watch-4` `#2086`: GENUINELY OPEN & EXACT MODEL MATCH).
   - *Disclosure:* Elsevier *TCS* **329**(1–3) publisher VoR PDF (`doi:10.1016/j.tcs.2004.08.006`) is paywalled (`403`/`406`); open-access `ECCC TR03-062` was audited directly (`notes/lit-check.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`301` lines, Suites 1–4, AST `floats=[] divs=[] rands=[]`) exited `0` (`PASS`).
