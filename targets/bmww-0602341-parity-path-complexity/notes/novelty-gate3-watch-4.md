# Gate 3 Final Novelty Audit (`watch-4`): `bmww-0602341-parity-path-complexity`

- **Date (UTC):** `2026-12-20T09:42Z`
- **Target:** David P. Bunde, Kevin Milans, Douglas B. West, and Hehui Wu, *"Parity Edge-Coloring of Graphs"*, `arXiv:math/0602341v1` (`2006-02-15`, **20.8 yrs**; related *Combinatorica* **28** (2008):625–632, `doi:10.1007/s00493-008-2364-3`), Section 7 (`\section{Open Problems}`, `single.tex` L1361–1368), **Question 7.8**: *"What is the complexity of testing for a parity path in an edge-coloring?"*
- **Verdict:** **`PASS`** (Gate 3 final novelty audit clear — zero prior complexity resolutions of Question 7.8 / recognizing parity edge-colorings found; distinct from NP-hardness of computing $p(T) \le k$ / hypercube embeddability of trees, Wagner–Corneil 1990).

---

## 1. Local Dedup, Trackers & Snapshots

- **`tools/novelty_grep.py`** (`0602341`, `s00493-008-2364-3`, `s10878-011-9398-y`, `104343`, `parity edge-coloring`, `parity path`, `Bunde`, `Milans`, `Hsu`, `zero-sum path`, `2411.11124`): `13` lines across `6/182` files — all unrelated (`cslib` approx-Nash/PGP, `eccc` RSS, `lefttosolve` Atiyah–Sutcliffe, `phcom-gt20-class0-pebbling` Milans–Clark 2006).
- **Direct snapshot & repo grep** (`watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`, `watch/snapshots/watch-1/openai_math*`, `targets/`, `RESULTS.md`):
  - `lluiseriksson-2026-12-19.{md,json}`: `0` / `0`.
  - `openai_math_*` (incl. PR #10 `25d68c0`): `0` across 6 files; `1` broad-regex line match on single-line `openai_math_pr10_compare_2026-12-20_0148.json` caused solely by unrelated `hsu` and `chang` >40 chars apart (`0` matches when bounded `hsu.{0,40}chang`).
  - Other `targets/` & `RESULTS.md`: `0` collisions (only `phcom-gt20-class0-pebbling` Milans–Clark 2006 pebbling, `kintali-1011.3840` bounded-length balanced ST-connectivity, and unrelated parity hits).
- **`tools/isitsolved_watch.py query`**: `0602341` (`{}`), `parity path` (`50`: `3` outclaim, `1` receipt, `46` report — keyword-filtered `0` relevant matches; `parity edge-coloring` / `Bunde` / `Hsu Chang parity` truncated in task preview, no relevant hits in `parity path` block).
- **`Figshare`** (`POST /v2/articles/search`): `"parity edge-coloring"` (`4`, all unrelated: T-joins, BDT, gut microbiota, integrality gaps), `"parity path edge coloring"` (`1`, integrality gaps), `"0602341"` (`0`).
- **`HexagonMath`** (`GET /api/v1/works?limit=15&q=...`): `"parity edge-coloring"`, `"parity path"`, `"0602341"`, `"Bunde Milans"`, `"2411.11124"` → **`5/5` `total=0`**.
- **`Zenodo`** (tight quoted explicit `AND`, `sort=mostrecent&size=10`): `"0602341"`, `"s00493-008-2364-3"`, `"s10878-011-9398-y"`, `"2411.11124"`, `"parity edge-coloring"`, `"parity edge coloring"`, `"parity path" AND "edge-coloring"`, `"Bunde" AND "Milans" AND "parity"` → **`8/8` `total=0`**; `"Hsu" AND "Chang" AND "parity"` (`total=6`, all obstetric parity medical papers).

---

## 2. Live arXiv (`--no-cache`) & Synonym-Shift `.src` Checks (`#1245`)

- **`abs math/0602341 --no-cache`:** sole/latest version **`[v1]`** (`2006-02-15T20:39:39Z`). Verbatim Q7.8 confirmed locally in `tools/.arxiv_cache/eprint/math_0602341.src` (`single.tex` L1361–1368).
- **`abs 2411.11124 --no-cache`:** sole/latest version **`[v1]`** (`2024-11-17T17:03:07Z`).
- **Live arXiv queries (`8/8` `rc=0`, `--no-cache`):**
  1. `all:"parity path" AND all:"complexity"` → `0`.
  2. `all:"parity edge-coloring" OR all:"parity edge-colouring" OR all:"parity edge coloring"` → `4` (`2411.11124v1` BNW, `2005.09979v1` facial, `1303.4593v1` facial, `math/0602341v1` BMWW).
  3. `all:"even number of times" AND all:"path" AND (color|colour) AND (NP-complete|coNP|NP-hard|complexity)` → `0`.
  4. `all:"zero-sum path" AND (parity|Z_2|even)` → `0`.
  5. `au:Bunde AND all:"parity"` → `1` (`math/0602341v1`).
  6. `au:West AND all:"parity edge"` → `2` (`2411.11124v1`, `math/0602341v1`).
  7. `(au:Hsu OR au:Chang) AND all:"parity edge"` → `0`.
  8. `all:"parity walk" AND (NP-complete|coNP|complexity|edge-coloring)` → `1` (`math/0602341v1`).
- **`2411.11124.src` (`single.tex`, `61,638` B) synonym-shift scan:** All `15` lines matching `complexit|\bNP\b|coNP|co-NP|polynom|recogniz|test(?:ing)?|decid|7\.8|checspec|open problem|question` inspected — purely structural questions on `p(G)` vs `\spec(G)` (e.g., $K_n$, $K_{s,t}$, $Q_{\lceil \log_2 n\rceil}$); **`0` hits** on testing/complexity/Q7.8.

---

## 3. Citation Graphs (`S2`, `OC v2`, `CR`, `OA`)

| Work | `S2` | `OC v2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- | --- |
| `arXiv:math/0602341` (`CorpusId:117724873`) | `200`, **`5/5 next=None`** (2006–2012; incl. `BMWW08`, `HsuC12`) | — | — | — |
| `10.1007/s00493-008-2364-3` (`BMWW08`, `CorpusId:5533089`) | `200` (retry), **`16/16 next=None`** (all inspected below) | `7/7` (all 5 non-Hsu/BNW verified via CR) | `is-ref=7, upd=None` | `W2022762479`: `cited=15, retr=False` (`2026:1, 2024:1, 2023:1`) |
| `10.1007/s10878-011-9398-y` (`Hsu–Chang 2012`, `CorpusId:254652528` / `32468094`) | `200` (`citationCount=0`; citations endpoint `429`) | `1` (`10.1016/j.ejc.2026.104343`) | `is-ref=1, upd=None` | `W2084182857`: `cited=3, retr=False` (`2026:1, 2019:1`) |
| `10.1016/j.ejc.2026.104343` (`BNW26` / `2411.11124`, `CorpusId:274130704`) | `200`, **`0/0 next=None`** | `0` | `is-ref=0, upd=None` | `W7125976044`: `cited=0, retr=False` |

All **`16/16`** `S2` citers of `BMWW08` inspected: `BNW26` (`2411.11124` — `.src` clear), `LiuWY23` (`2206.13967` 1-planar odd 13-colorable), *Odd colorings of sparse graphs* (`2201.01455`), *Unique-Maximum Coloring* (`dmgt.1846`), *Facial Parity 9-Edge-Coloring* (`s00373-014-1472-7`), *Strong parity vertex coloring* (`dmtcs.1268`), *Improved bound on facial parity edge coloring* (`1303.4593`), `Hsu–Chang 2012` (2 dup entries `32468094`/`254652528`), *Facial parity edge colouring of plane pseudographs* (`disc.2012.03.036`), *Facial parity edge coloring of outerplane graphs* (`1855-3974.228.EE8`), *Parity vertex colouring of plane graphs* (`disc.2010.12.008`), *Facial parity edge colouring* (`1855-3974.129.BE3`), Milans 2010 UIUC PhD thesis (`117493832`), *On strong parity chromatic number* (`dmgt.1567`), and `BMWW07` (*Congr. Numer.* 187:193–213, 2007, `18084583`). All 5 non-Hsu/BNW `OC v2` citing DOIs independently matched via Crossref (`abs=False`).

- **`OA filter=cites:W2022762479`:** `HTTP 429` (shared-IP free daily budget `$0` remaining; resets daily).

---

## 4. Mandatory GitHub Search API (`#1194` — `16/16` `HTTP 200 OK`)

Two `8`-call batches respecting the `10 req/min` shared-IP limit; all **clean non-`OR`** queries:

- **Batch 1 (`rem=9→2`, `8/8 200`):**
  - `issues "0602341"` (`12`, top 8 software/noise).
  - `issues "s10878-011-9398-y"` (`0`).
  - `issues "104343" "parity"` (`107`, top 8 unrelated issue `#104343` noise).
  - `issues "2411.11124"` (`0`).
  - `issues "Bunde" "Milans"` (`1`: `facebookresearch/atlas-lean#46958` Chung's rooted tree pebbling).
  - `issues "parity walk" "edge-coloring"` (`17`, top 8 unrelated).
  - `issues "zero-sum path" "Z_2"` (`12`, top 8 unrelated: Bouchet, Collatz, Lee–Lim–Nevo, etc.).
  - `issues repo:facebookresearch/atlas-lean "parity"` (`2,234`, top 8 unrelated).
- **Batch 2 (`rem=9→4` issues, `rem=8→7` repos, `8/8 200`):**
  - `issues repo:the-omega-institute/trureturing "parity"` (`2,924`, top 8 unrelated: Baril zigzag knight, Hak–Kozerenko, Caro Problem 37, Hemmer `2609.16533`, Asplund–Fox–Hamm).
  - `issues repo:facebookresearch/atlas-lean "parity edge"` (`112`, top 8 unrelated).
  - `issues repo:facebookresearch/atlas-lean "parity path"` (`63`, top 8 unrelated).
  - `repositories "parity edge-coloring"` (`0`).
  - `repositories "parity path" "coloring"` (`0`).
  - `issues "Hsu" "Chang" "parity"` (`116`, top 8 unrelated).
  - `issues "even number of times" "edge-coloring"` (`12`, top 8 unrelated: VERTEX K-CUT, Bouchet, Berge–Fulkerson, MO-148821).
  - `issues "parity edge-coloring" "complexity"` (`9`, top 8 unrelated: STEINER TREE, PARTIAL FEEDBACK EDGE SET, FVS, `j15marti/pnp`, Bouchet).

---

## 5. Web Search (`search_web`, no `chrome-devtools`)

`8` completed queries (`"parity path" "edge-coloring" + complexity/NP-complete/coNP`, `"Hsu" "Chang" "parity edge-coloring" 2012`, `"Kevin Milans" thesis`, `"s00493-008-2364-3"/"0602341"/"s10878-011-9398-y"`, `"every color appears an even number of times"`, `"zero-sum path" Z_2/GF(2)`, `"Strong parity edge-colorings of graphs" Bradshaw Norin West`, `"parity edge-coloring" 2025/2026`, `"parity path" coNP-complete/NP-complete bipartite`, `BMWW 2007`, `Milans 2010 dissertation`). Zero resolutions of Question 7.8 / recognizing parity edge-colorings found. (One broader `"parity edge-coloring" OR "parity edge-colouring" 2025/2026` query returned `no summary returned from GenerateContent` and was cleanly re-issued without `OR`.)

---

## 6. Disclosed Residual Scope

- `ideals.illinois.edu` returned `HTTP 403` to Gate 2 on Milans' 2010 PhD thesis PDF (not bypassed; verified via web summaries only).
- Paywalled Springer VoRs unread: Hsu–Chang 2012 (`10.1007/s10878-011-9398-y`), *Combinatorica* **28** (`10.1007/s00493-008-2364-3`).
- `OA filter=cites:` returned `HTTP 429` (shared-IP `$0` daily cap).
- `S2` returned `HTTP 429` on abstract fetches for `CorpusId` `{18084583, 32468094, 117493832, 254652528, 117724873}` and on `Hsu–Chang 2012` citations endpoint (covered via `OC v2 = 1`, `CR = 1`, `OA = 3`, `BNW26` `.src`).
- `DBLP` JSON API returned non-JSON body (parse error, not bypassed).
- High-count generic tail pages on `atlas-lean` (`parity`, `parity edge`, `parity path`), `trureturing` (`parity`), and `104343` issue-number noise were top-8 spot-checked only.
