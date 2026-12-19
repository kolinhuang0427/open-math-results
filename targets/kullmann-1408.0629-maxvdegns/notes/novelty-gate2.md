# Gate 2 Novelty Receipt — `targets/kullmann-1408.0629-maxvdegns`

- **Checked UTC:** `2026-12-13T00:50Z` – `2026-12-13T00:52Z` (delta check building on `targets/kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md`, `2026-12-13T00:38Z`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k}) = 4$ for all $k \ge 2$ (`arXiv:1408.0629v5`, Jan 20, 2017, §1.3.1 `Question que:maxvdegns`, L2083–2085) found across any checked source.

## Sources & Exact Queries

1. **Baseline carried over from `kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md` (`00:38Z`, <15 min prior):** `arXiv:1408.0629v5` latest, `5/5` `SAT'11` OpenCitations citers cleared, `isitsolved` `1408.0629` shows only our own sibling `IIS-C-2777`/`2778`.
2. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "maxvdegns|que:maxvdegns|maxvdeg" RESULTS.md` -> `0`; 5 sibling `1408.0629` targets are completely disjoint.
3. **Delta `novelty_grep.py` across `697` snapshots:** `"maxvdegns"`, `"maxvdeg"` -> `0` hits.
4. **Delta live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"maxvdegns"`, `"maxvdeg"` -> `counts={}`.
5. **Delta live GitHub (`gh search code`):** `"maxvdegns"` -> `0` hits.
6. **Delta live Web Search (`google_search`, 1 query):** `"maxvdegns" OR "maxvdeg" "Kullmann" "Zhao" "4"` -> `0` hits.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Verify `F_k` is indeed nonsingular ($\mathrm{ld}(x) = 2$ for every literal), in $\mathcal{MU}'_{\delta = k}$ for every $k \ge 2$ (all $3k-2$ deletion witnesses), and that no $F \in \mathcal{MU}'_{\delta = k}$ ($k \ge 2$) can have $\mathrm{maxvdeg}(F) \le 3$ (since every variable occurring $\ge 2$ times positively and $\ge 2$ times negatively automatically has $\mathrm{vd}_F(v) \ge 4$!).
