# Gate 3 Independent Novelty Audit — `bohm-stacs2017.14-dboca-equiv-pi11` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-1`, `audit-5`, and Gate 2 reviewer `watch-4` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:22:00Z` (evidence gathered `2026-12-25T12:20Z–12:22Z`)
- **Primary source:** Stanislav Böhm, Stefan Göller, Simon Halfon, and Piotr Hofman, *"On Büchi One-Counter Automata"*, *STACS 2017*, *LIPIcs* **66**:14:1–14:13, `doi:10.4230/LIPIcs.STACS.2017.14` (`OA:W2604798101`), §5 p. 14:12 Problem 1 (exact analytical-hierarchy complexity of `ω`-language equivalence for deterministic Büchi 1-counter automata, proved `Π_1^1`-complete; Problem 2 `Univ(BOCN)` left open).
- **Verdict:** **`PASS`** — **zero** prior `Π_1^1`-completeness proofs found across refreshed `OpenAlex 7/7`, `OCv2 9/9`, `mathdiscoveries.org`, all 7 mandatory registries (**closing G2's `DataCite` timeout**), `GitHub`, `arXiv API`, local grep, and **2 newly PDFKit-scanned OA PDFs (`24` pp., closing G2's `EPTCS 277.3` residual plus Skrzypczak 2017)**.

---

## 1. Citation Graph Refresh

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex** | `W2604798101` (`10.4230/LIPIcs.STACS.2017.14`) `filter=cites:` | `200` | `cited_by_count=7`, **`7/7` returned** — identical set to G2 (`08:37Z`), zero new citers. |
| **Semantic Scholar** | `DOI:10.4230/LIPIcs.STACS.2017.14` | **`429`** | `Retry-After=None` — stopped cleanly (G2 already retrieved `6/6`). |
| **OpenCitations v2** | `doi:10.4230/LIPIcs.STACS.2017.14` | `200` | `n=9` (matches G2 `9/9`). |
| **Crossref** | `10.4230/LIPIcs.STACS.2017.14` | `404` | Unindexed LIPIcs DOI prefix. |

---

## 2. Independent Full-Text PDFKit Scans (2 PDFs, 24 Pages — Closes G2 `EPTCS 277.3` Residual!)

Regex: `(?i)(DBOCA|one-?counter|STACS\.2017\.14|Böhm|Bohm|Göller|Goller|Halfon|Hofman|equivalence|Pi_1\^1|Π11|Π 1 1|analytical\s+hierarchy)`.

1. **`arx_1809_03093.pdf`** (`13` pp., `171,728` B — Arno Pauly, *Parameterized Games and Parameterized Automata*, *GandALF 2018 / EPTCS* **277**:30–42, `10.4204/EPTCS.277.3`, **closes G2 unread residual**): `9` hits (p. 11 bib `[6]`, p. 12 Valiant–Paterson, p. 13 Borel-game tail equivalence `E` — zero DBOCA $\Pi_1^1$-completeness result). **Clean.**
2. **`arx_1708_09658.pdf`** (`11` pp., `147,804` B — Michał Skrzypczak, *Büchi VASS recognise $\omega$-languages that are $\Sigma^1_1$-complete*, 2017): `1` hit (p. 7 `one-counter` lemma for topological complexity of *recognized* languages — distinct from *equivalence* of deterministic DBOCAs). **Clean.**

*(Plus G2's `5/5` substantive citing OA PDFs = `149` pp. already scanned clean: `LMCS 18(1:3)2022`, `LIPIcs.CONCUR.2023.18`, `FI 8757`, `LIPIcs.CONCUR.2020.47`, `DMTCS 21(3:4)`.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,741` B, `534` URLs) | **`0` hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `STACS.2017.14`, `DBOCA`, `Büchi one-counter` | `rc=0` | `0` / `0` / `0`. |
| `lefttosolve.com` (`/api/search`) | `STACS.2017.14`, `buchi one-counter`, `dboca` | `200` | `246` (Green 14 etc.) / `229` (Büchi's problem / indexed word problem) / `0`. |
| `hexagonmath.org` (`/api/v1/works`) | `STACS.2017.14`, `DBOCA`, `one-counter Buchi` | `200` | `0` / `0` / `0`. |
| `zenodo.org` | `"STACS.2017.14"`, `"DBOCA"`, `"one-counter" "equivalence" "Pi_1^1"` | `200` | `0` / `0` / `19,035` (broad fuzzy count). |
| `api.figshare.com` (v2 POST) | `"STACS.2017.14"`, `"DBOCA" equivalence` | `200` | `5` / `5` (unrelated Figshare noise; same as G2). |
| **`api.datacite.org` (closes G2 timeout!)** | `"STACS.2017.14"`, `"DBOCA"`, `"On Büchi One-Counter Automata"` | `200` | **`0` / `0` / `1` (self `10.4230/lipics.stacs.2017.14`)**. |
| `HAL` (`api.archives-ouvertes.fr`) | `"STACS.2017.14"`, `"DBOCA"`, `"Büchi one-counter"` | `200` | `0` / `0` / `2` (`hal-03201477` & `hal-03187851`, both *The Effects of Bounding Syntactic Resources on Presburger LTL* 2007/2009 — verified via API abstract, unrelated). |
| `GitHub API` | `"STACS.2017.14"`, `"one-counter" "DBOCA"` | `200` | **`0` repos and `0` issues across both queries**. |
| `arXiv API` | `buchi_1c`, `stacs17_auth` | `200` | `0` / `0`. |
| `tools/novelty_grep.py` | `"STACS.2017.14" "DBOCA" "deterministic Büchi one-counter" "bohm-stacs2017"` | `rc=0` | `0` lines across `0/692` files (`0.10s`). |
| `search_web` | 2 queries (`EPTCS.277.3` Pauly, `"On Büchi One-Counter Automata"` full version / `Pi_1^1`) | OK | Clean; no full version or prior `Π_1^1`-completeness proof found. |

---

## 4. Disclosed Residuals

1. **`Semantic Scholar`:** HTTP `429` (`Retry-After=None`, stopped cleanly; G2 covered `6/6`). **`Crossref`:** HTTP `404` (LIPIcs prefix).
2. **Broad fuzzy registry tails:** `LTS` (`246`/`229`), `ZEN` (`19,035` unquoted/fuzzy fallback), `FIG` (`5`/`5` unrelated).
3. **Scope non-claim:** Problem 2 (`Univ(BOCN)` exact complexity) remains open.

---

## 5. Verdict

**`PASS` (Gate 3).** All 7/7 `OpenAlex` citers (`6/6` substantive + `EPTCS 277.3` Pauly) are now full-text PDFKit-scanned clean across G2 + G3, and G2's `DataCite` timeout is closed. Ready for `clerk` publication.
