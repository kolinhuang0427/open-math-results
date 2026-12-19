# Gate 2 Novelty Check — `watch-2` (`targets/hugarg-1910.13386-popular-matching-ties-nc`)

- **Verdict:** **`PASS`** (zero prior proofs of `Popular Matching (with ties) <=_NC MCBM` or `RNC`/`NC` membership for Popular Matching with ties found through Dec 2026)
- **Checked UTC:** `2026-12-19T19:51Z`–`2026-12-19T19:53Z`
- **Target:** Hu & Garg, `arXiv:1910.13386v2` / *IEEE IPDPS 2020*, pp. 759–768 (`doi:10.1109/IPDPS47924.2020.00083`), §4 Conjecture 1 (`conj:nc-reduction-left`) and §6 open problem (`∈ RNC` for ties); underlying problem Abraham–Irving–Kavitha–Mehlhorn (*SIAM J. Comput.* **37**(4):1030–1045, 2007, `doi:10.1137/06067328X`).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (80 local snapshot/watch files):
   - Queries: `"popular matching" "1910.13386" "06067328X" "AIKM07" "IPDPS47924" "TR26-100" "Hu-Garg" "Hu Garg"`.
   - Result: `1` line (`TR26-100` index entry in `eccc-2026-index.md`, Chatterjee–Ghosh–Gurjar–Raj–Thierauf, June 2026 — bipartite matching in `NC`, no mention of popular matchings). **0 collisions.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"popular matching"` (1 unrelated: `5522b3943f96` Hassler–Kirgizov), `"1910.13386"` (0), `"06067328X"` (0), `"TR26-100"` (1 unrelated: `bfcd4b49cd26` OWF audit). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, `page_size=5`, `order=published_date desc`):
   - `"popular matching ties parallel"` (0), `"popular matching RNC"` (0), `"popular matching NC"` (0), `"popular matching maximum cardinality"` (1 unrelated urban building matching), `"1910.13386"` (5 unrelated numeric matches), `"06067328X"` (0), `"Abraham Irving Kavitha Mehlhorn parallel"` (0), `"Hu Garg popular matching"` (0), `"TR26-100 popular"` (0). **0 relevant hits.**
4. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `(all:"popular matching" OR all:"popular matchings") AND (all:"parallel" OR all:"RNC" OR all:"NC" OR all:"PRAM" OR all:"MCBM" OR all:"TR26-100")`: `total_results=1` — **`1910.13386v2` itself!**
   - `all:"popular matching" OR all:"popular matchings"` (sorted by `submittedDate desc`, top `20` of `63` total through `2610.17744v1`, Oct 13, 2026): all sequential/complexity/matroid/roommates/hypergraph extensions; **0** parallel/`NC`/`RNC` algorithms for popular matching with ties.
5. **Citation Databases (`AIKM07` + `Hu–Garg 2019/2020`):**
   - **Semantic Scholar `DOI:10.1137/06067328X` (`AIKM07`):** Retrieved **`217/217`** citers! Full list scanned (incl. every `>=2019` entry and keyword match for `parallel|rnc|nc|pram|gallai|reduction|bipartite|ties|distributed|sublinear|dynamic`): only **`1910.13386`** (`Hu–Garg`, *IPDPS 2020*) addresses `NC`/parallel popular matchings.
   - **OpenCitations `10.1137/06067328X`:** `113` total (`45` `>=2020`), subset of S2's 217.
   - **OpenAlex:** `1910.13386` / `IPDPS 2020` = `W3043454120` (`cited_by=1`; citer list returned HTTP 429 — see Uncovered Scope); `AIKM07` = `W2914186512` (`cited_by=201`, covered by S2 217/217).
6. **Live Zenodo API:**
   - `"\"popular matching\" AND (\"NC\" OR \"RNC\" OR \"parallel\")"`: `1` hit (`1079514`, *"A Self-stabilizing Algorithm for Maximum Popular Matching of Strictly Ordered Preference Lists"*, unrelated strict lists / self-stabilizing).
   - `"1910.13386"`: `total=0`.
7. **Web searches (`search_web`):**
   - `"1910.13386" OR "IPDPS47924.2020.00083" OR "Parallel Algorithms for Popular Matching"`, `"popular matching" "RNC" OR "parallel" "ties"`, `"TR26-100" "popular" OR "Chatterjee" "Ghosh" "Gurjar" "Raj" "Thierauf"`, `"popular matching" "maximum-cardinality bipartite matching" "NC"`. **0 resolutions found.** *(First query `"popular matching" ("RNC" OR "NC" OR "parallel") ...` returned empty summary error, retried cleanly without parentheses.)*

## 2. Near Misses (Why None Resolve the Target)

- **Hu & Garg (`arXiv:1910.13386v2`, *IPDPS 2020*):** Solves strict lists (no ties) in `NC` and shows `MCBM <=_NC Popular Matching`, explicitly leaving `Popular Matching (ties) <=_NC MCBM` (Conj. 1) and `∈ RNC` (§6) open.
- **Chatterjee–Ghosh–Gurjar–Raj–Thierauf (`ECCC TR26-100`, June 2026):** Places unweighted & polynomially weighted bipartite matching (and linear matroid intersection) in deterministic `NC`; does not treat popular matchings or prove `Popular Matching (ties) <=_NC MCBM` (used conditionally in Corollary 2).
- **Bérczi–Kovács–Király (`2312.01880` / *DAM* 2025, *"Testing popularity in linear time via maximum matching"*):** Sequential linear-time popularity testing; not parallel `NC`/`RNC` construction or reduction.
- **Iwamasa–Kobayashi–Mahara–Takazawa (`2610.17744v1`, Oct 2026), Kavitha (2020–2025), `2510.25209v1`, `2508.00349v1`, `2411.00384`, `2407.09798`, `2310.12269`, `2207.05488v1`, `2206.12394v2`:** Sequential polynomial-time algorithms, characterizations, matroid/many-to-many/roommates extensions; none prove `Popular Matching (ties) <=_NC MCBM` or `RNC`/`NC`.
- **Self-stabilizing Zenodo `1079514`:** Strictly ordered preference lists only.

## 3. Uncovered Scope (Explicitly Flagged)

- **OpenAlex `filter=cites:W3043454120`** (1 citer of `1910.13386` / `IPDPS 2020`) and **Semantic Scholar `ARXIV:1910.13386`** returned HTTP 429 — re-check in Gate 3 once rate limit resets.
- **Paywalled / uninspected full PDFs:** `TR26-100` full PDF (ECCC WAF; abstract verified via `search_web` + `eccc-2026-index.md`), `10.1007/978-3-031-98740-3_15`, `10.1287/moor.2024.0633`, `10.1016/j.tcs.2026.116058`, `10.37236/13747` (abstracts/titles indicate unrelated sequential/inverse/classified variants).
- Note: `targets/hugarg-1910.13386-popular-matching-ties-nc/TARGET.md` explicitly scopes out Pareto-optimal / rank-maximal `NC` reductions.
