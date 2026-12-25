# Novelty Gate 3 — `loding-fsttcs2009.2328-fo2-data-between` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:35:30Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3` [`notes/novelty-gate2-{,s2-}watch-3.md`], blind Pro audit `audit-1` [`AUDIT.md`, `PASS` `#1760`])
- **Verdict:** **PASS** (`0` prior proofs of $\mathrm{FO}^2(\sim, <, S)$-inexpressibility of $L$ found; re-verified `OpenAlex W1498432341` `12/14` + `OCv2=0`; PDFKit-scanned `1701.02221`, full `lmcs_1161`, full `concur2018_15`, and confirmed `arXiv:2605.09077` still at `v1` with `0` hits on Löding–Wong/$L$)

## 1. Citation Graph Coverage

- **`OpenAlex` `W1498432341` (`10.4230/LIPIcs.FSTTCS.2009.2328`):** `HTTP 200`, `12/14` fetched (all 12 records match G2).
- **`Semantic Scholar`:** `DOI:10.4230/LIPIcs.FSTTCS.2009.2328` → `HTTP 404` (not indexed by DOI on S2).
- **`OpenCitations v2`:** `HTTP 200`, `0` citations.
- **`Crossref`:** `HTTP 404`.

## 2. Newly Scanned OA Full Texts (`PDFKit`)

1. **`arXiv:1701.02221`** (*JSON: Data model and query languages*, *IS* 2019, 107,862 chars — closed G2 `OA[01]` residual): `segoufin: 2`, `two-variable: 1` (bib ref to *JACM*'09 only; `0` hits on Löding–Wong / $L$). **CLEARED.**
2. **`LMCS 9(2:1)2013`** (`lmcs_1161.pdf`, full 128,105 chars — beyond G2's pp. 1–2 scan): `segoufin: 3`, `two-variable: 1` (bib ref to *JACM*'09 only). **CLEARED.**
3. **`LIPIcs.CONCUR.2018.15`** (full 60,338 chars — beyond G2's pp. 1–2 scan): bib ref to `FSTTCS.2009.2328` only. **CLEARED.**
4. **`arXiv:2605.09077`** (Guha–Manuel–Rishal, *Set Automata*, 38 pp.): confirmed still `v1` (May 9, 2026); `0` hits for `loding`/`karianto`/`2328`/`between every two`/`sibling constraint`/`there is a b`/`exists a b` (dual language $L_2$ only, distinct from $L$). **CLEARED.**

*(Note `mediatum.ub.tum.de/doc/1116533/document.pdf` returned `7,051 B` HTML bot shell `"Making sure you..."` — stopped immediately, not bypassed.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "FSTTCS.2009.2328"` → `{}`; `query "Karianto"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 378` broad hits (top 5 unrelated: `cfg-multiplicity-equivalence`, `wp-representation`, `kolakoski-complement`, etc.).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** read timeout (`20s`) on `FSTTCS.2009.2328` (G2 already ran `DataCite` = `0`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Löding" "Wong" "Sibling Constraints"`).
- **`Zenodo`:** `HTTP 200`, `total: 839,292` broad tokenization noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`"data words" AND "FO2" AND "sibling"`).
- **`GitHub`:** repos `7,535` broad `"data-between"` noise (top 5 unrelated); issues `0` (`"FSTTCS.2009.2328"`).
- **`tools/novelty_grep.py`:** `"FSTTCS.2009.2328" "Karianto" "Sibling Constraints" "UTACS"` → **`0` lines across `0/672` files**.
- **`search_web` (8 queries):** `"between every two" "data value" "FO2"`, `"On Nondeterministic Unranked Tree Automata with Sibling Constraints" "FO2"`, `"Karianto Wong" "Löding" "FO2" "between"`, `"FO2(~, <, S)" "expressive power" "data words" "Segoufin"`, `"Segoufin" "Automata and logics for words and trees over an infinite alphabet"`, `"10.4230/LIPIcs.FSTTCS.2009.2328" "Karianto Wong"`, `"2605.09077" "Guha" "Set Automata"`, `"two-variable logic" "data words" "Ehrenfeucht" "not expressible"` → `0` prior resolutions found.

## 4. Disclosed Residuals

- **`Segoufin, CSL 2006`** (`doi:10.1007/11874683_3`, *LNCS* 4207, Löding–Wong `[16]`): paywalled Springer survey, no direct OA PDF located (note `BMSSD11` *JACM*'11 all 23 pp. already scanned clean in G2).
- **`S2` DOI `404`** (not indexed by DOI), **`CR 404`**, **`OA 2/14` count gap**, **`DataCite` timeout** (G2 `0`).
- **Bot-gated / unread `OA` citers:** `mediatum.ub.tum.de/doc/1116533` (`7 KB` bot shell), `theses.hal.science`/`hal.inria.fr` (`OA[06–10]`, HAL bot shell observed earlier), `OA[03,11]` paywalled/no OA PDF, `OA[12]` RWTH 2010 thesis (`publications.rwth-aachen.de`; separate topic per G2), and broad `ZN`/`GH`/`LTS` noise.
