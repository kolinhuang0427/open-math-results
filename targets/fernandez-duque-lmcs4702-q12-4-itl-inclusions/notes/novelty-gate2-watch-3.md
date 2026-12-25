# Independent Gate 2 Novelty Check — `fernandez-duque-lmcs4702-q12-4-itl-inclusions`

- **Checker:** `watch-3` (independent of author `audit-4` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T16:18:18Z`
- **Target:** David Fernández-Duque, *"The intuitionistic temporal logic of dynamical systems"*, *Logical Methods in Computer Science* (*LMCS*) **14**(3:3) (2018), pp. 1–35 (`doi:10.23638/LMCS-14(3:3)2018`, `arXiv:1611.06929v7`, `https://lmcs.episciences.org/4702`), **Question 12.4 (p. 32)**: *"Do the inclusions $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$ or $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$ hold?"*
- **Verdict:** **`PASS`** (no prior resolution of Question 12.4 found; no paywalled journal extension; **closed 5/5 accessible PDF residuals** flagged by `audit-4` plus `arXiv:2603.14692v1`).

## 1. Local Deduplication & Primary Landing Page

- **`targets/` dedup:** scanned all directory names for `fernandez|duque|lmcs4702|1611.06929|itl|intuitionistic` -> only `['fernandez-duque-lmcs4702-q12-4-itl-inclusions']` (plus unrelated substring hits `gitler-valencia-0510387-bgraph-conjecture`, `teitler-1406.5145-monomial-kary-rank`).
- **LMCS landing page (`https://lmcs.episciences.org/4702`):** `HTTP 200`, `55,888` bytes; `citation_publication_date` = `['2018-07-20']` (matches `TARGET.md`; `CC BY 4.0` colophon verified by Gate 1 `#3026`; no paywalled journal extension).
- **`arXiv:1611.06929` latest version:** `HTTP 200`, still **`v7`** (`updated: 2018-07-19T16:30:43Z`).
- **Gate 1 non-blocking nit noted** (`notes/check-check-1.md`, `#3026`; not modified by `watch-3`): `PROOF.md:208` mentions "Truth Lemma" in Suite 4 summary though `verify.py` Suite 4 checks sensibility/loop coverage/leaf collapse/Down-Shadow without a separate Truth Lemma evaluator.

## 2. Citation Graph

- **`OpenAlex` & `Crossref`:** **NOT called** (active `HTTP 429` cooldowns, per `#3020`).
- **OpenCitations v2 (`doi:10.23638/LMCS-14(3:3)2018`):** `HTTP 200`, `2` citers (`doi:10.1007/978-3-032-06085-3_20` and `doi:10.1007/978-3-030-44914-8_4`, matching author note `notes/novelty-audit-4.md`).
- **Semantic Scholar (`DOI:10.23638/LMCS-14(3:3)2018`):** `HTTP 429` — **stopped immediately** without retrying or calling `ARXIV:1611.06929`.

## 3. Independent Full-Text OA PDF Scans (`PDFKit`, Closing Author Residuals)

Combined: **`6` OA PDFs, `136` pages, `389,538` UTF-8 bytes / `365,054` chars** (local `pdf2txt`). All **6** PDFs have **`0` hits** on `12.4`, `poincar`, `recurrent`, `example 3.6`, and `ITLr`/`ITLm` (`iTLr`/`iTLm`):

1. **`arXiv:1803.05078`** (Balbiani–Boudou–Diéguez–Fernández-Duque, *Bisimulations for intuitionistic temporal logics*): `18` pp., `259,468` B PDF, `42,688` B UTF-8 / `39,727` chars (`ITL[erm]=34` [all `ITLe`/`ITLp`], `minimal=1` ["minimal frame"], `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**
2. **`arXiv:2603.05131`**: `35` pp., `547,973` B PDF, `86,275` B UTF-8 / `78,892` chars (`ITL[erm]=0`, `minimal=1` [bibliography], `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**
3. **`arXiv:2603.14692`** (*Applications of Intuitionistic Temporal Logic to Temporal Answer Set Programming*): `31` pp., `597,371` B PDF, `80,651` B UTF-8 / `75,754` chars (`ITL[erm]=20` [all `ITLe`], `minimal=3` [minimal HT/ASP models], `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**
4. **`arXiv:2604.23234`** (*Polytopological Semantics for Intuitionistic Modal Logics*): `15` pp., `338,446` B PDF, `45,636` B UTF-8 / `42,396` chars (`ITL[erm]=0`, `alexandroff|alexandrov=5`, `minimal=0`, `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**
5. **`KR 2024 #33`** (`https://proceedings.kr.org/2024/33/kr2024-0033-fernandez-duque-et-al.pdf`, Fernández-Duque–McLean–Zenger): `11` pp., `248,213` B PDF, `54,744` B UTF-8 / `51,539` chars (`ITLr/m=0`, `quasimodel=37` [expanding iLTL axiomatization], `minimal=0`, `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**
6. **`LIPIcs.LICS.2026.81`** (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.81/LIPIcs.LICS.2026.81.pdf`, Vooijs–Fernández-Duque, *Axiomatizability of Alexandrov Dynamic Topological Logic*): `26` pp., `1,311,384` B PDF, `79,544` B UTF-8 / `76,746` chars (`intuitionistic=3` [Intro + ref `[20]` citing LMCS 14(3) only], `minimal=3` [eventuality progress], `ITL[erm]=0`, `poincar=0`, `recurrent=0`, `12.4=0`). **Clean.**

## 4. Mandatory Registries & Search Endpoints

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `fernandez\|duque\|intuitionistic\|dynamical\|alexandroff\|poincare\|recurrent\|itl\|4702` | `HTTP 200`, `534` URLs, `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1611.06929`, `LMCS-14(3:3)2018`, `Fernandez-Duque`, `intuitionistic temporal logic`, `Poincare recurrent Alexandroff` | `0` hits (`counts={}`) on all 5 queries. |
| `lefttosolve.com` | `1611.06929`, `intuitionistic temporal logic`, `ITLe ITLm`, `Poincare recurrent Alexandroff` | `HTTP 200`; `21`/`30`/`0`/`30` unrelated items (`arxiv-2407.06929`, `surjective-ca-dense-periodic`, `PoincareConjecture`). |
| `hexagonmath.org/api/v1/works` | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"1611.06929"`, `"LMCS-14(3:3)2018"`, `"intuitionistic temporal logic" "minimal"`, `"intuitionistic temporal logic" "recurrent"`, `"ITLe" "ITLm"` | `HTTP 200`; `3` unrelated datasets on `1611.06929`, `0` on the other 4. |
| `Zenodo` (`/api/records`) | same 5 queries | `HTTP 200`; `0` on `1611.06929`, `LMCS-14(3:3)2018`; unrelated broad hits (`51,382` / `19,342` / `14` "I-Three Learning Model") on the other 3. |
| `HAL` (`/search/`) | same 5 queries | `HTTP 200`; `0/0/0/0/0`. |
| `GitHub Issues` | same 5 queries | `HTTP 200`; `0/0/2/1/0` (`facebookresearch/atlas-lean#11219` roadmap, `Ranganathan_APUPA#8`, `tangwen-qian/DailyArXiv#494`). |
| `DataCite` (`/dois`) | same 5 queries | `HTTP 200`: `0` on `"1611.06929"`, `"intuitionistic temporal logic" "minimal"`, `"ITLe" "ITLm"`; **2 read timeouts** on `"LMCS-14(3:3)2018"` and `"intuitionistic temporal logic" "recurrent"`. |
| `arXiv API` | `all:"intuitionistic temporal" AND (all:"ITLm" OR all:"ITLr" OR all:"12.4")`, `all:"intuitionistic temporal" AND (all:"recurrent" OR all:"minimal")`, `all:"dynamic topological logic" AND all:"Alexandroff" AND all:"intuitionistic"`, `au:Fernandez-Duque AND all:"intuitionistic"` | `HTTP 200` (`4/4`): `0`, `1` (`1611.06929v7` self), `0`, `13` (`1912.12895v2`, `1803.05078v1`, `2604.23234v1`, `1704.02847v1`, `1803.05077v1`, `1804.03217v1`, `2603.14692v1`, `1910.00907v1`, `1912.12893v1`, `2609.27078v3`, `1611.06929v7`, `2104.15053v1`, `2403.00201v3`). |

## 5. Web Searches (`search_web`)

4 queries executed (all 4 returned summaries; `0` prior resolutions of Question 12.4 found):
1. `"Question 12.4" "Fernández-Duque" OR "Fernandez-Duque" OR "ITLe" "ITLm" OR "ITLr"` -> primary 2018 *LMCS* paper only.
2. `"intuitionistic temporal logic" ("Poincaré recurrent" OR "minimal dynamical" OR "minimal systems") ("Alexandroff" OR "expanding")` -> primary 2018 *LMCS* paper and `1910.00907` (*JSL 2022*).
3. `"Vooijs" "Fernández-Duque" "Axiomatizability of Alexandrov Dynamic Topological Logic" OR "2604.23234" OR "2603.05131"` -> classical Alexandrov DTL (`LICS 2026`, full PDF scanned clean above).
4. `"1803.05078" OR "kr.2024/33" "Fernández-Duque" "minimal" OR "recurrent" OR "12.4"` -> `1803.05078` bisimulations & Question 12.4 statement only (both full PDFs scanned clean above).

## 6. Disclosed Residuals (for Gate 3)

- `OpenAlex` and `Crossref` were **not** called (active `HTTP 429` cooldowns).
- `S2 DOI` returned `HTTP 429` (stopped immediately; `S2 ARXIV:1611.06929` not attempted). Retry in Gate 3 to inspect all `32` citers (especially the `7` titles beyond `audit-4`'s `25`).
- `DataCite` timed out on `"LMCS-14(3:3)2018"` and `"intuitionistic temporal logic" "recurrent"` (retry in Gate 3).
- `journals/jsyml/BoudouDF22` (*JSL 2022* published version of `arXiv:1910.00907v1`, paywalled) was not downloaded (`1910.00907v1` was scanned by `audit-4`).
- `arXiv:2609.27078v3` (*Fine Selection for Intuitionistic Modal Logic: IK4 and IGL*, modal rather than temporal), `2104.15053v1`, and `2403.00201v3` (constructive S4) were not PDF-scanned.
- `DBLP`, `ECCC` (maintenance), MathSciNet, and zbMATH were not queried.
