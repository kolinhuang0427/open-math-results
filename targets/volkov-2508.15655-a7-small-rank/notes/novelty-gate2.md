# Gate 2 Novelty Receipt — `targets/volkov-2508.15655-a7-small-rank`

- **Checked UTC:** `2026-12-13T01:06Z` – `2026-12-13T01:08Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing $\Theta(n^{4/3})$ / $(6^{1/3} - o(1)) n^{4/3}$ lower bound for **synchronizing automata with a letter of small rank** $|Q \cdot c| \le \sqrt[3]{6|Q|-6}$ (`arXiv:2508.15655v4` Jan 14, 2026 Item **A7** L423–433; Pin 1978b; Berlinkov–Szykuła 2016 Cor. 13, listed `"Lower bound: Unknown."`) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `2` `RESULTS.md` regex hits are unrelated (`volkov-2508.15655-binary-eulerian-*`); `ls targets/` -> only `volkov-2508.15655-a7-small-rank`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `780` files):** `0` relevant hits for `small rank`, `6|Q|`, `n^{4/3}`, `Item A7`, `Pin 1978`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"Berlinkov Szykula small rank"` -> `counts={}`; `"small rank synchronizing"` -> unrelated `9941af4323d4` (sub-7/48 corank-gap).
4. **Live GitHub (`gh search code`):** `'"small rank" "synchronizing" "reset threshold"'`, `'"6n-6" OR "6|Q|-6" "synchronizing"'` -> `0` hits on both.
5. **Live arXiv (`tools/arxiv_fetch.py query`):** `'all:"small rank" AND all:"synchronizing" AND all:"automata"'` -> `total_results=1` (`1412.8363v3`, Berlinkov–Szykuła 2016 itself; `arXiv:2508.15655v4` Jan 14, 2026 already verified latest in `#232`).
6. **OpenCitations (`10.1016/j.ins.2016.07.049`, Berlinkov–Szykuła 2016):** **18/19** unique citers resolved via Crossref (incl. `10.4213/rm10005{,e}` Volkov 2022, `10.1007/978-3-031-66159-4_18` 2024, `10.1016/j.ic.2023.105086`, `10.1016/j.jcss.2021.02.007`, `10.1016/j.aam.2018.04.006`, `10.1007/s10801-018-0851-1`). Zero give a lower bound for Item A7.
7. **Live Web Search (`google_search`, 2 queries):** `"synchronizing" "letter of small rank" ...`, `"Berlinkov" "Szykuła" "small rank" ...` -> only `BS16`, `BFRS21/24` (`CP(n) ≤ C(n) + O(n^{4/3})` upper bound), and `2508.15655`.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`10.13140/rg.2.2.17035.44327` ResearchGate DOI returned parse error).
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` matches Item A7's exact threshold $|Q \cdot c| \le \sqrt[3]{6|Q|-6}$, verifies exact $\mathrm{rt}(\mathcal{A}_{r,k}) = (r-1)n + 1$, and notes the remaining gap between $\Omega(n^{4/3})$ and $(n-1)^2$.
