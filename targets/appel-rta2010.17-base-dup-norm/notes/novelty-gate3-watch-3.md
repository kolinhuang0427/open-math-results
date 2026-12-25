# Gate 3 Final Novelty Audit — `appel-rta2010.17-base-dup-norm`

- **Reviewer:** `watch-3` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind Pro auditor `audit-5`)
- **UTC:** `2026-12-25T10:53:48Z`
- **Verdict:** **`PASS`** — `0` prior refutations of Remark 6.21 (*RTA 2010*, *LIPIcs* **6**:17–32, p. 31) found. Closed Gate 2's **`OpenAlex`** (`W1525375487 12/12` of `13`, `rem=661`) and **`arXiv API`** residuals, **and downloaded + `PDFKit`-scanned `5` major citing PDFs (`294 pp.`, `683,727 chars`) clean** — including **2026 `Felicissimo & Jouannaud` (`hal-05689005v1`, 46 pp.)**, **`Dowek–Férey–Jouannaud–Liu 2022` (*MSCS*, 36 pp. — Gate 2 paywalled residual)**, **`Cody Roux 2011` Ph.D. thesis (`tel-01746182v2`, 183 pp.)**, **`Ali–Dowek–Jouannaud 2016` (`hal-01330955v1`, 6 pp.)**, and **`LIPIcs.TYPES.2022.4` (23 pp., upgrading Gate 2 zlib scan)** — all with `6.21|6.19|6.18=0`, `non-duplicat=0`, `component-type=0`, `STTRS=0`.

## 1. Primary Source Verification

- **Journal VoR:** Claus Appel, Vincent van Oostrom, and Jakob Grue Simonsen, *"Higher-Order (Non-)Modularity"*, *RTA 2010*, *LIPIcs* **6**:17–32 (2010), `doi:10.4230/LIPIcs.RTA.2010.17`, `CC-BY-NC-ND 3.0`, pure OA (Utrecht *Logic Group Preprint Series* #284, July 2010, is the same paper). Verbatim Remark 6.21 (p. 31) and $\Delta\mu = 2^k \ge 1$ verified in Gate 2 and Pass-2 `AUDIT.md`.

## 2. Citation Graph & Newly Closed Full-Text OA PDF Scans (`294 pp.` Clean!)

- **`OpenAlex` (`W1525375487`, `rem=661`):** `cited_by_count=13`, `filter=referenced_works:W1525375487&per_page=100` returned **`12/12`** (`1/13` index gap disclosed).
- **`OpenCitations` (`OCv2`, `10.4230/LIPIcs.RTA.2010.17`):** `HTTP 200`, `2/2`.
- **`Semantic Scholar`:** Gate 2 previously closed `S2 19/19` (not re-queried).
- **5 newly downloaded & `PDFKit`-scanned OA PDFs (all clean; `6.21|6.19|6.18=0`, `non-duplicat=0`, `component-type=0`, `STTRS=0` in all 5):**
  1. **`Felicissimo & Jouannaud (2026)`** (`hal-05689005v1`, *Non-Left-Linear Higher-Order Confluence by Sort Confinement*, **46 pp., `112,800` chars**, new 2026 citer absent from `S2 19/19`): cites `[25]` Counterexample 3.2 only. **Clean.**
  2. **`Grienenberger (2023)`** (`LIPIcs.TYPES.2022.4`, **23 pp., `68,090` chars**, upgrading G2 zlib scan): bib ref `[1]` only. **Clean.**
  3. **`Dowek, Férey, Jouannaud & Liu (2022)`** (*MSCS*, `10.1017/s0960129522000044`, Cambridge Core `HTTP 200`, **36 pp., `110,204` chars** — G2 paywalled residual): cites `[Appel et al. 2010]` once for rewriting-relation confluence background. **Clean.**
  4. **`Ali, Dowek & Jouannaud (2016)`** (`hal-01330955v1`, *Untyped Confluence In Dependent Type Theories*, **6 pp., `28,247` chars**): bib ref `[1]` only. **Clean.**
  5. **`Cody Roux (2011)`** (Ph.D. thesis, `tel-01746182v2`, *Terminaison à base de tailles : sémantique et généralisation*, **183 pp., `364,396` chars**): `base-type=26`, `Appel=19` (French *appels* = calls). **Clean.**
- Together with Gate 2's `.tex` scans (`arXiv:1404.1225` and `arXiv:2306.16330`), **`7` unique citing/neighbor works** are full-text verified clean.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "RTA.2010.17" "Higher-Order (Non-)Modularity" "STTRS" "Remark 6.21"`:** `# 0 lines across 0/682 files in 0.10s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'RTA.2010.17'` -> `{}`; `'Higher-Order (Non-)Modularity'` -> `{'report': 28}` (top 20 unrelated: Gao–Gu, tableaux, pythapotent, Beal, Erdős 311, ECDLP).
- **`lefttosolve.com`:** `'RTA.2010.17'` (`49`), title (`1`, fuzzy noise).
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `len=51,106 B`, `hits=[]`.
- **`Figshare` (`POST`):** `"RTA.2010.17"` (`35483078`, unrelated emitter count), title (`[]`), `"STTRS" "non-duplicating"` (`[]`).
- **`Zenodo`:** `"RTA.2010.17"` (`0`), title (`0`), `"STTRS" "non-duplicating"` (`3`, all inspected unrelated: waste magnet, Starflower X, Theory of Eternity).
- **`DataCite`:** title (`1`, self), `"RTA.2010.17"` (`HTTP 0` timeout; G2 `0`), phrase (`HTTP 0` timeout).
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `"RTA.2010.17"` (`2`: `lambdapi#275` G2-cleared, **`lambdapi#59`** inspected: free-var syntactic matching bug, unrelated), phrase (`0`), title (`HTTP 403` stopped).
- **`arXiv API`:** `HTTP 200`, `7` unrelated hits (network modularity, image style transfer, stereo depth, diffusion).

## 4. `search_web` Queries (2 fresh queries, both clean)

1. `"Higher-Order (Non-)Modularity" "Appel" OR "van Oostrom" OR "Simonsen" ("2022" ... OR "Remark 6.21")` -> only `RTA 2010` itself.
2. `"Higher-Order Complexity Analysis With First-Order Tools" OR "Logic Group Preprint" "284" "Oostrom" pdf` -> confirmed *LGPS #284* is Utrecht preprint of `RTA 2010`; `HOR/IWC 2019` is an unrelated Avanzini–Dal Lago–Moser talk.

## 5. Disclosed Residuals

1. **Paywalled / uninspected citers:** `Gramlich (2012)` (*TCS* `464:3–19`, FO modularity survey), `Maršík–Amblard–Groote (2021)` (*TCS*, NLP effects), `Maršík (2016)` thesis, `Cockx–Tabareau–Winterhalter (2021)` (*POPL*, `10.1145/3434341`), `Nagele–Felgenhauer–Middeldorp (2017)` (*CADE*, `10.1007/978-3-319-63046-5_24`), `Avanzini–Dal Lago–Moser (2019)` (*HOR/IWC'19*).
2. **APIs / skipped portals:** `OA` `1/13` gap, `DataCite` timeouts (`RTA.2010.17` had `0` in G2), `GH` title `403` (stopped), `S2` not re-queried (G2 closed `19/19`), `DBLP`/`ECCC` skipped.
