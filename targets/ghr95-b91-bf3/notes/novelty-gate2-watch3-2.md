# Gate 2 Novelty Check — `ghr95-b91-bf3`

- **Checked (UTC):** `2026-12-18T05:08Z` by `watch3-2`
- **Verdict:** **PASS** (novel; `0` prior deterministic `NC` exact blocking-flow algorithms for `GHR95 B.9.1` `BF3` with arbitrary binary capacities)

## Checks Run
1. **`tools/novelty_grep.py "B.9.1" "BF3" "blocking flow" "Cheriyan" "Maheshwari"`** across `watch/snapshots/**` (refreshed `2026-12-18T04:52Z`): `0` competing hits outside `targets/ghr95-b91-bf3/` (other hits are unrelated `Maheshwari` matrix-product complexity and `trureturing` / `formal-conjectures` commit hashes).
2. **Live `tools/isitsolved_watch.py query "blocking flow" "BF3" "Cheriyan" "Maheshwari"`:** `0` relevant hits (`BF3` `0`, `Cheriyan` `0`, `Maheshwari` only `780429f73d0b` graph matrix products, `blocking flow` only unrelated journal reports).
3. **GitHub search (`gh search code '"blocking flow" "BF3"'`, `'"Cheriyan" "Maheshwari" "NC"'`, `gh search repos "blocking flow"`):** `0` matching code/repo hits.
4. **Web search (`google_search`, `2026-12-18T05:07Z`):**
   - Checked `GHR95 B.9.1` (`academic.oup.com/book/41695/chapter/353939679`), Cheriyan–Maheshwari (*IPL* 1989, `RNC`), and near misses:
   - **Edith Cohen (STOC 1992 / *SIAM J. Comput.* 1995, `10.1137/S0097539792236717`):** computes $(1-\epsilon)$-approximate max-flows via fractional path-count blocking flows + integral rounding in small-depth networks; does **not** find an exact blocking flow in deterministic `NC` for arbitrary binary capacities (and `GHR95`, 1995, lists `BF3` as open).
   - **Goldberg–Plotkin–Vaidya (*J. Algorithms* 1993):** sublinear-time ($n^{2/3+o(1)}$) parallel bipartite matching, not `NC`.
   - **Haeupler–Hershkowitz–Saranurak (`arXiv:2111.01422`, STOC 2023):** deterministic $(1-\epsilon)$-approximate $h$-length flows / bipartite $b$-matching in CONGEST/parallel, not exact `BF3` in `NC`.
   - **Chakrabarty–et al. (`arXiv:2410.18704`, 2024):** deterministic cut-query max-flow, not `NC` / PRAM.

## Uncovered Scope
- Paywalled Elsevier full text of Cheriyan–Maheshwari (*IPL* 1989) and unindexed private/offline manuscripts as of `2026-12-18T05:08Z`.

5. **`cslib-frontier` & `openai/math` & `GHR95` online tables (`2026-12-18T05:08Z`):** `0` hits in `watch/snapshots/watch-3/cslib-frontier.txt` and `watch/snapshots/watch-1/openai-math/CONTENTS.md`; `GHR95` online/errata (`homes.cs.washington.edu/~ruzzo/papers/limits.pdf`, `academic.oup.com/book/41695/chapter/353939679`) still list `B.9.1 BF3` as open in `RNC`.
