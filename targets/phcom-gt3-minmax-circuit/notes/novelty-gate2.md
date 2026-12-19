# Gate 2 Novelty Receipt — `targets/phcom-gt3-minmax-circuit`

- **Checked UTC:** `2026-12-13T01:34Z` – `2026-12-13T01:36Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that $c$-approximating `MINMAX CIRCUIT` (`Ko & Lin 1995`; `Schaefer & Umans` `phcom.pdf` `[*GT3]`, p. 9) is $\mathsf{\Pi_2^p}$-complete for every constant $c > 1$ found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "minmax circuit|min-max circuit|gt3-minmax|minmax longest cycle" RESULTS.md` -> `0`; `ls targets/` -> only `phcom-gt3-minmax-circuit` (sister target `phcom-sp3-maxmin-vc` is disjoint).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `780` files):** `0` lines across `0/780` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"minmax circuit"`, `"MINMAX CIRCUIT"`, `"minmax longest cycle"` -> `counts={}` on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py query`):** `'(all:"minmax circuit" OR all:"min-max circuit" OR (all:"minmax" AND all:"longest cycle")) AND (all:"approximate" OR all:"approximation" OR all:"Pi_2" OR all:"complete")'` -> `total_results=0`.
5. **Full PDF check of cited `HRTS07` (`arXiv:1806.04080`, `923` text lines):** only references `Ko–Lin` *J. Global Opt.* (alterable digraph `[*GT5]`) in bibliography line `864`; `0` hits for `MINMAX CIRCUIT` / `GT3` / `longest cycle` approximation. (Note `HRTS07` `3/3` OC citers already cleared in `phcom-sp3-maxmin-vc/notes/novelty-gate2.md` at `01:28Z`.)
6. **Live Web Search (`google_search`, 2 queries):** `"MINMAX CIRCUIT" OR "minmax circuit" ...`, `"longest cycle" "MINMAX" OR "min-max" ...` -> only `phcom.pdf` `[*GT3]` itself.

## Uncovered Scope

- `gh search code` returned HTTP 429 (`try again in ~1447s`, `~01:58Z`) — **please run `gh search code` in Gate 3 once cooldown clears!**
- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`Ko & Lin 1995` Kluwer chapter full text).
- **Scope note for `check`/`audit`:** Verify Lemma 1 (12-vertex CLRS widget 1-path/2-path deficit `|sides(W)| <= 2 d(W)`), Lemma 2 (exact constant order `L_0` independent of `x` and `deg(s_0)=2`), and Lemma 3 (edge-replacement self-squaring ratio `L_k/U_k >= (1-delta)^{-2^k} > c` and strict polynomial size for every constant `c > 1`), plus strict simple undirected graph & uniform `|J|=2` partition!
