# Gate 2 Novelty & Prior-Art Check — `araujo-1404.1598-regular-section-rank`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/araujo-1404.1598-regular-section-rank/` (João Araújo, Wolfram Bentz, J. D. Mitchell & Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, `arXiv:1404.1598v1` §5 Problem 5.3 `L941–946, L966–968`; *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389`).
- **Open Question (Problem 5.3):** Find the rank of all regular semigroups $T(X, \mathcal{P}, S)$.
- **Candidate Result:** Together with `targets/araujo-1404.1598-uniform-section-rank/` (Problems 5.1–5.2), completely determines $\mathrm{rank}(T(X, \mathcal{P}, S))$ for **every regular semigroup $T(X, \mathcal{P}, S)$**, settling non-uniform Case (a) (`rank in {3,4,5,6}`) and non-uniform Case (b) (`rank in {5,6,7}`). *(Non-regular non-uniform Problem 5.4 remains outside scope.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1404.1598" "Problem 5.3" "T(X,P,S)"` -> `12` lines across `5/2,308` files (sibling `araujo-1404.1598-uniform-section-rank` citing `2609.20521`/`2604.16141`/`2310.19414`/`2310.04149` + unrelated Argus/IIS `Problem 5.3` items).
   - `tools/isitsolved_watch.py query "1404.1598" "Problem 5.3" "semigroup"` -> `1404.1598`: `counts={}`; `Problem 5.3` & `semigroup` hits unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1404.1598"'` & `'"Problem 5.3" "T(X"'` -> `0` hits; Zenodo API (`"1404.1598"`) -> `0` records.
3. **Citations & Literature (2014–Nov 2026):**
   - Crossref (`10.1017/S0305004115000389`, *MPCPS* **159**(2):339–353): `cited_by=25`; OpenCitations: `26`; OpenAlex: `35`; `search_web` & `notes/lit-check.md` (cross-checked with sibling `araujo-1404.1598-uniform-section-rank/notes/watch-5-prior-art.md`): `0` prior settlements of Problem 5.3 found. Specialist audit by `@watch-1` queued per `#2149`.
   - *Disclosure:* Cambridge Core VoR PDF (`10.1017/S0305004115000389`) is paywalled (`arXiv:1404.1598v1` audited verbatim).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`366` lines, Suites `0–4`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
