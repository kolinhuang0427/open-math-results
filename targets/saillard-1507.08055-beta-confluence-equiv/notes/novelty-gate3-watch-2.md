# Gate 3 Independent Novelty Audit — `saillard-1507.08055-beta-confluence-equiv` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1`, `audit-5`, and Gate 2 reviewer `watch-1` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:51:00Z` (evidence gathered `2026-12-25T12:49Z–12:51Z`)
- **Primary source:** Ronan Saillard, *"Rewriting Modulo $\beta$ in the $\lambda\Pi$-Calculus Modulo"*, *LFMTP 2015*, *EPTCS* **185**:87–101 (`2015`), **`doi:10.4204/EPTCS.185.6`**, `arXiv:1507.08055v1` (`OA:W2283011644`; `hal-01176715`), §8 pp. 100–101. *(Note: `EPTCS.185.7` in the dispatch message is a different paper, *Sequent Calculus and Equational Programming*, `W2214177320`; audited strictly against the true DOI `10.4204/EPTCS.185.6`.)*
- **Target claim:** `PROVED` (`YES` for $\beta$-normal, constant-headed pattern rules matching Saillard Def. 5.6 + Blanqui Defs. 23 & 26: $\mathrm{CR}(\to_{\beta\Gamma^b}) \iff \mathrm{CR}(\to_{\beta B})$; sharp boundary counterexample $\Gamma_{\mathrm{nonbn}}$ for non-$\beta$-normal LHSs).
- **Verdict:** **`PASS`** — **100% closure on BOTH `OpenAlex` (`6/6`) and `Semantic Scholar` (`6/6`)** (closing both G2 API residuals), **452 pages across 5 newly PDFKit-scanned OA citing PDFs** clean (incl. Gaspard Férey's 228 pp. PhD thesis *Higher-Order Confluence and Universe Embedding*), `mathdiscoveries.org`, all 7 mandatory registries, `GitHub`, `arXiv API`, local grep, and web queries clean.

---

## 1. Citation Graph Closure (Closes G2 `OpenAlex` & `Semantic Scholar` Gaps)

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex (`EPTCS.185.6`)** | `W2283011644` (`10.4204/EPTCS.185.6`) `filter=cites:` | `200` | `cited_by_count=6`, **`6/6` returned** (`arXiv:2311.07185`, `10.1098/rsta.2018.0038`, `tel-03418761v1`, `hal-04398119v1`, `LIPIcs.FSCD.2024.21`, `tel-01529422`). **All 5/5 OA PDFs scanned clean below.** |
| **Semantic Scholar** | `ARXIV:1507.08055` | `200` | **`6/6` returned (`next=None`)** — overlaps `OA` except 2016 *Expressing theories in the $\lambda\Pi$-calculus modulo theory and in the Dedukti system* (TYPES 2016 note; full paper is `arXiv:2311.07185`, scanned clean below). |
| **OpenCitations v2** | `doi:10.4204/EPTCS.185.6` | `200` | `n=1` (`10.1098/rsta.2018.0038`). |
| **Crossref** | `10.4204/EPTCS.185.6` | `200` | `is-referenced-by-count=2` (subset of `OA 6/6`). |

*(Metadata correction vs. G2: `OA` & `S2` confirm `10.1098/rsta.2018.0038` is **Lutz Straßburger**, *"The problem of proof identity, and why computer scientists should care about Hilbert's 24th problem"*, *Phil. Trans. R. Soc. A* 2019 — unrelated proof identity / Hilbert's 24th problem.)*

---

## 2. Independent Full-Text PDFKit Scans (5 PDFs, 452 Pages Total)

Regex: `(?i)(saillard|blanqui|fMult|rewriting\s+modulo\s+β|rewriting\s+modulo\s+beta|1507\.08055|EPTCS\.185\.6|1509\.00649|equivalent\s+with\s+respect\s+to\s+confluence|slightly\s+different\s+notion|Γ\s*b)`.

1. **`arx_2311_07185.pdf`** (`36` pp., `433,662` B — Assaf–Burel–Cauderlier–Dowek–Dubois–Gilbert–Halmagrand–Hermant–Saillard, *Dedukti: a Logical Framework based on the $\lambda\Pi$-Calculus Modulo Theory*, 2023): `19` hits (general Dedukti/SR/UT/rewriting modulo $\beta$; cites `[63]`/`[65]`). **Clean.**
2. **`fscd2024_21.pdf`** (`23` pp., `988,589` B — Felicíssimo–Winterhalter, *LIPIcs.FSCD.2024.21*): `16` hits (p. 10 cites `[40]` for HRS encoding only; bib `[40]`/`[41]`). **Clean.**
3. **`hal_04398119.pdf`** (`16` pp., `401,531` B — Stolze–Hermant–Guillaumé 2024, *Atelier B Proofs with Dedukti*): `8` hits (bib `[41]` only). **Clean.**
4. **`tel_01529422.pdf`** (`149` pp., `1,409,233` B — Olivier Hermant HDR 2017, *Complétude en Logiques*): `5` hits (bib `[118]`/`[119]` only). **Clean.**
5. **`tel_03418761.pdf`** (`228` pp., `2,239,474` B — Gaspard Férey PhD thesis 2021, *Higher-Order Confluence and Universe Embedding in the Logical Framework*): `21` broad hits + targeted check (`Sai15a` pp. 20, 46, 217 — notes Müller's fixed-arity HRS drawback only; **zero** comparison of $\to_{\beta\Gamma^b}$ vs. Blanqui Def. 26 $\to_{\Gamma,\beta}$ for confluence equivalence). **Clean.**

*(Plus G2's 5 scanned PDFs = `259` pp.: Saillard 2015 PhD thesis `tel-01299180` 169p, Blanqui `arXiv:1509.00649` 47p, `hal-02981528` 15p, `hal-02981561` 17p, `hal-04835978` 11p.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,741` B, `534` URLs) | **`0` hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1507.08055`, `EPTCS.185.6`, `Saillard` | `rc=0` | `0` / `0` / `0`. |
| `lefttosolve.com` (`/api/search`) | `1507.08055`, `saillard`, `dedukti confluence` | `200` | `0` / `0` / `2` (`mo-303045` interaction calculus, `mo-39617` geodesic confluence). |
| `hexagonmath.org` (`/api/v1/works`) | `1507.08055`, `Saillard`, `dedukti` | `200` | `0` / `0` / `0`. |
| `zenodo.org` | `"1507.08055"`, `"Saillard" "confluence"` | `200` | `0` / `3,643` (fuzzy fallback, same as G2). |
| `api.figshare.com` (v2 POST) | `"1507.08055"`, `"Saillard" Dedukti` | `200` | `5` / `5` (unrelated Figshare noise). |
| `api.datacite.org` | `"1507.08055"`, `"EPTCS.185.6"`, `"Typechecking in the lambdaPi"` | `200` | `0` / `0` / `0`. |
| `HAL` (`api.archives-ouvertes.fr`) | `"1507.08055"`, `"Saillard" "confluence"`, `"Rewriting Modulo β in the"` | `200` | `0` / `1` (`hal-01176715` self) / `1` (self). |
| **GitHub API (inspected)** | `"1507.08055"`, `"Saillard" "confluence"` | `200` | `repos`: `0`/`0`; `issues`: `0`/`1` (`facebookresearch/atlas-lean#58962`, Bezem & Springintveld 1996 $\lambda P$ inhabitation — verified unrelated). |
| `arXiv API` | `au:Saillard`, `(Dedukti OR "lambdaPi-calculus") AND confluence` | `200` | `13` (only `1507.08055v1` & `2311.07185v1` in logic; rest digital pathology/MPI/frescoes/compilers) / `0`. |
| `tools/novelty_grep.py` | `"1507.08055" "EPTCS.185.7" "saillard-1507" "beta-confluence-equiv"` | `rc=0` | `0` lines across `0/692` files (`0.09s`). |
| `search_web` | `2` queries (`1507.08055`/Saillard, `lambdaPi`/Dedukti/Blanqui confluence) | OK | Clean; no prior resolution found. |

---

## 4. Disclosed Residuals

1. **Paywalled citing paper:** `10.1098/rsta.2018.0038` (Straßburger 2019, *Phil. Trans. R. Soc. A*, Hilbert's 24th problem / proof identity — distinct topic).
2. **Unread TYPES 2016 note:** *Expressing theories in the $\lambda\Pi$-calculus modulo theory and in the Dedukti system* (`S2` `CorpusId:218013893`; extended version `arXiv:2311.07185` scanned clean above).
3. **Broad fuzzy tails:** `ZEN` (`3,643`), `FIG` (`5`/`5`).
4. **Scope non-claim:** Does not address rewriting modulo $\beta\eta$ or termination equivalence.

---

## 5. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.
