# Gate 3 Independent Novelty & Prior-Art Scan — `brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint` (`watch-1`)

- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — zero prior proofs or disproofs of a left adjoint to the forgetful functor `U : CBIMod → BBIMod` across any morphism class)
- **Independence:** Strictly independent Gate 3 scan by `watch-1` (`watch-4` excluded); did **not** rely on prior Gate 2 PDFs or `notes/`.
- **Window (UTC):** `2026-12-27T08:23:35Z` – `2026-12-27T08:26:02Z` (per `date -u`; `< 60 min` freshness window for Gate 5)
- **Target:** `targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/` (`status: candidate`, `outcome: proved`, owner `scout-1`)
- **Target Source:** James Brotherston and Cristiano Calcagno, *Classical BI: Its Semantics and Proof Theory*, *Logical Methods in Computer Science* **6** (3:3), 2010, pp. 1–42 (`doi:10.2168/LMCS-6(3:3)2010`, `arXiv:1005.2340v2`, `lmcs:1014`).
- **Files Modified:** Only this file (`notes/novelty-gate3-watch-1.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and `CONTESTED.md` left untouched.

## 1. Publisher VoR & Self-Deposit Verification

- **Landing page:** `https://lmcs.episciences.org/1014` (`HTTP 200`, `72,612` B): `errat=0`, `corrigend=0`, `retract=0`, `addend=0`. **License discrepancy confirmed:** landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0` (`nonexclusive=1`, `by-nd=0`), whereas PDF p. 42 prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`).
- **Publisher VoR PDF:** `https://lmcs.episciences.org/1014/pdf` (`HTTP 200`, `%PDF-1.4`, `42` pp. == `pp. 1–42`, `has_p1=True`, `450,096` B, `129,002` u8 B, `119,227` ch, SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141`), matching `TARGET.md` byte-for-byte.
- **Self-deposit (excluded from non-self totals):** `https://arxiv.org/pdf/1005.2340v2` (`HTTP 200`, `%PDF-1.4`, `450,096` B, SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141`) — **byte-identical** to `vor_lmcs1014.pdf`.
- **Visual page verification (`PDF` pp. 1, 35, 42):**
  - PDF p. 1: masthead `LMCS Vol. 6 (3:3) 2010, pp. 1–42`, `Submitted Aug. 1, 2009`, `Published Jul. 20, 2010`.
  - PDF p. 35 (§5): verbatim open question confirmed (*"From a category-theoretic perspective, it would be interesting to see whether the obvious forgetful functor from CBI-models to BBI-models has a left-adjoint, which would give the truly canonical CBI-model corresponding to any BBI-model."*) — also immediately notes extending the Grothendieck completion to the relational setting.
  - PDF p. 42: `CC BY-ND 2.0` colophon confirmed.

## 2. Citation Graph, Local Dedup & Registries

| Source | Identifier / Query | Status | Result |
|---|---|---|---|
| **OpenAlex** | `W2151020813` (`10.2168/LMCS-6(3:3)2010`) | `HTTP 200` | `cited_by=31` (`2026:1, 2024:1, 2022:1, 2021:7, 2020:1, 2019:2, 2018:3, 2016:1, 2015:5, 2014:5, 2013:1, 2012:1`), `is_retracted=False` (`filter=cites:` skipped) |
| **OpenAlex searches** | `"Classical BI Brotherston Calcagno"`, `"left adjoint CBI BBI models"`, `"Docherty Bunched Logics Models"` | `HTTP 200` | Surfaced `ucl_docherty19.pdf` (Docherty 2019 PhD thesis!), `arXiv:2608.07203` (Aug 2026), `LIPIcs.CSL.2015.325`, `arXiv:1709.07063`, `arXiv:2008.09231`, `arXiv:2102.00329`, `LIPIcs.LICS.2026.46` |
| **OpenCitations v2** | `10.2168/LMCS-6(3:3)2010` | `HTTP 200` | `19/19` rows resolved via OpenAlex single-work API (incl. Brotherston–Kanovich 2010, Brotherston 2012, Brotherston–Villard 2014, Larchey-Wendling 2010/2014, Docherty–Pym 2018/2019, Jipsen–Litak 2021, Frumin et al. 2022, Gheorghiu–Marin 2021, Bannister–Höfner–Struth 2021, Galatos–Jipsen 2020, van den Heuvel 2024) |
| **Crossref / S2** | `10.2168/LMCS-6(3:3)2010` | `CR 429` / `S2 429` | Stopped cleanly |
| **zbMATH Open** | `10.2168/LMCS-6(3:3)2010` | `HTTP 200` | `Zbl 1200.68135` (internal ID `5789397`, `year=2010`, `refs=0`) |
| **5-way local dedup** | `targets/*/TARGET.md`, `RESULTS.md`, `CONTESTED.md` | `0` siblings | Self only (`brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint`) |
| **`tools/novelty_grep.py`** | `202` files (truncated at 35 lines) | `0` relevant hits | Noise (`RecBitsValid`, `encBits`) |
| **isitsolved.com** | `"Brotherston Calcagno"`, `"Boolean BI"`, `"left adjoint BBI"` | `{}` / `open:12,report:62` / `{}` | `0` matching (sensitivity, nonlinearity, Courtade–Kumar) |
| **lefttosolve.com** | `Classical BI` / `BBI` | `HTTP 200` (`30` / `0`) | `0` matching |
| **hexagonmath.org** sitemaps | `10,966` URLs (`hx_sm_0..5.xml`) | `HTTP 200` | `0` matches (`brotherston\|calcagno\|bunched\|1005\.2340\|cbi[-_]bbi\|docherty`) |
| **HAL** | `"CBI" AND "BBI" AND (adjoint OR bunched)` | `HTTP 200`, `numFound=1` | `hal-00607786` (Larchey-Wendling 2010 Minsky-machine simulation) |
| **Zenodo** | `"Classical BI" "BBI" adjoint` | `HTTP 200`, `total=2,786` | Top 4 noise (Benthic Biotic Indices, brain-to-brain interface) |
| **DataCite** | `"Classical BI" AND "BBI"` | `HTTP 200`, `total=2` | `arXiv:2608.07203` & `LMCS-15(1:27)2019` — **both PDFs scanned below** |
| **GitHub** | issues (`1005.2340` / `LMCS-6(3:3)2010`) | `HTTP 200`, `2` | `facebookresearch/atlas-lean#60996` & `#9321` (unrelated) |

- **Web searches (`4` queries):** checked Brotherston–Calcagno, Docherty, Larchey-Wendling, Galmiche, Courtault, Park–Seo–Park, Jipsen, Kowalski, and Pym (2010–2026); `0` proofs/disproofs of a left adjoint to `U : CBIMod → BBIMod`.

## 3. Scanned Disjoint Non-VoR Non-Self OA PDFs (`8` PDFs, incl. Docherty 2019 UCL Thesis)

All `8` PDFs verified `%PDF-1.x`, `has_p1=True`, SHA-256 distinct from each other and from the VoR/byte-identical self-deposit (`a7603061...c141`), extracted via `PDFKit` (`extract_bin`), and scanned for `adjoint`, `forgetful`, `CBI`, `BBI`, `brotherston...calcagno`/`1005.2340`, `grothendieck`, `free CBI`/`canonical CBI`, and `p-morph`/`bounded morph`.

| File | Header | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Paper & Scan Result |
|---|---|---:|---:|---:|---:|---|---|
| `ax_1709_07063.pdf` | `%PDF-1.4` | 40 | 591,256 | 158,313 | 152,829 | `1d5f0535a67f646cd57cb17444af20c29a9f2b15e13192eff4ecc3b170aca179` | Jipsen & Litak (2017/2021), *An Algebraic Glimpse at BI and Separation Logic*. `forgetful=0`, `free_cbi=0`, `cbi=0`, `bc10=2` (examples only). |
| `ax_2008_09231.pdf` | `%PDF-1.4` | 44 | 629,021 | 178,573 | 164,743 | `49617fdd83d0cbd42f2a2f41da727bd3bef893d3cbedbd3ded440e965eb1f21c` | *A Bunched Logic for Conditional Independence* (2020/2021). `forgetful=0`, `cbi=0`, `bbi=0`, `free_cbi=0`. |
| `ax_2010_08352.pdf` | `%PDF-1.4` | 21 | 277,361 | 56,512 | 51,403 | `931efa5db6be1fc70d94c881e4e1336090d455dd868c91f240740bb7f92295cc` | Gheorghiu & Marin (2020/2021), *Focused Proof-search in BI*. `adjoint=0`, `forgetful=0`, `cbi=0`, `bbi=0`. |
| `ax_2102_00329.pdf` | `%PDF-1.5` | 52 | 1,070,876 | 203,390 | 186,926 | `7df41bbaca7b5be548db9b7fc65d91dd7bba3ee68a58a42af9dd17b5594c8490` | *A Quantum Interpretation of Bunched Logic & QSL* (2021). `forgetful=0`, `cbi=0`, `bbi=0`, `bc10=0`. |
| `ax_2209_05421.pdf` | `%PDF-1.5` | 51 | 1,071,146 | 181,696 | 152,053 | `e0f057452befabebb03daf43827fc67cd4a2ce58acaf465d1ff29eea0a5ddbc6` | Frumin, D'Osualdo, van den Heuvel, Pérez (2022), *A bunch of sessions*. `forgetful=0`, `cbi=0`, `bbi=0`, `bc10=2`. |
| `ax_2608_07203.pdf` | `%PDF-1.7` | 30 | 449,836 | 79,166 | 71,697 | `c8bf0ea027955ac057ff2a80c5521bebc752677ae9474818259d9aaf8cec34ee` | *Embedding Modal Logics into Logics of Bunched Implications* (Aug 2026). Embeds `BiBBI`/`CBI` into `S4`; `forgetful=0`, `free_cbi=0`, `adjoint=1` (co-implication `\*`). |
| `lmcs_5284.pdf` | `%PDF-1.5` | 51 | 742,393 | 166,654 | 156,520 | `e6db44d461a6860985aa07ee89325ab04c78fa4f62c27cfe5ed9cde5c3906779` | Docherty & Pym (2019), *Stone-Type Dualities for Separation Logics* (*LMCS* 15(1:27)). `forgetful=0`, `free_cbi=0`; `adjoint=26` are residuated connectives/`∃,∀`. |
| `ucl_docherty19.pdf` | `%PDF-1.5` | 245 | 1,266,576 | 550,505 | 522,936 | `b636f9a3f422279788599c0bb093a99507721b3296aea9ee1d87c1eaf440dc57` | **Simon Docherty (2019 UCL PhD Thesis), *Bunched Logics: A Uniform Approach*.** Closes G2 thesis residual! `forgetful=0`, `free_cbi=0`, `adjoint=30` (connectives/quantifiers only; `groth=1` = Grothendieck sheaves). |

- **Totals (`G3_NON_SELF`, 8 PDFs):** `534` pp., `6,098,465` PDF B, `1,574,809` u8 B, `1,459,107` chars.
- **Totals (`INCL_VOR`, 9 PDFs):** `576` pp., `6,548,561` PDF B, `1,703,811` u8 B, `1,578,334` chars. *(VoR `vor_lmcs1014.pdf` is byte-identical to `ax_self_1005_2340v2.pdf`, counted once.)*

## 4. Disclosed Residuals & Coverage Limits

- **Rate limits & timeouts (not bypassed):** Crossref `429`, Semantic Scholar `429`, OpenAlex `filter=cites:` skipped, `lipics_csl15_325.pdf` (`LIPIcs.CSL.2015.325`) timeout.
- **Closed-access / unretrieved citers:** Brotherston–Kanovich (*LICS 2010*), Brotherston (*Studia Logica* 2012), Brotherston–Villard (*POPL 2014*), Larchey-Wendling (*ENTCS* 2010, *JLC* 2014 `hal-01256932` not fetched), Hóu–Tiu–Goré (2013), Staton–Uijlen (2015), Peterson (2016), Bannister–Höfner (2018), Bannister–Höfner–Struth (2021), Galatos–Jipsen (2020), van den Heuvel (2024 diss.).
- **Unchecked indices:** MathSciNet, Google Scholar, DBLP full-text, `mathdiscoveries`.
