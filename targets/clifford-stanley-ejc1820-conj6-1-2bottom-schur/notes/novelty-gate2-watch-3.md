# Independent Gate 2 Novelty Check — `clifford-stanley-ejc1820-conj6-1-2bottom-schur`

- **Checker:** `watch-3` (independent of author `scout-2` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T20:38:03Z`
- **Target:** Peter Clifford and Richard P. Stanley, *"Bottom Schur Functions"*, *E-JC* **11** (2004), `#R67`, 16 pp. (`doi:10.37236/1820`, `arXiv:math/0311382v2`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r67`), **Conjecture 6.1 (p. 12)** (basis for 2-bottom Schur functions).
- **Verdict:** **`PASS`** (no prior complete proof of Conjecture 6.1 found — **important partial prior-art / near-miss catch:** **Raju Krishnamoorthy (2006 MIT SPUR), *"2-Bottom Schur Functions"***, proved the **spanning** half only while explicitly leaving **linear independence** open! Suggest citing Krishnamoorthy (2006) in `PROOF.md`/`TARGET.md` for Lemmas 1–2's spanning result).

## 1. Local Deduplication, Landing Page & Preprint Version

- **`targets/` dedup:** `['clifford-stanley-ejc1820-conj6-1-2bottom-schur', 'dobson-2611.13347-ising-clifford', 'stanley-1305.6083-flawless', 'zcc08-0712.2084-c3-6qubit-semiclifford']` (0 duplicates).
- **`Palomar` (`palomar_153.xml`):** `0` hits.
- **`E-JC v11i1r67` HTML landing page:** `HTTP 200`, `18,272` B, `citation_date: ['2004/09/24']`, `errat: False`.
- **`arXiv:math/0311382` HTML abs page:** `HTTP 200`, `38,370` B, still **`v2`** (`['[v1]', '[v2]']`).

## 2. Citation Graph

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`Zenodo` API:** **NOT called** (`HTTP 403` disclosed by `scout-2`; covered via `DataCite`).
- **`Crossref` (`10.37236/1820`):** `HTTP 200`, `refs_in=1, update_to=None`.
- **`OpenCitations v2` (`HTTP 200` on all 3 DOIs):**
  - `10.37236/1820`: `1` (`doi:10.2140/pjm.2010.244.211`, Chen–Dou–Tang–Yang 2010).
  - `10.48550/arXiv.math/0311382`: `0` (`[]`).
  - `10.2140/pjm.2010.244.211` (hop-2): `0` (`[]`).
- **`Semantic Scholar DOI` (`DOI:10.37236/1820`, `HTTP 200`, `3/3` records):**
  1. `2026` Prajit Chennupati, `arXiv:2612.13767` (*Dyck Paths in the Nullspace...* $\ker(R_n - D_n)$) — **independently `PDFKit`-scanned clean (§3).**
  2. `2008/2010` Chen–Dou–Tang–Yang, `arXiv:0805.2782` (`10.2140/PJM.2010.244.211`) — **independently `PDFKit`-scanned clean (§3).**
  3. `2009` Duplicate record (`CorpusId:73627912`) of #2.

## 3. Independent Full-Text OA PDF Scans (`PDFKit`)

Combined: **`2` OA PDFs, `38` pages, `81,673` UTF-8 bytes / `76,900` chars** (local `pdf2txt`):

1. **`arXiv:2612.13767` (Chennupati, Dec. 2026):** `13` pp., `380,710` B PDF, `30,622` B UTF-8 / `28,526` chars (`2-bottom=0`, `j-bottom=0`, `spur=0`, `6.1=1` [own Section 6.1 *Invariant coordinates*], `bottom schur=2` [Intro + ref `[2]`]). **Clean.**
2. **`arXiv:0805.2782` (Chen–Dou–Tang–Yang, 2008/2010):** `25` pp., `221,721` B PDF, `51,051` B UTF-8 / `48,374` chars (`2-bottom=0`, `j-bottom=0`, `spur=0`, `6.1=0`, `bottom schur=2` [background def + ref `[3]`]). **Clean.**

## 4. Mandatory Registries & Partial Prior-Art Discovery

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `bottom.?schur\|clifford\|stanley\|schur\|1820\|0311382` | `HTTP 200`, `538` URLs; `3` unrelated `schur` slugs (`schur-mixed-unitary-rank-*`, `stable-schur`). |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `10.37236/1820`, `0311382`, `2-bottom Schur`, `bottom Schur`, `Clifford Stanley` | `0` hits on 3 identity queries; `1` unrelated Lascoux-series report (`fd27a779e9e9`) on the 2 Schur queries. |
| `lefttosolve.com` | `0311382`, `2-bottom Schur`, `bottom Schur functions` | `HTTP 200`; `0`, `3` (`mo-325899`, `mo-221176`, `mo-279072`), `1` (`mo-325899` — verified separate p. 16 $\ker(R - D)$ non-conjecture!). |
| `hexagonmath.org/api/v1/works` | same 3 queries | `HTTP 200`; `0/0/0`. |
| `Figshare` (`POST`) | `"10.37236/1820"`, `"0311382"`, `"2-bottom Schur"`, `"bottom Schur"`, `"Clifford" "Stanley" "basis"` | `HTTP 200`; `3` unrelated datasets on DOI, `0/0/0/0` on the other 4. |
| `HAL` (`/search/`) | same 5 queries | `HTTP 200`; `0`, `122` (numeric substring noise), `0/0/0`. |
| `GitHub Issues` | same 5 queries | `HTTP 200`; `0`, `83` (numeric noise), `4` (all 4 inspected: `mo-444387`, Fibonacci, `GL_2(F_q)`, `RealRooted#1872` — unrelated), `59` (broad unrelated), `25` (unrelated). |
| `DataCite` (`/dois`) | same 5 queries | `HTTP 200` (`5/5`): `0`, `1` (GBIF occurrence noise), `0`, `1` (`math/0311382` self), **`4/4` inspected** (`zenodo.21463000`/`21708812` $O(4)$ Schur, `arXiv:2612.13767` $\ker(R-D)$, `math/0311382` self). |
| `arXiv API` | `all:"bottom Schur"`, `all:"2-bottom" AND all:"Schur"` | `HTTP 200`: `1` (`math/0311382v2` self), `0`. |

## 5. Web Searches (`search_web`, `8` queries — all OK)

1. `"2-bottom Schur" OR "j-bottom Schur" OR ("bottom Schur" "Conjecture 6.1")` -> **SURFACED MIT SPUR 2006 project!**
2. `site:mit.edu "bottom Schur" OR "2-bottom" "SPUR"` & `site:mit.edu "Conjecture 6.1" "bottom Schur" ...` & `"Andriana Lopez" ...` & `"Raju Krishnamoorthy" "2-bottom" ...` -> verified **Raju Krishnamoorthy (2006 MIT SPUR, *"2-Bottom Schur Functions"*)** *(note: Andriana Lopez was a different student in the same 2006 SPUR booklet)* proved **spanning** only for $\{s^2_\nu : \operatorname{rank}(\nu) + 1 \ge \ell(\nu)\}$ and explicitly left **linear independence** OPEN! No follow-up proof of linear independence found.
3. `"Bottom Schur Functions" "Clifford" "Stanley" ...`, `site:symmetricfunctions.com "bottom Schur" ...`, `"2612.13767" ...`, `"mo-325899" ...` -> confirmed only Clifford–Stanley 2004, `symmetricfunctions.com` (1-bottom basis), and `2612.13767` / `mo-325899` ($\ker(R - D)$).

## 6. Disclosed Residuals (for Gate 3)

- **MIT SPUR 2006 (`Raju Krishnamoorthy`, *"2-Bottom Schur Functions"*):** partial prior art (**spanning only**; linear independence left open) — Gate 3 should fetch/inspect the actual 2006 MIT SPUR PDF/paper if directly linked to confirm zero hidden linear-independence proof, and recommend citation in `TARGET.md`/`PROOF.md`.
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `Zenodo` REST API skipped (`403`, covered via `DataCite`).
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
