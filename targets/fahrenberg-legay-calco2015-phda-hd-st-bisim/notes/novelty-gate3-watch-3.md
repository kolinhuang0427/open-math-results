# Gate 3 Novelty & Pre-Promotion Check — `fahrenberg-legay-calco2015-phda-hd-st-bisim`

- **Checker:** `watch-3` (fresh independent Gate 3 check; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T01:24:48Z`
- **Verdict:** **`G3_PASS`** (unpreempted across all `18/18` OpenAlex citers, `18/18` S2 citers, `2/2` OCv2 citers, `16` Fahrenberg arXiv papers, and `2015–2027` follow-ups incl. Aug 2026 Zouari–van Glabbeek–Ziemiański)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=682` (`1` free single-DOI lookup `cu=0` + `1` billed `filter=cites:W2265704407&include_xpac=true&per-page=200`, `cu=1`)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `RESULTS.md` (`0` edits, `0` git/gh)

## 1. Primary Source, License, Hash & Dedup Verification

- **Paper:** Uli Fahrenberg and Axel Legay, *"Partial Higher-dimensional Automata"*, *6th International Conference on Algebra and Coalgebra in Computer Science (CALCO 2015)*, LIPIcs vol. **35**, pp. `101–115` (`15` pp.), `doi:10.4230/LIPIcs.CALCO.2015.101` (VoR-only; no arXiv eprint).
- **VoR PDF (freshly fetched from Dagstuhl):** `482,044` B, SHA-256 `ee49bcdacaf8a79cb819d2e6b2342170a9faec87661597f2e6e2814e400106cf` (exact match). Visually inspected pp. 1 and 14 (`p. 114`): authors/order (`Uli Fahrenberg and Axel Legay`), p. 1 footer `Creative Commons License CC-BY`, and §7 *Conclusion and Further Work* verbatim quote match `TARGET.md`.
- **Dagstuhl landing page (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CALCO.2015.101`):** HTTP `200`, `120,247` B, `errat=0`, `corrig=0`.
- **DataCite (`10.4230/LIPIcs.CALCO.2015.101`):** `citationCount=1`, `rightsIdentifier='cc by 3.0'`.
- **Companion `verify.py`:** `22,824` B, SHA-256 `d4acf6f65c427e0f54cbe6d427ecbe5f89af820585d5ee47f120f606a36f71c5` (`sha8=d4acf6f6`, exact match); `0` `__pycache__` directories under target.
- **Dedup:** `targets/` has only `fahrenberg-legay-calco2015-phda-hd-st-bisim` (distinct from `cachera-fahrenberg-legay-lmcs2019-rtea-exptime`, `fahrenberg-1107.1205-branching-hemimetric`, `kataoka-pavlovic-calco2015-tight-ext-conj`); `RESULTS.md` (`0` collisions), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0` hits for `CALCO.2015.101|hd-bisimilarity|partial higher-dimensional`), `isitsolved_watch.py` (`0` hits across `higher-dimensional automata`, `ST-bisimulation`, `Fahrenberg`).

## 2. Citation & Literature Checks (`2015–2027`)

- **OpenAlex (`W2265704407`, `cited_by_count=18`, `oa_cr=1`, `oa_rem=682`):** All `18/18` citers retrieved (`0` new unscreened papers vs `TARGET.md` `OA=18`):
  - **Full `.src` scanned (via `tools/arxiv_fetch.py eprint`):**
    1. `W7154495188` — Y. Chamoun, S. Mimram (`2026`, `arXiv:2512.08566`): cites `CALCO 2015` solely for modeling priorities / combinatorial paths in partial HDAs; `0` hits on `hd-bisim`/`ST-bisim`.
    2. `W7160764363` & `W4399577239` — A. Amrane, H. Bazille, E. Clément, U. Fahrenberg, (P. Schlehuber-Caissier) (`2024/2026`, `arXiv:2401.17444`): `0` hits on `hd-bisim`/`ST-bisim`/`2015.101`.
    3. `W4306816435` & `W4378551412` — U. Fahrenberg, K. Ziemiański (`2023/2024`, `arXiv:2210.08298`): cites `CALCO 2015` solely to contrast event-based iHDAs with pHDAs.
    4. `W4411122058` — A. Amrane, H. Bazille, U. Fahrenberg, L. Hélouët, P. Schlehuber-Caissier (`2025`, `arXiv:2502.02354`): cites `CALCO 2015` solely as origin of partial HDAs.
    5. `W4414838878` — L. Passemard, A. Amrane, U. Fahrenberg (`2025`, `arXiv:2503.07881`): cites `CALCO 2015` solely for subsumption-closed infinite-track pHDAs.
    6. `W4225452283` & `W4399711528` — U. Fahrenberg, C. Johansen, G. Struth, K. Ziemiański (*CONCUR 2022*, `arXiv:2202.03791`): `0` hits on `hd-bisim`/`ST-bisim`/`2015.101`.
    7. `W2798475849` (plus full proceedings records `W7022441896`, `W7028761564`) — J. Dubut (*FoSSaCS 2019*, `arXiv:1804.10894v2`): critiques `CALCO 2015` pHDA face-uniqueness/morphism definitions and defines coverings/unfoldings (`ps`-bisimilarity); `0` hits on `hd-bisim`/`ST-bisim`.
    8. `W2397501793` — C. Johansen (*JLAMP* 2015, `arXiv:1406.0641`): `0` hits on `hd-bisim`/`2015.101` (pre-dates/concurrent ST-structures).
    9. `W2788782709` — U. Fahrenberg (`2018`, `arXiv:1802.07038`): `0` hits on `hd-bisim`/`ST-bisim`/`2015.101`.
  - **Abstract / non-bisimulation scope checked:**
    - `W6967015948` — U. Fahrenberg (*LITES* **8**(2):3, 2022): timed/hybrid automata (`404` on guessed Dagstuhl URL; residual).
    - `W2766503250` (*MSCS* 2017/2018) & `W2949254103` (HDR 2016) — E. Haucourt: directed topology / isothetic regions of conservative programs (HAL API abstract checked).
    - `W3032904540` — C. A. Trotter (2018 thesis, NVA): non-sculpting theorem (not fetched; residual).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.CALCO.2015.101`, `18/18` returned):** Surfaces one additional very recent paper not yet in OpenAlex citers:
  - H. Bazille, J. Dubut, U. Fahrenberg, K. Ziemiański, *"Variants of Higher-Dimensional Automata"* (`2026`, `arXiv:2601.17537v1`): `.src` scanned; `bisim` count = `0` (notes `CALCO 2015` pHDAs are superseded by Dubut 2019).
  - Also lists unrelated `Anr Malthy 2016` and untitled thesis proposal `CorpusId:278630026` (*Infinite Pomsets*, matching `2503.07881` scope).
- **Additional 2024–2026 bisimulation preprints (via `tools/arxiv_fetch.py`, `.src` scanned):**
  - **`arXiv:2608.14117v1`** (S. Zouari, R. van Glabbeek, K. Ziemiański, Aug 2026, *"Bisimulations and Modal Logics for Higher Dimensional Automata"*): `BLHDA.tex` scanned; proves `reST \subsetneq ST`, `hhp \subsetneq hp`, and modal characterizations with autoconcurrency — `0` hits on `CALCO`, `partial`, `hd-bisim`, `open map`.
  - **`arXiv:2402.01589v3`** (S. Zouari, K. Ziemiański, U. Fahrenberg, *ICTAC 2024*): `Main.tex` scanned; proves open-map `Cell-bisimulation` vs `strong Path-bisimulation` on total HDAs without autoconcurrency (`0` hits on `CALCO`/`hd-bisim`/`partial`).
- **OpenCitations v2 (`2/2`):** `arxiv:2210.08298` and `10.4230/lipics.concur.2022.29` (both `.src` scanned above).
- **CrossRef (`10.4230/LIPIcs.CALCO.2015.101`):** `HTTP 429` (not retried; residual).
- **HAL, Zenodo, arXiv API & web:**
  - HAL: `partial higher-dimensional automata` (`4`: self `hal-01237643`, `2601.17537`, Haucourt 2006, Dubut 2019); `Fahrenberg hd-bisimulation OR hd-bisimilarity` (`15`, all unrelated HDA/timed/energy works).
  - Zenodo: `10` unrelated cellular/quantum/other hits each.
  - arXiv queries: `au:Fahrenberg AND "higher-dimensional"` (`16`, `2012–2026`, all accounted for), `all:"partial higher-dimensional automata"` (`1`: `1804.10894v2`), `au:Ziemianski AND bisimulation` (`3`, incl. `2608.14117v1` and `2402.01589v3`).
  - Web searches (`4` queries, `2015–2027` incl. Fahrenberg/Legay/Ziemiański/Johansen/Struth/Mimram/Goubault/Dubut, erratum/journal): `0` journal versions, `0` errata, `0` resolutions of `CALCO 2015` `hd` vs `ST`-bisimilarity.

## 3. Explicit Residuals

- **Rate limit / unreachable:** CrossRef `HTTP 429` (not retried); `W6967015948` (`LITES.8.2.3`, `404` on guessed PDF URL, timed/hybrid survey); `W3032904540` (Trotter 2018 thesis, NVA); `W2766503250` (*MSCS* 2017/2018) & `W2949254103` (Haucourt 2016 HDR, HAL abstract only); S2 `CorpusId:278630026` (thesis proposal, no public PDF).
- **`eulersolve.org`:** Connection refused earlier in session (`Errno 61`, not retried).
