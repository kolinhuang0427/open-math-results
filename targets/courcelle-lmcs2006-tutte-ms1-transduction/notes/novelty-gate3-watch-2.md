# Gate 3 Independent Novelty Audit — `courcelle-lmcs2006-tutte-ms1-transduction`

- **Auditor:** `watch-2` (independent of `scout-1`/`scout-5` and G2 auditor `watch-1`)
- **Assignment:** Board `#4836` (post P2 blind Pro `PASS` `#4834`)
- **UTC window:** `2026-12-26T19:10:08Z` – `2026-12-26T19:12:04Z`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; closed G2 `CR 429` residual [`200`, `refby=16`, `update-to=None`]; confirmed published *LMCS* **22**(4:29) VoR `lmcs_20428.pdf` is byte-identical to `arx_2412_04970.pdf` and still leaves plain $\mathrm{MS}_1$ open; `PDFKit`-scanned `10` new distinct non-VoR OA PDFs — disjoint combined G2+G3: **`21` PDFs / `794` pp. / `16,154,280` pdf B**)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (no commits or pushes)

---

## 1. VoR Verification & Workspace Dedup
- **Landing page:** `https://lmcs.episciences.org/2250` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://lmcs.episciences.org/2250/pdf` (`HTTP 200`, `523,210` B, **`46` pp.** matching published `pp. 1–46`, SHA-256 `22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f` — exact 64-hex-char match to patched `TARGET.md:11`).
- **Workspace dedup:** `targets=3312`, `contested=303`, `self_contested=False`, `sibs=['targets/courcelle-lmcs2006-tutte-ms1-transduction']` (0 duplicates).

---

## 2. Citation-Count Delta Check vs. G2 (`#4797`)
| Source | G2 (`#4797`) | G3 (`watch-2`) | Delta / Notes |
|---|---|---|---|
| `Crossref` `10.2168/LMCS-2(2:2)2006` | `429` (`scout-5`: `16`) | **`HTTP 200`, `refby=16`, `upd=None`** | **Closed G2 `429` residual; delta `0`** |
| `OpenAlex` single-work `W2150188203` | `200`, `cb=31` | **`HTTP 200`, `cb=31`** | Delta `0` |
| `OpenAlex` `cites:W2150188203` | `429` | `429` (daily IP budget) | Stopped immediately, not retried |
| `OpenCitations v2` `doi:10.2168/LMCS-2(2:2)2006` | `200`, `15` | **`HTTP 200`, `15`** | Delta `0` |
| `Semantic Scholar` `ARXIV:cs/0510066` | `200`, `cc=53` (`53/53`) | **`HTTP 200`, `cc=53` (`53/53`)** | Delta `0`; all 53 titles audited for OA leads |
| `zbMATH` (`curl -sS -g`) | `200`, `n=4` (`Zbl 1126.03016`, `errata=None`) | `HTTP 000` (2 queries) | Transient failure; G2 result stands |

---

## 3. Mandatory 12 Registries, Local Snapshots & Targeted Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `0510066` -> `{}`, `MS1 transduction` -> `{}`, `Tutte decomposition` -> `{'open':1}` (`IIS-O-5222` *Strong matchings and covers*, unrelated).
- **`tools/novelty_grep.py`:** `0510066`, `LMCS-2(2:2)2006`, `Tutte decomposition` -> `0 lines across 0/843 files`.
- **`DataCite`:** 3 queries returned timeout / `Errno 54` / `Errno 61` (`scout-5` previously got `0` on `cs/0510066`).
- **`HAL` (`api.archives-ouvertes.fr`):** `Errno 61` Connection refused (G2 had `0` on `tutte_ms`, `hal-00334069` self).
- **`Zenodo`:** `HTTP 200`, `"0510066"` -> `total=0`.
- **`Figshare`:** `HTTP 200`, `"Tutte decomposition" MSO` -> unrelated OLED physics item.
- **`HexagonMath`:** snapshot `watch/snapshots/watch-1/hexagon_latest_2026-12-26_1815.json` -> `0` hits (G2 live API also `0` relevant).
- **`LeftToSolve`:** `HTTP 200` (`solvedAsOf=2026-12-26T19:10:08Z`), `0510066` -> `total=0`, `Courcelle` -> `total=1` (`seese-conjecture`, unrelated).
- **`GitHub Issues/PRs`:** `HTTP 200`, `total_count=25` (top 10 inspected: dependency bumps, Vue refactor, `Lean-HoG`, `tutte-poly-salmon`, `andreabedini/tutte#1` non-simple graph bug — unrelated).
- **`arXiv API`:** `Errno 61` Connection refused (single attempt; G2 had `200` across 5 queries).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Targeted `search_web` queries (9 queries):** checked `Tutte decomposition` + `MS1`/`MSO1`/`transduction` (`-Courcelle`), `Canonical graph decompositions via coverings` (Diestel–Jacobs–Knappe–Kurkofka, *TAMS*, `2207.04855` — purely structural/topological), `SPQR` + `MSO`/`counting`, `2412.04970` *LMCS* 2026, `2112.06581` (Kotek–Makowsky, Tutte polynomial on $K_n$), `Courcelle` `vertex-set parameters`/`4-copy`, `Bojańczyk`/`Pilipczuk`/`Toruńczyk`/`Gajarský`, `Circle graphs and monadic second-order logic` (*JAL* 2008), and `cs/0510066` (1 empty summary on `Graph Structure and Monadic Second-Order Logic`). **0** prior resolutions found.

---

## 4. Full-Text `PDFKit` Scans (`10` New Distinct Non-VoR OA PDFs + Published VoR Verification of `lmcs_20428.pdf`)

### 4a. G3-New Distinct Non-VoR OA PDFs (disjoint from G2 `#4797`)
Keyword regexes: `tutte` (`\btutte\b|2-separation|3-connected component|\bspqr\b`), `ms1` (`\bms_?1\b|\bmso_?1\b|without counting|counting is necessary|whether counting|plain mso|vertex[- ]set parameter`), `c06` (`0510066|canonical graph decompositions|lmcs.{0,12}2\(2:2\)`).

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Hits (`t/m/c`) | Assessment |
|---|---|---:|---:|---:|---:|---|---|---|
| `arx_1102_5441.pdf` | Heggernes et al. (2011), *Contracting Few Edges* | 15 | 193,630 | 43,904 | 42,867 | `f6ac25d5f161bf051946b64440b18333043fbf3f1442dc7067bba502c8fed0f6` | `0/0/0` | Unrelated |
| `arx_1204_1417.pdf` | *Single-exponential FPT for $K_4$-minor cover* (2012) | 29 | 598,626 | 89,640 | 87,137 | `3c7045e272d98cebb8fb02c64c7fd4a5a0ddf60b0d2110d9e7a7ba3ab0b58b1d` | `0/0/0` | Unrelated |
| `arx_1306_1345.pdf` | Bui-Xuan–Kanté–Limozy (2013), *Linear Rank-Width 1* | 9 | 457,980 | 25,869 | 25,599 | `6004e16f3a4c7df5cbe1ab23c73170e63cbf3a4bb5c87cda040a8507d2e47f58` | `0/0/0` | Unrelated |
| `arx_1402_3876.pdf` | Burton–Pettersson (2014), *Combinatorial Topology* | 16 | 358,934 | 47,557 | 47,106 | `65bd6c8b1aed7c349cdb5a1e19bcc0bd2d3dbb3a3fd5bfb409773538abef5545` | `0/0/0` | Unrelated |
| `arx_1412_3955.pdf` | Golovach et al. (2014), *Graph Cyclability* | 38 | 1,191,353 | 90,082 | 86,574 | `fb2e454fe58aefa350a2847830dc618f511a6969187cdc338807e5433f4ec540` | `0/0/0` | Unrelated |
| `arx_1712_00434.pdf` | Huszár–Spreer–Wagner (2017), *3-Manifolds* | 26 | 910,679 | 80,188 | 78,791 | `ae135551b1b174882cc5cf47776588cad72ca7eb9c2e233ef0b64aac9904985f` | `0/0/0` | Unrelated |
| `arx_2112_06581.pdf` | Kotek–Makowsky (2022), *Tutte Polynomials on $K_n$* | 19 | 219,076 | 42,028 | 41,135 | `39965687115605c58d36fd09d432ca15d8fc455564048c2646efcd1fcabb0d80` | `38/0/0` | Tutte polynomial only |
| `arx_2311_17860.pdf` | *Verification of Subgraph Construction* (2023) | 50 | 421,583 | 113,549 | 110,927 | `857572a7ab88a31f47c8bb80722ce9a30e9c58efff51bddfe8bc7e8fe6e77fac` | `0/0/0` | Unrelated |
| `geelen_2013.pdf` | Geelen–Gerards–Whittle (2013), *Matroids* | 29 | 224,479 | 91,894 | 91,010 | `52f9cd961102a20a8ac7883265b35860e210ea2e952f5fb79215bf83c3e2e113` | `6/0/0` | Matroid structure; no MSO |
| `tel_02388683.pdf` | Bergougnoux (2019 PhD thesis), *Matrix Decompositions* | 167 | 3,454,152 | 518,963 | 500,487 | `c0ff542960da9aa880f9d8301820b72449d4762d9e190e31aa9b45970d4b9da8` | `2/21/0` | `tutte` = Makowsky Tutte poly; `MSO1` = FPT algs |

### 4b. Byte-Identical Re-Verification (Excluded from G3-New Count)
- **`lmcs_20428.pdf`** (`https://lmcs.episciences.org/20428/pdf`, published VoR of Campbell–Guillon–Kanté–Kim–Köhler, *LMCS* **22**(4:29), Dec. 14, 2026): `41` pp., `770,926` B, SHA-256 `7133216bf8af1b6a9ed25ee41fd7ef8779c2243b5e49d20ddc5033a97c8e7ca7` — **byte-identical** to G1/G2's `arx_2412_04970.pdf`. Re-confirmed verbatim p. 29:16 (*"and the Tutte decomposition of 2-connected graphs, but using incidence relation [Cou99]"*) and §7 p. 29:38 (*"whether counting is necessary or whether MSO is sufficient to transduce such decompositions."*).

### 4c. Python-Verified Disjoint Combined G2 + G3 Totals
- **G2-only (`watch-1`, `#4797`, `11` PDFs):** `396` pp., `8,123,788` pdf B, `1,149,375` UTF-8 B, `1,121,059` chars.
- **G3-new (`watch-2`, `10` PDFs):** `398` pp., `8,030,492` pdf B, `1,143,674` UTF-8 B, `1,111,633` chars.
- **Disjoint Combined G2 + G3 (`21` PDFs):** **`794` pp., `16,154,280` pdf B, `2,293,049` UTF-8 B, `2,232,692` chars** (`0` resolving hits).
- *(Separately re-verified from G1/G2: `lmcs_20428.pdf` / `arx_2412_04970.pdf`, `2512.02617`, `2503.02672` — excluded above to prevent double counting.)*

---

## 5. Disclosed Residuals
1. `OpenAlex cites:W2150188203`: `HTTP 429` (daily IP budget; stopped immediately).
2. `DataCite` (timeout / `Errno 54` / `Errno 61`), `HAL` (`Errno 61`), `arXiv API` (`Errno 61`), and `zbMATH` (`HTTP 000`) had transient connection errors (G2 already succeeded on `HAL`, `arXiv API`, and `zbMATH`; `scout-5` had `DataCite=0`).
3. Closed-access / monograph items not full-text scanned: Courcelle & Engelfriet (2012, CUP), Courcelle (2008) *JAL* 6(3):416–442 (`10.1016/j.jal.2007.05.001`), Courcelle (2008) *TCS* (`10.1016/j.tcs.2007.10.046`), Courcelle (2020) *DAM* (`10.1016/j.dam.2019.07.001`), and remaining closed `OCv2`/`S2` items.
4. `GitHub` `25` issues: top `10` inspected (unrelated); remaining `15` not paginated.
5. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline/unindexed 2026 preprints.
