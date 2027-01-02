# Gate 2 Pre-Claim Novelty Audit — `bes-choffrut-lmcs2021-real-add-z-no-order-dec`

- **Timestamp (UTC):** `2027-01-02T03:46:50Z`
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=641` (`x-ratelimit-remaining: 642` on 0-credit lookup of `W3006670620`; `1` credit on `filter=cites:W3006670620&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Versions, License, and Errata

- **Paper:** Alexis Bès and Christian Choffrut, *"Theories of real addition with and without a predicate for integers"*, *Log. Methods Comput. Sci.* **17**(2:18), pp. `18:1–18:27`, `2021` (`doi:10.23638/LMCS-17(2:18)2021`, `arXiv:2002.04282v4` updated `2021-05-25`, journal_ref `lmcs:6094`).
- **VoR PDF:** `scratch/b40/vor/lmcs-17-2-18-real-add-z.pdf` (`27` pp., SHA-256 `f01eaeac121e4353bfad4c171f670c89ee90121a21002c9f6c7256ff97e8aa99`, extracted via Swift `PDFKit`: `78,142` chars).
- **License & Errata:** `CC-BY 4.0` (verified on VoR PDF p. `27` and `https://lmcs.episciences.org/7512` HTML: `Creative Commons Attribution 4.0 International`). Crossref returns `is-referenced-by-count: 0`, `update-to: None`; LMCS landing page shows `0` errata/corrigenda/retractions.
- **Exact open problem (Section 9, *Conclusion*, VoR PDF p. `18:25`):**
  > *"Another question is the following. In Presburger arithmetic it is decidable whether or not a formula is equivalent to a formula in the structure without `<`, cf. [CF10]. What about the case of the structure `⟨R, +, <, Z⟩`?"*
  (Distinct from the Fn. 2 question on removing `⟨R, +, <, Z⟩`-definability in Theorem 6.1, which Bès & Choffrut subsequently resolved in `arXiv:2102.06160` / *Fund. Inform.* 2022.)
- **`[CF10]` scope check:** Christian Choffrut and Achille Frigeri, *"Deciding whether the ordering is necessary in a Presburger formula"*, *DMTCS* **12**(1):20–38 (`2010`), characterizes `⟨Z, +, 1⟩`-definable relations inside Presburger arithmetic `⟨Z, +, <⟩` only — does NOT address `⟨R, +, <, Z⟩` or removing `<` over `R`.

## 2. Citation Graph (`W3006670620`) and Follow-Up Checks

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W3006670620` (1 cr) | 200 | `8/8` | Chistikov *FSTTCS 2024.1*, Walsberg `1910.10572` & `2002.10508`, Fujita *MLQ 2023* & `2302.06026`, Semenov–Soprunov *Izv. Math. 2021*, Bès–Choffrut *FI 2022* (`2102.06160`), Hieronymi–Manthe–Schulz `2407.15118` |
| Crossref | 200 | `0` (`update-to: None`) | Clean |
| DataCite | 404 | — | Crossref DOI |
| OpenCitations v2 | 200 | `1` | `arXiv:2102.06160` |
| Semantic Scholar | 200 | `10` | Same set plus Fujita `2110.11596` (*Simple product and locally o-minimal theories*) |
| HAL API | 200 | — | Output truncated in batch; not individually audited (residual) |

- **Full-text scans (`0` hits on deciding `⟨R, +, <, Z⟩` → `⟨R, +, Z⟩` / removing `<`):**
  - **Bès & Choffrut (`arXiv:2102.06160.src`, *FI* 188(1), 2022):** `10266-final.tex` removes the `L_s`-definable assumption from Theorem 6.1 (characterizing `⟨R, +, <, 1⟩`-definable sets via rational singular points); zero hits on removing `<`.
  - **Walsberg (`arXiv:2002.10508.src`, `arXiv:1910.10572.src` *Trans. AMS 2021*):** proves no intermediate structures between bounded o-minimal expansions `R` of `(R, <, +)` and `(R, Z)` and studies externally definable quotients / open cores; zero hits on `without <` / `without order` / `CF10`.
  - **Hieronymi, Manthe, and Schulz (`arXiv:2407.15118.src`, 2024):** Cobham theorem for scalar multiplication; zero hits on removing `<`.
  - **Fujita (`arXiv:2302.06026.src`, `arXiv:2110.11596.src`):** plain single `.tex` files scanned; `0` hits on `without <`, `without order`, `Frigeri`, `CF10`, `Choffrut`, `decidable`.
  - **Chistikov (*FSTTCS 2024.1*, `LIPIcs.FSTTCS.2024.1.pdf`, `36` pp., `123,557` chars via Swift `PDFKit`):** single bibliography citation to Bès & Choffrut 2021; `0` hits on `without <` / `without order` / `R,+,Z`.
- **Web searches (`4` queries):** Covered Bès–Choffrut `LMCS 17(2:18)`, Choffrut–Frigeri 2010 *DMTCS*, Hieronymi/Walsberg/Boigelot/Haase/Bès/Choffrut/Simonetta/Khani, and `2102.06160`. Zero resolutions of removing `<` from `⟨R, +, <, Z⟩`.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md` (`7549`, `14621`, `27976` are unrelated targets, e.g., `bes-1310.8182-cod-cardinality-mult`), `INDEX.md` (`1155` is `choffrut-frigeri-dmtcs510-weak-presburger-complexity`, distinct weak Presburger complexity target), `../open-conjectures/conjectures/`, and `watch/snapshots/` / `eulersolve` are clean.

## 4. Residual Gaps (Disclosed)

- **Fujita (*MLQ 2023*, `10.1002/malq.202200069`)** paywalled (topic: pregeometry over locally o-minimal structures, unrelated).
- **Semenov & Soprunov (*Izv. Math. 2021*, `10.4213/im9107`)** full PDF not fetched (topic: reduct lattice of integers with successor `(Z, S)`, unrelated).
- **HAL API** query returned HTTP `200`, but parsed preview was truncated in batch output (not individually audited).
