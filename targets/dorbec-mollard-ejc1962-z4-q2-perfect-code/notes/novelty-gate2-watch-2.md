# Gate 2 Novelty Check — `dorbec-mollard-ejc1962-z4-q2-perfect-code`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T02:32:50Z` – `2026-12-26T02:34:17Z` (hop-2 & OA PDF follow-up completed `2026-12-26T02:35:17Z`; exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit ruling out or constructing a perfect code on $\mathbb{Z}^4 \square Q_2$ or $\mathbb{Z}^3 \square Q_4$, nor ruling out `(1, 4)`-codes in $\mathbb{Z}^4$; recovered `OCv2 200` [`4/4`] and `S2 200` [`15/15` + hop-2 `8/8` on `DGHM 2009`], checked `formal-math-studies` `148`-study catalog [`0` hits], and full `PDFKit`-scanned `8` OA PDFs totaling `287` pp. / `569,459` chars / `593,346` B UTF-8 clean)
- **Target:** Paul Dorbec and Michel Mollard, *Perfect codes in Cartesian products of 2-paths and infinite paths*, *Electron. J. Combin.* **12** (2005), `#R65`, Section 6, pp. 8–9, Table 1 (`doi:10.37236/1962`, `zbl:1081.05091`), `outcome: proved`.

## 1. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`)

- **`combinatorics.org` VoR (`v12i1r65`):** timed out (`ERR(28)`, `20s`).
- **`zbMATH Open API` (`curl -sS --max-time 15`, standard TLS):**
  - `/v1/document/2248137` (`Zbl 1081.05091`): `200`, `refs=0`.
  - `ti:Perfect codes in Cartesian products of 2-paths`: `200`, `1/1` (`Zbl 1081.05091`).
  - `perfect codes Z^4 Q_2`: `200`, `10/10` (unrelated general coding papers).
  - `au:Dorbec perfect codes`, `au:Mollard perfect codes`, `re:1081.05091`: `404` (retry syntax at G3 if desired).
- **`OpenCitations v2` (`doi:10.37236/1962`):** **`200`, `4/4`** (closed `scout-1` `404`): `10.1016/j.ejc.2010.11.007` (Mollard 2011, scanned below), `10.1007/978-3-642-13797-6_17` (Tamm 2010), `10.1016/j.endm.2009.07.079` (Dorbec–Gravier–Honkala–Mollard ENDM 2009), `10.1007/s10623-009-9277-z` (Dorbec–Gravier–Honkala–Mollard DCC 2009).
- **`Semantic Scholar` (`DOI:10.37236/1962`):** **`200`, `citationCount=15`, `15/15` fetched** (closed `scout-1` `429`) — incl. Zhao–Wang–Mollard 2022 (`10.37236/10210`), Kim–Park–Cho 2019, Fuentes–Dejter–Aroca 2018, Dejter–Fuentes–Aroca 2017 (`arXiv:1706.08165`), Mollard 2011, Tamm 2010, DGHM 2009 (ENDM & DCC), Dorbec 2007 PhD thesis.
- **Hop-2 `Semantic Scholar` (`DOI:10.1007/s10623-009-9277-z`, DGHM 2009 *Weighted codes in Lee metrics*):** **`200`, `citationCount=8`, `8/8` fetched** — surfaced `arXiv:2610.41716` (Mogilnykh 2026, *CRCs in 4D lattice graphs*), `arXiv:2505.09893` (*On null CRCs in Manhattan metric*), `arXiv:1211.5326` (Gravier–Vajda 2012/2017), `10.1016/j.dam.2016.09.024` (Sierpiński survey), `10.1016/j.dam.2012.03.032` (`(a,b)`-codes in $\mathbb{Z}/n\mathbb{Z}$), `10.46298/dmtcs.508` (Sierpiński covering codes).
- **`Crossref`:** `429` (stopped cleanly; `scout-1` got `4/4`).

## 2. OA Full-Text `PDFKit` Scans (`8` PDFs / `287` pp. / `569,459` chars / `593,346` B UTF-8 clean)

All temporary dirs (`/tmp/dm_g2`, `/tmp/dm_g2_w`, `/tmp/dm_g2_c`, `/tmp/dm_g2_hop2`, `/tmp/dm_g2_m`) deleted immediately after scanning.

| Document | Source | Size (B) | Pages | Chars / UTF-8 B | Key Finding |
|---|---|---:|---:|---:|---|
| **Dorbec (2007)**, PhD thesis *Empilements et recouvrements en théorie des graphes* | `https://theses.hal.science/tel-00181722/document` (`200`) | `1,173,489` | `120` | `238,428` / `251,450` | **Table 2.1 (p. 31) leaves `(4,2)` & `(3,4)` blank**; Prop. 2.1.13 covers `(1,4)`-codes only in $\mathbb{Z}^2, \mathbb{Z}^3$; Sec. 2.2.2 (pp. 32–42) Thms. 2.2.5/2.2.7 rule out only `(i, 2d)` & `(j, 2d-1)` |
| **Mollard (2011)**, *On perfect codes in Cartesian product of graphs* (`10.1016/j.ejc.2010.11.007`) | `https://hal.science/hal-00535682/document` (`200`) | `225,703` | `10` | `22,953` / `23,658` | Positive doubling constructions for odd $k$ (`2^k-1`); zero nonexistence for `(4,2)` / `(3,4)` |
| **Dejter–Fuentes–Aroca (2017)**, *There is but one PDS in $\mathbb{Z}^3$ inducing just square components* | `https://arxiv.org/pdf/1706.08165` (`200`) | `1,100,864` | `22` | `23,997` / `25,098` | PDS inducing `Q_2` inside $\Lambda_3$ ($\mathbb{Z}^3$), unrelated to $\mathbb{Z}^4 \square Q_2$ |
| **arXiv:2310.01793v2**, *On regular sets in Cayley graphs* | `https://arxiv.org/pdf/2310.01793` (`200`) | `321,814` | `27` | `68,956` / `71,952` | Subgroup regular sets in $Q_{4n}$ / finite groups, unrelated |
| **Zhao–Wang–Mollard (2022)**, *Perfect Domination Ratios of Archimedean Lattices* (`10.37236/10210`) | `v29i3p60/pdf` (`200`) | `485,918` | `44` | `77,772` / `79,674` | `1` citation ref to Dorbec–Mollard (2005) only |
| **Mogilnykh (2026)**, *Completely Regular Codes in Four-Dimensional Lattice Graphs* | `https://arxiv.org/pdf/2610.41716` (`200`) | `171,178` | `19` | `38,029` / `39,428` | Enumerates CRCs in $G_q^4$ ($q \le 7$); **`0` hits** on `[1, 7; 4, 4]` / `b_0=7` (`1,4` hits are `[4,1;1,4]` etc. only) |
| **arXiv:2505.09893**, *On null completely regular codes in Manhattan metric* | `https://arxiv.org/pdf/2505.09893` (`200`) | `614,225` | `23` | `48,111` / `49,354` | Cites DGHM 2009 Thm. 2 for $1$-null (`a=0`) CRCs ($c_1=4,5$), unrelated to `(1,4)` |
| **Gravier–Vajda (2012/2017)**, *Constant 2-Labellings...* | `https://arxiv.org/pdf/1211.5326` (`200`) | `338,798` | `22` | `51,213` / `52,732` | Cites DGHM 2009 Thm. 4 for `(1,2,1)`-codes, unrelated to `(1,4)` in $\mathbb{Z}^4$ |

## 3. Mandatory Registries & Local Dedup

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `10\.37236/1962\|1081\.05091\|v12i1r65\|Dorbec.{0,20}Mollard\|perfect.{0,10}codes?.{0,20}2-paths` | `0` lines across `0/763` files (`0.81s`) |
| `tools/isitsolved_watch.py query --no-fail` | `10.37236/1962`, `1081.05091`, `Dorbec`, `Mollard` | `0 / 0 / 1 (IIS-C-1268 cubic domination, unrelated) / 0` |
| `Palomar` (`palomar_159.xml`) | `10\.37236/1962\|1081\.05091\|dorbec\|mollard\|2-paths` | `428,684` B, `0` hits |
| `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`) | `dorbec\|mollard\|10\.37236/1962\|1081\.05091\|2-path\|perfect.?code` | `512,187` B (`148` studies), `0` hits |
| `arXiv API` | `all:Dorbec AND all:Mollard`, `all:"perfect codes" AND all:"2-paths"`, `all:"perfect codes" AND all:"infinite paths"`, `all:"perfect codes" AND all:"Cartesian product" AND all:hypercube` | All `200`, `0 / 0 / 0 / 1 (2310.01793v2, scanned above)` |
| `DataCite` (`curl -gsS`) | `"10.37236/1962"`, `Dorbec AND Mollard AND perfect` | Retry returned `200` (`total=None` -> empty) / `200` (`0`) |
| `Zenodo` (`curl -sSL`) | `"10.37236/1962"`, `Dorbec AND Mollard AND "perfect codes"` | All `200`, `0 / 0` |
| `Figshare` (`POST`) | `10.37236/1962`, `Dorbec Mollard perfect codes` | All `200`, `10` (unrelated biomedical/ML noise) / `0` |
| `HAL API` | `Dorbec Mollard "perfect codes"`, `"perfect codes" "Cartesian products" "2-paths"`, `halId_s:tel-00181722`, `Mollard "On perfect codes in Cartesian product"`, `"Weighted codes in Lee metric"` | All `200`: `hal-00412652` (self, no file), `tel-00181722` (scanned), `hal-00535682` (scanned), `hal-00414508` (no file) |
| `LeftToSolve` | `?q=perfect code Cartesian`, `?q=Dorbec` | All `200`, `2004` (broad noise; top 5 Graham/Vizing/odd perfect numbers) / `0` |
| `HexagonMath` (`/api/v1/works`, `"works"` key) | `?q=perfect code`, `?q=Dorbec` | All `200`, `1` (product-free sets, unrelated) / `0` |
| `mathdiscoveries.org/sitemap.xml` | `dorbec\|mollard\|1962\|2-path\|perfect.?code` | `200` (`53,005` B), `0` hits |
| `GitHub Issues` | `10.37236/1962`, `Dorbec Mollard perfect`, `"perfect code" "Z^4" "Q_2"` | All `200`, `1/1` (`trureturing#23014`, OEIS A185766, unrelated) / `0` / `9/9` (all unrelated: `trureturing-books`, `TauCetiReviewSite`, `atlas-lean`, `Deep-Learning-FastAI`, `uor-r4`) |

## 4. Web Searches (`18` queries)

Covered `10.37236/1962`, Dorbec–Mollard Table 1 / $\mathbb{Z}^4 \square Q_2$ / $\mathbb{Z}^3 \square Q_4$ / $\mathbb{Z}^5$ period-4, efficient/perfect dominating sets, Mollard 2011, Dorbec 2007 thesis, mixed-alphabet Lee codes, Golomb–Welch, **`(1,4)`-codes in $\mathbb{Z}^4$**, Dorbec–Gravier–Honkala–Mollard (2009) `10.1007/s10623-009-9277-z`, and weighted perfect coverings. Zero prior-art hit found.

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` ~`04:40Z`); **`Crossref` `429`** (`scout-1` got `4/4`); `combinatorics.org` `v12i1r65` timed out (`20s`).
2. **Unread paywalled / non-OA full texts:** `Dorbec–Gravier–Honkala–Mollard (2009)` (`10.1007/s10623-009-9277-z` & `ENDM 2009`, `hal-00414508` no file; draft Sec. 2.2 in Dorbec 2007 thesis scanned above!), `Tamm (2010)` (`10.1007/978-3-642-13797-6_17`), `Kim–Park–Cho (2019)` (`10.1007/s10623-019-00624-x`), `Gravier–Lamontagne–Špacapan (2013)` (`10.1016/j.dam.2012.03.032`).
3. **Skipped / gated indices:** `DBLP` (`202` Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar; `zbMATH` `404` on `au:Dorbec perfect codes` / `au:Mollard perfect codes` / `re:1081.05091`; broad `LTS` tail (`2004`).
4. `watch-2` is **excluded from Gate 3** on this target.
