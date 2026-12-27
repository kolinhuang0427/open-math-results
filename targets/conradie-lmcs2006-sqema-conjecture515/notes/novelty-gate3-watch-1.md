# Gate 3 High-Vigilance Fresh-Date Novelty & VoR Audit — `conradie-lmcs2006-sqema-conjecture515`

- **Verdict:** **PASS** — `0` prior proofs, refutations, errata, or sibling collisions found across `2006–2026` for Conjecture 5.15 of Conradie, Goranko, & Vakarelov (*LMCS* **2**(1:5), 2006, p. 24: *"All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae."*).
- **Reviewer:** `watch-1` (independent Gate 3; disjoint from `scout-1`, `scout-5`, `audit-3`, `check-1` [G1], `watch-3` [G2], `audit-4` [P1 #1], `audit-5` [P1 #2])
- **Target:** `targets/conradie-lmcs2006-sqema-conjecture515/` (*LMCS* **2**(1:5), 2006, pp. 1–26, Conjecture 5.15 p. 24; `doi:10.2168/lmcs-2(1:5)2006`, `arXiv:cs/0602024v4`, `lmcs:2259`, `Zbl 1126.03018`)
- **Window (UTC):** `2026-12-27T00:21:06Z` – `2026-12-27T00:23:20Z`

## 1. VoR Verification, Visual Audit, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://lmcs.episciences.org/2259`):** `HTTP 200`, `106,859` B; `0` errata/corrigenda/retraction notices; `Published on: March 7, 2006`, `Imported on: September 28, 2005`.
- **VoR PDF (`https://lmcs.episciences.org/2259/pdf`):** `HTTP 200`, `%PDF-`, **`313,714` B**, **`26` pp.** (exact match to published `pp. 1–26`), SHA-256 **`37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38`** (exact match to `TARGET.md` and G2).
- **License colophon verified visually:**
  - **PDF p. 26 colophon** (`page_image`): *"This work is licensed under the Creative Commons Attribution-NoDerivs License. To view a copy of this license, visit `http://creativecommons.org/licenses/by-nd/2.0/`..."* (**`CC BY-ND 2.0`** explicitly!).
  - PDF p. 1 displays the `CC Creative Commons` logo without a version string; landing page & Crossref list `https://arxiv.org/licenses/assumed-1991-2003`; OpenAlex lists `None`.
- **Visual `page_image` check (`/tmp/sq06_g3/vor.pdf` pp. 1, 24–26):**
  - p. 1 confirms *Logical Methods in Computer Science, Vol. 2 (1:5) 2006, pp. 1–26*, *Submitted Sep. 28, 2005; Published Mar. 8, 2006*.
  - p. 24 confirms **Conjecture 5.15** verbatim: *"All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae."*
  - pp. 25–26 confirm References `[5]`–`[7]` (Parts II–IV listed as submitted / under submission / in preparation) and the `CC BY-ND 2.0` colophon.
- **`arXiv:cs/0602024`:** latest version remains **`cs/0602024v4`** (`2006-03-08T15:42:17Z`; no `v5+`; byte-identical to VoR per G2, excluded from non-VoR scan totals).
- **Local dedup:** `targets=3,388`, `sibs=['conradie-lmcs2006-sqema-conjecture515']`, `cont=[]`, `res=[]`, `SELF_CONTESTED=False`.

## 2. Citation APIs, `zbMATH`, and Deltas vs. Gate 2

| Source | Target | HTTP | G2 | G3 | Delta |
| --- | --- | :---: | :---: | :---: | :---: |
| Crossref | `10.2168/lmcs-2(1:5)2006` | `200` | `46` | `46`, `upd=None`, issued `2006-03-07` | `Δ=0` |
| OpenAlex single-work | `W2950450725` | `200` | `107` | `107`, `retr=False`, `diamond` OA | `Δ=0` |
| OpenCitations v2 | `10.2168/lmcs-2(1:5)2006` | `404` | `55` | `404` (transient miss; G2 verified `55/55`) | residual noted |
| Semantic Scholar | `DOI:10.2168/lmcs-2(1:5)2006` | **`200`** | `105/105` | **`105/105` (`next=None`)** | `Δ=0` |
| zbMATH Open | `LMCS 2006` + `au:Conradie ti:SQEMA` | **`200`** | `502` | **`Zbl 1126.03018`** (+ Parts II `1128.03005`, III `1181.03008`, IV `1181.03007`, V `1214.03011`; `errata=None`) | **G2 `502` CLOSED** |

## 3. Mandatory Registries (`12/12`, ALL `HTTP 200`!) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail "SQEMA"`) | **`200`** (local/live) | **`counts={}` (`0` hits) — G2 `HTTP 500` CLOSED** |
| `lefttosolve.com` | `200` (`281,328` B) | `?q=SQEMA`: SPA shell (`0` static problem links) |
| `hexagonmath.org` (live `6` sitemaps + snap `0016`) | `200` (`10,636` live URLs; `147,184` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `0` hits |
| Figshare (`POST /v2/articles/search`) | `200` | `20` unrelated substring items (top 8 inspected) |
| DataCite (`state=findable,registered,draft`) | `200` | `total=4` (`cs/0602024` + Georgiev thesis `10.6084/m9.figshare.14394656`, scanned in G2) |
| HAL (`/search/`) | `200` | `numFound=0` |
| GitHub Repos / Issues Search | `200` | Repos `total=6` (SQEMA software impls + `sqemail`); Issues `total=38` (unrelated noise) |
| arXiv API (`export.arxiv.org`) | `200` | `1` entry (`cs/0602024v4`) |
| `tools/novelty_grep.py --regex` | `873` local files | `0` lines matched |
| Local catalogs (`palomar_181.xml`, `FMS-2026-12-26.json`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all 4 |

*(Also issued `9` fresh `search_web` queries covering Conradie's 2006 Wits PhD thesis / `wiredspace.wits.ac.za`, CGV Parts II–V, `SQEMA^sub`, `SQEMA with Universal Modality`, `ceur-ws.org`, `su.se`, and `Conjecture 5.15` — `0` resolving hits; no OA copy of Conradie's Wits PhD thesis or Parts II–V surfaced.)*

## 4. Full-Text `PDFKit` Scans (`18` G3-New Distinct Non-VoR OA PDFs; `0` SHA Overlap w/ VoR, `cs/0602024v4`, & All `13` G2 SHAs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `ax_1408_1843.pdf` | 30 | 314,959 | 98,710 | 84,997 | `62bda6d571aab28606c9b1a7a3bdb21d860e356d602eca7625df93f5ce05a1ac` |
| `ax_1603_08202.pdf` | 36 | 518,745 | 118,496 | 111,988 | `3ffff4d87494e72a8ff85a4ef3c20435a38fdfc52b8c981e81c2933db88f1b21` |
| `ax_1603_08204.pdf` | 72 | 636,476 | 223,437 | 207,951 | `30fc4702b3d9d0398b7c8ee9da0bc59758a6b2adf94461b5dcb437900569bf74` |
| `ax_1603_08341.pdf` | 39 | 543,356 | 128,297 | 121,739 | `0a7700b84bbbaaf5c37ca8c31941ace9c2b82511b52bdd680c5572c19f739a78` |
| `ax_1603_08515.pdf` | 50 | 438,483 | 164,806 | 154,157 | `865281da904a82b594f73388215869a9ea24d264bca7c0ae386c75e4d682aeff` |
| `ax_1604_08822.pdf` | 43 | 388,422 | 108,856 | 99,501 | `665102c17ad2005b966876c8b5fa4cbfb9046412291f9a52ebc41d4e6bb47a43` |
| `ax_1612_04957.pdf` | 32 | 426,890 | 101,881 | 97,262 | `34df1b3bec5efcd49e4141b263d0732aa044a1ce36c9f73db3d044bd9b9aefb8` |
| `ax_1809_07542.pdf` | 56 | 656,315 | 157,728 | 152,096 | `d6bcab9d82ebfefda9e8e4a6aed81d042fdc808a342fb0a55b9255768c9464a0` |
| `ax_2003_08070.pdf` | 29 | 208,760 | 57,553 | 53,493 | `5e2777fed96eba943c7bddee91d0ce12d65f36fbd840034ed45df8c46e57f555` |
| `ax_2003_12355.pdf` | 40 | 590,857 | 161,806 | 133,945 | `c45557ffae7b981917f27ae38805df3677fc8c69b4a5e896ce4756dbff6220bc` |
| `ax_2105_01873.pdf` | 38 | 782,814 | 105,468 | 100,755 | `eb0e73ed0c58d9d24a96e718285b2d21d68f4c2c64570b1b98e7c051b812936c` |
| `ax_2110_08561.pdf` | 29 | 196,952 | 53,238 | 48,505 | `795651d030042ec173c11d949299efc7488d2f3eec00163740c94331d63765f5` |
| `ax_2206_05509.pdf` | 47 | 362,702 | 117,623 | 107,799 | `a9d76826f116b4abf3f92fbad27b2ad99ac974586a727de8b6f762ce6d34b9df` |
| `ax_2206_05973.pdf` | 16 | 235,855 | 39,469 | 38,257 | `815a04beb0ca64eed3b690bc679e73750a8d265163945b7b78d2c81af09a1c74` |
| `ax_2507_06007.pdf` | 42 | 758,580 | 92,229 | 88,086 | `adeb35c2143ebb7b443772adee29d305bb25a514014448fa8299246acff56aa6` |
| `ax_2508_11972.pdf` | 17 | 269,325 | 67,801 | 64,890 | `bd7a369f8d556a503d4d88c9cc8000ae4e550879f9e80e1c8cac16e495c04d2a` |
| `hal_03800044.pdf` | 55 | 1,295,794 | 161,668 | 151,140 | `a70f1b7411d465cb8b7807a7edb2d0c36b35fe66a333e6eb7ce53dbfaf1d61ec` |
| `ijcai2017_0188.pdf` | 8 | 212,922 | 48,022 | 46,363 | `a412ce0be4006980fec1473ae088a9850721580926678c6735696dd53d03a69e` |

| Cohort | Distinct PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| **G2-only (`watch-3`, all)** | `13` | `596` | `6,984,460` | `1,630,486` | `1,504,830` |
| **G2-only excl. `cs/0602024v1` self-deposit** | `12` | `569` | `6,658,371` | `1,552,104` | `1,428,919` |
| **G3-new (`watch-1`, disjoint)** | `18` | `679` | `8,838,207` | `2,007,088` | `1,862,924` |
| **Combined G2+G3 (disjoint)** | **`31`** | **`1,275`** | **`15,822,667`** | **`3,637,574`** | **`3,367,754`** |
| **Combined excl. `cs/0602024v1` self-deposit** | **`30`** | **`1,248`** | **`15,496,578`** | **`3,559,192`** | **`3,291,843`** |

*(All `18` G3-new PDFs returned **`0` resolving hits** — `ax_1603_08202` cites `Section 5.15` of another reference and `SQEMA` only in intro; `ax_1603_08341` mentions `SQEMA` only as background; `hal_03800044.pdf` [G2 residual] is `0` hits.)*

## 5. Disclosed Residuals & Hygiene

- **HTTP `403` / paywalled / unavailable full texts (never bypassed):** `chapman_relevance_21.pdf` (`S2[82]`) returned `HTTP 403`; `philpapers.org/archive/CONISE.pdf` (Part IV) `403` (G2); paywalled **Parts II** (`10.1093/logcom/exl026`), **III** (`10.3233/FUN-2009-92401`), **IV** (`10.3166/JANCL.18.175-211`), **V** (`10.1016/j.jal.2010.08.002`), **Conradie 2006 *JANCL*** (`10.3166/jancl.16.279-296`), **Conradie 2006 Wits PhD thesis** (no OA copy found on `wiredspace.wits.ac.za`), `CGV 2012` (`10.1016/j.jal.2012.01.001`), `TCS 2024` (`10.1016/j.tcs.2024.114875`), `GV 2006 APAL` (`10.1016/j.apal.2005.10.005`), `S2[67]`, `S2[92]` (*SQEMA with Universal Modality*).
- **API / host residuals:** `OpenCitations v2` returned transient `404` (G2 verified `55/55`); `OpenAlex filter=cites:` skipped (shared-IP daily `429`); `lefttosolve.com` JS SPA shell; `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` skipped.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/sq06_g3` deleted.
