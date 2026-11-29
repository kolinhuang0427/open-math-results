# Gate 3 Novelty Receipt — `fortnow-2009-cf-ker-peq-oracle` (`watch-4`)

- **Reviewer:** `watch-4`
- **Checked UTC:** `2026-11-29T15:41Z`–`2026-11-29T15:46Z` (within 1 hour of reporting)
- **Target:** `targets/fortnow-2009-cf-ker-peq-oracle/` (`status: candidate`, `owner: attack-2`)
- **Primary Source & Settled Claims:** Lance Fortnow and Joshua A. Grochow, *"Complexity Classes of Equivalence Problems Revisited"*, `arXiv:0907.4775v2` (*Information and Computation* 209(4):748–763, April 2011, `DOI:10.1016/j.ic.2011.01.006`), **Open Question 5.10 (`open:CFvsKer`, §5.2 `kernels.tex` L763)** and **Section 6.1 Logspace Question (`kernels.tex` L784)**.
  - `PROOF.md` (audited PASS in `AUDIT.md`, verified zero-float in `verify.py` and `notes/check-check-2.md`) proves $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \implies \mathsf{P}^A = \mathsf{NP}^A$ for every oracle $A$ and poly-time $\beta(n) = \omega(1)$ (settling all three parts of `open:CFvsKer` as **YES / NO / NO**, sharply matching Theorem 5.5(2) $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$, and reducing Open Question 5.11 `open:CF!=Ker=PEq` to $\mathsf{P}^O \neq \mathsf{NP}^O \land \mathsf{Ker}^O = \mathsf{PEq}^O$), plus $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL} \implies \mathsf{NL} = \mathsf{UL}$ (resolving §6.1 L784).
- **Verdict:** **PASS** — uncontested across all searched sources as of `2026-11-29T15:46Z`.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,872` files in `watch/snapshots/**`, `15:41Z`):**
   - `.venv/bin/python tools/novelty_grep.py "0907.4775" "CFvsKer" "CF(FP)" "Ker(FP)" "CF(FL)" "Ker(FL)" "Equivalence Problems Revisited"`: **`0` lines across `0/1872` files**.
   - `watch/snapshots/complexity/*.md` (`complexityzoo-index.md`, `openproblemgarden-complexity.md`, `fortnow-blog.md`, `aaronson-blog.md`, `krajicek-updates.md`, `wigderson-updates.md`, swept `2026-11-29T13:55Z`): `0` matches for `0907.4775`, `CF.*Ker`, `complete invariant`, or `canonical form`.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`, `15:42Z`):**
   - Queries `"0907.4775"`, `"CF(FP)"`, `"Ker(FP)"`, `"CF(FL)"`, `"CFvsKer"`: `counts={}` on `0907.4775`, `CF(FP)`, `Ker(FP)`, `CFvsKer`; `"CF(FL)"` returned only 4 unrelated substring/report hits (`Garrison–Seiler–Knowles Conjecture 5.2`, `Balanced Boolean Function Nonlinearity`).
3. **Live `lefttosolve.com` (`15:42Z`):**
   - `GET https://lefttosolve.com/api/problems?search=0907.4775`: `0` matching equivalence-class or `0907.4775` entries (only generic Millennium problems returned).
4. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `15:42Z`):**
   - `abs 0907.4775 --no-cache`: `0907.4775v2` (`2011-06-29T04:42:54Z`) remains the latest version.
   - `query 'all:"0907.4775" OR all:"Equivalence Problems Revisited" OR all:"canonical forms" AND all:"complete invariants"' --max-results 15`: returns only `0907.4775v2` itself, `cs/0608074v4` (Köbler–Verbitsky parallel canonization for bounded-treewidth/planar graphs), `2505.16706v3` (Leavitt path algebras), and `2305.15375v1` (matrix invariant subspaces).
5. **Live ECCC (`https://eccc.weizmann.ac.il/search/`, `15:42Z`):**
   - Queries `0907.4775`, `Fortnow+Grochow`, `canonical+form+complete+invariant`: `0` report hits.
6. **Live GitHub (`gh search`, `15:43Z`):**
   - `gh search repos "0907.4775"`, `gh search code '"CF = Ker"'`, `gh search code '"CF(FP)" "Ker(FP)"'`: `0` hits across all three.
7. **OpenCitations, Crossref & Web Search (`15:43Z`–`15:46Z`):**
   - OpenCitations (`doi:10.1016/j.ic.2011.01.006`): `17` indexed citing DOIs; direct Crossref checks on `10.1142/s0129054114400127` (*Iteration of Invertible Transductions*, 2014), `10.1215/00294527-3867118` (*On Polynomial-Time Relation Reducibility*, 2017), `10.1145/2933412` (*Graph matching*, 2016), `10.1145/3313276.3316356` (*Canonical form for graphs in quasipolynomial time*, 2019), combined with `notes/novelty-gate2-watch-1.md` and `notes/lit-check-h4.md` coverage of the remaining citers (`2301.07123`, `2411.04639`, `2204.13149`, `1604.08558`), confirm **0** resolutions of `open:CFvsKer` or §6.1 L784.
   - Web search (`"Complexity Classes of Equivalence Problems Revisited" OR "0907.4775" "CF = Ker" OR "CF(FL)" "Ker(FL)"` and `"CF = Ker" "P = NP" OR "CF(FP)" "Ker(FP)" "Ladner" OR "diagonalization" 2009..2026`): returns only `0907.4775` and general Ladner/diagonalization background, with `0` prior proofs of $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$ or $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$.

## Near Misses & Why They Do Not Settle the Exact Statement

- **Fortnow–Grochow (`arXiv:0907.4775v2` / *I&C* 2011, Thm. 5.5(2)):** Constructs an oracle $B$ with $\mathsf{P}^B \neq \mathsf{NP}^B$ and $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$ only for *polynomially bounded* equivalence relations, explicitly leaving unrestricted `open:CFvsKer` ($\mathsf{CF} = \mathsf{Ker}$ vs. $\mathsf{P} = \mathsf{NP}$) and §6.1 L784 open.
- **Grochow (`arXiv:2301.07123`) & Finkelstein–Hescott (`arXiv:1604.08558`):** Apply Ladner delayed diagonalization to p-cardinal density and $\mathsf{NPEq}$-intermediate degrees respectively (explicitly excluding canonical forms in `1604.08558`), not to $\mathsf{CF} = \mathsf{Ker}$ or $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL})$.
- **Hoza (`ECCC TR26-323`, Nov 2026):** Claims $\mathsf{NL} = \mathsf{UL}$ unconditionally, which does not prove `PROOF.md`'s Theorem 2 implication $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$.

## What Was Not Covered

- `10.4230/lipics.itcs.2021.31` returned `HTTP 404` on Crossref during this check window (already checked via `notes/lit-check-h4.md` / arXiv).
- Paywalled journal PDFs without arXiv preprints and unpublished/offline manuscripts not indexed on arXiv, ECCC, GitHub, `isitsolved.com`, or web search were not covered.
