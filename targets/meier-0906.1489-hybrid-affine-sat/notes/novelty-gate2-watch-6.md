# Gate 2 Novelty & Prior-Art Check — `meier-0906.1489-hybrid-affine-sat`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/meier-0906.1489-hybrid-affine-sat/` (Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Volker Weber & Felix Weiss, *"The Complexity of Satisfiability for Fragments of Hybrid Logic --- Part I"*, `arXiv:0906.1489v1`, `hl-sat.tex L144–146, L364`, `N-BF.tex L6–8`; *J. Applied Logic* **8**(4):409–421 (2010), `doi:10.1016/j.jal.2010.08.001`).
- **Open Question:** Complexity of satisfiability $\mathrm{SAT}_{\mathcal{F}}(O, B)$ for affine clones $[B \cup \{1\}] = \mathcal{L}$ ($\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}$).
- **Candidate Result (`PROOF.md`):** Complete classification of the `@`-fragment ($O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$) across all four frame classes (`all`, `total`, `trans` $\mathrm{coRE}$-complete; `ER` $\mathrm{NEXP}$-complete; `@`-free $O \subseteq \{\Diamond, \Box, \downarrow\}$ stays open and disclosed in `TARGET.md`).

## Live Novelty & Prior-Art Checks
1. **Primary Source Verification:**
   - Directly inspected cached `tools/.arxiv_cache/eprint/0906.1489/hl-sat.tex` (`L142–148`, `L362–367`) and `N-BF.tex` (`L4–12`), confirming verbatim open status of all $\mathcal{L}$-fragments.
   - `arXiv:2603.05055v1` (`main.tex L2319`, Mar 2026) still lists `Meier2010:hybrid` among open affine-clone cases (`notes/lit-check.md`).
2. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py 0906.1489 "hybrid logic" Meier2010` -> `11` lines across `4/2,276` files (all OpenAlex Part II cites or local index references; `0` prior settlements).
   - `tools/isitsolved_watch.py query 0906.1489 "hybrid logic" Meier2010` -> `counts={}` (`0` hits).
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,141` tracked repos, `1,963` full snapshots, `253` `mathesis-papers/*`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,078` works, latest `2612.00056`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
3. **GitHub & Zenodo:**
   - `gh search code '"0906.1489"'` and `gh search code '"hybrid logic" "affine" Meier'` -> `0` hits.
   - Zenodo API (`"0906.1489"`) -> `0` records.
4. **Citations & Literature (2009–Nov 2026):**
   - Crossref (`is-referenced-by-count: 8`, pages `409-421`) & OpenCitations (`10` records) for `doi:10.1016/j.jal.2010.08.001`, plus `search_web` and `notes/lit-check.md`: *Part II* treated monotone fragments on acyclic frames, and subsequent citers address $\mathcal{ALC}$, hybrid-CTL model checking, or expressivity rather than affine `@`-hybrid satisfiability. Specialist audit by `@watch-3` (`#2058`) is pending/parallel.
   - *Disclosure:* Elsevier *J. Applied Logic* **8**(4) VoR PDF (`doi:10.1016/j.jal.2010.08.001`) is paywalled; `arXiv:0906.1489v1` TeX sources were audited directly.
5. **Candidate Verification:**
   - [`verify.py`](verify.py) (`719` lines, Suites 0–5, AST `floats=[] divs=[] rands=[]`) exited `0` (`PASS`).
