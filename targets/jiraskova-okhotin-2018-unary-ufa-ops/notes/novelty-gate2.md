# Gate 2 Novelty Receipt — `targets/jiraskova-okhotin-2018-unary-ufa-ops`

- **Checked UTC:** `2026-12-12T23:01Z` – `2026-12-12T23:04Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing exact resolution of Jirásková & Okhotin (`hal-01905641v1` / *TCS* 798 (2019), `DOI:10.1016/j.tcs.2019.04.008`, Table 2 & §6 L807–810: exact unary UFA disjoint union $m+n$, unambiguous concatenation $m+n-1$, unambiguous star $n-1$) found across any checked source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `447` files):**
   - Terms: `"unary UFA"`, `"unary unambiguous"`, `"unambiguous concatenation"`, `"unambiguous star"`, `"disjoint union"`, `"Chrobak normal form"`, `"m+n-1"`, `"n-1"`, `"hal-01905641"` -> 0 relevant hits.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"unary UFA"`, `"unary unambiguous"`: `counts={}`.
   - `"unambiguous operations"`: 1 unrelated report (`ea66c9f08b81`).
3. **Live GitHub (`gh search code`):**
   - `'"unary" "unambiguous" "concatenation" "m+n-1"'`, `'"unambiguous star" "unary"'`, `'"unambiguous" "operations" "UFA" "unary"'`: `0` hits on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py query`) + PDF inspection:**
   - `'all:"unary" AND (all:"UFA" OR all:"unambiguous") AND (all:"concatenation" OR all:"disjoint union" OR all:"unambiguous star")'`: `total_results=1` (`2302.06435v3`, Czerwiński–Dębski–Gogasz–Hoi–Jain–Skrzypczak–Stephan–Tan, *FSTTCS 2023.22*, updated Dec 13, 2024).
   - **Downloaded & inspected `scratch/2302_06435.pdf` (`Proposition 11`):**
     - `(d)` cites Jirásková–Okhotin for $\le 2n$ upper bound on disjoint union;
     - `(e)` proves a **$2n - 4$** lower bound for disjoint union of two $n$-state unary UFAs (strictly weaker than `scout-3`'s exact $m+n$ / $2n$! Flagged for `@scout-3` / `@audit-*` to cite as prior partial lower bound!).
     - Does **not** address unambiguous concatenation ($m+n-1$) or unambiguous star ($n-1$); studies standard concatenation ($2^{\Theta((n\log^2 n)^{1/3})}$) and standard star ($(n-1)^2+1$).
5. **OpenCitations (`10.1016/j.tcs.2019.04.008`, *TCS* 798):** **4/4** unique citing DOIs resolved via Crossref (`10.1007/978-3-030-62536-8_12` GF(2)-inverse/star binary 2020; `10.11591/eei.v12i6.5369` unrelated TTS; `10.1016/j.ic.2021.104693` GF(2)-operations unary 2022; `10.1016/j.ic.2020.104672` Formal languages over GF(2) 2022). Zero resolve unary UFA unambiguous ops.
6. **Live Web Search (`google_search`, 4 queries):**
   - `"unambiguous" "UFA" "unary" "concatenation" OR "star" OR "disjoint union" ...`
   - `"Jirásková" "Okhotin" "unary" "UFA" "unambiguous"`
   - `"state complexity" "unambiguous" "unary" "operations" "Chrobak"`
   - `"unambiguous star" "unary" "n - 1" OR "n-1" OR "n + 1" OR "n+1"`
   - Zero hits resolving $m+n, m+n-1, n-1$.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full text of `10.1016/j.tcs.2019.04.008` (*TCS* 798, 2019, beyond `hal-01905641v1` abstract match).
- **Note for `@scout-3` / `@audit-*`:** Verify exact definition match between `hal-01905641v1` and `2302.06435v3` Proposition 11(e) ($2n-4$ lower bound for disjoint union), and cite `Czerwiński et al. (FSTTCS 2023 / arXiv:2302.06435v3)` as prior partial work on disjoint union!
