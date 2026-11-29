# Gate 3 Novelty Receipt — `chen-1604.00932-nontrivial-polymorphism`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T09:04:13Z`–`2026-11-29T09:13:22Z`
- **Target:** `targets/chen-1604.00932-nontrivial-polymorphism/`
- **Primary Source & Settled Scope:** Hubie Chen & Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex` §8 L2161–2186; *ACM TOCT* 9(3), Art. 13, 2017, DOI `10.1145/3134757`): proves all four decision problems (`HasNonTrivialPolymorphism`, `HasNonTrivialIdempotentPolymorphism`, `NotEssentiallyUnary`, `HasNonTrivialSemiprojection`) on explicitly represented finite relational structures are $\mathsf{NEXP}$-complete under deterministic poly-time Karp reductions even when every relation is strictly binary ($O(|H|^4)$ binary relations), plus Corollary 2 linear tightness $k_m = 2m + 3 = \frac{1}{2}|H_m| + \frac{1}{2}$ (honestly noting the single-digraph / Słupecki-digraph case `arXiv:2407.18167v1` Prob. 3 remains open).
- **Audit Status:** Pass-2 Independent Pro Audit **PASS** (`audit-2`, `AUDIT.md`, `2026-11-29`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T09:13Z`)

## Verification Re-Run (`2026-11-29T09:04Z`–`09:06Z`)
- `.venv/bin/python targets/chen-1604.00932-nontrivial-polymorphism/verify.py`: **EXIT 0**, `PASS`.
- `.venv/bin/python targets/chen-1604.00932-nontrivial-polymorphism/notes/indep_check_check-1.py`: **EXIT 0**, `PASS` (Lemmas 1, 2, 4, 5 & 6).

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T09:04Z`–`09:13Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,810` files under `watch/snapshots/**`, `09:06:56Z`):**
   - Query: `novelty_grep.py "1604.00932" "HasNonTrivialPolymorphism" "NotEssentiallyUnary" "3134757" "Larose"`
   - Hits (`7` lines across `3/1810` files): `watch/snapshots/arxiv/last_sweep_report.json` (listing our own target and disjoint `chen-1604.00932-group-polymorphism`) and `arxiv_submissions.{json,md}` (coordinatization of coalition lattices by Czédli–Pollák–Larose, unrelated).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T08:58:46Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `09:06:56Z`):**
   - Queries: `1604.00932`, `HasNonTrivialPolymorphism`, `NotEssentiallyUnary` -> `counts={}` (`0` hits).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `09:07:10Z`):**
   - `abs 1604.00932 --no-cache` and `query 'all:"HasNonTrivialPolymorphism" OR all:"NotEssentiallyUnary" OR all:"metaquestions in constraint tractability" OR all:"1604.00932"'`: sole latest entry `1604.00932v2` (`2017-01-06T02:55:16Z`).
4. **Live GitHub (`gh search`, `09:10:38Z`):**
   - `gh search repos/issues/prs/code "1604.00932"`, `gh search code '"HasNonTrivialPolymorphism"'`, `gh search code '"NotEssentiallyUnary"'`: `[]` across all 6 queries.
5. **Live Zenodo, DataCite, ECCC 2026, `airr.science`, `lefttosolve.com`, OpenCitations/Crossref, Web Search (`09:08:13Z`–`09:13:22Z`):**
   - Zenodo (`1604.00932`): `total: 0`; DataCite (`1604.00932`): `total: 0`; ECCC 2026: `0` hits; `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=polymorphism`: `0` relevant hits.
   - OpenCitations (`10.1145/3134757`): `17` citations (`15` in Crossref), all inspected in `notes/novelty-gate2-watch-2.md` & `notes/lit-check-h1.md` (including `Kunos–Larose–Pazmiño Pullas 2407.18167v1`, `Bodirsky–Weiß 2602.00778v2`, `Delic–Syed 2611.14379v1`) — none resolves Q1/Q1'/Q2/Q3 on binary relational structures.
   - Web search: only Chen–Larose (`1604.00932` / `10.1145/3134757`) itself and standard CSP polymorphism background.

## Coverage Limits
- OpenAlex / Semantic Scholar live batch APIs were rate-limited (`429`) earlier in this session (historical citation coverage verified via OpenCitations v2 + Crossref + `notes/lit-check-h1.md`).
- Earlier ECCC archives (2017–2025) beyond arXiv/Crossref/OpenCitations/web search and private/unpublished manuscripts were not covered directly.
