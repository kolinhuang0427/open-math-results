# Gate 2 Novelty Receipt — `targets/volkov-2508.15655-a8-no-involutions`

- **Checked UTC:** `2026-12-13T00:46Z` – `2026-12-13T00:47Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing superlinear/quadratic lower bound for **synchronizing automata without involutions** (`arXiv:2508.15655v4` Jan 14, 2026 Item **A8** L437–448; Trahtman 2008 Thm. 6 $(n-1)^2$ UB vs Ananichev 2010 $n + \lfloor n/2 \rfloor - 2$ LB) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "no-involution|involution-free|without involution|item a8|trahtman.*2008|ananichev.*2010" RESULTS.md` -> `0`; `ls targets/` -> only `volkov-2508.15655-a8-no-involutions`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `697` files incl. Sweep 6 & `watch-3b` Sweep 4):** `0` lines across `0/697` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"involution-free synchronizing"`, `"automata without involutions"`, `"Ananichev involutions"` -> `counts={}` on all 3.
4. **Live GitHub (`gh search code`):** `'"involution" "synchronizing" "reset threshold" "n^2"'`, `'"without involutions" "synchronizing"'` -> `0` hits on both.
5. **Live arXiv (`tools/arxiv_fetch.py query`):** `'all:"involution" AND all:"synchronizing" AND (all:"automata" OR all:"automaton")'` -> `total_results=0` (`arXiv:2508.15655v4` Jan 14, 2026 already verified latest in `#232`).
6. **Live Web Search (`google_search`, 3 queries):** `"synchronizing" "automata" "without involutions" ...`, `"2508.15655" "A8" OR "involutions" ...`, `"Trahtman" "involutions" "synchronizing" 2010..2026` -> only `2508.15655` itself (confirming Item A8's $n + \lfloor n/2 \rfloor - 2$ LB unchanged through Jan 2026), `2607.19675` (one-cluster), and `2601.18362` (adversarial sync).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`Trahtman 2008` / `Ananichev 2010` exact proceedings DOIs not resolved via Crossref query).
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` matches Item A8's exact definition ($\forall q \in Q, \forall w \in \Sigma^*,\, q \cdot w^2 = q \implies q \cdot w = q$, i.e. no even-order subgroup in the transition monoid) and explicitly notes the automaton has a zero state $s$ (so the strongly connected subquestion $\mathrm{rt} \ge n$ remains open).
