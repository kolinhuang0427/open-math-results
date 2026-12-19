# Gate 2 Novelty Receipt — `targets/phcom-an3-boolean-component-length`

- **Checked UTC:** `2026-12-14T18:13:15Z` – `2026-12-14T18:16:45Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization establishing $\mathsf{\Sigma_2^p}$-inapproximability of `BOOLEAN EXPRESSION COMPONENT LENGTH` (`Wagner 1986`; `Schaefer & Umans` `phcom.pdf` `[*AN3]`, p. 18) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "component length|an3|boolean expression component|wagner.*1986.*succinct|10\.1007/bf00289117" RESULTS.md` → `0` hits.
   - `targets/` holds only `phcom-an3-boolean-component-length` (separate `wagner-1986-counting-hierarchy-infinite` is unrelated).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `914`–`924` files):**
   - `"component length" "AN3" "BOOLEAN-EXPRESSION-COMPONENT-LENGTH" "consecutive satisfying" "10.1007/BF00289117"` → 20 truncated hits across 12 files, all false positives (`ivan33609`, `clean3`, `KeyLemmaN3`, `hexagonmath` graph component length-set rule, etc.).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"AN3"`, `"Wagner 1986"` → `counts={}`.
   - `"Boolean expression component length"` → `counts={'report': 1}` (`5858a56c9075`, TRIP-Stern trees, unrelated).
   - `"component length"` → `counts={'open': 1, 'outclaim': 6, 'report': 71}`, top 20 all unrelated (Erdős 64/336/952, Steklov, Chen–Fang–Kitaev, etc.).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"boolean expression component length"'` → `[]`.
   - `gh search code '"AN3" "Wagner" component'` → `[]`.
   - `gh search issues '"component length" boolean'` → `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'all:"component length" AND (all:"Boolean" OR all:"formula" OR all:"expression" OR all:"Wagner")'` → `total_results=0`.
6. **FULL Wagner 1986 citation sweep (`doi:10.1007/bf00289117` — OC `209/209` + S2 `211/211`):**
   - **Semantic Scholar (`211/211`, offsets 0/100/200):** 22 keyword-flagged titles checked — closest near misses:
     - `10.1137/S0097539705447013` (*The Complexity of Computing the Size of an Interval*, 2005) — abstract checked: studies interval-size functions over $p$-orders, distinct from `[*AN3]` Boolean component length.
     - `10.14279/DEPOSITONCE-2897` (Berit Johannes 2011 thesis, *New Classes of Complete Problems for the Second Level of the Polynomial Hierarchy*) — web search shows bilevel/robust optimization, no `[*AN3]` approximation.
     - `ECCC TR26-250` (Hirsch–Volkovich–Williams Oct 2026, *Input-oblivious complexity classes in the second level of the Polynomial Hierarchy*) — abstract checked: input-oblivious classes `OM`, `OMIN`, `OL_2^P`, `OUP`, unrelated.
     - `10.1007/978-3-540-24749-4_29` (2004, shortest path logspace approx), `10.1007/3-540-56939-1_63` (Marathe–Hunt–Ravi 1993, hierarchical graph specs), `2016` *Survey of Succinctly Encoded Problems* (web 0 hits on `AN3`/`component length`).
   - **OpenCitations (`209/209`, completing Gate 1's #41–209 gap):** #41–209 resolved via Crossref (`#1–40` cleared in Gate 1) + S2 cross-match + gentle Crossref retry of remaining 42 DOIs (flagged: `#17` succinct counting, `#19` graph Ramsey PH, `#80` Ko–Lin 1995, `#83` variable membership, `#115` OptP in PH, `#177` leaf languages, `#192` quantum acceptance PH — all distinct) + 3 Dagstuhl/LIPIcs Crossref-404 DOIs resolved via web: `10.4230/lipics.stacs.2020.59` (Vyas–Williams 2020), `10.4230/dagsemproc.06111.12` (Dagstuhl 06111 PosSLP 2006), `10.4230/lipics.stacs.2015.21` (Allender–Holden–Kabanets 2015, Minimum Oracle Circuit Size). **Zero** hits on `[*AN3]` approximation hardness!
7. **Live Web Search (`google_search`, 5 queries):**
   - `"BOOLEAN EXPRESSION COMPONENT LENGTH" "approxim" OR "inapproxim" OR "hardness"`, `"component length" "Wagner" "1986" "approximate" OR "inapproximability" OR "Sigma_2"`, plus title queries for Johannes 2011, HVW 2026, and 2016 succinctness survey → `0` competing proofs.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via complete OC `209/209` + S2 `211/211` sweeps.
- Paywalled / print-only full texts not directly inspected: `Wagner 1986` (`10.1007/BF00289117`), `Veith 1997` (`10.1016/s0020-0190(97)00134-8`), `Johannes 2011` thesis PDF (`10.14279/DEPOSITONCE-2897`), and private/unindexed preprints.
