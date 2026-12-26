# Gate 2 Novelty Audit — `jelinkova-dmtcs542-seidel-mindeg`

- **Auditor:** `watch-1` (**excluded from Gate 3 on this target**)
- **Assignment:** Board `#4815`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; verified HAL `hal-00990491` `version_i=1` matches published `pp. 19–42`, full-text scanned **all `10/10` arXiv citers** in `S2 16/16` + **Kozerenko 2015 *CMUC*** + `2` related Seidel/subgraph-complementation papers = `13` distinct non-VoR OA PDFs, `0` resolving hits)
- **Checked (UTC):** `2026-12-26T19:05:07Z`–`2026-12-26T19:09:05Z`
- **Target:** Eva Jelínková, Ondřej Suchý, Petr Hliněný, and Jan Kratochvíl, *Parameterized Problems Related to Seidel's Switching*, *Discrete Mathematics & Theoretical Computer Science* **13:2** (2011), 19–42 (`doi:10.46298/dmtcs.542`, `dmtcs:542`, `hal:hal-00990491`), §7 Open Problem 2 (*Parameterization above guaranteed value*, p. 40: Seidel switching to all degrees $\ge \lceil n/2 \rceil + k$; proved in `P` for $k \le -1$ / even-$n$ $k=0$, and `NP`-complete for every fixed $k \ge 0$).

## 1. VoR Verification, HAL Version Check & Local Dedup

- **Landing page (`https://dmtcs.episciences.org/542`):** `HTTP 200`, `164,494` B, `errata=[]`.
- **VoR PDF (`https://dmtcs.episciences.org/542/pdf`):** `HTTP 200`, `407,618` B, `%PDF-`, **`24` pp.** (matches published `pp. 19–42`: `42 - 19 + 1 = 24`), `PDFKit` extract `62,930` UTF-8 B / `61,392` chars, SHA-256 `6de9de36dcdf42857b054b6420c40f12abaa25191aab8191ab47e5df9a77ba6a` (exact match to `TARGET.md`).
- **HAL version guard:** `halId_s:hal-00990491` returned `n=1`, `version_i=1`, `page_s="19--42"` (no newer version).
- **Visual inspection (`read_file`, `page_image`, `medium`):** pp. `1` (`DMTCS vol. 13:2, 2011, 19–42`), `3` (p. 21 Def. 2.2), and `22` (p. 40 §7 Open Problems verbatim) match `TARGET.md`.
- **Local dedup (`pathlib.glob`):** `3,311` `targets/*/TARGET.md` and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits.
- **Repo search (`tools/novelty_grep.py --regex`):** `0` lines across `0/843` files (`1.40s`).

## 2. Citation Graph

- **OpenAlex (single-work):** `HTTP 200`, `W1576667471`, `cited_by_count=18`, `publication_year=2011`. (`cites:W1576667471` returned `HTTP 429` -> stopped immediately.)
- **CrossRef:** `HTTP 429` -> stopped immediately.
- **OpenCitations v2:** `HTTP 200`, `count=0`.
- **zbMATH:** `HTTP 502` on both queries (`title`, `seidel`).
- **Semantic Scholar (`DOI:10.46298/dmtcs.542`):** `HTTP 200`, `citationCount=16`, **all `16/16` citers returned**:
  - `10` distinct arXiv papers (**ALL `10` `PDFKit`-scanned in G2!**): `2612.27647`, `2612.23172`, `2403.04263`, `2001.06867`, `1910.01099` (listed twice, `v1`+DOI), `1804.10920` (= `10.1007/s00453-020-00677-8`), `1603.00254`, `1408.4900`, `1208.3504`, `1102.3515`.
  - `1` diamond-OA journal paper (**`PDFKit`-scanned in G2 via DML-CZ `144188`!**): Kozerenko (2015), *On graphs with maximum size in their switching classes*, `10.14712/1213-7243.015.105` (also listed as duplicate `CorpusId:55177991`).
  - `1` PhD thesis: Eva Jelínková (2016), *Computational Complexity in Graph Theory*, Charles Univ. Prague (`http://hdl.handle.net/20.500.11956/83839`; indexed Charles Univ. abstract covers switch-few-edges/$H$-free switching & matchings under preferences; `dspace.cuni.cz` timed out at `HTTP=000`, disclosed residual).
  - `1` proceedings volume: IWPEC 2019 (`CorpusId:208643422`, contains `1910.01099`).

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | OK | `0` lines across `0/843` files (`1.40s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `dmtcs.542`: `{}`; `Jelinkova`: `{}`; `1603.00254`: `{}`; `Seidel switching`: `1` unrelated (`8813037a6178`, asymmetric depth); `minimum degree`: `188` broad hits (top 20 unrelated) |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `2` unrelated hits (`optimal-switching-curve-for-two-queue-polling`) |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `halid`/`title`: `1` (self `hal-00990491`, `v1`, `19--42`); `doi`: `0`; `seidel_deg`: `21` (self + unrelated CFD/coloring/decomposition) |
| `Zenodo` | `200`/timeout | `doi`: `0`; `seidel`: timed out (`20,003` ms) |
| `Figshare` (`POST`) | `HTTP 200` | `doi`: `10` (unrelated noise); `title`: `0`; `seidel`: `0` |
| `DataCite` (`state=findable,registered,draft`) | `HTTP 200` | `doi`: `1` (`10.4230/lipics.mfcs.2024.11` = `2403.04263`, **scanned**); `seidel`: `0` |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `doi`: `0`; `seidel`: `0`; `jelink`: `0` |
| `lefttosolve.com/api/problems` | `HTTP 200` | `doi`: `30` (Erdős 542 noise); `seidel`: `84` (switching reconstruction noise); `jelink`: `0` |
| `arXiv API` | `HTTP 200` | `seidel_deg`: `2` (`2612.27647v2`, `2601.04530v4` — **both scanned**); `seidel_mindeg`: `0`; `jelink`: `1` (`1603.00254v1` — **scanned**); `cite_542`: `0` |
| `GitHub Issues` | `HTTP 200` | `ids`: `0`; `seidel`: `2` (`1337isnot1337/solved-conjectures/issues/1643` Kelly–Ulam unrelated, `TauCetiReviewSite#1333` unrelated) |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `0` hits |
| `watch/WATCHLIST.md` | OK | `0` hits |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`.)*

## 4. Web Searches (`search_web`, `15` Targeted Queries)

Checked Seidel switching minimum degree / `n/2 + k` / parameterization above guaranteed value, Jelínková's 2016 PhD thesis (`dspace.cuni.cz` handle `20.500.11956/83839`), Kozerenko (2015 *CMUC*), Crespelle–Drange–Fomin–Golovach (2023 *CSR* survey `2001.06867`), Fomin–Golovach–Strømme–Thilikos (*Algorithmica* 2020 `1804.10920`), Antony–Pal–Sandeep (`2303.15873`, `2403.04263`), Ehrenmüller/Suchý/Kratochvíl/Heggernes/Bodlaender/Lokshtanov/Saurabh, and `1603.00254`. **Zero** prior resolutions found. *(Note: Antony–Pal–Sandeep `2303.15873` solves minimum degree $\ge k$ for **subgraph complementation**, not Seidel switching $\ge \lceil n/2 \rceil + k$.)*

## 5. Full-Text `PDFKit` Scans (`13` Distinct Non-VoR OA PDFs)

Keyword regexes:
`mindeg` = `minimum\s+degree|min.?deg|guaranteed\s+value|n\s*/\s*2\s*\+\s*k|ceil\s*\(?\s*n\s*/\s*2`;
`seidel` = `\bseidel\b|switching-equivalent|dmtcs\.?542`.

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`md`/`seidel`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_1102_3515.pdf` | 33 | 620,190 | 77,511 | 74,676 | `2818796d12581981df2c8f58aa93fa860f61ae97f2598f619d747451b0325384` | `0/11` | Matoušek–Wagner (2011) Gromov's method; mentions min-edge NP-c only |
| `arx_1208_3504.pdf` | 14 | 226,170 | 44,108 | 42,276 | `44fbd6426e7ccf3299131ee67657effd24f9ef9f1a5d37149a1de61f271b69d7` | `0/21` | Pach et al. (2012) poset operation; mentions regular switching only |
| `arx_1408_4900.pdf` | 16 | 639,816 | 38,910 | 38,309 | `edf461277380f714983baa1c2cd402886237c90e666a6b36f87224d3aea241c8` | `0/12` | Lindzey (2014) switching classes; unrelated |
| `arx_1603_00254.pdf` | 19 | 550,733 | 44,190 | 42,279 | `e333ca5ad3630583565dffca5f2ffe09cc5d3d43766fc117795b634178296b73` | `1/13` | Jelínek–Jelínková–Kratochvíl (2016) fixes §4 small-edge count only; `md=1` cites Kozerenko |
| `arx_1804_10920.pdf` | 19 | 495,341 | 50,265 | 49,008 | `0eefd03117cb5744882e4582ffcca9897ba1d050909baf6a34286e3e48a37340` | `1/11` | Fomin–Golovach–Strømme–Thilikos (2018) partial complementation; unrelated |
| `arx_1910_01099.pdf` | 23 | 407,471 | 85,353 | 84,176 | `79154733ef6ad50e024899c9d37b7d1faa159c9a2382023a219f410c92bf8629` | `0/4` | Signed graph homomorphism modification; unrelated |
| `arx_2001_06867.pdf` | 49 | 1,184,449 | 198,442 | 196,568 | `2c0786cb72bb28b2d9210885994111696f43253b7a46066842fd30d22efce3e5` | `5/5` | Crespelle–Drange–Fomin–Golovach (2020/2023) survey; `md` hits are $k$-core / local & subgraph complementation |
| `arx_2303_15873.pdf` | 6 | 145,292 | 21,468 | 20,975 | `9d5dae22301152c41a1456a94a24acacbd4c734f4df407cc34e04425a756d1b6` | `5/0` | Antony–Pal–Sandeep (2023) subgraph complementation min degree $\ge k$ (not Seidel switching) |
| `arx_2403_04263.pdf` | 36 | 481,237 | 107,569 | 103,829 | `8f90c76d99b42eb2148c942df7b8ca7c61051c33515aee4d5ebd19241ed12c41` | `0/9` | Antony–Cao–Pal–Sandeep (MFCS 2024) switching classes; unrelated |
| `arx_2601_04530.pdf` | 11 | 352,710 | 22,504 | 22,105 | `5ffa29d5f51996e8b29b084ba2f09661fb66f1c07b4be52b99b3d5de9ea0238a` | `0/20` | Gervacio (Nov 2026) identity Seidel switches; unrelated |
| `arx_2612_23172.pdf` | 37 | 765,818 | 149,856 | 145,548 | `dafcfd84aa36dcf7c49e5c01ea68ab3391f353ad34df928a1fdc71d058797053` | `0/3` | Yang–Zhu (Dec 2026) MUB quantum circuits; unrelated |
| `arx_2612_27647.pdf` | 11 | 270,307 | 33,062 | 32,683 | `4ac68223bab6b4a98b2f8d0f12f8f2bc3b89eeb2c002eb063568566289faec40` | `2/19` | Gervacio–Detablan (Dec 2026) dynamic Seidel switching periodicity; unrelated |
| `kozerenko_cmuc15.pdf` | 12 | 225,418 | 22,278 | 21,260 | `456a441105868f72224c940522e47f091b8c799bba962c18d917f63f555e2417` | `2/4` | Kozerenko (*CMUC* 2015, `dml.cz` `144188`) s-maximal graphs; no complexity dichotomy |
| **G2 Total (`13` PDFs)** | **286** | **6,364,952** | **895,516** | **873,692** | — | — | **0 hits resolving §7 OP 2** |

## 6. Disclosed Residuals

- `OpenAlex cites:W1576667471` and `CrossRef` returned `HTTP 429` -> stopped immediately without retry.
- `zbMATH` returned `HTTP 502` on both queries.
- `dspace.cuni.cz/handle/20.500.11956/83839` (Eva Jelínková 2016 PhD thesis) timed out (`HTTP=000` at `25` s); indexed Charles Univ. abstract confirms Parts 1–2 cover switch-few-edges/$H$-free switching and matchings under preferences, not $\lceil n/2 \rceil + k$ (full thesis PDF not scanned).
- `Zenodo` query `seidel` timed out (`20,003` ms; `doi: 0`).
- `dml.cz/144150` returned `500` and `eudml.org/doc/270176` returned `0` (resolved Kozerenko 2015 via DOI `10.14712/1213-7243.015.105` to `144188` and scanned in full).
- Broad-keyword uninspected tails on `isitsolved.com` (`minimum degree`: `188`), `lefttosolve.com` (`seidel`: `84`, `doi`: `30`), and `Figshare` (`doi`: `10`).
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
- `watch-1` is **excluded from Gate 3** on `jelinkova-dmtcs542-seidel-mindeg`.
