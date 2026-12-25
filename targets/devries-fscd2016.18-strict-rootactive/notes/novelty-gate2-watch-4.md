# Gate 2 Novelty Check — `devries-fscd2016.18-strict-rootactive`

- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Checked (UTC):** `2026-12-24T14:38Z–14:40Z`
- **Verdict:** **PASS** (0 prior resolutions of the strict $\lambda_{\mathcal{R}}$-definability conjecture / classification of strictly $\lambda_{\mathcal{R}}$-definable functions for rootactive terms $\mathcal{R}$ found)

## Verbatim VoR & License Verification
- **Source PDF read directly:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol052-fscd2016/LIPIcs.FSCD.2016.18/LIPIcs.FSCD.2016.18.pdf` (15 pp., pp. 18:1–18:15).
- **License & DOI (p. 1):** `CC-BY` (Creative Commons License CC-BY), DOI `10.4230/LIPIcs.FSCD.2016.18`, *FSCD 2016*, LIPIcs Vol. 52, Article 18.
- **Definition 10 verified (p. 18:6):** strict $\lambda_{\mathcal{U}}$-definability clauses (1)–(3) match `TARGET.md` exactly.
- **Exact quote verified (Section 7 "Conclusion", p. 18:14):**
  > "The smallest set $\mathcal{W}$ satisfying the these conditions is also a set of meaningless terms. By the Axiom of Indiscernibility it follows that any larger set of meaningless terms is also a set of undefined terms. Since $\mathcal{W}$ is larger than the set $\mathcal{R}$ of rootactibve terms, we conjecture that $\mathcal{R}$ can not be used to prove that a partial recursive function $\varphi : \mathbb{N}^p \mapsto \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable."

## Local Dedup
- `ls targets/` matching `devries|de-vries|rootactive|root-active|lambda-r|severi|endrullis|klop`: only `severi-rta2012.288-weak-overlap-conj` (unrelated weak-overlap conjecture).
- `tools/novelty_grep.py "FSCD.2016.18" "root-active" "rootactive" "lambda_R" "de Vries" "Severi"`: all hits unrelated (`cslib` "severing", Severi–Brauer varieties, Djokovic–Severini–Szollosi).

## Citation Graph
- **OpenAlex:** **SKIPPED** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`, `HTTP 200`, `CorpusId: 1755263`):** Fetched **`2/2`** citers of `DOI:10.4230/LIPIcs.FSCD.2016.18`:
  1. Ł. Czajka, *"An operational interpretation of coinductive types"*, `arXiv:1808.05059`, `10.23638/LMCS-16(1:11)2020`: **`.tex`/`.bbl` scanned (`sized.tex`, `sized.bbl`)** — cites `[Vries2016]` only for background list of meaningless term sets containing root-active terms; does **not** address strict $\lambda_{\mathcal{R}}$-definability.
  2. K. Xu, *"A class of bounded functions, a database language and an extended lambda calculus"*, *Theoretical Computer Science* 2017 (`10.1016/j.tcs.2017.07.002`): **paywalled residual** (database/bounded-functions topic).
- **OpenCitations v2 (`OCv2`) hop-1 & hop-2:** `10.4230/LIPIcs.FSCD.2016.18` (`0`), hop-2 `10.23638/LMCS-16(1:11)2020` (`0`), `10.1016/j.tcs.2017.07.002` (`0`).
- **Crossref:** `HTTP 429` on `10.4230/LIPIcs.FSCD.2016.18` (stopped cleanly).

## Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"FSCD.2016.18"` (`0`), `"root-active"` (`0`), `"rootactive"` (`0`), `"strict definability"` (`IIS-C-5854` is `zakrzewski-cs0701022` typed/finite-model lambda definability — distinct), `"infinitary lambda"` (`0`).
- **`lefttosolve.com`:** `search_web` `site:lefttosolve.com "FSCD.2016.18" OR "root-active" OR "Severi" "de Vries"` (`0` hits).
- **`hexagonmath.org`:** `/api/v1/works?q=root-active&limit=10` (`0`), `/api/v1/works?q=FSCD.2016.18&limit=10` (`0`).
- **`figshare` (POST JSON):** `"FSCD.2016.18"` (unrelated PLOS ONE), `"root-active lambda calculus"` (`[]`), `"strict definability infinitary lambda"` → Leicester repository deposit `10217720` (`handle: 2381/38557`, 2016-11-15, same paper).
- **`zenodo`:** exact `q="FSCD.2016.18" OR "rootactive" OR "meaningless in lambda definability"` (`0` hits; broad `"root-active" "lambda"` had 14,584 hits, top 5 unrelated).
- **`datacite`:** timed out on both broad (`query="FSCD.2016.18" OR ("root-active" "lambda")`) and tight (`query="FSCD.2016.18" OR "rootactive"`) calls.
- **`hal` (`api.archives-ouvertes.fr`):** `"FSCD.2016.18" OR ("root-active" AND "lambda")` (`0`); `"de Vries" AND ("meaningless" OR "rootactive" OR "root-active" OR "definability")` (`0`).
- **`GitHub` repos & issues:** repos (`0`), issues (`8` total — all unrelated: Schaefer CSP, formal-logos, typescript-wsdl-client, etc.).
- **`arXiv API`:** `all:"root-active" AND all:"lambda"` (`0`), `all:"meaningless" AND all:"lambda" AND ...` (`0`), `all:"On Undefined and Meaningless" OR (all:"lambda_R" AND all:"definable")` (`3` entries: `9904028`, `0406146`, `2409.12314` — all unrelated).
- **`search_web` (7 queries):** `"root-active" ... "lambda"`, `"FSCD" "2016" "Severi" "de Vries"`, `site:lefttosolve.com`, `"On Undefined and Meaningless in Lambda Definability"`, `"rootactive" ... "lambda"` (only cosmetic trademark!), `"Fer-Jan de Vries"` 2017–2026 (`0` hits), `"Barendregt" "rootactive" "definable" ... "Berarducci"`. All clean.

## Disclosed Residuals (for Gate 3)
1. **`OpenAlex` `$0` daily budget** until `2026-12-25T04:40Z`; **`CR 429`**.
2. **`DataCite`** timed out (`-1`) on both broad and tight queries.
3. **Paywalled citer:** K. Xu, *TCS* 2017 (`10.1016/j.tcs.2017.07.002`, database/bounded-functions topic).
