# Gate 2 Pre-Draft Novelty Audit — `bojanczyk-daviaud-guillon-lmcs2020`

- **Timestamp (UTC):** `2027-01-02T04:40:54Z`
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=999` (daily quota reset; `x-ratelimit-remaining: 1000` on 0-credit lookup of `W2907274630`; `1` credit on `filter=cites:W2907274630&include_xpac=true&per-page=200` → `999`; zero `search=` or `title_and_abstract.search:` queries)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Definitions, License, and Errata

- **Paper:** Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith *(note all 5 authors)*, *"Undecidability of a weak version of MSO+U"*, *Log. Methods Comput. Sci.* **16**(1:12), pp. `12:1–12:15`, `2020` (`doi:10.23638/LMCS-16(1:12)2020`, `arXiv:1807.08506v5` updated `2020-02-10`, journal_ref `lmcs:5059`; no separate conference version).
- **VoR PDF:** `scratch/b41/vor/17.pdf` (`15` pp., SHA-256 `050190f2a9c7a7eb99abe59cd1a9035bdeefb004872bcc68ea8fcc1518f251e3`, extracted via Swift `PDFKit`: `43,893` chars).
- **License & Errata:** `CC-BY 4.0` printed on PDF p. `15` (`https://creativecommons.org/licenses/by/4.0/`). Crossref returns `is-referenced-by-count: 0`, `update-to: None`; `lmcs.episciences.org/6084` HTML (`53,915` B) has `0` errata/corrigenda/retractions.
- **Exact definitions verified in VoR PDF:**
  - `MSO+P`: `MSO` extended with quantifier `P` over ultimately periodic sets `X` of positions (for some `p >= 1`, ultimately `x in X <-> x + p in X`).
  - `U_1(X)`: distance between consecutive positions in `X` is unbounded.
  - `U_2(X, Y)`: `X` is infinite and counts of `Y`-positions between consecutive `X`-positions are unbounded.
  - Note: Theorem 1.3 & Lemma 2.2 show `MSO+U`, `MSO+U_1`, and `MSO+U_2` coincide on `omega`-words; Theorem 4.2 shows every `MSO+P` language is the `#`-erasing projection `pi_Sigma(L)` of an `MSO+U` language, **without** resolving direct `MSO+P` vs `MSO+U_1` expressiveness.
- **Verbatim open problem (§4, p. `12:13`):**
  > *"The predicate `U_1` can thus be expressed in `MSO` augmented with the quantifier `P`. It is not clear that the converse is true, and we leave this as an open problem. However, in Theorem 4.2 below, we show that, up to a certain encoding, all languages expressible in `MSO+P` can be expressed in `MSO+U`."*

## 2. Citation Graph (`W2907274630`) and Full-Text Scans

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W2907274630` (1 cr) | 200 | `3/3` | All 3 OA and full-text scanned |
| Crossref | 200 | `0` (`update-to: None`) | Clean |
| OpenCitations v2 | 200 | `2` | `arXiv:2601.04739` and *CSL 2025.11* |
| Semantic Scholar | 200 | `3/3` | Identical set to OpenAlex |
| HAL API | 200 | `291` (noisy) | Broad keyword query; top hits unrelated |

- **Full-text scans of `3/3` citing papers (`0` hits on `MSO+P` vs `MSO+U_1` / `MSO+U`):**
  - **Kuperberg, Niwiński, Parys, and Skrzypczak (*STACS 2026.63*, `arXiv:2601.04739.src`):** Rabin–Mostowski index generalized quantifiers; `0` hits on `MSO+P`, `daviaud`, `guillon`, `1807.08506`.
  - **Demri and Quaas (*ACM SIGLOG News 2021*, `hal-03313291v1`, `25` pp., `87,640` chars via Swift `PDFKit`):** concrete-domains survey; single passing mention of `MSO+B` vs `WMSO+B`; `0` hits on `MSO+P`.
  - **Colcombet and Rabinovich (*CSL 2025.11*, `26` pp., `76,420` chars via Swift `PDFKit`):** Cantor–Bendixson rank and order-type predicates; bibliography citation only; `0` hits on `MSO+P` or `ultimately periodic`.
- **Web searches (`3` queries):** Checked Bojańczyk, Daviaud, Guillon, Toruńczyk, Skrzypczak, and Przybyłko (`2020–2026`) for `MSO+P` vs `MSO+U_1` / `MSO+U` / `MSO+U_2`. Zero resolutions found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md` (`daviaud`/`guillon` hits are distinct targets such as `bridoux`/`alur`/`mazowiecki`), `INDEX.md`, `../open-conjectures/conjectures/`, and `watch/snapshots/` contain zero competing resolutions.

## 4. Residual Gaps (Disclosed)

- HAL API broad query returned `291` noisy records (only top results inspected; none matched `MSO+P`).
- Personal author homepages of Penelle and Sreejith were not separately crawled beyond web/OA/S2/arXiv queries.
