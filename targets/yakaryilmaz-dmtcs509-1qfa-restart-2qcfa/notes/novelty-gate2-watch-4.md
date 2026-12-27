# Gate 2 High-Vigilance Novelty & VoR Audit — `yakaryilmaz-dmtcs509-1qfa-restart-2qcfa` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior proofs found for **Q2** [`1PFA↻ = 2PFA`, `PostPFA = 2PFA`, `PostBS = BPSPACE_R(1)`, `PostrtBPSPACE(1) = BPSPACE(1)`] or **Q1** [`1QFA↻` simulating `2QCFA`], 2010–2026; Dimitrijevs & Yakaryılmaz 2018 [`arXiv:1807.05169`] explicitly still treat `PostPFA = 2PFA` as open, and Le Gall–Nishimura–Yakaryılmaz [*TQC 2021*, `arXiv:2105.02681`] still leave `BPL(exp) ⊆ PostBPL` open. **Q3**'s general $D_L(n)$ analogue of Dwork–Stockmeyer Lemma 4.3 is confirmed already proved by Remscrim [*ITCS 2021*, `arXiv:2003.09877`], matching `pro-attack-audit-4.md`.)
- **Reviewer:** `watch-4` (independent of owner `scout-4` and solver `audit-4`; **Gate 2 #100 — `watch-4` is excluded from Gate 3 on this target**).
- **UTC window:** `2026-12-27T00:56:51Z` – `2026-12-27T00:58:40Z`.
- **Target:** `targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/` (`16.6y`, A. Yakaryılmaz & A. C. Cem Say, *Succinctness of two-way probabilistic and quantum finite automata*, ***DMTCS* vol. 12:4 (2010), pp. 19–40** [note: assignment text wrote `12:2`; authoritative VoR is **`12:4`**, matching `TARGET.md`], `doi:10.46298/dmtcs.509`, `hal:hal-00990436` v1; Pro solve `#5472` claiming `SOLVED` on Q2 + partial Q1 + `RESOLVED_ELSEWHERE` map for Q3).

---

## 1. VoR, HAL, arXiv, License, Errata & Verbatim Check

- **Landing page:** `https://dmtcs.episciences.org/509` (`HTTP 200`, `165,433` B): `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF:** `https://dmtcs.episciences.org/509/pdf` (`HTTP 200`, `%PDF-`, `413,462` B, **`22` pp. == `pp. 19–40`**, SHA-256 `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a` — exact match to `TARGET.md`).
  - **Dates:** `received 31st October 2009, accepted 1st June 2010`.
  - **License:** `https://about.hal.science/hal-authorisation-v1` (confirmed in both Episciences landing HTML and Crossref `cr.json` for `am`/`vor`/`tdm`; note S2 mislabels it `CCBY`).
- **HAL deposit:** `hal-00990436`, **`version_i = 1`**, `page_s = "19-40"`, `doiId_s = "10.46298/dmtcs.509"`. Attached `1457-5718-1-PB.pdf` (`HTTP 200`, `553,480` B, `23` pp. = HAL cover + 22-page paper, SHA-256 `5018e4dd24f60268ac176c2524f556368d3b96f24cf600b04054cb4638cf5f2d`) carries the identical §7 p. 37 questions (excluded from non-VoR OA totals below).
- **`arXiv` self-deposit:** `arXiv:0903.0050v2` latest (`updated: 2009-12-22T13:14:43Z`, predates June 2010 acceptance; no `v3+`).
- **Verbatim §7 p. 37 (`vor.txt`):**
  > *"1. Can $\mathrm{1QFA}^{\circlearrowleft}$'s simulate 2QCFAs?*
  > *2. Are $\mathrm{1PFA}^{\circlearrowleft}$'s (with just 'restart' and 'right' moves) equivalent in power to 2PFAs in the bounded-error setting, as hinted by Section 6?*
  > *3. Does there exist an analogue of the Dwork-Stockmeyer theorem mentioned above for two-way quantum finite automata?"*
  Exact match to `TARGET.md` and `pro-attack-audit-4.md`. *(Preceding paragraph also conjectures `2QCFA`s cannot recognize any nonstochastic language.)*
- **Siblings / `RESULTS.md` / `CONTESTED.md`:** `0` duplicates (`yakaryilmaz-1111.3125-nqal-nonregular`, `yakaryilmaz-2013-postselection-exact-hierarchy`, `say-yakaryilmaz-1411.7647-2pfa-uncomputable`, `ambainis-watrous-9911009-2qcfa-langs`, `gy-1405.6671-evenodd-2pfa` are all distinct; `CONTESTED.md` absent; note `notes/novelty-scout-4.md` is absent in this screened target dir).

---

## 2. Citation Graph Audit (`S2` `74/74` Complete!)

| Source | Identifier | Count | Notes |
|---|---|---:|---|
| Crossref | `10.46298/dmtcs.509` | `4` | `upd_to=None`, `upd_by=None`, `vol: vol. 12:4, Special Issue...`, `page: None`. |
| OpenCitations v2 | `doi:10.46298/dmtcs.509` | `12` | All 12 covered in S2 or noted below (`qic-2025-0002`, `2508.21020`, `1309.4767`, `1901.07992`, `1507.01988`, `dms-2022-27`, `1411.7647`, `1405.1655`, `j.tcs.2013.06.005`, `1101.5227`, etc.). |
| OpenAlex single-work | `W1940822538` | `71` | `retr=False`, `updated_date: 2026-12-17T07:06:39.104651`, `2026:2`, `2025:8`. `filter=cites:` skipped (daily `429`). |
| **Semantic Scholar (DOI)** | **`DOI:10.46298/dmtcs.509`** | **`74/74` (`200`)** | **`next: None`; all 74 titles inspected.** Closest/latest 15 OA PDFs extracted & scanned in §4 below. |
| zbMATH | `10.46298/dmtcs.509` / title | `404` / empty | No JSON returned on DOI or title query (disclosed residual). |

Notable non-fetched S2 items (closed/paywalled/TLS-failed — disclosed in §5):
- `S2[68]` K. Khadiev, C. M. Sharafulislamova (2022), *On languages recognisable by quantum automata with Post-Selection*, `doi:10.20948/dms-2022-27` (`curl` SSL self-signed certificate error — not bypassed; web snippet indicates quantum automata post-selection advantages, not `1PFA↻ = 2PFA`).
- `S2[02]` Xie–Lin–Hunt (2026), *I&C* `10.1016/j.ic.2026.105489` (`2NFA` with quantum/classical states, ScienceDirect); `S2[03]` Chatterjee–Ghosh–Das (2026), `10.70593/deepsci.0202023`; `S2[10]` Xiao–Qiu (*JCSS* 2025, `1QFA`); `S2[11]` Yakaryılmaz (`2106.16197`, succinct affine); `S2[13]` Khadieva–Yakaryılmaz (`2104.11192`, affine verifiers); `S2[24–27]` affine automata; `S2[33–34]` promise problems; `S2[45–46]` 1-counter automata; `S2[51]` Zheng–Gruska–Qiu (`AM(2QCFA)`).

---

## 3. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `1` line across `1/873` files (`IIS-C-5855` `say-yakaryilmaz-1411.7647-2pfa-uncomputable`, distinct).
2. **`tools/isitsolved_watch.py query`**: `dmtcs.509`, `PostPFA`, `PostrtBPSPACE`, `PostBS` → `{}`; `Yakaryilmaz` → `3` unrelated own/known claims (`IIS-C-6123`, `5941`, `5855`); `1PFA`, `2PFA` → `HTTP 500` (disclosed residual).
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `0` regex hits (`yakary|2pfa|1pfa|2qcfa|postpfa|postbs`).
4. **`hexagonmath.org/api/v1/works`**: `2PFA`, `1PFA`, `PostPFA`, `Yakaryilmaz`, `2QCFA` → `0` hits each.
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `0` matching slugs.
6. **DataCite (`curl -g`)**: `1` hit (`10.48550/arxiv.2212.13801`, scanned below).
7. **Zenodo**: `1` hit (`10.3390/bioengineering13070825`, pulsed field ablation, unrelated).
8. **Figshare POST**: `0` hits.
9. **HAL (`api.archives-ouvertes.fr`)**: clean query (excluding medical `PostBS` = bariatric surgery) → `8` unrelated pulsed-field-ablation / biology hits; `hal-00990436` = VoR deposit.
10. **GitHub (`api.github.com`)**: `0` repos and `0` issues for `"dmtcs.509"`, `"PostPFA"`, `"PostrtBPSPACE"`.
11. **arXiv API**: `"PostPFA"` (`1`: `1807.05169v1`, scanned below), `"PostrtBPSPACE"` (`0`), `"2PFA" AND postselection` (`0`), `"1PFA" AND restart` (`0`).
12. **`search_web` (6 focused queries)** covering `PostPFA = 2PFA`, `PostrtBPSPACE(1)`, `PostBS = BPSPACE`, `Yakaryılmaz–Say 2011–2026`, `Dimitrijevs–Yakaryılmaz`, `Yakaryılmaz 2024`, `Remscrim 2003.09877`, `Khadiev–Sharafulislamova dms-2022-27`, `matrix-tree 2PFA`, and `10.46298/dmtcs.509`: **0 hits** for any prior proof of `1PFA↻ = 2PFA` or `PostPFA = 2PFA` or `PostBS = BPSPACE_R(1)`.

---

## 4. Non-VoR OA PDFs (`PDFKit`, Disjoint from VoR & HAL `hal-00990436` Copy)

All `15` PDFs below passed `%PDF-` magic-byte checks, have pairwise distinct SHA-256 hashes, and are strictly disjoint from `vor.pdf` (`fe03b283…d95a`) and `hal_509.pdf` (`5018e4dd…5f2d`):

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `ax_1102_0378.pdf` | 183 | 1,250,701 | 277,474 | 264,761 | `e8b3ff52a3aae3b2b549ed57842f374d71ec633ae2fb96c70fcb5b305ea89c2f` |
| `ax_1102_0666.pdf` | 24 | 257,208 | 45,437 | 44,082 | `d41eb4986602a57eb6f49ddc23683bb860288c43bf2c50de1d0b8c97e61cde15` |
| `ax_1111_3125.pdf` | 26 | 326,165 | 72,650 | 70,858 | `cca8f51c4d3eef2a1ffeec133cb5f085f0b2346f4415cb1b28573fee867cb75a` |
| `ax_1507_01988.pdf` | 34 | 538,369 | 95,709 | 93,759 | `4563b9d5c9eebaec91a1c9b8a73b7e9721c5c8e7d5c97b4ce5a853d9cb5b44b2` |
| `ax_1807_05169.pdf` | 18 | 193,101 | 42,509 | 41,616 | `2659ddf3856d963b8525d27675582b0a2de099cceb9e84da66df45bb265c1d6b` |
| `ax_1901_07992.pdf` | 29 | 903,211 | 108,169 | 105,999 | `a1bd059d01fc6c4cec863e872e2145eb40e131411280189b4d53559978acbd02` |
| `ax_2003_09877.pdf` | 25 | 379,727 | 95,390 | 90,327 | `c2329c2c89c5bce62dc80eb761199799516a5ac5245d838d89b56404784f6331` |
| `ax_2105_02681.pdf` | 17 | 209,039 | 51,245 | 49,977 | `ae547fa33050be74989dffcd5b3c0cce7461091690f4d7d232df4d1b321f9ecc` |
| `ax_2212_13801.pdf` | 22 | 279,076 | 62,341 | 59,673 | `92055c6da5ab5b19e9b6cce2f02d47eaa1e5c88a856fabe182e2e4dcdb1b6bd3` |
| `ax_2311_18220.pdf` | 23 | 290,182 | 56,284 | 55,050 | `adc2ffb6938f0be3ecb0196358b54785f5522d01af6db5cdb5638817f1d13c9b` |
| `ax_2412_02662.pdf` | 25 | 468,527 | 92,449 | 90,679 | `f7290285158be487a8904cc5c10a579c0bfda8011c0be6cbaa090ebf86108028` |
| `ax_2503_21582.pdf` | 19 | 374,049 | 67,774 | 66,630 | `d9ba05504caf914a5b16666601ae00dd394d18ded6da2301c8ad579b553d641a` |
| `ax_2508_21020.pdf` | 15 | 471,028 | 36,284 | 35,452 | `f0a512098d8c0166a264a2c4beb3f31f872f4e2fd319718a71b60064c5559f56` |
| `ax_2608_29319.pdf` | 37 | 783,023 | 96,716 | 92,302 | `6914974ae5c3d7c7bb800a58d5898de905d7c613e4647405542fa3e8c482f593` |
| `ax_2611_32633.pdf` | 18 | 784,588 | 53,580 | 52,234 | `5c0aac1bb33f46afce3af37c7f0f66bd321777b03f11c0cb415057f1f8c306f5` |
| **Total (`15` PDFs)** | **515** | **7,507,994** | **1,254,011** | **1,213,399** | *(exact Python sum)* |

Key content checks:
- **`ax_1807_05169.pdf`** (Dimitrijevs & Yakaryılmaz, *NCMA 2018*): L37–39 explicitly treats `PostPFA = 2PFA` as open (*"Even though PostPFA is a restricted variant of two-way probabilistic finite automaton (2PFA), our results may be seen as new evidences that PostPFAs can be as powerful as 2PFAs."*).
- **`ax_2105_02681.pdf`** (Le Gall, Nishimura, & Yakaryılmaz, *TQC 2021*): L807 leaves open `BPL(exp) ⊆ PostBPL` (log-space analogue); zero `1PFA↻ = 2PFA` proof.
- **`ax_2212_13801.pdf`** (Yakaryılmaz, `v2` July 17, 2024, *QIP 2025*): still cites only `EQUAL` / `EQUAL-BLOCKS` for bounded-error `PostPFA`.
- **`ax_1111_3125.pdf`** (*Fund. Inform.* 2013) & **`ax_1102_0666.pdf`** (Feb 2011) & **`ax_1102_0378.pdf`** (PhD thesis, 183 pp.): define `PostPFA`/`PostBS`/`PostrtBPSPACE(1)` and prove `PostBS ⊆ S`, `RPostBS = PostBS`; zero proof of `PostBS = BPSPACE_R(1)` or `PostPFA = 2PFA`.
- **`ax_1507_01988.pdf`** (Ambainis & Yakaryılmaz, 2015, *Automata and Quantum Computing*): notes `1PFA`/`1QFA` with postselection equal `1PFA`/`1QFA` with restart (L1227–1229); zero `1PFA↻ = 2PFA` or `1QFA↻ = 2QCFA` proof.
- **`ax_2003_09877.pdf`** (Remscrim, *ITCS 2021*): **confirms Q3 attribution** — §4.2 proves the `2QCFA` analogue of Dwork–Stockmeyer Lemma 4.3 (`T(n) = Ω(D_L(n)^a)`).
- **`ax_2412_02662.pdf`** (Say & Gezer, Dec 2024 / *QIC 2025*), **`ax_2503_21582.pdf`** (Say, 2025), **`ax_2508_21020.pdf`** (Yakaryılmaz, 2025), **`ax_2608_29319.pdf`** (Lin–Totzke–Tsai, 2026), **`ax_2611_32633.pdf`** (Nov 2026), **`ax_2311_18220.pdf`** (Zheng et al., 2023), **`ax_1901_07992.pdf`** (Bhatia–Kumar, 2019): `0` hits on `1PFA↻ = 2PFA`, `PostPFA = 2PFA`, or `1QFA↻ = 2QCFA`.

---

## 5. Disclosed Residuals & Independence

1. **API / TLS / server errors (not bypassed):** `zbMATH` returned `404` on DOI and empty on title search; `isitsolved_watch.py` returned `HTTP 500` on `1PFA` and `2PFA`; `OpenAlex filter=cites:` skipped (shared daily `429`); `doi:10.20948/dms-2022-27` (Khadiev & Sharafulislamova 2022, `S2[68]`) failed TLS verification (self-signed certificate — not bypassed).
2. **Other non-fetched S2 / literature items:** `S2[02]` (`10.1016/j.ic.2026.105489` Xie–Lin–Hunt 2026, ScienceDirect), `S2[03]` (`deepsci.0202023`), plus title-screened older/orthogonal citers among the `74` S2 items; `DBLP`, `ECCC`, MathSciNet, Google Scholar unqueried.
3. **Independence:** `watch-4` is **excluded from Gate 3** on `yakaryilmaz-dmtcs509-1qfa-restart-2qcfa` (**Gate 2 #100**).
