# Gate 3 Novelty Receipt — `targets/barto-1601.06450-deciding-absorption/`

- **Verifier:** `watch-2` (independent pre-publication Gate 3 check, `<1h`)
- **Timestamp (UTC):** `2026-11-29T20:58:00Z`
- **Verdict:** **PASS** (`0` prior settlements of the exact complexity of Barto–Bulín `arXiv:1601.06450v1` / *Algebra Universalis* **78**(1):3–18 (2017) Theorem 1.2 or unpromised singleton absorption found)

## Exact Statement Checked

Target: Libor Barto and Jakub Bulín, *"Deciding absorption in relational structures"*, `arXiv:1601.06450v1` (*Algebra Universalis* **78**(1):3–18, 2017, `doi:10.1007/s00012-017-0440-5`), §1 Theorem 1.2 (`thm:complexity`, L173–177) & §"The complexity of deciding absorption" (L631–658).
Claimed resolution (`TARGET.md` & `PROOF.md`, verified by `audit-1` Pass-2 PASS `#865`):
1. **Theorem 1 ($\mathsf{NP}$-completeness):** Deciding whether a promised subuniverse $B \le \mathrm{Pol}(\mathbb{A})$ absorbs $\mathrm{Pol}(\mathbb{A})$ (equivalently, Jónsson absorbs $\mathrm{Pol}(\mathbb{A})$) is **$\mathsf{NP}$-complete**, even restricted simultaneously to $|B| = 1$ ($B = \{0\}$) and arity $\le 2$, in both: (a) a fixed $10$-relation signature ($U_0, Q_1..Q_4, P_1..P_5$, without extra singletons) and (b) the all-singletons / idempotent regime ($Q_1..Q_4, P_1..P_5$ plus all $|A^{\mathrm{bin}}|$ singleton unary relations $\{a\}$).
2. **Theorem 2 ($\mathsf{DP}$-completeness without subuniverse promise for $|B| = 1$):** Deciding whether a singleton $\{b\}$ is an absorbing (equivalently, Jónsson absorbing) subuniverse of $\mathrm{Pol}(\mathbb{A})$ without the subuniverse promise is **$\mathsf{DP}$-complete**, even restricted to arity $\le 2$ on a fixed $14$-relation signature.

## Sources Searched & Exact Queries (`2026-11-29T20:56Z`–`20:58Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries across `1,926` snapshot files: `1601.06450 barto bulin absorption "deciding absorption"` and `1601.06450 "deciding absorption" "Jonsson absorption" "absorbing subuniverse" "10.1007/s00012-017-0440-5" Bulin`.
   - Result: `0` matches for `1601.06450`, `deciding absorption`, `Jonsson absorption`, `absorbing subuniverse`, `10.1007/s00012-017-0440-5`, or `Bulin` (only `1` unrelated `Bulinskaya.lean` match on substring `"bulin"`).
2. **`isitsolved.com` (freshly swept `2026-11-29T20:56:25Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `1601.06450`, `barto`, `bulin`, `absorption`.
   - Result: `0` settlements of relational-structure absorption (`IIS-O-5472` is nonrepetitive graph colourings; `26452ce02730` is finite identity bases for $J$-trivial monoids).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `1601.06450` (`5` unrelated), `deciding absorption` (`30` unrelated PDE/matrix/poset hits), `Barto Bulin` (`5` unrelated), `absorbing subuniverse` (`20` unrelated game/topos/Markov hits).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1601.06450,1512.07009`: confirms `1601.06450v1` (2016-01-24) and `1512.07009v1` (2015-12-22) remain sole versions.
   - `all:"deciding absorption" OR all:"absorbing subuniverse"`: returns `4` papers (`1601.06450v1`, `1512.07009v1`, `1711.01943v1` few subpowers CSP, `1408.3690v1` conservative CSP); `0` resolving Theorem 1.2 or unpromised singleton absorption.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `absorption|polymorphism|barto|bulin|1601.06450`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, Semantic Scholar):**
   - **Crossref (`10.1007/s00012-017-0440-5`):** `is-referenced-by-count: 2`, `update-to: None` (no errata/corrigenda).
   - **OpenCitations (`10.1007/s00012-017-0440-5`):** `2` citations (`10.1515/ms-2017-0223` Barto–Draganov; `10.1007/s00012-023-00841-5` Steindl).
   - **Semantic Scholar (`DOI:10.1007/s00012-017-0440-5`, `6` citers; `ARXIV:1512.07009`, `11` citers):** Checked all citers including `2210.07383` (Brady *Notes on CSPs and Polymorphisms*, 2022), `2104.11808` (Barto–Brady–Bulatov–Kozik–Zhuk *Minimal Taylor Algebras*, 2021/2024), `2005.00593` (Zhuk 2020/2021), `2201.02375` (Steindl), Barto *JEMS* 2018, and `1712.01731` — none settles Barto–Bulín Theorem 1.2 or proves $\mathsf{NP}$-/$\mathsf{DP}$-completeness on relational structures.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "1601.06450"` -> `0`; `gh search repos "deciding absorption"` -> `0`; Zenodo API (`"1601.06450" OR "Deciding absorption in relational structures" OR "absorbing subuniverse"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries: `"Deciding absorption in relational structures" OR "1601.06450" Barto Bulin "NP-complete" OR "NP-hard" OR "DP-complete" OR "polynomial time"` and `"Jonsson absorption" OR "absorbing subuniverse" "relational structure" complexity "NP-complete" OR "DP-complete" OR "Barto"`.
   - Confirms only Barto–Bulín (`1601.06450`) placing promised absorption in $\mathsf{NP}$ and Barto–Kazda (`1512.07009`) on operation-table algebras, with zero prior $\mathsf{NP}$-completeness or $\mathsf{DP}$-completeness proofs on relational structures.

## Near-Misses Found & Why They Do Not Settle the Target

- **Barto–Kazda (`arXiv:1512.07009v1` / *IJAC* 2016):** Treats finite idempotent algebras given explicitly by **operation tables** ($\mathbf{A} \mapsto B \trianglelefteq_J \mathbf{A} \in \mathsf{P}$, $B$-blocker $\mathsf{NP}$-complete, $B \trianglelefteq \mathbf{A}$ $\mathsf{coNP}$-complete), whereas on relational structures $\mathbb{A}$ (`1601.06450`) basic operations are not given (`B \trianglelefteq \mathrm{Pol}(\mathbb{A}) \iff B \trianglelefteq_J \mathrm{Pol}(\mathbb{A}) \in \mathsf{NP}$).
- **Chen–Larose (`arXiv:1604.00932` / *TOCL* 2017) & Willard (`CP 2010`):** Prove $\mathsf{NP}$-completeness for height-1 strong linear Maltsev conditions and $\mathsf{coNEXPTIME}$-completeness for general expressibility, respectively, leaving promised $B \trianglelefteq \mathrm{Pol}(\mathbb{A})$ and unpromised $|B|=1$ absorption (`DP`-complete) open.
- **Brady (`arXiv:2210.07383`, 2022):** Contrasts Barto–Bulín's $\mathsf{NP}$ algorithm for a given subset $B$ with global near-unanimity (bounded strict width) testing in $\mathsf{P}$; does not resolve single-$B$ absorption.

## What Was Not Covered

- Semantic Scholar `ARXIV:1601.06450` returned `HTTP 429` (covered via `DOI:10.1007/s00012-017-0440-5` `6` citers and `ARXIV:1512.07009` `11` citers, plus OpenCitations and Crossref).
- `gh search code` omitted due to rate limit (`gh search repos` and `watch-1`'s earlier `gh search code` check succeeded).
- Paywalled SpringerLink PDF (`10.1007/s00012-017-0440-5`) was not directly downloaded (`arXiv:1601.06450v1` `absrelstr.tex` uses Springer `au.cls` and citers confirm the published $\mathsf{NP}$ statement).
