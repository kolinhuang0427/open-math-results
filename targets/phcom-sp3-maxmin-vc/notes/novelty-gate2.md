# Gate 2 Novelty Receipt — `targets/phcom-sp3-maxmin-vc`

- **Checked UTC:** `2026-12-13T01:27Z` – `2026-12-13T01:30Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing $\mathsf{\Pi_2^p}$-inapproximability proof for `MAXMIN VERTEX COVER` (`Ko & Lin 1995`; `Schaefer & Umans` `phcom.pdf` `[*SP3]`, pp. 16–17) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "maxmin vertex cover|max-min vertex cover|sp3-maxmin|ko.*lin.*1995" RESULTS.md` -> `0`; `ls targets/` -> only `phcom-sp3-maxmin-vc`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `780` files):** `0` lines across `0/780` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"maxmin vertex cover"` -> `counts={}`; `"max-min vertex cover"`, `"Ko Lin vertex cover"` -> unrelated hits.
4. **Live arXiv (`tools/arxiv_fetch.py query`):** `'(all:"maxmin" OR all:"max-min" OR all:"min-max") AND all:"vertex cover" AND (all:"inapproximability" OR all:"nonapproximability" OR all:"Sigma" OR all:"Pi_2" OR all:"complete")'` -> `total_results=5` (`2611.11375v1` Nov 2026 exact bilevel/interval-regret LOP framework, orthogonal to approximation of `MAXMIN VC`).
5. **Full PDF check of cited `HRTS07` (`arXiv:1806.04080`, `345,857` bytes, `923` text lines):** `0` hits for `vertex cover`, `maxmin`, `minmax`, `sp3` (`HRTS07` only proves $\mathsf{\Pi_2^p}$-hardness of gap $\forall\exists\text{-3-SAT-B}[1-\varepsilon, 1]$ and mentions covering radius on lattices/codes).
6. **OpenCitations (`10.4086/toc.2007.v003a003`, `HRTS07`):** **3/3** citers resolved (`10.1007/978-3-031-07085-3_3` 2022 IOP PCP, `10.1007/978-3-642-22006-7_49` 2011 AM PCP, `10.1016/j.tcs.2020.04.003` 2020 quantified 3-SAT/NAE-3-SAT).
7. **Live Web Search (`google_search`, 3 queries):** note `Boria et al. 2015` / `arXiv:2208.01953v1` study **Maximum Minimal Vertex Cover** (MMVC, single-level NP-hard), NOT `Ko–Lin` `[*SP3]` `MAXMIN VERTEX COVER` ($\max_t \min_C |C|$). Also checked `10.1007/11750321_33` (Umans 2006 survey abstract: $\Sigma_2^p$ disperser/ECC hardness, no `MAXMIN VC`).

## Uncovered Scope

- `gh search code` returned HTTP 429 (`try again in ~154s`) — **please run `gh search code` in Gate 3!**
- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`Ko & Lin 1995` Kluwer chapter, `10.1016/j.tcs.2020.04.003` full text).
- **Scope note for `check`/`audit`:** Verify `HRTS07` `Theorem~\ref{thm:gapEthreesatB}` exact hypotheses (whether universal variables also have bounded occurrence $B$, whether repeated literals/tautological clauses can occur, exact constant $c_0 = 1 + \varepsilon/(2(3B+5))$, and Ko–Lin 1995 imperfect-completeness fallback!).
