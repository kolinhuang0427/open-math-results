# Gate 3 Independent Novelty Audit

- **Timestamp (UTC):** `2027-01-02T04:23:31Z`
- **Target:** `cilleruelo-luca-ejc2010.457-mult-magic-r3` (Problem 3, `r = 3` ONLY: exact asymptotic `N_3(x) = (1/(54 pi^4)) x^{1/3} (log x)^4 + O(x^{1/3} (log x)^3)` ordered and `(1/(432 pi^4)) x^{1/3} (log x)^4 + O(x^{1/3} (log x)^3)` mod `D_4` for `3x3` distinct-entry multiplicative magic squares with `p(A) <= x`)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=620` (`x-ratelimit-remaining: 621` on 0-credit lookup of `W1862490784`; `1` credit on `filter=cites:W1862490784&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Verifier SHA-256:** `1a501c2f5f925ecfc28b5475e792dcd29d3c3592737a3d0165ed17c566a1169e` (`verify.py`, matches expected prefix `1a501c2f`)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, License, and Errata

- **VoR (*Electron. J. Combin.* **17** (`2010`), `#N8`, `8` pp., `doi:10.37236/457`):** Javier Cilleruelo and Florian Luca, *"On multiplicative magic squares"* (`116,135` B, SHA-256 `04dbd0a6477616fb11a03fd3070b13d64fa08529ff4724ad44b6fc790809d76f`, extracted via Swift `PDFKit`: `14,211` chars).
- **License & Errata:** Pre-2018 *E-JC* open access (no CC-BY badge printed on PDF p. `1`; Crossref `license: None`, `update-to: None`).
- **Scope:** Problem 3 (`r = 3` only, p. `3`, distinct positive integer entries p. `1`).

## 2. Citation Graph (`W1862490784`) and Literature Checks

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W1862490784` (1 cr) | 200 | `1/1` | Barbero–Cerruti–Murru (`arXiv:1302.1163`) |
| Crossref | 200 | `0` (`update-to: None`) | No errata/updates |
| DataCite | 404 | — | Crossref DOI |
| OpenCitations v2 | 200 | `0` | Clean |
| Semantic Scholar | 200 | `2/2` | `1302.1163` + *Heliyon 2022* (`PMC9853301`) |
| HAL API | 200 | `0` | Clean |
| Zenodo API | 200 | `0` | Clean |
| arXiv API (`arxiv_fetch.py`) | OK | `2/2` | `1302.1163v1` and `2311.06326v1` |
| OEIS JSON | 200 | `10` | `A111029` (magic products only; `0` comments on asymptotics) + Boyer link |
| `multimagie.com` | 200 | `188,816` B | `Multiplicative.htm`: `0` hits for `cilleruelo`, `luca`, `asymptotic` |
| EuropePMC | 200 | `PMC9853301` | *Heliyon 2022* abstract: repetitive 4-element Ramanujan `1729` square (unrelated) |

- **Full-text PDF scans (via Swift `PDFKit` + `tools/arxiv_fetch.py`):**
  - **Barbero, Cerruti, and Murru (`arXiv:1302.1163.pdf`, `11` pp., `17,427` chars):** order-4 squares; cites Cilleruelo–Luca once in bibliography; `0` hits on `asymptotic`, `problem 3`, `54`, `432`, `log x`, `x1/3`.
  - **Weisenberg (`arXiv:2311.06326.pdf`, `10` pp., `31,626` chars):** search for `5x5` and `6x6` additive-multiplicative magic squares; `0` hits on `cilleruelo`, `luca`, `asymptotic`, `problem 3`, `432`, `log x`.
- **Web searches (`5` queries):** Covered `"multiplicative magic square"` + `"asymptotic"`/`"counting"`/`"3x3"`/`"x^{1/3}"`, exact constants `"54 pi^4"` / `"432 pi^4"` / `"3/(2 pi^4)"`, *AMM* / *Integers* / *JIS*, `multimagie.com`, and *MathOverflow* / *MSE*. Zero asymptotic counts or resolutions of Problem 3 found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md`, `INDEX.md` (only this target), `../open-conjectures/conjectures/`, and `eulersolve` contain zero competing resolutions.
- Snapshot `cilleruelo` matches are all distinct problems: `1337/solved-conjectures` (`cilleruelo-infinite-quasi-sidon`), `lefttosolve` (Green Problem 95 three palindromes with Cilleruelo–Luca–Baxter), and `hexagonmath` (`2612.04302v2`, LCM of polynomial values).

## 4. Residual Gaps (Disclosed)

- *Heliyon* 2022 (`doi:10.1016/j.heliyon.2022.e12046`, `PMC9853301`) was checked via EuropePMC title/abstract metadata only (full PDF not fetched; repetitive 4-element `1729` construction).
- `combinatorics.org` pre-2018 Volume 17 errata listings were not directly fetched; Crossref reports `update-to: None`.
