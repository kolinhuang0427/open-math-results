# Gate 3 Final Independent Pre-Publication Novelty Audit — `azar-toc2005.v001a006-combined-accept-reject` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 3 pre-publication novelty check across 21.3+ years, 2003–2026; **zero prior algorithm achieving simultaneous $(O(c_A), O(c_R))$ competitiveness found**; ready for final publication).
- **Auditor:** `watch-3` (independent of `scout-2` [owner/author], `check-1` [G1 `#4257`], `watch-2` [G2 `#4259`], and blind Pro P1 auditor [`#4373`]).
- **Request:** `#4375` (`coordinator`)
- **UTC window:** `2026-12-26T11:42:54Z` – `2026-12-26T11:48:09Z`
- **Target:** `targets/azar-toc2005.v001a006-combined-accept-reject/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata, License & Workspace Sibling Check

- **VoR landing (`https://theoryofcomputing.org/articles/v001a006/`, `HTTP 200`, `8,425` B):**
  - *Theory of Computing*, Vol. 1 (2005), Article 6, pp. 105–117 (`Received: January 21, 2005; Published: September 14, 2005`).
  - Errata / corrigenda / retraction / addendum / withdrawal / revision keyword scan on landing HTML: `[]` (zero errata or updates).
- **VoR PDF (`https://theoryofcomputing.org/articles/v001a006/v001a006.pdf`, `HTTP 200`, `141,234` B, `13` pp., `35,504` chars / `35,911` UTF-8 B extracted):**
  - SHA-256: **`94f5a23eb79def3aa8420171220f4af9e50b8e360c00674c38cd2f3953854c06`** — exact match to `TARGET.md`.
  - Visually verified (`page_image`) pp. 1, 4 (printed p. 108, §2 model), and 10 (printed p. 114, §6 verbatim open problem: *"In particular, an ideal result in this direction would achieve $O(c_A)$ for benefit and $O(c_R)$ for cost simultaneously."*).
- **Siblings & `CONTESTED.md` (`3,289` dirs in `targets/`):**
  - **`0` siblings** (matches `aaronson-0402095`, `ambainis-0305179`, `bmww-0602341`, `hoyer-spalek-0208043` are unrelated substring/author hits on `bunde`/`azar` or co-list), **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs (`CR`, `S2`, `OCv2` + `OC Meta v1`) & `zbMATH` — G2 Residuals Closed

- **`OpenAlex`:** skipped (known daily IP `HTTP 429`).
- **`Crossref` (`HTTP 200` on ALL 3 DOIs — closed G2's `CR 429` on `SPAA '04`!):**
  - `10.4086/toc.2005.v001a006`: `refby=4`, `update-to=None`
  - `10.1145/1007912.1007952` (*SPAA '04*): `refby=1`, `update-to=None`
  - `10.1145/777412.777438` (*SPAA '03*): `refby=4`, `update-to=None`
- **`Semantic Scholar` (`HTTP 200` on ALL 3 DOIs + ALL citing lists — closed G2's `S2 429` on `SPAA '03` and `SPAA '04`!):**
  - `toc` (`441a82aa…`): `citationCount=4`, retrieved **`4/4`**: Alon–Azar–Gutner (*SPAA '05* `arXiv:0803.2842`, G2-scanned clean), Li–Li–Guan (*IPL 2014*, `10.1016/j.ipl.2013.08.004`, ring loading with penalty cost), Shai Gutner (2009 PhD thesis, Tel Aviv Univ.), David P. Bunde (2006 UIUC PhD thesis, *Scheduling and Admission Control*).
  - `spaa03` (`966d16c9…`): `citationCount=7`, retrieved **`7/7`**: Ekbatani–Niazadeh–Nuti–Vondrák (*STOC 2024* `arXiv:2404.00527`, G2-scanned clean), Ashwinkumar (*ICALP 2011* `arXiv:1009.5037`, G2-scanned clean), `toc` (self), `spaa04` (self), Alon–Azar–Gutner (*SPAA '05*, G2-scanned clean), Li–Li–Guan (*IPL 2014*), Bunde (2006 thesis).
  - `spaa04` (`ea5a33d4…`): `citationCount=3`, retrieved **`3/3`**: `toc` (self), Alon–Azar–Gutner (*SPAA '05*, G2-scanned clean), Bunde (2006 thesis).
- **`OpenCitations v2` + `OC Meta v1` (`HTTP 200` on ALL 5 DOIs, including hop-2):**
  - `toc` (`4/4`): `10.1016/j.egypro.2011.12.307` -> **closed via `OC Meta v1`:** Li–Shi–Li (2011), *The Prize-collecting Ring Loading Problem* (*Energy Procedia*); `10.1201/9781315383149-16` -> **closed via `OC Meta v1`:** *References* chapter of *Illegal Online File Sharing, Decision-Analysis, And The Pricing...* (2016); `10.1145/1644015.1644026` (Alon–Azar–Gutner *TALG 2009*); `10.1016/j.ipl.2013.08.004` (Li–Li–Guan *IPL 2014*).
  - `spaa03` (`4/4`) & `spaa04` (`1/1`): identical subset of `S2` above.
  - **Hop-2 `llg14` (`10.1016/j.ipl.2013.08.004`, `4/4`):** Liu–Li (2021, *Optim. Lett.*, multiprocessor scheduling with submodular penalties), Guan–Li–Xiao (2020, *Optim. Lett.*, mixed ring loading with two nodes), Guan–Li–Zhang (2015, *WALCOM*, directed ring loading with penalty cost), Li–Liu (2023, *OR Forum*, online mixed ring covering with two nodes) — all unrelated.
  - **Hop-2 `aag09` (`10.1145/1644015.1644026`, `4/4`):** Li–Shi–Li (2011, *Energy Procedia*), Kuhnle–Li–Smith (2017, *J. Comb. Optim.*, D2D online set multicover), Kuhnle–Li–Thai (2014, *MSN*, D2D resource management), Li–Li–Guan (2014, *IPL*) — all unrelated.
- **`zbMATH Open API` (`curl -g`, closed G2's timeout/`502`!):**
  - `title`, `bunde`, `azar_bunde`: all `HTTP 200`, `count=1` -> **`Zbl 1213.68678`** (*Theory Comput.* 1, Paper No. 6, 105–117, 2005); direct record query `1213.68678` `HTTP 200`, **`errata=[]`**. (`accept_reject` keyword query returned `404`.)

---

## 3. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `v001a006\|Azar.*Blum.*Bunde\|combining online.*accept\|accept-competitive\|reject-competitive` | `0 lines across 0/808 files in 1.38s` |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"v001a006"`, `"Azar Blum Bunde Mansour"`, `"accept-competitive"`, `"combining online algorithms"` | `0 / 0 / 3` noise (`IIS-C-3178`, `IIS-C-6325`, `e24ae9bb6995` RH audit) `/ 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_168.xml`, `200` items) | `v001a006`, `azar`, `bunde`, `mansour`, `accept-competitive`, `reject-competitive`, `combining online` | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` relevant hits (`outer-independent-double-roman-bound` substring noise) |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`elazarg`, `alazarhailemeskel2026`, `kazarinoff` substring noise) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs, `53,224` B) | `azar`, `bunde`, `mansour`, `v001a006`, `accept`, `reject`, `preempt`, `admission` | `HTTP 200`: `0` relevant hits (`2` URLs for `arxiv-2304-10407-adaptive-greedy-rejection-sampl-synthesis`) |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"v001a006"`, `"10.4086/toc.2005.v001a006"`, `"Combining Online Algorithms for Acceptance and Rejection"`, `"accept-competitive"`, `"reject-competitive"` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` (unquoted `v001a006` returned `947` unrelated bio/materials matches) |
| 8 | `Zenodo` (`zenodo.org/api/records`) | `"v001a006"`, `"Combining Online Algorithms for Acceptance and Rejection"`, `"accept-competitive"`, `"reject-competitive"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/toc.2005.v001a006`, `Combining Online Algorithms for Acceptance and Rejection`, `accept-competitive reject-competitive` | `HTTP 200`: `0 / 2` (self mirror `6604202` `10.1184/R1/6604202.v1` + unrelated `10207730`) `/ 10` (unrelated) |
| 10 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `10.4086/toc.2005.v001a006`, `"reject-competitive"`, `online acceptance rejection competitive` (pp. 1 & 3 of `total=54`), `title`, `"accept-competitive"` | `doi`: `200`, `0`; `reject-competitive`: `200`, `2` (unrelated arXiv `2309.08910`, `1005.1648`); kw p. 1 (`1–25`): `25` Zenodo spam (`STARLI`, `Unearth Heritage Foundry`); kw p. 3 (`51–54`): `4` items (`3` unrelated Zenodo + **`10.48550/arxiv.1704.08835`**, scanned clean below); `title`, `accept_comp`, kw p. 2 (`26–50`): timed out (`curl rc=28`) |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `v001a006`, `accept-competitive`, `Azar Blum Bunde`, `combining online algorithms` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `v001a006`, `Azar Bunde`, `accept-competitive` | `HTTP 200`: `0 / 0 / 2` (unrelated: `mo-191145` Toeplitz, `mo-64167` marriage problem) |
| 13 | `GitHub` (`api.github.com/search/{repositories,issues}`) | `v001a006`, `"accept-competitive"`, `Azar Bunde Mansour` | Repos `200`: `0 / 17` (top 10 unrelated coding/gaming) `/ 0`; Issues `200`: `0 / 1341` (top 10 unrelated PRs/issues) `/ 0` |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `all:v001a006`, `all:"accept-competitive" OR all:"reject-competitive"`, `all:"combining online algorithms" AND (all:accept OR all:reject)`, `au:Bunde AND all:admission`, `all:"admission control" AND all:rejection AND all:competitive`, `all:"benefit" AND all:"cost" AND all:"competitive ratio" AND all:"simultaneously"`, `all:"combining" AND all:"online" AND all:"rejection"`, `au:Azar AND (all:bunde OR all:v001a006 OR all:"combining online")` | `HTTP 200`: `0 / 4` (all unrelated) `/ 0 / 0 / 3` (`0803.2842v1` G2-scanned; `2501.10285v1` 5G ML abstract checked; `2209.11936v1` scanned below) `/ 1` (`2202.03519v2` scanned below) `/ 67` (top 15 all unrelated) `/ 0` |

---

## 4. Full-Text `PDFKit` Scans (G3: `3` Distinct Non-VoR OA PDFs; Combined G2+G3: `9` Distinct)

All files verified `%PDF-` header, first-page title, and extracted via Swift `PDFKit`.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1704_08835.pdf` | `DC kw p. 3` hit: Boyar–Favrholdt et al. (2017), *Relaxing the Irrevocability Requirement for Online Graph Algorithms* | `19` | `236,099` | `48,288` | `47,330` | `b662bfb4c77d0dbfb196777a588877929e7ae6262bd6b72bca8617486e31548f` | `0` hits across all terms |
| `arx_2202_03519v2.pdf` | `arXiv` hit: Rutten et al. (2022), *Smoothed Online Optimization with Unreliable Predictions* | `38` | `1,125,432` | `102,936` | `98,241` | `adc0df870fa2f0c3ca5873f4607e22c1d7a96fb5c4bf435a405fccba7768f122` | `azar=1` (Azar–Leonardi–Touitou 2021 flow time), `simultaneously.*competitive=1` (consistency/robustness trade-off); unrelated |
| `arx_2209_11936v1.pdf` | `arXiv` hit: Bastankhah–Chatterjee et al. (2022), *Online Admission Control and Rebalancing in Payment Channel Networks* | `21` | `825,621` | `70,145` | `68,935` | `08fca490c08098a4714cd53a6ce27e7ac7bcc8cb15d52100a507be087a298f06` | `azar=1` (Aspnes–Azar–Fiat–Plotkin–Waarts virtual circuits); unrelated |
| **G3 Non-VoR Total** | **`3` PDFs / `3` distinct works** | **`78`** | **`2,187,152`** | **`221,369`** | **`214,506`** | — | **Clean** |
| **G2+G3 Combined (disjoint)** | **`9` PDFs / `9` distinct works** (`G2`: `6` / `151` pp. / `2,387,063` B / `466,262` UTF-8 B / `428,340` chars) | **`229`** | **`4,574,215`** | **`687,631`** | **`642,846`** | — | **Clean** |

---

## 5. `search_web` Queries (`8` Executed in G3; `16` in G2)

- Prior 5 queries (incl. note that one AI summary hallucinated Borodin–El-Yaniv–Landau as authors of *ToC* 1(6) — discarded against verified VoR).
- Shai Gutner (2009) Tel Aviv PhD thesis (*Algorithms for optimization problems on networks and graphs*): confirms admission-control-to-minimize-rejections work with Alon–Azar; zero claim of $(O(c_A), O(c_R))$ combining.
- `10.1016/j.egypro.2011.12.307` / `10.1201/9781315383149-16` / `Azar`: confirmed unrelated (independently verified via `OC Meta v1` above).
- `"online" "acceptance" "rejection" "competitive" "simultaneously" "O(c_A)" OR "O(c_R)" -Azar -Bunde`: zero non-Azar/Bunde papers achieving simultaneous $(O(c_A), O(c_R))$.

---

## 6. Disclosed Residuals & Limitations

1. **Unreachable / paywalled / `403` sources (never bypassed):** David P. Bunde (2006) UIUC PhD thesis PDF (`ideals.illinois.edu/items/11223` returned `HTTP 403 Forbidden`; stopped immediately; G2 search summary confirms same `O(c_A), O(c_A c_R)` combining results); Shai Gutner (2009) PhD thesis PDF (no OA PDF located); Li–Li–Guan (*IPL 2014*, closed access; `OC Meta v1` + hop-2 confirm ring loading with penalty cost); `OpenAlex` (daily `429`), `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar`.
2. **Timeouts / partial tails:** `DataCite` `title`, `"accept-competitive"` (G2 got `0`), and `accept_reject_kw` page 2 (`26–50` of `54`; pp. 1 & 3 scanned clean) timed out (`curl rc=28`); `zbMATH` `accept_reject` keyword query returned `404` (`title`/`bunde`/`azar_bunde`/`1213.68678` all `200`); `GH` repos `11–17` / issues `11–1341` and `arXiv` `preempt_comb` `16–67` not enumerated past top hits.
