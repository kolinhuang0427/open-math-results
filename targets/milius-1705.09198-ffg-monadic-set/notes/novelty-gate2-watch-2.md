# Gate 2 Novelty Check — `milius-1705.09198-ffg-monadic-set`

- **Reviewer:** `watch-2` (independent of `scout-4`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T17:19:08Z` (finalized after scanning all 4/4 `S2` citers of `LMCS-14(3:22)2018`)
- **Verdict:** **`PASS`** (0 real collisions found across primary source `1705.09198v4`, companion *JLC* 2021 `1911.06346v2` confirming it open, **all 4/4 `S2` citers scanned clean**, all 7 registries, `arXiv API`, and `search_web`).

## 1. Primary Statement & License Verification

- **Source:** `arXiv:1705.09198v4` (`proper_functors.tex`, 121,666 chars; published *LMCS* **14**(3:22)2018, `doi:10.23638/LMCS-14(3:22)2018`, pure diamond OA `CC-BY-4.0`).
- **Verbatim Quote (`1705.09198v4`, verified):**
  > It remains an open question whether ffg-Elgot algebras (or ffg-Bloom algebras) are monadic over $\mathsf{Set}$.
- **Companion Confirmation (`arXiv:1911.06346v2`, *JLC* Sep. 2021 `doi:10.1093/logcom/exab049`, `ffg-elgot_journal.tex`, 171,471 chars, verified):**
  > Finally, in the current setting we have the following forgetful functors: $\mathsf{Elg}^{\mathrm{ffg}} F \to \mathsf{Alg} F \to \mathcal{C} \to \mathsf{Set}$. Each of those functors has a left-adjoint and is in fact monadic, and we have shown that the composite of the first two is monadic, too. We leave the question whether the composite of all three functors is monadic for further work.
- **Metadata correction to `TARGET.md`:** `10.23638/LMCS-14(4:22)2018` is **NOT** an alias/typo for `14(3:22)2018` — `S2` shows `14(4:22)2018` has 12 completely unrelated citers on two-way finite-state/tree transducers (e.g., Maneth–Seidl, Jecker, Dave–Filiot–Krishna–Lhote). Only `LMCS-14(3:22)2018` is Milius's paper.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `1705.09198|1911.06346|ffg-?elgot|ffg-?bloom|monadic over Set|exab049|milius|ffg`:
  - Matches: `milius-1705.09198-ffg-monadic-set` (self), `milius-1307.2538-arbitrary-cia` (distinct earlier paper). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.23638/LMCS-14(3:22)2018` (primary *LMCS* 2018):**
  - `Crossref`: HTTP `200`, `cited_by=1`.
  - `OCv2`: HTTP `200`, **3/3** records (`2310.08779` / `10.1145/3661814.3662084`, `10.1007/978-3-030-00389-0_9` = *CMCS 2018* precursor to `1911.06346`).
  - `S2 DOI`: HTTP `200`, **4/4** citers (superset incl. *CMCS'18*/`1911.06346`, `2310.08779`, `1802.08070`, `LIPIcs.CSL.2025.30`).
- **`10.1093/logcom/exab049` (companion *JLC* 2021):** `CR=0`, `OCv2=0`, `S2 DOI=0`.
- **`S2 ARXIV:1705.09198`:** HTTP `429` (stopped immediately!).

## 4. OA Full-Text Scans (All 4/4 `S2` Citers — Clean)

1. **`arXiv:1911.06346v2`** (Milius–Adámek–Urbat, *JLC* 2021, `.tex` 171,471 chars) — explicitly leaves the composite $\mathsf{Elg}^{\mathrm{ffg}} F \to \mathsf{Set}$ open!
2. **`arXiv:2310.08779`** (Różowski–Silva, *LICS 2024*, `.tex` 150,885 chars) — `0` hits on `ffg` / `monadic` / `1705.09198`.
3. **`arXiv:1802.08070`** (Milius–Pattinson–Wißmann, *I&C 2020*, `.tex` 68,770 chars) — `0` hits on `ffg-Elgot` / `ffg-Bloom` / `1705.09198` (`monadic over` refers to `Mnd_f(Set)` over `Fun_f(Set)`).
4. **`LIPIcs.CSL.2025.30`** (Cîrstea–Moss–Noquez–Schmid, *CSL 2025*, PDF 67,315 chars) — uses proper functors over convex sets; `monadic` appears only in Świrszcz (1974) biblio entry; `0` hits on ffg-Elgot/ffg-Bloom monadicity.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `'1705.09198'`, `'1911.06346'`, `'ffg-Elgot'` -> all `counts={}`.
- **`lefttosolve.com`:** `q=1705.09198` -> HTTP `200`, `total=22` (unrelated fallback, e.g., `arxiv-2312.17054`).
- **`hexagonmath.org`:** `1705.09198` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `1705.09198` -> HTTP `200`, `total=0`.
- **`hal.science`:** `1705.09198` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `1705.09198` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `1705.09198` -> HTTP `200`, unrelated (`27377379`).
- **`GitHub`:** repos `"1705.09198"` -> `0`; issues `"1705.09198"` -> `0`.
- **`arXiv API`:**
  - `all:"ffg-Elgot"` -> `1` (`1911.06346v2`).
  - `all:"ffg-Bloom"` -> `0`.
  - `au:Milius AND all:"monadic"` -> `10` (none about ffg-Elgot/ffg-Bloom monadicity over `Set`).
  - `au:Urbat AND all:"ffg"` -> `1` (`1911.06346v2`).
- **`search_web` queries (3):**
  1. `"1705.09198" OR "ffg-Elgot" OR "ffg-Bloom" "monadic"`
  2. `"ffg-Elgot" "monadic" "Milius" OR "Adámek" OR "Urbat" OR "Wißmann"`
  3. `"monadic over Set" "Elgot" OR "Bloom" "algebra" "Milius" OR "Adamek"`

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`; `S2 ARXIV:1705.09198` returned `429`).
2. **Classic composite-monadicity / Beck's theorem sanity note (G3):** Note that in universal algebra, the composite of two monadic functors is *not* automatically monadic (so Beck's theorem must be applied directly to the composite, as `PROOF.md` does); no prior paper applying Beck's theorem directly to `Elg^ffg(F) -> Set` or `Bloom^ffg(F) -> Set` was found.
