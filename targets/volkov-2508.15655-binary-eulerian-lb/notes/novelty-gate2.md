# Gate 2 Novelty Receipt — `targets/volkov-2508.15655-binary-eulerian-lb`

- **Checked UTC:** `2026-12-12T23:51Z` – `2026-12-12T23:54Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof of Martyugin's $(n^2 - 5)/2$ binary Eulerian synchronizing DFA lower bound for odd $n \ge 5$ (`arXiv:1604.02879v2` §1/§5 / *DLT 2016* `DOI:10.1007/978-3-662-53132-7_31`; `arXiv:2508.15655v4` Jan 14, 2026 Item **A7** L416) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "eulerian|1604\.02879|2508\.15655|szyku|vorel|gusev|martyugin|n\^2\s*-\s*5" RESULTS.md` -> 0 hits; `ls targets/` -> only unrelated `volkov-2508.15655-conjB2`, `szykula-2608.24245-conj{2,9}`, etc.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 20` across `604` files incl. Sweep 4 & `watch-3b` Sweep 2/3):**
   - Only `2611.00635` (quasi-Eulerian degree 1, orthogonal) and Kučera–Savický–Vorel 2019 (unrelated).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"2508.15655"`, `"1604.02879"`, `"Eulerian synchronizing"`, `"Martyugin"`: `counts={}`.
   - `"binary Eulerian"`: 4 unrelated hits (delta-matroids, cycle covers, etc.).
4. **Live GitHub (`gh search code`):**
   - `'"binary Eulerian" "synchronizing"'`, `'"Eulerian" "reset threshold" "n^2-5"'`: `0` hits.
   - `"2508.15655"`, `"1604.02879"`: surfaced **`elder-plinius/V3R1T4S`** (`eulerian-synchronizing-szykula-vorel-bound.md`, inspected directly: explicitly lists the binary Eulerian $(n^2-5)/2$ series as **open as of `2026-10-30`**, with Gusev 2011 $(n^2-3n+4)/2$ as best published binary LB), `MColbrook/AIM` (Trahtman error note only), `Toolbloxindex/solved-problems` (list of arXiv queries only), and `bespokelabsai/conjecture-bench` (general Černý conjecture).
5. **Live arXiv (`tools/arxiv_fetch.py`) + HTML inspection:**
   - `abs 2508.15655 --no-cache`: sole versions `[v1]..[v4]` (latest Jan 14, 2026).
   - **`arXiv:2608.24245v2` (Szykuła, *Synchronizing Automata: Open Problems*, Aug 2026):** inspected HTML directly — improves general Eulerian upper bound to $n^2 - n\log_2 n + O(n)$ (Cor 20) and cites $\lfloor(n^2-3)/2\rfloor$ for 4-letter Eulerian; contains **0 mentions** of Martyugin or $(n^2-5)/2$.
   - `query 'all:"Eulerian" AND all:"synchronizing"'`: 0 competing binary lower-bound papers (`arXiv:2609.21603v1` Sep 2026 studies extending-word length $n-1$ only, confirming no reset bound follows).
6. **OpenCitations (`10.1007/978-3-662-53132-7_31`, Szykuła–Vorel DLT 2016):** **4/4** records resolved (`10.1007/978-3-030-24886-4_5` 2019 minimum rank, `10.4213/rm10005` & `rm10005e` Volkov 2022 Russian Math Surveys). Zero prove Martyugin's $(n^2-5)/2$ series.
7. **Live Web Search (`google_search`, 4 queries):** zero competing proofs (only `1604.02879v2`, `2609.21603v1`, Gusev 2011/2013, `2207.05495v1`, `hal-04488204`).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
