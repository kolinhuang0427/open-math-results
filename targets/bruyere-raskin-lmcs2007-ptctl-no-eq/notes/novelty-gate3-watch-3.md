# Gate 3 Independent Prior-Art & Novelty Check — `bruyere-raskin-lmcs2007-ptctl-no-eq`

- **Reviewer:** `watch-3` (strictly independent Gate 3; `watch-4` excluded — did **not** read prior `notes/` or reuse prior Gate 2 PDFs)
- **Target:** `targets/bruyere-raskin-lmcs2007-ptctl-no-eq/`
- **Primary Source:** Véronique Bruyère and Jean-François Raskin, *"Real-Time Model-Checking: Parameters everywhere"*, *Logical Methods in Computer Science (LMCS)* **3**(1:7), 2007, pp. 1–30 (`doi:10.2168/LMCS-3(1:7)2007`, `arXiv:cs/0701138v2`, `lmcs:2229`, `Zbl 1128.68052`; prelim. *FSTTCS 2003*, *LNCS* 2914, pp. 100–111, `doi:10.1007/978-3-540-24597-1_9`)
- **UTC Window:** `2026-12-27T08:13:44Z` – `2026-12-27T08:16:20Z`
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — `0` prior proofs of equality-free `PTCTL` decidability / $\forall\mathrm{U}_{>\alpha},\forall\mathrm{U}_{\ge\alpha}$ elimination over 1-parametric-clock discrete-timed automata, `0` refutations of `F-PTCTL`, `0` published errata; multiple loose paraphrases of BR07 as "no equality" verified verbatim below with zero proof; residuals disclosed)

## 1. Independent VoR Verification

- **Landing page:** `https://lmcs.episciences.org/2229` (`HTTP 200`, `80,430` B): confirms `0` errata/retractions and license metadata `https://arxiv.org/licenses/assumed-1991-2003` (same as Crossref).
- **VoR PDF:** `https://lmcs.episciences.org/2229/pdf` (`HTTP 200`, `384,974` B, `%PDF-1.4`, `30` pp. == published `pp. 1–30`, `91,907` UTF-8 B, `86,686` chars, SHA-256 `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46`).
  - Visually inspected **PDF p. 1**: *Logical Methods in Computer Science*, Vol. **3** (1:7) 2007, pp. 1–30; Submitted Jul. 19, 2005; Published Feb. 27, 2007; footer `© V. Bruyère and J.-F. Raskin`, `Creative Commons`.
  - Visually inspected **PDF p. 7**: **Definition 3.1 (`F-PTCTL`)** explicitly forbids `=` in $\exists\mathrm{U}_{\sim\alpha},\forall\mathrm{U}_{\sim\alpha}$ **and** forbids `>, >=` in $\forall\mathrm{U}_{\sim\alpha}$; **Footnote 6** states the preliminary *FSTTCS'03* version extended `F-PTCTL` with $\varphi\forall\mathrm{U}_{>\alpha}\varphi$ and $\varphi\forall\mathrm{U}_{\ge\alpha}\varphi$ and *"We have found a mistake in the proof of the decidability of the model-checking for this fragment."*
  - Visually inspected **PDF p. 29 (§5)** verbatim open problem: *"Is the model-checking decidable for the logic PTCTL such that equality is forbidden in the operators $\exists\mathrm{U}_{\sim\alpha}$ and $\forall\mathrm{U}_{\sim\alpha}$?"*
  - Visually inspected **PDF p. 30**: prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), confirming the license discrepancy against Episciences/Crossref `assumed-1991-2003`.
- **Self-deposit PDF:** `https://arxiv.org/pdf/cs/0701138v2` (`HTTP 200`, `384,974` B, SHA-256 `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46`) — **byte-identical** to VoR, separated from non-self totals below.

## 2. Citation Graph & Metadata Checks

- **Crossref (`10.2168/LMCS-3(1:7)2007`):** `HTTP 200`, `is-referenced-by-count=24`, `update-to=None`, `updated-by=None` (`0` errata).
- **OpenAlex (`W1994032730`):** `HTTP 200`, `cited_by_count=41` (`2026:2, 2025:1, 2024:1, 2023:1, 2022:2, ...`), `is_retracted=False`. (`filter=cites:` skipped per prior daily IP `429`.)
- **zbMATH (`1128.68052`):** `HTTP 200`, *Log. Methods Comput. Sci.* 3, No. 1, Paper 7, 30 p. (2007).
- **Semantic Scholar:** `DOI:10.2168/LMCS-3(1:7)2007` returned `HTTP 429` (stopped immediately); `ARXIV:cs/0701138` returned `HTTP 200`, `citationCount=53`, **`53/53`** citing papers (all `2005–2026`, incl. `2024` Waga–André *Hyper PTCTL*, `2026` André–Lime–Roux *LMCS* 22(2:11), `2022` André–Lime–Marinho–Sun *TOSEM*, `2022` André–Lime–Roux *LMCS* 18(1:31), `2019` Jovanović–Lime–Roux, `2018` Dai–Chen–Liu–Xia, `2017/2019` André *STTT* survey).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `26` citing DOIs (all checked/matched; extra DOIs CR-resolved: `10.1145/3672608.3707861` SAC 2025 IoT PTPN, `10.1016/j.tcs.2017.05.005` Jovanović–Kwiatkowska, `10.1016/j.ic.2014.11.001` Motallebi–Abdollahi Azgomi, `10.1016/j.tcs.2014.11.019` & `10.1007/978-3-642-13089-2_21` Di Giampaolo–La Torre–Napoli PMITL, `10.1007/978-3-540-85778-5_20` Traonouez–Lime–Roux, `10.1007/978-3-642-14509-4_1` Platzer, `10.1007/978-3-319-29510-7_3` André survey).
- **Preliminary version *FSTTCS 2003* (`10.1007/978-3-540-24597-1_9`):** Crossref `is-referenced-by-count=7`; `OCv2` `8` DOIs (extra `10.1007/978-3-540-73420-8_79` = Bozzelli–La Torre L/U-PTAs, *FMSD* 2009).

## 3. Mandatory Registries, arXiv API, Web Queries & Local Dedup

- **arXiv API:**
  - `ax_ptctl` -> `1` entry (`2407.21321v1`, *Hyper parametric timed CTL*, scanned).
  - `ax_ptctl2` -> `4` entries (`2612.39773v1` *Discrete-Time Reachability in PTAs Undecidable with Two Clocks and Two Parameters*, scanned; `2407.21321v1`, scanned; `2208.11928v1` PTA replication report; `2106.08418v1` probabilistic metric temporal graph logic).
- **Registries:**
  - `HAL` (`hal_q1`, `hal_q2`): `0` matches (`hal_q2` returned `1` physics false positive `in2p3-00125183`).
  - `DataCite` (`dc_q1`): `1` hit (`10.48550/arxiv.2407.21321`, scanned).
  - `Figshare` (`fs_q1`): `20` unrelated hits (`0` PTCTL).
  - `Zenodo` (`zn_q1`): `522` noisy hits (top `10` inspected: `Entretien Aïda Bruyère 2020`, biology/Lisp; `0` PTCTL).
  - `GitHub` issues (`gh_i`): `1` unrelated hit (`facebookresearch/atlas-lean/pull/11231`).
  - `isitsolved.com` (`tools/isitsolved_watch.py` + `md_sm` `1,141` B): `1` hit `IIS-C-7026` (`jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual`, distinct dense-time `PTCTL[<=,>=]` target from our own repo); `0` hits on `Bruyère`/`Raskin` PTCTL.
  - `lefttosolve.com` (`lts_html` `281,797` B): `0` matches.
  - `hexagonmath.org` live sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`): `0` matches.
- **Local Dedup & `novelty_grep.py`:**
  - `3,595` `TARGET.md` files, `310` `CONTESTED.md`: `0` duplicates/collisions (`15` keyword matches from `bruyère`/`raskin`/`ptctl`, all distinct papers; `jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual` and `haase-1501.06729-sp20-manyone` are distinct).
  - `910` `watch/snapshots/` files (incl. `gh-discovery-*.json` & `hexagon*`): `157` raw regex hits (mostly `strict inequality` / `Raskin` Langlands / `Bruyère` codes / `IIS-C-7026`); `novelty_grep.py` returned `13` lines across `8/910` files (`2612.39773v1` checked & scanned below; all others unrelated).
- **Web queries (`7` `search_web` queries):** checked `Bruyère–Raskin`, `Étienne André`, `Jovanović–Lime–Roux`, `Bérard–Cassez–Haddad–Lime–Roux`, `Bozzelli–La Torre`, `Alur–Henzinger–Vardi`, `Bruyère–Dall'Olio–Raskin`, `FSTTCS 2003` mistake, `LMCS-3(1:7)2007` errata, and `2020–2026` equality-free `PTCTL`. `0` prior proofs or errata found.

## 4. Full-Text `PDFKit` Scan Inventory & Verbatim Triage

Extracted with native Swift `PDFKit` (`%PDF-` verified, exact `===PAGE` counts, lowercase 64-hex SHA-256). Regex: `bruy[eè]re|raskin|ptctl|f-?ptctl|equality[- ]?free|without equality|no equality|disallowing equality|forbid.*equality|footnote\s*6|fsttcs.?03|lmcs-3\(1:7\)|0701138|1-?clock|one parametric clock|single parametric clock|u[_\s]*[>≥]|∀u|∃○`.

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `ax_1504_07838.pdf` | Non-self OA | 19 | 242,908 | 49,690 | 47,009 | `fbe33c1c261ba58f274cc094d34592c53d0882c180671883f5493fd11b727fd5` |
| `ax_1809_07177.pdf` | Non-self OA | 20 | 475,118 | 50,435 | 47,918 | `866202a4b84fe7e3ad90147f76a900d74b3694044ea8cbe6b2182e743673ff3b` |
| `ax_1907_01721.pdf` | Non-self OA | 19 | 427,290 | 93,579 | 92,337 | `a9a686215a89a7669e11d6e254b3420a281d1abe3580b22ef0cac9aecceea3b9` |
| `ax_2206_05438.pdf` | Non-self OA | 42 | 961,874 | 124,475 | 120,730 | `5acbe413799624b15dd8a6bbdc3451c4893e3df834f4af756eb5ec3a2761303e` |
| `ax_2407_21321.pdf` | Non-self OA | 29 | 530,865 | 109,130 | 99,959 | `f406c6fbf5f987bbea3120f356c3e1bfd5a401ef25dc8dcc0b783665ade51e0a` |
| `ax_2612_39773.pdf` | Non-self OA | 30 | 586,302 | 107,012 | 104,404 | `b1cea92fe5eb69221c3f84e2e80ae681be6d1451e184ad62a52eb75b41b72928` |
| `ax_cs0701138v2_self.pdf` | Self (byte-id. VoR) | 30 | 384,974 | 91,907 | 86,686 | `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46` |
| `jair_11612.pdf` | Non-self OA | 27 | 387,542 | 74,632 | 71,801 | `c17c37242d124d1393d0b4dcb1de0a157e33a121fd96f7ed42d56ef1922ce645` |
| `jaist_chaiwat05.pdf` | Non-self OA | 32 | 1,211,920 | 7,315 | 7,187 | `de3729d28d4ea9f677730bd8ad88b37983eab85d77b42041f479cb61f1325fb2` |
| `kr2023_0019.pdf` | Non-self OA | 10 | 253,891 | 62,179 | 59,355 | `11e817dc667f1df080519fb8efcc5d69bc483c778c51e67bceb73f601f6c899e` |
| `lmcs_18121_alr26.pdf` | Non-self OA | 32 | 631,644 | 99,716 | 96,863 | `6f574190aa6d93d014b34f50692bd2f51fadf4b7476683d01d06bd13a75a6494` |
| `lmcs_9070_alr22.pdf` | Non-self OA | 41 | 559,609 | 122,904 | 120,642 | `0ac6a336a6160eb0a9021065f487713c3218cd03604377916bceb624805f5054` |
| `ox_diciolla14.pdf` | Non-self OA | 28 | 712,677 | 61,883 | 59,178 | `6c6f798766196a29281d85db99d877541bddc7833712af3f192b5945e3d2e5da` |
| `ox_jovanovic14.pdf` | Non-self OA | 22 | 550,906 | 56,553 | 55,174 | `ae6428b3ce7b1f6e9c7ea1bc5d0b6d9059c44227642db5a722665ecd4f7ccdff` |
| `unito_donatelli04.pdf` | Non-self OA | 17 | 309,789 | 46,094 | 46,023 | `7faa4e2cb8f558f142ff8cecae64156cdd108ace8de534bdb885d3834cd26bd4` |
| `utwente_han09.pdf` | Non-self OA | 218 | 5,223,681 | 432,571 | 416,710 | `fd234fbb0f05258b95966b14d0bdbcf3cc56c54b67c77f4df7da86771560211d` |
| `vor_lmcs2229.pdf` | VoR | 30 | 384,974 | 91,907 | 86,686 | `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46` |
| **Non-self disjoint total (15)** | — | **586** | **13,066,016** | **1,498,168** | **1,445,290** | **15/15 unique** |
| **Including VoR + self (17)** | — | **646** | **13,835,964** | **1,681,982** | **1,618,662** | **16/17 unique** |

### Verbatim Check of Loose Paraphrases & Key Citers (`0` Prior Proofs)
1. **`ax_2407_21321.pdf`** (Waga & André, *IEEE TCAD* 2024, `Hyper Parametric Timed CTL`): **accurately** quotes BR07's actual restriction: *"for the 'F-PTCTL' fragment (in which equalities are forbidden in all operators, and inequalities with $\ge$ and $>$ are forbidden in the $\forall\mathrm{U}$ operators), model checking PTAs with a single parametric clock is proved to be decidable [BR07, Corollary 3.11]"* — no extension to full equality-free `PTCTL`.
2. **`ax_1907_01721.pdf`** (É. André, *STTT* 2017/2019, p. 9): *"provided the formula does not use equality constraints; otherwise the problem becomes undecidable [BR07]"* — loose paraphrase, **zero proof** of $\forall\mathrm{U}_{>\alpha},\forall\mathrm{U}_{\ge\alpha}$ elimination.
3. **`lmcs_9070_alr22.pdf`** (É. André, D. Lime, O. Roux, *LMCS* 18(1:31) 2022, p. 31:3): *"provided no equality appears in the formula"* — loose paraphrase, **zero proof**.
4. **`ax_2206_05438.pdf`** (É. André, D. Lime, D. Marinho, J. Sun, *ACM TOSEM* 2022): *"while the equality must be forbidden in PTCTL formulae to make the problems decidable"* — loose paraphrase, **zero proof**.
5. **`ax_1809_07177.pdf`** (L. Dai, T. Chen, Z. Liu, B. Xia, 2018): *"if equality is not allowed in the formula"* — loose paraphrase, **zero proof**.
6. **`ax_2612_39773.pdf`** (H. Tan & X. Wang, `2026-12-23`): discrete-time reachability undecidability for **2 clocks, 2 parameters** — distinct problem (`0` hits on `PTCTL`/`Bruyère`/`Raskin`).
7. **`lmcs_18121_alr26.pdf`** (*LMCS* 22(2:11) 2026), **`jair_11612.pdf`** (Timed ATL), **`kr2023_0019.pdf`**, **`ox_diciolla14.pdf`**, **`ox_jovanovic14.pdf`**, **`ax_1504_07838.pdf`**, **`unito_donatelli04.pdf`**, **`utwente_han09.pdf`**: background citations only.

## 5. Disclosed Residuals

1. **`S2` DOI endpoint `429` & OpenAlex `filter=cites:` skipped:** `S2 DOI:10.2168/LMCS-3(1:7)2007` returned `HTTP 429` (stopped immediately), mitigated by `S2 ARXIV:cs/0701138` (`HTTP 200`, `53/53` citers) and `OCv2` (`26` DOIs); `OpenAlex filter=cites:` was not queried (prior daily IP `429`).
2. **Paywalled / anti-bot / HTTP-405 PDFs not full-text scanned:** `hal_02010912` (Anubis HTML `12,542` B, skipped — not bypassed), other HAL URLs (`hal-01425696`, `hal-02939637`, `hal-02939617`, `hal-00489033`, `lirmm-00679892v2`), `ieice_tanimoto05.pdf` (`HTTP 405`), and closed/publisher follow-ups (incl. `10.1145/3672608.3707861` SAC 2025, `10.1007/s10703-009-0074-0` Bozzelli–La Torre, `10.1016/j.tcs.2014.11.019` PMITL, `10.1007/978-3-540-85778-5_20` Traonouez–Lime–Roux, `10.1007/978-3-540-30206-3_20`, `10.1016/j.ipl.2006.11.018`, `10.1109/RTSS.2005.22`, `10.1007/978-3-319-45243-2_30`, `10.1007/978-3-319-99810-7_12`, `10.1109/QEST.2008.34`).
3. **Low PDFKit text extraction:** `jaist_chaiwat05.pdf` (`32` pp., `7,315` UTF-8 B) is an image-heavy slide deck; p. 1 visually confirmed *A Parametric Model Checking Approach for Real-Time Systems Design*, Chaiwat Sathawornwichit, JAIST (2005, predates LMCS 2007).
