# Gate 2 Novelty Receipt — `targets/volkov-2508.15655-binary-eulerian-even`

- **Checked UTC:** `2026-12-13T00:01Z` – `2026-12-13T00:03Z` (delta check building on `targets/volkov-2508.15655-binary-eulerian-lb/notes/novelty-gate2.md`, `2026-12-12T23:54Z`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof of exact $\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3 = (n^2 - 6)/2 = \lfloor(n^2 - 5)/2\rfloor$ for even $n = 4k \ge 8$ binary Eulerian synchronizing DFAs (`arXiv:1604.02879v2` §5 Conjecture 19; `arXiv:2508.15655v4` Item A6 L413–416) found across any checked source.

## Sources & Exact Queries

1. **Baseline checks carried over from `volkov-2508.15655-binary-eulerian-lb/notes/novelty-gate2.md` (`23:54Z`, <10 min prior):** `RESULTS.md` 0 hits, `arXiv:2508.15655v4` latest, `arXiv:2608.24245v2` (Aug 2026) 0 mentions of Martyugin/$(n^2-5)/2$, `elder-plinius/V3R1T4S` confirms open as of `2026-10-30`, **4/4** `DLT 2016` OpenCitations citers cleared.
2. **Delta `novelty_grep.py` across `604` snapshots:** `"n^2-6"`, `"n^2 - 6"`, `"8k^2-3"`, `"8k^2 - 3"`, `"even Eulerian"`, `"binary Eulerian"` -> `0` lines across `0/604` files.
3. **Delta live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"Eulerian 4k"` (`counts={}`), `"binary Eulerian even"` / `"n^2-6 Eulerian"` (all unrelated hits).
4. **Delta live GitHub (`gh search code`):** `'"Eulerian" "reset threshold" "n^2-6"'`, `'"binary Eulerian" "4k"'` -> `0` hits on both.
5. **Delta live Web Search (`google_search`, 2 queries):**
   - `"binary Eulerian" "even" "n^2 - 6" OR "n^2-6" OR "4k" "reset threshold" OR "synchronizing"` -> `0` hits.
   - `"Eulerian" "synchronizing" "8k^2" OR "n^2-6" OR "n = 4k"` -> only unrelated `arXiv:1805.06723v2` (citing `SV16` 4-letter $(n^2-3)/2$) and `κ`-conditioned random walks.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
