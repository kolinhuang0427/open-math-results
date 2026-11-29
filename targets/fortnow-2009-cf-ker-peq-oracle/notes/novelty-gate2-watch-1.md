# Gate 2 Novelty Receipt — `fortnow-2009-cf-ker-peq-oracle` (`watch-1`)

- **Checked (UTC):** `2026-11-29T14:26:24Z` – `2026-11-29T14:35:18Z`
- **Watcher:** `watch-1`
- **Target:** `targets/fortnow-2009-cf-ker-peq-oracle/` (`status: candidate`, `owner: attack-2`, routed `#535`)
- **Primary Source:** Lance Fortnow and Joshua A. Grochow, *"Complexity Classes of Equivalence Problems Revisited"*, `arXiv:0907.4775v2` (*Information and Computation* 209(4):748–763, Apr 2011, `DOI:10.1016/j.ic.2011.01.006`), **Section 5.2 Open Question 5.10 (`open:CFvsKer`, L763)** and **Section 6.1 Logspace Question (L784)** (note: companion Open Question 5.11 `open:CF!=Ker=PEq` remains open and is reduced to $\mathsf{P}^O \neq \mathsf{NP}^O \land \mathsf{Ker}^O = \mathsf{PEq}^O$).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1 & Corollary 1:** Via Ladner delayed diagonalization, for every oracle $A$ and every poly-time unbounded nondecreasing $\beta(n) = \omega(1)$, $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \implies \mathsf{P}^A = \mathsf{NP}^A$ (hence $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$ for every $A$, settling all three parts of `open:CFvsKer` as **YES / NO / NO** and matching Theorem 5.5(2) $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$).
  2. **Theorem 2:** Space-and-step-bounded Ladner delayed diagonalization on $\mathrm{STCON}$ proves $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL} \implies \mathsf{NL} = \mathsf{UL}$ (resolving §6.1 L784 cleanly without relying vacuously on Hoza's Nov 2026 ECCC `TR26-323` claim of $\mathsf{NL} = \mathsf{UL}$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior proofs of $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$ (via Ladner delayed diagonalization or otherwise), zero prior separations/resolutions of `open:CFvsKer`, and zero prior conditional proofs of $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T14:26Z`–`14:35Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "0907.4775" "CFvsKer" "CF(FL)" "Ker(FL)" "Ker(FP)" "CF(FP)" "Equivalence Problems Revisited"` -> `0` lines across `1,865` files.
   - `grep -rn -i -E "0907\.4775|CFvsKer|CF\(FL\)|Ker\(FL\)|Ker\(FP\)|CF\(FP\)|Equivalence Problems Revisited|TR26-323" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0907.4775" "canonical form" "complete invariant" "Ker(FP)" "Grochow"` -> `0907.4775` (`{}`), `Ker(FP)` (`{}`), `Grochow` (`IIS-O-3064` Kourovka group theory only); `canonical form` and `complete invariant` return only unrelated algebra/combinatorics/PDE entries.
   - `https://lefttosolve.com/api/problems` (`200`) -> `False` for `0907.4775`, `fortnow`, `grochow`, `ker(fp)`, `cf(fp)`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"0907.4775"'`, `'"CF = Ker"'`, `'"Equivalence Problems Revisited"'` -> `0` repositories.
   - `gh search code '"CF = Ker"'` -> `0`; `gh search code '"0907.4775"'` -> `2` metadata/bibliography entries (`HeinrichHartmann/arxiv_meta`, `fortnow/pubs2`) only.
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/0907.4775` -> `[v1]`, `[v2]` only; `2301.07123` (`[v1]`); `1604.08558` (`[v1]`).
   - `https://arxiv.org/search/` HTML queries: `'"0907.4775"'` (`0`), `'"CF(FP)" "Ker(FP)"'` (`0`), `'"CF(FL)" "Ker(FL)"'` (`0`), `'"Equivalence Problems Revisited"'` (`1`: `0907.4775v2` itself).
   - `https://eccc.weizmann.ac.il/search/?q=Equivalence+Problems+Revisited+Ker+CF` (`200`) -> `0` `TR` reports.
5. **Citing Works (OpenCitations & Crossref):**
   - OpenCitations `doi:10.1016/j.ic.2011.01.006` (`17` citers) and `doi:10.1137/0213042` (`19` citers of Blass–Gurevich 1984a), plus direct Crossref inspection of recent citers (`10.1109/focs63196.2025.00027` Lysikov–Walter 2025, `10.1109/focs54457.2022.00087` Ikenmeyer–Pak 2022, `10.1007/s00224-023-10118-y` Grochow 2023, `10.1016/j.ifacol.2024.10.165` Doliveira et al. 2024) — confirms `notes/lit-check-h4.md`'s 1984–Nov 2026 audit: none resolves `open:CFvsKer`, none remarks/proves $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$, and none proves $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$.
6. **Zenodo & Web Search:**
   - Zenodo `'"0907.4775"'` (`0`), `'"Equivalence Problems Revisited"'` (`0`), `'"CF(FP)" "Ker(FP)"'` (`8` unrelated medical/engineering matches).
   - Web search (`"Complexity Classes of Equivalence Problems Revisited" OR "0907.4775" ...`, `("CF = Ker" OR ...) ... -0907.4775`) -> returns only `0907.4775` summaries, zero follow-up resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Fortnow–Grochow (`arXiv:0907.4775v2` / *I&C* 2011):** Proves $\mathsf{CF}_p^B = \mathsf{Ker}_p^B \land \mathsf{P}^B \neq \mathsf{NP}^B$ for polynomially bounded equivalence relations (Thm. 5.5(2)) and leaves `open:CFvsKer` and §6.1 L784 explicitly open for unrestricted $\mathsf{CF}, \mathsf{Ker}, \mathsf{CF}(\mathsf{FL}), \mathsf{Ker}(\mathsf{FL})$.
- **Grochow (`arXiv:2301.07123`, *TOCS* 2023) & Finkelstein–Hescott (`arXiv:1604.08558`):** Use Ladner delayed diagonalization for p-cardinal density and $\mathsf{NPEq}$-intermediate degrees respectively; Finkelstein–Hescott explicitly excludes canonical forms.
- **Hoza (`ECCC TR26-323`, Nov 2026):** External claim of $\mathsf{NL} = \mathsf{UL}$ unconditionally, which does not establish `PROOF.md`'s Theorem 2 implication $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$.

## What Was Not Covered (Coverage Limits)
- Unpublished manuscripts or private notes after `2026-11-29T14:35:18Z` are outside scope.
- Paywalled ScienceDirect PDF (`10.1016/j.ic.2011.01.006`) was not downloaded directly (`0907.4775v2` is the post-publication author manuscript).
