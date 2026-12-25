# Gate 3 Final Novelty Audit — `milius-1705.09198-ffg-monadic-set`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-4`)
- **UTC:** `2026-12-25T10:13:03Z`
- **Verdict:** **`PASS`** — `0` prior proofs of monadicity of ffg-Elgot or ffg-Bloom algebras over $\mathbf{Set}$ found. Closed Gate 2's **`OpenAlex`** residual across all 4 identifiers (`LMCS'18` + `1705.09198` -> `W2788381007 7/7` of `8`; `JLC'21` + `1911.06346` -> `W3197747332 0/0` of `1`, `rem=697`), **and downloaded + `PDFKit`-scanned `D'Angelo–Silva–van Heerdt (2023)` (`arXiv:2303.14916`, 23 pp.) and `Milius (2017)` (`LIPIcs.CALCO.2017.18`, 16 pp.) clean**, giving **6/6 unique non-precursor `OA` citers full-text verified clean** (with `#6` `hal-02044647` confirmed as the *CMCS'18* precursor to `1911.06346v2`).

## 1. Primary Source Verification

- **Primary VoR:** Stefan Milius, *"Proper Functors and Fixed Points for Finite Behaviour"*, *LMCS* **14**(3:22):1–32 (2018), `doi:10.23638/lmcs-14(3:22)2018`, `arXiv:1705.09198v4` (`CC-BY-4.0`, pure OA). Confirmed still open in Milius–Adámek–Urbat, *JLC* (2021), `doi:10.1093/logcom/exab049`, `arXiv:1911.06346v2`.

## 2. Citation Graph & Newly Closed Full-Text OA Scans

- **`OpenAlex` (`rem=697`):**
  - `doi:10.23638/lmcs-14(3:22)2018` & `arXiv:1705.09198` -> `W2788381007` (`cited_by_count=8`, `filter=referenced_works:W2788381007&per_page=100` returned **`7/7`**, `1/8` gap disclosed).
  - `doi:10.1093/logcom/exab049` & `arXiv:1911.06346` -> `W3197747332` (`cited_by_count=1`, returned **`0/0`**, `1/1` gap disclosed).
- **`OpenCitations` (`OCv2`):** `10.23638/lmcs-14(3:22)2018` -> `3/3`; `10.1093/logcom/exab049` -> `0/0`.
- **2 newly downloaded & `PDFKit`-scanned OA PDFs (both clean):**
  1. **`D'Angelo, Silva & van Heerdt (2023)`** (`arXiv:2303.14916`, *A Coalgebraic Approach to Reducing Finitary Automata*, **23 pp., `64,234` chars**, new citer absent from `S2 4/4`): `ffg-elgot=0`, `ffg-bloom=0`, `monadic over=0`, `beck=0`, `1705.09198=3` (bib only). **Clean.**
  2. **`Milius (2017)`** (`LIPIcs.CALCO.2017.18`, *Proper Functors and their Rational Fixed Point*, **16 pp., `49,868` chars**, conf precursor): `ffg-elgot=0`, `ffg-bloom=0`, `monadic over=0`, `beck=0`, `1705.09198=1` (cites full version). **Clean.**
- Combined with Gate 2's `4/4` `S2` scans (`1911.06346v2` confirming open, `2310.08779`, `1802.08070`, `LIPIcs.CSL.2025.30`) and `HAL` confirmation of `hal-02044647` (*CMCS'18* precursor to `1911.06346v2`), all 7 returned `OA` citers are accounted for clean.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "1705.09198" "1911.06346" "ffg-Elgot" "ffg-Bloom" "exab049"`:** `# 0 lines across 0/678 files in 0.13s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1705.09198'`, `'ffg-Elgot'`, `'ffg-Bloom'` -> all `{}`.
- **`lefttosolve.com`:** `0` across all 3 queries (`'1705.09198'`, `'1911.06346'`, `'ffg-Elgot'`).
- **`hexagonmath.org`:** `0` across all 3 queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"1705.09198"` (`27377379`, unrelated import data), `"1911.06346"` (`33351282`, 1911 college magazine), `"ffg-Elgot" OR "ffg-Bloom"` (`[]`).
- **`Zenodo`:** `0` across all 3 queries.
- **`DataCite`:** `"1705.09198"` (`0`), `"1911.06346"` (`0`), `"ffg-Elgot" OR "ffg-Bloom"` (`HTTP 0` timeout).
- **`HAL`:** `"1705.09198"` (`0`), `"1911.06346"` (`0`), `"ffg-Elgot" OR "ffg-Bloom"` (`1`: `hal-02044647`, *"On Algebras with Effectful Iteration"* — *CMCS'18* precursor to `1911.06346v2`).
- **`GitHub Issues`:** `"1705.09198"` (`0`), `"1911.06346"` (`0`), `"ffg-Elgot" OR "ffg-Bloom"` (`1`: `BloomBooks/BloomDesktop/pull/8078`, unrelated).
- **`arXiv API`:** `HTTP 200`, `2` entries (`1705.09198v4` self, `1911.06346v2` companion).

## 4. `search_web` Queries (2 fresh queries, both clean)

1. `("ffg-Elgot" OR "ffg-Bloom") ("monadic" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026")` -> no resolution found.
2. `("exab049" OR "1911.06346" OR "Proper Functors and Fixed Points for Finite Behaviour") ("monadic" OR "cited" OR "2024" OR "2025" OR "2026")` -> only `1911.06346` (monadic over $T$-algebras, leaving composite over $\mathbf{Set}$ open).

## 5. Disclosed Residuals

1. **`OpenAlex` index gaps:** `W2788381007` `7/7` returned of `cited_by_count=8`; `W3197747332` `0/0` returned of `cited_by_count=1`.
2. **`DataCite`:** timeout on `"ffg-Elgot" OR "ffg-Bloom"` (`0` on both arXiv IDs).
3. **`Semantic Scholar`:** not re-queried (cooling `429`; G2 closed `S2 LMCS 4/4`, `JLC 0/0`).
4. **`DBLP` and `ECCC` (maintenance):** skipped. Unread *I&C* 2019 VoR diff vs. `1802.08070` (G2 clean).
