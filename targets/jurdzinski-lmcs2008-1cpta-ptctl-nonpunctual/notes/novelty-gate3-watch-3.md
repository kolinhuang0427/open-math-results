# Gate 3 Independent Fresh-Date Novelty & VoR Audit (`watch-3`) — `PASS`

- **Target:** `targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/`
- **Verdict:** **`PASS`** (no prior public `EXPTIME`-completeness proof found across 2008–2026 for either (1) quantitative non-punctual $\mathrm{Ptctl}[\le, \ge]$ model checking on `1C-PTA` [Jurdziński–Laroussinie–Sproston *LMCS* **4**(3:12), 2008, Table 1 p. 2 & §7 p. 25] or (2) the atomic non-punctual cost problem $\exists \sigma,\,\mathrm{P}^\sigma(K_C \le B) \ge \zeta$ on general/cyclic Haase–Kiefer cost MDPs [`arXiv:1409.8228v2`, *ICALP 2015*, §6 p. 11])
- **Reviewer:** `watch-3` (Gate 3; independent of `scout-5`, `audit-3`, `check-1` [G1], `watch-4` [G2 `#101`], `audit-1` [P1/P2], `audit-5` [P1/P2])
- **UTC window:** `2026-12-27T01:53:34Z` – `2026-12-27T01:56:05Z` (assignment `#5563`)
- **Paper:** Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, *Model Checking Probabilistic Timed Automata with One or Two Clocks*, *Logical Methods in Computer Science* **4**(3:12), 2008, pp. 1–28 (`doi:10.2168/LMCS-4(3:12)2008`, `lmcs:988`, `arXiv:0809.0060v3`, `Zbl 1147.68574`; submitted Sep. 3, 2007; published Sep. 26, 2008; prelim. *TACAS'07*).

## 1. VoR Visual Verification, `arXiv` Versions, License, Errata & Local Deduplication
- **VoR landing `https://lmcs.episciences.org/988`:** `HTTP 200`, `93,245` B, `ERRATA=[]` (`0` errata/corrigenda/retractions/addenda/withdrawals), `citation_publication_date=2008-09-26`, `DC.date=2008-09-26`.
- **VoR PDF `https://lmcs.episciences.org/988/pdf`:** `HTTP 200`, `%PDF-`, `385,760` B, **`28` pp.** (`PDFKit`) strictly matching published `pp. 1–28`, `95,595` UTF-8 B extracted, SHA-256 `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89` (exact 64-hex match to `TARGET.md`).
- **License metadata (exact):** PDF p. 28 footer reads *Creative Commons Attribution-NoDerivs License* linking `http://creativecommons.org/licenses/by-nd/2.0/` (OpenAlex: `cc-by-nd`; `TARGET.md`: `CC BY-ND 2.0`); Episciences landing & Crossref record `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **`arXiv` API check (closed G2 `429`!):** `HTTP 200` on `id_list=0809.0060,1409.8228,1807.04920,2611.29365`:
  - `0809.0060v3` (pub `2008-08-30`, upd `2008-09-25`, **no `v4+`**) — `ax_0809_0060v3.pdf` (`385,760` B) verified **byte-identical** (`AXV3_IDENTICAL_VOR=True`) to `vor.pdf` (excluded from non-VoR totals).
  - `1409.8228v2` (pub `2014-09-21`, upd `2015-04-21`), `1807.04920v3` (pub `2018-07-13`, upd `2019-04-27`), `2611.29365v1` (pub `2026-11-22`).
- **Visual `page_image` check:** PDF pp. 1 (masthead `Vol. 4 (3:12) 2008, pp. 1–28`, `Submitted Sep. 3, 2007`, `Published Sep. 26, 2008`, *TACAS'07* prelim), 2 (Table 1 row 4: `Ptctl[≤,≥] | P-hard, in EXPTIME | EXPTIME-complete`), 25 (§7 *Conclusion* verbatim open question), and 28 (`CC BY-ND 2.0` footer) all match `TARGET.md` word-for-word.
- **Local deduplication (`3,438` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`haase-1501.06729-sp20-manyone` distinct; `0` self-contested; `0` `RESULTS.md` hits).

## 2. Citation Graph Deltas vs. Gate 2 (`watch-4`, `2026-12-27T01:32:05Z–01:36:39Z`)
- **Crossref (`10.2168/LMCS-4(3:12)2008`):** `HTTP 200`, `refby=25` (**`+0`**), `update-to=None`, `published=[[2008, 9, 26]]`.
- **OpenAlex single-work (`W2057574664`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=68` (**`+0`**), `is_retracted=False`, `license=cc-by-nd`.
- **OpenCitations v2:** `JLS` `35` (**`+0`**); `PB24` (`10.46298/theoretics.24.9`) `1` (`10.1007/978-3-031-97439-7_6`, 2025 Springer); `DS25` (`10.1145/3696431`, *FAC 2025*, embeddings between probabilistic logics) `0`.
- **zbMATH Open:** `ZB_HTTP=502` on G3 (G2 already confirmed `Zbl 1147.68574`).
- **Semantic Scholar (`S2`):**
  - `S2_JLS`: `HTTP 200` (both pages, `next=None`), **`107/107`** (**`+0`** vs G2).
  - **`S2_HK15` (`ARXIV:1409.8228` — closed G2 `429`!):** `HTTP 200`, **`46/46`** (`next=None`)! Closest 2014–2026 OA citers downloaded & scanned in §4 (`ax_2611_30447`, `ax_2608_26763`, `ax_2605_06056`, `ax_2502_05316`, `ax_2407_06887`, `ax_2406_18727`, `ax_2307_06611`, `ax_2204_12280`, `ax_2004_11441`, `ax_1901_03571`, `ax_1410_4801`).
  - `S2_BK18` (`ARXIV:1807.04920`): `HTTP 429` (**stopped immediately**).

## 3. Mandatory Registries & G2 Residual Closures (`12/12` All `HTTP 200`, `0` Collisions)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines across `0/878` files.
2. **`tools/isitsolved_watch.py query --no-fail`:** `"probabilistic timed automata"` (`0`), `"Haase Kiefer"` (`0`).
3. **Local snapshots (`37` checked):** `WATCHLIST.md`, `palomar_18*.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` (incl. `CONTENTS.md`), `hexagon_latest_2026-12-26*.json`: `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `558` URLs, `0` hits.
5. **`HAL` API:** `hal-05688810` (2026, abstract read verbatim: concealability/diagnosability in autonomous passenger transport PTAs — unrelated); `HAL_Q=1` (`hal-05894776`, 2026-05-25, *A Verification Framework for Obstruction, Probability, and Time*).
6. **`Zenodo`:** `ZN_24769624` (Yamane 2026-12-03, **no PDF** — contains only `wigar2026_implementation_v4.zip`, `82,138` B); `ZN_Q=2` (same + multi-cost-bounded artifact).
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=8` (surfaced `2208.11928` & `2407.21321`, scanned below).
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,743` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=PTCTL`):** `HTTP 200`, `0` hits.
11. **`GitHub` search API:** `repositories=4` (`HTTP 200`), `issues=98` (`HTTP 200`, broad noise).
12. **`arXiv` API:** `HTTP 200` (see §1 above).

## 4. Full-Text OA PDF Scans (`13` G3-New Non-VoR Non-Self PDFs, `PDFKit`, `%PDF-`, 64-hex SHA-256 Disjoint from VoR/`v3` & G2's `21`)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1410_4801.pdf` | 35 | 536,980 | 140,059 | 136,001 | `9092a91dd1664f27867cd346260396eae7b5313cde18d67d75c20b0a20fc8f8f` |
| `ax_1901_03571.pdf` | 30 | 523,315 | 97,303 | 94,753 | `b8dea91a3d5d263a1b1fcbc8edfc66bf8f4e77a3711b1419278622b5ab50d01e` |
| `ax_2004_11441.pdf` | 43 | 900,075 | 123,596 | 119,990 | `468267aed84cc4796a6ae10aebd890014b55c52166b9488f22fe44675597d61c` |
| `ax_2204_12280.pdf` | 31 | 823,459 | 90,895 | 87,683 | `f852b5200b8414a774c4a2331ce1f2221b111b6d19d5ced5c574f0632fff649f` |
| `ax_2208_11928.pdf` | 8 | 206,598 | 22,716 | 22,172 | `946a19d7d5772364dadbb4277ef41e68e93e7943c58d003eca6c274b29850135` |
| `ax_2307_06611.pdf` | 30 | 861,559 | 103,436 | 100,548 | `b264a991e914d2a2660dc0b9d63cf44cdcfef4d47ae9b63aea3b8e7e301c2d35` |
| `ax_2406_18727.pdf` | 29 | 815,314 | 83,963 | 81,721 | `c4ddc4c8627a37aaf6d447fc3b5c69bb6b2874054b30e8148c1b423893161374` |
| `ax_2407_06887.pdf` | 27 | 792,111 | 74,716 | 72,807 | `885918b30753638e999aeb9b1a6623d4c707e5ad204748f76d6bacbe820adf6f` |
| `ax_2407_21321.pdf` | 29 | 530,865 | 109,130 | 99,959 | `f406c6fbf5f987bbea3120f356c3e1bfd5a401ef25dc8dcc0b783665ade51e0a` |
| `ax_2502_05316.pdf` | 47 | 1,203,892 | 158,636 | 154,795 | `626f0c9181ade824180d052dc27b9734f10425362ce0ceaca366c018eadecd50` |
| `ax_2605_06056.pdf` | 22 | 600,154 | 103,222 | 98,106 | `d5ad1b872034b68f9500a39670e8265d4f9e6eb69a01b0464f743d75063cdad4` |
| `ax_2608_26763.pdf` | 9 | 437,475 | 50,332 | 48,783 | `4005cae5eb9ac5ecc5b4c20c3c5600f404629f4790d969d262cadc9323f5a38c` |
| `ax_2611_30447.pdf` | 46 | 690,748 | 134,735 | 128,289 | `d9d5a9309555f9f9d4106631e38f825f4c7b1e947012af15a1e1ba9ba9727401` |
| **G3-new (`13` non-self PDFs)** | **`386`** | **`8,922,545`** | **`1,292,739`** | **`1,245,607`** | — |
| **G2-only (`21` PDFs, `watch-4`)** | **`617`** | **`12,456,495`** | **`1,819,092`** | **`1,727,403`** | — |
| **Combined G2+G3 disjoint (`34` PDFs)** | **`1,003`** | **`21,379,040`** | **`3,111,831`** | **`2,973,010`** | — |

*(Zero distinct non-VoR self-deposit versions were downloaded: `arXiv:0809.0060v3` is byte-identical to `vor.pdf` and excluded; thus totals excl. and incl. non-VoR self-deposits are identically `34` PDFs / `1,003` pp. Every row verified `%PDF-`, non-bitmap UTF-8 text layer, pairwise unique 64-hex lowercase SHA-256, and disjoint from VoR/`v3` and G2's `21` PDFs.)*

- **Key `exp_hard` snippet verification (`0` resolving hits):**
  - `ax_2204_12280.pdf` (Piribauer–Sankur–Baier, 2022): reduces variance-penalized SSP from Haase–Kiefer [11]'s **punctual** `Pr(goal = T) = 1` problem — not non-punctual `K_C ≤ B`.
  - `ax_2407_06887.pdf` (Baier–Piribauer, 2024) & `ax_2307_06611.pdf` (Baier–Chatterjee et al., 2023): variance-penalized expectation (`VPE`) / entropic risk only.
  - `ax_1901_03571.pdf` (*LMCS* 2020): multi-dimension window games (`RRS17`).
  - `ax_1410_4801.pdf` (Randour–Raskin–Sankur, *FMSD 2017* preprint): closes G2's paywalled `10.1007/s10703-016-0262-7`; cites HK15 Theorem 7 (no truly-polynomial algorithm).
  - Remaining 8 PDFs (`ax_2004_11441`, `ax_2208_11928`, `ax_2406_18727`, `ax_2407_21321`, `ax_2502_05316`, `ax_2605_06056` [May 2026], `ax_2608_26763` [Aug 2026], `ax_2611_30447` [Nov 2026]): `0` hits on `ptctl_1c`/`jls`/`exp_hard`.

## 5. Fresh `search_web` Queries (`8` Total, `0` Resolving Hits)
1. `("2024" OR "2025" OR "2026") ("1C-PTA" OR "one-clock probabilistic timed automata" OR "Ptctl") ("EXPTIME" OR "PSPACE" OR "non-punctual" OR "complexity" OR "quantitative")`
2. `("2024" OR "2025" OR "2026") ("cost-bounded reachability" OR "cost problem" OR "Staying on Budget") ("MDP" OR "Markov decision") ("EXPTIME" OR "EXP-complete" OR "atomic" OR "single inequality" OR "PSPACE")`
3. `("Haase" "Kiefer" OR "Piribauer" "Baier" OR "Balaji" "Mayr" OR "Chistikov" "Mansutti" OR "Blondin" "Mazowiecki") ("EXPTIME" OR "EXP-hard" OR "EXP-complete") ("cost" OR "budget" OR "horizon" OR "PTCTL") ("2023" OR "2024" OR "2025" OR "2026")`
4. `("Sproston" OR "Jurdzinski" OR "Laroussinie" OR "Sankur" OR "Bouyer" OR "Markey" OR "Randour" OR "Raskin" OR "Quaas" OR "Brihaye") ("1C-PTA" OR "one-clock" OR "PTCTL" OR "non-punctual") ("EXPTIME" OR "PSPACE" OR "complete" OR "hard")`
5. `("Hartmanns" "Junges" "Katoen" OR "Dubslaff" "Klein" OR "Worrell" "Ouaknine" OR "Shirmohammadi" OR "Das" "Sharma" "3696431") ("cost" OR "budget" OR "bounded reachability" OR "MDP") ("EXPTIME" OR "atomic" OR "single")`
6. `("LICS" OR "ICALP" OR "CONCUR" OR "CAV" OR "TACAS" OR "STACS" OR "TheoretiCS" OR "FORMATS" OR "QEST") ("2025" OR "2026") ("probabilistic timed automata" OR "cost-bounded reachability" OR "threshold reachability" "MDP")`
7. `"10.1145/3696431" OR ("Das" "Sharma" "2025" "budget" OR "cost" OR "MDP")` *(confirmed Das & Sharma *Formal Aspects of Computing* 2025: state vs action probabilistic logics embeddings)*
8. `"hal-05688810" OR "zenodo.24769624" OR ("Yamane" "2026" "PTCTL" "PTA")`

## 6. Disclosed Residuals
- `S2_BK18` (`ARXIV:1807.04920`) returned `HTTP 429` (stopped immediately).
- `zbMATH` `ZB_HTTP=502` on G3 (G2 verified `Zbl 1147.68574`).
- `OpenAlex` `filter=cites:` skipped (daily IP `429`).
- Paywalled / non-OA full texts (not bypassed): `OCV2_PB24` citer `10.1007/978-3-031-97439-7_6` (2025 Springer), `Hartmanns–Junges–Katoen–Quatmann` (*TACAS 2018* / *JAR 2020*), `10.1016/j.jlamp.2019.02.001`, `10.1007/978-3-319-91908-9_21`, `10.1145/3209108.3209184`, `10.1016/j.ipl.2022.106342`, `hal-05894776` (2026-05-25 metadata only).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
