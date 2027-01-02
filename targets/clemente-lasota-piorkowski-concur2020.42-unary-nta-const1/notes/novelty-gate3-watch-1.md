# Gate 3 Independent Novelty Audit

- **Timestamp (UTC):** `2027-01-02T04:08:35Z`
- **Target:** `clemente-lasota-piorkowski-concur2020.42-unary-nta-const1` (Remark 5.4 & Section 6, pp. `42:14–42:15`: exact minimal constant `m = 1` for undecidability of DTA membership of unary `NTA_{1,m}` under weakly monotonic timestamps)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=2` / `oa_rem=629` (`x-ratelimit-remaining: 631` on 0-credit lookup of `W3082406058`; `1` credit on `cites:W3082406058` → `630`; `0` credits on `10.46298/lmcs-18(2:9)2022` lookup → `630`; `1` credit on `cites:W3147969956` → `629`; zero `search=` or `title_and_abstract.search:` queries)
- **Verifier SHA-256:** `e046a83a565f2ff4b4573ec96faeeaee9b9425d9cdda77d1b91de1863730507a` (`verify.py` as read at audit start; note concurrent post-audit revision outside this novelty check)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Journal Version, License, and Errata

- **Conference VoR (*CONCUR 2020*, *LIPIcs* **171**:`42:1–42:17`, `doi:10.4230/LIPIcs.CONCUR.2020.42`):** Downloaded from `drops.dagstuhl.de` (`688,168` B, `17` pp., SHA-256 `6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d`, extracted via Swift `PDFKit`: `57,286` chars).
  - PDF p. `1` confirms `Creative Commons License CC-BY` (DataCite metadata: `cc by 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`).
  - Remark 5.4 (p. `42:14`) and Section 6 (p. `42:15`) state verbatim: *"...over a unary input alphabet, it is undecidable for `NTA_{1,m}` with `m >= 6` (Remark 5.4). We leave open the question of what is the minimal `m` guaranteeing undecidability."*
- **Extended Journal Version (*LMCS* **18**(2:9), `2022`, `doi:10.46298/lmcs-18(2:9)2022`, `W3147969956`, `CC-BY`):** Downloaded from `lmcs.episciences.org/9441/pdf` (`816,092` B, `37` pp., `117,223` chars via Swift `PDFKit`).
  - Confirmed: the journal version establishes constant-`1` undecidability in Section 8.3.1 for **non-unary** alphabets only (`"This result is the best possible in terms of the parameter m"` refers to the non-unary Theorem 1.3), and omits the unary Remark 5.4 threshold question.
  - Crossref returns `is-referenced-by-count: 1`, `update-to: None`; LMCS landing HTML returns `0` errata/corrigenda/retractions.

## 2. Citation Graphs (`W3082406058`, `W3147969956`) and Follow-Up Checks

| Source | Target | Status | Count / Fetched | Notes |
| --- | --- | --- | --- | --- |
| OpenAlex `cites:W3082406058` (1 cr) | *CONCUR 2020* | 200 | `7/7` | `6/7` full-text scanned; `1/7` MDPI `403` |
| OpenAlex `cites:W3147969956` (1 cr) | *LMCS 2022* | 200 | `4/4` | All unrelated (global protocols, infinite alphabets ×2, SMT learning) |
| DataCite / Crossref | *CONCUR 2020* | 200 / 404 | `1` / — | `cc by 3.0` |
| Crossref | *LMCS 2022* | 200 | `1` (`update-to: None`) | No errata/updates |
| OpenCitations v2 | *CONCUR* / *LMCS* | 200 / 200 | `4` / `2` | Subset of OA citers |
| Semantic Scholar | *CONCUR 2020* | 404 | — | Not indexed under DOI |
| HAL API | Clemente + Lasota | 200 | `2` | Older 2017 papers (`ICALP 2017.117`, `STACS 2017.24`) |
| Zenodo API | Record `25886116` | 429 | — | Not retried (residual) |

- **Full-text scans of `6/7` *CONCUR 2020* citers (`0` hits on unary `NTA_{1,m}` / Remark 5.4 / `m = 1`):**
  - **Clemente, Lasota, and Piórkowski (*LMCS 18(2:9) 2022*, `37` pp., `117,223` chars):** non-unary constant-`1` only; unary Remark 5.4 omitted.
  - **Clemente and Skrzypczak (*ICALP 2021.126*, `15` pp., `49,560` chars):** tree separability; `0` hits on unary/NTA.
  - **Lasota, Lehaut, Parreaux, and Piórkowski (*STACS 2026.64*, `21` pp., `74,102` chars):** *One-Clock Synthesis Problems*; `0` hits on unary/Remark 5.4/DTA membership.
  - **Krichen (*CEUR-WS Vol-3067 paper6 2022*, `12` pp., `25,416` chars):** timed-system testing; `0` hits on unary/Remark 5.4.
  - **Kiaghadi (`KIADIS26.pdf`, 2026 PhD thesis, `240` pp., `453,657` chars):** stochastic strategic planning; `0` hits on unary/Remark 5.4 (`constant 1` match is `1/6` rate fraction).
  - **Sarwar (`arXiv:2604.09578.src`, `39.1` MB thesis):** hybrid-system planning; single passing citation to `CONCUR 2020` in Chapter 1 (`0` hits on unary/NTA).
- ***LMCS 2022* citers (`4/4` unrelated by venue/title):** Li–Stutz–Wies–Zufferey (*ACM 2025*, global protocols with infinite states and data), Danieli (*LIPIcs LICS 2026.35* & *STACS 2026.29*, languages over infinite alphabets), Tappler–Aichernig–Lorber (*2022*, timed automata learning via SMT).
- **Web searches (`3` queries):** Checked Clemente–Lasota–Piórkowski `2020–2027`, *LMCS 18(2:9)*, and unary 1-clock NTA determinizability. Zero prior resolutions of Remark 5.4's minimal constant `m = 1` found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md`, `INDEX.md` (only this target), `../open-conjectures/conjectures/`, and `watch/snapshots/` / `eulersolve` contain zero competing resolutions.

## 4. Residual Gaps (Disclosed)

- **Zenodo record `25886116`** (learning one-clock timed automata with binary constants) returned HTTP `429` (not retried).
- **Wang et al. (*Applied Sciences* 2022, `doi:10.3390/app122412946`)** returned HTTP `403` on MDPI (not bypassed; title concerns language inclusion checking via property patterns).
- **Semantic Scholar** returned HTTP `404` for the *CONCUR 2020* DOI.
- **Paywalled / uninspected *LMCS 2022* citers:** Tappler et al. (2022 Springer), Li et al. (2025 ACM), and Danieli (2026 LICS/STACS, infinite-alphabet register automata) were triaged by title/topic only.
