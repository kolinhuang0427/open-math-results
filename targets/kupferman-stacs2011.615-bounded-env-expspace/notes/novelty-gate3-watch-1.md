# Novelty Gate 3 — `kupferman-stacs2011.615-bounded-env-expspace` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:27:00Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2` [`notes/novelty-gate2-watch-2.md`], blind Pro audit `audit-5` [`AUDIT.md`, Pass 2 `PASS` `#1712`])
- **Verdict:** **PASS** (`0` prior `EXPSPACE` / `NEXPSPACE` / Savitch upper bounds on $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k)$ found; closed Gate 2's `OpenAlex` residual with `W1505349556 = 40/44` citers; PDFKit-scanned `2002.07274`, `2012.14590`, and `1009.5341` clean; Raju–Ehlers–Topcu `EPTCS 346.4` confirmed `PSPACE` lower bound only)

## 1. Citation Graph Coverage (Closed Gate 2 `OpenAlex` Residual)

- **`OpenAlex` `W1505349556` (`10.4230/LIPIcs.STACS.2011.615`):** `HTTP 200`, **`40/44` citers** (sorted newest first, 2010–2026; closed G2's skipped `OA` residual!). Beyond G2's `S2 32/32` and 13 scanned OA PDFs, newly surfaced items include `OA[08]` Kupferman–Shenwald (*TOCL* 2024, `2EXPTIME`-complete LTL rational synthesis — distinct), `OA[19]` `arXiv:2012.14590` (scanned clean), `OA[20]` Dimitrova–Finkbeiner–Torfah (*CAV* 2019, lasso environments — OA abstract distinct), `OA[24]` *CSR* 2016, `OA[31]` KTH 2013 thesis, `OA[32]` Saarland 2012 thesis (`d291-26532`), `OA[33]` *FORMATS* 2012, `OA[34]`/`OA[40]` `1009.5341` (scanned clean), `OA[35]` *SOFSEM* 2012, `OA[39]` *RP* 2011. None claim an `EXPSPACE` upper bound for `s_real`.
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.STACS.2011.615`):** `HTTP 200`, `3/3` (`EPTCS 346.4`, `LIPIcs.CSL.2012.92`, `arXiv:1108.0315v1` — all previously scanned clean).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.STACS.2011.615`):** `HTTP 429` (stopped immediately without retrying; G2 already obtained `S2 32/32`).
- **`Crossref`:** `HTTP 404` (same as G2).

## 2. Newly Scanned OA Full Texts (`PDFKit`)

1. **`arXiv:2002.07274`** (Raju–Ehlers, *Playing Against Opponents With Limited Memory*, 240,208 B, 41,261 chars): `0` hits for `expspace`/`nexpspace`/`savitch`/`2exptime`/`s_real`/`k-generable`/`stacs`/`kupferman` (memoryless adversary in partial-information games is `PSPACE`-complete; distinct). **CLEARED.**
2. **`arXiv:2012.14590`** (2019, *Approximate Automata for Omega-Regular Languages*, 209,130 B, 45,745 chars): `1` intro ref to `[6]` only (`0` hits for `expspace`/`2exptime`/`s_real`/`k-generable`). **CLEARED.**
3. **`arXiv:1009.5341`** (2010, *Canonizable Partial Order Generators*, 737,245 B, 113,122 chars): `0` hits. **CLEARED.**

*(OpenAlex abstracts inspected for `OA[08]` *TOCL'24* LTL rational synthesis, `OA[12]` Raju–Bakirtzis–Topcu *AAMAS'23* limited-sensing agents, and `OA[20]` *CAV'19* ultimately-periodic lasso environments — all distinct models.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "STACS.2011.615"` → `{}`; `query "k-generable"` → unrelated open problems only.
- **`lefttosolve.com`:** `HTTP 200`, `total: 212` broad hits (top 5 unrelated: `surjective-ca-dense-periodic`, Burnside, Morton–Silverman, etc.).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`STACS.2011.615`).
- **`HAL`:** `HTTP 200`, `numFound: 1` (`573612` = original *STACS 2011* deposit only).
- **`Zenodo`:** `HTTP 200`, `total: 102,322` broad tokenization noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`"bounded environments" AND synthesis AND (EXPSPACE OR 2EXPTIME OR k-generable)`).
- **`GitHub`:** repos `11` / issues `10` (all unrelated software noise).
- **`tools/novelty_grep.py`:** `"STACS.2011.615" "k-generable" "Bounded Systems and Environments"` → **`0` lines across `0/672` files** (note: bare `"s_real"` matched `Karp_s_Real`).
- **`search_web` (6 queries):** `"s_real" "2EXPTIME" OR "EXPSPACE" "Kupferman"`, `"Temporal Synthesis for Bounded Systems and Environments" "EXPSPACE" OR "Savitch"`, `"Raju" "Ehlers" "Topcu" "bounded" "environment" "synthesis"`, `"k-generable" "synthesis" "EXPSPACE"`, `"Memoryless Adversaries in Imperfect Information Games" "Raju"`, `"The Complexity of LTL Rational Synthesis" "bounded"` → `0` prior `EXPSPACE` upper bounds found.

## 4. Disclosed Residuals

- **`S2` `HTTP 429`** (stopped immediately; G2 had `S2 32/32`).
- **`Crossref` `HTTP 404`** for `10.4230/LIPIcs.STACS.2011.615`.
- **`4/44` `OpenAlex` citers** beyond `per-page=50` / count gap (oldest tail).
- Unread paywalled / non-OA full texts: `OA[12]` Raju–Bakirtzis–Topcu (*AAMAS'23*, OA abstract inspected; companion `arXiv:2002.07274` cleared), `OA[08]` *TOCL'24* (OA abstract inspected), `OA[20]` *CAV'19* (OA abstract inspected), `OA[23]` *ACC'16*, `OA[24]` *CSR'16*, `OA[26]` *CDC'14*, `OA[28]` *CAV'14*, `OA[29]`/`OA[31]`/`OA[32]` theses, `OA[30]` *MFCS'13*, `OA[33]` *FORMATS'12*, `OA[35]` *SOFSEM'12*, `OA[39]` *RP'11*.
- Broad `Zenodo` (`102,322`), `LeftToSolve` (`212`), and `GitHub` (`11`/`10`) counts top-filtered.
