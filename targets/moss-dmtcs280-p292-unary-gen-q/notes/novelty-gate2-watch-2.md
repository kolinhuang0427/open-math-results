# Gate 2 Novelty Check — `moss-dmtcs280-p292-unary-gen-q`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T22:23:09Z` – `2026-12-25T22:27Z`
- **Verdict:** **`PASS`** (no prior-art hit found for the $\mathbb{Z}_{(2)}$-closure disproof of $f(x) = (1+x+x^2)^{-1}$ or the exact subring $\mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$; paywalled `Bergstra–Tucker 2005/2006/2007/2008` full texts disclosed as residuals for G3)
- **Target:** Lawrence S. Moss, *Simple Equational Specifications of Rational Arithmetic*, *DMTCS* **4** (2001), no. 2, pp. 291–300 (`doi:10.46298/dmtcs.280`, `hal-00958963`), §1 p. 292 open question on $f(x) = (1 + x + x^2)^{-1}$.

## 1. Primary Record & Citation Graph (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`dmtcs.episciences.org/280`:** `HTTP 200`, `146,238` B, `has_erratum=false`.
- **`Crossref` (`10.46298/dmtcs.280`):** `HTTP 200`, `is-referenced-by-count = 0`, `update_to = null` (closed `scout-2`'s `429`).
- **`OpenCitations v2` (`doi:10.46298/dmtcs.280`):** `HTTP 200`, `3` citers (`bxs028`, `0909.2088`, `j.tcs.2008.12.015` — all three scanned via arXiv preprints below).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.280`):** `HTTP 200`, `cc=13` (`13/13` retrieved = `8` distinct works incl. UvA-DARE/Swansea duplicates and `Harvey & Macdonald 2009` *Encyclopedia of Biometrics* false match):
  - `Bergstra & Middelburg 2009` (`0909.2088` + dup): scanned below (`moss=2`, `viglizzo=0`, `1+x+x2=0`).
  - `Bergstra, Hirshfeld & Tucker 2009` (`0901.0823`, *TCS*): scanned below (`moss=3`, `viglizzo=0`, `1+x+x2=0`).
  - `Bergstra, Bethke & Ponse 2008/2013` (`0803.3969` + dup, `bxs028`): scanned below (`moss=2`, `viglizzo=0`, `1+x+x2=0`).
  - `Bergstra & Tucker 2007` (*JACM* `10.1145/1219092.1219095`) + `2005` Swansea report (`CorpusId 262247707`): web-checked only (disclosed residual).
  - `Bergstra & Tucker 2008` (*TOCS* `10.1007/s00224-007-9035-4` + dup): Springer PDF returned `HTTP 503` (disclosed residual).
  - `Bergstra 2006` (*CiE* `10.1007/11780342_5`): web-checked only (rational function field; disclosed residual).
  - `Bergstra & Tucker 2006` (*Goguen* festschrift `10.1007/11780274_24` + `2005` dup): web-checked only (rational complex numbers; disclosed residual).

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.280" "hal-00958963" "Viglizzo" "1+x+x^2"` | `0` lines across `0/742` files (`0.14s`) |
| `arXiv API` | `all:"meadow" AND all:"rational"`, `all:"1+x+x^2" AND all:"subring"`, `all:"Moss" AND all:"meadow"`, `all:"equational specification" AND all:"rational"`, `all:"1/(1+x+x^2)"`, `all:"Viglizzo"` | All `HTTP 200`; `9` meadow papers (all relevant `8` PDFs scanned below!), `0/0` on `1+x+x^2`+`subring` and `Moss`+`meadow`, `6` unrelated on `1/(1+x+x^2)`, `Viglizzo` incl. `1712.04563v2` (*Strategic Games*) |
| `lefttosolve.com` | `dmtcs.280`, `Viglizzo`, `Moss rational arithmetic`, `1+x+x^2`, `meadow rational` | `0` relevant across all `5` queries (`Viglizzo`: `0`) |
| `hexagonmath.org` | `dmtcs.280`, `Viglizzo`, `meadow rational`, `equational specification rational`, `1+x+x^2` | `HTTP 200`, `0 / 0 / 0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `moss\|dmtcs\|280\|meadow\|viglizzo\|rational-arith` | `HTTP 200`, `0` hits |
| `Palomar` (`palomar_155.xml`) | `dmtcs.280`, `00958963`, `viglizzo`, `meadow`, `1\+x\+x` | `0` across all `5` terms |
| `isitsolved.com` (Sweep 155 local) | `dmtcs.280`, `00958963`, `viglizzo`, `meadow`, `1\+x\+x` | `0` hits |
| `Zenodo` | `"dmtcs.280"`, `"Viglizzo"`, `"Moss" AND "rational arithmetic"`, `"1+x+x^2" AND "subring"`, `"meadow" AND "1+x+x^2"` | `0 / 8 (biology species) / 0 / 0 / 0` |
| `Figshare` | `dmtcs.280`, `Viglizzo rational`, `Moss rational arithmetic`, `cancellation meadow` | `5 (unrelated) / 0 / 0 / 0` |
| `DataCite` | `"10.46298/dmtcs.280"`, `"hal-00958963"`, `"Simple Equational Specifications of Rational Arithmetic"`, `"Viglizzo" AND "rational"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| `HAL` | `"dmtcs.280"`, `"1+x+x^2" AND rational`, `"Viglizzo" AND rational`, `"Simple Equational Specifications of Rational Arithmetic"` | `1 (self hal-00958963) / 0 / 0 / 1 (self)` |
| `GitHub` issues | `"dmtcs.280"`, `"1+x+x^2" "Viglizzo"`, `"Simple Equational Specifications of Rational Arithmetic"` | `0 / 1 (jsboige/CoursIA#17107) / 0` (`rem=7`). Verified `CoursIA`: `Viglizzo` hits `9` GameTheory issues (`1712.04563v2`); `1+x+x^2` tokenizes `+` yielding `550` unrelated math issues |

## 3. `PDFKit` Full-Text Scans (`8` OA arXiv PDFs, `173` pp., `408,945` Python chars / `418,229` UTF-8 B; `/tmp/moss_g2` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`moss` / `viglizzo` / `1+x+x2` / `1+x2` / `odd_denom` / `dmtcs_280`) |
|---|---:|---:|---:|---|
| `arxiv_0803_3969.pdf` | 24 | 45,268 | 47,668 | `2 / 0 / 0 / 6 / 0 / 3` (cites Moss [19] for Calkin–Wilf unary ops only) |
| `arxiv_0901_0823.pdf` | 19 | 43,612 | 44,681 | `3 / 0 / 0 / 1 / 0 / 4` (cites Moss [14]/[20] for one unary hidden fn; `L_n` only) |
| `arxiv_0901_4664.pdf` | 9 | 17,899 | 18,410 | `0 / 0 / 0 / 5 / 0 / 0` (unscanned in `scout-2`; clean) |
| `arxiv_0907_0540.pdf` | 29 | 81,397 | 83,408 | `0 / 0 / 0 / 39 / 0 / 0` (`L_4 -> L_2`; clean) |
| `arxiv_0909_2088.pdf` | 14 | 36,278 | 37,038 | `2 / 0 / 0 / 30 / 0 / 2` (cites Moss [14] for unary hidden fn; `1+x^2` Q6 only) |
| `arxiv_1411_4410.pdf` | 25 | 51,781 | 53,095 | `0 / 0 / 0 / 0 / 1 / 0` (unscanned in `scout-2`; fraction pairs, clean) |
| `arxiv_1507_00548.pdf` | 5 | 10,551 | 10,772 | `0 / 0 / 0 / 4 / 0 / 0` (`H_n` negative result; clean) |
| `arxiv_1508_01334.pdf` | 48 | 122,159 | 123,157 | `0 / 0 / 0 / 0 / 0 / 0` (unscanned in `scout-2`; fracterm theory, clean) |
| **Total (`8` PDFs)** | **173** | **408,945** | **418,229** | **All clean (`0` `viglizzo`, `0` `1+x+x^2`)** |

## 4. Web Searches (`14` queries)

Queries run: `"The rational numbers as an abstract data type" "1+x+x^2" OR "1 + x + x^2" OR "Moss" "Viglizzo"`, `"Bergstra" "Tucker" "CSR 1-2005" OR "CSR 17-2005" OR "CSR 2005" "rational numbers" "pdf"`, `"1+x+x^2" "subring" "1/2" OR "odd denominator" OR "2-adic" OR "rational"`, `site:math.stackexchange.com OR site:mathoverflow.net "1+x+x^2" "subring" OR "Moss" OR "Viglizzo"`, `"Bergstra" "Tucker" "2008" "Division-safe" "1+x+x^2" OR "Moss"`, `"Ignacio Viglizzo" "1+x^2" OR "1+x+x^2" OR "rational arithmetic" OR "Moss"`, `site:dare.uva.nl "Bergstra" "Moss" OR "1+x+x^2" OR "rational arithmetic"`, `"Bergstra" "Tucker" "rational numbers as an abstract data type" "Moss" "1+x" OR "unary"`, `"x^2 + x + 1" "odd denominator" OR "Z_{(2)}" OR "smallest subring" OR "f(x) = 1/(1+x+x^2)"`, `"10.1145/1219092.1219095" "Moss" OR "Viglizzo" OR "x^2"`, `"Bergstra" "Tucker" "2007" "f(x)" "Moss" "unary"`, `"Bergstra" "Tucker" "Swansea" "The Rational Numbers as an Abstract Data Type" "Viglizzo" OR "1+x+x^2" OR "1 + x + x^2"`, `"Elementary Algebraic Specifications of the Rational Complex Numbers" "1+x+x^2" OR "Viglizzo" OR "Moss"`, `"Elementary Algebraic Specifications of the Rational Function Field" "1+x+x^2" OR "Viglizzo" OR "Moss"` (`14` queries total).

- All meadow/ADT literature found cites Moss (2001) only for the existence of a 1-unary-hidden-symbol specification (p. 299), *not* for settling the specific candidate $f(x) = (1 + x + x^2)^{-1}$ on p. 292.
- Zero Math.SE / MathOverflow / algebra-note hits found proving closure of $\mathbb{Z}_{(2)}$ under $(1+x+x^2)^{-1}$ or computing the exact generated subring $\mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. Full texts NOT directly read (paywalled or `HTTP 503`): `Bergstra & Tucker 2007` (*JACM* `10.1145/1219092.1219095`) and `2005` Swansea report (`CorpusId 262247707`), `Bergstra & Tucker 2008` (*TOCS* `10.1007/s00224-007-9035-4`, Springer PDF `HTTP 503`), `Bergstra 2006` (*CiE* `10.1007/11780342_5`), `Bergstra & Tucker 2006` (*Goguen* festschrift `10.1007/11780274_24`).
3. Unchecked indices: `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar, and unpublished ADT/universal-algebra lecture notes/textbook exercises (given the elementary nature of $\mathbb{Z}_{(2)}$-closure, G3 should watch for any open copy of `BT2005/2007` or course notes mentioning Moss p. 292).
4. `watch-2` is excluded from Gate 3 on this target.
