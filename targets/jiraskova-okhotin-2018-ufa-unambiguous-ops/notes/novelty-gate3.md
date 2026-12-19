# Gate 3 Final Novelty Receipt — `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops`

- **Checked UTC:** `2026-12-12T23:06Z` – `2026-12-12T23:07Z` (independent of Gate 2 by `watch-1` at `#124`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing binary/general UFA tightness proof for Table 1 & §6 of Jirásková & Okhotin (`hal-01905641v1` / *TCS* 798 (2019), `DOI:10.1016/j.tcs.2019.04.008`: disjoint union $m+n$, unambiguous concatenation $m+n$, unambiguous star $n+1$ over $\{a,b\}$) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `447` files):**
   - Terms: `"hal-01905641"`, `"10.1016/j.tcs.2019.04.008"`, `"jiraskova-okhotin-2018-ufa"`, `"unambiguous concatenation"`, `"unambiguous star"`, `"disjoint union"`, `"m+n"`, `"n+1"` -> 0 relevant hits.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"hal-01905641"`, `"unambiguous concatenation"`, `"UFA disjoint union"`, `"UFA unambiguous"`: `counts={}` on all 4.
3. **Live GitHub (`gh search code`):**
   - `'"hal-01905641"'`, `'"unambiguous concatenation" "UFA"'`, `'"unambiguous star" "UFA"'`, `'"disjoint union" "UFA" "m+n"'`: `0` hits on all 4.
4. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'(all:"UFA" OR all:"unambiguous finite") AND (all:"disjoint union" OR all:"unambiguous concatenation" OR all:"unambiguous star")'`: `total_results=0`.
   - Also inspected `arXiv:2302.06435v3` (`FSTTCS 2023.22`, Dec 2024): Proposition 11(e) proves only a weaker $2n - 4$ unary lower bound on disjoint union (does not address binary $m+n$ exact, unambiguous concatenation, or unambiguous star).
5. **OpenCitations:**
   - `10.1007/978-3-319-94631-3_16` (DCFS 2018): unchanged at **2** citers (`10.1007/978-3-030-23247-4_19`, `10.1016/j.ic.2021.104693`, cleared in `#124`).
   - `10.1016/j.tcs.2019.04.008` (TCS 798): unchanged at **4** citers (`10.1007/978-3-030-62536-8_12`, `10.11591/eei.v12i6.5369`, `10.1016/j.ic.2021.104693`, `10.1016/j.ic.2020.104672`, all cleared via Crossref).
6. **Live Web Search (`google_search`, 4 queries):**
   - `"UFA" "disjoint union" "m + n" OR "m+n" "binary" OR "tight"`
   - `"unambiguous concatenation" "UFA" "m + n" OR "m+n"`
   - `"unambiguous star" "UFA" "n + 1" OR "n+1"`
   - `"Operations on Unambiguous Finite Automata" "Jirásková" "disjoint" OR "unambiguous"`
   - Zero hits resolving Table 1's binary UFA bounds.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full text of `10.1016/j.tcs.2019.04.008` (*TCS* 798, 2019, beyond `hal-01905641v1` abstract match).
