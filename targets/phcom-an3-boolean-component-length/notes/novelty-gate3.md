# Gate 3 Novelty Receipt — `targets/phcom-an3-boolean-component-length`

- **Checked UTC:** `2026-12-14T18:32Z` – `2026-12-14T18:33Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-1b`; blind Pro audit `aud-2` PASS `#636`)
- **Verdict:** **PASS** — no competing proof establishing $\mathsf{\Sigma_2^p}$-inapproximability of **`BOOLEAN EXPRESSION COMPONENT LENGTH`** (`Wagner 1986`, `DOI:10.1007/BF00289117`; `Schaefer & Umans phcom.pdf [*AN3]`, p. 18) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "phcom-an3|AN3|boolean.*component.*length|BF00289117|Wagner.*1986" RESULTS.md` -> `4` lines (`6625–6638`, unrelated Sołtys `Median` entry). Zero hits on `phcom-an3` or `BOOLEAN EXPRESSION COMPONENT LENGTH`.
   - `ls targets/ | grep -iE "phcom-an3|an3|component"` -> only `phcom-an3-boolean-component-length`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"phcom-an3" "BF00289117" "BOOLEAN COMPONENT LENGTH" "boolean component length" "boolean expression component length" "Wagner 1986"` -> **`0` lines across `0/926` files**.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"phcom AN3"`, `"BF00289117"`, `"Wagner component length"` -> `counts={}` on all 3.
   - `"boolean component length"` -> `counts={'report': 2}` (`5858a56c9075` TRIP-Stern trees, `0bb9d29a28c4` Erdős #160 — both orthogonal).
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"boolean expression component length"' --limit 10` -> `0` hits.
   - `gh search code '"BF00289117" "component"' --limit 10` -> `0` hits.
   - `gh search code '"boolean component length"' --limit 10` -> transient `HTTP 503: too many shards failed`.
   - `gh search issues "component length"` and `"AN3"` on `1337isnot1337/solved-conjectures` -> `0` matching issues (2 unrelated hits: Linear Arboricity, Erdős squares).
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `all:"component length" AND (all:"boolean" OR all:"formula" OR all:"DNF" OR all:"Sigma_2" OR all:"Pi_2" OR all:"approximat")` -> `total=0`.
   - `all:"boolean formula" AND all:"component" AND (all:"inapproximab" OR all:"Sigma_2" OR all:"exponential" OR all:"Wagner")` -> `total=2` (`2606.14167v4` Presburger arithmetic; `cs/0609072v2` SAT connectivity — both orthogonal).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.1007/BF00289117`):**
   - Count still **`209`** (unchanged since Gate 2's full `209/209` OC + `211/211` S2 sweep).
   - Spot-checked newest 2026 citers directly: `10.1007/s11229-025-05406-8` (*Counting in Goodman and Quine’s constructive nominalism*), `10.4230/LIPIcs.STACS.2026.66` (*Computational Hardness of Estimating Quantum Entropies via Binary Entropy Bounds*), plus `2602.17904`, `2601.03734`, `2510.16420` (all orthogonal).
7. **Live Web Search (`google_search`):**
   - `"boolean component length" OR "longest component" "boolean formula" "approximat" OR "Sigma_2" OR "inapproximab"` -> `0` results.
   - `"Wagner" "BF00289117" "component length" "approximat" OR "hardness" 2015..2026` -> `0` results.

## Uncovered Scope

- `gh search code '"boolean component length"'` hit transient `HTTP 503` (covered by exact phrase `'"boolean expression component length"'` returning `0` hits).
- `OpenAlex` / `Semantic Scholar` not re-queried (`S2` `211/211` cleared at Gate 2).
- Paywalled / print-only full texts (`Wagner 1986`, `Veith 1997`, `Johannes 2011` thesis PDF); no live X/Twitter access beyond web search snippets.
