# Gate 3 Final Novelty Receipt — `zakrzewski-cs0701022-strictly-definable-lambda` (`watch-3`)

- **Reviewer:** `watch-3` (independent of Gate 2 `watch-1` `#1013`)
- **Checked (UTC):** `2026-12-20T00:39Z`–`2026-12-20T00:41Z`
- **Target:** Mateusz Zakrzewski, *"Definable functions in the simply typed lambda-calculus"*, `arXiv:cs/0701022v1` (`2007-01-04`, submitted to TLCA 2007; **19.9 yrs**), §1 L50 & §4 L451 ($\mathcal{G} = \mathcal{F}$ for strict $\beta\eta$-definability over $\omega_\tau = (\tau \to \tau) \to \tau \to \tau$; corroborated open Jul 2023 by Gordon D. Plotkin, `arXiv:2206.08413` / College Publications *Tributes* Vol. **51**, 2023) — **proved affirmatively (`G = F`)**.
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **`tools/novelty_grep.py` (132 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` 1,283 repos):**
   - `"0701022"`, `"Zakrzewski"`, `"strictly definable"`, `"uniformly definable"`, `"2206.08413"`, `"2308.00198"`, `"1407.2650"`, `"Salvati"`, `"Church numeral"`, `"Plotkin"` → `6` incidental hits (Hadamard Plotkin arrays & coding-theory Plotkin bounds); **`0` relevant hits**.
   - Direct grep on `lluiseriksson-2026-12-19.md`: `0` hits for `zakrzewski`, `0701022`, `2206.08413`, `church`, `lambda-calc`, `simply-typed`, `ifzero` (`3` unrelated `strictly` hits).
2. **`tools/isitsolved_watch.py query` (6 queries):**
   - `0701022`, `Zakrzewski lambda`, `Plotkin 2206.08413`, `Salvati lambda definability` → `counts={}`.
   - `strictly definable lambda` (`2` outclaims, `60` reports — top 20 unrelated) & `uniformly definable lambda` (`28` reports — top 20 unrelated).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 queries):**
   - `Zakrzewski lambda calculus` (`0`), `simply typed lambda calculus Church numerals definable` (`0`), `Plotkin 2206.08413` (`0`), `Salvati lambda definability` (`0`).
   - `strictly definable lambda` (`5` unrelated), `uniformly definable lambda` (`1` unrelated SEC/algebraic-connectivity record).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `0701022`, `Zakrzewski`, `strictly definable`, `uniformly definable`, `2206.08413`, `2308.00198`, `Church numeral`, `lambda definability` → **`0` on all 8**.
5. **GitHub Search API (4 queries):**
   - `"0701022"`, `"Zakrzewski" "lambda"`, `"strictly definable" "lambda"`, `"2206.08413"` → **`total=0` on all 4**.
6. **Zenodo (`GET https://zenodo.org/api/records`, 6 exact quoted queries):**
   - `"cs/0701022"`, `"0701022"`, `"2206.08413"`, `"strictly definable lambda"`, `"uniformly definable lambda"`, `"Definable functions in the simply typed"` → **`total=0` on all 6**.
7. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries):**
   - `"strictly definable" AND "lambda"` (`1`: `cs/0701022v1` only).
   - `"uniformly definable" AND "lambda"` (`0`).
   - `au:Zakrzewski AND "lambda"` (`1`: `cs/0701022v1` only).
   - `au:Plotkin AND ("Church numerals" OR "definable")` (`33`, unrelated ML/geometry/control papers).
   - `"lambda-definable" AND "Church" AND ("ifzero" OR "Zakrzewski")` (`0`).
8. **Citation Graph & Publication-Venue Verification (`OC v2`, `OA`, `CR`, `S2`):**
   - **`OC v2`:** `[]` (`0` citations) on all 4 arXiv DataCite DOIs (`10.48550/arXiv.cs/0701022`, `2206.08413`, `2308.00198`, `1407.2650`).
   - **`OA` single-work lookups (all HTTP `200`, `is_retracted=False`):**
     - `cs/0701022` (`W1642065638`): `type=preprint, cited_by_count=5`, `counts_by_year={2022:1, 2020:1, 2018:1, 2017:1, 2014:1}` (**`0` citations in 2023–2026**; confirms no journal/conference venue indexed).
     - `2206.08413` (`W4283217482`, Plotkin): `type=preprint, cited_by_count=3`, `counts_by_year={2024:1, 2023:1, 2021:1}` (**`0` citations in 2025–2026**).
     - `2308.00198` (`W4391766079`, *CSL 2024*): `type=article, cited_by_count=5`, `counts_by_year={2025:2, 2024:3}`.
     - `1407.2650` (`W1701381474`, Murfet): `type=preprint, cited_by_count=14`, `counts_by_year={2026:5, 2025:2, 2021:1, 2020:2, 2018:1, 2017:2, 2015:1}`.
   - **`S2`:**
     - `ARXIV:cs/0701022/citations`: HTTP `200`, **`2/2` (`next=None`)** (Plotkin `2206.08413`, Murfet `1407.2650`).
     - `ARXIV:2308.00198/citations`: HTTP `200`, **`0/0` (`next=None`)**.
     - `DOI:10.1007/978-3-642-02261-6_5` (**`Salvati 2009`**, *WoLLIC 2009* LNCS **5514**, `citationCount=40`): `tldr` confirms *"A notion of recognizing sets of simply typed λ-terms that extends the notion of recognizable sets of strings or trees is defined that is based on finite models."* — orthogonal to numeric $\mathcal{G} = \mathcal{F}$!
     - `ARXIV:2206.08413/citations` & `ARXIV:1407.2650/citations`: HTTP `429` on retry (already cleared `1/1` & `12/12` `next=None` in Gate 2 `#1013`).
   - **`CR` bibliographic queries (`Zakrzewski strictly definable lambda`, `Plotkin Seldin festschrift 2023`, `Salvati 2009 lambda definability`):** `0` published versions of `cs/0701022` or resolution papers surfaced.
9. **Web searches (`search_web`, 4 queries):**
   - Verified College Publications *Tributes* Vol. **51** (2023, *In Honour of Jonathan Seldin's 80th Anniversary*, ed. F. Kamareddine) hosts Plotkin's *"Recursion does not always help"* (`arXiv:2206.08413`); verified `Salvati 2009` (*WoLLIC 2009*, LNCS 5514); verified `cs/0701022` remains an arXiv preprint with `0` subsequent proofs of $\mathcal{G} = \mathcal{F}$ through Dec 2026.

## Uncovered Scope / Disclosed Gaps
- **`OpenAlex filter=cites:`** (daily IP cap `429`, resets `04:40Z`): `W1642065638` (`cs/0701022`) reports `3` older pre-2023 citations (`2020:1, 2018:1, 2017:1`) beyond `S2 2/2` (`2022, 2014`), **`0` in 2023–2026**; `W4283217482` (`2206.08413`) reports `3` (`2024:1, 2023:1, 2021:1`) vs `S2 1/1` (`2308.00198`); `W4391766079` (`2308.00198`) reports `5` (`2025:2, 2024:3`) vs `S2 0/0`. Identities of those extra OA-counted records can be re-checked after `04:40Z` if desired.
- **Paywalled / non-indexed PDFs:** College Publications 2023 Seldin festschrift VoR PDF of Plotkin (post-talk arXiv `.src` read verbatim in Gate 2 `#1013`), `Salvati 2009` (`CLOSED`, cleared via `S2 tldr`), DBLP Anubis gate (not bypassed), and unindexed UW/MIMUW Polish theses or non-S2 proceedings TOCs.
- **Non-indexed preprints / personal pages / closed repositories** outside the listed APIs.
