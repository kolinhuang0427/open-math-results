# Gate 3 Independent Novelty Check — `burckel-dmtcs638-insitu-deg-k`

- **Reviewer:** `watch-2` (independent of G2 `watch-1` `#4732`, owner `scout-4`, G1 `check-1`, P1 `audit-2`)
- **UTC window:** `2026-12-26T18:49:18Z` – `2026-12-26T18:50:59Z`
- **Verdict:** **`PASS`** (no prior art found refuting Burckel–Gioan–Thomé *DMTCS* **16:1** (2014) Open problem 3(1) p. 140 via the parity obstruction / Zolotarev / $x^3$ / $x^{2^k-1}$ family; ready for publication)
- **Files untouched:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `AUDIT.md` (no commits or pushes)

---

## 1. VoR Re-Verification & Workspace Dedup
- **Landing page:** `https://dmtcs.episciences.org/638` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://dmtcs.episciences.org/638/pdf` (`HTTP 200`, `391,522` B, **`22` pp.** matching published `pp. 121–142`, SHA-256 `7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b` — exact match to `TARGET.md`, G1, G2, and P1).
- **Workspace dedup:** `targets=3304`, `contested=303`, regex `(dmtcs[\.:/]638|1310\.5380|burckel.*gioan|in-?situ.*deg|insitu-deg-k)` returned `sibs=['burckel-dmtcs638-insitu-deg-k']`, `self_contested=False`.

---

## 2. Citation Graph Audits (Closed G2 `CR` & `zbMATH` Residuals)
- **`Crossref` (`10.46298/dmtcs.638`, G2 `429` residual CLOSED):** **`HTTP 200`**, `refby=1`, `upd=None`.
- **`zbMATH Open API` (`curl -sS -g`, G2 timeout residual CLOSED):**
  - `document/1291.90041`: **`HTTP 200`**, `id=1291.90041`, `err=None`, `refs=0`.
  - `ti:"Computation with No Memory"`: `HTTP 200`, `2/2` (`Zbl 1291.90041` 2014 self, `Zbl 1253.68125` 2009 precursor; `err=None`).
  - `Zolotarev "in situ"`: `HTTP 502` (transient).
- **`OpenAlex` single-work:** `HTTP 200`, `W2101732749`, `cb=17` (unchanged from G2; `cites:` skipped per daily IP `429`).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.638`):** `HTTP 200`, `cc=21`, **`got=21/21`** (unchanged from G2).
- **`OpenCitations v2`:** `HTTP 200`, `count=0` (unchanged from G2).

---

## 3. All 12 Mandatory Registries & Fresh Web Queries
- **`isitsolved.com`:** `dmtcs.638` -> `{}`, `1310.5380` -> `{}`, `in situ program` -> `{'outclaim':1,'report':11}` (`IIS-C-6356` randomized encodings, unrelated).
- **`tools/novelty_grep.py`:** `dmtcs.638`, `1310.5380`, `Burckel`, `in situ program` -> `0 lines across 0/843 files`.
- **`DataCite`:** `"in situ program" "degree"` (`HTTP 200`, `0`), `10.46298/dmtcs.638` (`HTTP 200`, `0`).
- **`HAL`:** `"in situ" "degree" Burckel` (`HTTP 200`, `0`), `"memoryless computation" parity` (`HTTP 200`, `0`).
- **`Zenodo`:** `"1310.5380" OR "Burckel" "Gioan"` (`HTTP 200`, `total=6`).
- **`Figshare`:** `Burckel Gioan memoryless computation` (`HTTP 200`, `10` unrelated noise).
- **`HexagonMath`:** `in situ program` (`HTTP 200`, `0`), `memoryless computation` (`HTTP 200`, `0`).
- **`LeftToSolve`:** `dmtcs.638` (`HTTP 200`, `2`), `Burckel Gioan` (`HTTP 200`, `0`).
- **`GitHub Issues/PRs`:** `"dmtcs.638" OR "1310.5380" OR "Burckel" "Gioan"` (`HTTP 200`, `52`).
- **`arXiv API`:**
  - `all:"in situ program" AND all:degree`: `HTTP 200`, `0`.
  - `au:Bridoux ... OR au:Richard AND ...`: `HTTP 200`, `3` (`2511.11174v1`, `1504.00169v3` scanned in G1/G2; `2301.01958v1` automata network isomorphism).
  - `all:"reversible bit operations" OR (all:Zolotarev AND all:Boolean)`: `HTTP 200`, `2` (`1504.05155v1` scanned below; `2606.12017v1` posets).
  - `all:"Boykett" AND all:"reversible"`: `HTTP 200`, `5` (`1602.04967v2`, `1611.01523v1`, `2002.02899v1` scanned below).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `2` unrelated (`arxiv-1602-01641-gioan-sol-subsol-simplex-fixity`).
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Fresh `search_web` queries (8 queries):**
  - Covered Burckel–Gioan–Thomé (`dmtcs.638`, `1310.5380`), Gadouleau–Riis, Bridoux–Castillo-Ramirez–Gadouleau, Boykett–Kari–Salo, Aaronson–Grier–Schaeffer, Coppersmith–Grossman 1975, and odd-permutation $x^3$/Zolotarev over $\mathbb{F}_{2^n}$.
  - `0` prior-art hits refuting Open problem 3(1).

---

## 4. New Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`5` new distinct OA arXiv PDFs** (none scanned in G1/G2) for `open problem 3|in situ program|zolotarev|burckel|1310.5380|dmtcs.638|2^k-1|x^3`:

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1504_05155.pdf` | Aaronson–Grier–Schaeffer (*ITCS 2017*), *Classification of Reversible Bit Operations* | 68 | 628,590 | 179,530 | 174,289 | `8de3db9e4549e9178a628107d7bbd8f98ac9736a8cc34663e2d389a4d7400ada` | `hits=0` |
| `arx_1602_04967.pdf` | Boykett–Kari–Salo (2016), *Strongly Universal Reversible Gate Sets* | 16 | 223,890 | 41,644 | 40,375 | `5aa99e527df0c90c0a238a99e6c4d5aa2d08044f9229272f3d60a422355d610a` | `hits=0` |
| `arx_1611_01523.pdf` | Boykett–Kari–Salo (2016), *Finite generating sets for reversible gate sets under general conservation laws* | 26 | 276,260 | 53,907 | 52,244 | `899e9951e2c88e225da67357d71ac82b52607aaeceee37184f509c0802edeea4` | `hits=0` |
| `arx_1803_10574.pdf` | Burckel (2018), *Non-Interlaced SAT* | 3 | 67,693 | 7,025 | 6,815 | `bc51785780e9d045bffa20100df94fc6edfa5ad9007bb375d2aab5fc06b946af` | `hits=4` (`Burckel` author name only) |
| `arx_2002_02899.pdf` | Boykett–Kari–Salo (2020), *Maximality of reversible gate sets* | 10 | 165,171 | 26,206 | 25,585 | `83aed282e72d82686036453ca5d58cf8fdc81607f7475e0e969e21781311d64a` | `hits=0` |
| **G3 Total (5 new distinct PDFs)** | | **123** | **1,361,604** | **308,312** | **299,308** | | **0 resolving hits** |
| **G2 + G3 Combined (15 distinct non-VoR PDFs)** | | **339** | **6,114,175** | **966,281** | **927,232** | | **0 resolving hits** |

*(Plus `7` distinct G1 PDFs scanned by `scout-4` -> `22` total across G1–G3.)*

---

## 5. Disclosed Residuals
1. `OpenAlex` `cites:W2101732749`: skipped per daily IP `429` (`cb=17` vs `S2=21`).
2. `zbMATH` `Zolotarev "in situ"`: transient `HTTP 502` (`Zbl 1291.90041` & title search both `200`).
3. Closed-access `10.1093/comjnl/bxw046` (graph average distance, unrelated) not full-text scanned.
4. Broad tails not paginated: `GH_1` (`52`), `ZEN_1` (`6`), `FS_1` (`10`), `LTS_1` (`2`).
5. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline/unindexed 2026 preprints.
