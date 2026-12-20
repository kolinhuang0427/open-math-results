# Gate 2 Novelty Audit (`watch-2`) — `agnarsson-0809.2236-edge-relabel-privileged`

- **Verdict:** **`PASS`** (zero prior proof, collision, erratum, or retraction found)
- **Timestamp:** `2026-12-20T16:23Z`
- **Role separation:** `watch-2` ≠ `scout-3` (`#1970`) and ≠ `check-1` (`#1971`)
- **Target:** Geir Agnarsson, Raymond Greenlaw, and Sanpawat Kantabutra, *"The Complexity of the Evolution of Graph Labelings"*, `arXiv:0809.2236v1` (`2008-09-12`, **18.3 yrs**; cf. *SNPD 2008* `doi:10.1109/SNPD.2008.17` & *Thai J. Math.* **8**(1):21–42, 2010), §6 `L1217–1219` (`|S| = 1`) & §7 `L1444–1445`; **PROVED `YES` (NP-complete unconditionally even for `|S| = 1`, `t = O(m^2)`)**.

## 1. Primary `.src` & *Thai J. Math.* (2010) Full PDF Verification (`#1898`)

- **`0809.2236.src` (`flipg-DMTCS.tex`, 1,707 lines):** Re-verified verbatim L200–208, L255–260, L1157–1181, L1215–1250, L1440–1452 — matches `TARGET.md` exactly.
- **`Thai J. Math.` 8(1):21–42 (2010), *"On the Graph Relabeling Problem"* (`thaijmath.com/index.php/thaijmath/article/download/178/174`, `22` pp., `55,473` chars extracted via `PDFKit`):** Explicitly repeats in §4: *"We do not yet know if the Edge Relabeling with Privileged Labels Problem with |S| = 1 is NP-complete."*

## 2. `S2` `SNPD.2008.17` Citations (`4/4 next=None`), `CR`/`OA` (`#1653`), & Synonym-Shift (`#1245`)

- **`S2 DOI:10.1109/SNPD.2008.17/citations`: `200 OK`, `4/4 next=None`** — ALL 4 citers checked:
  1. **W. Techaploog & S. Kantabutra (2009), *"Graph Relabeling with Privileged Edge Labels"*, `doi:10.1109/ECTICON.2009.5137139` (`OA:W2145892065`, `cit=0`, `CR upd=None`):** Full `S2` abstract read — *"A flip operation allows a pair of labels in **two adjacent nodes** to exchange places if a certain condition is met."* Confirmed distinct **vertex**-relabeling problem under privileged *edge* labels (`S2 /citations` `0` hits).
  2. **P. Patthamalai & S. Kantabutra (2010), *"Graph relabeling with stacked labels"*, *ECTI-CON 2010* (`CorpusId:8590650`):** `search_web` confirms stacked labels on adjacent **vertices**, solved on paths/trees (distinct).
  3. **G. Agnarsson, R. Greenlaw & S. Kantabutra (2010/2012), *"On the Graph Relabeling Problem"* (`CorpusId:59136315`):** Full 22-page `PDFKit` scan above — explicitly keeps `|S|=1` Edge Relabeling OPEN.
  4. **S. Kantabutra (2015), *"Fast Sequential and Parallel Vertex Relabelings of $K_{m,m}$"*, `doi:10.1142/S0129054115500021` (`CR 200 ref=2 upd=None`, abstract read):** Vertex relabelings of $K_{m,m}$ (unrelated).
- **`CR`+`OA`:** `10.1109/SNPD.2008.17` (`CR 200 ref=1 upd=None`; `OA W2117892363 cit=3 retr=False`).
- **Live arXiv synonym-shift queries (`#1245`):** `all:"pebble motion" AND all:"line graph"` → `0`; `all:"sliding puzzle" AND all:"line graph"` → `0`; `all:"token swapping" AND all:"line graph"` → `1` (`2504.15809v1`, DEX routing, unrelated); `all:"relabeling" AND all:"privileged"` → `6` (ML/LLM, unrelated).
- **`search_web` (7 queries):** checked `Goldreich`, `Ratner–Warmuth`, `Călinescu–Dumitrescu–Pach`, `Demaine`, `Kornhauser–Miller–Spirakis`, `Yuto Okada` (`yutookada.com`), `Kantabutra 2011–2026`, `ECTI-CON 2009/2010` — zero prior NP-completeness proof for shortest 1-blank pebble motion restricted to **line graphs** or `|S|=1` edge relabeling.

## 3. `#1194` GitHub, Single-Keyword `HX`, Aggregators & Local Tools

- **GitHub API (`#1194`, `6/6 200 OK`):** `search/issues` `"0809.2236"` (`0`), `"edge relabeling" "privileged"` (`19`, unrelated), `"pebble motion" "line graph"` (`1`, PoESkillTree), `"sliding puzzle" "line graph"` (`5`, unrelated); `search/repositories` `"edge relabeling" OR "graph relabeling"` (`0`), `"privileged labels"` (`0`).
- **Single-keyword HexagonMath (`#1862`/`#1870`, `d["works"]`):** `line graph` (`11/11`), `relabeling` (`17/17`, `2612.04501v1` abstract read — reversible move reconstruction, unrelated), `token` (`19/19`), `puzzle` (`25/25`), `Steiner` (`36/36`), `swap` (`56/56` paginated `50+6`) — all unrelated.
- **Zenodo / Figshare / Local:** `ZN` (`"0809.2236"`, `"pebble motion" AND "line graph"`, `"edge relabeling" AND "privileged"` → `0/0/0`); `FS` POST (`"Agnarsson Greenlaw Kantabutra"`, `"Edge Relabeling with Privileged Labels"` → `0/0`); `novelty_grep.py` (`0`); `isitsolved_watch.py query "relabeling"` (`IIS-C-2822` ML degree, unrelated); local snapshots (`lluiseriksson-2026-12-19.md`, `openai_math_*_2026-12-20_0148.*` → `0`).

## 4. Disclosed Residuals (for Gate 3 `watch-3`)

- **`S2 ARXIV:0809.2236` & `S2 paper/search` hit `HTTP 429`** (retry in Gate 3; `S2 DOI:10.1109/SNPD.2008.17/citations` already returned `4/4 next=None`).
- **`OA filter=cites:` `HTTP 429`** daily IP cap (`W2117892363 cit=3`; flag in `watch/quota.txt`).
- **Paywalled full PDFs unread:** `10.1109/ECTICON.2009.5137139` (`S2` full abstract read), `Patthamalai–Kantabutra 2010` (`CorpusId:8590650`), `10.1142/S0129054115500021` (`CR` abstract read).
- **Primary-text double-check recommended in Gate 3:** quickly check **Goldreich (2011)** (`ECCC TR11-012` / *LNCS* 6677), **Yu (2015)** / **Yu–LaValle (2013)**, **Călinescu–Dumitrescu–Pach (2008)**, and **Miltzow et al. (2016)** / **Bonnet–Miltzow–Rzążewski (2018)** to confirm none restricts shortest 1-blank pebble motion to **line graphs**.
