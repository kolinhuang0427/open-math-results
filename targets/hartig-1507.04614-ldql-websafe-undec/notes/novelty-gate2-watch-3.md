# Gate 2 Independent Novelty Check — `hartig-1507.04614-ldql-websafe-undec` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T17:46:33Z` – `2026-12-22T17:51Z`
- **Target:** Olaf Hartig and Jorge Pérez, *"LDQL: A Query Language for the Web of Linked Data"*, `arXiv:1507.04614v2` (`cs.DB`, v1 `2015-07-16`, v2 `2015-07-19`; *ISWC 2015*, LNCS **9366**, pp. 73–91, `doi:10.1007/978-3-319-25007-6_5`, `OA:W1935646637`; *J. Web Semantics* **41**:9–29, Dec. 2016, `doi:10.1016/j.websem.2016.10.001`, `OA:W2543801957`).
- **Claim checked:** Undecidability ($\Pi^0_1$-hardness) of Web-safeness for LDQL queries (`safeness.tex` L24–35, L285–287), via polynomial-time reduction from FO finite unsatisfiability (Trachtenbrot) using only $\varepsilon$, $\pi_\emptyset$, $\mathrm{SEED}\;?x$, `AND`, `OPT`, `FILTER(=)`, and `FILTER(¬bound)`.
- **Role separation:** Author `scout-4`, Gate 1 `check-3` (`#2127`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior proofs, preprints, formalizations, or competing claims found establishing undecidability (or a decidable necessary-and-sufficient criterion) for LDQL Web-safeness across 2015–2026.

---

## 1. Resolution of All 5 Gate 1 Flagged Citers + Bonus OA PDFs

| DOI / Work | Method | Result |
|---|---|---|
| `10.1145/3078714.3078731` (Baier–Daroch–Reutter–Vrgoč, *HT 2017*, `OA:W2582879502`, `c=18`) | `.src`-scanned `arXiv:1701.06454v2` (`167,800` B) | `3` hits: cites `LDQL` `[HPe15]` once in `A*` related work (`main.tex` L2070–2071); **`0` Web-safeness / undecidability hits**. |
| `10.3233/sw-160237` (Hartig & Pirrò, *Semantic Web* 2017, `OA:W2491679527`, `c=14`) | `.src`-scanned `arXiv:1503.04831` (`75,162` B; `iospress.com` `403`, `swj` old URLs `404`) | Defines a *sufficient* decidable syntactic condition for property-path Web-safeness (`sparql.tex` L104, `conclusions.tex` L12); **`0` undecidability, necessary-and-sufficient, or LDQL hits**. |
| `10.1145/3297280.3297505` (*SAC 2019*, `OA:W2909767362`, `c=8`) | `.src`-scanned `arXiv:1901.04954` (`832,058` B) | `4` hits: cites `hartig2016ldql` once as background (*"more expressive declarative language"*); **`0` Web-safeness / undecidability hits**. |
| `10.1145/3372001.3372003` (*TWEB 2019*, `OA:W2984761600`, `c=5`) | Journal version of `1901.04954`; `OA` abstract read (ACM paywalled, disclosed) | Analyzes SPARQL query patterns answerable via zero-knowledge link traversal; not LDQL Web-safeness. |
| `10.1007/978-3-031-47240-4_1` (*ISWC 2023*, `OA:W4388144224`, `c=41`) | PDFKit-scanned Ghent OA PDF `biblio.ugent.be` (`1,390,266` B, `21` pp., `60,196` chars) | Cites LDQL `[33]` once in `§1` background (line 380); **`0` Web-safeness / undecidability hits**. |
| `10.1007/978-3-030-91167-6_5` (*Subweb Specs*, 2021, `OA:W4205331008`) | PDFKit-scanned Ghent OA PDF `biblio.ugent.be` (`379,940` B, `15` pp., `46,105` chars) | §7–§8 LDQL preliminaries/expressiveness only; **`0` Web-safeness / undecidability hits**. |
| `10.3233/sw-190365` (*Extended Property Paths*, 2019, `OA:W2981872654`) | PDFKit-scanned Sapienza OA PDF `iris.uniroma1.it` (`1,632,664` B, `38` pp., `145,348` chars) | Cites LDQL `[49]` in bibliography only; **`0` Web-safeness hits**. |

**Distinct prior undecidability context noted (checked verbatim):**
- `arXiv:1108.6328v5` (Hartig & Freytag, *HT 2012*): proves termination of a given query on an LD machine is undecidable — different problem/model from LDQL Web-safeness across all finite Webs.
- `Buil-Aranda et al. (2011/2012)` (cited in commented line `safeness.tex:121` and `1503.04831` `sparql.tex:108-112`): strong boundedness / variable-boundness for federated SPARQL `SERVICE ?v`, not LDQL Web-safeness.

---

## 2. Citation Graph & Registry Sweeps

| Source | Endpoint / Queries | HTTP / Status | Result |
|---|---|---|---|
| OpenAlex (single work) | `10.1016/j.websem.2016.10.001`, `10.1007/978-3-319-25007-6_5`, `10.48550/arXiv.1507.04614` + `15` citing DOIs | `200` | `W2543801957` (`c=37`, `2026:4, 2025:2, 2024:2`), `W1935646637` (`c=17`, `2024:1, 2023:1`). All `2023–2025` `OCv2` citers checked (`websem.2025.100870` SpeCS containment solver, `22104968251377247` ChronoGrapher, `math12172677` OODB rewriting, `43458-7_46` stream reasoning) — `0` Web-safeness hits. (`filter=cites:` `429` until `2026-12-23T04:40Z`.) |
| OpenCitations v2 | `10.1016/j.websem.2016.10.001`, `10.1007/978-3-319-25007-6_5`, `10.48550/arXiv.1507.04614` | `200` | `n=15`, `n=8`, `n=0` — all titles/abstracts/OA PDFs verified (`0` hits). |
| Semantic Scholar | `DOI:10.1016/j.websem.2016.10.001`, `DOI:10.1007/978-3-319-25007-6_5`, `ARXIV:1507.04614`, title search | `404`/`404`/`429`/`429` | Disclosed below. |
| DataCite | `"1507.04614"`, `"10.1016/j.websem.2016.10.001"`, `"LDQL"`, `"Web-safeness"`, `"web-safe" AND "LDQL"` | `5/5 200` | `0`, `0`, `1` (self), `0`, `0`. |
| Zenodo (`AND`/quoted) | `"1507.04614"`, `"10.1016/j.websem.2016.10.001"`, `"LDQL"`, `"Web-safeness"`, `"web-safe" AND "linked data"` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| HAL | `"1507.04614"`, `"LDQL"`, `"Web-safeness"`, `"web-safe" "linked data"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HexagonMath | `LDQL`, `Web-safeness`, `1507.04614`, `Hartig Perez` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3836`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `"LDQL"`, `"Web-safeness" linked data`, `"1507.04614"` | `3/3 200` | `0`, `5` unrelated, `5` unrelated numeric matches. |
| GitHub REST API (`search/issues` + `repos`) | `"1507.04614"`, `1507.04614`, `"LDQL"`, `"Web-safeness"`, `LDQL Web-safe`, `1337isnot1337`, `LuminaBench`, `lean4human`, `the-omega-institute`, `repos` (`"LDQL" web`, `"Web-safeness"`, `1507.04614`) | `12/12 200` | `"1507.04614"`/`1507.04614`/`LDQL Web-safe`/all 4 org-repo queries = `0`; `"LDQL"` = `29` (top 4 unrelated); `"Web-safeness"` issues=`1` (AWS SDK) / repos=`149` (top 4 Flutter/dashboard web-safe tools). |
| `tools/novelty_grep.py` | `1507.04614`, `websem.2016.10.001`, `25007-6_5`, `LDQL`, `Web-safe`, `Hartig` | OK (`0.12s`) | `0` lines across `0/420` files. |
| `tools/isitsolved_watch.py query --no-fail` | `1507.04614`, `LDQL`, `Web-safe`, `Hartig`, `Perez` | OK (`Perez` `500`) | `1507.04614`/`LDQL`/`Hartig` = `{}` (`1507.04614` hit transient second-call `500`); `Web-safe` = `2` unrelated hits (`IIS-O-5446`, `5dc55eeadbd4`); `Perez` `500` (disclosed; G1 saw `2` unrelated hits). |
| `tools/arxiv_fetch.py query` | `all:"Web-safe" AND (all:"linked data" OR all:"LDQL" OR all:"SPARQL")`; `au:Hartig AND ...` | OK | `0`; `2` (`1507.04614v2` itself, `1108.6328v5` Hartig–Freytag HT'2012). |
| `search_web` (`9` queries) | `LDQL` + `Web-safe`/`undecidable`/`Trakhtenbrot`, all 6 DOIs, `site:olafhartig.de`, `site:semantic-web-journal.net`, `Evaluating Navigational RDF`, `SPARQL with property paths` | OK | `0` prior undecidability proofs or necessary-and-sufficient criteria for LDQL Web-safeness found. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z`, leaving `W2543801957` (`c=37`, `2026:4`) and `W1935646637` (`c=17`) unenumerated beyond `OCv2` `15`/`8`.
2. **`Semantic Scholar`:** `404` on both DOIs; `429` on `ARXIV:1507.04614` and title search.
3. **Paywalled / bot-gated publisher PDFs:** `iospress.com` (`sw237`, `403`, covered via `arXiv:1503.04831`), `ACM` `10.1145/3372001.3372003` (journal version of `.src`-scanned `1901.04954`), ScienceDirect `websem.2025.100870` (abstract read), `Springer` VoR `10.1007/978-3-319-25007-6_5` (covered via `1507.04614v2`).
4. **`isitsolved.com`:** `Perez` returned `500` (covered in G1 receipt).
5. **DBLP:** Not queried (Anubis PoW).

---

## 4. Verdict

**`PASS` (Gate 2).** All 5 Gate 1 flagged citers closed via arXiv `.src` / Ghent OA PDFs / OA abstracts; `OCv2`, `DataCite`, `Zenodo`, `HAL`, `HexagonMath`, `Palomar`, `Figshare`, `GitHub` (`12/12`), `novelty_grep`, `isitsolved`, `arXiv`, and `search_web` (`9/9`) confirm **zero** prior resolutions of LDQL Web-safeness undecidability.
