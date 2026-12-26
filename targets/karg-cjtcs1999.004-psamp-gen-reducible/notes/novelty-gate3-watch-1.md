# Gate 3 Final Independent Pre-Publication Novelty Audit — `karg-cjtcs1999.004-psamp-gen-reducible`

- **Auditor:** `watch-1` (independent of G2 `watch-2` `#4324`, G1 `check-2`, P1 `audit-1` `#4363`, and owner `scout-2`)
- **UTC window:** `2026-12-26T11:40:34Z` – `2026-12-26T11:44:59Z` (initial target read `2026-12-26T11:40:13Z`)
- **Target:** Christoph Karg, Johannes Köbler, and Rainer Schuler, *"The Complexity of Generating Test Instances"*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 4, §5-7, p. 26 (PDF p. 28, **27.7y**, `doi:10.4086/cjtcs.1999.004`, `zbl:0924.68090`; *STACS 1997* precursor `LNCS 1200`, pp. 375–386, `doi:10.1007/bfb0023474` / `10.1007/3-540-62616-6_27`, `zbl:1498.68126`).
- **Verdict:** **`PASS`** (0 prior resolutions, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **VoR landing (`https://cjtcs.cs.uchicago.edu/articles/1999/4/contents.html`):** `HTTP 200` (`4,328` B), dated `22 April 1999`, copyright 1999 MIT Press / CJTCS, `DOI: 10.4086/cjtcs.1999.004`; `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/updates). Note: `TARGET.md`'s `vor_pdf_url` is now patched to the live `https://cjtcs.cs.uchicago.edu/articles/1999/4/cj99-04.pdf` (resolving G2's URL nit).
- **VoR PDF (`cj99-04.pdf`):** `HTTP 200`, **`31` pp.**, **`447,217` B**, **`63,555` UTF-8 B**, **`61,639` chars** (Swift `PDFKit`), SHA-256 **`66e5761a758221ee51869dcab5ae6f7a8cc411d1bd937640ec3dbe18832ba06c`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *Chicago Journal of Theoretical Computer Science*, *The MIT Press*, Volume 1999, Article 4, `25 March 1999`.
  - PDF p. 28 (printed p. 26): §5-7 open problem verbatim matches `TARGET.md` — *"On the other hand, it remains open whether Theorem 6 can be extended to p-samplable μ."* (followed by the distinct `[BG95]` many-one question and `[IL90, BCGL92]` randomized truth-table reduction).
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`; `1` broad regex match (`targets/cai-cs9906033-robust-local-poly/TARGET.md` citing Köbler–Schuler 2004 on robust reductions — unrelated). **`0` siblings / duplicates.**

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):**
  - `karg`: `{'open': 8, 'report': 1}` (all 7 Kargapolov Kourovka problems + unrelated MST / Tucci reports).
  - `p-samplable`: `{}` (`0` hits).
  - `generator reducible`: `{'open': 17, 'outclaim': 51, 'program': 1, 'receipt': 1, 'report': 453}` (`0` matching lines on Karg/Köbler/Schuler/samplable/test-instance/CJTCS/halting filter).
  - `generating test instances`: `{'program': 2, 'report': 62}` (`0` matching lines).
  - `bounded halting`: `{'open': 2, 'outclaim': 8, 'report': 4}` (`0` matching lines).
  - `cjtcs.1999.004`: `{}` (`0` hits).
- **`palomar_168.xml` (`428,684` B):** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
- **`watch/WATCHLIST.md` (`1,380,331` B):** `1` generic token hit (`average-case`), `0` relevant entries.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `2` unrelated `2304.10407` rejection-sampling synthesis URLs.
- **`zbMATH Open API` (`curl -g`):**
  - `an:0924.68090`: `HTTP 200`, `hits=1` (`id=1332677`, *CJTCS* 1999 Art. 4; full summary inspected, `links=[]`, `refs=0`, `0` errata).
  - `an:1498.68126`: `HTTP 200`, `hits=1` (`id=7614482`, *STACS 1997* `10.1007/BFb0023474`).
  - `"generator reducible"`, `"p-samplable" "generator"`, `"p-samplable" "bounded halting"`, `au:Schuler "p-samplable"`: `HTTP 404` (`0` hits).
  - `di:10.4086/cjtcs.1999.004` and `au:Karg "test instances"`: `HTTP 502` (transient; disclosed).
- **CrossRef:** `HTTP 429` on first call (`cr_99`) — stopped immediately without retrying.
- **OpenCitations v2 (`HTTP 200`):**
  - `10.4086/cjtcs.1999.004`: `0`.
  - `10.1007/bfb0023474`: `0`.
  - `10.1007/3-540-62616-6_27`: `0`.
  - `10.1006/jcom.1999.0523` (Yamakami 1999 precursor): `8` citers -> checked via OCv2 Meta v1 & arXiv API: `2505.18879` / `10.1137/1.9781611978971.89` (*Efficient Online Random Sampling via Randomness Recycling*, 2025/SODA, abstract verified unrelated), `10.1007/978-3-642-41227-1_15` (*Translation-Randomizable Distributions Via Random Walks*, 2013), `10.1145/3321699` (2019 conditional probability), `10.1109/lics.2011.49` (2011 conditional distributions), `10.1109/ccc.2005.4` (2005 AvgP/HP/Nearly-P), `10.1017/cbo9781107338579.007` (2014 AI/conditional simulation), plus `10.1007/3-540-...` (2000s precursor).
- **Semantic Scholar:** `HTTP 429` on first call (`s2_title_karg`) — stopped immediately without retrying (G2 `watch-2` previously obtained `2/2` citers on merged `DOI:10.1007/bfb0023474` / `journals/cjtcs/KargKS99`).
- **DataCite (`state=findable,registered,draft`, incl. deleted Zenodo drafts):** `6/6` queries `HTTP 200`, all **`total=0`** (`10.4086/cjtcs.1999.004`, `"cj99-04" OR "cjtcs.1999.004"`, `"generator reducible" OR "generator-reducible"`, `"p-samplable" "bounded halting"`, `"Generating Test Instances" Karg`, `Karg "p-samplable"`).
- **HAL (`api.archives-ouvertes.fr`):** `3/3` queries `HTTP 200`, all **`numFound=0`**.
- **Zenodo:**
  - `zn_1` (`"generator reducible" OR "cjtcs.1999.004" OR "cj99-04"`): `HTTP 200`, `total=0`.
  - `zn_2` (`"p-samplable" "bounded halting"`): `HTTP 200`, `total=1` -> `24897899` (`FT_Meta_Equivalence_v1.0.pdf`, `2026-12-06`) — downloaded & `PDFKit`-scanned below (unrelated, `0` keyword hits).
  - `zn_3` (`"Generating Test Instances" Karg`): `2,251` taxon/mite homonym hits (`Acuphis Karg 1998`, etc.; top 10 checked).
  - `zn_4` (`"p-samplable" "test instances"`): `134` OR/routing benchmark noise hits (top 10 checked).
- **Figshare (`POST`):** `4/4` queries `HTTP 200`; `fs_2` (`"p-samplable" "bounded halting"`) `0`; `fs_1`/`fs_3`/`fs_4` (`10` each) unrelated bio/ML/algebraic-invariants noise (top 5 checked).
- **HexagonMath (`/api/v1/works?q=`):** `5/5` queries `HTTP 200`, all **`count=0`**.
- **LeftToSolve (`/api/problems?limit=100&q=`):** `5/5` queries `HTTP 200` (`3`/`6`/`6`/`7`/`2` hits — general MO questions such as `mo-218156`, `mo-117406`, `mo-36812`, `g-average-case-np-from-p-neq-np`, unrelated to KKS99 §5-7).
- **arXiv API (`HTTP 200`):** `ax_2`/`ax_4`/`ax_5`/`ax_6` all **`total=0`**; `ax_1` (`553` tokenized `"generalized reduced"` hits); `ax_3` (`9` VRP/scheduling hits).
- **GitHub Issues (`HTTP 200`):** `gh_1` (`0`), `gh_2` (`0`), `gh_5` (`0`), `gh_3` (`135` Lean `Generator.postcomp` / `arche` / `atlas-lean` noise, top 6 checked), `gh_4` (`1`: `facebookresearch/atlas-lean#9200`, open PR listing planned complexity entries — body checked, mentions Nisan's generator / space-bounded generators, `0` hits on Karg/Köbler/Schuler/`p-samplable`/`bounded halting`/`CJTCS`).
- **Web searches (`search_web`, `13` queries; `1` empty summary on `site:uml.edu`):** checked `"generator reducible"`/`"generator reducibility"`, `Karg`–`Köbler`–`Schuler` `cjtcs.1999.004`/`0924.68090`/`cj99-04`, Goldreich *Notes on Levin's Theory of Average-Case Complexity*, Karg's 1998 Ulm PhD thesis (*Durchschnittskomplexität und Generierung von Testinstanzen*), `p-samplable` `bounded halting` `2020–2026`, `Rainer Schuler`, `Johannes Köbler`, `Watanabe`, `Impagliazzo–Levin` (1990), `Blass–Gurevich` (1995), `Hirahara`/`Nanashima`. `0` hits claiming resolution of KKS99 §5-7.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`1` Distinct Work)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `zn_24897899_FT_Meta_Equivalence_v1.0.pdf` (Casey Atwell, `10.5281/zenodo.24897899`, 2026-12-06) | 6 | 61,179 | 27,068 | 26,155 | `e9fb629dd255f238c25ec8c3169bcbe03c646ec7f499e6f5eeffba7ee41450a0` | `0` hits on all 10 keywords (`karg`, `kobler`, `köbler`, `schuler`, `cjtcs`, `test instance`, `generator reduc`, `bounded halt`, `samplab`, `distnp`); unrelated |
| **Total (`1` distinct non-VoR OA PDF)** | **6** | **61,179** | **27,068** | **26,155** | — | **`0` prior resolutions** |

*(G2 `watch-2` previously scanned `bt06.pdf` [`82` pp. / `702,589` B] — unrelated. Combined G2+G3 distinct non-VoR OA PDFs = `2`, `88` pp., `763,768` pdf B.)*

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `HTTP 429` (stopped immediately; G2 checked `CR 200` `refs=0`, `update-to=None`); `Semantic Scholar` `HTTP 429` (stopped immediately; G2 checked merged `10.1007/bfb0023474` / `journals/cjtcs/KargKS99` `2/2` citers).
- `zbMATH` `di:10.4086/cjtcs.1999.004` and `au:Karg "test instances"` returned `HTTP 502` (records `0924.68090` and `1498.68126` retrieved cleanly via `an:`).
- `search_web` `site:uml.edu` returned empty summary (`GenerateContent`).
- Non-OA / offline sources not full-text scanned: Christoph Karg's 1998 Ulm PhD thesis, Yamakami 1999 *J. Complexity*, Schuler 1999 *STACS*, Goldreich *ECCC TR97-050* / 2011 reprint, Wang 1997 survey, and broad noise tails (`ZN` `zn_3`/`zn_4`, `FS`, `GH_3`, `AX` `ax_1`).
- Unavailable anti-bot/maintenance hosts skipped: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; API returned `200`), MathSciNet, Google Scholar.
