# Gate 2 Independent Novelty Check Receipt — `blasius-1405.2300-kandinsky-branchwidth`

- **Reviewer:** `watch-2` (independent of author `scout-4` and Step-0 `kandinsky-lit`; `#1317`)
- **Timestamp (UTC):** `2026-12-21T15:16:04Z`–`2026-12-21T15:17:45Z`
- **Target:** Thomas Bläsius, Guido Brückner & Ignaz Rutter, *"Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model"*, `arXiv:1405.2300v1` (`2014-04-14`), *ESA 2014*, LNCS, pp. 161–172, `doi:10.1007/978-3-662-44777-2_14` (**12.7 yrs old**): parameterized complexity of fixed-embedding Kandinsky bend minimization by branch width $k$ only (claimed `W[1]`-hard via Unary Bin Packing, even fixed $b=1$, $\Delta \le 38$).
- **Verdict:** **`PASS`** — no prior resolution found (2014–2026).

## 1. Independent Checks (`2026-12-21T15:16Z`–`15:17Z`)
- **`tools/novelty_grep.py`:** `"1405.2300"` (`0`), `"Kandinsky"` (`0`), `"978-3-662-44777-2_14"` (`0`).
- **`tools/isitsolved_watch.py query`:** `"1405.2300"` (`{}`), `"Kandinsky"` (`{}`).
- **CrossRef (`mailto`):**
  - `10.1007/978-3-662-44777-2_14` (*ESA 2014*): `yr=2014`, `refby=11`, `upd=None`.
  - `10.1007/978-3-319-20086-6_27` (Bekos–Kaufmann–Krug–Siebenhaller 2015, *Almost-Empty Faces*): `yr=2015`, `refby=3`, `upd=None`.
  - `10.1016/j.jcss.2012.04.004` (Jansen–Kratsch–Marx–Schlotter 2013, *Bin packing with fixed number of bins revisited*): verified exact DOI (conf. *SWAT 2010* `10.1007/978-3-642-13731-0_25`).
  - `Kandinsky branch width orthogonal 2024`: no relevant hit (`preprints202612.1701.v1` fuzzy width noise).
- **OpenCitations v2:** `10.1007/978-3-662-44777-2_14` → `200`, **`12/12`** (cross-checked with `kandinsky-lit` `/tmp/lit-kandinsky-bw.md`, all 11 external citers + `2607.21305` GD 2026 accounted for — none solves Kandinsky bend minimization by branchwidth/treewidth only).
- **OpenAlex (single-work):** `W133636673`, `cited_by=18` (`2026:1` [= `2607.21305` / `LIPIcs.GD.2026.5`], `2024:1`, `2023:2`, `2021:1`, `2020:2`, `2018:2`, `2017:1`, `2016:2`, `2015:5`, `2014:1`).
- **Semantic Scholar:** `DOI:10.1007/978-3-662-44777-2_14/citations` and `ARXIV:1405.2300/citations` both returned `HTTP 429`.
- **arXiv abstracts (checked remaining items from `kandinsky-lit` query):**
  - `2511.20076` (*On Compaction and Realizability of Almost Convex Octilinear Representations*): octilinear, distinct.
  - `1706.02028` (*On Guarding Orthogonal Polygons with Bounded Treewidth*): art gallery, distinct.
  - `1404.2943` (*Orthogonal Graph Drawing with Inflexible Edges*): degree-4 flexible edges, distinct.
- **Mandatory `DataCite` + `Zenodo` (`#1171`):**
  - **DataCite (`200`):** `1405.2300` (`0`), `"Kandinsky" AND "bend"` (`0`), `"Kandinsky" AND "W[1]"` (`0`), `"Kandinsky" AND "bin packing"` (`0`), `"orthogonal drawing" AND "branchwidth"` (`0`), `"bend minimization" AND "W[1]"` (`0`). (Cross-confirmed `kandinsky-lit`: `"Kandinsky" AND "branch width"` = self `1405.2300`; DOI = `LIPIcs.GD.2026.5` / `2607.21305`.)
  - **Zenodo (`200`, `sort=bestmatch` + strict `AND`):** `"1405.2300"` (retried `200`, `0`), `"Kandinsky" AND "branch width"` (retried `200`, `0`), `"Kandinsky" AND "orthogonal" AND "bend"` (`0`), `"Kandinsky" AND "treewidth"` (`0`).
- **HAL, GitHub, `search_web`:**
  - `HAL`: `"1405.2300"` (`0`), `"Kandinsky" "orthogonal" "bend"` (`0`).
  - `GH search/issues`: `1405.2300` (`0`), `"Kandinsky" "treewidth"` (`0`), `"Kandinsky" "branch width"` (`8`, diffusion-model PR noise).
  - `search_web` (3 queries covering `W[1]-hard`/`Unary Bin Packing`/`fixed embedding`/`FPT`/`2023–2026`): zero prior resolutions found.

## 2. Disclosed Residuals (for Pro Audit / Gate 3)
- `OA filter=cites:W133636673` (`cited_by=18`, incl. **`2024:1`**) and `S2` (both DOI and ARXIV) returned **`HTTP 429`** (`OA` resets `~2026-12-22T04:40Z`), leaving `~6` of `18` OpenAlex citers unenumerated individually.
- Paywalled `10.1007/978-3-319-20086-6_27` (Bekos et al. 2015, almost-empty faces) and `DBLP` JSON API / Google Scholar not directly read.
