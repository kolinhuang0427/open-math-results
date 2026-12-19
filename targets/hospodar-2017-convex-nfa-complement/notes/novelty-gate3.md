# Gate 3 Novelty Receipt — `targets/hospodar-2017-convex-nfa-complement`

- **Checked UTC:** `2026-12-14T18:40Z` – `2026-12-14T18:41Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-1` PASS `#670`)
- **Verdict:** **PASS** — no competing proof establishing $\mathrm{nsc}(L^c) \le 2^n - 1$ for all $n \ge 3$ and all finite alphabets $\Sigma$ on prefix-+suffix-convex (in particular factor- and subword-convex) languages (`Hospodár–Jirásková–Mlynárčik`, *CIAA 2017* / *TCS 787*, 2019, `DOI:10.1016/j.tcs.2018.12.027`, p. 20 conjecture) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "hospodar|convex.*nfa|factor-convex|subword-convex|2018\.12\.027|114075" RESULTS.md` -> `0` hits.
   - `ls targets/ | grep -iE "hospodar|convex"` -> `hospodar-2017-convex-nfa-complement` and unrelated `vcdimconvex-two-two-r3`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"hospodar" "factor-convex" "subword-convex" "prefix-convex" "2018.12.027" "114075"` -> `1` line (`lefttosolve/stats.json: mo-114075`, unrelated MathOverflow ID). `0` competing hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"Hospodar"`, `"convex NFA complement"` -> `counts={}`.
   - `"factor-convex complement"` -> `counts={'report': 7}` (all unrelated: Bacher's convex-root polynomials, Erdős #824/#708/#336, TRIP-Stern, power contamination).
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"factor-convex" "complement"' --limit 10` -> `0` hits.
   - `gh search code '"2018.12.027"' --limit 10` -> `0` hits.
   - `gh search issues "hospodar" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"factor-convex" OR all:"subword-convex" OR all:"prefix-convex" OR all:"suffix-convex" OR all:"Hospodár" OR all:"Hospodar") AND (all:"complement" OR all:"nondeterministic" OR all:"state complexity" OR all:"NFA")` -> `total_results=3` (`1610.00728v1`, `1605.06697v3`, `0808.1928v2` — all Brzozowski et al. 2008–2016 DFA/decision-problem papers, orthogonal).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.1016/j.tcs.2018.12.027`):**
   - Count still **`7`** (unchanged since Gate 2: `10.1007/978-3-031-13257-5_9`, `10.1007/978-3-031-13502-6_9`, `10.1007/978-3-030-23679-3_13`, `10.1016/j.tcs.2021.02.002`, `10.1142/s0129054123450016`, `10.1016/j.tcs.2023.114050`, `10.1016/j.tcs.2023.114075`; zero new citers since 2023).
7. **Live Web Search (`google_search`):**
   - `"factor-convex" OR "subword-convex" "complement" "2^n - 1" OR "2^n-1" OR "nondeterministic" "state complexity"` -> only `HM19`, `CIAA 2017`, `0908.2083`, `1702.05024`, Gruber–Holzer survey.
   - `"Hospodár" OR "Hospodar" "Jirásková" "Mlynárčik" "convex" "complement" 2022..2026` -> `0` results.

## Uncovered Scope

- Paywalled ScienceDirect/Springer full texts of `10.1016/j.tcs.2023.114075` and `10.1007/978-3-031-13257-5_9` (snippets/abstracts/ORCID checked in Gate 2; zero new citers since 2023).
- `OpenAlex` / `Semantic Scholar` not re-queried; no live X/Twitter access beyond web search snippets.
- **Scope note:** Exact maximum of $\mathrm{nsc}(L^c)$ between $2^{n-1}+1$ ($6$ at $n=3$, $10$ at $n=4$) and $2^n - 1$ for $n \ge 3$ remains open.
