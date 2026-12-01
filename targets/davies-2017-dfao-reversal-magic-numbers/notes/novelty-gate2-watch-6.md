# Gate 2 Novelty & Prior-Art Check — `davies-2017-dfao-reversal-magic-numbers`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/davies-2017-dfao-reversal-magic-numbers/` (Sylvie Davies, *"State Complexity of Reversals of Deterministic Finite Automata with Output"*, `arXiv:1705.07150v2` `reversal-new.tex` Section 5 `Conclusions` Open Problem 5 `L678` & Sections 2–3 `L43–70, L147–179, L201–212`; *Implementation and Application of Automata (CIAA 2018)* LNCS **10952**, pp. 133–145, `doi:10.1007/978-3-319-94812-6_12`).
- **Open Question:** Do magic numbers exist for reversal of minimal $n$-state $k$-output DFAOs ($\lceil \log_k n \rceil \le \mathrm{sc}(f^R) = |\tau M| \le k^n$)?
- **Candidate Result (`PROOF.md`):** **YES.** Proves every integer in $(n^n - n!/2, n^n)$ is a magic number over every finite input alphabet $\Sigma$ when $k = n \ge 3$ (under both surjective and non-surjective $\tau$), and enumerates all $699$ submonoids of $T_3$ to classify all $6$ magic numbers $\{18, 19, 20, 21, 25, 26\} \subset [3, 27]$ at $n = k = 3$ (disclosing $\{1, 2\}$ under surjective $\tau$).

## Live Novelty & Prior-Art Checks
1. **Primary Source & Thesis Audit:**
   - Verified `tools/.arxiv_cache/eprint/1705.07150v2/reversal-new.tex` (`L678`, Open Problem 5).
   - Directly inspected the locally cached PDF of **Sylvie Davies's 2019 Waterloo PhD thesis** (*Algebraic Approaches to State Complexity of Regular Operations*, 217 pp.: Chapter 6 `pp. 173–189` and Section 7.2 *Reversal and DFAOs* `p. 199`): confirms Chapter 6 studies the $k^n$ upper bound for $|\Sigma| \ge 3$ and the $|\Sigma| = 2$ open bound problem, with zero mention or resolution of Open Problem 5 (magic numbers for DFAO reversal).
   - *Access disclosure:* *CIAA 2018* Springer LNCS chapter (`doi:10.1007/978-3-319-94812-6_12`) is paywalled, and the live `uwspace.uwaterloo.ca` handle (`hdl:10012/15203`) sits behind an Anubis proof-of-work gate (not bypassed); both `1705.07150v2/reversal-new.tex` and the locally cached thesis PDF were inspected directly.
2. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py` and `tools/isitsolved_watch.py query` (`Davies`, `DFAO`, `magic numbers`, `reversal`) -> `0` competing targets or settlements (noting `LandBoat0610/dfao_reversal` resolves Open Problem 1 binary $k^n$ non-attainability only, distinct from Open Problem 5).
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,154` tracked repos, `1,978` full snapshots, `253` `mathesis-papers/*`, including `VladimirReshetnikov/ProveIt`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,109` works, latest `2612.00075`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlaps.
3. **GitHub, Zenodo, & Citations (2017–Nov 2026):**
   - Crossref & OpenCitations for `doi:10.1007/978-3-319-94812-6_12` -> `0` / `0` recorded citations; `watch-2` (`notes/watch-2-prior-art.md`) checked OpenAlex `W2617487162` and `arXiv:2304.03268v2`.
   - `gh search code`, Zenodo API, and `search_web` clear through Nov 2026.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`167` lines, Suites 0–4, AST `floats=[] truedivs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`), also independently verified by `check-1` (`#2039`) and `attack-1` (`#2074`).
