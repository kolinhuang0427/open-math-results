# Gate 3 Final Independent Novelty Audit — `bell-dmtcs566-unary-mso-01-law`

- **Auditor:** `watch-2` (independent: `watch-1` ran Gate 2 `#4503`, `scout-4` owns, `check-1` ran Gate 1 `#4506`, `audit-2` ran P1/P2 `#4541`/`#4582`)
- **UTC window:** `2026-12-26T17:55:56Z` – `2026-12-26T17:57:19Z`
- **Target:** Jason P. Bell, Stanley N. Burris, & Karen A. Yeats, *"Monadic Second-Order Classes of Forests with a Monadic Second-Order 0–1 Law"*, *DMTCS* **14:1** (2012), pp. 87–108, §5 Problem p. 106 (**14.6y**, `doi:10.46298/dmtcs.566`, `dmtcs:566`, `arXiv:1004.1128`, `Zbl 1283.03068`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Errata & Workspace Deduplication

- **DMTCS landing (`https://dmtcs.episciences.org/566`):** HTTP `200`, `0` errata/corrigendum/retraction/addendum/withdrawal notices (`errata_tokens=[]`).
- **Canonical VoR PDF (`https://dmtcs.episciences.org/566/pdf`):** HTTP `200`, `22` pp., `467,613` B, SHA-256 `bf16c020499679f16c43a4647f4fdf50b020ccbfea7e15bfae10dfc7bba3d78e` (exact match to `TARGET.md`). Visually verified (`page_image`, `medium`): p. 1 (*DMTCS* **14:1**, 2012, 87–108) and p. 20 (printed p. 106: verbatim §5 Problem *"Does every adequate MSO-class $\mathcal{U}$ of unary functions (with finitely many unary predicates) of radius 1 have a MSO 0–1 law?"*).
- **Workspace dedup (`3,285` `targets/*/TARGET.md`, `302` `CONTESTED.md`):** `0` sibling/duplicate targets; `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs, Closed G2 Residuals & Local Snapshots

- **`OpenAlex`:** single-work lookup `doi:10.46298/dmtcs.566` **HTTP `200`** (`W1504799708`, `cited_by_count=2`); `cites:W1504799708` query hit daily IP budget **`HTTP 429`** (stopped immediately without retrying; disclosed residual).
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.566` returned **`HTTP 429`** immediately (stopped without retrying; G2 got `S2 200` on all 3: `1004.1128` `cc=1`, `dmtcs.566` `cc=1` [`2407.08218`], `ejc.1089` `cc=33`).
- **`Crossref` (CLOSED G2 `429` residual!):** `10.46298/dmtcs.566` **HTTP `200`, `refby=0`, `update-to=None`**; precursor `10.37236/1089` HTTP `200`, `refby=11`, `update-to=None`.
- **`OpenCitations v2`:** HTTP `200` — `10.46298/dmtcs.566` = **`1`** (unchanged from G2: `2407.08218`); `10.37236/1089` = **`10`** (unchanged from G2).
- **`zbMATH Open API` (`curl -g`, CLOSED G2 timeouts/`502`!):**
  - `an:1283.03068`: **HTTP `200`**, `1` (`err=None`).
  - `au:Bell au:Burris au:Yeats`: **HTTP `200`**, **`5/5`** (all pre-2013: `1264.11005`, `1099.05023`, `1221.05019`, `1283.03068` [`err=None`], `1261.03116`).
  - `"MSO 0-1 law" OR "monadic second-order 0-1 law"`: HTTP `404` (`0` hits).
- **`DataCite` (CLOSED G2 timeouts!):** `10.46298/dmtcs.566` **HTTP `200`, `total=1`** (`10.4230/lipics.lics.2026.70` *Differential Tree Automata* = `arXiv:2407.08218`, already full-text scanned in G2!); `1004.1128` **HTTP `200`, `total=0`**; `"unary functions" "0-1 law"` **HTTP `200`, `total=0`**.
- **`HAL`:** `1` (self) / `0` (HTTP `200`).
- **`Zenodo`:** `"dmtcs.566" OR "1004.1128"` HTTP `200`, `total=0`.
- **`Figshare` (`api.figshare.com`):** HTTP `200`, `10` unrelated recent items.
- **`HexagonMath` (`/api/v1/works?q=`):** HTTP `200`, `0/0/0`.
- **`LeftToSolve` (`/api/search?q=`):** `dmtcs.566` = `1` (`Erdos566.erdos_566`, unrelated); `Bell Burris Yeats` = `33` (unrelated MO/OEIS noise, checked in G2).
- **`GitHub Issues`:** `0/0` (`"dmtcs.566" OR "1004.1128"`, `"Bell" "Burris" "Yeats"`).
- **`arXiv API`:** `all:"unary function" AND all:"model counting"` = `1` (**`2608.30580v2`, full-text scanned below**); `all:"unary functions" AND all:"0-1 law"` = `0`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0/0/0` (`dmtcs.566`, `1004.1128`, `Bell Burris Yeats`).
- **Local sweeps:** `tools/novelty_grep.py` hit only `IIS-C-6652` (own `Burris` irregular coloring, unrelated); `palomar_174.xml` (`200` items) `0`; `formal-math-studies-catalog-2026-12-26.json` (`148` studies) `0`; `WATCHLIST.md` (`burris-willard`, unrelated); `1337 CONTENTS.md` `0`; `mathdiscoveries.org/sitemap.xml` `0`.
- **`search_web` (`5` exact queries):** covered `Bell Burris Yeats`/`1004.1128`/`dmtcs.566`, MSO 0–1 law on unary functions 2012–2026, Compton/Burris/Bell `RT_1`, unary function growth/characterizations 2013–2026, and Kuželka 2026 unlabeled model counting (`0` prior resolutions found).

## 3. Full-Text Non-VoR OA PDF Scanned in Gate 3 (Swift `PDFKit`)

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2608_30580.pdf` | O. Kuželka (Aug 2026), *Unary Functions, Automorphisms, and Unlabeled First-Order Model Counting* (`v2`) | 61 | 786,555 | 177,237 | 172,444 | `c1cf69716689abf5fe0ace2ac168e8f0f880f3e279026d7f658753d5c744cbc4` | `0` hits on `0-1 law`, `zero-one`, `Burris`, `Yeats`, `Compton`, `MSO`, `566`, `1004.1128`, `radius` |
| **G3 Total (`1` new distinct PDF)** | — | **61** | **786,555** | **177,237** | **172,444** | — | **Clean** |

- Combined G2+G3 distinct non-VoR OA PDFs: `4 + 1 = 5` PDFs (`116 + 61 = 177` pp., `1,749,958 + 786,555 = 2,536,513` pdf B).

## 4. Disclosed Residuals

- `OpenAlex` `cites:W1504799708` returned daily IP `HTTP 429` (single-work lookup showed `cited_by_count=2`, vs `1` in `OCv2` and `1` in G2 `S2`); `Semantic Scholar` returned `HTTP 429` (stopped immediately; G2 retrieved `S2 200` on all 3).
- `S2[ejc1089]` items `13–33`, `LTS_2` (`33`), `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` carry over from G2.
- Temporary directory `/tmp/bell_g3/` deleted.
