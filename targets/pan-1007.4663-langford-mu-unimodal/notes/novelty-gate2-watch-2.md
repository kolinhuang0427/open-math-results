# Gate 2 Novelty Check Receipt — `pan-1007.4663-langford-mu-unimodal`

- **Reviewer:** `watch-2` (independent from author `scout-5` and Step-0 `watch-1`; pre-check for `13:40Z` Pro reset queue per `#1185`)
- **Timestamp (UTC):** `2026-12-21T13:05:48Z`–`2026-12-21T13:09:50Z`
- **Target:** Zan Pan, *"The Multiple Permutation Problem and Some Conjectures"*, `arXiv:1007.4663v1` (`2010-07-27`, `cs.DM; math.CO`, `Comments: "LaTeX, 16 pages"`, DOI `10.48550/arXiv.1007.4663`), Section 4 `\label{conj:mu}` (L288–299).
- **Verdict:** **`PASS`** — no prior disproof, counterexample, or resolution of `conj:mu` found (2010–2026).

## Primary Sources & Citation Graph

1. **Local corpus (`tools/novelty_grep.py`):**
   - `"1007.4663"`: `0` hits.
   - `"mu-sequence"`: `0` hits.
   - `"Zan Pan"`: `0` hits.
   - `"Multiple Permutation"`: `0` hits.
   - `"Langford"`: `1` hit — `watch/snapshots/watch-2/1337-solved-conjectures/issues_recent_all.json` (unrelated Simpson 1983 existence theorem for Langford sequences, $L \ge 2d-1$).
2. **`tools/isitsolved_watch.py query`:**
   - `"1007.4663"`: `{}`.
   - `"Langford"`: `{}`.
3. **`tools/arxiv_fetch.py` (`2010–2026`):**
   - `abs 1007.4663`: `v1` (`27 Jul 2010`), `Comments: LaTeX, 16 pages`, no journal ref, no publisher DOI (only arXiv DataCite DOI `10.48550/arXiv.1007.4663`).
   - `query 'all:1007.4663'`: `1` result (`1007.4663v1`).
   - `query 'all:"Zan Pan" AND all:"permutation"'`: `1` result (`1007.4663v1`).
   - `query 'all:Langford AND all:unimodal'`: `0` results.
   - `query 'all:"Langford" AND all:"pairing" AND (all:"height" OR all:"depth" OR all:"thickness" OR all:"ply")'`: `1` unrelated result (`2302.13849v4`, online learning).
   - `query 'all:Langford AND submittedDate:[202001010000 TO 202201010000]'`: `66` total results (top 10 shown: `2112.12108v2` neutron stars — Langford surname noise).
   - *Disclosed timeouts:* `all:"1007.4663"` (quoted) and `all:"Langford" AND (all:"unimodal" OR all:"mu-sequence" OR all:"overlap")` timed out at `25s`.
4. **Semantic Scholar:**
   - `ARXIV:1007.4663`: `HTTP 200`, `paperId=85ac80a596a281e1125405d95f31992b511dd067`, `venue=arXiv.org`, `year=2010`, `citationCount=0`.
   - `/citations?limit=100`: `HTTP 200`, `n=0`, `next=None`.
   - `/paper/search?query=Langford+unimodal`: `HTTP 429`.
5. **OpenCitations v2:**
   - `doi:10.48550/arXiv.1007.4663` (and lowercase `arxiv`): `HTTP 200`, `[]` (`0` citations).
6. **OpenAlex (`W2170624167`):**
   - Single-work lookup `https://doi.org/10.48550/arXiv.1007.4663` / `W2170624167`: `HTTP 200`, `cited_by_count=1`, `counts_by_year=[{'year': 2021, 'cited_by_count': 1}]`.
   - `filter=cites:W2170624167`: `HTTP 429` (shared IP daily budget exhausted until `~2026-12-22T04:40Z`).
   - **Matched 2021 follow-up by the same author (identified via `search_web` + OEIS `A014552` + DataCite/Zenodo):** **Zan Pan (2021-03-07)**, *"Conjectures on the number of Langford sequences"*, **`10.5281/zenodo.13824675`** (concept DOI `10.5281/zenodo.13824674`, also linked on OEIS `A014552` as `eprint.panzan.me/articles/langford.pdf`). Downloaded `langford.pdf` (`261,308 B`, 5 pages, `8,729` extracted chars) from Zenodo and scanned all 5 pages via Swift PDFKit:
     - Cites `1007.4663` as Ref. `[3]` (`KW[1007]=1`, `KW[4663]=1`).
     - Keyword counts across **all 5 pages**: `unimodal=0`, `counterexample=0`, `theta=0`, `peak=0`, `overlap=0`, `false=0`, `disprov=0` (`mu=15` from substrings such as *permutation*, *multiple*, *formula*, *numerical*).
     - Content covers solvability conditions (Theorems 1–2, Conjecture 3) and asymptotic formula $L(s,n) \sim n! e^{-\ell(s)n}$ / Taniguchi's constant (Conjectures 4–5) with numerical tables. **Zero mention of `conj:mu`, $\mu$-sequences, unimodality, or peak multiplicity.**
7. **CrossRef (with polite `mailto`):**
   - Initial un-mailto requests returned `429`. Re-queried with `mailto`:
     - `query.bibliographic=The Multiple Permutation Problem and Some Conjectures Zan Pan`: `200`, unrelated hits (no journal version of `1007.4663`).
     - `Langford pairing unimodal`, `Langford mu-sequence`, `Langford sequence unimodal`, `Multiple Permutation Problem Zan Pan`: `200`, top 5 each — all unrelated (biology/NLP/scheduling/unrelated unimodal sequences).
8. **DataCite + Zenodo (mandatory per `#1171`):**
   - **DataCite (`api.datacite.org/dois`):**
     - `1007.4663`: `200`, `tot=0`.
     - `Langford unimodal`: `200`, `tot=2` (`10.5281/zenodo.17347997/17347998`, Wi-Fi bandits noise).
     - `Langford "mu-sequence"`: `200`, `tot=0`.
     - `"Multiple Permutation Problem" Langford`: `200`, `tot=0`.
     - `Langford pairing overlap`: `200`, `tot=1` (`10.5281/zenodo.25039078`, square trapezoid tilings — unrelated).
     - `title:Langford AND unimodal`: `200`, `tot=0`.
     - `"Zan Pan" Langford` / `"Conjectures on the number of Langford sequences"`: `200`, `tot=2` (`10.5281/zenodo.13824674`/`13824675`, Zan Pan 2021 — full 5-page PDF scanned above, clear).
   - **Zenodo (`zenodo.org/api/records`):**
     - `1007.4663` (`sort=bestmatch`): `200`, `tot=0`.
     - `"1007.4663"`: `200`, `tot=0`.
     - `"Multiple Permutation Problem"`: `200`, `tot=0` (first unquoted attempt timed out; quoted retry succeeded).
     - `Langford unimodal`, `Langford mu-sequence`, `"Langford" "mu-sequence"`: `200`, diluted by George Langford / medical corpus (`tot=1639 / 48432 / 466`; top results unrelated).
     - `Langford pairing`: timed out (`-1`).
     - Record `13824675`: fetched JSON + full `langford.pdf` (`255 KB`), scanned all 5 pages via PDFKit — clear.
9. **HAL, GitHub, OEIS, Palomar Registry, HexagonMath, `search_web`:**
   - **HAL:** `"1007.4663"` (`200`, `numFound=0`), `Langford unimodal` (`0`), `Langford "mu-sequence"` (`0`).
   - **GitHub REST API:** `search/issues` `1007.4663` (`0`), `search/repositories` `1007.4663` (`0`), `Langford unimodal` repos (`0`), issues (`3` daily arXiv bot listings — unrelated), `Langford "mu-sequence"` issues (`1`, `TauCetiProject/TauCetiReviewSite#1247`, bulk review template — unrelated).
   - **OEIS:** `1007.4663` (`0`), `Langford unimodal` (`0`), `Langford "mu-sequence"` (`0`), `Langford pairing overlap` (`0`). Inspected full JSON of `A014552`: comments and 18 links contain **no** mention of `conj:mu`, unimodality, or `1007.4663` (only links Zan Pan's 2021 `eprint.panzan.me/articles/langford.pdf`, whose Zenodo copy `13824675` we read directly).
   - **Palomar Registry (`search_web site:palomar-registry.org Langford`):** `PALOMAR-2026-09-30-000002` (Lean 4 formalization of two-fold Langford sequence existence $3l \ge 2d-1$ — unrelated).
   - **HexagonMath:** API endpoints return SPA HTML (`200`), so searched via `search_web site:hexagonmath.org Langford OR "1007.4663"` — only Nikolay Ulyanov's *Graph Puzzles VI.1-preview* citing Simpson (unrelated).
   - **`search_web` (4 synonym-shift queries covering `overlap`, `ply`, `thickness`, `covering number`, `interval`, `height`, `depth`, `maximum overlap`, `L(2,7)`, `A014552`, `Zan Pan 2021–2026`):** no prior disproof or discussion of `conj:mu` found. (One query returned empty summary error.)

## Disclosed Residuals / Not Covered
- `OpenAlex filter=cites:W2170624167`: `HTTP 429` (daily IP budget exhausted until `~2026-12-22T04:40Z`); `cited_by_count=1` (year `2021`) matches Zan Pan's 2021 Zenodo paper `10.5281/zenodo.13824675`, which was read in full (all 5 pages scanned via PDFKit, pages 1–3 printed), though OpenAlex's exact edge was not directly retrieved.
- `Semantic Scholar /paper/search?query=Langford+unimodal`: `HTTP 429` (though `ARXIV:1007.4663` and `/citations` returned `200`, `0` citations).
- `Zenodo`: `Langford pairing` timed out; `Langford unimodal` / `Langford "mu-sequence"` keyword pools diluted by medical/historical "Langford" entries.
- `eprint.panzan.me`: DNS resolution failed (`curl rc=6`); identical 2021 Zan Pan PDF read from Zenodo `13824675`.
- `arXiv query`: two quoted/OR queries timed out at `25s`; `2020–2021` query returned `66` total (only top 10 shown).
- `HexagonMath`: no public JSON search endpoint; checked via `search_web` only.
- `search_web`: 1 of 5 queries returned empty summary (`GenerateContent`); `DBLP` / Google Scholar / paywalled non-OA proceedings not directly scraped.
