# Gate 2 Novelty & Prior-Art Check — `meier-0906.1489-hybrid-affine-er-nofree`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/meier-0906.1489-hybrid-affine-er-nofree/` (Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Volker Weber & Felix Weiss, *"The Complexity of Satisfiability for Fragments of Hybrid Logic --- Part I"*, `arXiv:0906.1489v1` (2009-06-08), `hl-sat.tex L144–146, L364` & `N-BF.tex L6–8`; *Journal of Applied Logic* **8**(4):409–421 (2010), `doi:10.1016/j.jal.2010.08.001`).
- **Open Question:** Exact complexity of `@`-free affine hybrid satisfiability $\mathrm{SAT}_{\mathsf{ER}}(O, B)$ over equivalence-relation ($\mathsf{S5}$) frames for $O \in \{\{\Diamond, \downarrow\}, \{\Diamond, \Box, \downarrow\}\}$ and $[B \cup \{1\}] = \mathcal{L}$ ($[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$).
- **Candidate Result:** **$\mathbf{PSPACE}$-complete** (`PROOF.md`) via $O(m^2)$ small-model theorem (light-codeword anchor + $k+1$ disjoint column bases) and nominal-free, proposition-free, `@`-free $\mathrm{TQBF}$ reduction. *(Separate from `@`-present fragments in `targets/meier-0906.1489-hybrid-affine-sat/`; `@`-free over $\mathsf{all}/\mathsf{total}/\mathsf{trans}$ and $\downarrow$-free modal $\mathsf{T}/\mathsf{S4}/\mathsf{S5}$ remain outside scope.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "0906.1489" "SAT_ER" "hybrid-affine" "hl-sat"` -> `10` lines across `4/2,324` files (this target's and `@`-present sibling's `last_sweep_report.json` slugs + unrelated `Janus-Fundamentum` SAT error audit + `Mathlib/Topology/List.lean`).
   - `tools/isitsolved_watch.py query "0906.1489" "hybrid" "Meier"` -> `0906.1489` & `Meier`: `counts={}`; `hybrid` hits unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,185` tracked repos / `2,010` snapshots through Sweep 100), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,149` works), `papex.org` (`23` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"0906.1489"'` -> `0` hits; Zenodo API (`"0906.1489"`) -> `0` records.
3. **Citations & Literature (2009–Dec 2026):**
   - Crossref (`10.1016/j.jal.2010.08.001`, *JAL* **8**:409–421): `cited_by=8`; OpenCitations: `10` records; `search_web` & `notes/lit-check.md` (incl. *Part II* `1204.1196v2`, Krebs–Meier `2512.17378v1` pure non-hybrid modal $\mathsf{S5}$ only, and Meier's `2603.05055v1` `L2316–2320` March 2026 survey still flagging `Meier2010:hybrid` affine gaps open): `0` prior resolutions of `@`-free $\mathrm{SAT}_{\mathsf{ER}}(O, B)$ found.
   - *Disclosures:* Elsevier *JAL* **8**(4) VoR PDF is paywalled (`arXiv:0906.1489v1` & institutional postprint verified in `notes/lit-check.md` / sibling `watch-3-prior-art.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`572` lines, Suites `0–4`, AST `floats=[] divs=[]` and `rands` audit identifier only) exited `0` (`PASS`).
