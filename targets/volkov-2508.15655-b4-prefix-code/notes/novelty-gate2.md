# Gate 2 Novelty Receipt — `targets/volkov-2508.15655-b4-prefix-code`

- **Checked UTC:** `2026-12-13T00:34Z` – `2026-12-13T00:38Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing superlinear ($\Omega(n\log n)$ / $(1-o(1))n\log_2 n$) lower bound for the reset threshold of decoders of **finite maximal binary prefix codes** (`arXiv:2508.15655v4` Jan 14, 2026 Item **B4** L566–582; Biskup–Plandowski 2009b `DOI:10.1016/j.tcs.2009.06.005` $2n-5$ LB vs Berlinkov–Szykuła 2016 $O(n\log^3 n)$ UB) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "prefix code.*synchron|biskup.*plandowski|berlinkov.*szyku|item b4|b4-prefix" RESULTS.md` -> `0`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `696` files incl. Sweep 5 & `watch-3b` Sweep 4):** `"prefix code"`, `"Biskup"`, `"Plandowski"`, `"n log n"`, `"Berlinkov"` -> `0` relevant hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"Biskup Plandowski"`, `"Berlinkov Szykula"` -> `counts={}`; `"prefix code synchronizing"` -> unrelated `e + π` report.
4. **Live GitHub (`gh search code`):** `'"prefix code" "synchronizing" "n log n"'`, `'"Biskup" "Plandowski" "prefix code"'` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'(all:"prefix code" OR all:"prefix codes") AND all:"synchronizing" AND (all:"lower bound" OR all:"reset threshold" OR all:"n log")'` -> `total_results=2`, latest **`arXiv:2611.05675v1`** (Samrath Singh Chadha, Nov 3, 2026, *Quadratic reset bounds for finite maximal prefix codes*) — proves **upper bounds** $(k-1)(4k-5)$ and $2(k-1)^2 - 1$ in terms of **max codeword length $k$** (orthogonal to our lower bound $(1-o(1))n\log_2 n$ in decoder state count $n$!).
6. **OpenCitations (`10.1016/j.tcs.2009.06.005`, Biskup–Plandowski 2009):** first 25 unique citing DOIs resolved via Crossref (incl. `10.1007/978-3-030-28796-2_16` 2019 *On Codeword Lengths Guaranteeing Synchronization* — Springer abstract inspected live: only characterizes coprime two-length synchronizability; `10.4213/rm10005{,e}` Volkov 2022; `10.1016/j.jcss.2020.08.002`; `10.1007/978-3-031-66159-4_18` 2024 one-cluster careful sync). Zero improve the $2n-5$ binary decoder lower bound.
7. **Live Web Search (`google_search`, 3 queries):** confirmed `arXiv:1806.06299` (Ryzhikov–Szykuła 2018) gives inapproximability (and $\Theta(\log^2 k)$ for `0{0,1}^{log k-1} ∪ 1{0,1}^{log k}`), NOT an $\Omega(n\log n)$ lower bound on worst-case reset threshold in $n$.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Verify `BS16` Cor. 17 upper bound ($O(n\log^3 n)$) and cite `arXiv:2611.05675v1` (max codeword length $k$ upper bound) cleanly alongside `2n-5`!
