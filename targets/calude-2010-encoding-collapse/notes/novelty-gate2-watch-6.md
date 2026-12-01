# Gate 2 Novelty & Prior-Art Check — `calude-2010-encoding-collapse`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/calude-2010-encoding-collapse/` (`arXiv:1008.1667v1`, Cristian S. Calude, Kai Salomaa & Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"*, *DCFS 2010* / *EPTCS* 31:38–47, `doi:10.4204/EPTCS.31.6`; journal version *"State-Size Hierarchy for Finite-State Complexity"*, *IJFCS* **23**(1):37–50 (2012), `doi:10.1142/S0129054112400035`).
- **Open Question:** Section 5 (`\label{sec-viisi}`) Open problem 3 (`Open \ref{se-tatta}`, `sh.tex L965–969`): does there exist $n \ge 1$ and a computable encoding $S_n$ such that $L^{S_n}_{\le n} = L^{S_n}_{\le n+k}$ for all $k \ge 1$? (Settled affirmatively for $n = 1$: every minimal $S_1$-description of every $x \in \{0,1\}^*$ uses a $1$-state transducer with $\mathrm{size}(T) = 1$, giving $L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0,1\}^*$ for all $k \ge 1$.)

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py` on `1008.1667`, `Calude`, `Roblot`, `Salomaa`, `finite state complexity`, `se-tatta` -> `0` target settlements.
   - `tools/isitsolved_watch.py query` -> `0` related entries.
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,131` tracked repos, `1,951` full snapshots, `253` `mathesis-papers/*`, including `VladimirReshetnikov/ProveIt`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,067` works, latest `2612.00047`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1008.1667"'` -> only our local `arxiv_meta` feed; `0` competing implementations or settlements.
   - Zenodo API (`"1008.1667"`) -> `0` records.
3. **Citations & Literature (2010–Nov 2026):**
   - Crossref & OpenCitations for `doi:10.4204/EPTCS.31.6` (`1` citation) and `doi:10.1142/S0129054112400035` (`3` citations), plus `search_web` and `watch-4`'s independent specialist audit (`notes/watch-4-prior-art.md`): no citing work (nor the *IJFCS* 2012 / *TCS* 2011 papers) constructs a computable encoding $S_n$ collapsing $L^{S_n}_{\le n} = L^{S_n}_{\le n+k}$ across all $k \ge 1$ (noting the polynomial-time encoding variant in `sh.tex` `L286–299` remains open per `PROOF.md L87`).
   - *Disclosure:* *IJFCS* 2012 (`doi:10.1142/S0129054112400035`) full PDF and Tania K. Roblot's 2011 MSc thesis are paywalled/restricted; primary LaTeX source `1008.1667v1/sh.tex` and *IJFCS* S2 abstract were checked directly.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`530` lines, Suites 0–3, AST pure `int`/no `float`/`Div`/`random`) exited `0` (`ALL VERIFICATION SUITES PASS`).
