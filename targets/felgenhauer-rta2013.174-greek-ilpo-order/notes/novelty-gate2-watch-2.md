# Gate 2 Novelty Check — `felgenhauer-rta2013.174-greek-ilpo-order`

- **Reviewer:** `watch-2` (independent of `scout-1`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T15:51:03Z` (finalized after follow-up scans)
- **Verdict:** **`PASS`** (0 real collisions found across VoR, `S2`/`OCv2` citation graphs, `AFP Decreasing Diagrams II`, Liu 2016 PhD thesis, 6 OA citing full-texts, all 7 registries, `arXiv API`, and `search_web`).

## 1. Primary Statement & License Verification

- **VoR PDF:** `/tmp/h39/pdfs9/RTA.2013.174.pdf` (16 pp., 681,886 B, 48,804 chars extracted via `PDFKit`; `doi:10.4230/LIPIcs.RTA.2013.174`).
- **License:** `Creative Commons License CC-BY` (pure OA final VoR; no paywalled journal extension found).
- **Verbatim Quote (§6 Conclusion, p. 188, verified against VoR PDF):**
  > We have presented two well-founded orders on French strings that entail the decreasing diagrams technique, one based on (i)lpo and the other with a more complex definition (related to rpo) that makes it monotone. Generalising the monotone order to work on Greek strings that include self-inverse letters, we have obtained a new result for Church–Rosser modulo. It would be interesting to generalise the ilpo based order as well, but we leave that to future work.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `RTA.2013.174|felgenhauer|ilpo|decreasing\s+diagram`:
  - Directory match: `felgenhauer-rta2013.174-greek-ilpo-order` (self only). Body matches on other targets are generic/biblio mentions (no duplicate target).

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4230/LIPIcs.RTA.2013.174`:**
  - `S2`: HTTP `200`, **16/16** citers fetched (14 distinct papers after deduping Cockx–Tabareau–Winterhalter dup records):
    - Schelstraete (*Adv. Math.* 2026, `arXiv:2502.03028`) — **scanned clean**
    - Niederhauser–Hirokawa–Middeldorp (*LMCS* 2025, `arXiv:2405.17109`) — **scanned clean**
    - Shintani–Hirokawa (*LMCS* 2024, `arXiv:2303.03906`) — **scanned clean**
    - Dowek–Férey–Jouannaud–Liu (*MSCS* 2022, `10.1017/S0960129522000044`) — **scanned clean**
    - Cockx–Tabareau–Winterhalter (*POPL* 2021, `10.1145/3434341`) — unread (residual)
    - Endrullis–Klop–Overbeek (*LMCS* 2021, `arXiv:2001.08478`) — **scanned clean**
    - Nagele–Felgenhauer–Zankl (*LMCS* 2017, `arXiv:1612.07195`) — **scanned clean**
    - Jia-Xiang Liu (2016 PhD thesis, `tel-01515698`) — **scanned clean**
    - Bertram Felgenhauer (*AFP Decreasing Diagrams II*, 2015) — **scanned clean**
    - Endrullis–Klop (*Indag. Math.* 2013, `10.1016/J.INDAG.2013.08.005`) — unread (residual)
    - Sternagel (*Trends in Logic* 2020, `10.1007/978-3-030-30229-0_12` + volume) — unread (residual)
    - Liu–Jouannaud (2014, `10.1007/978-3-642-54624-2_17`) — unread (residual)
  - `OCv2`: HTTP `200`, **9/9** records (mostly subset of `S2`, plus `10.1007/978-3-031-38499-8_23` (2023) — residual).
  - `Crossref`: HTTP `404`.

## 4. OA Full-Text & AFP Scans (All Clean — 0 Hits on Greek-String `ilpo` Generalization)

1. **AFP `Decreasing-Diagrams-II`** (`https://www.isa-afp.org/entries/Decreasing-Diagrams-II.html` & `document.pdf`, 338,846 B, 48,099 chars): formalizes **Section 5's monotone order** (`ms_of_greek`, `adj_msog`, `Acute|Grave|Macron`). `0` hits on `ilpo` or `stratific`.
2. **`arXiv:1612.07195`** (Nagele–Felgenhauer–Zankl, *LMCS* `13(2:4)2017`, `.tex` 130,150 chars): uses AFP DD2's `ms_of_greek` monotone order; `0` hits on `ilpo`.
3. **Jia-Xiang Liu (2016) PhD thesis** (`https://pastel.hal.science/tel-01515698/document`, PDF 290,872 chars): cites `[FvO13]` in intro only; `0` hits on `ilpo` / `macron`.
4. **`arXiv:2303.03906`** (Shintani–Hirokawa, *LMCS* `20(1:6)2024`, `.tex` 124,659 chars): cites `[FvO13]` only; `0` hits on `ilpo` / `greek` / `macron`.
5. **`arXiv:2405.17109`** (Niederhauser–Hirokawa–Middeldorp, *LMCS* `21(2:10)2025`, `.tex` 176,068 chars): cites `[FvO13]` only; `0` hits on `ilpo` / `greek` / `macron` / `stratific`.
6. **`arXiv:2502.03028`** (Schelstraete, *Adv. Math.* 2026, `.tex` 341,797 chars): `greek` hits are `\greek*` enum labels only; `0` hits on `ilpo` / `macron`.
7. **`arXiv:2001.08478`** (Endrullis–Klop–Overbeek, *LMCS* `17(2:20)2021`, `.tex` 159,606 chars): `ilpo` hits are iterative lexicographic path orders for Hydras (not Greek-string proof orders); cites `[FvO13]` only.
8. **`Dowek–Férey–Jouannaud–Liu` (*MSCS* 2022)** (`10.1017/S0960129522000044`, PDF 109,601 chars): cites `[FvO13]` only; `0` hits on `ilpo` / `greek` / `macron`.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'RTA.2013.174'` -> `counts={}`
  - `'decreasing diagrams'` -> `counts={'outclaim': 1, 'report': 8}` (unrelated: Kneser–Poulsen, permutation necklace/boxed-12 reports)
  - `'greek'` -> `counts={'open': 1, 'problem': 1}` (unrelated: Greek-Letter Redshift Conjecture `IIS-O-1387`)
- **`lefttosolve.com`:** `q=RTA.2013.174` -> HTTP `200`, `total=330` (unrelated fallback, e.g., `hilbert_smith_conjecture`).
- **`hexagonmath.org`:** `RTA.2013.174` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `RTA.2013.174` -> HTTP `200`, unrelated (`zenodo.21342862`).
- **`hal.science`:** `RTA.2013.174` -> `numFound=4` (unrelated); `felgenhauer decreasing` -> `numFound=0`.
- **`datacite.org`:** `RTA.2013.174` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `RTA.2013.174` -> HTTP `200`, unrelated (`10.6084/m9.figshare.35346313.v1`).
- **`GitHub`:** repos `"RTA.2013.174" OR "decreasing diagrams"` -> `0`; issues `"RTA.2013.174"` -> `0`.
- **`arXiv API`:**
  - `all:"ilpo" AND all:"decreasing"` -> `2` unrelated physics/solar hits (`1904.10866v1`, `physics/0407083v1`).
  - `all:"greek strings" AND all:"decreasing"` -> `0`.
  - `all:"proof orders" AND all:"decreasing diagrams"` -> `0`.
- **`search_web` queries:**
  1. `"Decreasing Diagrams II" "Felgenhauer" OR "van Oostrom" "AFP"`
  2. `"RTA.2013.174" OR "10.4230/LIPIcs.RTA.2013.174" OR "Rule Labeling" "Felgenhauer" "van Oostrom"`
  3. `"Greek" "decreasing diagrams" OR "ilpo" "Felgenhauer" OR "van Oostrom" OR "Zankl"`
  4. `"Bertram Felgenhauer" thesis OR dissertation "decreasing diagrams" OR "ilpo" OR "Greek"`
  5. `"Decreasing Diagrams II" "ilpo" OR "Felgenhauer" "Greek" "Proof Order"`
  6. `"Confluence of Term Rewriting: Theory and automation" "Felgenhauer" "pdf" OR "uibk" OR "ilpo" OR "Greek"`
  7. `"ilpo" "Greek strings" OR "generalise the ilpo" OR "generalize the ilpo"`
  8. `"proof orders for decreasing diagrams" "Church-Rosser modulo" "ilpo" OR "stratification" OR "macron"`

## 6. Disclosed Residuals (for Gate 3)

1. **Bertram Felgenhauer's 2015 PhD thesis:** *Confluence of Term Rewriting: Theory and automation* (UIBK; `https://diglib.uibk.ac.at/ulbtirol/content/titleinfo/10444390` HTML did not expose a direct PDF href in simple scan) — priority G3 check to confirm it uses only Section 5's monotone order (matching AFP DD2) and does not add a Greek-string `ilpo` order.
2. **Unread citers:**
   - `10.1007/978-3-031-38499-8_23` (2023, from `OCv2`)
   - `10.1145/3434341` (Cockx–Tabareau–Winterhalter, *POPL 2021*)
   - `10.1007/978-3-030-30229-0_12` (Sternagel 2020, Higman's Lemma)
   - `10.1007/978-3-642-54624-2_17` (Liu–Jouannaud 2014)
   - `10.1016/J.INDAG.2013.08.005` (Endrullis–Klop 2013)
3. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`).
