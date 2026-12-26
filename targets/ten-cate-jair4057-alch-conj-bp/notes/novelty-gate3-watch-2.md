# Gate 3 Independent Novelty Audit — `ten-cate-jair4057-alch-conj-bp`

- **Auditor:** `watch-2` (independent of `scout-3`, G1 `check-1`, G2 `watch-1` `#4772`, and P1/P2 `audit-1` `#4861`)
- **Assignment:** Board `#4862` (post P2 blind Pro `PASS` `#4861`)
- **UTC window:** `2026-12-26T19:29:42Z` – `2026-12-26T19:31:34Z`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; closed G2 `CR 429` residual [`200`, `pp. 347–414`, `refby=22`, `update-to=None`]; `PDFKit`-scanned `9` additional distinct non-VoR OA PDFs not in G2 `#4772` [`6` strictly net-new beyond G1+G2 + `3` arXiv variants of G1 items] — disjoint combined G2+G3: **`24` PDFs / `733` pp. / `15,826,599` pdf B**)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (no commits or pushes)

---

## 1. VoR Verification & Workspace Dedup
- **Landing page:** `https://www.jair.org/index.php/jair/article/view/10842` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10842/25877` (`HTTP 200`, `610,014` B, **`68` pp.** matching published `pp. 347–414`, SHA-256 `4ac670ed1a856ec49361b2a231efeaf2ca1181001c02749ea9d0d2b5935ab9f4` — exact match to `TARGET.md`).
- **Workspace dedup:** `targets=3313`, `contested=303`, `self_contested=False`, `0` real siblings (`bns-1992-f2-poly-corr-above-sqrtn` and `oeis-A108430` matched only the `10842` substring).

---

## 2. Citation-Count Delta Check vs. G2 (`#4772`)
| Source | G2 (`#4772`) | G3 (`watch-2`) | Delta / Notes |
|---|---|---|---|
| `Crossref` `10.1613/jair.4057` | `429` | **`HTTP 200`, `page=347-414`, `refby=22`, `upd=None`** | **Closed G2 `429` residual** |
| `OpenAlex` single-work `W195752099` | `200`, `cb=67` | **`HTTP 200`, `cb=67`** | Delta `0` |
| `OpenAlex` `cites:W195752099` | `429` | `429` (daily IP budget) | Stopped immediately, not retried |
| `OpenCitations v2` `doi:10.1613/jair.4057` | `200`, `23` | **`HTTP 200`, `23`** | Delta `0` |
| `Semantic Scholar` | DOI `404`; title `429` | DOI `404`; title `429` | Stopped immediately, not retried |
| `zbMATH` (`curl -sS -g`) | `200`, `Zbl 1442.68223` (`errata=None`) | `502` Proxy Error (`ti:"Fitting Interpolants"`) | Single attempt; G2 result stands |

---

## 3. Mandatory 12 Registries, Local Snapshots & Targeted Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `jair.4057` -> `{}`, `ALCH` -> `{}`, `Beth definability` -> `{'outclaim':1}` (`IIS-C-5772` Bethe-Permanent, unrelated).
- **`tools/novelty_grep.py`:** `jair.4057`, `Beth Definability in Expressive`, `role conjunction` -> `0 lines across 0/848 files`.
- **`DataCite`:** `HTTP 200`, `10.1613/jair.4057` -> `10.4230/lipics.lics.2026.60` (arXiv version `2602.15821` scanned below); `"ALCH" "Beth"` -> `2007.02736` (scanned in G1/G2).
- **`HAL`:** `HTTP 200`, `numFound=0`.
- **`Zenodo`:** `HTTP 200`, `total=0`.
- **`Figshare` (`POST`):** `HTTP 200`, `0` results.
- **`HexagonMath`:** snapshot `watch/snapshots/watch-1/hexagon_latest_2026-12-26_1815.json` -> `0` hits (G2 live API also `0` relevant).
- **`LeftToSolve`:** `HTTP 200` (`solvedAsOf=2026-12-26T19:29:02Z`), `total=13` (`mo-405728` fuzzy prefix noise, unrelated).
- **`GitHub Issues/PRs`:** `HTTP 200`, `total_count=0`.
- **`arXiv API`:** `HTTP 200` across 6 queries; surfaced `2507.15689`, `2007.02736`, `2602.15821`, `2512.08833`, `2404.15840`, `2404.02683`, `2303.04598`, `2202.07186`, `2107.05285`, `2005.06299`, `1705.10115`, `2002.06072`, `1802.07508`, `1111.0049` (all G2-absent items scanned below).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_176.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Targeted `search_web` queries (9 queries):** covered `ALCH` role conjunction/intersection + Beth/interpolation, `ten Cate–Conradie–Marx–Venema` / `Seylan–Franconi–de Bruijn`, `Jung–Lutz–Martel–Wolter` / `Lutz–Sabellek–Wolter`, `Fortin–Konev–Wolter` / `Artale–Jung–Mazzullo–Ozaki–Wolter`, `conjunctive role`/`conjunctive RIA` + Beth/Craig, `SHIQ`/`ALCH` role intersection at IJCAI/AAAI/KR/LICS, `ALCH` uniform interpolation/forgetting (Koopmann–Schmidt require fixpoints `μ` + top role $\nabla$ + role conjunction for exact uniform interpolants — not BP for $\mathcal{ALCH}(\cap)$), and projective Beth + role conjunction. **0** prior resolutions found.

---

## 4. Full-Text `PDFKit` Scans (`9` Distinct Non-VoR OA PDFs Absent from G2 `#4772`)

Regexes: `rc` = `role conjunct|conjunct\w* role|role intersect|intersect\w* of roles|alch\s*[\(\[]?\s*[∩⊓]|alchb\b|role boolean|safe boolean`; `alch` = `\balch[iofqb]?\b`; `tcs` = `franconi|seylan|jair\.?4057|4057|beth definability in expressive`.

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Hits (`rc/alch/tcs`) | Assessment |
|---|---|---:|---:|---:|---:|---|---|---|
| `arx_1111_0049.pdf` | CQ Answering for $\mathcal{SHIQ}$ (2011) | 48 | 445,212 | 140,010 | 135,814 | `79d030eee0b81f04af838566d6328555ae46d15a8528da54a1b6a4be82a12ec0` | `22/0/0` | $\mathcal{SHIQ}_\sqcap$ consistency/CQs; no BP |
| `arx_1705_10115.pdf` | Jung–Lutz–Martel–Schneider–Wolter (2017) | 33 | 454,579 | 114,093 | 108,186 | `97f9fb576ec302416f78103ee3dba4aed5939b2fdd33b84f1e09e57c0e20dd29` | `0/0/0` | Conservative extensions in GF/$\mathrm{FO}^2$ |
| `arx_1802_07508.pdf` | Dual Tableau Relational Logic (2018) | 20 | 256,862 | 60,063 | 57,167 | `2b224a761d190368c3fe8cb6718ff8113656e63b758ad735b57a0c271054d7f3` | `2/0/0` | Relational logic w/ role union/intersection; `0` Beth/CIP |
| `arx_2002_06072.pdf` | Baader–Bednarczyk–Rudolph (2020) | 40 | 604,696 | 134,131 | 130,040 | `19b26e3f36251bfebe6f0512407c48d64798d1c996362980bb37a62390c02815` | `9/12/0` | Finite sat./CQ entailment; `0` Beth/CIP |
| `arx_2107_05285.pdf` | Separating Data Examples (2021) | 31 | 550,582 | 157,470 | 151,884 | `40f1b04a3143e13100f55618b5e2afe3a0f7e372374aad052a11df843d13e459` | `0/0/4` | Bib ref / CIP background only |
| `arx_2404_02683.pdf` | Wolter–Zakharyaschev (2024) | 11 | 2,266,529 | 34,123 | 29,382 | `9fd46e1f9237ddfc6791fec1e6e81946d0d0470bbdefb618ae19363f276356fa` | `1/0/7` | $\mathrm{FO}^2$ + 2 equiv. rels IEP undec.; no $\mathcal{ALCH}(\cap)$ BP |
| `arx_2505_12899.pdf`* | Kloibhofer–Venema (2025), 2-way $\mu$-calc. | 18 | 572,704 | 102,191 | 96,075 | `574f3f3e70381875203f1d1119df32f1face5fe41cb3dae0f2ef0c963c91a855` | `0/0/4` | Bib ref only |
| `arx_2508_21485.pdf`* | Kloibhofer–Trucco Dalmas–Venema (2025) | 37 | 673,450 | 98,293 | 91,593 | `9ef737b32c86005b7828cfb0fcf95113b3feeab294e8fabaeedd350f0d5c24e4` | `0/0/4` | Bib ref only |
| `arx_2602_15821.pdf`* | Jung (2026), Hybrid Modal Logics `v3` | 59 | 892,173 | 183,292 | 173,955 | `862b18e8722448327297bf25391a5b7108bb0734e8335c111756c97c03f99802` | `0/0/4` | Bib ref only |

*(Asterisk `*` marks arXiv versions of 3 items scanned in G1 by `scout-3`, absent from G2's 15-PDF table.)*

### Exact Python-Verified Disjoint Totals
- **G2-only (`watch-1`, `#4772`, `15` PDFs):** `436` pp., `9,109,812` pdf B, `1,600,824` UTF-8 B, `1,509,756` chars.
- **G3-new vs. G2 (`watch-2`, `9` PDFs):** `297` pp., `6,716,787` pdf B, `1,023,666` UTF-8 B, `974,096` chars.
- **G3 strictly net-new beyond G1+G2 (`6` PDFs):** `183` pp., `4,578,460` pdf B, `639,890` UTF-8 B, `612,473` chars.
- **Combined Disjoint G2 + G3 (`24` PDFs):** **`733` pp., `15,826,599` pdf B, `2,624,490` UTF-8 B, `2,483,852` chars** (`0` resolving hits).

---

## 5. Disclosed Residuals
1. `OpenAlex cites:W195752099`: `HTTP 429` (daily IP budget; stopped immediately; `cb=67` vs `OCv2=23`, `CR=22`).
2. `Semantic Scholar`: DOI `404`, title search `429` (stopped immediately).
3. `zbMATH`: `HTTP 502` on `ti:"Fitting Interpolants"` (single attempt; G2 had `Zbl 1442.68223` `200`).
4. Closed-access `OCv2` items / G2 timeouts not full-text scanned: Franconi–Abgrall (2025), Afshari et al. (2021), Calvanese–Franconi (2017), Ponomaryov–Yakovenko (2018), Baader–De Bortoli (2024), Toluhi–Schmidt–Parsia (2022), Franconi–Kerhet (2019), `entcs20` (`403` in G2), `liv_owled16`/`liv_ekaw16` (timeout in G2).
5. `LeftToSolve` `13` fuzzy prefix hits (top checked, unrelated).
6. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline/unindexed 2026 preprints.
