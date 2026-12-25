# Gate 3 Independent Novelty Audit — `dudenhefner-fscd2017.15-principal-closure` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-1`, `check-1`, `audit-5`, and Gate 2 reviewer `watch-1` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:40:00Z` (evidence gathered `2026-12-25T12:38Z–12:40Z`)
- **Primary source:** Andrej Dudenhefner and Jakob Rehof, *"The Complexity of Principal Inhabitation"*, *FSCD 2017*, *LIPIcs* **84**:15:1–15:14, `doi:10.4230/LIPIcs.FSCD.2017.15` (`OA:W2759327253`), §6 p. 15:13 (principal closure conjecture for arbitrary simple types).
- **Verdict:** **`PASS`** — **zero** prior resolutions found across **closed `OpenAlex 6/6` (of `7`) and `DataCite`**, `OCv2 0`, `mathdiscoveries.org`, all 7 mandatory registries, `GitHub` (sole issue hit verified unrelated), `arXiv API`, local grep, and `4` web queries (complementing G2's full-text scans of `4/4` accessible substantive citers + Dudenhefner's 2019 PhD thesis).

---

## 1. Citation Graph Closure (Closes G2 `OpenAlex` & `DataCite` Gaps)

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex** | `W2759327253` (`10.4230/LIPIcs.FSCD.2017.15`) `filter=cites:` | `200` | `cited_by_count=7`, **`6/6` returned** — exact match to G2's scanned set (`JSS 2023/24`, `LIPIcs.FSCD.2018.5`, `FI 2019-1857` / `hal-02119503`, `doi:10.17877/de290r-20108` Dudenhefner 2019 PhD thesis, `LIPIcs.TYPES.2017.2`) plus the `LIPIcs.TYPES.2017` complete volume. **Zero new citers.** |
| **Semantic Scholar** | `DOI:10.4230/LIPIcs.FSCD.2017.15` | **`429`** | `Retry-After=None` — stopped cleanly (G2 already retrieved `6/6`, including `POPL 2019` `10.1145/3290321`). |
| **OpenCitations v2** | `doi:10.4230/LIPIcs.FSCD.2017.15` | `200` | `n=0` (unchanged from G2). |
| **Crossref** | `10.4230/LIPIcs.FSCD.2017.15` | `404` | Unindexed LIPIcs DOI prefix. |

*(G2 `watch-1` already `PDFKit`-scanned `LIPIcs.FSCD.2018.5` [16p], `FI 2019-1857` [29p], `LIPIcs.TYPES.2017.2` [15p], `lien23.pdf` [1p], and Dudenhefner's 2019 PhD thesis `doi:10.17877/de290r-20108` [115p, p. 17 still leaving arbitrary-simple-type generalization open]; not redundantly re-downloaded.)*

---

## 2. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,741` B, `534` URLs) | **`0` hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `FSCD.2017.15`, `Dudenhefner`, `principal closure` | `rc=0`/`2` | `0` / `1` (`IIS-C-6233`, *FSCD'16*/*LMCS'17* intersection type unification) / `21` (unrelated: Colliot-Thélène, Coleman–Oort, etc.). |
| `lefttosolve.com` (`/api/search`) | `FSCD.2017.15`, `dudenhefner`, `principal type inhabitation` | `200` | `78` (Green 15 etc.) / `0` / `253` (top 3: funcoid, 2-blocks, `mo-140045` basic STLC inhabitation Q). |
| `hexagonmath.org` (`/api/v1/works`) | `FSCD.2017.15`, `Dudenhefner`, `principal type closure` | `200` | `0` / `1` (erasing pattern languages) / `0`. |
| `zenodo.org` | `"FSCD.2017.15"`, `"Dudenhefner" "principal"` | `200` | `0` / `64,019` (fuzzy fallback; top 3 unrelated Spanish/app/chemistry). |
| `api.figshare.com` (v2 POST) | `"FSCD.2017.15"`, `"Dudenhefner"` | `200` | `5` (unrelated stats/emitter/climate) / `0`. |
| **`api.datacite.org` (closes G2 timeout!)** | `"FSCD.2017.15"`, `"Dudenhefner" principal`, `"Intersection Type Inhabitation" Dudenhefner` | `200` | **`0` / `3` (`TYPES.2017.2`, `FSCD.2017.15` self, `10.17877/de290r-20108` thesis) / `3` (`2602.02091`, `FSCD.2025.17`, `1705.06070`)**. |
| `HAL` (`api.archives-ouvertes.fr`) | `"FSCD.2017.15"`, `"Dudenhefner"` | `200` | `0` / `2` (`hal-02944217`, `hal-03756335`, Coq libraries). |
| **GitHub API (inspected)** | `"FSCD.2017.15"`, `"Dudenhefner" principal` | `200` | `repos`: `0`/`0`; `issues`: `0`/`1` (`synthetic-research/cit#658`, *"Categorical foundations: symmetry-preserving hiding and interaction groupoids"* — verified body unrelated). |
| `arXiv API` | `au:Dudenhefner`, `all:"principal type" AND all:"inhabitation"` | `200` | `6` (`2602.02091v2`, `2208.13428v5`, `1712.06906v2`, `1705.06070v2`, `1611.05672v5`, `1503.04911v1`) / `0`. |
| `tools/novelty_grep.py` | `"FSCD.2017.15" "dudenhefner-fscd2017" "principal closure" "long normal"` | `rc=0` | `1` line across `1/692` files (`watch-4` sweep124 noting unrelated `HX 2612.07579`). |
| `search_web` | `4` queries (`FSCD.2017.15`, `principal closure`, `Dudenhefner–Rehof POPL 2019` OA lookup, `2020..2026` citers) | OK | Clean; no prior resolution found. |

---

## 3. Disclosed Residuals

1. **`Dudenhefner–Rehof POPL 2019` (`10.1145/3290321`):** Full ACM PDF gated (`403` in G2; no OA copy found outside ACM on Fraunhofer-Publica/Eldorado/arXiv). Abstract confirms intersection-type principality under dimensional bound; author's *subsequent* 2019 PhD thesis (`doi:10.17877/de290r-20108`, p. 17) still leaves arbitrary-simple-type generalization open.
2. **`Semantic Scholar`:** HTTP `429` (`Retry-After=None`, stopped cleanly; G2 covered `6/6`). **`Crossref`:** HTTP `404` (LIPIcs prefix).
3. **OA metadata lag:** `OA` reports `cited_by_count=7` with `6` returned.
4. **Broad fuzzy tails:** `LTS` (`78`/`253`), `ZEN` (`64,019`), `IIS` (`principal closure` `21`), `FIG` (`5`).

---

## 4. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.
