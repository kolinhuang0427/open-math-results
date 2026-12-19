# Gate 2 Novelty Receipt — `targets/phcom-gt10-generalized-node-deletion`

- **Checked UTC:** `2026-12-14T18:11:56Z` – `2026-12-14T18:13:10Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization establishing $\mathsf{\Sigma_2^p}$-hardness of approximating `GENERALIZED NODE DELETION` (`Rutenburg 1986`; `Schaefer & Umans` `phcom.pdf` `[*GT10]`, p. 11) with $G = K_r$ part of the input (constant factor $c > 1$ or polynomial factor $|V(F)|^{1/2-\varepsilon}$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "generalized node deletion|gt10|rutenburg|clique interdiction|mmww|monotone minimum weight word" RESULTS.md` → `0` hits.
   - `targets/` holds only `phcom-gt10-generalized-node-deletion`.
2. **Local snapshot corpus (`tools/novelty_grep.py`, `924` files):**
   - `"Rutenburg" "GT10" "Generalized Node Deletion" "clique interdiction" "MMWW" "10.1007/BFb0016284"` → `0` lines across `0/924` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"Rutenburg"`, `"GT10"`, `"clique interdiction"` → `counts={}`.
   - `"Generalized Node Deletion"` → `counts={'report': 10}` (all unrelated: Calderbank–Fishburn caps, antipodal agreement, asymmetric depth, TRIP-Stern, etc.).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"generalized node deletion"'` → `[]`.
   - `gh search code '"clique interdiction" inapproximab'` → `[]`.
   - `gh search code '"GT10" "Rutenburg"'` → `[]`.
   - `gh search issues '"generalized node deletion"'` → `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'all:"generalized node deletion" OR all:"clique interdiction" OR all:"monotone minimum weight word"'` → `total_results=2` (`2505.12022v2` *A Reduction-based Algorithm for the Clique Interdiction Problem*, practical data-reduction algorithm, no hardness proof; `2009.04249v1` physics degree distribution).
6. **Citation sweeps (Semantic Scholar + OpenCitations):**
   - **Rutenburg 1986 (`10.1007/BFb0016284`):** S2 `14/14` citers (all unrelated or exact-only: entity enhancing, chase termination, graph dependencies, graph Ramsey, bibliographic coloring survey, `phcom`) + Gate 1 OC `9/9` (incl. `arXiv:2504.14390` exact-only).
   - **TSUZ01 (`10.1145/380752.380790`):** S2 `128/128` citers scanned; keyword hits `['10.1145/1132516.1132612' (Zuckerman 2006 max clique NP-inapprox), '10.1007/s00453-008-9266-z' (dispersers), '10.1007/s00037-005-0197-7' (AM derand)]` — `0` hits on `GENERALIZED NODE DELETION` / clique interdiction.
   - **Umans 1999 (`10.1109/SFFCS.1999.814619`):** S2 `28/28` citers scanned — `0` keyword hits.
   - **`arXiv:2211.02257` (*Certification with an NP Oracle*):** S2 `0` citers.
7. **Live Web Search (`google_search`, 3 queries):**
   - `"GENERALIZED NODE DELETION" "approxim" OR "inapproximability" "Rutenburg" OR "Sigma"`, `"clique interdiction" "inapproximable" OR "inapproximability" OR "hardness of approximation"`, `"2211.02257" "node deletion" OR "clique" OR "GT10"`.
   - **Near misses:** `arXiv:2605.10607v3` (*Continuous Defensive Domination Problems*, Dec 1, 2026) uses only *exact* $\mathsf{\Sigma_2^p}$-completeness of Minimum Cardinality Clique Interdiction (no approximation hardness); `arXiv:2604.21877v2` studies knapsack interdiction approximation; `arXiv:2511.06505` studies robust flow.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via Semantic Scholar + OpenCitations.
- Paywalled / unindexed full texts not directly inspected: `Rutenburg 1986` (`10.1007/BFb0016284`), `Rutenburg 1994`, `Umans 1999` (`10.1109/SFFCS.1999.814619`), `TSUZ01` (`10.1145/380752.380790`).
