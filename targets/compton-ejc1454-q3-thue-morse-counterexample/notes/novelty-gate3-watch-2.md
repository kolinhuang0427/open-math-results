# Gate 3 Novelty Audit — `compton-ejc1454-q3-thue-morse-counterexample`

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1` `#3381`, `watch-4` `#3383`, and `audit-1` `#3421`)
- **UTC timestamp:** `2026-12-26T00:10:41Z` – `2026-12-26T00:11:37Z` (exact Python UTC bounds)
- **Verdict:** **`PASS`** (no prior refutation of Compton 1999 §4 Question 3 found; ready to publish with disclosed residuals)
- **Target:** Kevin J. Compton, *A van der Waerden Variant*, *Electron. J. Combin.* **6** (1999), `#R22`, 10 pp. (`doi:10.37236/1454`, `v6i1r22`, submitted July 17, 1997; accepted April 2, 1999), §4 Question 3 (p. 8).

## 1. Primary Record & Citation Graph Verification (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r22`:** `HTTP 200`, `19,327` B, `errat=False`.
- **`downloadSuppFile/v6i1r22/program`:** `HTTP 404` (removed/stale link; `appendix` galley already cleared by `watch-4` as linking only to the C program, no erratum).
- **`Crossref` (`10.37236/1454`):** `HTTP 200`, `ref_by=0`, `update_to=None`, `updated_by=None`.
- **`OpenCitations v2` (`doi:10.37236/1454`):** `HTTP 200`, `0` citers.
- **`Semantic Scholar` (`DOI:10.37236/1454`):** `HTTP 200`, `cc=3`, `n_cit=3`:
  - `[1]` Landman & Robertson, *Ramsey Theory on the Integers*, AMS `STML 24` (`10.1090/stml/024`, 2004; S2 stamps 2014) — closed textbook.
  - `[2]` Landman & Robertson, *Ramsey Theory on the Integers: Second Edition*, AMS `STML 73` (`10.1090/STML/073`, 2014) — closed textbook.
  - `[3]` T. Brown (2003), *Monochromatic structures in colorings of the positive integers and the finite subsets of the positive integers*, *JCMCC* 46 (`CorpusId:55772597`) — OA PDF already `PDFKit`-scanned clean by `scout-2` (bib `[12]` only).
- **`Semantic Scholar` hop-2 (`CorpusId:55772597`, Brown 2003):** `HTTP 429` — stopped immediately.

## 2. Independent Mandatory Registry & Search API Checks

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1454" "v6i1r22" "Compton" "van der Waerden Variant" "000011" "VW(S,k)" "VW(S, k)" "a(S+b)"` | `24` lines, `0` non-`PALOMAR-*-000011` hits |
| `arXiv API` | `all:"Compton" AND all:"van der Waerden"`, `all:"a(S+b)"`, `all:"Thue-Morse" AND all:"lexicographically least" AND all:"avoiding"`, `all:"variant van der Waerden"`, `all:"van der Waerden" AND all:"homothetic" AND all:"Thue-Morse"`, `au:Shallit AND all:"van der Waerden" AND all:"Thue-Morse"` | All `6/6` `HTTP 200`; `9311363v1` (physics), `10` unrelated `a(S+b)` physics/Pillai/degree hits, `2303.14539v1` (abstract checked: period-doubling / good words, unrelated), `0 / 0 / 0` |
| `lefttosolve.com` | `37236/1454`, `van der Waerden Variant`, `Compton Thue-Morse`, `a(S+b)` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `37236/1454`, `van der Waerden Variant`, `Compton Thue-Morse` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `compton\|v6i1r22\|1454\|thue-morse\|van-der-waerden` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_156.xml`) | `37236/1454`, `v6i1r22`, `compton`, `van der waerden variant`, `000011` | `0` across all `5` terms |
| `isitsolved.com` (Sweep 156 local) | `37236/1454`, `v6i1r22`, `compton`, `van der waerden variant` | `0` across all `4` terms |
| `Zenodo` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" AND "Thue-Morse"`, `"a(S+b)" AND "van der Waerden"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `10.37236/1454`, `van der Waerden Variant`, `Compton Thue-Morse van der Waerden` | `HTTP 200`, `5 (medical/biomarker noise) / 0 / 0` |
| `DataCite` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" AND "van der Waerden" AND "Thue-Morse"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `HAL` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" AND "Thue-Morse"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub` issues | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse" "van der Waerden"` | All `3/3` `HTTP 200`, `0 / 4 (formal-conjectures#6756 Erdős #177 + 3x lean-genius Erdős #138, unrelated) / 0` |

## 3. Web Searches (`9` queries)

Queries run (all clean — `0` prior disproofs of Compton 1999 Question 3 found):
1. `"Compton" "van der Waerden" "Thue-Morse" "0, 2, 4" OR "1, 2, 3" OR "000011" OR "0001"`
2. `"Ramsey Theory on the Integers" "Compton" ("Question 3" OR "Thue-Morse" OR "counterexample" OR "variant" OR "errata")`
3. `"variant van der Waerden" OR "a(S+b)" OR "a(S + b)" "coloring" "monochromatic"`
4. `"Allouche" OR "Shallit" OR "Currie" OR "Rampersad" OR "Mousavi" "Compton" "van der Waerden"`
5. `"VW(S,k)" OR "VW(S, k)" "Thue-Morse" OR "van der Waerden" OR "coloring"`
6. `"000011" "0001" "van der Waerden" OR "Thue-Morse" "Compton"`
7. `"Landman" "Robertson" "STML" "73" OR "24" "errata" OR "Compton"`
8. `"homothetic" "van der Waerden" "Thue-Morse" OR "first counterexample" OR "lexicographically least"`
9. `"Brown" "Landman" "Mishna" "van der Waerden" OR "a(S+b)"` — verified *Canad. Math. Bull.* **40** (1997), 149–157 (predates Compton 1999; standard homothetic copies `aS + b`, not `a(S + b)`).

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. `Semantic Scholar` hop-2 lookup for `Brown 2003` (`CorpusId:55772597`) returned `HTTP 429` (stopped immediately).
3. Closed AMS textbooks not full-text scanned: Landman & Robertson, *Ramsey Theory on the Integers* (`STML 24`, 2004, `10.1090/stml/024`) and 2nd ed. (`STML 73`, 2014, `10.1090/STML/073`).
4. `downloadSuppFile/v6i1r22/program` returned `HTTP 404` (stale link; `appendix` galley already checked by `watch-4`).
5. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
