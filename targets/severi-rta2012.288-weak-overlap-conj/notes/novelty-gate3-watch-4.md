# Gate 3 Novelty Audit — `severi-rta2012.288-weak-overlap-conj` (watch-4)

- **UTC timestamp:** `2026-12-25T10:15Z` (queries run `2026-12-25T10:13Z–10:14Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and Pass-1/2/3 auditor `audit-4`)
- **Target:** `doi:10.4230/LIPIcs.RTA.2012.288` — Paula Severi and Fer-Jan de Vries, *"Meaningless Sets in Infinitary Combinatory Logic"*, *RTA 2012*, *LIPIcs* **15**:288–304 (open access, CC-NC-ND; Section 8, p. 302)
- **Verdict:** **PASS** — closed Gate 2's `OpenAlex` residual with **100% agreement across OpenAlex (`1/1`) and Semantic Scholar (`1/1`)** (plus `OCv2` `0/0`), `PDFKit`-scanned `Czajka (RTA 2015)` (21 pp.) clean, and cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml`, `GitHub`, `arXiv API`, and 7 web queries. Zero prior refutations or journal extensions located.

## 1. Citation Graphs (100% Closure on Exact DOI)
- **OpenAlex (`https://api.openalex.org/works/https://doi.org/10.4230/LIPIcs.RTA.2012.288`):** `HTTP 200`, `W2295195915`, `cited_by_count: 1` (`1/1` retrieved — closes G2 `OpenAlex` hold-off):
  1. `W2078043326` (2012), Jörg Endrullis, Dimitri Hendriks, Jan Willem Klop, *"Highlights in infinitary rewriting and lambda calculus"*, *Theoretical Computer Science* **464**:48–71, [`doi:10.1016/j.tcs.2012.08.018`](https://doi.org/10.1016/j.tcs.2012.08.018).
  - Subsequent `OpenAlex` keyword search returned `HTTP 429` (stopped immediately).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.RTA.2012.288/citations`):** `HTTP 200`, `1/1` — exact same single citer (`10.1016/j.tcs.2012.08.018`, `EndrullisHK12`, marked `BRONZE`).
- **OpenCitations v2 (`doi:10.4230/LIPIcs.RTA.2012.288`):** `HTTP 200`, `0/0` (`[]`).

## 2. Full-Text OA PDF Check
- **Czajka, Ł. (*RTA 2015*, *LIPIcs* **36**:106–120, `doi:10.4230/LIPIcs.RTA.2015.106`)** — *"Confluence of nearly orthogonal infinitary term rewriting systems"* (found via DataCite query below; 21 pp., `588,570` B): scanned all 21 pages via Swift `PDFKit` for `severi`, `de vries`, `rta 2012`, `rta.2012`, `hypercollaps`, `weak overlap`, `meaningless`, `combinatory logic`, `s(k(sii))`. Only hits:
  - p. 15 Acknowledgements: thanks Paula Severi for discussions;
  - p. 17 References: cites Kennaway–van Oostrom–de Vries (1999), Terese Ch. 12, Ketema–Simonsen (2011) (not *RTA 2012*);
  - pp. 1, 2, 8, 18–20: `hypercollapsing` sequences for nearly orthogonal iTRSs (confluence modulo `~_R` and `~_H`, not `w⊥_U`-confluence of meaningless sets in `CL^∞`).
- **Endrullis, Hendriks & Klop (*TCS* 464:48–71, 2012):** attempted author mirrors `https://www.cs.vu.nl/~jorg/paper/tcs12.pdf` (`HTTP 404`) and `https://endrullis.de/paper/tcs12.pdf` (`HTTP 403`, not bypassed); no arXiv copy (`ti:"Highlights in infinitary rewriting"` -> `0`). Abstract/overview confirmed via web search: infinitary first-order rewriting, continuity, infinite looping λ-terms, Böhm/Lévy–Longo/Berarducci trichotomy, and clocked semantics (no mention of `CL^∞` weak overlap).

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `18` unrelated lines across `15/679` files (`Severi-Brauer`, `Djokovic-Severini-Szollosi`, `Severity`, `severing`).
- **`tools/isitsolved_watch.py`:** `"RTA.2012.288"` -> `{}`; `"combinatory logic"` -> `1` unrelated (`6e6aac656973`, chocolate numbers); `"meaningless sets"` -> `{}`; `"hypercollaps"` -> `{}`.
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"Severi"` -> `total=49, got=30` (Néron–Severi / Castelnuovo–Severi; `0` hits on `comb/rewrite/lambda/rta/meaningless/overlap/collaps/confluence`); `"infinitary combinatory"` -> `4/4` unrelated (Erdős #740, Ruzsa, fixed-point, AP-rich ideal).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"weak overlap combinatory"` -> `0`; `"meaningless sets combinatory"` -> `0`; `"Severi hypercollapsing"` -> `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `520` `<loc>` entries, `0` hits on `severi/combinat/hypercollap/meaningless/rta-2012/rta2012/infinitary`.
- **`zenodo.org/api/records` (`HTTP 200`):** `"RTA.2012.288"` -> `0`; `"hypercollapseness"` -> `0`; `"infinitary combinatory logic"` -> `0`; `"RTA.2012.288" OR "infinitary combinatory logic" OR "hypercollapsing"` -> `1` unrelated (Buchholz ordinal notation); `"meaningless sets" "combinatory logic"` -> `34` broad hits (top 5 unrelated: simulation network terms, Boolean constants CL, Frege, Portuguese essay, B/M combinators).
- **`api.datacite.org/dois` (`HTTP 200`):** `"infinitary combinatory logic" OR "hypercollapsing" OR "RTA.2012.288"` -> `3/3`: self (`10.4230/lipics.rta.2012.288`), Ketema & Simonsen 2009 (`10.48550/arxiv.0910.4081`, predates *RTA 2012*), and Czajka 2015 (`10.4230/lipics.rta.2015.106`, `PDFKit`-scanned clean above).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `numFound=0`.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0` results.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` repos, `0` issues.
- **`export.arxiv.org/api/query` (`HTTP 200`):** `au:Severi AND (combinatory OR meaningless OR infinitary)` -> `1` unrelated (`1311.1395v2`, nominal coalgebraic data types); phrase query -> `5` (`0910.4081v2`, `0912.4947v3` pre-2012 Ketema–Simonsen + 3 unrelated); `ti:"Highlights in infinitary rewriting"` -> `0`.

## 4. Fresh Web Searches (7 queries)
1. `"Meaningless Sets in Infinitary Combinatory Logic" Severi "de Vries"` — *RTA 2012* / Leicester abstract only.
2. `"weak overlap" "hypercollapseness" OR "hypercollapsing" "infinitary combinatory logic"` — *RTA 2012* only.
3. `"Endrullis" "Hendriks" "Klop" "Highlights in infinitary rewriting" OR "tcs.2012.08.018" pdf OR arxiv` — *TCS* 464 survey links (`cs.vu.nl` 404, `endrullis.de` 403).
4. `"Severi" "de Vries" "infinitary combinatory logic" 2013..2026` — *RTA 2012* only.
5. `"Severi" "de Vries" "meaningless" (Bahr OR Czajka OR Endrullis OR Polonsky OR Intrigila OR Manzonetto OR Salibra)` — no follow-up disproof.
6. `"Meaningless sets" "combinatory logic" ("hypercollapsing" OR "hypercollapseness") site:le.ac.uk OR site:arxiv.org OR site:episciences.org` — Leicester copy of *RTA 2012* only.
7. `"Theorem 7.4" "Theorem 7.6" "hypercollapseness" OR "Severi" "de Vries"`, `"w⊥-reduction" OR "wbot-reduction" ... confluence`, `"Highlights in infinitary rewriting..."` queries — confirmed no post-2012 resolution. *(Note: one search summary misattributed EHK12 to LIPIcs 15:288–304; the actual LIPIcs 15:288–304 paper is Severi & de Vries 2012, while EHK12 is TCS 464:48–71.)*

## 5. Disclosed Residuals
- **Unread citing survey:** `Endrullis, Hendriks & Klop` (*TCS* `464:48–71`, 2012, `doi:10.1016/j.tcs.2012.08.018`): `cs.vu.nl` `404`, `endrullis.de` `403` (not bypassed); no arXiv deposit; web abstract does not cover `CL^∞` weak overlap.
- **`OpenAlex` keyword search `HTTP 429`** (stopped immediately; exact DOI `W2295195915` `1/1` succeeded).
- **`lefttosolve` `"Severi"` tail** (`19` of `49` beyond 30-item API cap); **`Zenodo` `"meaningless sets" "combinatory logic"`** broad tail (top 5 of 34 inspected); **`Crossref`** `404` (LIPIcs indexed via DataCite, per G2); **`DBLP`** PoW skipped.
- **Statement-scope note (disclosed in `TARGET.md`/`AUDIT.md`):** disproves the literally printed §8 conjecture via `Definition 7.1(3)` (`U ∪ R`); whether strengthened `Definition 7.1(3')` (`SMNP ∈ U`) + hypercollapseness implies confluence remains open.
