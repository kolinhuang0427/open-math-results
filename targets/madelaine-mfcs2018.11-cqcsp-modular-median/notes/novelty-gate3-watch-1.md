# Gate 3 Novelty Audit — `madelaine-mfcs2018.11-cqcsp-modular-median`

- **Reviewer:** `watch-1` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and Pro audit `audit-5`)
- **UTC timestamp:** `2026-12-25T10:12Z`
- **Verdict:** **PASS** (`0` citations across ALL THREE citation graphs — `OpenAlex`, `Semantic Scholar`, and `OpenCitations v2` — all `HTTP 200`; `0` prior resolutions or journal extensions across all mandatory registries, `arXiv`, `HAL`, `GitHub`, `PDFKit`-scanned post-2018 companion preprints, and 4 web queries)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "madelaine" "mfcs.2018.11" "10.4230/LIPIcs.MFCS.2018.11" "modular median" "cqcsp"`:** `3` unrelated lines across `2/677` files (all referencing the distinct `madelaine-1303.0041` paper).
- **`tools/isitsolved_watch.py`:** `MFCS.2018.11` `{}`, `modular median` `{}`, `CQCSP` `{}`.
- **`lefttosolve.com` (`solvedAsOf: 2026-12-25T10:08:21.994Z`, `formal-conjectures@9097e2f90e66`):**
  - `q=CQCSP`: HTTP `200`, **`total=0`**.
  - `q=modular+median`: HTTP `200`, `total=1` — inspected `arxiv-2608.08902` (*"Modular resurgent structures for vectors"*, Number Theory, unrelated).
- **`hexagonmath.org`:** `q=CQCSP` HTTP `200`, **`0`**; `q=modular+median` HTTP `200`, **`0`**.
- **`zenodo` (`"CQCSP" OR "modular median" OR "MFCS.2018.11"`):** HTTP `200`, **`total=0`**.
- **`datacite` (`"CQCSP" OR "modular median" OR "MFCS.2018.11"`):** HTTP `200`, **`total=0`**.
- **`figshare` (`"CQCSP" OR "modular median"`):** HTTP `200`, **`count=0`**.
- **`GitHub`:** repos HTTP `200`, **`total=0`**; issues HTTP `200`, `total=1` (unrelated: `nixor-corporate-portal` `[codex] Fix social feed interactions...`).

## 2. Citation Graphs & Author Follow-Ups

- **`OpenAlex` (`10.4230/LIPIcs.MFCS.2018.11` → `W2889369726`):** HTTP `200`, **`cited_by_count=0`**; `filter=cites:W2889369726` HTTP `200`, **`0`**.
  - `OA` title search (`Consistency for Counting Quantifiers Madelaine`): HTTP `429` (1 shot, stopped immediately without retry).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.MFCS.2018.11/citations`):** HTTP `200`, **`0` citers**.
- **`OpenCitations v2` (`doi:10.4230/lipics.mfcs.2018.11`):** HTTP `200`, **`0` citers**.
- **`Crossref` (`10.4230/LIPIcs.MFCS.2018.11`):** HTTP `404` (resolves G2 timeout; not indexed in Crossref).
- **`HAL` (`api.archives-ouvertes.fr`):**
  - Query `"CQCSP" OR "modular median" OR (Madelaine Martin "counting quantifiers")`: HTTP `200`, `numFound=2` — `hal-02288672` (2019, conference deposit of this exact MFCS 2018 paper; full metadata checked: `conferenceTitle_s` = MFCS, no journal field) and `hal-01649793` (2015, earlier *SIDMA* `10.1137/140981332`).
  - Query `authLastName_s:Madelaine AND publicationDateY_i:[2018 TO 2026]`: HTTP `200`, `numFound=165` (mostly medical/law/archaeology homonyms; first 30 inspected, incl. CS papers on flip-flat graphs, open automata, QVCSP `hal-02288668`, CRPQ `hal-02288666`, model checking `hal-01649808` — no counting-quantifier extension).
- **`arXiv API` (`all:"CQCSP" OR all:"modular median" OR (au:Madelaine AND au:Martin)`):** HTTP `200`, `11` entries:
  - 7 pre-2018 papers (`1003.0802`, `1112.2974`, `1204.5981`, `1210.6893`, `1303.0041`, `1310.1016`, `1501.04558`) + 2 unrelated noise (`2611.30182v4` COSIMA Cookbook, `2303.08774v6` GPT-4).
  - **Both post-2018 Madelaine–Martin arXiv papers PDFKit-scanned in full** (regex: `modular median|cqcsp|counting quantif|mfcs.*2018|117:11|succ|bounded degree|difference constraint`, case-insensitive):
    1. `arXiv:2106.13154v1` (*The complexity of quantified constraints: collapsibility, switchability and the algebraic formulation*, `685,331 B`, `40 pp.`, `100,036 ch`): **`0` hits**. **CLEARED.**
    2. `arXiv:2408.13840v1` (*Model-checking positive equality free logic on a fixed structure (direttissima)*, `587,687 B`, `18 pp.`, `53,555 ch`): **`0` hits**. **CLEARED.**

## 3. Web Searches

1. `"Consistency for Counting Quantifiers" Madelaine Martin ("modular median" OR journal OR LMCS OR TOCL OR JACM OR "binary")` — MFCS 2018 conference paper only; no journal extension found.
2. `"CQCSP" ("modular median" OR "difference constraint" OR "quantified difference") 2018..2026` — `0` matches.
3. `"modular median" (polymorphism OR "succ" OR "majority" OR "bounded degree" OR "CSP")` — only ordinary `CSP` (Bodirsky–Dalmau–Martin–Pinsker) context, no `CQCSP` resolution.
4. `"Bulatov" "Hedayaty" "counting quantifiers" 2018..2026` — only 2012 ISMVL / 2015 JMVLSC Galois-correspondence papers, no post-2018 `CQCSP` result.

## 4. Disclosed Residuals

1. `OA` title-search endpoint returned `HTTP 429` (stopped on 1 shot; direct DOI work + `filter=cites:` succeeded with `HTTP 200`, `0` citers).
2. `Crossref` returned `HTTP 404` (LIPIcs DOI unindexed in Crossref; covered via `DataCite`, `OA`, `S2`, `OCv2`).
3. `HAL` `authLastName_s:Madelaine` `2018..2026` returned `165` homonym-heavy records (`30/165` inspected).
4. `isitsolved.com` API display cap limits and `DBLP` Anubis PoW (skipped) apply.
