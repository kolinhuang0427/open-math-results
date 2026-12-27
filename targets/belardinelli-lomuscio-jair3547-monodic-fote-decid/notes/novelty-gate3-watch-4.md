# Gate 3 Novelty & Prior-Art Audit — `belardinelli-lomuscio-jair3547-monodic-fote-decid`

- **Auditor:** `watch-4` (independent Gate 3; did not author target, did not Gate-2 it, did not read `notes/` or reuse Gate 2 PDFs)
- **UTC Window:** `2026-12-27T09:50:40Z`–`2026-12-27T09:52:22Z`
- **Target:** `targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/` (`owner: scout-3`, `status: candidate`, `outcome: proved`, `TARGET.md` SHA-256 `2198b68cb1ba7f70ae633fc3d9d3d537dd8738b8e89fb5c61ef476aa17321a83`, untouched)
- **Verdict:** **`G3_PASS` (`OPEN_SO_FAR`)** — zero prior proofs found for undecidability ($\Pi_1^0$-hardness / completeness of satisfiability, $\Sigma_1^0$-hardness / completeness of validity) of the `nl`-bearing classes of monodic first-order temporal-epistemic logic over quantified interpreted systems ($\mathsf{QIS}$) in Table 1 (p. 7) of Belardinelli & Lomuscio (*JAIR* 45, 2012, §6 p. 41).

## 1. Version of Record (VoR) & Self-Deposit Verification

- **Paper:** Francesco Belardinelli and Alessio Lomuscio, *Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results*, *Journal of Artificial Intelligence Research* **45** (2012), pp. 1–45 (submitted `11/11`; published `9/12`, landing date `Sep 10, 2012`; age ~14.3 years).
- **Identifiers:** DOI `10.1613/jair.3547`, `jair:10777/25734`, arXiv `1401.5849v1`, HAL `hal-00833246` (metadata-only).
- **VoR PDF (`vor_jair3547.pdf`):** `https://www.jair.org/index.php/jair/article/download/10777/25734`; `%PDF-` magic verified; `45` PDF pages matching printed `pp. 1–45`; `377,213` bytes; `129,073` UTF-8 text bytes; `120,405` chars; SHA-256 `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32`.
- **Self-deposit (`self_1401_5849v1.pdf`):** Byte-identical to `vor_jair3547.pdf` (same SHA-256 `80eeb90e...4e32`), tracked separately below.
- **Page, errata & license checks:** Verified p. 1 (`Submitted 11/11; published 9/12`, `©2012 AI Access Foundation. All rights reserved.`), §6 p. 41 verbatim open problem (*"Given this, it remains of importance to investigate the questions pertaining to computational aspects of the formalisms introduced, including their decidability and the computational complexity of the satisfiability and model checking problems..."*), and landing page `https://www.jair.org/index.php/jair/article/view/10777` (`Sep 10, 2012`; `0` matches for `errat|corrig|retract`; `CR update-to: None`, `OA is_retracted: False`).

## 2. Citation Graph, APIs, Registries & Dedup

| Source | Status / Count | Key Notes |
| --- | --- | --- |
| Crossref (`10.1613/jair.3547`) | `HTTP 200`, `refby: 20` | `update-to: None`. |
| OpenAlex (`W2131724154`) | `HTTP 200`, `cb: 40` | `is_retracted: False`; `counts_by_year`: `2025:1, 2024:2, 2023:4, 2022:4, 2021:2, 2020:5, 2019:2, 2018:6, 2017:2, 2015:9, 2014:3`. `filter=cites:` skipped (daily `429`). |
| OpenCitations v2 (`OCv2`) | `HTTP 200`, `25` rows (`22` distinct DOIs) | `17` overlap `S2_DOI`; `5` OC-only DOIs resolved via CR below. |
| Semantic Scholar DOI (`S2_DOI`) | `HTTP 200`, `36/36` (`next: None`) | Enumerates `36` citers (2013–2025); `S2_ARX` (`1401.5849`) returned `429` (stopped immediately, not retried). |
| DataCite (`DC`) | `HTTP 200`, `0` hits | Query: `Belardinelli+Lomuscio+monodic`. |
| Zenodo (`ZEN`) | `HTTP 200`, `115` hits | Unrelated Italian/physics/corpus records (`0` target hits). |
| Figshare (`FIG`) | `HTTP 200`, `0` hits | No matching records. |
| HAL (`HAL`) | `HTTP 200`, `1` hit | Only self metadata `hal-00833246` (no PDF). |
| `isitsolved` (`claims.md` snapshot) | Local grep, `0` matches | No matching claims. |
| `lefttosolve.com` (`LTS`) | `HTTP 200`, `279,304` B | `0` hits for `belard`, `lomus`, `monodic`. |
| `hexagonmath.org` (`HX`) | `HTTP 200`, `6` sitemaps | `pages.xml`, `2609-0.xml`, `2610-0.xml`, `2611-0.xml`, `2612-0.xml`, `2612-1.xml` (via `curl`); `0` hits. |
| GitHub repo search (`GH`) | `HTTP 200`, `15` hits | Dictionary/dice/monorepo false positives (`0` logic/target hits). |
| Local `novelty_grep.py` | `3` lines across `2/918` files (`0.57s`) | Query: `"Belardinelli" "Lomuscio" "jair.3547" "1401.5849" "monodic" "temporal-epistemic" "quantified interpreted" "QIS^" "no learning" "Kurucz"`. All `3` lines unrelated (`faia200086`, `ijcai.2018/11`, `5109/21043` monodic Kleene algebras). |
| Local 5-way dedup | `3,595` `TARGET.md` / `918` snapshots | Only hit: `belardinelli-lomuscio-jair3547-monodic-fote-decid` (self); `0` duplicate siblings. |

### `5` OCv2-Only DOIs (Not in `S2_DOI`, Resolved via Crossref)

1. `10.1007/978-3-031-43448-8_3` (2023, Pinto — *Analysis and Design of Uncertain Cyber-Physical Systems*, **scanned via arXiv**: `ax_2308_00052.pdf`)
2. `10.1007/978-3-319-62864-6_21` (2018, Wang — *Beyond Knowing That: A New Generation of Epistemic Logics*, **scanned via arXiv**: `ax_1605_01995.pdf`)
3. `10.1007/978-981-19-3359-2_1` (2022, Rybakov — *Temporal Logic in Multi-agent Environment*, closed; residual)
4. `10.1007/978-981-99-3068-5_7` (2023, Rybakov — *Multi-agent Modal Logic Evaluating Implicit Information*, closed; residual)
5. `10.31449/inf.v43i2.1617` (2019, Ahmadi, Fallah, Pourmahdian — *On the Properties of Epistemic and Temporal Epistemic Logics of Authentication*, unretrieved; residual)

### Targeted Web Searches (`14` queries)

Searched across exact author/term combinations: `Belardinelli`, `Lomuscio`, `Patrizi`, `Michaliszyn`, `Kurucz`, `Wolter`, `Zakharyaschev`, `Kontchakov`, `Hodkinson`, `Gabelaia`, `van der Meyden`, `Jamroga`, `Malvone`, `jair.3547`, `1401.5849`, `monodic`, `first-order temporal-epistemic`, `QIS`, `no learning`, `perfect recall`, `Wang tiling`, `Pi_1^0`, `recursively enumerable`, `undecidable`, and `Gabbay-Kurucz-Wolter-Zakharyaschev 2003 Ch. 13.2`. Zero prior proofs of monodic 1-variable `QIS^{nl}` undecidability via `nl`-only synchronization surfaced.

## 3. Full-Text PDF Scans (`PDFKit` / Swift)

All `13` PDFs passed `%PDF-` magic check, page-count extraction, and page-1 identity verification.

### Non-Self Disjoint OA PDFs (`11` PDFs, `11/11` unique SHAs)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1406_2783.pdf` | non-self | 15 | 204,283 | 38,831 | 38,227 | `84922a4b55a2ba995ec5e38ab5d6e642b594c1dc78d439ae28705889dc5d80aa` | Rybakov (2014) propositional non-transitive LTL admissibility; bibliography ref. only. |
| `ax_1503_08761.pdf` | non-self | 13 | 188,464 | 33,302 | 32,822 | `de91175a949db71932fc23204a2b9c0b57f741638d381977ce57b15ad3e49138` | Rybakov (2015) propositional intransitive LTL; bibliography ref. only. |
| `ax_1605_01995.pdf` | non-self | 36 | 369,337 | 98,966 | 96,327 | `298782e6ee1498ba52317ebb71655d48425102226a084ac3fc02b2c93ab51805` | Wang (2016/2018) survey *Beyond knowing that*; cites BL11/BL12 background only. |
| `ax_1803_10508.pdf` | non-self | 20 | 267,324 | 54,990 | 52,409 | `25678bafbc589f9bbcbf541b10e5e112c0a808b227514db047770a40efe4a423` | Padmanabha–Ramanujam (2018) bundled FOML fragments; unrelated to `QIS^{nl}`. |
| `ax_2202_00610.pdf` | non-self | 42 | 626,550 | 175,663 | 151,742 | `0c484933b51079d59cbc0765947e0a508b802015636af07602d1a3be8225befd` | Artale et al. (2022) FOTL on *finite* traces (`m × 2^n` corridor tiling for `EXPSPACE`); no epistemic `QIS^{nl}`. |
| `ax_2202_01581.pdf` | non-self | 33 | 438,447 | 99,510 | 93,430 | `5fe6e5538347d78fbdd630bfa118f06eaa4a3cc8c3dabba1cc623b265401395c` | Liu et al. (2022) *Are Bundles Good Deals for FOML?* (`∀x∃y□` tiling); no `QIS^{nl}`. |
| `ax_2308_00052.pdf` | non-self | 28 | 1,450,615 | 90,907 | 86,110 | `c473e4daa02e61196b7689e65b1315c14e9bb58dc5facb4dc05c2366c31126c6` | Pinto (2023) uncertain cyber-physical systems; ref. only. |
| `ax_2506_01421.pdf` | non-self | 16 | 690,584 | 80,885 | 76,087 | `54325ceeaaf91f763325e1cb14093b40291f70065db64b8149614b0b4e7074f4` | Joshi–Padmanabha (June 2025) decidable bundled FOML w/o FMP; cites BL12 background only. |
| `hal_03765358_mfcs22.pdf` | non-self | 15 | 963,323 | 48,249 | 45,533 | `e758b0e4990b538cbb8924784013c529291f7f47cf811a77e9af23686c37495b` | Liu et al. (MFCS 2022) generalized bundled FOML fragments (`∀x∃y□` tiling); no `QIS^{nl}`. |
| `jair_10910_blp13.pdf` | non-self | 44 | 460,046 | 151,438 | 144,599 | `fa3ee4da5ec76a0de6c50785488fda1af0b3d18b71bcce1a37c8f8628d1cb9a7` | Belardinelli–Lomuscio–Patrizi (*JAIR* 51, 2014) verification of agent-based artifact systems (model checking, TM reduction); not `QIS^{nl}` satisfiability/validity. |
| `sfu_ryb18.pdf` | non-self | 14 | 204,671 | 39,818 | 38,789 | `57a58746a44fbecf6ec4a984f1d5aae63747901f4122dfb1358c8eea4f89f36e` | Rybakov (2018) temporal multi-agent logics with multi-valuations; ref. only. |
| **Subtotal (non-self)** | **11 PDFs (`11` uniq)** | **276** | **5,863,644** | **912,559** | **856,075** | — | — |

### VoR & Self-Deposit PDFs (`2` PDFs, `1` unique SHA — byte-identical pair)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `vor_jair3547.pdf` | VoR | 45 | 377,213 | 129,073 | 120,405 | `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32` | Canonical JAIR VoR (`pp. 1–45`); §6 p. 41 open problem verified verbatim. |
| `self_1401_5849v1.pdf` | self_dup | 45 | 377,213 | 129,073 | 120,405 | `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32` | Byte-identical `arXiv:1401.5849v1` self-deposit. |
| **Grand Total (incl. VoR + self)** | **13 PDFs (`12` uniq)** | **366** | **6,618,070** | **1,170,705** | **1,096,885** | — | — |

## 4. Disclosed Residuals

- **Rate-limited / unavailable APIs:** `S2_ARX` returned `HTTP 429` (stopped immediately, not retried); OpenAlex `filter=cites:` skipped (daily `429`). Note: `OA` counts `40` citers (`S2_DOI=36` + `5` OCv2-only DOIs = `41` deduplicated entries scanned/resolved).
- **Blocked / closed-access citing items:** `e-space.mmu.ac.uk` (`465/2/exv016-new.pdf`, `600921/1/LFCS-2016-Rybakov_Corr2.pdf`) returned `HTTP 202` empty JS/anti-bot shell (not bypassed); closed/unretrieved papers include `10.1016/j.ic.2023.105062`, `10.1016/j.artint.2018.07.004`, `10.1007/s10845-022-01915-2`, `10.1007/s10469-020-09581-0`, `10.1007/s11704-014-4097-3`, `10.1134/*` / `10.1016/j.procs.*` (Rybakov propositional multi-agent series), `10.1007/978-981-19-3359-2_1`, `10.1007/978-981-99-3068-5_7`, and `10.31449/inf.v43i2.1617` (Ahmadi–Fallah–Pourmahdian 2019).
- **Paywalled background monographs:** Gabbay, Kurucz, Wolter, & Zakharyaschev (*Many-Dimensional Modal Logics*, 2003, Ch. 13.2) and Gabelaia et al. (2005) were not directly inspected (web metadata confirms propositional `PTL × S5` focus rather than 1-var monodic `QIS^{nl}`).
- **Unchecked indices:** MathSciNet, Google Scholar, DBLP full-text, and non-English repositories.
