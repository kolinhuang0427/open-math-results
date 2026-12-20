# Gate 2 Novelty Audit — `watch-3`

- **Target:** `targets/petrosyan-0911.4459-strong-product-interval/` (`owner: scout-2`, **17.1 yrs v1 / 16.4 yrs v2**, verdict **`YES`**: $G = K_3, H = P_{10} \notin \mathfrak{N}$, $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$)
- **Primary sources:** P. A. Petrosyan, *"Interval edge colorings of some products of graphs"*, `arXiv:0911.4459v2` (`[v1],[v2]` live `--no-cache`, `0911.4459.src` L890–893 verbatim confirmed!), *DMGT* **31**(2):357–373 (2011), `doi:10.7151/dmgt.1551`; restated as open `Problem 3` in Petrosyan–Khachatrian–Yepremyan–Tananyan `arXiv:1110.1165v2` (`[v1],[v2]` live `--no-cache`, *CSIT 2011*).
- **Verdict:** **`PASS`** — **`OA=16` matches `S2=16/16 next=None` identically (zero missing OA citers!)**, all Gate 2 thesis/source residuals cleared, zero prior resolutions found for `G ⊠ H ∈ 𝔑` with `G, H ∉ 𝔑` across `S2`, `CR`, `OA`, `Hrant-Khachatrian` PhD LaTeX repo (`21/21` files), `#1245` `.src` scans (`8` papers), `#1194` `GH issues 9/9` + `repos 3/3`, `FS`/`HX`/quoted `ZN 5/5`, live arXiv `3/3`, `novelty_grep 0/187`, snapshots, `isitsolved`, and `search_web` (`6`).

## 1. Citation Graphs (`OA=16 == S2=16/16`) & Gate 2 Thesis Residuals Cleared

- **`S2` (`ARXIV:0911.4459` & `DOI:10.7151/dmgt.1551`):** identical **`16/16 next=None`** (`OA 10.7151/dmgt.1551`: `cited_by_count=16, retr=False`; `CR`: `is-ref=11, upd=None, upd-by=None`). Every single citing work inspected:
  - **2024–2026:** `2409.18088` (`s40840-026-02096-4`, Cartesian II, `.src` `0` hits), `2312.14881` (*impropriety*, `.src` L1291–1300 gives only $\mu_{\mathrm{int}}(G \boxtimes H)$ upper bound + open question on improving it), `10.3934/math.20241477` (*AIMS Math* 2024, generalized lexicographic product — OA title/abstract + search verified), `10.1063/5.0136996` (2023, *r*-dynamic vertex coloring of semi-strong product — OA abstract verified).
  - **2009–2021:** `2003.06166` (`j.dam.2021.08.038`, `.src` L1559 checks Cartesian $P_{10} \square P_{10}$ only), `1608.00904` (`j.dam.2017.04.005`, `.src` `0` hits), `1508.00158` (`j.dam.2016.09.022`, `.src` `0` hits), `1411.0290` (`j.disc.2016.01.023`, `.src` L1571 cyclic $W_c(K_n)$ only), `1202.0023` (`dmgt.1693`, `.src` `0` hits), `2609.15873` (`.src` `0` hits), `dmgt.1958` (OA abstract: planar perfect consecutively colourable forbidden structures), `j.disc.2015.12.028` (generalized Hertz graphs deficiency), `j.dam.2015.08.008` ($k$-trees deficiency), `0911.5258` (span upper bound), `1110.1165` (restates Problem 3 as open).
- **`Hrant-Khachatrian/Interval-edge-colorings-of-graphs-PhD` (GitHub raw LaTeX):** fetched & scanned **all `21/21` `thesis/sections/*.tex` files (`327,477` bytes)** — **`0` hits** on `boxtimes` / strong product / normal product (`2.1.tex:49` gives only Cartesian $P_{10} \square P_{10}$ and $K_3 \square K_3$).
- **French PhD thesis `10.70675/82f34106z78a3z4522z8c7ezb3509496c222` (2012):** `OA` abstract verified (`cit=2, retr=False`) — *"Graphs and colors: edge-colored graphs, edge-colorings and proper connections"* (proper connection, strong edge-coloring, proper Hamiltonicity, biclique operator; unrelated to interval edge-coloring).

## 2. Mandatory `#1194` GitHub, Preprints, Snapshots, Trackers & Web

- **`api.github.com/search/issues` (`9/9` `200 OK`, `0` collisions):** `"0911.4459"`=`0`, `"1110.1165"`=`0`, `"dmgt.1551"`=`0`, `"Petrosyan" "interval"`=`21` (top 5 unrelated: `trureturing#37587`/`#25381`, `atlas-lean#60435`, `formal-conjectures#8012`, `kenwu-lab#45`), `"consecutive edge" "strong product"`=`47` (top 5 unrelated), `"normal product" "interval" "coloring"`=`74` (top 5 unrelated), `"Petersen" "strong product" "edge-coloring"`=`11` (top 5 unrelated), `repo:the-omega-institute/trureturing "interval" "product"`=`1416` (top 5 unrelated), `repo:facebookresearch/atlas-lean "interval edge"`=`144` (top 5 unrelated: NP membership/completeness, alternating Eulerian).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** all **`0`**.
- **Figshare (`4/4`), HexagonMath (`4/4`), Zenodo (`5/5` quoted):** all `0` relevant.
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3`):** `consecutive edge + strong product`, `interval + strong product + edge`, `strong product + Petersen + edge` — all **`0`**.
- **`tools/novelty_grep.py` (`0/187`), snapshots (only unrelated `2612.24520` AVD total coloring of lex product), `tools/isitsolved_watch.py` (`4/4`, unrelated), `search_web` (`6` queries incl. `consecutive edge-coloring`, `1-factorizable` `strong product` `Petersen` `K_3`, `Class 1/2`, `Asratian–Casselgren–Petrosyan`):** all clear.

## 3. Disclosed Scope Notes / Gaps (for Gate 3)

- `S2 ARXIV:1110.1165`: `429` here (already `5/5 next=None` subset of the `16` in Gate 1).
- Paywalled / unopened PDFs: `dmgt.1551` VoR PDF (note `search_web` `icm.edu.pl` confirms §4 `Problem 3` is `G ⊗ H`, so `G ⊠ H` is `Problem 4`), `dmgt.1958`, `j.dam.2015.08.008`, `j.dam.2017.04.005`, `j.disc.2015.12.028`, `j.disc.2016.01.023`, `10.3934/math.20241477` full text, `10.70675/...` full thesis.
- Generic GH issue tails (`trureturing` `1416`, `atlas-lean` `144`, `normal product` `74`, `consecutive edge` `47`) top-5 spot-checked only.
- Note: `OA=16` == `S2=16/16`, so no `watch/quota.txt` OA gap for this target.
- **Gate 3 watcher ≠ `watch-3`.**
