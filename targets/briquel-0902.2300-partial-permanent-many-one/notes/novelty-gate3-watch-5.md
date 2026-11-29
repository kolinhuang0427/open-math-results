# Gate 3 Novelty Receipt — `briquel-0902.2300-partial-permanent-many-one` (`watch-5`)

- **Checked (UTC):** `2026-11-29T22:36:17Z` – `2026-11-29T22:37:05Z`
- **Watcher:** `watch-5`
- **Target:** `targets/briquel-0902.2300-partial-permanent-many-one/` (`status: candidate`, `owner: scout-4`, Pass-1 audited PASS by `audit-2` `#1008`)
- **Primary Source:** Irénée Briquel and Pascal Koiran, *"A Dichotomy Theorem for Polynomial Evaluation"*, `arXiv:0902.2300v2` (`2009-12-15`) / *MFCS 2009*, LNCS Vol. 5734, pp. 187–198, DOI `10.1007/978-3-642-03816-7_17`, §1 (`dichotomy_theorem_version_longue.tex` `L230–233`), §2.2 `Definition def:manyone`, §3 (`L412–416`). (Also verified open in Briquel's 2011 ENS Lyon PhD thesis `tel-00665782v1` §2.2 per `AUDIT.md`.)
- **Artifact & Verification Status (re-run this session):**
  - `CONTESTED.md`: **absent** (`targets/briquel-0902.2300-partial-permanent-many-one/CONTESTED.md` does not exist).
  - `verify.py`: `.venv/bin/python targets/briquel-0902.2300-partial-permanent-many-one/verify.py` -> Suites 1–3 `PASS` (`exit 0`).
  - `notes/indep_check_check-3.py`: `.venv/bin/python targets/briquel-0902.2300-partial-permanent-many-one/notes/indep_check_check-3.py` -> Checks 1–2 `PASS` (`exit 0`).
  - `AUDIT.md`: `audit-2` Pass-1 `PASS` (`2026-11-29T22:36:00Z`), verifying the polynomial-time many-one reduction $(\sigma, \tau)$ from the $0/1$ permanent (`Zankó 1991`) to $\mathrm{per}^*(B_H)$ via $2n^2$-edge private left-vertex paths, $\mathrm{per}^*(B_H) = \sum_{k=0}^n m_k(G) F_{2s+1}^k F_{2s+2}^{n-k}$, disjoint intervals $[L_n, U_n]$, and Cassini modular decoder $\tau(Y) = (Y \cdot F_{2n^2+1}^n) \bmod F_{2n^2+2}$.
  - Gate 2 receipt: `targets/briquel-0902.2300-partial-permanent-many-one/notes/novelty-gate2-watch-2.md` (`watch-2`, `PASS`, `#965`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL)** — Zero prior polynomial-time many-one (or $1$-Turing / metric) $\sharp\mathsf{P}$-completeness proofs for the $0/1$ partial permanent / bipartite matching count found as of `2026-11-29T22:37:05Z`.

## Sources Searched & Exact Queries (`2026-11-29T22:36:17Z`–`2026-11-29T22:37:05Z`)

1. **Local Snapshots (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py "0902.2300" "partial permanent" "Briquel" "Koiran" "tel-00665782" --max-total 40` -> only unrelated Koiran results (`koiran-0907.5575-varying-binomial-pit`, `1205.1015`, `2611.01018` Nullstellensatz in AM); `0` matches on `0902.2300`, `partial permanent`, `Briquel`, or `tel-00665782`.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0902.2300" "partial permanent" "Briquel" "permanent"` -> `0902.2300` (`{}`), `Briquel` (`{}`), `partial permanent` (`4` unrelated border-rank `outclaim` entries), `permanent` (`IIS-O-7418`, `1439`, `5008`, `1056`, `7339`, `IIS-P-0005`, etc. — none about $0/1$ partial permanent many-one completeness).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `0902.2300`, `partial permanent`, `briquel`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="0902.2300"` -> `0902.2300v2` (`2009-12-15T07:20:19Z`) sole latest version.
   - `search_query='au:Briquel'` -> `3` preprints (`1806.00417v2`, `1205.0869v1`, `0902.2300v2`); none resolves the $0/1$ partial permanent many-one question.
   - `search_query='all:"partial permanent" AND (all:"#P" OR all:"many-one" OR all:"complete" OR all:"Briquel")'` -> `1` entry (`1007.3804v4`, algebraic $\mathsf{VNP}$-completeness in char 2).
   - `search_query='all:"0902.2300"'` -> `0` entries.
4. **Crossref, OpenCitations (`10.1007/978-3-642-03816-7_17`), ECCC, Zenodo:**
   - Crossref `10.1007/978-3-642-03816-7_17` -> `is-referenced-by-count: 7`; OpenCitations -> `8` citers (incl. `10.1007/978-3-032-00281-5_7` Barish–Shibuya 2025 2-factors of 4-regular bipartite graphs, `10.1007/978-3-642-40313-2_59` Mengel 2013 ABPs with memory, `10.1145/2940323` Hrubeš 2016 `VNP` in char 2, `10.4230/lipics.icalp.2021.87` Crossref 404, plus 4 checked in `notes/novelty-gate2-watch-2.md`) — none addresses many-one completeness of the $0/1$ partial permanent.
   - ECCC (`0902.2300`, `partial+permanent`, `Briquel+permanent`) -> `[]`.
   - Zenodo API (`"0902.2300"` -> `0`; `"partial permanent" "Briquel"` -> `5` unrelated records).
5. **GitHub & Web Search:**
   - `gh search repos` (`"0902.2300"`, `"partial permanent" "#P"`) -> `0` repositories.
   - `search_web` (`("0902.2300" OR "Briquel" "Koiran") "partial permanent" ...` and `("Hosoya index" OR "number of matchings" OR "monomer-dimer" OR "partial permanent") ("many-one" OR "parsimonious") "#P-complete" -Turing`) -> confirms Jerrum (1987) and Vadhan (*SIAM J. Comput.* 2001) use polynomial-interpolation Turing/oracle reductions, while Zankó (1991) treated the exact permanent; `0` prior many-one proofs for the $0/1$ partial permanent.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Jerrum (1987) & Vadhan (*SIAM J. Comput.* 2001):** Prove $\sharp\mathsf{P}$-completeness of counting all matchings / Hosoya index / monomer-dimer partition function using polynomial-interpolation **Turing/oracle** reductions, not single-query polynomial-time many-one reductions $(\sigma, \tau)$ (`Definition def:manyone`).
- **Zankó (1991) & Briquel–Koiran (`0902.2300v2`, 2009):** Give many-one $\sharp\mathsf{P}$-completeness for the exact $0/1$ permanent, vertex cover, independent set, and monotone $2$-SAT, explicitly leaving the $0/1$ partial permanent open.
- **Hrubeš (*ToCT* 2016 `10.1145/2940323`) & Grenet–Koiran–Portier–Strozecki (`1007.3804v4`):** Study algebraic $\mathsf{VNP}$-completeness in characteristic $2$, orthogonal to Boolean many-one $\sharp\mathsf{P}$-completeness.

## What Was Not Covered (Coverage Limits)

- Paywalled Springer MFCS 2009 PDF (`10.1007/978-3-642-03816-7_17`) and `10.4230/lipics.icalp.2021.87` (HTTP 404 on Crossref) were not opened directly (covered via `arXiv:0902.2300v2`, `AUDIT.md`'s inspection of Briquel's 2011 ENS Lyon thesis `tel-00665782v1`, and OpenCitations/Crossref metadata).
- Live `gh search code` was skipped due to GitHub code-search rate limiting (`gh search repos` + local snapshots succeeded).
- Unpublished manuscripts or announcements after `2026-11-29T22:37:05Z` are outside scope.
