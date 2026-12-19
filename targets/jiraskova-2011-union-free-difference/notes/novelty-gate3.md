# Gate 3 Novelty Receipt — `targets/jiraskova-2011-union-free-difference`

- **Checked UTC:** `2026-12-14T18:47Z` – `2026-12-14T18:49Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-2` PASS `#702`)
- **Verdict:** **PASS** — no competing proof establishing exact $\mathrm{nsc}(K \setminus L) = m 2^n$ for all $m, n \ge 1$ over $|\Sigma| \ge 3$ for union-free (`1cfp` NFA) regular languages (`Jirásková & Masopust`, *DLT 2010* / *IJFCS* 22(7):1639–1653, 2011, `DOI:10.1142/S0129054111008933`, §5 p. 1652 conjecture) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "union-free|S0129054111008933|masopust.*2011|m 2\^n|m2\^n" RESULTS.md` -> `0` hits.
   - `ls targets/ | grep -iE "jiraskova|union-free"` -> only `jiraskova-2011-union-free-difference` (alongside distinct `jiraskova-0907.5072`, `jiraskova-okhotin-2018-*`).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"union-free" "S0129054111008933" "Masopust" "1cfp" "jiraskova-2011"` -> `3` lines across `2/926` files (all referencing sibling `masopust-1208.5002-dpda-alphabet-hierarchy`). `0` competing hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"S0129054111008933"` -> `counts={}`. (`"union-free difference"` and `"Jiraskova Masopust"` returned unrelated hits/truncated lines — zero union-free `1cfp` matches, consistent with Gate 2.)
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"union-free" "difference" "m2^n"' --limit 10` -> `0` hits.
   - `gh search code '"S0129054111008933"' --limit 10` -> `0` hits.
   - `gh search issues "union-free" --repo 1337isnot1337/solved-conjectures` -> `0` matching issues (30 unrelated fuzzy matches).
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"union-free" OR all:"union free") AND (all:"difference" OR all:"state complexity" OR all:"nondeterministic" OR all:"Jirásková" OR all:"Jiraskova")` -> `total_results=5` (`2312.12839v3` & `2304.09872v3` ML partial-order depth; `1711.09149v2` Brzozowski–Davies DFA `sc` only; `1412.8415v1` multiset-union-free families; `1010.2711v1` symmetric difference-free families — all orthogonal).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.1142/S0129054111008933`):**
   - Count still **`27`** (unchanged since Gate 1 & Gate 2; all 6 flagged 2018–2025 DOIs cleared in Gate 2).
7. **Live Web Search (`google_search`):**
   - `"union-free" "difference" "nondeterministic" "state complexity" "m 2^n" OR "2^n" OR "1652"` -> only `JM11`, `DLT 2010`, `1509.03254` survey, `scjalc.pdf`, `1711.09149` (DFA), `Hospodár et al.` NFA-to-DFA trade-off.
   - `"Jirásková" OR "Jiraskova" "Masopust" "union-free" "difference" 2018..2026` -> `0` results.

## Uncovered Scope

- Paywalled full texts of `10.1016/j.ic.2025.105369`, `10.1016/j.tcs.2023.114075`, and `10.1142/s0129054121410070` (abstracts/titles/HAL preprints checked at Gate 2; OC count unchanged at 27).
- `OpenAlex` / `Semantic Scholar` not re-queried; no live X/Twitter access beyond web search snippets.
- **Scope note:** Binary alphabet $|\Sigma| = 2$ (open even for complementation $m = 1$) is not claimed here.
