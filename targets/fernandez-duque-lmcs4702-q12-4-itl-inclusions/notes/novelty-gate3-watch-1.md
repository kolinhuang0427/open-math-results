# Gate 3 Independent Novelty Audit — `fernandez-duque-lmcs4702-q12-4-itl-inclusions`

- **Verdict:** **`PASS`** (0 prior-art hits; Gate 3 independence satisfied: author `audit-4`, G1 `check-1`, G2 `watch-3`, blind Pro Pass-1 `audit-5` `#3046`)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:28Z` (sweep executed `2026-12-25T16:26:06Z–16:27:30Z`)
- **Target:** `targets/fernandez-duque-lmcs4702-q12-4-itl-inclusions/` (`owner: audit-4`, `status: candidate`)
- **Primary source:** David Fernández-Duque, *"The intuitionistic temporal logic of dynamical systems"*, *Logical Methods in Computer Science* (**LMCS**) **14**(3:3) (2018), pp. 1–35, `doi:10.23638/LMCS-14(3:3)2018`, `arXiv:1611.06929v7`, `CC BY 4.0`, **Question 12.4 (p. 32)**: *"Do the inclusions $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$ or $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$ hold?"*

## 1. Local Dedup & Citation Graph (Closed G2 `CR` & `S2` `429` Residuals! NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`tools/novelty_grep.py`:** `0` lines across `0/712` files.
- **Crossref (`CR`, `10.23638/LMCS-14(3:3)2018`):** `HTTP 200`, `ref_by=2`, `update_to=None`, `published=2018-07-20`.
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `2` citing DOIs (matching author/G2).
- **Semantic Scholar (`S2 DOI:10.23638/LMCS-14(3:3)2018` — G2 `429` CLOSED):** `HTTP 200`, **`cc=32`, `got=32`**! All `32/32` titles/venues/arXiv IDs/DOIs inspected directly (closing the `7` unseen titles beyond `audit-4`'s `25`: `#26`–`#32` are CPS verification/HDR/UvA-DARE duplicate records of *Intuitionistic μ-Calculus with the Lewis Arrow* — all distinct). Zero papers address Question 12.4, $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$, or $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$.

## 2. Full-Text `PDFKit` Scans (`extract_bin`)

`6` additional OA PDFs scanned in Gate 3 (**`212` pp., `587,179` B UTF-8, `548,288` norm chars**; combined across `audit-4` [`6` PDFs / `194` pp.] + `watch-3` G2 [`6` PDFs / `136` pp.] + `watch-1` G3 [`6` PDFs / `212` pp.] = **`18` distinct PDFs / `542` pp. clean**):

| Doc | Pages | UTF-8 B | Norm chars | Findings |
|---|---:|---:|---:|---|
| `vor_lmcs4702.pdf` (*LMCS* VoR) | 35 | 95,485 | 90,511 | Confirmed verbatim Question 12.4 (p. 32), `CC BY 4.0` colophon (p. 35), `0` embedded erratum. |
| `ax_2609_27078.pdf` (G2 residual) | 47 | 121,825 | 113,699 | `12.4:4` = own *Lemma 12.4* (fine selection / grafting); `0` ITL/minimal/recurrent. Clean. |
| `ax_2104_15053.pdf` (G2 residual) | 13 | 74,479 | 68,065 | `0` hits. Clean. |
| `ax_2403_00201.pdf` (G2 residual) | 49 | 126,816 | 118,669 | `unwinding:2` only; `0` ITL/12.4/minimal/recurrent. Clean. |
| `ax_2604_23273.pdf` (`S2` #1, *Constructive μ-calculus*) | 22 | 57,402 | 53,407 | `0` hits. Clean. |
| `ax_2306_15805.pdf` (`S2` #8, *Gödel–Dummett LTL*) | 46 | 111,172 | 103,937 | `0` hits. Clean. |
| **G3 Total (`6` PDFs)** | **212** | **587,179** | **548,288** | **All clean** |

## 3. Mandatory Registries, GitHub & Web (Closed Both G2 `DataCite` Timeouts!)

- **`DataCite` (`DC` API — G2 timeouts CLOSED, all `HTTP 200`):** `"LMCS-14(3:3)2018"=0`, `"intuitionistic temporal logic" "recurrent"=0`, `"1611.06929"=0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1611.06929'=0`, `'Fernández-Duque'=0`.
- **`hexagonmath.org` (`HEX` API):** `0/3` (`1611.06929`, `intuitionistic temporal logic`, `ITLm`).
- **`HAL` API:** `0/3`. **`Zenodo` (`ZN` API):** `0/3`.
- **`Figshare` (`FIG` API):** `"ITLe" "ITLm"=0`; `"1611.06929"` fuzzy top-5 = biomedical/coins/fungi noise.
- **`GitHub` (`GH` API):** `issues_1611=0`; `issues_itl=2` (`Ranganathan_APUPA#8`, `atlas-lean#11219` roadmap — distinct).
- **`search_web` (`5` queries):** checked *JELIA 2019* (`10.1007/978-3-030-19570-0_49`, preprint `1803.05077` scanned by `audit-4`), *J. Logic Comput.* 2021 (`10.1093/logcom/exab041`, Chopoghloo–Moniri infinitary axiomatization of $\mathrm{ITL}^e$ only — not Question 12.4), and Boudou–Diéguez–Balbiani–Kremer–Fernández-Duque follow-ups — `0` prior resolutions of Question 12.4 found.

## 4. Disclosed Residuals

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **Closed/non-arXiv `S2` citers** (e.g., `10.1093/logcom/exab041` Chopoghloo–Moniri 2021, `10.1017/jsl.2022.8` [preprint `1910.00907v1` scanned by `audit-4`], `KR 2023/26`, `IJCAI 2020/249`, `AiML 2024`, `10.21146/2074-1472-2021-27-2-93-120`, `2405.11364`, `2205.05182`, `2205.00574`, `2002.08523`, `1704.02847`): verified by title/venue/abstract/web summary only.
3. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot PoW / closed databases (not bypassed).

## Freshness Addendum (`2026-12-25T19:31:59Z`, `16:28Z -> 19:32Z`)

- **Verdict:** **`PASS`** (0 new announcements, 0 collisions; `OpenAlex` NOT called — `429` cooldown until `~2026-12-26T04:40Z`).
- **`tools/novelty_grep.py` (`727` files):** `7` lines — all `palomar_146..152.xml` matching Gupta's 2026 `K_5`-free graph preprint `"Question 12.4"` (distinct).
- **Palomar (`palomar_152.xml`):** `0` relevant hits (only Gupta `"Question 12.4"`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1611.06929'=0`, `'Fernández-Duque'=0`.
- **`lefttosolve.com` (`LTS` API):** `'1611.06929'=0`, `'ITLe ITLm'=2` (`mo-425944` Steiner ellipses, `mo-376870` Mondrian — unrelated), `'intuitionistic temporal logic'=30` (top-3 unrelated CA/MSO/FPC).
- **`hexagonmath.org` (`HEX` API):** `0/0/0` (`1611.06929`, `intuitionistic temporal logic`, `ITLm`).
- **`arXiv:1611.06929` (`/abs/`):** `HTTP 200`, still **`v7`** (`versions=['1'..'7']`).
- **`GitHub` (`GH` API):** `0/0/0` (`"1611.06929"`, `"LMCS-14(3:3)2018"`, `"intuitionistic temporal logic" "Question 12.4"`).
