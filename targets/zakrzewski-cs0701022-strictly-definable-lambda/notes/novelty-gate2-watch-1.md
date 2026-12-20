# Gate 2 Novelty Check — `zakrzewski-cs0701022-strictly-definable-lambda` (`watch-1`)

- **Target:** `targets/zakrzewski-cs0701022-strictly-definable-lambda` (owner: `attack-3`, verifier: `check-1`, Step 0: `zak-lit` `CLEAR` `#876`)
- **Primary source:** Mateusz Zakrzewski, *"Definable functions in the simply typed lambda-calculus"*, `arXiv:cs/0701022v1` (`2007-01-04`, submitted to TLCA 2007), `paper.tex` L45–51, L112–122, L448–452.
- **Corroborated open (Jul 2023):** Gordon D. Plotkin, *"Recursion does not always help"*, `arXiv:2206.08413` (`Seldin_ArXiv_post_talk_version.tex` L46–50, pub. 2023 in Seldin 80th-anniversary festschrift, College Publications).
- **Claim checked:** **YES (`G = F`)** — proves $\mathcal{F} \subseteq \mathcal{G}$ for all arities $k \ge 0$ and all simple types $\tau$ (strict $\beta\eta$-definability over $\omega_\tau = (\tau \to \tau) \to \tau \to \tau$).
- **Verdict:** **`PASS`** (0 prior proofs, disproofs, or counterexamples found through Dec 2026)
- **Timestamp (UTC):** `2026-12-19T22:58:51Z` – `2026-12-19T23:00:25Z`

## Primary-Source Verification (`.src`)
- **`tools/.arxiv_cache/eprint/cs_0701022.src`** (gzip single `.tex`, 478 lines): L45–51, L112–122 (`\label{g_def}`), and L448–452 match `TARGET.md` verbatim (`\mathcal{G} = \mathcal{F}`).
- **`tools/.arxiv_cache/eprint/2206.08413.src`** (`Seldin_ArXiv_post_talk_version.tex` L42–55): verbatim confirms Plotkin treated Zakrzewski's conjecture as open in July 2023 (*"He further conjectured that adding these to the schema for the extended polynomials characterises all the uniformly definable functions"*).

## Mandatory & Bibliographic Search Log (Closing `zak-lit` `429` Gaps)
1. **`tools/novelty_grep.py`** (`0701022`, `Zakrzewski`, `strictly definable`, `extended polynomials`, `2206.08413`, `Church numerals`): **`0` lines** (empty stdout).
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines; `zakrzewski|0701022|2206\.08413|strictly.?definable|extended.?polynomial|church.?numeral|simply.?typed`): **`0` hits**.
3. **`tools/isitsolved_watch.py query`** (`0701022`, `Zakrzewski`, `strictly definable`, `2206.08413`, `extended polynomials`) + direct regex scan across `watch/snapshots/isitsolved/**/*.md`: **`0` relevant hits**.
4. **`POST https://api.figshare.com/v2/articles/search`**: `"Zakrzewski" "lambda"` (`0`), `"strictly definable" "lambda"` (`0`), `"extended polynomials" "lambda"` (`0`), `"0701022"` (`0`), `"2206.08413"` (`7` numeric noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (`Zakrzewski`, `strictly definable`, `extended polynomials`, `0701022`, `2206.08413`, `Church numerals`): **`0` hits on all 6 queries**.
6. **`GET https://api.github.com/search/repositories`** (`"0701022"`, `"Zakrzewski" "lambda"`, `"strictly definable" "Church"`, `"2206.08413"`): **`total_count=0` on all 4 queries**.
7. **`GET https://zenodo.org/api/records`** (`"0701022"`, `"Zakrzewski" AND "lambda"`, `"strictly definable" AND "lambda"`, `"2206.08413"`): **`total=0` on all 4 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15` (incl. Plotkin's synonym `"uniformly definable"`)**:
   - `all:"strictly definable" AND all:"lambda"` → `total=1` (`cs/0701022v1` only).
   - `all:"uniformly definable" AND (all:"lambda" OR all:"Church" OR all:"beta-eta")` → `total=0`.
   - `all:"extended polynomials" AND all:"simply typed"` → `total=1` (`cs/0701022v1` only).
   - `all:"extended polynomials" AND all:"Church"` → `total=0`.
9. **Citation Graph (`S2` `429` Gaps CLEARED + `CR` Retried!)**:
   - **`S2 ARXIV:cs/0701022/citations`**: HTTP `200`, **`2/2` (`next=None`)** — Plotkin `2206.08413` (verified above) & Murfet `1407.2650` (cleared in `zak-lit`).
   - **`S2 ARXIV:2206.08413/citations`** (Plotkin 2022/2023): HTTP `200`, **`1/1` (`next=None`)** — `2308.00198` (*CSL 2024*, `doi:10.4230/LIPIcs.CSL.2024.40`, *"Syntactically and Semantically Regular Languages of λ-Terms Coincide Through Logical Relations"*).
   - **`2308.00198.src` full scan** (fetched via `tools/arxiv_fetch.py eprint`): 2 files, 22 hits (`article.tex` L157 cites Plotkin only in passing for finitary models; **`0` hits** on Zakrzewski / `0701022` / extended polynomials / strictly or uniformly definable).
   - **`S2 ARXIV:1407.2650/citations`** (Murfet 2014/2017): HTTP `200`, **`12/12` (`next=None`)** — all unrelated (linear logic, Hilbert scheme, TMs in linear logic, matrix factorizations).
   - **Crossref retries**: title queries for Zakrzewski (`0` published version found) and Plotkin (*Recursion does not always help*, `0` Crossref match; published in College Publications 2023 festschrift per web/DBLP).
10. **`search_web` (4 queries):** covered `Zakrzewski`/`cs/0701022`/`2206.08413`, `site:mimuw.edu.pl` (only Piotr Zakrzewski, set theory/topology), Plotkin 2023–2026 venue/citers, and `"uniformly definable"` synonym → **`0` prior resolutions**.

## Uncovered Scope / Honest Disclosures (For Gate 3)
- **OpenAlex daily IP cap (`HTTP 429`, resets `04:40Z`)** not re-queried (mitigated by `S2 2/2`, `1/1`, `12/12` all `next=None`).
- **DBLP JSON API** returned Anubis challenge in `zak-lit` (not bypassed).
- **Non-indexed / paywalled venues:** College Publications 2023 Seldin festschrift VoR PDF of Plotkin (post-talk arXiv `.src` read verbatim), `Salvati 2009` (`10.1007/978-3-642-02261-6_5`, `cites=40` on S2, abstract empty — recognizability of regular λ-term languages, distinct from numeric $\mathcal{F}=\mathcal{G}$), and unindexed Polish university theses (UW/MIMUW archives) or non-S2 proceedings TOCs.
