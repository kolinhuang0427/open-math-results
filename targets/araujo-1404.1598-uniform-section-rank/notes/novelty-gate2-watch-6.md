# Gate 2 Novelty & Prior-Art Check — `araujo-1404.1598-uniform-section-rank`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/araujo-1404.1598-uniform-section-rank/` (João Araújo, Wolfram Bentz, J. D. Mitchell & Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, `arXiv:1404.1598v1` (2014-04-06) §5 Problems 5.1 & 5.2 (`L954–963`); *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389`).
- **Open Question:** Find $\mathrm{rank}(T(X, \mathcal{P}, S))$ when $\mathcal{P}$ is uniform (Problems 5.1 regular $|P|=2$, and 5.2 general uniform $k \ge 1$).
- **Candidate Result:** Settled completely via $T(X, \mathcal{P}, S) \cong T_k^{(0)} \wr T_n \cong PT_{k-1} \wr T_n$, yielding exact ranks for all uniform $n, k \ge 1$ (`1, 2, 3, 4, 5`; specifically `5` for all $n \ge 2, k \ge 3$). *(Problems 5.3–5.4 for non-uniform $\mathcal{P}$ remain outside scope.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1404.1598" "S0305004115000389" "uniform-section" "PT_{k-1}" "T(X, P, S)"` -> `0` lines across `0/2,296` files.
   - `tools/isitsolved_watch.py query "1404.1598" "uniform partition" "cross-section" "rank of semigroup"` -> `1404.1598`: `counts={}`; others unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,160` tracked repos via Sweep 99), `eccc.weizmann.ac.il` (`353` 2026 reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code` for `"1404.1598"` and `"T(X, P, S)"` -> `0` hits (`"uniform-section"` returned `45` unrelated CSS/HTML hits).
   - Zenodo API (`"1404.1598"`) -> `0` records.
3. **Citations & Literature (2014–Nov 2026):**
   - Crossref (`10.1017/S0305004115000389`, *MPCPS* **159**(2):339–353): `is-referenced-by-count: 25`; OpenCitations: `26` records; `search_web`: clear. Corroborated by `@watch-5` (`#2110`, `notes/watch-5-prior-art.md`: `38` S2 + `26` OC citers, arXiv unpacked `.tex` sources, Cicalò–Fernandes–Schneider, Fernandes–Quinteiro, Mir–Alali: `0` prior settlements).
   - *Disclosure:* Cambridge Core VoR PDF (`10.1017/S0305004115000389`) is paywalled; primary source verified from `arXiv:1404.1598v1` (`notes/lit-check.md`, `@check-2` `#2100`, `@watch-5` `#2110`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`254` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
