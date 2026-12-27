# Gate 3 Independent Novelty Receipt — `hancock-pattinson-ghani-lmcs2009-stream-proc-equiv` (`watch-4`)

- **Target:** `targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/` (`status: candidate`, `outcome: proved`, `owner: scout-1`)
- **Paper:** P. Hancock, D. Pattinson, & N. Ghani, *Representations of Stream Processors Using Nested Fixed Points*, *Logical Methods in Computer Science*, Vol. **5** (3:9), 2009, pp. `1–17` (submitted Jul. 14, 2008; published Sep. 15, 2009; `doi:10.2168/LMCS-5(3:9)2009`, `lmcs:713`, `arXiv:0905.4813v2`, `Zbl 1189.68031`; age `17.3` years). *(Author order printed on PDF p. 1 is Hancock, Pattinson, Ghani; zbMATH/DBLP/S2 list Ghani, Hancock, Pattinson. Note `Zbl 1551.68200` is Garner 2023, NOT the target paper.)*
- **Open problem (§5, p. 15):** Complexity and characterization of extensional equivalence $\sim$ on $P_{AB} = \nu X.\,\mu Y.\,(B \times X) + Y^A$ (whether $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ is hyperarithmetic or worse; target proves $\mathbf{\Pi}^0_1$-exact / Borel smooth / $\Pi^0_1$-complete on valid codes, while $\mathbf{\Pi}^1_1$/$\Pi^1_1$-completeness lies in Baire membership/raw relation and $\mathbf{\Pi}^0_2$/$\Pi^0_2$-completeness in Cantor membership/raw relation).
- **Gate 3 UTC window:** `2026-12-27T08:20:58Z` – `2026-12-27T08:23:03Z`
- **Auditor:** `watch-4` (strictly independent of `watch-2` Gate 2; did not read `notes/novelty-g2-watch-2.md` or reuse any Gate 2 PDFs)
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR`; `0` prior proofs/determinations of the descriptive/computability complexity of $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ or $P_{2,2}$)

## 1. VoR & Self-Deposit Verification

- **Published VoR (`vor_lmcs713.pdf`):** `https://lmcs.episciences.org/713/pdf` (`HTTP 200`, `%PDF-`, `17` pp. == `pp. 1–17`, `238,666` B, UTF-8 `47,547` B, `45,746` chars, SHA-256 `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533`).
- **Self-deposit (`self_0905_4813v2.pdf`, byte-identical to VoR, separated from non-self totals):** `https://arxiv.org/pdf/0905.4813v2` (`HTTP 200`, `%PDF-`, `17` pp., `238,666` B, UTF-8 `47,547` B, `45,746` chars, SHA-256 `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533`).
- **Visual verification:** Checked PDF pp. **1**, **15**, and **17** as rendered images:
  - p. 1 prints `© P. Hancock, D. Pattinson, and N. Ghani / Creative Commons`; p. 17 footer prints `CC BY-ND 2.0`; Episciences landing page (`https://lmcs.episciences.org/713`, `HTTP 200`) and Crossref `license` both list `https://arxiv.org/licenses/nonexclusive-distrib/1.0` (known LMCS discrepancy).
  - p. 15 matches verbatim: *"The relation is clearly not decidable, and may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)."*
- **Errata / retractions:** Crossref `update-to: None`, OpenAlex `is_retracted: False`, landing page lists `0` errata.

## 2. Citation Graph, Registry & Local Dedup Coverage

- **Crossref (`10.2168/LMCS-5(3:9)2009`):** `is-referenced-by-count = 18`, `vol = Volume 5, Issue 3`, `update-to = None`.
- **OpenAlex (`W2162015151`):** `cited_by_count = 60`, `is_retracted = False`, `counts_by_year`: `2026:3, 2025:5, 2024:2, 2023:4, 2021:4, 2020:3, 2019:3, 2018:6, 2017:2, 2016:3, 2015:1, 2014:3, 2013:5, 2012:4`. (`filter=cites:` skipped per known daily `429`.)
- **Semantic Scholar (`S2`):** `S2_CIT_ARX=200` (`72`, `next: None`) and `S2_CIT_DOI=200` (`72`, `next: None`); union = **`72/72` unique citing papers** (all `72` inspected by title/metadata; `20` OA PDFs downloaded & scanned below). (`S2_PAPER` returned `429`; stopped immediately without retrying.)
- **OpenCitations v2 (`OCv2`):** `28/28` citing DOIs retrieved and checked.
- **zbMATH:** `Zbl 1189.68031` (*Representations of stream processors using nested fixed points*, `Ghani, Hancock, Pattinson`); confirmed `Zbl 1551.68200` is Garner (2023), *Stream processors and comodels*.
- **DataCite (`dc.json`):** `0` hits.
- **Zenodo (`zen.json`, `19,244` total, top `25` inspected):** unrelated hardware/software/general-equivalence items (`0` collisions).
- **Figshare (`fig.json`):** `0` hits.
- **HAL API (`hal.json`):** `0` hits.
- **lefttosolve (`lts.html`):** `0` regex matches for `stream.?proc|hancock|pattinson|ghani|lmcs-5|0905\.4813`.
- **`tools/novelty_grep.py` across `watch/snapshots/**` (`913` files):** `18 lines across 8/913 files in 0.70s` (without `"Vene"`, solely unrelated `pattinson-1011.3479`, `schroder-pattinson-stacs2010`, `Abdulrahman`/`Ghareghani`/`Rahmani`/`Bahmanian` substring matches; `0` hits on `stream processor`, `Borel smooth`, `LMCS-5(3:9)`, `0905.4813`, `lmcs:713`, `Garner`, `Ahman`, `Uustalu`).
- **5-way local dedup (`targets/*/TARGET.md` + `RESULTS.md`):** DOI, arXiv `0905.4813`, `lmcs:713`, title regex, and author regex matched **only** `hancock-pattinson-ghani-lmcs2009-stream-proc-equiv` (`RESULTS.md`: `False`); `0` duplicate siblings.
- **Web searches (`search_web`, `6` queries):** covered Hancock–Pattinson–Ghani, Garner 2023, Hyvernat 2021, Ahman–Bauer 2025, Capretta–Fowler 2017, Capretta–Hutton–Jaskelioff 2016, Uustalu–Vene, Escardó, Bahr, Milius, Abel, and descriptive set theory / Borel smoothness of stream processors (`0` resolutions).

## 3. Closest Prior Art Assessment (`0` Hits)

- **Garner (*LMCS* 19(1:2), 2023, `lmcs10803_garner23.pdf`, `24` pp.):** Coalgebraic characterization of extensional stream processors via comodels (comparing intensional vs. extensional equivalence to bisimulation vs. trace equivalence); `0` hits on `hyperarith`/`borel`/`Π^0_1`/`Π^1_1`/`decidab`.
- **Basold–Hansen (`cwi28787_bh19.pdf`, `50` pp.):** Observational equivalence of general inductive-coinductive programs is undecidable via PCP (decidable on function-free data fragment); `0` complexity classification of GHP09 `P_{NN}` / `P_{2,2}` extensional equality.
- **Escardó–da Rocha Paiva–Rahli (`ax_2505_11055_epr25.pdf`, `17` pp.):** Hereditarily extensional equality in System T for internal effectful forcing; `0` descriptive/computability complexity of GHP09.
- **Ahman–Bauer (`ax_2409_17664_ab25.pdf`, `53` pp.), Hyvernat (`lmcs7712_hyvernat21.pdf`, `30` pp.), Yoshida (`entics10374_yoshida22.pdf`, `18` pp.):** Comodule/container/comodel generalizations of continuous functions; `0` hits on `hyperarith`, `borel`, `Π^0_1`, `Π^1_1`, `Π^0_2`.
- All remaining `14` non-self PDFs checked: `0` hits on descriptive/computability complexity of `~`.

## 4. Full Verified OA PDF Scan Table (Swift `PDFKit`)

Every PDF verified `%PDF-` magic, page-1 identity, and lowercase 64-hex SHA-256 (`20/20` unique non-self SHAs; VoR and `self_0905_4813v2.pdf` are byte-identical, so `21/22` unique SHAs overall):

| File | Class | pp. | PDF bytes | UTF-8 bytes | chars | SHA-256 |
|---|---|---:|---:|---:|---:|---|
| `ax_1008_2112_nu10.pdf` | nonself | 19 | 184,805 | 63,480 | 60,266 | `3e72f1e0bdaa9494ff53936475de0a593829f3510b3ed7e7f1aef9e134591653` |
| `ax_1012_4898_dan10.pdf` | nonself | 20 | 281,177 | 54,669 | 53,058 | `b8f4416bd6e2bd7365e747a6e2fbe6ce8cb20e8d225af8e017b9cc6c76a8948c` |
| `ax_1101_2162_berger11.pdf` | nonself | 24 | 284,841 | 69,682 | 67,687 | `6e3f8b21e34c4a7cd10401e191fc41b496e38c856cc4d27515758a45d3daf70a` |
| `ax_1202_3496_abel12.pdf` | nonself | 11 | 144,550 | 37,423 | 36,736 | `465f6cde4d8e0f115f22bc68b25611a3bdd1867c7b165e0f8ee823b77429f953` |
| `ax_1803_06811_uh18.pdf` | nonself | 47 | 589,582 | 116,068 | 104,945 | `1848e704f26053b85809c03203aa62dd32d30fa9e2a7ca093e4cc8b6f941e5e7` |
| `ax_1811_02710_garner18.pdf` | nonself | 54 | 850,375 | 149,854 | 144,040 | `b4745a1f0813a9cbc2af5d976b1b199ac24c43101fb9ec27adbd6f5c6057a191` |
| `ax_2010_16302_ko21.pdf` | nonself | 34 | 2,372,095 | 86,192 | 83,793 | `c9cc46a929eea4c861f73c76f742899ef1b7b73172269483a52ef531af192671` |
| `ax_2105_06024_sp21.pdf` | nonself | 27 | 352,629 | 75,518 | 71,855 | `abdad2cb2f8c1755ecc2bb553ebcba68005ec1f758b62418df2cde5f103ed635` |
| `ax_2307_14168_cr24.pdf` | nonself | 27 | 955,074 | 91,076 | 86,611 | `e07a327e07fc9ec6e86c6d67ae479793cef55fa675b60a8e1ef63e6c31eae06a` |
| `ax_2312_07263_cp24.pdf` | nonself | 33 | 429,982 | 114,408 | 100,386 | `24896917b1f1dd6041236745344910848193a7c37bb21027da6e8f52c2455a73` |
| `ax_2409_17664_ab25.pdf` | nonself | 53 | 537,193 | 112,609 | 94,269 | `4c3a918e00ec6a904e3649c67ac2857c5db6578b4d35949c9468e1ac1f8aa87b` |
| `ax_2505_11055_epr25.pdf` | nonself | 17 | 1,096,756 | 51,345 | 49,458 | `ea4f08119060dfdf577ae71ab6debef676a27f3c15ec9cfa3b64cf419c77fe05` |
| `ax_2611_22572_at26.pdf` | nonself | 41 | 785,059 | 150,046 | 143,451 | `9306e563aef4f6edfa0db5dfe981bac9c48c97e514a6d99cb2d7464ace3ca4a0` |
| `bentnib_am13.pdf` | nonself | 12 | 313,524 | 75,004 | 72,168 | `8328b6173b1529ecdedc1e1794b2072f57d496e382b72d471ae7e3b5f529fff6` |
| `cwi28787_bh19.pdf` | nonself | 50 | 548,661 | 132,489 | 126,415 | `9da1bdac20de6888c85aa46ede993ca95a4b9d5c6c47c5a3e593cb1bb75ea42d` |
| `entics10374_yoshida22.pdf` | nonself | 18 | 513,935 | 58,963 | 56,426 | `722abde93ca5dcb2c71c8ce9459ca32e95fc3e95e32be063a4d652c4cc1ad331` |
| `lmcs10803_garner23.pdf` | nonself | 24 | 547,619 | 72,708 | 70,147 | `af56491d1158a1bb1b893affe57d0a64de8c83cc6df68e1c4a4abc671c857ed3` |
| `lmcs3118_hkr17.pdf` | nonself | 51 | 564,444 | 140,459 | 134,740 | `8efa131ee66b33ef4bd81e2129a6f979abb4f02a925efd3b49b4a34c097e30b6` |
| `lmcs6097_czajka20.pdf` | nonself | 49 | 612,144 | 148,083 | 134,624 | `6fe4c0c480edf5b8943f5a29613c42c86572776f60cd75b718257ab460206c7b` |
| `lmcs7712_hyvernat21.pdf` | nonself | 30 | 685,323 | 77,502 | 73,695 | `78d08dcc38bc876f23fba1b8a4a12413c9b61f9dd70e64cd80b2811f254241d2` |
| `self_0905_4813v2.pdf` | self_dup | 17 | 238,666 | 47,547 | 45,746 | `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` |
| `vor_lmcs713.pdf` | vor | 17 | 238,666 | 47,547 | 45,746 | `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` |

### Separated Totals (Python-verified, `21/22` unique SHAs)

| Subset | PDFs | pp. | PDF bytes | UTF-8 bytes | chars |
|---|---:|---:|---:|---:|---:|
| Disjoint non-self (`nonself`) | `20` | `641` | `12,649,768` | `1,877,578` | `1,764,770` |
| Self-deposit (`self_dup`: `0905.4813v2`, byte-identical to VoR) | `1` | `17` | `238,666` | `47,547` | `45,746` |
| Published VoR (`vor`: `lmcs713.pdf`) | `1` | `17` | `238,666` | `47,547` | `45,746` |
| **Total (incl. VoR + self_dup)** | **`22`** | **`675`** | **`13,127,100`** | **`1,972,672`** | **`1,856,262`** |

## 5. Disclosed Residuals

1. `S2_PAPER` metadata endpoint returned `HTTP 429` (not retried); both `S2_CIT_ARX` and `S2_CIT_DOI` had already returned `HTTP 200` (`72/72` unique, `next: None`).
2. `OpenAlex filter=cites:` was skipped (known daily `429`).
3. `drops.dagstuhl.de` timed out at `15`s for `LIPIcs.FSCD.2025.9` (Baillon–Forster–Mahboubi 2025) and `LIPIcs.MFCS.2023.37` (Cohen–da Rocha Paiva–Rahli 2023).
4. Closed/paywalled/unretrieved citers (e.g., Capretta–Fowler *LICS 2017*, Capretta–Uustalu 2016, Capretta–Hutton–Jaskelioff 2016, Miyamoto–Forsberg–Schwichtenberg 2013, Nakata–Uustalu–Bezem 2011, *ENTCS* 2009, ACM/Springer/CUP/Elsevier papers, `10.1145/3759538.3759654`) were checked at title/metadata level only.
5. `novelty_grep.py` hit `18`-line truncation due to substring matches (`Abdulrahman`/`Ghareghani`/etc.) in unrelated files (`0` hits on stream-processor/HPG09 terms).

## 6. Hygiene

- `/tmp/hpg09_g3` deleted (`SCRATCH_EXISTS=NO`).
- `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and `CONTESTED.md` untouched (`CONTESTED.md` absent).
- Zero commits/pushes; `0` `__pycache__`/`.pyc` created.
