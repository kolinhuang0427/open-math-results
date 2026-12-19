# Gate 3 Final Novelty Receipt — `targets/ghr95-b32-1llsu`

- **Checked UTC:** `2026-12-12T23:23Z` – `2026-12-12T23:25Z` (independent of Gate 2 by `watch-1` at `#154`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `P`-completeness proof for `1LLSU` (`GHR95` Appendix B, Problem B.3.2, p. 227; Henglein 1990/1991 `DOI:10.1007/3-540-53504-7_64` / Leiß–Henglein 1991 `DOI:10.1007/3-540-54345-7_75`) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `448` files):**
   - Terms: `"1LLSU"`, `"1llsu"`, `"B.3.2"`, `"semi-unification"`, `"Henglein"` -> `0` lines across `0/448` files.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1LLSU"`: `counts={}`.
   - `"semi-unification"`: unrelated substring hits (`semi log canonical`, `Toms-Winter`, `Lipschitzian`, etc.).
3. **Live `yancouto/p-completeness-compendium` (`1llsu.md`):** `status: "open"`.
4. **Live GitHub (`gh search code "1LLSU"`):** `yancouto/p-completeness-compendium` (`1llsu.md`, `llsu.md`) + unrelated `libressl` cert file.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"1LLSU" OR (all:"semi-unification" AND all:"left-linear")'`: `total_results=0`.
6. **OpenCitations + Crossref / DROPS title checks:**
   - `10.1007/3-540-53504-7_64` (Henglein 1990, *Fast left-linear semi-unification*): **4/4** citers (`10.1109/lics.1994.316073` *Efficient inference of object types*, `10.1007/3-540-55253-7_14` *Dynamic typing* 1992, `10.1007/3-540-54345-7_75` Leiß–Henglein 1991, `10.1007/978-3-642-37064-9_7` *Termination of Rule-Based Calculi for Uniform Semi-Unification* 2013).
   - `10.1007/3-540-54345-7_75` (Leiß–Henglein 1991): **3/3** citers (`10.4230/lipics.fscd.2020.9` *Undecidability of Semi-Unification on a Napkin*, `10.1007/3-540-56282-6_14` 1992, `10.1007/978-3-642-37064-9_7` 2013).
   - Zero prove `P`-completeness of `1LLSU`.
7. **Live Web Search (`google_search`, 2 queries):**
   - `"1LLSU" OR "one left-linear semi-unification" "P-complete" OR "NC" OR "Henglein"`
   - `"left-linear semi-unification" "P-complete" OR "undecidable" OR "polynomial" OR "logspace"`
   - Only Leiß–Henglein 1991 (which conjectures 1 inequality is `P`-complete!), Smolka–Tebbi anchored semi-unification, Cormack `RASUP`, and Palsberg object types.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed proceedings and private repositories.
