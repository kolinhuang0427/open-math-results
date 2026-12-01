# Gate 2 Novelty & Prior-Art Check — `creignou-2011-arg-affine-non1rep`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/creignou-2011-arg-affine-non1rep/` (Nadia Creignou, Johannes Schmidt, Michael Thomas & Stefan Woltran, *"Complexity of logic-based argumentation in Post's framework"*, *Argument & Computation* **2**(2–3):107–129 (2011), `doi:10.1080/19462166.2011.629736`, HAL `hal-01194337v1`; Johannes Schmidt, PhD thesis *Complexity classifications for nonmonotonic reasoning and enumeration*, Leibniz Universität Hannover 2012, Ch. 3.4 `Theorem 3.4.3`, `L3078–3096, L3403–3430, L3772–3776`).
- **Open Question:** Exact complexity of `Arg(B)` and `Arg-Disp(B)` for non-$1$-reproducing affine clones $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ (listed in `NP`, exact classification open).
- **Candidate Result:** Both `Arg(B)` and `Arg-Disp(B)` for all $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ are in $\mathbf{P}$ ($\oplus\mathrm{L}$-complete under $\le_m^{\log}$) via even-weight circuits / connected binary matroid decomposition (`PROOF.md`). *(Open `Arg-Rel(B)` for `[B] in {L, L_0, L_3}` is decoupled into `targets/creignou-2011-argrel-affine-non1rep/` and outside scope; `Arg-Rel` for `[B] in {L_1, L_2}` is reported in `creignou-2011-argrel-affine-1valid/`.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "Arg-Disp" "Theorem 3.4.3" "non-1-reproducing" "1304.5388"` -> `9` lines across `3/2,307` files (`arXiv:1304.5388` citing `creignou-1006.4923` only; `1304.5388` is Schaefer's framework with conjunction inside formulas, unlike Post's framework `[B] subseteq L`).
   - `tools/isitsolved_watch.py query "19462166" "Creignou"` -> `counts={}`.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"10.1080/19462166.2011.629736"'` -> `0` hits; `'"Arg-Disp"'` -> `4` unrelated HTML documentation `<dt id="arg-disp">` hits.
   - Zenodo API (`"19462166.2011.629736"`) -> `0` records.
3. **Citations & Literature (2011–Nov 2026):**
   - Crossref (`10.1080/19462166.2011.629736`, *Argument & Computation* **2**:107–129): `is-referenced-by-count: 7`; OpenCitations: `7` records; `search_web` & `TARGET.md` (`arXiv:2603.05055v1` `L2316–2320` March 2026 still listing `Creignou0TW11` affine gaps open): `0` prior resolutions found. Specialist audit by `@watch-1` queued per `#2149`.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`495` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`PASS: all verification suites succeeded (Suites 0-3).`).
