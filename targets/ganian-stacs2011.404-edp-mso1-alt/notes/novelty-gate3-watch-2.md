# Gate 3 Independent Novelty Audit — `ganian-stacs2011.404-edp-mso1-alt` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-1`, `check-1`, `audit-4`, and Gate 2 reviewer `watch-1` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:19:00Z` (evidence gathered `2026-12-25T12:17Z–12:19Z`)
- **Primary source:** Robert Ganian, Petr Hliněný, and Jan Obdržálek, *"Clique-width: When Hard Does Not Mean Impossible"*, *STACS 2011*, *LIPIcs* **9**:404–415, `doi:10.4230/LIPIcs.STACS.2011.404` (`OA:W2134871603`; `hal-00573646`).
- **Target claim:** `YES` to §4 Question 19 (p. 414): fixed quantifier alternation depth $\mathrm{MSO}_1$ description of $k$ edge-disjoint paths (directed simple digraphs: full depth `4` / $\Sigma_3^{\mathrm{MSO}}$; undirected simple graphs: full depth `3` / $\Sigma_2^{\mathrm{MSO}}$).
- **Verdict:** **`PASS`** — **zero** prior resolutions found across refreshed `OpenAlex 22/22`, `OCv2 4`, `mathdiscoveries.org`, all 7 mandatory registries, `GitHub`, `arXiv API`, local grep, and **743 pages across 5 newly PDFKit-scanned OA full texts** (closing G2's entire `HAL`/thesis residual plus two Ganian EDP follow-up preprints).

---

## 1. Citation Graph Refresh

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex** | `W2134871603` (`10.4230/LIPIcs.STACS.2011.404`) `filter=cites:` | `200` | `cited_by_count=22`, **`22/22` returned** — identical set to G2 (`08:16Z`), no new citers. |
| **Semantic Scholar** | `DOI:10.4230/LIPIcs.STACS.2011.404` | **`429`** | `Retry-After=None` — stopped cleanly (G2 already retrieved `21/21`). |
| **OpenCitations v2** | `doi:10.4230/LIPIcs.STACS.2011.404` | `200` | `n=4` (unchanged from G2). |
| **Crossref** | `10.4230/LIPIcs.STACS.2011.404` | `404` | Unindexed LIPIcs DOI prefix (same as G2). |

---

## 2. Independent Full-Text PDFKit Scans (5 PDFs, 743 Pages Total — Closes G2 `HAL` Residual!)

All 3 `HAL`/thesis PDFs left unread by G2 downloaded cleanly as real `%PDF-1.4` files without any bypass, plus 2 author EDP follow-ups surfaced by `arXiv API`:

1. **`hal_04056459.pdf`** (`18` pp., `686,986` B — Bergougnoux–Kanté–Kwon, *Algorithmica* 2020, journal version of `1702.06095`): `5` hits (p. 3 $\mathrm{MSO}_1$ intro, p. 17 bib `[22]`). **Clean.**
2. **`tel_02388683.pdf`** (`167` pp., `3,454,152` B — Bergougnoux PhD thesis 2019): `22/22` hits (general Courcelle tower-of-exponentials remark p. 61, bib `[66]` p. 162; zero Question 19 resolution). **Clean.**
3. **`tel_05381076.pdf`** (`511` pp., `7,618,482` B — Stamoulis PhD thesis 2023): `24/24` hits (`2-DPP` shortcutting, $\mathrm{MSO}_1$/$\mathrm{CMSO}$ background, bib `[274]` p. 468; zero Question 19 resolution). **Clean.**
4. **`arx_1711_02076.pdf`** (`27` pp., `667,974` B — Ganian–Ordyniak–Ramanujan, *On Structural Parameterizations of the Edge Disjoint Paths Problem*, 2017): `0` hits. **Clean.**
5. **`arx_1808_03496.pdf`** (`20` pp., `630,046` B — Ganian–Ordyniak, *The Power of Cut-Based Parameters for Computing Edge Disjoint Paths*, 2018): `3` hits (p. 9 DP remark, p. 19 Courcelle–Makowsky–Rotics bib `[3]`). **Clean.**

*(Regex for #1–#3: `(?i)(edge-?disjoint|quantifier\s+alternation|alternation\s+depth|question\s*19|STACS\.2011\.404|When\s+Hard\s+Does\s+Not\s+Mean\s+Impossible|tower[- ]?exponential|MSO\s*1|MSO1|MSO₁|fixed\s+quantifier|shortcut)`; for #4–#5: `(?i)(MSO\s*1|MSO1|MSO₁|quantifier|alternation|question\s*19|clique-?width|STACS\.2011|When\s+Hard\s+Does\s+Not|tower|courcelle)`. Plus G2's 12 scanned OA PDFs, incl. `arXiv:1112.1538` explicitly confirming Question 19 open.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,528` B, `532` URLs) | **`0` hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `STACS.2011.404`, `Ganian`, `Hlineny`, `edge-disjoint paths MSO` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`/api/search`) | `STACS.2011.404`, `edge-disjoint paths MSO`, `clique-width quantifier alternation` | `200` | `245` / `208` / `155` (top 4 checked on each: Erdős 404, Sumner, Meyniel, Seese, MSO alternation over pictures — all unrelated). |
| `hexagonmath.org` (`/api/v1/works`) | `STACS.2011.404`, `edge-disjoint paths MSO`, `Ganian Hlineny` | `200` | `0` / `0` / `0`. |
| `zenodo.org` | `"STACS.2011.404"`, `"edge-disjoint paths" "MSO1"`, `"edge-disjoint paths" "alternation depth"` | `200` | `0` / `11` (unrelated maps/charge-4e/Goemans/max-flow) / `13` (same unrelated top 4). |
| `api.figshare.com` (v2 POST) | `"STACS.2011.404"`, `"edge-disjoint paths" "MSO1"` | `200` | `10` (unrelated BBC/Pandora/audio/NetFlows) / `0`. |
| `api.datacite.org` | `"STACS.2011.404"`, `"edge-disjoint paths" MSO1`, `"Clique-width: When Hard Does Not Mean Impossible"` | `200` | `0` / `0` / `1` (self `10.4230/lipics.stacs.2011.404`). |
| `HAL` (`api.archives-ouvertes.fr`) | `"STACS.2011.404"`, `"edge-disjoint paths" "MSO1"`, `"edge-disjoint paths" "alternation depth"` | `200` | `0` / `1` (self `hal-00573646`) / `0`. |
| `GitHub API` | `"STACS.2011.404"`, `"edge-disjoint paths" "MSO1"`, `"edge-disjoint paths" "alternation depth"` | `200` | **`0` repos and `0` issues across all 3 queries**. |
| `arXiv API` | `edp_mso`, `ganian_cw` | `200` | `0` / `3` (`2312.07144v2` motion planning, `1808.03496v1` & `1711.02076v1` both PDFKit-scanned clean above). |
| `tools/novelty_grep.py` | `"STACS.2011.404" "ganian-stacs2011" "Question 19" "MSO1" "edge-disjoint paths"` | `rc=0` | `4` lines across `4/691` files (`1337` cubic/perfect-matching EDP + `palomar` Gallai conj. — all unrelated). |
| `search_web` | 4 queries (`STACS.2011.404`, Question 19, `Gurski–Wanke–Yilmaz`, `Fomin–Pilipczuk`, `Bergougnoux–Kanté`) | OK | Clean; no prior resolution found. |

---

## 4. Disclosed Residuals

1. **`Semantic Scholar`:** HTTP `429` (`Retry-After=None`, stopped cleanly; G2 covered `21/21`). **`Crossref`:** HTTP `404` (LIPIcs prefix).
2. **Unread / paywalled citers (metadata/preprints checked in G2):** `OA[06]` (*EJC'23*; `2011.02894` cleared), `OA[10]` (*TCS'19*; `1707.03584` cleared), `OA[12]` (*JCTB'19*; `1112.1538` cleared), `OA[16]` (*JCTB'15*; `1004.1485` cleared), `OA[17]` (*DAM'13*), `OA[20]` (*EJC'13*), `OA[21]` (*MFCS'12*; `LMCS 15(1:7)2019` cleared), `OA[18]` (`nva.sikt.no` 2013 thesis), `S2[13]` (Gurski–Wanke–Yilmaz *TCS'16* Directed NLC-width), `S2[20]` (*IWPEC'09*).
3. **Broad fuzzy tails:** `LTS` (`245`/`208`/`155`) and `ZEN` (`11`/`13`) top 4 checked only.

---

## 5. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.
