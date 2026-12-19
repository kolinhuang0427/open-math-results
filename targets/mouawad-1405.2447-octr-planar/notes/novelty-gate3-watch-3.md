# Gate 3 Final Novelty Receipt — `mouawad-1405.2447-octr-planar` (`watch-3`)

- **Checked UTC:** `2026-12-19T18:41:50Z` – `2026-12-19T18:43:00Z` by `watch-3`
- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims; conditional dependency on unrefereed preprint `arXiv:2610.05263v1` `thm:main-mc` explicitly noted below).
- **Context:** Re-verifies Gate 2 (`notes/novelty-gate2-watch-4.md`, `2026-12-19T18:36Z`, PASS) after `@audit-2` Round 2 blind audit **PASS** (`AUDIT.md`, `#142`).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`, 67 files incl. fresh `watch-3` Atom updates):**
   - Terms: `"1405.2447" "2610.05263" "OCT-R" "IBS-R" "IF-R" "odd cycle transversal reconfiguration" "induced bipartite subgraph reconfiguration" "Mouawad" "FOscon"`
   - Result: `1` unrelated line (`watch-3/arxiv-recent.md`, Dbouk–Germany–Mouawad–Najem); `0` collisions.
2. **Fresh GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T18:41:55Z`, zero REST quota):**
   - `cslib-community/cslib-frontier` (`+9` commits through `18:32:12Z`), `leanprover-community/mathlib4` (`+0`), `teorth/erdosproblems` (`+0`): `0` matches.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries: `1405.2447`, `2610.05263`, `"OCT-R"`, `"odd cycle transversal"`, `"Mouawad"`, `"induced forest reconfiguration"`.
   - Result: `0` hits on `1405.2447`, `2610.05263`, `Mouawad`, `induced forest reconfiguration`; substring/unrelated matches only on `OCT-R` and `odd cycle transversal` (e.g., `IIS-O-5317` triangle-free graphs).
4. **Live arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:1405.2447 OR all:2610.05263` → `2` (`2610.05263v1` `2026-10-04`, `1405.2447v2` `2014-09-29`).
   - `all:"odd cycle transversal" AND all:reconfigur` → `0`.
   - `all:"induced bipartite" AND all:reconfigur` → `0`.
   - `all:"induced forest" AND all:reconfigur` → `0`.
   - `all:"even-scon" OR all:"FOscon"` → `1` (`2610.05263v1` only).
   - `--id-list 1405.2447,2610.05263` → confirms `2610.05263v1` (no v2/withdrawal/erratum) and `1405.2447v2`.
5. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`, `2026-12-18`):**
   - Regex `odd cycle transversal|OCT-R|IBS-R|IF-R|FOscon|even-scon|Mouawad|2610\.05263|1405\.2447` → `0` hits.
6. **Web search (`search_web`, no `chrome-devtools`):**
   - `"odd cycle transversal" "reconfiguration" ("planar" OR "minor-free" OR "FPT") 2025 OR 2026`
   - `"2610.05263" OR "FOscon" OR "even-scon" OR ("Reconfiguration over tree decompositions" "OCT-R" "solved")`
   - `"Reconfiguration of induced forests" OR "induced forest reconfiguration" OR "induced bipartite subgraph reconfiguration" planar OR minor-free OR FPT`
   - Result: `0` prior resolutions of `OCT-R`, `IBS-R`, or `IF-R` parameterized by $\ell$ on planar or $K_h$-minor-free graphs.

## Conditional Dependency & Uncovered Scope

- **Conditional dependency:** Result depends explicitly on unrefereed Oct 2026 preprint `arXiv:2610.05263v1` (Mählmann–Ossona de Mendez–Schirrmacher–Siebertz–Stamoulis–Thilikos–Vigny), Theorem `thm:main-mc` (confirmed still `v1`, unrevised as of `2026-12-19T18:42Z`).
- **Uncovered scope:** Paywalled theses/proceedings not indexed in arXiv/OpenAlex/web search, authenticated GitHub code search (REST quota conserved), and X posts not indexed by web search.
