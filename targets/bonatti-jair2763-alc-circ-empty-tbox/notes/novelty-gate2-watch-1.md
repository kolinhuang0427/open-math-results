# Gate 2 Novelty Audit — `bonatti-jair2763-alc-circ-empty-tbox`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4156` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T09:18:19Z` – `2026-12-26T09:22:27Z`
- **Target:** Piero A. Bonatti, Carsten Lutz, and Frank Wolter, *"The Complexity of Circumscription in Description Logic"* (*JAIR* title: *"The Complexity of Circumscription in DLs"*), *Journal of Artificial Intelligence Research* **35**:717–773, 2009 (`submitted 12/08; published 08/09`, `doi:10.1613/jair.2763`, `arXiv:1401.3476v1`, precursor `LTCS-05-02` / *KR 2006*, `10.25368/2022.149`), §4.2.2 p. 744 (Thm. 18 empty-TBox conjecture; see also p. 739). Claimed outcome: `PROVED` ($\mathbf{NP}^{\mathbf{NExp}}$-hardness of circumscribed $\mathcal{ALC}$ satisfiability with $\mathcal{T} = \emptyset$, single-assertion $\mathcal{A} = \{D_w(a_0)\}$, $\prec = \emptyset$, $F = \emptyset$, $|M| = 4$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions found across `55/55` `OCv2` citers, `140/140` `Semantic Scholar` citers, `12` full-text `PDFKit`-scanned OA PDFs (`301` pp.), all `12` mandatory registries, `6` GitHub PRs, and `11` web searches.

## 1. VoR & Visual Verification
- **`doi.org/10.1613/jair.2763`:** `HTTP 302` → `https://jair.org/index.php/jair/article/view/10620` (`HTTP 200` landing).
- **Official JAIR VoR PDF (`https://jair.org/index.php/jair/article/download/10620/25399`):** `HTTP 200`, `457,267` B, SHA-256 `281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3`.
- **arXiv mirror (`https://arxiv.org/pdf/1401.3476v1`):** `HTTP 200`, `457,267` B, `57` pp., `159,863` UTF-8 B, `153,721` chars, **byte-for-byte identical** SHA-256 `281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3`.
- **Visually verified `page_image`:**
  - **p. 1:** Header *"Journal of Artificial Intelligence Research 35 (2009) 717-773"*, *"Submitted 12/08; published 08/09"*, *"©2009 AI Access Foundation. All rights reserved."*
  - **p. 23 (journal p. 739, §4.2.2):** *"In general, though, we conjecture that the lower bound proved in this section can also be established for the case of empty TBoxes by adapting the mentioned technical trick. We leave this as a problem to the interested reader."*
  - **p. 28 (journal p. 744):** Theorem 18 & verbatim conjecture: *"As already mentioned, we conjecture that the same result can be proved with empty TBoxes (but non-empty ABoxes). Corresponding lower bounds for subsumption and the instance problems follow from the reduction given in Section 2."*
- **CrossRef errata check (`10.1613/jair.2763`):** `HTTP 200`, `refby=54`, `update-to=None`, `relation={}`.
- **Workspace dedup (`pathlib.glob` over `3,224` `targets/*/TARGET.md` + `296` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself + `6` unrelated circumscription targets: `beyersdorff-1405.1565-{otab-circ-ntab,otab-le-ntab}`, `creignou-1006.4923`, `engelfriet-jair461`, `kaluzhny-cs0203003`, `thomas-2009`; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`OCv2 55/55`, `S2 140/140`, `CR`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.1613/jair.2763`):** `HTTP 200`, `refby=54`, `update-to=None`. Precursor search returned `10.25368/2022.149` (2005, *Expressive Non-Monotonic Description Logics Based on Circumscription*, `refby=4`, TU Dresden Qucosa `LTCS-05-02`).
- **`OpenCitations v2` (`doi:10.1613/jair.2763`):** `HTTP 200`, **`55` citing DOIs**. The `27` checked by `scout-3` plus **ALL `28/28` previously-unchecked DOIs** were resolved via `CrossRef 200`:
  - `10.1007/978-3-031-47546-7_6` (2023, Pozzato–Spinnicchia, defeasible DL for abduction)
  - `10.1007/978-3-030-95481-9_2` (2022, Knorr, combining ontologies & rules)
  - `10.1007/s13218-020-00649-8` (2020, Varzinczak, defeasible DLs survey)
  - `10.3233/ia-170105` (2017, Pozzato, plausible scenarios in typicality DLs)
  - `10.1007/978-3-319-25252-0_27` (2015, Giordano–Gliozzi, encoding preferential `SROIQ`)
  - `10.1007/978-3-319-25007-6_21` (2015, Bonatti–Petrova–Sauro, optimizing overriding)
  - `10.1016/j.ins.2018.09.037` (2019, Casini–Straccia–Meyer, nominal-safe `ELO⊥` rational closure)
  - `10.1016/j.artmed.2017.07.002` (2017, Lamy, Owlready)
  - `10.1017/s1471068416000399` (2016, Giordano–Theseider Dupré, ASP for `SROEL`; `arXiv:1608.02450` PDF scanned below)
  - `10.1007/978-3-319-15615-6_1` (2015, Sengupta–Hitzler–Janowicz, default DLs & alignment)
  - `10.1007/978-3-319-90050-6_7` (2018, Britz–Varzinczak, rationality & context)
  - `10.1007/978-3-319-23135-8_16` (2015, Espil–Ojea–Ojea, DL-Lite tractability)
  - `10.1007/978-3-319-03524-6_6` (2013, Giordano–Gliozzi–Jalal–Olivetti, PreDeLo 1.0)
  - `10.1007/978-3-319-66902-1_12` (2017, Cerrito–David, minimisation of `ATL*` models)
  - `10.1016/j.ijar.2019.02.003` (2019, Pozzato, typicalities & probabilities of exceptions)
  - `10.1016/b978-0-444-51624-4.50016-2` (2014, Hitzler–Lehmann–Polleres, Handbook Semantic Web logics)
  - `10.1007/978-3-319-25159-2_12` (2015, Zang–Wang–Chen–Cao, `D3L`)
  - `10.1080/0952813x.2019.1672799` (2019, Lieto–Pozzato, conceptual combination)
  - `10.1007/978-3-319-61581-3_37` (2017, Pozzato, typicalities & probabilities)
  - `10.1016/b978-0-444-51624-4.50015-0` (2014, Knorr–Hitzler, Handbook Description Logics)
  - `10.4018/978-1-4666-8751-6.ch039` (2016, Bobed et al., continuous DL queries)
  - `10.1007/978-3-030-29765-7_18` (2019, Giordano–Gliozzi, multipreference approximation)
  - `10.1007/978-3-319-48758-8_12` (2016, Britz–Varzinczak, role defeasibility)
  - `10.1007/978-3-319-14726-0_8` (2015, Bonatti–Faella–Lutz–Sauro–Wolter, *Decidability of Circumscribed DLs Revisited*, Brewka Festschrift LNCS 9060:112–124; addresses DLs w/o FMP & fixed roles, not empty-TBox constant-`|M|` `NP^NExp` — paywalled residual)
  - `10.1007/978-3-319-49130-1_31` (2016, Pozzato, surprising scenarios)
  - `10.1007/978-3-319-49130-1_29` (2016, Gliozzi, multiple aspects rational closure)
  - `10.1007/978-3-319-45276-0_5` (2016, Delivorias–Rudolph, *Revisiting Grounded Circumscription in DLs*, RR 2016; `hal_dr16.pdf` scanned below)
  - `10.1007/978-3-030-29026-9_3` (2019, Britz–Varzinczak, preferential tableaux for contextual defeasible `ALC`)
- **`Semantic Scholar` (`DOI:10.1613/jair.2763`):** `HTTP 200`, **`cc=140`, `fetched=140/140`** citations triaged (`S2_with_DOI=89`; set diff `OCv2_minus_S2=9`, all 9 already resolved via `CR`/`scout-3`: `978-3-030-86772-0_40`, `978-3-031-47546-7_6`, `978-3-319-25007-6_21`, `978-3-642-17746-0_5`, `b978-0-444-51624-4.50015-0`, `j.ijar.2023.109065`, `0952813x.2019.1672799`, `logcom/exae038`, `978-1-4666-8751-6.ch039`). Follow-up `openAccessPdf` batch: `bflsw15` returned `200` (empty OA), then `S2 429` at `dr16` (stopped immediately).
- **`zbMATH Open API` (`curl -g -m 20`):** `blw_circ` `HTTP 502`, `circ_empty_tbox` `HTTP 404` (`0` results), `circ_dl_np` `curl 28` timeout (`20002` ms), `au:Bonatti circumscription` `HTTP 404`.

## 3. Full-Text `PDFKit` Scans of Plausible OA Citing Papers (`12` PDFs)
Python-verified totals: **`12` non-VoR OA PDFs, `6,825,461` pdf B, `301` pp., `1,129,063` UTF-8 B, `1,079,056` chars** (all `0` matches for Theorem 18 / p. 744 / empty-TBox constant-`|M|` `NP^NExp`):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1401.3901.pdf` | Bonatti–Faella–Sauro, *JAIR* 2011 (`1401.3901`) | 573,097 | 46 | 137,853 | 131,365 | `3391081b…4f63` | Background cite only (`NP^NExp`–`NExp^NP`) |
| `ax_1404.6566.pdf` | Giordano et al., `ALC+T_min` (`1404.6566`) | 147,225 | 9 | 45,289 | 44,193 | `5343e954…a38b` | `0` hits |
| `ax_1405.1565.pdf` | Beyersdorff–Chew, *ECCC/IJCAR 2014* (`1405.1565`) | 177,522 | 9 | 40,597 | 38,373 | `20cb7ff1…f79f` | Propositional proof complexity only |
| `ax_1508.00116.pdf` | `SROIQ` + constraint networks (`1508.00116`) | 371,093 | 54 | 121,979 | 117,947 | `32ae1fb4…256f` | `0` relevant hits |
| `ax_1608.02450.pdf` | Giordano–Theseider Dupré, *TPLP 2016* (`1608.02450`) | 261,531 | 25 | 82,765 | 80,126 | `54d97f10…1151` | `0` hits |
| `ax_2306.04546.pdf` | Lutz–Manière–Nolte, *KR 2023* (`2306.04546`) | 882,860 | 42 | 215,461 | 203,427 | `a6798792…e024` | UCQ/CQ/AQ querying (`coNExp^NP` for `EL`); `0` `NP^NExp`/empty-TBox hits |
| `ax_2407.20822.pdf` | *KR 2024* circumscription in FO fragments (`2407.20822`) | 614,864 | 23 | 120,119 | 114,492 | `4e4e09ec…76a4` | `FO2`/`GF`/`C2` only; cites `BLW09` for `coNExp^NP` |
| `ax_2508.05350.pdf` | Di Stefano–Manière–Ortiz–Šimkus, *DL/KR 2025* (`2508.05350`) | 1,508,317 | 44 | 177,766 | 169,358 | `af3b25f5…660d` | Pure minimal models (all preds min.); `0` `NP^NExp`/empty-TBox/Thm 18 hits |
| `dl23_paper7.pdf` | Bonatti–Di Stefano–Ortiz–Šimkus, *DL 2023* CEUR Vol-3515 (`paper-7.pdf`) | 1,345,654 | 13 | 40,320 | 36,700 | `28cec4ef…ebe0` | `DL-Lite` global/pointwise circumscription only |
| `hal_dr16.pdf` | Delivorias–Rudolph, *RR 2016* (`lirmm-01400068`) | 524,731 | 16 | 36,494 | 35,696 | `cf7689a3…0b9a` | Grounded circumscription; `0` hits |
| `ijcai23_353.pdf` | Di Stefano–Ortiz–Šimkus, *IJCAI 2023* (`0353.pdf`) | 197,160 | 9 | 49,862 | 48,291 | `41b374bc…c198` | Pointwise circumscription (`NExpTime`); `0` relevant hits |
| `kr24_29.pdf` | Di Stefano–Šimkus, *KR 2024* Equilibrium DLs (`kr2024-0029`) | 221,407 | 11 | 60,558 | 59,088 | `ff015a05…07e6` | EDLs vs circumscription; `0` relevant hits |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `0` lines across `0/797` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1401.3476`/`jair.2763`/`Bonatti` = `0`; `circumscription` = `2` (`IIS-C-2781` affine propositional circumscription, unrelated).
- **`palomar_164.xml` & `palomar_165.xml`:** `0/0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0/0`.
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `circumscription`=`0`, `Bonatti`=`1` (`mo-444173` diffeomorphism groups), `TBox`=`0`, `2763`=`5` unrelated.
- **`hexagonmath.org/api/v1/works?q=...`:** `0/0/0/0/0`.
- **`Zenodo`:** `"1401.3476"`=`0`, `"jair.2763"`=`0`; noisy `"circumscription" "ALC"` (`3907` biology/taxonomy), `"circumscription" "empty TBox"` (`3074` taxonomy).
- **`Figshare` (`POST`):** `1401.3476`=`5` unrelated, `jair.2763`=`5` unrelated, `circumscription ALC`=`0`, `circumscription TBox`=`0`.
- **`DataCite` (`curl -g -m 20`):** `"10.1613/jair.2763"`=`1` (target `10.48550/arxiv.1401.3476`), `"1401.3476"`=`0`, `"circumscription" AND "TBox"`=`1` (`10.48550/arxiv.2508.05350`, scanned above).
- **`HAL` (`api.archives-ouvertes.fr`):** `"1401.3476"`=`0`, `"jair.2763"`=`0`, `"circumscription" "ALC"`=`0`, `"circumscription" "TBox"`=`0`, `"Revisiting Grounded Circumscription"`=`1` (`lirmm-01400068`, scanned above).
- **`arXiv API`:** `circ_alc`=`7` (`2508.05350`, `2306.04546`, `1508.00116`, `1411.0406` [`404` on PDF fetch], `1404.6566`, `1401.3901`, `1401.3476` target), `circ_tbox`=`1` (`2508.05350`), `circ_npnexp`=`0`.
- **`GitHub Issues/PRs`:** `"jair.2763"`=`2`, `"1401.3476"`=`0`, `"circumscription" "empty TBox"`=`5` — **all `6` distinct `facebookresearch/atlas-lean` PRs inspected via API (`#59768`, `#26472`, `#56160`, `#27938`, `#54984`, `#11222`)**: Lean formalizations/blueprints of JAIR 2009 definitions & already-proved undecidability Theorems 28/30 (role-minimizing `ALC`/`ALCI` with empty TBox), NOT Theorem 18 empty TBox.
- **`search_web` (`11` queries):** Checked empty-TBox `NP^NExp` / `coNP^NExp` / `Theorem 18` / `p. 744`, *KR 2006* / `LTCS-05-02`, `BFLSW 2015`, `Bonatti 2021`, `DR 2016`, `DL 2023`, `KR 2024`, `IJCAI 2023`, `DL/KR 2025`, `Lutz–Manière–Nolte 2023`, `Beyersdorff–Chew 2014`, and `Bonatti–Faella–Sauro 2011` (`0` prior resolutions of Theorem 18 with empty TBox).

## 5. Disclosed Residuals & Minor Note
- `OpenAlex` (daily IP `HTTP 429`); `S2` follow-up `openAccessPdf` lookup (`HTTP 429` at `dr16`, after `target` `140/140` succeeded); `zbMATH` (`502`/`404`/timeout); `ax_1411.0406v4.pdf` (`HTTP 404`); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Paywalled / non-OA full texts not downloaded: `BFLSW 2015` (`10.1007/978-3-319-14726-0_8`), `Bonatti 2021` (*AMAI*, `10.1007/s10472-021-09770-2`), `Bonatti–Faella–Sauro` *AIJ* 2015/2017/2019, `KR 2006` precursor (`10.25368/2022.149`), `Beyersdorff–Chew 2014` (*IJCAR*, companion `1405.1565` scanned), and non-DOI workshop entries in `S2` (e.g., *Circumscribing DL-Lite* 2012, *Minimal Model Semantics and Rational Closure in DLs* 2013, *Minimal model reasoning for modal logic* 2015).
- Minor note (non-blocking, `TARGET.md` not edited): `jair.org` returned `HTTP 200` from this environment and its official PDF (`10620/25399`) matches `arXiv:1401.3476v1` byte-for-byte.
