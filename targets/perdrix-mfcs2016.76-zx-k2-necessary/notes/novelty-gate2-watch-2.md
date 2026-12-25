# Gate 2 Novelty Check — `perdrix-mfcs2016.76-zx-k2-necessary`

- **Reviewer:** `watch-2` (independent of `scout-4`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T18:05:17Z` (finalized after scanning 13 OA full-texts incl. Stoltz 2026, Stoltz–Vilmart 2026, Wang 2018 PhD, BPW 2020, and Vilmart *LICS* 2019)
- **Verdict:** **`PASS`** (0 real collisions found across VoR, `S2=30/30` + `OCv2=22/22`, 13 full-text OA scans, all 7 registries, `arXiv API`, and `search_web`; **high-priority Gate 3 residual: Borun Shi 2018 Oxford MMathCompSci thesis PDF**, whose abstract states it proves necessity/independence of several Clifford+T ZX axioms using models).

## 1. Primary Statement & License Verification

- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.76/LIPIcs.MFCS.2016.76.pdf` (HTTP `200`, 14 pp., 561,262 B, 33,506 chars extracted via `PDFKit`).
- **License:** `Creative Commons License CC-BY` (pure OA final VoR; no paywalled journal extension found).
- **Verbatim Quote (§6 *Discussions — Simplified ZX-calculus*, p. 76:12, right after Lemma 10, verified against VoR PDF):**
  > Regarding the (K2) rule, it has been shown recently that (K2) instantiated with an angle multiple of $\frac{\pi}{2}$ can be derived from the other rules [5], without using the supplementarity rule. We leave its necessity for arbitrary angles and in the presence of the supplementarity rule as an open question.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `MFCS\.2016\.76|1506\.03055|perdrix|zx[- ]calculus|\(K2\)|supplementarity`:
  - Matches: `perdrix-mfcs2016.76-zx-k2-necessary` (self), `pflueger-1103.4334-gdr-parallel` (unrelated body mention). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4230/LIPIcs.MFCS.2016.76`:**
  - `Crossref`: HTTP `404`.
  - `OCv2`: HTTP `200`, **22/22** records fetched.
  - `S2 DOI`: HTTP `200`, **30/30** citers fetched (superset incl. **all key 2016–2025 ZX completeness/minimality works**, `Borun Shi 2018` Oxford thesis `CorpusId:53997683`, `Quanlong Wang 2018` PhD thesis `2209.14894`, `Backens–Perdrix–Wang 2020` `1709.08903`, `Vilmart 2018/2019` `1812.09114` / `LICS'19`, `Jeandel 2018` `1810.05377`, `Jeandel–Perdrix–Vilmart` `1903.06035`, `van de Wetering` `2012.13966`, `Poór–Booth–Carette` `2306.05204`, `Poór–Shaikh–Wang` `2405.10896`, `de Beaudrap` `2006.02557`, `Backens` PhD `1602.08954`).

## 4. OA Full-Text Scans (13 Papers — All Clean)

1. **`arXiv:2606.12383v3`** (Harry K. Stoltz, *"Minimality of the Stabilizer ZX Calculus"*, 2026, `.tex` 68,090 chars): stabilizer fragment only (proves `(B)` and red/green compact-structure coincidence necessary); `0` hits on `(K2)` / `e^{4iα}`.
2. **`arXiv:2608.14872v3`** (Harry K. Stoltz & Renaud Vilmart, *"Minimality of the Pure Qubit ZX Calculus"*, 2026, `.tex` 89,209 chars): works on Vilmart's ruleset `ZX_opt` (where `(K2)` is already obsolete/derivable via `(EU)`), proving `(B)` and `(I_g)` necessary (uses phase characters `t_x(α) = e^{i|x|α}` for `(B)`/`(I_g)`, NOT `(K2)` in `MFCS'16`); `0` hits on `(K2)`.
3. **`arXiv:2209.14894`** (Quanlong Wang, 2018 PhD thesis, *Completeness of the ZX-calculus*, `.tex` 599,743 chars): notes `(K2)` derivation is valid for stabilizer fragment only; `0` independence proofs of `(K2)`.
4. **`arXiv:1709.08903v6`** (Backens–Perdrix–Wang, *LMCS* 2020, *"Towards a Minimal Stabilizer ZX-calculus"*, `.tex` 130,267 chars): explicitly states *"The derivation of (K2) on the other hand is valid for the stabilizer fragment only"* and treats `(K2)` as needed for arbitrary angles.
5. **`arXiv:1812.09114`** (Vilmart 2018, `.tex` 86,050 chars) & **`hal-01963426` PDF** (Vilmart *LICS 2019*, 48,595 chars): derives `π`-commutation using Vilmart's stronger `(EU)` rule (not `MFCS 2016` ruleset); `0` hits on `MFCS'16` `(K2)` countermodel.
6. **`arXiv:1810.05377`** (Jeandel 2018, *Rational fragment*, `.tex` 139,143 chars): clean.
7. **`arXiv:1602.08954`** (Backens 2016 PhD thesis, `.tex` 390,071 chars): clean (`lem:pi-commutation` is a stabilizer lemma, not independence).
8. **`arXiv:1903.06035`** (JPV *LMCS* 2020, `.tex` 216,657 chars): clean.
9. **`arXiv:2012.13966`** (van de Wetering survey, `.tex` 282,455 chars): clean.
10. **`arXiv:2306.05204`** (Poór–Booth–Carette, *QPL'23*, `.tex` 141,251 chars): clean.
11. **`arXiv:2405.10896`** (Poór–Shaikh–Wang, *QPL'25*, `.tex` 114,047 chars): clean.
12. **`arXiv:2006.02557`** (de Beaudrap, *QPL'20*, `.tex` 188,882 chars): clean.

*(Note: `TARGET.md` also documents direct `.tex` checks of `1602.04744`, `1702.01945`, `1705.11151`, `2401.16225`.)*

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `'MFCS.2016.76'`, `'1506.03055'`, `'ZX-calculus K2'` -> all `counts={}`.
- **`lefttosolve.com`:** `q=MFCS.2016.76` -> HTTP `200`, `total=999` (unrelated fallback, e.g., `Green76`).
- **`hexagonmath.org`:** `MFCS.2016.76` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `MFCS.2016.76` -> HTTP `0` (read timeout — residual).
- **`hal.science`:** `1506.03055` -> HTTP `200`, `numFound=2` (Perdrix–Wang `hal-01361419` itself).
- **`datacite.org`:** `MFCS.2016.76` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `MFCS.2016.76` -> HTTP `200`, unrelated (`35346313`).
- **`GitHub`:** repos/issues `"MFCS.2016.76" OR "1506.03055"` -> `0` / `0`.
- **`arXiv API`:**
  - `au:Stoltz AND all:"ZX"` -> `2` (`2606.12383v3`, `2608.14872v3`, both scanned above).
  - `all:"ZX-calculus" AND all:"minimality"` -> `12` (no other `(K2)` independence paper).
  - `all:"ZX-calculus" AND all:"K2"` -> `0`.
- **`search_web` queries (8):**
  1. `"ZX-calculus" "K2" "necessary" OR "independent" OR "necessity" OR "non-derivable"`
  2. `"Perdrix" "Wang" "Supplementarity" "K2" OR "1506.03055" OR "MFCS.2016.76"`
  3. `"ZX-calculus" "minimality" "rules" "K2" OR "pi-copy" OR "copy" "Vilmart" OR "Backens" OR "Wang" OR "Jeandel"`
  4. `"Stoltz" "ZX-calculus" "K2" OR "minimality" OR "2026"`
  5. `"Bo-Run Shi" OR "Towards Minimality of Clifford + T ZX-Calculus" "K2"`
  6. `"Towards Minimality of Clifford+T ZX-Calculus" "independent" OR "necessary" OR "countermodel" OR "interpretation" "K2"`
  7. `"e^{4i" OR "exp(4i" "ZX-calculus" OR "K2" OR "spider"`
  8. `"Borun Shi" "Towards Minimality of Clifford+T ZX-Calculus" "pdf" OR "ora.ox.ac.uk" OR "cs.ox.ac.uk"` + `"Borun Shi" "K2'" ...` + `site:cs.ox.ac.uk "Towards Minimality of Clifford+T ZX-Calculus"`

## 6. Disclosed Residuals (Priority for Gate 3)

1. **HIGH-PRIORITY G3 CHECK — Borun Shi (2018), Oxford MMathCompSci thesis** (*"Towards Minimality of Clifford+T ZX-Calculus"*, supervised by Bob Coecke; `CorpusId:53997683`): `cs.ox.ac.uk/files/9985/student_thesis.pdf` returned `404`; search snippet confirms it replaces `(K2)` by singleton `(K2')` (for $\alpha = \pi/4$) and *"evaluates various models to establish the necessity and weaker independence results of several axioms within the calculus."* Fetch via ORA/cs.ox.ac.uk to verify whether it gives a countermodel proving `(K2)` / `(K2')` independent in `ZX+(Sup)` (even if in the Clifford+T fragment)!
2. **Other unread `S2` citers (13/30):** incl. `2404.07828` (*QPL'24*), `2304.03310` (*MFCS'24*), `2109.01076`, `2102.10984`, `2101.03608`, `Perdrix 2019 HDR` (`books/hal/Perdrix19`), `2401.12877`, `1902.03178`, `1901.10114`, `1706.02717`, `1702.00934`, `MFCS.2017.11` (cf. `1702.01945`).
3. **`Zenodo`** timed out (`HTTP 0`). **`OpenAlex`** (`$0` until `2026-12-25T04:40Z`).
4. **Scope note (already disclosed in `TARGET.md`):** Strict matrix equality (matching `MFCS'16` p. 76:3) and global-phase equality (for irrational $\alpha/\pi$); independence modulo arbitrary nonzero scalars (projective equality) is outside 1D character twists.
