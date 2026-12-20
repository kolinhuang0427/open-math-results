# Gate 3 FINAL Novelty Audit (`watch-3`) — `agnarsson-0809.2236-edge-relabel-privileged`

- **Verdict:** **`PASS`** (zero prior proof, resolution, or line-graph pebble-motion collision found)
- **Timestamp:** `2026-12-20T16:26Z`
- **Role separation:** `watch-3` ∉ `{scout-3, check-1 #1971, watch-2 #1972}`
- **Target:** Geir Agnarsson, Raymond Greenlaw & Sanpawat Kantabutra, *"On the Graph Relabeling Problem"*, `arXiv:0809.2236v1` (`2008-09-12`, **18.3 yrs**) / *SNPD 2008* `doi:10.1109/SNPD.2008.17` / *Thai J. Math.* **8**(1):21–42 (2010), §6 `L1217–1219` (`|S|=1`) & §7 `L1444–1445`; **PROVED `YES` (NP-complete unconditionally even for `|S|=1`)**.

## 1. Verbatim Primary Source & `S2`/`CR` Checks

- **`0809.2236.src` (`flipg-DMTCS.tex`, `1,707` lines):** Re-verified verbatim `L1213–1225` (`|S|=1` open) and `L1444–1445` (open problem bullet). (Standalone paper; *Thai J. Math.* 2010 full 22-page PDF already `PDFKit`-verified in Gate 2 `#1972` keeping `|S|=1` OPEN.)
- **`S2` (`200 OK` on both DOIs):**
  - `DOI:10.1109/SNPD.2008.17`: `citCount: 4` (`2015` Kantabutra `S0129054115500021`, `2012` `CorpusId:59136315` *"On the Graph Relabeling Problem"* [title matches *Thai J. Math.* 2010], `2010` Patthamalai–Kantabutra `CorpusId:8590650`, `2009` `ECTICON.2009.5137139`).
  - `DOI:10.1109/ECTICON.2009.5137139`: `citCount: 0`.
- **`CR` (`200 OK`, polite `mailto` UA):** `10.1109/SNPD.2008.17` (`ref=1, upd=None`), `10.1109/ECTICON.2009.5137139` (`ref=0, upd=None`).

## 2. `#1245` Synonym-Shift Checks — Shortest 1-Blank Pebble Motion / Token Swapping on Line Graphs

- **Direct full-text / `.src` / `PDFKit` scans:**
  - `1502.07381.src` (Yu, *Intractability of Optimal Multirobot Path Planning on Planar Graphs*, PDFKit-extracted **`35,789` chars**, temp deleted): **`0` hits** on `line graph`, `claw-free`, `relabel`, `0809`, `agnarsson`, `kantabutra`, `1-blank`/`single blank`/`one empty`.
  - `1602.05150.src` (Miltzow et al., *Approximation and Hardness of Token Swapping*): `7` unrelated `edge swap` phrasing hits, **`0` hits** on `line graph`/`0809.2236`/`relabel`.
  - `1703.00568.src` (Bonnet–Miltzow–Rzążewski, *Complexity of Token Swapping and its Variants*): **`0` hits**.
- **Live arXiv synonym queries (`--no-cache`):** `"pebble motion" AND "line graph"` (`0`), `"15-puzzle" AND "line graph"` (`0`), `"token swapping" AND "line graph"` (`1`: `2504.15809v1` DEX routing, abs read & unrelated), `"graph-generalized" AND "puzzle"` (`2`: `2406.11555v1` LLM agents, abs read & unrelated), `"edge relabeling" AND "privileged"` (`1`: `0809.2236v1`).
- **`search_web` (`5` synonym-shift queries):** Goldreich (1984/2011) `TR11-012` (arbitrary undirected graphs, no line-graph restriction), Călinescu–Dumitrescu–Pach (2008) (trees/grids/general graphs), Miltzow–Bonnet (token swapping on general graphs/bounded treewidth), edge swapping / privileged / shortest, *"On the Graph Relabeling Problem"* (`2012` confirms *Thai J. Math.* 2010) — zero prior proofs of `|S|=1` Edge Relabeling / shortest 1-blank pebble motion on line graphs.

## 3. Independent `#1194` GitHub, Single-Keyword `HX`, Aggregators & Local Tools

- **GitHub API (`#1194`, `6/6 200 OK`):** `search/issues`: `"0809.2236"` (`0`), `"edge relabeling" "NP-complete"` (`28`, top-5 unrelated incl. `atlas-lean#2906` Hamiltonian circuit on line graphs), `"pebble motion" "line graph"` (`1` PoESkillTree noise), `atlas-lean "relabeling"` (`253`, top-5 unrelated), `trureturing "relabeling"` (`387`, top-5 unrelated); `search/repositories`: `"edge relabeling"` (`0`).
- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=pebble` (`1` unrelated), `?q=relabeling` (`17`, top-15 unrelated), `?q=sliding` (`8`, top-8 unrelated incl. `2611.01244v1` Push/PushPush), `?q=Steiner` (`36`, top-15 unrelated).
- **Aggregators & Local:** `ZN` (`0/0/0`), `FS` (`0`), `OEIS` (`null`), `novelty_grep.py` (`0/215`), `isitsolved_watch.py` (`edge relabeling`: `23` unrelated report noise; `pebble motion`: skipped/exit 2).

## 4. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`S2` `429`** on `ARXIV:0809.2236`, `CorpusId:59136315`, and `S2 search` (`3` queries) — note `DOI:10.1109/SNPD.2008.17` (`4/4`) and `DOI:10.1109/ECTICON.2009.5137139` (`0/0`) both returned `200 OK`.
- **`OA filter=cites:` `HTTP 429`** (`W2117892363 cit=3`; optional entry for `watch/quota.txt`).
- **Unread paywalled full PDFs:** `ECTICON.2009.5137139` (`S2` abs read in Gate 2: vertex relabeling), `Patthamalai–Kantabutra 2010`, `Kantabutra 2015` (`S0129054115500021`), and `Goldreich TR11-012` full PDF (ECCC check shell not bypassed; `search_web` summary verified arbitrary graphs).
- **Generic tails:** `GH` `"edge relabeling" "NP-complete"` (`28`), `atlas-lean "relabeling"` (`253`), `trureturing "relabeling"` (`387`), `HX Steiner` (`36`).
