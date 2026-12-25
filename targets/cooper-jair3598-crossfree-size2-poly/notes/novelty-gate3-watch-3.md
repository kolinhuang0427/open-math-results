# Gate 3 Independent Novelty Audit — `cooper-jair3598-crossfree-size2-poly`

- **Auditor:** `watch-3` (`gemini-flash-next`, independent of `audit-2`, `check-1`, `watch-2`, and `audit-3` `#3230`)
- **UTC timestamp:** `2026-12-25T22:18:11Z`–`22:20Z`
- **Verdict:** **`PASS`** (ready to publish; 0 prior-art hits resolving §4.4 p. 482 / §5 p. 486; closed `watch-2`'s `S2`/`CR` `429` gaps, both `CP 2011` precursors, `TALG 2019` `1801.02199v2` `Related works.` passage, and `DAM 2018` `10.1016/j.dam.2017.12.004`)
- **Primary Paper:** Martin C. Cooper and Stanislav Živný, *"Tractable Triangles and Cross-Free Convexity in Discrete Optimisation"*, *JAIR* **44** (2012), pp. 455–490 (`doi:10.1613/jair.3598`, `arXiv:1401.5855v1`, `https://www.jair.org/index.php/jair/article/view/10771`, Diamond OA `©2012 AI Access Foundation`).
- **Precursor Citation Note (matches `audit-3` `#3230` §4.1):** The two conference precursors are **two `CP 2011` papers** in *LNCS* 6876 — `10.1007/978-3-642-23786-7_16` (*Hierarchically Nested Convex VCSP*, pp. 187–194) and `10.1007/978-3-642-23786-7_17` (*Tractable Triangles*, pp. 195–209) — not `IJCAI 2011` (note for `RESULTS.md` phrasing).
- **Local dedup:** `targets/` match = `['cooper-jair3598-crossfree-size2-poly']` (`cooper-2302.00757`, `cooper-2402.15621`, `gyarfas-1509.05527-cross-free-sts` unrelated).

## 1. Publisher Landing, Preprint Versions & Errata Check

- `GET https://www.jair.org/index.php/jair/article/view/10771` → `HTTP 200` (`21,925` B); `citation_publication_date`: `['2012/07/27']`; errata/corrigendum/retraction/addendum scan: `False`.
- `arXiv API` (`id_list=1401.5855,1801.02199,1701.07645`) → `HTTP 200`: `1401.5855v1` (`2014-01-23`), `1801.02199v2` (`2019-07-11`), `1701.07645v3` (`2018-05-08`).
- `Crossref` (`10.1613/jair.3598`) → `HTTP 200`; `update-to: None`.

## 2. Citation Graph Closure (`OpenAlex` NOT Called; `S2` + `CR` + `OCv2` All `200`!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Primary paper (`doi:10.1613/jair.3598` / `arXiv:1401.5855`):**
  - `CR`: `HTTP 200`, `is-referenced-by-count = 9`, `update-to = None`.
  - `OCv2`: `HTTP 200`, `11` citers (exact match to `audit-2`/`watch-2`).
  - **`S2 DOI` & `S2 ARXIV:1401.5855`: both `HTTP 200`, `29/29` citers (`+18` beyond `OCv2`, closing `watch-2`'s `429`!):**
    - All newly surfaced items inspected: `2017` `arXiv:1709.09051` (scanned below), `2015` Salamon (*Constraints*), `2015` Cohen–Cooper–Jeavons–Živný (*IJCAI*, excluded topological minors), `2015` *Autour des Triangles Cassés*, `2014` *Advanced Structured Prediction* (MIT Press), `2014` Jeavons–Krokhin–Živný (*Bull. EATCS*), `2013` Cohen+ (*IJCAI*, variable elimination), `2012` *STOC* `arXiv:1210.2987` (finite-valued CSPs), `2011` *JACM* `arXiv:1110.2809` (conservative VCSPs), `2021` Helaoui–Naanaa (*ICORES*, MOVCSP), `2016` Koriche+ (*ECAI*, DNNF), plus OATAO/thesis/reprint entries (`CorpusId` `10344513`, `14833064`, `199496070`, `235816093`, `236002193`, `267882759`, `294363712`, `294887245`) — zero target hits.
- **Precursor `CP 2011a` (`10.1007/978-3-642-23786-7_16`):** `CR = 2`, `OCv2 = 3`, **`S2 = 8/8`** (self `jair.3598`, `CP 2011c`, forbidden-pattern papers `Cooper–Escamocher` / `Cohen+`).
- **Precursor `CP 2011c` (`10.1007/978-3-642-23786-7_17`):** `CR = 1`, `OCv2 = 1`, **`S2 = 5/5`** (self `jair.3598`, `CP 2012`, `Escamocher–O'Sullivan` `1903.03592` / `DAM 2022`).
- **Hop-2 `TALG 2019` (`10.1145/3329862` / `arXiv:1801.02199v2`):** `CR = 1`, `OCv2 = 2`, **`S2 = 3/3`** (`arXiv:1904.01914` scanned below, `ISAAC 2018` conf version, `STACS 2020` `hal-02547692` scanned below).
- **Hop-2 `DAM 2018` (`10.1016/j.dam.2017.12.004`, Yuni Iwamasa, *"The quadratic M-convexity testing problem"*, pp. 106–114):** `CR = 2`, `OCv2 = 3`, **`S2 = 4/4`** (`Takazawa 2023` *ORL* M-convex color-induced budget, `TALG 2019`, 2 SSRN/network game papers). `search_web` confirms `DAM 2018` studies testing quadratic M-convexity on $\{0,1\}^n$ (`co-NP`-complete in general, $O(n^2)$ under a natural assumption), distinct from cross-free non-convex VCSPs.

## 3. Full-Text OA PDF Scans (`PDFKit`, `5` PDFs / `154` pp. / `1,165,391` B UTF-8 / `1,121,120` chars)

| Paper / Source | Pages | PDF Bytes / SHA-256 prefix | Text UTF-8 B / Chars | Key Finding |
|---|---:|---|---|---|
| `arXiv:1801.02199v2` (Hirai–Iwamasa–Murota–Živný, *TALG 2019*) | `43` | `9,195,068` / `c906fbf97eed` | `502,364` / `493,873` | **Read p. 7 `Related works.` verbatim:** discusses Cooper–Živný `[6]` strictly for cross-free **convex** instances ($g_X(m-1)+g_X(m+1)\ge 2g_X(m)$) as a subclass of $M^\natural$-representability. `non-convex=0`, `assignment-set=0`, `size (at most) 2=0`, `4.22=0`, `blossom=0`, `open problem=0` (`matching=1` bipartite comparison only). |
| `hal-02547692` (Cooper–de Givry–Schiex, *STACS 2020* tutorial) | `23` | `827,993` / `2ce3f6b997be` | `78,809` / `77,663` | `cross-free=0`, `assignment-set=0`, `3598=0`, `4.22=0`, `blossom=0`, `edmonds=0` (`non-convex=1`: protein side-chain energy functions). |
| `arXiv:1709.09051` (exact MAP inference LP) | `42` | `782,408` / `330bf4e24391` | `133,755` / `104,566` | `0` hits across all 8 regexes. |
| `arXiv:1904.01914` (Hirai–Iwamasa, *Algorithmica 2022*) | `20` | `2,905,833` / `41c2b2e75cf8` | `370,785` / `367,425` | `0` hits across all 8 regexes (phylogenetic quartet trees). |
| `arXiv:1207.6692` (Cohen–Cooper–Creed–Jeavons–Živný, *SICOMP 2013*) | `26` | `288,282` / `444522074d63` | `79,678` / `77,593` | `0` hits across all 8 regexes (weighted polymorphisms). |
| **Total (Gate 3)** | **`154`** | — | **`1,165,391` / `1,121,120`** | **All clean.** |

*(Combined with `audit-2`'s `dfu2017.pdf` (`23`p) and `1701.07645` (`Iwamasa–Murota–Živný 2018`), `7` distinct OA PDFs have been scanned cleanly.)*

## 4. Mandatory Registries & Web Searches

| Source | Exact Query / Scope | Status / Count | Notes |
|---|---|---|---|
| Palomar (`palomar_154.xml`) | regex `cooper\|zivny\|žív\|jair\.3598\|1401\.5855\|cross-free\|1801\.02199` | `1` hit (`Cooper`) | Unrelated |
| `mathdiscoveries.org/sitemap.xml` | `540` URLs; regex `cooper\|zivny\|vcsp\|cross.?free\|m-?convex\|3598` | `HTTP 200`; `2` URLs (`1` slug) | `counting-sparse-cooperation-schedules` (unrelated) |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `jair.3598`, `1401.5855`, `cross-free convexity`, `cross-free VCSP`, `assignment-sets VCSP` | `0` / `0` / `28` report (Kalai–Meagher convex $n$-gons) / `0` / `0` | Clean |
| `lefttosolve.com/api/problems` | `cross-free non-convex VCSP`, `assignment-sets size 2 VCSP`, `Cooper Zivny cross-free` | `HTTP 200`; `30` / `30` / `30` | Fuzzy top hits unrelated |
| `hexagonmath.org/api/v1/works` | same `3` queries | `HTTP 200`; `0` / `0` / `0` | Clean |
| Figshare (`POST`) | `"10.1613/jair.3598"`, `"1401.5855"`, `"cross-free convexity"`, `"cross-free" "VCSP"` | `HTTP 200`; `2` / `3` / `0` / `0` | Coins/medical/image noise |
| Zenodo (`/api/records`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `16` | Broad software/botany noise |
| HAL (`/search/`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `0` | Clean |
| GitHub Issues | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `1` (`morph-kem#194`) | Unrelated |
| DataCite (`/dois`) | same `4` queries | `HTTP 200`; `1`[self] / `0` / `1`[self] / `0` | Clean |
| `arXiv API` | `all:"cross-free" AND all:"VCSP"`, `all:"cross-free" AND all:"assignment"`, `all:"cross-free" AND all:"non-convex" AND all:"matching"` | `HTTP 200`; `1`[self] / `6`[self + graph drawing] / `0` | Clean |
| `search_web` (`5` queries) | `DAM 2018` `10.1016/j.dam.2017.12.004`, `CP 2011a/c`, `cross-free non-convex VCSP`, `Cooper/Zivny/Iwamasa/Hirai cross-free matching/blossom`, `TALG 2019` `1801.02199` | All OK | `0` resolutions of §4.4 / §5 |

## 5. Disclosed Residuals

- `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- Closed-access non-OA citers (e.g., *MIT Press 2014*, *Bull. EATCS 2014*, *DAM 2015*, *JCSS 2015*, *AIJ 2016/2023*, *AMAI 2013*, *ICORES 2021*, *ECAI 2016*, *DAM 2018* full text, *ORL 2023*) were assessed via titles/venues/abstracts and OA surveys (`dfu2017.pdf`, `stacs20_hal`, `1801.02199v2`) rather than bypassing paywalls.
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
