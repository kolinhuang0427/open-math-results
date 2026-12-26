# Gate 3 High-Vigilance Fresh-Date Novelty & VoR Audit — `colcombet-loding-lmcs2007-set-interp-countable`

- **Verdict:** **PASS on §2 p. 8 main question (arbitrary trees); PRIOR-KNOWN-COROLLARY DISCLOSURE on Corollary 1 (`injωT-AutStr = T-AutStr` for countable structures: `Niwiński 1991` / `BGR 2011 Fig. 1.2` / `Finkel–Todorčević 2012–2013`) + PRIOR-CLOSE-WORK DISCLOSURE (`Rabinovich–Rubin, LICS 2012`, already noted in `TARGET.md`)**
  - `0` prior proofs, refutations, errata, or sibling collisions found for Colcombet–Löding §2 p. 8 over **arbitrary (not necessarily regular) trees**.
  - However, **Corollary 1's specialization** (*every countable injectively $\omega$-tree-automatic structure is tree-automatic*, i.e. $t = \Delta_2$) **is already stated as established in prior literature** — specifically **Bárány–Grädel–Rubin (2011, Fig. 1.2 & pp. 45–46)** citing **Niwiński (*MFCS 1991*, LNCS 520, pp. 367–376)**, and **Finkel–Todorčević (`arXiv:1205.1775v1` p. 5; HAL `hal-00695443` / *IJUC* 9(1–2), 2013, pp. 61–70, First Case)** — whereas `TARGET.md` currently cites only `RR2012` under *Relation to prior work*. Recommend citing `[Niw91]`, `BGR 2011`, and `FT12/13` explicitly (and framing Corollary 1 as recovering/generalizing that known regular-tree result from the arbitrary-tree theorem).
- **Reviewer:** `watch-1` (independent Gate 3; disjoint from `scout-1`, `audit-4`, `check-2` [G1], `watch-2` [G2], `audit-1` [P1 #1], `audit-3` [P1 #2])
- **Target:** `targets/colcombet-loding-lmcs2007-set-interp-countable/` (*LMCS* **3**(2:4), 2007, pp. 1–36, §2 p. 8; `doi:10.2168/LMCS-3(2:4)2007`, `arXiv:cs/0703039v2`, `lmcs:2221`)
- **Window (UTC):** `2026-12-26T23:20:12Z` – `2026-12-26T23:26:39Z`

## 1. VoR Verification, Visual Audit, Siblings & `CONTESTED.md`

- **VoR landing (`https://lmcs.episciences.org/2221`):** `HTTP 200`, `73,400` B; `0` errata/corrigenda/retraction notices (`ERRATA_LAND=[]`), published `2007-05-04`.
- **VoR PDF (`https://lmcs.episciences.org/2221/pdf`):** `HTTP 200`, `%PDF-1.4`, **`426,661` B**, **`36` pp.** (matching `pp. 1–36`), SHA-256 **`6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193`** (exact match to `TARGET.md` and G2).
- **Visual `page_image` verification (`/tmp/cl07_g3/vor.pdf` pp. 1, 5–8):**
  - p. 1 confirms *Logical Methods in Computer Science, Vol. 3 (2:4) 2007, pp. 1–36*, *Submitted Jul. 18, 2006; Published Mai 4, 2007*, and Creative Commons attribution line (`CC BY-ND 2.0` confirmed in extracted tail).
  - pp. 5–6 confirm Definition 2.2 (*finite sets* interpretation: WMSO formulas with WMSO free variables, universe $\{U \subseteq \mathcal{U}^{\mathcal{S}} : U \text{ finite},\, \mathcal{S} \models \delta(U)\}$) and the paragraph noting removal of the finiteness hypothesis using MSO.
  - p. 8 confirms the exact verbatim §2 ("Possible variants") quote in `TARGET.md:27` word for word: *"In general, the relation between set interpretations and finite set interpretations is not yet understood. In particular, we do not know whether the countable structures obtainable by sets interpretations from trees coincide with the structures obtainable by finite sets interpretations from trees."*
  - `grep` of `vor.txt` confirms *LMCS* **3**(2:4) 2007 does **not** cite `Niwiński 1991` (only `[KNUW05]`).
- **`arXiv:cs/0703039`:** latest version remains **`cs/0703039v2`** (`2007-05-04T13:59:31Z`; no `v3+`). HAL deposit `hal-00192051` is `version_i=1` (`2007-05-04`, `"paper 4"`).
- **Local dedup:** `targets=3,364`, `contested=303`, `sibs=['facchini-1506.02153-rabin-mostowski-index', 'colcombet-loding-lmcs2007-set-interp-countable']`, `cont=[]`, `results=[]`, `SELF_CONTESTED=False`.

## 2. Exact Check of `1205.1775` p. 5, `BGR 2011`, `Niwiński 1991`, and `RR2012`

### 2.1 `Finkel & Todorčević`, *Automatic Ordinals* (`arXiv:1205.1775v1` p. 5 & `hal-00695443` / *IJUC* **9**(1–2), 2013, pp. 61–70)
- Visually inspected `ax_1205_1775v1.pdf` (`11` pp., SHA `41d3efd3ff143864dbd0b7e51df1d4e99467092c291bb0c44008fd19947eb91d` — **inspect-only, NOT counted in G3-new sums**) pp. 4–6, and fetched/extracted the distinct HAL deposit `hal_00695443_ft13.pdf` (`12` pp., `206,991` B, SHA `5f1f04fe6fcaf0c9384b45c28034c5a07a9a99e8fc1803b63a6ef05ba7ce5eb9`, HAL cover page + *IJUC* 2013 text; `First Case` wording is **word-for-word identical** on PDF p. 6 / printed p. 5):
  > **First Case.** *"The ordinal $\alpha$ is countable. Then $L(\mathcal{A})$ is countable and then it is proved by Niwinski in [Niw91] that the infinite trees of the tree language $L(\mathcal{A})$ can be represented by* finite binary trees *and that the corresponding language of finite trees is regular (accepted by a tree automaton reading labelled finite trees). Thus the structure $(\alpha, <)$ is not only injectively $\omega$-tree-automatic but also injectively tree-automatic, the relation $<$ being also accepted by a tree automaton reading* finite binary trees*. But Delhommé proved in [Del04] that the tree-automatic ordinals are the ordinals smaller than the ordinal $\omega^{\omega^\omega}$. Therefore in that case the ordinal $\alpha$ is smaller than the ordinal $\omega^{\omega^\omega}$."*
- Also cites `[CL07]` immediately below (*"every tree-automatic structure is actually injectively tree-automatic and hence also injectively $\omega$-tree-automatic"*). Notice `[Niw91]` is cited for **regular sets of infinite trees** (i.e., $t = \Delta_2$ / $\omega$-tree-automatic), **not** arbitrary non-regular trees $t$.
- `Remark 4.8` (p. 9 of `1205.1775v1`) extends `Proposition 4.6` only to countable (injectively) $\omega^n$-automatic structures (finite-word $\omega^n$-automatic).

### 2.2 `Bárány, Grädel, & Rubin` (2011), *Automata-based presentations of infinite structures* (`bgr_survey_2011.pdf`, CUP 2011)
- Visually inspected **pp. 45–46 (`§1.3.8 Comparison of classes`, Figure 1.2)** via `page_image`:
  - **Figure 1.2** draws a **double vertical line labeled `countable`** between **`injωT-AutStr`** and **`T-AutStr`** (while the arrow `ωT-AutStr -> injωT-AutStr` is dotted).
  - **pp. 45–46:** *"Every injective $\omega\mathrm{S\text{-}AutStr}$ presentation of a countable structure can be effectively transformed into a $\mathrm{S\text{-}AutStr}$ presentation. This is because a countable $\omega$-regular set $X \subseteq \{0,1\}^\omega$ only contains ultimately periodic words, and moreover there is a bound on the size of the periods (which can be computed from an automaton for $X$). **Similar facts hold for countable regular sets of infinite trees [115].**"*
  - Where **`[115]`** = D. Niwiński, *"On the cardinality of sets of infinite trees recognizable by finite automata"*, *MFCS '91*, LNCS 520, pp. 367–376, Springer, 1991.
  - Immediately below (p. 46): *"On the other hand, we do not know whether every countable structure in $\omega\mathrm{T\text{-}AutStr}$ is in $\mathrm{T\text{-}AutStr}$."* (non-injective case remains open).
- Secondary summaries of `[Niw91]` (`search_web` — paywalled Springer LNCS 520 PDF **not** directly read, disclosed in §6) report that every countable regular language of infinite trees has the substitution form $L = M[t_1/x_1, \dots, t_n/x_n]$ for a regular language $M$ of finite terms/contexts and finitely many fixed regular infinite trees $t_1, \dots, t_n$. That structure relies fundamentally on regularity of the trees (it does **not** solve Colcombet–Löding §2 p. 8 for arbitrary **non-regular** labeled trees $t$, where infinitely many non-isomorphic subtrees depend on $t$).

### 2.3 `Rabinovich & Rubin` (*LICS 2012*, pp. 551–560) & Other 2013–2026 Literature
- **Rabinovich–Rubin (*LICS 2012*, `doi:10.1109/LICS.2012.65`, already scanned in G2):** leaves same-tree Problem 5.1 explicitly open; Theorem 5.2 reduces countable injective set interpretations on $T$ to finite sets plus finite unions of infinite branches on the *same* tree $T$; scattered finite-rank settled, $\mathrm{rank}(T) = \omega$ open.
- **S2 `s2_LMCS07.json` (90 citers!) & `s2_RR12.json` (5 citers!) — closed G2's `S2 429`!**
  - `arXiv:2612.30836` (Goranko, Dec 2026, *Filter and Ultrafilter Extensions of Structures*, `35` pp.): §8.2 defines MSO sets interpretations & Boolean power-extension $PB(A)$; cites `[CL07]` only for finite-sets interpretability of $T_2$ in $\langle \mathbb{N}, s\rangle$ (Corollary 47); §9(2) merely suggests studying "finite set power-extensions."
  - `lmcs:17263` / `arXiv:2505.22821` (*Simple Classes of Automatic Structures*, LMCS 22(1:5), 2026, `21` pp.): polynomial growth & Presburger-interpretable automatic structures; cites `[CL07]` and `[FT13]` only as background.
  - `ora_bkr2010_fi.pdf` (Bárány–Kaiser–Rabinovich, *FI* 2010, `17` pp. — G2 marked paywalled!): cardinality quantifiers in MLO over trees; `0` hits on §2 p. 8.
  - `lipics_csl2013_81.pdf` (Biłkowski–Skrzypczak, *CSL 2013*, `20` pp., citing `RR2012`): unambiguity/uniformization on thin trees; `0` hits on §2 p. 8.
  - `ax_1810_02471_eptcs279_8.pdf` (`EPTCS 279.8`, `17` pp. — G2 marked "not fetched"), `ax_2108_12751.pdf` (`41` pp. — Springer `503` in G2), `ax_2005_06503.pdf` (`51` pp. — ACM `403` in G2), `lmcs_1207_0910_3085.pdf` (`22` pp., Blumensath *LMCS* 2010 — its own "Problem 5.1" is GSO vs MSO sparsity, unrelated), `lipics_csl2017_35.pdf` (`20` pp., cites BKR08 word case only), `lipics_fsttcs2018_10.pdf` (`21` pp.), `lipics_mfcs2016_65.pdf` (`14` pp.), `lipics_fsttcs2010_493.pdf` (`12` pp.), `lmcs_4016_1708_09765.pdf` (`54` pp.), `lmcs_13964_2212_03085.pdf` (`76` pp.), `ax_2409_03169.pdf` (`13` pp.), `ax_2401_02618.pdf` (`29` pp.), `ax_2005_00990.pdf` (`18` pp.), `ax_1801_04908.pdf` (`32` pp.), `ax_1502_04653.pdf` (`35` pp.), `ax_0802_2862_stacs08.pdf` (`12` pp.): **all `0` resolving hits on §2 p. 8.**

## 3. Citation APIs & Deltas vs. Gate 2

| Source | Target | HTTP | G2 | G3 | Delta |
| --- | --- | :---: | :---: | :---: | :---: |
| Crossref | `10.2168/LMCS-3(2:4)2007` | `200` | `refby=23` | `refby=23`, `upd=None`, `pub=2007-05-04` | `Δ=0` |
| OpenAlex single-work | `W2127749484` | `200` | `cb=79` | `cb=79`, `retr=False` | `Δ=0` |
| OpenCitations v2 | `10.2168/LMCS-3(2:4)2007` | `200` | `26` | `26` | `Δ=0` |
| Semantic Scholar | `LMCS07` | **`200`** | **`429`** | **`90/90` (`next=None`)** | **G2 `429` CLOSED** |
| zbMATH Open | `LMCS07` | `404` | `Zbl 1128.03026` | `404` (title/DOI query endpoint diff) | residual noted |
| Crossref / OA / OCv2 | `RR2012` `10.1109/LICS.2012.65` | `200` | `2 / 4 / 3` | `2 / 4 / 3` (`W2018197592`, `retr=False`) | `Δ=0` |
| zbMATH Open | `RR2012` | `200` | — | `6718115` | confirmed |
| Semantic Scholar | `RR2012` | **`200`** | skipped | **`5/5` (`next=None`)** | **G2 `429` CLOSED** |

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `0703039`: `0`; `colcombet`: `0`; `set interpretation`: `3 open / 66 report` (noise); `finite sets interpretation`: `2 open / 55 report` (noise); `omega-tree-automatic`: `4 report` (noise); `tree-automatic`: `4 open / 4 outclaim / 1 receipt / 17 report` (`IIS-O-7066` ordinals w/o addition) |
| `lefttosolve.com` | `200` (`280,864` B each) | `?q=colcombet`, `?q=omega-tree-automatic`, `?q=set%20interpretation`: `0` target hits (SPA shell; no problem links in static HTML — disclosed) |
| `hexagonmath.org` (live `6` sitemaps + snap `2316`) | `200` (`10,599` live URLs; `141,182` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `total=2` (unrelated 1988/2007 items) |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits |
| DataCite (`state=findable,registered,draft`) | `200` | `total=4` (`cs/0703039`, `1205.1775`, `LIPIcs.CSL.2017.35`, `1001.3545`, `1803.06628` — `0` new) |
| HAL (`/search/`) | `200` | `numFound=19` (all known: `hal-00192051` CL07, `hal-00695443` FT13 [scanned], `hal-00497724`, `hal-00638581`, `hal-05893981`, `hal-05760192`, `hal-05406406`, `hal-05760309`, etc.) |
| GitHub Repos / Issues Search | `200` | Repos `total=0`; Issues `total=61` (top 10 inspected: software noise) |
| arXiv API (`export.arxiv.org`) | `200` | `13` entries (`2602.21019v3`, `2503.01746v1`, `1205.1775v1`, `1201.5495v3`, `1004.0610v1`, `0703039v2`, etc. — `0` new solutions) |
| `tools/novelty_grep.py --regex` | `868` local files | `0` lines matched |
| Local catalogs (`palomar_180.xml`, `FMS-2026-12-26.json`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` hits across all 4 (`1337 CONTENTS.md` `463,708` B verified present) |

*(Also issued `18` `search_web` queries covering `Niwiński 1991` / `M[t_1/x_1, ..., t_n/x_n]`, `Finkel–Todorčević` `1205.1775` / `IJUC 2013` / errata, `BGR 2011`, `Rabinovich–Rubin LICS 2012`, `Biłkowski–Skrzypczak CSL 2013`, `Bojańczyk–Idziaszek–Skrzypczak STACS 2013`, `Skrzypczak 2016`, `Goranko 2612.30836`, `2505.22821`, `RWTH-2017-07663`, `RWTH-2019-04126`, `BKR08`, and `mathoverflow.net`.)*

## 5. Full-Text `PDFKit` Scans (`22` G3-New Distinct Non-VoR OA PDFs; `0` SHA Overlap w/ VoR & All `23` G2 SHAs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `ax_0802_2862_stacs08.pdf` | 12 | 237,097 | 37,347 | 35,753 | `abd11e7aad760713748ce1a7e42e329d3afe8a3f5775ecae409dd4b5d3e7569c` |
| `ax_1502_04653.pdf` | 35 | 403,221 | 92,967 | 87,433 | `034f6837f15a3683deeaafa16ac86cd50c0fe6594935500fd68e25853fe0f730` |
| `ax_1801_04908.pdf` | 32 | 862,920 | 93,148 | 89,686 | `5856932bf7dc625e06c70fb1c0bcdf223c7b51d7d97ce5e04c35df1e4c435d1a` |
| `ax_1810_02471_eptcs279_8.pdf` | 17 | 217,627 | 44,345 | 41,833 | `af7624834b9c68f35f7c973fc28a19b9050f89a8c5f0febb308342f338b1acb2` |
| `ax_2005_00990.pdf` | 18 | 427,942 | 54,176 | 53,291 | `fb9efbcfc8af17df4b0eb28bbd9dcac1321d9e91b969977926443e372630e5a1` |
| `ax_2005_06503.pdf` | 51 | 644,792 | 193,067 | 168,790 | `7f4a02dc6c803bb448b0283ab74b901cddac315cb2c598c1e63c4fc571280fe5` |
| `ax_2108_12751.pdf` | 41 | 801,932 | 132,479 | 125,011 | `30c075ffbaec6edfb103d7d425ed354991949128451f841679462eb349a0eec6` |
| `ax_2401_02618.pdf` | 29 | 501,319 | 129,026 | 112,830 | `c69d2f7f8b28fd880959e92536d227c4aab39c606e591608facd76ecb106c96c` |
| `ax_2409_03169.pdf` | 13 | 585,028 | 41,767 | 40,744 | `024085fd63e8a745462cbef1d887a1ba40b35f3eefbb28ae401d701b9da964f1` |
| `ax_2612_30836.pdf` | 35 | 350,960 | 90,111 | 85,886 | `adc2b26c0b2612526ad7cb14c937d15c6811efc0d20a9aae50b6f962e2cde1c0` |
| `bgr_survey_2011.pdf` | 80 | 1,007,226 | 178,676 | 175,541 | `59b998cf855cafb765ed21eb4c961b85e40d38eeeeb0d4a45bf11469468207ff` |
| `hal_00695443_ft13.pdf` | 12 | 206,991 | 25,550 | 24,765 | `5f1f04fe6fcaf0c9384b45c28034c5a07a9a99e8fc1803b63a6ef05ba7ce5eb9` |
| `lipics_csl2013_81.pdf` | 20 | 510,354 | 62,846 | 61,046 | `7043cebf929363acf5eeb8526c7de2dfa777acfccccf6a50e59dc69940f86fdb` |
| `lipics_csl2017_35.pdf` | 20 | 585,464 | 71,248 | 68,318 | `d404a4f72f3af22cec28c3e843a00e3202e054425441c0b0400058b633bf8b54` |
| `lipics_fsttcs2010_493.pdf` | 12 | 622,536 | 40,828 | 38,987 | `d3ce60d7324cd74e207f6dd88bece94534968da84a85eb21da67726631ab378b` |
| `lipics_fsttcs2018_10.pdf` | 21 | 637,943 | 72,618 | 69,604 | `0381beda0c8dbd9efeb8236b98d37c8decdb64730ae7b3f335ee86ba00a52304` |
| `lipics_mfcs2016_65.pdf` | 14 | 545,177 | 49,423 | 47,699 | `69083b81f1e4ae823a5d04e231d83031c8867bd6462cf61cf36200d84947fea7` |
| `lmcs_1207_0910_3085.pdf` | 22 | 299,204 | 56,554 | 54,255 | `5483ece030d2b6f9df55c131626342de72b7eee23b51d245acc0adf49ac21226` |
| `lmcs_13964_2212_03085.pdf` | 76 | 829,075 | 234,625 | 219,694 | `63fd42c8fdfeadd977f98076798b9185cde97df714e55102006b483a7e1e0f29` |
| `lmcs_17263_2505_22821.pdf` | 21 | 447,747 | 50,811 | 47,940 | `dc0ed0b4f3d967fecc2c8550a0931431f1d7001f3bc175437f1b178c7d5665ce` |
| `lmcs_4016_1708_09765.pdf` | 54 | 528,116 | 172,666 | 167,402 | `19aa40548bbf9c0fadd2b09cf59bdf30f5471f5828daf9a06ddd2afdd2261e7c` |
| `ora_bkr2010_fi.pdf` | 17 | 240,485 | 51,946 | 50,463 | `00f424afe38f6318ba6bf074f3711f5426b8209ace52be648aa0dd119405dac1` |

| Cohort | Distinct PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| **G2-only (`watch-2`)** | `23` | `534` | `12,259,040` | `1,710,262` | `1,623,799` |
| **G3-new (`watch-1`, disjoint)** | `22` | `652` | `11,493,156` | `1,976,224` | `1,866,971` |
| **Combined G2+G3 (disjoint)** | **`45`** | **`1,186`** | **`23,752,196`** | **`3,686,486`** | **`3,490,770`** |

*(Note: `ax_1205_1775v1.pdf` [`11` pp., `141,853` B, SHA `41d3efd3ff143864dbd0b7e51df1d4e99467092c291bb0c44008fd19947eb91d`] was re-downloaded solely to `/tmp/cl07_g3/inspect_only/` for visual p. 5 verification and is **not** double-counted in G3-new; `hal_00695443_ft13.pdf` is a file-distinct HAL deposit copy with cover page of the same Finkel–Todorčević paper.)*

## 6. Disclosed Residuals & Hygiene

- **Paywalled / uninspected works (never bypassed):** `Niwiński, MFCS 1991` (Springer LNCS 520, pp. 367–376, `10.1007/3-540-54345-7_80` — cited via `BGR 2011`, `FT12/13`, and secondary summaries only); `Grädel LICS 2020` (`10.1145/3373718.3394734`); `Kuske–Weidner MFCS 2011` (`10.1007/978-3-642-22993-0_39`); `Lang–Löding–Manuel MFCS 2014` (`10.1007/978-3-662-44522-8_33`); `Parys` (`10.1007/978-3-030-13435-8_27`, `10.1016/j.ic.2021.104782`); `Hjorth et al. LICS 2008` (`10.1109/lics.2008.28`); `Bojańczyk–Idziaszek–Skrzypczak` journal version (`10.1007/s00224-014-9595-z`, STACS 2013 version scanned in G2); `Jain et al. TCS 2016` (`10.1016/j.tcs.2016.02.008`); `APAL 2013` (`10.1016/j.apal.2012.11.007`); `Rubin BSL 2008`; `Blumensath MLQ 2011`; `Skrzypczak 2016` monograph (`10.1007/978-3-662-52947-8`); RWTH theses `10.18154/RWTH-2017-07663` & `RWTH-2019-04126`; `tel-01286343` & `tel-00587409` (`hal.science` direct PDFs not fetched); `s2_LMCS07` items `#26, #62, #66, #67, #73, #78, #81` (no DOI/arXiv/OA link).
- **Rate limits / skipped hosts:** `OpenAlex filter=` / `cites:` skipped (shared-IP daily `429`); `zbMATH` `LMCS07` returned `404` on title query (G2 recorded `Zbl 1128.03026`); `lefttosolve.com` is JS-rendered (static HTML shows `0` problem links); `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` skipped.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/cl07_g3` deleted after SHA verification.
- **Scope:** Novelty and VoR audit only — does not review proof correctness.
