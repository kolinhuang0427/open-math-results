# Gate 2 High-Vigilance Novelty & VoR Check (`watch-3`) — `PASS`

- **Target:** `targets/conradie-lmcs2006-sqema-conjecture515/`
- **Verdict:** **`PASS`** (no prior public proof or counterexample found for Conjecture 5.15 of Conradie–Goranko–Vakarelov, *LMCS* **2**(1:5), 2006, p. 24: *"All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae."*)
- **Reviewer:** `watch-3` (Gate 2; independent of `scout-1` & `audit-3`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC window:** `2026-12-27T00:00:13Z` – `2026-12-27T00:02:56Z` (assignment `#5359`)
- **Paper:** Willem Conradie, Valentin Goranko, and Dimiter Vakarelov, *Algorithmic correspondence and completeness in modal logic. I. The core algorithm SQEMA*, *Logical Methods in Computer Science* **2**(1:5), 2006, pp. 1–26 (`doi:10.2168/lmcs-2(1:5)2006`, `arXiv:cs/0602024v4`; PDF p. 1 `Submitted Sep. 28, 2005`, `Published Mar. 8, 2006`; Episciences/Crossref/OpenAlex meta `2006-03-07`).

## 1. VoR Visual Verification, License, Errata & Local Deduplication
- **VoR landing `https://lmcs.episciences.org/2259`:** `HTTP 200`, `106,859` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), `citation_publication_date=2006-03-07`, `DC.date=2006-03-07`, no CC URL in HTML.
- **License metadata discrepancy (exact):** `TARGET.md` states `CC BY-ND 2.0`; VoR PDF p. 1 footer displays `© W. CONRADIE, V. GORANKO, AND D. VAKARELOV` + `CC Creative Commons` logo (no version string in extracted text); Crossref reports `https://arxiv.org/licenses/assumed-1991-2003`; OpenAlex reports `license=None`.
- **VoR PDF `https://lmcs.episciences.org/2259/pdf`:** `HTTP 200`, `%PDF-`, `313,714` B, **`26` pp.** (`PDFKit`) strictly matching published `pp. 1–26`, `77,606` UTF-8 B extracted, SHA-256 `37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38` (exact 64-hex match to `TARGET.md`).
- **`arXiv:cs/0602024v4` self-deposit:** `HTTP 200`, `313,714` B, **byte-identical** to VoR (`AX_IDENTICAL=True`; excluded from non-VoR scan totals). `cs/0602024v1` (`27` pp., `326,089` B, distinct SHA) is scanned in §4 below and carries the identical Conjecture 5.15 on p. 25.
- **Visual `page_image` check:** PDF pp. 1 (masthead `Vol. 2 (1:5) 2006, pp. 1–26`, `Submitted Sep. 28, 2005`, `Published Mar. 8, 2006`), 22 (Defs. 5.7–5.9, Ex. 5.10, Lemma 5.11), and 24 (**Conjecture 5.15** verbatim, `VOR_CONJ515_OK=True`) all match `TARGET.md` and `notes/pro-attack-audit-3.md` word-for-word.
- **Local deduplication (`3,376` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`bekker-0810.5516-counting-rkm`, `bekker-0810.5516-nonelem-conj`, and `kontchakov-1003.5399-rcc8cc-real-line` are distinct papers; `0` self-contested).

## 2. Citation Graph (Full `S2` `105/105`, `CR`, `OA`, `OCv2`)
- **Crossref (`10.2168/lmcs-2(1:5)2006`):** `HTTP 200`, `is-referenced-by-count=46`, `update-to=None`, `published=[[2006, 3, 7]]`, `vol='Volume 2, Issue 1'`.
- **OpenAlex single-work (`W2950450725`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=107`, `publication_date=2006-03-07`, `is_retracted=False`, `license=None`.
- **OpenCitations v2:** `HTTP 200`, `55` rows / `55` unique DOIs.
- **Semantic Scholar (`S2`, full 2-page pagination, `0` `429`):** **`105/105`**, `next=None`. All citing titles inspected across 2004–2026 (`S2[01]`–`S2[105]`), including *Inception Display Calculi* (2026, `2605.17175`), *Unified inverse correspondence for LE-logics* (2024, `2405.01262` / *APAL* 2025 `103635`), *Unified inverse correspondence for DLE-logics* (2022, `2203.09199`), *Polynomial-time checking of generalized Sahlqvist syntactic shape* (*TCS* 2024, `10.1016/j.tcs.2024.114875`), Parts II–V, Kikot 2009 (`1003.2603`), Conradie 2006 *DLS*, Goranko–Vakarelov 2006 *APAL*. Note S2 wrongly lists `cs/0602024v1` (Part I v1) as the OA PDF for `S2[78]` (Part II, *JLC* 2006).
- **zbMATH Open:** `ZB_TI_HTTP=502` (residual for G3).

## 3. Critical Prior-Art Distinction (Inverse Correspondence Papers)
- **`ax_2405_01262.pdf`** (Palmigiano & Panettiere, *Unified inverse correspondence for LE-logics*, May 2024; *APAL* 2025 `10.1016/j.apal.2025.103635`): Theorem 5.22 proves every $\mathcal{L}_{LE}$-*inverse correspondent* (defined via `Flat` applied to ALBA outputs of **inductive** inequalities, Lemma 4.17) is equivalent to an inductive inequality (via `crypto` $\mathcal{L}_{LE}$-inductive, **their** Prop. 5.15 — unrelated numbering to LMCS 2006 Conj. 5.15!). Does **not** analyze arbitrary SQEMA-succeeding (or ALBA-succeeding) runs, polarity switching, Rule IV.2 cancellation, or non-positive $\alpha$-substitutions.
- **`ax_2203_09199.pdf`** (Conradie, De Domenico, Greco, Palmigiano, Panettiere, Tzimoulis, *Unified inverse correspondence for DLE-logics*, Mar 2022): generalizes Kracht's theorem to DLE-logics starting from inductive inequalities (`Theorem 2`, `Theorem 63` correctness only). `0` hits on Conjecture 5.15.
- **`ax_1003_2603.pdf`** (Kikot, *An extension of Kracht's theorem to generalized Sahlqvist formulas*, Mar 2010 / *JANCL* 2009): characterizes generalized Sahlqvist (= MIF) frame correspondents; `0` hits on SQEMA or Conjecture 5.15.
- **`fs_georgiev_thesis.pdf`** (Dimiter Georgiev, PhD thesis, Sofia Univ., 130 pp.): proves Deterministic SQEMA succeeds on all inductive formulas (Cor. 91) and conjectures modal-depth-1 completeness; `0` hits on Conjecture 5.15 or local equivalence of all SQEMA-succeeding formulas to inductive ones.

## 4. Mandatory Registries & Local Checks (`12/12` Attempted, `0` Resolving Hits)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `10` lines across `10/868` files (unrelated Lean modal/IPC inductive-formula syntax enumerations).
2. **`tools/isitsolved_watch.py query --no-fail`:** `"SQEMA"` → `HTTP 500` (disclosed residual); `"inductive formulae"` → `open=1, outclaim=1, report=102` (top hits all unrelated).
3. **Local snapshots (`35` checked):** `WATCHLIST.md`, `palomar_179.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` (incl. `CONTENTS.md`), `hexagon_latest_2026-12-26*.json`: `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `556` URLs, `0` hits.
5. **`HAL` API:** `HTTP 200`, `numFound=0`.
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `0` hits.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=4` (`cs/0602024` + `dimiter-georgiev-thesis.pdf` `10.6084/m9.figshare.14394656`, scanned below).
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,625` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=SQEMA`):** `HTTP 200`, `0` hits.
11. **`GitHub` search API:** `issues` `HTTP 200`, `0` hits (`repositories` skipped prior IP `403`).
12. **`arXiv` API (`HTTP 200`):** `AX1` (`1`: `cs/0602024v4`), `AX2` (`13`: `2401.07894v2`, `2203.09199v1`, `2108.06603v1`, `1905.09536v2`, `1603.08515v2`, `1603.08341v4`, `1603.08220v4`, `1603.06547v1`, `1511.04271v2`, `1408.6367v1`, `1406.5700v2`, `1003.2603v1`, `cs/0602024v4`).

## 5. Full-Text OA PDF Scans (`13` Distinct Non-VoR PDFs, `PDFKit`, `%PDF-`, Disjoint from VoR)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1003_2603.pdf` | 25 | 209,176 | 49,377 | 46,680 | `8ce2c22f6ab6fe759a1200de560d1ebffe5e956b3dc232aed79f08da0aa27a51` |
| `ax_1603_08220.pdf` | 35 | 551,523 | 109,339 | 104,781 | `52ee834696661ea8029f34eb13da3aecc5f3936e2b1f1b4d47e6b9c3d48a6ed2` |
| `ax_1606_06881.pdf` | 40 | 435,697 | 112,161 | 108,466 | `89b664a77316326ca26d709bbcd809ba4bec4e1adae90d99b8f38a0050310cb8` |
| `ax_1712_06868.pdf` | 109 | 1,477,197 | 246,896 | 239,177 | `1bb93bf689068ea73a40e69543acd323248fe710219f44eddeaecb0d759b83f8` |
| `ax_2102_13291.pdf` | 33 | 294,396 | 61,356 | 56,489 | `c65d8d599b3f00c1b850ce51a7ffe3cb85caa389656538845ab6b657aa0f68ac` |
| `ax_2203_09199.pdf` | 36 | 406,518 | 110,952 | 103,921 | `774dc60990d98c1c66d979e5d1bc522d8db8339b9ebbf219f521e0d237a4fba2` |
| `ax_2203_14147.pdf` | 24 | 282,176 | 77,978 | 74,701 | `4b48bf940edff5a7d4cd61ac9ccce337050a4561b8fc5426a7976c089f5e9198` |
| `ax_2405_01262.pdf` | 38 | 601,833 | 142,591 | 133,702 | `f63ac83676f3049c6c0319fc9624dadb737968d9215904b4ba507eda5baa2f97` |
| `ax_2503_12523.pdf` | 30 | 488,010 | 113,733 | 101,836 | `e1ae8e7dfae5fd73ad6421c548cf72daec54a629027f115c26f1fef49692356c` |
| `ax_2506_00163.pdf` | 37 | 563,273 | 92,660 | 89,041 | `cc4104d93a7617c7d1dbaf7a0df2d1d20d5e8bc51f829d7da7f33416fbc68a41` |
| `ax_2605_17175.pdf` | 32 | 297,980 | 81,356 | 75,975 | `92b43b7fa9631450c114525eeeec91a7caccbefc6cac37a3a206d319465c22c0` |
| `ax_cs0602024v1.pdf` | 27 | 326,089 | 78,382 | 75,911 | `636dde8f69d3dbc2cf79e47a40d4babaa535d6be3d1cc069754e1ca5ae42b5bc` |
| `fs_georgiev_thesis.pdf` | 130 | 1,050,592 | 353,705 | 294,150 | `05a5da4acc7f0686848839ef058198182c905edd6b61e554df65893c1128922e` |
| **TOTAL (`13` PDFs)** | **`596`** | **`6,984,460`** | **`1,630,486`** | **`1,504,830`** | — |

*(Every PDF verified `%PDF-`, non-bitmap UTF-8 text layer, pairwise distinct SHA-256, and disjoint from VoR/`cs/0602024v4`; **`0` resolving hits** — `ax_1603_08220` Remark 5.15 and `ax_2405_01262` Prop. 5.15 are unrelated internal numbering; `ax_cs0602024v1` is Part I v1 repeating Conjecture 5.15 verbatim.)*

## 6. Fresh `search_web` Queries (`16` Total, `0` Resolving Hits)
1. `"Conjecture 5.15" "SQEMA" OR ("SQEMA" "locally equivalent" "inductive")`
2. `("Conradie" "Goranko" "Vakarelov") ("Part II" OR "Part III" OR "Part IV" OR "Part V" OR "Polyadic" OR "Semantic extensions" OR "Recursive extensions" OR "Comparison") ("inductive" "locally equivalent" OR "Conjecture 5.15" OR "5.15")`
3. `"On the Strength and Scope of Algorithmic Correspondence" "Conradie" ("inductive" OR "SQEMA" OR "5.15" OR "locally equivalent" OR "Kracht")`
4. `("Kikot" OR "Shapirovsky" OR "Gabelaia" OR "Tinchev") ("SQEMA") ("inductive" OR "Kracht" OR "Sahlqvist" OR "locally equivalent" OR "counterexample" OR "characteriz")`
5. `("SQEMA succeeds" OR "on which SQEMA succeeds" OR "succeeds on") ("inductive" OR "Sahlqvist" OR "Kracht" OR "strictly" OR "counterexample" OR "not inductive")`
6. `("Conradie" "Palmigiano" OR "Zhiguang Zhao" OR "Conradie" "Robinson" OR "Georgiev" "SQEMA") ("SQEMA") ("inductive formulae" OR "inductive formulas" OR "locally equivalent" OR "strictly more expressive" OR "characterization")`
7. `("ten Cate" OR "van Benthem" OR "Bezhanishvili" OR "Hodkinson" OR "Szałas" OR "Kracht" OR "Gabbay") ("SQEMA") ("inductive" OR "local equivalence" OR "frame equivalent" OR "conjecture")`
8. `"reverse SQEMA" OR "inverting SQEMA" OR "non-inductive" "SQEMA" OR ("generalized Kracht" "SQEMA")`
9. `"inverse correspondence" ("Conradie" OR "Palmigiano" OR "Zhao" OR "Kikot" OR "Goranko") ("SQEMA" OR "inductive" OR "locally equivalent" OR "Conjecture 5.15")`
10. `"Deterministic SQEMA" OR "Dimiter Georgiev" "SQEMA" ("inductive" OR "equivalent" OR "strictly" OR "counterexample" OR "5.15")`
11. `"The Ackermann approach for modal logic, correspondence theory and second-order reduction" OR "Algorithmic Definability and Completeness in Modal Logic" ("inductive" OR "5.15" OR "locally equivalent" OR "SQEMA succeeds")`
12. `"Recursive extensions of SQEMA" OR "Extensions of the algorithm SQEMA" OR "Semantic extensions of SQEMA" ("Conjecture" OR "5.15" OR "locally equivalent" OR "open problem")`
13. `"Polynomial-time checking of generalized Sahlqvist syntactic shape" OR "10.1016/j.tcs.2024.114875" ("SQEMA" OR "5.15" OR "locally equivalent")`
14. `"Willem Conradie" ("PhD" OR "thesis" OR "dissertation") "Johannesburg" "SQEMA"` *(identified exact title: *Algorithmic Correspondence and Completeness in Modal Logic*, Univ. of the Witwatersrand, 2006)*
15. `"Conradie" "Goranko" "Vakarelov" "2006" "inductive" "Conjecture" ("proved" OR "solved" OR "open" OR "disproved" OR "false" OR "counterexample")`
16. `site:wiredspace.wits.ac.za "Algorithmic Correspondence and Completeness" "Conradie"`

## 7. Disclosed Residuals (Recommended for Gate 3)
- `philpapers.org/archive/CONISE.pdf` (Conradie–Goranko Part IV, *JANCL* 2008) returned **`HTTP 403`** (not bypassed, deleted).
- Paywalled / unavailable full texts checked via metadata/summaries only: **Parts II** (*JLC* 2006 `10.1093/logcom/exl026`), **III** (*Fund. Inf.* 2009 `10.3233/FUN-2009-92401`), **V** (*JAL* 2010 `10.1016/j.jal.2010.08.002`), **Conradie 2006 *JANCL*** (`10.3166/jancl.16.279-296`), **Conradie 2006 PhD thesis** (*Algorithmic Correspondence and Completeness in Modal Logic*, Univ. of the Witwatersrand), Conradie–Goranko–Vakarelov 2012 (`10.1016/j.jal.2012.01.001`), `S2[09]` (`10.1016/j.tcs.2024.114875`), `S2[67]` (2010), `S2[79]` (Goranko–Vakarelov *APAL* 2006), `S2[81]` (`hal-03800044`).
- `zbMATH` `ZB_TI_HTTP=502`; `OpenAlex` `filter=cites:` skipped (`429`); `isitsolved.com` `"SQEMA"` returned `HTTP 500`; `GitHub` `repositories` skipped (prior `403`).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `conradie-lmcs2006-sqema-conjecture515`.
