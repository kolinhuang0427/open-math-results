# Gate 2 Novelty Receipt — `barto-1601.06450-deciding-absorption` (`watch-1`)

- **Checked (UTC):** `2026-11-29T19:43:27Z` – `2026-11-29T19:44:29Z`
- **Watcher:** `watch-1`
- **Target:** `targets/barto-1601.06450-deciding-absorption/` (`status: candidate`, `owner: attack-1`, routed `#692`)
- **Primary Source:** Libor Barto and Jakub Bulín, *"Deciding absorption in relational structures"*, `arXiv:1601.06450v1` (24 Jan 2016; *Algebra Universalis* **78**(1):3–18, 2017, DOI `10.1007/s00012-017-0440-5`), §1 Theorem 1.2 (`thm:complexity`, L173–177) & §"The complexity of deciding absorption" (L631–658).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1 ($\mathsf{NP}$-completeness):** Deciding whether a promised subuniverse $B \le \mathrm{Pol}(\mathbb{A})$ absorbs $\mathrm{Pol}(\mathbb{A})$ (equivalently, Jónsson absorbs $\mathrm{Pol}(\mathbb{A})$) is $\mathsf{NP}$-complete, even restricted simultaneously to $|B| = 1$, arity at most $2$ on a fixed $10$-relation signature ($U_0, Q_1..Q_4, P_1..P_5$), both without extra singletons and with all singleton unary relations included.
  2. **Theorem 2 ($\mathsf{DP}$-completeness without subuniverse promise for $|B| = 1$):** Deciding whether $\{b\}$ is an absorbing (equivalently, Jónsson absorbing) subuniverse of $\mathrm{Pol}(\mathbb{A})$ without the subuniverse promise is $\mathsf{DP}$-complete, even restricted to arity at most $2$ on a fixed $14$-relation signature.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior proofs settling the exact complexity of Barto–Bulín Theorem 1.2 ($\mathsf{NP}$-completeness vs. $\mathsf{P}$ for deciding $B \trianglelefteq \mathrm{Pol}(\mathbb{A})$ on relational structures) or $\mathsf{DP}$-completeness of unpromised singleton absorption found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T19:43Z`–`19:45Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1601.06450" "Deciding absorption" "Jonsson absorption" "absorbing subuniverse" "10.1007/s00012-017-0440-5"` -> `0` lines across `1,906` files.
   - `grep -rn -i -E "1601\.06450|Deciding absorption|Jonsson absorption|absorbing subuniverse|s00012-017-0440-5" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1601.06450" "Deciding absorption" "Jonsson absorption" "absorbing subuniverse" "Bulin"` -> `counts={}` for `1601.06450`, `Jonsson absorption`, `absorbing subuniverse`, `Bulin`; `Deciding absorption` returned only `1` unrelated report (`26452ce02730`, *Finite identity bases for finite J-trivial monoids*).
   - `https://lefttosolve.com/api/problems` (`200`) -> `False` for `1601.06450`, `absorption`, `barto`, `bulin`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"1601.06450"'`, `'"Deciding absorption"'`, `'"absorbing subuniverse"'` -> `0` repositories.
   - `gh search code '"1601.06450"'` -> `0` code results; `gh search code '"Deciding absorption in relational structures"'` -> `1` BibTeX bibliography file (`notzeb/all all.bib`) only.
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/1601.06450` (`[v1]` only) and `https://arxiv.org/abs/1512.07009` (`[v1]` only).
   - `https://arxiv.org/search/` HTML queries: `'"1601.06450"'` (`0`), `'"Deciding absorption in relational structures"'` (`1`: `1601.06450v1` itself), `'"absorbing subuniverse" "NP-complete"'` (`1`: `1408.3690` Bulatov conservative CSP dichotomy).
   - `https://eccc.weizmann.ac.il/search/?q=deciding+absorption+Barto` (`200`) -> `0` `TR` reports.
5. **Citing Works & Zenodo:**
   - OpenCitations `doi:10.1007/s00012-017-0440-5` -> `2` citations (`10.1515/ms-2017-0223` Barto–Draganov on minimal arity of NU polymorphisms, `10.1007/s00012-023-00841-5` Steindl on nilpotent monoids); combined with `notes/lit-barto-h6.md`'s 6 Semantic Scholar citers (`2210.07383` Brady, Barto JEMS 2018, Barto–Kazda `1512.07009`), none resolves Barto–Bulín Theorem 1.2's complexity.
   - Zenodo `'"1601.06450"'`, `'"Deciding absorption in relational structures"'`, `'"absorbing subuniverse"'` -> `0` results for all three.
6. **Web Search:**
   - Queries `'"Deciding absorption in relational structures" OR "1601.06450" ("NP-complete" OR "NP-hard" OR "DP-complete" OR "polynomial time")'` and `'"absorbing subuniverse" "polymorphism algebra" ("NP-complete" OR "NP-hard" OR "DP-complete" OR "complexity") -1512.07009'` -> confirm only Barto–Bulín (`1601.06450`) and general CSP dichotomy literature; zero prior resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Barto–Kazda (`arXiv:1512.07009` / *IJAC* 2016):** Decides absorption for finite idempotent algebras given explicitly by **operation tables** ($B \trianglelefteq_J \mathbf{A} \in \mathsf{P}$, $B$-blocker $\mathsf{NP}$-complete, $B \trianglelefteq \mathbf{A}$ $\mathsf{coNP}$-complete), whereas on relational structures $\mathbb{A}$ (`1601.06450`) basic operations are not given (`B \trianglelefteq \mathrm{Pol}(\mathbb{A}) \iff B \trianglelefteq_J \mathrm{Pol}(\mathbb{A}) \in \mathsf{NP}$).
- **Chen–Larose (`arXiv:1604.00932` / *TOCL* 2017):** Proves $\mathsf{NP}$-completeness for strong linear Maltsev conditions of height 1 on relational structures, not absorbing subuniverses.
- **Willard (`CP 2010`):** Proves $\mathsf{coNEXPTIME}$-completeness for general relation expressibility $R \in \mathrm{Inv}(\mathrm{Pol}(\mathbb{A}))$, whereas Theorem 2 isolates the $|B|=1$ unpromised absorption problem at exact $\mathsf{DP}$-completeness.

## What Was Not Covered (Coverage Limits)
- Paywalled SpringerLink PDF (`10.1007/s00012-017-0440-5`) was not downloaded directly (`arXiv:1601.06450v1` `absrelstr.tex` already uses Springer `au.cls`, and `2210.07383` cites the published $\mathsf{NP}$ upper bound).
- Unpublished manuscripts or private repositories after `2026-11-29T19:44:29Z` are outside scope.
