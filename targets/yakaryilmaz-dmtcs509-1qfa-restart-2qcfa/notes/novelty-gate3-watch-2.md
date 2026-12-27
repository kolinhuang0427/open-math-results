# Gate 3 Independent Fresh-Date Novelty & VoR Check — `yakaryilmaz-dmtcs509-1qfa-restart-2qcfa`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2010–2026` for **Q2** [`1PFA↻ = 2PFA`, strict real-time `PostPFA = 2PFA`, `PostBS = BPSPACE_R(1)`, `PostrtBPSPACE(1) = BPSPACE(1)`, `RPostBS = BPSPACE_Q(1)`] or **Q1** [`1QFA↻` simulating `2QCFA`]; **Q3**'s general $D_L(n)$ analogue of Dwork–Stockmeyer Lemma 4.3 remains confirmed resolved by Remscrim, *ITCS 2021*, `arXiv:2003.09877`)
- **Reviewer:** `watch-2` (independent of `scout-4`, `audit-4`, `check-2` [G1], `watch-4` [G2 `#5487`], `audit-5` [P1/P2 #1], and `audit-1` [P1/P2 #2])
- **Target:** `targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/` (*DMTCS* Vol. **12:4** (2010), pp. 19–40, accepted `2010-06-01`, **16.57 years**, §7 p. 37 / PDF p. 19; `doi:10.46298/dmtcs.509`, `hal:hal-00990436` v1, `dmtcs:509`, `arXiv:0903.0050v2`, `Zbl 1286.68297`)
- **Window (UTC):** `2026-12-27T01:32:14Z` – `2026-12-27T01:34:35Z`
- **Prior G2 baseline:** `notes/novelty-gate2-watch-4.md` (`2026-12-27T00:56:51Z` – `00:58:40Z`, `PASS`, `15` non-VoR OA PDFs = `515` pp. / `7,507,994` pdf B / `1,254,011` UTF-8 B / `1,213,399` chars)

## 1. VoR, HAL, arXiv, Errata, Verbatim §7 Check & Local Dedup

- **VoR landing (`https://dmtcs.episciences.org/509`):** `HTTP 200`, `165,472` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; confirms `12:4`, `hal-00990436`, license `https://about.hal.science/hal-authorisation-v1`.
- **VoR PDF (`https://dmtcs.episciences.org/509/pdf`):** `HTTP 200`, **`413,462` B**, **`22` pp.** (exact match to published `pp. 19–40`).
- **VoR SHA-256:** `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a` (exact match to `TARGET.md:8` and G2).
- **Visual verification (`p1.png`, `p19.png`):**
  - PDF p. 1: `Discrete Mathematics and Theoretical Computer Science`, `DMTCS vol. 12:4, 2010, 19–40`, `received 31st October 2009, accepted 1st June 2010`; Abuzer Yakaryılmaz and A.C. Cem Say, *"Succinctness of two-way probabilistic and quantum finite automata"*; footer `1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - PDF p. 19 (printed p. 37), §7 *Concluding remarks*, verbatim Q1–Q3: (1) *"Can $\mathrm{1QFA}^{\circlearrowleft}$'s simulate 2QCFAs?"*; (2) *"Are $\mathrm{1PFA}^{\circlearrowleft}$'s (with just 'restart' and 'right' moves) equivalent in power to 2PFAs in the bounded-error setting, as hinted by Section 6?"*; (3) *"Does there exist an analogue of the Dwork-Stockmeyer theorem mentioned above for two-way quantum finite automata?"* — exact match to `TARGET.md` and G2.
- **HAL record (`hal-00990436`):** `HTTP 200`, `version_i=1` (no `v2+`), `status_i=11`, `volume_s="Vol. 12 no. 4"`, `issue_s=["4"]`, `page_s="19-40"`, `modifiedDate_s="2026-09-17 03:31:59"`, `licence_s="https://about.hal.science/hal-authorisation-v1/"`.
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=0903.0050` returns `HTTP 200`, latest **`0903.0050v2`** (`2009-12-22T13:14:43Z`; no `v3+`).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:** `3,417` sibling `TARGET.md` `0` dupes (`ambainis-watrous-9911009-2qcfa-langs` is a distinct paper citing `0903.0050v2` only as prior art); `RESULTS.md` `0` dupes (`0903.0050` / `yakaryilmaz` match only distinct `say-yakaryilmaz-1105.0165-l1-complement` & `yamasaki-cs0110005-simple-2q1ca`); `CONTESTED.md` (`303`) has only distinct `yakaryilmaz-1111.3125-nqal-nonregular` (`NQAL ∩ coNQAL`).

## 2. Fresh Citation Deltas vs. G2 & Closed G2 Residuals

| Source | Target | HTTP | G2 | G3 | Delta / Notes |
| --- | --- | :---: | :---: | :---: | --- |
| Crossref | `10.46298/dmtcs.509` | `200` | `refby=4` | `refby=4` | **`+0`**, `upd_to=None`, `upd_by=None` |
| OpenAlex single-work | `W1940822538` | `200` | `cb=71` | `cb=71` | **`+0`**, `retr=False`, `upd=2026-12-17T07:06:39.104651` |
| OpenAlex `filter=cites:` | — | skipped | skipped | skipped | Shared-IP daily `429` exhaustion |
| OpenCitations v2 | `doi:10.46298/dmtcs.509` | `200` | `12` | `12` | **`+0`** (all `12` mapped; `4` newly `PDFKit`-scanned in §5) |
| Semantic Scholar DOI | `10.46298/dmtcs.509` | `200` | `74/74` | `cc=74` | **`+0`** (full `74/74` enumeration done in G2) |
| **zbMATH Open (`curl -g`)** | title search | **`200`** | `404`/empty | **`Zbl 1286.68297`** | **Closed G2 residual!** (`2010`, `errata=None`; `ZBM_AU` hit `502`, `ZBM_DO` empty) |

**Closed G2 item residuals (`S2[02]`, `S2[03]`, `OCv2` 2025 DOIs):**
- **`S2[02]` `10.1016/j.ic.2026.105489`:** Jingnan Xie, Ching-Sheng Lin, & Harry B. Hunt III (2026), *"Two-way nondeterministic finite automata with quantum and classical states and their limits"*, *Information and Computation* **312**, 105489 (distinct `2NFA` quantum/classical model; ScienceDirect not bypassed).
- **`S2[03]` `10.70593/deepsci.0202023`:** Siddhartha Chatterjee, Ritwika Ghosh, Aparijita Das, Jonti Deuri, & Suman Biswas (2026), *"Analysis of blow-up situation in finite automata"*, *Int. J. Appl. Resilience & Sustainability* **2(2)**:599–617 (NFA→DFA blow-up review — unrelated).
- **`10.2478/qic-2025-0002`:** Say & Gezer (2025), *QIC* **25(1)**:36–56 (= `ax_2412_02662.pdf`, scanned in G2).
- **`10.1007/978-981-97-6957-5_3`:** Aruja, Mathew, & Vijayakumar (2025), *"Exploring Quantum Automata and Grammars"*, Springer AIS (quantum CFGs — unrelated).

## 3. Mandatory Registries (`12/12`) & Local Catalogs

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | **Closed G2 `500`!** `dmtcs.509`: `0`; `1PFA`: `0`; `PostPFA`: `0`; `2PFA`: `2` unrelated `outclaim` (`gy-1405.6671`, `say-yakaryilmaz-1411.7647`); `Yakaryilmaz`: `3` unrelated `outclaim` |
| `lefttosolve.com` | `200` | `0` problem links for `2PFA`, `1PFA`, `PostPFA`, `2QCFA`, `Yakaryilmaz` |
| `hexagonmath.org` (live sitemaps + snap `0116`) | `200` (`10,721` live URLs; `285,501` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `0` for `dmtcs.509`/`hal-00990436`/`0903.0050`; `1` biomedical hit for `PostPFA`; broad `1PFA 2PFA restart` unrelated |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits across all 3 queries |
| DataCite (`/dois`) | `200` | `1` hit (`10.48550/arxiv.2212.13801`, scanned in G2); `0` for `dmtcs.509`/`PostrtBPSPACE`/`0903.0050` |
| HAL (`/search/`) | `200` | `1` self (`hal-00990436`) + `10` unrelated `dmtcs` hits; `1` biomedical hit for `PostPFA`; `0` for `"1PFA" AND "2PFA"` |
| GitHub Issues Search | `200` | `0` hits |
| arXiv API (`export.arxiv.org`) | `200` self / `429` search | `0903.0050v2` (self `200`); `ARX_postpfa` `429` & `ARX_yak` `-1` (stopped immediately, no retries) |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (only distinct `0902.2081`/`1102.0378` claims) |
| Local catalogs (`palomar_182.xml`, `FMS`, `watch/WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four (`431,307` / `513,061` / `1,393,105` / `467,872` B) |

## 4. Fresh `search_web` Queries (`9/9` returned)

1. `"PostPFA" "2PFA" OR "PostrtBPSPACE" OR "PostBS" "BPSPACE" "Yakaryılmaz"` — clean
2. `"10.1016/j.ic.2026.105489" OR "10.70593/deepsci.0202023"` — followed up with author/title queries `#7–#8` below
3. `"1PFA" "restart" "2PFA" OR "1QFA" "restart" "2QCFA" "Yakaryılmaz" OR "Say" OR "Dimitrijevs"` — clean
4. `"matrix-tree" "2PFA" OR "probabilistic finite automata" "postselection" "two-way" 2015..2026` — clean
5. `"2QCFA" "dark subspace" OR "quantum dark" OR "postselection" "1QFA" "2024" OR "2025" OR "2026"` — clean
6. `"Khadiev" "Sharafulislamova" "Post-Selection" "dms-2022-27" OR "RPostBS" "BPSPACE"` — 2-page 2022 seminar note on quantum automata w/ postselection (TLS cert error not bypassed)
7. `"Xie" "Lin" "Hunt" "2NFA" OR "quantum" "Information and Computation" 2026` — confirmed `S2[02]` title/model
8. `"Chatterjee" "Ghosh" "Das" "deepsci" OR "automata" 2026` — confirmed `S2[03]` NFA→DFA review
9. `"10.1007/978-981-97-6957-5_3" OR "10.2478/qic-2025-0002"` — confirmed both 2025 `OCv2` DOIs

## 5. Fresh Non-VoR OA PDFs & Separate Self-Deposits (`PDFKit`, `0` Overlap w/ VoR or G2's `15`)

### A. Strictly New Non-VoR OA PDFs (`6` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1101_5227v1.pdf` | 2 | 62,237 | 4,943 | 4,897 | `cbf6153c28a498d31fb25b0455c091cfa9f7b5c9cf290c6fd97f7678f7383134` | `OCv2` 2011 (`NP` log-space public quantum verifiers) — `0` hits |
| `ax_1309_4767v1.pdf` | 10 | 149,067 | 22,130 | 21,556 | `12a753d295fa3c208de635fc6222f9a0384b18407c5a9ff6258015c457f82ba7` | `OCv2` 2013 (log-space counter unary QFA) — `0` hits |
| `ax_1405_1655v1.pdf` | 12 | 193,686 | 34,823 | 34,348 | `694f7f1710cf41e9c5e30b9f1e78377afca908de22ec9a2ac131032dde58636a` | `OCv2` 2014 (debates w/ small transparent quantum verifiers) — `0` hits |
| `ax_1411_7647v1.pdf` | 16 | 222,570 | 41,078 | 40,315 | `4cf5a5380b75104b29c2472ec3519d6f7954180b57c3cb93963a42f7aa891e8a` | `OCv2` 2014 (Say–Yakaryılmaz magic coins) — `0` hits |
| `ax_2104_11192.pdf` | 21 | 227,553 | 45,729 | 43,615 | `53d4c84f69a564553e8ba593acfd4c63fe61b281031690b05809a3de7d76a6dc` | `S2[13]` (Khadieva–Yakaryılmaz affine verifiers) — `0` hits |
| `ax_2106_16197.pdf` | 12 | 162,938 | 27,229 | 26,097 | `edafa82992524c37aa5eec884ddc7383c072d0f2b27ae813f493bb438cc3135b` | `S2[11]` (Yakaryılmaz succinct affine automata) — `0` hits |
| **G3-new subtotal (`6` PDFs)** | **`73`** | **`1,018,051`** | **`175,932`** | **`170,828`** | — | **`0` hits (`PostPFA`/`1PFA↻`/`1QFA↻`/`matrix-tree`/`dark subspace`)** |

### B. Author Self-Deposits Tracked Separately (`3` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Notes |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_0903_0050v1.pdf` | 18 | 203,365 | 39,010 | 37,497 | `f5e81d594a89d58c5943214d7a7d4df90f270f757f0582a663ad06c63e819f81` | arXiv `v1` (Feb 28, 2009) |
| `ax_0903_0050v2.pdf` | 21 | 280,856 | 57,805 | 55,861 | `6b3c24a0f223074227321d20b769ac9eeb5e5d9b4e3417ba36cbc0b68eaf45ae` | arXiv `v2` (Dec 22, 2009, latest) |
| `hal_1457_5718.pdf` | 23 | 553,480 | 60,396 | 58,553 | `5018e4dd24f60268ac176c2524f556368d3b96f24cf600b04054cb4638cf5f2d` | HAL cover + 22p VoR (`hal-00990436`) |
| **Self-deposit subtotal (`3` PDFs)** | **`62`** | **`1,037,701`** | **`157,211`** | **`151,911`** | — | **Self-deposits (distinct from VoR)** |

### C. Combined Disjoint Corpus Totals

| Scope | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| G2 non-VoR OA (`novelty-gate2-watch-4.md`) | `15` | `515` | `7,507,994` | `1,254,011` | `1,213,399` |
| **G3-new + G2 (excl. self-deposits)** | **`21`** | **`588`** | **`8,526,045`** | **`1,429,943`** | **`1,384,227`** |
| **G3-new + G2 + self-deposits** | **`24`** | **`650`** | **`9,563,746`** | **`1,587,154`** | **`1,536,138`** |

## 6. Disclosed Residuals & Hygiene

- **Rate-limited / TLS / server errors (not bypassed):** `OpenAlex filter=cites:` skipped (daily `429`); `ARX_postpfa` `429` & `ARX_yak` `-1` (stopped immediately, no retries); `ZBM_AU` `502` (target's own `Zbl 1286.68297` closed via `ZBM_TI2`); `doi:10.20948/dms-2022-27` (`S2[68]`) self-signed TLS cert not bypassed.
- **Paywalled / uninspected:** `S2[02]` (`10.1016/j.ic.2026.105489` ScienceDirect), `S2[03]` (`deepsci.0202023`), `10.1007/978-981-97-6957-5_3`, `Xiao–Qiu JCSS 2025`, and remaining older title-screened `S2` items; `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` not directly queried.
- **Unmodified:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and all prior `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/yak509_g3` deleted after programmatic 64-hex SHA verification.
- **Scope:** Fresh-date Gate 3 novelty & VoR check only — does not re-audit mathematical proofs in `PROOF.md`/`verify.py`.
