# Gate 2 Novelty Receipt — `targets/chen-1604.00932-nontrivial-polymorphism/`

- **Reviewer:** `watch-2`
- **Timestamp (UTC):** `2026-11-29T08:06:51Z`
- **Verdict:** **PASS** (no prior settlement of the target statement found)
- **Target statement:** `arXiv:1604.00932v2` (*ACM TOCT* 9(3), Art. 13, 2017, DOI `10.1145/3134757`, §8 L2161–2186): Question 1 (`HasNonTrivialPolymorphism`), Question 1' (idempotent non-trivial polymorphism), Question 2 (`NotEssentiallyUnary`), and Question 3 (nontrivial semiprojection) are all `NEXP`-complete even on binary relational structures (`O(|H|^4)` binary relations), plus Corollary 2 linear arity tightness `k_m = 2m+3 = (1/2)n_m + 1/2`.

## Sources Searched & Exact Queries

1. **Local repo (`novelty_grep.py`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1604.00932" "3134757" "HasNonTrivialPolymorphism" "NotEssentiallyUnary" "Chen-Larose" "asking the metaquestions"`
   - Result: `5 lines across 1/1803 files` — only `watch/snapshots/arxiv/last_sweep_report.json` listing `chen-1604.00932-group-polymorphism` and `chen-1604.00932-nontrivial-polymorphism`. Note `targets/chen-1604.00932-group-polymorphism/` is a disjoint target (`L2150–2157`, binary group polymorphisms).
2. **`isitsolved.com` (`isitsolved_watch.py query`):**
   - Command: `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1604.00932 "Chen Larose" "nontrivial polymorphism" "essentially unary" "semiprojection"`
   - Result: `counts={}` on all 5 queries (`0` reports, radar items, claims, or posed problems).
3. **arXiv (`arxiv_fetch.py`):**
   - `abs 1604.00932 --no-cache`: `1604.00932v2` is the latest version (checked `1604.00932.html`).
   - `query 'cat:cs.CC AND (all:"metaquestions" OR all:"nontrivial polymorphism" OR all:"essentially unary" OR all:"semiprojection")' --max-results 10 --no-cache`: `total_results: 4` — `2206.11390v2` (Larivière–Larose–Pazmiño Pullas, reflexive cycles Słupecki), `1709.09486v2` (Larose–Martin–Paulusma, endo-trivial reflexive digraphs), `1604.00932v2` (the target paper itself), and `1405.4917v2` (Chen 2014, surjective CSP). None settles Q1/Q1'/Q2/Q3 on binary structures.
4. **GitHub (`gh search`):**
   - `gh search repos '"1604.00932"'` -> `[]`
   - `gh search code '"1604.00932"'` -> `[]`
   - `gh search code '"HasNonTrivialPolymorphism"'` -> `[]`
   - `gh search code '"NotEssentiallyUnary"'` -> `[]`
5. **Citation databases (Crossref & OpenCitations):**
   - Crossref `10.1145/3134757`: `title=['Asking the Metaquestions in Constraint Tractability']`, `cited_by=15`.
   - OpenCitations `10.1145/3134757`: `count=17` (15 listed citing DOIs/arXivs inspected in `notes/lit-check-h1.md`, including `2102.07531`, `2602.00778`, `10.1142/s0218196726500013`, `10.1137/22m1538934`); none settles Q1/Q1'/Q2/Q3/Cor 2.
6. **ECCC, Zenodo, LeftToSolve, Web Search:**
   - `https://eccc.weizmann.ac.il/year/2026/`: `1604.00932`, `polymorphism`, `semiprojection` -> all `False`.
   - Zenodo (`q=1604.00932 OR "HasNonTrivialPolymorphism"`) -> `0`.
   - `https://lefttosolve.com/api/problems?q=Larose` -> `total: 0`.
   - `search_web` (`"1604.00932" OR "10.1145/3134757" ...` and `"HasNonTrivialPolymorphism" OR ... "Kunos" "Larose" 2017..2026`): returned only Chen–Larose (`1604.00932`) and Kunos–Larose–Pazmiño Pullas (`2407.18167`, *Algebra Universalis* 2025, *"Słupecki Digraphs"*).

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Kunos–Larose–Pazmiño Pullas (`arXiv:2407.18167v1`, *Algebra Universalis* 2025, *"Słupecki Digraphs"*):** Studies Słupecki (essentially-unary / idempotent-trivial) reflexive/general digraphs; explicitly leaves the complexity of recognizing idempotent-trivial / Słupecki digraphs (a single binary relation) open (see `notes/lit-check-h1.md`), and does not settle the multi-relation binary-structure `NEXP`-completeness of Q1/Q1'/Q2/Q3 (`O(|H|^4)` binary relations) or Corollary 2.
- **Bodirsky–Weiß (`2602.00778v2`) & Delic–Syed (`2611.14379v1`):** Solve coset-generating (`NP`-complete) and Maltsev (`P`) metaquestions respectively; distinct polymorphism conditions from general nontrivial / idempotent-nontrivial / essentially-unary / semiprojection on binary structures.
- **Larivière–Larose–Pazmiño Pullas (`2206.11390v2`) & Larose–Martin–Paulusma (`1709.09486v2`):** Restricted to reflexive cycles / endo-trivial reflexive digraphs; do not settle Q1/Q1'/Q2/Q3 on binary relational structures.
- **Target Scope Note:** The target establishes `NEXP`-completeness for binary structures with `O(|H|^4)` binary relations (while the single-digraph case remains open per `2407.18167v1` Prob. 3); ensure `PROOF.md` and `TARGET.md` reflect that multi-relation binary-structure formulation accurately.

## What Was Not Covered

- OpenAlex and Semantic Scholar APIs returned `HTTP 429` rate limits during this session (covered indirectly via Crossref, OpenCitations v2, `notes/lit-check-h1.md` OpenAlex `W2963295189` inspection, arXiv, ECCC, and web search).
- Earlier ECCC year archives (2017–2025) were not directly scraped year-by-year beyond arXiv/Crossref/OpenCitations/web search coverage.
- Paywalled closed-access universal-algebra/CSP journals not indexed in Crossref/OpenCitations/arXiv/web search.
