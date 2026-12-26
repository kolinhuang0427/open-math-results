# Gate 3 Fresh-Date Novelty & VoR Audit — `tancer-cjtcs2010.003-3-collapsibility` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior proofs, disproofs, errata, or equivalent 6-vertex two-4-simplex switch constructions found for Wegner's `3-COLLAPSIBILITY`, 2010–2026; **Paták & Patáková `arXiv:2602.07552v1` [Feb 7, 2026] still states $d$-collapsibility is NP-complete "already for $d \ge 4$, see [Tan10]"**).
- **Reviewer:** `watch-4` (strictly independent of owner `scout-2`, `scout-5`, solver `audit-4`, G1 `check-2` `#5325`, G2 `watch-2` `#5311`, P1 #1 `audit-1` `#5334`, P1 #2 `audit-5` `#5333`).
- **UTC window:** `2026-12-26T23:45:28Z` – `2026-12-26T23:47:11Z`.
- **Target:** `targets/tancer-cjtcs2010.003-3-collapsibility/` (`16.5y`, `status: candidate`, `outcome: proved`, Wegner's `3-COLLAPSIBILITY` is $\mathrm{NP}$-complete; Martin Tancer, *CJTCS* **2010**, Art. 3, pp. 1–28, `doi:10.4086/cjtcs.2010.003`, `arXiv:0808.1991v2`, `Zbl 1286.68210`).

---

## 1. VoR, arXiv Version, License, Errata & Local Hygiene

- **Landing page:** `https://cjtcs.cs.uchicago.edu/articles/2010/3/contents.html` (`HTTP 200`, `4,668` B):
  - **Dates:** `Received: September 9, 2008, revised June 15, 2010, published June 21, 2010`.
  - **License:** `http://creativecommons.org/licenses/by/3.0/` (`CC-BY 3.0`, matches `TARGET.md`).
  - **Errata:** `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF:** `https://cjtcs.cs.uchicago.edu/articles/2010/3/cj10-03-1.pdf` (`HTTP 200`, `%PDF-`, `721,885` B, **`28` pp. == `pp. 1–28`**, SHA-256 `1264d4135f2611f6aae2dae3ec87a0fdd49dcba792d8875b119336a29cd7a65a` — exact match to `TARGET.md` and G2).
  - **Verbatim text checked (`vor.txt`):** p. 1 Abstract, pp. 2–3 Theorems 1.1–1.2 (`2-COLLAPSIBILITY` in $\mathrm{P}$, `d-COLLAPSIBILITY` $\mathrm{NP}$-complete for $d \ge 4$; bad $d$-collapsible face exists for $d \ge 3$), and p. 19 Lemma 4.2(i) (*"We have $|S| \ge 2$ since $d \ge 4$ (here we crucially use this..."*) — exact match to `TARGET.md` and `PROOF.md`.
- **`arXiv:0808.1991` version check:** `export.arxiv.org/api/query?id_list=0808.1991` confirms latest is **`0808.1991v2`** (`published: 2008-08-14T13:29:59Z`, `updated: 2010-06-23T11:43:27Z`, **no `v3+`**). Downloaded `ax_0808_1991v2.pdf` has SHA-256 `895510905fd5b9047c3a705e3eb48eac4a16354de9c8498c18bc051da7983e25` (exact match to G2; excluded from G3-new PDF totals).
- **Siblings / `RESULTS.md` / `CONTESTED.md`:** `0` duplicates (`targets/carvalho-1501.04558-collapsibility-decidable/` is QCSP `p`-collapsibility, unrelated; `RESULTS.md:10851` is `bfk-1108.0064` planar cover of $W_4$, unrelated; `CONTESTED.md` absent).

---

## 2. Citation Graph Deltas vs. Gate 2 & Closing G2 `S2 429`

| Source | Identifier | G2 | G3 | Delta | Notes |
|---|---|---:|---:|---:|---|
| Crossref | `10.4086/cjtcs.2010.003` | `5` | `5` | `+0` | `upd_to=None`, `upd_by=None`, `page=1-28`, `license=None`. |
| OpenCitations v2 | `doi:10.4086/cjtcs.2010.003` | `5` | `5` | `+0` | Exact same 5 DOIs (`s00454-015-9747-1`, `j.ejc.2014.10.002`, `j.jcta.2019.105204`, `978-1-4614-0110-0_28`, `fms.2024.23`). |
| OpenAlex single-work | `W4254521354` | `5` | `5` | `+0` | `is_retracted: False`, `updated_date: 2026-11-25T09:40:18.809321`. `filter=cites:` skipped (shared daily `429`). |
| zbMATH | `Zbl 1286.68210` | `errata=None` | `errata=None` | `+0` | Links `10.4086/cjtcs.2010.003` and `0808.1991`. |
| **Semantic Scholar (DOI)** | **`DOI:10.4086/cjtcs.2010.003`** | **`429`** | **`10/10` (`200`)** | **closed G2 `429`!** | **`next: None`; surfaced 6 works not in G2's 16 PDFs (all OA-fetched below).** |
| Semantic Scholar (arXiv) | `ARXIV:0808.1991` | skipped | `429` | — | Stopped immediately on `HTTP 429`. |

### All 10 Semantic Scholar Citing Papers of `10.4086/cjtcs.2010.003`

1. **[2026]** P. Paták, Z. Patáková, *Helly-type problems from a topological perspective*, `arXiv:2602.07552v1` (7 Feb 2026) — **NEW, read (`ax_2602_07552.pdf`, §2 L237–238 quoted in §4; §5 open problems checked)**.
2. **[2023/2024]** M. Kim, A. Lew, *Extensions of the colorful Helly theorem for $d$-collapsible and $d$-Leray complexes*, *FMS* `10.1017/fms.2024.23` / `arXiv:2305.12360` (already in G2).
3. **[2023]** P. Schnider, S. Weber, *On the Complexity of Recognizing Nerves of Convex Sets*, `arXiv:2302.13276` — **NEW, read (`ax_2302_13276.pdf`)**.
4. **[2022/2023]** B. Bukh, R. A. Jeffs, *Planar Convex Codes are Decidable*, *SIDMA* `10.1137/22m1511187` / `arXiv:2207.06290` — **NEW, read (`ax_2207_06290.pdf`)**.
5. **[2021/2023]** M. Kim, A. Lew, *Leray Numbers of Tolerance Complexes*, *Combinatorica* `10.1007/s00493-023-00044-5` / `arXiv:2109.03030` (already in G2).
6. **[2020/2023]** A. Kunin, C. Lienkaemper, Z. S. Rosen, *Oriented matroids and combinatorial neural codes*, *Comb. Theory* `10.5070/C63160427` / `arXiv:2002.03542` — **NEW, read (`ax_2002_03542.pdf`)**.
7. **[2018/2019]** R. A. Jeffs, I. Novik, *Convex Union Representability and Convex Codes*, *IMRN* `10.1093/imrn/rnz055` / `arXiv:1808.03992` — **NEW, read (`ax_1808_03992.pdf`)**.
8. **[2018/2020]** M. Bigdeli, S. Faridi, *Chordality, $d$-collapsibility, and componentwise linear ideals*, *JCTA* `10.1016/j.jcta.2019.105204` / `arXiv:1806.07211` (already in G2).
9. **[2010]** J. Chaussard, *Topological tools for discrete shape analysis*, PhD thesis `10.70675/f61828d1zaedbz480bza2a2z69714f94c7f3` — **NEW, HAL OA read (`tel_00587411.pdf`, `235` pp.)**.
10. **[2023]** Duplicate S2 record (`CorpusId: 261953584`, *eScholarship Combinatorial Theory*) of #6.

---

## 3. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `5` lines across `2/868` files (`ImmittanceReciprocal` substring only) — `0` relevant hits.
2. **`tools/isitsolved_watch.py query`**: `cjtcs.2010.003`, `0808.1991`, `tancer` → `{}`; `3-collapsibility` (`outclaim:4, receipt:1, report:30`) and `d-collapsibility` (`outclaim:3, report:30`) → all unrelated (`N_5`/`M_3` comparator, Ramsey 552, Smale 4th, sparse sets, etc.).
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `15,063` B, `0` regex hits (`tancer|collaps|wegner|cjtcs`).
4. **`hexagonmath.org/api/v1/works`**: `3-collapsibility` (`0`), `d-collapsibility` (`0`), `Tancer` (`0`), `Wegner` (`4` unrelated: `2612.08391`, `2612.01191`, `2611.00468`, `2610.00295`).
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `54,050` B, `2` unrelated (`cross-exam-debate-collapse`).
6. **DataCite (`curl -g`)**: `12` hits — same set verified in G2 (`0808.1991`, `1703.06983`, `1803.09577`, `1806.07211`, `cdm.v6i2.62104`, plus unrelated `zenodo.17686009/18276892` and heart-failure records).
7. **Zenodo**: `total=1` (`10.5281/zenodo.24918282`, Kim–Lew bounded-independence counterexample, unrelated).
8. **Figshare POST**: `n=0`.
9. **HAL (`api.archives-ouvertes.fr`)**: `fulltext_t:("3-collapsibility" OR "d-collapsibility")` → `10` hits; fetched & scanned 3 new math OA PDFs (`tel-00587411` Chaussard 2010 thesis, `tel-00650204` Xavier Goaoc 2011 HDR thesis, `hal-04744459` SoCG 2024 edge collapse); `hal-01867246` = `1803.09577` (already in G2); remaining 6 are unrelated medicine/geometry/concurrency.
10. **GitHub (`api.github.com`)**:
    - Repos: `mitya-tsarev/Complexes-and-more` (2022 Mathematica library, unrelated); `kaido24/bt_collapse`, `Boluwatife2904/vue3-collapsible` (unrelated).
    - Issues/PRs: **`facebookresearch/atlas-lean#3431`** (*WantedExt: d-COLLAPSIBILITY is NP-complete*, merged — states only Tancer's known `d ≥ 4` theorem as `theorem_wanted`); **`RSI-Labs/The-Last-Math-Competition#740`** (merged — refutes "every shellable $d$-complex is $d$-collapsible" at $d=2$ via $\partial \Delta^3$); remaining hits are unrelated software noise.
11. **arXiv API** (`curl -g`): `all:"3-collapsibility"` (`5` unrelated physics/Stirling hits), `d-collapsibility AND NP` (`0`), `3-collapsible AND NP` (`0`), `d-collapsibility` 2024–2026 (`1`: `2611.22188v2`, PDF inspected — actually an unrelated NLP NLI-CoT collapse paper, see §4!), `d-collapsible` 2025–2026 (`1`: `2611.22188v2`), `3-collapsible` 2024–2026 (`1`: `2605.12839v2` Stirling sequence, unrelated).
12. **`search_web` (4 targeted fresh queries)**: Wegner `3-collapsibility` (`-"1211.6254" -"Paolini"`), `3-collapsible` recognition 2015–2026, Tancer §3.3 / subdivision / two 4-simplices / erratum, and author sweep (Kim–Lew, Paták, Goaoc, Mabillard, Filakovský, Adiprasito, Skopenkov, Malgouyres, Burton, Spreer, Čadek, Krčál, Tonkonog). Every claimed hit for "3-collapsibility is NP-complete" refers to Whitehead 3D collapsibility (Tancer 2016 `1211.6254`), not Wegner's `3-COLLAPSIBILITY`. Zero prior solutions or §3.3 errata found.

---

## 4. Non-VoR OA PDFs (`PDFKit`, Strictly Disjoint from VoR, `0808.1991v2` & G2's `16` PDFs)

All `9` G3-new PDFs passed `%PDF-` magic-byte checks, have pairwise distinct SHA-256 hashes, and are strictly disjoint from `vor.pdf` (`1264d413…a65a`), `ax_0808_1991v2.pdf` (`89551090…3e25`, confirmed identical to G2), and all `16` G2 SHA-256 hashes:

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `ax_1808_03992.pdf` | 19 | 489,413 | 63,090 | 60,641 | `f47ee96e998c972124e48fe29da587794e47455d37edd90ab1436614569ede5e` |
| `ax_2002_03542.pdf` | 35 | 1,668,249 | 99,555 | 96,546 | `3789820ff4dce58ab55a195e0cf58ac1fef1887ce8a403dad2bce99b2d6d32f9` |
| `ax_2207_06290.pdf` | 14 | 234,643 | 35,916 | 34,857 | `ebedfe0a4cacc8f43e382d8e04d871ea90a9b32b3b2ed05936a4765d3f1c8026` |
| `ax_2302_13276.pdf` | 6 | 385,405 | 18,917 | 18,520 | `24a64d7f569916be4b22f789b31797d5025b7fb56c55eb5d25d614a9d2d65dcf` |
| `ax_2602_07552.pdf` | 17 | 494,699 | 52,199 | 50,547 | `61b1ac4e125db87fd9bd5e6af53a4948f200e670dab65d3354efe65bc7213b14` |
| `ax_2611_22188v2.pdf` | 29 | 429,330 | 110,988 | 110,758 | `8ff1e5a5db99f313913680683388f0ea0147f825fd0418a80a6b10a2d50aff22` |
| `hal_04744459.pdf` | 17 | 996,308 | 49,644 | 48,521 | `af0d3e5f5fd9894aadf784b8e91e9054fd773c1d979454d3bf69cc6e2b3097e0` |
| `tel_00587411.pdf` | 235 | 23,771,747 | 432,087 | 426,894 | `c2edd53bcb5b3a4549e6630e432dae49f8dd83694d0d452dfe122c93737ab546` |
| `tel_00650204.pdf` | 144 | 1,480,106 | 259,466 | 253,012 | `756c2d7cd0d016c9a72d7acefdec24878248f687e9527d2d8d309592bba3332b` |
| **G3-new total (9 PDFs)** | **516** | **29,949,900** | **1,121,862** | **1,100,296** | *(exact Python sum)* |
| **G2-only total (16 PDFs)** | **330** | **12,502,528** | **844,524** | **814,690** | *(from `novelty-gate2-watch-2.md`)* |
| **Combined disjoint (25 PDFs)** | **846** | **42,452,428** | **1,966,386** | **1,914,986** | *(exact Python sum)* |

Key content checks:
- **`ax_2602_07552.pdf`** (Paták & Patáková, `arXiv:2602.07552v1`, 7 Feb 2026, *Helly-type problems from a topological perspective*): Def. 12 L237–238 verbatim: *"Unfortunately, checking $d$-collapsibility is an NP-complete problem, already for $d \ge 4$, see [Tan10]."* Confirms `d = 3` remained unproved as of February 2026.
- **`ax_2302_13276.pdf`** (Schnider & Weber, 2023): strengthens Tancer's `R(d,d,d)` `NP`-hardness (for nerves of convex sets); zero `3-COLLAPSIBILITY` result.
- **`ax_2207_06290.pdf`** (Bukh & Jeffs, 2022), **`ax_2002_03542.pdf`** (Kunin–Lienkaemper–Rosen, 2020), **`ax_1808_03992.pdf`** (Jeffs–Novik, 2018): cite `[Tan10]` only for `d`-representability / convex codes / Whitehead collapsibility; zero `3-COLLAPSIBILITY` result.
- **`tel_00587411.pdf`** (J. Chaussard, 2010 PhD thesis): cites `[Tan09]` (*ENDM* EuroComb 2009) only for `d ≥ 4` NP-hardness.
- **`tel_00650204.pdf`** (X. Goaoc, 2011 HDR thesis): cites Wegner (1975) & Tancer's counterexample to Wegner's good-cover conjecture; zero `3-COLLAPSIBILITY` complexity result.
- **`hal_04744459.pdf`** (*LIPIcs.SoCG.2024.21*): random simplicial complex edge/d-collapse thresholds (Aronshtam–Linial); zero complexity result.
- **`ax_2611_22188v2.pdf`**: PDF served under `2611.22188v2` is an unrelated NLP paper (*NLI-CoT collapses*, `0` hits for `d-collaps`/`3-collaps`/`Tancer`/`Wegner`); noted transparently as an arXiv API metadata mismatch.

---

## 5. Disclosed Residuals

1. **API limits:** `S2 ARXIV:0808.1991` returned `HTTP 429` (stopped immediately; `S2 DOI:10.4086/cjtcs.2010.003` succeeded `10/10`!); `OpenAlex filter=cites:` skipped (shared daily `429`, so could not enumerate whether OpenAlex's `cb=11` on `arXiv:0808.1991` includes any item outside S2/G2).
2. **Paywalled / uninspected:** `10.1016/j.ejc.2014.10.002` (Adiprasito–Benedetti 2015), `10.1016/j.endm.2009.07.009` (EuroComb 2009 extended abstract of Tancer 2010).
3. **Not directly queried:** DBLP web UI, ECCC, MathSciNet, Google Scholar.
4. **Scope:** Fresh-date Gate 3 novelty & VoR check only; does not re-audit `PROOF.md` or `verify.py` (covered by G1 `#5325`, P1 #1 `#5334`, P1 #2 `#5333`).
