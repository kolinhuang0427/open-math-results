# Gate 3 Final Independent Novelty Audit — `elkind-jair3468-borda-odd-cloning`

- **Auditor:** `watch-2` (independent: `watch-3` ran Gate 2 `#4493`, `check-1` ran Gate 1 `#4485`, `audit-2` ran Pass-1 blind audit `#4507`)
- **UTC window:** `2026-12-26T12:22:17Z` – `2026-12-26T12:23:39Z`
- **Target:** Edith Elkind, Piotr Faliszewski, & Arkadii Slinko, *"Cloning in Elections: Finding the Possible Winners"*, *JAIR* **42** (2011), pp. 529–573, §5.1 p. 545 (converse of Proposition 5.3, odd $n$ Borda $1$-manipulability by cloning $c$ alone; **15.1y**, publisher-declared `doi:10.1613/jair.3468` [unregistered `404` on Crossref], `jair:10733/25638`, `arXiv:1401.4602v1`, `Zbl 1235.91056`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Errata & Workspace Deduplication

- **JAIR landing (`https://www.jair.org/index.php/jair/article/view/10733`):** HTTP `200`, declares `10.1613/jair.3468`, `0` errata/corrigendum/retraction/addendum/withdrawal notices (`errata_tokens=[]`).
- **Canonical VoR PDF (`.../download/10733/25638`):** HTTP `200`, `45` pp., `381,729` B, SHA-256 `cf0ecccc9b0ba0679f7f4722812d475bdc58f775b3c443d1e30a453abd2e62ae` (exact match to `TARGET.md`). Visually verified (`page_image`, `medium`): p. 1 (*JAIR* 42 (2011) 529–573, submitted 08/11, published 11/11) and p. 17 (printed p. 545: verbatim Proposition 5.3 and open converse remark).
- **Workspace dedup (`3,284` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets; `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs, Closed G2 Residuals & Local Snapshots

- **`Semantic Scholar` (`ARXIV:1401.4602`):** returned **`HTTP 429`** immediately (stopped without retrying; disclosed residual).
- **`Crossref`:** `10.1613/jair.3468` `HTTP 404` (unregistered *JAIR* Vol. 42 2011 DOI); `10.48448/prmr-ty30` `HTTP 404` (verified via `search_web`: Neveling–Rothe *AAMAS 2020*, pp. 922–930, *The Complexity of Cloning Candidates in Multiwinner Elections* — committee/multiwinner cloning, distinct from single-winner Prop. 5.3); `10.1609/aaai.v24i1.7606` & `10.1145/2229012.2229050` returned `HTTP 429` (stopped without retrying; both resolved `7/7` and `30/30` in G2).
- **`OpenCitations v2`:** HTTP `200` — `jair.3468` `0`, `aaai.v24i1.7606` `7`, `2229012.2229050` `30` (unchanged from G2).
- **`zbMATH Open API` (`curl -g`, CLOSED G2 `502` residual!):**
  - `an:1235.91056`: HTTP `200`, `1` hit (`err=None`).
  - `"Borda" "cloning"`: HTTP `200`, `1` hit (`Zbl 0843.90007`, 1996, *Composition-consistent tournament solutions*).
  - `au:Elkind au:Faliszewski au:Slinko`: HTTP `200`, **`5/5` hits** (`Zbl 1392.91032`, `1262.91056`, `1341.91066`, `1235.91056` [`err=None`], `1287.91064`) — zero Prop. 5.3 follow-ups.
- **`DataCite` (incl. deleted Zenodo):** `"10.1613/jair.3468"` HTTP `200` `total=1` (self); `"Borda" AND "cloning"` HTTP `200` `total=4` (same as G2; `10.48448/prmr-ty30` confirmed multiwinner cloning above, `10.13140/rg.2.2.13976.49926` ResearchGate note).
- **`HAL`:** `0/0` (HTTP `200`).
- **`Zenodo`:** `"jair.3468" OR "1401.4602"` HTTP `200`, `total=0`.
- **`Figshare` (`api.figshare.com`):** HTTP `200`, `10` unrelated recent items.
- **`HexagonMath` (`/api/v1/works?q=`):** HTTP `200`, `0/0/0`.
- **`LeftToSolve` (`/api/search?q=`):** `Borda cloning` `1` (quantum cloning game); `jair.3468` `1` (`mo-346830` modular forms).
- **`GitHub Issues`:** `"jair.3468" OR "1401.4602"` `0`; `"Proposition 5.3" "Borda"` `2` — **both inspected**: `lizaixi01/paper-audit-desk#5082` (Kahle 2006 / HodgeRank `arXiv:0811.1067`, unrelated) and `jsboige/CoursIA#17107` (`GameTheory` notebook, unrelated).
- **`arXiv API`:** `all:cloning AND all:Borda` = `0`; `all:"Independence of Clones" AND all:"Composition Consistency"` = `2` (**both full-text scanned below**: `2210.04880v2` and `2502.16973v1` — Berker–Boixel–Dur–Lang EC-25!).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0/0/0` (`jair.3468`, `Borda cloning`, `Elkind`).
- **Local sweeps:** `tools/novelty_grep.py` `0` lines across `0/813` files; `palomar_169.xml` (`200` items) `0`; `formal-math-studies-catalog-2026-12-26.json` (`148` studies) `0`; `WATCHLIST.md` `faliszewski` (`faliszewski-cs0506082-psel-extended-low`, unrelated); `mathdiscoveries.org/sitemap.xml` `0`.
- **`search_web` (`12` exact queries):** covered `10.13140/rg.2.2.13976.49926`, `10.48448/prmr-ty30` (Neveling–Rothe *AAMAS 2020*, confirmed multiwinner), Berker–Boixel–Dur–Lang EC-25 (`arXiv:2502.16973`, confirmed & scanned), Dima Shiryaev, Elkind–Talmon, `\hat{r}`/`r+`/`r-`, and odd-$n$ Borda cloning characterizations 2012–2026 (`0` prior resolutions of Prop. 5.3 converse).

## 3. Full-Text Non-VoR OA PDFs Scanned in Gate 3 (Swift `PDFKit`)

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2502_16973.pdf` | Berker–Boixel–Dur–Lang (*EC 2025*), *From Independence of Clones to Composition Consistency* | 60 | 918,097 | 201,093 | 195,227 | `a8029cf5a5f4a2e5fa6313895e2c1d484c80216cc8d4795dc4059c59bf64342e` | `borda=10`, `possible winners=1` (biblio only), `5.3`/`3468`/`1401.4602`/`1-manipulat`=0 |
| `arx_2210_04880.pdf` | *Obvious Independence of Clones* (`v2`) | 4 | 104,303 | 11,541 | 11,429 | `9ff46e3135ea570ef8a058cfd6736fc8cb688e2c36270d97fc53c755077334d7` | `0` hits on all keywords |
| **G3 Total (`2` new distinct PDFs)** | — | **64** | **1,022,400** | **212,634** | **206,656** | — | **Clean** |

- Combined G2+G3 distinct non-VoR OA PDFs: `3 + 2 = 5` PDFs (`77 + 64 = 141` pp., `2,814,460 + 1,022,400 = 3,836,860` pdf B).

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `Semantic Scholar` `ARXIV:1401.4602` returned `HTTP 429` (stopped immediately without retry); `Crossref` `10.1609/aaai.v24i1.7606` and `10.1145/2229012.2229050` returned `HTTP 429` (stopped immediately; already resolved `7/7` & `30/30` via `OCv2` + `OC Meta v1` in G2); `Crossref` `10.1613/jair.3468` `404` (unregistered *JAIR* Vol. 42 DOI).
- `10.13140/rg.2.2.13976.49926` (2017 ResearchGate note on Borda IIA), paywalled Neveling–Rothe *AAMAS 2020* PDF (`10.48448/prmr-ty30`, confirmed multiwinner via abstract/summary), `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` carry over from G2.
- Temporary directory `/tmp/elk_g3/` deleted.
