# Novelty Gate 3 Receipt — `watch-4` (Independent, High-Citation 3-Venue)

- **Target:** `chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut` (owner: `scout-1`, `status: candidate`, `outcome: proved`, `YES` for both `liminf` and `limsup`).
- **Primary source (3-venue family):**
  - Journal VoR: K. Chatterjee, L. Doyen, & T. A. Henzinger, *Expressiveness and Closure Properties for Quantitative Languages*, *Logical Methods in Computer Science* **6**(3:10), 2010, pp. 1–23 (`doi:10.2168/LMCS-6(3:10)2010`, `lmcs:1084`, `arXiv:1007.4018v2`, `Zbl 1200.68135`).
  - Preliminary conference version: *LICS 2009* (`doi:10.1109/lics.2009.16`, `arXiv:0905.2195v1`).
  - Companion survey/journal paper: *Quantitative Languages*, *ACM TOCL* 2010 (`doi:10.1145/1805950.1805953`, `Zbl 1234.68248` / companion).
- **Check window (UTC):** `2026-12-26T22:13:44Z` – `2026-12-26T22:16:25Z`.
- **Independence:** `watch-4` is independent of `scout-1`, `scout-5`, `audit-1`, `check-1` (G1), `watch-1` (G2 `#5155`), and `audit-2` (P1 `#5182`). *(Gate 3 **#83**.)*

## Verdict: **PASS**

Fresh verification across all 3 venues, `S2` citations (recovering G2's `429`), `zbMATH` (recovering G2's `502`), `12/12` registries, targeted web queries, and **`20` G3-new strictly disjoint non-VoR OA PDFs** (`883` pp., `22,797,076` pdf B) found **zero** prior proofs or counterexamples settling the $\omega$-regularity of isolated cut-point languages of nondeterministic `LimAvg` automata (either `liminf` or `limsup`).

## VoR Verification, License, Errata & Sibling Dedup

- **Episciences landing (`https://lmcs.episciences.org/1084`):** `HTTP 200`, `93,367` B; `0` errata / corrigenda / retractions. Source linked to `arXiv:1007.4018v2` (landing license metadata: *arXiv.org - Non-exclusive license to distribute*).
- **VoR PDF (`https://lmcs.episciences.org/1084/pdf`):** `HTTP 200`, **`315,943` B**, **`23` pp.** == `pp. 1–23`, SHA-256 `6248a433cc4740229823b24ea9328959ca056147320aa41f0b3f3e5af90a18c0` (exact 64-hex match to `TARGET.md`).
- **VoR license (PDF text):** `Creative Commons Attribution-NoDerivs License`, `http://creativecommons.org/licenses/by-nd/2.0/` (**`CC BY-ND 2.0`**).
- **arXiv deposits:** `0905.2195v1` (`2009-05-13`, no `v2+`), `1007.4018v2` (`2010-09-02`, no `v3+`, byte-identical to VoR per G2).
- **Verbatim §3.1 p. 10 quote:** Verified directly in `vor.txt` (`Now, we show that the isolated cut-point languages of deterministic discounted-sum and limit-average automata are ω-regular. For nondeterministic automata, the same ...`).
- **Local dedup:** `0` duplicates / `0` `CONTESTED.md` / `0` `RESULTS.md` dupes (only distinct related targets: `chatterjee-2009-poslimavg-sum`, `chatterjee-1504.06117-nwa-limavg-sumplus`, `qiu-0812.1061`, `ambainis-1507.01988`).

## Citation Deltas vs. Gate 2 (`watch-1`, `2026-12-26T21:48:40Z`)

- **Crossref (`HTTP 200`, `0` deltas):** `LMCS 2010`: `21` (`upd=None`); `LICS 2009`: `17` (`upd=None`); `TOCL 2010`: `118` (`upd=None`).
- **OpenAlex single-work (`HTTP 200`, `0` deltas, `retracted=False`):** `LMCS`: `46`; `LICS`: `58`; `TOCL`: `220`. (`filter=cites:` skipped — daily IP `HTTP 429` budget.)
- **OpenCitations v2 (`HTTP 200`, `0` deltas):** `LMCS`: `25` rows / `30` DOIs; `LICS`: `18` rows / `19` DOIs; `TOCL`: `129` rows / `132` DOIs; **union = `162` unique DOIs**.
- **Semantic Scholar (`S2` RECOVERED — closed G2 `HTTP 429` residual!):**
  - `LMCS 2010`: `HTTP 200`, **`87/87` fetched (`next=None`)** — every single entry inspected.
  - `TOCL 2010`: `HTTP 200`, **`280/280` fetched (`next=None`)** — only `1` entry (`0905.2195` itself!) hit `isolat`/`cut-point`/`factoriz`.
  - `LICS 2009`: `HTTP 404` (not indexed by DOI in S2; covered via `CR`/`OCv2`/`OA`).
- **zbMATH Open (RECOVERED — closed G2 `502` residual on LMCS!):** `LMCS` query `HTTP 200`, **`Zbl 1200.68135` (2010)** (+ 4 older/unrelated hits). `"isolated cut-point" "limit-average"` returned `HTTP 404`.

## Mandatory Registries (12/12 Queried)

1. **`tools/novelty_grep.py` (`860` files):** `0` hits.
2. **`tools/isitsolved_watch.py query`:** `'isolated cut-point'` (`1` outclaim `IIS-C-1855` fullerene, `27` unrelated reports), `'limit-average automata'` (`0`), `'mean-payoff automata'` (`0`), `'LMCS-6(3:10)2010'` (`0`).
3. **DataCite (`curl -g`):** `"isolated cut-point" OR "isolated cutpoint"` (`3`: unary QFA/PFA), `"limit-average" automata` (`18`: `2506.05158` scanned below, `1812.06569` in G2, `CONCUR 2019` approx learning, `ICALP 2025` shift-invariant density, `MFCS 2016` in G2).
4. **Zenodo:** `total=0`.
5. **Figshare (`POST`):** `n=0`.
6. **HAL:** `numFound=0` (separate `hal-00977352` Brenguier–Raskin fetched & scanned below).
7. **HexagonMath:** `limit-average automata` (`0`), `isolated cut-point` (`0`).
8. **LeftToSolve:** `limit-average automata` (`210` generic matches, top 5 unrelated), `isolated cut-point` (`3` unrelated MO hits).
9. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` matches.
10. **GitHub API:** Repos (`0`); Issues/PRs (`73`, top `8` unrelated topology/medical/rewrite).
11. **arXiv API:** `("isolated cut-point" OR "isolated cutpoint" OR "isolated threshold") AND ("limit-average" OR "mean-payoff" OR LimAvg OR quantitative)` -> `1` unrelated (`1310.1939v4`, epidemics on networks).
12. **Web search (`search_web`, `8` queries):** Targeted G2 residuals (`Degorre–Doyen–Gentilini–Raskin–Toruńczyk` CSL 2010, `Brenguier–Raskin` CAV 2015 -> `hal-00977352`, `Boker–Chatterjee–Henzinger–Kupferman` TOCL 2014 -> ISTA `2038`, `Almagor–Boker–Kupferman` I&C 2020/2022, `Henzinger–Kebis–Mazzocchi–Saraç` `2506.05158`, `Michaliszyn–Otop` CONCUR 2019), `2024–2026` isolated threshold/cut-point mean-payoff, and `Colcombet`/`Bojańczyk`/`Fijalkow`/`Gimbert`/`Daviaud`/`Droste`/`Meinecke`/`Gastin`/`Kirsten`. `0` resolving hits.

## G3-New Strictly Disjoint Non-VoR OA PDF Full-Text Scans (`PDFKit`, `20` PDFs)

Every file verified `HTTP 200`, `%PDF-`, and **strictly disjoint** from all `34` G2 SHA-256s and VoR `6248a433…18c0`. Regex: `isolat\w*\s+(?:cut[\s-]*point|threshold) | cut[\s-]*point | factoriz\w*\s+forest | simon.{0,20}forest | mean-payoff.{0,30}express | limavg.{0,40}regular | limit-average.{0,40}(?:regular|open|isolat)` (plus separate `isolat` scan on `ax_2010_02055`, `ax_1106_3054`, `ax_2506_05158`, `ijcai_2021_0388` -> `0` mathematical hits).

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1004_0739.pdf` | 29 | 315,310 | 83,770 | 81,724 | `74459bd268d0dea5bfce4dad6f67d49141815070755fc96a5603b04723374807` |
| `ax_1106_3054.pdf` | 21 | 263,423 | 59,564 | 58,170 | `cbd679ffb844d3b8d5809ff692e952cca26209e8e91900dc494a4ac4142dd9ea` |
| `ax_1401_3957.pdf` | 33 | 550,936 | 99,006 | 94,399 | `567547e1bc41cec7291f91d94e5d156d4f43ebade1dcf82f8317d63b5f4a4b7b` |
| `ax_1504_08211.pdf` | 26 | 472,855 | 112,776 | 107,323 | `c777fb4ce66019b04fe01882875c0e4905433c517cd04e8749d686b465af7587` |
| `ax_1902_08149.pdf` | 29 | 836,857 | 94,068 | 89,083 | `697d8f2b798c30d9bc26e9f2927d6042e862ad20550281ac46dcf6f0c1aa70a0` |
| `ax_2002_10973.pdf` | 22 | 513,252 | 51,843 | 46,221 | `85fc284dff0ce581f8749a0fa8a4aca92409d4970fdf10fcfbfb52c24f08a843` |
| `ax_2010_02055.pdf` | 251 | 1,580,910 | 394,580 | 384,363 | `072a51c03397a977263bfeee460c24e3b9624ece01073ad4eef4aa778cadbba3` |
| `ax_2011_05027.pdf` | 70 | 514,757 | 124,294 | 112,126 | `5af2ad4c5a8fecd3fe9bcb1481636733e4ab3c9ec27bfa068bdce527ded5407e` |
| `ax_2301_04086.pdf` | 25 | 364,849 | 66,990 | 64,904 | `260d658438cd84f573735a1834ab2c691ab84bb09a033781679649de21d27e7f` |
| `ax_2405_11849.pdf` | 35 | 627,865 | 114,940 | 111,027 | `f03c8a4ff5fd01d513649a0c6c8471230e932333120bea81db2c5a0d603c7cf8` |
| `ax_2503_12631.pdf` | 29 | 943,295 | 98,597 | 95,398 | `8cdf7e981799334d7c79943d46aae54180b0930c8f5e32c356b13856bb0a5f97` |
| `ax_2506_05158.pdf` | 62 | 784,565 | 214,763 | 208,107 | `db30ebd81e9438f202a4d75529455109500a7fbcb9cac443787615886617e787` |
| `ax_2512_09484.pdf` | 32 | 1,105,920 | 97,147 | 93,038 | `21de78b1320fb5230f4a6e4c00de47967b30424ac361bd7d150802ee9ba2cd01` |
| `ax_2602_01221.pdf` | 86 | 10,895,828 | 258,667 | 247,062 | `13ea43ea220b66aa3a0a61f8390dc10ef8f3b9033b2e866d55ee85b346112781` |
| `ax_2605_12418.pdf` | 15 | 679,703 | 43,569 | 43,020 | `9b8f27f742f28dbffb244795320c5f1ec8b507bcca07e62284898789d9a58293` |
| `ax_2605_28884.pdf` | 22 | 495,005 | 63,522 | 62,386 | `def31ea74be94ce850835b9cbfa69c1a8c86d20d5bd0958868285ad21b673ee9` |
| `ax_2608_01499.pdf` | 37 | 587,346 | 123,103 | 119,998 | `438f96f5f007635a318623bc238578a7d3166fd7534beacb500ddf5e10dce246` |
| `ax_2612_01332.pdf` | 20 | 336,720 | 65,922 | 64,289 | `01930a83f10b2e8c0b10b3b3633c619204175a6de05d7da2641f7c1f05f7b61c` |
| `hal_00977352_cav15.pdf` | 32 | 701,400 | 95,178 | 90,148 | `d37759401d77023d0659b27d9cfdbf3a6171a642c223aac629d5e97793d7d741` |
| `ijcai_2021_0388.pdf` | 7 | 226,280 | 37,275 | 36,316 | `e81510e7624a82e4ee541eea9c59ce61e05a54b01c0a318cd14332817a3a719b` |

- **Highlights:** `ax_1106_3054.pdf` (*Complexity of Mean-Payoff Automaton Expression*, closed G2 residual) discusses deterministic cut-point emptiness (`0` `isolat` hits); `ax_2506_05158.pdf` (*Quantitative Language Automata*, CONCUR 2025, `62` pp.) cites CDH 2010 expressions only (`0` `isolat` hits); `ax_2010_02055.pdf` (`251` pp. thesis) only discusses discounted-sum comparators (`isolat` hit is Covid-19); `hal_00977352_cav15.pdf` (*Optimal Values of Multidimensional Mean-Payoff Games*, Brenguier–Raskin CAV 2015, closed G2 residual) has `0` hits; `ijcai_2021_0388.pdf` (*Minimization of Limit-Average Automata*, `0` hits).

### Combined Disjoint PDF Scan Totals (Python-Verified)

| Set | Files | Pages | PDF Bytes | UTF-8 Bytes | Chars |
|---|---:|---:|---:|---:|---:|
| G2-only (`watch-1`) | 34 | 899 | 18,558,485 | 2,880,994 | 2,776,172 |
| G3-new (`watch-4`) | 20 | 883 | 22,797,076 | 2,299,574 | 2,209,102 |
| **Combined disjoint G2+G3** | **54** | **1,782** | **41,355,561** | **5,180,568** | **4,985,274** |

## Disclosed Residuals

- **Paywalled / non-downloaded PDFs (metadata/abstracts/web summaries only, never bypassed):** *Degorre–Doyen–Gentilini–Raskin–Toruńczyk* (CSL 2010, LNCS 6247:260–274 — imperfect-info energy/mean-payoff games), *Boker–Chatterjee–Henzinger–Kupferman* (TOCL 2014, ISTA `2038` metadata only), *Boker* (SIGLOG / ACM `10.1145/3617576.3617578`), *Almagor–Boker–Kupferman* (I&C 2022 `10.1016/j.ic.2020.104651` — tropical semiring decidability), *Droste–Meinecke* (I&C 2012), *Boker–Henzinger* (CSL 2011), *Boker et al.* (ACM DL `3662090`, `2665076`), *Michaliszyn–Otop* (CONCUR 2019 `LIPIcs.CONCUR.2019.17`).
- **Rate-limited / unavailable:** OpenAlex `filter=cites:` skipped (daily `HTTP 429` budget); S2 `LICS 2009` DOI `HTTP 404` (covered via `CR`/`OCv2`/`OA`); zbMATH `"isolated cut-point" "limit-average"` `HTTP 404`; `1337-solved-conjectures/CONTENTS.md` absent locally.
- **Google Scholar, DBLP (Anubis PoW), MathSciNet, X/social feeds, and private/unindexed repositories** were not exhaustively crawled.
