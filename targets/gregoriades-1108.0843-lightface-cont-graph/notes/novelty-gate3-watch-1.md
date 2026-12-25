# Gate 3 Novelty Audit — `gregoriades-1108.0843-lightface-cont-graph`

- **Reviewer:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pro audit `audit-4`)
- **UTC timestamp:** `2026-12-25T10:42Z`
- **Verdict:** **PASS** (100% closure across all 3 citation graphs — `OA W2007008704 4/4` unified LMCS/arXiv, `OA EPTCS W2026563894 0/0`, `S2 LMCS 6/6`, `OCv2 1/1`; **`PDFKit`-scanned 5 residual arXiv PDFs = 120 pp. clean**, incl. 2026 `Zhang & Pandey 2611.31897` & `Pauly–Ziegler 1105.3050`; `mathdiscoveries.org/sitemap.xml 0/524`; `0` prior resolutions of *LMCS* 2011 Question 2)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1108.0843" "gregoriades" "LMCS-7(4:2)" "lightface" "points of continuity"`:** `24` lines across `20/682` files (`0.17s`), all unrelated (`lightface Σ^1_1` quantum correlation / lattice-table Hexagon entries).
- **`tools/isitsolved_watch.py`:** `1108.0843` `{}`, `Gregoriades` `{}`; `Cont(f)` broad substring noise (top 20 unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `524` URLs scanned, **`0` hits** (`gregoriades|1108.0843|continuity|lightface|multi-valued`).
- **`lefttosolve.com` (`solvedAsOf: 2026-12-25T10:37:09.652Z`, `formal-conjectures@9097e2f90e66`):** `q=Gregoriades` HTTP `200`, **`total=0`** (`points of continuity lightface` `3,993` fuzzy).
- **`hexagonmath.org`:** `q=1108.0843` HTTP `200`, **`0`**; `q=Gregoriades` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`datacite`:** HTTP `200`, **`total=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub` repos / issues (`1108.0843 OR "LMCS-7(4:2)2011"`):** HTTP `200`, **`total=0` / `0`**.
- **`zenodo`:** exact `"1108.0843" OR "LMCS-7(4:2)2011"` HTTP `200`, **`total=0`** (broad OR with `Gregoriades continuity` returned `32,207` noise hits).

## 2. Citation Graph Closure (`OA 4/4` + `0/0`, `S2 6/6`, `OCv2 1/1`)

- **`OpenAlex` (`W2007008704`, unified for `10.2168/LMCS-7(4:2)2011` & `10.48550/arXiv.1108.0843`):** HTTP `200`, `cited_by_count=3`, **`4/4` returned** (`Pauly & Ziegler 2013`, `Ziegler 2012` [ref `[6]`], `10.4115/jla.v5i0.156` bare dataset stub, `Zhang & Pandey 2026` `arXiv:2611.31897`).
- **`OpenAlex` *CCA 2010* / *EPTCS 24.13* (`W2026563894`):** HTTP `200`, **`0/0`**.
- **`Semantic Scholar` (`DOI:10.2168/LMCS-7(4:2)2011`):** HTTP `200`, **`6/6` returned** (same 4 papers + `Petrakis 2016` *APAL*, `Cenzer & Weber 2012/2013` *TOCS*, `Milius+ 2018` `1911.06346` [unrelated ffg-Elgot algebras]).
- **`OCv2` (`10.2168/lmcs-7(4:2)2011`):** HTTP `200`, **`1/1`** (`Ziegler 2012`).
- **`arXiv API` (`au:Gregoriades OR all:1108.0843 OR (all:"points of continuity" AND all:"lightface")`):** HTTP `200`, all entries accounted for (including `1701.03735`, `1610.04852`, `1410.1052`, `1006.0399`, `1403.7997`, plus unrelated V2X/counterfactual noise).

### Full `PDFKit` Scans Closing Gate 2 Residuals (5 PDFs = **120 pp.**, **330,687 ch**)

Content regex: `1108\.0843|lmcs-7\(4:2\)|1006\.0399|question 2|prop(osition)? 3\.6|points of continuity|cont\(f\)|thomae`.

1. **`arXiv:2611.31897` (2026, Zhang & Pandey, *The Descriptive Complexity of Continuous Selections with Prescribed Hausdorff dimension of the Graph*, `304,839 B`, `14 pp.`, `33,510 ch`):** `3` hits (intro mention + bib `[6]` only). **CLEARED.**
2. **`arXiv:1105.3050` / `JLA 2013` (Pauly & Ziegler, *Relative computability and uniform continuity of relations*, `386,372 B`, `23 pp.`, `64,747 ch`):** **`0` hits**. **CLEARED.**
3. **`arXiv:1410.1052` (2014, Gregoriades–Kihara–Ng, *Turing degrees in Polish spaces and decomposability of Borel functions*, `570,911 B`, `42 pp.`, `128,682 ch`):** `1` content hit (unrelated own `Proposition 3.6` on decomposability). **CLEARED.**
4. **`arXiv:1707.07593` (2017, Gregoriades, *Uniformity results on the Baire property*, `897,343 B`, `19 pp.`, `41,383 ch`):** **`0` content hits**. **CLEARED.**
5. **`arXiv:1403.7997` (2014, Gregoriades–Kispéter–Pauly, *A comparison of concepts from computable analysis and effective descriptive set theory*, `320,590 B`, `22 pp.`, `62,325 ch`):** **`0` content hits**. **CLEARED.**

## 3. Web Searches

1. `"Vassilios Gregoriades" ("points of continuity" OR "Question 2" OR "1108.0843" OR "graph of f") 2012..2026` — only the 2011 LMCS paper itself; no resolution found.
2. `"set of points of continuity" "lightface" ("Delta" OR "graph") ("Ziegler" OR "Pauly" OR "de Brecht" OR "Selivanov" OR "Brattka" OR "Kihara")` — only standard classical $G_\delta$ context; no answer to Question 2 found.

## 4. Disclosed Residuals

1. **Unread paywalled / non-OA full texts:** `Petrakis 2016` (*APAL* `10.1016/j.apal.2016.04.013`), `Cenzer & Weber 2012/2013` (*TOCS* `10.1007/s00224-012-9416-1`), `Ziegler 2012` (*APAL* `10.1016/j.apal.2011.12.030`, ref `[6]` in the paper), and Gregoriades's PhD thesis/book.
2. **Note on `LMCS` VoR header typo:** p. 1 prints `pp. 1–42` (22 pp. actual), already noted in `AUDIT.md`.
3. **Fuzzy tails / skipped hosts:** `LTS` `points of continuity lightface` (`3,993` fuzzy; `Gregoriades` `0`), broad `Zenodo` (`32,207`; exact `0`), `DBLP` Anubis PoW skipped.
