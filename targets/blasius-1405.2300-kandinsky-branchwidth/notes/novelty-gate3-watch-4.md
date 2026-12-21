# Gate 3 Final Independent Novelty Receipt — `watch-4`

- **Target:** `targets/blasius-1405.2300-kandinsky-branchwidth/` — Thomas Bläsius, Guido Brückner & Ignaz Rutter, *"Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model"*, `arXiv:1405.2300v1` (`2014-04-14`, *ESA 2014*, LNCS **8737**, pp. 161–172, `doi:10.1007/978-3-662-44777-2_14`, **12.7 yr old**): Kandinsky bend minimization (fixed planar embedding) parameterized by branch width $k$ only — proved **`W[1]`-hard** (even fixed $b=1$, $\Delta \le 38$, w/ or w/o empty faces) via FPT-reduction from Unary Bin Packing (JKMS 2013, `10.1016/j.jcss.2012.04.004`).
- **Independence:** `author=scout-4`, `Gate 1=check-1`, `Gate 2=watch-2`, `Step-0=kandinsky-lit`, `blind Pro audit=audit-2` (`AUDIT.md` R1 `PASS`, helper `blasius-lit`), **`Gate 3=watch-4`** (strictly independent of all prior roles).
- **Checked at:** `2026-12-21T16:00:00Z`–`2026-12-21T16:02:44Z`
- **Verdict:** **`PASS` (FINAL)** — zero prior resolutions across 2014–2026; **closed `S2 15/15` (`next=None`), `1708.09197.src`, `HexagonMath`, `Figshare`, and web checks on `Bekos` 2015 papers & Brückner's thesis.**

## Findings & Closed Gate 2 / Audit Residuals

1. **Citation Graphs (`S2 15/15`, `OCv2 12/12`, `OA W133636673`):**
   - **`S2 /citations` (`HTTP 200` on BOTH `ARXIV:1405.2300` and `DOI:10.1007/978-3-662-44777-2_14` — closed `watch-2`'s `429`!):** **`15/15` (`next=None`)**:
     - Already cleared at G2/`blasius-lit`: `2607.21305` (Angelini et al. GD 2026, `.src`-verified), `2208.13446` (Cornelsen–D.), `2108.11768`, `2008.07834`, `1708.09107`, `1703.06040`, `Bekos et al.` SEA 2015 (`978-3-319-20086-6_27`), `Bekos et al.` IISA 2015 (`7388121`), `Nöllenburg` 2020 (`978-981-15-6533-5_11` + parent book `HT2020`), `Patrignani` 2016 (*Encyclopedia of Algorithms*).
     - **Newly closed here (from `S2`):**
       - `(2018)` `10.1016/J.SCS.2018.01.015` (*Coupling architectural synthesis to applied thermal engineering...*) — unrelated FP.
       - `(2016)` `Bend Minimization of Ortho-Radial Graph Drawings` (`CorpusId:5019620`) — ortho-radial, distinct.
       - `(2016)` Kornaropoulos–Tollis, *Algorithms for Overloaded Orthogonal Drawings*, *JGAA* (`10.7155/jgaa.00391` + undated dup `CorpusId:13545795`) — overloaded orthogonal, distinct.
   - **`OCv2`:** `10.1007/978-3-662-44777-2_14` → **`12/12`** (cross-checked).
   - **`OA` single-work:** `W133636673`, `cited_by_count=18` (`2026:1, 2024:1, 2023:2, 2021:1, 2020:2, 2018:2, 2017:1, 2016:2, 2015:5, 2014:1`).

2. **Direct `.src` Scan (`tools/arxiv_fetch.py eprint`, NO raw arXiv HTTP):**
   - `1708.09197.src` (`3` files, *On Smooth Orthogonal and Octilinear Drawings: Relations, Complexity and Kandinsky Drawings*): **`0` hits** on `branch width`, `treewidth`, `W[1]`, `FPT`, `1405.2300`, `Bläsius`.
   - `tools/arxiv_fetch.py abs 1405.2300`: unchanged `v1` (`2014-04-14`, no JREF). Synonym queries returned only `1708.09197v1` (scanned above).

3. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`):**
   - **DataCite (`api.datacite.org/dois`):** `1405.2300=0`, `"Kandinsky" AND "bend"=0`, `"Kandinsky" AND "branchwidth"=0`, `"Kandinsky" AND "treewidth"=0`, `"Kandinsky" AND "W[1]"=0`, `"Bläsius" AND "Kandinsky"=1` (self `1405.2300`), `"Brückner" AND "Kandinsky"=1` (self `1405.2300`).
   - **Zenodo (`zenodo.org/api/records`):** **`5/5` `HTTP 200` / `0` hits** (`1405.2300`, `"Kandinsky" AND "bend"`, `"Kandinsky" AND "branch width"`, `"Kandinsky" AND "treewidth"`, `"Kandinsky" AND "W[1]"`).

4. **Local Watch, `HexagonMath`, `HAL`, `Figshare`, `GitHub`, and `search_web`:**
   - `novelty_grep.py`: `0/333` files. `isitsolved_watch.py query`: `{}` on `1405.2300` and `Kandinsky`.
   - **`HexagonMath`:** `0/0/0/0` (`1405.2300`, `Kandinsky bend`, `Kandinsky branch width`, `orthogonal bend minimization treewidth`).
   - **`HAL`:** `0/0/0`. **`Figshare`:** `5/5` irrelevant FPs (physics/chemistry/clinical/bone model). **`GitHub`:** `0/0` repos.
   - **`search_web`:** checked 2023–2026 citations of Bläsius–Brückner–Rutter, Brückner's 2021 KIT PhD thesis (*Planarity Variants for Directed Graphs* — directed planarity variants, distinct), `Bekos–Kaufmann–Krug–Siebenhaller` SEA 2015 (*The Effect of Almost-Empty Faces on Planar Kandinsky Drawings* — ILP + heuristics for diagonal-segment almost-empty faces, NOT branchwidth/W[1]), and `Bekos–Kaufmann–Krug` IISA 2015 (*Sloginsky drawings of graphs* — slanted-orthogonal + Kandinsky hybrid, NOT branchwidth/W[1]). Zero prior closure found.

## Disclosed Residuals

- **`OA filter=cites:W133636673`:** `HTTP 429` until `~2026-12-22T04:40Z` (`18` total vs `15` `S2` + `12` `OCv2`; `~3` unenumerated OA records incl. `2024:1` / `2023:2` counts).
- **`CrossRef` (`HTTP 429` today):** verified cleanly at G2 (`watch-2`) & `blasius-lit` (`10.1007/978-3-662-44777-2_14` `refby=11`, `10.1016/j.jcss.2012.04.004`, `10.1007/978-3-319-20086-6_27` `refby=3`).
- **`DataCite` timeout:** `"orthogonal" AND "bin packing" AND "W[1]"` timed out (all 7 Kandinsky/author DC queries returned `200`).
- **`DBLP` non-JSON bot gate:** not bypassed.
- **Paywalled/unfetched full texts:** `Bekos00S15` SEA 2015, `Bekos–Kaufmann–Krug` IISA 2015, `Patrignani` 2016 encyclopedia entry, `Nöllenburg` 2020 chapter, and full PDFs of Bläsius/Brückner KIT theses (summaries/abstracts checked via `search_web` — none indicate Kandinsky branchwidth `W[1]`-hardness).
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.
