# Gate 3 Independent Novelty Audit

- **Timestamp (UTC):** `2027-01-02T04:03:04Z`
- **Target:** `nakazawa-katsumata-eptcs2012-lambda-mu-models` (Section 6.2, p. `46`, non-extensional stream models with `[S -> D] <| D` and `Phi_0 o Psi_0 = id`)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=631` (`x-ratelimit-remaining: 632` on 0-credit lookup of `W2014711364`; `1` credit on `filter=cites:W2014711364&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Verifier SHA-256:** `bb8a134316799493a0fb5143004392bc5e9118fcd785810cec3fc7808eea1b8a` (`verify.py`, matches expected prefix `bb8a1343`)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Versions, License, and Errata

- **VoR (*CL&C 2012 / EPTCS 97*, pp. `35–47`, `doi:10.4204/EPTCS.97.3`, `arXiv:1210.3116v1`):** Koji Nakazawa and Shin-ya Katsumata, *"Extensional Models of Untyped Lambda-mu Calculus"* (`13` pp., SHA-256 `b9a1ef2df32bc048ac1f10e6fa649978c9dd0eaa0e8814f31b7a5f197013ce16`, extracted via Swift `PDFKit`: `33,494` chars).
  - Visual inspection of PDF p. `1` confirms **`CC-BY`** (`This work is licensed under the Creative Commons Attribution License`); note OpenAlex metadata erroneously tags `cc-by-nc-nd`.
  - Section 6.2 (*Further Study*, p. `46`, PDF p. `12`) contains the verbatim statement on weakening `[S -> D] ~= D` to `[S -> D] <| D` and deriving `Phi_0 o Psi_0 = id`.
  - `arXiv:1210.3116v1` (`2012-10-11`) is the latest arXiv version; no extended journal version exists. Crossref returns `update-to: None` (`0` errata/retractions).

## 2. Citation Graph (`W2014711364`) and Follow-Up Checks

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W2014711364` (1 cr) | 200 | `8/8` | `2` Springer paywalled, `2` `.src` scanned, `2` OA PDFs scanned, `2` duplicate Matsuda 2016 entries |
| Crossref | 200 | `4` (`update-to: None`) | No errata/updates |
| DataCite | 404 | — | Crossref DOI |
| OpenCitations v2 | 200 | `4` | Subset of OA citers (`EPTCS 113.9`, `MSCS 2015`, `Studia Logica 2014`, `RTA-TLCA 2014`) |
| Semantic Scholar | 200 | `7` | Same core set plus Saurin 2015 RAPIDO report and 2014 intersection-types preprint |
| HAL / Zenodo | 200 / 200 | `363` / `663` (noisy) | Broad keyword hits; top 10 HAL unrelated |
| EPTCS CL&C 2012 contents | 200 | `417` B | Minimal HTML stub (`0` errata strings) |

- **Full-text scans (`0` hits on non-extensional `[S -> D] <| D` / `Phi_0 o Psi_0 = id`):**
  - **van Bakel, Barbanera, and de'Liguoro (`arXiv:1704.00272.src`, *LMCS 14(1:2) 2018*):** `liguoro.tex` and `LMCS-final.tex` cite the extensional stream model for intersection types; `0` hits on `non-extensional`, `phi_0`, `psi_0`, `retract`.
  - **Carraro (`arXiv:1303.7330.src`, *EPTCS 113.9 2013*):** cites extensional stream models in passing for the stack calculus; `0` hits on `non-extensional`, `phi_0`, `psi_0`, `retract`.
  - **de'Liguoro (*MSCS 2015/2017*, `10.1017/S0960129515000286`, `deliguoro15.pdf`, `21` pp., `47,579` chars via Swift `PDFKit`):** approximation theorem for extensional models; `0` hits on `non-extensional`, `retract`, `phi_0`, `psi_0`.
  - **ICTCS 2013 Proceedings (`ictcs13.pdf`, `228` pp., `549,690` chars via Swift `PDFKit`):** Nakazawa & Katsumata appear only in the intersection-types paper referencing the extensional model (`0` hits on `stream model`).
- **Web searches (`5` queries):** Checked Nakazawa & Katsumata follow-ups `2013–2027`, *Studia Logica* 2015 (`Strong Reduction of Combinatory Calculus with Streams`, confluence & conservativity of `SCL`), *RTA-TLCA* 2014 (`Reduction System for Extensional Lambda-mu Calculus`, syntactic `Lambda-mu^cons` for extensional theory), and typed stream models. Zero resolutions of the non-extensional `Phi_0 o Psi_0 = id` question found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md`, `../open-conjectures/conjectures/`, `watch/snapshots/`, and `eulersolve` contain zero competing resolutions (`hexagonmath` match `2612.03977v1` is unrelated signed domino tilings).

## 4. Residual Gaps (Disclosed)

- **Paywalled Springer follow-ups (summaries verified via web):** Nakazawa & Naya (*Studia Logica* 2015, `10.1007/s11225-014-9570-3`) and Nakazawa & Nagai (*RTA-TLCA 2014*, `10.1007/978-3-319-08918-8_24`) full PDFs are paywalled; public abstracts confirm they study strong reduction of `SCL` and syntactic `Lambda-mu^cons` for the *extensional* calculus.
- **No-PDF / noisy sources:** Naosuke Matsuda (2016, Church-Rosser, duplicate OA record, no PDF), Saurin (2015 RAPIDO report, no OA PDF checked), HAL (`363`) and Zenodo (`663`) broad keyword noise, and minimal EPTCS contents HTML (`417` B).
