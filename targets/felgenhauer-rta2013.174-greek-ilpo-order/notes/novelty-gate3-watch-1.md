# Novelty Gate 3 — `felgenhauer-rta2013.174-greek-ilpo-order` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:23:00Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2` [`notes/novelty-gate2-watch-2.md`], blind Pro audit `audit-2` [`AUDIT.md`, Pass 2 `PASS` `#1684`])
- **Verdict:** **PASS** (`0` prior generalizations of the `ilpo`-based proof order to Greek strings found; closed `10.1007/978-3-031-38499-8_23` & `10.1007/978-3-642-54624-2_17` identification residuals + scanned Oct. 2026 `arXiv:2610.06368` and 4 Zenodo completeness records clean)

## 1. Citation Graph & Newly Closed Gate 2 Residuals

- **`OpenCitations v2` (`doi:10.4230/LIPIcs.RTA.2013.174`):** `HTTP 200`, `9/9` records (matching G2).
- **Closed identification of G2 unread citers:**
  - **`10.1007/978-3-031-38499-8_23` (*CADE 29*, 2023):** Niederhauser–Hirokawa–Middeldorp, *Left-Linear Completion with AC Axioms* — conference prelim of *LMCS* `21(2:10)2025` (`arXiv:2405.17109`, already scanned clean in G2 with `0` hits on `ilpo`/`greek`/`macron`/`stratific`).
  - **`10.1145/3434341` (*POPL 2021*):** Cockx–Tabareau–Winterhalter, *The Taming of the Rew: A Type Theory with Computational Assumptions* (dependent type theory with rewrite rules, off-topic by title/venue).
  - **`10.1007/978-3-642-54624-2_17` (*LNCS 8373*, 2014):** Liu–Jouannaud, *Confluence: The Unifying, Expressive Power of Locality* (Liu's 2016 PhD thesis `tel-01515698` already scanned clean in G2).
  - **`10.1016/j.indag.2013.08.005` (*Indag. Math.*, 2013):** Endrullis–Klop, *De Bruijn's Weak Diamond Property Revisited* (abstract rewriting, no Greek-string `ilpo` title/summary match).
- **`Crossref`:** `HTTP 404` (same as G2).
- **`OpenAlex` & `Semantic Scholar`:** skipped (both returned `HTTP 429` within the prior ~3–4 minutes; stopped cleanly without hammering). Note G2 already retrieved `S2 16/16` citers and scanned AFP `Decreasing-Diagrams-II`, Liu 2016 thesis, and 6 OA full texts clean.

## 2. Newly Scanned Recent OA Full Text & Zenodo Records

- **`arXiv:2610.06368`** (Endrullis–Ivanov–van Raamsdonk, Oct. 2026, *Decreasing Diagrams are Complete for Confluence*, 733,434 B, 102,271 chars, Swift `PDFKit`): `ilpo: 0`, `greek: 0`, `macron: 0`, `rta.2013.174: 0`, `church-rosser modulo: 0`, `felgenhauer: 2` (bib/intro only). **CLEARED.**
- **Zenodo API descriptions inspected (`4` decreasing-diagrams records):**
  - `zenodo.23160921` (2026-10-05, companion to `arXiv:2610.06368` above) — **CLEARED.**
  - `zenodo.20645431` (2026-06-11, completeness below $\aleph_{\omega_1}$) — **CLEARED.**
  - `zenodo.20057503` (2026-05-06, 3-label completeness below first uncountable limit cardinal) — **CLEARED.**
  - `zenodo.14254256` (2024-12-01, 3-label completeness up to $\aleph_1$) — **CLEARED.**

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "RTA.2013.174"` → `{}`; `query "Felgenhauer"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 225` broad hits (top 5 unrelated: `Green87`, funcoids/reloids, 2-rule/1-rule SRS termination, chord diagrams).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`RTA.2013.174`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Felgenhauer" "Oostrom" "decreasing diagrams"`).
- **`Zenodo`:** `HTTP 200`, `total: 179` (top 4 decreasing-diagrams hits inspected & cleared above).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-math hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`"decreasing diagrams" AND ("Greek strings" OR ilpo OR "proof orders")`).
- **`GitHub`:** repos `0`, issues `0` (`"RTA.2013.174" OR "greek-ilpo" OR ("decreasing diagrams" "ilpo")`).
- **`tools/novelty_grep.py`:** `"RTA.2013.174" "Greek strings" "Proof Orders for Decreasing Diagrams" "Felgenhauer"` → **`0` lines across `0/672` files** (note: bare `"ilpo"` matched `nilpotent`).
- **`search_web` (7 queries):** `"Greek strings" "ilpo" OR "generalise the ilpo"`, `"Felgenhauer" "van Oostrom" "Proof Orders for Decreasing Diagrams" "future work"`, `"Decreasing_Diagrams_II" "AFP" "ilpo"`, `"Felgenhauer" "thesis" "Innsbruck" "Greek"`, `"10.1007/978-3-031-38499-8_23"`, `"10.1007/978-3-642-54624-2_17"`, `"Confluence of Term Rewriting: Theory and automation"`, `"Left-Linear Completion with AC Axioms"`, `"int-e.de" OR "cl-informatik.uibk.ac.at" "felgenhauer"` → `0` prior resolutions found.

## 4. Disclosed Residuals

- **`OpenAlex` & `Semantic Scholar` skipped** (both returned `HTTP 429` within the prior ~3–4 min; G2 already had `S2 16/16`).
- **`Crossref` `HTTP 404`** for `10.4230/LIPIcs.RTA.2013.174`.
- **Bertram Felgenhauer's 2015 PhD thesis** (*Confluence of Term Rewriting: Theory and automation*, UIBK; `diglib.uibk.ac.at/ulbtirol/content/titleinfo/10444390` returned 15,750 B HTML with no direct `.pdf` href in static scan — unread full text; note AFP `Decreasing-Diagrams-II` from 2015 formalizes only §5's monotone order).
- Unread paywalled full texts: `10.1007/978-3-030-30229-0_12` (Sternagel 2020), `10.1145/3434341` (Cockx et al. 2021), `10.1016/j.indag.2013.08.005` (Endrullis–Klop 2013), `10.1007/978-3-031-38499-8_23` (prelim of cleared `2405.17109`), `10.1007/978-3-642-54624-2_17` (prelim of cleared `tel-01515698`).
- Broad `Zenodo` (`179`) and `LeftToSolve` (`225`) counts top-filtered.
