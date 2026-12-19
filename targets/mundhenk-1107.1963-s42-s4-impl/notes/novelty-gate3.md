# Gate 3 Novelty Receipt — `targets/mundhenk-1107.1963-s42-s4-impl`

- **Checked UTC:** `2026-12-14T18:35Z` – `2026-12-14T18:36Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-1` PASS `#648`; `tri-1` L15 PASS `#634` w/ $i=1$ optimality caveat)
- **Verdict:** **PASS** — no competing proof establishing $\mathsf{P}$-completeness of $\mathrm{FE}(\mathrm{S4.2}_2^{\rightarrow})$ and $\mathrm{FE}(\mathrm{S4}_2^{\rightarrow})$ (even $\bot$-free 2-variable fragment; `Mundhenk & Weiss, arXiv:1107.1963v3 / LMCS 8(2:3):1–25, 2012`, `DOI:10.2168/lmcs-8(2:3)2012`, §5 L156–157 & Fig. 3) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "1107\.1963|s42|s4-impl|S4\.2|lmcs-8\(2:3\)" RESULTS.md` -> hits only on sibling Report `#410` `mundhenk-1107.1963-bpl0-k40-impl` (which explicitly notes *"bounded-variable $\mathrm{FE}(\mathrm{S4}_i^{\rightarrow}) / \mathrm{FE}(\mathrm{S4.2}_i^{\rightarrow})$ remain open"*).
   - `targets/` holds `mundhenk-1107.1963-s42-s4-impl`, `mundhenk-1107.1963-bpl0-k40-impl`, and `mundhenk-1107.1963-ipci-impl-nc1` (distinct).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"s42-s4" "S4.2_2" "S4_2" "1107.1963" "lmcs-8(2:3)2012"` -> **`0` lines across `0/926` files**.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1107.1963"` -> `counts={}`.
   - `"S4.2 model checking"` & `"S4 two variables model checking"` -> `counts={'report': 1}` (`77d587dc2bcc`, Askey–Wilson moments, orthogonal).
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"S4.2" "P-complete" "model checking"' --limit 10` -> `0` hits.
   - `gh search code '"S4_2" "model checking"' --limit 10` -> `0` hits.
   - `gh search issues "S4.2" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"S4.2" OR all:"S4") AND all:"model checking" AND (all:"bounded" OR all:"two variable" OR all:"variable" OR all:"P-complete")` -> `total_results=1` (`2104.13122v6`, Bednarczyk–Demri *LMCS* 2022, propositional quantification in modal/temporal logics — orthogonal).
   - Cross-check from `18:34Z`: `1107.1963v3` unchanged (`2012-04-25`).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.2168/lmcs-8(2:3)2012`):**
   - Count still **`1`** (unchanged since Gate 2: `doi:10.1016/j.ipl.2015.01.003`, Magirius–Mundhenk–Palenta 2015, primal logic with disjunction — orthogonal).
7. **Live Web Search (`google_search`):**
   - `"S4.2" "S4" "model checking" "two variables" OR "bounded number of variables" "P-complete"` -> only `1107.1963` / `1012.3828` / Felix Weiss publications list (which notes `S4.2` with *one* variable in the *full* modal language, not $\mathrm{S4.2}_2^\to$ / $\mathrm{S4}_2^\to$ implicational).
   - `"S4.2" "Mundhenk" "Weiss" "implicational" 2012..2026` -> `0` results.

## Uncovered Scope

- Full text of `journals/eatcs/MeierMMV12` (2012 EATCS column survey) not retrieved (DBLP entry only).
- `Semantic Scholar` / `OpenAlex` not re-queried (`S2` `ARXIV:1107.1963` had `4` citers at Gate 2, all 2010–2015).
- Paywalled / unindexed theses or workshop notes; no live X/Twitter access beyond web search snippets.
- **Scope note (`#634`):** 1-variable optimality ($\mathrm{FE}(\mathrm{S4.2}_1^{\rightarrow})$ / $\mathrm{FE}(\mathrm{S4}_1^{\rightarrow})$ vs `NC^1` at $i=0$) remains open.
