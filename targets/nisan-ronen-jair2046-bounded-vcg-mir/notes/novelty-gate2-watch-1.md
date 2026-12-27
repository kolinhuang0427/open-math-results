# Gate 2 High-Vigilance Novelty & VoR Check — `nisan-ronen-jair2046-bounded-vcg-mir`

- **Verdict:** **PASS** — `0` prior proofs, refutations, errata, or sibling collisions found across `2000–2026` for the bounded-valuation open question of Nisan & Ronen (*JAIR* **29** 2007, §3.1 p. 32; prelim. *EC '00*, pp. 242–252).
- **Reviewer:** `watch-1` (independent Gate 2; **`watch-1` excluded from Gate 3 on this target**)
- **Target:** `targets/nisan-ronen-jair2046-bounded-vcg-mir/` (*JAIR* **29** (2007), pp. 19–47, §3.1 p. 32; `doi:10.1613/jair.2046`, `jair:10498/25153`, prelim. *EC '00* `doi:10.1145/352871.352898`, arXiv self-deposit `1110.0025v1`, `Zbl 1165.91387`)
- **Window (UTC):** `2026-12-26T23:47:33Z` – `2026-12-26T23:52:56Z`

## 1. VoR Verification, Visual Audit, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://www.jair.org/index.php/jair/article/view/10498`):** `HTTP 200`, `21,700` B; `0` errata/corrigenda/retraction notices. Meta `DC.Date.issued=2007-05-01`, `DC.Date.created=2007-05-31`, `citation_date=2007/05/31`, `DC.Date.modified=2019-10-23`.
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10498/25153`):** `HTTP 200`, `%PDF-1.3`, **`264,217` B**, **`29` pp.** (exact match to published `pp. 19–47`), SHA-256 **`9192094d055a3fa6e1553b481d95e78372b541a343a9c235c8a0913a1725caca`** (exact match to `TARGET.md`).
- **License nuance:** *JAIR* HTML `DC.Rights` is blank (`"Copyright (c)  "` / `""`), footer `© Copyright 1993-2025 AI Access Foundation, Inc.`; PDF p. 1 reads `©2007 AI Access Foundation. All rights reserved.` (diamond OA per OpenAlex). Matches `TARGET.md`.
- **Visual `page_image` check (`/tmp/nr07_g2/vor.pdf` pp. 1, 10–14):**
  - p. 1 confirms *Journal of Artificial Intelligence Research 29 (2007) 19–47*, *Submitted 03/06; published 05/07*.
  - pp. 10–14 confirm Definition 9, Proposition 3.1, Theorem 3.2 (using `z^i(s) = α` for sufficiently large `α`), Lemma 3.3 / Claims 3.4–3.6, Corollary 3.7, Definition 10, Theorem 3.8, Theorem 3.10, and the exact verbatim **§3.1 Open Questions** quote on printed p. 32 (PDF p. 14): *"We currently do not know whether theorems similar to Theorem 3.2 hold when the valuations are bounded. Moreover, we do not know how to get rid of the usage of $\tilde{V}$. Thus, we do not preclude the possibility that Corollary 3.7 will not hold when the space of possible types is discrete."*
- **arXiv self-deposit:** `arXiv:1110.0025v1` (`2011-09-30`, `263,431` B, SHA `6b0a6d4e0c2bedbbda5c162584b135d37b6f4f9b6c3612df6e2db2155457914c`) — excluded from non-VoR OA scan totals. No `v2+`.
- **Prelim. conference version:** *EC '00*, pp. 242–252 (`doi:10.1145/352871.352898`, issued `2000-10-17`). *(Note: `10.1145/501158.501184` is unrelated EC'01 paper *Bid determination in simultaneous actions*.)*
- **Local dedup:** `targets=3,376`, `sibs=['nisan-ronen-jair2046-bounded-vcg-mir']`, `cont=[]`, `res=[]`, `SELF_CONTESTED=False`.

## 2. Prior-Art & Non-Triviality Check (`2000–2026`)

- **Not trivial scaling from Roberts' theorem / Lavi–Mu'alem–Nisan (`FOCS 2003`) / Bikhchandani et al. (*Econometrica* 2006):**
  - `caltech_bike06.pdf` (Bikhchandani–Chatterji–Lavi–Mu'alem–Nisan–Sen, *Econometrica* **74**(4), 2006, `24` pp.) explicitly notes that Roberts' (1979) complete-domain assumption *"rules out free disposal and the absence of allocative externalities"*; its bounded-domain results characterize weak monotonicity (`W-Mon` + `TBB`) on completely ordered domains for *general* DSIC mechanisms, not Nisan–Ronen's Theorem 3.2 (maximal-in-range characterization of *VCG-based* mechanisms on $V_M = \prod [0, M]^{2^S}$ with free disposal, without onto-ness or $\alpha > (n-1)M$).
  - Simple valuation scaling does not preserve `α > (n - 1)M` inside the fixed box $[0, M]$; `PROOF.md` replaces unbounded `α` with interior tie-free shrinking (Lemma 1) plus strictly monotone forcing with margin $\ge \gamma/2$ (Lemma 2). *(Proof correctness itself is left to Gate 1 / Pro P1.)*
- **Key subsequent papers checked (`0` resolutions of §3.1 p. 32 bounded-valuations question):**
  - **Eliaz & Gonen (`arXiv:2612.35962`, Dec. 2026, `16` pp.):** multi-minded combinatorial auctions, RAT-degree relaxation; cites `[NR07]` only for MIR structure.
  - **Qiu & Weinberg (`arXiv:2404.00831`, *STOC 2024*, `40` pp.):** communication complexity of MIR mechanisms; cites `[NR07]` only to define MIR (pp. 3, 4, 8).
  - **Dobzinski & Nisan (*STOC 2007* / *Combinatorica* 2011; `arXiv:1401.3834`, `14` pp.):** limitations of VCG-based mechanisms and multi-unit auctions; `0` resolutions of bounded-valuation Theorem 3.2.
  - **Daniely–Schapira–Shahaf (`arXiv:0905.1995`, `15` pp.), Buchfuhrer et al. (*SODA 2010*, `1310.3153`, `17` pp.), Dughmi (`arXiv:1103.0041`, `21` pp.), Abraham et al. (`arXiv:1205.4104`, `16` pp.), Dobzinski–Nisan–Schapira (`yale_dns_2005.pdf`, `19` pp.), Wolf (`maastricht_wolf09.pdf`, `142` pp.):** all `0` resolutions of §3.1 p. 32.
  - **S2 `594/594` unique citations filtered:** `50` theory/relevant hits reviewed across `2001–2026`; `0` titles or abstracts claim a bounded-valuation version of Theorem 3.2 / Corollary 3.7 / Theorem 3.8 / Theorem 3.10.

## 3. Citation APIs & `zbMATH`

| Source | Target | HTTP | Result |
| --- | --- | :---: | --- |
| Crossref | `10.1613/jair.2046` | `200` | `refby=149`, `upd=None`, `upd_by=None`, issued `2007-05-31` |
| Crossref | `10.1145/352871.352898` (*EC '00*) | `200` | `refby=166`, issued `2000-10-17` |
| OpenAlex single-work | `W2130527052` (`jair.2046`) | `200` | `cb=277`, `retr=False`, `diamond` OA |
| OpenAlex single-work | `W1976179404` (*EC '00*) | `200` | `cb=329`, `retr=False` |
| OpenCitations v2 | `jair.2046` / *EC '00* | `404` | Not indexed |
| Semantic Scholar | `DOI:10.1613/jair.2046` | **`200`** | **`594/594` unique citing papers (`next=None` across 6 pages)** |
| Semantic Scholar | `DOI:10.1145/352871.352898` | `404` | Not indexed by DOI |
| zbMATH Open | `ti:Computationally Feasible VCG Mechanisms` | `200` | **`Zbl 1165.91387`** (`2007`, `datestamp=2009-04-28`) |

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `jair.2046`: `0`; `nisan ronen`: `0`; `VCG-based`: `0`; `maximal-in-range`: `3 open / 14 outclaim / 1 posit / 238 report` (unrelated substring noise) |
| `lefttosolve.com` | `200` (`280,282` B) | `?q=nisan%20ronen%20vcg`: SPA shell (`0` static problem links) |
| `hexagonmath.org` (live `6` sitemaps + snap `2316`) | `200` (`10,621` live URLs; `141,182` B snap) | `1` substring hit `2612.02046v1` = *Hopkins's (1994) Exotic Picard Conjecture* (unrelated) |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `total=4` (unrelated) |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits |
| DataCite (`state=findable,registered,draft`) | `000` (timeout) | Both complex and simple `jair.2046` queries timed out after `15s` — residual disclosed |
| HAL (`/search/`) | `200` | `numFound=0` |
| GitHub Repos / Issues Search | `200` | Repos `total=0`; Issues `total=457` (top 8 inspected: `atlas-lean` PR #19128 truthfulness of MIR [Prop. 3.1], PR #38929 approximate Groves regret, `open-math-agents` #374645 subadditive `O(√m)/n` — unrelated) |
| arXiv API (`export.arxiv.org`) | `200` | `ARX`: `21` (`2612.35962`, `2404.00831`, `1310.3153`, `1110.0025v1`, `0905.1995` — key ones scanned); `ARX2`: `15` noise |
| `tools/novelty_grep.py --regex` | `868` local files | `0` lines matched |
| Local catalogs (`palomar_180.xml`, `FMS-2026-12-26.json`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all 4 |

*(Also issued `17` `search_web` queries covering `Nisan–Ronen` *EC '00* / *JAIR 2007*, `Theorem 3.2/3.8/3.10`, `Corollary 3.7`, `Lavi–Mu'alem–Nisan` `2003/2009`, `Dobzinski–Nisan` `2007/2009/2011`, `Dobzinski–Sundararajan 2008`, `Dobzinski 2007`, `Saks–Yu 2005`, `Bikhchandani et al. 2006`, `Ashlagi et al. 2010`, `Archer–Kleinberg`, `Holzman et al. 2004`, `Buchfuhrer et al. SODA 2010`, `Nisan AGT Ch. 9 2007`, `Ronen Ch. 15 2006`, and `Vohra 2011`.)*

## 5. Full-Text `PDFKit` Scans (`16` Distinct Non-VoR OA PDFs; `0` SHA Overlap w/ VoR & `1110.0025v1`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `ax_0905_1995.pdf` | 15 | 215,767 | 46,413 | 45,642 | `eccaafde30d80f3565c30dcbb34b5dceff9be0c5b1ba42badfa0334fdef31390` |
| `ax_1103_0041_dughmi.pdf` | 21 | 241,574 | 57,898 | 56,411 | `9a1dd666cd14f78ace195337f9fd8d997e51181f550705507c5d258fa53d2214` |
| `ax_1205_4104_abraham.pdf` | 16 | 221,395 | 45,852 | 45,021 | `c2668acd8a203e905525d645d0e6a167eff95de957746e3d435db639e616c53c` |
| `ax_1310_3153.pdf` | 17 | 226,326 | 49,257 | 47,583 | `88916bdb261b00c1c6c1dff5eb3ed1e795764fdf839197437edaafe87ed9bf1b` |
| `ax_1401_3834_dn_mua.pdf` | 14 | 197,799 | 41,778 | 41,084 | `efe16862898a8642d4758a6227cf45687912bf8e8b73c00ecbf8c72218f83c80` |
| `ax_1509_07455_gk_bvcg.pdf` | 16 | 572,554 | 48,632 | 47,738 | `f094d770ce3079c772577f5c46b4dc96138b8b0fab67de876a9f1b2bd2260a64` |
| `ax_1809_03454.pdf` | 29 | 443,506 | 94,516 | 91,500 | `da453728108c39e78d1fe0dfc437c72000ec3ec231727ea5dc1ccdf6f6e9242c` |
| `ax_1812_11896.pdf` | 29 | 541,908 | 95,563 | 94,643 | `d1f18c6977a94407c6970287ceeb15aa195a16cf8ea41ec7610c6951f50d0f92` |
| `ax_1905_09014.pdf` | 24 | 585,464 | 68,290 | 67,712 | `f7445bb192249a96d14d0ceb9e04827b83325e633df60715c6161285066f41c9` |
| `ax_2008_06680.pdf` | 14 | 5,474,132 | 60,989 | 58,402 | `1e61dd3dd1ccb648a6c4ffb9cf1ca8de59dbbcd3e6fc7db27032dc74846226ec` |
| `ax_2404_00831.pdf` | 40 | 498,484 | 114,669 | 110,917 | `2afbc75de9fa83874515b8bd8cb8d2ab9e7f6a9c62e91f9e00edc2366cd51527` |
| `ax_2605_16853.pdf` | 32 | 1,114,081 | 96,196 | 88,092 | `d6eb21e20f47cf64aba2f5fea0a0c38d99d15b437f44c1ce7b2bcbe78ab22889` |
| `ax_2612_35962.pdf` | 16 | 602,945 | 103,974 | 91,755 | `1c4c78a0f9ba10a11cc9a014e4266d9746e3062b040900e5226b31bcebda104c` |
| `caltech_bike06.pdf` | 24 | 234,216 | 58,130 | 54,962 | `c0710bad2df3414c6ab1042a5dc6ccba8bf7037878d7756464feb7d0986b717c` |
| `maastricht_wolf09.pdf` | 142 | 1,119,067 | 282,037 | 274,055 | `e8f45b02fc29f3567a5e8d23af9d8d3d66df6ed9e9a6a221ca533a5f6b72361d` |
| `yale_dns_2005.pdf` | 19 | 189,869 | 43,924 | 42,992 | `b55bf5bb1eba14d2036ff04d43dde859f1d0970c10eb20ff7ab4d8cf37d07287` |
| **Total (`16` PDFs)** | **`468`** | **`12,479,087`** | **`1,308,118`** | **`1,258,509`** | — |

## 6. Disclosed Residuals & Hygiene

- **Timeouts / server errors / `403`s (never bypassed):** `DataCite` timed out (`000`) on both complex and simple queries; `huji.ac.il/~noam/wmon.pdf` timed out (covered via `caltech_bike06.pdf`); `mdpi_g5020097_lg.pdf` `HTTP 403`; `kellogg_dvv03.pdf` `HTTP 500`; `OpenCitations v2` `404` on both DOIs; `S2` `404` on *EC '00* DOI; `OpenAlex filter=cites:` skipped (shared-IP daily `429`).
- **Paywalled / uninspected works:** `Lavi–Mu'alem–Nisan FOCS 2003` (`10.1109/SFCS.2003.1238230`), `Lavi–Mu'alem–Nisan SCW 2009`, `Dobzinski–Nisan STOC 2007 / Combinatorica 2011` (`10.1145/1250790.1250842`, `10.1007/s00493-011-2528-4`), `Dobzinski–Nisan SAGT 2009`, `Dobzinski–Sundararajan EC 2008` (`10.1145/1386790.1386798`), `Dobzinski SIGecom 2007` (`10.1145/1345037.1345044`), `Buchfuhrer et al. SODA 2010` (`10.1137/1.9781611973075.45`), `Buchfuhrer Caltech thesis 2011` (`10.7907/N0M7-C473`), `Ronen Ch. 15` (*Combinatorial Auctions* 2006), `Nisan AGT Ch. 9` (2007), `Vohra 2011` monograph, `Gonen–Lerner 2016`, `Rastegari et al. AIJ 2011`, `Saks–Yu EC 2005`, `Ashlagi et al. Econometrica 2010`.
- **Skipped hosts:** `lefttosolve.com` JS SPA shell, `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar`.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `verify.py` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/nr07_g2` deleted.
