# Gate 3 Independent Novelty and Pre-Promotion Check: `berger-icdt2019.19-additive-fo`

- **Checked (UTC):** `2027-01-02T00:41:00Z`
- **Verdict:** **`G3_PASS`** (fresh independent Gate 3 check; closes all Gate 2 unread-PDF and Dagstuhl residuals; zero competing resolutions, journal extensions, errata, or duplicates found for Section 7 Item 2 on `ExpTime` complexity of bounded-arity guarded-fragment additivity)
- **Target:** `targets/berger-icdt2019.19-additive-fo/`
- **Source:** Gerald Berger, Martin Otto, Andreas Pieris, Dimitri Surinx, and Jan Van den Bussche, *"Additive First-Order Queries"*, *22nd International Conference on Database Theory (ICDT 2019)*, *LIPIcs* Vol. **127**, Article **19**, pp. 19:1–19:14, `2019-03-19` (`doi:10.4230/LIPIcs.ICDT.2019.19`)
- **OpenAlex credits:** `1` billed query (`filter=cites:W3124350200&include_xpac=true&per-page=200`); `x-ratelimit-remaining: 692` (down from `693` after `0`-credit single-DOI lookup)

## 1. Artifact, Bare Dagstuhl VoR, License & Local Dedup

- **`verify.py` SHA-256:** `72e468b4193ace622cdcebb7c117b0cfed41da7eb3e9d7131308e4c84122aec1` (prefix `72e468b4`, exact match to `TARGET.md` and Pass-2 blind audit).
- **Bare Dagstuhl VoR PDF (closes Gate 2 SSL-timeout residual):** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol127-icdt2019/LIPIcs.ICDT.2019.19/LIPIcs.ICDT.2019.19.pdf` (`HTTP 200`, `509,604` B, `14` pp., `44,057` chars, SHA-256 `1a6028ec304a8574ee363cbf71d9611d9cb95d55b0fb4ef18c40a63fb1e65426` — exact match to `TARGET.md`).
- **Authors verified on VoR p. 19:1:** Gerald Berger, Martin Otto, Andreas Pieris, Dimitri Surinx, and Jan Van den Bussche.
- **License:** VoR p. 19:1 footer states `under Creative Commons License CC-BY`; DataCite specifies `Creative Commons Attribution 3.0 Unported license` (`cc by 3.0`).
- **Errata / retractions:** Dagstuhl landing page (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICDT.2019.19`, `HTTP 200`) has `0` errata, corrigenda, retraction, or withdrawal notices; OpenAlex `is_retracted: False`.
- **Verbatim VoR check:** Section 7 (*Conclusion*), Item 2 (p. 19:13) confirmed word-for-word (*"We conjecture that additivity for GF formulas of bounded arity is actually in ExpTime, and plan to investigate this in the near future."*).
- **Local dedup:** `RESULTS.md` (`0`), `targets/*/TARGET.md` (`0` collisions; `pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness` is unrelated and matched only the generic substring `disjunctive guarded`), `../open-conjectures` (`0`), `watch/snapshots/*.md` (`0`), `hexagonmath/works.json` (`0`; `2612.12911` and `2612.06592` are unrelated Mahler/min-sum papers), `eulersolve.org` (`0` hits in snapshot; currently serves Project Euler solutions).

## 2. Citation Graph & Full-Text OA PDF Scans (Closing Gate 2 Residuals)

| Source | Count / Status | Notes |
| --- | --- | --- |
| OpenAlex (`W3124350200`) | `2/2` (`1` billed cr, `rem=692`) | `0` new citers vs Gate 2 |
| DataCite (`10.4230/LIPIcs.ICDT.2019.19`) | `citationCount: 0` | `cc by 3.0`, `publicationYear: 2019` |
| Crossref / Semantic Scholar | `404` / `404` | Expected for DataCite-registered LIPIcs DOI |
| OpenCitations v2 | `0` | `[]` |
| HAL API | `0` | `"additive" AND "guarded fragment"` |
| Zenodo API | `19,704` (broad keyword noise) | Top `12` returned are additive-manufacturing/unrelated |

### Full-Text PDFs Extracted via Swift PDFKit (`253` pp., `634,915` chars across `2/2` citers)

1. **Gerald Berger (`2019` TU Wien PhD thesis, `doi:10.34726/hss.2019.67802`, `2,164,912` B, `236` pp., `581,742` chars — closes Gate 2 `ObjStm` body-text residual):** Full body text extracted and scanned. `additive` appears **1** time (solely in the publication list citing *ICDT 2019*); `surinx` appears **1** time (same entry); `additivity`, `disjunctive guard`, `connected formula`, `icdt 2019`, and `domain-disjoint` all appear **`0`** times.
2. **Bogaerts, ten Cate, McLean, and Van den Bussche, *LMCS* **20**(3:20)`2024` (`doi:10.46298/lmcs-20(3:20)2024`, `2,823,244` B, `17` pp., `53,173` chars — closes Gate 2 `zlib`-only residual):** Full text extracted and scanned. `additive`, `berger`, and `icdt` appear solely in the bibliography entry; `disjunctive`, `guarded fragment`, `exptime`, `conjecture`, and `connected formula` all appear **`0`** times.

## 3. arXiv API & Web Searches (`2019–2027`)

- **arXiv API (`tools/arxiv_fetch.py query`, zero direct `arxiv.org` HTTP):**
  - `all:"additive" AND all:"guarded fragment"`: **`4/4` full abstracts inspected** (closes Gate 2 truncation residual) — `2007.01610v2` (logical separability under ontologies), `1911.03679v2` (resolution decision procedures for GF), `1904.06919v1` (model comparison games for Horn DLs), `1904.04572v2` (one-dimensional guarded fragments) — all disjoint from GF additivity.
  - `au:Pieris AND all:"additive"`: `1` (`1912.12442v1`, unrelated); `au:Surinx`: `4` (`2210.00240v6`, `2209.06448v1`, `1808.08822v2`, `1401.8201v2`, all unrelated); `au:"Van den Bussche" AND all:"additive"`: `4` (unrelated); `au:"Martin Otto" AND all:"additive"`: `4` (`1203.0077v1` *GNFO* 2012 + 3 physics false hits); `au:Sallinger AND all:"additive"`: `1` (unrelated); `all:"additive" AND all:"guarded"`: `263` total (top `25` recent titles screened, unrelated).
- **Web searches (6 queries, `2019–2027`):** Checked `"additivity" "guarded fragment" "ExpTime"`, *ICDT 2019* journal extensions, Dimitri Surinx (2017 UHasselt thesis predates *ICDT 2019*), Gerald Berger (2019 TU Wien thesis), Martin Otto, Andreas Pieris, and Jan Van den Bussche. Zero journal extensions or prior resolutions surfaced.

## 4. Honest Residuals

- **Zenodo API:** Returned broad additive-manufacturing noise (`19,704` total; top `12` inspected, all unrelated).
- **arXiv broad query tail:** `all:"additive" AND all:"guarded"` returned `263` hits (top `25` inspected; exact phrase query `all:"additive" AND all:"guarded fragment"` inspected `4/4` in full).
- **Crossref / Semantic Scholar:** Both return `HTTP 404` on the DataCite-registered LIPIcs DOI.
- **DBLP / non-citing literature:** DBLP skipped (known Anubis bot gate); non-citing database-theory/logic literature outside indexed sources cannot be exhaustively ruled out.
