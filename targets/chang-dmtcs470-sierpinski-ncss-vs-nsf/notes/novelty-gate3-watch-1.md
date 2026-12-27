# Gate 3 Independent Novelty & Prior-Art Check — `chang-dmtcs470-sierpinski-ncss-vs-nsf`

- **Reviewer:** `watch-1` (strictly independent fresh Gate 3; `watch-3` excluded [G2], prior `watch-2` Gate 3 aged out; no prior Gate 2/3 PDFs or `notes/` files were read or reused)
- **UTC window:** `2026-12-27T09:32:03Z` → `2026-12-27T09:35:54Z`
- **Target:** Shu-Chiuan Chang and Lung-Chi Chen, *"Number of connected spanning subgraphs on the Sierpinski gasket"*, *DMTCS* Vol. 11:1 (2009), pp. 55–78 (`doi:10.46298/dmtcs.470`, `hal-00988182` v1, `arXiv:0806.0701v1`), Section 6 (*Discussion*), p. 74 (PDF p. 20)
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — **0 prior proofs, 0 disproofs, 0 collisions** found across all freshly queried sources and `21` newly downloaded & full-text-scanned non-VoR PDFs + VoR)

## 1. VoR Verification & Self-Deposit Separation

- **Canonical VoR PDF** (`https://dmtcs.episciences.org/470/pdf` → `301` → `https://dmtcs.episciences.org/articles/470/download`, `HTTP 200`):
  - Pages: **`24`** == published **`pp. 55–78`**
  - Size: **`207,857` bytes** (`50,917` UTF-8 extracted bytes, `46,011` chars)
  - SHA-256: **`c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1`**
  - Masthead & dates (PDF p. 1): `received June 4, 2008, revised January 13, 2009, accepted January 14, 2009` (`17.95` yrs)
  - License note: landing page declares `hal-authorisation-v1`; PDF p. 1 footer prints `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - Errata / updates: **`0`** on landing page (`landing.html`, `148,839` B), Crossref `update-to: None`, HAL `hal-00988182` `version_i=1, status_i=11`.
  - Visual check of PDF p. 20 (`TARGET.md` verbatim quote): matches verbatim (*"We conjecture that this inequality holds for all the generalized Sierpinski gasket."*, eq. (61) prints `\tilde{z}_G = \lim_{v(G)\to\infty} \frac{\ln N_{SF}(G)}{v(G)}`, prose prints `N_{CSSG}` without underscore before `G`, Table 9 reports `z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}` for `(2,2),(2,3),(2,4),(3,2),(4,2)`).
- **Separated self-deposit:** `arXiv:0806.0701v1` (`2008-06-04`, `25` pp., `235,302` B, SHA-256 `9fa640ee00bafdb3f73b1de82c00c1a081b64d070ebf4dc84925ef02430e9ccd`) — distinct binary from VoR, repeats the same §VI conjecture on PDF p. 21.
- **Separated same-author companion paper** (spanning forests, `dmtcs.441`): VoR `comp_dmtcs441.pdf` (`22` pp., `208,387` B) and preprint `math-ph/0612083v1` (`31` pp., `234,793` B).

## 2. Local Deduplication & Snapshot Grep

- **`tools/novelty_grep.py` across `watch/snapshots/**` (`918` files):**
  - Broad query (`"dmtcs.470" "dmtcs/470" "0806.0701" "hal-00988182" "Chang" "Sierpinski" "NCSS" "spanning forest"`): `58` lines across `57/918` files (`0.88s`) — all unrelated (e.g., `palomar` Mazurkiewicz/Sierpiński line sets, `trureturing` Sierpiński isolation note, `erdosproblems` Sierpiński numbers, `10.46298/fi.12478` disjoint Steiner trees, `RFT-SIRM/Phi-Genesis` Laplacians, `sierpinski-pentagon-cycle-entry-conjecture.R1`).
  - Strict query (`"dmtcs.470" "dmtcs/470" "0806.0701" "hal-00988182" "ncss_g" "ncssg" "connected spanning subgraphs" "sierpinski gasket" "sierpiński gasket"`): `2` lines across `2/918` files (`0.35s`) — both `AI-Has-Taste.atom` `CC-P04` (pinched Sierpiński gasket removable edge sets, TAOCP 7.2.2.3-227; unrelated).
- **5-way local dedup (`targets/*/TARGET.md` & `RESULTS.md`):** `0` sibling targets (`10` `sierpinski`/broad hits and `7` `ncss|spanning forest|sierpiński gasket` hits are all distinct problems: `aaronson-1207.5321-sierpinski-linear`, `eguia-dmtcs626-dom-arboricity-bound`, `ghr95-b18-lf3edge-deg5`, `jakoby-tr02-021-sp-erew-logn`, `teufl-dmtcs471-self-similar-enum`, `thiery-0912.2619-forest-tree-incidence-rank`, plus self). `RESULTS.md`: `1` unrelated hit (Sierpiński space in topology).

## 3. Registries, Citation APIs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `"Sierpinski"` (`conjecture: 7, open: 1, receipt: 1, report: 1`) — unrelated (Kapovich–Kleiner carpet, Sierpiński numbers/5/n, carpet domination, Erdős 1113).
  - `"connected spanning"` (`open: 9, outclaim: 14, report: 53`) — `0` Sierpiński/gasket hits.
  - `"spanning forest"` (`open: 2, outclaim: 4, report: 6`) — `9e58653d165a` is dense graphs, unrelated.
  - `"Tutte polynomial"` (`outclaim: 3, report: 2`) — `0` Sierpiński/gasket hits.
- **`lefttosolve.com/api/problems`:** `q=Sierpinski` (`0`), `q=spanning forest` (`0`).
- **`hexagonmath.org` (`/api/v1/works` + sitemap index `2609-0`..`2612-1`):** `q=Sierpinski` (`2`: `2612.00225`, `2611.01458`), `q=gasket` (`5`), `q=connected spanning` (`4`), `q=spanning forest` (`11`), `q=Tutte polynomial` (`12`) — **`0`** relevant hits.
- **GitHub repo search** (`sierpinski spanning`): `0` repos (`HTTP 200`).
- **Zenodo API:** `q=Sierpinski gasket "spanning subgraphs"` (`total=527`) and `q="Sierpinski gasket" "spanning"` (`total=28,910`) — top 15 inspected each; `0` relevant hits (`25075871` Brownian crossing, `23098422` first-passage times, `25076999` minimal SF on rough trees, `24141517` weighted SF of `K_n`).
- **HAL API:** `halId_s:hal-00988182` (`1` doc, v1, status 11); exact phrase query `("connected spanning subgraphs" OR "spanning forests") AND "Sierpinski gasket"` returned `2` docs (`hal-00988182` = `dmtcs.470`, `hal-00972319` = `dmtcs.441`).
- **arXiv API:** `id_list=0806.0701,math-ph/0612083,1006.5333` (`0806.0701v1`, `0612083v1`, `1006.5333v2`); query `(Sierpinski gasket OR Sierpinski graph) AND (connected spanning OR spanning forests OR Tutte polynomial)` returned `3` docs (`1207.6864v2`, `0806.0701v1`, `math-ph/0612083v1`).
- **Citation APIs:**
  - **OpenAlex single-work** (`filter=cites:` skipped per daily IP `429` rule): `W2163322752` (`dmtcs.470`) `cited_by_count=11` (`counts_by_year`: `2025:2, 2024:1, 2021:1, 2015:2, 2014:1, 2013:2`); `W1652009593` (`dmtcs.441`) `12`; `W2065194741` (Donno–Iacono 2013) `25`.
  - **Semantic Scholar:** `dmtcs.470` **`10/10`** (`ARXIV:0806.0701` identical `10/10`), `dmtcs.441` **`10/10`**, Donno–Iacono `2013` **`21/21`**. (S2 `/paper/search` returned **`HTTP 429`** — stopped immediately.)
  - **OpenCitations v2:** `dmtcs.470` **`2/2`** (`10.29130/dubited.843613`, `10.1063/5.0198753`), `dmtcs.441` **`4/4`**, Donno–Iacono **`13/13`**.
  - **Crossref (`dmtcs.470`):** `HTTP 200`, `is-referenced-by-count=2`, `update-to=None`, `relation.is-same-as=[hal-00988182v1]`.
- **Targeted `search_web` queries (`15`):**
  1. `"connected spanning subgraphs" "spanning forests" "Sierpinski gasket"`
  2. `"Shu-Chiuan Chang" "Lung-Chi Chen" "Number of connected spanning subgraphs on the Sierpinski gasket" conjecture`
  3. `"T(G,1,2)" "T(G,2,1)" OR "Tutte polynomial" "Sierpinski gasket" "growth constant"`
  4. `"Donno" "Iacono" "Sierpinski" "spanning forests" "connected spanning subgraphs"`
  5. `"10.46298/dmtcs.470" OR "0806.0701" "Sierpinski"`
  6. `"spanning forests" "connected spanning subgraphs" "Sierpinski" 2015 OR 2020 OR 2022 OR 2024 OR 2025 OR 2026` (no summary returned)
  7. `"Sierpinski gasket" "spanning subgraphs" "growth constant" "inequality" OR "larger than"`
  8. `"Shu-Chiuan Chang" "spanning forests" "Sierpinski" "conjecture" OR "proved" OR "theorem"`
  9. `"Hong-Xia Ma" "Xian'an Jin" "Meiqiao Zhang" "connected sets" "Sierpinski"`
  10. `"10.1142/S1793830922500586"` (+ 5 follow-ups: `Sierpinski gasket connected spanning subgraphs 2024..2026`, `10.1063/5.0198753`, Jakovac `2-parametric generalization`, `spanning forests Sierpinski gasket 2025..2026`, Chang–Shrock `2050249` regular 2D lattices).

## 4. Full-Text OA PDF Scan Inventory (`22` pairwise SHA-256 distinct PDFs)

All PDFs extracted freshly with `PDFKit` (`extract_bin`; verified `=== PDF_PAGE 1 ===` present in every `.txt`) and full-text regex-scanned for `conjecture|spanning forest|connected spanning|NCSS|z_SG|T(...,1,2)|T(...,2,1)|larger than|greater than|outgrow|470|0806.0701`.

### 4a. Disjoint Non-Self, Non-Companion, Non-VoR OA PDFs (`18` PDFs)

| File | Work / Source | Role | pp. | PDF bytes | UTF-8 bytes | Chars | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `c441_chang_roeder19.pdf` | Chang, Roeder & Shrock (2019), `arXiv:1911.04012v1` (`10.1063/1.5127667`) | citer of `dmtcs.441` | 41 | 1,412,756 | 121,069 | 117,923 | `f870bf1349ddaed8aa3c0135cf649a82a029db1794967a35d025e20c8ac83916` |
| `c441_teufl_wagner09_471.pdf` | Teufl & Wagner (2009), *DMTCS* 11:1 (`10.46298/dmtcs.471`) | citer of `dmtcs.441` | 22 | 208,089 | 42,920 | 41,354 | `e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a` |
| `c470_chang_chen08_476.pdf` | Chang & Chen (2008/2010), *DMTCS* 12:3 (`10.46298/dmtcs.476`, `0806.0721`) | direct citer `dmtcs.470` | 26 | 264,192 | 62,866 | 56,961 | `2443dccdb5853e496d3d479db690fc00cfe7e7f713f36497473b20dd77424129` |
| `c470_chang_shrock24.pdf` | Chang & Shrock (2024/2025), `arXiv:2409.19863v1` (`10.1007/s10955-025-03398-w`) | direct citer `dmtcs.470` & `441` & Donno | 43 | 781,074 | 77,394 | 75,900 | `fd582fbaf2eee4482bff1eb640e9bae176db36e292f8a5ce8a3e550ecb8add70` |
| `c470_chang_yan11.pdf` | Chang, Chen & Yan (2011/2013), `arXiv:1103.2203v1` (`10.2298/FIL1301023C`) | direct citer `dmtcs.470` & `441` | 26 | 243,861 | 48,414 | 45,317 | `124d6c202eac8aa3c6aa150b38d70d9825a954ee78eeba9df0f7098ff7652baa` |
| `c470_donno_iacono10.pdf` | Donno & Iacono (2010/2012/2013), `arXiv:1006.5333v2` (`10.1515/advgeom-2013-0017`) | direct citer `dmtcs.470` & `441` | 30 | 356,713 | 66,353 | 62,703 | `c0f90e3670df256ce0a7ec7cb0832285e1bb9d890f9bb05490a5a40d18a1389e` |
| `c470_koparal21.pdf` | Koparal & Özdemir (2021), *Düzce Univ. J.* (`10.29130/dubited.843613`) | direct citer `dmtcs.470` | 13 | 807,981 | 34,241 | 28,730 | `6906e0f9a99944da0419bea1177138397c2f1d5f030d62242563057555524d3f` |
| `c470_ma_jin25.pdf` | Hongxia Ma, Xian'an Jin & Meiqiao Zhang (2025), `arXiv:2511.01319v2` | direct citer `dmtcs.470` (`S2[9]`) | 17 | 1,076,142 | 34,412 | 32,002 | `12e8a74a67ad18e57c30c03374e1677b0c88ae320490874f3a146788189271f9` |
| `c470_peng12.pdf` | Junhao Peng & Guoai Xu (2012/2013 v2), `arXiv:1207.6864v2` (`10.1007/s10955-015-1225-x`; S2 adds Jian-Shen Xiong) | direct citer `dmtcs.470` & `441` & Donno | 19 | 214,453 | 33,945 | 33,195 | `33e5c103c95f70f66e554167bbd60dd0dc21ba440f70079c56f6b7b9ef220595` |
| `cdonno_alvarez23.pdf` | Alvarez (2023/2024), `arXiv:2306.06054v3` (`10.1088/1742-5468/ad64bc`) | citer of Donno–Iacono | 36 | 6,519,184 | 69,303 | 68,254 | `df68f60de0d8324d656d6475503d20c0071a135bc65204fcd3891a8a5ebab11d` |
| `cdonno_dangeli26.pdf` | D'Angeli, Hammer & Rodaro (2026), `arXiv:2603.09514v1` (`10.26493/1855-3974.3778.53b`) | citer of Donno–Iacono | 16 | 499,964 | 37,803 | 36,624 | `e7723f79ec43765688caec6724c423f6e2ad3289bf3bee91b2021e6c34321ce7` |
| `rel_ars157_05.pdf` | A.W. Aboutahoun & F. El-Safty (2023), *Ars Combinatoria* 157:53–63 (`10.61091/ars157-05`) | related Tutte self-similar | 11 | 275,427 | 25,452 | 25,016 | `fd06bd4e7af01c69e4985460a42b6a59e0ebfc2ac6af40c08c31a1d4cbd73568` |
| `rel_chang_chen10_ao.pdf` | Chang & Chen (2010/2012), `arXiv:1005.3627v1` (`10.1142/s0217979212501287`) | related `SG` acyclic orient. | 20 | 187,896 | 33,603 | 30,997 | `bc84c59363888bc8f7062eb52301b45dba15c4d8a2d39e48fc826c67e7a2f6eb` |
| `rel_chang_shrock12_zeros.pdf` | Chang & Shrock (2012/2013), `arXiv:1209.0020v1` (`10.1016/j.physleta.2013.01.017`) | related `SG` Potts zeros | 6 | 249,207 | 21,752 | 21,311 | `89070a11ed0392ba0947587bde753b822d6233373f1b76b6548d13e3136c62ad` |
| `rel_steiner25_fi12478.pdf` | Yang, Li & Mao (2025), `arXiv:2310.16463v3` (`10.46298/fi.12478`) | related Sierpiński Steiner trees | 24 | 493,011 | 55,218 | 51,970 | `981deb8678e0f0890863f65d90b937e01b4ebd8aed0ad4bac4a20735162b7ebb` |
| `rel_teufl_wagner06_3494.pdf` | Teufl & Wagner (2006), *DMTCS proc. AG* (`10.46298/dmtcs.3494`) | related Sierpiński spanning trees | 4 | 149,923 | 8,082 | 7,891 | `6c55482a1acfd8bae6ea47dbc7dfac38c10ecaf7af9fd768013857ccf116055f` |
| `rel_teufl_wagner11_eljc.pdf` | Daniele D'Angeli & Alfredo Donno (2011), *EJC* 18:1 P16 (`10.37236/503`) | related weighted ST self-similar | 28 | 247,118 | 55,357 | 53,190 | `9ee073b06c76ebed6ebe3acc0cae55e2081940d6035969d3d1ea45014c55e374` |
| `rel_ust13_1305.pdf` | Shinoda, Teufl & Wagner (2013), `arXiv:1305.5114` | related UST on Sierpiński | 36 | 974,439 | 105,004 | 98,683 | `5395353fbeeb9d71a517120eeca288cbe0efdfc9a2a1724deae0bed37c7c7568` |
| **Subtotal (disjoint non-self OA)** | `18` unique non-self, non-companion, non-VoR PDFs | — | **418** | **14,961,430** | **933,188** | **888,021** | pairwise distinct |

### 4b. VoR, Self-Deposit & Same-Author Companion PDFs (`4` PDFs)

| File | Work / Source | Role | pp. | PDF bytes | UTF-8 bytes | Chars | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `vor.pdf` | Chang & Chen (2009), *DMTCS* 11:1, pp. 55–78 (`10.46298/dmtcs.470`) | VoR | 24 | 207,857 | 50,917 | 46,011 | `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1` |
| `self_ax0806_0701.pdf` | Chang & Chen (2008), `arXiv:0806.0701v1` (preprint of `dmtcs.470`) | self-deposit preprint | 25 | 235,302 | 46,683 | 41,811 | `9fa640ee00bafdb3f73b1de82c00c1a081b64d070ebf4dc84925ef02430e9ccd` |
| `comp_ax0612083.pdf` | Chang & Chen (2006), `arXiv:math-ph/0612083v1` (preprint of `dmtcs.441`) | same-author companion preprint | 31 | 234,793 | 50,821 | 43,912 | `1ab0e53f7a37baf91a0bd0d99c190e9ac110f131994febf53c8723bbadb5a34b` |
| `comp_dmtcs441.pdf` | Chang & Chen (2008), *DMTCS* 10:2 (`10.46298/dmtcs.441`) | same-author companion VoR | 22 | 208,387 | 55,904 | 49,059 | `a00cdbe809b961c23c55d260fe3d6f63aad257e18485db16d9ace494418369ac` |
| **Subtotal (VoR + self + companion)** | `4` unique PDFs | — | **102** | **886,339** | **204,325** | **180,793** | pairwise distinct |

- **Grand total (all pairwise distinct SHA-256, `4a + 4b`):** **`22` PDFs, `520` pages, `15,847,769` PDF bytes, `1,137,513` UTF-8 bytes, `1,068,814` chars**.

### Key Technical Checks on Closest Papers

- **Donno & Iacono (`c470_donno_iacono10.pdf`, `arXiv:1006.5333v2`, *Adv. Geom.* 2013):** Props. 3.7 & 4.10 derive recursions for `T_n(1,2)` and `H_n(1,2)`; Props. 3.9 & 4.11 derive recursions for `T_n(2,1)` and `H_n(2,1)`. Full-text regex hits for `larger|greater|inequalit|conject|smaller|exceed|outgrow|compare|versus|vs.` = **`0`**. Does NOT compare `N_{CSS_G}` vs `N_{SF}` or prove `z > \tilde{z}`.
- **Ma, Jin & Zhang (`c470_ma_jin25.pdf`, `arXiv:2511.01319v2`):** Newly retrieved in this Gate 3 (resolves `S2[9]`). Enumerates connected vertex sets (lattice animals) in finite cylindrical grids; cites Chang–Shrock 2020 (`Int. J. Mod. Phys. B 34, 2050249`, 2D regular lattices), not Sierpiński gaskets.
- **Chang & Shrock (`c470_chang_shrock24.pdf`, `arXiv:2409.19863v1`, *JSP* 2025):** Mentions `dmtcs.470` in passing in the bibliography (`[46]`) while studying Potts zeros on Hanoi graphs; `0` comparison of `z` vs `\tilde{z}`.
- **Chang & Chen (`c470_chang_chen08_476.pdf`, `dmtcs.476`), Chang–Chen–Yan (`c470_chang_yan11.pdf`), Peng–Xiong–Xu (`c470_peng12.pdf`), Teufl–Wagner (`c441_teufl_wagner09_471.pdf`, `rel_teufl_wagner06_3494.pdf`), D'Angeli–Donno (`rel_teufl_wagner11_eljc.pdf`), `rel_ars157_05.pdf`, `cdonno_alvarez23.pdf`, `cdonno_dangeli26.pdf`, `rel_chang_chen10_ao.pdf`, `rel_chang_shrock12_zeros.pdf`, `rel_steiner25_fi12478.pdf`, `rel_ust13_1305.pdf`, `c441_chang_roeder19.pdf`, `c470_koparal21.pdf`:** `0` proofs, disproofs, or comparisons of `N_{CSS_G}(SG_{d,b})` vs `N_{SF}(SG_{d,b})`.

## 5. Disclosed Residuals (Unretrieved / Blocked — Not Bypassed)

- **OpenAlex `filter=cites:` skipped** due to daily IP `429`; `W2163322752` reports `cited_by_count=11` vs `S2=10` (likely `1` unenumerated citing record beyond S2's 10).
- **Semantic Scholar `/paper/search`:** `HTTP 429` (stopped immediately).
- **zbMATH API:** `URLError SSL: CERTIFICATE_VERIFY_FAILED` (not bypassed).
- **DataCite API:** `10.46298/dmtcs.470` returned `HTTP 404`; search query timed out.
- **HAL PDF downloads** (`hal-00988182`, `hal-04675790`): returned `12,566` B non-PDF HTML (likely bot gate; not bypassed).
- **TUBITAK PDF** (`10.3906/mat-1907-18`, Özdemir 2019 intrinsic metric/geodesics on `SG(3)`): `HTTP 403` (not bypassed).
- **Closed/paywalled citing papers not retrieved:** Chang–Chen (2024, `10.1063/5.0198753`, generalized independent sets), Jakovac (2014, *Ars Comb.* 116:395–405, `S[n,k]` hamiltonicity/coloring), Teufl–Wagner (2010, `10.1016/j.dam.2010.05.006`, matchings), Hanlin Chen (2022, `10.1142/s1793830922500586`, compound graphs), Gong–Jin (2017, `10.1016/j.physa.2017.04.073`), Chang–Shrock (2020, *IJMPB* 34, `2050249`, 2D regular lattices), and Donno–Iacono's `2026`+ / remaining paywalled citers (all `2013–2021` Elsevier/Springer/IOP titles in `s2_donno13.json`).
- **Citers of `arXiv:1006.5333` / `10.1515/advgeom-2013-0017`:** `OCv2=13`, `S2=21`, `OA=25`; `4` OA-only citers beyond S2 were not individually enumerated because `filter=cites:` was skipped.
