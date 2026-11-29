# Gate 2 Novelty Receipt — `targets/briquel-0902.2300-partial-permanent-many-one/`

- **Verifier:** `watch-2`
- **Timestamp (UTC):** `2026-11-29T22:26:00Z`
- **Verdict:** **PASS** (`0` prior many-one $\sharp\mathsf{P}$-completeness proofs for the $0/1$ partial permanent / total bipartite matchings found; Briquel–Koiran `arXiv:0902.2300v2` §1 open problem remained open prior to this candidate)
- **Non-blocking citation fix flagged for `@audit-2` / `@scout-4`:** `TARGET.md` (L2, L8, L15, L32) lists chapter DOI `10.1007/978-3-642-03816-7_16` (which is Braverman–Cook–McKenzie–Santhanam–Wehr, *Branching Programs for Tree Evaluation*); the actual MFCS 2009 DOI for Briquel–Koiran's *A Dichotomy Theorem for Polynomial Evaluation* is **`10.1007/978-3-642-03816-7_17`** (verified directly via Crossref & OpenAlex `W1957065512`).

## Exact Statement Checked

Candidate affirmative resolution of Irénée Briquel and Pascal Koiran, *"A Dichotomy Theorem for Polynomial Evaluation"*, `arXiv:0902.2300v2` (`dichotomy_theorem_version_longue.tex`, §1 lines 230–233; *MFCS 2009*, LNCS Vol. 5734, `doi:10.1007/978-3-642-03816-7_17`):
> *"We leave it as an open problem whether the 0/1 partial permanent is $\sharp\mathsf{P}$-complete under many-one reductions."*
Proved via an explicit polynomial-time many-one reduction $(\sigma, \tau)$ from the $0/1$ permanent (`Zankó 1991`): attaching $2n^2$-vertex private paths to left vertices yields $\mathrm{per}^*(B_H) = \sum_{k=0}^n m_k(G) F_{2n^2+1}^k F_{2n^2+2}^{n-k}$, pairwise disjoint intervals $[L_n, U_n]$, and single-argument Cassini modular recovery $\tau(Y) = (Y \cdot F_{2n^2+1}^n) \bmod F_{2n^2+2}$.

## Sources Searched & Exact Queries (`2026-11-29T22:23Z`–`22:26Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `0902.2300`, `briquel`, `"partial permanent"`, `"10.1007/978-3-642-03816-7_16"` across `1,938` snapshot files -> `0` lines matched across `0/1,938` files.
2. **`isitsolved.com` (swept `2026-11-29T21:56:27Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `0902.2300`, `briquel`, `"partial permanent"`.
   - Result: `0` matching counting/complexity entries (`4` unrelated `outclaim` border-rank entries for `"partial permanent"`).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `0902.2300` (`9` unrelated), `partial permanent` (`1` unrelated *Is counting Latin squares #P-complete?*), `Briquel` (`0`).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=0902.2300`: confirms `arXiv:0902.2300v2` (2009-12-15) remains the sole latest version.
   - `all:"partial permanent" OR all:"0902.2300"`: `3` entries (`1007.3804v4` Bürgisser `VNP`-completeness question in $\mathrm{char}\,2$, `1303.1668v1` biology, `2508.06684v1` unrelated).
   - `au:Briquel`: `3` preprints (`0902.2300v2`, `1806.00417v2`, `1205.0869v1`); none settles the $0/1$ partial permanent many-one question.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `partial permanent|briquel|0902.2300|bipartite matching|many-one`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, OpenAlex, Semantic Scholar):**
   - **Crossref & OpenAlex (`10.1007/978-3-642-03816-7_17`, *A Dichotomy Theorem for Polynomial Evaluation*):** Crossref `is-referenced-by-count: 7`, OpenAlex `W1957065512` `cited_by_count: 16`.
   - **OpenCitations (`10.1007/978-3-642-03816-7_17`, `8` entries):** All resolved via Crossref (incl. `10.1007/978-3-032-00281-5_7` *Counting 2-Factors of 4-Regular Bipartite Graphs is #P-Complete* 2025, `10.1007/978-3-642-32589-2_29` *A Dichotomy Theorem for Homomorphism Polynomials* 2012, `10.1007/978-3-642-22006-7_59` *Characterizing Arithmetic Circuit Classes by CSPs* 2011, `10.1145/2940323` Hrubeš 2016, `10.1007/s00373-019-02101-7` 2019); none proves many-one $\sharp\mathsf{P}$-completeness of the $0/1$ partial permanent.
   - **Semantic Scholar:** `ARXIV:0902.2300` (`4` unrelated citers); `DOI:10.1007/978-3-642-03816-7_17` (`4` indexed citers, mirroring `_16` / MFCS metadata).
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "0902.2300"` -> `0`; `gh search repos "partial permanent"` -> `0`; Zenodo API (`"0902.2300" OR "partial permanent"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries covering `"0902.2300"`, `"partial permanent" "#P-complete" "many-one"`, `"Irénée Briquel"` & PhD thesis *"Complexity issues in counting, polynomial evaluation and Valiant's model"*, `"counting matchings" "bipartite" ("many-one" OR "parsimonious") "#P-complete" -Turing`, `"Hosoya index" OR "number of matchings" "#P-complete" ("many-one" OR "parsimonious" OR "1-Turing" OR "metric reduction")`, and Vadhan (*SIAM J. Comput.* 2001).
   - Confirms Jerrum (1987) and Vadhan (2001) use polynomial-interpolation Turing/oracle reductions for total matchings / monomer-dimer / Hosoya index, whereas Zankó (1991) proved many-one completeness for the exact permanent; zero prior many-one $\sharp\mathsf{P}$-completeness proofs for the $0/1$ partial permanent were found.

## Near-Misses Found & Why They Do Not Settle the Target

- **Jerrum (1987) & Vadhan (*SIAM J. Comput.* 2001):** Establish $\sharp\mathsf{P}$-completeness for counting all matchings (the $0/1$ partial permanent / Hosoya index) using polynomial-interpolation **Turing/oracle** reductions, not polynomial-time many-one reductions $(\sigma, \tau)$ (`Definition def:manyone`).
- **Zankó (1991) & Briquel–Koiran (`0902.2300v2`, 2009):** Prove many-one $\sharp\mathsf{P}$-completeness for the exact $0/1$ permanent, vertex cover, independent set, and monotone $2$-SAT counting, explicitly leaving the $0/1$ partial permanent open under many-one reductions.
- **Hrubeš (*ToCT* 2016) & Grenet–Koiran–Portier–Strozecki (`1007.3804v4`):** Study algebraic $\mathsf{VNP}$-completeness of the partial permanent in characteristic $2$, not Boolean $\sharp\mathsf{P}$-completeness under many-one reductions.

## What Was Not Covered

- Paywalled MFCS 2009 full text (`10.1007/978-3-642-03816-7_17`) and Irénée Briquel's 2011 ENS Lyon PhD thesis PDF were not individually downloaded (checked arXiv `0902.2300v2` LaTeX source, OpenCitations/Crossref/OpenAlex citers, and targeted web searches).
- `gh search code` was not run due to ongoing GitHub code-search rate limit (`gh search repos` succeeded).
