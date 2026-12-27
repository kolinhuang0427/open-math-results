# Gate 3 Independent Novelty & Prior-Art Check — `planken-jair3509-snowball-sep-ordering`

- **Reviewer:** `watch-1` (strictly fresh, independent Gate 3; `watch-4` excluded [G2]; no prior Gate 2 PDFs or `notes/` files were read or reused)
- **UTC window:** `2026-12-27T09:37:25Z` → `2026-12-27T09:40:19Z`
- **Target:** Léon Planken, Mathijs de Weerdt, and Roman van der Krogt, *"Computing All-Pairs Shortest Paths by Leveraging Low Treewidth"*, *JAIR* **43** (2012), 353–388 (`doi:10.1613/jair.3509`, `jair:10753/25682`, `arXiv:1401.4609v1`), §3.3 (p. 366 / PDF p. 14) and §5 (p. 382 / PDF p. 30)
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — **0 prior proofs/resolutions, 0 collisions, 0 errata**; classical fixed-root `1 | outtree | sum w_v C_v` is Sidney 1975 / Lawler 1978, credited cleanly in `TARGET.md` & `PROOF.md`)

## 1. VoR Verification & Self-Deposit Separation

- **Canonical VoR PDF** (`https://www.jair.org/index.php/jair/article/download/10753/25682`, `HTTP 200`):
  - Pages: **`36`** == published **`pp. 353–388`**
  - Size: **`2,305,342` bytes** (`87,690` UTF-8 bytes, `86,407` chars)
  - SHA-256: **`2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42`**
  - Masthead & dates: PDF p. 1 `Submitted 10/11; published 03/12`, landing page `2012-03-19` (`14.7` yrs). Copyright: `©2012 AI Access Foundation. All rights reserved.`
  - Errata / updates: **`0`** on landing page and Crossref (`update-to: None`).
  - Visual check of PDF p. 14 (`§3.3` after Theorem 6) and text check of PDF p. 30 (`§5`): both verbatim quotes in `TARGET.md` match identically.
- **Self-deposit:** `arXiv:1401.4609v1` (`2014-01-18`, `36` pp., `2,305,342` B, SHA-256 `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42`) — **byte-identical** to `vor.pdf`, separated from non-self totals.

## 2. Local Deduplication & Snapshot Grep

- **`tools/novelty_grep.py` across `watch/snapshots/**` (`918` files):** query `"jair.3509" "1401.4609" "Planken" "Snowball" "P3C" "separator ordering" "separation ordering" "1 | outtree" "outtree"` → `2` lines across `2/918` files (`0.41s`): `cslib_atom_2026-12-26_2115.xml:751` (Planken–de Weerdt–Yorke-Smith 2010 Thm. 3, different paper) and a base64 snippet in `formal_conjectures_commits`. **`0` hits.**
- **5-way local dedup (`targets/*/TARGET.md` & `RESULTS.md`):** `0` sibling targets (`demeyer-2502.10147-conj3` unrelated FP); `RESULTS.md` `0` hits.

## 3. Registries, Citation APIs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Planken"` (`0`), `"Snowball"` (`0`), `"outtree"` (`0`), `"separator ordering"` (noisy `"separation"`/`"ordering"` hits, `0` clique-tree/APSP matches).
- **`lefttosolve.com/api/problems`:** `Planken` (`0`), `clique tree` (`14`, none on APSP/`Snowball` traversal ordering).
- **`hexagonmath.org` (`/api/v1/works`):** `clique tree` (`0`), `treewidth shortest` (`0`).
- **GitHub repo search** (`snowball apsp OR p3c stp`): `0`.
- **HAL API:** `0`.
- **DataCite API:** `10.1613/jair.3509` `HTTP 404`.
- **Zenodo API:** `"Snowball" "clique tree" "shortest paths"` (`2,005` noisy results; top 8 inspected, `0` relevant).
- **arXiv API:** `id_list=1401.4609` (`1`); `(Snowball OR Planken) AND (treewidth OR clique tree OR APSP OR shortest path)` (`1`, self); `clique tree AND (all-pairs shortest OR outtree OR Lawler OR Sidney)` (`0`).
- **Citation APIs:**
  - **OpenAlex single-work** (`filter=cites:` skipped per daily IP `429` rule): `W2423358376` (`jair.3509`) `cited_by_count=65` (`2026:5, 2025:2, 2024:3`); `ICAPS 2011` (`W2144068282`) `15`; Planken 2013 thesis (`W201206404`) `13`.
  - **Semantic Scholar (`jair.3509`):** **`64/64`** full list retrieved (`HTTP 200`, through Dec 2026 `arXiv:2612.32549`).
  - **OpenCitations v2:** `jair.3509` **`31/31`**, `ICAPS 2011` (`10.1609/icaps.v21i1.13465`) **`31/31`**.
  - **Crossref (`jair.3509`):** `HTTP 200`, `is-referenced-by-count=29`, `update-to=None`.
- **Targeted `search_web` queries (`12`):** `"Planken" "de Weerdt" "van der Krogt" "Snowball" "ordering" OR "separators"`; `"10.1613/jair.3509" OR "1401.4609" "separator" OR "ordering" OR "optimal"`; `"Snowball" "clique tree" "ordering" "Sidney" OR "Lawler" OR "outtree" OR "all-pairs shortest"`; `"P3C" "STN" "Simple Temporal" "separator" "ordering" OR "root" 2013..2026`; `"clique tree" "traversal" "all-pairs shortest paths" "optimal"`; `"junction tree" "ordering" "Sidney" OR "Lawler" "treewidth"`; `"Planken" "Algorithms for Simple Temporal Reasoning" "clique tree" OR "Snowball"`; `"Snowball-Separators" OR "Snowball–Separators" "clique" OR "ordering"`; `"10.4230/LIPIcs.ESA.2016.28" "drops.dagstuhl.de" pdf`; `"A supernodal all-pairs shortest path algorithm" "Sao" "clique" OR "ordering" OR "traversal"`; `"Planken" "Snowball" "2025" OR "2026" "shortest" OR "temporal"`; `"Computing All-Pairs Shortest Paths by Leveraging Low Treewidth" 2025 OR 2026` (`12` total `search_web` calls).

## 4. Full-Text OA PDF Scan Inventory (`16` PDFs, `15` unique SHA-256)

All PDFs extracted freshly with `PDFKit` (`extract_bin`; verified `=== PDF_PAGE 1 ===` present in every `.txt`) and full-text regex-scanned for `optimal traversal|clique tree order|separator order|sidney|lawler|outtree|out-tree|reroot|snowball...order|priority queue...separator|future work...(traversal|order|clique)|V_sep|V_visited`.

### 4a. Disjoint Non-Self OA PDFs (`13` non-author + `1` same-author thesis = `14` unique PDFs)

| File | Work / Source | Role | pp. | PDF bytes | UTF-8 bytes | Chars | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `c_bajada21.pdf` | Bajada, Fox & Long (2021/2022), `arXiv:2105.10176v2` (`10.1109/TAI.2022.3146797`) | citer `jair.3509` (`S2[7]`) | 12 | 1,238,551 | 73,390 | 72,223 | `9a269233b5c20759e326409d022864637278b003f3672018bce492d60584ba25` |
| `c_dibbelt14.pdf` | Dibbelt, Strasser & Wagner (2014/2015), `arXiv:1402.0402v5` (`10.1145/2886843`) | citer `jair.3509` (`S2[40]`) | 39 | 1,017,665 | 178,144 | 161,665 | `931ba468d9611a5ab8ddb3eb8381811fb9e0dcc3796f0bd7a049ebc985c86eae` |
| `c_dong20.pdf` | Dong & Lee (2020), `arXiv:2011.05365` (`10.1145/3406325.3451056`) | citer `jair.3509` (`S2[10]`) | 97 | 2,081,345 | 225,426 | 212,408 | `5ad7cc553dcb30b12b966f546d68043e25c16ea360efc8c0c497ae98731e85d5` |
| `c_fomin15.pdf` | Fomin, Lokshtanov, Pilipczuk, Saurabh & Wrochna (2015), `arXiv:1511.01379v1` (`10.1145/3186898`) | citer `jair.3509` (`S2[34]`) | 44 | 543,813 | 161,760 | 158,358 | `4d92222d5b99e5b5875905400a6272b801b6d7621423cb706ad36f41983e45ea` |
| `c_gaspers18.pdf` | Gaspers & Lau (2018/2019), `arXiv:1811.03836v2` | citer `jair.3509` (`S2[16]`) | 21 | 654,345 | 65,008 | 63,560 | `f3f4fe9319cd20037772f012bee87862c80a2d6a35d3055308cc9dbbb6ec623b` |
| `c_iwata17.pdf` | Iwata, Ogasawara & Ohsaka (2017), `arXiv:1710.04376v2` | citer `jair.3509` (`S2[22]`) | 16 | 237,637 | 48,434 | 47,328 | `4c6f7f7a42304a1d90cfaa51269ff0496a232d94964e4c711b0aac077994e89d` |
| `c_kong17.pdf` | Kong, Lee & Li (2017), `arXiv:1711.08151v1` | citer `jair.3509` (`S2[21]`) | 8 | 286,209 | 38,665 | 37,699 | `87ea5a1dc013b49b699ee924973e18a98cea182536a9529ce66b5dbd7e4e9719` |
| `c_li19.pdf` | Li & Li (2019), `arXiv:1903.01756v1` | citer `jair.3509` (`S2[13]`) | 27 | 960,539 | 88,025 | 84,255 | `b885167c0226a69bc4e5a612500c716a9ef1c871a86d791fc10c736597bab128` |
| `c_liu16_mdpi.pdf` | Liu & Liu (2016), *Information* 7(1):5 (`10.3390/info7010005`) | citer `jair.3509` (`S2[31]`) | 13 | 632,855 | 40,594 | 40,331 | `7672f6386f6fe60344a83b64070ace05b751aebb15d43c7695626dbafd795d1f` |
| `c_maniu19.pdf` | Maniu & Senellart (2019), `arXiv:1901.06862v1` | citer `jair.3509` (`S2[14]`) | 26 | 1,501,209 | 75,407 | 75,077 | `a2328360b17cb7bd82869c6e541016f70e608ab7bae24d555f42024aa76d0cdf` |
| `c_plana23.pdf` | Plana, Abeliuk & Pérez (2023/2024), `arXiv:2303.00927v2` (`10.1007/s00607-024-01303-z`) | citer `jair.3509` (`S2[3]`) | 51 | 4,055,725 | 94,868 | 94,216 | `a8e69dfb4469e4e06aac4ed9200bc11f40203cb7a3509c8b7f893939cfc8fb3d` |
| `c_rankooh21.pdf` | Rankooh & Rintanen (2021), `arXiv:2105.12908v1` | citer `jair.3509` (`S2[5]`) | 10 | 599,864 | 47,925 | 47,065 | `4ac615f8dbb7f8b2e014efebf5f0f90b68d6e682840fb5c25fe52e09fe40f7b1` |
| `c_samuelson26.pdf` | Samuelson & Kadosh (2026), `arXiv:2612.32549v1` | Dec 2026 citer `jair.3509` (`S2[0]`) | 11 | 507,038 | 58,725 | 57,260 | `da1ce61b7afd1d2ffa1301191f9d93fb71eb316fa6cd45a68722495c8cb3a3c2` |
| **Subtotal (disjoint non-self, excl. thesis/VoR/self)** | `13` unique PDFs | — | **375** | **14,316,795** | **1,196,371** | **1,151,445** | pairwise distinct |
| `thesis_planken13.pdf` | Planken (2013), TU Delft PhD thesis (`10.4233/uuid:2e41be6a-5220-421c-bef8-bbb8f91c128f`) | same-author thesis (`S2[41]`) | 200 | 3,757,283 | 473,463 | 467,988 | `c099bcab74fd6e71c728d8271ff76561e68249d69017355c808161235db526b2` |
| **Subtotal (non-self + same-author thesis)** | `14` unique PDFs | — | **575** | **18,074,078** | **1,669,834** | **1,619,433** | pairwise distinct |

### 4b. VoR & Byte-Identical Self-Deposit (`2` PDFs, `1` unique SHA-256)

| File | Work / Source | Role | pp. | PDF bytes | UTF-8 bytes | Chars | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `vor.pdf` | Planken, de Weerdt & van der Krogt (2012), *JAIR* 43:353–388 (`10.1613/jair.3509`) | VoR | 36 | 2,305,342 | 87,690 | 86,407 | `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42` |
| `self_ax1401_4609.pdf` | Planken, de Weerdt & van der Krogt (2014), `arXiv:1401.4609v1` | self-deposit (byte-identical to VoR) | 36 | 2,305,342 | 87,690 | 86,407 | `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42` |
| **Subtotal (VoR + self-deposit)** | `2` PDFs (`1` unique SHA) | — | **72** | **4,610,684** | **175,380** | **172,814** | byte-identical |

- **Grand total (`4a + 4b`):** **`16` PDFs (`15` unique SHAs), `647` pages, `22,684,762` PDF bytes, `1,845,214` UTF-8 bytes, `1,792,247` chars**.

### Key Technical Checks

- **Planken (2013) PhD thesis (`thesis_planken13.pdf`, `200` pp.):** Verbatim repeats *"Future research must point out whether it is feasible to determine an optimal traversal of the clique tree within the given time bounds"* and *"we defer answering the question whether an optimal ordering can be found efficiently to future work."* Confirms the author himself did **not** solve the question in his thesis.
- **Samuelson & Kadosh (`c_samuelson26.pdf`, `arXiv:2612.32549v1`, 19 Dec 2026):** Direct algebraic path solver using a fixed nested-dissection supernodal elimination tree (bottom-up/top-down parallel fronts); cites Planken et al. `[9]` as sequential elimination comparison, **`0`** hits on optimizing `Snowball–Separators` clique-tree traversal order.
- **All `12` remaining non-self OA PDFs** (`c_bajada21`, `c_dibbelt14`, `c_dong20` [`reroot` was substring of `squarerootsofrealnumbers`], `c_fomin15`, `c_gaspers18`, `c_iwata17`, `c_kong17`, `c_li19`, `c_liu16_mdpi`, `c_maniu19`, `c_plana23`, `c_rankooh21`): **`0`** proofs, algorithms, or references to Sidney–Lawler out-tree scheduling or `O(m^2)` rerooting for `Snowball–Separators`.

## 5. Disclosed Residuals (Unretrieved / Blocked — Not Bypassed)

- **OpenAlex `filter=cites:` skipped** (daily IP `429`): `OA=65` (`2026:5`) vs `S2=64`; remaining unenumerated OA-only citers (mostly 2026) not retrieved individually.
- **Bot gates / HTTP errors / SSL (not bypassed):** `ojs.aaai.org` (`ICAPS 2011`, `ICAPS 2013 Boerkoel–Planken`, `ICAPS 2013 Botea–Harabor`, `SOCS 2014 Strasser–Harabor`) returned `7,068–7,069` B HTML gate; `hal.science` (`hal-05320618v1` Hermes 2025, `hal-03616652v1` Ahmadi–Daliri 2022) returned `12,566` B HTML gate; `dl.acm.org` (`10.1145/3332466.3374533` Sao et al. PPoPP '20) returned `HTTP 403`; `drops.dagstuhl.de` (`LIPIcs.ESA.2016.28`) returned `Network is unreachable`; `iris.unito.it` (`c_anselma21.pdf`) returned `SSL: CERTIFICATE_VERIFY_FAILED`; `DataCite` returned `HTTP 404`.
- **Closed-access / unretrieved citers** (titles inspected in `S2[0..63]`): `10.1016/j.eswa.2024.123624`, `10.1145/3433210.3453099`, `10.1016/J.INS.2020.08.111`, `10.1016/J.IJAR.2019.08.006`, `10.1109/WI.2018.00-84`, `10.1016/J.JNCA.2018.07.014`, `10.1007/s11431-017-9197-3`, `10.1109/TKDE.2017.2772233`, `10.1109/TRO.2018.2795034`, `10.1007/s13278-017-0457-y`, `10.1080/17517575.2016.1161241`, `10.1007/978-3-319-59776-8_27`, `10.1109/ASONAM.2016.7752238`, `10.4018/IJSSCI.2016100103`, `10.1007/s10796-016-9635-0`, `10.1016/j.artint.2014.05.003`, `10.1016/j.tcs.2016.07.003`, `10.3233/978-1-61499-672-9-828`, plus remaining calendar/UI/PhD thesis items in `S2[29..63]`.
