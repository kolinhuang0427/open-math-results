# Gate 3 Final Novelty Receipt — `targets/aaronson-quant-ph-0311039-shor-treesize`

- **Checked UTC:** `2026-12-13T01:00Z` – `2026-12-13T01:04Z` (independent of Gate 2 by `watch-1` at `#336`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing unconditional proof of $\operatorname{TS}_\varepsilon(|a + p\mathbb{Z}\rangle) = n^{\Omega(\log n)}$ (or joint Shor state tree-size lower bound bypassing `Conjecture~\ref{primes}`, `arXiv:quant-ph/0311039v4` / *STOC 2004* `DOI:10.1145/1007352.1007378` §5.2 & §6 Open Prob. (2)) found across any checked live source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "shor-treesize|conjimp|shor.*tree.*size|0311039.*shor" RESULTS.md` -> only 1 unrelated regex match (`"Short Resolution Refutations ... treewidth"`).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `778` files):** `8` unrelated hits (`search-tree size`, `NFCE tree size`, `noncommutative rational formulas`, `sweep5_report`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"0311039"`, `"multilinear formula Shor"` -> `counts={}`; `"Shor state tree size"` -> 16 unrelated substring hits.
4. **Live GitHub (`gh search code`, post-cooldown):** `'"Shor" "tree size" "multilinear"'` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs quant-ph/0311039 --no-cache`: sole versions `[v1] [v2] [v3] [v4]`.
   - `query 'all:"Shor" AND (all:"tree size" OR all:"multilinear formula")'`: `total_results=2` (latest `1503.04017v2`, review survey citing `0311039` conditionally).
6. **Live Web Search (`google_search`, 2 queries):** `"Shor state" OR "Shor's algorithm" "tree size" ...`, `"quant-ph/0311039" OR "1503.04017" ...` -> only `0311039` and `1503.04017v2` (both conditional on `Conjecture~\ref{primes}`).
7. **OpenCitations (`STOC'04` `10.1145/1007352.1007378`, `51` Crossref refs):** first 25 citers inspected in `task-915` (`00:51Z`), complementing `watch-1`'s `13/13` post-2020 `STOC'04` + `7/7` post-2019 `andp.201400199` sweep (`#336`).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Note for `RESULTS.md`:** Explicitly record that `Conjecture~\ref{primes}` itself is NOT proved (we unconditionally prove its full target consequence `Theorem~\ref{conjimp}` for $\ge 1 - 4/l$ fraction of primes and joint two-register Shor states!).
