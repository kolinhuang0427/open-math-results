# Gate 2 Novelty Review — `lin-fsttcs2012.313-pad-local-depth`

- **Reviewer:** `watch-4` (independent of author `scout-3`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T09:55Z` – `2026-12-24T09:58Z`
- **Verdict:** **PASS** (no prior capture of `PAD`-processes inside Lin's bounded local depth acceleration framework found across VoR, `S2` `10/10` [all `8/8` arXiv e-prints `.tex`/`.bbl`-scanned clean!], `OCv2`, all 7 registries, `arXiv API`, and web search; see minor residuals below).

## 1. Source, VoR & License Verification

- **DOI redirect:** `https://doi.org/10.4230/LIPIcs.FSTTCS.2012.313` → `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.313` (downloaded `scratch/lin-fsttcs2012.313.pdf`, 12 pp., 539,899 B, *LIPIcs* **18**:313–324, 2012).
- **License (printed p. 313 / PDF p. 1):** `Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`, matches `TARGET.md`).
- **VoR printed p. 323 (PDF p. 11), Section 7 *Future work* (verbatim):**
  > *(1) Can other interesting classes of infinite systems (e.g. PAD-processes [27] and order-2 collapsible pushdown automata [22]) be captured within bounded local depth acceleration framework?*

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `100` truncated lines across `20/22` files from generic tokens (`PAD`, `To`); `0` matches for `FSTTCS.2012.313`, `bounded local depth`, or `Anthony Widjaja Lin`.
- **`tools/isitsolved_watch.py query`:** `FSTTCS.2012.313` `{}`, `Widjaja Lin` `{}`, `local depth` (`1 outclaim / 35 report`, all unrelated).
- **`lefttosolve.com`:** `FSTTCS.2012.313` (`423` broad), `local depth` (`33` unrelated).
- **`hexagonmath.org`:** `0` / `0`.
- **`zenodo`:** `FSTTCS.2012.313` (top `23018901`, *DIROF Artifact* FSTTCS'26), `"local depth" "PAD"` (top `4679326`, *Competitor Raw Data*).
- **`figshare` (POST):** `FSTTCS.2012.313` (`1` spatial AR FP).
- **`datacite`:** `FSTTCS.2012.313` → `0`.
- **`hal` (`api.archives-ouvertes.fr`):** `0` / `0`.
- **`GitHub` repos / issues:** `0` / `0`.
- **`arXiv API`:** `all:"local depth" AND (all:PAD OR all:tree+rewrite)` → `0`.

## 3. Citation Graph (`S2` `10/10` + `OCv2` `0` + Full arXiv `.tex` Scans!)

- **OpenAlex (`OA`):** Daily `$0` budget until `2026-12-25T04:40Z` (`#904`); not queried.
- **`OCv2` (`doi:10.4230/lipics.fsttcs.2012.313`):** `0`.
- **`S2` (`HTTP 200`, full `10/10` citers — +10 beyond `OCv2`!):** All 10 identified, and **all 8 distinct arXiv papers downloaded & `.tex`/`.bbl`-scanned** (regex: `local.depth|\bPAD\b|PAD.process|2-CPDA|collapsible|accelerat.{0,15}tree|FSTTCS.{0,6}2012.{0,10}313|Lin.{0,6}2012.{0,20}accelerat`):
  1. `2205.09015` (*Ramsey Quantifiers over Automatic Structures*, LICS'22): `3` hits (`intro_sec.tex` summary mention + `main.bbl`). **CLEARED.**
  2. `2005.00990` (*Regular Model Checking Revisited (TR)*, 2020): `1` hit (`main.bbl` only). **CLEARED.**
  3. `1709.07139` (*Learning to prove safety over parameterised concurrent systems*, FMCAD'17): `1` hit (`fmcad17_full.bbl` only). **CLEARED.**
  4. `1710.10756` (*Fair Termination for Parameterized Probabilistic Concurrent Systems*, 2017): `2` hits (`main.bbl` only). **CLEARED.**
  5. `1606.01451` (*Liveness of Randomised Parameterised Systems under Arbitrary Schedulers*, 2016): `1` hit (`main.bbl` only). **CLEARED.**
  6. `1510.08506` (*Regular Symmetry Patterns*, TR of VMCAI'16 `10.1007/978-3-662-49122-5_22`): `1` hit (`main.bbl` only). **CLEARED.**
  7. `1412.5143` (*Detecting redundant CSS rules in HTML5 applications*, 2014): `1` hit (`mainEasychair.bbl` only). **CLEARED.**
  8. `1107.0919` / `LMCS-10(1:7)2014` (Göller & Lin, *The First-Order Theory of Ground Tree Rewrite Graphs*): `1` hit (`fogtrs.tex` `\cite{Lin12}` only). **CLEARED.**
  9. `CorpusId:265098690` (2013, *THE COMPLEXITY OF THE FIRST-ORDER THEORY OF GROUND TREE* — earlier/duplicate deposit of #8).
  10. `10.1007/978-3-662-49122-5_22` (VMCAI'16 conf. version of #6 `1510.08506`, scanned above).

## 4. Exact `search_web` Queries (3 total)

1. `"10.4230/LIPIcs.FSTTCS.2012.313" OR ("Anthony Widjaja Lin" "local depth" "PAD")`
2. `"ground tree rewrite" "local depth" OR "bounded local depth" ("PAD" OR "process algebra" OR "pushdown" OR "Lin")`
3. `"Model Checking Infinite-State Systems" "Lin" "PAD" OR "FSTTCS 2012" "313" "2-CPDA"`

No prior resolution capturing `PAD`-processes in the bounded local depth acceleration framework found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` daily `$0` until `2026-12-25T04:40Z` (`#904`).
2. `Lin 2012` pp. 322–323 mentions proofs in *"the full version"* — confirm whether any author-hosted full version TR exists beyond `FSTTCS.2012.313` (none surfaced in `HAL`/`arXiv`/`DC`/web).
3. `CorpusId:265098690` (2013) not separately opened (matches `1107.0919` title); `DBLP` PoW.
