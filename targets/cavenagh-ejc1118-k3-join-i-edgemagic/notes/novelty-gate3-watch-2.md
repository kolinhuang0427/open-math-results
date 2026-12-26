# Novelty Gate 3 Audit — `cavenagh-ejc1118-k3-join-i-edgemagic` (`watch-2`)

- **Verdict:** **CLEAR** (independent pre-report Gate 3 novelty audit across 20.1 years, 2006–2026; **zero prior refutation, construction, or duplicate/sibling found for whether $K_3 + \mathcal{I}$ admits an edge-magic $\mathbb{Z}$-labelling**).
- **Auditor:** `watch-2` (independent of `scout-1`, `check-1` [G1 `#3902`], `watch-1` [G2 `#3909`, excluded], and `audit-4` [blind Pro audit P1 `#3926`]).
- **UTC window:** `2026-12-26T05:59:15Z` – `2026-12-26T06:02:35Z`
- **Target:** `targets/cavenagh-ejc1118-k3-join-i-edgemagic/` (`status: candidate`, `outcome: disproved`, `owner: scout-1`).
- **Primary source & VoR verification:**
  - Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, *"Edge-magic group labellings of countable graphs"*, *The Electronic Journal of Combinatorics* **13** (2006), `#R92`, `19` pp. (Submitted: May 18, 2006; Accepted: Sep 22, 2006; Published: Oct 27, 2006; MSC `05C78`; `doi:10.37236/1118`, `zbl:1111.05085`, `eudml:127272`, `emis:5328`).
  - VoR landing `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r92`: `HTTP 200`, `18,562` B, errata/corrigenda/retraction hits `[]`.
  - VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r92/pdf`: `HTTP 200`, `195,841` B, `19` pp., SHA-256 **`1e334cdb8e5cfb7600cbe20ab9d636410626156f233e1800d3e3241497ba427b`** (exact match with `TARGET.md` and `AUDIT.md`). `PDFKit` extract: `42,641` UTF-8 B, `40,612` chars.
  - Verbatim open problem (§5, p. 18) confirmed: *"We conclude with the following open problem: Does there exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$? Note that by Corollary 45 there is no such labelling in which the vertices of $K_3$ are labelled with consecutive integers."*
  - Diamond-OA journal paper with zero later paywalled journal extension.
- **Sibling & `CONTESTED.md` check:**
  - Scanned all `targets/*/TARGET.md` and `targets/*/CONTESTED.md` (excluding target itself) for `10.37236/1118|v13i1r92|1111.05085|eudml:127272|emis:5328|cavenagh|combe.*nelson|edge-magic.*countable|edge-magic.*infinite`: **`0` siblings, `0` `CONTESTED.md` hits**.

## 1. Citation Graph (`S2`, `OCv2`, `CrossRef`), `zbMATH Open API` & `search_web`

- **`OpenAlex`:** skipped (at daily `HTTP 429`).
- **`Semantic Scholar`:** `10.37236/1118` returned `HTTP 200`, **`7/7` citers** (independently matching G2: Cichacz–Froncek–Sugeng `10.1007/s10114-016-4646-9` / `arXiv:1309.7454` [2 entries], *Graceful labeling for mushroom trees* `10.1007/s00010-014-0259-5` [2 case-variant DOI entries], Anholcer–Cichacz `10.1016/j.ejc.2016.02.002` / `arXiv:1205.2572`, Anholcer–Cichacz–Milanič `10.1007/s10878-013-9628-6` / `arXiv:1205.2569`, and Gallian `#DS6` `10.37236/11668`). Next call (`DOI:10.1007/s10878-013-9628-6`) returned `HTTP 429` — stopped immediately without retrying.
- **`OpenCitations v2` (`HTTP 200`):**
  - Hop-1 `10.37236/1118`: `4` citers (`s10114-016-4646-9`, `j.endm.2015.05.007`, `j.ejc.2016.02.002`, `s00010-014-0259-5`).
  - **Hop-2 (closing G2's unexpanded hop-2 citers):** `10.1007/s10878-013-9628-6` (`8`), `10.1007/s10114-016-4646-9` (`3`), `10.1016/j.ejc.2016.02.002` (`2`), `10.1016/j.endm.2015.05.007` (`1`), `10.1007/s00010-014-0259-5` (`1`). **All `13/13` unique hop-2 DOIs resolved via `OCv2` Meta v1 (`HTTP 200`, 2014–2026):**
    - `10.1016/j.dam.2025.08.055` (2026-01, *On The Construction Of Xor-Magic Graphs*), `10.1016/j.disc.2025.114548` (2025-09, *Group Irregularity Strength Of Disconnected Graphs*), `10.1016/j.disc.2023.113407` (2023-08, *Characterize Group Distance Magic Labeling Of Cartesian Product Of Two Cycles*), `10.1016/j.disc.2021.112625` (2021-12, *Group Distance Magic And Antimagic Hypercubes*), `10.1002/jgt.22782` (2021-12, *Realization Of Digraphs In Abelian Groups*), `10.1007/s10559-020-00287-w` (2020-09, *Group Labeling Of Some Graphs*), `10.1016/j.amc.2019.01.007` (2019-06), `10.1007/s00010-019-00649-6` (2019-05), `10.1016/j.amc.2018.09.056` (2019-02), `10.37236/27` (2018-12), `10.1515/math-2018-0017` (2018), `10.1007/s00373-017-1782-7` (2017-05), `10.7151/dmgt.1756` (2014). All finite graph labeling / coloring topics — **0 countable/infinite edge-magic $\mathbb{Z}$-labelling hits**.
- **`CrossRef`:** returned `HTTP 429` on `10.37236/1118` — stopped immediately without retrying.
- **`zbMATH Open API` (`curl`):**
  - `1061.05082` (Beardon 2004): `HTTP 200` (scanned in §3).
  - `edge-magic+infinite+graph`: `HTTP 200`, **`11/11`** (`1061.05082` Beardon 2004, `1097.05034` Combe–Nelson 2006, `1111.05085` Cavenagh–Combe–Nelson 2006, plus 8 finite/face-magic/tree papers through 2023).
  - `magic+labelling+infinite+graph`: `HTTP 200`, **`20/20`** (same 3 countable edge-magic papers + `1072.05572` Singhi–Vijayakumar–Usha Devi 2002 set-magic + 16 finite/distance-magic/vertex-magic/supermagic papers through 2025 Fronček `1570.05119`).
  - Transient errors/timeouts: `1111.05085`, `1097.05034`, `au:Combe+edge-magic` (`HTTP 0` timeout), `au:Cavenagh+magic`/`au:Beardon+magic` (`HTTP 404`), `au:Nelson+magic+graphs`/`edge-magic+countable` (`HTTP 502`).
- **`search_web` (7 queries):** Checked Cavenagh–Combe–Nelson, Combe–Nelson 2006 (*AJC* 35), Beardon 2004 (*AJC* 30), Gallian `#DS6`, Cichacz–Fronček–Sugeng (*Acta Math. Sin.* 2016), Ichishima/Muntaner-Batle/López/Marr/Wallis, and 2007–2026 infinite/countable edge-magic papers in *AJC*/*Discrete Math.* — **zero hits solving $K_3 + \mathcal{I}$**.

## 2. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | tight: `10\.37236/1118\|v13i1r92\|1111\.05085\|cavenagh\|edge[- ]magic.*(countable\|infinite\|Z-lab\|K_?3)\|combe.*nelson` | `rc=0`: `trureturing#46163` (Burgess–Cavenagh–Danziger–Pike Q7.4, unrelated) + `gh-discovery` finite SEM graphs ($5 \le p \le 10$, unrelated). *(Broad regex hit unrelated JSON lines and was re-run tightly.)* |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `10.37236/1118`, `cavenagh`, `edge-magic`, `K_3 + I`, `Gallian`, `Combe` | Live `HTTP 200`: `Gallian` = `3` dice outclaims; `Combe` = substring noise (`combinatorial`); `K_3 + I` = unrelated token hits; `10.37236/1118` / `cavenagh` / `edge-magic` confirmed no match (`counts` in `steps/8337/output.txt`, unrelated items). |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_162.xml`, `428,684` B) | target regex + `edge[- ]magic` | `0` hits |
| 4 | `mathdiscoveries.org/sitemap.xml` | `cavenagh\|combe\|edge[-_]?magic\|v13i1r92\|1118\|gallian` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.37236/1118"`, `"edge-magic" "countable"`, `"edge-magic" "infinite"`, `"Cavenagh" "edge-magic"`, `"edge-magic" "group labelling"` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.37236/1118"`, `"edge-magic" "Z-labelling"`, `"edge-magic" "K3 + I"`, `"Cavenagh" "Combe" "Nelson"`, `"magic labellings of infinite graphs"` | `HTTP 200`: `0 / 14 / 15 / 26467 / 0` (top 5 on broad queries = finite SEM/voltage/spider graphs + Cavenagh Bridge/unrelated noise) |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.37236/1118`, `edge-magic countable`, `edge-magic infinite graph`, `Cavenagh Combe Nelson` | `HTTP 200`: `5` (medical/volcanic numeric noise) / `0 / 0 / 0` |
| 8 | `DataCite` (`api.datacite.org/dois`) | `10.37236/1118`, `"edge-magic" "countable"`, `"edge-magic" "infinite"`, `"Cavenagh" "edge-magic"` | `HTTP 500` / `HTTP 0` / `HTTP 0` / `HTTP 0` (transient outage; G2 had `HTTP 200`, `0 / 0 / 0`) — disclosed residual |
| 9 | `hexagonmath.org/api/v1/works` | `10.37236/1118`, `cavenagh`, `edge-magic`, `magic labelling infinite`, `Combe Nelson` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `10.37236/1118` (`100/2057`), `edge-magic` (`6/6`), `Cavenagh` (`1/1`), `Combe` (`1/1`), `magic labelling` (`100/107`) | `HTTP 200`: filtered hits = `Erdos1068`, `arxiv-2212.05329` (finite unicyclic SEM), `mo-419671` (rayless trees wqo) — all unrelated |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"edge-magic" AND all:"countable"`, `all:"edge-magic" AND all:"infinite"`, `all:"magic labelling" AND all:"infinite"`, `all:"Cavenagh" AND all:"magic"`, `all:"Combe" AND all:"Nelson" AND all:"magic"`, `all:"group labelling" AND all:"countable"` | `HTTP 200` on all `6` queries: `0 / 0 / 3` (`2401.00807v2`, `1712.02676v2`, `2507.11226v1` — all finite distance-magic) `/ 0 / 0 / 0` |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.37236/1118"`, `"edge-magic" "K_3"`, `"edge-magic" infinite`, `"edge-magic" "countable"` | `HTTP 200`: `0 / 0 / 388` (software noise) `/ 9` (same software/audit noise checked in G2) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `cavenagh\|combe\|edge[- ]magic\|1118\|countable graph` | `0` hits |

## 3. Full-Text OA PDF Scans (`PDFKit` + Visual Inspection, Python-Verified Sums)

| File | Source / SHA-256 (first 16) | PDF B | Pages | UTF-8 B | Chars | Disposition |
|---|---|---:|---:|---:|---:|---|
| `gallian_ds6.pdf` | Gallian `#DS6`, **29th ed., Nov 6, 2026** (`b6e03a8e1d618d5c...`, full `b6e03a8e1d618d5c5679a36868b1bd8f65e854e8ffe33dc86bade98f97f20471`) | 3,937,293 | 859 | 2,491,068 | 2,461,959 | **Clear** — pp. 166–167 cite only Beardon `[600]` and Cavenagh–Combe–Nelson `[762]` (main theorem only); `K_3+` hits = only `K3 + Kn`, `K3 + Km`; `0` hits for $K_3 + \mathcal{I}$. *(Diff vs G2 byte count is from stripping `===P\d+===` markers.)* |
| `ajc_v35_p193_cn2006.pdf` | Combe & Nelson, *AJC* **35** (2006), pp. 193–210 (`b44f337bc7f2b364...`, full `b44f337bc7f2b364f85905dbf25f3ce0e43839621697e786c7c1096aa685cac7`) | 213,672 | 18 | 22 | 20 | **Clear** — bitmap/Type3 text layer (residual noted); pages 1, 17, 18 visually inspected as images confirming **`Received 6 Jan 2005`** (pre-dates target paper submitted May 18, 2006; stars/galaxies/forests/frieze graphs/modulus path labellings). |
| `ajc_v30_p117_beardon2004.pdf` | Beardon, *AJC* **30** (2004), pp. 117–132 (`44efa2774731a9a1...`, full `44efa2774731a9a14e1b565214f60ababeb128c1b4bcbaa0c3467310cd23d57a`) | 172,853 | 16 | 42,789 | 42,061 | **Clear** — pre-dates target paper (2004; trees with infinite paths, amalgamation). |
| **G3 Total (`3` distinct PDFs, excl. VoR)** | | **4,323,818** | **893** | **2,533,879** | **2,504,040** | **All clear** |
| **Combined G2 + G3 (`6` distinct OA PDFs, deduplicating `gallian_ds6.pdf`)** | G3 `3` + G2-only `3` (`arxiv_1309.7454`, `1205.2572`, `1205.2569`) | **4,966,726** | **944** | **2,663,662** | **2,630,088** | **All clear** |

*(VoR `v13i1r92.pdf` scanned separately: `19` pp., `195,841` PDF B, `42,641` UTF-8 B, `40,612` chars. All `/tmp/cav_g3/` temp files deleted after scanning.)*

## 4. Disclosed Residuals

- **`OpenAlex` & `CrossRef` & `S2` tail:** `OpenAlex` skipped (daily `HTTP 429`); `CrossRef` returned `HTTP 429` (stopped immediately); `S2` returned `7/7` on `10.37236/1118` then `HTTP 429` on hop-2 (stopped immediately; hop-2 closed via `OCv2` `13/13` unique DOIs).
- **`DataCite`:** transient `HTTP 500` / timeouts (`HTTP 0`) on all 4 G3 queries (G2 had `HTTP 200`, `0 / 0 / 0`).
- **`zbMATH Open API`:** timeouts/404/502 on 7 secondary queries; `edge-magic+infinite+graph` (`11/11`) and `magic+labelling+infinite+graph` (`20/20`) returned `HTTP 200`.
- **Bitmap/partial text layer:** `ajc_v35_p193_cn2006.pdf` yielded `20` chars via `PDFKit` (pages 1, 17, 18 visually checked as images: received Jan 6, 2005).
- **Broad registry pagination caps:** `Zenodo` top 5 on `14`/`15`/`26467`; `LTS` `100/2057` (`10.37236/1118`), `100/107` (`magic labelling`); `GH` `"edge-magic" infinite` (`388`, software noise); `isitsolved` `Combe` substring noise.
- **Paywalled / unreachable / anti-bot sources:** `10.1007/s00010-014-0259-5` (finite mushroom trees), `10.1016/j.endm.2015.05.007`, and the 13 finite hop-2 DOIs (titles/years verified via `OCv2` Meta v1); `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar` skipped.
