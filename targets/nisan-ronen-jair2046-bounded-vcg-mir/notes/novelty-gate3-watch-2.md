# Gate 3 Independent Fresh-Date Novelty & VoR Check — `nisan-ronen-jair2046-bounded-vcg-mir`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2000–2026` for the bounded-valuation open question in Nisan & Ronen *JAIR* **29** 2007, §3.1 p. 32)
- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1` [G1], `watch-1` [G2], and `audit-4` [P1/P2])
- **Target:** `targets/nisan-ronen-jair2046-bounded-vcg-mir/` (*JAIR* **29** (2007), pp. 19–47, §3.1 *Open Questions* p. 32 / PDF p. 14; `doi:10.1613/jair.2046`, `jair:10498/25153`, `arXiv:1110.0025v1`, `Zbl 1165.91387`, prelim. *EC '00* `doi:10.1145/352871.352898`)
- **Window (UTC):** `2026-12-27T00:09:36Z` – `2026-12-27T00:12:16Z`
- **Prior G2 baseline:** `notes/novelty-gate2-watch-1.md` (`2026-12-26T23:47:33Z` – `23:52:56Z`, `PASS`, `16` non-VoR OA PDFs = `468` pp. / `12,479,087` pdf B / `1,308,118` UTF-8 B / `1,258,509` chars; `1110.0025v1` excluded)

## 1. VoR Verification, Errata, License, arXiv, Siblings & `CONTESTED.md`

- **VoR landing (`https://www.jair.org/index.php/jair/article/view/10498`):** `HTTP 200`, `21,700` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10498/25153`):** `HTTP 200`, **`264,217` B**, **`29` pp.** (exact match to published `pp. 19–47`; `82,461` UTF-8 B / `81,415` chars via Swift `PDFKit`).
- **VoR SHA-256:** `9192094d055a3fa6e1553b481d95e78372b541a343a9c235c8a0913a1725caca` (exact match to `TARGET.md:11`).
- **License & PDF p. 1:** PDF p. 1 footer verbatim: `©2007 AI Access Foundation. All rights reserved.` (matches `TARGET.md:14`; HTML `DC.Rights` blank).
- **Verbatim §3.1 *Open Questions* (`vor.pdf` PDF p. 14 / printed p. 32):** *"We currently do not know whether theorems similar to Theorem 3.2 hold when the valuations are bounded. Moreover, we do not know how to get rid of the usage of $\tilde{V}$. Thus, we do not preclude the possibility that Corollary 3.7 will not hold when the space of possible types is discrete."* (Exact match to `TARGET.md:23`.)
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=1110.0025` returns `HTTP 200`, latest **`1110.0025v1`** (`2011-09-30T20:55:24Z`; no `v2+`, excluded from non-VoR totals as in G2).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:**
  - `targets/*/TARGET.md` (`3,381` siblings scanned): `0` duplicates.
  - `RESULTS.md`: `0` duplicates.
  - `targets/*/CONTESTED.md` (`303` scanned): `0` collisions.

## 2. Fresh Citation Deltas vs. G2 & Closed G2 Residuals

| Source | Target | HTTP | G2 | G3 | Delta / Notes |
| --- | --- | :---: | :---: | :---: | --- |
| Crossref | `10.1613/jair.2046` | `200` | `refby=149` | `refby=149` | **`+0`**, `upd_to=None`, `upd_by=None` |
| Crossref | *EC '00* `10.1145/352871.352898` | `200` | `refby=166` | `refby=166` | **`+0`**, `upd_to=None`, `upd_by=None` |
| OpenAlex single-work | `W2130527052` (`jair.2046`) | `200` | `cb=277` | `cb=277` | **`+0`**, `retr=False`, `upd=2026-12-23T07:11:59.697180` |
| OpenAlex single-work | `W1976179404` (*EC '00*) | `200` | `cb=329` | `cb=329` | **`+0`**, `retr=False`, `upd=2026-12-22T07:20:16.147310` |
| OpenAlex `cites:` | — | skipped | skipped | skipped | Known shared-IP daily `429` exhaustion |
| OpenCitations v2 | `10.1613/jair.2046` | **`200`** | `404` | **`145`** | **Closed G2 `404`!** All `18` `>= 2024` DOIs titled & screened via OA single-work (no bounded-valuation Thm. 3.2/Cor. 3.7/Prop. 1 proof; `3618260.3649706` = `2404.00831` scanned in G2) |
| OpenCitations v2 | *EC '00* `10.1145/352871.352898` | **`200`** | `404` | **`169`** | **Closed G2 `404`!** `1` new arXiv citer (`1408.2690v1`, scanned below); `1` `>= 2024` (`10.1155/etep/6380682`, unrelated) |
| Semantic Scholar DOI | `10.1613/jair.2046` | `200` | `594/594` | `cc=594` | **`+0`** (all `594` titles screened in G2) |
| zbMATH Open (`curl -g`) | title search | `200` | `1165.91387` | **`Zbl 1165.91387`** | `errata=None`, links `arXiv:1110.0025` |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `jair.2046`: `0`; `nisan ronen`: `0`; `maximal-in-range`: `3 open / 14 outclaim / 1 posit / 238 report` (unrelated substring noise) |
| `lefttosolve.com` | **`200`** | `?q=vcg`: `1` (`mo-44164`, multi-unit auctions); `?q=maximal-in-range`: `30` (top `mo-252765` unrelated) |
| `hexagonmath.org` (live `6` sitemaps + snap `2316`) | `200` (`10,635` live URLs; `141,182` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `0` hits |
| Figshare (`POST /v2/articles/search`) | `200` (retry) | `0` hits |
| DataCite (`/dois`) | **`200`** | **Closed G2 timeout!** `DC_nr`: `1/1` (`10.48550/arxiv.1110.0025`); `DC_mir`: `1/1` (`10.48550/arxiv.2612.35962`, scanned in G2) |
| HAL (`/search/`) | `200` | `0` hits |
| GitHub Issues Search | `200` | `0` hits (`"jair.2046" OR "1110.0025"`) |
| arXiv API (`export.arxiv.org`) | `200` (retry) | `30` entries (`2612.35962v1` & `2404.00831v1` scanned in G2; `2610.06559v1`, `2603.17302v1`, `2507.09473v2`, `2503.23255v2`, `2302.00377v1` scanned below) |
| `tools/novelty_grep.py` | local snapshots | `0` hits |
| Local catalogs (`palomar_180.xml`, `FMS`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four |

## 4. Fresh `search_web` Queries (`12/12` returned)

1. `"Nisan" "Ronen" "bounded" "VCG" ("maximal in range" OR "maximal-in-range" OR "affine maximizer" OR "jair.2046" OR "3.1")` — Prop. 3.1 / MIR background only
2. `("bounded valuations" OR "bounded monotone") ("maximal in range" OR "maximal-in-range" OR "VCG-based" OR "affine maximizer") "combinatorial auction"` — clean
3. `("Lavi" "Mu'alem" "Nisan" OR "Dobzinski" "Nisan" OR "Buchfuhrer" OR "Saks" "Yu" OR "Bikhchandani") "bounded" "VCG-based" OR "maximal-in-range" "Nisan" "Ronen"` — clean
4. `("Archer" "Kleinberg" OR "Ashlagi" OR "Mishra" "Quadir" OR "Christodoulou" "Kovács" OR "Daniely" "Schapira" OR "Vohra" OR "Bartal" "Gonen") "bounded" "affine maximizer" "combinatorial"` — clean
5. `"Theorem 3.2" "Nisan" "Ronen" ("bounded" OR "discrete" OR "Corollary 3.7" OR "maximal in range")` — clean
6. `"get rid of the usage of" "VCG" OR ("the space of possible types is discrete" "Nisan" "Ronen")` — cites §3.1 open question verbatim
7. `"maximal-in-range" "bounded" ("valuations" OR "domain") ("Theorem" OR "characterization" OR "VCG-based") -"Nisan and Ronen" 2008..2026` — clean
8. `"Computationally Feasible VCG Mechanisms" ("bounded valuations" OR "discrete" OR "tie-free" OR "open question" OR "3.1")` — cites §3.1 open question verbatim
9. `"Lavi" "Mu'alem" "Nisan" "bounded" "combinatorial auctions" ("VCG" OR "maximal-in-range" OR "pdf")` — clean
10. `"Algorithmic Game Theory" "Nisan" "bounded" ("Theorem 9" OR "maximal-in-range" OR "maximal in range" OR "VCG-based")` — clean
11. `"Nisan" "Ronen" "Corollary 3.7" "bounded" OR "Theorem 3.8" "bounded" OR "Theorem 3.10" "bounded"` — clean
12. `"Towards a Characterization of Truthful Combinatorial Auctions" site:huji.ac.il OR site:weizmann.ac.il OR site:technion.ac.il OR pdf` — *FOCS 2003*, W-Mon / Roberts line (distinct from bounded-domain VCG-based Thm. 3.2)

## 5. Strictly New Non-VoR OA PDFs `PDFKit`-Scanned (`6` PDFs, `0` SHA Overlap w/ VoR, `1110.0025v1`, or G2's `16`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1408_2690v1.pdf` | 12 | 164,871 | 25,437 | 24,279 | `df5eab54526dbe7fed640f7ff75f31f7c277246208db26de90d0170d325e2dd6` | `OC_EC00` citer (Fadaei–Bichler), MIR background only (`1` hit) |
| `ax_2302_00377v1.pdf` | 17 | 202,842 | 47,683 | 41,899 | `dc8b8b66d3b936ee66b3e5ac186705a91dd0d0cdb74d70d53a22286c97611025` | Autobidding auctions (`1` `VCG-based` hit) — unrelated |
| `ax_2503_23255v2.pdf` | 8 | 1,791,199 | 48,021 | 47,233 | `5a39893202802e090eee270a3c2e45ae6891870c1746f54e692c911c38b0ff50` | Multi-regional network design (`10` `VCG-based` hits) — unrelated |
| `ax_2507_09473v2.pdf` | 62 | 900,560 | 221,726 | 186,074 | `02f7537cfa251fd017d2c2b77e65e8d52377ad35520459d24ac08adad0225d6b` | Online resource allocation (`1` `VCG-based` hit) — unrelated |
| `ax_2603_17302v1.pdf` | 18 | 1,356,840 | 70,580 | 70,111 | `65301a070bdd350d1628ca267ca141c4abf1d25a839637e376d70ae13a6ad48e` | IEMAS routing (`6` `VCG-based` hits) — unrelated |
| `ax_2610_06559v1.pdf` | 24 | 542,495 | 86,260 | 85,189 | `743cb8b5260c70f02808f22bf062e2b8194354d902eca7b999d03c821aab0ffd` | MIRT transformers (`11` `MIR` hits, cites `jair.2046` for defn. only) — unrelated |
| **G3-only total (`6` PDFs)** | **`141`** | **`4,958,807`** | **`499,707`** | **`454,785`** | — | **`0` resolving hits (`0` overlap w/ G2/VoR/`1110.0025v1`)** |
| G2 total (`16` PDFs) | `468` | `12,479,087` | `1,308,118` | `1,258,509` | — | From `novelty-gate2-watch-1.md` |
| **Combined G2+G3 (`22` PDFs)** | **`609`** | **`17,437,894`** | **`1,807,825`** | **`1,713,294`** | — | **Strictly disjoint non-VoR OA corpus** |

## 6. Disclosed Residuals & Hygiene

- **Skipped / server blocks:** `OpenAlex filter=cites:` skipped (shared-IP daily `429`); initial `ARX_vcg` & `FS_nr` transient `-1` closed on retry (`200`); `18` `OC_JAIR >=2024` DOIs screened by title/OA status (non-CS/applied auction papers); `DBLP`, `ECCC` (maintenance), `MathSciNet`, `Google Scholar` not directly queried.
- **Paywalled / uninspected works (same as G2):** `Lavi–Mu'alem–Nisan FOCS 2003 / SCW 2009`, `Dobzinski–Nisan STOC 2007 / Combinatorica 2011 / SAGT 2009`, `Dobzinski–Sundararajan EC 2008`, `Dobzinski SIGecom 2007`, `Buchfuhrer et al. SODA 2010 / thesis 2011`, `Ronen Ch. 15` (2006), `Nisan AGT Ch. 9` (2007), `Vohra 2011`, `Saks–Yu EC 2005`, `Ashlagi et al. Econometrica 2010`.
- **Unmodified:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/nr07_g3` deleted after SHA verification.
- **Scope:** Fresh-date novelty and VoR verification only — does not re-audit mathematical proofs in `PROOF.md`/`verify.py`.
